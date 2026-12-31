"""
Character sheet screen. Stats, leveling, prestige only - WoW-style split
from equipment per Kyle: this screen used to also embed a full equipment
grid + backpack (merged in from InventoryScreen's slot grid), which made
it and InventoryScreen (the "B: Bags" screen) near-duplicates of each
other. Equipment now lives ONLY in InventoryScreen; this screen's "Gear"
button opens that screen the same way PartyScreen's Gear button already
does (InventoryScreen.set_subject() + transition, return_state brings you
back here instead of the overworld).

The hotbar editor that used to live at the bottom of this screen has been
removed - the Skills screen (GameState.SKILLS) already has a full ability
book + hotbar editor and having two places to do the same thing was the
redundancy called out directly in the mockup notes ("This is not needed!
Since we have the Skills Tab!").
"""
import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT
from config import COLOR_WHITE, COLOR_GOLD, get_exp_needed_for_level, PRESTIGE_LEVEL
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui import backdrops as _bd
from ui import book as _book
from ui import kit
from ui.book import INK, INK_FAINT, INK_GREEN, INK_RED, INK_SOFT


#: AN OPEN BOOK (24 Dec 2026, Kyle: "polishing UI..mostly menu screens to be in line with how nice the spellbook is"): who you
#: are on the left leaf, how you fight on the right, in your class's leather, and ribbons to the other screens about you.
BOOK = pygame.Rect(24, 12, 1106, 696)
RIBBONS = pygame.Rect(BOOK.right - 8, BOOK.y + 34, SCREEN_WIDTH - BOOK.right + 2, 40)


