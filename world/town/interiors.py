"""Inside your town's buildings (Kyle, 12 Dec 2026: "build inside of buildings? We can have inns, taverns, shops as
standard structure inside. Free control or player building inside their house", then "Bigger building bigger space.
Free build for our homes").

GOING IN AND OUT. Walk up into a finished building's door (from its doorstep, the tile just below the middle of its
base) and you're inside. Walk out through the doorway in the front wall and you're back on the doorstep. Each
interior is its own small map (zone name ZONE_PREFIX + uid), built from the town's state when you go in.

THE ROOM. One room per building, sized by the building (SIZE_OF): a cottage is small, a large house is roomy, and the
inn, the town hall and the manor are big. The room is baked as one picture (floor and walls) and laid under everything
like the town's ground, from Kyle's interior art (claude/town_interiors_art_prompts.md):
  * the FLOOR is one seamless texture from IF1, chosen by the building's style or trade (FLOOR_OF);
  * the WALLS are the style's kit from IW1 or IW2 (WALLS_OF): the back wall's face two tiles tall along the top, with a
    window every few lengths, the side walls' tops down each side, and the front wall with its doorway in the middle.

WHAT'S IN IT.
  * Your own homes (the manor, and any home nobody lives in) are FREE BUILD (Kyle): press Z inside and place any
    furniture you like (ui/town_interior_build.py). What you place is saved in the town's state (state.interiors).
  * A settler's home comes furnished in its own style (IP6's bed, table, chair, wardrobe, hearth and rug).
  * The inn, the crafting halls and the civic buildings come laid out with their trade's furniture (LAYOUTS), and
    they're decoratable on top (design 3: "public interiors decoratable").

Furniture costs town goods by piece (COST), the way a carpenter's work would. Kyle hasn't priced it, so this is my
call and easy to change.
"""
import hashlib
from pathlib import Path

from world.town.state import get_town

ROOT = Path(__file__).resolve().parents[2]
ART_WALLS = "assets/tiles/frontier_town/interiors"
ART_PROPS = "assets/props/interiors"
CACHE = ROOT / "data" / "saves" / "town_cache"
ZONE_PREFIX = "Frontier Claim: inside "
#: pixels per tile in the baked room picture (it's drawn at the game's tile size, so this is detail, not scale)
PX = 64
VERSION = 3

#: which buildings have an inside
ENTERABLE = {"home", "house", "cabin", "manor", "inn", "first_tent",
             "alchemist_lab", "tailor_loft", "tannery", "carpenter", "engineer_shop", "jeweller", "enchanter_tower",
             "rune_yard", "cookhouse", "smokehouse", "hunting_lodge", "smithy", "bakery", "brewery", "workshop",
             "town_hall", "barracks", "bathhouse", "shrine", "schoolhouse", "healer_house", "warehouse", "strongroom",
             "um_hall", "seam_tower"}
#: (floor tiles wide, floor tiles deep): bigger building, bigger room
SIZE_OF = {"first_tent": (7, 5), "cabin": (9, 6), "house": (13, 8), "manor": (22, 14), "inn": (18, 12),
           "town_hall": (20, 13), "barracks": (16, 10), "warehouse": (16, 10), "bathhouse": (14, 10),
           "strongroom": (10, 7), "shrine": (10, 8), "um_hall": (16, 11), "seam_tower": (10, 9),
           "enchanter_tower": (10, 9), "schoolhouse": (13, 9), "healer_house": (12, 9)}
HOME_SIZES = {1: (9, 6), 2: (12, 8), 3: (14, 9), 4: (17, 11)}
HALL_SIZE = (12, 9)

STYLE_WALLS = {"timber": "timber", "stone": "stone", "adobe": "adobe", "stilted": "stilted", "frost": "frost",
               "frost_hewn": "frost", "orcish_troll": "orcish", "orcish": "orcish", "elven": "elven",
               "unmapped": "unmapped"}
STYLE_FLOOR = {"timber": "floor_pine", "stone": "floor_flagstone", "adobe": "floor_terracotta",
               "stilted": "floor_bamboo", "frost": "floor_frost", "orcish": "floor_painted", "elven": "floor_elven",
               "unmapped": "floor_seam"}
#: a trade's own walls or floor, over its style's
WALLS_OF = {"inn": "tavern", "town_hall": "hall", "strongroom": "hall", "shrine": "shrine", "healer_house": "shop",
            "schoolhouse": "shop", "warehouse": "timber"}
FLOOR_OF = {"inn": "floor_inn", "town_hall": "floor_hall_marble", "strongroom": "floor_bank",
            "shrine": "floor_shrine", "cookhouse": "floor_hearthstone", "bakery": "floor_hearthstone",
            "smithy": "floor_flagstone", "brewery": "floor_tavern", "manor": "floor_parquet",
            "hunting_lodge": "floor_split_log", "tannery": "floor_straw", "healer_house": "floor_shop",
            "schoolhouse": "floor_oak", "bathhouse": "floor_slate", "barracks": "floor_weathered",
            "warehouse": "floor_weathered"}

# ---------------------------------------------------------------------- furniture
#: prop id -> (name, height in tiles, solid share of its base, tab). Rugs are flat and never solid.
_P = {}


def _add(tab, rows):
    for pid, name, h, solid in rows:
        _P[pid] = (name, h, solid, tab)


_add("Beds", [("ip_bed_single", "Single Bed", 1.7, 0.7), ("ip_bed_double", "Double Bed", 1.9, 0.7),
              ("ip_bed_canopy", "Canopy Bed", 3.0, 0.6), ("ip_bed_bunk", "Bunk Beds", 2.6, 0.6),
              ("ip_bed_fur", "Fur Bed", 1.6, 0.7), ("ip_hammock", "Hammock", 1.8, 0.4),
              ("ip_guest_bed", "Guest Bed", 1.7, 0.7), ("ip_cot", "Healer's Cot", 1.5, 0.7)])
