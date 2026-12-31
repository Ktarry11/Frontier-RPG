"""
The spellbook: an open book (ui/book.py) with the bars under it.

Kyle, 23 Dec 2026: "I want skill spellbook to actually look like a spellbook. Also option to see all spell ranks."

The left leaf is the page of spells, two columns of seven, with a ribbon down the side for each kind (All, Core, Class and
a ribbon a talent tree). The right leaf is the spell you've picked: what it does, and every rank of it, the ones you know in
ink and the ones to come in faded ink with the level and what a trainer asks. Two boxes at the foot of the left leaf:

    Every rank          each rank you know is an entry of its own, the way the old spellbooks had it
    Not learned yet     the spells you haven't got to, faded, with the level they come at

A spell goes on a bar by dragging it there, or by picking it and then the slot. A right-click empties a slot.

It has a **subject**, the character whose book it is: the player, or a companion the Party screen pointed it at
(set_subject). Every character has their own ability_book, hotbar and consumables, so nothing routes back to the player.
"""
import time

import pygame
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui.renderer import Renderer
from entities.consumable import Consumable
from config import SCREEN_WIDTH, SCREEN_HEIGHT
from ui import backdrops as _bd
from ui import book as _book
from combat.lower_rank import LowerRank, slot_id, split
from ui.book import INK, INK_SOFT, INK_FAINT, INK_BLUE, INK_RED, INK_GREEN

#: the boards' leather, by class: the colour the class already wears
LEATHER = {"Mage": (44, 58, 104), "Warlock": (66, 40, 92), "Priest": (118, 104, 84), "Paladin": (132, 88, 44), "Druid": (62, 78, 36),
           "Shaman": (30, 74, 92), "Hunter": (70, 72, 34), "Rogue": (54, 46, 40), "Warrior": (104, 44, 28), "Necromancer": (40, 62, 46),
           "Pyromancer": (122, 44, 20), "Cultist": (74, 28, 66), "Starcaller": (36, 42, 96), "Sun Cleric": (142, 96, 34),
           "Tinker": (92, 68, 40), "Runemaster": (54, 52, 98), "Stormbringer": (34, 66, 104), "Bloodmage": (104, 20, 26),
           "Tideweaver": (20, 78, 92), "Venomancer": (48, 84, 34), "Reaper": (42, 40, 52), "Chronomancer": (98, 84, 48),
           "Primalist": (74, 62, 34), "Barbarian": (100, 54, 32), "Witch Doctor": (78, 48, 84), "Felsworn": (58, 88, 28),
           "Knight of Xoroth": (108, 30, 18), "Templar": (112, 92, 58), "Witch Hunter": (58, 34, 34), "Ranger": (52, 74, 44), "Guardian": (72, 76, 88), "Legionnaire": (96, 66, 36)}


def draw_rank_badge(screen, font, rank, rect):
    """R3 in the corner of a slot that's held at a lower rank, here and in a fight."""
    t, sh = font.render(f"R{rank}", True, (190, 232, 255)), font.render(f"R{rank}", True, (0, 0, 0))
    x, y = rect.x + 4, rect.bottom - t.get_height() - 2
    for dx, dy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        screen.blit(sh, (x + dx, y + dy))
    screen.blit(t, (x, y))


