"""
QuestJournalScreen - the "L" tab: an open travel journal (ui/book.py), your quests down the left leaf by zone and the one you
picked written out on the right, objectives, where to find things, rewards and all. Ribbons down the side turn it to the
dailies, what you've finished, and what people think of you.

Read-only: quests are taken and handed in by talking to people (QuestDialogScreen). Progress is refreshed as it's drawn, so
gather and fetch counts are what's in your bags now (QuestManager.refresh_gather_progress).

REPUTATION lives here too (Kyle, 27 Oct 2026: "one UI and one tab that contains all the factions. There will be a lot"):
every faction down the left on the same ladder (world/faction_manager.py), and the one you picked on the right, under its
own painting. INFORMATION ONLY: what a standing buys isn't listed.

A BOOK since 24 Dec 2026 (Kyle: "polishing UI..mostly menu screens to be in line with how nice the spellbook is"). Before
that the list and the quest were two pages of boxes with a Back button between them.
"""
import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT
from core.game_states import GameState
from entities.coins import coins
from ui import backdrops as _bd
from ui import book as _book
from ui.book import INK, INK_BLUE, INK_FAINT, INK_GREEN, INK_RED, INK_SOFT
from ui.screens.base_screen import BaseScreen
from world.quest import ObjectiveType, QuestStatus

#: a quest's colour against your level (combat/difficulty.py), in inks that read on paper
BAND_INK = {"grey": (112, 102, 88), "green": (44, 104, 44), "yellow": (128, 88, 0), "orange": (170, 78, 10), "red": (158, 28, 22)}
#: and an item's quality
RARITY_INK = {"poor": (118, 108, 96), "common": INK, "uncommon": (32, 108, 40), "rare": (24, 74, 160), "epic": (112, 38, 150),
              "legendary": (178, 86, 0)}
TABS = (("active", "Active"), ("dailies", "Dailies"), ("completed", "Completed"), ("reputation", "Reputation"))