_add("Tables and seats", [("ip_table_round", "Round Table", 1.3, 0.6), ("ip_table_dining", "Dining Table", 1.9, 0.7),
                          ("ip_table_kitchen", "Kitchen Table", 1.4, 0.6), ("ip_chair", "Chair", 1.5, 0.4),
                          ("ip_armchair", "Armchair", 1.5, 0.6), ("ip_settee", "Settee", 1.4, 0.6),
                          ("ip_stool", "Stool", 1.0, 0.5), ("ip_bench", "Bench", 1.0, 0.6),
                          ("ip_desk", "Writing Desk", 1.6, 0.6), ("ip_rocking_chair", "Rocking Chair", 1.5, 0.5),
                          ("ip_footstool", "Footstool", 0.8, 0.5), ("ip_tea_table", "Tea Table", 1.2, 0.5),
                          ("ip_chess_table", "Game Table", 1.3, 0.6), ("ip_reading_nook", "Window Seat", 1.5, 0.6),
                          ("ip_school_desk", "School Desk", 1.3, 0.6), ("ip_barber_chair", "Barber's Chair", 1.8, 0.5)])
_add("Storage", [("ip_wardrobe", "Wardrobe", 2.4, 0.4), ("ip_drawers", "Chest of Drawers", 1.6, 0.5),
                 ("ip_chest", "Storage Chest", 1.0, 0.7), ("ip_nightstand", "Nightstand", 1.2, 0.5),
                 ("ip_bookcase", "Bookcase", 2.4, 0.4), ("ip_pantry", "Pantry Shelf", 2.2, 0.4),
                 ("ip_dresser", "Kitchen Dresser", 2.4, 0.4), ("ip_bank_chest", "Bank Chest", 1.2, 0.7),
                 ("ip_wardrobe_grand", "Grand Wardrobe", 2.7, 0.4), ("ip_jar_shelf", "Shelf of Jars", 1.2, 0.5),
                 ("ip_crates", "Stacked Crates", 1.6, 0.6), ("ip_chest_small", "Small Chest", 0.9, 0.7),
                 ("ip_trunk", "Traveller's Trunk", 1.1, 0.7), ("ip_barrel_stack", "Stacked Barrels", 1.6, 0.6),
                 ("ip_crates_sacks", "Crates and Sacks", 1.6, 0.6), ("ip_arrow_barrel", "Barrel of Arrows", 1.5, 0.5)])
_add("Hearths and kitchen", [("ip_fireplace", "Fireplace", 2.4, 0.5), ("ip_cook_hearth", "Cooking Hearth", 2.4, 0.5),
                             ("ip_great_hearth", "Great Hearth", 3.0, 0.5), ("ip_washstand", "Washstand", 1.5, 0.5),
                             ("ip_bathtub", "Bathtub", 1.4, 0.7), ("ip_brazier", "Brazier", 1.3, 0.6)])
_add("Rugs", [("ip_rug_round", "Round Rug", 1.6, 0.0), ("ip_rug_long", "Long Rug", 1.6, 0.0),
              ("ip_pelt_rug", "Wolf Pelt Rug", 1.8, 0.0)])
_add("Lights and plants", [("ip_plant", "Potted Plant", 1.6, 0.5), ("ip_candelabra", "Candelabra", 2.0, 0.3),
                           ("ip_sconce_stand", "Candle Stand", 1.4, 0.3), ("ip_hanging_plant", "Hanging Plant", 1.8, 0.3),
                           ("ip_vase", "Flower Vase", 1.5, 0.4), ("ip_crystal_lamp", "Crystal Lamp", 1.5, 0.4),
                           ("ip_window_box", "Window Box", 0.9, 0.6), ("ip_lantern_post", "Lantern Post", 2.4, 0.3),
                           ("ip_chandelier", "Wheel Chandelier", 1.5, 0.3)])
_add("Trophies and art", [("ip_dragon_skull", "Dragon Skull", 1.9, 0.6), ("ip_weapon_mount", "Crossed Weapons", 1.5, 0.3),
                          ("ip_armour_display", "Armour Display", 2.2, 0.4), ("ip_trophy_cabinet", "Trophy Cabinet", 2.0, 0.4),
                          ("ip_mounted_fish", "Mounted Fish", 1.1, 0.3), ("ip_boar_head", "Mounted Boar", 1.4, 0.3),
                          ("ip_antlers", "Mounted Antlers", 1.4, 0.3), ("ip_painting", "Painting", 1.9, 0.4),
                          ("ip_statue", "Statue", 2.2, 0.4), ("ip_globe", "Globe", 1.7, 0.4),
                          ("ip_tapestry", "Tapestry", 2.4, 0.3), ("ip_shard_case", "Shard Case", 1.4, 0.6),
                          ("ip_music_box", "Music Box", 1.3, 0.4), ("ip_pet_basket", "Pet Basket", 0.9, 0.6),
                          ("ip_coat_rack", "Coat Rack", 2.0, 0.3), ("ip_lute_stand", "Lute and Drum", 1.6, 0.5)])
_add("Tavern", [("ip_bar_left", "Bar, Left End", 1.5, 0.7), ("ip_bar_mid", "Bar", 1.5, 0.7),
                ("ip_bar_right", "Bar, Right End", 1.5, 0.7), ("ip_back_bar", "Back Bar", 2.4, 0.4),
                ("ip_keg_rack", "Keg Rack", 1.9, 0.6), ("ip_tap", "Tap Stand", 1.5, 0.5),
                ("ip_tavern_table", "Tavern Table", 1.3, 0.6), ("ip_bar_stool", "Bar Stool", 1.3, 0.4),
                ("ip_trestle", "Trestle Table", 1.5, 0.7), ("ip_booth", "Corner Booth", 2.0, 0.7),
                ("ip_card_table", "Card Table", 1.4, 0.6), ("ip_dice_barrel", "Dice Barrel", 1.3, 0.6),
                ("ip_bard_stage", "Bard's Stage", 1.8, 0.0), ("ip_notice_board", "Notice Board", 2.0, 0.4),
                ("ip_inn_desk", "Innkeeper's Desk", 1.8, 0.6), ("ip_guest_wash", "Guest Washstand", 1.5, 0.5),
                ("ip_stairs_up", "Stairs Up", 2.6, 0.7), ("ip_stairs_down", "Cellar Steps", 1.4, 0.7),
                ("ip_spittoon", "Spittoon and Mop", 1.2, 0.4)])
