"""
Professions screen - shows the player's gathering profession skill levels
(Herbalism, Mining, ...) with a real progress bar toward the current tier
cap, plus a placeholder recipe section for each profession.

Separate screen from Skills/Talents (SkillsScreen - abilities/hotbar) and
from the Inventory screen's Materials tab (what you're HOLDING) - this is
specifically "how good am I at gathering", which didn't have anywhere to
live before except a buried one-line readout at the top of the Materials
tab. Kyle's ask: its own screen, reachable from the overworld tab column,
not squeezed into an existing screen.

Recipes are placeholder-only in Phase 1 (empty list, "Recipes - unlocks
with crafting professions" label) - there is no crafting system yet, so
listing anything real here would be lying about what the game can
currently do. The section exists now so the layout doesn't need to be
rebuilt when crafting arrives; it just gets populated.
"""
import os
from world.party_trades import label as _trade_label
import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_GOLD, COLOR_LIGHT_GRAY
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui.sprite_loader import get_tile_sprite, get_icon_sprite
from world.gathering_manager import TIER_SKILL_CAPS, MATERIAL_TYPE_FOLDERS, get_gathering_node_manager


def _top_cap():
    """The highest skill cap a trainer sells (Master, 325, and Grandmaster, 350, once Thunvald's open)."""
    return profession_manager.top_cap()
from world.smelting_manager import get_smelting_manager
from world.blacksmithing_manager import get_blacksmithing_manager
from world.crafting_manager import get_crafting_manager
from world.sawmill_manager import get_sawmill_manager
from world import profession_manager
from world.upgrade_manager import (get_kit_for_item, can_upgrade, upgrade_item, next_rarity_for,
                                   MAX_UPGRADE_COUNT, UPGRADE_TAGS)
from world.attachment_manager import (ATTACHMENTS, is_attachable, attachments_for_item,
                                      attach, attachment_label)
from ui import kit
from ui import backdrops as _bd
from ui import theme as _bd_theme


#: Display order and label for each known gathering profession. A
#: profession not in this list still shows if the character has it in
#: profession_skills (falls back to its raw dict key, title-cased) - this
#: list only controls ordering/labeling for the ones Phase 1 knows about,
#: it's not a hard whitelist that could hide a real profession.
PROFESSION_DISPLAY_ORDER = [
    ("herbalism", "Herbalism"),
    ("mining", "Mining"),
    ("woodcutting", "Woodcutting"),
    ("blacksmithing", "Blacksmithing"),
    ("alchemy", "Alchemy"),
    ("tailoring", "Tailoring"),
    ("woodworking", "Woodworking"),
]

#: Crafting tabs that share one generic recipe-list renderer: tab key -> (profession, label, needs station).
CRAFT_TABS = {
    "sawmill": ("woodcutting", "Sawmill", "sawmill"),
    "blacksmithing": ("blacksmithing", "Blacksmithing", None),
    "alchemy": ("alchemy", "Alchemy", None),
    "tailoring": ("tailoring", "Tailoring", None),
    "woodworking": ("woodworking", "Woodworking", None),
    # Three professions you could learn, level and buy recipes for, and never open: there was no
    # tab (playtest, 12 Nov: "There is no tab for cooking or leather working professions").
    "leatherworking": ("leatherworking", "Leatherworking", None),
    "engineering": ("engineering", "Engineering", None),
    "cooking": ("cooking", "Cooking", None),
    "first_aid": ("first_aid", "Survival", None),
    "jewelcrafting": ("jewelcrafting", "Jewelcrafting", None),
    "enchanting": ("enchanting", "Enchanting", None),
    "runecrafting": ("runecrafting", "Runecrafting", None),
    "signature": ("signature", "Signature", None),              # what only the recruit whose face is picked can make (world/signatures.py)
}

#: THE TRADES RUN DOWN THE LEFT. They were a row of tabs right-aligned beside Close, and with all 15
#: known the row ran off the left edge (Kyle, 14 Nov: "when eventhing is taught this needs better
#: layout"). A column holds every trade at once, with its skill beside it.
TAB_X = 30
TAB_W = 176
TAB_H = 30
TAB_GAP = 4
PANEL_X = TAB_X + TAB_W + 16
PANEL_Y = 70
PANEL_WIDTH = SCREEN_WIDTH - PANEL_X - 30
BAR_HEIGHT = 28
BAR_GAP = 70



from world.recipe_manager import not_learned_text as _not_learned_text  # noqa: E402

