"""
Inventory screen. Shows equipped gear (16 gear slots + 4 bag slots) and
unequipped inventory items.
Click an inventory item to equip it; click an equipped item to unequip it.

The screen has a **subject** - the character whose equipment/bag is shown -
which defaults to the player but can be pointed at a companion by the party
screen. Each character owns their OWN inventory (per Kyle: "make each
character have their own inventory... they're eventually like real people"
- ties into a planned system where companions come and go on their own
whims/goals). Equip/unequip therefore operates entirely on the subject's
own Character.equip_item()/unequip_item() - no cross-character bag
shuffling, no shared player backpack. Currency IS still shared across the
party (Party.copper) - that split is deliberate, see entities/party.py.
"""
import pygame
from world.party_trades import label as _trade_label
from config import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_DARK_GRAY, COLOR_GOLD, COLOR_LIGHT_GRAY
from ui.theme import ITEM_LEVEL
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui.sprite_loader import get_tile_sprite
from world.gathering_manager import MATERIAL_TYPE_FOLDERS
from ui import backdrops as _bd
from ui import theme as _bd_theme
from ui import figure, kit


#: THE ARMOUR STAND (24 Dec 2026, Kyle's UI1 to UI4): gear hangs down both sides of it and the weapons along its foot, the way
#: WoW's character window has always had it. (slot_key, display_label, side, place)
SLOT_LAYOUT = [
    ("head", "Head", "left", 0), ("neck", "Neck", "left", 1), ("shoulder", "Shoulder", "left", 2), ("back", "Back", "left", 3),
    ("chest", "Chest", "left", 4), ("wrist", "Wrist", "left", 5),
    # a faction's tabard: no stats, it says who your heroic dungeon kills earn rep for (world/tabards.py)
    ("tabard", "Tabard", "left", 6),
    ("hands", "Hands", "right", 0), ("waist", "Waist", "right", 1), ("legs", "Legs", "right", 2), ("feet", "Feet", "right", 3),
    ("ring1", "Ring 1", "right", 4), ("ring2", "Ring 2", "right", 5), ("trinket1", "Trinket 1", "right", 6),
    ("main_hand", "Main Hand", "foot", 0), ("off_hand", "Off Hand", "foot", 1), ("ranged", "Ranged", "foot", 2),
    ("trinket2", "Trinket 2", "foot", 3),
]
STAND_PANEL = pygame.Rect(14, 66, 540, 644)
BAG_PANEL = pygame.Rect(566, 66, 700, 644)
WIDE_PANEL = pygame.Rect(14, 66, 1252, 644)
GEAR_SLOT = 60
#: words over leather and velvet
from ui.kit import CREAM, CREAM_DIM, GILT  # noqa: E402

# Bag slots get their own small row rather than living in SLOT_LAYOUT's grid
# - they're conceptually different (containers, not gear) and Kyle's spec
# ("24 spots with 4 additional bag spots") reads as a dedicated bag strip,
# WoW-style, sitting right above the backpack grid it controls the size of.
BAG_SLOT_LAYOUT = [
    ("bag1", "Bag 1"), ("bag2", "Bag 2"), ("bag3", "Bag 3"), ("bag4", "Bag 4"),
]
BAG_SLOT_SIZE = 50
BAG_SLOT_GAP = 8

INV_GRID_COLS = 7
INV_SLOT_SIZE = 78
INV_SLOT_SPACING = 6
INV_START_X = 614
INV_START_Y = 156       # under the sub-tabs
INV_BOTTOM = 604        # the bags and the purse are under this
GEAR_SUBTAB_Y = 118

# Materials tab grid (Gathering Phase 1). Separate constants from the gear
# backpack grid above - the materials tab has the full screen to itself
# (no gear panel sharing the view), so it uses more columns and starts
# further left/higher for a roomier layout.
MATERIALS_GRID_COLS = 14
MATERIALS_SLOT_SIZE = 74
MATERIALS_SLOT_SPACING = 7
MATERIALS_START_X = 66
MATERIALS_START_Y = 144

# MATERIALS SUBTABS. Kyle, 14 Nov 2026: "At some point we might need subtabs for materials lmao."
# Enchanting alone added 24 materials, 5 rods and 164 scrolls to one grid already holding ore,
# herbs, cloth, wood, gems and cooking. (key, label, material_types); "other" takes the rest and
# "all" shows everything, so nothing can hide behind a filter.
MATERIAL_SUBTABS = [
    ("all", "All", None),
    ("mining", "Ore & Bars", {"ore", "bar", "crystal"}),
    ("herbs", "Herbs", {"herb"}),
    ("cloth", "Cloth & Leather", {"cloth", "bolt", "leather"}),
    ("wood", "Wood", {"wood", "plank", "fiber", "pages", "stick"}),
    ("gems", "Gems", {"gem", "cut_gem"}),
    ("enchanting", "Enchanting", {"enchant_mat", "rod", "enchant_scroll"}),
    ("runes", "Runes", {"rune", "rune_ink"}),
    ("cooking", "Cooking", {"meat", "fish"}),
    ("other", "Other", None),
]
#: the subtab row sits under the skill line; the materials grid starts below it
MATERIAL_SUBTAB_Y = 134
MATERIALS_GRID_Y = MATERIALS_START_Y + 26
MATERIALS_BOTTOM = 652


#: GEAR SUB-TABS (Kyle, 14 Nov: "Lets make sorting tabs for almost everything bro"). A row above
#: the backpack grid. (A column down the grid's right edge sat where its scrollbar goes.)
GEAR_SUBTABS = [("all", "All"), ("armour", "Armor"), ("weapons", "Weapons"), ("jewellery", "Jewelry"),
                ("bags", "Bags"), ("recipes", "Recipes"), ("other", "Other")]


def gear_subtab(item):
    """Which gear sub-tab a bag item sits under (never "all")."""
    if getattr(item, "recipe_id", None) or getattr(item, "slot", None) == "recipe":
        return "recipes"
    if not getattr(item, "is_gear", True) or not hasattr(item, "slot"):
        return "other"
    if getattr(item, "bag_capacity", 0) or getattr(item, "armor_type", None) == "bag":
        return "bags"
    slot = str(getattr(item, "slot", ""))
    if slot.startswith(("neck", "ring", "trinket")):
        return "jewellery"
    if getattr(item, "weapon_type", None) or slot in ("main_hand", "off_hand", "ranged"):
        return "weapons"
    return "armour"


CONSUMABLE_SUBTABS = [("all", "All"), ("potions", "Potions"), ("elixirs", "Elixirs"), ("food", "Food & Drink"),
                      ("oils", "Oils"), ("ammo", "Ammo"), ("gadgets", "Bombs & Gadgets"), ("other", "Other")]


def consumable_subtab(cons):
    """Which consumables sub-tab one sits under (never "all")."""
    ctype = getattr(cons, "consumable_type", "") or ""
    if getattr(cons, "buff_category", None) == "oil":
        return "oils"
    if ctype in ("health_potion", "mana_potion", "status_potion", "revive", "bandage"):
        return "potions"
    if ctype == "elixir":
        return "elixirs"
    if ctype in ("food", "meal", "drink"):
        return "food"
    if ctype == "ammo":
        return "ammo"
    if ctype in ("explosive", "gadget"):
        return "gadgets"
    return "other"


def material_subtab(material):
    """Which subtab a material belongs to (never "all")."""
    mtype = getattr(material, "material_type", None)
    if getattr(material, "profession", None) == "cooking":
        return "cooking"
    for key, _label, types in MATERIAL_SUBTABS:
        if types and mtype in types:
            return key
    return "other"


from ui.coin_format import format_coins


def _duration(seconds):
    """1800 -> '30 minutes', 45 -> '45 seconds', 3600 -> '1 hour'."""
    s = int(seconds or 0)
    if s >= 3600 and s % 3600 == 0:
        h = s // 3600
        return f"{h} hour" + ("s" if h != 1 else "")
    if s >= 60 and s % 60 == 0:
        m = s // 60
        return f"{m} minute" + ("s" if m != 1 else "")
    return f"{s} second" + ("s" if s != 1 else "")


def _mythic_word(item):
    """"Mythic +1" for a piece at that key's item level (Kyle, 27 Dec 2026: "Should be Mythic +1")."""
    from world.mythic import PLUS_ITEM_LEVEL
    k = max((k for k, lv in PLUS_ITEM_LEVEL.items() if (getattr(item, "item_level", 0) or 0) >= lv), default=0)
    return f"Mythic +{k}" if k else "Mythic"


def class_weapon_word(item):
    """"Hunter Weapon, Survival" for a class weapon's card, or None."""
    from world import class_weapons as CW
    c = CW.of(item)
    return f"{CW.everything()[c['id']]['class']} Weapon, {next(f['label'] for f in CW.forms(item) if f['key'] == c['form'])}" if c else None


def card_tags(item):
    """["Heroic"], ["Storied, Chapter 2"] or nothing: the green words under a card's name, on every screen that draws a card."""
    from world import storied
    mark, _next = storied.card_lines(item)
    if getattr(item, "class_weapon", None):
        return [w for w in (class_weapon_word(item),) if w]
    if getattr(item, "raid_tier", None):
        from world.raid_tiers import name
        return [name(item.raid_tier)]
    return [t for t, _k in mark] or ([_mythic_word(item) if item.heroic == "mythic" else "Heroic"] if getattr(item, "heroic", False) else [])


