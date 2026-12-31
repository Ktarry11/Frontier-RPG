"""
Main menu screen.
"""
import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_PADDING
from config import (COLOR_WHITE, COLOR_DARK_GRAY, SAVE_SLOT_COUNT, SAVE_SLOT_COLUMNS,
                    save_slot_filename)
from core.game_states import GameState
from ui import kit
from ui.screens.base_screen import BaseScreen


class MenuScreen(BaseScreen):
    """Main menu."""
    
    def __init__(self, state_manager):
        super().__init__(state_manager)
        
        # Button positions
        button_y_start = 400                                  # under the crest and its ribbon
        self.buttons = {
            "new_game": pygame.Rect(
                SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2,
                button_y_start,
                BUTTON_WIDTH,
                BUTTON_HEIGHT
            ),
            "load_game": pygame.Rect(
                SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2,
                button_y_start + BUTTON_HEIGHT + BUTTON_PADDING,
                BUTTON_WIDTH,
                BUTTON_HEIGHT
            ),
            "quit": pygame.Rect(
                SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2,
                button_y_start + (BUTTON_HEIGHT + BUTTON_PADDING) * 2,
                BUTTON_WIDTH,
                BUTTON_HEIGHT
            ),
        }
        
        # THE TITLE IS NEW, LOAD AND QUIT, NOTHING ELSE (Kyle, 11 Dec 2026: "we dont need the back option on the
        # main screen", and saving "doesnt go to the main menu"). Saving lives on the IN-GAME MENU instead: the
        # Menu button (or Esc) in the world opens a small panel over the game, and Save Game there opens the same
        # slot picker and comes straight back to the panel, never to the title.
        self.in_game = False            # True while the in-game menu is up (open_in_game)
        self.world_shot = None          # the frame the game was showing when it opened, drawn dimmed behind
        pw, ph = 280, 56
        px = SCREEN_WIDTH // 2 - pw // 2
        py = SCREEN_HEIGHT // 2 - 5 * (ph + 12) // 2 - 6
        self.pause_buttons = {k: pygame.Rect(px, py + i * (ph + 12) + 40, pw, ph)
                              for i, k in enumerate(("resume", "save", "load", "coop", "auto", "title"))}
        #: the Co-op panel (ui/coop_panel.py) while it's open over the in-game menu
        self.coop_panel = None

        # Transient feedback for save/load results.
        self.message = None
        self.message_color = COLOR_WHITE
        self.message_timer = 0.0

        # Slot picker sub-view. "load_game"/"save_game" no longer act
        # immediately on click - they open this picker instead, so
        # Kyle's playtesters can run multiple characters/saves side by
        # side without one overwriting another (Kyle, 2026-09-06:
        # "improve save slots from 1 to 5"). slot_mode is None (normal
        # menu), "load", or "save"; slot_rects/slot_close_button are
        # only built (see _build_slot_rects) when the picker opens, not
        # up front, since SAVE_SLOT_COUNT-driven layout only matters
        # while the picker is actually on screen.
        self.slot_mode = None
        self.slot_rects = []
        self.slot_close_button = pygame.Rect(SCREEN_WIDTH - 140, 20, 110, 40)

        #: Overwrite confirmation. Kyle, 7 Nov: "If the player is trying to
        #: override a current save there needs to be a notice and
        #: conformation." Clicking an OCCUPIED slot in save mode arms this
        #: with (slot_number, summary) and writes nothing until the player
        #: confirms; an empty slot is still a single click, because there is
        #: nothing to lose and a confirm on every save is just friction.
        self.pending_overwrite = None

        #: Delete confirmation, armed by the small X on an occupied slot.
        #: Kyle, 7 Nov: "ability to delete a character. Obviously delete will
        #: require confirmation." Held separately from pending_overwrite so
        #: the two prompts can never be confused for one another - they ask
        #: different questions and one of them is not undoable.
        self.pending_delete = None
        #: Per-slot delete hitboxes, rebuilt with the grid.
        self.slot_delete_rects = {}

        self.confirm_yes_button = pygame.Rect(
            SCREEN_WIDTH // 2 - 160, SCREEN_HEIGHT // 2 + 40, 140, 46)
        self.confirm_no_button = pygame.Rect(
            SCREEN_WIDTH // 2 + 20, SCREEN_HEIGHT // 2 + 40, 140, 46)

        #: True while the picker is open for a character that has never been
        #: saved. Close is hidden in this mode - backing out would leave a
        #: character alive with nowhere to save, which is how progress gets
        #: lost quietly rather than loudly.
        self.slot_required = False

        #: Parallax Valley of Trials vista behind the menu, and the New Game
        #: push-in (ui/parallax.py). Built here rather than as a replacement
        #: TitleScreen deliberately: all the save-slot handling above is real,
        #: load-bearing and already debugged once this week, and a new screen
        #: would have had to grow its own copy of it.
        from ui.parallax import ParallaxBackdrop
        self.backdrop = ParallaxBackdrop(cycle=True)


    def _build_slot_rects(self):
        """One clickable Rect per save slot, stacked in a column centered
        on screen. Rebuilt each time the picker opens rather than cached
        in __init__ - SAVE_SLOT_COUNT is expected to stay constant at
        runtime, but rebuilding is cheap and keeps this robust if that
        ever changes."""
        cols = max(1, SAVE_SLOT_COLUMNS)
        rows = -(-SAVE_SLOT_COUNT // cols)          # ceil, so a partial last row still fits
        slot_height = 92
        gap = 12
        # Width comes from the column count rather than a fixed number, so the
        # picker stays on screen if the slot count or the columns ever change.
        margin = 50
        slot_width = (SCREEN_WIDTH - 2 * margin - (cols - 1) * gap) // cols
        grid_w = cols * slot_width + (cols - 1) * gap
        grid_h = rows * slot_height + (rows - 1) * gap
        start_x = SCREEN_WIDTH // 2 - grid_w // 2
        start_y = SCREEN_HEIGHT // 2 - grid_h // 2 + 20   # clear of the title
        rects = []
        for i in range(SAVE_SLOT_COUNT):
            c, r = i % cols, i // cols
            rects.append(pygame.Rect(
                start_x + c * (slot_width + gap),
                start_y + r * (slot_height + gap),
                slot_width,
                slot_height,
            ))
        return rects

    def _notify(self, text, color=COLOR_WHITE):
        self.message = text
        self.message_color = color
        self.message_timer = 3.0
    
    def open_in_game(self):
        """The in-game menu: called by the world's Menu button and Esc before it switches here."""
        self.in_game = True
        self.slot_mode = None
        self.message, self.message_timer = None, 0          # whatever the title last said
        try:
            surf = pygame.display.get_surface()
            self.world_shot = surf.copy() if surf is not None else None
        except pygame.error:
            self.world_shot = None

    def _resume(self):
        self.in_game = False
        self.slot_mode = None
        self.state_manager.transition_to(GameState.OVERWORLD)

    def _pause_click(self, pos):
        b = self.pause_buttons
        if b["resume"].collidepoint(pos):
            self._resume()
        elif b["save"].collidepoint(pos):
            self.slot_mode = "save"
            self.slot_rects = self._build_slot_rects()
        elif b["load"].collidepoint(pos):
            self.slot_mode = "load"
            self.slot_rects = self._build_slot_rects()
        elif b["coop"].collidepoint(pos):
            from ui.coop_panel import CoopPanel
            self.coop_panel = CoopPanel(self.renderer, self.state_manager)
        elif b["auto"].collidepoint(pos):
            # companions who play their own turns: off unless somebody wants it (combat/autoplay.py)
            from combat import autoplay
            hero = self.state_manager.player
            on = not autoplay.allowed(hero)
            autoplay.allow(hero, self.state_manager.get_party(), on)
            self._notify("Each companion has an Auto-Battle button on the Party screen now. They're all still yours until you press it." if on
                         else "You're playing everybody's turns again.")
        elif b["title"].collidepoint(pos):
            self.in_game = False
            self.slot_mode = None
            # back at the title, you're not in anyone's world any more
            try:
                from coop.session import get_session
                get_session().stop()
            except Exception:                                   # noqa: BLE001
                pass

    def _render_pause(self, screen):
        if self.world_shot is not None:
            screen.blit(self.world_shot, (0, 0))
        else:
            screen.fill((10, 10, 15))
        scrim = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        scrim.fill((6, 4, 10, 170))
        screen.blit(scrim, (0, 0))
        if self.coop_panel is not None:
            self.coop_panel.render(screen)          # on its own, so the menu's frame doesn't show round it
            return
        b = self.pause_buttons
        panel = b["resume"].union(b["title"]).inflate(60, 110)
        panel.y -= 25
        kit.panel(screen, panel.inflate(24, 20), "case", 0.5, clasp=False)
        self.renderer.draw_text(screen, "Menu", (SCREEN_WIDTH // 2, panel.y + 30), color=(240, 220, 160),
                                size="large", center=True)
        try:
            from coop.session import get_session
            co = get_session()
            coop_label = f"Co-op ({co.count} playing)" if co.connected else "Co-op"
        except Exception:                                       # noqa: BLE001
            coop_label = "Co-op"
        from combat import autoplay
        auto_label = "Auto-Battle: " + ("On" if autoplay.allowed(self.state_manager.player) else "Off")
        for key, label in (("resume", "Resume"), ("save", "Save Game"), ("load", "Load Game"),
                           ("coop", coop_label), ("auto", auto_label), ("title", "Quit to Title")):
            self.renderer.draw_button(screen, b[key], label)
        if self.message:
            strip = pygame.Rect(0, 0, self.renderer.font_normal.size(self.message)[0] + 40, 30)
            strip.center = (SCREEN_WIDTH // 2, panel.bottom + 32)
            pygame.draw.rect(screen, (16, 18, 30), strip, border_radius=6)
            self.renderer.draw_text(screen, self.message, (SCREEN_WIDTH // 2, panel.bottom + 24),
                                    color=self.message_color, center=True)

    def handle_event(self, event):
        """Handle menu button clicks."""
        if self.coop_panel is not None and self.in_game:
            if self.coop_panel.handle_event(event) == "close":
                self.coop_panel = None
            return
        # Esc backs out one level, like the No, Close and Back buttons (Kyle, 21 Nov 2026: "when there is an option
        # to 'Back out' or 'Exit' something... we should be able to hit Esc")
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if self.pending_overwrite is not None or self.pending_delete is not None:
                self.pending_overwrite = self.pending_delete = None
            elif self.slot_mode is not None and not self.slot_required:
                self.slot_mode = None
            elif self.slot_mode is None and self.in_game:
                self._resume()
            return
        if event.type != pygame.MOUSEBUTTONDOWN:
            return
        mouse_pos = event.pos

        # Slot picker takes over input entirely while open - closing it
        # (via its own Close button) is the only way out other than
        # picking a slot, same modal convention every other overlay
        # screen in this game uses (quest dialog, journal, etc).
        if self.slot_mode is not None:
            # The confirmation is modal on top of the picker: while it is up
            # the slots underneath must not be clickable, or a stray click
            # lands on a different slot than the one being confirmed.
            if self.pending_overwrite is not None:
                if self.confirm_yes_button.collidepoint(mouse_pos):
                    slot_number = self.pending_overwrite[0]
                    self.pending_overwrite = None
                    self._write_slot(slot_number)
                elif self.confirm_no_button.collidepoint(mouse_pos):
                    self.pending_overwrite = None
                return
            if self.pending_delete is not None:
                if self.confirm_yes_button.collidepoint(mouse_pos):
                    slot_number, _summary = self.pending_delete
                    self.pending_delete = None
                    if self.state_manager.delete_save(save_slot_filename(slot_number)):
                        self._notify(f"Slot {slot_number} deleted.", (230, 180, 150))
                    else:
                        self._notify(f"Slot {slot_number} could not be deleted.",
                                     (230, 140, 140))
                elif self.confirm_no_button.collidepoint(mouse_pos):
                    self.pending_delete = None
                return
            if not self.slot_required and self.slot_close_button.collidepoint(mouse_pos):
                self.slot_mode = None
                return
            # The delete X is checked BEFORE the slot body it sits inside,
            # or the slot's own click would always win and the X would be
            # dead - and in load mode it would load the save instead.
            for slot_number, del_rect in self.slot_delete_rects.items():
                if del_rect.collidepoint(mouse_pos):
                    summary = self.state_manager.describe_save(
                        save_slot_filename(slot_number))
                    if summary:
                        self.pending_delete = (slot_number, summary)
                    return
            for i, rect in enumerate(self.slot_rects):
                if rect.collidepoint(mouse_pos):
                    self._handle_slot_click(i + 1)
                    return
            return

        if self.in_game:
            self._pause_click(mouse_pos)
            return

        if self.buttons["new_game"].collidepoint(mouse_pos):
            # Forget the slot we were playing BEFORE creation starts, so the
            # new character cannot inherit it and cannot write to it. See
            # GameStateManager.begin_new_character.
            self.state_manager.begin_new_character()
            # Straight through. Kyle, 5 Nov: "no zoom in with white flash on
            # new game either" - the dolly came apart in motion, so it is gone
            # along with the bloom that handed off from it.
            self.state_manager.transition_to(GameState.CHARACTER_CREATION)
        elif self.buttons["load_game"].collidepoint(mouse_pos):
            self.slot_mode = "load"
            self.slot_rects = self._build_slot_rects()
        elif self.buttons["quit"].collidepoint(mouse_pos):
            self.state_manager.transition_to(GameState.QUIT)

    def _render_title_text(self, screen, alpha):
        """The logo, with a drop shadow so it survives a bright sunset.

        Rendered to its own surface and blitted with alpha rather than drawn
        with a faded colour: fading the colour toward the background only
        works on a background that holds still, and this one is moving and
        changing brightness underneath the text the whole time.
        """
        if alpha <= 0:
            return
        layer = getattr(self, "_title_layer", None)
        if layer is None:
            layer = self._title_layer = self._build_title()
        layer.set_alpha(max(0, min(255, int(alpha))))
        screen.blit(layer, (SCREEN_WIDTH // 2 - layer.get_width() // 2, 204 - layer.get_height() // 2))

    @staticmethod
    def _crown(title):
        """The expansion's name under the crest, once it's open (ui/parallax.CROWN_OPEN): Kyle's logo when there is one, or lettered here."""
        from ui import parallax, theme
        if not parallax.CROWN_OPEN:
            return title
        import os
        path = os.path.join(parallax.TITLE_DIR, "crown_logo.png")
        if os.path.exists(path):
            art = pygame.image.load(path).convert_alpha()
            art = pygame.transform.smoothscale(art, (460, round(460 * art.get_height() / art.get_width())))
        else:
            font = pygame.font.Font(theme.FONT_BOLD, 34)
            words = "CROWN OF STORMS"
            face, ink = font.render(words, True, (206, 226, 255)), font.render(words, True, (6, 12, 34))
            art = pygame.Surface((face.get_width() + 12, face.get_height() + 12), pygame.SRCALPHA)
            for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2), (2, 3), (3, 4)):
                art.blit(ink, (6 + dx, 6 + dy))
            art.blit(face, (6, 6))
        out = title.copy()
        out.blit(art, art.get_rect(midtop=(out.get_width() // 2, 318)))
        return out

    @staticmethod
    def _build_title():
        """MORE PRESENCE (Kyle, 11 Dec 2026: "a slightly bigger, heavier font or a soft glow would help it hold its
        own against that sky"). Lora Bold at twice the old size, a thin dark outline so it never sinks into a bright
        cloud, a drop shadow, and a soft warm glow behind it (a blurred copy, made by shrinking and growing it)."""
        from ui import kit, theme
        title = "FRONTIER RPG"
        crest = kit.piece("banner", (500, 389))
        if crest is not None:                               # Kyle's crest and ribbon (24 Dec 2026)
            out = pygame.Surface((560, 430), pygame.SRCALPHA)
            small = pygame.Surface((56, 43), pygame.SRCALPHA)
            pygame.draw.ellipse(small, (0, 0, 0, 120), (6, 9, 44, 28))
            out.blit(pygame.transform.smoothscale(small, (560, 430)), (0, 0))
            out.blit(crest, (30, 20))
            font = pygame.font.Font(theme.FONT_BOLD, 47)
            face, ink = font.render(title, True, (255, 236, 196)), font.render(title, True, (8, 12, 34))
            at = face.get_rect(center=(280, 20 + 215))
            for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2), (2, 3), (3, 4)):
                out.blit(ink, at.move(dx, dy))
            out.blit(face, at)
            return MenuScreen._crown(out)
        font = pygame.font.Font(theme.FONT_BOLD, 66)
        body = font.render(title, True, (255, 236, 200))
        ink = font.render(title, True, (28, 10, 4))
        glow_src = font.render(title, True, (255, 160, 70))
        pad = 40
        w, h = body.get_width() + pad * 2, body.get_height() + pad * 2
        out = pygame.Surface((w, h), pygame.SRCALPHA)
        # glow: the warm copy, blurred twice through a small size, laid down a few times for strength
        g = pygame.Surface((w, h), pygame.SRCALPHA)
        g.blit(glow_src, (pad, pad))
        for _ in range(2):
            g = pygame.transform.smoothscale(g, (max(1, w // 8), max(1, h // 8)))
            g = pygame.transform.smoothscale(g, (w, h))
        g.set_alpha(150)
        out.blit(g, (0, 0))
        out.blit(g, (0, 0))
        # shadow, outline, then the letters
        out.blit(ink, (pad + 4, pad + 5))
        for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2), (-1, -1), (1, 1), (-1, 1), (1, -1)):
            out.blit(ink, (pad + dx, pad + dy))
        out.blit(body, (pad, pad))
        return out

    def _render_build_stamp(self, screen):
        """Which build this is, bottom-right, with an update verdict.

        Kyle, 8 Nov 2026: "on the title page we have a box in the bottom
        right ... so we can quickly start up the game and see if we have the
        latest version." Two of us run this from separate clones, so the
        useful thing is not only what you have but whether it is current.

        The stamp draws immediately from local git; the verdict appears a
        second or two later if the network answers, and simply never
        appears if it does not. "I could not check" must not look like "you
        are behind" - that is why there is no third state drawn here.

        Wrapped in its own try: a title screen that fails to draw because a
        version box could not resolve would be a far worse bug than not
        knowing the version.
        """
        try:
            from world.build_info import version_lines, start_remote_check
            start_remote_check()
            headline, status = version_lines()
        except Exception:
            return

        font = self.renderer.font_small
        lines = [(headline, (196, 180, 150))]
        if status:
            lines.append((status,
                          (255, 196, 120) if status == "Update available"
                          else (150, 190, 150)))

        pad = 10
        widths = [font.size(t)[0] for t, _c in lines]
        line_h = font.get_height()
        box_w = max(widths) + pad * 2
        box_h = line_h * len(lines) + pad * 2
        x = SCREEN_WIDTH - box_w - 16
        y = SCREEN_HEIGHT - box_h - 16

        # Its own translucent panel: the backdrop behind this is a moving,
        # brightening sunset, so plain text on it is legible at some times
        # of day and not others.
        panel = pygame.Surface((box_w, box_h), pygame.SRCALPHA)
        panel.fill((10, 8, 14, 170))
        pygame.draw.rect(panel, (70, 60, 50, 200),
                         panel.get_rect(), width=1)
        screen.blit(panel, (x, y))

        for i, (text, colour) in enumerate(lines):
            screen.blit(font.render(text, True, colour),
                        (x + pad, y + pad + i * line_h))

    def _handle_slot_click(self, slot_number):
        """Save into or load from the clicked slot number (1-indexed),
        per whichever mode (self.slot_mode) opened the picker."""
        filename = save_slot_filename(slot_number)
        if self.slot_mode == "load":
            if not self.state_manager.has_save(filename):
                self._notify(f"Slot {slot_number} is empty.", (230, 140, 140))
                return
            if self.state_manager.load_game(filename):
                self.slot_mode = None
                self.in_game = False
                # a character whose look is gone (its pictures deleted, or its place in the list removed) sits in
                # the barber's chair first and picks a new face (Kyle, 20 Nov 2026)
                barber = self.state_manager.states.get(GameState.BARBER)
                if barber is not None and barber.needed(self.state_manager.player):
                    barber.start(GameState.OVERWORLD, forced=True)
                    self.state_manager.transition_to(GameState.BARBER)
                else:
                    self.state_manager.transition_to(GameState.OVERWORLD)
            else:
                self._notify(f"Slot {slot_number} could not be loaded.", (230, 140, 140))
        elif self.slot_mode == "save":
            # An occupied slot asks first. Reading the summary here rather
            # than trusting has_save means the prompt can NAME what is about
            # to be destroyed - "Slot 8 already has Stone Hoof - Level 13
            # Druid" is a warning; "Overwrite?" is a dialog box.
            summary = self.state_manager.describe_save(filename)
            if summary:
                self.pending_overwrite = (slot_number, summary)
                return
            self._write_slot(slot_number)

    def _write_slot(self, slot_number):
        """Actually commit to a slot. Only reached past any confirmation."""
        filename = save_slot_filename(slot_number)
        if self.state_manager.save_game(filename):
            self._notify(f"Saved to slot {slot_number}.", (140, 230, 160))
            self.slot_mode = None
            # A brand-new character has just been given a home, so the world
            # can be entered. This is the only path into OVERWORLD from
            # creation now - see character_screen's note.
            if self.slot_required:
                self.slot_required = False
                self.state_manager.pending_new_character = False
                self.state_manager.transition_to(GameState.OVERWORLD)
        else:
            self._notify("Save failed.", (230, 140, 140))
    
    def update(self, dt):
        """Tick down the transient save/load message, and drive the vista."""
        # A character that has just been created arrives here with no slot.
        # Open the picker on its behalf and keep it open until they choose.
        if getattr(self.state_manager, "pending_new_character", False) \
                and self.slot_mode is None:
            self.slot_mode = "save"
            self.slot_required = True
            self.slot_rects = self._build_slot_rects()
            self._notify("Choose a slot for your new character.", (230, 220, 150))

        if self.message_timer > 0:
            self.message_timer -= dt
            if self.message_timer <= 0:
                self.message = None

        self.backdrop.update(dt)
    
    def render(self, screen):
        """Draw menu."""
        # Vista first, under everything, including the slot picker - the
        # picker used to sit on a flat fill and would look like a different
        # application next to the title.
        # A new scene each time the title comes back up (Kyle, 3 Dec 2026: "rotate a few loading screens"): a gap
        # in drawing means the menu was away.
        now = pygame.time.get_ticks()
        last = getattr(self, "_last_draw", None)
        if last is not None and now - last > 1500:
            self.backdrop.reroll()
        self._last_draw = now
        if self.in_game and self.slot_mode is None:
            self._render_pause(screen)
            return
        self.backdrop.draw(screen)

        if self.slot_mode is not None:
            # Darken behind the picker so slot text stays readable over a
            # bright sunset.
            scrim = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            scrim.fill((6, 4, 10, 200))
            screen.blit(scrim, (0, 0))
            self._render_slot_picker(screen)
            return

        self._render_title_text(screen, 255)
        self._render_build_stamp(screen)
        
        # Buttons
        self.renderer.draw_button(screen, self.buttons["new_game"], "New Game")

        # Load is greyed out only when EVERY slot is empty, so it reads as
        # unavailable rather than broken - with 5 slots, has_save() on the
        # single default filename is no longer the right check (Kyle,
        # 2026-09-06: multi-slot playtesting).
        has_save = any(
            self.state_manager.has_save(save_slot_filename(i + 1))
            for i in range(SAVE_SLOT_COUNT)
        )
        self.renderer.draw_button(
            screen, self.buttons["load_game"], "Load Game",
            color=COLOR_DARK_GRAY if has_save else (30, 30, 34),
            text_color=COLOR_WHITE if has_save else (110, 110, 118))

        self.renderer.draw_button(screen, self.buttons["quit"], "Quit")

        if self.message:
            self.renderer.draw_text(
                screen, self.message, (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 60),
                color=self.message_color, center=True)

    def _render_slot_picker(self, screen):
        """5-slot list, each row showing that slot's summary (or 'Empty')
        - lets a player see what they're about to overwrite/load before
        clicking, same "don't make Load a blind click" principle the old
        single-slot summary line had."""
        # THE PICKER SITS ON ART (Kyle, 11 Dec 2026: "they feel empty... these feel incomplete, we can use art"):
        # the title's moving vista, or the game itself when it's opened from the in-game menu, under a veil.
        if self.in_game and self.world_shot is not None:
            screen.blit(self.world_shot, (0, 0))
        else:
            self.backdrop.draw(screen)
        veil = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        veil.fill((6, 6, 12, 175))
        screen.blit(veil, (0, 0))
        title = "Load Game" if self.slot_mode == "load" else "Pick a slot for your new character" if self.slot_required else "Save Game"
        self.renderer.draw_text(screen, title, (SCREEN_WIDTH // 2, 58), color=(240, 222, 170), size="large",
                                center=True)

        # No way out while a new character still needs a home - backing out
        # would leave them alive with nowhere to save.
        if not self.slot_required:
            self.renderer.draw_button(screen, self.slot_close_button, "Close")

        # Rebuilt every frame from what is actually on disk. Keeping the old
        # map would leave a clickable X floating over a slot that has just
        # been emptied, and deleting an already-deleted save reads as the
        # button being broken.
        self.slot_delete_rects = {}

        for i, rect in enumerate(self.slot_rects):
            slot_number = i + 1
            filename = save_slot_filename(slot_number)
            card = self.state_manager.save_card(filename)
            occupied = card is not None
            hover = rect.collidepoint(pygame.mouse.get_pos())

            # the same navy plates and gold edges as every other menu (26 Dec 2026)
            kit.plate(screen, rect, (24, 32, 58) if occupied else (15, 20, 38),
                      (240, 206, 120) if hover else (160, 132, 74) if occupied else (84, 88, 108), 2 if hover or occupied else 1)

            # DELETE, on occupied slots only. Top-right of the slot, well
            # clear of the row's centre so a click meant for "load this" does
            # not erase it - and it only ARMS a confirmation, never deletes.
            if occupied:
                del_rect = pygame.Rect(rect.right - 26, rect.y + 6, 20, 20)
                self.slot_delete_rects[slot_number] = del_rect
                pygame.draw.rect(screen, (60, 30, 32), del_rect)
                pygame.draw.rect(screen, (190, 110, 105), del_rect, 1)
                x_text = self.renderer._get_font(font_size=13).render(
                    "X", True, (240, 190, 185))
                screen.blit(x_text, x_text.get_rect(center=del_rect.center))

            if not occupied:
                self.renderer.draw_text(screen, f"Slot {slot_number}", (rect.x + 12, rect.y + 10),
                                        color=(150, 140, 110), font_size=15)
                self.renderer.draw_text(screen, "Empty", (rect.x + 12, rect.y + 36), color=(110, 110, 120),
                                        font_size=13)
                continue
            # the character as they look, then who they are and where they were
            tx = rect.x + 12
            sprite = self._slot_sprite(card, rect.height - 16)
            if sprite is not None:
                screen.blit(sprite, (rect.x + 8, rect.bottom - 8 - sprite.get_height()))
                tx = rect.x + 16 + max(46, sprite.get_width())
            room = rect.right - 30 - tx
            self.renderer.draw_text(screen, self._fit(card["name"], room, 16), (tx, rect.y + 9),
                                    color=(240, 220, 160), font_size=16)
            self.renderer.draw_text(screen, self._fit(f"Level {card['level']} {card['class']}", room + 18, 13),
                                    (tx, rect.y + 33), color=(215, 215, 222), font_size=13)
            if card["zone"]:
                self.renderer.draw_text(screen, self._fit(card["zone"], room + 18, 12), (tx, rect.y + 52),
                                        color=(160, 170, 150), font_size=12)
            n = card["companions"]
            extra = f"Slot {slot_number}" + (f"  ·  {n} {'recruit' if n == 1 else 'recruits'}" if n else "")
            self.renderer.draw_text(screen, self._fit(extra, room + 18, 12), (tx, rect.y + 69),
                                    color=(130, 125, 115), font_size=12)

        # Drawn last so it sits on top of the grid it is asking about.
        if self.pending_overwrite is not None:
            self._render_confirm(
                screen, self.pending_overwrite,
                f"Overwrite slot {self.pending_overwrite[0]}?",
                "This slot already holds", "Overwrite")
        elif self.pending_delete is not None:
            self._render_confirm(
                screen, self.pending_delete,
                f"Delete slot {self.pending_delete[0]}?",
                "This will permanently erase", "Delete")

    def _slot_sprite(self, card, height):
        """The saved character's own sprite, facing out, sized to the slot."""
        key = (card["race"], card["gender"], card["variant"], height)
        cache = self.__dict__.setdefault("_slot_sprites", {})
        if key not in cache:
            sprite = None
            try:
                from ui.sprite_loader import get_npc_sprite
                from world.race_registry import sprite_base_path
                sprite = get_npc_sprite(sprite_base_path(card["race"], card["gender"], card["variant"]), "down",
                                        tile_height=height)
            except Exception:  # noqa: BLE001 - a save from an old build still lists, just without a picture
                sprite = None
            cache[key] = sprite
        return cache[key]

    def _fit(self, text, max_px, font_size):
        """Trim `text` with an ellipsis until it fits `max_px`."""
        font = self.renderer._get_font(font_size=font_size)
        if font.size(text)[0] <= max_px:
            return text
        cut = text
        while cut and font.size(cut + "...")[0] > max_px:
            cut = cut[:-1]
        return (cut.rstrip() + "...") if cut else ""

    def _render_confirm(self, screen, pending, heading, lead, verb):
        """Name what is about to be destroyed, and make them say yes.

        Kyle, 7 Nov: "If the player is trying to override a current save
        there needs to be a notice and conformation." And: "ability to
        delete a character. Obviously delete will require confirmation."

        One panel serves both, because they ask the same shape of question
        and the dangerous part is identical: the panel NAMES the save
        rather than asking a generic "Are you sure?". The whole failure
        being fixed here was a character disappearing without anybody being
        told which one.
        """
        slot_number, summary = pending
        panel = pygame.Rect(SCREEN_WIDTH // 2 - 300, SCREEN_HEIGHT // 2 - 110, 600, 190)
        scrim = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        scrim.fill((4, 3, 6, 215))
        screen.blit(scrim, (0, 0))
        kit.panel(screen, pygame.Rect(panel.x - 20, panel.y - 18, panel.w + 40, panel.h + 58), "case", 0.5, clasp=False)

        self.renderer.draw_text(
            screen, heading,
            (SCREEN_WIDTH // 2, panel.y + 26),
            color=(255, 210, 150), center=True, size="large")
        self.renderer.draw_text(
            screen, f"{lead} {summary}.",
            (SCREEN_WIDTH // 2, panel.y + 78),
            color=(235, 225, 230), center=True, font_size=16)
        self.renderer.draw_text(
            screen, "This cannot be undone.",
            (SCREEN_WIDTH // 2, panel.y + 104),
            color=(220, 130, 130), center=True, font_size=14)

        for rect, label in ((self.confirm_yes_button, verb), (self.confirm_no_button, "Cancel")):
            self.renderer.draw_button(screen, rect, label)

        if self.message:
            self.renderer.draw_text(
                screen, self.message, (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 60),
                color=self.message_color, center=True)
