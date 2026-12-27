"""
Party management screen (P from the overworld).

This completes the party system. Companions could previously be recruited
but nothing could be done with them afterwards - no row swapping, no
benching, no gearing, no talent spending. They were frozen in whatever
starter kit they arrived in.

Layout:
  LEFT   - the roster. Active party (max 5, player pinned at the top) above
           the bench. Click anyone to select them.
  RIGHT  - the selected member's detail panel: stats, equipment summary,
           backstory, and the action buttons that operate on them.

Actions available on the selected member:
  Front/Back   - move between rows (decides who can reach them; see combat/rows.py)
  Bench/Active - swap between the active five and the bench
  Gear         - open the inventory screen bound to THAT character
  Talents      - open the talent screen bound to THAT character, spec-locked
  Dismiss      - remove a companion permanently (confirm-gated)

The player can never be benched, dismissed, or removed from the roster; the
guards for that live in Party itself, and this screen simply hides the
buttons so you don't get a dead click.
"""
import pygame

from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    COLOR_WHITE, COLOR_DARK_GRAY, COLOR_GOLD, COLOR_GREEN, COLOR_RED,
    COLOR_BLUE, COLOR_YELLOW,
)
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui.recruit_portrait import get_recruit_portrait, get_recruit_face
from entities.party import FRONT_ROW, BACK_ROW, MAX_PARTY_SIZE, BENCH_XP_RATIO, MAX_BENCH
from ui import kit
from ui import backdrops as _bd
from ui import theme as _bd_theme


ROSTER_X = 20
ROSTER_Y = 90
ROW_H = 62
ROSTER_W = 400
FACE = 48

DETAIL_X = 430
DETAIL_Y = 90

COLOR_PANEL = (22, 28, 46)      # navy (Kyle, 27 Nov 2026: blue and gold)
COLOR_PANEL_SEL = (54, 52, 44)
COLOR_MUTED = (150, 150, 160)
COLOR_HEADER = (200, 200, 110)


_ORN = {}


def _orn(name, w=None, h=None, flip=(False, False)):
    """A piece of the ornate interface kit (assets/ui/ornate, Kyle's sheet of 18 Dec 2026), scaled and cached. None if
    the art is missing, so every caller falls back to the plain look."""
    key = (name, w, h, flip)
    if key not in _ORN:
        try:
            img = pygame.image.load(f"assets/ui/ornate/{name}.png").convert_alpha()
            if w or h:
                sw, sh = img.get_size()
                w2 = w or int(sw * h / sh)
                h2 = h or int(sh * w / sw)
                img = pygame.transform.smoothscale(img, (max(1, w2), max(1, h2)))
            if any(flip):
                img = pygame.transform.flip(img, *flip)
            _ORN[key] = img
        except Exception:                                   # noqa: BLE001
            _ORN[key] = None
    return _ORN[key]