class InventoryScreen(BaseScreen):
    """Equipment + inventory management screen."""

    def __init__(self, state_manager, icon_ui_helper=None):
        super().__init__(state_manager)
        self.icon_ui_helper = icon_ui_helper  # For future icon integration
        self.close_button = pygame.Rect(SCREEN_WIDTH - 60, 10, 46, 48)
        self.slot_rects = {}  # slot_key -> pygame.Rect
        self.inventory_rects = []  # list of pygame.Rect, index-aligned to player.inventory
        self.selected_item = None  # Item currently shown in detail panel (hover/click)
        # Whose gear we're editing, and where Close returns to. Set via
        # set_subject(); reset to the player whenever opened from the
        # overworld so you never land on a companion's sheet by accident.
        self.subject = None
        self.return_state = GameState.OVERWORLD
        self.equip_error = None
        self.equip_error_timer = 0.0
        # Destroy-confirmation flow for non-equippable items (quest items
        # especially - see Kyle's bug report: quest-category LootItems
        # are never sellable by design, so once the drop-suppression fix
        # in combat_engine/quest_manager stops over-dropping them, the
        # only remaining gap was no way to clear out ones already stuck
        # in the bag, or a quest abandoned mid-way with leftovers). None
        # = no confirmation pending; otherwise the LootItem awaiting a
        # Yes/No click.
        self.pending_destroy_item = None
        self.destroy_yes_button = pygame.Rect(SCREEN_WIDTH // 2 - 180, SCREEN_HEIGHT // 2 + 40, 160, 50)
        self.destroy_no_button = pygame.Rect(SCREEN_WIDTH // 2 + 20, SCREEN_HEIGHT // 2 + 40, 160, 50)

        #: DISCARD MODE. Kyle, 4 Nov 2026: "We need a discard button for items
        #: so we can trash them. Like if our bags fill up mid dungeon", and
        #: then: "Allow quest items to be destroyed too."
        #:
        #: A MODE rather than a per-item button, because a plain click on a bag
        #: slot already means four different things depending on what is in it -
        #: equip the gear, learn the recipe scroll, open the quest offer on a
        #: starter item, or confirm-destroy anything else. Hanging discard off
        #: that click would need a fifth special case per type, and the two
        #: types that already steal the click (recipe scrolls and quest
        #: starters) could never be discarded at all - which is exactly the gap
        #: Kyle hit on quest items.
        #:
        #: With a mode, ONE check at the top of the slot handler covers every
        #: item in the bag uniformly, and nothing needs to know what type it is.
        #: It clears itself after a single discard so it cannot be left armed.
        self.discard_mode = False
        self.discard_button = pygame.Rect(1096, 654, 124, 30)

        # Gear/Materials tab toggle (Gathering Phase 1). Materials get
        # their own tab rather than sharing the gear backpack grid -
        # they're a different List (Character.materials, not .inventory),
        # non-equippable, and the gear grid is already dense (17 gear
        # slots + 4 bag slots + backpack + stats summary). "gear" is the
        # default so nothing about the existing flow changes for anyone
        # who never touches gathering.
        self.active_tab = "gear"
        # Three tabs now, shifted left so the row still clears the Close button
        # at SCREEN_WIDTH-120.
        self.gear_tab_button = pygame.Rect(566, 20, 128, 50)
        self.materials_tab_button = pygame.Rect(700, 20, 128, 50)
        self.consumables_tab_button = pygame.Rect(834, 20, 144, 50)
        # Socket gems into gear (ui/screens/socket_screen.py, world/jewelcrafting.py)
        self.sockets_button = pygame.Rect(1102, 24, 104, 34)
        # Enchant gear and disenchant it (ui/screens/enchant_screen.py, world/enchanting.py)
        self.enchant_button = pygame.Rect(990, 24, 104, 34)
        self.materials_rects = []  # list of pygame.Rect, index-aligned to the open subtab's materials
        self.material_subtab = "all"     # MATERIAL_SUBTABS key
        self.gear_subtab = "all"         # GEAR_SUBTABS key
        self.consumable_subtab = "all"   # CONSUMABLE_SUBTABS key
        self.consumable_subtab_rects = {}
        self.gear_subtab_rects = {}
        # CONSUMABLES HAD NO HOME IN THE BAG AT ALL. Kyle, 2026-10-31: "i have
        # tough jerky (food) in my inventory but there is no way to use it. I
        # dont see it in my actual inventory unless im trying to sell it."
        # He was right on both counts and they are the same bug: a Character
        # keeps THREE separate lists - .inventory (gear + loot), .materials and
        # .consumables - and this screen only ever rendered the first two. The
        # vendor's _player_stock() merges all three, which is exactly why food
        # was visible when selling and nowhere else. The only path to USING one
        # was Skills -> Core tab -> scroll past every ability -> drag to the
        # hotbar -> trigger it in combat, which is no path at all for a meal
        # you want to eat standing in a field.
        self.consumables_rects = []  # index-aligned to subject.consumables

        #: LOOK ONLY: a co-op friend's gear on this same screen (ui/coop_view.py). Their equipment, bags, materials
        #: and consumables with every card on hover, and nothing that changes anything: no equipping, using,
        #: learning, discarding, Sockets or Enchant.
        self.view_only = False

        self._build_slot_rects()

    def set_subject(self, character, return_state=None):
        """Point the screen at a character (party screen uses this)."""
        self.subject = character
        self.equip_error = None
        back = 0
        try:
            party = self.state_manager.get_party()
            members = list(getattr(party, "members", []) or []) + list(getattr(party, "bench", []) or [])
            for m in members or [character]:
                back += self._rescue_companion_pack(m)
        except Exception:                                    # noqa: BLE001
            pass
        self.selected_item = None
        self.pending_destroy_item = None
        self.discard_mode = False
        self.active_tab = "gear"
        if return_state is not None:
            self.return_state = return_state
        if back:
            self.equip_error = f"Found {back} lost piece{'s' if back > 1 else ''} of party gear. They're back in your bags."
            self.equip_error_timer = 4.0

    def _get_subject(self):
        """The character being geared - the player unless told otherwise."""
        return self.subject or self.state_manager.player

    def _bag_source(self, subject):
        """Whose bag the backpack grid draws from and equips out of.

        Gearing yourself: your own bag, as you'd expect.
        Gearing a companion: still the PLAYER's bag - per Kyle, "we just
        equip the party member from our inventory" for now. Each character
        does own their own persistent inventory (that's the real change
        this session), but the one exception is this equip flow: loot
        always drops into the player's bag (see combat_engine.py), and
        handing a piece to a companion is done by equipping it onto them
        directly from here, same UX as before. A companion's own
        inventory can still hold things by other means (a later "give
        item" trade action, vendor purchases once companions can shop,
        etc) - this screen just doesn't source FROM a companion's own bag
        when gearing them, since nothing currently puts loot there.
        """
        player = self.state_manager.player
        return player if subject is not player else subject

    def _consumable_source(self, subject):
        """Whose consumable list the Consumables tab draws from: ALWAYS the player's.

        Kyle, 2026-10-31: "we cant make party members consume stuff. when i buy
        food, freja cant eat it as its not in her inventory."

        Exactly the same shape as _bag_source above, and for the same reason.
        Every path that acquires a consumable - the vendor, loot, crafting -
        puts it in the PLAYER's list, and nothing anywhere puts one in a
        companion's. So a companion's list is not "empty right now", it is
        empty permanently and by construction; drawing the tab from it meant
        the tab could only ever be blank for five of your six characters.

        Food and potions are party stores, the way currency already is (see the
        note on Character.add_currency about moving gold onto the party for
        this same reason). The subject still has to be ABLE to use the thing -
        level, cooldown and buff-slot checks all run against them, not the
        player - only the stack it comes out of is shared.
        """
        return self.state_manager.player

    def _equip_on_subject(self, subject, item, slot=None):
        """Equip an item from the bag source (see _bag_source) onto the
        subject. Returns True on success. If the subject isn't the bag's
        owner (gearing a companion from the player's bag), the item is
        handed across first - Character.equip_item() requires the item to
        already be in ITS OWN inventory, so a plain call would silently
        fail for a companion since the item lives in the player's list."""
        # Non-gear items (QuestItem, and any future non-equippable bag
        # object) short-circuit here rather than falling into can_equip,
        # which only knows to check armor_type/weapon_type and would
        # otherwise reject them with a confusing "cannot equip None"
        # message instead of a real explanation.
        if not getattr(item, "is_gear", True):
            self.equip_error = f"{item.name} cannot be equipped."
            self.equip_error_timer = 3.0
            return False

        from entities.proficiency import can_equip

        allowed, reason = can_equip(subject, item, slot=slot or subject.auto_equip_slot(item))
        if not allowed and slot is None:
            allowed, reason = can_equip(subject, item)
        if not allowed:
            self.equip_error = reason or f"{subject.name} cannot equip that."
            self.equip_error_timer = 3.0
            return False

        source = self._bag_source(subject)
        if source is subject:
            return subject.equip_item(item, slot=slot)

        # Hand the item from the source (player) to the subject
        # (companion), equip it there, and undo the handoff if it somehow
        # fails after passing can_equip (e.g. a race on inventory state) -
        # the item should never just vanish between the two bags.
        if item not in source.inventory:
            return False
        source.inventory.remove(item)
        subject.inventory.append(item)
        before = list(subject.inventory)
        equipped = subject.equip_item(item, slot=slot)
        if not equipped:
            subject.inventory.remove(item)
            source.inventory.append(item)
            return False
        # WHAT CAME OFF GOES TO THE BAG IT CAME FROM. equip_item puts the displaced piece (and an off-hand a
        # two-hander pushes off) in the wearer's OWN pack, which this screen never draws when gearing a companion:
        # every swap on a recruit lost the old piece (Kyle, 19 Dec 2026: "When the gear is changed or removed it
        # vanishes"). The pack only gained what came off, so whatever wasn't there before goes across.
        for off in [it for it in subject.inventory if not any(it is b for b in before)]:
            subject.inventory.remove(off)
            source.inventory.append(off)
        return equipped

    def _rescue_companion_pack(self, subject):
        """Gear left in a companion's own pack by the old swap bug goes back to the player's bag, as far as it has
        room. Nothing else puts gear there, so anything found is a piece that was lost."""
        player = self.state_manager.player
        if subject is None or subject is player or getattr(subject, "recruit_id", None) == "asher":
            return 0
        moved = 0
        for it in list(getattr(subject, "inventory", []) or []):
            if not hasattr(it, "slot") or not getattr(it, "is_gear", True):
                continue
            if len(player.inventory) >= player.inventory_capacity:
                break
            subject.inventory.remove(it)
            player.inventory.append(it)
            moved += 1
        return moved

    def _build_slot_rects(self):
        P, size = STAND_PANEL, GEAR_SLOT
        for slot_key, label, side, i in SLOT_LAYOUT:
            if side == "foot":
                self.slot_rects[slot_key] = pygame.Rect(P.centerx - 2 * (size + 8) + 4 + i * (size + 8), P.y + 500, size, size)
            else:
                x = P.x + 44 if side == "left" else P.right - 44 - size
                self.slot_rects[slot_key] = pygame.Rect(x, P.y + 48 + i * (size + 4), size, size)
        # the four bags, under the backpack they make bigger, in the same dict, so the equip clicks take them too
        for i, (slot_key, label) in enumerate(BAG_SLOT_LAYOUT):
            self.slot_rects[slot_key] = pygame.Rect(INV_START_X + i * (BAG_SLOT_SIZE + BAG_SLOT_GAP), 624, BAG_SLOT_SIZE, BAG_SLOT_SIZE)

    #: Where a slot scrolled out of view is parked: it draws nowhere and no click reaches it.
    OFF_SCREEN = -4000

    def _grid(self, count, cols, size, gap, x0, y0, bottom=SCREEN_HEIGHT - 8):
        """Slot rects for a grid of `count`, scrolled by self.grid_scroll rows.

        THE BAG SCROLLS. The grid was laid straight down the screen with nothing to move it,
        so a seventh row was drawn below the bottom edge (playtest, 12 Nov: "there is no way to
        scroll down in the inventory so if you have six rows full you can't see anything else
        below that"). Mouse wheel or Page Up / Page Down; rows out of view are parked off
        screen rather than dropped, so every rect still lines up with its item by index."""
        step = size + gap
        fit = max(1, (bottom - y0 + gap) // step)
        rows = (count + cols - 1) // cols
        self.grid_rows_hidden = max(0, rows - fit)
        self.grid_rows_fit = fit
        self.grid_scroll = max(0, min(getattr(self, "grid_scroll", 0), self.grid_rows_hidden))
        rects = []
        for i in range(count):
            row = i // cols - self.grid_scroll
            y = y0 + row * step if 0 <= row < fit else self.OFF_SCREEN
            rects.append(pygame.Rect(x0 + (i % cols) * step, y, size, size))
        return rects

    def _draw_scroll_hint(self, screen, x0, y0, width, bottom=SCREEN_HEIGHT - 8):
        """The grid's scrollbar, right of the grid and only when there is more than fits. It drags
        and takes clicks (ui/scrollbar.py); it used to be a picture."""
        from ui.scrollbar import ScrollBar, WIDTH
        if not hasattr(self, "grid_bar"):
            self.grid_bar = ScrollBar()
        track = pygame.Rect(x0 + width + 4, y0, WIDTH, bottom - y0)
        self.grid_bar.draw(screen, track, getattr(self, "grid_scroll", 0),
                           getattr(self, "grid_rows_hidden", 0), getattr(self, "grid_rows_fit", 1))

    def _build_inventory_rects(self, count):
        self.inventory_rects = self._grid(count, INV_GRID_COLS, INV_SLOT_SIZE, INV_SLOT_SPACING,
                                          INV_START_X, INV_START_Y, INV_BOTTOM)

    def _shown_inventory(self, bag):
        """Bag positions in the open gear sub-tab, in bag order: the grid draws these, and a click or
        a hover on grid cell i means bag.inventory[shown[i]]."""
        key = getattr(self, "gear_subtab", "all")
        return [i for i, it in enumerate(bag.inventory) if key == "all" or gear_subtab(it) == key]

    def _build_materials_rects(self, count):
        """Grid layout for the Materials tab. Uses a wider column count
        and starts near the top-left, unlike the gear tab's backpack grid
        (INV_START_X=600) which has to squeeze in next to the gear panel
        - the materials tab has the WHOLE screen to itself, no gear grid
        sharing the view, so it gets more breathing room."""
        self.materials_rects = self._grid(count, MATERIALS_GRID_COLS, MATERIALS_SLOT_SIZE,
                                          MATERIALS_SLOT_SPACING, MATERIALS_START_X, MATERIALS_GRID_Y, MATERIALS_BOTTOM)

    def _shown_materials(self, subject):
        """The materials in the open subtab, in bag order."""
        key = getattr(self, "material_subtab", "all")
        mats = list(getattr(subject, "materials", []) or [])
        if key == "all":
            return mats
        return [m for m in mats if material_subtab(m) == key]

    def _shown_consumables(self, subject):
        """The consumables in the open sub-tab, in bag order."""
        key = getattr(self, "consumable_subtab", "all")
        pool = list(self._consumable_source(subject).consumables)
        return pool if key == "all" else [c for c in pool if consumable_subtab(c) == key]

    def _build_consumables_rects(self, count):
        """Grid layout for the Consumables tab - the same geometry as the
        Materials tab, deliberately. Both are full-screen single-grid views of
        a flat stackable list, so giving them different column counts or slot
        sizes would be two layouts for one job and the tabs would jump under
        the cursor as you switched between them."""
        self.consumables_rects = self._grid(count, MATERIALS_GRID_COLS, MATERIALS_SLOT_SIZE,
                                            MATERIALS_SLOT_SPACING, MATERIALS_START_X, MATERIALS_GRID_Y, MATERIALS_BOTTOM)

    def _use_consumable(self, subject, consumable):
        """Click-to-use from the bag. Mirrors what the combat hotbar does with
        the same object, minus the combat log - Consumable.use() is the single
        implementation and this is just a second door into it, so an out-of-
        combat meal and an in-combat potion can never diverge on what they do.

        can_use() is asked FIRST and its refusal is surfaced. use() returning
        False silently is how 'I clicked my food and nothing happened' becomes
        a bug report instead of a rule the player can learn."""
        if consumable.consumable_type == "revive":
            self._use_revive(subject, consumable)
            return
        if consumable.required_level > subject.level:
            self.equip_error = f"{consumable.name} requires level {consumable.required_level}."
            self.equip_error_timer = 3.0
            return
        if getattr(consumable, "storied", None) and consumable.charges <= 0 and not consumable.toy:
            self.equip_error = f"{consumable.name} is empty. A rest at an inn fills it again."
            self.equip_error_timer = 3.0
            return
        if not consumable.can_use(subject):
            # The three reasons can_use says no, named rather than lumped into
            # "you can't use that" - each one tells the player a different thing
            # to do about it.
            if (subject.consumable_cooldown > 0
                    and consumable.consumable_type not in ("meal", "drink")):
                _t = -(-subject.consumable_cooldown // 1)
                self.equip_error = f"On cooldown ({_t:.0f} turn{'s' if _t != 1 else ''})."
            elif consumable.buff_category == "flask" and (subject.guardian_buff or subject.battle_buff):
                held = (subject.guardian_buff or subject.battle_buff)[0]
                self.equip_error = f"A flask needs both elixir slots free. {held.name} is still active."
            elif consumable.buff_category == "guardian" and subject.guardian_buff is not None:
                self.equip_error = f"{subject.guardian_buff[0].name} is already active."
            elif consumable.buff_category == "battle" and subject.battle_buff is not None:
                self.equip_error = f"{subject.battle_buff[0].name} is already active."
            else:
                self.equip_error = f"{subject.name} cannot use {consumable.name} right now."
            self.equip_error_timer = 3.0
            return

        _party = getattr(self.state_manager.get_party(), "members", None) if hasattr(self.state_manager, "get_party") else None
        if consumable.use(subject, party=_party):
            self.equip_error = getattr(consumable, "last_said", None) or f"Used {consumable.name}."
            if getattr(consumable, "party_feast", False) and getattr(self.state_manager, "zone_manager", None) is not None:
                from world.camp import lay
                lay(consumable, self.state_manager.zone_manager)
            # use() decrements the stack; an empty one leaves a dead slot in the
            # grid that still hovers and still accepts clicks, so it goes here.
            pool = self._consumable_source(subject).consumables
            if consumable.quantity <= 0 and consumable in pool:
                pool.remove(consumable)
        else:
            self.equip_error = f"{consumable.name} had no effect."
        self.equip_error_timer = 3.0

    def _use_revive(self, subject, consumable):
        """AL'AR DOWN (playtest, 14 Nov: "how to rez without a rez"; Kyle: "make Al'ar Down and make it
        look like a phoenix feather"). Raises one fallen party member at effect_value percent of their
        health and mana: the one whose bag it is if they're down, otherwise the first who is. Out of
        combat, from the bag, by anyone, including a party with no healer standing."""
        party = getattr(self.state_manager, "get_party", lambda: None)()
        members = list(getattr(party, "members", []) or [subject]) + list(getattr(party, "bench", []) or [])
        target = subject if not subject.is_alive() else next((m for m in members if not m.is_alive()), None)
        if target is None:
            self.equip_error = "Nobody's down."
            self.equip_error_timer = 3.0
            return
        share = max(1, int(consumable.effect_value or 50)) / 100.0
        target.current_health = max(1, int(target.health * share))
        if hasattr(target, "current_mana"):
            target.current_mana = int(getattr(target, "mana", 0) * share)
        consumable.quantity -= 1
        pool = self._consumable_source(subject).consumables
        if consumable.quantity <= 0 and consumable in pool:
            pool.remove(consumable)
        self.equip_error = f"{target.name} is back on their feet."
        self.equip_error_timer = 3.0

    def handle_event(self, event):
        if self.view_only:
            # only what looks: scrolling, the tabs and sub-tabs, Close and Escape
            if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
                looks = [self.close_button, self.gear_tab_button, self.materials_tab_button,
                         self.consumables_tab_button]
                for rects in ("gear_subtab_rects", "material_subtab_rects", "consumable_subtab_rects"):
                    looks += list(getattr(self, rects, {}).values())
                bar = getattr(self, "grid_bar", None)
                if not any(r.collidepoint(event.pos) for r in looks) and \
                        (bar is None or bar.handle_event(event, getattr(self, "grid_scroll", 0)) is None):
                    return
            elif event.type == pygame.KEYDOWN and event.key not in (pygame.K_ESCAPE, pygame.K_PAGEUP,
                                                                     pygame.K_PAGEDOWN):
                return
            elif event.type in (pygame.MOUSEBUTTONUP, pygame.TEXTINPUT):
                bar = getattr(self, "grid_bar", None)
                if bar is not None:
                    bar.handle_event(event, getattr(self, "grid_scroll", 0))
                return
            self._drag = None
            self.pending_destroy_item = None
            self.discard_mode = False
        subject = self._get_subject()

        # A CLASS WEAPON'S PANEL (ui/class_weapon_panel.py) takes everything while it's up; a right-click on the weapon opens it
        if getattr(self, "weapon_panel", None) is not None:
            if self.weapon_panel.handle_event(event) == "close":
                self.weapon_panel = None
            return
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 3 and self._open_weapon(subject, event.pos):
            return

        # The grid's scrollbar: dragged, or a click on its track.
        bar = getattr(self, "grid_bar", None)
        if bar is not None:
            new = bar.handle_event(event, getattr(self, "grid_scroll", 0))
            if new is not None:
                self.grid_scroll = max(0, min(getattr(self, "grid_rows_hidden", 0), new))
                return
        # Scroll the grid: wheel, or Page Up / Page Down.
        step = 0
        if event.type == pygame.MOUSEWHEEL:
            step = -event.y
        elif event.type == pygame.KEYDOWN and event.key in (pygame.K_PAGEDOWN, pygame.K_PAGEUP):
            step = 3 if event.key == pygame.K_PAGEDOWN else -3
        if step:
            self.grid_scroll = max(0, min(getattr(self, "grid_rows_hidden", 0),
                                          getattr(self, "grid_scroll", 0) + step))
            return

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if self.pending_destroy_item is not None:
                self.pending_destroy_item = None
                return
            if self.discard_mode:
                # Escape disarms rather than closing the bag - leaving the
                # screen with discard still armed is how an accidental
                # destroy happens on the next visit.
                self.discard_mode = False
                return
            self._close()
            return

        drag = getattr(self, "_drag", None)
        if drag is not None and event.type == pygame.MOUSEMOTION:
            drag["pos"] = event.pos
            if abs(event.pos[0] - drag["start"][0]) + abs(event.pos[1] - drag["start"][1]) > 6:
                drag["moved"] = True
            return
        if drag is not None and event.type == pygame.MOUSEBUTTONUP:
            self._drag = None
            item = drag["item"]
            if not drag["moved"]:
                self._equip_on_subject(subject, item)
                return
            for slot_key, rect in self.slot_rects.items():
                if rect.collidepoint(event.pos):
                    if slot_key not in subject.equipment.slot_options(item):
                        self.equip_error = f"{item.name} doesn't go in that slot."
                        self.equip_error_timer = 2.5
                        return
                    self._equip_on_subject(subject, item, slot=slot_key)
                    return
            return

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos

            # Destroy-confirmation takes over all clicks while pending -
            # nothing else in the bag/equipment grid should be
            # clickable until this resolves, same modal convention as
            # the gear-choice picker in QuestDialogScreen.
            if self.pending_destroy_item is not None:
                if self.destroy_yes_button.collidepoint(mouse_pos):
                    item = self.pending_destroy_item
                    # Remove from the bag the GRID DREW FROM, not from
                    # subject.inventory. Gearing a companion draws the PLAYER's
                    # bag (see _bag_source), so removing from the subject found
                    # nothing, left the item sitting in the player's bag, and
                    # still reported "destroyed." A silent no-op with a success
                    # message - the same two-lists-one-job shape as the unequip
                    # void bug on 2 Nov.
                    bag = self._bag_source(subject)
                    if item in bag.inventory:
                        bag.inventory.remove(item)
                    elif item in subject.inventory:
                        subject.inventory.remove(item)
                    self.pending_destroy_item = None
                    self.equip_error = f"{item.name} destroyed."
                    self.equip_error_timer = 2.5
                elif self.destroy_no_button.collidepoint(mouse_pos):
                    self.pending_destroy_item = None
                return

            if self.close_button.collidepoint(mouse_pos):
                self._close()
                return

            if self.discard_button.collidepoint(mouse_pos) and self.active_tab == "gear":
                self.discard_mode = not self.discard_mode
                self.selected_item = None
                return

            if self.sockets_button.collidepoint(mouse_pos):
                screen_ = self.state_manager.states.get(GameState.SOCKETING)
                if screen_ is not None:
                    screen_.start("socket", return_state=GameState.INVENTORY)
                    self.state_manager.transition_to(GameState.SOCKETING)
                return

            if self.enchant_button.collidepoint(mouse_pos):
                screen_ = self.state_manager.states.get(GameState.ENCHANTING)
                if screen_ is not None:
                    screen_.start("enchant", return_state=GameState.INVENTORY)
                    self.state_manager.transition_to(GameState.ENCHANTING)
                return

            # Tab toggle - checked before any gear/bag click handling
            # below, and returns immediately either way so a tab click
            # never also falls through and hits a gear slot underneath it.
            if self.gear_tab_button.collidepoint(mouse_pos):
                self.active_tab = "gear"
                self.grid_scroll = 0
                self.selected_item = None
                self.discard_mode = False
                return
            if self.materials_tab_button.collidepoint(mouse_pos):
                self.active_tab = "materials"
                self.grid_scroll = 0
                self.selected_item = None
                self.discard_mode = False
                return
            if self.consumables_tab_button.collidepoint(mouse_pos):
                self.active_tab = "consumables"
                self.grid_scroll = 0
                self.selected_item = None
                self.discard_mode = False
                return

            # Consumables tab: a click USES the thing, unlike the materials
            # tab's look-but-don't-touch grid. That is the whole point of the
            # tab existing - see _use_consumable.
            if self.active_tab == "consumables":
                for key, rect in getattr(self, "consumable_subtab_rects", {}).items():
                    if rect.collidepoint(mouse_pos):
                        self.consumable_subtab = key
                        self.grid_scroll = 0
                        return
                for i, rect in enumerate(self.consumables_rects):
                    pool = self._shown_consumables(subject)
                    if rect.collidepoint(mouse_pos) and i < len(pool):
                        self._use_consumable(subject, pool[i])
                        return
                return

            # Materials tab has no click actions yet (Phase 1 has no
            # crafting to consume them into, no sell-from-bag flow wired
            # for materials specifically) - clicking a material currently
            # does nothing but is still visible/hoverable for its
            # tooltip, same "look but no action yet" state consumables
            # were already in before this session.
            if self.active_tab == "materials":
                for key, rect in getattr(self, "material_subtab_rects", {}).items():
                    if rect.collidepoint(mouse_pos):
                        self.material_subtab = key
                        self.grid_scroll = 0
                        return
                return

            # Click an equipped slot -> unequip, back into the SAME bag this
            # screen equips out of (_bag_source: the player's, when gearing a
            # companion). It used to go into the companion's own inventory,
            # which this screen never draws - Kyle, 2 Nov: "when i unequip
            # party gear its lost in the void." Equip and unequip have to use
            # the same bag or the item makes a one-way trip.
            for slot_key, rect in self.slot_rects.items():
                if rect.collidepoint(mouse_pos):
                    item = subject.equipment.get_equipped(slot_key)
                    if item:
                        subject.last_refusal = None
                        if not subject.unequip_item(slot_key, into=self._bag_source(subject)):
                            # a recruit who won't hand it over says so in their own words
                            refusal = getattr(subject, "last_refusal", None)
                            if refusal:
                                self.equip_error = f"{subject.name}: \"{refusal}\""
                                self.equip_error_timer = 4.0
                                self.selected_item = None
                                return
                            # A refused unequip has to SAY so. The old code
                            # appended past inventory_capacity and silently
                            # overflowed; it refuses now, and a refusal the
                            # player cannot see is the void bug in a new hat.
                            # Reuses the screen's existing error toast rather
                            # than adding a second one beside it.
                            self.equip_error = "Your backpack is full, so make room first."
                            self.equip_error_timer = 3.0
                        self.selected_item = None
                    return

            # Click a bag item -> equip it onto the subject, sourced from
            # _bag_source (the player's bag when gearing a companion - see
            # that method's docstring for why). Non-gear items (LootItem:
            # quest items, materials, trash) can never be equipped, so
            # clicking one opens the destroy-confirmation instead of the
            # old "cannot be equipped" toast - that toast fired every
            # single click and never gave the player anything useful to
            # DO about an item they can't equip and (for quest items)
            # can't sell either.
            bag = self._bag_source(subject)
            for key, rect in getattr(self, "gear_subtab_rects", {}).items():
                if rect.collidepoint(mouse_pos):
                    self.gear_subtab = key
                    self.grid_scroll = 0
                    return
            shown = self._shown_inventory(bag)
            self._build_inventory_rects(len(shown))
            for i, rect in enumerate(self.inventory_rects):
                if rect.collidepoint(mouse_pos) and i < len(shown):
                    item = bag.inventory[shown[i]]

                    # DISCARD MODE WINS, before any type-specific handling.
                    # This single line is what makes gear, recipe scrolls and
                    # quest-starter items discardable - all three previously
                    # consumed the click for something else and could never be
                    # trashed. Kyle: "Allow quest items to be destroyed too."
                    if self.discard_mode:
                        self.pending_destroy_item = item
                        self.discard_mode = False
                        return

                    if not getattr(item, "is_gear", True):
                        # A RAID'S KEY (world/raid.py): opens that raid to this character
                        from world.raid import key_raid, use_key
                        if key_raid(item):
                            used, msg = use_key(item)
                            if used:
                                try:
                                    bag.inventory.remove(item)
                                except ValueError:
                                    pass
                            self.equip_error = msg
                            self.equip_error_timer = 3.0
                            return
                        # A collectable (docs/collection_design.md): learn it for every character.
                        if getattr(item, "collection_id", None):
                            from entities.account_collection import get_collection
                            ok, msg = get_collection().learn_from_bag(
                                item, bag.inventory, party=self.state_manager.get_party(),
                                player=self.state_manager.player)
                            self.equip_error = msg
                            self.equip_error_timer = 3.0
                            return
                        # Recipe scroll: right-click to learn the recipe it contains.
                        if getattr(item, "recipe_id", None):
                            self._use_recipe_scroll(subject, bag, item)
                            return
                        # A quest-STARTER item (a drop that begins a quest) opens its quest offer instead.
                        starts = getattr(item, "starts_quest_id", None)
                        if starts:
                            from world.quest_manager import get_quest_manager
                            from world.quest import QuestStatus, ItemQuestGiver
                            qm = get_quest_manager()
                            q = qm.quests.get(starts)
                            if q is not None and q.status == QuestStatus.NOT_STARTED and qm._is_unlocked(starts):
                                self.state_manager.transition_to(GameState.QUEST_DIALOG,
                                                                 current_quest_npc=ItemQuestGiver(item))
                                return
                        self.pending_destroy_item = item
                        return
                    # DRAG OR CLICK (Kyle, 27 Nov 2026: "Allow players to drag equipment directly into equipment
                    # slots. Retain the existing clicking method"): the press arms a drag; releasing on a slot
                    # equips into THAT slot (an off-hand sword, the second ring), releasing without moving is the
                    # old click.
                    self._drag = {"item": item, "start": mouse_pos, "pos": mouse_pos, "moved": False}
                    self.selected_item = None
                    return

    def _use_recipe_scroll(self, character, bag, item):
        """Handle clicking a recipe scroll item in inventory.

        WoW rules:
        - If recipe already known → show error, item stays in bag.
        - If profession not learned → show error, item stays.
        - If skill too low → show greyed error ("Requires Blacksmithing 75"), item stays.
        - If all requirements met → learn recipe, remove scroll from bag, show success.
        """
        recipe_id = item.recipe_id
        profession = item.recipe_profession

        # Pull skill_required from the recipe data
        try:
            from world.recipe_manager import get_recipe_info
            _, recipe_data = get_recipe_info(recipe_id)
            skill_req = recipe_data.get("skill_required", 0) if recipe_data else 0
        except Exception:
            skill_req = 0

        ok, msg = character.learn_recipe(recipe_id, profession, skill_required=skill_req)
        if ok:
            # Remove the scroll from the bag now that it's been learned
            bag.inventory.remove(item)
            self.equip_error = f"Learned: {item.name.replace('Plans: ', '').replace('Pattern: ', '').replace('Recipe: ', '').replace('Schematic: ', '')}"
        else:
            self.equip_error = msg
        self.equip_error_timer = 3.0

    def _close(self):
        """Return where we came from, and always release the subject."""
        destination = self.return_state or GameState.OVERWORLD
        self.subject = None
        self.return_state = GameState.OVERWORLD
        self.equip_error = None
        self.pending_destroy_item = None
        self.state_manager.transition_to(destination)

    def update(self, dt):
        if self.equip_error_timer > 0:
            self.equip_error_timer -= dt
            if self.equip_error_timer <= 0:
                self.equip_error = None

    def _draw_item_icon(self, screen, item, rect, size=None):
        """Blit item.icon_id's real art into rect if the icon system has
        it, sized to fit. Returns True if something was drawn (caller
        skips/adjusts its text fallback), False otherwise - most
        procedural items before this session had no icon_id at all and
        still render as a colored box + name text, which stays correct
        for anything gear_icons.py couldn't match."""
        if not self.icon_ui_helper or not getattr(item, "icon_id", None):
            return False
        size = size or min(rect.width, rect.height) - 4
        try:
            item_data = {"name": item.name, "icon_id": item.icon_id,
                        "rarity": getattr(item, "rarity", "common"),
                        "starts_quest_id": getattr(item, "starts_quest_id", None)}
            surface = self.icon_ui_helper.get_item_icon_surface(item_data, size=size)
            if surface:
                screen.blit(surface, (rect.x + (rect.width - size) // 2,
                                      rect.y + (rect.height - size) // 2))
                return True
        except Exception:
            pass
        return False

    def _draw_material_icon(self, screen, material, rect, size=None):
        """Blit a gathered material's real sprite into rect. Materials
        use their own flat asset files under assets/gathering_nodes/
        (not the gear icon system _draw_item_icon routes through - that
        pipeline is built around gear_icons.py's rarity-tinted item art,
        a different asset shape entirely), so this goes straight through
        get_tile_sprite - the SAME lookup function the overworld renderer
        already uses to draw these exact files on the ground, so there's
        no chance of the bag and the world disagreeing on what a
        material's icon path is. Returns True if something was drawn."""
        if not getattr(material, "icon_id", None):
            return False
        size = size or min(rect.width, rect.height) - 8
        folder = MATERIAL_TYPE_FOLDERS.get(material.material_type, material.material_type)
        sheet_path = f"assets/gathering_nodes/{folder}/{material.icon_id}.png"
        from ui.sprite_loader import get_icon_sprite
        sprite = get_icon_sprite(sheet_path, size)
        if sprite is not None:
            screen.blit(sprite, (rect.x + (rect.width - size) // 2,
                                 rect.y + (rect.height - size) // 2))
            return True
        return False

    weapon_panel = None

    def _open_weapon(self, subject, pos):
        """A right-click on a class weapon, worn or in the bags, opens its panel. On half of a weapon it joins it to the other half, and on a joined one it takes it apart (world/joined_weapons.py)."""
        from world.class_weapons import of
        bag = self._bag_source(subject)
        item = next((subject.equipment.get_equipped(k) for k, r in self.slot_rects.items() if r.collidepoint(pos)), None)
        if item is None and self.active_tab == "gear":
            shown = self._shown_inventory(bag)
            item = next((bag.inventory[shown[i]] for i, r in enumerate(self.inventory_rects) if r.collidepoint(pos) and i < len(shown)), None)
        from world import joined_weapons as JW
        if item is not None and (JW.is_joined(item) or JW.whole_of(item)):
            _ok, words = (JW.part if JW.is_joined(item) else JW.join)(subject, item, bag)
            self.equip_error, self.equip_error_timer, self.selected_item = words, 4.0, None
            return True
        if item is None or not of(item):
            return False
        from ui.class_weapon_panel import ClassWeaponPanel
        self.weapon_panel = ClassWeaponPanel(self.renderer, self.state_manager, item, subject, bag)
        return True

    def render(self, screen):
        self._render_bags(screen)
        if self.weapon_panel is not None:
            self.weapon_panel.render(screen)

    def _render_bags(self, screen):
        _bd.fill(screen, "menu_armoury", _bd_theme.SCREEN_BG)
        subject = self._get_subject()
        bag = self._bag_source(subject)
        # THE GEAR GRID ONLY ON THE GEAR TAB. It was laid out on every tab first, and laying it
        # out clamps the one shared grid_scroll to the GEAR bag's rows, so whenever your gear fit
        # on one screen the materials and consumables grids snapped back to the top on every
        # frame and could never be scrolled. It also drew the gear grid's bar on those tabs.
        if self.active_tab == "gear":
            self._build_inventory_rects(len(self._shown_inventory(bag)))
            
        else:
            self.inventory_rects = []

        # Title names the subject when gearing a companion, so there is no
        # chance of dressing the wrong character without noticing.
        player = self.state_manager.player
        if subject is player and not self.view_only:      # a friend's (look only) is named, like a recruit's
            # each tab names itself (the Consumables tab said MATERIALS, seen 19 Dec 2026)
            title = {"gear": "Inventory and Equipment", "consumables": "Consumables"}.get(self.active_tab, "Materials")
        else:
            # A COMPANION'S NAME IS THE TITLE. Kyle, 2026-10-31: "there is a lot of weird overlap
            # in the top of the party screen." The old wording was "EINO VIRTANEN'S INVENTORY &
            # EQUIPMENT - Lv 32 Barbarian", drawn at size="large" with no width limit, so it ran
            # straight through the "Backpack 0/24" header at x=600 AND the tab buttons beyond it.
            # The tabs already say which screen this is, so the words that were overflowing were
            # the ones carrying no information.
            title = (f"{subject.name.upper()}  -  Lv {subject.level} {subject.char_class}"
                     if self.active_tab == "gear" else
                     f"{subject.name.upper()} - " + ("CONSUMABLES" if self.active_tab == "consumables" else "MATERIALS"))
        kit.heading(self.renderer, screen, title, (22, 24), wide=STAND_PANEL.right - 20)

        if not self.view_only:
            self.renderer.draw_button(screen, self.enchant_button, "Enchant")
            self.renderer.draw_button(screen, self.sockets_button, "Sockets")
        # the open tab stands in front of the satchel, the others behind it
        tabs = ((self.gear_tab_button, "Gear", "gear"), (self.materials_tab_button, "Materials", "materials"),
                (self.consumables_tab_button, "Consumables", "consumables"))
        for rect, label, key in tabs:
            if key != self.active_tab:
                self._draw_top_tab(screen, rect, label, False)
        if self.active_tab == "gear":
            kit.panel(screen, STAND_PANEL, "case")
            kit.panel(screen, BAG_PANEL, "satchel")
        else:
            kit.panel(screen, WIDE_PANEL, "satchel")
        for rect, label, key in tabs:
            if key == self.active_tab:
                self._draw_top_tab(screen, rect, label, True)
        if not kit.seal(screen, self.close_button):
            self.renderer.draw_button(screen, self.close_button, "X")

        if self.active_tab == "consumables":
            self._render_consumables_tab(screen, subject)
            return

        if self.active_tab == "materials":
            self._render_materials_tab(screen, subject)
            return

        # ---- whoever this is, with what they're wearing round them
        figure.stand(screen, subject, (STAND_PANEL.centerx, STAND_PANEL.y + 436), 330)
        plaque = self.renderer.bold(13)
        name = str(subject.name)
        if plaque.size(name)[0] > 84:                          # the whole of it's across the top of the screen, so a first name does for the plate
            name = name.split()[0]
        while plaque.size(name)[0] > 84 and len(name) > 3:
            name = name[:-1].rstrip()
        self.renderer.draw_text(screen, name, (STAND_PANEL.centerx, STAND_PANEL.y + 9), font_size=13, color=(66, 40, 10), center=True)
        mouse = pygame.mouse.get_pos()
        for slot_key, label, _side, _i in SLOT_LAYOUT:
            rect = self.slot_rects[slot_key]
            item = subject.equipment.get_equipped(slot_key)
            self._draw_slot(screen, rect, item, "brass", rect.collidepoint(mouse))
            if item is None:
                ghost = kit.gear(slot_key.rstrip("12") if slot_key[-1] in "12" else slot_key, rect.width - 16, 96)
                if ghost is not None:
                    screen.blit(ghost, (rect.x + 8, rect.y + 8))
                if rect.collidepoint(mouse) and self.pending_destroy_item is None:
                    self._slot_label(screen, rect, label)

        # ---- the bags, under the backpack they make bigger. Always the SUBJECT's own, even when the grid above is showing
        # the player's things for gearing a companion.
        for slot_key, label in BAG_SLOT_LAYOUT:
            rect = self.slot_rects[slot_key]
            item = subject.equipment.get_equipped(slot_key)
            self._draw_slot(screen, rect, item, "leather", rect.collidepoint(mouse))
            if item is None:
                ghost = kit.gear("bag", rect.width - 14, 90)
                if ghost is not None:
                    screen.blit(ghost, (rect.x + 7, rect.y + 7))
            else:
                self.renderer.draw_text_shadow(screen, f"+{item.bag_capacity}", (rect.x + 5, rect.bottom - 18), self.renderer.bold(12), color=CREAM)

        # ---- the backpack: whose it is (never ambiguous when gearing a companion), and how full
        used, capacity = len(bag.inventory), bag.inventory_capacity
        x = INV_START_X + 4 * (BAG_SLOT_SIZE + BAG_SLOT_GAP) + 8
        whose = "Backpack" if bag is subject else f"{bag.name}'s Backpack"
        count = f"{used}/{capacity}"
        cw = self.renderer.bold(15).size(count)[0]
        whose = self.renderer.truncate(whose, self.discard_button.x - x - cw - 24, font_size=15)
        r = self.renderer.draw_text_shadow(screen, whose, (x, 628), self.renderer.bold(15), color=CREAM)
        self.renderer.draw_text_shadow(screen, count, (r.right + 8, 628), self.renderer.bold(15),
                                       color=(255, 150, 110) if used >= capacity else GILT)
        # THE PURSE (Kyle, 2 Nov: "we need to be able to see our copper, silver, and gold in our inventory"). It's the
        # party's, one shared pool, so it reads the same whoever's bag is open.
        from ui.coin_format import format_coins
        party = getattr(self.state_manager, "get_party", lambda: None)()
        purse = getattr(party, "copper", None)
        if purse is None:
            purse = getattr(self.state_manager.player, "copper", 0) or 0
        pic = kit.piece("purse", (24, 27))
        if pic is not None:
            screen.blit(pic, (x, 650))
        self.renderer.draw_text_shadow(screen, format_coins(purse), (x + 32, 654), self.renderer.bold(16), color=GILT)
        # Discard: red when it's armed, because the next click on the bag destroys something
        if not self.view_only:
            self.renderer.draw_button(screen, self.discard_button, "Click an item" if self.discard_mode else "Discard",
                                      color=(200, 60, 50) if self.discard_mode else None)

        # the gear sub-tabs, over the grid, each with how many it holds
        counts = {"all": len(bag.inventory)}
        for it in bag.inventory:
            k = gear_subtab(it)
            counts[k] = counts.get(k, 0) + 1
        self.gear_subtab_rects = kit.subtabs(self.renderer, screen, GEAR_SUBTABS, counts, self.gear_subtab, INV_START_X, GEAR_SUBTAB_Y)
        shown = self._shown_inventory(bag)
        # every place in the bag is a pocket, full or not: how much room is left is something to see
        step = INV_SLOT_SIZE + INV_SLOT_SPACING
        rows = getattr(self, "grid_rows_fit", 5)
        places = max(len(shown), capacity) if self.gear_subtab == "all" else len(shown)
        first = getattr(self, "grid_scroll", 0) * INV_GRID_COLS
        for n in range(first, min(places, first + rows * INV_GRID_COLS)):
            if n >= len(shown):
                row = n // INV_GRID_COLS - getattr(self, "grid_scroll", 0)
                kit.slot(screen, pygame.Rect(INV_START_X + (n % INV_GRID_COLS) * step, INV_START_Y + row * step, INV_SLOT_SIZE, INV_SLOT_SIZE),
                         "leather")
        self._draw_scroll_hint(screen, INV_START_X, INV_START_Y, INV_GRID_COLS * step, INV_BOTTOM)
        if not bag.inventory:
            self._say_over(screen, "No items yet. Creatures drop loot when you beat them.", BAG_PANEL)
        elif not shown:
            self._say_over(screen, "Nothing of this kind in your bags.", BAG_PANEL)
        from ui.gear_fit import arrow, under_card
        party = self.state_manager.get_party()
        for i, item in ((n, bag.inventory[j]) for n, j in enumerate(shown)):
            rect = self.inventory_rects[i]
            if rect.y < 0:
                continue
            drawn = self._draw_slot(screen, rect, item, "leather", rect.collidepoint(mouse))
            # a stack says how many; gear says its item level
            corner = (f"x{getattr(item, 'quantity', 1)}" if not getattr(item, "is_gear", True) else str(item.item_level))
            if not drawn:
                name = self.renderer.truncate(item.name, rect.width - 16, size="small")
                self.renderer.draw_text(screen, name, (rect.x + 8, rect.y + 8), size="small", color=item.get_rarity_color())
                if getattr(item, "starts_quest_id", None):
                    from ui.quest_mark import stamp
                    stamp(screen, rect)
            self.renderer.draw_text_shadow(screen, corner, (rect.x + 9, rect.bottom - 23), self.renderer.bold(12), color=CREAM)
            arrow(screen, rect, item, party)

        # ---- Stat comparison / detail panel (hover-based, simple version) ----
        mouse_pos = pygame.mouse.get_pos()
        hovered_item = self._get_hovered_item(mouse_pos, subject, bag)
        # Drawn at the END of this method, not here. It used to be drawn at this point, and
        # everything after it - the EFFECTIVE STATS block, the equip error, the Close button -
        # was then painted over the top, so hovering a piece of equipped gear gave a card with
        # the character's stats written through it. Kyle, 10 Nov: item cards must be opaque.

        # ---- what it all adds up to, at the foot of the stand. Healing Power has a place beside Spell Power (Kyle, 16 Nov
        # 2026: "effective stats without healingpower?")
        P, y = STAND_PANEL, STAND_PANEL.y + 568
        cells = (("STR", int(subject.effective_strength)), ("STA", int(subject.effective_stamina)), ("INT", int(subject.effective_intellect)),
                 ("SPI", int(subject.effective_spirit)), ("AGI", int(subject.effective_agility)), ("Armor", int(subject.armor)))
        wide = (P.width - 84) // len(cells)
        for i, (word, n) in enumerate(cells):
            cx = P.x + 42 + wide * i + wide // 2
            self.renderer.draw_text_shadow(screen, str(n), (cx, y + 4), self.renderer.bold(16), color=CREAM, center=True)
            self.renderer.draw_text_shadow(screen, word, (cx, y + 20), self.renderer._get_font(None, 11), color=GILT, center=True)
        line = (f"Attack Power {int(subject.attack_power)}     Spell Power {int(subject.spell_power)}     "
                f"Healing Power {int(getattr(subject, 'healing_power', 0) or 0)}")
        if self.equip_error:
            line = self.renderer.truncate(self.equip_error, P.width - 90, font_size=13)
        self.renderer.draw_text_shadow(screen, line, (P.centerx, y + 37), self.renderer._get_font(None, 13),
                                       color=(255, 150, 130) if self.equip_error else CREAM, center=True)

        drag = getattr(self, "_drag", None)
        if drag is not None and drag.get("moved"):
            # the slots it can go in light up, and the item rides the cursor
            for slot_key in subject.equipment.slot_options(drag["item"]):
                r = self.slot_rects.get(slot_key)
                if r is not None:
                    pygame.draw.rect(screen, (120, 210, 120), r, 2)
            dx, dy = drag["pos"]
            box = pygame.Rect(dx - 20, dy - 20, 40, 40)
            pygame.draw.rect(screen, (30, 30, 36), box)
            if not self._draw_item_icon(screen, drag["item"], box):
                pygame.draw.rect(screen, (150, 150, 160), box, 2)
            hovered_item = None

        if hovered_item and self.pending_destroy_item is None:
            in_bag = any(hovered_item is it for it in bag.inventory)
            worn_now = list(self._equipped_to_compare(hovered_item)) if in_bag else []
            # some cards (recipe scrolls, simple bag items) don't report their box; never read a stale or missing one
            # (Kyle's crash, 11 Dec 2026: "'InventoryScreen' object has no attribute 'last_tooltip_rect'")
            self.last_tooltip_rect = None
            self._draw_item_tooltip(screen, hovered_item, mouse_pos, show_sell_price=in_bag,
                                    compare_to=worn_now[:1])
            # WHAT IT WOULD REPLACE (Kyle, 23 Nov 2026: "when hovering over gear in backpack, it should also show
            # 'currently equiped'"): the worn item's card beside the bag item's, both rings or trinkets for a pair.
            # The hovered item's card stays last_tooltip_rect; the worn ones are last_compare_rects.
            self.last_compare_rects = []
            if in_bag:
                main, prev = self.last_tooltip_rect, None
                for worn in worn_now:
                    self._draw_item_tooltip(screen, worn, mouse_pos, heading="Currently Equipped",
                                            beside=main, below=prev)
                    prev = self.last_tooltip_rect
                    self.last_compare_rects.append(prev)
                self.last_tooltip_rect = main
                under_card(self.state_manager, screen, hovered_item, main, avoid=[c for c in self.last_compare_rects if c])      # and who it's for

        if self.pending_destroy_item is not None:
            self._render_destroy_confirmation(screen)

    def _render_consumables_tab(self, screen, subject):
        """Potions, elixirs, food and drink - the third of the Character's three
        bag lists, and until now the only one with no UI at all outside the
        Skills screen's hotbar-assignment list.

        Click to use (see _use_consumable). Active buff slots are printed along
        the top, because 'why did my food do nothing' is nearly always 'you
        already have a food buff' and can_use refusing silently was how that
        read as a broken item.
        """
        self._build_consumables_rects(len(self._shown_consumables(subject)))
        self._draw_scroll_hint(screen, MATERIALS_START_X, MATERIALS_GRID_Y, MATERIALS_GRID_COLS * (MATERIALS_SLOT_SIZE + MATERIALS_SLOT_SPACING), MATERIALS_BOTTOM)

        # What is already running, in the same place the materials tab puts the
        # profession line - these four slots are what can_use() checks against.
        active = []
        for label, slot in (("Guardian", "guardian_buff"), ("Battle", "battle_buff"),
                            ("Food", "food_buff"), ("Drink", "drink_buff"), ("Ammo", "ammo_buff"),
                            ("Oil", "oil_buff"),
                            ("Gadget", "gadget_buff")):
            entry = getattr(subject, slot, None)
            if entry:
                cons = entry[0] if isinstance(entry, (tuple, list)) else entry
                secs = entry[1] if isinstance(entry, (tuple, list)) and len(entry) > 1 else None
                name = getattr(cons, "name", str(cons))
                active.append(f"{label}: {name}" + (f" ({int(secs)}s)" if secs else ""))
        cd = getattr(subject, "consumable_cooldown", 0) or 0
        if cd > 0:
            _t = -(-cd // 1)
            active.append(f"Potion cooldown: {_t:.0f} turn{'s' if _t != 1 else ''}")
        self.renderer.draw_text(screen,
                                self.renderer.truncate("   ".join(active) if active else "No consumable buffs active.", WIDE_PANEL.width - 110),
                                (MATERIALS_START_X, 110), color=CREAM_DIM)

        # the sub-tabs, as on the materials tab: the open one gold, an empty kind dim
        everything = list(self._consumable_source(subject).consumables)
        counts = {"all": len(everything)}
        for c in everything:
            k = consumable_subtab(c)
            counts[k] = counts.get(k, 0) + 1
        self.consumable_subtab_rects = kit.subtabs(self.renderer, screen, [(t[0], t[1]) for t in CONSUMABLE_SUBTABS], counts, self.consumable_subtab, MATERIALS_START_X, MATERIAL_SUBTAB_Y)
        pool = self._shown_consumables(subject)
        if not everything:
            self._say_over(screen, "No consumables yet. Vendors sell food, drink and potions.", WIDE_PANEL)
        elif not pool:
            self._say_over(screen, "Nothing of this kind in your bags.", WIDE_PANEL)
        else:
            for i, cons in enumerate(pool):
                rect = self.consumables_rects[i]
                usable = cons.required_level <= subject.level and cons.can_use(subject)
                if rect.y < 0:
                    continue
                kit.slot(screen, rect, "leather", usable and rect.collidepoint(pygame.mouse.get_pos()))
                drawn = self._draw_consumable_icon(screen, cons, rect, size=rect.width - 24)
                if not usable:                           # greyed, rather than a thing that ignores clicks for no reason
                    veil = pygame.Surface((rect.width - 14, rect.height - 14), pygame.SRCALPHA)
                    veil.fill((24, 16, 12, 150))
                    screen.blit(veil, (rect.x + 7, rect.y + 7))
                if not drawn:
                    display_name = self.renderer.truncate(cons.name, rect.width - 8, size="small")
                    self.renderer.draw_text(screen, display_name, (rect.x + 4, rect.y + 4),
                                            size="small", color=COLOR_LIGHT_GRAY)

                self.renderer.draw_text_shadow(screen, f"x{cons.quantity}", (rect.x + 9, rect.bottom - 23), self.renderer.bold(12), color=CREAM)

        self.renderer.draw_text(screen, "Click a consumable to use it.",
                                (MATERIALS_START_X, 662), color=CREAM_DIM)

        # The gear tab draws this and then returns before reaching here, so the
        # message has to be repeated for this view or every refusal from
        # _use_consumable would be silent - which is the exact failure mode this
        # whole tab exists to fix.
        if self.equip_error:
            self.renderer.draw_text(screen, self.equip_error,
                                    (MATERIALS_START_X + 260, 662), color=GILT)

        mouse_pos = pygame.mouse.get_pos()
        for i, rect in enumerate(self.consumables_rects):
            pool = self._shown_consumables(subject)
            if rect.collidepoint(mouse_pos) and i < len(pool):
                self._draw_consumable_tooltip(screen, pool[i], mouse_pos, subject)
                break

    def _draw_consumable_icon(self, screen, consumable, rect, size=None):
        """Blit a consumable's icon via icon_ui_helper, the same route the
        Skills screen and the combat hotbar use for this exact object - so the
        bag can't disagree with the hotbar about what a potion looks like.
        Returns True if something was drawn."""
        if not self.icon_ui_helper:
            return False
        size = size or min(rect.width, rect.height) - 8
        try:
            surf = self.icon_ui_helper.get_item_icon_surface(
                {"name": consumable.name, "icon_id": getattr(consumable, "icon_id", None)},
                size=size)
        except Exception:
            return False
        if not surf:
            return False
        screen.blit(surf, (rect.x + (rect.width - size) // 2,
                           rect.y + (rect.height - size) // 2))
        return True

    def _draw_storied_use(self, screen, item, mouse_pos):
        """A Storied flask, horn or toy: the same card a Storied piece of gear has, with its charges."""
        r, white, grey = self.renderer, COLOR_WHITE, (168, 172, 190)
        lines = [(item.name, item.get_rarity_color(), True)] + [(t, (30, 255, 0), True) for t in card_tags(item)]
        lines.append((f"Item Level {item.item_level}  |  {item.rarity.capitalize()}", ITEM_LEVEL, False))
        lines += [(t, (30, 255, 0), False) for t in r.wrap_text(item.says(), 290)]
        if not item.toy:
            lines.append((f"{item.charges} of {item.most} charges", white if item.charges else (220, 70, 70), False))
            lines.append(("A rest at an inn fills it again.", grey, False))
        if item.required_level > 1:
            lines.append((f"Requires Level {item.required_level}", white, False))
        lines += [(t, (255, 209, 0), False) for t in r.wrap_text(f'"{item.flavor_text}"', 290)]
        from ui.coin_format import format_coins
        lines.append((f"Sell Price: {format_coins(int(item.sell_price))}", COLOR_GOLD, False))
        w = min(460, max(300, max((r.bold(15) if b else r.font_normal).size(t)[0] for t, _c, b in lines) + 22))
        h = 20 * len(lines) + 16
        rect = pygame.Rect(min(mouse_pos[0] + 16, SCREEN_WIDTH - w - 10), min(mouse_pos[1] + 16, SCREEN_HEIGHT - h - 10), w, h)
        kit.card(screen, rect, item.get_rarity_color())
        for i, (text, colour, bold) in enumerate(lines):
            at = (rect.x + 10, rect.y + 8 + 20 * i)
            if bold:
                r.draw_text_shadow(screen, text, (at[0], at[1] - 1), r.bold(15), color=colour)
            else:
                r.draw_text(screen, text, at, color=colour)
        self.last_tooltip_rect = rect

    def _draw_consumable_tooltip(self, screen, cons, mouse_pos, subject):
        """What it does, what it costs you, and why you can't use it right now.

        SAID ONCE (Kyle, 16 Nov 2026: "all potions seem to repeat themselves"). The card works out the effect line
        itself ("+5 Stamina for 30 minutes"), and most items' own descriptions say the same thing again, so a
        sentence of the description that repeats the effect is left off and only what it adds is kept ("Guardian
        buff, only one at a time"). The level is said once too, in red when you're under it."""
        if getattr(cons, "storied", None):
            self._draw_storied_use(screen, cons, mouse_pos)
            return
        import re
        BODY_W = 300
        lines = [cons.name]
        red = set()
        ctype = str(cons.consumable_type).replace("_", " ").title()
        lines.append(ctype)
        effect = []
        if cons.consumable_type in ("health_potion", "mana_potion"):
            bar = "health" if cons.consumable_type == "health_potion" else "mana"
            scaled = cons.restore_amount(subject.level)
            effect.append(f"Restores {scaled} {bar} instantly.")
        elif cons.consumable_type in ("meal", "drink"):
            bar = "health" if cons.consumable_type == "meal" else "mana"
            effect.append(f"Restores {cons.restore_amount()} {bar} over "
                          f"{_duration(cons.effect_duration)} while you sit still.")
        if cons.stat_bonuses:
            from entities.consumable import bonus_text, WELL_FED_SECONDS
            if cons.consumable_type in ("meal", "drink"):  # effect_duration is how long it takes to eat or drink
                word = "Well fed" if cons.consumable_type == "meal" else "Refreshed"
                effect.append(f"{word}: {bonus_text(cons.stat_bonuses)} for {_duration(WELL_FED_SECONDS)}")
            else:
                effect.append(bonus_text(cons.stat_bonuses)
                              + (f" for {_duration(cons.effect_duration)}" if cons.effect_duration else ""))
        lines.extend(effect)
        if cons.description:
            said = " ".join(effect).lower()
            keep = []
            for sentence in re.split(r"(?<=[.!?])\s+", cons.description.strip()):
                low = sentence.lower()
                numbers = re.findall(r"[+]?\d+", low)
                repeats = (effect and (low.startswith(("grants", "restores", "+"))
                                       or (numbers and all(n.lstrip("+") in said for n in numbers))))
                if sentence and not repeats:
                    keep.append(sentence)
            if keep:
                lines.extend(self.renderer.wrap_text(" ".join(keep), BODY_W, size="small"))
        if (cons.required_level or 0) > 1:
            if cons.required_level > subject.level:
                red.add(len(lines))
            lines.append(f"Requires level {cons.required_level}")
        lines.append(f"Sell price: {format_coins(cons.sell_price)}")
        if cons.required_level <= subject.level and not cons.can_use(subject):
            red.add(len(lines))
            lines.append("Cannot be used right now.")
        padding = 8
        line_height = 20
        font = self.renderer._get_font(size="small")
        width = max(220, max(font.size(line)[0] for line in lines) + padding * 2)
        height = padding * 2 + line_height * len(lines)
        x = min(mouse_pos[0] + 16, SCREEN_WIDTH - width - 10)
        y = min(mouse_pos[1] + 16, SCREEN_HEIGHT - height - 10)
        rect = pygame.Rect(x, y, width, height)
        self.renderer.draw_rect(screen, rect, (20, 20, 24))
        self.renderer.draw_rect(screen, rect, COLOR_GOLD, fill=False)
        for i, line in enumerate(lines):
            color = COLOR_GOLD if i == 0 else (225, 90, 90) if i in red else COLOR_LIGHT_GRAY
            self.renderer.draw_text(screen, line, (x + padding, y + padding + i * line_height),
                                    size="small", color=color)

    #: the top row's plates: the open tab gold, everything else the same light grey on dark
    def _draw_top_tab(self, screen, rect, label, on):
        """One of the three leather tabs on the satchel. The open one's a little taller and bright."""
        r = rect if on else pygame.Rect(rect.x, rect.y + 5, rect.w, rect.h)
        kit.tab(screen, r, "leather", on)
        hot = rect.collidepoint(pygame.mouse.get_pos())
        self.renderer.draw_text_shadow(screen, label, (r.centerx, r.y + 28), self.renderer.bold(15),
                                       color=(255, 244, 214) if on else CREAM if hot else CREAM_DIM, center=True)

    def _draw_slot(self, screen, rect, item, look, hot=False):
        """A pocket and what's in it. -> True when its picture was drawn."""
        kit.slot(screen, rect, look, hot)
        if item is None:
            return False
        inner = round(rect.width * .78)
        drawn = self._draw_item_icon(screen, item, rect, size=inner)
        kit.rarity_edge(screen, rect, item.get_rarity_color())
        return drawn

    def _slot_label(self, screen, rect, text):
        font = self.renderer.bold(13)
        w = font.size(text)[0] + 22
        x = rect.right + 6 if rect.centerx < STAND_PANEL.centerx else rect.x - 6 - w
        r = pygame.Rect(x, rect.centery - 13, w, 26)
        kit.button(screen, r, "paper_btn")
        self.renderer.draw_text(screen, text, (r.centerx, r.y + 4), font_size=13, color=(60, 38, 22), center=True)

    def _say_over(self, screen, text, panel):
        f = self.renderer._get_font(None, 16)
        w, h = f.size(text)
        plate = pygame.Rect(0, 0, w + 36, h + 18)
        plate.center = (panel.centerx, panel.centery - 30)
        kit.plate(screen, plate, (22, 26, 46), (150, 122, 62), 1)            # on a plate, so the slots don't run through the words
        self.renderer.draw_text_shadow(screen, text, (panel.centerx, panel.centery - 30), f, color=CREAM, center=True)

    def _render_materials_tab(self, screen, subject):
        """Materials grid + profession skill readout. Kept as its own
        method (rather than inlined in render()) since it's a fully
        separate view, same reasoning _render_destroy_confirmation is
        broken out below - render() dispatches to one or the other, it
        doesn't interleave them."""
        shown = self._shown_materials(subject)
        self._build_materials_rects(len(shown))
        self._draw_scroll_hint(screen, MATERIALS_START_X, MATERIALS_GRID_Y, MATERIALS_GRID_COLS * (MATERIALS_SLOT_SIZE + MATERIALS_SLOT_SPACING), MATERIALS_BOTTOM)

        # Profession skill line, so gaining skill from gathering shows here as well as in the professions panel.
        # Small type and cut to the screen: with every trade learned it ran under the Close button.
        skills = subject.profession_skills or {}
        skill_parts = [f"{_trade_label(prof)}: {level}" for prof, level in skills.items()]
        skill_line = "  ".join(skill_parts) if skill_parts else "No gathering professions learned yet."
        skill_line = self.renderer.truncate(skill_line, WIDE_PANEL.width - 110, size="small")
        self.renderer.draw_text(screen, skill_line, (MATERIALS_START_X, 112), size="small", color=CREAM_DIM)

        # the subtabs: the open one gold, an empty one dim, each with how many stacks it holds
        counts = {"all": len(subject.materials or [])}
        for m in subject.materials or []:
            k = material_subtab(m)
            counts[k] = counts.get(k, 0) + 1
        self.material_subtab_rects = kit.subtabs(self.renderer, screen, [(t[0], t[1]) for t in MATERIAL_SUBTABS], counts, self.material_subtab, MATERIALS_START_X, MATERIAL_SUBTAB_Y)

        if not subject.materials:
            self._say_over(screen, "No materials yet. Gather herbs and ore out in the world.", WIDE_PANEL)
            return
        if not shown:
            self._say_over(screen, "Nothing of this kind in your bags.", WIDE_PANEL)
            return

        for i, material in enumerate(shown):
            rect = self.materials_rects[i]
            if rect.y < 0:
                continue
            from entities.material import _rarity_of
            kit.slot(screen, rect, "leather", rect.collidepoint(pygame.mouse.get_pos()))
            icon_drawn = self._draw_material_icon(screen, material, rect, size=rect.width - 24)
            if _rarity_of(getattr(material, "material_id", None)):
                kit.rarity_edge(screen, rect, material.get_rarity_color())
            if not icon_drawn:
                display_name = self.renderer.truncate(material.name, rect.width - 8, size="small")
                self.renderer.draw_text(screen, display_name, (rect.x + 4, rect.y + 4),
                                        size="small", color=COLOR_LIGHT_GRAY)

            self.renderer.draw_text_shadow(screen, f"x{material.quantity}", (rect.x + 9, rect.bottom - 23), self.renderer.bold(12), color=CREAM)

        # Hover tooltip - name, profession/tier, flavor text. Reuses the
        # same mouse-position pattern as the gear tab's item tooltip, just
        # against materials_rects/subject.materials instead of
        # inventory_rects/bag.inventory.
        mouse_pos = pygame.mouse.get_pos()
        for i, rect in enumerate(self.materials_rects):
            if rect.collidepoint(mouse_pos) and i < len(shown):
                self._draw_material_tooltip(screen, shown[i], mouse_pos)
                break

    def _draw_material_tooltip(self, screen, material, mouse_pos):
        """Small hover tooltip for a material - name, profession/tier,
        flavor text, sell price. Deliberately simpler than
        _draw_item_tooltip (no stat comparison - materials have no
        stats), same "just enough info to know what you're looking at"
        scope as the rest of Phase 1."""
        # WRAP THE DESCRIPTION, DON'T GUESS AT IT. Kyle, 2026-10-31: "words are
        # running off." The box used to be sized as `max line length * 7px` with
        # nothing ever wrapped, so a one-word name set a 220px box and then a
        # full sentence of flavour text was drawn straight through its right
        # edge ("Vendor trash. Worth a few coppers to any merchant."). The body
        # is drawn at size="small", so it is wrapped at size="small" too - see
        # the note on Renderer.wrap_text about measuring the font you draw with.
        BODY_W = 300
        lines = [
            material.name,
            # What it is FOR, and nothing about "tiers". Kyle, 10 Nov: the card "dont need to
            # advertise its 'mid-tier'".
            _trade_label(material.profession),
        ]
        if material.description:
            lines.extend(self.renderer.wrap_text(material.description, BODY_W, size="small"))
        # WHERE IT COMES FROM (crafting backlog B8): gathered where, made by whom, sold by whom.
        # Never a hidden zone or seller (world/material_sources.py).
        source_rows = set()
        try:
            from world.material_sources import lines as _source_lines
            for text in _source_lines(getattr(material, "material_id", None)):
                for wrapped in self.renderer.wrap_text(text, BODY_W, size="small"):
                    source_rows.add(len(lines))
                    lines.append(wrapped)
        except Exception:
            pass
        lines.append(f"Sell price: {format_coins(material.sell_price)}")

        padding = 8
        line_height = 20
        font = self.renderer._get_font(size="small")
        width = max(220, max(font.size(line)[0] for line in lines) + padding * 2)
        height = padding * 2 + line_height * len(lines)
        x = min(mouse_pos[0] + 16, SCREEN_WIDTH - width - 10)
        y = min(mouse_pos[1] + 16, SCREEN_HEIGHT - height - 10)
        rect = pygame.Rect(x, y, width, height)

        self.renderer.draw_rect(screen, rect, (20, 20, 24))
        self.renderer.draw_rect(screen, rect, COLOR_GOLD, fill=False)
        for i, line in enumerate(lines):
            if i == 0:
                # a blue or purple scroll shows its quality (tools/faction_enchants.py); everything else stays gold
                from entities.material import _rarity_of
                color = material.get_rarity_color() if _rarity_of(getattr(material, "material_id", None)) \
                    else COLOR_GOLD
            else:
                color = (140, 210, 150) if i in source_rows else COLOR_LIGHT_GRAY
            self.renderer.draw_text(screen, line, (x + padding, y + padding + i * line_height),
                                    size="small", color=color)

    def _render_destroy_confirmation(self, screen):
        """Modal Yes/No confirmation before actually removing an item -
        destruction is permanent (no undo, no vendor sell-back for a
        quest item), so this always gets an explicit confirm step rather
        than destroying on the first click."""
        item = self.pending_destroy_item
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        box_w, box_h = 420, 200
        box = pygame.Rect((SCREEN_WIDTH - box_w) // 2, (SCREEN_HEIGHT - box_h) // 2 - 20, box_w, box_h)
        if not kit.panel(screen, box.inflate(76, 76), "satchel"):
            self.renderer.draw_rect(screen, box, (25, 25, 30))

        self.renderer.draw_text(screen, "Destroy Item?", (box.x + 20, box.y + 16),
                                color=COLOR_GOLD, size="large")
        qty_note = f" (x{item.quantity})" if getattr(item, "quantity", 1) > 1 else ""
        self.renderer.draw_text(screen, f"{item.name}{qty_note}", (box.x + 20, box.y + 60),
                                color=item.get_rarity_color())
        self.renderer.draw_text(screen, "This cannot be undone.", (box.x + 20, box.y + 90),
                                color=(200, 140, 140), size="small")

        # Quest items ARE destroyable, per Kyle, but silently letting one go
        # can stall a quest the player is carrying - so the warning is shown
        # rather than the action being blocked. Covers both a turn-in
        # objective (quest_id) and a drop that would have STARTED a quest
        # (starts_quest_id), which is the one that cannot be re-offered from
        # the bag once it is gone.
        if getattr(item, "starts_quest_id", None):
            self.renderer.draw_text(screen, "This item would start a quest.",
                                    (box.x + 20, box.y + 112), color=COLOR_GOLD, size="small")
        elif getattr(item, "quest_id", None) or getattr(item, "category", None) == "quest":
            self.renderer.draw_text(screen, "It's a quest item, so you may need to find another.",
                                    (box.x + 20, box.y + 112), color=COLOR_GOLD, size="small")

        self.renderer.draw_button(screen, self.destroy_yes_button, "Destroy", color=(200, 60, 50))
        self.renderer.draw_button(screen, self.destroy_no_button, "Cancel")

    def _get_hovered_item(self, mouse_pos, subject, bag=None):
        bag = bag or self._bag_source(subject)
        for slot_key, rect in self.slot_rects.items():
            if rect.collidepoint(mouse_pos):
                return subject.equipment.get_equipped(slot_key)
        shown = self._shown_inventory(bag) if self.active_tab == "gear" else list(range(len(bag.inventory)))
        for i, rect in enumerate(self.inventory_rects):
            if rect.collidepoint(mouse_pos) and i < len(shown):
                return bag.inventory[shown[i]]
        return None

    def _draw_recipe_scroll_tooltip(self, screen, item, mouse_pos):
        """WoW-style recipe scroll tooltip. Kyle, 10 Nov: "patterns should show what they
        craft, what is needed to learn them... what level they are."

        Name, then the profession and skill it needs and where this character stands against
        that, then WHAT IT MAKES (slot, type, rarity, item level - the stats are rolled when it
        is crafted, so they cannot be promised here) and the materials one craft takes. No
        "Item Level" for the scroll itself: that number was a proxy derived from the skill.
        """
        subject = self._get_subject()
        recipe_id = item.recipe_id
        profession = item.recipe_profession or ""
        try:
            from world.recipe_manager import get_recipe_info
            _, recipe_data = get_recipe_info(recipe_id)
        except Exception:
            recipe_data = None
        recipe_data = recipe_data or {}
        skill_req = recipe_data.get("skill_required", 0)

        rarity_color = getattr(item, "get_rarity_color", lambda: COLOR_WHITE)()
        GREY, RED, GREEN, BLUE, GOLD = (170, 170, 170), (220, 70, 70), (120, 220, 140), (130, 180, 220), (200, 200, 140)
        box_w = 320
        body_w = box_w - 16
        lines = [(t, rarity_color) for t in self.renderer.wrap_text(item.name, body_w)]

        # the trade and skill, what it makes and what that does, the materials (ui/recipe_tooltip.py, shared with
        # the vendor's shelf so the two cards can't drift apart)
        from ui.recipe_tooltip import recipe_lines
        for text, colour in recipe_lines(item, subject, party=self.state_manager.get_party()):
            wrapped = self.renderer.wrap_text(text, body_w) if text else [""]
            lines.extend((t, colour) for t in wrapped)
        if subject is not None and not subject.knows_recipe(recipe_id) and profession \
                and subject.knows_profession(profession) and subject.profession_skills.get(profession, 0) >= skill_req:
            lines.append(("Click to learn.", GREEN))

        box_h = 20 * len(lines) + 16
        x = min(mouse_pos[0] + 16, SCREEN_WIDTH - box_w - 10)
        y = min(mouse_pos[1] + 16, SCREEN_HEIGHT - box_h - 10)
        box_rect = pygame.Rect(x, y, box_w, box_h)
        pygame.draw.rect(screen, (15, 15, 25), box_rect)
        pygame.draw.rect(screen, rarity_color, box_rect, 1)
        for i, (text, color) in enumerate(lines):
            self.renderer.draw_text(screen, text, (x + 8, y + 8 + i * 20), color=color)

    @staticmethod
    def _material_name(mat_id):
        """A material's display name, never its id - 'Bronze Bar', not 'bar_bronze'."""
        try:
            from world.gathering_manager import get_gathering_node_manager
            m = get_gathering_node_manager().make_material_instance(mat_id)
            if m is not None and getattr(m, "name", None):
                return m.name
        except Exception:
            pass
        return str(mat_id).replace("_", " ").title()

    def _equipped_to_compare(self, item):
        """What the subject is wearing where this bag item would go: the one item in its slot, or both rings or both
        trinkets for a paired slot. Empty for anything that isn't gear or has nothing worn there."""
        from ui.compare_cards import worn_where
        return worn_where(self._get_subject(), item)

    def _draw_item_tooltip(self, screen, item, mouse_pos, show_sell_price=False, heading=None, beside=None,
                           below=None, compare_to=None):
        """The item's card at the mouse. With beside (a card already drawn), it goes next to that card instead,
        and heading is a grey line above the name: "Currently Equipped" (Kyle, 23 Nov 2026)."""
        if not getattr(item, "is_gear", True):
            if getattr(item, "collection_id", None):
                from ui.collection_tooltip import collection_lines
                box_w = 300
                lines = []
                for text, colour in collection_lines(item):
                    lines.extend((t, colour) for t in (self.renderer.wrap_text(text, box_w - 16) if text else [""]))
                box_h = 20 * len(lines) + 16
                x = min(mouse_pos[0] + 16, SCREEN_WIDTH - box_w - 10)
                y = min(mouse_pos[1] + 16, SCREEN_HEIGHT - box_h - 10)
                box_rect = pygame.Rect(x, y, box_w, box_h)
                pygame.draw.rect(screen, (15, 15, 25), box_rect)
                pygame.draw.rect(screen, lines[0][1] if lines else (120, 110, 70), box_rect, 1)
                for i, (text, color) in enumerate(lines):
                    self.renderer.draw_text(screen, text, (x + 8, y + 8 + i * 20), color=color)
                self.last_tooltip_rect = box_rect
                return
            # Recipe scrolls get a richer tooltip showing profession, skill gate, and state.
            if getattr(item, "recipe_id", None):
                self._draw_recipe_scroll_tooltip(screen, item, mouse_pos)
                return
            # QuestItem (or any future non-equippable bag object) - a
            # much simpler tooltip, since none of the gear-specific
            # fields below (item_level, rarity, armor_type, weapon
            # damage, primary/secondary stats) exist on these objects.
            # Kyle, 2026-10-31: "words are running off." The box is a FIXED
            # 260px and the description was appended as one unbroken line, so
            # every loot item whose flavour text is a sentence rather than a
            # phrase - which is most vendor trash - drew straight out through
            # the right-hand border. Wrapped at the same size it is drawn in
            # (normal, the draw_text default below), against the box's real
            # inner width, so the box and the text can't disagree.
            box_w = 260
            body_w = box_w - 16
            name_lines = self.renderer.wrap_text(item.name, body_w)
            lines = list(name_lines)
            if getattr(item, "description", ""):
                lines.extend(self.renderer.wrap_text(item.description, body_w))
            if getattr(item, "quantity", 1) > 1:
                lines.append(f"Quantity: {item.quantity}")
            # WHAT A VENDOR GIVES, as on gear (Kyle, 23 Nov 2026: "vendor trash should show what it sells for like
            # other items do"): each, and for the stack when there's more than one.
            sell_line = ""
            price = int(getattr(item, "sell_price", 0) or 0)
            if show_sell_price and price > 0 and getattr(item, "is_sellable", True):
                from ui.coin_format import format_coins
                qty = int(getattr(item, "quantity", 1) or 1)
                sell_line = f"Sell Price: {format_coins(price)}" + (
                    f" each ({format_coins(price * qty)} for {qty})" if qty > 1 else "")
                if self.renderer.font_normal.size(sell_line)[0] > body_w:
                    box_w = min(460, self.renderer.font_normal.size(sell_line)[0] + 22)
            box_h = 20 * (len(lines) + (1 if sell_line else 0)) + 16
            x = min(mouse_pos[0] + 16, SCREEN_WIDTH - box_w - 10)
            y = min(mouse_pos[1] + 16, SCREEN_HEIGHT - box_h - 10)
            box_rect = pygame.Rect(x, y, box_w, box_h)
            pygame.draw.rect(screen, (20, 20, 25), box_rect)
            pygame.draw.rect(screen, (120, 110, 70), box_rect, 1)
            for i, line in enumerate(lines):
                # The NAME may now occupy more than one line, so the white
                # colour follows the name block rather than just line 0.
                color = COLOR_WHITE if i < len(name_lines) else (170, 170, 170)
                self.renderer.draw_text(screen, line, (x + 8, y + 8 + i * 20), color=color)
            if sell_line:
                self.renderer.draw_text(screen, sell_line, (x + 8, y + 8 + len(lines) * 20), color=COLOR_GOLD)
            self.last_tooltip_rect = box_rect
            return

        # Upgrade-kit state rides on this line as a badge rather than in the
        # item's name - Kyle, 2026-10-26: an upgraded Iron Sword is still
        # called "Iron Sword", with the Refined/Superior state shown on the
        # card. upgrade_tag() returns None for anything never upgraded, so
        # unupgraded and non-crafted gear reads exactly as it did before.
        from world.upgrade_manager import upgrade_tag
        tag = upgrade_tag(item)
        header = f"Item Level {item.item_level}  |  {item.rarity.capitalize()}"
        if tag:
            header += f"  |  {tag}"
        lines = [item.name, header]
        # STORIED, under its name, and what its next chapter asks at the foot (world/storied.py)
        from world import storied as _storied
        _mark, _next = _storied.card_lines(item)
        story_lines = {}
        if getattr(item, "class_weapon", None):
            _next = [("Right-click it to change its form or make it stronger.", "class")]
        from world.joined_weapons import card_line as _join_line
        if _join_line(item):
            _next = [(_join_line(item), "class")]
        # what kind of thing it is, bold and green under the name, as WoW's cards do (Kyle, 24 Dec 2026: "Make the heroic Tag or the storied tag bold and green")
        tag_lines = card_tags(item)
        lines[1:1] = tag_lines
        from ui.item_kind import item_kind
        kind = item_kind(item)                           # "Leather Chest", "Two-Hand Axe"
        if kind:
            lines.append(kind)
        # ARMOR IS SHOWN FOR ANYTHING THAT HAS IT, not only things with an
        # armor_type. Kyle, 2 Nov: "also shields need armor." They have it -
        # all 95 hand-authored shields carry an armor_value, the Dun Garok
        # Gate-Shield included - but a shield is weapon_type "shield" with NO
        # armor_type, so this line was gated behind a field shields do not
        # have and the number never reached the screen.
        #
        # The vendor and quest-reward tooltips both already test armor_value
        # directly and showed it correctly. This was the one place out of
        # three doing it the other way.
        # Bag capacity, same as the vendor tooltip. It is the only thing that
        # distinguishes one bag from another, and the grid badge ("+10") is
        # easy to miss and does not say what it counts.
        if getattr(item, "bag_capacity", 0):
            lines.append(f"{item.bag_capacity} Slot Bag")
        if item.armor_value:
            lines.append(f"Armor: {item.armor_value}")
        if item.weapon_damage_max > 0:
            # A fitted attachment's bonus is already baked into these numbers
            # (attachment_manager.attach adds it at fit time), so it is named
            # on the damage line rather than listed as a separate modifier -
            # otherwise it would read as if it applied twice.
            from world.attachment_manager import attachment_label
            fitted = attachment_label(item)
            from combat.weapon_damage import card_damage
            _lo, _hi = card_damage(item)
            dmg = f"Damage: {_lo} - {_hi}"
            lines.append(f"{dmg}   ({fitted})" if fitted else dmg)
            from combat.weapon_damage import speed_lines
            lines.extend(speed_lines(item))         # weapon speed (Kyle, 8 Dec 2026)
        if item.block_value > 0:
            lines.append(f"Block Value: {item.block_value}")
        for stat, value in item.primary_stats.items():
            lines.append(f"+{value} {stat.replace('_', ' ').title()}")
        from entities.power_scale import item_stat_line
        for stat, value in item.secondary_stats.items():
            lines.append(item_stat_line(stat, value))
        # SOCKETS (world/jewelcrafting.py): each socket in its colour, the gem in it, and the
        # bonus, lit when every gem fits.
        # A gem's line is drawn in the gem's own colour (Kyle, 14 Nov: "a +9 str would be red").
        from world.jewelcrafting import tooltip_lines as _socket_lines, line_colour
        socket_colors = {}
        socket_list = list(getattr(item, "sockets", []))
        for i, (text, kind) in enumerate(_socket_lines(item)):
            colour = line_colour(kind, socket_list[i] if i < len(socket_list) else None)
            # the card widens to fit a long gem line (below); it only wraps past the widest card,
            # so a two-stat gem reads on one line and never runs out of the box
            for wrapped in self.renderer.wrap_text(text, 460 - 22):
                socket_colors[len(lines)] = colour
                lines.append(wrapped)
        # WHAT THE ITEM DOES, in WoW's green "Equip:" line. A trinket that procs and does not
        # say so is indistinguishable from one that is broken - Kyle, 10 Nov: trinkets "do
        # stuff". Wrapped against the box's real inner width so a sentence cannot run off.
        green_lines = set()
        # THE ENCHANTMENT (world/enchanting.py), green as in WoW: "Enchanted: +8 Strength", and a
        # proc enchantment's line saying what it does
        from world.enchanting import tooltip_lines as _enchant_lines
        for text in _enchant_lines(item, self._get_subject()):
            for wrapped in self.renderer.wrap_text(text, 300 - 20):
                green_lines.add(len(lines))
                lines.append(wrapped)
        proc = getattr(item, "proc", None)
        if proc and proc.get("describe"):
            from combat.proc_text import describe as _proc_text
            _subj = self._get_subject()
            for wrapped in self.renderer.wrap_text(
                    f"Equip: {_proc_text(proc, getattr(_subj, 'level', None), _subj)}", 300 - 20):
                green_lines.add(len(lines))
                lines.append(wrapped)
        # AN ON-USE: what the button does (its own text already opens with "Use:").
        use = getattr(item, "use", None)
        if use and use.get("describe"):
            text = use["describe"] if use["describe"].startswith("Use:") else f"Use: {use['describe']}"
            for wrapped in self.renderer.wrap_text(text, 300 - 20):
                green_lines.add(len(lines))
                lines.append(wrapped)
        # THE SET IT BELONGS TO: every piece (the ones worn lit), then each bonus (the ones
        # earned lit). Counted against whoever the card is being read for.
        set_colors = {}
        if getattr(item, "set_id", None):
            from world.gear_sets import tooltip_lines
            palette = {"title": (255, 209, 0), "have": (255, 255, 160), "missing": (128, 128, 128),
                       "active": (30, 255, 0), "inactive": (128, 128, 128)}
            if getattr(item, "raid_tier", None):          # a coloured card swallows a dim grey (Kyle, 26 Dec 2026)
                palette["missing"] = palette["inactive"] = (186, 188, 202)
            block = tooltip_lines(item, self._get_subject())
            if block:
                lines.append("")
            for text, kind in block:
                for wrapped in self.renderer.wrap_text(text, 300 - 20):
                    set_colors[len(lines)] = palette[kind]
                    lines.append(wrapped)
        if item.required_level > 1:
            lines.append(f"Requires Level {item.required_level}")
        from world.rep_items import requirement_text as _rep_text
        if _rep_text(item):
            lines.append(_rep_text(item))
        # THE FLAVOUR LINE, in quotes and WoW's gold, as the last thing about the item itself (Kyle, 15 Nov
        # 2026: "I want NICE flavor text on each epic sold"). Every authored item carries one and the gear card
        # never drew it. Rare and better only: a green's line is a name tag, an epic's is the point.
        flavour_lines = set()
        _flav = (getattr(item, "flavor_text", "") or "").strip()
        if _flav and (_mark or item.rarity in ("rare", "epic", "legendary")):
            for wrapped in self.renderer.wrap_text(f'"{_flav}"', 300 - 20):
                flavour_lines.add(len(lines))
                lines.append(wrapped)

        for text, _kind in _next:
            for wrapped in self.renderer.wrap_text(text, 300 - 20):
                story_lines[len(lines)] = (150, 164, 196)
                lines.append(wrapped)

        # IF YOU EQUIP THIS (Kyle, 8 Dec 2026: "fix it up so it looks professional"): what changes against what's worn,
        # gains in green and losses in red, the way WoW's comparison reads. Only on a bag item with something to replace.
        delta_colors = {}
        if compare_to:
            deltas = _stat_deltas(item, compare_to)
            if deltas:
                lines.append("")
                delta_colors[len(lines)] = (150, 150, 160)
                lines.append("If you equip this:")
                for text, gain in deltas:
                    delta_colors[len(lines)] = (30, 255, 0) if gain else (230, 70, 60)
                    lines.append(text)

        # Equip eligibility. Without this an item a class can't wear looked
        # completely normal in the tooltip and clicking it simply did nothing,
        # which reads as a broken UI rather than a rule. Checked against the
        # subject so a Priest companion is told plate is off-limits.
        player = self._get_subject()
        warning_lines = []
        if player:
            from entities.proficiency import can_equip, is_suboptimal
            allowed, reason = can_equip(player, item)
            if not allowed:
                warning_lines.append(("blocked", reason))
            elif is_suboptimal(player, item):
                warning_lines.append(
                    ("warn", f"Below your armor class ({item.armor_type.capitalize()})"))
        lines.extend(text for _kind, text in warning_lines)

        # WHAT A VENDOR GIVES FOR IT, at the foot of the card, as coins. Kyle confirmed this
        # one on 10 Nov. Only on things in the bags: not on what you are wearing, and no line at
        # all for something that cannot be sold.
        sell_line = ""
        price = int(getattr(item, "sell_price", 0) or 0)
        if show_sell_price and price > 0 and getattr(item, "is_sellable", True):
            from ui.coin_format import format_coins
            sell_line = f"Sell Price: {format_coins(price)}"

        # The card grows to its widest line (up to a limit) instead of letting a long line run out
        # through the border. Kyle, 14 Nov: "Ensure text is in the box."
        widest = max([self.renderer.font_normal.size(t)[0] for t in lines + [sell_line, heading] if t] + [self.renderer.bold(15).size(item.name)[0]])
        tier = getattr(item, "raid_tier", None)
        inset = 8 if tier else 0                         # a harder raid's frame is thicker, so what's written stands further in
        box_w = min(460, max(300, widest + 22) + 2 * inset)
        box_h = 20 * (len(lines) + (1 if sell_line else 0) + (1 if heading else 0)) + 16 + 2 * inset
        if below is not None:
            # a second ring or trinket: under the first compared card
            x = below.left
            y = max(10, min(below.bottom + 6, SCREEN_HEIGHT - box_h - 10))
        elif beside is not None:
            # next to the card it's compared with: to its right, or its left when the right runs off the screen
            x = beside.right + 6
            if x + box_w > SCREEN_WIDTH - 10:
                x = beside.left - box_w - 6
            x = max(10, x)
            y = max(10, min(beside.top, SCREEN_HEIGHT - box_h - 10))
        else:
            x = min(mouse_pos[0] + 16, SCREEN_WIDTH - box_w - 10)
            y = min(mouse_pos[1] + 16, SCREEN_HEIGHT - box_h - 10)
        rect = pygame.Rect(x, y, box_w, box_h)

        if tier:                                         # from a harder raid: its own finish (ui/tier_card.py)
            from ui import tier_card
            tier_card.frame(screen, rect, tier)
            if flavour_lines:                            # its own line gets a clean place to be read
                n = min(flavour_lines) + (1 if heading else 0)
                tier_card.quiet(screen, pygame.Rect(rect.x + inset + 3, y + 6 + inset + 20 * n, rect.w - 2 * inset - 6, 20 * len(flavour_lines) + 2))
        else:
            kit.card(screen, rect, item.get_rarity_color())

        x, ty = x + inset, y + 8 + inset
        if heading:
            self.renderer.draw_text(screen, heading, (x + 10, ty), color=(150, 150, 160))
            ty += 20
        first_warning = len(lines) - len(warning_lines)
        for i, line in enumerate(lines):
            if i == 0:
                color = item.get_rarity_color()
            elif i in green_lines:
                color = (30, 255, 0)
            elif i in set_colors:
                color = set_colors[i]
            elif i in socket_colors:
                color = socket_colors[i]
            elif i in flavour_lines:
                color = (255, 209, 0)
            elif i in story_lines:
                color = story_lines[i]
            elif i in delta_colors:
                color = delta_colors[i]
            elif i >= first_warning:
                kind = warning_lines[i - first_warning][0]
                color = (220, 70, 70) if kind == "blocked" else (220, 180, 70)
            else:
                color = ITEM_LEVEL if line == header else COLOR_WHITE
            if tier and i == 0:
                tier_card.title(screen, self.renderer.bold(16), line, (x + 10, ty - 4), tier)
            elif tier and i == 1:
                tier_card.ribbon(screen, self.renderer.bold(13), rect, ty - 1, tier)
            elif 0 < i <= len(tag_lines):
                self.renderer.draw_text_shadow(screen, line, (x + 10, ty - 1), self.renderer.bold(15), color=_storied.hue((item.storied or {}).get("chapter", 1)) or (30, 255, 0) if getattr(item, "storied", None) else (30, 255, 0))
            elif i == 0:
                self.renderer.draw_text_shadow(screen, line, (x + 10, ty - 1), self.renderer.bold(15), color=color)
            else:
                if tier:
                    self.renderer.draw_text(screen, line, (x + 11, ty + 1), color=(6, 5, 12))
                self.renderer.draw_text(screen, line, (x + 10, ty), color=color)
            ty += 20
        if sell_line:
            self.renderer.draw_text(screen, sell_line, (x + 10, ty), color=COLOR_GOLD)
        self.last_tooltip_rect = rect



def _item_totals(item):
    out = {}
    for group in ("primary_stats", "secondary_stats"):
        for k, v in (getattr(item, group, None) or {}).items():
            if isinstance(v, (int, float)) and v:
                out[k] = out.get(k, 0) + v
    for g in getattr(item, "sockets", []) or []:
        for k, v in (getattr(g, "stats", None) or (g.get("stats") if isinstance(g, dict) else {}) or {}).items():
            if isinstance(v, (int, float)):
                out[k] = out.get(k, 0) + v
    if getattr(item, "armor_value", 0):
        out["armor"] = out.get("armor", 0) + item.armor_value
    if (getattr(item, "weapon_damage_max", 0) or 0) > 0:
        from combat.weapon_damage import card_damage, speed_of
        lo, hi = card_damage(item)
        s = speed_of(item)
        if s:
            out["_dps"] = round((lo + hi) / 2.0 / s, 1)
    return out


def _stat_deltas(item, worn):
    """[(text, gain)] for what equipping `item` in place of `worn` (a list, the first is replaced) changes."""
    from entities.power_scale import item_stat_line
    new = _item_totals(item)
    old = _item_totals(worn[0]) if worn else {}
    out = []
    order = ["_dps", "armor", "strength", "agility", "stamina", "intellect", "spirit"]
    keys = sorted(set(new) | set(old), key=lambda k: (order.index(k) if k in order else len(order), k))
    for k in keys:
        d = round(new.get(k, 0) - old.get(k, 0), 1)
        if not d:
            continue
        if k == "_dps":
            text = f"{d:+.1f} Damage per Second"
        elif k == "armor":
            text = f"{int(d):+d} Armor"
        else:
            v = int(d) if float(d).is_integer() else d
            text = item_stat_line(k, abs(v))
            text = ("+" if d > 0 else "-") + text[1:]
        out.append((text, d > 0))
    return out
