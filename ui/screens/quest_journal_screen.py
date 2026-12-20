"""
QuestJournalScreen - the "L" tab. Lists active quests (with live
objective progress, refreshed on open so gather/fetch counts reflect
current bag contents - see QuestManager.refresh_gather_progress) and
completed quests, grouped separately. Read-only: accepting/turning in
quests only happens through QuestDialogScreen when talking to the actual
giver NPC (see that module's docstring) - this screen is for reviewing
what you're already carrying, not a menu for quest actions.

It also carries the REPUTATION tab (Kyle, 2026-10-27: "one UI and one tab
that contains all the factions. There will be a lot"). One tab, every
faction, all on the same WoW-standard ladder - see
world/faction_manager.py. It lives here rather than in its own screen
because this screen already owns the tab bar, the scroll viewport and
the scrollbar, and a reputation list that will grow to dozens of rows
needs all three. Read-only, like the rest of the journal.
"""
import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_GOLD
from core.game_states import GameState
from entities.coins import coins
from ui.screens.base_screen import BaseScreen
from world.quest import QuestStatus, ObjectiveType
from ui import backdrops as _bd


class QuestJournalScreen(BaseScreen):
    #: Pixels scrolled per mouse-wheel notch. One notch (event.y == 1)
    #: moves a bit less than one row_h, so a single scroll click feels
    #: incremental rather than snapping a whole row at once.
    SCROLL_STEP_PX = 48

    def __init__(self, state_manager):
        super().__init__(state_manager)

        self.selected_quest_id = None  # None = show the list; set = show that quest's detail panel
        self.close_button = pygame.Rect(SCREEN_WIDTH - 140, 20, 110, 40)
        self.back_button = pygame.Rect(20, 20, 110, 40)

        self.active_tab = "active"  # "active" | "dailies" | "completed" | "reputation"
        self.dailies_tab_button = None
        self.active_tab_button = pygame.Rect(20, 70, 160, 36)
        self.completed_tab_button = pygame.Rect(190, 70, 160, 36)
        self.reputation_tab_button = pygame.Rect(360, 70, 160, 36)
        #: Set when a faction row is clicked; mirrors selected_quest_id's list/detail split.
        self.selected_faction_id = None
        self.faction_row_rects = []     # rebuilt each render, index-aligned to the listed factions

        self.quest_row_rects = []  # rebuilt each render, index-aligned to the currently listed quests

        # Scroll state for the quest list. Kyle, 2026-09-09: "we need a
        # scroll option for the quests as we get too many" - the list
        # previously just drew every quest starting at y=130 with no
        # bound check against SCREEN_HEIGHT, so with ~9+ quests in one
        # tab (easily reached - 40+ quests are authored across the
        # zones) later rows silently drew off the bottom of the screen:
        # not clickable, not visible, and nothing on screen indicated
        # more existed. scroll_offset is in PIXELS scrolled down from the
        # top of the list; clamped in _render_list to
        # [0, max(0, content_height - viewport_height)] every render, so
        # it can never point past the real content even if the list
        # shrinks out from under a stale offset (e.g. switching from a
        # long Completed tab to a short Active tab).
        self.scroll_offset = 0
        self._list_viewport = pygame.Rect(0, 0, 0, 0)  # set each render, used by handle_event's wheel check
        self._list_content_height = 0  # set each render, used to clamp scroll_offset
        self._dragging_scrollbar = False
        self._scroll_track = pygame.Rect(0, 0, 0, 0)  # set each render (scrollbar hit area)

        # Abandon-quest button (detail view only, active quests only) with a
        # two-step confirm so a stray click cannot wipe a quest's progress.
        self.abandon_button = pygame.Rect(20, SCREEN_HEIGHT - 70, 200, 44)
        self.abandon_yes_button = pygame.Rect(20, SCREEN_HEIGHT - 70, 200, 44)
        self.abandon_no_button = pygame.Rect(230, SCREEN_HEIGHT - 70, 120, 44)
        self.abandon_confirm_pending = False
        self.notice = ""
        #: CO-OP: share the quest with your group (coop/quests.py), beside Abandon, only while you're in a group
        self.share_button = pygame.Rect(230, SCREEN_HEIGHT - 70, 180, 44)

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

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            # Same one-step-back-then-close feel as the back_button already
            # gives with the mouse: from a quest's detail view, Esc steps
            # back to the list first (cancelling a pending abandon first);
            # from the list, Esc closes the journal entirely.
            if self.abandon_confirm_pending:
                self.abandon_confirm_pending = False
            elif self.selected_quest_id is not None:
                self.selected_quest_id = None
            elif self.selected_faction_id is not None:
                self.selected_faction_id = None
            else:
                self.state_manager.transition_to(GameState.OVERWORLD)
            return

        if event.type == pygame.KEYDOWN and self.selected_quest_id is None \
                and self.selected_faction_id is None:
            # Keyboard scrolling: always works, even when a mouse wheel / trackpad
            # does not deliver usable wheel events.
            key_steps = {pygame.K_UP: -self.SCROLL_STEP_PX, pygame.K_DOWN: self.SCROLL_STEP_PX,
                         pygame.K_PAGEUP: -8 * self.SCROLL_STEP_PX, pygame.K_PAGEDOWN: 8 * self.SCROLL_STEP_PX}
            if event.key in key_steps:
                self.scroll_offset += key_steps[event.key]
                return
            if event.key == pygame.K_HOME:
                self.scroll_offset = 0
                return
            if event.key == pygame.K_END:
                self.scroll_offset = 10 ** 6  # clamped to the true bottom on the next render
                return

        if event.type == pygame.MOUSEWHEEL:
            # Scrolls the quest LIST (the detail panel never needs it). Uses
            # precise_y when present - precision touchpads report fractional
            # deltas and an integer .y of 0 for most small swipes, which made
            # scrolling look dead. No viewport hit-test on the mouse position:
            # the list is the only scrollable thing on this screen, and the raw
            # pygame.mouse.get_pos() is in window (not logical) coordinates when
            # the window is scaled, so that test used to fail there.
            if self.selected_quest_id is None:
                delta = getattr(event, "precise_y", None)
                if delta is None or delta == 0:
                    delta = event.y
                self.scroll_offset -= delta * self.SCROLL_STEP_PX
            return

        if event.type == pygame.MOUSEMOTION and self._dragging_scrollbar:
            self._drag_scrollbar_to(event.pos[1])
            return
        if event.type == pygame.MOUSEBUTTONUP:
            self._dragging_scrollbar = False
            return

        if event.type != pygame.MOUSEBUTTONDOWN:
            return
        mouse_pos = event.pos

        if self.close_button.collidepoint(mouse_pos):
            self.state_manager.transition_to(GameState.OVERWORLD)
            return

        if self.selected_faction_id is not None:
            if self.back_button.collidepoint(mouse_pos):
                self.selected_faction_id = None
            return

        # Guarded on the tab, not just on the rects: _render_list does not own faction_row_rects, so
        # without this a stale rect left over from the Reputation tab would swallow a click on a quest
        # row at the same coordinates after switching back.
        for i, rect in enumerate(self.faction_row_rects if self.active_tab == "reputation" else ()):
            if rect.collidepoint(mouse_pos) and self._list_viewport.collidepoint(mouse_pos):
                from world.faction_manager import get_faction_manager
                listed = get_faction_manager().all_factions()
                if i < len(listed):
                    self.selected_faction_id = listed[i].faction_id
                return

        if self.selected_quest_id is not None:
            if self.back_button.collidepoint(mouse_pos):
                self.selected_quest_id = None
                self.abandon_confirm_pending = False
                return
            quest = self.quest_mgr.quests.get(self.selected_quest_id)
            can_abandon = quest is not None and quest.status in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN)
            if not self.abandon_confirm_pending and self._can_share(quest) and \
                    self.share_button.collidepoint(mouse_pos):
                from coop.quests import get_shares
                self.notice = get_shares().share(quest)
                return
            if can_abandon and not self.abandon_confirm_pending and self.abandon_button.collidepoint(mouse_pos):
                self.abandon_confirm_pending = True
            elif can_abandon and self.abandon_confirm_pending:
                if self.abandon_yes_button.collidepoint(mouse_pos):
                    title = quest.title
                    if self.quest_mgr.abandon_quest(self.selected_quest_id):
                        self.notice = f'Abandoned "{title}".'
                    self.abandon_confirm_pending = False
                    self.selected_quest_id = None
                    self.scroll_offset = 0
                elif self.abandon_no_button.collidepoint(mouse_pos):
                    self.abandon_confirm_pending = False
            return

        # Scrollbar: click the track to jump, drag the thumb to scroll.
        if self._scroll_track.width and self._scroll_track.inflate(14, 0).collidepoint(mouse_pos):
            self._dragging_scrollbar = True
            self._drag_scrollbar_to(mouse_pos[1])
            return

        if self.active_tab_button.collidepoint(mouse_pos):
            if self.active_tab != "active":
                self.active_tab = "active"
                self.scroll_offset = 0
                self.selected_faction_id = None  # switching tabs starts scrolled to top, not carrying over a stale offset from the other tab's list length
            return
        if getattr(self, "dailies_tab_button", None) is not None and self.dailies_tab_button.collidepoint(mouse_pos):
            if self.active_tab != "dailies":
                self.active_tab = "dailies"
                self.scroll_offset = 0
                self.selected_faction_id = None
            return
        if self.completed_tab_button.collidepoint(mouse_pos):
            if self.active_tab != "completed":
                self.active_tab = "completed"
                self.scroll_offset = 0
                self.selected_faction_id = None
            return
        if self.reputation_tab_button.collidepoint(mouse_pos):
            if self.active_tab != "reputation":
                self.active_tab = "reputation"
                self.scroll_offset = 0
                self.selected_faction_id = None
            return

        for name, rect in getattr(self, "_section_buttons", []):
            if rect.collidepoint(mouse_pos):
                for zone_label, _qs in self._sections():
                    self._toggle_section(zone_label, open_=(name == "expand"))
                return

        # Rows are (rect, kind, payload): a zone header toggles its section, a quest row opens the quest.
        # Intersect against the viewport, not just the row's own rect - a row can be scrolled partially behind
        # the tabs and still occupy real on-screen pixel coordinates there even though set_clip() kept it from
        # being drawn.
        for rect, kind, payload in getattr(self, "_rows", []):
            if rect.collidepoint(mouse_pos) and self._list_viewport.collidepoint(mouse_pos):
                if kind == "header":
                    self._toggle_section(payload)
                else:
                    self.selected_quest_id = payload
                    self.notice = ""        # a line about another quest doesn't follow you into this one
                return

    def _drag_scrollbar_to(self, mouse_y):
        track = self._scroll_track
        max_scroll = max(0, self._list_content_height - self._list_viewport.height)
        if track.height <= 0 or max_scroll <= 0:
            return
        frac = (mouse_y - track.top) / track.height
        self.scroll_offset = int(max(0.0, min(1.0, frac)) * max_scroll)

    # ---- ZONE SECTIONS (Kyle, 27 Nov 2026: "for quest log (current and completed) can we have almost like collapsible
    # sections based on zone. So if I leave ashenvale I can just collapse these but not drop them and have them
    # flooding my quest log?"). Quests are grouped under a header per zone; a header click opens or closes it. Your
    # current zone comes first, the rest in level order. On Active every zone starts open, on Completed only the
    # current one; anything you open or close is kept in the save (QuestManager.journal_sections).
    HEADER_H = 36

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

    def update(self, dt):
        pass

    def render(self, screen):
        self._refresh_progress()
        _bd.fill(screen, "menu_desk", (10, 10, 15))

        title = "REPUTATION" if self.active_tab == "reputation" else "QUEST JOURNAL"
        if self.selected_faction_id is not None and self.active_tab == "reputation":
            title = "FACTION"
        self.renderer.draw_text(screen, title, (SCREEN_WIDTH // 2 - 110, 24),
                                size="large", color=COLOR_GOLD)
        self.renderer.draw_button(screen, self.close_button, "Close")

        if self.active_tab == "reputation":
            if self.selected_faction_id is not None:
                self._render_faction_detail(screen)
            else:
                self._render_reputation(screen)
        elif self.selected_quest_id is not None:
            self._render_detail(screen)
        else:
            self._render_list(screen)
            if self._list_content_height > self._list_viewport.height:
                # Only shown when there's actually something to scroll -
                # matches the scrollbar's own "hide when everything fits"
                # rule in _render_scrollbar, so this hint and the visual
                # scrollbar always agree about whether scrolling is
                # relevant right now.
                self.renderer.draw_text(screen, "Scroll for more (wheel, Up/Down, PgUp/PgDn, or drag the bar)",
                                        (SCREEN_WIDTH - 540, SCREEN_HEIGHT - 34),
                                        font_size=14, color=(130, 130, 140))
            if self.notice and self.selected_quest_id is None:
                self.renderer.draw_text(screen, self.notice, (20, SCREEN_HEIGHT - 34),
                                        font_size=16, color=(240, 200, 140))

    def _render_list(self, screen):
        from combat import difficulty
        self._render_tabs(screen)

        # One party average for the whole list - every row cons against the
        # same number, and the same one the turn-in will pay at.
        party_level = difficulty.party_average_level(
            self.state_manager.get_party(),
            fallback=getattr(self.state_manager.player, "level", 1))

        #: The exact font the row's secondary text is drawn in, resolved once so
        #: measurement and rendering cannot disagree (see the badge comment).
        row_font = self.renderer._get_font(size="normal", font_size=16)

        quests = self._current_list()
        self.quest_row_rects = []
        self.faction_row_rects = []

        if not quests:
            msg = ("No dailies taken. The callboards in every 55-60 town have today's." if self.active_tab == "dailies"
                   else "No active quests." if self.active_tab == "active" else "No completed quests yet.")
            self.renderer.draw_text(screen, msg, (20, 140), color=(150, 150, 150))
            self._list_viewport = pygame.Rect(0, 0, 0, 0)
            self._list_content_height = 0
            self._scroll_track = pygame.Rect(0, 0, 0, 0)
            return

        row_h = 64
        list_top = 130
        # Leave room for the bottom hint bar (drawn by the caller after
        # this method returns) so the scrollable area's own clip rect
        # doesn't paint over/under it.
        list_bottom = SCREEN_HEIGHT - 50
        viewport = pygame.Rect(20, list_top, SCREEN_WIDTH - 40, list_bottom - list_top)
        self._list_viewport = viewport

        sections = self._sections()
        content_height = sum(self.HEADER_H + (len(qs) * row_h if self._section_open(z) else 0) + 6
                             for z, qs in sections)
        self._list_content_height = content_height

        # Collapse all / Expand all, right of the tabs
        self._section_buttons = []
        bx = SCREEN_WIDTH - 20
        for name, label in (("expand", "Expand all"), ("collapse", "Collapse all")):
            w = self.renderer._get_font(None, 13).size(label)[0] + 18
            r = pygame.Rect(bx - w, 84, w, 24)
            bx = r.x - 8
            hover = r.collidepoint(pygame.mouse.get_pos())
            pygame.draw.rect(screen, (34, 42, 66) if hover else (22, 28, 46), r, border_radius=4)
            pygame.draw.rect(screen, (92, 76, 40), r, 1, border_radius=4)
            self.renderer.draw_text(screen, label, (r.centerx, r.y + 4), font_size=13, color=(214, 206, 190),
                                    center=True)
            self._section_buttons.append((name, r))

        # Clamp AFTER computing content_height for the CURRENT list - this is the one place scroll_offset's
        # valid range is enforced, so a stale offset from a longer list always gets pulled back in bounds.
        max_scroll = max(0, content_height - viewport.height)
        self.scroll_offset = max(0, min(self.scroll_offset, max_scroll))

        screen.set_clip(viewport)
        from ui.scrollbar import GUTTER
        self._rows = []
        y = list_top - self.scroll_offset
        for zone_label, quests_in in sections:
            is_open = self._section_open(zone_label)
            head = pygame.Rect(20, y, SCREEN_WIDTH - 40 - GUTTER, self.HEADER_H - 4)
            self._rows.append((head, "header", zone_label))
            if head.bottom >= viewport.top and head.top <= viewport.bottom:
                hover = head.collidepoint(pygame.mouse.get_pos())
                self.renderer.draw_vgradient(screen, head, (34, 42, 68) if hover else (28, 35, 58), (16, 20, 36))
                pygame.draw.line(screen, (150, 124, 62), (head.x, head.bottom - 1), (head.right, head.bottom - 1))
                sign = "-" if is_open else "+"
                self.renderer.draw_text_shadow(screen, sign, (head.x + 16, head.centery - 1), self.renderer.bold(18),
                                               color=(214, 180, 96), center=True)
                self.renderer.draw_text_shadow(screen, zone_label, (head.x + 32, head.y + 5), self.renderer.bold(16),
                                               color=(236, 214, 158))
                ready = sum(1 for q in quests_in if q.status == QuestStatus.READY_TO_TURN_IN) \
                    if self.active_tab in ("active", "dailies") else 0
                note = f"{len(quests_in)} quest{'s' if len(quests_in) != 1 else ''}"
                if ready:
                    note += f"  -  {ready} ready to turn in"
                if zone_label == self._here():
                    note = "you are here  -  " + note
                nw = self.renderer._get_font(None, 14).size(note)[0]
                self.renderer.draw_text(screen, note, (head.right - 12 - nw, head.y + 8), font_size=14,
                                        color=(214, 180, 96) if ready else (136, 146, 168))
            y += self.HEADER_H
            if not is_open:
                y += 6
                continue
            for quest in quests_in:
                row_rect = pygame.Rect(36, y, SCREEN_WIDTH - 56 - GUTTER, row_h - 8)
                self._rows.append((row_rect, "quest", quest.quest_id))
                if row_rect.bottom >= viewport.top and row_rect.top <= viewport.bottom:
                    pygame.draw.rect(screen, (20, 25, 42), row_rect, border_radius=3)
                    pygame.draw.rect(screen, (52, 60, 84), row_rect, 1, border_radius=3)

                    # Title takes the quest's con colour, as WoW's own log does; "Ready to turn in" wins.
                    band = difficulty.band_for(quest.quest_level, party_level)
                    title_color = difficulty.BAND_COLORS[band]
                    if self.active_tab in ("active", "dailies") and quest.status == QuestStatus.READY_TO_TURN_IN:
                        title_color = COLOR_GOLD
                    self.renderer.draw_text(screen, quest.title, (row_rect.x + 12, row_rect.y + 8), color=title_color)

                    # Difficulty badge, right-aligned, measured in the font it's drawn in.
                    badge = f"Lv {quest.quest_level}  {difficulty.BAND_LABELS[band]}"
                    badge_w = row_font.size(badge)[0]
                    self.renderer.draw_text(screen, badge,
                                            (row_rect.right - 12 - badge_w, row_rect.y + 10),
                                            color=difficulty.BAND_COLORS[band], font_size=16)

                    # Second line: the objective (the zone is the section header now)
                    if self.active_tab in ("active", "dailies"):
                        summary = self._objective_summary(quest)
                        status_note = "  (ready to turn in)" if quest.status == QuestStatus.READY_TO_TURN_IN else ""
                        line = self._fit_summary(summary, status_note, row_rect.width - 24, 16)
                        self.renderer.draw_text(screen, line, (row_rect.x + 12, row_rect.y + 32),
                                                color=(170, 176, 190), font_size=16)
                    else:
                        self.renderer.draw_text(screen, "Completed", (row_rect.x + 12, row_rect.y + 32),
                                                color=(136, 146, 168), font_size=16)
                y += row_h
            y += 6

        screen.set_clip(None)

        self._render_scrollbar(screen, viewport, content_height)

    def _render_tabs(self, screen):
        """The serif tab strip (Renderer.draw_tabs), whose rects become the three tab buttons' hit areas."""
        rects = dict(self.renderer.draw_tabs(screen, (("active", "Active"), ("dailies", "Dailies"),
                                                      ("completed", "Completed"), ("reputation", "Reputation")),
                                             self.active_tab, 20, 78, width=SCREEN_WIDTH - 40))
        self.active_tab_button = rects["active"]
        self.completed_tab_button = rects["completed"]
        self.dailies_tab_button = rects["dailies"]
        self.reputation_tab_button = rects["reputation"]

    #: Standing colours, Hostile red through Exalted gold. Keyed by tier id so a faction that is only ever
    #: Neutral still reads as deliberately neutral rather than as an unstyled default.
    TIER_COLOURS = {
        "hated": (180, 60, 60), "hostile": (190, 90, 70), "unfriendly": (190, 140, 80),
        "neutral": (190, 190, 190), "friendly": (120, 200, 120), "honored": (110, 200, 170),
        "revered": (120, 180, 240), "exalted": (235, 200, 110),
    }

    @staticmethod
    def _ellipsise(text, limit):
        """Cut on a word boundary with an ellipsis. A hard slice ends descriptions mid-word, which reads
        as a rendering bug rather than as a summary."""
        if len(text) <= limit:
            return text
        cut = text[:limit].rsplit(" ", 1)[0].rstrip(" ,.;:")
        return (cut or text[:limit]) + "..."

    def _render_reputation(self, screen):
        """One tab, every faction, one shared ladder.

        Deliberately a flat list rather than a list/detail split: a reputation entry is a name, a standing
        and a bar, and there is no second screen's worth of anything to show. Reuses the quest list's
        viewport, clipping and scrollbar unchanged, because this list is going to get long.
        """
        from world.faction_manager import get_faction_manager
        self._render_tabs(screen)
        self.quest_row_rects = []          # stop stale quest rows hit-testing on this tab
        self._rows = []
        self._section_buttons = []
        self.faction_row_rects = []

        factions = get_faction_manager().all_factions()
        if not factions:
            self.renderer.draw_text(screen, "You have not met anyone who keeps a record of you.",
                                    (20, 140), color=(150, 150, 150))
            self._list_viewport = pygame.Rect(0, 0, 0, 0)
            self._list_content_height = 0
            self._scroll_track = pygame.Rect(0, 0, 0, 0)
            return

        row_h = 76
        list_top, list_bottom = 130, SCREEN_HEIGHT - 50
        viewport = pygame.Rect(20, list_top, SCREEN_WIDTH - 40, list_bottom - list_top)
        self._list_viewport = viewport
        content_height = len(factions) * row_h
        self._list_content_height = content_height
        self.scroll_offset = max(0, min(self.scroll_offset, max(0, content_height - viewport.height)))

        screen.set_clip(viewport)
        y = list_top - self.scroll_offset
        for f in factions:
            from ui.scrollbar import GUTTER
            row = pygame.Rect(20, y, SCREEN_WIDTH - 40 - GUTTER, row_h - 8)
            # Recorded at its real position whether or not it is on screen, so the index stays aligned
            # with all_factions() regardless of scroll - same contract as quest_row_rects.
            self.faction_row_rects.append(row)
            if row.bottom >= viewport.top and row.top <= viewport.bottom:
                pygame.draw.rect(screen, (24, 24, 30), row)
                pygame.draw.rect(screen, (70, 70, 80), row, 1)
                tier = f.tier
                colour = self.TIER_COLOURS.get(tier["id"], COLOR_WHITE)
                if getattr(f, "secret", False):
                    # "????": only where you stand, never how far or why (Kyle, 15 Nov 2026)
                    self.renderer.draw_text(screen, f.name, (row.x + 12, row.y + 8), color=COLOR_WHITE)
                    self.renderer.draw_text(screen, f"Current Status: {tier['name']}", (row.x + 12, row.y + 36),
                                            color=colour, font_size=16)
                    y += row_h
                    continue
                self.renderer.draw_text(screen, f.name, (row.x + 12, row.y + 8), color=COLOR_WHITE)
                self.renderer.draw_text(screen, tier["name"], (row.x + 12, row.y + 36),
                                        color=colour, font_size=16)

                into, span = f.progress()
                bar = pygame.Rect(row.x + 230, row.y + 36, SCREEN_WIDTH - 40 - 230 - 150, 16)
                pygame.draw.rect(screen, (18, 18, 22), bar)
                fill = int(bar.width * max(0.0, min(1.0, into / span)))
                if fill:
                    pygame.draw.rect(screen, colour, pygame.Rect(bar.x, bar.y, fill, bar.height))
                pygame.draw.rect(screen, (90, 90, 100), bar, 1)

                # At Exalted there is no next threshold, so show the standing itself rather than "x/y"
                # against a span the player can no longer move through.
                label = f"{f.standing}" if f.next_tier is None else f"{into} / {span}"
                self.renderer.draw_text(screen, label, (bar.right + 14, row.y + 34),
                                        color=(170, 170, 180), font_size=16)
                if f.description:
                    self.renderer.draw_text(screen, self._ellipsise(f.description, 96),
                                            (row.x + 230, row.y + 10), color=(140, 140, 150), font_size=14)
            y += row_h
        screen.set_clip(None)
        self._render_scrollbar(screen, viewport, content_height)

    def _render_faction_detail(self, screen):
        """One faction, in full: who they are, where they stand with you, and what that standing buys.

        INFORMATION ONLY (Kyle, 2026-10-27). An earlier version listed what each tier unlocked. That is
        gone on purpose: reputation rewards will eventually span gear, crafting recipes, recruits, quests
        and whole zones unlocked, and a ladder that could only honestly show two potions and a companion
        would teach the player the wrong shape for the system. The gates still exist and still work - see
        data/factions/factions.json, rewards - they are simply not advertised here until there is a full
        picture to advertise.

        The body scrolls, because the lore runs past 720px on its own. The height is MEASURED first, by laying the same text out on a scratch surface, rather than drawn and
        clamped a frame later - a scrollbar that is wrong on the first frame of every open is worse than
        no scrollbar.
        """
        from world.faction_manager import get_faction_manager
        f = get_faction_manager().get(self.selected_faction_id)
        if f is None:
            self.selected_faction_id = None
            self.renderer.draw_button(screen, self.back_button, "Back")
            return
        painted = False
        if not getattr(f, "secret", False):
            painted = self._draw_faction_background(screen, self.selected_faction_id)
        self.renderer.draw_button(screen, self.back_button, "Back")
        text = self._shadowed_text if painted else self.renderer.draw_text
        if painted:
            # the painting is shaded where the text is, header included, and comes through at full strength below it
            # (Kyle, 19 Nov 2026: "I like this style better....just need to ensure it's readable")
            t0 = 206 if (f.leader or {}).get("acting_for") else 186
            body_h = self._draw_faction_body(pygame.Surface((1, 1)), f, 0, SCREEN_WIDTH - 90) + 20
            self._shade_text_region(screen, min(SCREEN_HEIGHT - 50, t0 - self.scroll_offset + body_h))

        tier = f.tier
        colour = self.TIER_COLOURS.get(tier["id"], COLOR_WHITE)
        text(screen, f.name, (20, 76), color=COLOR_WHITE, size="large")
        if f.home_name:
            text(screen, f.home_name, (20, 112), color=(196, 196, 206), font_size=16)
        # before Friendly the page is bare: who they are and where, nothing about their people or their story
        # (Kyle, 11 Dec 2026: "To prevent a lvl 1 from seeing details about each faction without even meeting them")
        led = (f.leader or {}) if self._knows_faction(f) else {}
        if led.get("name"):
            who = " ".join(x for x in (led.get("title"), led.get("name")) if x)
            where = led.get("location")
            text(screen, who, (20, 136), color=(232, 204, 150), font_size=18)
            if where:
                text(screen, where, (20, 158), color=(186, 186, 198), font_size=15)
            # A faction can be led by somebody standing in for an absent leader. Rendered as its own line
            # rather than buried in the lore, because "who actually runs this" and "whose chair it is" are
            # different questions and the tauren are currently the whole reason the distinction exists.
            act = led.get("acting_for") or {}
            if act.get("name"):
                for_who = " ".join(x for x in (act.get("title"), act.get("name")) if x)
                note = act.get("status", "")
                text(screen, f"acting for {for_who}" + (f" - {note}" if note else ""),
                     (20, 178), color=(190, 168, 148), font_size=15)

        if getattr(f, "secret", False):
            # a secret faction's page is its name and where you stand: no bar, no numbers, no background
            self.renderer.draw_text(screen, f"Current Status: {tier['name']}", (SCREEN_WIDTH - 420, 80),
                                    color=colour)
            # one cryptic line and nothing else (Kyle, 15 Nov 2026: "Give a cryptic ass description too")
            if getattr(f, "description", ""):
                self._draw_wrapped_text(screen, f.description, (20, 200), max_width=SCREEN_WIDTH - 90,
                                        color=(150, 140, 165), line_height=24)
            return
        into, span = f.progress()
        text(screen, tier["name"], (SCREEN_WIDTH - 420, 80), color=colour)
        bar = pygame.Rect(SCREEN_WIDTH - 420, 108, 300, 16)
        pygame.draw.rect(screen, (18, 18, 22), bar)
        fill = int(bar.width * max(0.0, min(1.0, into / span)))
        if fill:
            pygame.draw.rect(screen, colour, pygame.Rect(bar.x, bar.y, fill, bar.height))
        pygame.draw.rect(screen, (90, 90, 100), bar, 1)
        label = f"{f.standing}" if f.next_tier is None else f"{into} / {span}"
        text(screen, label, (bar.right + 12, 106), color=(206, 206, 216), font_size=16)

        top = 206 if (f.leader or {}).get("acting_for") else 186
        bottom = SCREEN_HEIGHT - 50
        viewport = pygame.Rect(20, top, SCREEN_WIDTH - 40, bottom - top)
        width = SCREEN_WIDTH - 90
        self._list_viewport = viewport

        scratch = pygame.Surface((1, 1))
        content_height = self._draw_faction_body(scratch, f, 0, width) + 20
        self._list_content_height = content_height
        self.scroll_offset = max(0, min(self.scroll_offset, max(0, content_height - viewport.height)))

        screen.set_clip(viewport)
        self._draw_faction_body(screen, f, top - self.scroll_offset, width, shadow=painted)
        screen.set_clip(None)
        self._render_scrollbar(screen, viewport, content_height)

    _faction_bg_cache = {}

    def _draw_faction_background(self, screen, faction_id):
        """The faction's own painting behind its page (Kyle, 19 Nov 2026: "like a 'background card' but on the
        faction page, very opaque and unique for each one"; docs/faction_art_prompts.md). Drawn solid and cropped to
        cover the page, with a dark band from the top and a darker one over the body so the text reads; the painting
        stays strong in between. A faction with no painting yet keeps the plain page; the secret one never gets one."""
        from pathlib import Path
        key = (faction_id, SCREEN_WIDTH, SCREEN_HEIGHT)
        surf = self._faction_bg_cache.get(key)
        if surf is None and key not in self._faction_bg_cache:
            path = Path(__file__).resolve().parent.parent.parent / "assets" / "ui" / "factions" / f"bg_{faction_id}.png"
            surf = None
            if path.exists():
                try:
                    img = pygame.image.load(str(path)).convert()
                    top = 60
                    area_w, area_h = SCREEN_WIDTH, SCREEN_HEIGHT - top
                    scale = max(area_w / img.get_width(), area_h / img.get_height())
                    img = pygame.transform.smoothscale(img, (int(img.get_width() * scale) + 1,
                                                             int(img.get_height() * scale) + 1))
                    ox, oy = (img.get_width() - area_w) // 2, (img.get_height() - area_h) // 3
                    surf = pygame.Surface((area_w, area_h))
                    surf.blit(img, (-ox, -oy))
                    # a light, even dim; the text region gets its own shade each frame (_shade_text_region)
                    shade = pygame.Surface((area_w, area_h), pygame.SRCALPHA)
                    shade.fill((6, 6, 10, 40))
                    surf.blit(shade, (0, 0))
                except (pygame.error, OSError):
                    surf = None
            self._faction_bg_cache[key] = surf
        if surf is None:
            return False
        screen.blit(surf, (0, 60))
        return True

    _text_shade_cache = {}

    def _shade_text_region(self, screen, text_bottom):
        """Darken the painting from the header down to just past the text, then fade it out over 140px, so the text
        reads and the painting below it stays bright."""
        text_bottom = max(200, int(text_bottom) + 16)
        key = (text_bottom, SCREEN_WIDTH)
        surf = self._text_shade_cache.get(key)
        if surf is None:
            fade = 140
            h = min(SCREEN_HEIGHT - 60, text_bottom - 60 + fade)
            surf = pygame.Surface((SCREEN_WIDTH, h), pygame.SRCALPHA)
            for yy in range(h):
                gy = 60 + yy
                a = 150 if gy <= text_bottom else int(150 * max(0.0, 1 - (gy - text_bottom) / fade))
                pygame.draw.line(surf, (6, 6, 10, a), (0, yy), (SCREEN_WIDTH, yy))
            if len(self._text_shade_cache) > 64:
                self._text_shade_cache.clear()
            self._text_shade_cache[key] = surf
        screen.blit(surf, (0, 60))

    def _shadowed_text(self, screen, text, pos, color=COLOR_WHITE, **kw):
        """draw_text with a dark outline all round and a soft drop shadow, for text over a painting."""
        x, y = pos
        dark = (0, 0, 0)
        self.renderer.draw_text(screen, text, (x + 2, y + 3), color=dark, **kw)
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1)):
            self.renderer.draw_text(screen, text, (x + dx, y + dy), color=dark, **kw)
        self.renderer.draw_text(screen, text, (x, y), color=color, **kw)

    @staticmethod
    def _knows_faction(f):
        """Friendly or better: the player has met these people. Before that the page is bare."""
        try:
            return f.tier_index() >= f.tier_index("friendly")
        except Exception:
            return True

    def _draw_faction_body(self, screen, f, y, width, shadow=False):
        """Lay out the faction's background. Called twice per frame - once on a scratch surface to
        measure, once on the real one to draw - so it must be free of side effects.

        THREE OPENINGS (Kyle, 11 Dec 2026: "Unlocks at friendly, then revered, then Exalted. That way people who
        don't even know the faction won't have a lot of detail"): before Friendly, only the one-line description;
        at Friendly the leader's words and the background; then what they tell their trusted friends at Revered and
        at Exalted."""
        if not self._knows_faction(f):
            if getattr(f, "description", ""):
                y = self._draw_wrapped_text(screen, f.description, (20, y), max_width=width,
                                            color=(226, 226, 232) if shadow else (185, 185, 190), line_height=22,
                                            shadow=shadow)
                y += 16
            return self._draw_wrapped_text(screen, "You don't know these people yet. More opens at Friendly.",
                                           (20, y), max_width=width,
                                           color=(150, 150, 160) if shadow else (120, 120, 128), line_height=22,
                                           shadow=shadow)
        line = (f.leader or {}).get("line")
        if line:
            y = self._draw_wrapped_text(screen, f'"{line}"', (20, y), max_width=width,
                                        color=(232, 212, 165) if shadow else (190, 175, 140), line_height=24,
                                        shadow=shadow)
            y += 18
        if f.lore:
            (self._shadowed_text if shadow else self.renderer.draw_text)(screen, "Background", (20, y),
                                                                         color=COLOR_GOLD)
            y += 30
            for para in f.lore:
                y = self._draw_wrapped_text(screen, para, (20, y), max_width=width,
                                            color=(226, 226, 232) if shadow else (185, 185, 190), line_height=22,
                                            shadow=shadow)
                y += 12
            y += 10
        # what the faction tells its trusted friends: Revered, then Exalted. The next locked one says where it opens.
        for tid, title, text in (("revered", "Revered", getattr(f, "lore_revered", "")),
                                 ("exalted", "Exalted", getattr(f, "lore_exalted", ""))):
            if not text:
                continue
            if f.tier_index() >= f.tier_index(tid):
                (self._shadowed_text if shadow else self.renderer.draw_text)(screen, title, (20, y), color=COLOR_GOLD)
                y += 30
                for para in ([text] if isinstance(text, str) else list(text)):
                    y = self._draw_wrapped_text(screen, para, (20, y), max_width=width,
                                                color=(226, 226, 232) if shadow else (185, 185, 190), line_height=22,
                                                shadow=shadow)
                    y += 12
                y += 10
            else:
                y = self._draw_wrapped_text(screen, f"More of their story opens at {title}.", (20, y),
                                            max_width=width, color=(150, 150, 160) if shadow else (120, 120, 128),
                                            line_height=22, shadow=shadow)
                y += 12
                break

        return y

    def _render_scrollbar(self, screen, viewport, content_height):
        """Thin vertical track + thumb along the list's right edge - the
        only on-screen signal that more quests exist below the fold, so
        a long list doesn't just quietly end with no indication there's
        more (which was effectively the old bug's experience even after
        adding scroll input: technically scrollable, but nothing tells
        the player that)."""
        if content_height <= viewport.height:
            self._scroll_track = pygame.Rect(0, 0, 0, 0)
            return  # everything fits - no scrollbar needed, matches how a real scrollbar hides itself

        from ui.scrollbar import ScrollBar, WIDTH
        track = ScrollBar.track_for(viewport)
        track_x = track.x
        self._scroll_track = track
        pygame.draw.rect(screen, (40, 40, 48), track, border_radius=4)

        thumb_h = max(24, int(viewport.height * (viewport.height / content_height)))
        max_scroll = content_height - viewport.height
        scroll_frac = (self.scroll_offset / max_scroll) if max_scroll > 0 else 0
        thumb_y = viewport.top + int((viewport.height - thumb_h) * scroll_frac)
        thumb = pygame.Rect(track_x, thumb_y, WIDTH, thumb_h)
        pygame.draw.rect(screen, (150, 140, 100), thumb, border_radius=4)

    @staticmethod
    def _fit_summary(summary, note, width, size):
        """The row's one line of objectives, kept inside the row: whole objectives as far as they fit, then
        "and N more" (a hunt with five kinds ran off the right of the screen)."""
        from ui import theme
        font = pygame.font.Font(theme.FONT_REGULAR, size)
        if font.size(summary + note)[0] <= width:
            return summary + note
        parts = summary.split("  |  ")
        for keep in range(len(parts) - 1, 0, -1):
            line = "  |  ".join(parts[:keep]) + f"  |  and {len(parts) - keep} more" + note
            if font.size(line)[0] <= width:
                return line
        line = parts[0]
        while line and font.size(line + "..." + note)[0] > width:
            line = line[:-1]
        return line.rstrip() + "..." + note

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

    #: Detail layout: objectives/story on the left, rewards (with the gear choices) on the right, so the gear you can
    #: pick stays visible while you read the quest instead of only appearing on the accept/turn-in dialogs.
    LEFT_W = 600
    RIGHT_X = 660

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
        if objective.objective_type == ObjectiveType.EXPLORE and objective.target:
            zone = str(objective.target).replace('_', ' ').title()
            spot = getattr(objective, "label", None)
            return f"Go to: {spot} ({zone})" if spot else f"Go to: {zone}"
        return ""

    def _render_detail(self, screen):
        quest = self.quest_mgr.quests.get(self.selected_quest_id)
        self.renderer.draw_button(screen, self.back_button, "Back")
        if quest is None:
            return

        self.renderer.draw_text(screen, quest.title, (20, 130), color=COLOR_WHITE, size="large")
        y = self._draw_wrapped_text(screen, quest.description, (20, 175), max_width=self.LEFT_W,
                                    color=(180, 180, 180), line_height=22)

        y += 14
        self.renderer.draw_text(screen, "Objectives:", (20, y), color=COLOR_GOLD)
        y += 30
        for o in quest.objectives:
            if o.objective_type == ObjectiveType.STORY:
                continue
            label = self._talk_label(quest, o) if o.objective_type == ObjectiveType.DIALOGUE else o.display_label()
            done = o.is_complete()
            color = (120, 220, 140) if done else COLOR_WHITE
            check = "[X]" if done else "[ ]"
            if o.objective_type == ObjectiveType.DIALOGUE:
                # progress/count are meaningless here, real progress is topics_asked vs topics.
                progress_text = f"{len(o.topics_asked)}/{len(o.topics)}"
            else:
                progress_text = f"{o.progress}/{o.count}"
            self.renderer.draw_text(screen, f"{check} {label}: {progress_text}", (36, y), color=color)
            y += 26
            if not done:
                where = self._where_to_find(o)
                if where:
                    y = self._draw_wrapped_text(screen, where, (56, y), max_width=self.LEFT_W - 40,
                                                color=(120, 170, 230), line_height=20, font_size=15)
                    y += 6

        # The level range and the hand-in line sit in the footer beside the Abandon button, so a long quest's
        # objectives never run underneath them (Kyle, 3 Dec 2026: "stuff running off UI").
        level_text = f"Level range: {quest.level_min}"
        if quest.level_max and quest.level_max != quest.level_min:
            level_text += f" - {quest.level_max}"
        elif quest.level_max:
            level_text = f"Level {quest.level_min}"
        fy = SCREEN_HEIGHT - 66
        sharing = self._can_share(quest)
        fx = 430 if sharing else 240                 # past the Share button while there's one
        self.renderer.draw_text(screen, level_text, (fx, fy), color=(150, 150, 150), font_size=16)
        if quest.status == QuestStatus.READY_TO_TURN_IN:
            collector = ""
            if getattr(quest, "callboard", None):
                collector = "any callboard"
            elif quest.collector_npc_id != quest.giver_npc_id:
                from world.quest_locator import npc_place
                collector = npc_place(quest.collector_npc_id)
            line = (f"Ready to turn in. Hand it in at {collector}." if collector
                    else "Ready to turn in. Return to the quest giver.")
            if sharing:
                line = self.renderer.truncate(line, self.LEFT_W + 20 - fx, font_size=16)
            self.renderer.draw_text(screen, line, (fx, fy + 24), color=COLOR_GOLD, font_size=16)

        self._render_rewards(screen, quest)

        if quest.status in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN):
            if self.abandon_confirm_pending:
                self.renderer.draw_text(screen, "Abandon this quest? All progress will be lost.",
                                        (20, SCREEN_HEIGHT - 105), color=(240, 140, 140))
                self.renderer.draw_button(screen, self.abandon_yes_button, "Yes, abandon", color=(120, 40, 40))
                self.renderer.draw_button(screen, self.abandon_no_button, "Keep it")
            else:
                self.renderer.draw_button(screen, self.abandon_button, "Abandon Quest", color=(110, 40, 40))
                if sharing:
                    self.renderer.draw_button(screen, self.share_button, "Share Quest")
                    if self.notice:
                        self.renderer.draw_text(screen, self.renderer.truncate(self.notice, self.LEFT_W, font_size=16),
                                                (20, SCREEN_HEIGHT - 100), font_size=16, color=(240, 200, 140))

    @staticmethod
    def _can_share(quest):
        """True when the quest can go to your co-op group right now (coop/quests.py)."""
        try:
            from coop.quests import get_shares
            return get_shares().can_share(quest)
        except Exception:                                       # noqa: BLE001
            return False

    def _render_rewards(self, screen, quest):
        """Right column: XP/gold, then the real gear choices (same fixed set the turn-in screen will offer)."""
        x = self.RIGHT_X
        y = 130
        from combat.difficulty import party_average_level
        player = self.state_manager.player
        # Party average, matching what the turn-in will actually pay.
        player_level = party_average_level(
            self.state_manager.get_party(), fallback=player.level if player else 1)
        self.renderer.draw_text(screen, "Rewards:", (x, y), color=COLOR_GOLD, size="large")
        y += 36
        bits = [f"{quest.get_scaled_exp_reward(player_level)} XP"] if quest.reward_exp else []
        if quest.reward_gold:
            bits.append(coins(quest.reward_gold))
        marks = (getattr(quest, "callboard", None) or {}).get("marks")
        if marks:
            bits.append(f"{marks} Waymarks")
        line = "     ".join(bits)
        self.renderer.draw_text(screen, line, (x, y))
        y += 34

        if quest.gear_reward_gear_level is None and not quest.unique_item_defs:
            return
        choices = []
        if player and quest.status != QuestStatus.COMPLETED:
            try:
                from entities.loot_generator import LootGenerator
                choices = quest.get_gear_choices(LootGenerator(), player.char_class)
            except Exception:
                choices = []
        if not choices:
            self.renderer.draw_text(screen, "Choice of gear on completion", (x, y), color=(170, 170, 170))
            return
        self.renderer.draw_text(screen, "Choose one on turn-in:", (x, y), color=(170, 170, 170), font_size=16)
        y += 26
        gap = 10
        card_w = (SCREEN_WIDTH - x - 20 - gap) // 2
        card_h = 150
        for i, choice in enumerate(choices[:6]):
            rect = pygame.Rect(x + (i % 2) * (card_w + gap), y + (i // 2) * (card_h + gap), card_w, card_h)
            if rect.bottom > SCREEN_HEIGHT - 10:
                break
            self._render_gear_card(screen, choice, rect)

    def _render_gear_card(self, screen, choice, rect):
        item = choice.item
        pygame.draw.rect(screen, (26, 26, 32), rect)
        pygame.draw.rect(screen, item.get_rarity_color(), rect, 2)
        y = self._draw_wrapped_text(screen, item.name, (rect.x + 8, rect.y + 7), max_width=rect.width - 16,
                                    color=item.get_rarity_color(), line_height=20)
        # what kind of thing it is, the offer's own words: the label alone is often just the item's name again
        from ui.screens.quest_dialog_screen import QuestDialogScreen
        self.renderer.draw_text(screen, QuestDialogScreen._kind_line(choice), (rect.x + 8, y), color=(120, 120, 130),
                                font_size=12)
        y += 20
        parts = []
        if item.armor_value:
            parts.append(f"Armor {item.armor_value}")
        if getattr(item, "weapon_damage_max", None):
            parts.append(f"Dmg {item.weapon_damage_min}-{item.weapon_damage_max}")
        if parts:
            self.renderer.draw_text(screen, "   ".join(parts), (rect.x + 8, y), font_size=15)
            y += 20
        stat_names = {"strength": "Str", "agility": "Agi", "intellect": "Int", "stamina": "Sta", "spirit": "Spi"}
        stats = [f"+{v} {stat_names.get(k, k.replace('_', ' ').title())}" for k, v in item.primary_stats.items()]
        for k, v in (getattr(item, "secondary_stats", None) or {}).items():
            from entities.power_scale import item_stat_label
            stats.append(f"+{v} {item_stat_label(k)}")
        if stats:
            self._draw_wrapped_text(screen, "  ".join(stats), (rect.x + 8, y), max_width=rect.width - 16,
                                    line_height=19, font_size=15)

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

    def _draw_wrapped_text(self, screen, text, pos, max_width, color=COLOR_WHITE, line_height=24, font_size=None,
                           shadow=False):
        """Word-wrap text at pos; returns the y just below the last line (pos[1] if text is empty)."""
        x, y = pos
        if not text:
            return y
        font = self.renderer.font_normal
        lines = []
        # a line break in the text starts a new line, and a blank line is a paragraph gap: the font has no glyph for
        # "\n" and drew two boxes mid-sentence (Kyle's screenshot of Beyond the Valley, 4 Dec 2026)
        for para in text.split("\n"):
            current = ""
            for word in para.split(" "):
                test = f"{current} {word}".strip()
                width = font.size(test)[0]
                if font_size:
                    width = int(width * font_size / 20)
                if width > max_width and current:
                    lines.append(current)
                    current = word
                else:
                    current = test
            lines.append(current)
        while lines and not lines[-1]:
            lines.pop()

        draw = self._shadowed_text if shadow else self.renderer.draw_text
        for line in lines:
            if font_size:
                draw(screen, line, (x, y), color=color, font_size=font_size)
            else:
                draw(screen, line, (x, y), color=color)
            y += line_height
        return y