def _plate(screen, name, rect, edge=22):
    """Stretch a plate (tab, button, pill) to any size without squashing its ends: the left and right `edge` pixels of
    the art keep their shape, and only the middle stretches."""
    src = _orn(name, h=rect.height)
    if src is None:
        return False
    sw = src.get_width()
    e = min(edge, sw // 3, rect.width // 2)
    screen.blit(src, rect.topleft, pygame.Rect(0, 0, e, rect.height))
    mid = src.subsurface(pygame.Rect(e, 0, max(1, sw - 2 * e), rect.height))
    screen.blit(pygame.transform.smoothscale(mid, (max(1, rect.width - 2 * e), rect.height)), (rect.x + e, rect.y))
    screen.blit(src, (rect.right - e, rect.y), pygame.Rect(sw - e, 0, e, rect.height))
    return True


def _ornate_frame(screen, rect, corner=58):
    """Gold rails round a panel with a filigree corner piece at each corner."""
    gold, dark = (196, 156, 72), (96, 72, 32)
    inner = rect.inflate(-6, -6)
    pygame.draw.rect(screen, dark, inner, 3, border_radius=4)
    pygame.draw.rect(screen, gold, inner, 1, border_radius=4)
    for fx, fy, pos in ((False, False, rect.topleft), (True, False, (rect.right - corner, rect.y)),
                        (False, True, (rect.x, rect.bottom - corner)), (True, True, (rect.right - corner,
                                                                                    rect.bottom - corner))):
        img = _orn("corner", corner, corner, (fx, fy))
        if img is not None:
            screen.blit(img, pos)


def _card(screen, rect, fill, edge):
    """A soft rounded card: the restyled character screen's building block (Kyle, 18 Dec 2026)."""
    kit.plate(screen, rect, fill, edge, 1)


def _chip(renderer, screen, text, x, y, col):
    """A small rounded label; returns its right edge."""
    w = renderer._get_font(font_size=13).size(text)[0] + 20
    r = pygame.Rect(x, y, w, 24)
    kit.plate(screen, r, col, tuple(min(255, c + 50) for c in col), 1)
    renderer.draw_text(screen, text, (x + 10, y + 4), font_size=13, color=(240, 236, 225))
    return r.right


def _bar(renderer, screen, rect, label, cur, mx, top_c, bot_c, icon=None):
    """A full-width bar with a soft vertical gradient, its name on the left and the numbers on the right. With an icon
    (the ornate kit's heart or mana orb), the icon and name sit in front of the bar instead of on it."""
    if icon and _orn(icon) is not None:
        ic = _orn(icon, h=rect.height + 8)
        screen.blit(ic, (rect.x, rect.centery - ic.get_height() // 2))
        f = renderer._get_font(font_size=15)
        renderer.draw_text_shadow(screen, label, (rect.x + ic.get_width() + 8, rect.centery - f.get_height() // 2),
                                  f, color=(240, 232, 210))
        lead = ic.get_width() + 8 + 72
        rect = pygame.Rect(rect.x + lead, rect.y, rect.width - lead, rect.height)
        label = ""
    pygame.draw.rect(screen, (14, 16, 24), rect, border_radius=6)
    frac = max(0.0, min(1.0, float(cur) / float(mx))) if mx else 0.0
    fw = int((rect.width - 4) * frac)
    if fw > 0:
        fill = pygame.Surface((fw, rect.height - 4), pygame.SRCALPHA)
        h = fill.get_height()
        for i in range(h):
            t = i / max(1, h - 1)
            c = tuple(int(top_c[k] + (bot_c[k] - top_c[k]) * t) for k in range(3))
            pygame.draw.line(fill, c, (0, i), (fw, i))
        mask = pygame.Surface(fill.get_size(), pygame.SRCALPHA)
        pygame.draw.rect(mask, (255, 255, 255, 255), mask.get_rect(), border_radius=5)
        fill.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        screen.blit(fill, (rect.x + 2, rect.y + 2))
    pygame.draw.rect(screen, (70, 74, 96), rect, 1, border_radius=6)
    renderer.draw_text_shadow(screen, label, (rect.x + 10, rect.y + 3), renderer._get_font(font_size=14),
                              color=(245, 245, 240))
    nums = f"{round(cur)} / {round(mx)}"
    f = renderer._get_font(font_size=14)
    renderer.draw_text_shadow(screen, nums, (rect.right - 10 - f.size(nums)[0], rect.y + 3), f,
                              color=(245, 245, 240))


class PartyScreen(BaseScreen):
    """Roster management: rows, bench, gearing, talents."""

    TABS = (("details", "Details"), ("stats", "Stats"), ("buffs", "Party Buffs"), ("relations", "Relationships"))
    #: how a pair's state reads on the Relationships tab (Kyle, 27 Nov 2026: "Friends, rivals, best friends etc")
    REL_LABELS = {"strangers": ("Strangers", (140, 140, 150)), "nodding": ("Acquainted", (200, 200, 205)),
                  "friendly": ("Friends", (170, 225, 140)), "close": ("Best friends", (110, 235, 130)),
                  "grating": ("Grating", (240, 170, 90)), "rivals": ("Rivals", (240, 95, 85))}

    def __init__(self, state_manager):
        super().__init__(state_manager)

        self.close_button = pygame.Rect(SCREEN_WIDTH - 120, 20, 100, 50)
        # the friendship test panel (ui/screens/bond_test_screen.py); F9 opens it too
        self.bond_test_button = pygame.Rect(SCREEN_WIDTH - 330, 20, 200, 50)

        # Selection is stored as the Character object, not an index, because
        # benching reorders both lists - an index would silently point at a
        # different person after every action.
        self.selected = None

        # Dismiss is destructive and irreversible (the recruit is marked as
        # taken, so they do not reappear in the world), hence a confirm step.
        self.confirm_dismiss = False

        self.message = None
        self.message_timer = 0.0

        # Asher's dismiss-refusal line (see the "dismiss" action
        # handler below) - separate from self.message since it's a longer
        # in-character quote needing its own wrapped, warmer-toned render,
        # not the short green status-toast self.message is built for.
        self.asher_refusal_line = None
        self.asher_refusal_timer = 0.0

        # Which detail tab is showing. BUFFS is deliberately party-wide rather
        # than per-member - Kyle asked for it twice in one session and the
        # second phrasing was the specific one: "a brand new tab that has party
        # buffs in one. So we can click on it and see everyone's buff and
        # duration." A buff block on each member's own page answers "is HIS
        # Fortitude up", which the Details tab already did. The question being
        # asked is "who is MISSING one", and that one can only be answered by
        # putting the whole party on screen at once.
        self.tab = "details"

        # Rebuilt every render so hit-testing always matches what's drawn.
        self.member_rects = []   # [(character, rect), ...]
        self.action_rects = []   # [(action_name, rect), ...]
        self.tab_rects = []      # [(tab_name, rect), ...]

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _party(self):
        return self.state_manager.get_party()

    def _notify(self, text):
        self.message = text
        self.message_timer = 3.0

    def _is_player(self, character):
        party = self._party()
        return party is not None and character is party.player

    def _ensure_selection(self):
        """
        Keep the selection valid. Defaults to the player, and falls back to
        the player if the selected companion was just dismissed.
        """
        party = self._party()
        if party is None:
            self.selected = None
            return
        roster = party.members + party.bench
        if self.selected not in roster:
            self.selected = party.player
            self.confirm_dismiss = False

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def _toggle_row(self, character):
        party = self._party()
        current = getattr(character, "row", FRONT_ROW)
        new_row = BACK_ROW if current == FRONT_ROW else FRONT_ROW
        party.set_row(character, new_row)
        self._notify(f"{character.name} moved to the {new_row} row.")

    def _toggle_bench(self, character):
        party = self._party()
        if character in party.members:
            if party.bench_member(character):
                self._notify(f"{character.name} moved to the bench "
                             f"({int(BENCH_XP_RATIO * 100)}% XP).")
            elif party.bench_full():
                from entities.party import MAX_BENCH
                self._notify(f"The bench is full ({MAX_BENCH}). Activate or dismiss someone first.")
        else:
            if party.activate_member(character):
                self._notify(f"{character.name} joined the active party.")
            else:
                self._notify(f"Active party is full ({MAX_PARTY_SIZE}).")

    def _open_gear(self, character):
        """Open the inventory screen bound to this character. Each
        character owns their own persistent inventory now, but gearing a
        companion still equips FROM the player's bag (per Kyle: keep that
        flow for now) - see InventoryScreen._bag_source for the split."""
        inventory = self.state_manager.states.get(GameState.INVENTORY)
        if inventory is None:
            return
        inventory.set_subject(character, return_state=GameState.PARTY)
        self.state_manager.transition_to(GameState.INVENTORY)

    def _open_talents(self, character):
        talent_screen = self.state_manager.states.get(GameState.TALENTS)
        if talent_screen is None:
            return
        talent_screen.character = character
        talent_screen.return_state = GameState.PARTY

        # Open on the locked tree for companions so they land where they can
        # actually spend, rather than on a greyed-out tree they'll have to
        # click off of.
        locked = getattr(character, "locked_spec", None)
        trees = list(character.talent_trees.keys())
        if locked and locked in character.talent_trees:
            talent_screen.set_current_tree(locked)
        elif trees:
            talent_screen.set_current_tree(trees[0])
        self.state_manager.transition_to(GameState.TALENTS)

    def _open_skills(self, character):
        """Open the skills/hotbar screen bound to this character - same
        set_subject() handoff as _open_gear, but each companion's
        ability_book/hotbar is entirely their own with no player handoff
        involved at all (unlike gear, which still equips from the
        player's bag - see InventoryScreen._bag_source)."""
        skills = self.state_manager.states.get(GameState.SKILLS)
        if skills is None:
            return
        skills.set_subject(character, return_state=GameState.PARTY)
        self.state_manager.transition_to(GameState.SKILLS)

    def _open_background(self, character):
        """Open the 4-tab Before/Adjustment/Now/Looking Forward lore
        screen for this character - same set_subject() handoff pattern
        as gear/talents/skills above."""
        background = self.state_manager.states.get(GameState.BACKGROUND)
        if background is None:
            return
        background.set_subject(character, return_state=GameState.PARTY)
        self.state_manager.transition_to(GameState.BACKGROUND)

    def _open_talk(self, character):
        """Talk to a companion: what they've told you so far, and any reply waiting
        (world/bond_manager.py). Reuses the recruit conversation screen in its talk view."""
        from world.recruit_manager import get_recruit_manager
        recruit = get_recruit_manager().recruits.get(getattr(character, "recruit_id", None))
        if recruit is None:
            return
        self.state_manager.transition_to(GameState.RECRUIT_DIALOG, current_recruit_npc=recruit)

    def _dismiss(self, character):
        """
        Send a companion home. They are NOT deleted - their full state is
        snapshotted and they can be re-hired in their home town at the exact
        level and gear they left with.

        Asher is the one exception (Kyle, 2026-09-09: "we can't
        remove him from the party" / "if we try to remove him, he won't
        let us? 'slightly' pushy - but not too much"): this method simply
        refuses to act on him, same enforcement pattern as his locked gear/
        talents (see entities/character.py's equip_item/unequip_item and
        ui/screens/talent_tree_screen.py's is_tree_locked) - a hard block
        at the real mutation point, not just a hidden/disabled button. The
        actual in-character refusal line is shown earlier, at the point
        the player first clicks Dismiss - see _handle_dismiss_click.
        """
        from world.recruit_manager import get_recruit_manager

        party = self._party()
        if self._is_player(character):
            return
        if getattr(character, "recruit_id", None) == "asher":
            return

        from world.bond_manager import get_bond_manager
        bm = get_bond_manager()
        b = bm.get(getattr(character, "recruit_id", None))
        if b is not None and b.in_party:
            # sent home by you, not leaving on their own: no break, and no hard feelings
            b.in_party = False
            b.last_with_you = bm.deeds
        recruit = get_recruit_manager().dismiss(character)
        if party.remove_member(character):
            if recruit is not None and recruit.has_home():
                self._notify(f"{character.name} departs for {recruit.home_town}.")
            else:
                self._notify(f"{character.name} has left the party.")
            self.selected = party.player
        self.confirm_dismiss = False

    # ------------------------------------------------------------------
    # Input
    # ------------------------------------------------------------------

    def handle_event(self, event):
        # the Party Buffs list scrolls with the wheel (_render_party_buffs)
        if event.type == pygame.MOUSEWHEEL and self.tab == "buffs":
            self.buffs_scroll = max(0, min(int(getattr(self, "_buffs_max_scroll", 0) or 0),
                                           int(getattr(self, "buffs_scroll", 0) or 0) - 40 * event.y))
            return
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_ESCAPE, pygame.K_p):
                self.state_manager.transition_to(GameState.OVERWORLD)
            elif event.key == pygame.K_TAB:
                order = [t for t, _label in self.TABS]
                self.tab = order[(order.index(self.tab) + 1) % len(order)]
                self.confirm_dismiss = False
            return

        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return

        mouse_pos = event.pos

        if self.close_button.collidepoint(mouse_pos):
            self.state_manager.transition_to(GameState.OVERWORLD)
            return

        for name, rect in self.tab_rects:
            if rect.collidepoint(mouse_pos):
                self.tab = name
                self.confirm_dismiss = False
                return

        for character, rect in self.member_rects:
            if rect.collidepoint(mouse_pos):
                if character is not self.selected:
                    self.confirm_dismiss = False
                self.selected = character
                return

        for action, rect in self.action_rects:
            if not rect.collidepoint(mouse_pos):
                continue
            target = self.selected
            if target is None:
                return
            if action in ("up", "down"):
                party = self._party()
                if party.move_member(target, -1 if action == "up" else 1):
                    place = party.members.index(target)
                    self._notify(f"{target.name} is now number {place} of your companions. Group fights take "
                                 f"companions from the top of this list.")
            elif action == "row":
                self._toggle_row(target)
            elif action == "bench":
                self._toggle_bench(target)
            elif action == "role":
                from combat.party_role import next_role, LABEL
                target.party_role = next_role(target)
                self._notify(f"{target.name} is now your {LABEL[target.party_role].lower() if target.party_role != 'dps' else 'DPS'}.")
            elif action == "auto":
                target.auto_battle = not target.auto_battle
                self._notify(f"{target.name} is on Auto-Battle now." if target.auto_battle else f"You're playing {target.name}'s turns now.")
            elif action == "gear":
                self._open_gear(target)
            elif action == "talents":
                self._open_talents(target)
            elif action == "skills":
                self._open_skills(target)
            elif action == "background":
                self._open_background(target)
            elif action == "talk":
                self._open_talk(target)
            elif action == "soul":
                soul = self.state_manager.states.get(GameState.SOUL)
                if soul is not None:
                    soul.start(target, return_state=GameState.PARTY)
                    self.state_manager.transition_to(GameState.SOUL)
            elif action == "dismiss":
                if getattr(target, "recruit_id", None) == "asher":
                    # Kyle: "if we try to remove him, he won't let us? - 'slightly' pushy - but not too much. We still want him likeable." One warm line
                    # and no confirm dialog, with a field of its own because it's too long for a toast.
                    self.asher_refusal_line = (
                        "\"Now hold on, brother.\" Asher doesn't move. "
                        "\"Folks got to stick together out here. "
                        "I'm not going anywhere just yet.\""
                    )
                    self.asher_refusal_timer = 4.5
                    self.confirm_dismiss = False
                elif self.confirm_dismiss:
                    self._dismiss(target)
                else:
                    self.confirm_dismiss = True
            elif action == "cancel":
                self.confirm_dismiss = False
            return

    def update(self, dt):
        self._ensure_selection()
        if self.message_timer > 0:
            self.message_timer -= dt
            if self.message_timer <= 0:
                self.message = None
        if self.asher_refusal_timer > 0:
            self.asher_refusal_timer -= dt
            if self.asher_refusal_timer <= 0:
                self.asher_refusal_line = None

    # ------------------------------------------------------------------
    # Render
    # ------------------------------------------------------------------

    def render(self, screen):
        _bd.fill(screen, "menu_camp", _bd_theme.SCREEN_BG)
        self._ensure_selection()
        party = self._party()

        emblem = _orn("crest", h=44)
        tx = 20
        if emblem is not None:
            small = _orn("crest", w=44, h=44)
            screen.blit(small, (16, 16))
            tx = 68
        self.renderer.draw_text(screen, "Party", (tx, 20),
                                size="large", color=COLOR_GOLD)
        # the friendship test lives in the test menu's Friendship tab now (Kyle, 18 Dec 2026)
        for rect, label in ((self.close_button, "Close"),):
            if kit.seal(screen, pygame.Rect(rect.right - 48, rect.y, 48, 50)):
                continue
            if _plate(screen, "button", rect, edge=16):
                bf = self.renderer._get_font(font_size=16)
                self.renderer.draw_text_shadow(screen, label, (rect.centerx - bf.size(label)[0] // 2,
                                                               rect.centery - bf.get_height() // 2), bf,
                                               color=(240, 230, 205))
            else:
                self.renderer.draw_button(screen, rect, label)

        if party is None:
            self.renderer.draw_text(screen, "No party.", (ROSTER_X, ROSTER_Y))
            return

        self._effect_hits = []          # filled by the Buffs tab, if that is what is showing
        self._render_roster(screen, party)
        self._render_detail(screen, party)

        hint = ("Click somebody to pick them. Melee can't reach the back row while somebody's in front. "
                f"Anybody on the bench earns {int(BENCH_XP_RATIO * 100)}% experience. "
                "Esc or P closes this.")
        self.renderer.draw_text(screen, hint, (20, SCREEN_HEIGHT - 34),
                                font_size=14, color=COLOR_MUTED)

        if self.message:
            self.renderer.draw_text(screen, self.message,
                                    (DETAIL_X, SCREEN_HEIGHT - 70),
                                    color=COLOR_GREEN)

        if self.asher_refusal_line:
            # Warm parchment-gold, not the green status-toast color - this
            # is dialogue, not a system message. Drawn above the hint bar
            # with generous width since it's a full quoted line, not a
            # short status string.
            self._draw_wrapped(screen, self.asher_refusal_line,
                               DETAIL_X, SCREEN_HEIGHT - 110,
                               max_width=SCREEN_WIDTH - DETAIL_X - 40,
                               color=(210, 190, 140))

        # Hover a buff to see what it does. Last, so it is on top of everything.
        mouse = getattr(self, "_mouse_override", None) or pygame.mouse.get_pos()
        for rect, effect, holder in self._effect_hits:
            if rect.collidepoint(mouse):
                from ui.effect_tooltip import draw_effect_tooltip
                draw_effect_tooltip(self.renderer, screen, effect, mouse, holder)
                break

    def _render_roster(self, screen, party):
        self.member_rects = []
        y = ROSTER_Y
        # rows shrink to fit when the bench is full (it holds 4 now: Kyle, 18 Dec 2026), stopping above the hint line
        n = len(party.members) + max(1, len(party.bench))
        room = SCREEN_HEIGHT - 40 - ROSTER_Y - 28 - 14 - 28
        self._row_h = max(44, min(ROW_H, room // max(1, n)))

        self.renderer.draw_text(
            screen, f"Active Party ({len(party.members)}/{MAX_PARTY_SIZE})",
            (ROSTER_X, y), color=COLOR_HEADER)
        y += 28

        for member in party.members:
            y = self._render_member_row(screen, member, y, party, benched=False)

        y += 14
        self.renderer.draw_text(screen, f"Bench ({len(party.bench)}/{MAX_BENCH})",
                                (ROSTER_X, y), color=COLOR_HEADER)
        y += 28

        if not party.bench:
            self.renderer.draw_text(screen, "Nobody benched.", (ROSTER_X + 8, y),
                                    font_size=14, color=COLOR_MUTED)
        for member in party.bench:
            y = self._render_member_row(screen, member, y, party, benched=True)

    def _render_member_row(self, screen, member, y, party, benched):
        row_h = getattr(self, "_row_h", ROW_H)
        compact = row_h < ROW_H
        face_px = min(FACE, row_h - 12)
        rect = pygame.Rect(ROSTER_X, y, ROSTER_W, row_h - 6)
        selected = member is self.selected
        kit.row(screen, rect, selected, rect.collidepoint(pygame.mouse.get_pos()))

        # Portrait slot: the recruit's face, or an empty frame for the hero (no portrait yet).
        frame = pygame.Rect(rect.x + 4, rect.y + (rect.height - face_px) // 2, face_px, face_px)
        self.renderer.draw_rect(screen, frame, (22, 22, 28))
        face = get_recruit_face(getattr(member, "recruit_id", None), face_px)
        if face is None:
            # THE HERO HAS NO PORTRAIT. Kyle, twice: "For player - since we dont have
            # character portaits you can use the class icon", and again on the roster
            # specifically: "for 'active party' this needs to be a class icon for the
            # main character." The first pass only reached the overworld frame, so the
            # party roster still drew an empty black box next to your own name.
            # Companions without art fall back the same way rather than showing a hole.
            from ui.class_portrait import get_class_icon
            face = get_class_icon(getattr(member, "char_class", None), face_px)
        if face is not None:
            if benched:
                face = face.copy()
                face.fill((150, 150, 150, 255), special_flags=pygame.BLEND_RGBA_MULT)
            screen.blit(face, frame)
        self.renderer.draw_rect(screen, frame, COLOR_GOLD if member is party.player else (95, 95, 108), fill=False)
        from combat.party_role import draw_role_icon       # the role badge (Kyle: "a small icon perhaps")
        draw_role_icon(screen, member, pygame.Rect(frame.x - 4, frame.y - 4, 18, 18), dim=benched)
        tx = frame.right + 10

        row_tag = "F" if getattr(member, "row", FRONT_ROW) == FRONT_ROW else "B"
        name_color = COLOR_GOLD if member is party.player else COLOR_WHITE
        if benched:
            name_color = COLOR_MUTED

        # the name in bold, and the row in words on the line under it (it was a "[F]" / "[B]" code before the name)
        label = member.name + ("  (you)" if member is party.player else "")
        self.renderer.draw_text_shadow(screen, label, (tx, rect.y + (2 if compact else 5)),
                                       self.renderer.bold(14 if compact else 15), color=name_color)

        sub = f"Lv {member.level} {member.char_class}  -  {'Front' if row_tag == 'F' else 'Back'} row"
        locked = getattr(member, "locked_spec", None)
        if locked:
            sub += f" - {self._spec_label(member, locked)}"
        sub = self.renderer.truncate(sub, rect.right - 140 - tx, font_size=14)   # stop short of the health bar
        self.renderer.draw_text(screen, sub, (tx, rect.y + (20 if compact else 30)),
                                font_size=13 if compact else 14, color=COLOR_MUTED)

        # HP bar on the right of the row so you can see who came out of the
        # last fight hurt without opening each member individually.
        self.renderer.draw_health_bar(
            screen, (rect.right - 130, rect.y + (rect.height - 14) // 2),
            member.current_health, member.health,
            width=120, height=14, bar_color=COLOR_GREEN)

        self.member_rects.append((member, rect))
        return y + row_h

    @staticmethod
    def _spec_label(member, tree_id):
        """Human-readable spec name for a tree_id, e.g. 'Holy'."""
        tree = member.talent_trees.get(tree_id)
        if tree is not None:
            # spec_name is stored as "Priest Holy"; drop the class prefix.
            return tree.spec_label
        return tree_id.replace("_", " ").title()

    #: Colors for the two effect kinds, matching how buffs/debuffs already
    #: read elsewhere in the UI (green = good for you, red = not).
    _BUFF_COLOR = (150, 205, 150)
    _DEBUFF_COLOR = (215, 120, 120)

    # ------------------------------------------------------------------
    # Stat reading
    # ------------------------------------------------------------------

    @staticmethod
    def _eff(member, stat):
        """A core stat WITH gear on it.

        Character keeps `strength` as the BASE value and `effective_strength`
        as base-plus-gear, and says so in a comment right above the field:
        "this is what UI should display." This screen was reading the base
        one, so a party member whose gear took them from 50 Intellect to 150
        showed 50 here and 150 on their gear page - Kyle, 2 Nov: "their player
        profile only shows 50 until their gear tab is opened."

        Nothing was stale and no recalc was missing. Two fields exist, one is
        correct for display, and the wrong one was being read. Going through
        one accessor means the next panel cannot pick the wrong field.
        """
        val = getattr(member, f"effective_{stat}", None)
        return int(val) if val else int(getattr(member, stat, 0) or 0)

    @staticmethod
    def _num(val, pct=False):
        """Format a stat for display - no 13.22s. See backlog item 7."""
        if pct:
            return f"{round(float(val or 0) * 4) / 4:g}%"
        return f"{int(round(float(val or 0)))}"

    #: Per-school spell power, which the data has always carried separately
    #: and the UI collapsed into one number. Kyle, 2 Nov: "We have + elemental
    #: spell power vs + spell power....yet no way to see differences in
    #: players or party." A caster with 40 generic and 60 shadow is a
    #: different character from one with 100 generic, and until now they read
    #: identically.
    SCHOOLS = (("Fire", "fire_spell_power"), ("Frost", "frost_spell_power"),
               ("Arcane", "arcane_spell_power"), ("Shadow", "shadow_spell_power"),
               ("Nature", "nature_spell_power"), ("Holy", "holy_spell_power"))

    #: The six schools take_damage actually resists against, in the order
    #: get_resistance knows them. Display names only - the lookup goes
    #: through Character.get_resistance so a future school lands here by
    #: adding one row rather than by finding every attribute read.
    RESIST_SCHOOLS = (("Fire", "fire"), ("Frost", "frost"), ("Arcane", "arcane"),
                      ("Shadow", "shadow"), ("Nature", "nature"), ("Holy", "holy"))

    def _render_tabs(self, screen, panel):
        """The tab strip (Renderer.draw_tabs): serif names, the active one gold-underlined (Kyle, 27 Nov 2026: "make
        the tabs look more elegant"). They were grey boxed buttons."""
        if _orn("tab_active") is None:
            self.tab_rects = self.renderer.draw_tabs(screen, self.TABS, self.tab, panel.x + 12, panel.y + 8,
                                                     width=panel.width - 24)
            return panel.y + 8 + 30 + 12
        # plates from the ornate kit (Kyle, 18 Dec 2026: "something more..."more"")
        f = self.renderer._get_font(font_size=16)
        x, y = panel.x + 40, panel.y + 10
        self.tab_rects = []
        for name, label in self.TABS:
            w = f.size(label)[0] + 46
            rect = pygame.Rect(x, y, w, 34)
            on = name == self.tab
            _plate(screen, "tab_active" if on else "tab_inactive", rect)
            self.renderer.draw_text_shadow(screen, label, (rect.centerx - f.size(label)[0] // 2, rect.y + 7), f,
                                           color=(255, 222, 140) if on else (190, 192, 205))
            self.tab_rects.append((name, rect))
            x += w + 4
        pygame.draw.line(screen, (150, 118, 56), (panel.x + 14, y + 34), (panel.right - 14, y + 34), 1)
        return y + 34 + 12

    def _render_detail(self, screen, party):
        self.action_rects = []
        member = self.selected
        if member is None:
            return

        panel = pygame.Rect(DETAIL_X, DETAIL_Y,
                            SCREEN_WIDTH - DETAIL_X - 20, SCREEN_HEIGHT - DETAIL_Y - 60)
        kit.plate(screen, panel, COLOR_PANEL, (80, 80, 90))
        _ornate_frame(screen, panel)

        top = self._render_tabs(screen, panel)

        # ACTION BUTTONS BELONG TO THE MEMBER, NOT TO A TAB.
        #
        # Kyle, 4 Nov 2026: "i can't equip my party members. I need the option
        # to do that." He could - but only from the Details tab. The Stats and
        # Party Buffs tabs (added 2 Nov) each return early, and the button row
        # was drawn after those returns, so action_rects stayed EMPTY and Gear,
        # Talents, Skills, Background, Bench and Dismiss all ceased to exist on
        # two of the three tabs.
        #
        # Stats is the worst possible tab to lose the Gear button on: it is the
        # screen you are reading when you decide what someone needs to equip.
        #
        # Drawn before the tab branches so every tab gets them. They anchor to
        # panel.bottom - 110 regardless of the `y` passed in, so tab content
        # above cannot push them around.
        self._render_actions(screen, member, party, panel, top)

        if self.tab == "buffs":
            self._render_party_buffs(screen, party, panel, top)
            return
        if self.tab == "stats":
            self._render_stats(screen, member, panel, top)
            return
        if self.tab == "relations":
            self._render_relations(screen, member, party, panel, top)
            return

        # THE DETAILS TAB, RESTYLED IN PLACE (Kyle, 18 Dec 2026: "can we make character UIs more...sexy? these feel very
        # old school 90s"). A header card with the portrait framed beside the name, full-width vitals, the attributes
        # as tiles, talent points and gear as chips, and the background in its own card above the buttons.
        x = panel.x + 16
        y = top
        width = panel.width - 32
        btn_top = min((r.top for _a, r in getattr(self, "action_rects", [])), default=panel.bottom - 120)
        is_hero = member is party.player

        # --- header card
        head = pygame.Rect(x, y, width, 146)
        _card(screen, head, (24, 28, 44), (120, 100, 60) if is_hero else (70, 74, 96))
        portrait = get_recruit_portrait(getattr(member, "recruit_id", None), 124)
        if portrait is None:
            from ui.class_portrait import get_class_icon
            portrait = get_class_icon(getattr(member, "char_class", None), 124)
        pf = pygame.Rect(head.x + 11, head.y + 11, 124, 124)
        pygame.draw.rect(screen, (14, 14, 20), pf, border_radius=6)
        if portrait is not None:
            screen.blit(pygame.transform.smoothscale(portrait, pf.size), pf)
        frame_img = _orn("portrait_frame", pf.width + 26, pf.height + 26)
        if frame_img is not None:
            screen.blit(frame_img, (pf.x - 13, pf.y - 13))
        else:
            pygame.draw.rect(screen, COLOR_GOLD if is_hero else (150, 130, 90), pf.inflate(4, 4), 2, border_radius=7)

        tx = pf.right + 18
        ty = head.y + 10
        self.renderer.draw_text(screen, member.name, (tx, ty), size="large", color=COLOR_GOLD)
        ty += 40
        locked = getattr(member, "locked_spec", None)
        spec_text = f"  ·  {self._spec_label(member, locked)}" if locked else ""
        self.renderer.draw_text(screen, f"Level {member.level} {member.char_class}{spec_text}", (tx, ty),
                                font_size=16, color=(225, 220, 205))
        ty += 26
        from world.bond_manager import get_bond_manager, STAGE_NAMES
        bm = get_bond_manager()
        rid = getattr(member, "recruit_id", None)
        if bm.has(rid):
            b = bm.get(rid)
            note = bm.mood_line(rid)
            if bm.talk_moment(rid) is not None:
                note += "  They want a word with you."
            line = self.renderer.truncate(f"{STAGE_NAMES[b.stage_key]}. {note}", head.right - tx - 14,
                                          font_size=14)
            self.renderer.draw_text(screen, line, (tx, ty), font_size=14, color=(150, 205, 160))
        ty = head.bottom - 36
        row = getattr(member, "row", FRONT_ROW)
        chips = [("Active" if member in party.members else "Benched",
                  (60, 110, 70) if member in party.members else (90, 80, 60)),
                 (f"{row.capitalize()} row", (60, 70, 110))]
        cx = tx
        for text, col in chips:
            cx = _chip(self.renderer, screen, text, cx, ty, col) + 8

        # --- vitals
        y = head.bottom + 14
        _bar(self.renderer, screen, pygame.Rect(x, y, width, 22), "Health", member.current_health, member.health,
             (60, 170, 80), (30, 110, 45), icon="icon_health")
        y += 30
        from combat.abilities import get_class_resource, ResourceType
        res = get_class_resource(member.char_class)
        for rtype, label, cur, mx, top_c, bot_c in (
                (ResourceType.MANA, "Mana", member.current_mana, member.mana, (70, 130, 230), (35, 70, 160)),
                (ResourceType.RAGE, "Rage", member.current_rage, member.max_rage, (210, 70, 60), (130, 35, 30)),
                (ResourceType.ENERGY, "Energy", member.current_energy, member.max_energy, (230, 200, 70),
                 (160, 130, 30))):
            if res == rtype and mx:
                _bar(self.renderer, screen, pygame.Rect(x, y, width, 22), label, cur, mx, top_c, bot_c,
                     icon="icon_mana" if label == "Mana" else None)
                y += 30
                break
        y += 8

        # --- attributes, as tiles (with gear: _eff)
        stats = [("Strength", self._eff(member, "strength")), ("Agility", self._eff(member, "agility")),
                 ("Stamina", self._eff(member, "stamina")), ("Intellect", self._eff(member, "intellect")),
                 ("Spirit", self._eff(member, "spirit")), ("Armor", int(getattr(member, "armor", 0) or 0))]
        cols = 6 if width >= 6 * 118 else 3
        tw = (width - (cols - 1) * 8) // cols
        for i, (name, val) in enumerate(stats):
            r = pygame.Rect(x + (i % cols) * (tw + 8), y + (i // cols) * 58, tw, 50)
            _card(screen, r, (28, 32, 48), (120, 96, 52))
            ic = _orn(f"icon_{name.lower()}", h=34)
            tx0 = r.x + 10
            if ic is not None:
                screen.blit(ic, (r.x + 8, r.centery - ic.get_height() // 2))
                tx0 = r.x + 12 + ic.get_width()
            self.renderer.draw_text(screen, name, (tx0, r.y + 5), font_size=13, color=(205, 200, 185))
            self.renderer.draw_text(screen, str(val), (tx0, r.y + 21), font_size=20, color=(250, 240, 215))
        y += ((len(stats) + cols - 1) // cols) * 58 + 4

        # --- talent points and gear, as chips
        points = getattr(member, "talent_points_available", 0)
        equipped = sum(1 for slot in member.equipment.to_dict().values() if slot)
        cx = x
        if points:
            text = f"{points} talent point{'s' if points != 1 else ''} to spend"
            pf_ = self.renderer._get_font(font_size=14)
            pr = pygame.Rect(cx, y - 3, pf_.size(text)[0] + 40, 30)
            if _plate(screen, "pill", pr, edge=14):
                self.renderer.draw_text_shadow(screen, text, (pr.x + 20, pr.y + 6), pf_, color=(255, 240, 200))
                cx = pr.right + 8
            else:
                cx = _chip(self.renderer, screen, text, cx, y, (130, 100, 30)) + 8
        cx = _chip(self.renderer, screen, f"{equipped} item{'s' if equipped != 1 else ''} equipped", cx, y,
                   (55, 60, 80)) + 8
        y += 34

        # --- background, in its own card, as much as fits above the buttons
        backstory = getattr(member, "backstory", "")
        if backstory and btn_top - y > 60:
            card = pygame.Rect(x, y, width, btn_top - y - 12)
            _card(screen, card, (22, 24, 36), (60, 62, 80))
            font = self.renderer._get_font(font_size=14)
            lines = self.renderer.wrap_text(backstory, width - 28, font_size=14)
            fit = max(1, (card.height - 16) // 19)
            if len(lines) > fit:
                lines = lines[:fit]
                lines[-1] = self.renderer.truncate(lines[-1] + " ...", width - 28, font_size=14)
            for i, line in enumerate(lines):
                self.renderer.draw_text(screen, line, (card.x + 14, card.y + 9 + i * 19), font_size=14,
                                        color=(185, 185, 200))
            del font

        # NOTE: _render_actions is deliberately NOT called here any more. It
        # now runs once in _render_detail before the tab branches, so every
        # tab gets the buttons. Calling it again here would append a second
        # copy of every rect to action_rects and draw the row twice.

    def _render_stats(self, screen, member, panel, top):
        """The full stat sheet for one member, gear included.

        Two columns so the whole thing fits without scrolling. Only the spell
        schools the member actually has are listed - printing six zeroes under
        every warrior would bury the two lines that matter for a caster.
        """
        x, y = panel.x + 16, top
        # THREE COLUMNS (Kyle, 28 Nov 2026: "for recruits they don't have a detailed stat sheet... we can't even
        # see hit rating for them or their well fed buffs either"). The third holds hit and what they ate or drank.
        col2 = panel.x + panel.width // 3 + 4
        col3 = panel.x + (2 * panel.width) // 3

        self.renderer.draw_text(screen, f"{member.name}: full stats", (x, y),
                                font_size=15, color=COLOR_GOLD)
        y += 26
        self.renderer.draw_text(screen, "Gear included.", (x, y),
                                font_size=13, color=COLOR_MUTED)
        y += 24
        start = y

        # EVERY ROW CAN BE HOVERED (Kyle, 16 Nov 2026: "we should be able to hover over ALL stats and see what
        # they offer"). Each row remembers its stat; ui/stat_tooltips.py says what it does for this member.
        self.stat_hover_rects = []

        def block(title, rows, cx, cy):
            self.renderer.draw_text(screen, title, (cx, cy), font_size=14,
                                    color=COLOR_HEADER)
            cy += 22
            for row in rows:
                label, value = row[0], row[1]
                stat_id = row[2] if len(row) > 2 else None
                hot = stat_id and pygame.Rect(cx - 4, cy - 2, 210, 20).collidepoint(pygame.mouse.get_pos())
                self.renderer.draw_text(screen, label, (cx, cy), font_size=14,
                                        color=COLOR_GOLD if hot else COLOR_MUTED)
                vw = self.renderer._get_font(font_size=14).size(value)[0]
                self.renderer.draw_text(screen, value,
                                        (cx + 200 - vw, cy), font_size=14)
                if stat_id:
                    self.stat_hover_rects.append((pygame.Rect(cx - 4, cy - 2, 210, 20), stat_id))
                cy += 20
            return cy + 10

        y = block("ATTRIBUTES", [
            ("Strength", self._num(self._eff(member, "strength")), "strength"),
            ("Agility", self._num(self._eff(member, "agility")), "agility"),
            ("Stamina", self._num(self._eff(member, "stamina")), "stamina"),
            ("Intellect", self._num(self._eff(member, "intellect")), "intellect"),
            ("Spirit", self._num(self._eff(member, "spirit")), "spirit"),
            # Armor is the one attribute whose raw number tells you nothing:
            # 723 is excellent at 26 and thin at 60, because the mitigation
            # curve's denominator scales with the attacker's level. Kyle,
            # 7 Nov: "Looks like we need armor % and also resistances."
            # Shown against a same-level attacker, which is what the %
            # actually means and why it moves when you level without the
            # armour number changing.
            ("Armor", self._armor_line(member), "armor"),
        ], x, y)

        y = block("OFFENSE", [
            ("Attack power", self._num(getattr(member, "attack_power", 0)), "attack_power"),
            ("Ranged AP", self._num(getattr(member, "ranged_attack_power", 0)), "ranged_attack_power"),
            ("Spell power", self._num(getattr(member, "spell_power", 0)), "spell_power"),
            ("Healing power", self._num(getattr(member, "healing_power", 0)), "healing_power"),
            ("Crit (phys)", self._num(getattr(member, "crit_chance_physical", 0), pct=True), "crit_chance_physical"),
            ("Crit (spell)", self._num(getattr(member, "crit_chance_spell", 0), pct=True), "crit_chance_spell"),
            ("Haste", self._num(getattr(member, "haste", 0), pct=True), "haste"),
        ], x, y)

        y2 = block("DEFENSE", [
            ("Dodge", self._num(getattr(member, "dodge", 0), pct=True), "dodge"),
            ("Parry", self._num(getattr(member, "parry", 0), pct=True), "parry"),
            ("Block chance", self._num(getattr(member, "block_chance", 0), pct=True), "block_chance"),
            ("Block value", self._num(getattr(member, "block_value", 0)), "block_value"),
            ("Spell pen.", f"{self._num(getattr(member, 'spell_penetration', 0))} / "
                           f"{getattr(member, 'SPELL_PEN_USEFUL_MAX', 30)}", "spell_penetration"),
        ], col2, start)

        # RESISTANCES. Always shown, including the zeroes - a resistance of 0
        # is the answer to "why did that Fire elemental hurt so much", and a
        # block that appears only when you already have some can never give
        # it. Rating and the mitigation it buys side by side, same reasoning
        # as Armor above: the rating alone does not tell you what it does,
        # and the curve moves with level.
        y2 = block("RESISTANCES",
                   [(name, self._resist_line(member, school), f"resist_{school}")
                    for name, school in self.RESIST_SCHOOLS], col2, y2)

        # SPELL POWER BY SCHOOL lives in Spell power's hover now, WoW style (Kyle, 16 Nov 2026: "spellpower by
        # school is weird.... lets do it wow style where you HOVER OVER the spell power and it breaks it down").
        # No "hover any stat" line under it (Kyle, 18 Dec 2026: "bro....")

        y3 = block("HIT  (your level / boss)", self._hit_rows(member), col3, start)
        # what actually comes back each turn, Spirit's share as well, by the names people look for
        regen = []
        if member.mana_per_turn() > 0:
            regen = [("MP5", self._num(member.mana_per_turn()), "mana_per_turn"),
                     ("  while casting", self._num(member.mana_per_turn(casting=True)), "mana_per_turn_casting")]
        y3 = block("REGENERATION", regen + [("HP5", self._num(member.hp5_total()), "hp5")], col3, y3)
        y3 = block("FOOD & ELIXIRS", self._consumable_rows(member) or [("none", "")], col3, y3)
        self._draw_stat_tooltip(screen, member)

    #: The consumable slots a member can have filled, in the order they're listed.
    CONSUMABLE_SLOTS = (("food_buff", "Well fed"), ("drink_buff", "Drink"), ("battle_buff", "Battle elixir"),
                        ("guardian_buff", "Guardian elixir"), ("oil_buff", "Weapon oil"),
                        ("ammo_buff", "Ammo"), ("gadget_buff", "Gadget"))

    @staticmethod
    def _left(secs):
        secs = max(0, int(secs or 0))
        return f"{secs // 60}m" if secs >= 60 else f"{secs}s"

    def _consumable_rows(self, member):
        """('Well fed', 'Spiced Wolf Ribs  14m', 'buff_food_buff') for each filled slot."""
        rows = []
        for attr, label in self.CONSUMABLE_SLOTS:
            buff = getattr(member, attr, None)
            if not buff:
                continue
            item, secs = buff
            rows.append((label, self._left(secs), f"buff_{attr}"))
        return rows

    def _hit_rows(self, member):
        """The player's sheet's hit block, short enough for a column: chance at your level / against a boss."""
        def pair(kind):
            try:
                return (f"{member.hit_chance_vs(kind, gap=0):.1f} / "
                        f"{member.hit_chance_vs(kind, gap=member.BOSS_LEVEL_GAP):.1f}%")
            except Exception:
                return "-"

        def cap(have, top):
            out = f"{have:.1f}% / {top:.0f}%"
            return out + (f" +{have - top:.1f}" if have > top + 1e-9 else "")

        dual = bool(getattr(member, "is_dual_wielding", False))
        ranged = getattr(getattr(member, "equipment", None), "get_ranged_weapon", lambda: None)()
        rows = []
        try:
            rows.append(("Hit rating", cap(member.hit_rating_total,
                                           member.HIT_RATING_CAP if dual else member.ABILITY_HIT_CAP), "hit_rating"))
            rows.append(("Spell hit", cap(member.spell_hit_rating_total, member.SPELL_HIT_CAP), "spell_hit_rating"))
        except Exception:
            pass
        rows += [("Main hand", pair("white"), "hit_main_hand"),
                 ("Off hand", pair("white") if dual else "-", "hit_off_hand"),
                 ("Abilities", pair("ability"), "hit_ability"),
                 ("Spells", pair("spell"), "hit_spell"),
                 ("Ranged", pair("ranged") if ranged else "-", "hit_ranged"),
                 ("Armor pen.", f"{(getattr(member, 'armor_penetration_pct', 0.0) or 0.0) * 100:.0f}%",
                  "armor_penetration")]
        return rows

    def _draw_stat_tooltip(self, screen, member):
        """The hovered stat's card (ui/stat_tooltips.py), kept on the screen."""
        pos = pygame.mouse.get_pos()
        hit = next((sid for r, sid in getattr(self, "stat_hover_rects", []) if r.collidepoint(pos)), None)
        if not hit:
            return
        from ui.stat_tooltips import stat_tooltip
        lines = stat_tooltip(member, hit)
        if not lines:
            return
        colours = {"title": COLOR_GOLD, "body": (215, 215, 220), "good": (120, 210, 130), "dim": COLOR_MUTED}
        w = 340
        wrapped = []
        for text, kind in lines:
            for t in self.renderer.wrap_text(text, w - 20, size="small") or [""]:
                wrapped.append((t, kind))
        h = 14 + 19 * len(wrapped)
        x = min(pos[0] + 18, SCREEN_WIDTH - w - 8)
        y = min(pos[1] + 14, SCREEN_HEIGHT - h - 8)
        box = pygame.Rect(x, y, w, h)
        pygame.draw.rect(screen, (14, 14, 22), box, border_radius=6)                # solid: the numbers behind it were showing through
        pygame.draw.rect(screen, (196, 158, 74), box, 1, border_radius=6)
        for i, (t, kind) in enumerate(wrapped):
            self.renderer.draw_text(screen, t, (x + 10, y + 7 + i * 19), size="small", color=colours.get(kind))

    def _armor_line(self, member):
        """'723  (31.4%)' - the rating and what it currently mitigates."""
        armor = getattr(member, "armor", 0)
        try:
            pct = member.get_physical_reduction_percent()
        except Exception:
            return self._num(armor)
        return f"{self._num(armor)}  ({pct:.1f}%)"

    def _resist_line(self, member, school):
        """Same shape as _armor_line, per school. '0  (0.0%)' is useful."""
        try:
            rating = member.get_resistance(school)
            pct = member.get_resistance_percent(school)
        except Exception:
            return "-"
        return f"{self._num(rating)}  ({pct:.1f}%)"

    def _render_relations(self, screen, member, party, panel, top):
        """How this recruit gets on with you and with the other recruits (Kyle, 27 Nov 2026: "a new tab in party menu
        indicates the recruits relationship with others. (Friends, rivals, best friends etc)"). With the hero
        selected, every pair in the current party instead."""
        try:
            from world.bond_manager import get_bond_manager, STAGE_NAMES, STAGES, THRESHOLDS
            bm = get_bond_manager()
            rm = bm.rel
        except Exception:                                      # noqa: BLE001
            self.renderer.draw_text(screen, "No relationships yet.", (panel.x + 16, top), font_size=15,
                                    color=COLOR_MUTED)
            return
        x, y = panel.x + 16, top + 4
        width = panel.width - 32
        # above the action buttons as they're actually laid out (two or three rows, and the dismiss warning over them):
        # a fixed panel.bottom - 120 ran the list under the buttons (Kyle, 18 Dec 2026)
        bottom = min((r.top for _a, r in getattr(self, "action_rects", [])), default=panel.bottom - 120) - 34
        rid = getattr(member, "recruit_id", None)
        in_party = [getattr(m, "recruit_id", None) for m in party.members if getattr(m, "recruit_id", None)]
        if rid and rm.has(rid):
            self._rel_names = [bm.name_of(r.other(rid)) for r in rm.rels.values() if rid in (r.a, r.b)] + \
                [bm.name_of(o) for o in in_party if o != rid]
        else:
            self._rel_names = [f"{bm.name_of(a)} & {bm.name_of(c)}" for i, a in enumerate(in_party)
                               for c in in_party[i + 1:]]

        # COLUMNS THAT DON'T COLLIDE (Kyle, 27 Nov 2026: "Player relationships visually overlap with allies in the
        # Relationship tab"). The name column was a fixed 210px, so "Adrian Navarro & Tarek Haddad" ran under the
        # state; it's sized to the longest name now (capped, with names cut to fit), the state and bar follow it, and
        # a note that won't fit beside the bar drops under the row.
        name_font = self.renderer._get_font(font_size=15)
        name_w = min(int(width * 0.42), max(140, max((name_font.size(n)[0] for n in self._rel_names), default=0) + 18))
        label_w = max(name_font.size(lbl)[0] for lbl, _c in self.REL_LABELS.values()) + 18

        def fit(text, w):
            while name_font.size(text)[0] > w and len(text) > 4:
                text = text[:-2].rstrip() + "."
            return text

        def row(name, state, affinity, note, yy):
            label, colour = self.REL_LABELS.get(state, (state.title(), COLOR_MUTED))
            self.renderer.draw_text(screen, fit(name, name_w - 12), (x, yy), font_size=15, color=COLOR_WHITE)
            self.renderer.draw_text(screen, label, (x + name_w, yy), font_size=15, color=colour)
            # affinity, -100 to 100, from the middle of the bar
            bx = x + name_w + label_w
            note_w = self.renderer._get_font(font_size=13).size(note)[0] + 12 if note else 0
            bw = max(100, min(260, x + width - bx - note_w))
            under = bool(note) and bx + bw + note_w > x + width
            bar = pygame.Rect(bx, yy + 4, bw, 10)
            pygame.draw.rect(screen, (28, 28, 34), bar)
            mid = bar.centerx
            v = max(-100.0, min(100.0, float(affinity or 0)))
            span = int(abs(v) / 100 * (bw // 2))
            fill = pygame.Rect(mid, bar.y, span, bar.h) if v >= 0 else pygame.Rect(mid - span, bar.y, span, bar.h)
            pygame.draw.rect(screen, colour, fill)
            pygame.draw.line(screen, (90, 90, 100), (mid, bar.y - 2), (mid, bar.bottom + 1))
            pygame.draw.rect(screen, (70, 70, 80), bar, 1)
            if note and under:
                self.renderer.draw_text(screen, note, (x + 14, yy + 19), font_size=13, color=COLOR_MUTED)
                return 42
            if note:
                self.renderer.draw_text(screen, note, (bar.right + 12, yy + 1), font_size=13, color=COLOR_MUTED)
            return 26

        if rid and rid in bm.bonds:
            b = bm.bonds[rid]
            nxt = THRESHOLDS[b.stage + 1] if b.stage + 1 < len(STAGES) else None
            stage = STAGE_NAMES[b.stage_key]
            toward = f"  -  trust {int(b.trust)}/{nxt} to {STAGE_NAMES[STAGES[b.stage + 1]]}" if nxt else ""
            self.renderer.draw_text(screen, f"With you: {stage}{toward}", (x, y), font_size=16, color=COLOR_GOLD)
            y += 28
            # HOW THEY FEEL, AND HOW MUCH LONGER THEY'LL STAY (Kyle, 27 Dec 2026: "we should have how many outtings are left on this page and also their mood")
            word, much = bm.mood_word(rid)
            good = (120, 205, 130) if much >= .65 else (225, 195, 100) if much >= .5 else (230, 130, 90)
            self.renderer.draw_text(screen, "Mood", (x, y), font_size=15, color=COLOR_MUTED)
            bar = pygame.Rect(x + 74, y + 5, 170, 10)
            pygame.draw.rect(screen, (28, 28, 34), bar)
            pygame.draw.rect(screen, good, (bar.x, bar.y, int(bar.w * much), bar.h))
            pygame.draw.rect(screen, (70, 70, 80), bar, 1)
            says = bm.mood_line(rid)
            self.renderer.draw_text(screen, f"{word}. {says}" if says not in ("Doing fine.", "Will head home soon.") else f"{word}.", (bar.right + 14, y), font_size=15, color=good)
            y += 26
            left = bm.outings_left(rid)
            self.renderer.draw_text(screen, "Outings", (x, y), font_size=15, color=COLOR_MUTED)
            self.renderer.draw_text(screen, f"{left} left before a trip home." if left else "They're ready to go home at the next town.", (x + 74, y), font_size=15, color=COLOR_WHITE if left > 1 else (230, 130, 90))
            y += 22
            y = self._draw_wrapped(screen, "A quest handed in is one outing, and so is a dungeon.", x + 74, y, width - 74, color=COLOR_MUTED) + 8
            # WHERE HIS ARC STANDS, as something you'd notice about him, never a meter or a road's name (Kyle, 28 Nov
            # 2026: "I don't want it to be tacky or OMG IM SLIDING"). Nothing shows before the arc's first cracks.
            try:
                note = rm.groups.lately(rid)
            except Exception:                              # noqa: BLE001
                note = None
            if note:
                y = self._draw_wrapped(screen, f"Lately: {note}", x, y, width, color=COLOR_MUTED) + 6
            # a rule between the bond with you and the recruits' own ties, so the two lists never read as one
            pygame.draw.line(screen, (90, 80, 60), (x, y), (x + width, y))
            y += 10
        if rid and rm.has(rid):
            self.renderer.draw_text(screen, f"{member.name} and the others", (x, y), font_size=14, color=COLOR_HEADER)
            y += 24
            others = set(r for r in in_party if r != rid)
            for r in rm.rels.values():
                if rid in (r.a, r.b):
                    others.add(r.other(rid))
            # the party, and the recruits they actually know: strangers they've never met aren't a relationship (Kyle,
            # 18 Dec 2026: "too many relationships")
            def known(o):
                r = rm.rels.get(rm.key(rid, o))
                return o in in_party or (r is not None and (abs(r.affinity) > 0 or r.outings))
            others = [o for o in others if o and rm.has(o) and known(o)]
            # the party first, then the closest and the bitterest before the strangers
            def order(o):
                r = rm.rels.get(rm.key(rid, o))
                return (o not in in_party, -abs(r.affinity) if r else 0, bm.name_of(o))
            others.sort(key=order)
            if not others:
                self.renderer.draw_text(screen, "Hasn't spent time with any other recruit yet.", (x, y),
                                        font_size=14, color=COLOR_MUTED)
            shown = 0
            for o in others:
                if y + 24 > bottom:
                    self.renderer.draw_text(screen, f"... and {len(others) - shown} more", (x, y), font_size=13,
                                            color=COLOR_MUTED)
                    break
                r = rm.rels.get(rm.key(rid, o))
                state = r.state if r else rm.state(rid, o)
                bits = []
                if o in in_party:
                    bits.append("in party")
                if r and r.outings:
                    bits.append(f"{r.outings} outing{'s' if r.outings != 1 else ''} together")
                y += row(bm.name_of(o), state, r.affinity if r else 0, ", ".join(bits), y)
                shown += 1
            return
        # the hero (or anyone without a recruit record): every pair in the party
        self.renderer.draw_text(screen, "How your party gets on", (x, y), font_size=16, color=COLOR_GOLD)
        y += 30
        pairs = [(a, c) for i, a in enumerate(in_party) for c in in_party[i + 1:] if rm.has(a) and rm.has(c)]
        if not pairs:
            self.renderer.draw_text(screen, "Bring two recruits along to see how they get on.", (x, y), font_size=14,
                                    color=COLOR_MUTED)
            return
        for a, c in pairs:
            if y + 24 > bottom:
                break
            r = rm.rels.get(rm.key(a, c))
            state = r.state if r else rm.state(a, c)
            note = f"{r.outings} outing{'s' if r.outings != 1 else ''} together" if r and r.outings else ""
            y += row(f"{bm.name_of(a)} & {bm.name_of(c)}", state, r.affinity if r else 0, note, y)

    def _render_party_buffs(self, screen, party, panel, top):
        """Every member's buffs on one page, so a missing one is visible.

        The Details tab used to show one member's effects and no longer does -
        this replaced it rather than sitting beside it, because two places
        showing one member's buffs is two things to keep in step for no extra
        answer. The question this one can answer and that one could not is who
        has NOT got Fortitude, which needs everyone side by side.

        Durations come in two flavours and both have to read correctly. A
        turn-scoped effect counts down in whole turns; a "raid" scope buff
        (Fortitude, Mark of the Wild) stores wall-clock seconds in
        `real_time_seconds` and ignores `duration` entirely, so printing its
        raw `duration` would be a meaningless number.
        """
        from combat.status_effects import EffectType, is_displayable_buff, lasts_until_logout

        x, y = panel.x + 16, top
        self.renderer.draw_text(screen, "ACTIVE BUFFS - WHOLE PARTY", (x, y),
                                font_size=15, color=COLOR_GOLD)
        y += 26

        everyone = list(getattr(party, "members", []) or [])
        for extra in (getattr(party, "bench", None) or []):
            if extra not in everyone:
                everyone.append(extra)
        if not everyone:
            self.renderer.draw_text(screen, "Nobody in the party.", (x, y),
                                    font_size=14, color=COLOR_MUTED)
            return

        # THE LIST SCROLLS INSIDE ITS BOX, ABOVE THE BUTTONS (Kyle, 16 Nov 2026: the list ran on under the action
        # buttons). The box ends where the first action button starts (_render_actions ran first and laid them out);
        # the mouse wheel moves it (handle_event), and a thin bar on the right says there's more.
        btn_top = min((r.top for _a, r in self.action_rects), default=panel.bottom - 16)
        box = pygame.Rect(panel.x + 8, y, panel.width - 16, max(40, btn_top - 10 - y))
        self._buffs_box = box
        scroll = max(0, int(getattr(self, "buffs_scroll", 0) or 0))
        known = getattr(self, "_buffs_max_scroll", None)
        if known is not None and scroll > known:          # clamp before drawing, from the last frame's height
            scroll = self.buffs_scroll = known
        old_clip = screen.get_clip()
        screen.set_clip(box)
        y = box.y - scroll
        from ui.effect_tooltip import draw_effect_icon
        for member in everyone:
            from combat.form_buff import shown_effects
            effects = shown_effects(member)        # forms and stances first (combat/form_buff.py)
            tag = " (you)" if member is getattr(party, "player", None) else ""
            self.renderer.draw_text(screen, f"{member.name}{tag}", (x, y),
                                    font_size=14, color=COLOR_WHITE)
            eaten = [(getattr(member, attr)[0], attr) for attr, _l in self.CONSUMABLE_SLOTS if getattr(member, attr, None)]
            count = f"{len(effects) + len(eaten)}" if (effects or eaten) else "none"
            cw = self.renderer._get_font(font_size=13).size(count)[0]
            self.renderer.draw_text(screen, count,
                                    (panel.right - 26 - cw, y + 1),
                                    font_size=13, color=COLOR_MUTED)
            y += 20

            # FOOD, DRINK AND ELIXIRS are kept in their own slots, not in active_effects, so a well fed recruit
            # read "no active buffs" here (Kyle, 28 Nov 2026).
            for item, attr in eaten:
                label = getattr(item, "name", attr)
                self.renderer.draw_text(screen, label, (x + 36, y), font_size=13, color=self._BUFF_COLOR)
                remaining = self._left(getattr(member, attr)[1])
                rw = self.renderer._get_font(font_size=13).size(remaining)[0]
                self.renderer.draw_text(screen, remaining, (panel.right - 26 - rw, y),
                                        font_size=13, color=COLOR_MUTED)
                y += 19
            if not effects and eaten:
                y += 8
                continue
            if not effects:
                self.renderer.draw_text(screen, "  no active buffs", (x + 10, y),
                                        font_size=13, color=(120, 120, 130))
                y += 22
                continue

            for effect in effects:
                is_buff = effect.effect_type == EffectType.BUFF
                label = effect.name
                stacks = getattr(effect, "stacks", 1)
                if stacks > 1:
                    label += f" x{stacks}"
                secs = getattr(effect, "real_time_seconds", None)
                if getattr(effect, "is_posture", False):
                    remaining = "active"
                elif lasts_until_logout(secs):
                    remaining = "until you log out"
                elif secs is not None:
                    remaining = (f"{int(secs // 60)}m" if secs >= 60
                                 else f"{max(0, int(secs))}s")
                else:
                    remaining = f"{max(0, int(getattr(effect, 'duration', 0)))}t"
                # The effect's own icon, then its name. The whole row is hoverable: the tooltip
                # (ui/effect_tooltip.py, the same one combat uses) says what it actually does.
                draw_effect_icon(self.renderer, screen, effect,
                                 pygame.Rect(x + 12, y, 16, 16), show_count=False)
                row = pygame.Rect(x + 8, y - 1, panel.right - 26 - (x + 8), 19)
                if box.contains(row):
                    self._effect_hits.append((row, effect, member))
                self.renderer.draw_text(screen, label, (x + 36, y),
                                        font_size=13,
                                        color=self._BUFF_COLOR if is_buff
                                        else self._DEBUFF_COLOR)
                rw = self.renderer._get_font(font_size=13).size(remaining)[0]
                self.renderer.draw_text(screen, remaining,
                                        (panel.right - 26 - rw, y),
                                        font_size=13, color=COLOR_MUTED)
                y += 19
            y += 8
        screen.set_clip(old_clip)
        content = (y + scroll) - box.y
        self._buffs_max_scroll = max(0, content - box.height)
        if scroll > self._buffs_max_scroll:
            self.buffs_scroll = self._buffs_max_scroll
        if self._buffs_max_scroll:
            track = pygame.Rect(box.right - 6, box.y, 4, box.height)
            pygame.draw.rect(screen, (50, 52, 62), track, border_radius=2)
            frac = box.height / max(1, content)
            th = max(18, int(box.height * frac))
            ty = box.y + int((box.height - th) * (min(scroll, self._buffs_max_scroll) / self._buffs_max_scroll))
            pygame.draw.rect(screen, (170, 160, 120), pygame.Rect(track.x, ty, 4, th), border_radius=2)

    def _render_resource(self, screen, member, x, y):
        """Draw the member's class resource bar under their HP."""
        from combat.abilities import get_class_resource, ResourceType

        resource = get_class_resource(member.char_class)
        options = [
            (ResourceType.MANA, "Mana", member.current_mana, member.mana, COLOR_BLUE),
            (ResourceType.RAGE, "Rage", member.current_rage, member.max_rage, COLOR_RED),
            (ResourceType.ENERGY, "Energy", member.current_energy,
             member.max_energy, COLOR_YELLOW),
        ]
        for res_type, label, current, maximum, color in options:
            if resource == res_type and maximum:
                self.renderer.draw_text(
                    screen, f"{label}  {round(current)}/{round(maximum)}", (x, y))
                self.renderer.draw_health_bar(
                    screen, (x + 200, y), current, maximum,
                    width=180, height=16, bar_color=color)
                return y + 28
        return y

    def _draw_wrapped(self, screen, text, x, y, max_width, color=COLOR_WHITE):
        """Naive word wrap - the backstories are a few sentences at most.

        Measures with the SAME 14px font draw_text actually renders with
        below (font_size=14) - previously measured against font_normal
        (20px) while drawing with what silently resolved to font_large
        (40px, since size="small" was never a real recognized value -
        see draw_text/_get_font), so lines were far too long for what
        actually got drawn and ran straight off the panel's edge.
        """
        font = self.renderer._get_font(font_size=14)
        words = text.split()
        line = ""
        for word in words:
            candidate = f"{line} {word}".strip()
            if font.size(candidate)[0] > max_width and line:
                self.renderer.draw_text(screen, line, (x, y), font_size=14, color=color)
                y += 18
                line = word
            else:
                line = candidate
        if line:
            self.renderer.draw_text(screen, line, (x, y), font_size=14, color=color)
            y += 18
        return y

    def _render_actions(self, screen, member, party, panel, y):
        """Action buttons, laid out from the bottom of the detail panel up."""
        is_player = member is party.player
        btn_w, btn_h, gap = 150, 42, 10

        buttons = []
        row = getattr(member, "row", FRONT_ROW)
        buttons.append(("row", "To Back" if row == FRONT_ROW else "To Front"))
        from combat.party_role import role_of, LABEL
        buttons.append(("role", f"Role: {LABEL[role_of(member)]}"))
        # only there once the Menu's own switch is on (combat/autoplay.py)
        from combat import autoplay
        if autoplay.can_have(member, party.player):
            buttons.append(("auto", "Auto-Battle: On" if member.auto_battle else "Auto-Battle: Off"))
        buttons.append(("gear", "Gear"))
        buttons.append(("talents", "Talents"))
        buttons.append(("skills", "Skills"))
        buttons.append(("background", "Background"))
        # the soul's runes (Runecrafting, ui/screens/soul_screen.py)
        buttons.append(("soul", "Soul"))
        from world.bond_manager import get_bond_manager
        if get_bond_manager().has(getattr(member, "recruit_id", None)):
            buttons.append(("talk", "Talk"))
        if not is_player and member in party.members:
            # the order is who comes first into a co-op group fight (Party.move_member)
            at = party.members.index(member)
            if at > 1:
                buttons.append(("up", "Move Up"))
            if at < len(party.members) - 1:
                buttons.append(("down", "Move Down"))
        if not is_player:
            buttons.append(
                ("bench", "Bench" if member in party.members else "Activate"))
            if self.confirm_dismiss:
                buttons.append(("dismiss", "Confirm!"))
                buttons.append(("cancel", "Cancel"))
            else:
                buttons.append(("dismiss", "Dismiss"))

        # a stranger from the dungeon finder is here for the run: you can look, but they look after themselves
        if getattr(member, "finder_guest", None):
            buttons = [b for b in buttons if b[0] not in ("gear", "talents", "skills", "background", "soul", "bench")]

        # start high enough that every row fits in the panel (a ninth button made three rows)
        per_row = max(1, (panel.width - 32 + gap) // (btn_w + gap))
        rows = (len(buttons) + per_row - 1) // per_row
        start_y = max(y + 10, panel.bottom - 8 - rows * (btn_h + gap))
        col_x = panel.x + 16
        cur_x, cur_y = col_x, start_y
        for action, label in buttons:
            if cur_x + btn_w > panel.right - 16:
                cur_x = col_x
                cur_y += btn_h + gap
            rect = pygame.Rect(cur_x, cur_y, btn_w, btn_h)
            color = COLOR_RED if action == "dismiss" and self.confirm_dismiss \
                else COLOR_DARK_GRAY
            if _plate(screen, "button", rect, edge=16):
                if action == "dismiss" and self.confirm_dismiss:
                    tint = pygame.Surface(rect.size, pygame.SRCALPHA)
                    tint.fill((160, 30, 30, 90))
                    screen.blit(tint, rect)
                if rect.collidepoint(getattr(self, "_mouse_override", None) or pygame.mouse.get_pos()):
                    glow = pygame.Surface(rect.size, pygame.SRCALPHA)
                    glow.fill((255, 220, 140, 28))
                    screen.blit(glow, rect)
                bf = self.renderer._get_font(font_size=15)
                self.renderer.draw_text_shadow(screen, label, (rect.centerx - bf.size(label)[0] // 2,
                                                               rect.centery - bf.get_height() // 2), bf,
                                               color=(236, 228, 205))
            else:
                self.renderer.draw_button(screen, rect, label, color=color)
            self.action_rects.append((action, rect))
            cur_x += btn_w + gap

        if self.confirm_dismiss:
            from world.recruit_manager import get_recruit_manager
            recruit = get_recruit_manager().recruits.get(
                getattr(member, "recruit_id", None))
            if recruit is not None and recruit.has_home():
                warning = (f"Dismiss {member.name}? They'll wait in "
                           f"{recruit.home_town} - gear and level kept.")
            else:
                warning = f"Dismiss {member.name}?"
            self.renderer.draw_text(screen, warning,
                                    (col_x, start_y - 26), font_size=14,
                                    color=COLOR_RED)
