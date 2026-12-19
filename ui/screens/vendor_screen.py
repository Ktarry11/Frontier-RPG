"""
Vendor Screen - buy and sell items from vendor NPCs.

Overhauled from the tabs-based version:

1. No more "consumables" / "gear" tabs.  Each vendor shows a single unified
   item list that reflects their role — an alchemist's supplier sells vials
   and parchment, a blacksmith's supplier sells flux and coal, an innkeeper
   sells food and drink.  The tab machinery is gone; only one list renders.

2. Vendors now sell Materials (crafting reagents: thread, vials, flux, …) as
   first-class buyable items alongside consumables and gear.  The buy path
   dispatches on the item type:
     • gear      → player.add_to_inventory()
     • consumable → player.add_consumable()   (stacks onto existing)
     • material   → player.add_material()     (stacks onto existing)

3. The sell-side ("Your Items") panel now includes player.materials so reagents
   the player picked up or bought can be sold back.

4. Tooltip for materials shows description + price; no level requirement
   since reagents aren't level-gated.
"""
import os
import pygame
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui.renderer import Renderer
from entities.consumable_manager import get_consumable_manager
from entities.loot_generator import LootGenerator
from entities.loot_item import LootItem
from ui.coin_format import format_coins
from config import SCREEN_WIDTH, SCREEN_HEIGHT
from config import COLOR_WHITE, COLOR_GOLD, COLOR_GREEN, COLOR_RED, COLOR_DARK_GRAY
from ui import backdrops as _bd