class SkillsScreen(BaseScreen):
    """The spellbook, and the bars it fills."""

    BOOK = pygame.Rect(18, 8, 1106, 546)
    COLS, ROWS = 2, 7
    CELL_H, ICON = 56, 42
    SLOT, PITCH = 44, 48
    BAR_X, BAR_Y = 92, 566
    EXTRA_X = 636
    TURN = 0.22

    def __init__(self, state_manager, icon_ui_helper=None):
        super().__init__(state_manager)
        self.game_state_manager = state_manager
        self.renderer = Renderer()
        self.icon_ui_helper = icon_ui_helper
        self.subject = None
        self.return_state = GameState.CHARACTER_SHEET
        self.mouse_pos = (0, 0)
        self.active_tab = "all"             # opens on everything: Core is two entries for most people
        self.page = 0
        self.every_rank = False             # each rank you know as an entry of its own
        self.unlearned = False              # the spells still to come
        self.selected_ability = None
        self.shown_rank = None              # the rank the right leaf is open at, None for the one you cast
        self.hovered_ability = None
        self._tab_rects, self._item_rects, self._passive_rows, self._rank_rects = [], [], [], []
        self._boxes, self._arrows = {}, {}
        self._title_rect = None
        self._drag = None                   # (ability id or Consumable, where the button went down)
        self._turning = None                # (started, forward)
        self._rank_top = 0
        self._facts = {}
        self._books = {}

    def set_subject(self, character, return_state=None):
        """Point the book at a character (the Party screen uses this)."""
        self.subject = character
        self.selected_ability = self.shown_rank = self._drag = None
        self.active_tab, self.page = "all", 0
        if return_state is not None:
            self.return_state = return_state

    @property
    def scroll_offset(self):
        return self.page

    @scroll_offset.setter
    def scroll_offset(self, value):
        self.page = max(0, int(value))

    #: The class's own shared spells, no one spec's. The same word tools/rebuild_spellbook_tabs.py writes.
    CLASS_TAB = "class"

    def _get_subject(self):
        """The character whose abilities/hotbar are being edited - the
        player unless PartyScreen pointed this at a companion."""
        return self.subject or self.game_state_manager.player
    
    def _learned_abilities(self, player):
        """Only abilities the character has actually reached the level
        requirement for.

        This screen previously listed ability_book.get_all_abilities(), which
        includes every ability in the class kit regardless of level - so a
        level 1 character saw (and could slot) their level 30 and level 38
        abilities. Character.get_learned_abilities() is the same filter the
        hotbar autofill uses, so the two can't disagree.
        """
        if hasattr(player, "get_learned_abilities"):
            return player.get_learned_abilities()
        return player.ability_book.get_all_abilities()

    def _resolve_ability_tab(self, player, ability, unlock_map):
        """Real tab this ability belongs in for the spellbook - per Kyle:
        every combat spell belongs to its real tree identity, not a
        generic bucket. Resolution order, all from real data:
          1. requires_talent abilities: unlock_map (built once per
             render from the subject's actual talent_trees - each tree
             node's real "unlock_ability" key, the same field the talent
             screen itself uses to grant the ability) tells us exactly
             which tree unlocked this ability_id.
          2. spellbook_tree_map.get_owning_tree(): the real per-class
             school-to-tree table for baseline schooled spells (Frostbolt
             -> Frost even though every Mage starts with it).
          3. "core": no tree owns it - a genuine passive/profession/
             racial (Kyle's real definition of Core), or a physical
             ability with no single confirmed tree owner (e.g. Rupture -
             see spellbook_tree_map.PHYSICAL_TREE_OVERRIDES' comment).
        Returns a tree_id string, or "core".
        """
        if getattr(ability, "borrowed_from", None):               # lent by another class (world/constellation.py)
            return "borrowed"
        if getattr(ability, "requires_talent", False):
            tree_id = unlock_map.get(ability.ability_id)
            if tree_id:
                return tree_id

        from ui.spellbook_tree_map import get_owning_tree
        tree_id = get_owning_tree(player.char_class, ability)
        if tree_id:
            return tree_id

        # Nothing owns it. That used to mean Core, which is how Core filled
        # up with real combat spells - and for the nine vanilla-derived
        # classes it still would, since they never consult
        # spellbook_tabs_coa.json at all (a Warrior's Shield Block has no
        # elemental school to place it by). Core is now universals only, so
        # the honest home for an unowned CLASS ability is the class tab.
        return "core" if self._is_universal(ability) else self.CLASS_TAB

    #: Abilities every character has regardless of class or spec. These are
    #: the only things Core holds. Racial skills join them when they exist.
    UNIVERSAL_SUFFIXES = ("_attack", "_shoot", "_wand")

    #: Personal kits and racials belong in Core and need no tab of their own.
    #: Core is "things you have regardless of class or spec" - the basic
    #: attack, Shoot, Wand - and a personal kit is exactly that for the person
    #: who has it. data/npcs/personal_kits.json says so itself: "These live in
    #: the spellbook's CORE tab... independent of class and spec."
    UNIVERSAL_PREFIXES = ("universal_", "personal_", "racial_")

    def _is_universal(self, ability):
        ability_id = getattr(ability, "ability_id", "") or ""
        return (ability_id.startswith(self.UNIVERSAL_PREFIXES)
                or ability_id.endswith(self.UNIVERSAL_SUFFIXES)
                or bool(getattr(ability, "is_racial", False)))

    def _build_tabs(self, player):
        """Real {tab_key: [abilities]} grouping for the subject's whole
        learned kit, plus an ordered list of (tab_key, display_label)
        pairs for the tab bar itself. "core" is always first; remaining
        tabs are the subject's real talent trees, in the order
        talent_trees.values() naturally gives (insertion order from
        TalentManager - matches the same order the talent screen itself
        lists a class's trees in, so tab order and talent-tree order
        stay consistent for the player).
        """
        # unlock_map: ability_id -> tree_id, built from every tree's
        # real node data. A node's "unlock_ability" field IS the
        # authoritative link (same field Character._sync_talent_unlocked_
        # abilities already reads to grant the ability in the first
        # place) - not inferred, not guessed.
        unlock_map = {}
        for tree_id, tree in getattr(player, "talent_trees", {}).items():
            for node in tree.nodes.values():
                unlock_id = node.effects.get("unlock_ability") if node.effects else None
                if unlock_id:
                    unlock_map[unlock_id] = tree_id

        # Core holds ONLY universals - the basic attack, Shoot, Wand, and
        # racials when they exist. Kyle, 6 Nov: "core should ONLY be stuff
        # like auto attack, wand, shoot, eventually things like racial
        # skills etc." Everything else that no spec owns goes in the class
        # tab, which is CoA's own shared Class tree (classTab 87) under our
        # name for it. Folding that into Core is what filled Core with real
        # combat spells - Chastise, Ram, Pulverize, Advance.
        #
        # It is labelled "Class", not the class's own name. Naming it
        # "Barbarian" tripped qa_class_name_lookups' rule that no tab label
        # may repeat the class name - the rule that turns "Mage Fire" into
        # "Fire" - and the rule is right: the spellbook already belongs to
        # one character, so the class name on a tab is noise. "Class" is
        # also what CoA itself calls that tree.
        # ALL comes first. With four or five tabs, finding one ability meant
        # clicking through every tab guessing which tree owns it, and a Core
        # tab holding two entries while the kit is thirty reads as a bug. One
        # list that holds everything is what a player actually wants to open.
        groups = {"all": [], "core": [], self.CLASS_TAB: []}
        tab_order = [("all", "All"), ("core", "Core"), (self.CLASS_TAB, "Class")]
        seen_trees = set()

        for ability in self._learned_abilities(player):
            tab_key = self._resolve_ability_tab(player, ability, unlock_map)
            if tab_key not in groups:
                groups[tab_key] = []
                tree = player.talent_trees.get(tab_key)
                label = tree.spec_label if tree else {"borrowed": "Borrowed"}.get(tab_key, tab_key)
                # Trim the redundant class-name prefix real spec_name
                # values carry ("Mage Fire" -> "Fire") since the tab bar
                # already lives inside this specific character's
                # spellbook - repeating "Mage" on every tab is noise a
                # real WoW spellbook doesn't have either (its tabs just
                # say "Fire", "Frost", "Arcane").
                from core.class_names import strip_class_prefix
                label = strip_class_prefix(label, player.char_class)
                tab_order.append((tab_key, label))
                seen_trees.add(tab_key)
            groups[tab_key].append(ability)
            groups["all"].append(ability)

        # A tab with nothing in it is noise - a level-1 character may
        # have no class abilities yet. Core always shows (it has the basic
        # attack); the class tab only shows once it has content.
        if not groups[self.CLASS_TAB]:
            del groups[self.CLASS_TAB]
            tab_order = [t for t in tab_order if t[0] != self.CLASS_TAB]

        return groups, tab_order

    def _visible_abilities(self, player):
        """The abilities under the open ribbon."""
        groups, _ = self._build_tabs(player)
        return groups.get(self.active_tab, [])

    # ------------------------------------------------------------------ what's on the pages
    def _to_come(self, player, order):
        """The spells of this ribbon the character hasn't got yet, soonest first."""
        have = {id(a) for a in self._learned_abilities(player)}
        unlock = {}
        for tree_id, tree in getattr(player, "talent_trees", {}).items():
            for node in tree.nodes.values():
                aid = node.effects.get("unlock_ability") if node.effects else None
                if aid:
                    unlock[aid] = tree_id
        out = []
        for a in player.ability_book.get_all_abilities():
            if id(a) in have or not getattr(a, "spec_ok", True) or not a.ranks:
                continue
            if self.active_tab == "all" or self._resolve_ability_tab(player, a, unlock) == self.active_tab:
                out.append(a)
        return sorted(out, key=lambda a: (bool(getattr(a, "requires_talent", False)), a.ranks[0].get("level_req", 1), a.name))

    def _entries(self, player):
        """Everything under the open ribbon, in order: ("spell", ability, rank or None), ("passive", (name, source, lines),
        None), ("item", consumable, None), ("later", ability, None)."""
        out = []
        for a in self._visible_abilities(player):
            if self.every_rank and len(a.ranks) > 1:
                out += [("spell", a, i) for i in range(a.current_rank_index + 1)]
            else:
                out.append(("spell", a, None))
        if self.active_tab == "core":
            # what they always have from who they are, and what's in their own pockets: Core and nowhere else
            from world.personal_kits import passive_entries_for
            out += [("passive", e, None) for e in passive_entries_for(player)]
            # a recruit can keep the party's things on their bar too: they're all in the hero's bags (31 Dec 2026)
            hero = self.game_state_manager.player
            shared = hero.consumables if getattr(player, "recruit_id", None) and hero is not None and hero is not player else []
            out += [("item", c, None) for c in list(player.consumables) + list(shared)]
        if self.unlearned:
            out += [("later", a, None) for a in self._to_come(player, None)]
        return out

    @property
    def per_page(self):
        return self.COLS * self.ROWS

    def _pages(self, player):
        return max(1, -(-len(self._entries(player)) // self.per_page))

    def _cell(self, i):
        left = self._book(None).left
        col, row = divmod(i, self.ROWS)
        w = left.width // self.COLS
        return pygame.Rect(left.x + col * w, left.y + 42 + row * self.CELL_H, w - 8, self.CELL_H - 6)

    def _book(self, player):
        leather = LEATHER.get(getattr(player, "char_class", None), (92, 44, 30)) if player is not None else (92, 44, 30)
        if leather not in self._books:
            self._books[leather] = _book.Book(self.BOOK, leather)
        return self._books[leather]

    def _go(self, page, player):
        page = max(0, min(self._pages(player) - 1, page))
        if page != self.page:
            self._turning = (time.perf_counter(), page > self.page)
            self.page = page

    # ------------------------------------------------------------------ the bars
    def _hotbar_slot_rect(self, index):
        """Slot 0-29. The one place that says where a slot is, for drawing and for the mouse."""
        row, col = divmod(index, 10)
        return pygame.Rect(self.BAR_X + col * self.PITCH + (8 if col > 4 else 0), self.BAR_Y + row * self.PITCH, self.SLOT, self.SLOT)

    def _extra_slot_rects(self):
        """The eight click-only slots (Character.extra_slots), the same eight a fight shows."""
        return [pygame.Rect(self.EXTRA_X + (i % 4) * self.PITCH, self.BAR_Y + 24 + (i // 4) * self.PITCH, self.SLOT, self.SLOT)
                for i in range(8)]

    def _slots(self, player):
        """(the list it's in, its place there, where it's drawn) for every slot."""
        for i in range(min(30, len(player.hotbar))):
            yield player.hotbar, i, self._hotbar_slot_rect(i)
        for i, r in enumerate(self._extra_slot_rects()):
            if i < len(player.extra_slots):
                yield player.extra_slots, i, r

    @staticmethod
    def _remember(player, aid):
        """Whatever the player puts on or takes off a bar, level-ups leave alone from then on (Kyle, 23 Nov 2026:
        racials and traits kept coming back on level-up; Character._autofill_hotbar)."""
        if isinstance(aid, str) and hasattr(player, "_remember_slotted"):
            player._remember_slotted(aid)

    def _put(self, player, bar, i, what):
        self._remember(player, bar[i])
        bar[i] = what if what is None or isinstance(what, Consumable) else getattr(what, "ability_id", what)
        self._remember(player, bar[i])

    # ------------------------------------------------------------------ input
    def _close(self):
        """Back where we came from, and always let go of the subject: opening the book from the overworld must never show
        whichever companion the Party screen last pointed it at."""
        destination = self.return_state or GameState.CHARACTER_SHEET
        self.subject = None
        self.return_state = GameState.CHARACTER_SHEET
        self.game_state_manager.transition_to(destination)

    def handle_event(self, event):
        player = self._get_subject()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self._close()
            elif event.key in (pygame.K_RIGHT, pygame.K_PAGEDOWN):
                self._go(self.page + 1, player)
            elif event.key in (pygame.K_LEFT, pygame.K_PAGEUP):
                self._go(self.page - 1, player)
        elif event.type == pygame.MOUSEWHEEL:
            if self._book(player).leaf_r.collidepoint(self.mouse_pos):
                self._rank_top = max(0, self._rank_top - event.y)
            else:
                self._go(self.page - event.y, player)
        elif event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
            self.hovered_ability = None
            for bar, i, r in self._slots(player):
                if r.collidepoint(event.pos) and isinstance(bar[i], str):
                    self.hovered_ability = player.ability_book.get_ability(bar[i])
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button in (1, 3):
            self._press(player, pygame.mouse.get_pos(), event.button == 3)
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self._let_go(player, pygame.mouse.get_pos())

    def _press(self, player, pos, right):
        for key, r in self._tab_rects:
            if r.collidepoint(pos):
                if key != self.active_tab:
                    self._turning = (time.perf_counter(), True)
                self.active_tab, self.page = key, 0
                self.selected_ability = self.shown_rank = None
                return
        for key, r in self._boxes.items():
            if r.collidepoint(pos):
                setattr(self, key, not getattr(self, key))
                self.page = 0
                return
        for step, r in self._arrows.items():
            if r.collidepoint(pos):
                self._go(self.page + step, player)
                return
        for i, r in self._rank_rects:
            if r.collidepoint(pos):
                self.shown_rank = i
                have = self.selected_ability
                if have is not None and not self._is_later(player, have) and i <= have.current_rank_index:
                    self._drag = (slot_id(have, i), pos)            # a lower rank goes on a bar like anything else
                return
        for kind, what, rank, r in self._item_rects:
            if r.collidepoint(pos):
                if kind == "passive":
                    return
                self.selected_ability, self.shown_rank, self._rank_top = what, rank, 0
                if kind != "later":
                    self._drag = (slot_id(what, rank) if kind == "spell" else what, pos)
                return
        for bar, i, r in self._slots(player):
            if r.collidepoint(pos):
                have = self.selected_ability
                if right:
                    self._put(player, bar, i, None)
                    self.selected_ability = None
                elif have is not None and not self._is_later(player, have):
                    self._put(player, bar, i, have if isinstance(have, Consumable) else slot_id(have, self.shown_rank))
                    self.selected_ability = self.shown_rank = None
                elif bar[i] is not None:
                    self._drag = (bar[i], pos, bar, i)          # picked up off the bar: let go somewhere, or it's cleared
                return

    def _let_go(self, player, pos):
        drag, self._drag = self._drag, None
        if drag is None:
            return
        moved = abs(pos[0] - drag[1][0]) + abs(pos[1] - drag[1][1]) > 8
        for bar, i, r in self._slots(player):
            if r.collidepoint(pos):
                if len(drag) == 4:
                    if (bar, i) != (drag[2], drag[3]) and moved:
                        there = bar[i]
                        self._put(player, bar, i, drag[0])
                        self._put(player, drag[2], drag[3], there)          # they change places
                    elif not moved:
                        self._put(player, bar, i, None)                     # a plain click empties it, as it always has
                elif moved:
                    self._put(player, bar, i, drag[0])
                    self.selected_ability = self.shown_rank = None
                return
        if len(drag) == 4 and moved:
            self._put(player, drag[2], drag[3], None)

    def _is_later(self, player, what):
        return not isinstance(what, Consumable) and not getattr(what, "is_learned", True)

    def update(self, dt):
        pass

    # ------------------------------------------------------------------ drawing
    def _words(self, screen, text, pos, size=14, colour=INK, bold=False, right=False, wide=None, center=False):
        font = self.renderer.bold(size) if bold else self.renderer._get_font(None, size)
        text = str(text)
        if wide:
            whole = text
            while font.size(text)[0] > wide and len(text) > 3:
                text = text[:-1]
            if text != whole:
                text = text.rstrip(" ,.") + "..."
                while font.size(text)[0] > wide and len(text) > 6:
                    text = text[:-4].rstrip(" ,.") + "..."
        w, h = font.size(text)
        x = pos[0] - w if right else (pos[0] - w // 2 if center else pos[0])
        from ui.renderer import words
        screen.blit(words(font, text, colour), (x, pos[1]))
        return pygame.Rect(x, pos[1], w, h)

    def _icon(self, what, size):
        if not self.icon_ui_helper:
            return None
        try:
            if isinstance(what, Consumable):
                return self.icon_ui_helper.get_item_icon_surface({"name": what.name, "icon_id": getattr(what, "icon_id", None)}, size=size)
            return self.icon_ui_helper.get_ability_icon_surface(what, size=size)
        except Exception:                                   # noqa: BLE001 - a missing picture never closes the book
            return None

    def _framed_icon(self, screen, what, rect, faded=False):
        side = round(rect.width * 1.24)
        frame = _book.art("frame_later" if faded else "frame_open" if what is self.selected_ability else "frame", (side, side))
        if frame is None:
            pygame.draw.rect(screen, (58, 36, 20), rect.inflate(6, 6), border_radius=5)
            pygame.draw.rect(screen, (150, 112, 58), rect.inflate(6, 6), 1, border_radius=5)
        pic = self._icon(what, rect.width)
        if pic is not None:
            if faded:
                pic = pygame.transform.grayscale(pic) if hasattr(pygame.transform, "grayscale") else pic.copy()
                pic.set_alpha(120)
            screen.blit(pic, rect)
        if frame is not None:
            screen.blit(frame, (rect.centerx - side // 2, rect.centery - side // 2))

    def render(self, screen):
        player = self._get_subject()
        desk = _bd.picture("spell_desk")
        if desk is not None:
            screen.blit(desk, (0, 0))
        else:
            _bd.fill(screen, "menu_desk", (24, 20, 22))
        book = self._book(player)
        groups, order = self._build_tabs(player)
        if self.active_tab not in groups:
            self.active_tab, self.page = "all", 0
        self._ribbons(screen, book, order)
        book.draw(screen)
        self._left_leaf(screen, book, player, dict(order))
        self._right_leaf(screen, book, player)
        if self._turning:
            p = (time.perf_counter() - self._turning[0]) / self.TURN
            if p >= 1:
                self._turning = None
            else:
                book.turn(screen, max(0.01, p), self._turning[1])
        self._bars(screen, player)
        if self._drag and abs(self.mouse_pos[0] - self._drag[1][0]) + abs(self.mouse_pos[1] - self._drag[1][1]) > 8:
            what = self._drag[0]
            what = player.ability_book.get_ability(what) if isinstance(what, str) else what
            pic = self._icon(what, self.SLOT)
            if pic is not None:
                screen.blit(pic, (self.mouse_pos[0] - self.SLOT // 2, self.mouse_pos[1] - self.SLOT // 2))
        elif self.hovered_ability is not None:
            self._render_ability_tooltip(screen, self.hovered_ability, self.mouse_pos)
        else:
            self._render_passive_tooltip(screen, self.mouse_pos)

    def _ribbons(self, screen, book, order):
        self._tab_rects = []
        font = self.renderer.bold(15)
        high = min(46, (book.rect.height - 60) // max(1, len(order)))
        for i, (key, label) in enumerate(order):
            r = pygame.Rect(book.rect.right - 8, book.rect.y + 30 + i * high, SCREEN_WIDTH - book.rect.right + 2, high - 8)
            book.ribbon(screen, r, label, key == self.active_tab, font, r.collidepoint(self.mouse_pos))
            self._tab_rects.append((key, r))

    def _left_leaf(self, screen, book, player, labels):
        L = book.left
        mine = player is self.game_state_manager.player
        word = labels.get(self.active_tab, "All")
        title = {"all": "Spellbook" if mine else f"{player.name}'s Spellbook", "core": "Core",
                 self.CLASS_TAB: "Class"}.get(self.active_tab, word)
        self._title_rect = self._words(screen, title, (L.x, L.y - 2), 22, INK, bold=True, wide=L.width - 150)
        entries = self._entries(player)
        pages = max(1, -(-len(entries) // self.per_page))
        self.page = max(0, min(self.page, pages - 1))
        self._words(screen, f"{player.char_class}, level {player.level}", (L.right - 6, L.y + 6), 13, INK_SOFT, right=True)
        _book.rule(screen, L.x, L.right, L.y + 32)
        self._item_rects, self._passive_rows = [], []
        for n, (kind, what, rank) in enumerate(entries[self.page * self.per_page:(self.page + 1) * self.per_page]):
            r = self._cell(n)
            self._item_rects.append((kind, what, rank, r))
            picked = kind != "passive" and what is self.selected_ability and rank == (self.shown_rank if self.every_rank else rank)
            hot = r.collidepoint(self.mouse_pos)
            if picked or hot:
                wash = pygame.Surface(r.size, pygame.SRCALPHA)
                pygame.draw.rect(wash, (140, 84, 30, 64 if picked else 30), wash.get_rect(), border_radius=6)
                screen.blit(wash, r)
                if picked:
                    pygame.draw.rect(screen, (150, 98, 44), r, 1, border_radius=6)
            if kind == "passive":
                name, source, lines = what
                self._passive_rows.append((name, source, lines, r))
                self.renderer.draw_text(screen, name, (r.x + 8, r.y + 3), color=INK_GREEN, font_size=14)
                self.renderer.draw_text(screen, f"Passive - {source}", (r.x + 8, r.y + 20), color=INK_FAINT, font_size=11)
                detail, font = ",  ".join(lines), self.renderer._get_font(None, 12)
                while font.size(detail)[0] > r.width - 14 and len(detail) > 8:
                    detail = detail[:-4].rstrip(" ,") + "..."
                self.renderer.draw_text(screen, detail, (r.x + 8, r.y + 34), color=INK_SOFT, font_size=12)
                continue
            box = pygame.Rect(r.x + 6, r.y + (r.height - self.ICON) // 2, self.ICON, self.ICON)
            self._framed_icon(screen, what, box, kind == "later")
            x, wide = box.right + 12, r.right - box.right - 14
            if kind == "item":
                self._words(screen, what.name, (x, r.y + 7), 14, INK, bold=True, wide=wide)
                self._words(screen, f"You have {what.quantity}", (x, r.y + 27), 12, INK_SOFT)
                continue
            self._words(screen, what.name, (x, r.y + 7), 14, INK_FAINT if kind == "later" else INK, bold=True, wide=wide)
            if kind == "later":
                under = "Talent" if getattr(what, "requires_talent", False) else f"Level {what.ranks[0].get('level_req', 1)}"
            elif rank is not None:
                under = f"Rank {rank + 1}" + ("  (the one you cast)" if rank == what.current_rank_index else "")
            else:
                under = f"Rank {what.rank_number} of {what.max_rank_number}" if len(what.ranks) > 1 else "One rank"
            self._words(screen, under, (x, r.y + 27), 12, INK_FAINT if kind == "later" else INK_SOFT, wide=wide)
        if not entries:
            self._words(screen, "Nothing on this page yet.", (L.centerx, L.centery - 20), 15, INK_FAINT, center=True)
        # the foot of the page: the two boxes, and the way to the next leaf
        y = L.bottom - 22
        self._boxes = {}
        x = L.x + 2
        for key, label in (("every_rank", "Every rank"), ("unlearned", "Not learned yet")):
            b = pygame.Rect(x, y, 15, 15)
            tick = _book.art("box_ticked" if getattr(self, key) else "box", (19, 19))
            if tick is not None:
                screen.blit(tick, (b.x - 2, b.y - 2))
            else:
                pygame.draw.rect(screen, (246, 232, 202), b)
                pygame.draw.rect(screen, INK, b, 1)
            if tick is None and getattr(self, key):
                pygame.draw.lines(screen, INK_RED, False, [(b.x + 3, b.y + 7), (b.x + 6, b.y + 11), (b.x + 12, b.y + 2)], 3)
            t = self._words(screen, label, (b.right + 6, y - 2), 13, INK)
            self._boxes[key] = pygame.Rect(b.x - 3, b.y - 4, t.right - b.x + 6, 23)
            x = t.right + 18
        self._arrows = {}
        if pages > 1:
            t = self._words(screen, f"{self.page + 1} of {pages}", (L.right - 62, y - 1), 13, INK_SOFT, center=True)
            for step, ax, on in ((-1, t.x - 26, self.page > 0), (1, t.right + 10, self.page < pages - 1)):
                a = pygame.Rect(ax, y - 3, 18, 20)
                pts = [(a.x, a.centery), (a.right, a.y), (a.right, a.bottom)] if step < 0 else \
                    [(a.right, a.centery), (a.x, a.y), (a.x, a.bottom)]
                pic = _book.art("turn_back" if step < 0 else "turn_on", (24, 23))
                if pic is not None:
                    pic.set_alpha(255 if on else 70)
                    screen.blit(pic, pic.get_rect(center=a.center))
                else:
                    pygame.draw.polygon(screen, INK_RED if on else (190, 166, 130), pts)
                if on:
                    self._arrows[step] = a.inflate(12, 10)

    # ------------------------------------------------------------------ the right leaf: one spell, all of it
    def _rank_lines(self, ability, player):
        """Every rank's tooltip, in order. Read by standing the ability at each rank for a moment, so it's the game's own words
        and numbers and nothing written twice."""
        key = (id(ability), player.level, id(player), ability.current_rank_index, len(ability.ranks))
        kept = self._facts.get(key)
        if kept is not None and time.perf_counter() - kept[0] < 4:
            return kept[1]
        out, was = [], ability.current_rank_index
        try:
            for i in range(len(ability.ranks)):
                ability.current_rank_index = i if i > was else was
                it = LowerRank(ability, i + 1) if i < was else ability       # what it'd be on your bar, price and all
                try:
                    lines = [str(t) for t in it.get_tooltip_lines(player) if t]
                except Exception:                           # noqa: BLE001
                    lines = [ability.name, getattr(ability, "description", "") or ""]
                if lines and lines[0].strip().lower().startswith(ability.name.strip().lower()):
                    lines = lines[1:]
                out.append(lines)
        finally:
            ability.current_rank_index = was
        if len(self._facts) > 40:
            self._facts.clear()
        self._facts[key] = (time.perf_counter(), out)
        return out

    @staticmethod
    def _what_changes(all_lines):
        """The line that's different from one rank to the next (its damage, its healing), one a rank."""
        if len(all_lines) < 2:
            return [""] * len(all_lines)
        for n in range(max(len(t) for t in all_lines)):
            col = [t[n] if n < len(t) else "" for t in all_lines]
            if len(set(col)) > 1 and not any("cost" in c.lower()[:6] for c in col):
                return col
        return [""] * len(all_lines)

    def _emblem(self, screen, R, player, alone):
        """The class's own drawing, inked on the page: plain to see on an empty one, and only just there under writing."""
        pic = _book.art("class_" + str(getattr(player, "char_class", "")).lower().replace(" ", "_"))
        if pic is None:
            return
        pic.set_alpha(120 if alone else 26)
        screen.blit(pic, pic.get_rect(center=(R.centerx, R.y + (300 if alone else 220))))

    @staticmethod
    def _without_a_spec(player):
        from entities.proficiency import active_spec
        return player.level >= 5 and bool(getattr(player, "talent_trees", None)) and active_spec(player) is None

    def _spec_note(self, screen, R, player):
        """Where the rest of their skills are, for somebody who hasn't got a spec yet (Kyle, 27 Dec 2026: "i dont have any actual spells like leviathan form or anything" ...
        "oh i need to put points into a talent tree to get the skills?"). A few of each spec's, by name, so there's something to choose between."""
        trees = player.talent_trees
        from core.class_names import strip_class_prefix
        firsts = []
        for tid, tree in trees.items():
            mine = sorted((a for a in player.ability_book.get_all_abilities() if a.ranks and tid in (getattr(a, "specs", None) or ()) and not getattr(a, "requires_talent", False)),
                          key=lambda a: (a.ranks[0].get("level_req", 1), a.name))
            if mine:
                firsts.append(f"{strip_class_prefix(tree.spec_label, player.char_class)}: {', '.join(a.name for a in mine[:3])}")
        y = R.y + 140
        self._words(screen, "You haven't picked a spec yet.", (R.centerx, y), 16, INK_RED, bold=True, center=True)
        self._words(screen, "Put talent points in a tree, and you'll learn its skills.", (R.centerx, y + 26), 14, INK, center=True)
        if firsts:
            self._words(screen, "The first of them come at level 10:", (R.centerx, y + 47), 14, INK, center=True)
        for i, t in enumerate(firsts):
            self._words(screen, t, (R.centerx, y + 78 + 24 * i), 14, INK_SOFT, center=True)

    def _right_leaf(self, screen, book, player):
        R = book.right
        self._rank_rects = []
        what = self.selected_ability
        no_spec = self._without_a_spec(player)
        self._emblem(screen, R, player, what is None and not no_spec)
        if what is None:
            self._words(screen, "Pick a spell to read about it.", (R.centerx, R.y + 4), 17, INK, center=True)
            for i, t in enumerate(("Drag one onto a bar, or click it and then a slot.", "Right-click a slot to empty it.",
                                   "The wheel turns the page.")):
                self._words(screen, t, (R.centerx, R.y + 48 + i * 22), 14, INK_SOFT, center=True)
            _book.rule(screen, R.x + 90, R.right - 90, R.y + 36)
            if no_spec:
                self._spec_note(screen, R, player)
            return
        big = pygame.Rect(R.x + 4, R.y + 4, 60, 60)
        self._framed_icon(screen, what, big, self._is_later(player, what))
        tx = big.right + 16
        self._words(screen, what.name, (tx, R.y), 22, INK, bold=True, wide=R.right - tx)
        if isinstance(what, Consumable):
            self._words(screen, f"You have {what.quantity}", (tx, R.y + 32), 14, INK_SOFT)
            y = R.y + 82
            _book.rule(screen, R.x, R.right, y - 6)
            for line in self.renderer.wrap_text(getattr(what, "description", "") or "", R.width - 8, font_size=15):
                self._words(screen, line, (R.x + 4, y + 4), 15, INK)
                y += 20
            return
        ranks = self._rank_lines(what, player)
        later = self._is_later(player, what)
        n = what.current_rank_index if self.shown_rank is None else min(self.shown_rank, len(ranks) - 1)
        lines = ranks[n]
        known = -1 if later else what.current_rank_index
        head = f"Rank {n + 1} of {len(ranks)}" if len(ranks) > 1 else "One rank"
        if later:
            head += "  -  a talent teaches it" if getattr(what, "requires_talent", False) else "  -  not learned yet"
        elif n != known:
            head += "  -  not learned yet" if n > known else "  -  drag it to a bar to keep it at this rank"
        self._words(screen, head, (tx, R.y + 30), 14, INK_RED if n > known else INK_SOFT, wide=R.right - tx)
        facts = [t for t in lines if t.lower().startswith("cost") or "turn cooldown" in t.lower()][:1]
        if facts:
            self._words(screen, facts[0].replace("  |  ", "   "), (tx, R.y + 49), 13, INK_BLUE, wide=R.right - tx)
        y = R.y + 82
        _book.rule(screen, R.x, R.right, y - 6)
        room = R.bottom - (min(len(ranks), 5) * 22 + 46 if len(ranks) > 1 else 0)
        size, step = 15, 19
        body = [t for t in lines if t not in facts]
        wrapped = [(w, k) for k, t in enumerate(body) for w in self.renderer.wrap_text(t, R.width - 8, font_size=size)]
        if y + 6 + len(wrapped) * step > room:
            size, step = 13, 16
            wrapped = [(w, k) for k, t in enumerate(body) for w in self.renderer.wrap_text(t, R.width - 8, font_size=size)]
        for w, k in wrapped:
            if y + step > room:
                self._words(screen, "...", (R.x + 4, y), size, INK_SOFT)
                break
            self._words(screen, w, (R.x + 4, y + 4), size, INK)
            y += step
        if len(ranks) > 1:
            self._ranks(screen, R, player, what, ranks, n, known, min(y + 16, room))

    def _ranks(self, screen, R, player, what, ranks, shown, known, top):
        from world.training_manager import rank_cost
        from ui.coin_format import format_coins
        rows = max(1, min(len(ranks), (R.bottom - top - 26) // 22))         # as many as the writing above leaves room for
        top = R.bottom - (rows * 22 + 26)
        self._words(screen, "Every rank", (R.x + 4, top), 15, INK, bold=True)
        pygame.draw.line(screen, (120, 78, 40), (R.x + 4, top + 21), (R.right - 4, top + 21))
        self._rank_top = max(0, min(self._rank_top, len(ranks) - rows))
        if self.shown_rank is None and known >= rows and self._rank_top == 0:
            self._rank_top = min(len(ranks) - rows, known - rows + 2)
        change = self._what_changes(ranks)
        pays = getattr(player, "training_enabled", False) and getattr(what, "trainable", False)
        for k in range(self._rank_top, min(len(ranks), self._rank_top + rows)):
            r = pygame.Rect(R.x, top + 25 + (k - self._rank_top) * 22, R.width, 21)
            self._rank_rects.append((k, r))
            if k == shown or r.collidepoint(self.mouse_pos):
                wash = pygame.Surface(r.size, pygame.SRCALPHA)
                wash.fill((140, 84, 30, 56 if k == shown else 26))
                screen.blit(wash, r)
            ink = INK if k <= known else INK_FAINT
            self._words(screen, str(k + 1), (r.x + 16, r.y + 2), 14, ink, bold=k == known, center=True)
            self._words(screen, f"Level {ranks and what.ranks[k].get('level_req', 1)}", (r.x + 34, r.y + 2), 13, ink)
            cost = next((t.split("|")[0].split(":", 1)[1].strip() for t in ranks[k] if t.lower().startswith("cost:")), "")
            said = (f"{cost}, yours now" if cost else "yours now") if k == known else (cost or "known") if k < known else \
                (format_coins(rank_cost(what, k + 1)) if pays and rank_cost(what, k + 1) else "")
            s = self._words(screen, said, (r.right - 8, r.y + 3), 12, INK_GREEN if k == known else ink, right=True)
            self._words(screen, change[k], (r.x + 98, r.y + 2), 13, ink, wide=s.x - r.x - 108)
        if len(ranks) > rows:
            self._words(screen, "scroll for more", (R.right - 8, top + 3), 11, INK_FAINT, right=True)

    # ------------------------------------------------------------------ the bars under the book
    def _bars(self, screen, player):
        panel = pygame.Rect(18, self.BAR_Y - 8, SCREEN_WIDTH - 36, SCREEN_HEIGHT - self.BAR_Y + 2)
        back = pygame.Surface(panel.size, pygame.SRCALPHA)
        pygame.draw.rect(back, (18, 13, 12, 150), back.get_rect(), border_radius=8)
        pygame.draw.rect(back, (134, 100, 54, 255), back.get_rect(), 1, border_radius=8)
        screen.blit(back, panel)
        font = self.renderer.bold(13)
        for row, word in enumerate(("1 - 0", "Shift", "Ctrl")):
            t = font.render(word, True, (222, 190, 130))
            screen.blit(t, (self.BAR_X - 12 - t.get_width(), self.BAR_Y + row * self.PITCH + 14))
        self._words(screen, "Click only", (self.EXTRA_X, self.BAR_Y), 13, (222, 190, 130), bold=True)
        small = self.renderer.bold(11)
        for bar, i, r in self._slots(player):
            what = bar[i]
            hot = r.collidepoint(self.mouse_pos)
            well = _book.art("slot_lit" if hot else "slot", (self.SLOT + 2, self.SLOT + 2))
            if well is None:
                pygame.draw.rect(screen, (34, 26, 24), r, border_radius=4)
            else:
                screen.blit(well, (r.x - 1, r.y - 1))
            if what:
                it = player.ability_book.get_ability(what) if isinstance(what, str) else what
                pic = self._icon(it, self.SLOT) if it is not None else None
                if pic is not None:
                    screen.blit(pic, r)
                rank = getattr(it, "lower_rank", None)
                if rank:
                    draw_rank_badge(screen, small, rank, r)
                if isinstance(what, Consumable):
                    q = small.render(f"x{what.quantity}", True, (255, 240, 190))
                    screen.blit(q, (r.right - q.get_width() - 3, r.bottom - q.get_height() - 1))
            if well is None or what:
                pygame.draw.rect(screen, (240, 206, 130) if hot else (122, 92, 54), r, 2 if hot else 1, border_radius=4)
            if bar is player.hotbar:
                k = small.render(str((i % 10 + 1) % 10), True, (255, 244, 214))
                sh = small.render(str((i % 10 + 1) % 10), True, (0, 0, 0))
                screen.blit(sh, (r.x + 4, r.y + 1))
                screen.blit(k, (r.x + 3, r.y))
        x = self.EXTRA_X + 4 * self.PITCH + 30
        have = self.selected_ability
        if have is not None and not self._is_later(player, have):
            low = split(slot_id(have, self.shown_rank))[1] if not isinstance(have, Consumable) else None
            tips = (f"{have.name}{f', rank {low},' if low else ''} is in your hand.", "Click the slot you want it in.", "ESC closes the book.")
        else:
            tips = ("Drag a spell, or any rank of it, onto a bar.", "Drag one bar slot to another to swap them.",
                    "Click or right-click a slot to empty it.", "ESC closes the book.")
        for i, t in enumerate(tips):
            self._words(screen, t, (x, self.BAR_Y + 14 + i * 26), 15, (226, 206, 168) if i == 0 else (176, 158, 132), wide=SCREEN_WIDTH - x - 40)

    def _render_passive_tooltip(self, screen, pos):
        """A passive's place on the page has space for one line of it: hovering says the rest."""
        hit = next((r for r in getattr(self, "_passive_rows", []) if pos and r[3].collidepoint(pos)), None)
        if hit is None:
            return
        name, source, texts, rect = hit
        lines = [ln for t in texts for ln in self.renderer.wrap_text(t, 340, font_size=15)]
        box = pygame.Rect(rect.right + 10, rect.y, 364, 58 + 19 * len(lines))
        box.bottom = min(box.bottom, screen.get_height() - 10)
        pygame.draw.rect(screen, (18, 20, 28), box)
        pygame.draw.rect(screen, (150, 140, 90), box, 1)
        self.renderer.draw_text(screen, name, (box.x + 12, box.y + 8), color=(235, 215, 140))
        self.renderer.draw_text(screen, f"Passive - {source}", (box.x + 12, box.y + 30), color=(130, 140, 120), font_size=13)
        for i, ln in enumerate(lines):
            self.renderer.draw_text(screen, ln, (box.x + 12, box.y + 50 + 19 * i), color=(210, 210, 220), font_size=15)

    def _render_ability_tooltip(self, screen, ability, pos):
        """Hover tooltip for what's on a bar. ONE implementation, in ui/ability_tooltip.py."""
        from ui.ability_tooltip import draw_ability_tooltip
        # whoever's spellbook this is, so the estimate is off THEIR gear (a recruit's, not the hero's)
        draw_ability_tooltip(self.renderer, screen, ability, pos, self._get_subject())