_add("Shop", [("ip_shop_counter", "Shop Counter", 1.5, 0.7), ("ip_display_case", "Display Case", 1.4, 0.7),
              ("ip_goods_shelf", "Goods Shelf", 2.4, 0.4), ("ip_goods_barrel", "Barrels of Goods", 1.4, 0.6),
              ("ip_grain_sacks", "Grain Sacks", 1.4, 0.6), ("ip_spice_table", "Spice Table", 1.3, 0.6),
              ("ip_weapon_rack", "Weapon Rack", 1.8, 0.4), ("ip_armour_stand", "Armour Stand", 2.2, 0.4),
              ("ip_shield_wall", "Shield Rack", 2.0, 0.4), ("ip_tailor_dummy", "Tailor's Dummy", 2.0, 0.4),
              ("ip_cloth_bolts", "Cloth Bolts", 1.8, 0.5), ("ip_sewing_table", "Sewing Table", 1.3, 0.6),
              ("ip_potion_shelf", "Potion Shelf", 2.0, 0.4), ("ip_herb_rack", "Herb Drying Rack", 1.6, 0.4),
              ("ip_apothecary", "Apothecary Counter", 1.5, 0.6), ("ip_book_stall", "Book Stall", 1.4, 0.6),
              ("ip_map_table", "Map Table", 1.4, 0.6), ("ip_mail_wall", "Mail Pigeonholes", 1.9, 0.4),
              ("ip_teller", "Teller's Counter", 1.9, 0.6), ("ip_vault_door", "Vault Door", 2.6, 0.4),
              ("ip_strongbox", "Strongbox", 1.0, 0.7), ("ip_gold_table", "Counting Table", 1.4, 0.6),
              ("ip_ledger", "Ledger Lectern", 1.8, 0.5), ("ip_deposit_chest", "Deposit Chest", 1.2, 0.7),
              ("ip_feed_trough", "Feed Trough", 1.0, 0.7), ("ip_saddle_stand", "Saddle Stand", 1.6, 0.5),
              ("ip_healer_cabinet", "Healer's Cabinet", 2.2, 0.4)])
_add("Crafting", [("ip_forge", "Forge", 2.2, 0.6), ("ip_anvil", "Anvil", 1.3, 0.6),
                  ("ip_grindstone", "Grindstone", 1.4, 0.6), ("ip_alchemy_table", "Alchemy Table", 1.7, 0.6),
                  ("ip_cauldron", "Cauldron", 1.6, 0.6), ("ip_herb_press", "Herb Press", 1.7, 0.5),
                  ("ip_loom", "Loom", 1.8, 0.6), ("ip_spinning_wheel", "Spinning Wheel", 1.6, 0.5),
                  ("ip_tanning_frame", "Tanning Frame", 1.8, 0.4), ("ip_leather_bench", "Leather Bench", 1.4, 0.6),
                  ("ip_carpenter_bench", "Carpenter's Bench", 1.5, 0.6), ("ip_lathe", "Lathe", 1.6, 0.6),
                  ("ip_engineer_bench", "Engineer's Bench", 1.6, 0.6), ("ip_contraption", "Contraption", 1.8, 0.6),
                  ("ip_jeweller_bench", "Jeweller's Bench", 1.5, 0.6), ("ip_gem_display", "Gem Tray", 1.2, 0.6),
                  ("ip_enchant_table", "Enchanting Table", 1.6, 0.6), ("ip_enchant_crystal", "Enchanter's Crystal", 1.9, 0.4),
                  ("ip_rune_altar", "Rune Altar", 1.4, 0.7), ("ip_rune_stones", "Rune Stones", 1.6, 0.6),
                  ("ip_cook_range", "Cooking Range", 1.7, 0.6), ("ip_butcher_block", "Butcher's Block", 1.7, 0.5),
                  ("ip_smoke_rack", "Smoking Rack", 1.9, 0.5), ("ip_fishing_gear", "Fishing Gear", 2.0, 0.3),
                  ("ip_skinning_table", "Skinning Table", 1.4, 0.6), ("ip_pelt_rack", "Pelt Rack", 2.0, 0.4),
                  ("ip_ore_cart", "Ore Cart", 1.3, 0.7), ("ip_smelter", "Smelter", 2.0, 0.6),
                  ("ip_woodpile", "Woodpile", 1.4, 0.6), ("ip_potting_bench", "Potting Bench", 1.5, 0.6)])
_STYLE_NAMES = {"adobe": "Adobe", "stilted": "Stilted", "frost": "Frost-hewn", "orcish": "Orcish", "elven": "Elven"}
for _s, _sn in _STYLE_NAMES.items():
    _add(f"{_sn} style", [(f"ip_{_s}_bed", f"{_sn} Bed", 1.9, 0.7), (f"ip_{_s}_table", f"{_sn} Table", 1.4, 0.6),
                          (f"ip_{_s}_chair", f"{_sn} Chair", 1.6, 0.4), (f"ip_{_s}_wardrobe", f"{_sn} Wardrobe", 2.4, 0.4),
                          (f"ip_{_s}_hearth", f"{_sn} Hearth", 2.3, 0.5), (f"ip_{_s}_rug", f"{_sn} Rug", 1.4, 0.0)])

#: the first tab is for walls (WALL_TOOL), the rest are furniture
WALL_TOOL = "wall"
TABS = ["Walls"]
for _v in _P.values():
    if _v[3] not in TABS:
        TABS.append(_v[3])


def props():
    return _P


def prop(pid):
    return _P.get(pid)


def sprite(pid):
    return f"{ART_PROPS}/{pid}.png"