class QuestJournalScreen(BaseScreen, _book.Leaves):
    BOOK = pygame.Rect(24, 12, 1106, 696)
    LEATHER = (58, 78, 58)          # a traveller's green
    ROW_H = 42
    HEADER_H = 30

    def __init__(self, state_manager):
        super().__init__(state_manager)
        self.selected_quest_id = None       # the quest on the right leaf
        self.selected_faction_id = None
        self.active_tab = "active"
        self.leaf_at, self.leaf_room, self.leaf_view = {}, {}, {}
        self._rows = []                     # (rect, "header" or "quest" or "faction", what)
        self._section_buttons = []
        self._tab_rects = []
        self.close_button = pygame.Rect(self.BOOK.right + 10, self.BOOK.bottom - 58, 128, 40)
        # Abandon takes two clicks, so a stray one can't wipe a quest's progress
        self.abandon_button = pygame.Rect(0, 0, 0, 0)
        self.abandon_yes_button = pygame.Rect(0, 0, 0, 0)
        self.abandon_no_button = pygame.Rect(0, 0, 0, 0)
        self.abandon_confirm_pending = False
        #: CO-OP: share the quest with your group (coop/quests.py), beside Abandon, only while you're in a group
        self.share_button = pygame.Rect(0, 0, 0, 0)
        #: puts the quest on the overworld's tracker, or takes it off (ui/quest_tracker.py)
        self.track_button = pygame.Rect(0, 0, 0, 0)
        self.notice = ""
        self._book_drawn = None

    def _book(self):
        if self._book_drawn is None:
            self._book_drawn = _book.Book(self.BOOK, self.LEATHER)
        return self._book_drawn

    @property
    def quest_mgr(self):
        """Always resolves the LIVE singleton rather than a reference
        cached at __init__ time. Real bug this fixes: QuestJournalScreen
        is constructed once, eagerly, in GameStateManager's static
        states dict - but the quest manager singleton gets REPLACED
        (not mutated) by both CharacterCreationScreen._create_character
        and GameStateManager.load_game (see world/quest_manager.py's
        module-level _quest_manager swap in both places, added to fix
        quest-state leaking between characters/saves). A cached
        self.quest_mgr = get_quest_manager() at __init__ time silently
        kept pointing at the OLD, now-discarded manager after either of
        those ran, so the Journal always showed an empty list even
        though quests were genuinely active on the real, current
        manager - reported live as "I get the info but nothing appears
        in the journal." QuestDialogScreen never hit this because it's
        rebuilt fresh per NPC interaction (see game_state.py's
        _ensure_quest_dialog_screen), but this screen is long-lived, so
        it needs to fetch fresh every time instead of caching once.
        """
        from world.quest_manager import get_quest_manager
        return get_quest_manager()

    def _refresh_progress(self):
        """Gather/fetch objectives track live bag contents rather than an
        incrementing counter (see QuestManager.refresh_gather_progress) -
        called every time this screen opens so displayed progress can't
        go stale between a bag change and the next kill/zone-entry event."""
        player = self.state_manager.player
        if player:
            self.quest_mgr.refresh_gather_progress(player)

    # ------------------------------------------------------------------ what's done with it
    def _turn_to(self, tab):
        if tab != self.active_tab:
            self.active_tab = tab
            self.selected_quest_id = self.selected_faction_id = None
            self.abandon_confirm_pending = False
            self.notice = ""
            self.leaf_at.clear()

    def _pick(self, kind, what):
        if kind == "quest":
            self.selected_quest_id = what
        else:
            self.selected_faction_id = what
        self.abandon_confirm_pending = False
        self.notice = ""                    # a line about another quest doesn't follow you into this one
        self.leaf_at["right"] = 0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.abandon_confirm_pending:
                    self.abandon_confirm_pending = False
                else:
                    self.state_manager.transition_to(GameState.OVERWORLD)
                return
            step = {pygame.K_UP: -48, pygame.K_DOWN: 48, pygame.K_PAGEUP: -480, pygame.K_PAGEDOWN: 480, pygame.K_HOME: -10 ** 6,
                    pygame.K_END: 10 ** 6}.get(event.key)
            if step:
                self.leaf_at["left"] = max(0, min(self.leaf_room.get("left", 0), self.leaf_at.get("left", 0) + step))
            return
        if event.type == pygame.MOUSEWHEEL:
            self._wheel_leaf(event)
            return
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return
        pos = event.pos
        if self.close_button.collidepoint(pos):
            self.state_manager.transition_to(GameState.OVERWORLD)
            return
        for tab, rect in self._tab_rects:
            if rect.collidepoint(pos):
                self._turn_to(tab)
                return
        quest = self.quest_mgr.quests.get(self.selected_quest_id) if self.active_tab != "reputation" else None
        if quest is not None:
            hit = next(((o,) for r, o in getattr(self, "_map_links", ()) if r.collidepoint(pos)), None)
            if hit:
                self._open_map(quest, hit[0])
                return
        if quest is not None and quest.status in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN):
            if self.abandon_confirm_pending:
                if self.abandon_yes_button.collidepoint(pos):
                    if self.quest_mgr.abandon_quest(self.selected_quest_id):
                        self.notice = f'Abandoned "{quest.title}".'
                    self.abandon_confirm_pending = False
                    self.selected_quest_id = None
                    return
                if self.abandon_no_button.collidepoint(pos):
                    self.abandon_confirm_pending = False
                    return
            else:
                if self._can_share(quest) and self.share_button.collidepoint(pos):
                    from coop.quests import get_shares
                    self.notice = get_shares().share(quest)
                    return
                if self.track_button.collidepoint(pos):
                    off = self.quest_mgr.untracked = set(getattr(self.quest_mgr, "untracked", None) or ())
                    off.symmetric_difference_update({quest.quest_id})
                    return
                if self.abandon_button.collidepoint(pos):
                    self.abandon_confirm_pending = True
                    return
        for name, rect in self._section_buttons:
            if rect.collidepoint(pos):
                for zone_label, _qs in self._sections():
                    self._toggle_section(zone_label, open_=(name == "expand"))
                return
        view = self.leaf_view.get("left")
        for rect, kind, what in self._rows:
            if rect.collidepoint(pos) and (view is None or view.collidepoint(pos)):
                if kind == "header":
                    self._toggle_section(what)
                else:
                    self._pick(kind, what)
                return

    def update(self, dt):
        pass

    # ---- ZONE SECTIONS (Kyle, 27 Nov 2026: "for quest log (current and completed) can we have almost like collapsible
    # sections based on zone. So if I leave ashenvale I can just collapse these but not drop them and have them
    # flooding my quest log?"). Quests are grouped under a header per zone; a header click opens or closes it. Your
    # current zone comes first, the rest in level order. On Active every zone starts open, on Completed only the
    # current one; anything you open or close is kept in the save (QuestManager.journal_sections).
    @staticmethod
    def _zone_label(zone):
        return (zone or "elsewhere").replace("_", " ").title()

    def _group_of(self, q):
        """A quest's section: its zone, but a callboard order sits under its tab (Crafting, Gathering, Heroics)."""
        cb = getattr(q, "callboard", None) or {}
        if cb and cb.get("tab") != "zone":
            from world import callboard as _cb
            return dict(_cb.tabs_for("callboard_bloodhoof") + _cb.GUILD_TABS).get(cb.get("tab"), "Callboard")
        if cb:
            from world import callboard as _cb
            return _cb.zone_name(cb.get("zone"))
        return self._zone_label(getattr(q, "zone", ""))

    def _here(self):
        try:
            z = self.state_manager.zone_manager.current_zone
            return (getattr(z, "name", "") or "").replace("_", " ").title()
        except Exception:                                      # noqa: BLE001
            return ""

    def _section_open(self, zone_label):
        saved = getattr(self.quest_mgr, "journal_sections", {}).get(self.active_tab, {})
        if zone_label in saved:
            return saved[zone_label]
        return self.active_tab in ("active", "dailies") or zone_label == self._here()

    def _toggle_section(self, zone_label, open_=None):
        qm = self.quest_mgr
        if not hasattr(qm, "journal_sections"):
            qm.journal_sections = {}
        tab = qm.journal_sections.setdefault(self.active_tab, {})
        tab[zone_label] = (not self._section_open(zone_label)) if open_ is None else bool(open_)

    def _sections(self):
        """[(zone label, [quests])], current zone first, then by the lowest quest level in each zone."""
        groups = {}
        for q in self._current_list():
            groups.setdefault(self._group_of(q), []).append(q)
        here = self._here()
        for qs in groups.values():
            qs.sort(key=lambda q: (getattr(q, "quest_level", 0), q.title))
        return sorted(groups.items(), key=lambda kv: (kv[0] != here,
                                                      min(getattr(q, "quest_level", 0) for q in kv[1]), kv[0]))

    def _current_list(self):
        # dailies (world/callboard.py) get their own tab (Kyle, 3 Dec 2026), and stay off the other two
        if self.active_tab == "active":
            return [q for q in self.quest_mgr.get_active_quests() if not getattr(q, "callboard", None)]
        if self.active_tab == "dailies":
            return [q for q in self.quest_mgr.get_active_quests() if getattr(q, "callboard", None)]
        return [q for q in self.quest_mgr.get_completed_quests() if not getattr(q, "callboard", None)]

    # ------------------------------------------------------------------ drawing
    def render(self, screen):
        self._refresh_progress()
        desk = _bd.picture("menu_desk")
        if desk is not None:
            screen.blit(desk, (0, 0))
            dim = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
            dim.fill((8, 6, 6, 70))
            screen.blit(dim, (0, 0))
        else:
            _bd.fill(screen, "menu_desk", (24, 20, 22))
        book = self._book()
        self._tab_rects = []
        mouse = pygame.mouse.get_pos()
        for i, (tab, label) in enumerate(TABS):
            r = pygame.Rect(book.rect.right - 8, book.rect.y + 34 + i * 50, SCREEN_WIDTH - book.rect.right + 2, 40)
            book.ribbon(screen, r, label, tab == self.active_tab, self.renderer.bold(14), r.collidepoint(mouse))
            self._tab_rects.append((tab, r))
        book.draw(screen)
        self._rows, self._section_buttons = [], []
        if self.active_tab == "reputation":
            self._render_reputation(screen)
            if self.selected_faction_id is not None:
                self._render_faction_detail(screen)
            else:
                self._blank_leaf(screen, "Pick a name to read about them.")
        else:
            self._render_list(screen)
            if self.quest_mgr.quests.get(self.selected_quest_id) is not None:
                self._render_detail(screen)
            else:
                self._blank_leaf(screen, "Pick a quest to read about it.")
        self.renderer.draw_button(screen, self.close_button, "Close")

    def _blank_leaf(self, screen, words):
        R = self._book().right
        self._pen(screen, words, (R.centerx, R.y + 4), size=17, center=True)
        _book.rule(screen, R.x + 90, R.right - 90, R.y + 36)
        self._compass(screen, (R.centerx, R.y + 300), 104)
        if self.notice:
            self._pen(screen, self.notice, (R.centerx, R.y + 52), size=14, colour=INK_RED, center=True, wide=R.width - 20)

    @staticmethod
    def _compass(screen, at, r):
        """A compass rose, inked faintly on an empty page."""
        import math
        s = pygame.Surface((2 * r + 20, 2 * r + 20), pygame.SRCALPHA)
        c, ink = r + 10, (104, 66, 34, 96)
        for k, w in ((1.0, 2), (.93, 1), (.42, 1)):
            pygame.draw.circle(s, ink, (c, c), int(r * k), w)
        for i in range(64):
            a, long = math.tau * i / 64, .86 if i % 8 else .80
            pygame.draw.line(s, ink, (c + math.cos(a) * r * long, c + math.sin(a) * r * long),
                             (c + math.cos(a) * r * .92, c + math.sin(a) * r * .92))
        for i, reach in [(i, .62) for i in range(1, 8, 2)] + [(i, .9) for i in range(0, 8, 2)]:
            a = math.tau * i / 8 - math.pi / 2
            tip = (c + math.cos(a) * r * reach, c + math.sin(a) * r * reach)
            for side, fill in ((-1, (104, 66, 34, 70)), (1, (104, 66, 34, 150))):
                b = a + side * math.pi / 8
                pygame.draw.polygon(s, fill, [(c, c), tip, (c + math.cos(b) * r * .2, c + math.sin(b) * r * .2)])
        screen.blit(s, (at[0] - c, at[1] - c))

    def _head(self, screen, title, note=""):
        L = self._book().left
        self._pen(screen, title, (L.x, L.y - 2), size=22, bold=True, wide=L.width - 170)
        if note:
            self._pen(screen, note, (L.right - 6, L.y + 6), size=13, colour=INK_SOFT, right=True)
        _book.rule(screen, L.x, L.right, L.y + 32)

    def _render_list(self, screen):
        from combat import difficulty
        L = self._book().left
        quests = self._current_list()
        done = self.active_tab == "completed"
        self._head(screen, {"active": "Quest Journal", "dailies": "Today's Work"}.get(self.active_tab, "Finished"),
                   f"{len(quests)} quest{'' if len(quests) == 1 else 's'}" if quests else "")
        if not quests:
            msg = ("No dailies taken. The callboards in every 55-60 town have today's." if self.active_tab == "dailies"
                   else "No active quests." if self.active_tab == "active" else "No completed quests yet.")
            self._para(screen, msg, L.x + 4, L.y + 50, L.width - 20, colour=INK_FAINT)
            self.leaf_view.pop("left", None)
            return
        # one party average for the whole list, the same one the turn-in pays at
        party_level = difficulty.party_average_level(self.state_manager.get_party(),
                                                     fallback=getattr(self.state_manager.player, "level", 1))
        sections = self._sections()
        x = L.right
        for name, label in (("expand", "Open all"), ("collapse", "Close all")):
            t = self._pen(screen, label, (x - 6, L.bottom - 16), size=12, colour=INK_SOFT, right=True)
            pygame.draw.line(screen, INK_FAINT, (t.x, t.bottom - 1), (t.right, t.bottom - 1))
            self._section_buttons.append((name, t.inflate(10, 8)))
            x = t.x - 10
        view = pygame.Rect(L.x, L.y + 42, L.width - 12, L.height - 66)
        mouse = pygame.mouse.get_pos()
        here = self._here()

        def body(y):
            for label, inside in sections:
                is_open = self._section_open(label)
                head = pygame.Rect(L.x, y, view.width, self.HEADER_H - 4)
                self._rows.append((head, "header", label))
                if -40 < y - view.y < view.height + 40:
                    self._wash(screen, head, 60 if head.collidepoint(mouse) else 34)
                    self._pen(screen, "-" if is_open else "+", (head.x + 13, head.y + 3), size=15, bold=True, center=True)
                    ready = 0 if done else sum(1 for q in inside if q.status == QuestStatus.READY_TO_TURN_IN)
                    note = f"{ready} ready" if ready else str(len(inside))
                    if label == here:
                        note = "you are here,  " + note
                    n = self._pen(screen, note, (head.right - 8, head.y + 5), size=12, colour=INK_RED if ready else INK_SOFT, right=True)
                    self._pen(screen, label, (head.x + 26, head.y + 3), size=15, bold=True, wide=n.x - head.x - 36)
                y += self.HEADER_H
                if is_open:
                    for q in inside:
                        r = pygame.Rect(L.x + 14, y, view.width - 14, self.ROW_H - 2)
                        self._rows.append((r, "quest", q.quest_id))
                        if -50 < y - view.y < view.height + 50:
                            picked = q.quest_id == self.selected_quest_id
                            if picked or r.collidepoint(mouse):
                                self._wash(screen, r, 64 if picked else 30, picked)
                            band = difficulty.band_for(q.quest_level, party_level)
                            lv = self._pen(screen, f"Lv {q.quest_level}", (r.right - 8, r.y + 4), size=12, colour=BAND_INK[band], right=True)
                            self._pen(screen, q.title, (r.x + 8, r.y + 2), size=14, bold=True, colour=BAND_INK[band], wide=lv.x - r.x - 20)
                            if done:
                                self._pen(screen, "Finished", (r.x + 8, r.y + 21), size=12, colour=INK_FAINT)
                            elif q.status == QuestStatus.READY_TO_TURN_IN:
                                self._pen(screen, "Ready to hand in", (r.x + 8, r.y + 21), size=12, colour=INK_RED, bold=True)
                            else:
                                self._pen(screen, self._objective_summary(q), (r.x + 8, r.y + 21), size=12, colour=INK_SOFT, wide=r.width - 20)
                        y += self.ROW_H
                y += 6
            return y
        self._leaf_scroll(screen, "left", view, body)

    # ------------------------------------------------------------------ one quest, written out
    def _objective_summary(self, quest):
        """One-line 'N/M target, N/M target' progress string for the list
        row - the detail panel breaks this out per-objective, this is
        just the at-a-glance version."""
        parts = []
        for o in quest.objectives:
            if o.objective_type == ObjectiveType.STORY:
                continue
            if o.objective_type == ObjectiveType.DIALOGUE:
                # progress/count are meaningless for DIALOGUE (never
                # incremented - see QuestObjective.__init__) - real
                # progress lives in topics_asked vs topics instead.
                # Without this branch the summary always showed a static,
                # never-updating "0/1 topics" regardless of how many
                # topics had actually been asked.
                parts.append(f"{self._talk_label(quest, o)} {len(o.topics_asked)}/{len(o.topics)}")
                continue
            label = o.display_label()
            parts.append(f"{o.progress}/{o.count} {label}")
        return "  |  ".join(parts) if parts else "In progress"

    def _shows_on_map(self, screen, view, objective, words, x, y, wide, **ink):
        """A line that says where: click it, and the map opens with the place lit up (Kyle, 27 Dec 2026: "anyway we can click the blue thing and it shows where the
        subzone is? im lazy"). It has a line under it, so that you can tell."""
        size, step = ink.get("size", 14), ink.get("step") or ink.get("size", 14) + 5
        end = self._para(screen, words, x, y, wide, **ink)
        r = pygame.Rect(x - 4, y - 2, wide + 8, end - y + 2).clip(view)
        kind = objective.objective_type if objective is not None else None
        if r.h > 6 and kind not in (ObjectiveType.CRAFT, ObjectiveType.STEPS) and "callboard" not in words:
            font = self.renderer.bold(size) if ink.get("bold") else self.renderer._get_font(font_size=size)
            for n, line in enumerate(self.renderer.wrap_text(words, wide, font_size=size)):
                yy = y + step * n + size + 4
                if view.top < yy < view.bottom:
                    pygame.draw.line(screen, ink["colour"], (x, yy), (x + font.size(line)[0], yy))
            if r.collidepoint(pygame.mouse.get_pos()):
                self._wash(screen, r, 34)
            self._map_links.append((r, objective))
        return end

    def _open_map(self, quest, objective):
        from world.quest_spots import look_at
        spots = look_at(self.state_manager.zone_manager, quest, objective)
        if spots is None:
            self.notice = "It isn't on any map that you've got."
            return
        self.state_manager.states[GameState.MAP].look_for(spots)

    def _where_to_find(self, objective):
        """Quest helper: 'where do I find this' line for a kill/explore objective, or ''."""
        from world.quest_locator import locate
        if objective.objective_type in (ObjectiveType.KILL, ObjectiveType.KILL_BOSS):
            zm = getattr(self.state_manager, "zone_manager", None)
            zones = getattr(zm, "zones", None) or None
            names = [objective.target] + list(getattr(objective, "alt_targets", None) or [])
            places = []
            for n in names:
                for place in locate(n, zones):
                    if place not in places:
                        places.append(place)
            # a kill that only counts in one zone only points at that zone
            if getattr(objective, "zone", None) and places:
                want = str(objective.zone).replace("_", " ").lower()
                inside = [p for p in places if want in p.lower()]
                places = inside or places
            if not places:
                return ""
            shown = places[:3]
            more = f"  (+{len(places) - 3} more)" if len(places) > 3 else ""
            return "Find them: " + "  /  ".join(shown) + more
        if objective.objective_type in (ObjectiveType.FETCH, ObjectiveType.GATHER) and objective.target:
            from world.quest_locator import locate_item
            zm = getattr(self.state_manager, "zone_manager", None)
            zones = getattr(zm, "zones", None) or None
            sources = locate_item(str(objective.target), zones)
            if not sources:
                return ""
            more = f"  (+{len(sources) - 3} more)" if len(sources) > 3 else ""
            return "Dropped by: " + "  /  ".join(sources[:3]) + more
        if objective.objective_type == ObjectiveType.DELIVER:
            quest = next((q for q in self.quest_mgr.quests.values() if objective in q.objectives), None)
            from world.quest_locator import npc_place
            where = npc_place(quest.collector_npc_id) if quest else ""
            return f"Deliver to: {where}" if where else ""
        if objective.objective_type == ObjectiveType.CRAFT:
            return "Craft it at a Forge (Professions, K)."
        if objective.objective_type == ObjectiveType.FIGHT:
            from world.quest_fights import fights as _fights
            f = _fights().get(str(objective.target), {})
            return f"Go to: {f.get('where')} ({f.get('zone')})" if f.get("where") else ""
        if objective.objective_type == ObjectiveType.STEPS:
            return f"In {str(objective.zone).replace('_', ' ').title()}. The quest says where, and in what order."
        if objective.objective_type == ObjectiveType.EXPLORE and objective.target:
            zone = str(objective.target).replace('_', ' ').title()
            spot = getattr(objective, "label", None)
            return f"Go to: {spot} ({zone})" if spot else f"Go to: {zone}"
        return ""

    @staticmethod
    def _can_share(quest):
        """True when the quest can go to your co-op group right now (coop/quests.py)."""
        try:
            from coop.quests import get_shares
            return get_shares().can_share(quest)
        except Exception:                                       # noqa: BLE001
            return False

    @staticmethod
    def _talk_label(quest, o):
        """A talk objective says who to talk to and where (Kyle, 4 Dec 2026: "companion quests dont have
        objectives" - they read "0/3 topics" and nothing else). An authored label wins."""
        if getattr(o, "label", None):
            return o.label
        try:
            from world.quest_locator import npc_place
            who = npc_place(quest.collector_npc_id)
        except Exception:                       # noqa: BLE001
            who = ""
        return f"Talk to {who}" if who else "Talk it through"

    def _render_detail(self, screen):
        quest = self.quest_mgr.quests.get(self.selected_quest_id)
        if quest is None:
            return
        R = self._book().right
        live = quest.status in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN)
        lo, hi = quest.level_min, quest.level_max
        self._pen(screen, quest.title, (R.x + 4, R.y - 2), size=21, bold=True, wide=R.width - 110)
        self._pen(screen, f"Level {lo}" + (f" to {hi}" if hi and hi != lo else ""), (R.right - 4, R.y + 7), size=13, colour=INK_SOFT, right=True)
        _book.rule(screen, R.x, R.right, R.y + 32)
        foot = 50 if live else 0
        view = pygame.Rect(R.x, R.y + 42, R.width - 12, R.height - 42 - foot)
        self._map_links = []

        def body(y):
            y = self._para(screen, quest.description, R.x + 4, y, view.width - 10, colour=INK_SOFT) + 8
            if quest.status == QuestStatus.READY_TO_TURN_IN:
                y = self._shows_on_map(screen, view, None, self._hand_in(quest), R.x + 4, y, view.width - 10, colour=INK_RED, bold=True) + 8
            todo = [o for o in quest.objectives if o.objective_type != ObjectiveType.STORY]
            if todo:
                self._pen(screen, "What to do", (R.x + 4, y), size=16, bold=True)
                y += 26
            for o in todo:
                talk = o.objective_type == ObjectiveType.DIALOGUE
                label = self._talk_label(quest, o) if talk else o.display_label()
                # a talk's own progress is the topics asked; progress and count mean nothing there
                count = f"{len(o.topics_asked)}/{len(o.topics)}" if talk else f"{o.progress}/{o.count}"
                ticked = o.is_complete()
                b = pygame.Rect(R.x + 6, y + 2, 14, 14)
                tick = _book.art("box_ticked" if ticked else "box", (18, 18))
                if tick is not None:
                    screen.blit(tick, (b.x - 2, b.y - 2))
                else:
                    pygame.draw.rect(screen, INK, b, 1)
                y = self._para(screen, f"{label}: {count}", R.x + 30, y, view.width - 40, colour=INK_GREEN if ticked else INK)
                if not ticked:
                    where = self._where_to_find(o)
                    if where:
                        y = self._shows_on_map(screen, view, o, where, R.x + 30, y, view.width - 40, size=13, colour=INK_BLUE, step=17) + 3
                y += 3
            return self._render_rewards(screen, quest, y + 8, view.width)
        self._leaf_scroll(screen, "right", view, body)
        if not live:
            return
        y = R.bottom - 38
        pygame.draw.line(screen, (170, 138, 98), (R.x + 4, y - 8), (R.right - 4, y - 8))
        if self.abandon_confirm_pending:
            self._pen(screen, "All its progress will be lost.", (R.x + 4, y + 8), size=14, colour=INK_RED, wide=R.width - 230)
            self.abandon_yes_button = pygame.Rect(R.right - 216, y, 112, 34)
            self.abandon_no_button = pygame.Rect(R.right - 96, y, 92, 34)
            self._ink_button(screen, self.abandon_yes_button, "Abandon", INK_RED)
            self._ink_button(screen, self.abandon_no_button, "Keep it")
            return
        self.abandon_button = pygame.Rect(R.right - 130, y, 126, 34)
        self._ink_button(screen, self.abandon_button, "Abandon Quest", INK_RED, size=13)
        self.track_button = pygame.Rect(R.x + 4, y, 116, 34)
        self._ink_button(screen, self.track_button, "Track" if quest.quest_id in (getattr(self.quest_mgr, "untracked", None) or ()) else "Stop Tracking", INK_GREEN, size=13)
        room = R.width - 146 - 126
        if self._can_share(quest):
            self.share_button = pygame.Rect(R.right - 254, y, 116, 34)
            self._ink_button(screen, self.share_button, "Share Quest", INK_BLUE, size=13)
            room -= 124
        if self.notice:
            self._pen(screen, self.notice, (R.x + 130, y + 9), size=13, colour=INK_BLUE, wide=room)

    @staticmethod
    def _hand_in(quest):
        if getattr(quest, "callboard", None):
            return "Ready to turn in. Hand it in at any callboard."
        if quest.collector_npc_id != quest.giver_npc_id:
            from world.quest_locator import npc_place
            place = npc_place(quest.collector_npc_id)
            if place:
                return f"Ready to turn in. Hand it in at {place}."
        return "Ready to turn in. Return to the quest giver."

    def _render_rewards(self, screen, quest, y, wide):
        """XP and gold, then the real gear choices, the same fixed set that the turn-in will offer."""
        from combat.difficulty import party_average_level
        R = self._book().right
        player = self.state_manager.player
        level = party_average_level(self.state_manager.get_party(), fallback=player.level if player else 1)   # what it'll pay at
        self._pen(screen, "What it pays", (R.x + 4, y), size=16, bold=True)
        y += 26
        party = self.state_manager.get_party()
        learning = any(getattr(m, "level", 0) < 60 for m in party.members + party.bench)
        bits = [f"{quest.get_scaled_exp_reward(level)} XP"] if quest.reward_exp and learning else []
        copper = (quest.reward_gold or 0) + quest.gold_for_experience(party, level)         # at 60 the experience is paid in gold instead
        if copper:
            bits.append(coins(copper))
        marks = (getattr(quest, "callboard", None) or {}).get("marks")
        if marks:
            bits.append(f"{marks} Waymarks")
        if bits:
            self._pen(screen, "     ".join(bits), (R.x + 4, y), size=14)
            y += 24
        if quest.gear_reward_gear_level is None and not quest.unique_item_defs:
            return y + 6
        choices = []
        if player and quest.status != QuestStatus.COMPLETED:
            try:
                from entities.loot_generator import LootGenerator
                choices = quest.get_gear_choices(LootGenerator(), player.char_class)
            except Exception:                                   # noqa: BLE001
                choices = []
        if not choices:
            self._pen(screen, "And a choice of gear.", (R.x + 4, y), size=13, colour=INK_SOFT)
            return y + 24
        self._pen(screen, "And one of these:", (R.x + 4, y), size=13, colour=INK_SOFT)
        y += 22
        gap = 10
        card_w = (wide - gap) // 2
        for i in range(0, len(choices), 2):
            pair = choices[i:i + 2]
            tall = max(self._gear_card(None, c, pygame.Rect(0, 0, card_w, 0)) for c in pair)
            for k, c in enumerate(pair):
                self._gear_card(screen, c, pygame.Rect(R.x + k * (card_w + gap), y, card_w, tall))
            y += tall + gap
        return y

    def _gear_card(self, screen, choice, rect):
        """A reward on a slip of paper. With no screen, just how tall it has to be."""
        from entities.power_scale import item_stat_label
        from ui.screens.quest_dialog_screen import QuestDialogScreen
        item, x, wide = choice.item, rect.x + 8, rect.width - 16
        ink = RARITY_INK.get(getattr(item, "rarity", "common"), INK)
        names = {"strength": "Str", "agility": "Agi", "intellect": "Int", "stamina": "Sta", "spirit": "Spi"}
        stats = [f"+{v} {names.get(k, k.replace('_', ' ').title())}" for k, v in item.primary_stats.items()]
        stats += [f"+{v} {item_stat_label(k)}" for k, v in (getattr(item, "secondary_stats", None) or {}).items()]
        hard = [f"Armor {item.armor_value}"] if item.armor_value else []
        if getattr(item, "weapon_damage_max", None):
            hard.append(f"Dmg {item.weapon_damage_min}-{item.weapon_damage_max}")
        rows = [(t, 14, ink, True) for t in self.renderer.wrap_text(item.name, wide - 6, font_size=14)]
        rows.append((QuestDialogScreen._kind_line(choice), 12, INK_FAINT, False))
        rows += [("   ".join(hard), 13, INK, False)] if hard else []
        rows += [(t, 13, INK, False) for t in self.renderer.wrap_text("  ".join(stats), wide, font_size=13)] if stats else []
        if screen is not None:
            slip = pygame.Surface(rect.size, pygame.SRCALPHA)
            pygame.draw.rect(slip, (255, 248, 228, 96), slip.get_rect(), border_radius=4)
            pygame.draw.rect(slip, (*ink, 170), slip.get_rect(), 1, border_radius=4)
            screen.blit(slip, rect)
        y = rect.y + 6
        for text, size, colour, bold in rows:
            if screen is not None:
                self._pen(screen, text, (x, y), size=size, colour=colour, bold=bold, wide=wide)
            y += size + 5
        return y - rect.y + 6

    # ------------------------------------------------------------------ what people think of you
    #: a standing's ink, Hated red through Exalted gold
    TIER_INK = {"hated": (150, 24, 20), "hostile": (160, 50, 26), "unfriendly": (158, 92, 24), "neutral": (96, 84, 70),
                "friendly": (44, 104, 44), "honored": (20, 104, 84), "revered": (24, 74, 160), "exalted": (150, 98, 0)}

    def _standing_bar(self, screen, r, f, ink):
        into, span = f.progress()
        pygame.draw.rect(screen, (196, 172, 132), r, border_radius=3)
        fill = int(r.width * max(0.0, min(1.0, into / span)))
        if fill:
            pygame.draw.rect(screen, ink, (r.x, r.y, fill, r.height), border_radius=3)
        pygame.draw.rect(screen, (110, 74, 40), r, 1, border_radius=3)
        # at Exalted there's no next step, so it's the standing itself
        return f"{f.standing}" if f.next_tier is None else f"{into} / {span}"

    def _render_reputation(self, screen):
        """Every faction, one ladder."""
        from world.faction_manager import get_faction_manager
        L = self._book().left
        factions = get_faction_manager().all_factions()
        self._head(screen, "Reputation", f"{len(factions)} known" if factions else "")
        if not factions:
            self._para(screen, "You have not met anyone who keeps a record of you.", L.x + 4, L.y + 50, L.width - 20, colour=INK_FAINT)
            self.leaf_view.pop("left", None)
            return
        view = pygame.Rect(L.x, L.y + 42, L.width - 12, L.height - 44)
        mouse = pygame.mouse.get_pos()

        def body(y):
            for f in factions:
                r = pygame.Rect(L.x, y, view.width, 46)
                self._rows.append((r, "faction", f.faction_id))
                y += 50
                if not -60 < r.y - view.y < view.height + 10:
                    continue
                picked = f.faction_id == self.selected_faction_id
                self._wash(screen, r, 64 if picked else 40 if r.collidepoint(mouse) else 16, picked)
                ink = self.TIER_INK.get(f.tier["id"], INK)
                if getattr(f, "secret", False):
                    # "????": only where you stand, never how far or why (Kyle, 15 Nov 2026)
                    self._pen(screen, f.name, (r.x + 10, r.y + 4), size=15, bold=True)
                    self.renderer.draw_text(screen, f"Current Status: {f.tier['name']}", (r.x + 10, r.y + 25), color=ink, font_size=13)
                    continue
                t = self._pen(screen, f.tier["name"], (r.right - 10, r.y + 5), size=13, bold=True, colour=ink, right=True)
                self._pen(screen, f.name, (r.x + 10, r.y + 4), size=15, bold=True, wide=t.x - r.x - 24)
                label = self._standing_bar(screen, pygame.Rect(r.x + 10, r.y + 28, r.width - 120, 9), f, ink)
                self._pen(screen, label, (r.right - 10, r.y + 25), size=12, colour=INK_SOFT, right=True)
            return y
        self._leaf_scroll(screen, "left", view, body)

    def _render_faction_detail(self, screen):
        """One faction in full: its painting, who leads it, where you stand, and as much of its story as it's told you."""
        from world.faction_manager import get_faction_manager
        f = get_faction_manager().get(self.selected_faction_id)
        if f is None:
            self.selected_faction_id = None
            return
        R = self._book().right
        ink = self.TIER_INK.get(f.tier["id"], INK)
        t = self._pen(screen, "" if getattr(f, "secret", False) else f.tier["name"], (R.right - 4, R.y + 6), size=15, bold=True, colour=ink, right=True)
        self._pen(screen, f.name, (R.x + 4, R.y - 2), size=21, bold=True, wide=t.x - R.x - 20)
        _book.rule(screen, R.x, R.right, R.y + 32)
        if getattr(f, "secret", False):
            # a secret faction's page is its name and where you stand: no bar, no numbers, no background, and one cryptic
            # line (Kyle, 15 Nov 2026: "Give a cryptic ass description too")
            self.renderer.draw_text(screen, f"Current Status: {f.tier['name']}", (R.x + 4, R.y + 48), color=ink)
            self._para(screen, getattr(f, "description", ""), R.x + 4, R.y + 84, R.width - 12, size=15, colour=INK_SOFT)
            return
        view = pygame.Rect(R.x, R.y + 42, R.width - 12, R.height - 44)

        def body(y):
            plate = self._plate(self.selected_faction_id, (view.width - 8, 190))
            if plate is not None:
                screen.blit(plate, (R.x + 4, y))
                y += plate.get_height() + 10
            label = self._standing_bar(screen, pygame.Rect(R.x + 4, y + 3, view.width - 124, 11), f, ink)
            self._pen(screen, label, (R.x + view.width - 4, y), size=13, colour=INK_SOFT, right=True)
            y += 26
            return self._draw_faction_body(screen, f, y, view.width - 10)
        self._leaf_scroll(screen, "right", view, body)

    _plates = {}

    def _plate(self, faction_id, size):
        """The faction's own painting (Kyle, 19 Nov 2026: "very opaque and unique for each one"), pasted into the book."""
        from pathlib import Path
        key = (faction_id, size)
        if key not in self._plates:
            path = Path(__file__).resolve().parent.parent.parent / "assets" / "ui" / "factions" / f"bg_{faction_id}.png"
            pic = None
            try:
                if path.exists():
                    img = pygame.image.load(str(path)).convert()
                    k = max(size[0] / img.get_width(), size[1] / img.get_height())
                    img = pygame.transform.smoothscale(img, (int(img.get_width() * k) + 1, int(img.get_height() * k) + 1))
                    pic = pygame.Surface(size)
                    pic.blit(img, (-(img.get_width() - size[0]) // 2, -(img.get_height() - size[1]) // 3))
                    pygame.draw.rect(pic, (84, 54, 28), pic.get_rect(), 2)
                    pygame.draw.rect(pic, (214, 180, 112), pic.get_rect().inflate(-6, -6), 1)
            except (pygame.error, OSError):
                pic = None
            self._plates[key] = pic
        return self._plates[key]

    @staticmethod
    def _knows_faction(f):
        """Friendly or better: the player has met these people. Before that the page is bare."""
        try:
            return f.tier_index() >= f.tier_index("friendly")
        except Exception:
            return True

    def _draw_faction_body(self, screen, f, y, wide):
        """The faction's story from y down. -> where it ended.

        THREE OPENINGS (Kyle, 11 Dec 2026: "Unlocks at friendly, then revered, then Exalted. That way people who don't
        even know the faction won't have a lot of detail"): before Friendly, only where they are and the one-line
        description; at Friendly the leader and the background; then what they tell their trusted friends at Revered and at
        Exalted."""
        x = self._book().right.x + 4
        if f.home_name:
            y = self._para(screen, f.home_name, x, y, wide, size=13, colour=INK_SOFT)
        if not self._knows_faction(f):
            y = self._para(screen, getattr(f, "description", ""), x, y + 6, wide) + 10
            return self._para(screen, "You don't know these people yet. More opens at Friendly.", x, y, wide, colour=INK_FAINT)
        led = f.leader or {}
        if led.get("name"):
            y = self._para(screen, " ".join(t for t in (led.get("title"), led.get("name")) if t), x, y + 4, wide, size=15, bold=True)
            if led.get("location"):
                y = self._para(screen, led["location"], x, y, wide, size=13, colour=INK_SOFT)
            # somebody standing in for an absent leader is a line of its own: who runs this and whose chair it is are
            # different questions
            act = led.get("acting_for") or {}
            if act.get("name"):
                who = " ".join(t for t in (act.get("title"), act.get("name")) if t)
                y = self._para(screen, f"Acting for {who}" + (f", {act['status']}" if act.get("status") else "") + ".", x, y, wide, size=13,
                               colour=INK_SOFT)
        if led.get("line"):
            y = self._para(screen, f'"{led["line"]}"', x, y + 8, wide, colour=(112, 62, 24)) + 6
        for title, text in [("Background", f.lore)] + [(t, getattr(f, "lore_" + t.lower(), "")) for t in ("Revered", "Exalted")]:
            if not text:
                continue
            if title != "Background" and f.tier_index() < f.tier_index(title.lower()):
                return self._para(screen, f"More of their story opens at {title}.", x, y + 6, wide, colour=INK_FAINT) + 8
            self._pen(screen, title, (x, y + 4), size=16, bold=True)
            y += 30
            for part in ([text] if isinstance(text, str) else list(text)):
                y = self._para(screen, part, x, y, wide) + 8
        return y + 8
