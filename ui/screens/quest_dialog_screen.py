"""
QuestDialogScreen - the actual conversation UI when the player talks to
a quest-giving NPC. Handles three real cases, checked in this priority
order (matches QuestManager.get_indicator_for_npc's same priority -
collect what's ready before offering something new):

1. A quest is READY_TO_TURN_IN at this NPC -> show turn_in_text, the
   reward summary (XP/gold, scaled XP shown for real), and if the quest
   has a gear reward, a fixed 4-way choice (see world/quest.py
   build_reward_gear_set). Turning in immediately unlocks the next
   quest in the chain (if any), which then shows as a fresh "new quest"
   screen in the SAME dialog session - matches Kyle's "kill vile
   familiars, then kill the boss" chain reading as one continuous
   conversation with the guard, not two separate menu trips.
2. Otherwise, a new quest is offerable -> show accept_text, description,
   level requirement (greyed out with a clear reason if the player is
   under level_min), and Accept/Decline.
3. Otherwise -> the NPC's plain greeting (ambient NPCs) or a generic
   line (vendors), same text the old toast-only interaction showed -
   this screen is a strict superset of that behavior, not a replacement
   that loses the plain-greeting case.
"""
import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_GOLD
from core.game_states import GameState
from entities.coins import coins
from ui.screens.base_screen import BaseScreen
from world.quest import QuestStatus
from world.travel_manager import get_travel_manager, services_for_npc
from ui import kit
from ui.quest_page import FOOT, PAGE, WIDE, X, QuestPage
from ui.market_widgets import draw_icon
from ui import backdrops as _bd


_QUEST_ITEM_NAMES = None


def _quest_item_name(item_id):
    """Display name for a quest item id, or None.

    Quest objectives store an item_id ("tan_hex_fetish") while the item is
    really called "Hex Fetish" - printing the raw id slugified produced
    "Collect 5 tan hex fetishes" in the objectives block. The names live
    beside the drop tables in data/creatures/quest_drops.json, keyed by
    item_id, so they are read once and cached here rather than threading an
    item lookup through the UI.
    """
    global _QUEST_ITEM_NAMES
    if _QUEST_ITEM_NAMES is None:
        _QUEST_ITEM_NAMES = {}
        import json as _json
        from pathlib import Path as _Path
        root = _Path(__file__).resolve().parents[2]
        # The drop tables FIRST (setdefault keeps the first name found), then every quest file:
        # an item a quest HANDS you (grant_items) is named there and nowhere else, so every
        # "Deliver" objective was printing its id - "Deliver ab collapse log."
        # The harvest finds' starters (world/harvest_finds.py) begin quests from a gather, so they're named there.
        sources = [root / "data/creatures/quest_drops.json", root / "data/gathering/harvest_finds.json",
                   root / "data/items/class_weapons.json"]          # what starts each class weapon's chain
        sources += sorted((root / "data/quests").glob("*.json"))
        for path in sources:
            try:
                blob = _json.loads(path.read_text(encoding="utf-8"))
            except Exception:
                continue
            stack = [blob]
            while stack:
                node = stack.pop()
                if isinstance(node, dict):
                    if node.get("item_id") and node.get("name"):
                        _QUEST_ITEM_NAMES.setdefault(node["item_id"], node["name"])
                    # a mail starter's letter is {"item": {"id", "name"}} (data/quests/mail_starters.json): without
                    # this, "Deliver mcq mornstride letter."
                    _it = node.get("item")
                    if isinstance(_it, dict) and _it.get("id") and _it.get("name"):
                        _QUEST_ITEM_NAMES.setdefault(_it["id"], _it["name"])
                    stack.extend(node.values())
                elif isinstance(node, list):
                    stack.extend(node)
    name = _QUEST_ITEM_NAMES.get(item_id)
    if name:
        return name
    # A GATHER objective can name a gathered MATERIAL ("herb_bruiseweed") rather than a quest
    # drop, and that id lives in the materials table, not beside the drop tables. Without this
    # the objective printed the id with its underscores swapped for spaces: "herb bruiseweed".
    try:
        from world.gathering_manager import get_gathering_node_manager
        material = get_gathering_node_manager().make_material_instance(item_id)
        if material is not None and getattr(material, "name", None):
            _QUEST_ITEM_NAMES[item_id] = material.name
            return material.name
    except Exception:
        pass
    return None



#: first words of explore labels that are already instructions, so the objective line doesn't prefix "Find"
_IMPERATIVE = {"Look", "Stand", "Walk", "Find", "Take", "Read", "Search", "Climb", "Go", "Listen", "Sit", "See", "Get",
               "Mark", "Watch", "Ride", "Cross", "Follow", "Visit", "Press", "Finish", "Put", "Keep", "Set", "Scout",
               "Count", "Cut", "Wade", "Tie", "Lay", "Touch", "Light", "Kneel", "Wait", "Enter", "Reach", "Check",
               "Hold", "Show", "Leave", "Climb", "Swim", "Speak", "Ask", "Bring", "Pour", "Burn", "Place", "Ring"}