class CharacterSheetScreen(BaseScreen, _book.Leaves):
    """Character sheet: stats, leveling, prestige. Equipment lives in
    InventoryScreen (GameState.INVENTORY) - see module docstring."""

    def __init__(self, state_manager):
        super().__init__(state_manager)

        ribbon = lambda i: RIBBONS.move(0, 50 * i)                              # noqa: E731
        self.gear_button, self.talents_button, self.skills_button = ribbon(0), ribbon(1), ribbon(2)
        # TOTEMS for a Shaman, PETS for a class with pets (Kyle, 30 Nov 2026: "We should have a totem loadout screen
        # and pet screen in our UI. I had literally no idea"; "At least in the character profile").
        self.companion_button = ribbon(3)
        self.close_button = pygame.Rect(SCREEN_WIDTH - 98, SCREEN_HEIGHT - 86, 58, 60)
        self.prestige_button = pygame.Rect(0, 0, 0, 0)      # placed at the foot of the left leaf, once you're eligible
        self._books = {}

        self.core_stat_rects = []      # (stat_name, rect), for the hover tooltip
        #: LOOK ONLY: a co-op friend's characters on this same sheet (ui/coop_view.py). Kyle, 19 Dec 2026: "same
        #: screens, same style...dont reinvent the wheel." Gear opens their Gear screen, Compare their achievements
        #: and collection against yours, and a button for each of their party shows that one's sheet. Nothing here
        #: can change anything: Skills, Talents, Prestige and the loadouts aren't offered.
        self.view_only = False
        self.member_rects = []         # (rect, character) for the look-only party buttons
        #: WHOSE BOOK IT IS: None for the hero, or one of the party (Kyle, 27 Dec 2026: "just give every recruit their own stat book please")
        self.subject, self.back_to = None, GameState.OVERWORLD

    def set_subject(self, character, back_to=GameState.OVERWORLD):
        self.subject = None if character is self.state_manager.player else character
        self.back_to = back_to

    def _who(self):
        """Whoever the book's open at. Somebody who's gone home isn't in it any more."""
        sm = self.state_manager
        if self.view_only or self.subject is None or self.subject not in self._crew():
            return sm.player
        return self.subject

    def _crew(self):
        party = self.state_manager.get_party()
        return [m for m in list(getattr(party, "members", []) or []) + list(getattr(party, "bench", []) or []) if not getattr(m, "_coop_owner", None)]

    def _turn_to(self, way):
        crew = self._crew()
        if len(crew) > 1 and self._who() in crew:
            self.subject = crew[(crew.index(self._who()) + way) % len(crew)]

    def _view_event(self, event):
        sm = self.state_manager
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            sm.transition_to(GameState.OVERWORLD)
        elif event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            pos = event.pos
            if self.close_button.collidepoint(pos):
                sm.transition_to(GameState.OVERWORLD)
            elif self.gear_button.collidepoint(pos):
                inventory = sm.states.get(GameState.INVENTORY)
                if inventory is not None:
                    inventory.set_subject(sm.player, return_state=GameState.CHARACTER_SHEET)
                    sm.transition_to(GameState.INVENTORY)
            elif self.skills_button.collidepoint(pos):
                sm.compare()
            else:
                for rect, member in self.member_rects:
                    if rect.collidepoint(pos):
                        sm.show(member)

    def handle_event(self, event):
        """Handle button clicks and ESC."""
        if self.view_only:
            self._view_event(event)
            return
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.state_manager.transition_to(self.back_to)
                return
            if event.key in (pygame.K_LEFT, pygame.K_UP, pygame.K_RIGHT, pygame.K_DOWN, pygame.K_TAB):
                self._turn_to(-1 if event.key in (pygame.K_LEFT, pygame.K_UP) else 1)
                return

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            player = self._who()
            for rect, member in self.member_rects:
                if rect.collidepoint(mouse_pos):
                    self.subject = member
                    return

            if self.close_button.collidepoint(mouse_pos):
                self.state_manager.transition_to(self.back_to)
                return

            if self.skills_button.collidepoint(mouse_pos):
                self.state_manager.states[GameState.SKILLS].set_subject(player, return_state=GameState.CHARACTER_SHEET)
                self.state_manager.transition_to(GameState.SKILLS)
                return

            if self.talents_button.collidepoint(mouse_pos):
                # Set player and open talents screen
                talent_screen = self.state_manager.states[GameState.TALENTS]
                talent_screen.character = player
                # Default to first tree if available
                if player.talent_trees:
                    locked = getattr(player, "locked_spec", None)
                    first_tree_id = locked if locked in player.talent_trees else list(player.talent_trees.keys())[0]
                    talent_screen.set_current_tree(first_tree_id)
                talent_screen.return_state = GameState.CHARACTER_SHEET
                self.state_manager.transition_to(GameState.TALENTS)
                return

            if self.gear_button.collidepoint(mouse_pos):
                # Same handoff pattern PartyScreen's Gear button uses -
                # set_subject() to the player, return here on Close instead
                # of the overworld default.
                inventory = self.state_manager.states.get(GameState.INVENTORY)
                if inventory is not None:
                    inventory.set_subject(player, return_state=GameState.CHARACTER_SHEET)
                    self.state_manager.transition_to(GameState.INVENTORY)
                return

            if self.companion_button.collidepoint(mouse_pos):
                state = self._companion_state(player)
                if state is not None:
                    screen_ = self.state_manager.states[state]
                    screen_.character = player
                    screen_.return_state = GameState.CHARACTER_SHEET
                    self.state_manager.transition_to(state)
                return

            if self.prestige_button.collidepoint(mouse_pos):
                self.state_manager.states[GameState.CONSTELLATION].open(who=player, back_to=GameState.CHARACTER_SHEET)
                self.state_manager.transition_to(GameState.CONSTELLATION)
                return

    # ------------------------------------------------------------------ drawing
    def _row(self, screen, x, y, wide, name, value, ink=INK, tip=None, size=14):
        """A name, a line of dots, and what it comes to."""
        v = self._pen(screen, value, (x + wide, y), size=size, colour=ink, bold=True, right=True)
        n = self._pen(screen, name, (x, y), size=size, colour=INK_SOFT, wide=max(20, v.x - x - 8))
        for dot in range(n.right + 6, v.x - 5, 6):
            screen.set_at((dot, y + size + 1), INK_FAINT)
            screen.set_at((dot + 1, y + size + 1), INK_FAINT)
        if tip:
            r = pygame.Rect(x - 4, y - 2, wide + 8, size + 7)
            self.core_stat_rects.append((tip, r))
            if r.collidepoint(pygame.mouse.get_pos()):
                self._wash(screen, r, 34)
        return y + size + 6

    def _title(self, screen, x, y, wide, text):
        self._pen(screen, text, (x, y), size=16, bold=True)
        pygame.draw.line(screen, (150, 112, 68), (x, y + 23), (x + wide, y + 23))
        return y + 30

    def _bar(self, screen, x, y, wide, name, now, most, ink):
        self._pen(screen, name, (x, y), size=13, colour=INK_SOFT)
        self._pen(screen, f"{int(now)} / {int(most)}", (x + wide, y), size=13, bold=True, right=True)
        r = pygame.Rect(x, y + 18, wide, 11)
        pygame.draw.rect(screen, (196, 172, 132), r, border_radius=4)
        fill = int(r.width * max(0.0, min(1.0, now / most))) if most else 0
        if fill:
            pygame.draw.rect(screen, ink, (r.x, r.y, fill, r.height), border_radius=4)
        pygame.draw.rect(screen, (110, 74, 40), r, 1, border_radius=4)
        if name in ("Health", "Mana"):
            self.core_stat_rects.append((name.lower(), pygame.Rect(x, y, wide, 32)))
        return y + 36

    def render(self, screen):
        """Draw character sheet."""
        from ui.screens.skills_screen import LEATHER
        player = self._who()
        stats = player.get_stat_sheet()
        desk = _bd.picture("menu_armoury")
        if desk is not None:
            screen.blit(desk, (0, 0))
            dim = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
            dim.fill((8, 6, 6, 80))
            screen.blit(dim, (0, 0))
        else:
            screen.fill((24, 20, 22))
        leather = LEATHER.get(player.char_class, (92, 44, 30))
        book = self._books.get(leather) or self._books.setdefault(leather, _book.Book(BOOK, leather))
        mouse, font = pygame.mouse.get_pos(), self.renderer.bold(14)
        state = None if self.view_only else self._companion_state(player)
        words = [(self.gear_button, "Gear")] + ([(self.skills_button, "Compare")] if self.view_only else
                                                [(self.talents_button, "Talents"), (self.skills_button, "Skills")])
        if state is not None:
            words.append((self.companion_button, "Totems" if state == GameState.TOTEM else "Pets"))
        for r, word in words:
            book.ribbon(screen, r, word, False, font, r.collidepoint(mouse))
        book.draw(screen)
        self.core_stat_rects, self.prestige_button = [], pygame.Rect(0, 0, 0, 0)
        self._who_leaf(screen, book.left, player, stats)
        self._how_leaf(screen, book.right, player, stats)
        if not kit.seal(screen, self.close_button):
            self.renderer.draw_button(screen, self.close_button, "X")
        if not self.view_only:
            self._faces(screen, player, mouse)
        self._draw_stat_tooltip(screen, player, mouse)

    def _faces(self, screen, player, mouse):
        """Everybody who's with you, down the side under the ribbons: a click turns the book to them."""
        from ui.class_portrait import get_class_icon
        from ui.recruit_portrait import get_recruit_face
        crew, self.member_rects = self._crew(), []
        if len(crew) < 2:
            return
        x, y, size = RIBBONS.x + 22, RIBBONS.y + 212, 50
        for k, m in enumerate(crew[:12]):
            r = pygame.Rect(x + (k % 2) * (size + 8), y + (k // 2) * (size + 8), size, size)
            on, hot = m is player, r.collidepoint(mouse)
            pygame.draw.rect(screen, (22, 18, 18), r.inflate(4, 4), border_radius=6)
            face = get_recruit_face(getattr(m, "recruit_id", None), size) or get_class_icon(m.char_class, size)
            if face is not None:
                face = pygame.transform.smoothscale(face, (size, size))
                face.set_alpha(255 if on or hot else 150)
                screen.blit(face, r)
            pygame.draw.rect(screen, (232, 196, 112) if on else (190, 160, 110) if hot else (92, 72, 52), r.inflate(4, 4), 2, border_radius=6)
            self.member_rects.append((r, m))
        name = next((m.name for r, m in self.member_rects if r.collidepoint(mouse)), None)
        if name:
            w = self.renderer.bold(14).size(name)[0] + 16
            at = pygame.Rect(max(4, min(mouse[0] - w, SCREEN_WIDTH - w - 6)), mouse[1] - 30, w, 24)
            pygame.draw.rect(screen, (24, 20, 22), at, border_radius=5)
            pygame.draw.rect(screen, (150, 120, 76), at, 1, border_radius=5)
            self.renderer.draw_text_shadow(screen, name, (at.x + 8, at.y + 4), self.renderer.bold(14), color=(244, 230, 196))

    def _who_leaf(self, screen, L, player, stats):
        shown = stats["name"]
        if not self.view_only and player is self.state_manager.player:
            try:                                                # a Collection title is the leader's alone
                from world.travel_manager import get_travel_manager
                from world.collection import titled_name
                shown = titled_name(shown, get_travel_manager().active_title)
            except Exception:                                   # noqa: BLE001
                pass
        size = next((n for n in (24, 21, 18, 16) if self.renderer.bold(n).size(shown)[0] <= L.width - 8), 14)
        self._pen(screen, shown, (L.x, L.y - 3), size=size, bold=True, wide=L.width)
        said = f"Level {stats['level']} {stats['class']}" + (f", prestige {stats['prestige']}" if stats["prestige"] else "")
        _book.rule(screen, L.x, L.right, L.y + 32)
        self._pen(screen, said, (L.x + 2, L.y + 40), size=15, colour=INK_SOFT)
        worn = sum(1 for thing in player.equipment.to_dict().values() if thing)
        self._pen(screen, f"{worn} of 17 pieces worn", (L.right - 2, L.y + 41), size=13, colour=INK_FAINT, right=True)
        y = L.y + 68
        if player.level < PRESTIGE_LEVEL:
            y = self._bar(screen, L.x + 2, y, L.width - 4, "Experience", stats["experience"], get_exp_needed_for_level(stats["level"]), (122, 72, 150))
        half = (L.width - 28) // 2
        x2 = L.x + half + 28
        d = stats["defense"]
        self._bar(screen, L.x + 2, y, half, "Health", d["health"], d["health_max"], (64, 124, 52))
        from combat.abilities import get_class_resource, ResourceType
        kind = get_class_resource(player.char_class)
        if kind == ResourceType.MANA:
            self._bar(screen, x2, y, half, "Mana", d["mana"], d["mana_max"], (40, 84, 160))
        elif kind == ResourceType.RAGE:
            self._bar(screen, x2, y, half, "Rage", player.display_rage, round(player.max_rage), (164, 36, 30))
        elif kind == ResourceType.FORCE:
            self._bar(screen, x2, y, half, "Force", player.display_rage, round(player.max_rage), (176, 108, 36))
        elif kind == ResourceType.ENERGY:
            self._bar(screen, x2, y, half, "Energy", player.display_energy, round(player.max_energy), (176, 134, 20))
        y += 48
        # --- what you're made of, and what keeps you standing. Hovering a stat says what it feeds.
        a = self._title(screen, L.x + 2, y, half, "Core stats")
        for name, value in stats["core_stats"].items():
            more = round(value) - round(stats["base_stats"][name])
            why = " gear" if player.equipment.get_total_stat_bonuses().get(name, 0) > 0 else ""       # a race or a talent can add to it as well
            a = self._row(screen, L.x + 2, a, half, name.capitalize(), f"{round(value)}" + (f"  (+{more}{why})" if more > 0 else ""),
                          INK_GREEN if more > 0 else INK, tip=name)
        b = self._title(screen, x2, y, half, "Defense")
        derived = stats["derived_stats"]
        for name, value, tip in (("Armor", f"{d['armor']}", "armor"), ("  takes off weapon blows", f"{player.get_physical_reduction_percent():.1f}%", "armor"),
                                 ("Magic Resistance", f"{d['magic_resistance']}", "magic_resistance"), ("  takes off spells", f"{player.get_magic_reduction_percent():.1f}%", "magic_resistance"),
                                 ("Dodge", derived["dodge"], "dodge"), ("Block", derived["block"], "block"), ("Parry", derived["parry"], "parry")):
            b = self._row(screen, x2, b, half, name, value, tip=tip)
        from combat import force as _force
        if _force.shown(player):                               # a Legionnaire tank's (a friend of Kyle's, 31 Dec 2026: "Retaliation damage I don't see on anything")
            b = self._row(screen, x2, b, half, "Retaliation", f"{_force.shown(player):,}", tip="retaliation")
        # MP5 AND HP5, by the names people look for (a friend of Kyle's, 22 Dec 2026: "I tried to find a stat for mp5 and hp5
        # but couldn't locate them")
        a = self._title(screen, L.x + 2, a + 12, half, "Regeneration")
        if player.mana_per_turn() > 0:
            a = self._row(screen, L.x + 2, a, half, "MP5 (mana a turn)", f"{round(player.mana_per_turn())}", tip="mana_per_turn")
            a = self._row(screen, L.x + 2, a, half, "  while casting", f"{round(player.mana_per_turn(casting=True))}", tip="mana_per_turn")
        a = self._row(screen, L.x + 2, a, half, "HP5 (health a turn)", f"{round(player.hp5_total())}", tip="hp5")
        y = max(a, b) + 10
        if self.view_only:
            self._their_party(screen, L, y)
        else:
            y = self._render_can_equip(screen, player, L.x + 2, y, L.width - 4, L.bottom - 52)
            from world import constellation as _sky
            self.prestige_button = pygame.Rect(L.right - 170, L.bottom - 36, 168, 36)
            n = _sky.left(player)
            said = f"{n} point{'s' if n != 1 else ''} to spend in the sky" if n > 0 else f"Prestige {player.prestige_level}" if player.prestige_level else "The stars you'll light one day"
            self._pen(screen, said, (L.x + 2, L.bottom - 28), size=13, colour=INK_GREEN if n > 0 else INK_SOFT)
            self.renderer.draw_button(screen, self.prestige_button, "Constellation", color=(70, 90, 130))

    def _how_leaf(self, screen, R, player, stats):
        from combat.status_effects import DamageSchool
        from entities.monster import expertise_of
        derived = stats["derived_stats"]
        emblem = _book.art("class_" + str(player.char_class).lower().replace(" ", "_"))
        if emblem is not None:
            emblem.set_alpha(26)
            screen.blit(emblem, emblem.get_rect(center=(R.centerx, R.centery + 60)))
        self._pen(screen, "Combat", (R.x, R.y - 2), size=22, bold=True)
        _book.rule(screen, R.x, R.right, R.y + 32)
        half = (R.width - 28) // 2
        x, x2, y = R.x + 2, R.x + half + 28, R.y + 46
        a = self._title(screen, x, y, half, "Power")
        for name, key in (("Attack Power", "attack_power"), ("Spell Power", "spell_power"), ("Ranged Power", "ranged_attack_power"),
                          ("Healing Power", "healing_power"), ("Crit (Phys)", "crit_physical"), ("Crit (Spell)", "crit_spell"), ("Haste", "haste")):
            a = self._row(screen, x, a, half, name, derived[key], tip={"crit_physical": "crit_chance_physical", "crit_spell": "crit_chance_spell"}.get(key, key))
        b = self._title(screen, x2, y, half, "Resistances")
        for school, name in ((DamageSchool.FIRE, "Fire"), (DamageSchool.FROST, "Frost"), (DamageSchool.NATURE, "Nature"),
                             (DamageSchool.SHADOW, "Shadow"), (DamageSchool.ARCANE, "Arcane"), (DamageSchool.HOLY, "Holy")):
            value, pct = player.get_resistance(school), player.get_resistance_percent(school)
            # below nothing it's a vulnerability, and it has to read as one (Kyle, 6 Nov)
            b = self._row(screen, x2, b, half, name, f"{value}  (takes {-pct:.0f}% more)" if pct < 0 else f"{value}  ({pct:.1f}%)",
                          INK_RED if pct < 0 else INK, tip=f"resist_{name.lower()}")
        # HIT: Hit and Spell Hit against their caps, then every chance at your level and against a boss three levels up (Kyle,
        # 15 Nov 2026). The off hand's is the white swing's, the only attack that pays for the second weapon.
        y = self._title(screen, x, max(a, b) + 12, R.width - 4, "Landing a blow")
        rows = (("Hit", derived["hit_rating"], "hit_rating"), ("Spell Hit", derived["spell_hit_rating"], "spell_hit_rating"), ("Main Hand", derived["hit_main_hand"], "hit_main_hand"),
                ("Off Hand", derived["hit_off_hand"], "hit_off_hand"), ("Abilities", derived["hit_ability"], "hit_ability"), ("Spells", derived["hit_spell"], "hit_spell"),
                ("Ranged", derived["hit_ranged"], "hit_ranged"), ("Spell Penetration", derived["spell_penetration"], "spell_penetration"),
                ("Armor Penetration", derived["armor_penetration"], "armor_penetration"),
                # EXPERTISE (Kyle, 1 Dec 2026): each point takes a percent off what a monster dodges and parries, the sum combat uses
                ("Expertise", f"{expertise_of(player):g} (-{expertise_of(player):g}% enemy dodge and parry)", "expertise"))
        for name, value, tip in rows:
            y = self._row(screen, x, y, R.width - 4, name, value, tip=tip)

    def _render_can_equip(self, screen, player, x, y, wide, bottom):
        """What this class can wear and hold, and what it can't (23 Dec 2026, a player: "a listing somewhere in the character sheet that
        lists what they can/can't equip"). Asked of entities/proficiency.py, the same rules the Gear screen turns things away by."""
        from entities.proficiency import equip_lists
        can, cannot, notes = equip_lists(player)
        y = self._title(screen, x, y, wide, "What you can wear and hold")
        lines = [(f"{label}: {', '.join(names)}", INK_GREEN) for label, names in can if names]
        lines += [(f"Not {', '.join(names)}", INK_RED) for _label, names in cannot if names]
        lines += [(note, INK_FAINT) for note in notes]
        for size, step in ((13, 17), (12, 15), (11, 14)):
            laid = [(t, ink) for text, ink in lines for t in self.renderer.wrap_text(text, wide, font_size=size)]
            if y + step * len(laid) <= bottom:
                break
        for text, ink in laid:
            if y + step > bottom + 4:
                break
            self._pen(screen, text, (x, y), size=size, colour=ink)
            y += step
        return y

    def _their_party(self, screen, L, y):
        """The look-only sheet: a friend's whole party, a button each, the one on show marked."""
        sm = self.state_manager
        members = list(getattr(sm.get_party(), "members", []) or [])
        self.member_rects = []
        if len(members) < 2:
            return
        y = self._title(screen, L.x + 2, y, L.width - 4, f"{members[0].name}'s party")
        for m in members:
            r = pygame.Rect(L.x + 2, y, L.width - 4, 30)
            self._wash(screen, r, 70 if m is sm.player else 44 if r.collidepoint(pygame.mouse.get_pos()) else 20, m is sm.player)
            self._pen(screen, f"{m.name}, level {m.level}", (r.x + 10, r.y + 5), size=15, bold=True, wide=r.width - 20)
            self.member_rects.append((r, m))
            y += 34

    @staticmethod
    def _companion_state(player):
        """GameState.TOTEM for a Shaman, GameState.PET for a class with pets, or None."""
        from core.class_names import class_key
        if player is None:
            return None
        if class_key(player.char_class) == "shaman":
            return GameState.TOTEM
        from ui.screens.pet_screen import PetScreen
        if PetScreen._pet_type_for_class(None, player.char_class) or PetScreen.own_summons(player):
            return GameState.PET     # a recruit's own animal counts too (Taras's Kashtan, Rhys's Tegan)
        return None

    def _draw_stat_tooltip(self, screen, player, mouse_pos):
        """Explain what a hovered core stat actually does for this character."""
        hovered = None
        for stat_name, rect in self.core_stat_rects:
            if rect.collidepoint(mouse_pos):
                hovered = stat_name
                break
        if not hovered:
            return

        # EVERY ROW HAS ONE (Kyle, 27 Dec 2026: "why do only some of these have hover over effects to show what each stat gives? like i have 15 sp, how?").
        # What it does, and then what gives it, measured (ui/stat_tooltips.py), the same as the Party screen says.
        from ui.stat_tooltips import stat_tooltip
        lines = [t for t, _kind in stat_tooltip(player, hovered)]
        if lines:
            self._draw_tooltip_lines(screen, lines, mouse_pos)

    def _draw_tooltip_lines(self, screen, lines, mouse_pos):
        """A title and what's under it, in a box by the mouse."""
        import textwrap
        lines = lines[:1] + [w for t in lines[1:] for w in (textwrap.wrap(t, 44, subsequent_indent=" " * (len(t) - len(t.lstrip()))) or [""])]
        box_w = 320
        box_h = 20 * len(lines) + 16
        x = min(mouse_pos[0] + 16, SCREEN_WIDTH - box_w - 10)
        y = min(mouse_pos[1] + 16, SCREEN_HEIGHT - box_h - 10)
        rect = pygame.Rect(x, y, box_w, box_h)

        self.renderer.draw_rect(screen, rect, (15, 15, 20))
        self.renderer.draw_rect(screen, rect, COLOR_GOLD, fill=False)

        ty = y + 8
        for i, line in enumerate(lines):
            self.renderer.draw_text(screen, line, (x + 10, ty),
                                    color=COLOR_GOLD if i == 0 else COLOR_WHITE)
            ty += 20