class ProfessionsScreen(BaseScreen):
    """Profession skill overview PLUS a real Smelting sub-tab (Kyle,
    2026-09-12: "professions tab to have sub tabs for each thing").
    Overview is read-only (skill bars); Smelting is interactive
    (craft bars from ore) but only near a Forge, matching real WoW
    ("Smelting can only be done at a Forge" - confirmed via web search).
    Future profession sub-tabs (Alchemy, etc.) follow the same
    self.active_tab pattern once they exist."""

    def __init__(self, state_manager):
        super().__init__(state_manager)
        self.close_button = pygame.Rect(SCREEN_WIDTH - 120, 20, 100, 50)
        self.icon_ui_helper = None      # set by main.py, as on every screen that draws gear icons
        self.craft_filter = {}          # trade tab -> the sub-tab picked in it ("All" when absent)
        self.only_craftable = False     # the "Can craft" toggle
        self.subtab_rects = []
        self.subject = None
        self.return_state = GameState.OVERWORLD

        self.active_tab = "overview"
        #: tab key -> Rect; rebuilt every render from what the character has learned (see _tab_list)
        self.tab_rects = {}
        # Upgrade tab is deliberately NOT tied to one profession (Kyle, Oct 2026: "This will be for every crafting thing
        # too") - it scans the whole bag for crafted, kit-eligible items.
        self.craft_scroll = 0
        self.crafting_manager = get_crafting_manager()
        self.sawmill_manager = get_sawmill_manager()

        self.smelting_manager = get_smelting_manager()
        self.blacksmithing_manager = get_blacksmithing_manager()
        from world.leatherworking_manager import get_leatherworking_manager
        #: Professions with a manager of their own; everything else goes through CraftingManager.
        self.own_managers = {"blacksmithing": self.blacksmithing_manager,
                             "leatherworking": get_leatherworking_manager()}
        self.gathering_manager = get_gathering_node_manager()
        self.smelt_message = None
        self.smelt_message_color = (140, 220, 160)
        self.smelt_message_timer = 0.0
        self.recipe_rects = []  # index-aligned to the recipe list currently rendered
        self.craft_message = None
        self.craft_message_color = (140, 220, 160)
        self.craft_message_timer = 0.0
        self.craft_recipe_rects = []  # index-aligned to blacksmithing's own recipe list

        #: Upgrade tab state. selected_upgrade_item is the inventory Item
        #: currently chosen to upgrade (None = no selection yet); clicking
        #: a kit button while an eligible item is selected applies it.
        #: Index-aligned rect lists rebuilt every render, same convention
        #: as recipe_rects/craft_recipe_rects above.
        self.selected_upgrade_item = None
        #: Rework tab (world/rework.py): the found piece chosen, the list rows and the action buttons on the right
        self.selected_rework_item = None
        self.rework_item_rects = []
        self.rework_action_rects = []
        self.rework_scroll = 0
        self.upgrade_scroll = 0
        self.upgrade_item_rects = []  # eligible crafted items in the bag
        self.upgrade_kit_button_rects = []  # one rect per kit the player holds that fits the selected item
        #: One rect per weapon ATTACHMENT that fits the selected item (scopes,
        #: limbs). Separate list from the kit rects because the two are
        #: different systems with different rules - see
        #: world/attachment_manager.py's header - and a weapon can legitimately
        #: offer both at once.
        self.attachment_button_rects = []
        self.upgrade_message = None
        self.upgrade_message_color = (140, 220, 160)
        self.upgrade_message_timer = 0.0
        #: LOOK ONLY: a co-op friend's linked profession on this same screen (ui/coop_view.py). Kyle, 19 Dec 2026:
        #: "same screens, same style...dont reinvent the wheel." Their recipes in this trade with every card on
        #: hover; the material counts are yours (what you'd send them), and a recipe you know too says so. Nothing
        #: crafts, and the station and trainer notes, which are about your own game, aren't shown.
        self.view_only = False
        #: who's looking, while view_only: their "You know it" marks come from this character
        self.viewer = None

    def set_subject(self, character, return_state=None):
        """Point the screen at a character (party screen uses this) -
        same pattern as InventoryScreen/SkillsScreen's set_subject."""
        self.subject = character
        self.active_tab = "overview"
        if return_state is not None:
            self.return_state = return_state

    def _get_subject(self):
        return self.subject or self.state_manager.player

    def _crafter(self):
        """Whose skill it is: yours, or the skill of whoever's face you've picked, with your bags (world/party_trades.py)."""
        me = self.state_manager.player
        if self.view_only or self.subject is None or self.subject is me:
            return me
        from world.party_trades import of
        return of(self.subject, me)

    def _draw_faces(self, screen):
        """Who's working: a face for you, your party and your bench, once there's anybody but you."""
        self.face_rects = []
        if self.view_only:
            return
        from ui.compare_cards import faces
        from world.party_trades import people
        folk = people(self.state_manager.player, self.state_manager.get_party())
        if len(folk) > 1:
            self.face_rects = faces(self.renderer, screen, folk, self._get_subject(), self.close_button.x - 16, 20)

    def _close(self):
        destination = self.return_state or GameState.OVERWORLD
        self.subject = None
        self.return_state = GameState.OVERWORLD
        self.state_manager.transition_to(destination)

    def _at_forge(self):
        """True if the player character (not necessarily the screen's
        subject - smelting is always the PLAYER's own action, same as
        gathering, even when viewing a companion's overview tab) is
        currently standing on a Forge tile. Reads the real ZoneManager
        state rather than trusting anything cached, since forge
        proximity can change every time the player moves before this
        screen is reopened."""
        zone_manager = getattr(self.state_manager.states.get(GameState.OVERWORLD), "zone_manager", None)
        if zone_manager is None:
            return False
        return zone_manager.get_forge_at_location() is not None

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self._close()
            return
        if self.view_only and event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            # "Ask Marco": send them the materials to make it for you (coop/crafting.py)
            for recipe_id, prof, rect in getattr(self, "ask_rects", []):
                if rect.collidepoint(event.pos) and self.viewer is not None:
                    from coop.crafting import get_crafts
                    who = getattr(self.state_manager.player, "name", "")
                    ok, line = get_crafts().ask(self.viewer, who, prof, recipe_id)
                    self.craft_message = line
                    self.craft_message_color = (140, 220, 160) if ok else (220, 140, 120)
                    self.craft_message_timer = 5.0
                    # your materials just left your bags: the counts on this screen are yours
                    self.state_manager.player.materials = list(getattr(self.viewer, "materials", []) or [])
                    return
            # only what looks: Close, the trade's tab, its sub-tabs and the scrollbar
            looks = [self.close_button] + list(self.tab_rects.values()) + \
                [r for c, r in getattr(self, "subtab_rects", []) if c != "__craftable__"]
            bar = getattr(self, "craft_bar", None)
            if not any(r.collidepoint(event.pos) for r in looks) and \
                    (bar is None or bar.handle_event(event, self.craft_scroll) is None):
                return
            self.craft_recipe_rects = []
            self.recipe_rects = []
        if self.active_tab in CRAFT_TABS:
            # the recipe list's scrollbar (ui/scrollbar.py): drag it, or click its track
            from ui.scrollbar import ScrollBar
            if not hasattr(self, "craft_bar"):
                self.craft_bar = ScrollBar()
            new = self.craft_bar.handle_event(event, self.craft_scroll)
            if new is not None:
                self.craft_scroll = new
                return
        if event.type == pygame.MOUSEWHEEL and self.active_tab == "rework":
            self.rework_scroll = max(0, self.rework_scroll - event.y)
            return
        if event.type == pygame.MOUSEWHEEL and self.active_tab == "upgrade":
            self.upgrade_scroll = max(0, self.upgrade_scroll - event.y)
            return
        if event.type == pygame.MOUSEWHEEL and self.active_tab in CRAFT_TABS:
            self.craft_scroll = max(0, self.craft_scroll - event.y * 2)
            return
        if event.type == pygame.KEYDOWN and self.active_tab in CRAFT_TABS:
            if event.key == pygame.K_DOWN:
                self.craft_scroll += 1
            elif event.key == pygame.K_UP:
                self.craft_scroll = max(0, self.craft_scroll - 1)
        # left button only: the wheel's button-4/5 events must never craft (main.py drops them too)
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            if self.close_button.collidepoint(event.pos):
                self._close()
                return
            for rect, member in getattr(self, "face_rects", ()):
                if rect.collidepoint(event.pos):
                    self.subject = None if member is self.state_manager.player else member
                    self.craft_scroll, self.selected_upgrade_item, self.selected_rework_item = 0, None, None
                    return
            for key, rect in self.tab_rects.items():
                if rect.collidepoint(event.pos):
                    self.active_tab = key
                    self.craft_scroll = 0
                    if key == "upgrade":
                        self.selected_upgrade_item = None
                    return
            if self.active_tab in CRAFT_TABS:
                for cat, rect in getattr(self, "subtab_rects", []):
                    if rect.collidepoint(event.pos):
                        if cat == "__craftable__":
                            self.only_craftable = not getattr(self, "only_craftable", False)
                        else:
                            self.craft_filter[self.active_tab] = cat
                        self.craft_scroll = 0
                        return
            if self.active_tab == "smelting":
                for i, rect in enumerate(self.recipe_rects):
                    if rect.collidepoint(event.pos):
                        self._attempt_smelt(i)
                        return
            if self.active_tab in CRAFT_TABS:
                for recipe_id, rect in self.craft_recipe_rects:
                    if rect.collidepoint(event.pos):
                        mods = pygame.key.get_mods()
                        times = (self.ALL_COUNT if mods & pygame.KMOD_CTRL
                                 else self.SHIFT_COUNT if mods & pygame.KMOD_SHIFT else 1)
                        self._attempt_craft(recipe_id, times)
                        return
            if self.active_tab == "rework":
                for item, rect in self.rework_item_rects:
                    if rect.collidepoint(event.pos):
                        self.selected_rework_item = None if self.selected_rework_item is item else item
                        return
                for action, payload, rect in self.rework_action_rects:
                    if rect.collidepoint(event.pos):
                        self._attempt_rework(action, payload)
                        return
            if self.active_tab == "upgrade":
                if getattr(self, "raise_button", None) is not None and self.selected_upgrade_item is not None and self.raise_button.collidepoint(event.pos):
                    self._attempt_raise()
                    return
                for item, rect in self.upgrade_item_rects:
                    if rect.collidepoint(event.pos):
                        # Re-clicking the already-selected item deselects
                        # it - a cheap toggle so there's always a way back
                        # to the "pick an item" state without a separate
                        # Cancel button.
                        self.selected_upgrade_item = None if self.selected_upgrade_item is item else item
                        return
                for kit_id, rect in self.upgrade_kit_button_rects:
                    if rect.collidepoint(event.pos):
                        self._attempt_upgrade(kit_id)
                        return
                for attach_id, rect in self.attachment_button_rects:
                    if rect.collidepoint(event.pos):
                        self._attempt_attach(attach_id)
                        return

    def _attempt_smelt(self, recipe_index):
        """Craft the recipe at recipe_index in the currently-displayed
        list. Always the PLAYER's own materials/skill, same "smelting is
        a player action, not a viewed-subject action" reasoning as
        _at_forge above - viewing a companion's Overview tab should never
        let you smelt using the companion's inventory."""
        player = self._crafter()
        if not self._at_forge():
            self.smelt_message = "You must be at a Forge to smelt."
            self.smelt_message_color = (240, 140, 140)
            self.smelt_message_timer = 3.0
            return

        available = self.smelting_manager.available_recipes(player)
        output_ids = list(available.keys())
        if recipe_index >= len(output_ids):
            return
        output_id = output_ids[recipe_index]

        result = self.smelting_manager.smelt(player, output_id, self.gathering_manager)
        if result is None:
            self.smelt_message = "Missing materials for that recipe."
            self.smelt_message_color = (240, 140, 140)
            self.smelt_message_timer = 3.0
        else:
            self.smelt_message = f"Smelted {result.name}."
            self.smelt_message_color = (140, 220, 160)
            self.smelt_message_timer = 3.0

    def _at_sawmill(self):
        zone_manager = getattr(self.state_manager.states.get(GameState.OVERWORLD), "zone_manager", None)
        return zone_manager is not None and zone_manager.get_sawmill_at_location() is not None

    #: Shift-click crafts this many; Ctrl-click crafts as many as the bags allow (B6)
    SHIFT_COUNT = 5
    ALL_COUNT = 200

    def _attempt_craft(self, recipe_id, times=1):
        """Craft a recipe up to `times` times, stopping at the first one that can't be made (out of
        materials, bags full). One message for the lot: "Crafted 5 Bolt of Silk Cloth.", or the
        reason it stopped."""
        made, done_msg, stop_msg = 0, "", ""
        for _ in range(max(1, times)):
            ok, msg = self._craft_once(recipe_id)
            if not ok:
                stop_msg = msg
                break
            made += 1
            done_msg = msg
        if made == 0:
            self.craft_message, self.craft_message_color = stop_msg, (240, 140, 140)
        elif made == 1 and times == 1:
            self.craft_message, self.craft_message_color = done_msg, (140, 220, 160)
        else:
            name = done_msg[len("Crafted "):].rstrip(".") if done_msg.startswith("Crafted ") else "of them"
            text = f"Crafted {made} x {name}."
            # stopped short of a number asked for: say why ("Need 2 more Bolt of Silk Cloth.")
            if stop_msg and times < self.ALL_COUNT:
                text += " " + stop_msg
            self.craft_message, self.craft_message_color = text, (140, 220, 160)
        self.craft_message_timer = 3.0

    def _craft_once(self, recipe_id):
        """Craft one recipe on the active generic crafting tab. Always the PLAYER's own materials and skill (same
        reasoning as _attempt_smelt). Blacksmithing keeps its own manager; everything else goes through
        CraftingManager. -> (ok, message)."""
        player = self._crafter()
        profession, _, station = self._tab(player)
        if profession in self.own_managers and self.active_tab != "signature":
            if not player.knows_profession(profession):
                ok, msg = False, f"You haven't learned {_trade_label(profession)}."
            elif not player.knows_recipe(recipe_id):
                ok, msg = False, _not_learned_text(self.own_managers[profession].recipes.get(recipe_id) or {}, profession)
            else:
                result = self.own_managers[profession].craft(player, recipe_id)
                if result is not None:
                    ok, msg = True, f"Crafted {result.name}."
                    from world.crafting_manager import _tally_craft
                    _tally_craft()
                elif len(player.inventory) >= player.inventory_capacity:
                    ok, msg = False, "Your bags are full."
                else:
                    from world.crafting_manager import missing_text
                    recipe = self.own_managers[profession].recipes.get(recipe_id) or {}
                    ok, msg = False, missing_text(player, recipe.get("inputs"))
        else:
            ok, msg, _ = self.crafting_manager.craft(player, profession, recipe_id,
                                                     at_station=(station != "sawmill" or self._at_sawmill()))
        return ok, msg

    def _attempt_upgrade(self, kit_material_id):
        """Apply kit_material_id to self.selected_upgrade_item. Always the
        PLAYER's own bag/materials, same "it's always the player acting"
        reasoning as _attempt_smelt/_attempt_craft - this tab is never
        shown for a companion subject in the first place (see
        _render_upgrade_tab), so there's no viewed-subject ambiguity to
        guard against here the way _at_forge has to.

        upgrade_item() re-checks can_upgrade() itself and guarantees the
        kit is never consumed on failure, so this method doesn't need to
        duplicate that check - it only needs to turn the result into a
        message, same division of responsibility as _attempt_craft."""
        player = self._crafter()
        item = self.selected_upgrade_item
        if item is None:
            return

        result = upgrade_item(player, item, kit_material_id)
        if result is None:
            self.upgrade_message = "That kit doesn't fit this item."
            self.upgrade_message_color = (240, 140, 140)
            self.upgrade_message_timer = 3.0
        else:
            # upgrade_count is 1 right after the FIRST application (the
            # one that moved the rarity) and 2 right after the SECOND
            # (stats-only, rarity frozen - Kyle: "green stays green") -
            # the message needs to say which one just happened rather
            # than always claiming a rarity change.
            if result.upgrade_count == 1:
                self.upgrade_message = f"{result.name} is now {result.rarity.title()}!"
            else:
                self.upgrade_message = f"{result.name}: stats boosted again."
            self.upgrade_message_color = (140, 220, 160)
            self.upgrade_message_timer = 3.0
            # The item may no longer be eligible for ANY kit (if it just
            # hit upgrade_count == 2, it's permanently done) - clear the
            # selection rather than leaving a stale reference pointing at
            # an item that might not even still list a kit button under
            # it next render.
            self.selected_upgrade_item = None

    def _attempt_attach(self, attachment_id):
        """Fit a weapon attachment to the selected item.

        Same division of responsibility as _attempt_upgrade: attach() re-runs
        its own eligibility checks, so this only turns the result into a
        message. The selection is cleared on success because an attachment is
        permanent and single - the weapon has nothing left to offer, and a
        stale selection would keep rendering buttons attach() would refuse.
        """
        player = self._crafter()
        item = self.selected_upgrade_item
        if item is None:
            return
        result = attach(player, item, attachment_id)
        if result is None:
            self.upgrade_message = "That doesn't fit this weapon."
            self.upgrade_message_color = (240, 140, 140)
        else:
            self.upgrade_message = f"{attachment_label(result)} fitted to {result.name}."
            self.upgrade_message_color = (140, 220, 160)
            self.selected_upgrade_item = None
        self.upgrade_message_timer = 3.0

    def update(self, dt):
        if self.smelt_message_timer > 0:
            self.smelt_message_timer -= dt
            if self.smelt_message_timer <= 0:
                self.smelt_message = None
        if self.craft_message_timer > 0:
            self.craft_message_timer -= dt
            if self.craft_message_timer <= 0:
                self.craft_message = None
        if self.upgrade_message_timer > 0:
            self.upgrade_message_timer -= dt
            if self.upgrade_message_timer <= 0:
                self.upgrade_message = None

    def _tab_list(self):
        """[(key, label)] - Overview, then one tab per learned crafting profession (plus Smelting / Sawmill for the
        gathering professions that have a station), then Upgrade."""
        player = self._crafter()
        if self.view_only:
            return [(k, v[1]) for k, v in CRAFT_TABS.items() if player.knows_profession(v[0])]
        tabs = [("overview", "Overview")]
        if player.knows_profession("mining") or self.active_tab == "smelting":
            tabs.append(("smelting", "Smelting"))
        if player.knows_profession("woodcutting") or self.active_tab == "sawmill":
            tabs.append(("sawmill", "Sawmill"))
        for key in ("blacksmithing", "leatherworking", "alchemy", "tailoring", "woodworking", "engineering", "cooking", "first_aid",
                    "jewelcrafting", "enchanting", "runecrafting"):
            if player.knows_profession(key):
                tabs.append((key, CRAFT_TABS[key][1]))
        from world import signatures
        if signatures.of(player):
            tabs.append((signatures.TAB, "Signature"))
        tabs.append(("upgrade", "Upgrade"))
        from world.rework import TRADES
        if any(player.knows_profession(t) for t in TRADES):
            tabs.append(("rework", "Rework"))
        return tabs

    def render(self, screen):
        _bd.fill(screen, _bd.TRADE_STATION.get(self.active_tab, "menu_workshop"), _bd_theme.SCREEN_BG)
        kit.panel(screen, pygame.Rect(2, 2, SCREEN_WIDTH - 4, SCREEN_HEIGHT - 4), "case", 0.36, shadow=False, clasp=False, sheer=64)
        subject = self._get_subject()

        player = self._crafter()
        tabs = self._tab_list()
        if self.active_tab not in {k for k, _ in tabs}:
            self.active_tab = tabs[0][0] if self.view_only and tabs else "overview"
        base_title = {"overview": "Professions", "smelting": "Smelting", "upgrade": "Upgrade Gear",
                      "rework": "Rework Found Gear"}.get(
            self.active_tab, (CRAFT_TABS.get(self.active_tab, ("", "Professions"))[1]).title())
        if subject is self.state_manager.player and not self.view_only:
            title = base_title
        else:
            title = f"{str(subject.name).split()[0] if not self.view_only else subject.name}'s {base_title}"
        kit.heading(self.renderer, screen, title, (34, 18))
        self._draw_faces(screen)

        # ---- The trades, down the left, each with its skill ----
        self.tab_rects = {}
        y = PANEL_Y
        for key, label in tabs:
            rect = pygame.Rect(TAB_X, y, TAB_W, TAB_H)
            self.tab_rects[key] = rect
            active = self.active_tab == key
            color = COLOR_GOLD if active else (150, 150, 155)
            hover = rect.collidepoint(pygame.mouse.get_pos())
            self._soft(screen, rect, (52, 58, 84) if active else ((30, 38, 62) if hover else (10, 13, 24)),
                       alpha=235 if active else 170, border=COLOR_GOLD if active else None, radius=8)
            if active:
                pygame.draw.rect(screen, COLOR_GOLD, (rect.x + 3, rect.y + 6, 3, rect.h - 12), border_radius=2)
            self.renderer.draw_text(screen, label, (rect.x + 13, rect.y + 6), color=color)
            prof = CRAFT_TABS.get(key, (None,))[0] if key in CRAFT_TABS else (
                "mining" if key == "smelting" else None)
            if prof and player.knows_profession(prof):
                skill_txt = str(player.profession_skills.get(prof, 0))
                tw = self.renderer._get_font("small").size(skill_txt)[0]
                self.renderer.draw_text(screen, skill_txt, (rect.right - tw - 8, rect.y + 8), size="small",
                                        color=(190, 170, 110) if active else (120, 120, 125))
            y += TAB_H + TAB_GAP

        if self.active_tab == "smelting":
            self._render_smelting_tab(screen)
        elif self.active_tab in CRAFT_TABS:
            self._render_craft_tab(screen)
        elif self.active_tab == "upgrade":
            self._render_upgrade_tab(screen)
        elif self.active_tab == "rework":
            self._render_rework_tab(screen)
        else:
            self._render_overview_tab(screen, subject)
        self.renderer.draw_button(screen, self.close_button, "Close")

    def _render_overview_tab(self, screen, subject):
        skills = subject.profession_skills or {}
        known = list(getattr(subject, "known_professions", []))
        from world import profession_manager as pm
        slots = pm.max_primary(subject)
        primaries = pm.primary_count(subject)
        self.renderer.draw_text(screen, f"Primary professions: {primaries} / {slots}", (PANEL_X, 54),
                                color=(180, 180, 190))

        if not known:
            self.renderer.draw_text(screen, "No professions learned yet. Every town has trainers, marked with the profession icon on the map.",
                                    (PANEL_X, PANEL_Y + 10), color=(150, 150, 150))
            return

        labels = dict(PROFESSION_DISPLAY_ORDER)
        ordered = [(k, labels[k]) for k, _ in PROFESSION_DISPLAY_ORDER if k in known]
        ordered += [(k, _trade_label(k)) for k in known if k not in labels]
        # A GRID OF SLIM CARDS (Kyle, 16 Nov 2026: "this orange is wildly ugly and offensive lol. Let's make it sleek
        # and sexy. We have the dark gold look going on... or just to shrink these down and make them elegant!").
        # Two columns, so every trade fits on the screen without scrolling.
        cols, gap = 2, 14
        card_w = (PANEL_WIDTH - gap * (cols - 1)) // cols
        rows = (len(ordered) + cols - 1) // cols
        card_h = max(44, min(60, (SCREEN_HEIGHT - 110 - PANEL_Y) // max(1, rows) - 8))
        for i, (prof_key, label) in enumerate(ordered):
            x = PANEL_X + (i % cols) * (card_w + gap)
            y = PANEL_Y + 6 + (i // cols) * (card_h + 8)
            self._render_profession_card(screen, prof_key, label, skills.get(prof_key, 0),
                                         pygame.Rect(x, y, card_w, card_h), subject)
        y = PANEL_Y + 6 + rows * (card_h + 8) + 6
        self.renderer.draw_text(screen, "Recipes are in the tabs on the left. Smelting needs a Forge, Sawmill recipes need a Sawmill.",
                                (PANEL_X, y), size="small", color=(140, 132, 118))

    #: the overview's palette: dark plates, a thin old-gold edge, and a gold that deepens as the bar fills
    CARD_FILL, CARD_EDGE = (24, 22, 20), (92, 76, 46)
    TRACK, FILL, FILL_DONE, SHINE = (14, 13, 12), (138, 108, 52), (196, 158, 74), (236, 206, 130)

    def _render_profession_card(self, screen, prof_key, label, current_skill, rect, subject=None):
        """One trade: its name and rank, the numbers on the right, and a slim bar underneath."""
        cap = subject.profession_cap(prof_key) if subject is not None else sum(TIER_SKILL_CAPS.values())
        tier = profession_manager.tier_name(subject.profession_tiers.get(prof_key, 0)) if subject is not None else ""
        # the specialisation, beside the rank ("Artisan  Armorsmith"; world/specialisations.py)
        from world import specialisations as _spec
        _sid = _spec.of(subject, prof_key) if subject is not None else None
        if _sid:
            tier = f"{tier}  {_spec.spec(_sid)['name']}"
        cur = min(current_skill, cap)
        done = cap > 0 and cur >= cap
        kit.plate(screen, rect, self.CARD_FILL, self.FILL_DONE if done else self.CARD_EDGE, 1)
        self.renderer.draw_text(screen, label, (rect.x + 12, rect.y + 7), color=(232, 224, 206))
        name_w = self.renderer._get_font("normal", None).size(label)[0]
        self.renderer.draw_text(screen, tier, (rect.x + 20 + name_w, rect.y + 10), size="small",
                                color=(170, 150, 108))
        nums = f"{cur} / {cap}"
        nw = self.renderer._get_font("small", None).size(nums)[0]
        self.renderer.draw_text(screen, nums, (rect.right - 12 - nw, rect.y + 10), size="small",
                                color=self.FILL_DONE if done else (186, 178, 160))
        track = pygame.Rect(rect.x + 12, rect.bottom - 14, rect.w - 24, 6)
        pygame.draw.rect(screen, self.TRACK, track, border_radius=3)
        if cap > 0 and cur > 0:
            fw = max(6, int(track.w * min(1.0, cur / cap)))
            fill = pygame.Rect(track.x, track.y, fw, track.h)
            pygame.draw.rect(screen, self.FILL_DONE if done else self.FILL, fill, border_radius=3)
            pygame.draw.line(screen, self.SHINE, (fill.x + 3, fill.y + 1), (fill.right - 4, fill.y + 1), 1)

    def _render_smelting_tab(self, screen):
        """Recipe list: known recipes (skill-gated) each show their
        inputs, whether the player currently has them, and a Smelt
        button - disabled-looking (but still clickable, to surface the
        "you need a Forge" / "missing materials" message rather than
        silently doing nothing) when out of range of a Forge or short on
        materials."""
        player = self._crafter()
        at_forge = self._at_forge()

        if not at_forge:
            self.renderer.draw_text(screen, "You are not at a Forge. Find one to smelt.",
                                    (PANEL_X, PANEL_Y), color=(220, 160, 120))
        else:
            self.renderer.draw_text(screen, "You're at a forge, so you can smelt.",
                                    (PANEL_X, PANEL_Y), color=(140, 220, 160))

        available = self.smelting_manager.available_recipes(player)
        self.recipe_rects = []

        if not player.knows_profession("mining"):
            self.renderer.draw_text(screen, "You haven't learned Mining. Find a Mining trainer in any town.",
                                    (PANEL_X, PANEL_Y + 40), color=(220, 160, 120))
            self._draw_smelt_message(screen)
            return
        if not available:
            self.renderer.draw_text(screen, "No smelting recipes known yet. Gathering ore raises your Mining skill.",
                                    (PANEL_X, PANEL_Y + 40), color=(150, 150, 150))
            self._draw_smelt_message(screen)
            return

        y = PANEL_Y + 40
        row_h = 56
        for output_id, recipe in available.items():
            mat_def = self.gathering_manager.get_material_def(output_id)
            name = mat_def["name"] if mat_def else output_id

            rect = pygame.Rect(PANEL_X, y, PANEL_WIDTH, row_h - 8)
            can_craft = self.smelting_manager.can_craft(player, output_id)
            hover = rect.collidepoint(pygame.mouse.get_pos())
            self._soft(screen, rect, (44, 42, 52) if hover else (18, 18, 24), alpha=215 if hover else 175,
                       border=(110, 190, 130) if (hover and can_craft and at_forge) else None, radius=10)
            pygame.draw.rect(screen, (140, 220, 160) if (can_craft and at_forge) else (70, 70, 76),
                             (rect.x + 4, rect.y + 8, 3, rect.h - 16), border_radius=2)

            icon_drawn = False
            if mat_def and mat_def.get("icon_id"):
                folder = MATERIAL_TYPE_FOLDERS.get(mat_def["material_type"], mat_def["material_type"])
                sprite = get_icon_sprite(f"assets/gathering_nodes/{folder}/{mat_def['icon_id']}.png", 40)
                if sprite is not None:
                    tile = pygame.Rect(rect.x + 12, rect.y + 3, 42, 42)
                    self._soft(screen, tile, (8, 8, 12), alpha=150, radius=8)
                    screen.blit(sprite, sprite.get_rect(center=tile.center))
                    icon_drawn = True

            text_x = rect.x + (64 if icon_drawn else 18)
            input_parts = []
            for input_id, qty in recipe["inputs"].items():
                input_def = self.gathering_manager.get_material_def(input_id)
                input_name = input_def["name"] if input_def else input_id
                have = player.get_material_quantity(input_id)
                input_parts.append(f"{input_name} {have}/{qty}")
            input_line = "   ".join(input_parts)

            self.renderer.draw_text(screen, name, (text_x, rect.y + 6), color=COLOR_WHITE)
            self.renderer.draw_text(screen, input_line, (text_x, rect.y + 26), size="small", color=COLOR_LIGHT_GRAY)

            self.recipe_rects.append(rect)
            y += row_h

        self._draw_smelt_message(screen)

    def _draw_smelt_message(self, screen):
        if self.smelt_message:
            self.renderer.draw_text(screen, self.smelt_message, (PANEL_X, SCREEN_HEIGHT - 60), color=self.smelt_message_color)

    # ---- SOFTER PANELS (Kyle, 3 Dec 2026: "can we have a nicer crafting UI by chance? less blocky?") ----
    @staticmethod
    def _soft(screen, rect, fill, alpha=200, border=None, radius=9, width=1):
        """A rounded, slightly see-through panel so the station painting shows through, with an optional thin rim."""
        surf = pygame.Surface(rect.size, pygame.SRCALPHA)
        pygame.draw.rect(surf, (*fill[:3], alpha), surf.get_rect(), border_radius=radius)
        if border is not None:
            pygame.draw.rect(surf, (*border[:3], 255), surf.get_rect(), width=width, border_radius=radius)
        screen.blit(surf, rect.topleft)

    def _pill(self, screen, rect, text, on, colour=None):
        kit.leather(self.renderer, screen, rect, text, on, size=13)

    def _tab(self, player):
        """(trade, label, station) for the open tab. The Signature page goes by the recruit's main trade."""
        trade, label, station = CRAFT_TABS[self.active_tab]
        if trade == "signature":
            from world.signatures import trade_of
            return trade_of(player), _trade_label(trade_of(player)), None
        return trade, label, station

    def _craft_recipes(self, profession):
        if self.active_tab == "signature":
            from world.signatures import of as _theirs
            return sorted(_theirs(self._crafter()).items(), key=lambda kv: kv[1]["skill_required"])
        if profession in self.own_managers and self.active_tab != "signature":
            recipes = self.own_managers[profession].recipes
        else:
            recipes = self.crafting_manager.all_recipes(profession)
        from world.recipe_manager import shut
        known = getattr(self._crafter(), "known_recipes", ())
        return sorted(((k, r) for k, r in recipes.items() if k in known or not shut(r)), key=lambda kv: kv[1].get("skill_required", 0))

    def _what_it_makes(self, out):
        """The lines of the card for a row that makes a gem, a material, something to use, or a broken-up ore."""
        kind = out.get("kind")
        if kind == "prospect":
            return ["You break up the ore, and you find a stone or two in it. Better ore has better stones in it."]
        if kind == "consumable":
            from entities.consumable_manager import get_consumable_manager
            c = get_consumable_manager().get_consumable(out.get("consumable_id"))
            _icon, does = self._consumable_preview(out.get("consumable_id"))
            lines = [does, getattr(c, "description", "") or ""]
            if (getattr(c, "required_level", 1) or 1) > 1:
                lines.append(f"Requires Level {c.required_level}")
            return lines
        mid = out.get("material_id")
        from world import jewelcrafting as J
        d = self.gathering_manager.get_material_def(mid) or {}
        g = J.cut(mid)
        if g:
            fits = [c for c in J.COLOURS if c in J.FITS.get(g["color"], ())]
            kind = {"orange": "an orange"}.get(g["color"], f"a {g['color']}")
            return [J.stat_text(g["stats"]), "It goes in a socket of any color." if len(fits) == 3 else f"It's {kind} gem, and it matches a {' or a '.join(fits)} socket." if fits else f"It's {kind} gem."]
        return [d.get("description") or "It's used in other recipes."]

    @staticmethod
    def _in_short(cons):
        """What a bomb, a gadget, a cure or a splint does, short enough for its row. The card has the whole of it."""
        import re
        said = getattr(cons, "description", "") or ""
        if cons.consumable_type == "revive":
            share = re.search(r"with (\d+)% of their health", said)
            return f"Revives an ally with {share.group(1)}% health" if share else "Revives an ally"
        if cons.consumable_type == "cure":
            ills = [k for k in ("poison", "disease", "curse") if k in said.lower()]
            return "Clears " + (", ".join(ills[:-1]) + " and " + ills[-1] if len(ills) > 1 else ills[0]) if ills else ""
        hit = re.search(r"Hits every enemy for [\d,]+ \w+ damage", said)
        if hit:
            return hit.group(0)
        with_number = [x for x in re.split(r"(?<=[.])\s+", said) if re.search(r"\d", x)]
        short = with_number[0].rsplit(": ", 1)[-1].rstrip(".") if with_number else ""
        return short[:1].upper() + short[1:]

    def _consumable_preview(self, consumable_id):
        """(icon or None, one line saying what it does) for a recipe that makes a consumable."""
        cache = self.__dict__.setdefault("_consumable_previews", {})
        if consumable_id in cache:
            return cache[consumable_id]
        icon, text = None, ""
        try:
            from entities.consumable_manager import get_consumable_manager
            from entities.consumable_icons import icon_for
            from entities.consumable import bonus_text
            cons = get_consumable_manager().get_consumable(consumable_id)
            if cons is not None:
                if cons.stat_bonuses:
                    text = ("Well fed: " if cons.consumable_type == "meal" else "") + bonus_text(cons.stat_bonuses)
                elif cons.effect_value:
                    text = {"health_potion": f"Restores {cons.restore_amount()} health",
                            "mana_potion": f"Restores {cons.restore_amount()} mana", "bandage": f"Heals {'everybody for ' if 'whole party' in cons.description else ''}{int(cons.effect_value)} over 3 turns"}.get(cons.consumable_type, "")
                if cons.consumable_type == "bandage":
                    text += "".join(f" and {does}" for word, does in (("bleeding", "stops bleeding"), ("poison", "clears poison"), ("burning", "stops burning"), ("disease", "clears disease")) if word in (cons.description or "")).replace(" and stops bleeding and clears", ", stops bleeding and clears")
                text = text or self._in_short(cons)
            stem = icon_for(consumable_id)
            path = f"assets/icons/consumables/{stem}.png" if stem else None
            if path and os.path.isfile(path):
                icon = pygame.transform.smoothscale(pygame.image.load(path).convert_alpha(), (44, 44))
        except Exception:
            pass
        cache[consumable_id] = (icon, text)
        return cache[consumable_id]

    def _material_icon(self, material_id):
        mat_def = self.gathering_manager.get_material_def(material_id)
        if not mat_def or not mat_def.get("icon_id"):
            return None
        folder = MATERIAL_TYPE_FOLDERS.get(mat_def["material_type"], mat_def["material_type"])
        return get_icon_sprite(f"assets/gathering_nodes/{folder}/{mat_def['icon_id']}.png", 40)

    @staticmethod
    def _difficulty_color(skill, recipe):
        """WoW's recipe colours: orange = always skills up, yellow = usually, green = sometimes, grey = never."""
        req = recipe.get("skill_required", 0)
        orange, yellow, green, grey = recipe.get("skill_range") or (req + 5, req + 15, req + 25, req + 35)
        if skill < orange:
            return (255, 150, 40)
        if skill < yellow:
            return (235, 215, 70)
        if skill < green:
            return (110, 205, 110)
        return (130, 130, 135)

    def _render_craft_tab(self, screen):
        """One scrolling recipe list for Blacksmithing / Alchemy / Tailoring / Woodworking / the Sawmill. Every recipe is
        listed that the character has LEARNED (3 Dec 2026); the trainer shows what comes next."""
        player = self._crafter()
        profession, label, station = self._tab(player)
        self.craft_recipe_rects = []
        self.ask_rects = []           # "Ask Marco" on a friend's recipe (coop/crafting.py)

        if not player.knows_profession(profession):
            self.renderer.draw_text(screen, f"You haven't learned {label}. Find a {label} trainer in any town.",
                                    (PANEL_X, PANEL_Y), color=(220, 160, 120))
            self._draw_craft_message(screen)
            return

        skill = player.profession_skills.get(profession, 0)
        cap = player.profession_cap(profession)
        tier = profession_manager.tier_name(player.profession_tiers.get(profession, 0))
        self.renderer.draw_text(screen, f"{tier} {label if profession != 'woodcutting' and self.active_tab != 'signature' else _trade_label(profession)}:  skill {skill} / {cap}",
                                (PANEL_X, PANEL_Y), color=COLOR_WHITE)
        y = PANEL_Y + 30
        view = self.view_only
        from world import specialisations as _spec
        _sid = _spec.of(player, profession)
        if _sid:
            _s = _spec.spec(_sid)
            self.renderer.draw_text(screen, f"{_s['name']}: {_s['perk_text']}", (PANEL_X, y), color=(220, 196, 120))
            y += 30
        if view:
            pass
        elif station == "sawmill":
            if self._at_sawmill():
                self.renderer.draw_text(screen, "You're at a sawmill, so you can saw.", (PANEL_X, y), color=(140, 220, 160))
            else:
                self.renderer.draw_text(screen, "You are not at a Sawmill. Find one to saw planks.", (PANEL_X, y), color=(220, 160, 120))
            y += 30
        elif skill >= cap and cap < _top_cap():
            self.renderer.draw_text(screen, f"You're at your skill cap. {'An' if label[0] in 'AEIOU' else 'A'} {label} trainer can take you further.", (PANEL_X, y), color=(220, 190, 120))
            y += 30
        if not view and profession == "jewelcrafting" and player.get_material_quantity("jewelers_kit") < 1:
            self.renderer.draw_text(screen, "You need a Jeweler's Kit in your bags. Smiths in towns with a forge sell them.",
                                    (PANEL_X, y), color=(220, 160, 120))
            y += 30
        if profession == "enchanting" and not view:
            from world.enchanting import rods as _rods
            if not any(player.get_material_quantity(r) for r in _rods()):
                self.renderer.draw_text(screen, "Formulas need a runed rod in your bags. Enchanters sell them and blacksmiths make them.",
                                        (PANEL_X, y), color=(220, 160, 120))
            else:
                self.renderer.draw_text(screen, "Disenchant gear and read your scrolls onto it with the Enchant button in your bags.",
                                        (PANEL_X, y), color=(170, 170, 180))
            y += 30

        # ONLY WHAT YOU KNOW (Kyle, 3 Dec 2026: "we should not be able to see unlearnt crafting things bro.
        # unless its by a trainer"). The trainer's window is where the next recipes are shown; a pattern
        # still to be found stays a surprise.
        recipes = [(rid, r) for rid, r in self._craft_recipes(profession) if player.knows_recipe(rid)]
        if self.active_tab == "signature":
            coming = next((r["skill_required"] for rid, r in self._craft_recipes(profession) if not player.knows_recipe(rid)), None)
            who = str(player.name).split()[0]
            line = f"Only {who} can make these." + (f" The {'next' if recipes else 'first'} one comes at {coming} {_trade_label(profession)}." if coming else "")
            self.renderer.draw_text(screen, line, (PANEL_X, y), color=(214, 190, 130))
            y += 30
            if not recipes:
                self._draw_craft_message(screen)
                return
        if not recipes:
            _who = _trade_label(profession)
            self.renderer.draw_text(screen, f"No {label} recipes were linked." if view else
                                    f"You don't know any {label} recipes yet. {'An' if _who[0].upper() in 'AEIOU' else 'A'} {_who} trainer will "
                                    f"teach you your first ones.", (PANEL_X, y + 6), color=(200, 180, 140))
            self._draw_craft_message(screen)
            return

        # ---- SUB-TABS (Kyle, 14 Nov: "rather than going through ALL tailoring, i might just want
        # bags"): one per kind of thing this trade makes, from what each recipe makes, with "All"
        # first and a "Can craft" toggle on the end.
        from world.recipe_categories import category, ordered
        cats = {rid: category(r) for rid, r in recipes}
        labels = ["All"] + ordered(cats.values())
        chosen = self.craft_filter.get(self.active_tab, "All")
        if chosen not in labels:
            chosen = "All"
        self.subtab_rects = []
        font = self.renderer._get_font("small")
        sx, sy = PANEL_X, y
        for lab in labels + ([] if view else ["__craftable__"]):
            text = "Can craft" if lab == "__craftable__" else lab
            w = font.size(text)[0] + 18
            if sx + w > PANEL_X + PANEL_WIDTH:
                sx, sy = PANEL_X, sy + 28
            rect = pygame.Rect(sx, sy, w, 24)
            on = (lab == chosen) or (lab == "__craftable__" and self.only_craftable)
            self._pill(screen, rect, text, on)
            self.subtab_rects.append((lab, rect))
            sx += w + 6
        hint = ("The counts are what you have of each. Hover a recipe to see what it makes." if view else
                "Click to craft one. Shift-click for five. Ctrl-click for as many as you can.")
        self.renderer.draw_text(screen, hint, (PANEL_X, sy + 28), size="small", color=(130, 130, 138))
        y = sy + 50
        if chosen != "All":
            recipes = [(rid, r) for rid, r in recipes if cats[rid] == chosen]
        if self.only_craftable:
            if profession in self.own_managers and self.active_tab != "signature":
                recipes = [(rid, r) for rid, r in recipes if self.own_managers[profession].can_craft(player, rid)]
            else:
                recipes = [(rid, r) for rid, r in recipes if self.crafting_manager.can_craft(player, profession, rid)]
        if not recipes:
            self.renderer.draw_text(screen, "Nothing here you can make right now." if self.only_craftable
                                    else "Nothing in this tab.", (PANEL_X, y + 6), color=(150, 150, 155))
        row_h = 54
        visible = max(1, (SCREEN_HEIGHT - 80 - y) // row_h)
        self.craft_scroll = max(0, min(self.craft_scroll, max(0, len(recipes) - visible)))
        if len(recipes) > visible:
            self.renderer.draw_text(screen, f"Scroll for more ({self.craft_scroll + 1}-{min(len(recipes), self.craft_scroll + visible)} of {len(recipes)})",
                                    (SCREEN_WIDTH - 520, PANEL_Y), size="small", color=(150, 150, 150))

        from ui.scrollbar import ScrollBar, GUTTER
        if not hasattr(self, "craft_bar"):
            self.craft_bar = ScrollBar()
        list_area = pygame.Rect(PANEL_X, y, PANEL_WIDTH, visible * row_h - 6)
        self.craft_bar.draw(screen, ScrollBar.track_for(list_area), self.craft_scroll,
                            max(0, len(recipes) - visible), visible)
        hover_rows = []         # (rect, title, lines): rows whose text was cut short, shown whole on hover
        gear_rows = []          # (rect, item): gear a row makes, shown as its full item card on hover
        input_rows = []         # (rect, recipe): the ingredients line, hovered for where each one comes from
        for recipe_id, recipe in recipes[self.craft_scroll:self.craft_scroll + visible]:
            rect = pygame.Rect(PANEL_X, y, PANEL_WIDTH - GUTTER, row_h - 6)
            req = recipe.get("skill_required", 0)
            unlocked = skill >= req
            if profession in self.own_managers and self.active_tab != "signature":
                can_craft = self.own_managers[profession].can_craft(player, recipe_id)
                name = recipe["name"]
            else:
                can_craft = self.crafting_manager.can_craft(player, profession, recipe_id)
                name = self.crafting_manager.output_name(recipe)
            hover = rect.collidepoint(pygame.mouse.get_pos())
            self._soft(screen, rect, (44, 42, 52) if hover else (18, 18, 24), alpha=215 if hover else 175,
                       border=(110, 190, 130) if (hover and can_craft) else None, radius=10)
            # the difficulty colour as a slim bar on the left edge, where the hard border used to be
            pygame.draw.rect(screen, self._difficulty_color(skill, recipe) if unlocked else (70, 70, 76),
                             (rect.x + 4, rect.y + 8, 3, rect.h - 16), border_radius=2)

            out = recipe.get("output", {})
            sprite = self._material_icon(out.get("material_id")) if out.get("kind") == "material" else None
            if sprite is None:
                first_input = next(iter(recipe["inputs"]), None)
                sprite = self._material_icon(first_input) if first_input else None
            # WHAT YOU ARE MAKING, not what it is made of. A consumable's row showed its first
            # ingredient's icon and never said what the thing did, so every Cooking row was a
            # picture of raw meat and a name.
            effect = ""
            if out.get("kind") == "material":
                from world.jewelcrafting import cut as _cut
                g = _cut(out.get("material_id"))
                if g:
                    from world.jewelcrafting import stat_text
                    effect = f"{g['color'].capitalize()}: {stat_text(g['stats'])}"
                from world.runes import rune as _rune
                if _rune(out.get("material_id")):
                    full = _rune(out["material_id"])["text"]
                    hover_rows.append((rect, recipe["name"], [full]))
                    effect = self.renderer.truncate(full, rect.right - 140 - (rect.x + 410), size="small")
                from world.enchanting import enchant as _enchant, label as _elabel
                if _enchant(out.get("material_id")):
                    e = _enchant(out["material_id"])
                    full = __import__("world.enchanting", fromlist=["proc_line"]).proc_line(e, self.state_manager.player) if e.get("proc") else _elabel(out["material_id"])
                    hover_rows.append((rect, recipe["name"], [full]))
                    effect = self.renderer.truncate(full, rect.right - 140 - (rect.x + 410), size="small")
            elif out.get("kind") == "prospect":
                effect = "A stone or two from this ore"
            elif out.get("kind") in ("armor", "weapon", "bag", "fixed"):
                # WHAT IT MAKES, before you make it (Kyle, 14 Nov: "so you see it before you craft
                # it"). Authored gear is the same every time, so this is the real item.
                from world import crafted_items
                made = crafted_items.preview(recipe_id, recipe)
                if made is not None:
                    gear_rows.append((rect, made))
                    effect = self.renderer.truncate(crafted_items.summary(made), rect.right - 140 - (rect.x + 330),
                                                    size="small")
                    icon = self._gear_icon(made, 40)
                    if icon is not None:
                        sprite = icon
            if out.get("kind") == "consumable":
                made, effect = self._consumable_preview(out.get("consumable_id"))
                effect = self.renderer.truncate(effect, rect.right - 140 - (rect.x + 330), size="small") if effect else effect
                sprite = made or sprite
            if out.get("kind") in ("material", "consumable", "prospect") and not any(r_ is rect for r_, _t, _l in hover_rows):
                hover_rows.append((rect, recipe["name"], self._what_it_makes(out)))      # every row says what it makes (Kyle, 27 Dec 2026: "these dont even show what they do")
            if sprite is not None:
                tile = pygame.Rect(rect.x + 12, rect.y + 3, 42, 42)
                self._soft(screen, tile, (8, 8, 12), alpha=150, radius=8)
                screen.blit(sprite, sprite.get_rect(center=tile.center))
            text_x = rect.x + (64 if sprite is not None else 18)
            if effect:
                # enchanting's names run long ("Enchant 2H Weapon: Superior Spell Power"), so its
                # effect column starts further right
                effect_x = rect.x + (410 if profession in ("enchanting", "runecrafting") else 330)
                self.renderer.draw_text(screen, effect, (effect_x, rect.y + 6), size="small",
                                        color=(140, 220, 160) if unlocked else (90, 120, 100))

            parts = []          # (text, colour): enough is green, some is amber, none is red (B5)
            for input_id, qty in recipe["inputs"].items():
                mat_def = self.gathering_manager.get_material_def(input_id)
                have = player.get_material_quantity(input_id)
                colour = ((140, 210, 140) if have >= qty else (230, 180, 90) if have else (220, 120, 110)) \
                    if unlocked else (100, 100, 105)
                parts.append((f"{mat_def['name'] if mat_def else input_id} {have}/{qty}", colour))
            tools = recipe.get("tool")
            if isinstance(tools, list) and tools:
                # a runed rod of this tier or better, needed in the bags and never used up
                have = any(player.get_material_quantity(t) for t in tools)
                tdef = self.gathering_manager.get_material_def(tools[0]) or {}
                parts.append((f"{tdef.get('name', tools[0])}{'+' if len(tools) > 1 else ''} "
                              f"({'have' if have else 'needed'})",
                              ((140, 210, 140) if have else (220, 120, 110)) if unlocked else (100, 100, 105)))
            self.renderer.draw_text(screen, name, (text_x, rect.y + 4), color=COLOR_WHITE if unlocked else (120, 120, 125))
            px = text_x
            small = self.renderer._get_font("small")
            for text, colour in parts:
                self.renderer.draw_text(screen, text, (px, rect.y + 25), size="small", color=colour)
                px += small.size(text)[0] + 16
            input_rows.append((pygame.Rect(text_x, rect.y + 22, max(40, px - text_x), 20), recipe))
            from world.crafting_manager import transmute_wait as _tw
            seer = self.viewer
            ask_for = None
            if view:
                tag, tag_col = (("You know it", (140, 220, 160)) if seer is not None and seer.knows_recipe(recipe_id)
                                else (f"Skill {req}", self._difficulty_color(skill, recipe)))
                # CRAFT FOR A FRIEND (coop/crafting.py): you have the materials and they're in the game
                who = getattr(player, "name", "")
                if seer is not None and seer.has_materials(recipe.get("inputs") or {}):
                    try:
                        from coop.crafting import get_crafts
                        if get_crafts().can_ask(who):
                            ask_for = who
                    except Exception:                      # noqa: BLE001
                        ask_for = None
            elif unlocked and _tw(player, profession, recipe_id, recipe):
                from world import callboard as _cb
                tag, tag_col = f"Ready in {max(1, round(_cb.hours_left()))}h", (200, 170, 110)
            elif unlocked:
                tag, tag_col = (("Ready", (140, 220, 160)) if can_craft else
                                (f"Skill {req}", self._difficulty_color(skill, recipe)))
            else:
                tag, tag_col = f"Needs {req}", (210, 120, 115)
            tw = small.size(tag)[0] + 22
            pill = pygame.Rect(rect.right - tw - 14, rect.centery - 12, tw, 24)
            self._pill(screen, pill, tag, False, colour=tag_col)
            if ask_for:
                label = f"Ask {ask_for}"
                aw = small.size(label)[0] + 22
                ask = pygame.Rect(pill.x - aw - 8, pill.y, aw, 24)
                self._pill(screen, ask, label, ask.collidepoint(pygame.mouse.get_pos()), colour=COLOR_GOLD)
                self.__dict__.setdefault("ask_rects", []).append((recipe_id, profession, ask))
            self.craft_recipe_rects.append((recipe_id, rect))
            y += row_h

        self._draw_craft_message(screen)
        # hover a row for the whole description (Kyle, 14 Nov: runes and enchants that run off)
        mouse = pygame.mouse.get_pos()
        # the ingredients line first: where each one comes from (crafting backlog B8)
        for rect, recipe in input_rows:
            if rect.collidepoint(mouse):
                self._draw_sources(screen, recipe, mouse)
                return
        for rect, item in gear_rows:
            if rect.collidepoint(mouse):
                self._draw_gear_card(screen, item, mouse)
                return
        for rect, title, lines in hover_rows:
            if rect.collidepoint(mouse):
                from ui.hover_text import draw_hover
                draw_hover(screen, self.renderer, title, lines, mouse)
                break

    def _draw_sources(self, screen, recipe, mouse):
        """Each ingredient of a recipe and where it comes from. Never a hidden zone or seller."""
        from ui.hover_text import draw_hover
        from world.material_sources import lines as source_lines
        player = self._crafter()
        rows = []
        for mid, qty in recipe.get("inputs", {}).items():
            mdef = self.gathering_manager.get_material_def(mid) or {}
            rows.append(f"{mdef.get('name', mid)}: you have {player.get_material_quantity(mid)} of {qty}")
            rows.extend(f"   {t}" for t in (source_lines(mid) or ["There's nowhere obvious, so keep your eyes open."]))
        draw_hover(screen, self.renderer, "Where the materials come from", rows, mouse)

    def _gear_icon(self, item, size):
        """The item's own icon, through the same helper the bags use. None if there isn't one."""
        helper = self.icon_ui_helper or getattr(self.state_manager, "icon_ui_helper", None)
        if not helper or not getattr(item, "icon_id", None):
            return None
        cache = self.__dict__.setdefault("_gear_icons", {})
        key = (item.icon_id, item.rarity, size)
        if key not in cache:
            try:
                cache[key] = helper.get_item_icon_surface(
                    {"name": item.name, "icon_id": item.icon_id, "rarity": item.rarity}, size=size)
            except Exception:
                cache[key] = None
        return cache[key]

    def _draw_gear_card(self, screen, item, mouse):
        """The full item card a recipe makes: the bag's own tooltip, so it reads exactly as the item will
        once it's made, comparison to what you're wearing included."""
        from ui.screens.inventory_screen import InventoryScreen

        class _Card:
            renderer = self.renderer
            last_tooltip_rect = None

            def _get_subject(_s):
                return self._get_subject()

        try:
            InventoryScreen._draw_item_tooltip(_Card(), screen, item, mouse)
        except Exception:
            from ui.hover_text import draw_hover
            from world import crafted_items
            draw_hover(screen, self.renderer, item.name, [crafted_items.summary(item)], mouse)

    def _draw_craft_message(self, screen):
        if self.craft_message:
            self.renderer.draw_text(screen, self.craft_message, (PANEL_X, SCREEN_HEIGHT - 60), color=self.craft_message_color)

    def _render_upgrade_tab(self, screen):
        """Profession-agnostic Upgrade Kit screen (Kyle, Oct 2026: "This
        will be for every crafting thing too. Leather worker, tailor,
        etc.") - scans the PLAYER's entire bag for crafted+eligible
        items rather than anything Blacksmithing-specific, so it needs no
        rework when a second crafting profession ships. Always the
        player's own bag (never a viewed companion's - this tab's
        button/content ignores self.subject entirely, same "upgrading is
        a player action" reasoning _attempt_smelt/_attempt_craft already
        use for crafting itself).

        Two-step flow: click an eligible item on the left to select it
        (stored in self.selected_upgrade_item), which reveals the one
        kit button that actually fits its current rarity on the right
        (get_kit_for_item already returns at most one match - there's
        never a choice to make between competing kits, so this never
        needs to show kits that don't apply)."""
        player = self._crafter()
        self.upgrade_item_rects = []
        self.upgrade_kit_button_rects = []
        self.attachment_button_rects = []

        # Two independent reasons an item can appear here, so the tab is one
        # place for "permanently improve this item" rather than two:
        #   - a crafted piece with an upgrade kit still available, or
        #   - a ranged weapon that can still take an attachment (which does
        #     NOT require is_crafted - a scope goes on a dropped rifle too).
        from world import raid_craft as RC
        from world import mythic_raise as MR
        worn = [i for i in player.equipment.get_all_equipped() if RC.can_be_raised(i) or MR.can_be_raised(i)]
        eligible = worn + [item for item in player.inventory
                    if (getattr(item, "is_crafted", False) and get_kit_for_item(item) is not None)
                    or (is_attachable(item) and attachments_for_item(item)) or RC.can_be_raised(item) or MR.can_be_raised(item)]
        self.raise_button = None

        if not eligible:
            self.renderer.draw_text(
                screen,
                "Nothing in your bags can be improved right now.",
                (PANEL_X, PANEL_Y), color=(150, 150, 150))
            self.renderer.draw_text(
                screen,
                "Crafted gear takes upgrade kits. Guns, bows and crossbows take scopes and limbs. Raid embers raise crafted epics, and Frontier Crowns raise mythic gear.",
                (PANEL_X, PANEL_Y + 28), size="small", color=(120, 120, 120))
            self._draw_upgrade_message(screen)
            return

        list_width = 420
        self.renderer.draw_text(screen, "ELIGIBLE ITEMS", (PANEL_X, PANEL_Y), color=COLOR_GOLD)
        y = PANEL_Y + 32
        row_h = 48
        fit = max(1, (SCREEN_HEIGHT - y - 56) // row_h)
        self.upgrade_scroll = max(0, min(self.upgrade_scroll, len(eligible) - fit))
        if len(eligible) > fit:
            self.renderer.draw_text(screen, f"{self.upgrade_scroll + 1} to {min(len(eligible), self.upgrade_scroll + fit)} of {len(eligible)}, scroll for more",
                                    (PANEL_X + 190, PANEL_Y + 6), size="small", color=(150, 150, 150))
        for item in eligible[self.upgrade_scroll:self.upgrade_scroll + fit]:
            rect = pygame.Rect(PANEL_X, y, list_width, row_h - 8)
            selected = item is self.selected_upgrade_item
            border_color = COLOR_GOLD if selected else (100, 100, 100)
            kit.plate(screen, rect, (30, 30, 35), border_color)
            self.renderer.draw_text(screen, item.name, (rect.x + 10, rect.y + 2), color=COLOR_WHITE)
            status = f"{item.rarity.title()}"
            if getattr(item, "is_crafted", False):
                status += f"   ({item.upgrade_count}/{MAX_UPGRADE_COUNT} upgrades used)"
            if MR.can_be_raised(item):
                status = f"{'Worn, i' if item in worn else 'I'}tem level {item.item_level}, mythic"
            if RC.can_be_raised(item):
                status = f"{'Worn, i' if item in worn else 'I'}tem level {item.item_level}" + (f", {RC.NAMES[RC.tier_of(item)]}" if RC.tier_of(item) != "normal" else "") + f"   ({item.upgrade_count}/{MAX_UPGRADE_COUNT} kits)"
            if is_attachable(item):
                fitted = attachment_label(item)
                status += f"   [{fitted}]" if fitted else "   [no attachment]"
            self.renderer.draw_text(screen, status, (rect.x + 10, rect.y + 20), size="small", color=COLOR_LIGHT_GRAY)
            self.upgrade_item_rects.append((item, rect))
            y += row_h

        # ---- Right-hand panel: the kit (singular) that fits the
        # currently-selected item, or a prompt to pick one ----
        panel_x = PANEL_X + list_width + 40
        chosen = self.selected_upgrade_item
        only_raise = chosen is not None and (RC.can_be_raised(chosen) or MR.can_be_raised(chosen)) and not attachments_for_item(chosen) and get_kit_for_item(chosen) is None
        if not only_raise:
            self.renderer.draw_text(screen, "APPLY KIT", (panel_x, PANEL_Y), color=COLOR_GOLD)

        if self.selected_upgrade_item is None:
            self.renderer.draw_text(screen, "Select an item on the left.",
                                    (panel_x, PANEL_Y + 32), color=(150, 150, 150))
            self._draw_upgrade_message(screen)
            return

        item = self.selected_upgrade_item
        kit_id = get_kit_for_item(item) if getattr(item, "is_crafted", False) else None
        fits = attachments_for_item(item)
        next_y = PANEL_Y + 32
        if RC.can_be_raised(item) or MR.can_be_raised(item):
            next_y = self._draw_raise(screen, player, item, panel_x, PANEL_Y if only_raise else SCREEN_HEIGHT - 250)
            if kit_id is None and not fits:
                self._draw_upgrade_message(screen)
                return
            next_y = PANEL_Y + 32

        if kit_id is None and fits:
            # Attachment-only item (a dropped rifle, or a crafted one whose
            # kits are spent). Skip the kit panel entirely rather than showing
            # the "fully upgraded" dead end, which would be misleading when
            # there IS still something to fit.
            self._draw_attachment_buttons(screen, player, item, panel_x, next_y, fits)
            self._draw_upgrade_message(screen)
            return

        if kit_id is None:
            # item.upgrade_count has hit MAX_UPGRADE_COUNT (2) - both
            # applications (rank+stats, then stats-only) are already
            # used up and this item can never be upgraded again.
            # Defensive rather than expected in practice, since
            # selection is cleared on every successful upgrade
            # (_attempt_upgrade), so this item shouldn't normally still
            # be selected once it's maxed.
            self.renderer.draw_text(screen, f"{item.name} is already fully upgraded.",
                                    (panel_x, PANEL_Y + 32), color=(150, 150, 150))
            self._draw_upgrade_message(screen)
            return

        have_qty = player.get_material_quantity(kit_id)
        kit_name = kit_id.replace("upgrade_kit_", "").title() + " Upgrade Kit"

        # Application 1 moves the rarity up one rank; application 2
        # (item.upgrade_count == 1 at this point - get_kit_for_item above
        # already excludes upgrade_count >= 2) is stats-only and the
        # rarity is frozen at whatever application 1 left it at (Kyle:
        # "green stays green") - the label needs to say which is about
        # to happen, not always claim a rarity change.
        if item.upgrade_count == 0:
            to_rarity = next_rarity_for(item.rarity)
            if to_rarity == item.rarity:     # an epic: a kit never makes a legendary
                effect_line = f"+10% stats, Refined, stays {item.rarity.title()}   (have {have_qty})"
            else:
                effect_line = f"{item.rarity.title()} -> {to_rarity.title()}, +10% stats, Refined   (have {have_qty})"
        else:
            # Read the tag from UPGRADE_TAGS rather than hardcoding the word,
            # so renaming a tier never leaves the button lying about it.
            effect_line = f"+20% stats, {UPGRADE_TAGS[2]}, stays {item.rarity.title()}   (have {have_qty})"

        rect = pygame.Rect(panel_x, PANEL_Y + 32, 360, 64)
        can_apply = have_qty >= 1
        border_color = (140, 220, 160) if can_apply else (100, 100, 100)
        kit.plate(screen, rect, (30, 30, 35), border_color)
        self.renderer.draw_text(screen, kit_name, (rect.x + 10, rect.y + 8), color=COLOR_WHITE)
        self.renderer.draw_text(
            screen,
            effect_line,
            (rect.x + 10, rect.y + 32), size="small", color=COLOR_LIGHT_GRAY)
        self.upgrade_kit_button_rects.append((kit_id, rect))

        # A crafted gun can take BOTH a kit and a scope, so the attachments
        # render under the kit rather than instead of it.
        if fits:
            self._draw_attachment_buttons(screen, player, item, panel_x, rect.bottom + 16, fits)

        self._draw_upgrade_message(screen)

    def _draw_raise(self, screen, player, item, x, y):
        """A crafted epic's next raid difficulty: what it'd be, what it takes, and the button (world/raid_craft.py)."""
        from ui import tier_card
        from world import mythic_raise as MR, raid_craft as RC
        if MR.can_be_raised(item):
            return self._draw_crowns(screen, player, item, x, y)
        to = RC.next_tier(item)
        mat, n = RC.cost(item)
        no = RC.why_not(player, item)
        rect = pygame.Rect(x, y + 26, min(430, SCREEN_WIDTH - x - 40), 118)
        self.renderer.draw_text(screen, "RAISE IT", (x, y), color=COLOR_GOLD)
        tier_card.frame(screen, rect, to)
        tier_card.title(screen, self.renderer.bold(20), RC.NAMES[to], (rect.x + 18, rect.y + 14), to)
        self.renderer.draw_text(screen, f"Item level {item.item_level} to {item.item_level + RC.STEP}. Gems, enchantments and kits stay on it.",
                                (rect.x + 18, rect.y + 44), size="small", color=COLOR_WHITE)
        self.renderer.draw_text(screen, f"{n} {RC.NAMES[to]} Embers (you have {player.get_material_quantity(mat)}) and {RC.trade(item).title()} {RC.SKILL}",
                                (rect.x + 18, rect.y + 64), size="small", color=COLOR_WHITE)
        b = pygame.Rect(rect.x + 18, rect.y + 84, 130, 26)
        self.renderer.draw_button(screen, b, "Raise it", color=None if no is None else (44, 44, 50))
        if no:
            self.renderer.draw_text(screen, no, (b.right + 12, b.y + 5), size="small", color=(255, 170, 160))
        self.raise_button = b
        return rect.bottom + 12

    def _draw_crowns(self, screen, player, item, x, y):
        """A mythic piece's next key level, bought with Frontier Crowns (world/mythic_raise.py)."""
        from world import mythic_raise as MR
        to, (mat, n), no = MR.next_level(item), MR.cost(item), MR.why_not(player, item)
        rect = pygame.Rect(x, y + 26, min(430, SCREEN_WIDTH - x - 40), 118)
        self.renderer.draw_text(screen, "RAISE IT", (x, y), color=COLOR_GOLD)
        kit.plate(screen, rect, (22, 40, 30), (110, 210, 130))
        screen.blit(self.renderer.bold(20).render(f"Mythic +{MR.key_for(to)}", True, (150, 240, 165)), (rect.x + 18, rect.y + 12))
        self.renderer.draw_text(screen, f"Item level {item.item_level} to {item.item_level + to - MR.level_of(item)}. Gems and enchantments stay on it.", (rect.x + 18, rect.y + 44), size="small", color=COLOR_WHITE)
        self.renderer.draw_text(screen, f"{n} Frontier Crowns (you have {player.get_material_quantity(mat)})", (rect.x + 18, rect.y + 64), size="small", color=COLOR_WHITE)
        b = pygame.Rect(rect.x + 18, rect.y + 84, 130, 26)
        self.renderer.draw_button(screen, b, "Raise it", color=None if no is None else (44, 44, 50))
        if no:
            self.renderer.draw_text(screen, no, (b.right + 12, b.y + 5), size="small", color=(255, 170, 160))
        self.raise_button = b
        return rect.bottom + 12

    def _attempt_raise(self):
        from world import mythic_raise as MR, raid_craft as RC
        if MR.can_be_raised(self.selected_upgrade_item):
            RC = MR
        ok, msg = RC.raise_piece(self._crafter(), self.selected_upgrade_item)
        self.upgrade_message, self.upgrade_message_color, self.upgrade_message_timer = msg, (140, 220, 160) if ok else (240, 140, 140), 4.0
        if ok and not RC.can_be_raised(self.selected_upgrade_item):
            self.selected_upgrade_item = None

    def _draw_attachment_buttons(self, screen, player, item, panel_x, y, fits):
        """One button per attachment that fits this weapon.

        Unlike upgrade kits - where get_kit_for_item returns at most one match,
        so there is never a choice - several attachments fit a given weapon
        type at once (a rifle accepts any of the four scopes). They are listed
        strongest-first so the obvious pick is at the top, with the ones the
        player does not hold greyed rather than hidden, so the line is visible
        as something to work toward.
        """
        self.renderer.draw_text(screen, "FIT ATTACHMENT", (panel_x, y), color=COLOR_GOLD)
        y += 30
        for aid in sorted(fits, key=lambda a: -ATTACHMENTS[a]["damage"]):
            spec = ATTACHMENTS[aid]
            have = player.get_material_quantity(aid)
            rect = pygame.Rect(panel_x, y, 360, 44)
            can = have >= 1
            kit.plate(screen, rect, (30, 30, 35), (140, 220, 160) if can else (100, 100, 100))
            self.renderer.draw_text(screen, spec["name"], (rect.x + 10, rect.y + 5),
                                    color=COLOR_WHITE if can else (130, 130, 130))
            self.renderer.draw_text(
                screen, f"+{spec['damage']} weapon damage, permanent   (have {have})",
                (rect.x + 10, rect.y + 24), size="small", color=COLOR_LIGHT_GRAY)
            if can:
                self.attachment_button_rects.append((aid, rect))
            y += 50

    # ------------------------------------------------------------------------------------- reworking found gear
    def _attempt_rework(self, action, payload):
        """Research a copy, spend a rework on a stat, or reroll (world/rework.py). Always the player's own."""
        from world import rework as RW
        player = self._crafter()
        item = self.selected_rework_item
        if item is None:
            return
        party = self.state_manager.get_party() if hasattr(self.state_manager, "get_party") else None
        if action == "research":
            ok, msg = RW.research(player, item)
        elif action == "stat":
            ok, msg = RW.rework(player, item, payload, party)
        else:
            ok, msg = RW.reroll(player, item, party)
        self.upgrade_message = msg
        self.upgrade_message_color = (140, 220, 160) if ok else (240, 140, 140)
        self.upgrade_message_timer = 3.0

    def _render_rework_tab(self, screen):
        """Found gear (bag and worn) a trade the player knows can rework: research it from duplicates, then spend two
        reworks on the stats they pick, or reroll (Kyle, 2 Dec 2026)."""
        from world import rework as RW
        from world.upgrade_manager import MAX_UPGRADE_COUNT  # noqa: F401  (the Upgrade tab's sibling)
        player = self._crafter()
        self.rework_item_rects = []
        self.rework_action_rects = []
        worn = [i for i in player.equipment.get_all_equipped()]
        pool = worn + [i for i in player.inventory if i not in worn]
        items = [i for i in pool if RW.eligible(i) and player.knows_profession(RW.trade_for(i))]
        if not items:
            self.renderer.draw_text(screen, "Nothing you're carrying or wearing can be reworked by your trades.",
                                    (PANEL_X, PANEL_Y), color=(150, 150, 150))
            self.renderer.draw_text(screen, "Found gear (not crafted) can be reworked by the trade that matches it, "
                                    f"once you've taken {RW.RESEARCH_COPIES} copies apart to learn it.",
                                    (PANEL_X, PANEL_Y + 28), size="small", color=(120, 120, 120))
            self._draw_upgrade_message(screen)
            return
        list_width, row_h = 420, 48
        visible = max(1, (SCREEN_HEIGHT - PANEL_Y - 120) // row_h)
        self.rework_scroll = min(self.rework_scroll, max(0, len(items) - visible))
        self.renderer.draw_text(screen, "FOUND GEAR", (PANEL_X, PANEL_Y), color=COLOR_GOLD)
        y = PANEL_Y + 32
        for item in items[self.rework_scroll:self.rework_scroll + visible]:
            rect = pygame.Rect(PANEL_X, y, list_width, row_h - 8)
            kit.plate(screen, rect, (30, 30, 35), COLOR_GOLD if item is self.selected_rework_item else (100, 100, 100))
            self.renderer.draw_text(screen, item.name, (rect.x + 10, rect.y + 6), color=COLOR_WHITE)
            state = ("learned" if RW.known(player, item)
                     else f"research {RW.progress(player, item)}/{RW.RESEARCH_COPIES}")
            sub = (f"{'Worn, ' if item in worn else ''}{RW.trade_for(item).title()}   {state}   "
                   f"reworked {getattr(item, 'rework_count', 0)}/{RW.MAX_REWORKS}")
            self.renderer.draw_text(screen, sub, (rect.x + 10, rect.y + 24), size="small", color=COLOR_LIGHT_GRAY)
            self.rework_item_rects.append((item, rect))
            y += row_h
        px = PANEL_X + list_width + 40
        self.renderer.draw_text(screen, "REWORK", (px, PANEL_Y), color=COLOR_GOLD)
        item = self.selected_rework_item
        if item is None or item not in items:
            self.selected_rework_item = None
            self.renderer.draw_text(screen, "Select a piece on the left.", (px, PANEL_Y + 32), color=(150, 150, 150))
            self._draw_upgrade_message(screen)
            return
        trade, need = RW.trade_for(item), RW.skill_for(item)
        have = (player.profession_skills or {}).get(trade, 0)
        y = PANEL_Y + 32
        self.renderer.draw_text(screen, f"{trade.replace('_', ' ').title()} {need} needed (you have {have})", (px, y),
                                color=COLOR_LIGHT_GRAY if have >= need else (240, 140, 140))
        y += 28
        if not RW.known(player, item):
            n = len(RW.duplicates(player, item))
            self.renderer.draw_text(screen, f"Research: {RW.progress(player, item)} of {RW.RESEARCH_COPIES} copies taken "
                                    f"apart. Spare copies in your bags: {n}.", (px, y), size="small",
                                    color=COLOR_LIGHT_GRAY)
            y += 26
            b = pygame.Rect(px, y, 260, 36)
            self.renderer.draw_button(screen, b, "Take a copy apart")
            self.rework_action_rects.append(("research", None, b))
            self._draw_upgrade_message(screen)
            return
        kind, k, cu = RW.cost(item)
        from entities.coins import coins
        self.renderer.draw_text(screen, f"Reworks used {getattr(item, 'rework_count', 0)}/{RW.MAX_REWORKS}.  Each one: "
                                f"{k} x {RW.kit_name(kind) if kind else 'no kit'} (have "
                                f"{player.get_material_quantity(kind) if kind else 0}) and {coins(cu)}",
                                (px, y), size="small", color=COLOR_LIGHT_GRAY)
        y += 26
        if getattr(item, "rework_count", 0) < RW.MAX_REWORKS:
            self.renderer.draw_text(screen, "Add two item levels of one stat:", (px, y), size="small", color=COLOR_GOLD)
            y += 22
            from world.crafted_items import SHORT
            col_w, bh = min(182, (SCREEN_WIDTH - px - 30) // 3), 30
            for i, (stat, amt, own) in enumerate(RW.choices(item)[:24]):
                bx, by = px + (i % 3) * (col_w + 8), y + (i // 3) * (bh + 6)
                b = pygame.Rect(bx, by, col_w, bh)
                label = f"+{amt} {SHORT.get(stat, stat.replace('_', ' ').title())}" + ("  (has)" if own else "")
                self.renderer.draw_button(screen, b, label, color=(60, 70, 50) if own else None)
                self.rework_action_rects.append(("stat", stat, b))
            y += ((min(24, len(RW.choices(item))) + 2) // 3) * (bh + 6) + 8
        if getattr(item, "rework_count", 0):
            for e in getattr(item, "rework_log", []) or []:
                self.renderer.draw_text(screen, f"Reworked: +{e['amount']} {e['stat'].replace('_', ' ').title()}",
                                        (px, y), size="small", color=(140, 220, 160))
                y += 20
            b = pygame.Rect(px, y + 6, 260, 34)
            self.renderer.draw_button(screen, b, "Reroll (take them off)")
            self.rework_action_rects.append(("reroll", None, b))
        self._draw_upgrade_message(screen)

    def _draw_upgrade_message(self, screen):
        if self.upgrade_message:
            self.renderer.draw_text(screen, self.upgrade_message, (PANEL_X, SCREEN_HEIGHT - 60), color=self.upgrade_message_color)

    def _render_profession_bar(self, screen, prof_key, label, current_skill, y, subject=None):
        """One profession's row: label, current/cap numbers, and a real
        filled progress bar. Cap is the CUMULATIVE sum of every tier cap
        (see TIER_SKILL_CAPS - currently early=75 + mid=150 = 225 total),
        matching WoW's real staircase (75 -> 150 -> 225 -> 300) where
        each tier adds its own range on top of the last rather than
        replacing it. A flat 'always cap at 75' was correct back when
        only Early tier existed, but silently broke the moment Mid-tier
        materials (Silver, Iron, Briarthorn) started letting skill climb
        past 75 - without this fix the bar would show 150/75, overflowing
        past its own border. No per-character tier-unlock tracking exists
        yet, so this assumes every tier whose materials exist is
        available to fill toward - accurate today (nothing gates a
        player from smelting Silver once they hit the skill), revisit if
        tier access ever becomes a real gate."""
        # The bar fills toward the TRAINED tier's cap (Apprentice 75, Journeyman 150, ...), so a capped bar means
        # "visit your trainer", not "done".
        cap = subject.profession_cap(prof_key) if subject is not None else sum(TIER_SKILL_CAPS.values())
        tier = profession_manager.tier_name(subject.profession_tiers.get(prof_key, 0)) if subject is not None else ""
        display_current = min(current_skill, cap)

        self.renderer.draw_text(screen, f"{label}  -  {tier}  ({display_current} / {cap})",
                                (PANEL_X, y), color=COLOR_WHITE)

        bar_y = y + 26
        bar_rect = pygame.Rect(PANEL_X, bar_y, PANEL_WIDTH, BAR_HEIGHT)
        self.renderer.draw_rect(screen, bar_rect, (35, 35, 40))

        if cap > 0:
            fill_ratio = min(1.0, display_current / cap)
            fill_width = int(PANEL_WIDTH * fill_ratio)
            if fill_width > 0:
                fill_rect = pygame.Rect(PANEL_X, bar_y, fill_width, BAR_HEIGHT)
                # Maxed-out professions read as gold (matches the rest of
                # the UI's "gold = complete/important" convention -
                # COLOR_GOLD is used for titles/headers throughout), still-
                # progressing ones as the same teal the overworld tab
                # column already uses, so this bar reads as consistent
                # with the rest of the game's palette rather than
                # inventing a new color language just for this screen.
                fill_color = COLOR_GOLD if display_current >= cap else (30, 130, 150)
                self.renderer.draw_rect(screen, fill_rect, fill_color)

        self.renderer.draw_rect(screen, bar_rect, (100, 100, 100), fill=False)