class VendorScreen(BaseScreen):
    """UI screen for buying/selling consumables, gear, and crafting reagents."""

    ITEM_ROW_HEIGHT = 44
    VISIBLE_ROWS = 9

    #: Sell-side tabs. Kyle, 2026-10-31: "I also need a way to scroll down or sell stuff by tabs -
    #: since this forces me to sell crafting materials before my trash gear."
    #:
    #: Both halves of that are real. scroll_vendor/scroll_player existed from the first version of
    #: this screen and were threaded through every slice and hit test, but NOTHING ever assigned to
    #: them - no wheel handler, no buttons, no keys. The list was permanently frozen on its first
    #: nine rows, and because consumables and materials are concatenated ahead of inventory, gear
    #: was always the part that fell off the bottom.
    SELL_FILTERS = [
        ("all", "All"),
        ("gear", "Gear"),
        ("mats", "Materials"),
        ("supplies", "Supplies"),
        ("junk", "Junk"),
    ]
    TAB_HEIGHT = 24

    #: Buy-side tabs (Kyle, 14 Nov: "Lets make sorting tabs for almost everything bro"), and Buyback:
    #: the last BUYBACK_MAX things you sold, for what you got for them (playtest, 14 Nov: "no
    #: buyback"). Kept on the party for the session, so it follows you from shop to shop like WoW's.
    BUY_FILTERS = [
        ("all", "All"),
        ("gear", "Gear"),
        ("recipes", "Recipes"),
        ("supplies", "Supplies"),
        ("mats", "Materials"),
        ("buyback", "Buyback"),
    ]
    BUYBACK_MAX = 12

    def __init__(self, state_manager, vendor):
        super().__init__(state_manager)
        self.vendor = vendor
        self.renderer = Renderer()
        self.consumable_manager = get_consumable_manager()
        self.loot_generator = LootGenerator()

        self.selected_vendor_item = None
        self.selected_player_item = None
        #: How many of the selected vendor item one press of Buy takes. Always 1 for gear.
        self.buy_qty = 1
        self.scroll_vendor = 0
        self.scroll_player = 0
        self._bars()
        self.sell_filter = "all"
        self.buy_filter = "all"
        # A TABBED SHELF (the Frontier Quartermasters', tools/build_heroic_rewards.py; Kyle, 21 Nov 2026: "organize it
        # by armor slot and type and weapon slot", "well organized and sleek and sexy"): the vendor's own tabs replace
        # the generic ones, drawn as icons, and each tab is sorted by slot
        self.tabbed = bool(getattr(vendor, "tabs", None))
        if self.tabbed:
            self.BUY_FILTERS = [("all", "All")] + [tuple(t) for t in vendor.tabs]
            self.buy_filter = self.BUY_FILTERS[1][0]
        # A GEAR SHOP'S SHELF (world/shops.py, Kyle 19 Dec 2026: "weapons, armor, bower, rare vendors"): weapons,
        # armour and jewellery each get a tab, and everything else they keep sits under Other
        from world import shops as _shops
        self.shop_type = _shops.shop_type(vendor)
        self.gear_shop = not self.tabbed and _shops.is_gear_shop(vendor)
        if self.gear_shop:
            self.BUY_FILTERS = [("all", "All"), ("weapons", "Weapons"), ("armour", "Armour"),
                                ("jewellery", "Jewellery"), ("other", "Other"), ("buyback", "Buyback")]
        #: under the vendor panel of any shop that sells gear: only what someone in the party can use, and the order
        self.gear_controls = not self.tabbed and bool(getattr(vendor, "sells_gear", False))
        self.usable_only = False
        self.sort_by = "level"
        lines = getattr(vendor, "lines", None)
        self.line = lines[0][0] if lines else None
        self.icon_ui_helper = getattr(state_manager, "icon_ui_helper", None)

        self.message = None
        self.message_color = COLOR_WHITE
        self.message_timer = 0.0
        self._plain_armed = False

        self.PANEL_Y = 130
        self.PANEL_HEIGHT = self.ITEM_ROW_HEIGHT * self.VISIBLE_ROWS
        self.VENDOR_PANEL_X = 40
        self.PANEL_WIDTH = 540
        self.PLAYER_PANEL_X = SCREEN_WIDTH - 40 - self.PANEL_WIDTH

        # Unified vendor stock: consumables + materials from vendor.sells,
        # plus gear from vendor.get_gear_stock() when sells_gear is True.
        self.vendor_inventory = self._build_vendor_stock()

        self.on_open()

    def on_open(self):
        """Called every time the screen is shown."""
        self.selected_vendor_item = None
        self.selected_player_item = None
        # standing can change between visits, and the shelf should show it the next time it opens
        self.vendor_inventory = self._build_vendor_stock()
        player = self.state_manager.player
        if getattr(player, "auto_sell_junk", False) and self.vendor.buys_from_player:
            self._sell_all_junk(auto=True)

    # ------------------------------------------------------------------ build

    def _build_vendor_stock(self):
        """Resolve all items this vendor sells into a unified list.

        Ordering: consumables and materials (sorted by vendor_price) first,
        then gear (sorted by required_level so lower-level stuff is at top).
        This matches the WoW vendor convention where gear is after supplies.
        """
        from world.gathering_manager import GatheringNodeManager
        from world.vendor_stock import resolve_vendor_item
        gathering_mgr = GatheringNodeManager()

        items = []
        # Faction standing adds stock (world/faction_manager.vendor_unlocks), and this read the bare sells
        # list, so no reputation reward in the game ever reached a shelf: Codex, Ashclaim and the Emerald
        # Reclamation's gates all worked in the manager and showed nothing (Felwood audit, 15 Nov 2026).
        stock = (self.vendor.available_consumables() if hasattr(self.vendor, "available_consumables")
                 else self.vendor.sells)
        # A hidden seller turns its one-of-a-kind gear over every twelve market hours (world/vendor_rotation.py).
        from world.vendor_rotation import shelf, clock_for
        stock = shelf(self.vendor, stock, clock_for(self.state_manager))
        # a rare dealer's turn of the shelf, and a pedlar's whole shelf, for today (world/shops.py)
        from world import shops as _shops
        stock = _shops.todays_sells(self.vendor, stock)
        # Everything a quartermaster sells at a standing you haven't reached shows too, locked (Kyle, 21 Nov 2026:
        # "how would i know i even want to grind this rep if i cant see what they sell"). See it, read it, buy it
        # once the standing's there. world/faction_manager.vendor_locked lists them.
        locks = {}
        try:
            from world.faction_manager import get_faction_manager
            fm = get_faction_manager()
            for entry, fid, tier in fm.vendor_locked(getattr(self.vendor, "vendor_id", "")):
                if entry not in stock:
                    locks[entry] = (fid, tier, f"Requires {getattr(fm.get(fid), 'name', fid)} - {fm.tier_name(fid, tier)}")
            stock = list(stock) + list(locks)
        except Exception:                                            # noqa: BLE001
            locks = {}
        for item_id in stock:
            # ONE resolver, shared with every tool that needs the same
            # answer - see world/vendor_stock.py for why that matters. The
            # order (consumable, material/reagent, recipe scroll, bag) and
            # all the reasoning behind it moved there verbatim.
            thing = resolve_vendor_item(
                item_id, consumable_manager=self.consumable_manager,
                gathering_manager=gathering_mgr,
                loot_generator=self.loot_generator)
            if thing is not None:
                thing._sells_id = item_id      # a barter shelf prices by what it was listed as
                thing._shelf_lock = locks.get(item_id)
                items.append(thing)
                continue
            # Genuinely unknown ID - warn and skip rather than crash
            print(f"[VendorScreen] WARNING: unknown sell ID '{item_id}' on vendor '{self.vendor.vendor_id}'")

        # A recipe scroll carries vendor_price=None (its price is worked out from sell_price),
        # and None cannot be sorted against a number: every shop that sold a recipe crashed.
        items.sort(key=self._shelf_key if self.tabbed else self._unit_price)

        # Gear appended after supplies when the vendor has a gear stock
        if getattr(self.vendor, "sells_gear", False):
            gear = self.vendor.get_gear_stock(self.loot_generator)
            gear.sort(key=lambda g: getattr(g, "required_level", 0))
            items.extend(gear)

        return items

    # ------------------------------------------------------------------ queries

    def _is_gear(self, thing):
        return hasattr(thing, "slot") and hasattr(thing, "armor_value")

    def _is_material(self, thing):
        from entities.material import Material
        return isinstance(thing, Material)

    def _category_of(self, item):
        """Which sell tab an item belongs under. Trash is tested FIRST because a
        piece of vendor trash is a LootItem with a slot and an armor_value, so
        _is_gear says yes to it and it would otherwise file under Gear."""
        if getattr(item, "category", None) == "trash":
            return "junk"
        if self._is_material(item):
            return "mats"
        if self._is_gear(item):
            return "gear"
        return "supplies"

    #: the order slots sit in inside a tab, head to toe, then the hands
    SLOT_ORDER = ("head", "neck", "shoulder", "back", "chest", "wrist", "hands", "waist", "legs", "feet", "ring",
                  "trinket", "main_hand", "off_hand", "ranged")

    def _tab_of(self, item):
        """A tabbed shelf's tab for an item: jewellery and cloaks together, weapons by hand, armour by type."""
        # A SHELF THAT NAMES EACH THING'S TAB (the Callboard Quartermasters': heirlooms, recipes, mounts...)
        by_id = getattr(getattr(self, "vendor", None), "tab_by_id", None)
        if by_id:
            return by_id.get(getattr(item, "_sells_id", None), "other")
        slot = getattr(item, "slot", None)
        # a pattern on a gear shelf (the Frontier Quartermasters' gem cuts) sits on its own Patterns tab
        if getattr(item, "recipe_id", None) and any(t[0] == "recipe" for t in (getattr(self.vendor, "tabs", None) or ())):
            return "recipe"
        if slot in ("neck", "ring", "back", "trinket"):
            return "jewelry"
        if slot in ("main_hand", "off_hand", "ranged"):
            return slot
        return getattr(item, "armor_type", None) or "jewelry"

    def _shelf_key(self, item):
        keys = [k for k, _l in self.BUY_FILTERS]
        tab = self._tab_of(item)
        if getattr(getattr(self, "vendor", None), "tab_by_id", None):
            # by tab, then a recipe by its trade and skill, then by price, then name
            from world.recipe_manager import get_recipe_info
            prof, rec = get_recipe_info(getattr(item, "recipe_id", None)) if getattr(item, "recipe_id", None) \
                else (None, None)
            return (keys.index(tab) if tab in keys else len(keys), prof or "",
                    (rec or {}).get("skill_required", 0) or 0, self._unit_price(item), item.name)
        slot = getattr(item, "slot", "")
        return (keys.index(tab) if tab in keys else len(keys),
                self.SLOT_ORDER.index(slot) if slot in self.SLOT_ORDER else len(self.SLOT_ORDER),
                getattr(item, "item_level", 0), item.name)

    def _vendor_category(self, item):
        if self.tabbed:
            return self._tab_of(item)
        if getattr(self, "gear_shop", False):
            if not self._is_gear(item) or getattr(item, "recipe_id", None) or getattr(item, "slot", None) == "bag":
                return "other"
            slot = getattr(item, "slot", None)
            if slot in ("neck", "ring", "trinket"):
                return "jewellery"
            if slot in ("main_hand", "ranged") or (slot == "off_hand" and getattr(item, "weapon_type", None)
                                                   not in ("shield", None)):
                return "weapons"
            return "armour"
        if getattr(item, "recipe_id", None) or getattr(item, "slot", None) == "recipe":
            return "recipes"
        if self._is_material(item):
            return "mats"
        if self._is_gear(item):
            return "gear"
        return "supplies"

    def _buyback(self):
        """The party's buyback list: [{"item": thing, "unit": copper each}], newest first."""
        party = self.state_manager.get_party()
        if not hasattr(party, "buyback"):
            party.buyback = []
        return party.buyback

    def _vendor_list(self):
        """What the vendor panel shows: the stock in the open tab, or the buyback list."""
        if self.buy_filter == "buyback":
            return [e["item"] for e in self._buyback()]
        stock = self.vendor_inventory
        line = getattr(self, "line", None)
        if line:
            # A SHELF WITH LINES (the Frontier Quartermasters': Heroic, then Frontier): the open line first
            by_line = getattr(self.vendor, "line_by_id", {}) or {}
            stock = [i for i in stock if by_line.get(getattr(i, "_sells_id", None)) == line]
        if self.buy_filter != "all":
            stock = [i for i in stock if self._vendor_category(i) == self.buy_filter]
        if getattr(self, "gear_controls", False):
            stock = self._order_gear(stock)
        return stock

    # ------------------------------------------------------------------ gear on the shelf
    def _is_shelf_gear(self, item):
        return self._is_gear(item) and not getattr(item, "recipe_id", None) and getattr(item, "slot", None) != "bag"

    def _order_gear(self, stock):
        """Supplies first as they were, then the gear: the shop's own piece on top, then by level or by price.
        With "party can use" on, gear nobody in the party can wear drops out."""
        rest = [i for i in stock if not self._is_shelf_gear(i)]
        gear = [i for i in stock if self._is_shelf_gear(i)]
        if self.usable_only:
            gear = [i for i in gear if self._who_wants(i)[0]]
        if self.sort_by == "price":
            key = lambda g: (not getattr(g, "_shop_unique", False), self._unit_price(g), g.name)
        else:
            key = lambda g: (not getattr(g, "_shop_unique", False), getattr(g, "required_level", 0) or 0,
                             getattr(g, "item_level", 0) or 0, g.name)
        return rest + sorted(gear, key=key)

    def _party_members(self):
        party = self.state_manager.get_party()
        members = list(getattr(party, "members", None) or [self.state_manager.player])
        return [m for m in members if getattr(m, "equipment", None) is not None]

    def _who_wants(self, item):
        """([members who can wear it], [(member, item levels better than what they wear there)]), cached per frame.

        Better means a higher item level than the weakest piece they have in that slot (or an empty slot), on gear
        whose stats are cut for their class. A sword of intellect isn't an upgrade for a warrior however high it is."""
        cache = self.__dict__.setdefault("_want_cache", {})
        key = id(item)
        if key in cache:
            return cache[key]
        users, ups = [], []
        if self._is_shelf_gear(item):
            from entities.proficiency import can_equip
            from entities.equipment import PAIRED_SLOTS
            tmpl = getattr(item, "stat_template", None)
            class_map = self.loot_generator.stat_templates.get("class_stat_template_map", {})
            for m in self._party_members():
                try:
                    if getattr(m, "recruit_id", None) == "asher_coleman":
                        continue
                    eq = m.equipment
                    if not eq.has_slot_for(item):
                        continue
                    ok, _why = can_equip(m, item)
                    if not ok:
                        continue
                    users.append(m)
                    if tmpl and class_map.get(m.char_class) and tmpl != class_map.get(m.char_class):
                        continue
                    slot = m.auto_equip_slot(item) or getattr(item, "slot", None)
                    slots = PAIRED_SLOTS.get(getattr(item, "slot", None)) or [slot]
                    worn = [eq.get_equipped(sl) for sl in slots]
                    have = min((getattr(w, "item_level", 0) or 0) if w is not None else 0 for w in worn)
                    gain = (getattr(item, "item_level", 0) or 0) - have
                    if gain > 0 and (getattr(item, "required_level", 0) or 0) <= m.level:
                        ups.append((m, gain))
                except Exception:                                    # noqa: BLE001
                    continue
        ups.sort(key=lambda t: -t[1])
        cache[key] = (users, ups)
        return cache[key]

    def _controls_rects(self):
        """The usable box and the sort switch, under the vendor panel."""
        y = self.PANEL_Y + self.PANEL_HEIGHT + 12
        box = pygame.Rect(self.VENDOR_PANEL_X, y, 20, 20)
        sort = pygame.Rect(self.VENDOR_PANEL_X + 230, y - 4, 160, 28)
        return box, sort

    def _draw_controls(self, screen):
        if not getattr(self, "gear_controls", False) or self.buy_filter == "buyback":
            return
        box, sort = self._controls_rects()
        on = self.usable_only
        pygame.draw.rect(screen, (28, 28, 36), box)
        pygame.draw.rect(screen, COLOR_GOLD if on else (150, 150, 160), box, 2)
        if on:
            pygame.draw.line(screen, COLOR_GOLD, (box.x + 4, box.centery), (box.x + 9, box.bottom - 5), 3)
            pygame.draw.line(screen, COLOR_GOLD, (box.x + 9, box.bottom - 5), (box.right - 4, box.y + 4), 3)
        self.renderer.draw_text(screen, "Party can use", (box.right + 10, box.y - 1), size="small",
                                color=COLOR_GOLD if on else (170, 170, 180))
        pygame.draw.rect(screen, (26, 26, 33), sort, border_radius=14)
        pygame.draw.rect(screen, (110, 100, 70), sort, 1, border_radius=14)
        self.renderer.draw_text(screen, f"Sort: {'price' if self.sort_by == 'price' else 'level'}",
                                (sort.x + 14, sort.y + 5), size="small", color=(210, 200, 170))

    def _line_rects(self):
        """key -> rect for a lined shelf's switch, under the vendor panel."""
        lines = getattr(getattr(self, "vendor", None), "lines", None) or []
        font = self.renderer._get_font("small")
        x, y, out = self.VENDOR_PANEL_X, self.PANEL_Y + self.PANEL_HEIGHT + 10, {}
        by_line = getattr(self.vendor, "line_by_id", {}) or {}
        for key, label in lines:
            n = sum(1 for i in self.vendor_inventory if by_line.get(getattr(i, "_sells_id", None)) == key)
            w = font.size(f"{label} ({n})")[0] + 28
            out[key] = (pygame.Rect(x, y, w, 30), f"{label} ({n})")
            x += w + 8
        return out

    def _draw_line_switch(self, screen):
        for key, (rect, text) in self._line_rects().items():
            active = key == getattr(self, "line", None)
            pygame.draw.rect(screen, (70, 58, 24) if active else (26, 26, 33), rect, border_radius=15)
            pygame.draw.rect(screen, COLOR_GOLD if active else (80, 80, 95), rect, 2 if active else 1, border_radius=15)
            col = COLOR_GOLD if active else (175, 175, 185)
            self.renderer.draw_text(screen, text, (rect.x + 14, rect.y + 6), size="small", color=col)

    def _record_sale(self, item, qty=1):
        """Put what was just sold on the buyback list. Gear goes on as itself; a stack goes on as a
        copy, and selling more of the same thing grows that copy rather than adding a row."""
        import copy
        bb = self._buyback()
        unit = getattr(item, "sell_price", 0) or 0
        if self._is_gear(item) and not getattr(item, "quantity", None):
            bb.insert(0, {"item": item, "unit": unit})
        else:
            key = (type(item).__name__, getattr(item, "material_id", None) or getattr(item, "consumable_id", None)
                   or getattr(item, "item_id", None) or item.name)
            for e in bb:
                if e.get("key") == key:
                    e["item"].quantity = getattr(e["item"], "quantity", 1) + qty
                    bb.remove(e)
                    bb.insert(0, e)
                    break
            else:
                twin = copy.deepcopy(item)
                twin.quantity = qty
                bb.insert(0, {"item": twin, "unit": unit, "key": key})
        del bb[self.BUYBACK_MAX:]

    def _buy_back(self):
        """Buy the selected buyback entry back: all of it, for what you were paid."""
        item = self.selected_vendor_item
        bb = self._buyback()
        entry = next((e for e in bb if e["item"] is item), None)
        if entry is None:
            self._show_message("Select something to buy back first.", COLOR_RED)
            return
        qty = max(1, getattr(item, "quantity", 1) or 1) if not self._is_gear(item) or getattr(item, "quantity", None) else 1
        price = entry["unit"] * qty
        party = self.state_manager.get_party()
        player = self.state_manager.player
        if not party.remove_currency(price):
            self._show_message(f"Not enough copper! Buying it back costs {format_coins(price)}.", COLOR_RED)
            return
        if self._is_material(item):
            player.add_material(item)
        elif self._is_gear(item) or isinstance(item, LootItem):
            if not player.add_to_inventory(item):
                party.add_currency(price)
                self._show_message("Your bags are full - nothing bought back.", COLOR_RED)
                return
        else:
            player.add_consumable(item)
        bb.remove(entry)
        self.selected_vendor_item = None
        self._show_message(f"Bought back {item.name}{f' x{qty}' if qty > 1 else ''} for {format_coins(price)}.",
                           COLOR_GOLD)

    TAB_ICON = 34

    def _buy_tab_rects(self):
        """tab key -> rect, in a row above the vendor panel, clear of its header."""
        if self.tabbed:
            # square icon tabs, right-aligned over the panel; the open tab's name is the panel's header
            n = len(self.BUY_FILTERS)
            right = self.VENDOR_PANEL_X + self.PANEL_WIDTH
            x = right - n * (self.TAB_ICON + 4) + 4
            return {key: pygame.Rect(x + i * (self.TAB_ICON + 4), self.PANEL_Y - self.TAB_ICON - 6,
                                     self.TAB_ICON, self.TAB_ICON) for i, (key, _l) in enumerate(self.BUY_FILTERS)}
        rects = {}
        x = self.VENDOR_PANEL_X + 124
        font = self.renderer._get_font("small")
        for key, label in self.BUY_FILTERS:
            w = font.size(label)[0] + 14
            rects[key] = pygame.Rect(x, self.PANEL_Y - self.TAB_HEIGHT - 4, w, self.TAB_HEIGHT)
            x += w + 4
        return rects

    def _player_stock(self, filtered=True):
        """Player's consumables + materials + inventory gear, read fresh every
        call so newly bought items appear immediately.

        Filtered by the active sell tab unless asked otherwise - the unfiltered
        list is what the tab counts are drawn from.
        """
        player = self.state_manager.player
        stock = (list(player.consumables) + list(getattr(player, "materials", []))
                 + list(player.inventory))
        if filtered and self.sell_filter != "all":
            stock = [i for i in stock if self._category_of(i) == self.sell_filter]
        return stock

    # ------------------------------------------------------------------ scrolling

    def _max_scroll(self, count):
        return max(0, count - self.VISIBLE_ROWS)

    def _clamp_scrolls(self):
        """Both scroll positions, pulled back into range.

        Called on every render as well as on every wheel event, because the
        lists SHRINK underneath the scroll position: sell the last four things
        on page two and page two stops existing. Clamping only on input would
        leave the panel showing nothing with no way to tell why.
        """
        self.scroll_vendor = max(0, min(self.scroll_vendor,
                                        self._max_scroll(len(self._vendor_list()))))
        self.scroll_player = max(0, min(self.scroll_player,
                                        self._max_scroll(len(self._player_stock()))))

    def _bars(self):
        """(vendor list's scrollbar, player list's), made on first use."""
        if not hasattr(self, "vendor_bar"):
            from ui.scrollbar import ScrollBar
            self.vendor_bar, self.player_bar = ScrollBar(), ScrollBar()
        return self.vendor_bar, self.player_bar

    def _panel_rect(self, x):
        return pygame.Rect(x, self.PANEL_Y, self.PANEL_WIDTH, self.PANEL_HEIGHT)

    def _filter_tab_rects(self):
        """tab key -> rect, laid out in a row above the player panel."""
        rects = {}
        x = self.PLAYER_PANEL_X + 112  # clear of the "Your Items" header on the same line
        for key, label in self.SELL_FILTERS:
            w = 10 + 8 * len(label) + 10
            rects[key] = pygame.Rect(x, self.PANEL_Y - self.TAB_HEIGHT - 4, w, self.TAB_HEIGHT)
            x += w + 4
        return rects

    # ------------------------------------------------------------------ actions

    #: The most one purchase can take. A full stack of anything in the game is 20 or 200;
    #: this is a ceiling on a typo, not a design limit.
    MAX_BUY_QTY = 200

    def _stackable(self, item):
        """Reagents, food, drink - anything that is not a single piece of gear."""
        return item is not None and not self._is_gear(item)

    def _barter(self):
        """{"currency": id, "name": ..., "prices": {sells id: n}, "default": n}, or None for gold."""
        return getattr(getattr(self, "vendor", None), "barter", None)

    def _fmt(self, amount):
        """A buy price as the vendor wants it: coins, or so many of whatever they barter for."""
        b = self._barter()
        if not b:
            return format_coins(amount)
        return f"{amount} {b.get('name', b['currency'])}"

    def _held_currency(self):
        b = self._barter()
        player = self.state_manager.player
        return player.get_material_quantity(b["currency"]) if b else 0

    def _unit_price(self, item):
        b = self._barter()
        if b:
            if getattr(item, "consumable_id", None) == "craftsman_codex_waymark":
                # THE CODEX CLIMBS (world/waymark_goods.codex_price): the next step on the ladder Tusk's gold one shares
                from world.waymark_goods import codex_price
                return codex_price(self.state_manager.player) or 0
            return int((b.get("prices") or {}).get(getattr(item, "_sells_id", None), b.get("default", 1)))
        price = (getattr(self.vendor, "price_by_id", None) or {}).get(getattr(item, "_sells_id", None)) \
            or getattr(item, "vendor_price", None)       # a visiting merchant names their own prices
        if not price:
            # None (a recipe scroll) or 0: six planks and a feast were on sale for nothing.
            price = max(1, int((getattr(item, "sell_price", 0) or 0) * 4))
        # reputation with the town's faction (world/faction_manager.rep_price); barter above is not gold and stays
        price = int(price * (getattr(self.vendor, "price_mult", 1.0) or 1.0))   # Rizzik's markup
        # the day's drift, and the last one dearer (world/shops.py)
        from world import shops as _shops
        price = _shops.price(self.vendor, item, price, self.state_manager.get_party())
        from world.faction_manager import rep_price
        return int(rep_price(int(price)))

    def _set_buy_qty(self, qty):
        item = self.selected_vendor_item
        if not self._stackable(item):
            self.buy_qty = 1
            return
        self.buy_qty = max(1, min(self.MAX_BUY_QTY, int(qty)))

    def _qty_rects(self):
        """The quantity controls, left of the Buy button: [-20] [-5] [-] [N] [+] [+5] [+20].

        Kyle, 14 Nov 2026: "with multiple buy option of +1 +5 +20.... there is only -1". The row
        is narrower per button so all seven and the total still fit left of Buy."""
        buy = self._get_buy_button_rect()
        x, y, h = self.VENDOR_PANEL_X, buy.y, buy.height
        out, widths = {}, (("minus20", 40), ("minus5", 34), ("minus", 28), ("count", 44),
                           ("plus", 28), ("plus5", 34), ("plus20", 40))
        for key, w in widths:
            out[key] = pygame.Rect(x, y, w, h)
            x += w + 4
        out["total_x"] = x + 4
        return out

    def _buy_item(self):
        """Buy buy_qty of the selected item, all or nothing.

        Kyle, 12 Nov: "When buying stuff from shop (like crafting reagents/food/drink) -
        should be able to buy more than one at a time." It was one per click, and the
        selection was cleared after each, so twenty of anything was forty clicks.

        The whole purchase is priced and paid for first, then delivered; if the gold is not
        there nothing is bought, and the message says how many WOULD fit the purse. The
        selection and the quantity are kept afterwards so the same order can be repeated.
        """
        item = self.selected_vendor_item
        if item is None:
            self._show_message("Select something to buy first.", COLOR_RED)
            return
        lock = getattr(item, "_shelf_lock", None)
        if lock:
            self._show_message(f"{lock[2]} to buy this.", COLOR_RED)
            return

        qty = self.buy_qty if self._stackable(item) else 1
        left = self._stock_left(item)
        if left is not None:
            if left <= 0:
                self._show_message(f"{self.vendor.name} has sold all of those.", COLOR_RED)
                return
            qty = min(qty, left)
        unit = self._unit_price(item)
        price = unit * qty

        player = self.state_manager.player
        party = self.state_manager.get_party()
        if self._barter():
            self._barter_buy(item, qty, price)
            return
        if not party.remove_currency(price):
            can = party.copper // unit if unit else 0
            if qty > 1 and can >= 1:
                self._show_message(
                    f"Not enough copper for {qty} - need {format_coins(price)}. "
                    f"You can afford {can}.", COLOR_RED)
            else:
                self._show_message(f"Not enough copper! Need {format_coins(price)}.", COLOR_RED)
            return

        label = f"{qty} x {item.name}" if qty > 1 else item.name

        if self._is_gear(item):
            if not player.add_to_inventory(item):
                party.add_currency(price)
                self._show_message("Your bags are full - purchase refunded.", COLOR_RED)
                self.selected_vendor_item = None
                return
            self._show_message(f"Bought {item.name} for {format_coins(price)}.", COLOR_GOLD)
            self._stock_take(item, 1)
            if self._stock_left(item) == 0 and getattr(item, "_sells_id", "").startswith(("gear:", "shopunique:")):
                # the one on the shelf went into your bag: the shelf shows a fresh copy as sold out, not your piece
                import copy as _copy
                idx = next((i for i, x in enumerate(self.vendor_inventory) if x is item), None)
                if idx is not None:
                    ghost = _copy.copy(item)
                    self.vendor_inventory[idx] = ghost
                    stock = getattr(self.vendor, "_typed_gear", None)
                    if stock is not None:
                        stock[1][:] = [ghost if x is item else x for x in stock[1]]
            self.selected_vendor_item = None
            return

        if self._is_material(item):
            # A fresh instance each, from the gathering manager, so the vendor's display copy
            # is never mutated - and one at a time through add_material, which is what knows
            # how to fill a stack and start the next.
            from world.gathering_manager import GatheringNodeManager
            maker = GatheringNodeManager()
            if maker.make_material_instance(item.material_id) is None:
                party.add_currency(price)
                self._show_message("Couldn't resolve that item — refunded.", COLOR_RED)
                self.selected_vendor_item = None
                return
            for _ in range(qty):
                player.add_material(maker.make_material_instance(item.material_id))
        else:
            # Consumable - stacks onto an existing entry with the same id.
            for _ in range(qty):
                player.add_consumable(
                    self.consumable_manager.get_consumable(item.consumable_id, quantity=1))

        self._show_message(f"Bought {label} for {format_coins(price)}.", COLOR_GOLD)
        self._stock_take(item, qty)

    def _stock_left(self, item):
        """How many more of this a vendor with limited stock will sell (a travelling merchant's wagon,
        world/town/visitors.py), or None for a vendor whose stock never runs out."""
        limits = getattr(self.vendor, "stock_limits", None)
        sid = getattr(item, "_sells_id", None)
        if not limits or sid not in limits:
            # a shop's own limited stock (world/shops.py): gear one each, patterns and bags two, back each market day
            from world import shops as _shops
            return _shops.left(self.state_manager.get_party(), self.vendor, item)
        sold = getattr(self.vendor, "stock_sold", None) or {}
        return max(0, int(limits[sid]) - int(sold.get(sid, 0)))

    def _stock_take(self, item, qty):
        sold = getattr(self.vendor, "stock_sold", None)
        sid = getattr(item, "_sells_id", None)
        if sold is not None and sid in (getattr(self.vendor, "stock_limits", None) or {}):
            sold[sid] = int(sold.get(sid, 0)) + int(qty)
            return
        from world import shops as _shops
        _shops.take(self.state_manager.get_party(), self.vendor, item, qty)

    def _barter_buy(self, item, qty, price):
        """Pay in the vendor's own currency (a rat wants cheese), all or nothing."""
        b = self._barter()
        player = self.state_manager.player
        have = self._held_currency()
        if have < price:
            self._show_message(f"{self.vendor.name} wants {self._fmt(price)}. You have {have}.", COLOR_RED)
            return
        if getattr(item, "consumable_id", None) == "craftsman_codex_waymark":
            # read on the spot, like Tusk's: a slot, not a thing to carry (world/waymark_goods.py)
            from world.waymark_goods import codex_price, read_codex
            if not price or codex_price(player) is None:
                self._show_message("You already have room for every trade there is.", COLOR_RED)
                return
            player.consume_material(b["currency"], price)
            self._show_message(read_codex(player), COLOR_GOLD)
            return
        if self._is_gear(item):
            if str(getattr(self.vendor, "vendor_id", "")).startswith(("cbq_", "fq_")):
                # bought with marks, so bound to the buyer: never on the auction house or in the mail (Kyle, 3 Dec
                # 2026; the Frontier Quartermasters' heroic drops too, 4 Dec - a dropped copy still trades)
                item.waymark_bound = True
            if not player.add_to_inventory(item):
                self._show_message("Your bags are full.", COLOR_RED)
                return
            player.consume_material(b["currency"], price)
            self.selected_vendor_item = None
            self._rebuild_after_unique()
        elif self._is_material(item):
            from world.gathering_manager import GatheringNodeManager
            maker = GatheringNodeManager()
            player.consume_material(b["currency"], price)
            for _ in range(qty):
                player.add_material(maker.make_material_instance(item.material_id))
        else:
            player.consume_material(b["currency"], price)
            for _ in range(qty):
                player.add_consumable(self.consumable_manager.get_consumable(item.consumable_id, quantity=1))
        label = f"{qty} x {item.name}" if qty > 1 else item.name
        self._show_message(f"Traded {self._fmt(price)} for {label}.", COLOR_GOLD)

    def _rebuild_after_unique(self):
        """A one-of-a-kind item leaves the shelf with you: rebuild, so the next one shown is a fresh copy."""
        try:
            self.vendor_items = self._build_vendor_stock()
        except Exception:
            pass

    def _sell_item(self):
        item = self.selected_player_item
        if item is None:
            self._show_message("Select something to sell first.", COLOR_RED)
            return
        if not self.vendor.buys_from_player:
            self._show_message(f"{self.vendor.name} doesn't buy from adventurers.", COLOR_RED)
            return
        if not getattr(item, "is_sellable", True):
            self._show_message(f"{item.name} is a quest item and cannot be sold.", COLOR_RED)
            return

        player = self.state_manager.player
        party = self.state_manager.get_party()
        price = item.sell_price

        if self._is_gear(item):
            equipped_items = player.equipment.to_dict().values()
            if item in equipped_items:
                self._show_message("Unequip that item before selling it.", COLOR_RED)
                return
            if item not in player.inventory:
                self._show_message("You don't have that anymore.", COLOR_RED)
                return
            player.inventory.remove(item)
            party.add_currency(price)
            self._record_sale(item)
            self._show_message(f"Sold {item.name} for {format_coins(price)}.", COLOR_GREEN)

        elif self._is_material(item):
            self._record_sale(item, 1)
            party.add_currency(price)
            item.quantity -= 1
            if item.quantity <= 0:
                mats = getattr(player, "materials", [])
                if item in mats:
                    mats.remove(item)
            self._show_message(f"Sold {item.name} for {format_coins(price)}.", COLOR_GREEN)

        else:
            # Consumable
            self._record_sale(item, 1)
            party.add_currency(price)
            item.quantity -= 1
            if item.quantity <= 0:
                if isinstance(item, LootItem):
                    if item in player.inventory:
                        player.inventory.remove(item)
                else:
                    player.remove_consumable(item)
            self._show_message(f"Sold {item.name} for {format_coins(price)}.", COLOR_GREEN)

        if getattr(item, "quantity", 0) > 0 and not self._is_gear(item):
            return  # keep selected so repeated presses sell through the stack
        self.selected_player_item = None

    def _junk_stacks(self):
        player = self.state_manager.player
        return [i for i in player.inventory
                if isinstance(i, LootItem) and i.category == "trash" and i.is_sellable]

    def _sell_all_junk(self, auto=False):
        if not self.vendor.buys_from_player:
            self._show_message(f"{self.vendor.name} doesn't buy from adventurers.", COLOR_RED)
            return
        player = self.state_manager.player
        party = self.state_manager.get_party()
        stacks = self._junk_stacks()
        if not stacks:
            if not auto:
                self._show_message("No vendor trash to sell.", COLOR_WHITE)
            return
        count = sum(max(1, i.quantity) for i in stacks)
        total = sum(i.sell_price * max(1, i.quantity) for i in stacks)
        for i in stacks:
            player.inventory.remove(i)
            self._record_sale(i, max(1, i.quantity))
        party.add_currency(total)
        if self.selected_player_item in stacks:
            self.selected_player_item = None
        self._show_message(
            f"{'Auto-sold' if auto else 'Sold'} {count} junk item{'s' if count != 1 else ''} for {format_coins(total)}.",
            COLOR_GREEN)

    #: Playtest, 14 Nov 2026: "a way to sell all grey and white non junk items at once". Gear of
    #: these two rarities, in the bags (never what is worn), plus the vendor trash Sell Junk sells.
    PLAIN_RARITIES = ("poor", "common")

    def _plain_gear_stacks(self):
        player = self.state_manager.player
        worn = set(id(i) for i in player.equipment.to_dict().values() if i is not None)
        out = []
        for i in player.inventory:
            if id(i) in worn or not getattr(i, "is_sellable", True):
                continue
            if isinstance(i, LootItem) and i.category == "trash":
                out.append(i)
            elif (self._is_gear(i) and getattr(i, "rarity", None) in self.PLAIN_RARITIES
                    and not getattr(i, "set_id", None)):
                out.append(i)
        return out

    def _sell_all_plain(self):
        """First click names what will go and for how much; a second click within the message's
        life sells it. Whites can still be wanted early on, so it never sells on one click."""
        if not self.vendor.buys_from_player:
            self._show_message(f"{self.vendor.name} doesn't buy from adventurers.", COLOR_RED)
            return
        stacks = self._plain_gear_stacks()
        if not stacks:
            self._show_message("No grey or white items to sell.", COLOR_WHITE)
            return
        count = sum(max(1, getattr(i, "quantity", 1) or 1) for i in stacks)
        total = sum(i.sell_price * max(1, getattr(i, "quantity", 1) or 1) for i in stacks)
        if not (self._plain_armed and self.message_timer > 0):
            self._plain_armed = True
            self._show_message(f"Click again to sell {count} grey and white item"
                               f"{'s' if count != 1 else ''} for {format_coins(total)}.", COLOR_GOLD)
            return
        self._plain_armed = False
        player = self.state_manager.player
        for i in stacks:
            player.inventory.remove(i)
            self._record_sale(i, max(1, getattr(i, "quantity", 1) or 1))
        self.state_manager.get_party().add_currency(total)
        if self.selected_player_item in stacks:
            self.selected_player_item = None
        self._show_message(f"Sold {count} grey and white item{'s' if count != 1 else ''} for "
                           f"{format_coins(total)}.", COLOR_GREEN)

    def _get_plain_button_rect(self):
        return pygame.Rect(SCREEN_WIDTH // 2 + 380, SCREEN_HEIGHT - 70, 230, 44)

    def _show_message(self, text, color):
        self.message = text
        self.message_color = color
        self.message_timer = 3.0

    # ------------------------------------------------------------------ update

    def handle_event(self, event):
        # the scrollbars first: a click on one must never select the row beside it
        vbar, pbar = self._bars()
        for bar, attr in ((vbar, "scroll_vendor"), (pbar, "scroll_player")):
            new = bar.handle_event(event, getattr(self, attr))
            if new is not None:
                setattr(self, attr, new)
                self._clamp_scrolls()
                return
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.state_manager.transition_to(GameState.OVERWORLD)
                return
            if event.key == pygame.K_s:
                self._sell_item()
                return
            # SPACE BUYS what's picked on the vendor's side, at the quantity shown (Kyle, 3 Dec 2026: "when buying,
            # should be able to hit space to confirm purchase"). Enter does the same.
            if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER) and self.selected_vendor_item is not None:
                if self.buy_filter == "buyback":
                    self._buy_back()
                else:
                    self._buy_item()
                return
            # Quantity from the keyboard: + and - (main row or numpad).
            if event.key in (pygame.K_PLUS, pygame.K_EQUALS, pygame.K_KP_PLUS):
                self._set_buy_qty(self.buy_qty + 1)
                return
            if event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                self._set_buy_qty(self.buy_qty - 1)
                return
            # Keyboard scrolling for the sell list, which is the one that grows.
            if event.key in (pygame.K_PAGEUP, pygame.K_PAGEDOWN):
                step = self.VISIBLE_ROWS if event.key == pygame.K_PAGEDOWN else -self.VISIBLE_ROWS
                self.scroll_player += step
                self._clamp_scrolls()
                return
            if event.key == pygame.K_TAB:
                keys = [k for k, _ in self.SELL_FILTERS]
                self.sell_filter = keys[(keys.index(self.sell_filter) + 1) % len(keys)]
                self.scroll_player = 0
                self.selected_player_item = None
                return

        elif event.type == pygame.MOUSEWHEEL:
            # Scroll whichever panel the cursor is over. event.y is +1 up / -1 down.
            # A real MOUSEWHEEL carries no position, so the cursor is queried. The
            # headless QA harness cannot move a cursor under the dummy video driver,
            # so an event that DOES carry a pos is honoured.
            mx, my = getattr(event, "pos", None) or pygame.mouse.get_pos()
            if self._panel_rect(self.PLAYER_PANEL_X).collidepoint(mx, my):
                self.scroll_player -= event.y
            elif self._panel_rect(self.VENDOR_PANEL_X).collidepoint(mx, my):
                self.scroll_vendor -= event.y
            self._clamp_scrolls()
            return

        elif event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            if getattr(event, "button", 1) in (4, 5):
                return
            if getattr(self, "gear_controls", False) and self.buy_filter != "buyback":
                box, sort = self._controls_rects()
                if box.inflate(150, 6).move(75, 0).collidepoint(pos) and not sort.collidepoint(pos):
                    self.usable_only = not self.usable_only
                    self.scroll_vendor = 0
                    return
                if sort.collidepoint(pos):
                    self.sort_by = "price" if self.sort_by == "level" else "level"
                    self.scroll_vendor = 0
                    return
            if getattr(event, "button", 1) == 3 and self.buy_filter != "buyback":
                # RIGHT-CLICK BUYS, the way WoW's shops do: one, or with Shift a stack of twenty (as many as are left)
                for i, item in enumerate(self._vendor_list()[self.scroll_vendor:self.scroll_vendor + self.VISIBLE_ROWS]):
                    if self._row_rect(self.VENDOR_PANEL_X, i).collidepoint(pos):
                        self.selected_vendor_item = item
                        self.selected_player_item = None
                        want = 1
                        if pygame.key.get_mods() & pygame.KMOD_SHIFT and self._stackable(item):
                            left = self._stock_left(item)
                            want = 20 if left is None else max(1, min(20, left))
                        self.buy_qty = 1
                        self._set_buy_qty(want)
                        self._buy_item()
                        return
                return

            for key, rect in self._filter_tab_rects().items():
                if rect.collidepoint(pos):
                    self.sell_filter = key
                    self.scroll_player = 0
                    self.selected_player_item = None
                    return

            for key, (rect, _t) in self._line_rects().items():
                if rect.collidepoint(pos):
                    self.line = key
                    self.scroll_vendor = 0
                    self.selected_vendor_item = None
                    self.buy_qty = 1
                    return
            # Vendor item list
            for key, rect in self._buy_tab_rects().items():
                if rect.collidepoint(pos):
                    self.buy_filter = key
                    self.scroll_vendor = 0
                    self.selected_vendor_item = None
                    self.buy_qty = 1
                    return
            for i, item in enumerate(self._vendor_list()[self.scroll_vendor:self.scroll_vendor + self.VISIBLE_ROWS]):
                if self._row_rect(self.VENDOR_PANEL_X, i).collidepoint(pos):
                    if item is not self.selected_vendor_item:
                        self.buy_qty = 1          # a new item starts at one
                    self.selected_vendor_item = item
                    self.selected_player_item = None
                    return

            # Player item list
            player_stock = self._player_stock()
            for i, item in enumerate(player_stock[self.scroll_player:self.scroll_player + self.VISIBLE_ROWS]):
                if self._row_rect(self.PLAYER_PANEL_X, i).collidepoint(pos):
                    self.selected_player_item = item
                    self.selected_vendor_item = None
                    return

            if self._auto_box_rect().collidepoint(pos):
                player = self.state_manager.player
                player.auto_sell_junk = not getattr(player, "auto_sell_junk", False)
                if player.auto_sell_junk:
                    self._sell_all_junk()
                else:
                    self._show_message("Auto-sell junk off.", COLOR_WHITE)
                return

            if self._stackable(self.selected_vendor_item) and self.buy_filter != "buyback":
                q = self._qty_rects()
                for key, delta in (("minus20", -20), ("minus5", -5), ("minus", -1), ("plus", 1),
                                   ("plus5", 5), ("plus20", 20)):
                    if q[key].collidepoint(pos):
                        # +5 and +20 from a fresh 1 give 5 and 20, not 6 and 21: the first
                        # press of a "stack" button means "that many".
                        if delta > 1 and self.buy_qty == 1:
                            self._set_buy_qty(delta)
                        else:
                            self._set_buy_qty(self.buy_qty + delta)
                        return

            if self._get_plain_button_rect().collidepoint(pos):
                self._sell_all_plain()
                return
            self._plain_armed = False
            if self._get_junk_button_rect().collidepoint(pos):
                self._sell_all_junk()
            elif self._get_buy_button_rect().collidepoint(pos):
                if self.buy_filter == "buyback":
                    self._buy_back()
                else:
                    self._buy_item()
            elif self._get_sell_button_rect().collidepoint(pos):
                self._sell_item()
            elif self._get_close_button_rect().collidepoint(pos):
                self.state_manager.transition_to(GameState.OVERWORLD)

    def update(self, dt):
        if self.message_timer > 0:
            self.message_timer -= dt
            if self.message_timer <= 0:
                self.message = None

    # ------------------------------------------------------------------ render

    def _backdrop_key(self):
        """The painting behind the shop (ui/backdrops.py): the quartermasters' trading post, or the town's own shop."""
        vid = getattr(self.vendor, "vendor_id", "") or ""
        if vid.startswith("cbq_"):
            return "cb_quartermaster"
        # THE SHOP'S OWN TRADE (world/shops.py, claude/shop_type_background_prompts.md), once its painting is in. A
        # pedlar's camp changes with the market day: on the road one day, by a fire the next.
        from world import shops as _shops
        key = _shops.backdrop(self.vendor)
        if key == "shop_pedlar" and _shops.day() % 2:
            key = "shop_pedlar_night" if _bd._painting("shop_pedlar_night") is not None else key
        if key and _bd._painting(key) is not None:
            return key
        from world.zone_keys import zone_key
        return _bd.shop_for(zone_key(str(getattr(self.vendor, "zone", "") or "")))

    def render(self, screen):
        self._want_cache = {}
        _bd.fill(screen, self._backdrop_key(), (18, 18, 26))
        self._draw_type_badge(screen)

        self.renderer.draw_text(screen, self.vendor.name, (SCREEN_WIDTH // 2 - 100, 20),
                                size="large", color=COLOR_GOLD)
        # the town's reputation discount, already in every price below (world/faction_manager.rep_price)
        if not self._barter():
            from world.faction_manager import discount_note
            note = discount_note()
            if note:
                self.renderer.draw_text(screen, note, (SCREEN_WIDTH - 300, 50), size="small", color=(140, 220, 140))
        from world.vendor_rotation import rotates, hours_left, clock_for
        if rotates(self.vendor):
            # Kyle, 17 Nov 2026: rotating stock "rewards returning to them", so say when to come back
            left = max(1, int(round(hours_left(clock_for(self.state_manager)))))
            self.renderer.draw_text(screen, f"New stock in {left} hour{'s' if left != 1 else ''}",
                                    (SCREEN_WIDTH - 300, 28), size="small", color=(170, 150, 220))
        if hasattr(self.vendor, "greeting") and self.vendor.greeting:
            # Wrapped, and the paragraph breaks joined. It was one draw_text call, so a greeting
            # with two paragraphs ran off the right of the screen with the newlines drawn as
            # boxes in the middle of it (seen 14 Nov 2026 on every shop rewritten in two parts).
            flat = " ".join(p.strip() for p in str(self.vendor.greeting).split("\n") if p.strip())
            lines = self.renderer.wrap_text(f'"{flat}"', SCREEN_WIDTH - 100, size="small")
            if len(lines) > 2:
                lines = lines[:2]
                lines[1] = lines[1].rstrip(' "') + '..."'
            for n, line in enumerate(lines):
                self.renderer.draw_text(screen, line, (50, 56 + n * 19), size="small",
                                        color=(180, 180, 160))
        currency_str = self.state_manager.get_party().get_currency_string()
        # bottom left, beside the buttons: the middle of the header row is where the shop's tabs go
        self.renderer.draw_text(screen, f"Party gold: {currency_str}",
                                (self.VENDOR_PANEL_X, SCREEN_HEIGHT - 62), color=COLOR_WHITE)
        b = self._barter()
        if b and b.get("icon"):
            # what you're carrying of what they trade for, beside its picture
            art = self._ui_icon(b["icon"], 26)
            y = SCREEN_HEIGHT - 96
            if art is not None:
                screen.blit(art, (self.VENDOR_PANEL_X, y - 4))
            self.renderer.draw_text(screen, f"{self._held_currency()} {b.get('name', b['currency'])}",
                                    (self.VENDOR_PANEL_X + 32, y), color=COLOR_GOLD)

        self._clamp_scrolls()

        if self.tabbed:
            label = dict(self.BUY_FILTERS).get(self.buy_filter, "")
            self._draw_panel_header(screen, self.VENDOR_PANEL_X, f"{label}  ({len(self._vendor_list())})")
        else:
            self._draw_panel_header(screen, self.VENDOR_PANEL_X, "Vendor Stock")
        self._draw_buy_tabs(screen)
        self._draw_line_switch(screen)
        self._draw_controls(screen)
        shown = self._vendor_list()
        row_mode = "buyback" if self.buy_filter == "buyback" else "buy"
        for i, item in enumerate(shown[self.scroll_vendor:self.scroll_vendor + self.VISIBLE_ROWS]):
            self._draw_item_row(screen, self.VENDOR_PANEL_X, i, item,
                                selected=(item is self.selected_vendor_item), mode=row_mode)
        if not shown:
            self.renderer.draw_text(screen, "Nothing sold here yet this session." if row_mode == "buyback"
                                    else "Nothing of this kind.", (self.VENDOR_PANEL_X + 14, self.PANEL_Y + 14),
                                    size="small", color=(120, 120, 130))
        self._draw_scrollbar(screen, self.VENDOR_PANEL_X, len(shown), self.scroll_vendor)

        self._draw_panel_header(screen, self.PLAYER_PANEL_X, "Your Items")
        self._draw_filter_tabs(screen)
        player_stock = self._player_stock()
        for i, item in enumerate(player_stock[self.scroll_player:self.scroll_player + self.VISIBLE_ROWS]):
            self._draw_item_row(screen, self.PLAYER_PANEL_X, i, item,
                                selected=(item is self.selected_player_item), mode="sell")
        if not player_stock:
            self.renderer.draw_text(screen, "Nothing here.",
                                    (self.PLAYER_PANEL_X + 14, self.PANEL_Y + 14),
                                    size="small", color=(120, 120, 130))
        self._draw_scrollbar(screen, self.PLAYER_PANEL_X, len(player_stock), self.scroll_player)

        buy_rect = self._get_buy_button_rect()
        sell_rect = self._get_sell_button_rect()
        close_rect = self._get_close_button_rect()

        buy_enabled = self.selected_vendor_item is not None
        sell_enabled = self.selected_player_item is not None

        pygame.draw.rect(screen, (40, 70, 40) if buy_enabled else (30, 30, 30), buy_rect)
        pygame.draw.rect(screen, COLOR_GREEN if buy_enabled else COLOR_DARK_GRAY, buy_rect, 2)
        # buyback takes the whole stack back at once, so it has no quantity buttons
        stackable = self._stackable(self.selected_vendor_item) and self.buy_filter != "buyback"
        buy_label = ("Buy back" if self.buy_filter == "buyback"
                     else f"Buy x{self.buy_qty}" if (stackable and self.buy_qty > 1) else "Buy")
        self.renderer.draw_text(screen, buy_label, (buy_rect.x + 20, buy_rect.y + 10),
                                color=COLOR_GREEN if buy_enabled else COLOR_DARK_GRAY)

        # Quantity controls - only for something that stacks. Gear is always one.
        if stackable:
            q = self._qty_rects()
            for key, text in (("minus20", "-20"), ("minus5", "-5"), ("minus", "-"), ("plus", "+"),
                              ("plus5", "+5"), ("plus20", "+20")):
                r = q[key]
                pygame.draw.rect(screen, (40, 50, 60), r)
                pygame.draw.rect(screen, (120, 140, 160), r, 2)
                tw = self.renderer.font_normal.size(text)[0]
                self.renderer.draw_text(screen, text, (r.centerx - tw // 2, r.y + 12),
                                        color=(210, 220, 230))
            r = q["count"]
            pygame.draw.rect(screen, (20, 20, 26), r)
            pygame.draw.rect(screen, COLOR_GOLD, r, 1)
            count = str(self.buy_qty)
            tw = self.renderer.font_normal.size(count)[0]
            self.renderer.draw_text(screen, count, (r.centerx - tw // 2, r.y + 12), color=COLOR_GOLD)
            total = self._unit_price(self.selected_vendor_item) * self.buy_qty
            afford = self.state_manager.get_party().copper >= total
            self.renderer.draw_text(screen, self._fmt(total), (q["total_x"], r.y + 12),
                                    size="small", color=COLOR_GOLD if afford else COLOR_RED)

        pygame.draw.rect(screen, (70, 40, 40) if sell_enabled else (30, 30, 30), sell_rect)
        pygame.draw.rect(screen, COLOR_RED if sell_enabled else COLOR_DARK_GRAY, sell_rect, 2)
        self.renderer.draw_text(screen, "Sell", (sell_rect.x + 20, sell_rect.y + 10),
                                color=COLOR_RED if sell_enabled else COLOR_DARK_GRAY)

        junk_rect = self._get_junk_button_rect()
        has_junk = bool(self._junk_stacks()) and self.vendor.buys_from_player
        pygame.draw.rect(screen, (60, 60, 60) if has_junk else (30, 30, 30), junk_rect)
        pygame.draw.rect(screen, (180, 180, 180) if has_junk else COLOR_DARK_GRAY, junk_rect, 2)
        self.renderer.draw_text(screen, "Sell Junk", (junk_rect.x + 18, junk_rect.y + 10),
                                color=(200, 200, 200) if has_junk else COLOR_DARK_GRAY)

        plain_rect = self._get_plain_button_rect()
        has_plain = bool(self._plain_gear_stacks()) and self.vendor.buys_from_player
        pygame.draw.rect(screen, (60, 60, 60) if has_plain else (30, 30, 30), plain_rect)
        pygame.draw.rect(screen, (200, 200, 200) if has_plain else COLOR_DARK_GRAY, plain_rect, 2)
        self.renderer.draw_text(screen, "Sell Greys & Whites", (plain_rect.x + 14, plain_rect.y + 10),
                                color=(220, 220, 220) if has_plain else COLOR_DARK_GRAY)

        box = self._auto_box_rect()
        on = getattr(self.state_manager.player, "auto_sell_junk", False)
        pygame.draw.rect(screen, (28, 28, 36), box)
        pygame.draw.rect(screen, COLOR_GOLD if on else (150, 150, 160), box, 2)
        if on:
            pygame.draw.line(screen, COLOR_GOLD, (box.x + 4, box.centery), (box.x + 9, box.bottom - 5), 3)
            pygame.draw.line(screen, COLOR_GOLD, (box.x + 9, box.bottom - 5), (box.right - 4, box.y + 4), 3)
        self.renderer.draw_text(screen, "Auto-sell junk on open", (box.right + 10, box.y - 1),
                                size="small", color=COLOR_GOLD if on else (170, 170, 180))

        pygame.draw.rect(screen, (40, 40, 45), close_rect)
        pygame.draw.rect(screen, COLOR_WHITE, close_rect, 2)
        self.renderer.draw_text(screen, "Close (Esc)", (close_rect.x + 12, close_rect.y + 10),
                                size="small", color=COLOR_WHITE)

        if self.message:
            self.renderer.draw_text(screen, self.message,
                                    (SCREEN_WIDTH // 2 - 150, close_rect.y - 40),
                                    color=self.message_color)

        if self.selected_vendor_item:
            self._render_tooltip(screen, self.selected_vendor_item,
                                 "buyback" if self.buy_filter == "buyback" else "buy")
        elif self.selected_player_item:
            self._render_tooltip(screen, self.selected_player_item, "sell")

    # ------------------------------------------------------------------ helpers

    #: a shop type's colour: the badge under the name and the rule down the panel
    TYPE_COLOUR = {"weaponsmith": (205, 120, 85), "armourer": (150, 165, 190), "smithy": (190, 140, 95),
                   "bowyer": (150, 185, 110), "outfitter": (190, 150, 205), "leatherworker": (185, 140, 95),
                   "jeweller": (120, 200, 210), "enchanter": (160, 130, 230), "exotic": (230, 185, 90),
                   "pedlar": (215, 175, 120), "apothecary": (130, 200, 140), "provisioner": (215, 180, 120),
                   "innkeeper": (215, 170, 110), "trade": (180, 175, 150), "general": (175, 175, 185)}

    def _draw_type_badge(self, screen):
        """What kind of shop this is, a chip at the top left, and today's own piece when it's in."""
        from world import shops as _shops
        label = _shops.label(self.vendor) if hasattr(_shops, "label") else None
        if not label or self.tabbed:
            return
        col = self.TYPE_COLOUR.get(self.shop_type, (175, 175, 185))
        font = self.renderer._get_font("small")
        w = font.size(label)[0] + 24
        chip = pygame.Rect(self.VENDOR_PANEL_X, 18, w, 24)
        pygame.draw.rect(screen, (22, 20, 18), chip, border_radius=12)
        pygame.draw.rect(screen, col, chip, 1, border_radius=12)
        self.renderer.draw_text(screen, label, (chip.x + 12, chip.y + 3), size="small", color=col)
        special = next((i for i in self.vendor_inventory if getattr(i, "_shop_unique", False)
                        and self._stock_left(i) != 0), None)
        if special is not None:
            text = f"In today: {special.name}"
            if chip.right + 12 + font.size(text)[0] < SCREEN_WIDTH // 2 - 110:
                self.renderer.draw_text(screen, text, (chip.right + 12, chip.y + 3), size="small",
                                        color=(110, 160, 235))

    def _draw_panel_header(self, screen, x, label):
        panel_rect = pygame.Rect(x, self.PANEL_Y, self.PANEL_WIDTH, self.PANEL_HEIGHT)
        pygame.draw.rect(screen, (28, 28, 36), panel_rect)
        pygame.draw.rect(screen, (70, 70, 85), panel_rect, 2)
        self.renderer.draw_text(screen, label, (x, self.PANEL_Y - 26), color=COLOR_GOLD)

    def _ui_icon(self, name, size):
        from ui.sprite_loader import get_icon_sprite
        return get_icon_sprite(f"assets/icons/ui/{name}.png", size)

    def _draw_icon_tabs(self, screen):
        mouse = pygame.mouse.get_pos()
        hover = None
        for key, label in self.BUY_FILTERS:
            rect = self._buy_tab_rects()[key]
            active = key == self.buy_filter
            pygame.draw.rect(screen, (58, 50, 26) if active else (26, 26, 33), rect, border_radius=4)
            # the All tab wears the shelf's own currency (the Frontier Mark, or a Waymark at a Callboard Quartermaster)
            all_icon = (self._barter() or {}).get("icon") or "frontier_mark"
            art = self._ui_icon(all_icon if key == "all" else f"vendor_tab_{key}", rect.width - 6)
            if art is not None:
                if not active:
                    art = art.copy()
                    art.set_alpha(150)
                screen.blit(art, (rect.x + 3, rect.y + 3))
            else:
                self.renderer.draw_text(screen, label[:2], (rect.x + 6, rect.y + 9), size="small",
                                        color=COLOR_GOLD if active else (170, 170, 180))
            pygame.draw.rect(screen, COLOR_GOLD if active else (70, 70, 85), rect, 2 if active else 1,
                             border_radius=4)
            if rect.collidepoint(mouse):
                hover = (label, rect)
        if hover:
            label, rect = hover
            w = self.renderer._get_font("small").size(label)[0] + 12
            tip = pygame.Rect(rect.centerx - w // 2, rect.bottom + 4, w, 20)
            pygame.draw.rect(screen, (12, 12, 18), tip, border_radius=3)
            pygame.draw.rect(screen, COLOR_GOLD, tip, 1, border_radius=3)
            self.renderer.draw_text(screen, label, (tip.x + 6, tip.y + 2), size="small", color=COLOR_WHITE)

    def _draw_buy_tabs(self, screen):
        if self.tabbed:
            self._draw_icon_tabs(screen)
            return
        counts = {"all": len(self.vendor_inventory), "buyback": len(self._buyback())}
        for item in self.vendor_inventory:
            k = self._vendor_category(item)
            counts[k] = counts.get(k, 0) + 1
        for key, label in self.BUY_FILTERS:
            rect = self._buy_tab_rects()[key]
            n = counts.get(key, 0)
            if key == self.buy_filter:
                pygame.draw.rect(screen, (60, 55, 30), rect)
                pygame.draw.rect(screen, COLOR_GOLD, rect, 2)
                color = COLOR_GOLD
            else:
                pygame.draw.rect(screen, (26, 26, 33), rect)
                pygame.draw.rect(screen, (70, 70, 85), rect, 1)
                color = (170, 170, 180) if n else (95, 95, 105)
            self.renderer.draw_text(screen, label, (rect.x + 7, rect.y + 4), size="small", color=color)

    def _draw_filter_tabs(self, screen):
        counts = {}
        for item in self._player_stock(filtered=False):
            counts[self._category_of(item)] = counts.get(self._category_of(item), 0) + 1
        total = sum(counts.values())
        rects = self._filter_tab_rects()
        for key, label in self.SELL_FILTERS:
            rect = rects[key]
            active = key == self.sell_filter
            n = total if key == "all" else counts.get(key, 0)
            # An empty tab is drawn greyed rather than hidden, so the row does not
            # reflow under the cursor as the player sells their way through it.
            if active:
                pygame.draw.rect(screen, (60, 55, 30), rect)
                pygame.draw.rect(screen, COLOR_GOLD, rect, 2)
                color = COLOR_GOLD
            else:
                pygame.draw.rect(screen, (26, 26, 33), rect)
                pygame.draw.rect(screen, (70, 70, 85), rect, 1)
                color = (170, 170, 180) if n else (95, 95, 105)
            self.renderer.draw_text(screen, f"{label} {n}", (rect.x + 7, rect.y + 4),
                                    size="small", color=color)

    def _draw_scrollbar(self, screen, panel_x, total, scroll):
        """The panel's scrollbar (ui/scrollbar.py), in the gutter the rows leave clear on the
        right, drawn only when there is something off-screen. It drags and takes clicks; it used to
        be a picture drawn over the rows' right edge (Kyle, 14 Nov: "it overlaps with the right
        side of the item so you can't actually use it")."""
        vbar, pbar = self._bars()
        bar = vbar if panel_x == self.VENDOR_PANEL_X else pbar
        bar.draw(screen, bar.track_for(self._panel_rect(panel_x).inflate(0, -6)),
                 scroll, self._max_scroll(total), self.VISIBLE_ROWS)

    def _row_rect(self, panel_x, row_index):
        from ui.scrollbar import GUTTER
        y = self.PANEL_Y + row_index * self.ITEM_ROW_HEIGHT
        return pygame.Rect(panel_x, y, self.PANEL_WIDTH - GUTTER, self.ITEM_ROW_HEIGHT - 2)

    def _draw_item_row(self, screen, panel_x, row_index, item, selected, mode):
        rect = self._row_rect(panel_x, row_index)
        is_gear = self._is_gear(item)
        is_mat = self._is_material(item)

        if selected:
            pygame.draw.rect(screen, (60, 55, 30), rect)
            pygame.draw.rect(screen, COLOR_GOLD, rect, 2)
        else:
            pygame.draw.rect(screen, (24, 24, 30), rect)

        is_trash = getattr(item, "category", None) == "trash"
        if is_gear or is_trash or not getattr(item, "is_sellable", True):
            name_color = item.get_rarity_color()
        elif is_mat:
            name_color = item.get_rarity_color() if hasattr(item, "get_rarity_color") else (180, 210, 180)  # soft green for reagents (a faction's scroll: blue or purple) — distinguishable from white consumables
        else:
            name_color = COLOR_WHITE

        text_x = rect.x + 10
        if mode == "buy" and (is_gear or is_mat or getattr(item, "icon_id", None)):
            # the piece's own picture at the left of the row, in its rarity's colour (and every other thing's on a
            # shelf that tabs more than gear: the Waymark shelf's goods, kits and the Codex, 3 Dec 2026)
            box = pygame.Rect(rect.x + 4, rect.y + 3, rect.height - 6, rect.height - 6)
            pygame.draw.rect(screen, (12, 12, 16), box)
            drawn = False
            if is_mat:
                # A MATERIAL'S OWN PICTURE, from its gathering folder, the way the bags draw it (an upgrade kit's art is
                # in assets/gathering_nodes/upgrade_kits/, where the icon helper never looks: it drew a blue square)
                try:
                    from world.gathering_manager import MATERIAL_TYPE_FOLDERS
                    folder = MATERIAL_TYPE_FOLDERS.get(item.material_type, item.material_type)
                    path = f"assets/gathering_nodes/{folder}/{getattr(item, 'icon_id', None) or item.material_id}.png"
                    cache = self.__dict__.setdefault("_mat_icons", {})
                    if path not in cache:
                        img = pygame.image.load(path).convert_alpha() if os.path.exists(path) else None
                        cache[path] = pygame.transform.smoothscale(img, (box.width - 4, box.width - 4)) if img else None
                    if cache[path] is not None:
                        screen.blit(cache[path], (box.x + 2, box.y + 2))
                        drawn = True
                except Exception:                                      # noqa: BLE001
                    drawn = False
            if not drawn and self.icon_ui_helper and getattr(item, "icon_id", None):
                try:
                    surf = self.icon_ui_helper.get_item_icon_surface(
                        {"name": item.name, "icon_id": item.icon_id, "rarity": getattr(item, "rarity", "common")},
                        size=box.width - 4)
                    if surf:
                        screen.blit(surf, (box.x + 2, box.y + 2))
                        drawn = True
                except Exception:
                    drawn = False
            if not drawn:
                self.renderer.draw_text(screen, item.name[:2], (box.x + 8, box.y + 10), size="small", color=name_color)
            pygame.draw.rect(screen, name_color, box, 1)
            text_x = box.right + 8
            if getattr(item, "item_level", 0) >= 68:
                # the dearer line gets a thin gold rule down its right edge
                pygame.draw.line(screen, COLOR_GOLD, (rect.right - 3, rect.y + 4), (rect.right - 3, rect.bottom - 4), 2)
        lock = getattr(item, "_shelf_lock", None) if mode == "buy" else None
        if lock:
            name_color = tuple(int(c * 0.55) for c in name_color[:3])
        shown = item.name
        left = self._stock_left(item) if mode == "buy" else None
        if left is not None:
            # a travelling merchant's wagon: so many left, and none means sold out. A shop's one-of-a-kind gear
            # only says so once it's gone: "(1)" on every row of a weaponsmith's shelf was noise.
            one_off = self._is_shelf_gear(item) and left == 1 and self._is_gear(item)
            shown = item.name if one_off else f"{item.name} ({left})" if left else f"{item.name} (sold out)"
            if not left:
                name_color = tuple(int(c * 0.5) for c in name_color[:3])
        self.renderer.draw_text(screen, shown, (text_x, rect.y + 6),
                                size="small", color=name_color)
        if lock:
            # a small padlock and the standing it waits on, in red, left of the price
            lx, ly = rect.right - 168, rect.y + 7
            pygame.draw.rect(screen, (200, 80, 70), (lx, ly + 6, 12, 9), border_radius=2)
            pygame.draw.arc(screen, (200, 80, 70), (lx + 2, ly, 8, 12), 0, 3.1416, 2)
            tier = lock[2].rsplit(" - ", 1)[-1]
            tw = self.renderer._get_font("small").size(tier)[0]
            self.renderer.draw_text(screen, tier, (lx - 6 - tw, rect.y + 6), size="small", color=(220, 95, 85))

        if mode == "buy":
            price = self._unit_price(item)
            price_text = self._fmt(price)
        elif mode == "buyback":
            qty = getattr(item, "quantity", None) or 1
            entry = next((e for e in self._buyback() if e["item"] is item), None)
            unit = entry["unit"] if entry else getattr(item, "sell_price", 0)
            price_text = (f"x{qty}  " if qty > 1 else "") + format_coins(unit * qty)
        elif not getattr(item, "is_sellable", True):
            qty = getattr(item, "quantity", None)
            price_text = f"x{qty}  Quest" if qty is not None else "Quest"
        else:
            qty = getattr(item, "quantity", None)
            price_text = (f"x{qty}  ->{format_coins(item.sell_price)}" if qty is not None
                          else f"->{format_coins(item.sell_price)}")

        b = self._barter() if mode == "buy" else None
        if b and b.get("icon"):
            # so many marks: the number, then the mark itself
            art = self._ui_icon(b["icon"], 20)
            num = str(self._unit_price(item))
            w = self.renderer._get_font("small").size(num)[0]
            px = rect.right - 34 - w
            self.renderer.draw_text(screen, num, (px, rect.y + 6), size="small", color=COLOR_GOLD)
            if art is not None:
                screen.blit(art, (rect.right - 28, rect.y + 4))
        else:
            pcol = COLOR_GOLD
            if mode == "buy":
                # the day's price: a touch green when it's cheap today, a touch red when it's dear
                from world import shops as _shops
                word = _shops.drift_word(self.vendor, item)
                pcol = (150, 215, 120) if word == "cheap today" else (230, 140, 90) if word == "dear today" else COLOR_GOLD
            self.renderer.draw_text(screen, price_text, (rect.right - 140, rect.y + 6),
                                    size="small", color=pcol)
        if mode == "buy" and getattr(self, "gear_controls", False) and self._is_shelf_gear(item):
            users, ups = self._who_wants(item)
            if ups:
                # an upgrade for someone: a green arrow left of the price
                cx, cy = rect.right - 156, rect.y + 14
                pygame.draw.polygon(screen, (110, 220, 110), [(cx, cy - 7), (cx - 7, cy + 5), (cx + 7, cy + 5)])

        if is_gear:
            from world.upgrade_manager import upgrade_tag
            from ui.item_kind import item_kind
            slot_label = item_kind(item)                 # "Leather Chest", "Two-Hand Axe"
            tag = upgrade_tag(item)
            if tag:
                slot_label = f"{slot_label}  ·  {tag}"
            if getattr(item, "recipe_id", None):
                # a pattern says which trade and how much skill it wants (the Waymark shelf's Recipes tab)
                from world.recipe_manager import get_recipe_info
                prof, rec = get_recipe_info(item.recipe_id)
                if prof:
                    slot_label = f"Recipe  ·  {prof.replace('_', ' ').title()} {(rec or {}).get('skill_required', 0)}"
            elif self.tabbed and mode == "buy" and not getattr(self.vendor, "tab_by_id", None):
                # slot and item level, nothing more (Kyle, 4 Dec 2026: "We don't need all the extra nonsense text
                # after items about who drops it")
                slot_label = f"{slot_label}  ·  item level {item.item_level}"
            sub_col = (205, 180, 110) if self.tabbed and getattr(item, "item_level", 0) >= 68 else (160, 160, 170)
            if mode == "buy" and getattr(self, "gear_controls", False) and self._is_shelf_gear(item):
                if getattr(item, "_shop_unique", False):
                    slot_label = f"{slot_label}  ·  only sold here"
                    sub_col = (110, 160, 235)
                if not self._who_wants(item)[0]:
                    slot_label = f"{slot_label}  ·  no one can use"
                    sub_col = (215, 95, 85)
            self.renderer.draw_text(screen, slot_label, (text_x, rect.y + 24), size="small", color=sub_col)
        elif is_mat:
            # Show the profession tag as a sub-label (e.g. "Alchemy · Reagent")
            prof = item.profession.replace("_", " ").title()
            self.renderer.draw_text(screen, prof, (text_x, rect.y + 24),
                                    size="small", color=(120, 160, 120))

    def _render_tooltip(self, screen, item, mode):
        is_gear = self._is_gear(item)
        is_mat = self._is_material(item)
        lines = [item.name]

        if getattr(item, "recipe_id", None):
            # Kyle, 16 Nov 2026: "when buying recipes it should say what it does. Also what it requires! Like not a
            # level but a 'Jewelcrafting - 200'". The same card as in your bags (ui/recipe_tooltip.py).
            from ui.recipe_tooltip import recipe_lines
            lines.extend(recipe_lines(item, self.state_manager.player))

        elif is_gear:
            # Refined/Superior shown as a badge, never folded into the name.
            from world.upgrade_manager import upgrade_tag
            tag = upgrade_tag(item)
            from ui.item_kind import item_kind
            head = f"{item.rarity.title()} — {item_kind(item)}"
            if tag:
                head += f" — {tag}"
            lines.append(head)
            # Kyle, 5 Nov 2026: "We should also include a description of how
            # many slots each bag has when you hover over it." Capacity is the
            # ONLY thing that separates one bag from another - a shelf now
            # showing 6, 8 and 10-slot bags at three different prices is
            # unreadable without it, and the icon art does not say.
            #
            # Placed above armor/stats because for a bag it IS the stat line.
            if getattr(item, "bag_capacity", 0):
                slots = item.bag_capacity
                lines.append(f"{slots} Slot Bag")
            if item.armor_value:
                lines.append(f"Armor: {item.armor_value}")
            for stat, val in item.primary_stats.items():
                lines.append(f"+{val} {stat.replace('_', ' ').title()}")
            from entities.power_scale import item_stat_line
            for stat, val in item.secondary_stats.items():
                lines.append(item_stat_line(stat, val))
            if item.weapon_damage_max:
                from combat.weapon_damage import card_damage
                lines.append("Damage: {}–{}".format(*card_damage(item)))
                from combat.weapon_damage import speed_lines
                lines.extend(speed_lines(item))
            from world.jewelcrafting import tooltip_lines as _socket_lines
            lines.extend(text for text, _kind in _socket_lines(item))
            from world.enchanting import tooltip_lines as _enchant_lines
            lines.extend(_enchant_lines(item))
            lines.append(f"Requires level {item.required_level}")
            from world.rep_items import requirement_text as _rep_text
            if _rep_text(item):
                lines.append(_rep_text(item))

        elif is_mat:
            lines.append(f"{item.profession.replace('_', ' ').title()} Reagent")
            if item.description:
                lines.append(item.description)

        elif not getattr(item, "is_sellable", True):
            if getattr(item, "description", ""):
                lines.append(item.description)
            lines.append("Quest Item — cannot be sold")

        elif getattr(item, "category", None) == "trash":
            # Vendor trash is a LootItem, not a Consumable. This branch used
            # to be the bare `else` below, which reads consumable_type and
            # required_level - neither of which a LootItem has - so hovering
            # a piece of trash in the sell list crashed the render loop
            # outright (Kyle: "crashed when going to sell shit").
            lines.append("Junk")
            if getattr(item, "description", ""):
                lines.append(item.description)

        else:
            # Defensive: this is the consumable branch, but it is also the
            # catch-all for any item class that is not gear/material/quest/
            # trash. A missing attribute here takes the whole game down with
            # it, since tooltips render inside the main loop, so every field
            # is optional rather than assumed.
            ctype = getattr(item, "consumable_type", None)
            if ctype:
                lines.append(f"Type: {str(ctype).replace('_', ' ').title()}")
            req = getattr(item, "required_level", 0)
            if req:
                lines.append(f"Requires level {req}")
            if getattr(item, "description", ""):
                lines.append(item.description)

        if mode == "buy" and is_gear and getattr(self, "gear_controls", False) and self._is_shelf_gear(item):
            users, ups = self._who_wants(item)
            if getattr(item, "flavor_text", "") and getattr(item, "_shop_unique", False):
                lines.append((item.flavor_text, (110, 160, 235)))
            for m, gain in ups[:3]:
                lines.append((f"Upgrade for {m.name} (+{gain} item level)", (120, 220, 120)))
            if not users:
                lines.append(("Nobody in your party can use this.", (230, 95, 85)))
            elif not ups:
                lines.append((f"{', '.join(m.name for m in users[:3])} can wear it.", (170, 170, 180)))
        if mode == "buy":
            price = self._unit_price(item)
            lines.append(f"Price: {self._fmt(price)}")
            if not self._barter():
                from world import shops as _shops
                word = _shops.drift_word(self.vendor, item)
                if word:
                    lines.append((f"It's {word}.", (150, 215, 120) if word == "cheap today" else (230, 140, 90)))
        elif mode == "buyback":
            qty = getattr(item, "quantity", None) or 1
            entry = next((e for e in self._buyback() if e["item"] is item), None)
            unit = entry["unit"] if entry else getattr(item, "sell_price", 0)
            lines.append(f"Buy back for {format_coins(unit * qty)}" + (f" ({qty})" if qty > 1 else ""))
        elif getattr(item, "is_sellable", True):
            lines.append(f"Sells for: {format_coins(item.sell_price)}")

        mouse_pos = pygame.mouse.get_pos()
        box_width = 320
        line_height = 20

        # Kyle, 2026-10-31: "words are running off." The box is a fixed 320px
        # and four separate branches above append item.description as one
        # unbroken line, so any flavour text longer than the box drew through
        # its right-hand border. Wrapped HERE, once, after every branch has had
        # its say - doing it per-branch would be four copies of one rule, which
        # is exactly how this got four ways to overflow in the first place.
        # Wrapped at size="small" because that is what the draw loop below uses.
        # a line is text, or (text, colour) where it carries a colour (a recipe's red "Requires" when you're short)
        lock = getattr(item, "_shelf_lock", None) if mode == "buy" else None
        if lock:
            # the standing it's waiting on, in red, last so it's the thing you read before clicking
            lines = [ln for ln in lines if (ln[0] if isinstance(ln, tuple) else ln) != lock[2]]
            lines.append((lock[2], (230, 95, 85)))
        wrapped = []
        for line in lines:
            text, colour = line if isinstance(line, tuple) else (line, COLOR_WHITE)
            for t in (self.renderer.wrap_text(str(text), box_width - 16, size="small") if text else [""]):
                wrapped.append((t, colour))
        lines = wrapped

        box_height = len(lines) * line_height + 12
        tooltip_x = min(mouse_pos[0] + 12, SCREEN_WIDTH - box_width - 10)
        tooltip_y = min(mouse_pos[1] + 12, SCREEN_HEIGHT - box_height - 10)

        pygame.draw.rect(screen, (26, 26, 34), (tooltip_x, tooltip_y, box_width, box_height))
        pygame.draw.rect(screen, (90, 90, 110), (tooltip_x, tooltip_y, box_width, box_height), 1)

        for i, (line, colour) in enumerate(lines):
            self.renderer.draw_text(screen, line, (tooltip_x + 8, tooltip_y + 6 + i * line_height),
                                    size="small", color=colour)

    def _get_buy_button_rect(self):
        return pygame.Rect(SCREEN_WIDTH // 2 - 220, SCREEN_HEIGHT - 70, 140, 44)

    def _get_sell_button_rect(self):
        return pygame.Rect(SCREEN_WIDTH // 2 - 70, SCREEN_HEIGHT - 70, 140, 44)

    def _get_close_button_rect(self):
        return pygame.Rect(SCREEN_WIDTH // 2 + 80, SCREEN_HEIGHT - 70, 140, 44)

    def _get_junk_button_rect(self):
        return pygame.Rect(SCREEN_WIDTH // 2 + 230, SCREEN_HEIGHT - 70, 140, 44)

    def _auto_box_rect(self):
        return pygame.Rect(self.PLAYER_PANEL_X, self.PANEL_Y + self.PANEL_HEIGHT + 12, 20, 20)