class QuestDialogScreen(QuestPage, BaseScreen):
    def __init__(self, state_manager, npc):
        super().__init__(state_manager)
        self.npc = npc
        self.npc_id = getattr(npc, "vendor_id", None) or getattr(npc, "npc_id", None)
        # Vendors get a Shop/Leave choice in greeting mode instead of just
        # Close - detected via vendor_id rather than isinstance so this
        # doesn't need to import VendorNPC (keeps this screen decoupled
        # from world/vendor_manager.py the same way it already is from
        # AmbientNPC/RecruitNPC).
        self.is_vendor = hasattr(npc, "vendor_id")
        self.is_banker = bool(getattr(npc, "is_banker", False))
        # Travel services this NPC offers (innkeeper bind, flight master, riding trainer, mount vendor) -
        # see world/travel_manager.py. Shown as extra buttons in greeting mode.
        self.services = services_for_npc(npc)
        # every innkeeper sells food and water, whether or not they're down as a shopkeeper (world/inn_pantry.py)
        self.shop_npc = npc
        if "inn" in self.services and not self.is_vendor:
            from world import inn_pantry
            self.shop_npc, self.is_vendor = inn_pantry.shop_of(npc), True
        # A CALLBOARD (world/callboard.py; Kyle, 3 Dec 2026: "we need to have it separated into tabs"): always the
        # pick list, under Zones / Crafting / Dungeons tabs, the zone dailies grouped under each zone's name
        from world import callboard as _cb
        self.is_board = _cb.is_board(self.npc_id)
        self.board_tab = _cb.tabs_for(self.npc_id)[0][0] if self.is_board else "zone"
        self.board_zone = None
        self.tab_rects = []
        self.zone_rects = []
        self.card_rects = []
        self.board_note = None

        # Which "mode" this screen is currently showing - recomputed in
        # _refresh() rather than decided once in __init__, since turning
        # a quest in can immediately reveal a next-chain quest to offer
        # within the same NPC conversation (see module docstring).
        self.mode = None       # "menu" | "turn_in" | "offer" | "greeting" | "dialogue"
        self.active_quest = None
        # The pick list shown when this NPC has more than one thing to do.
        # menu_entries is [(kind, quest)] with kind "turn_in" or "offer";
        # came_from_menu drives the Back button, so drilling into a quest
        # and backing out returns to the list rather than the overworld.
        self.menu_entries = []
        self.menu_rects = []
        self.menu_visible = []
        self.menu_scroll = 0
        # Offer-panel prose scroll. The reward cards are pinned to the
        # bottom, so a quest whose text is longer than the space above
        # them scrolls rather than pushing the cards off the panel.
        self.offer_scroll = 0
        self.offer_max_scroll = 0
        self.menu_max_scroll = 0
        self.came_from_menu = False
        self.back_button = pygame.Rect(X, FOOT, 110, 46)
        self.gear_choice_stage = False  # True = showing the 4-way gear picker instead of the summary
        self.selected_gear_index = None
        self.result_message = None  # transient confirmation text ("You received...")

        # DIALOGUE-mode state (see world/quest_dialogue.py). selected_topic
        # is which topic's response is currently being shown, or None for
        # the topic-picker list itself; topic_button_rects is rebuilt each
        # render, index-aligned to the topic list for click hit-testing,
        # same pattern quest_row_rects uses elsewhere.
        self.selected_topic = None
        self.topic_button_rects = []

        self.close_button = pygame.Rect(PAGE.right - 128, FOOT, 110, 46)
        mid = PAGE.centerx
        self.accept_button = pygame.Rect(mid - 212, FOOT, 200, 46)
        self.decline_button = pygame.Rect(mid + 12, FOOT, 200, 46)
        self.turn_in_button = pygame.Rect(mid - 115, FOOT, 230, 46)
        self.gear_choice_rects = []  # built in _build_gear_choice_rects, 4 slots
        self.dialogue_back_button = pygame.Rect(X, FOOT, 160, 46)
        # Same size/position as accept/decline - greeting mode never shows
        # both the quest pair and the shop pair at once (a vendor with
        # quest business shows "offer"/"turn_in" mode instead, same as
        # any other quest giver), so reusing the layout is safe.
        self.shop_button = pygame.Rect(SCREEN_WIDTH // 2 - 220, SCREEN_HEIGHT - 90, 200, 50)
        self.leave_button = pygame.Rect(SCREEN_WIDTH // 2 + 20, SCREEN_HEIGHT - 90, 200, 50)

        self._refresh()

    @property
    def quest_mgr(self):
        """Always resolves the LIVE singleton rather than caching a
        reference - see QuestJournalScreen.quest_mgr's docstring for the
        full real bug this pattern fixes (the manager gets REPLACED, not
        mutated, by character creation and load_game). Lower risk here
        since this screen is rebuilt per NPC interaction anyway, but the
        cost of using a live property instead of a cached attribute is
        zero, so there's no reason to leave this one exposed to the same
        class of bug."""
        from world.quest_manager import get_quest_manager
        return get_quest_manager()

    def _refresh(self):
        """Recompute what this screen should be showing right now. Called
        on init and after every accept/turn-in action, so the dialog
        always reflects live quest state rather than a snapshot taken
        when the player first walked up."""
        self.gear_choice_stage = False
        self.selected_gear_index = None
        # A different quest starts at the top of its own text, or the
        # second quest on an NPC opens halfway down the first one's.
        self.offer_scroll = 0

        # FETCH / DELIVER progress is read off the bag; bring it up to date so a quest whose items the player
        # just collected (or was just handed on accept) is turn-in-ready the moment we look.
        player = getattr(self.state_manager, "player", None)
        if player is not None:
            self.quest_mgr.refresh_gather_progress(player)
        self.quest_mgr.viewer = player              # a specialisation quest asks about this character's trade

        turn_ins = self.quest_mgr.get_turn_in_ready_quests(self.npc_id)
        offerable_now = self.quest_mgr.get_offerable_quests(self.npc_id)

        # A GIVER WITH SEVERAL QUESTS USED TO SHOW EXACTLY ONE. This method
        # took turn_ins[0] / offerable[0] and dropped the rest on the floor,
        # so a player had to accept, walk away, and re-open the dialog once
        # per quest to discover there was more. 263 of the game's 450 quest
        # givers offer more than one quest and the worst offer TWELVE, so
        # that is not an edge case - it is most of them.
        #
        # When there is more than one thing to do here, the screen now opens
        # on a pick list instead (Kyle, 6 Nov: "build a UI for when a quest
        # giver offers multiple quests so the player can choose"). Turn-ins
        # are listed above offers, because handing in finished work before
        # taking more is what a player expects and what WoW does.
        self.menu_entries = ([("turn_in", q) for q in turn_ins]
                             + [("offer", q) for q in offerable_now])
        if self.is_board:
            self.menu_entries = self._board_entries(turn_ins, offerable_now)
            self.mode = "menu"
            self.active_quest = None
            self.came_from_menu = False
            return
        # WHAT THEY DO FOR A LIVING COMES FIRST. A flight master, an innkeeper or a shopkeeper with a quest opens on the
        # list too, with Fly or Shop as its first row, however few quests there are. One quest used to open by itself and
        # take the whole screen (Kyle, 23 Dec 2026: "move quests off wind riders so the quest doesn't override the
        # flight button").
        work = self._work_rows()
        if work:
            self.menu_entries += [("dialogue", q) for q in self.quest_mgr.get_in_progress_dialogue_quests(self.npc_id)]
        if len(self.menu_entries) > 1 or (work and self.menu_entries):
            self.menu_entries = work + self.menu_entries
            self.mode = "menu"
            self.active_quest = None
            self.came_from_menu = False
            return

        # Only one thing left here, so there is no list to go back to -
        # clear the flag or the Back button lingers and does nothing.
        self.came_from_menu = False

        if turn_ins:
            self.mode = "turn_in"
            self.active_quest = turn_ins[0]
            return

        # DIALOGUE quests need their own mode on a return visit - see
        # get_in_progress_dialogue_quests's docstring for why this can't
        # just fall through to "greeting" the way every other in-progress
        # quest type correctly does.
        in_progress_dialogue = self.quest_mgr.get_in_progress_dialogue_quests(self.npc_id)
        if in_progress_dialogue:
            self.mode = "dialogue"
            self.active_quest = in_progress_dialogue[0]
            return

        offerable = self.quest_mgr.get_offerable_quests(self.npc_id)
        if offerable:
            self.mode = "offer"
            self.active_quest = offerable[0]
            return

        self.mode = "greeting"
        self.active_quest = None

    def _board_entries(self, turn_ins, offers):
        """The board's list for the open tab: hand-ins first, then offers; the zone tab grouped under zone headers."""
        from world import callboard as _cb
        tab = self.board_tab
        rows = [("turn_in", q) for q in turn_ins if _cb.info(q).get("tab") == tab]
        rows += [("offer", q) for q in offers if _cb.info(q).get("tab") == tab]
        if tab != "zone":
            return rows
        out, last = [], None
        for kind, q in sorted(rows, key=lambda r: (_cb.zone_name(_cb.info(r[1]).get("zone")),
                                                   0 if r[0] == "turn_in" else 1,
                                                   _cb.info(r[1]).get("slot", 0))):
            z = _cb.zone_name(_cb.info(q).get("zone"))
            if z != last:
                out.append(("header", z))
                last = z
            out.append((kind, q))
        return out

    def _render_board_tabs(self, screen, y):
        from ui import theme
        from world import callboard as _cb
        self.tab_rects = []
        x = 40
        for key, label in _cb.tabs_for(self.npc_id):
            rect = pygame.Rect(x, y, 158, 34)
            on = key == self.board_tab
            self.renderer.draw_panel(screen, rect, selected=on, inset=not on, studs=False)
            if on:
                pygame.draw.line(screen, (90, 170, 255), (rect.x + 8, rect.bottom - 3), (rect.right - 8, rect.bottom - 3), 2)
            f = pygame.font.Font(theme.FONT_BOLD if on else theme.FONT_REGULAR, 16)
            g = f.render(label, True, theme.TEXT_HEADING if on else theme.TEXT_DIM)
            icon = self._tab_icon(key)
            if icon is not None:
                w = icon.get_width() + 6 + g.get_width()
                x0 = rect.centerx - w // 2
                if not on:
                    icon = icon.copy()
                    icon.set_alpha(150)
                screen.blit(icon, (x0, rect.centery - icon.get_height() // 2))
                screen.blit(g, (x0 + icon.get_width() + 6, rect.centery - g.get_height() // 2))
            else:
                screen.blit(g, g.get_rect(center=rect.center))
            self.tab_rects.append((rect, key))
            x += 166
        hrs = int(_cb.hours_left())
        g = pygame.font.Font(theme.FONT_ITALIC, 14).render(
            f"The board turns over in {hrs} market hour{'s' if hrs != 1 else ''}.  " +
            (f"Each notice can be done {_cb.REPEATS} times a day." if _cb.repeats(self.board_tab) == _cb.REPEATS
             else "One a day: its run can only be entered once each market day."), True, theme.TEXT_DIM)
        screen.blit(g, (SCREEN_WIDTH - 40 - g.get_width(), 44))
        return y + 46

    def _backdrop_key(self):
        """The painting behind this dialog (ui/backdrops.py): a board's tab, or the adventurer's desk."""
        if self.is_board:
            return {"zone": "cb_world", "craft": "cb_craft", "gather": "cb_gather", "dungeon": "cb_heroic",
                    "timewalk": "cb_timewalk"}.get(self.board_tab, "cb_world")
        return "menu_desk"

    # ------------------------------------------------------------------------------------------- the callboard
    _BLUE = (90, 170, 255)
    _TAB_ICONS = {"zone": "cb_tab_world", "craft": "cb_tab_craft", "gather": "cb_tab_gather",
                  "dungeon": "cb_tab_heroic", "timewalk": "cb_tab_timewalk",
                  "guild": "cb_tab_guild"}
    _tab_icon_cache = {}

    def _tab_icon(self, key):
        """The board tab's little picture (assets/icons/ui/cb_tab_*.png), or None."""
        if key not in self._tab_icon_cache:
            path = f"assets/icons/ui/{self._TAB_ICONS.get(key, '')}.png"
            try:
                self._tab_icon_cache[key] = pygame.transform.smoothscale(
                    pygame.image.load(path).convert_alpha(), (24, 24))
            except Exception:                           # noqa: BLE001 - a tab without its art still works
                self._tab_icon_cache[key] = None
        return self._tab_icon_cache[key]

    @staticmethod
    def _notice_kind(quest):
        from world.quest import ObjectiveType
        cb = getattr(quest, "callboard", None) or {}
        b = cb.get("bundle")
        if b:
            return {"master_craft": "Master crafter", "jack": "Jack of all trades", "mixed": "Mixed bundle",
                    "master_gather": "Master gatherer", "provisioner": "Provisioner"}.get(b, "Bundle")
        if cb.get("tab") == "craft":
            return cb.get("trade", "craft").capitalize() + (" order, two parts" if cb.get("pair") else " order")
        if cb.get("tab") == "gather":
            return cb.get("trade", "gathering").capitalize()
        if cb.get("tab") == "dungeon":
            return "Heroic dungeon"
        if cb.get("tab") == "timewalk":
            return "Timewalking"
        if cb.get("group"):
            return "Group: elite"
        kinds = {o.objective_type for o in quest.objectives}
        if ObjectiveType.FETCH in kinds or ObjectiveType.GATHER in kinds:
            return "Gather"
        if ObjectiveType.EXPLORE in kinds:
            return "Go here"
        return "Hunt"

    def _board_state(self, quest):
        from world import callboard as _cb
        from world.quest import QuestStatus
        if quest.status == QuestStatus.READY_TO_TURN_IN:
            return "ready"
        if quest.status == QuestStatus.ACTIVE:
            return "held"
        return "closed" if _cb.why_not(self.quest_mgr, quest) else "offer"

    @staticmethod
    def _wrap_on_card(screen, text, font, x, y, width, color, line_h, max_lines):
        """Word-wrap text by its measured width; returns the y under the last line drawn."""
        lines, line = [], ""
        for w in (text or "").split():
            test = (line + " " + w).strip()
            if font.size(test)[0] > width and line:
                lines.append(line)
                line = w
            else:
                line = test
        if line:
            lines.append(line)
        for ln in lines[:max_lines]:
            screen.blit(font.render(ln, True, color), (x, y))
            y += line_h
        return y

    def _objective_line(self, o):
        from world.quest import ObjectiveType
        from world import callboard as _cb
        label = o.label or o.display_label()
        if o.objective_type == ObjectiveType.EXPLORE:
            return label
        if _cb.is_goods(o.target) and "(" in label:
            label = label[:label.rindex("(")].strip()
        if label[:1].isdigit() or o.count <= 1:
            return label
        return f"{o.count}  {label}"

    def _draw_notice(self, screen, rect, quest, state):
        from ui import theme
        from world import callboard as _cb
        cb = _cb.info(quest)
        big = bool(cb.get("bundle")) or bool(cb.get("group"))
        self.renderer.draw_panel(screen, rect, selected=(state == "ready" or big), inset=not big,
                                 disabled=(state == "closed"), studs=big)
        x, w = rect.x + 12, rect.width - 24
        kind_col = theme.ACCENT if big else self._BLUE
        if state == "closed":
            kind_col = theme.TEXT_DISABLED
        self.renderer.draw_text(screen, self._notice_kind(quest).upper(), (x, rect.y + 10), color=kind_col,
                                font_size=12)
        mark = {"offer": "!", "ready": "?"}.get(state)
        if mark:
            c = (rect.right - 18, rect.y + 18)
            pygame.draw.circle(screen, (14, 20, 36), c, 11)
            pygame.draw.circle(screen, self._BLUE, c, 11, 2)
            g = pygame.font.Font(theme.FONT_BOLD, 15).render(mark, True, (140, 200, 255))
            screen.blit(g, g.get_rect(center=(c[0], c[1] + 1)))
        dim = state == "closed"
        tf = pygame.font.Font(theme.FONT_BOLD, 16)
        y = self._wrap_on_card(screen, quest.title, tf, x, rect.y + 30, w - (18 if mark else 0),
                               theme.TEXT_DISABLED if dim else theme.TEXT_HEADING, 20, 3)
        sf = pygame.font.Font(theme.FONT_ITALIC, 13)
        if cb.get("tab") == "zone":
            y = self._wrap_on_card(screen, _cb.zone_name(cb.get("zone")), sf, x, y + 2, w,
                                   theme.TEXT_DISABLED if dim else self._BLUE, 16, 1)
        elif cb.get("tab") == "dungeon":
            y = self._wrap_on_card(screen, cb.get("dungeon", ""), sf, x, y + 2, w,
                                   theme.TEXT_DISABLED if dim else self._BLUE, 16, 1)
        pygame.draw.line(screen, theme.FRAME_INNER, (x, y + 5), (rect.right - 12, y + 5), 1)
        y += 11
        of = pygame.font.Font(theme.FONT_REGULAR, 12)
        lh = 15
        objs = list(quest.objectives)
        for i, o in enumerate(objs):
            room = (rect.bottom - 44 - y) // lh
            left = len(objs) - i
            if room <= 0 or (left > 1 and room <= 1):
                self.renderer.draw_text(screen, f"and {left} more", (x, y), color=theme.TEXT_DIM, font_size=12)
                break
            ny = self._wrap_on_card(screen, self._objective_line(o), of, x, y, w,
                                    theme.TEXT_DISABLED if dim else theme.TEXT, lh, min(3, room - (1 if left > 1 else 0)))
            y = ny + 1
        foot = {"ready": "Ready to hand in", "held": "In your journal", "closed": "Closed for today",
                "offer": "Click to read and take"}[state]
        self.renderer.draw_text(screen, foot, (x, rect.bottom - 40),
                                color=(140, 200, 255) if state in ("offer", "ready") else theme.TEXT_DIM, font_size=13)
        done = _cb.times_today(self.quest_mgr, quest.quest_id)
        pay = (f"{cb['commendations']} Commendations" if cb.get("commendations")
               else f"{cb.get('marks', 0)} marks")
        self.renderer.draw_text(screen, pay, (x, rect.bottom - 22),
                                color=theme.TEXT_DISABLED if dim else theme.ACCENT, font_size=13)
        t = f"{done}/{_cb.repeats(cb.get('tab'))} today"
        g = pygame.font.Font(theme.FONT_REGULAR, 13).render(t, True, theme.TEXT_DIM)
        screen.blit(g, (rect.right - 12 - g.get_width(), rect.bottom - 22))

    def _board_cards(self):
        """Today's notices on this tab, plus anything you hold from an earlier day that hands in here."""
        from world import callboard as _cb
        qm = self.quest_mgr
        ids = _cb.today()
        mine = [q for qid, q in sorted(qm.quests.items()) if qid in ids and _cb.info(q).get("tab") == self.board_tab]
        for q in qm.get_turn_in_ready_quests(self.npc_id) + qm.get_in_progress_dialogue_quests(self.npc_id):
            if _cb.info(q).get("tab") == self.board_tab and q not in mine:
                mine.append(q)
        order = {"ready": 0, "offer": 1, "held": 2, "closed": 3}
        here = getattr(self.npc, "zone", None) or "-"           # what's about the country that this board stands in goes first: there are a lot of notices

        def key(q):
            cb = _cb.info(q)
            return (not cb.get("bundle"), order[self._board_state(q)], here not in (cb.get("zone"), q.zone), not cb.get("group"),
                    _cb.zone_name(cb.get("zone", "")), cb.get("trade", ""), q.title)
        return sorted(mine, key=key)

    def _render_board(self, screen):
        """The board itself: five tabs, and today's notices as cards. A notice says where it's for; you don't pick a
        zone, the notices cycle through by day (Kyle, 3 Dec 2026)."""
        from ui import theme
        y = self._render_board_tabs(screen, 74)
        board = pygame.Rect(40, y, SCREEN_WIDTH - 80 - self._portrait_room(), SCREEN_HEIGHT - y - 92)
        self.renderer.draw_panel(screen, board)
        inner = board.inflate(-28, -28)
        cards = self._board_cards()
        self.card_rects = []
        if not cards:
            msg = ("Nothing to timewalk on the board today. It turns over at the next market day." if self.board_tab == "timewalk"
                   else "Nothing pinned here today. The board turns over at the next market day.")
            self.renderer.draw_text(screen, msg, (inner.x + 6, inner.y + 6), color=theme.TEXT_DIM, font_size=15)
            return
        gap = 10
        per_row = 5
        cw = (inner.width - (per_row - 1) * gap) // per_row
        ch = (inner.height - gap) // 2
        per_row = max(1, (inner.width + gap) // (cw + gap))
        rows_fit = max(1, (inner.height + gap) // (ch + gap))
        total_rows = (len(cards) + per_row - 1) // per_row
        self.board_scroll = max(0, min(getattr(self, "board_scroll", 0), total_rows - rows_fit))
        first = self.board_scroll * per_row
        x0 = inner.x + (inner.width - (per_row * cw + (per_row - 1) * gap)) // 2
        for i, q in enumerate(cards[first:first + per_row * rows_fit]):
            row, col = divmod(i, per_row)
            r = pygame.Rect(x0 + col * (cw + gap), inner.y + row * (ch + gap), cw, ch)
            state = self._board_state(q)
            self._draw_notice(screen, r, q, state)
            self.card_rects.append((r, q, state))
        if total_rows > rows_fit:
            self.renderer.draw_text(screen, f"Rows {self.board_scroll + 1}-{self.board_scroll + rows_fit} of "
                                    f"{total_rows}   (scroll for more)", (40, SCREEN_HEIGHT - 80),
                                    color=theme.TEXT_DIM, font_size=14)
        if self.board_note:
            self.renderer.draw_text(screen, self.board_note, (40, SCREEN_HEIGHT - 58), color=theme.WARN, font_size=15)

    def _build_gear_choice_rects(self, count):
        """Lay out `count` reward cards - single row for up to 4 (fits
        comfortably at 220px cards), wraps to two rows above that so a
        6-option set (Kyle: "It can be 2, 3, 4, upwards of 6") never
        overflows the 1280px screen width (4*220+3*20=940 fits fine;
        6*220+5*20=1420 would not)."""
        self.gear_choice_rects = self._lay_gear(count)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            # Mirrors clicking Close - drawn and clickable in every mode
            # of this screen (greeting/offer/turn-in/gear-choice), so Esc
            # is safe to wire the same way everywhere rather than only in
            # some modes (Kyle: "Esc to work when looking at quest screen
            # to exit it... when accepting quests, after accepting
            # quests, and also when opening quest journal").
            self.state_manager.transition_to(GameState.OVERWORLD)
            return

        # Wheel scrolling for the pick list (main.py drops the wheel's button-4/5 clicks, so the
        # wheel arrives only as MOUSEWHEEL).
        if self.mode == "menu" and self.is_board and event.type == pygame.MOUSEWHEEL:
            self.board_scroll = max(0, getattr(self, "board_scroll", 0) + (-1 if event.y > 0 else 1))
            return
        if self.mode == "menu" and event.type == pygame.MOUSEWHEEL:
            self.menu_scroll = max(
                0, min(self.menu_max_scroll,
                       self.menu_scroll + (-1 if event.y > 0 else 1)))
            return

        # Same for the offer panel's prose, which scrolls independently of
        # the pinned reward block below it.
        if event.type == pygame.MOUSEWHEEL:
            self.leaf_at = getattr(self, "leaf_at", {})
            self.leaf_at["said"] = max(0, min(getattr(self, "leaf_room", {}).get("said", 0), self.leaf_at.get("said", 0) - event.y * 48))
            return

        if event.type != pygame.MOUSEBUTTONDOWN:
            return
        mouse_pos = event.pos
        from ui.compare_cards import pick
        if pick(self.state_manager, getattr(self, "faces", None), event):
            return

        if self.close_button.collidepoint(mouse_pos):
            self.state_manager.transition_to(GameState.OVERWORLD)
            return

        # Shop / Bank / services, reachable from any mode. Checked before the
        # per-mode handlers so a quest offer cannot swallow the click, which is
        # the whole point - see _side_service_buttons.
        for _label, action, rect in self._side_service_buttons():
            if rect.collidepoint(mouse_pos):
                self._do_greeting_action(action)
                return

        # Pick list first: clicking a row drills into that quest, and Back
        # returns here rather than to the overworld.
        if self.mode == "menu" and self.is_board:
            for rect, key in self.tab_rects:
                if rect.collidepoint(mouse_pos):
                    self.board_tab = key
                    self.menu_scroll = 0
                    self.board_scroll = 0
                    self.board_note = None
                    self._refresh()
                    return
            for rect, quest, state in self.card_rects:
                if rect.collidepoint(mouse_pos):
                    if state in ("ready", "offer"):
                        self.mode = "turn_in" if state == "ready" else "offer"
                        self.active_quest = quest
                        self.came_from_menu = True
                        self.gear_choice_stage = False
                        self.result_message = None
                        self.offer_scroll = 0
                    else:
                        from world import callboard as _cb
                        self.board_note = (_cb.why_not(self.quest_mgr, quest) if state == "closed"
                                           else "That one's in your journal already.")
                    return
            return
        if self.mode == "menu":
            for (kind, quest), rect in zip(self.menu_visible, self.menu_rects):
                if kind == "header":
                    continue
                if rect.collidepoint(mouse_pos):
                    if kind == "service":
                        self._do_greeting_action(quest[1])
                        return
                    self.mode = kind
                    self.active_quest = quest
                    self.came_from_menu = True
                    self.gear_choice_stage = False
                    self.result_message = None
                    self.offer_scroll = 0
                    return
            return

        if self.came_from_menu and self.back_button.collidepoint(mouse_pos):
            self._return_to_menu()
            return

        if self.mode == "turn_in" and self.gear_choice_stage:
            for i, rect in enumerate(self.gear_choice_rects):
                if rect.collidepoint(mouse_pos):
                    player = self.state_manager.player
                    fit = self.quest_mgr.grant_gear_choice(self.active_quest, i, player)
                    self.result_message = (
                        "Received!" if fit else "Your bags are full, so you couldn't take that item.")
                    self.gear_choice_stage = False
                    self._refresh()
                    return
            return

        if self.mode == "turn_in" and self.turn_in_button.collidepoint(mouse_pos):
            player = self.state_manager.player
            party = self.state_manager.get_party()
            quest = self.active_quest
            ok = self.quest_mgr.turn_in_quest(quest.quest_id, player, party)
            if ok and quest.gear_reward_gear_level is not None:
                from entities.loot_generator import LootGenerator
                quest.get_gear_choices(LootGenerator(), player.char_class)
                self._build_gear_choice_rects(len(quest.gear_choices))
                self.gear_choice_stage = True
                # Stay on this quest's turn-in mode long enough to show
                # the gear picker - _refresh() would otherwise immediately
                # move on to the next offerable/turn-in quest and the
                # gear choice would be lost.
                self.active_quest = quest
                return
            self.result_message = "Quest complete!" if ok else (getattr(self.quest_mgr, "last_error", None)
                                                                or "Something went wrong.")
            # Faction standing, set by QuestManager.turn_in_quest. Appended rather than replacing, so the
            # player still sees the completion line - and a tier change gets its own sentence, because
            # crossing into Honored is the kind of thing that should not scroll past as a number.
            if ok:
                fid, gained, tier_up = getattr(self.quest_mgr, "faction_gain", (None, 0, None))
                if fid and gained:
                    from world.faction_manager import get_faction_manager
                    fm = get_faction_manager()
                    name = fm.get(fid).name
                    self.result_message += f"\n+{gained} reputation with {name}."
                    if tier_up:
                        self.result_message += f"\nYou are now {tier_up['name']} with {name}."
                        from world.collection import exalted_line
                        if tier_up.get("id") == "exalted" and exalted_line(fid):
                            self.result_message += "\n" + exalted_line(fid)
                self.quest_mgr.faction_gain = (None, 0, None)
            # a crafting specialisation taken up (world/specialisations.py)
            if ok and getattr(self.quest_mgr, "specialisation_message", None):
                self.result_message += "\n" + self.quest_mgr.specialisation_message
                self.quest_mgr.specialisation_message = None
            # Asher's scripted departure (see QuestManager.turn_in_quest)
            # overrides the generic "Quest complete!" line with his actual
            # farewell, when this was the quest that triggers it.
            if ok and getattr(self.quest_mgr, "departure_message", None):
                self.result_message = self.quest_mgr.departure_message
                self.quest_mgr.departure_message = None
            self._refresh()
            return

        if self.mode == "offer":
            player_level = self.state_manager.player.level
            available = self.quest_mgr.is_quest_available_to_player(self.active_quest, player_level)
            if available and self.accept_button.collidepoint(mouse_pos):
                ok = self.quest_mgr.accept_quest(self.active_quest.quest_id, player_level=player_level,
                                                 player=self.state_manager.player)
                if not ok and getattr(self.quest_mgr, "last_error", None):
                    self.result_message = self.quest_mgr.last_error
                    return
                self._refresh()
                return
            if self.decline_button.collidepoint(mouse_pos):
                self.state_manager.transition_to(GameState.OVERWORLD)
                return

        if self.mode == "dialogue":
            if self.selected_topic is not None:
                if self.dialogue_back_button.collidepoint(mouse_pos):
                    self.selected_topic = None
                return

            for topic_id, rect in self.topic_button_rects:
                if not rect.collidepoint(mouse_pos):
                    continue
                quest = self.active_quest
                objective = next(
                    (o for o in quest.objectives if o.objective_type.value == "dialogue"),
                    None)
                if objective is not None:
                    objective.ask_topic(topic_id)
                    # Mirrors turn_in_quest's own completion transition
                    # (world/quest_manager.py) - a DIALOGUE quest has no
                    # separate "kill counter reached, mark ready" event
                    # to hook, since asking the last topic IS the moment
                    # completion happens. Checked right here rather than
                    # inside QuestObjective.ask_topic() so the objective
                    # class stays a plain data/state object with no
                    # knowledge of Quest-level status transitions.
                    if quest.is_complete() and quest.status == QuestStatus.ACTIVE:
                        quest.status = QuestStatus.READY_TO_TURN_IN
                self.selected_topic = topic_id
                return
            return

        if self.mode == "greeting" and self._has_action_row():
            for label, action, rect in self._greeting_buttons():
                if rect.collidepoint(mouse_pos):
                    self._do_greeting_action(action)
                    return
            return

    # ------------------------------------------------------------------ greeting action row
    SERVICE_LABELS = {"revive": "Revive the Fallen", "rest": "Rest at the Inn", "inn": "Bind Hearthstone", "flight": "Fly", "riding": "Train Riding", "mounts": "Buy Mounts",
                      "train_class": "Train Skills", "train_prof": "Train Profession",
                      "set_exchange": "Exchange Set Gear", "book_exchange": "Rebind a Class Book", "jeweller": "Remove Gems",
                      "auction": "Browse Auctions", "inn2": "Bind Second Home", "stories": "Awaken a Story", "prestige": "Look Into the Pool"}

    def _offered(self):
        """The services on offer right now. An innkeeper also raises the dead - but only shows
        the button while somebody in the party is actually down.

        Kyle, 12 Nov 2026: "if the only healer is dead lets have it so people can res at an inn
        keeper. This will be more useful in starting game" - where nobody has a res spell yet.
        """
        out = list(self.services)
        if "inn" in out and self.state_manager.get_party().fallen_members():
            out.insert(out.index("inn"), "revive")
        if "inn" in out:
            out.insert(out.index("inn"), "rest")
        # the Collection's Hearthstone of the Second Home binds at any innkeeper too
        if "inn" in out and get_travel_manager().has_second_hearth():
            out.insert(out.index("inn") + 1, "inn2")
        return out

    def _work_rows(self):
        """[("service", (label, action))]: what this person does besides hand out quests, for the top of the pick list."""
        rows = [(self.SERVICE_LABELS[s], s) for s in self._offered() if s in self.SERVICE_LABELS]
        if self.is_vendor:
            rows.insert(0, ("Shop", "shop"))
        if self.is_banker:
            rows.append(("Bank", "bank"))
        return [("service", row) for row in rows]

    def _has_action_row(self):
        """Vendors (Shop/Leave) and travel-service NPCs get a row of action buttons instead of a lone Close."""
        return self.is_vendor or self.is_banker or bool(self.services)

    def _side_service_buttons(self):
        """Shop / Bank / services, available in EVERY mode - not just greeting.

        Kyle, 2 Nov 2026: "vendors who are also quest givers need a quick
        overhaul. Right now we can't use a shop keeper unless we accept all
        their quests."

        _refresh() puts the screen in "offer" mode whenever the NPC has a quest
        the player has not taken, and Shop was only drawn in "greeting" mode -
        which a quest-giving vendor only reaches once nothing is offerable. So
        the shop was gated behind accepting (or exhausting) every quest they
        had, and declining does not clear the offer, so accepting was the only
        way through. The quartermasters at Hammerfall and Refuge Pointe both
        sell AND give quests, so this was about to get worse.

        Drawn as a compact column on the left rather than folded into the
        accept/decline row: that row is the quest decision and stays exactly as
        it was, so nothing about taking a quest changes shape. Shopping is a
        separate errand and now reads as one.
        """
        if self.mode == "greeting" or (self.mode == "menu" and not self.is_board):
            return []           # greeting lays these out across the bottom, and the pick list has them as its first rows
        entries = [row for _kind, row in self._work_rows()]
        if not entries:
            return []
        # A ROW ACROSS THE TOP RIGHT, beside the NPC's name. They used to be a column on the
        # left above the bottom row, which is exactly where a quest's Rewards line and its
        # reward cards are drawn - Kyle's screenshot of Quartermaster Horg had Shop sitting on
        # "Rewards". (Before that they sat on dialogue mode's Back button.) The header band is
        # the one strip of this screen no quest text is ever laid out in.
        # AND NOW they're a column over the picture of whoever it is, on the left (27 Dec 2026), where there's never a word of the quest.
        from ui.quest_page import STAGE
        w, h, gap = 190, 36, 6
        return [(label, action, pygame.Rect(STAGE.x + 14, STAGE.y + 14 + i * (h + gap), w, h)) for i, (label, action) in enumerate(entries)]

    def _greeting_buttons(self):
        """[(label, action, rect)] - service buttons, then Shop for vendors, then Leave; centred in one row."""
        entries = [(self.SERVICE_LABELS[s], s) for s in self._offered() if s in self.SERVICE_LABELS]
        if self.is_vendor:
            entries.append(("Shop", "shop"))
        if self.is_banker:
            entries.append(("Bank", "bank"))
        entries.append(("Leave", "leave"))
        w, h, gap = 230, 46, 14
        rows = [entries[i:i + 3] for i in range(0, len(entries), 3)]
        out = []
        for n, row in enumerate(rows):
            x = X + (WIDE - len(row) * w - (len(row) - 1) * gap) // 2
            y = FOOT - (len(rows) - 1 - n) * (h + gap)
            out += [(label, action, pygame.Rect(x + i * (w + gap), y, w, h)) for i, (label, action) in enumerate(row)]
        return out

    def _do_greeting_action(self, action):
        travel = get_travel_manager()
        sm = self.state_manager
        if action == "leave":
            sm.transition_to(GameState.OVERWORLD)
        elif action == "bank":
            sm.transition_to(GameState.BANK, current_banker=self.npc)
        elif action == "shop":
            # Vendor with nothing quest-related right now: talk, then choose to shop or walk away.
            sm.transition_to(GameState.VENDOR, current_vendor=self.shop_npc)
        elif action == "revive":
            raised = sm.get_party().revive_at_inn()
            names = [m.name for m in raised]
            who = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
            self.result_message = (f"{who} {'is' if len(names) == 1 else 'are'} back on "
                                   f"their feet, rested and whole.")
        elif action == "rest":
            self.result_message = self._rest_at_inn()
        elif action == "inn":
            zm = sm._live_zone_manager()
            zone = zm.current_zone
            travel.set_bind(zone.name, zm.player_x, zm.player_y, zone.name)
            self.result_message = f"Your hearthstone is now bound to {zone.name}."
        elif action == "inn2":
            zm = sm._live_zone_manager()
            zone = zm.current_zone
            travel.set_bind2(zone.name, zm.player_x, zm.player_y, zone.name)
            self.result_message = f"Your second hearthstone is now bound to {zone.name}. Its button is next to the first one's, and so is its key: Shift+H."
        elif action == "auction":
            # the auction house (world/market/market.py): which book depends on who you asked
            from world.market.market import AUCTIONEER_MARKET
            npc_id = getattr(self.npc, "npc_id", None) or getattr(self.npc, "vendor_id", None)
            sm.transition_to(GameState.AUCTION, current_auctioneer=self.npc,
                             current_market=AUCTIONEER_MARKET.get(npc_id, "horde"))
        elif action == "stories":
            from ui.story_book import StoryBook
            sm.transition_to(GameState.OVERWORLD)
            sm.states[GameState.OVERWORLD].loot_window = StoryBook(self.renderer, sm, keeper=self.npc)
        elif action == "prestige":
            sm.states[GameState.CONSTELLATION].open(teacher=True)
            sm.transition_to(GameState.CONSTELLATION)
        elif action == "jeweller":
            screen = sm.states.get(GameState.SOCKETING)
            screen.start("remove", return_state=GameState.OVERWORLD)
            sm.transition_to(GameState.SOCKETING)
        elif action in ("flight", "riding", "mounts", "train_class", "train_prof", "set_exchange", "book_exchange"):
            screen = sm.states.get(GameState.TRAVEL)
            screen.open_service(action, self.npc)
            sm.transition_to(GameState.TRAVEL)

    def _rest_at_inn(self):
        """A night at the inn (Kyle, 5 Dec 2026: "options to rest at inn for fast recovery as well which can help group
        scenes (for my group or others)"). Free, like raising the fallen: everyone standing wakes whole, and a party
        of two or more sits down together, which ends in a scene whenever one is ready (GroupDynamics.on_inn_rest:
        the five's next chat, a pair's small scene, the crew round the table), at most once every couple of outings."""
        sm = self.state_manager
        party = sm.get_party()
        party.rest_at_inn(extra=[sm.player])
        talk = False
        try:
            from world.bond_manager import get_bond_manager
            from world.banter_manager import get_banter_manager
            bm = get_bond_manager()
            ids = [m.recruit_id for m in bm._members(party)]
            talk = bm.rel.groups.on_inn_rest(ids)
            if talk:
                get_banter_manager().since_scene = 1e9      # it plays as soon as you're back on the road
        except Exception:                                   # noqa: BLE001
            pass
        if talk:
            return "You all sleep well, and over breakfast the talk starts before the bread's even cut."
        return "A night in a real bed. Everyone wakes rested and whole."

    def update(self, dt):
        pass

    def _portrait(self):
        """The few people outside the party with a painted portrait of their own (assets/ui/portraits/npc_<id>.png)."""
        from ui.recruit_portrait import get_recruit_portrait
        return get_recruit_portrait(f"npc_{getattr(self.npc, 'npc_id', '')}", 330)

    def _portrait_room(self):
        face = self._portrait()
        return face.get_width() + 70 if face is not None else 0

    def render(self, screen):
        self.faces, self._pointed = [], None                        # the compare faces and the reward under the mouse, if this page has any
        _bd.fill(screen, self._backdrop_key(), (10, 10, 15))
        if self.is_board and self.mode == "menu":                   # a callboard has notices pinned on it, and it keeps its own look
            kit.panel(screen, pygame.Rect(2, 2, SCREEN_WIDTH - 4, SCREEN_HEIGHT - 4), "case", 0.36, shadow=False, clasp=False, sheer=110)
            self.renderer.draw_text(screen, self.renderer.truncate(self.npc.name, SCREEN_WIDTH - 80, size="large"), (40, 30), size="large", color=COLOR_GOLD)
            self._render_board(screen)
            self.renderer.draw_button(screen, self.close_button, "Close")
            return
        kit.panel(screen, pygame.Rect(2, 2, SCREEN_WIDTH - 4, SCREEN_HEIGHT - 4), "case", 0.36, shadow=False, clasp=False, sheer=110)
        self._stage(screen)
        now = (self.mode, getattr(self.active_quest, "quest_id", None), self.selected_topic, self.gear_choice_stage)
        if now != getattr(self, "_page_now", None):                 # a new page starts at the top of what's said
            self._page_now = now
            if hasattr(self, "leaf_at"):
                self.leaf_at.clear()
        if self.mode == "menu":
            self._page_menu(screen)
        elif self.mode == "turn_in" and self.gear_choice_stage:
            self._page_gear(screen)
        elif self.mode == "turn_in":
            self._page_turn_in(screen)
        elif self.mode == "offer":
            self._page_offer(screen)
        elif self.mode == "dialogue":
            self._page_talk(screen)
        else:
            self._page_greeting(screen)
        # Leave already covers "back to the road" on a greeting with buttons
        if not (self.mode == "greeting" and self._has_action_row()):
            self.renderer.draw_button(screen, self.close_button, "Close")
        # back to the list, when there's a list to go back to
        if self.came_from_menu and self.mode in ("offer", "turn_in", "dialogue") and not self.gear_choice_stage and not (self.mode == "dialogue" and self.selected_topic is not None):
            self.renderer.draw_button(screen, self.back_button, "Back")
        for label, _action, rect in self._side_service_buttons():
            self.renderer.draw_button(screen, rect, label)

    def _return_to_menu(self):
        """Back out of a quest to the pick list, recomputing it first.

        Recomputed rather than restored, because the list can have changed
        while the player was inside it - accepting a quest removes it from
        the offers, and turning one in can reveal the next link of a chain
        on the same NPC (the reason _refresh exists at all). _refresh falls
        through to a single-quest mode on its own when only one thing is
        left, so backing out of the last entry lands somewhere sensible
        instead of on an empty list.
        """
        self.came_from_menu = False
        self._refresh()

    @staticmethod
    def _offer_words(quest):
        """(a line to set the scene, or "", and what they say)."""
        # WHICH FIELD IS THE BODY DEPENDS ON THE ZONE, and getting this
        # wrong silently guts about a third of the game's quests.
        #
        # Two authoring conventions exist side by side:
        #   OLDER zones (Valley of Trials, Durotar, Tirisfal, Silverpine,
        #   the Barrens hubs) put the prose in `description` and a short
        #   NPC line in `accept_text`.
        #   NEWER zones (Lashings, Glittervein, Abyssal Sands, Tanaris,
        #   Stranglethorn, Underdark, Hillsbrad) put a ONE-LINE TEASER in
        #   `description` - "The nets are not for fish." - and the real
        #   multi-paragraph speech in `accept_text`.
        #
        # Rendering `description` as the body made Lashings, some of the
        # best writing in the game, show up as a single sentence. Taking
        # the longer of the two covers both conventions without rewriting
        # 1087 quests to a single schema, and the short one is kept above
        # it as a framing line when it genuinely differs.
        desc = (quest.description or "").strip()
        speech = (quest.accept_text or "").strip()
        # The lead line is only drawn when `description` is the TEASER -
        # i.e. when accept_text won and is the body. In the other
        # convention accept_text is the short line the NPC says as you
        # take the quest ("Take the west road down to the Vale"), which is
        # a different beat and reads as a duplicate if it is also printed
        # above the body.
        # A THIRD CASE the longer-wins rule got wrong, and it was eating
        # whole speeches. Arathi, both southern Stranglethorns, Southern
        # Needles and Aspen write a real framing PARAGRAPH in `description`
        # (300-470 chars) as well as a real speech in `accept_text`
        # (270-400). Longer-wins picked the framing as the body, and the
        # 160-character cap below then discarded the NPC's own words
        # entirely - 56 quests across those five zones showed the player
        # narration and never printed what the quest giver actually said.
        #
        # So pick by ROLE rather than by length:
        #   both long            -> description is framing, accept_text is
        #                           the speech (the Arathi case)
        #   accept_text longer   -> description is a teaser lead
        #   otherwise            -> description IS the speech and
        #                           accept_text is the short parting
        #                           direction, drawn under it
        # and never drop a field for being too long to be a lead.
        # In the third convention `description` IS the speech and
        # accept_text is a short parting direction, which already has its
        # own job on the accept-confirmation path - printing it here too
        # reads as the NPC repeating himself and pushes the body past the
        # reward row.
        LONG = 200
        if len(speech) > len(desc) or (len(desc) > LONG and len(speech) > LONG):
            lead, body = desc, speech
        else:
            lead, body = "", desc
        return (lead if lead != body else ""), body

    @staticmethod
    def _kind_line(choice):
        """The line under a reward's name: what KIND of thing it is.

        A hand-authored reward's label defaults to its own name, so the card read
        "Longwalk Greaves / Longwalk Greaves" - Kyle, 10 Nov: "reward cards show name twice."
        When the label is just the name again, say what the item is instead.
        """
        item = choice.item
        label = getattr(choice, "armor_type_label", "") or ""
        # WHAT IT IS, the bag's and the vendor's own words (ui/item_kind.py): "One-Hand Mace", "Two-Hand Axe",
        # "Leather Chest". The label said only "Mace (Str/Agi)", so a reward never said how many hands it took
        # (Kyle, 23 Nov 2026). The label's stat tag, the "(Str/Agi)" part, is kept after it.
        from ui.item_kind import item_kind
        kind = item_kind(item)
        # read off the item, not the label: a sword that had been given Agility still said "(Str)" (26 Dec 2026)
        prim = getattr(item, "primary_stats", None) or {}
        names = [n for k, n in (("strength", "Str"), ("agility", "Agi"), ("intellect", "Int"), ("spirit", "Spi"), ("stamina", "Sta")) if prim.get(k)]
        tag = f"({'/'.join(names)})" if names and "(" in label else ""
        if kind:
            return f"{kind} {tag}".strip()
        if label and label != item.name:
            return label
        return (item.slot or "").rstrip("0123456789").replace("_", " ").title()

    @staticmethod
    def _stat_lines(item, short=False):
        """Every stat on the item - secondary ones too, which the cards used to leave out, so a
        healer's reward showed its Stamina and not the Healing Power that made it a healer's."""
        from combat.status_effects import StatusEffectMixin
        out = []
        for group in (item.primary_stats, item.secondary_stats):
            for stat, value in group.items():
                if not isinstance(value, (int, float)) or not value:
                    continue
                from entities.power_scale import RATING_KEYS, item_stat_label
                name = (item_stat_label(stat) if stat in RATING_KEYS
                        else StatusEffectMixin.STAT_LABELS.get(stat, stat.replace("_", " ").title()))
                if short and stat in item.primary_stats:
                    name = name[:3]
                out.append(f"+{value} {name}")
        return out

    def _objective_lines(self, quest):
        """The "Quest Objectives" block, in the player's words.

        WoW states the task plainly under the prose ("Kill 7 Young
        Nightsabers and 4 Young Thistle Boars and return to Conservator
        Ilthalaine"), and this screen had NO objectives section at all -
        the player read a paragraph of flavour and was never told what the
        quest actually wanted. Every screenshot Kyle sent has this block.

        Built from the objective data rather than authored per quest, so
        it cannot drift from what the quest actually tracks - and so 1087
        quests do not each need a hand-written sentence that could lie.
        """
        def field(obj, *names, default=None):
            """Objectives arrive as Objective instances in the live game and
            as raw dicts from some loaders, and the attribute is
            `objective_type` on one and `type` on the other. Reading only
            the attribute form produced "None: the objective." for every
            quest."""
            for n in names:
                if isinstance(obj, dict):
                    if n in obj:
                        return obj[n]
                else:
                    v = getattr(obj, n, None)
                    if v is not None:
                        return v
            return default

        def plural(name, n):
            """"Slay 8 Stranded Marine" reads like a typo. Crude on
            purpose - creature names here are plain English nouns, and a
            real pluraliser would be a dependency for one line of UI."""
            if n <= 1 or not name:
                return name
            low = name.lower()
            if low.endswith(("s", "x", "z", "ch", "sh")):
                return name + "es"
            if low.endswith("y") and len(name) > 1 and low[-2] not in "aeiou":
                return name[:-1] + "ies"
            if low.endswith("f"):
                return name[:-1] + "ves"
            return name + "s"

        out = []
        for obj in (quest.objectives or []):
            kind = field(obj, "objective_type", "type")
            # IN THE LIVE GAME THIS IS AN ENUM, NOT A STRING. Every branch below compares
            # against "kill", "fetch" and so on, so with a real QuestObjective none of them
            # ever matched and every objective in the game fell through to the generic line -
            # which printed the enum itself: "Objectivetype.Kill Boss: Void Handmaiden."
            # (Kyle's screenshots, 10 Nov). The branches were only ever exercised with dicts.
            kind = getattr(kind, "value", kind)
            target = field(obj, "target")
            count = field(obj, "count", default=1) or 1
            alts = list(field(obj, "alt_targets", default=[]) or [])
            # Item objectives carry an ITEM ID, not a display name, so
            # "Collect 5 tan hex fetishes" was shown where the item is
            # really called "Hex Fetish". Creature objectives already carry
            # the display name, so only the item kinds need resolving.
            name = _quest_item_name(target) if kind in ("fetch", "gather", "deliver") \
                else (str(target).replace("_", " ") if target else "the objective")
            if not name:
                name = str(target).replace("_", " ") if target else "the objective"
            from world import callboard as _cbo
            if kind in ("fetch", "gather") and _cbo.is_goods(target):
                # a callboard order: the goods by their own name ("Savage Boots", "Thorium Ore"), made or bought
                label = field(obj, "label") or target.partition(":")[2]
                name = label[:label.rindex("(")].strip() if "(" in label else label
                out.append(f"Bring {count} {name}." if count > 1 else f"Bring {name}.")
                continue
            if kind == "kill":
                shown = plural(name, count)
                who = shown if not alts else (
                    f"{shown} (or {', '.join(plural(a, count) for a in alts)})")
                out.append(f"Slay {count} {who}." if count > 1 else f"Slay {who}.")
            elif kind == "kill_boss":
                out.append(f"Defeat {name}.")
            elif kind in ("fetch", "gather"):
                out.append(f"Collect {count} {plural(name, count)}." if count > 1
                           else f"Collect {name}.")
            elif kind == "deliver":
                out.append(f"Deliver {name}.")
            elif kind == "craft":
                out.append(f"Craft {count} {name}." if count > 1 else f"Craft {name}.")
            elif kind == "fight":
                # a fight's "objective" is the id of the objective it credits, never words: every one of the 203
                # read as its own id ("mq_hold_the_wall"). Its "where" is the place, written to be read.
                from world.quest_fights import fights as _fights
                _f = _fights().get(str(target), {})
                where = _f.get("where")
                _label = field(obj, "label")
                out.append(_label.rstrip(".") + "." if _label else
                           (f"Win the fight at {where}." if where else "Win the fight."))
            elif kind == "steps":
                out.append((field(obj, "label") or "Do what you were asked to").rstrip(".") + ".")
            elif kind == "explore":
                where = field(obj, "zone") or name
                # Zones are stored as ids ("northern_tanaris"); title-case
                # them so the line reads as a place, not a database key.
                pretty = str(where).replace("_", " ").strip()
                if pretty and pretty == pretty.lower():
                    pretty = pretty.title()
                # A NAMED PLACE, when the quest has one. Almost every explore objective is a
                # spot inside a zone, and the line named the zone: "Scout Durotar." for a quest
                # given IN Durotar about one den (playtest, 12 Nov: "quest text on Scouting the
                # Prowler Den is messed up").
                spot = field(obj, "label")
                # A label that's already an instruction ("Walk the north edge of the Fog Groves", "Stand at the
                # memorial pole") reads as "Find Walk the north edge..." with the prefix; about 200 explore
                # objectives are written that way, so they're shown as written (22 Nov 2026).
                if spot and spot.split()[0] in _IMPERATIVE:
                    out.append(spot.rstrip(".") + ".")
                elif spot:
                    out.append(f"Find {spot}.")
                elif field(obj, "target_x") is not None:
                    out.append(f"Find the place described, in {pretty}.")
                else:
                    out.append(f"Scout {pretty}.")
            elif kind == "dialogue":
                # EVERY dialogue objective in the game (50 of them) is
                # stored with no target - the conversation is with the
                # quest giver, so the data never bothered to name him.
                # The generic fallback therefore rendered the nonsense
                # line "Speak with the objective." on all 50. Name the
                # NPC whose panel this is instead.
                who = name
                if not target:
                    who = (getattr(getattr(self, "npc", None), "name", None)
                           or "the quest giver")
                out.append(f"Speak with {who}.")
            elif kind == "town":
                # your town's milestones (data/quests/town_intro.json) are written as instructions in their label
                label = field(obj, "label")
                out.append(label.rstrip(".") + "." if label else "See to your town.")
            elif kind == "story":
                # No condition to state - it completes on accept or by a scripted event.
                continue
            else:
                out.append(f"{str(kind).replace('_', ' ').title()}: {name}.")
        return out

    def _draw_wrapped_text(self, screen, text, pos, max_width, color=COLOR_WHITE, line_height=26):
        """Simple word-wrap for dialog text - the renderer has no built-in
        multi-line text helper, and quest accept/turn-in lines run well
        past a single line at any reasonable font size."""
        if not text:
            return pos[1]
        # SPLIT ON NEWLINES FIRST. draw_text draws a single line, so an
        # embedded "\n" came out as missing-glyph boxes in the middle of a
        # sentence - visible in Tanaris as "where it all goes.<box><box>
        # Nobody on the pan...". The greeting path already had this fix
        # (see _render_greeting); the body text never did, and quest prose
        # is exactly where paragraph breaks belong.
        lines = []
        for para in str(text).replace("\r\n", "\n").split("\n"):
            para = para.strip()
            if not para:
                lines.append("")      # keep the blank line between paragraphs
                continue
            current = ""
            for word in para.split(" "):
                test = f"{current} {word}".strip()
                if self.renderer.font_normal.size(test)[0] > max_width and current:
                    lines.append(current)
                    current = word
                else:
                    current = test
            if current:
                lines.append(current)

        x, y = pos
        for line in lines:
            self.renderer.draw_text(screen, line, (x, y), color=color)
            y += line_height
        # RETURNS THE BOTTOM so callers can stack the next section under
        # this one instead of guessing a constant. Every caller that does
        # not care can keep ignoring the return value.
        return y