def cost(pid):
    """Town goods for one piece: timber for wood, cloth for beds and rugs, iron for hearths and the forge."""
    name, h, solid, tab = _P[pid]
    n = 2 if h <= 1.3 else 4 if h <= 2.0 else 8
    if tab in ("Rugs", "Beds"):
        return {"town_cloth": max(1, n // 2), "town_timber": n // 2}
    if tab in ("Hearths and kitchen", "Crafting") or pid.endswith("_hearth"):
        return {"town_stone": n, "town_iron": max(1, n // 4)}
    return {"town_timber": n}


# ---------------------------------------------------------------------- which room
def enterable(rec):
    from world.town.catalog import get as item, kind_of
    from world.town.works import status
    it = item(rec["item"]) or {}
    return kind_of(rec["item"]) in ENTERABLE and status(rec) == "done" and rec["item"] != "floating_shrine" \
        and bool(it)


def room_size(rec):
    from world.town.catalog import get as item, kind_of
    k = kind_of(rec["item"])
    if k == "home":
        return HOME_SIZES.get(int((item(rec["item"]) or {}).get("size", 1)), HOME_SIZES[1])
    return SIZE_OF.get(k, HALL_SIZE)


def looks(rec):
    """(wall style, floor) for a building."""
    from world.town.catalog import get as item, kind_of
    it = item(rec["item"]) or {}
    k = kind_of(rec["item"])
    style = STYLE_WALLS.get(it.get("style") or "timber", "timber")
    walls = WALLS_OF.get(k, style)
    if k == "inn" and style in ("elven", "unmapped", "orcish"):
        walls = style                      # a style's own inn keeps its own walls
    return walls, FLOOR_OF.get(k, STYLE_FLOOR.get(style, "floor_pine"))


def is_free_build(rec, state=None):
    """Your own homes are free build: the manor, and a home nobody lives in. A settler furnishes their own."""
    from world.town.catalog import kind_of
    t = state or get_town()
    k = kind_of(rec["item"])
    if k == "manor":
        return True
    if k in ("home", "house", "cabin"):
        lived = {s["home"] for s in t.settlers.values()} | {f["home"] for f in t.folk}
        return rec["uid"] not in lived
    return False


def zone_name(uid, floor=0):
    return f"{ZONE_PREFIX}{uid}" + (f"/{floor + 1}" if floor else "")


def uid_of_zone(name):
    return _parse(name)[0]


def floor_of_zone(name):
    return _parse(name)[1]


def _parse(name):
    if not name or not str(name).startswith(ZONE_PREFIX):
        return None, 0
    rest = str(name)[len(ZONE_PREFIX):]
    uid, _, fl = rest.partition("/")
    try:
        return int(uid), (int(fl) - 1 if fl else 0)
    except ValueError:
        return None, 0


# ---------------------------------------------------------------------- upstairs
#: buildings with an upper floor (Kyle: "So for the inn does it have two floors? I see stairs"): the inn's guest
#: rooms, the manor, and the two-storey and large homes. The stairs stand in the same place on both floors.
STAIRS_AT = (0.94, 0.3)


def floors(rec):
    from world.town.catalog import get as item, kind_of
    k = kind_of(rec["item"])
    if k in ("inn", "manor", "town_hall"):
        return 2
    if k == "home" and int((item(rec["item"]) or {}).get("size", 1)) >= 3:
        return 2
    if k == "house":
        return 2
    return 1


def stairs(rec, floor=0):
    """The fixed stairs piece on this floor, or None: up from the ground floor, the opening down from upstairs."""
    if floors(rec) < 2:
        return None
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    x = x0 + int(round(STAIRS_AT[0] * (fw - 1)))
    y = y0 + int(round(STAIRS_AT[1] * (fh - 1)))
    return {"id": 0, "prop": "ip_stairs_up" if floor == 0 else "ip_stairs_down", "x": x, "y": y, "fixed": True}


def stairs_tile(rec, floor=0):
    """Step on this tile to take the stairs: just in front of the stairs piece."""
    st = stairs(rec, floor)
    return None if st is None else (st["x"] - 1, st["y"] + 1)


def stairs_arrival(rec, floor=0):
    st = stairs_tile(rec, floor)
    return None if st is None else (st[0] - 1, st[1])


NAME_MAX = 32


def rename(rec, name):
    """Give a building you can go into its own name (Kyle: "let players name the buildings they can enter"). An
    empty name goes back to the default."""
    name = " ".join(str(name or "").split())[:NAME_MAX]
    if name:
        rec["name"] = name
    else:
        rec.pop("name", None)


def title_of(zone):
    """The banner over a room: the name you gave the building, else "The Timber Inn", "Your Manor", or a settler's
    home by their name. Upstairs says so."""
    uid = uid_of_zone(zone)
    if uid is None:
        return None
    rec = rec_of(uid)
    if rec is None:
        return None
    up = ", upstairs" if floor_of_zone(zone) else ""
    if rec.get("name"):
        return rec["name"] + up
    return _default_title(rec) + up


def _default_title(rec):
    from world.town.catalog import get as item
    import re as _re
    name = _re.sub(r"\s*\(.*?\)", "", (item(rec["item"]) or {}).get("name", "Building")).strip()
    t = get_town()
    uid = rec["uid"]
    owner = next((rid for rid, s in t.settlers.items() if s["home"] == uid), None)
    if owner is not None:
        try:
            from world.bond_manager import get_bond_manager
            return f"{get_bond_manager().name_of(owner).split()[0]}'s {name}"
        except Exception:          # noqa: BLE001
            pass
    if is_free_build(rec, t):
        return f"Your {name}"
    return f"The {name}"


# ---------------------------------------------------------------------- the map
#: the room on its map: side walls one tile, back wall two tiles tall, front wall one tile, and a margin of dark
MARGIN = 2
MIN_W, MIN_H = 27, 21


def frame(rec):
    """(map width, map height, floor x0, floor y0, floor w, floor h, door x0, door width) for a building's room."""
    fw, fh = room_size(rec)
    # at least the view's size (25 by 19 tiles), so the camera can keep a small room in the middle of the screen
    mx = max(MARGIN, (MIN_W - fw - 2 + 1) // 2)
    my = max(MARGIN, (MIN_H - fh - 3 + 1) // 2)
    W = fw + 2 + 2 * mx
    H = fh + 3 + 2 * my
    x0, y0 = mx + 1, my + 2
    dw = 2
    dx = x0 + fw // 2 - 1
    return W, H, x0, y0, fw, fh, dx, dw


def build(rec, state=None, floor=0):
    """The room's Tilemap: the baked picture underneath, walls solid, the doorway the way out (or the stairs, upstairs),
    and its furniture."""
    from world.tilemap import Tilemap
    t = state or get_town()
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    from world.town.catalog import get as item
    tm = Tilemap(zone_name(rec["uid"], floor), W, H,
                 f"Inside your {(item(rec['item']) or {}).get('name', 'building').lower()}.")
    tm.floor = floor
    tm.region = ""
    tm.is_cave = False
    tm.is_player_town = False
    tm.is_town_interior = True
    tm.interior_uid = rec["uid"]
    for y in range(H):
        for x in range(W):
            tm.base_layer[y][x] = "stone"
            tm.collision_layer[y][x] = "landmark"
    for y in range(y0, y0 + fh):
        for x in range(x0, x0 + fw):
            tm.collision_layer[y][x] = None
    tm.exit_tiles = set() if floor else {(x, y0 + fh) for x in range(dx, dx + dw)}
    for (x, y) in tm.exit_tiles:
        tm.collision_layer[y][x] = None
    tm.arrival = (dx, y0 + fh - 1) if not floor else stairs_arrival(rec, floor)
    tm.stairs_tile = stairs_tile(rec, floor)
    tm.add_ground_chunk(str(bake(rec, floor)), 0, 0, W, H)
    for p in furniture(rec, t, floor):
        _place(tm, p)
    _place_walls(tm, rec, t, floor)
    if tm.stairs_tile:
        tm.collision_layer[tm.stairs_tile[1]][tm.stairs_tile[0]] = None
    return tm


def _place(tm, p):
    info = prop(p["prop"])
    if not info:
        return
    ax, ay, w, h = prop_box(p)
    key = sprite(p["prop"]) + ("#mirror" if p.get("mirror") else "")
    tm.add_landmark(key, ax, ay, w, h, solid=False)
    tm.landmarks[-1]["interior_piece"] = p.get("id")
    for (x, y) in prop_base(p):
        if 0 <= x < tm.width and 0 <= y < tm.height:
            tm.collision_layer[y][x] = "landmark"


def prop_box(p):
    """(anchor x, anchor y, w, h): x, y is the bottom-centre tile of the piece."""
    from world.town.town_map import footprint
    name, h, solid, tab = _P[p["prop"]]
    w, hh = footprint(sprite(p["prop"]), h)
    return p["x"] - w // 2, p["y"] - hh + 1, w, hh


def prop_base(p):
    name, h, solid, tab = _P[p["prop"]]
    if solid <= 0:
        return []
    ax, ay, w, hh = prop_box(p)
    rows = max(1, round(hh * solid))
    by = ay + hh - 1
    return [(x, y) for y in range(by - rows + 1, by + 1) for x in range(ax, ax + w)]


#: upstairs floors: softer than the hall below (an inn's guest rooms are carpeted, a stone house's bedrooms boarded)
UPSTAIRS_FLOOR = {"floor_inn": "floor_carpet_red", "floor_flagstone": "floor_oak", "floor_hall_marble": "floor_carpet_green",
                  "floor_parquet": "floor_carpet_blue", "floor_terracotta": "floor_adobe_tile"}


# ---------------------------------------------------------------------- the baked room
def bake(rec, level=0):
    """The room's floor and walls as one picture, cached by what's in it. Upstairs has no door in its front wall."""
    walls, floor = looks(rec)
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    if level:
        dw = 0
        floor = UPSTAIRS_FLOOR.get(floor, floor)
    sig = hashlib.sha1(repr((VERSION, walls, floor, W, H, fw, fh, dx, dw)).encode()).hexdigest()[:20]
    out = CACHE / f"room_{sig}.png"
    if out.exists():
        return out
    from PIL import Image
    CACHE.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGBA", (W * PX, H * PX), (14, 12, 12, 255))
    # the floor: one seamless texture, a little over three tiles to a repeat
    tex = Image.open(ROOT / ART_WALLS / f"{floor}.png").convert("RGBA").resize((PX * 3, PX * 3))
    fx0, fy0 = x0 * PX, (y0 - 0) * PX
    for yy in range(fy0, (y0 + fh) * PX, tex.height):
        for xx in range(fx0, (x0 + fw) * PX, tex.width):
            img.alpha_composite(tex.crop((0, 0, min(tex.width, (x0 + fw) * PX - xx),
                                          min(tex.height, (y0 + fh) * PX - yy))), (xx, yy))

    def piece(name):
        return Image.open(ROOT / ART_WALLS / f"wall_{walls}_{name}.png").convert("RGBA")

    # the back wall: its face two tiles tall, from the left side wall to the right, a window every third length
    seg_w = 2 * PX
    back, window, beam = piece("back"), piece("window"), piece("beam")
    n = 0
    for xx in range((x0 - 1) * PX, (x0 + fw + 1) * PX, seg_w):
        src = window if n % 3 == 1 else (beam if n % 3 == 2 and fw > 10 else back)
        img.alpha_composite(src.resize((seg_w, 2 * PX)), (xx, (y0 - 2) * PX))
        n += 1
    # the side walls' tops, down both sides from the back wall to the front
    side = piece("side")
    sw = int(PX * 0.7)
    side_r = side.resize((sw, PX))
    for yy in range((y0 - 2) * PX, (y0 + fh + 1) * PX, PX):
        img.alpha_composite(side_r, ((x0 - 1) * PX + (PX - sw), yy))
        img.alpha_composite(side_r, ((x0 + fw) * PX, yy))
    # the front wall with its doorway in the middle
    front = piece("front").resize((seg_w, PX))
    fy = (y0 + fh) * PX
    for xx in range((x0 - 1) * PX, (x0 + fw + 1) * PX, seg_w):
        if dw and xx + seg_w > dx * PX and xx < (dx + dw) * PX:
            continue
        img.alpha_composite(front.crop((0, 0, min(seg_w, (x0 + fw + 1) * PX - xx), PX)), (xx, fy))
    if dw:
        door = piece("door").resize((dw * PX, int(PX * 1.4)))
        img.alpha_composite(door, (dx * PX, fy - int(PX * 0.4)))
    img.save(out)
    return out


# ---------------------------------------------------------------------- what's inside
def room_key(rec, floor=0):
    return str(rec["uid"]) + (f"/{floor + 1}" if floor else "")


def furniture(rec, state=None, floor=0):
    """Every piece on this floor: the fixed stairs, then what you've placed, or what the room comes with."""
    t = state or get_town()
    st = stairs(rec, floor)
    fixed = [st] if st else []
    placed = t.interiors.get(room_key(rec, floor))
    if placed is not None:
        return fixed + list(placed)
    if is_free_build(rec, t):
        return fixed
    return fixed + layout(rec, floor)


def layout(rec, floor=0):
    """The furniture a room comes with, by its trade (or its style, for a settler's home)."""
    from world.town.catalog import kind_of, get as item
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    k = kind_of(rec["item"])
    style = STYLE_WALLS.get((item(rec["item"]) or {}).get("style") or "timber", "timber")
    if floor:
        pieces = UPSTAIRS.get(k, UPSTAIRS_HOME)
    else:
        pieces = LAYOUTS.get(k) or HOME_LAYOUT
    out = []
    for i, (pid, fx, fy) in enumerate(pieces):
        if pid.startswith("ip_STYLE_"):
            pid = (f"ip_{style}_" + pid[len("ip_STYLE_"):]) if style in _STYLE_NAMES else \
                {"bed": "ip_bed_double", "table": "ip_table_round", "chair": "ip_chair", "wardrobe": "ip_wardrobe",
                 "hearth": "ip_fireplace", "rug": "ip_rug_round"}[pid[len("ip_STYLE_"):]]
        x = x0 + int(round(fx * (fw - 1)))
        y = y0 + int(round(fy * (fh - 1)))
        out.append({"id": i + 1, "prop": pid, "x": x, "y": y})
    return out


#: (prop, share across the floor 0..1, share down it 0..1), bottom-centre of each piece; the back row sits at 0.1
HOME_LAYOUT = [("ip_STYLE_hearth", 0.5, 0.12), ("ip_STYLE_bed", 0.15, 0.3), ("ip_STYLE_wardrobe", 0.88, 0.12),
               ("ip_STYLE_table", 0.62, 0.6), ("ip_STYLE_chair", 0.75, 0.6), ("ip_STYLE_rug", 0.4, 0.62),
               ("ip_chest", 0.12, 0.75)]
LAYOUTS = {
    "inn": [("ip_back_bar", 0.18, 0.1), ("ip_keg_rack", 0.33, 0.1), ("ip_great_hearth", 0.65, 0.12),
            ("ip_notice_board", 0.9, 0.12), ("ip_bar_left", 0.12, 0.35), ("ip_bar_mid", 0.24, 0.35),
            ("ip_bar_right", 0.36, 0.35), ("ip_bar_stool", 0.14, 0.48), ("ip_bar_stool", 0.26, 0.48),
            ("ip_bar_stool", 0.36, 0.48), ("ip_tavern_table", 0.58, 0.48), ("ip_tavern_table", 0.8, 0.5),
            ("ip_booth", 0.9, 0.8), ("ip_trestle", 0.55, 0.82), ("ip_bard_stage", 0.2, 0.82),
            ("ip_inn_desk", 0.72, 0.25), ("ip_chandelier", 0.5, 0.62),
            ("ip_dice_barrel", 0.34, 0.75), ("ip_coat_rack", 0.04, 0.92)],
    "manor": [],
    "town_hall": [("ip_tapestry", 0.25, 0.1), ("ip_tapestry", 0.75, 0.1), ("ip_statue", 0.5, 0.12),
                  ("ip_map_table", 0.5, 0.45), ("ip_chair", 0.4, 0.48), ("ip_chair", 0.6, 0.48),
                  ("ip_ledger", 0.15, 0.4), ("ip_bench", 0.2, 0.8), ("ip_bench", 0.8, 0.8),
                  ("ip_candelabra", 0.05, 0.15), ("ip_candelabra", 0.95, 0.15), ("ip_trophy_cabinet", 0.88, 0.4)],
    "strongroom": [("ip_vault_door", 0.5, 0.1), ("ip_teller", 0.5, 0.55), ("ip_deposit_chest", 0.15, 0.25),
                   ("ip_strongbox", 0.85, 0.25), ("ip_gold_table", 0.15, 0.8), ("ip_bank_chest", 0.85, 0.8)],
    "shrine": [("ip_statue", 0.5, 0.12), ("ip_candelabra", 0.3, 0.15), ("ip_candelabra", 0.7, 0.15),
               ("ip_vase", 0.2, 0.5), ("ip_vase", 0.8, 0.5), ("ip_bench", 0.5, 0.8)],
    "healer_house": [("ip_healer_cabinet", 0.2, 0.1), ("ip_herb_rack", 0.5, 0.1), ("ip_cot", 0.15, 0.55),
                     ("ip_cot", 0.15, 0.85), ("ip_apothecary", 0.7, 0.5), ("ip_washstand", 0.85, 0.12),
                     ("ip_chair", 0.7, 0.8)],
    "schoolhouse": [("ip_bookcase", 0.15, 0.1), ("ip_globe", 0.85, 0.15), ("ip_desk", 0.5, 0.25),
                    ("ip_school_desk", 0.3, 0.55), ("ip_school_desk", 0.5, 0.55), ("ip_school_desk", 0.7, 0.55),
                    ("ip_school_desk", 0.3, 0.85), ("ip_school_desk", 0.5, 0.85), ("ip_school_desk", 0.7, 0.85)],
    "barracks": [("ip_weapon_rack", 0.2, 0.1), ("ip_armour_stand", 0.4, 0.1), ("ip_shield_wall", 0.6, 0.1),
                 ("ip_bed_bunk", 0.1, 0.55), ("ip_bed_bunk", 0.1, 0.9), ("ip_bed_bunk", 0.9, 0.55),
                 ("ip_bed_bunk", 0.9, 0.9), ("ip_trestle", 0.5, 0.6), ("ip_arrow_barrel", 0.8, 0.12)],
    "warehouse": [("ip_crates", 0.1, 0.15), ("ip_barrel_stack", 0.3, 0.15), ("ip_crates_sacks", 0.55, 0.15),
                  ("ip_grain_sacks", 0.8, 0.15), ("ip_crates", 0.15, 0.7), ("ip_barrel_stack", 0.85, 0.7),
                  ("ip_goods_shelf", 0.5, 0.55)],
    "bathhouse": [("ip_bathtub", 0.25, 0.4), ("ip_bathtub", 0.5, 0.4), ("ip_bathtub", 0.75, 0.4),
                  ("ip_washstand", 0.1, 0.12), ("ip_brazier", 0.9, 0.15), ("ip_bench", 0.5, 0.85),
                  ("ip_plant", 0.05, 0.85)],
    "first_tent": [("ip_bed_fur", 0.2, 0.3), ("ip_chest_small", 0.8, 0.3), ("ip_brazier", 0.5, 0.8)],
}
#: upstairs: the inn's guest rooms, a hall's gallery, and a home's bedroom
UPSTAIRS = {
    "inn": [("ip_guest_bed", 0.08, 0.15), ("ip_guest_wash", 0.2, 0.12), ("ip_guest_bed", 0.32, 0.15),
            ("ip_guest_wash", 0.44, 0.12), ("ip_guest_bed", 0.56, 0.15), ("ip_guest_wash", 0.68, 0.12),
            ("ip_guest_bed", 0.1, 0.75), ("ip_trunk", 0.25, 0.8), ("ip_guest_bed", 0.4, 0.75),
            ("ip_trunk", 0.55, 0.8), ("ip_guest_bed", 0.7, 0.75), ("ip_plant", 0.85, 0.85),
            ("ip_sconce_stand", 0.8, 0.45)],
    "town_hall": [("ip_bookcase", 0.15, 0.1), ("ip_bookcase", 0.3, 0.1), ("ip_desk", 0.5, 0.4),
                  ("ip_armchair", 0.2, 0.7), ("ip_tea_table", 0.32, 0.72), ("ip_globe", 0.7, 0.75)],
    "manor": [],
}
UPSTAIRS_HOME = [("ip_STYLE_bed", 0.2, 0.25), ("ip_STYLE_wardrobe", 0.45, 0.12), ("ip_nightstand", 0.05, 0.25),
                 ("ip_STYLE_rug", 0.3, 0.65), ("ip_washstand", 0.7, 0.12), ("ip_chest", 0.15, 0.85)]
#: the crafting halls: their trade's stations along the back, a workbench and storage
_HALL = {"smithy": ["ip_forge", "ip_anvil", "ip_grindstone", "ip_smelter"],
         "alchemist_lab": ["ip_alchemy_table", "ip_cauldron", "ip_herb_press", "ip_potion_shelf"],
         "tailor_loft": ["ip_loom", "ip_spinning_wheel", "ip_sewing_table", "ip_cloth_bolts"],
         "tannery": ["ip_tanning_frame", "ip_leather_bench", "ip_pelt_rack", "ip_skinning_table"],
         "carpenter": ["ip_carpenter_bench", "ip_lathe", "ip_woodpile", "ip_crates"],
         "engineer_shop": ["ip_engineer_bench", "ip_contraption", "ip_ore_cart", "ip_crates"],
         "jeweller": ["ip_jeweller_bench", "ip_gem_display", "ip_display_case", "ip_strongbox"],
         "enchanter_tower": ["ip_enchant_table", "ip_enchant_crystal", "ip_bookcase", "ip_crystal_lamp"],
         "rune_yard": ["ip_rune_altar", "ip_rune_stones", "ip_crates", "ip_brazier"],
         "um_hall": ["ip_shard_case", "ip_map_table", "ip_enchant_crystal", "ip_crystal_lamp"],
         "seam_tower": ["ip_shard_case", "ip_enchant_crystal", "ip_crystal_lamp", "ip_bookcase"],
         "cookhouse": ["ip_cook_range", "ip_butcher_block", "ip_pantry", "ip_table_kitchen"],
         "bakery": ["ip_cook_hearth", "ip_grain_sacks", "ip_pantry", "ip_table_kitchen"],
         "brewery": ["ip_keg_rack", "ip_tap", "ip_barrel_stack", "ip_back_bar"],
         "smokehouse": ["ip_smoke_rack", "ip_fishing_gear", "ip_butcher_block", "ip_barrel_stack"],
         "hunting_lodge": ["ip_pelt_rack", "ip_skinning_table", "ip_antlers", "ip_arrow_barrel"],
         "workshop": ["ip_carpenter_bench", "ip_grindstone", "ip_crates", "ip_woodpile"]}
for _k, (_a, _b, _c, _d) in _HALL.items():
    LAYOUTS[_k] = [(_a, 0.2, 0.12), (_b, 0.5, 0.12), (_c, 0.8, 0.12), (_d, 0.15, 0.75),
                   ("ip_stool", 0.5, 0.55), ("ip_lantern_post", 0.9, 0.75), ("ip_chest", 0.65, 0.85)]


# ---------------------------------------------------------------------- free build (ui/town_interior_build.py)
def ensure_own(rec, state=None, floor=0):
    """Start the room's own list from what it came with, the first time you change anything (the stairs stay fixed
    and aren't kept in it)."""
    t = state or get_town()
    key = room_key(rec, floor)
    if key not in t.interiors:
        t.interiors[key] = [p for p in furniture(rec, t, floor) if not p.get("fixed")]
    return t.interiors[key]


def why_not(rec, p, state=None, ignore=None, floor=0):
    """None if the piece can stand there, else a short reason."""
    if prop(p["prop"]) is None:
        return "That isn't furniture."
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    ax, ay, w, h = prop_box(p)
    if not (x0 <= p["x"] < x0 + fw and y0 <= p["y"] < y0 + fh) or ax < x0 - 1 or ax + w > x0 + fw + 1:
        return "It won't fit there."
    base = set(prop_base(p))
    t = state or get_town()
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    if not floor and any((x, y0 + fh - 1) in base for x in range(dx, dx + dw)):
        return "That would block the door."
    st = stairs_tile(rec, floor)
    if st and (st in base or (st[0] - 1, st[1]) in base):
        return "That would block the stairs."
    for q in furniture(rec, t, floor):
        if q.get("id") == ignore:
            continue
        if base & set(prop_base(q)):
            return "Something's already there."
    if base & walls(rec, t, floor):
        return "There's a wall there."
    return None


def place(rec, pid, x, y, mirror=False, state=None, wallet=None, floor=0):
    """Put a piece in the room. Returns None, or why not."""
    t = state or get_town()
    p = {"prop": pid, "x": int(x), "y": int(y)}
    if mirror:
        p["mirror"] = True
    bad = why_not(rec, p, t, floor=floor)
    if bad:
        return bad
    need = cost(pid)
    if wallet is not None:
        short = wallet.short(goods=need)
        if short:
            return f"You need {short}."
        wallet.pay(goods=need)
    own = ensure_own(rec, t, floor)
    p["id"] = max([q.get("id", 0) for q in own] + [0]) + 1
    own.append(p)
    return None


def remove(rec, piece_id, state=None, wallet=None, floor=0):
    """Take a piece away, and get its goods back. The stairs can't be taken away."""
    t = state or get_town()
    own = ensure_own(rec, t, floor)
    for q in own:
        if q.get("id") == piece_id:
            own.remove(q)
            if wallet is not None and prop(q["prop"]):
                wallet.give(cost(q["prop"]))
            return True
    return False


def piece_at(rec, x, y, state=None, floor=0):
    """The piece drawn over tile (x, y), nearest the front, or None (never the stairs)."""
    best = None
    for q in furniture(rec, state, floor):
        if q.get("fixed"):
            continue
        ax, ay, w, h = prop_box(q)
        if ax <= x < ax + w and ay <= y < ay + h:
            if best is None or q["y"] > best["y"]:
                best = q
    return best


# ---------------------------------------------------------------------- walls you build (Kyle: "Let players make walls
# too. So they can segment rooms as much as they want")
#: what a length of wall costs, one tile of it, by the room's walls
WALL_COST = {"stone": {"town_stone": 1}, "hall": {"town_stone": 1}, "shrine": {"town_stone": 1},
             "adobe": {"town_stone": 1}}
WALL_COST_DEFAULT = {"town_timber": 1}


def wall_cost(rec):
    return dict(WALL_COST.get(looks(rec)[0], WALL_COST_DEFAULT))


def walls(rec, state=None, floor=0):
    """The wall tiles you've built on this floor, as a set."""
    t = state or get_town()
    return {tuple(w) for w in t.interior_walls.get(room_key(rec, floor), [])}


def wall_why_not(rec, x, y, state=None, floor=0):
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    if not (x0 <= x < x0 + fw and y0 <= y < y0 + fh):
        return "Walls go on the floor."
    if not floor and dx - 1 <= x < dx + dw + 1 and y == y0 + fh - 1:
        return "That would block the door."
    st = stairs_tile(rec, floor)
    if st and abs(x - st[0]) <= 1 and y == st[1]:
        return "That would block the stairs."
    t = state or get_town()
    if (x, y) in walls(rec, t, floor):
        return "There's already a wall there."
    for q in furniture(rec, t, floor):
        if (x, y) in set(prop_base(q)):
            return "Something's in the way."
    return None


def build_wall(rec, x, y, state=None, wallet=None, floor=0):
    """Put up one tile of wall. Returns None, or why not."""
    t = state or get_town()
    bad = wall_why_not(rec, x, y, t, floor)
    if bad:
        return bad
    need = wall_cost(rec)
    if wallet is not None:
        short = wallet.short(goods=need)
        if short:
            return f"You need {short}."
        wallet.pay(goods=need)
    t.interior_walls.setdefault(room_key(rec, floor), []).append([int(x), int(y)])
    return None


def take_down_wall(rec, x, y, state=None, wallet=None, floor=0):
    t = state or get_town()
    lst = t.interior_walls.get(room_key(rec, floor), [])
    if [x, y] in lst:
        lst.remove([x, y])
        if wallet is not None:
            wallet.give(wall_cost(rec))
        return True
    return False


def wall_art(rec):
    """Two small pictures for a built wall, cut from the room's own wall kit and cached: a run across the room (the
    back wall's face, a tile wide and a tile and a half tall, under the front wall's top) and a run down it (the side
    wall's top)."""
    style = looks(rec)[0]
    out_h = CACHE / f"pwall_{VERSION}_{style}_h.png"
    out_v = CACHE / f"pwall_{VERSION}_{style}_v.png"
    if out_h.exists() and out_v.exists():
        return out_h, out_v
    from PIL import Image
    CACHE.mkdir(parents=True, exist_ok=True)
    face = Image.open(ROOT / ART_WALLS / f"wall_{style}_back.png").convert("RGBA")
    # one tile's width out of the middle of the face, with its top edge, a tile and a half tall
    w = face.width // 2
    face = face.crop((face.width // 4, 0, face.width // 4 + w, face.height)).resize((PX, int(PX * 1.5)))
    face.save(out_h)
    side = Image.open(ROOT / ART_WALLS / f"wall_{style}_side.png").convert("RGBA")
    tile = Image.new("RGBA", (PX, int(PX * 1.5)), (0, 0, 0, 0))
    sw = int(PX * 0.7)
    strip = side.resize((sw, int(PX * 1.5)))
    tile.alpha_composite(strip, ((PX - sw) // 2, 0))
    tile.save(out_v)
    return out_h, out_v


def _place_walls(tm, rec, t, floor):
    ws = walls(rec, t, floor)
    if not ws:
        return
    art_h, art_v = wall_art(rec)
    for (x, y) in sorted(ws, key=lambda w: (w[1], w[0])):
        across = (x - 1, y) in ws or (x + 1, y) in ws
        down = (x, y - 1) in ws or (x, y + 1) in ws
        key = str(art_v) if (down and not across) else str(art_h)
        if not across and not down:
            key = str(art_v)
        tm.add_landmark(key, x, y - 1, 1, 2, solid=False)
        tm.landmarks[-1]["interior_wall"] = (x, y)
        tm.collision_layer[y][x] = "landmark"


# ---------------------------------------------------------------------- the town's side
def door_rec(state, wx, wy):
    """The enterable building whose doorstep is world tile (wx, wy), or None."""
    from world.town.settlers import door
    for rec in state.placed:
        if door(rec) == (wx, wy) and enterable(rec):
            return rec
    return None


def rec_of(uid, state=None):
    t = state or get_town()
    return next((r for r in t.placed if r["uid"] == uid), None)


def install(zone_manager, rec, state=None, floor=0):
    """Build the room's map and put it in the zone manager. Returns the map."""
    tm = build(rec, state, floor)
    zone_manager.zones[tm.name] = {"tilemap": tm}
    if zone_manager.current_zone is not None and zone_manager.current_zone.name == tm.name:
        zone_manager.current_zone = tm
    return tm
