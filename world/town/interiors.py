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
VERSION = 6

#: which buildings have an inside
ENTERABLE = {"home", "house", "cabin", "manor", "inn", "first_tent",
             "alchemist_lab", "tailor_loft", "tannery", "carpenter", "engineer_shop", "jeweller", "enchanter_tower",
             "rune_yard", "cookhouse", "smokehouse", "hunting_lodge", "smithy", "bakery", "brewery", "workshop",
             "town_hall", "barracks", "bathhouse", "shrine", "schoolhouse", "healer_house", "warehouse", "strongroom",
             "um_hall", "seam_tower"}
#: (floor tiles wide, floor tiles deep): bigger building, bigger room
#: Your house's tiers grew on 18 Dec 2026 (Kyle: "improve tent size by 1.5x, cabin size by about 3x, then house and
#: manor appropriately"; "So a tent has the same space as a cabin? certainly not"): floor area 35, 54, 96, 308 became
#: 54, 160, 260, 570. Their pre-made layouts were drawn for the old sizes (LAYOUT_SIZE) and sit centred on the back
#: wall's side of the new floor, so the door still opens onto the same room.
SIZE_OF = {"first_tent": (9, 6), "cabin": (16, 10), "house": (20, 13), "manor": (30, 19), "inn": (18, 12),
           "town_hall": (20, 13), "barracks": (16, 10), "warehouse": (16, 10), "bathhouse": (14, 10),
           "strongroom": (10, 7), "shrine": (10, 8), "um_hall": (16, 11), "seam_tower": (10, 9),
           "schoolhouse": (13, 9), "healer_house": (12, 9)}
HOME_SIZES = {1: (9, 6), 2: (12, 8), 3: (14, 9), 4: (17, 11)}
#: the floor a pre-made layout was drawn for, where that's smaller than the room now (layout() centres it)
LAYOUT_SIZE = {"first_tent": (7, 5), "home/1": (9, 6), "home/2": (12, 8), "manor": (22, 14), "manor/2": (22, 14),
               "home/2/2": (12, 8)}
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
    from world.town.house import is_house          # your house (world/town/house.py) is yours to furnish
    if is_house(rec, t):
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
    at = rec.get("stairs")                 # moved by you (Kyle, 18 Dec 2026: "allow players to move the stairs")
    if at:
        x, y = x0 + int(at[0]), y0 + int(at[1])
    else:
        x = x0 + int(round(STAIRS_AT[0] * (fw - 1)))
        # flush with the back wall (they stood a row or so out from it: Kyle, 18 Dec 2026)
        from world.town.town_map import footprint
        y = y0 + footprint(sprite("ip_stairs_up"), _P["ip_stairs_up"][1])[1] - 1
    return {"id": 0, "prop": "ip_stairs_up" if floor == 0 else "ip_stairs_down", "x": x, "y": y, "fixed": True}


def move_stairs(rec, x, y, state=None):
    """Move the stairs (both floors: they stand in the same place on each) so their foot is at map tile (x, y).
    None if done, else why not."""
    t = state or get_town()
    if floors(rec) < 2:
        return "There are no stairs here."
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    old = rec.get("stairs")
    rec["stairs"] = [x - x0, y - y0]
    why = None
    for fl in (0, 1):
        st = stairs(rec, fl)
        ax, ay, w, h = prop_box(st)
        tx, ty = stairs_tile(rec, fl)
        if ax < x0 or ax + w > x0 + fw or ay < y0 - 1 or not (x0 <= tx < x0 + fw and y0 <= ty < y0 + fh):
            why = "The stairs need to stand on the floor, with room in front of them."
            break
        if ty >= y0 + fh - 1 and dx - 1 <= tx <= dx + dw:
            why = "Keep the doorway clear."
            break
        taken = set(map(tuple, walls(rec, t, fl)))
        for p in furniture(rec, t, fl):
            if not p.get("fixed"):
                taken |= set(prop_base(p))
        if (set(prop_base(st)) | {(tx, ty)}) & taken:
            why = "Something's in the way there" + (" upstairs." if fl else ".")
            break
    if why:
        if old is None:
            rec.pop("stairs", None)
        else:
            rec["stairs"] = old
    return why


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
    # a tile at a time, so the wall runs right up to the doorway on both sides (it went in two-tile lengths and skipped
    # any length the door touched, leaving a black gap beside the door: Kyle, 18 Dec 2026)
    for i, xx in enumerate(range((x0 - 1) * PX, (x0 + fw + 1) * PX, PX)):
        if dw and dx * PX <= xx < (dx + dw) * PX:
            continue
        half = (i % 2) * PX
        img.alpha_composite(front.crop((half, 0, half + PX, PX)), (xx, fy))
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
    from world.town.house import is_house
    if is_free_build(rec, t) and not is_house(rec, t):
        return fixed
    return fixed + layout(rec, floor)          # your house starts from what it came with, until you change it


# Each room's furniture is set out by hand, tile by tile (Kyle: "Put a bit more creative effort into pre-made
# layouts"). A piece is (prop, x, y) in floor tiles from the room's top-left, at its bottom-centre, and a wall is
# ("WALL", x1, y1, x2, y2), a straight run with any gaps written as separate runs. "S_" pieces take the building's own
# style (IP6) where it has one, and plain furniture otherwise (_STYLE_PLAIN). tools/qa_town.py checks that every piece
# stands on the floor without overlapping another, and that the door and the stairs can still be walked to.
_STYLE_PLAIN = {"bed": "ip_bed_double", "table": "ip_table_round", "chair": "ip_chair", "wardrobe": "ip_wardrobe",
                "hearth": "ip_fireplace", "rug": "ip_rug_long"}
L = {}

# THE INN (18 x 12; the door is x 8 to 9 on the bottom row, the stairs stand at the back right): a long bar down the
# left with its back bar and kegs, the cellar steps behind it; the great hearth in the middle of the back wall with two
# armchairs and a pelt rug in front of it; the innkeeper's desk at the foot of the stairs; tables with stools in the
# middle of the floor; the bard's corner bottom left; cards and a booth on the right; trophies on the walls.
L["inn"] = [
    ("ip_back_bar", 2, 1), ("ip_keg_rack", 5, 1), ("ip_tap", 7, 1), ("ip_boar_head", 0, 0),
    ("ip_stairs_down", 1, 2),
    ("ip_bar_left", 1, 4), ("ip_bar_mid", 3, 4), ("ip_bar_mid", 6, 4), ("ip_bar_right", 9, 4),
    ("ip_bar_stool", 1, 5), ("ip_bar_stool", 3, 5), ("ip_bar_stool", 5, 5), ("ip_bar_stool", 7, 5),
    ("ip_spittoon", 10, 4),
    ("ip_great_hearth", 12, 2), ("ip_antlers", 15, 0), ("ip_armchair", 10, 5), ("ip_pelt_rug", 12, 5),
    ("ip_armchair", 14, 5), ("ip_footstool", 12, 4),
    ("ip_inn_desk", 17, 6), ("ip_candelabra", 13, 7),
    ("ip_tavern_table", 4, 8), ("ip_bar_stool", 2, 8), ("ip_bar_stool", 5, 8),
    ("ip_tavern_table", 11, 8), ("ip_bar_stool", 9, 8), ("ip_bar_stool", 12, 8),
    ("ip_bard_stage", 2, 11), ("ip_lute_stand", 1, 10), ("ip_bar_stool", 3, 10), ("ip_candelabra", 0, 11),
    ("ip_dice_barrel", 6, 10), ("ip_coat_rack", 7, 11), ("ip_notice_board", 11, 11),
    ("ip_card_table", 15, 9), ("ip_bar_stool", 13, 9), ("ip_booth", 16, 11), ("ip_plant", 14, 11),
]
# UPSTAIRS AT THE INN: a landing along the back, then six guest rooms walled off from each other, three on each side of
# a corridor, each with its bed, a washstand and a trunk or a lamp; the corridor has a rug and a plant at its end.
L["inn/2"] = [
    ("WALL", 0, 4, 5, 4), ("WALL", 8, 4, 13, 4),
    ("WALL", 5, 5, 5, 5), ("WALL", 5, 7, 5, 9), ("WALL", 5, 11, 5, 11),
    ("WALL", 8, 5, 8, 5), ("WALL", 8, 7, 8, 9), ("WALL", 8, 11, 8, 11),
    ("WALL", 0, 8, 4, 8), ("WALL", 9, 8, 13, 8), ("WALL", 13, 5, 13, 11),
    ("ip_bench", 3, 1), ("ip_plant", 7, 1), ("ip_painting", 10, 1), ("ip_sconce_stand", 12, 2),
    ("ip_guest_bed", 1, 6), ("ip_guest_wash", 3, 6), ("ip_trunk", 1, 7),
    ("ip_guest_bed", 1, 10), ("ip_guest_wash", 3, 10), ("ip_sconce_stand", 4, 11),
    ("ip_guest_bed", 12, 6), ("ip_guest_wash", 10, 7), ("ip_chest_small", 9, 5),
    ("ip_guest_bed", 12, 10), ("ip_guest_wash", 10, 11), ("ip_chest_small", 9, 9),
    ("ip_rug_long", 6, 8), ("ip_plant", 7, 11),
    ("ip_guest_bed", 15, 7), ("ip_guest_wash", 17, 7), ("ip_trunk", 15, 9), ("ip_crystal_lamp", 17, 10),
    ("ip_guest_bed", 15, 11),
]

# THE TOWN HALL (20 x 13): a council table under the tapestries, the town's ledger and its trophy cabinet, benches for
# the public in rows facing the front, and a clerk's desk by the door.
L["town_hall"] = [
    ("ip_tapestry", 4, 1), ("ip_statue", 9, 1), ("ip_statue", 11, 1), ("ip_tapestry", 15, 1),
    ("ip_candelabra", 1, 1), ("ip_candelabra", 13, 1),
    ("ip_map_table", 10, 4), ("ip_chair", 8, 4), ("ip_chair", 12, 4), ("ip_rug_long", 10, 5),
    ("ip_ledger", 2, 4), ("ip_trophy_cabinet", 4, 4), ("ip_globe", 15, 4),
    ("ip_bench", 4, 7), ("ip_bench", 8, 7), ("ip_bench", 12, 7), ("ip_bench", 16, 7),
    ("ip_bench", 4, 9), ("ip_bench", 8, 9), ("ip_bench", 12, 9), ("ip_bench", 16, 9),
    ("ip_desk", 14, 12), ("ip_chair", 16, 12), ("ip_plant", 1, 12), ("ip_plant", 6, 12),
]
L["town_hall/2"] = [
    ("ip_bookcase", 1, 1), ("ip_bookcase", 3, 1), ("ip_bookcase", 5, 1), ("ip_globe", 7, 1),
    ("ip_desk", 10, 3), ("ip_chair", 10, 4), ("ip_armchair", 3, 6), ("ip_tea_table", 5, 6), ("ip_armchair", 7, 6),
    ("ip_rug_round", 5, 7), ("ip_chess_table", 13, 8), ("ip_reading_nook", 17, 9), ("ip_painting", 13, 1),
    ("ip_plant", 1, 11), ("ip_music_box", 9, 10), ("ip_vase", 15, 11),
]

# A SETTLER'S HOME, by size. Cottage (9 x 6, door x 3 to 4): one room with the bed in the corner, the hearth on the back
# wall, a table by the hearth and a rug by the bed.
L["home/1"] = [
    ("S_bed", 1, 2), ("ip_nightstand", 2, 1), ("S_hearth", 4, 1), ("S_wardrobe", 7, 1), ("ip_chest_small", 8, 2),
    ("S_table", 6, 3), ("S_chair", 7, 3), ("S_chair", 4, 3), ("S_rug", 1, 4), ("ip_candelabra", 0, 5),
    ("ip_plant", 8, 5),
]
# Family house (12 x 8, door x 5 to 6): a sitting room round the hearth, the bed and washstand on the left, the kitchen
# and its table on the right.
L["home/2"] = [
    ("S_bed", 1, 2), ("ip_nightstand", 3, 2), ("ip_washstand", 4, 1), ("S_hearth", 6, 1), ("S_wardrobe", 10, 1),
    ("ip_drawers", 11, 2),
    ("ip_armchair", 4, 4), ("S_rug", 6, 4), ("ip_armchair", 8, 4), ("ip_footstool", 6, 3),
    ("ip_dresser", 11, 5), ("S_table", 9, 6), ("S_chair", 7, 6), ("S_chair", 11, 6),
    ("ip_chest", 1, 5), ("ip_plant", 1, 7), ("ip_candelabra", 11, 7), ("ip_coat_rack", 3, 7),
]
# Two-storey house (14 x 9, door x 6 to 7, stairs at the back right): downstairs is the kitchen and the parlour, split by
# a short wall; upstairs is two bedrooms either side of a wall.
L["home/3"] = [
    ("WALL", 6, 0, 6, 3),
    ("ip_pantry", 1, 1), ("ip_cook_hearth", 4, 1), ("ip_table_kitchen", 2, 4), ("ip_stool", 0, 4), ("ip_stool", 3, 5),
    ("ip_barrel_stack", 1, 7),
    ("S_hearth", 8, 1), ("ip_armchair", 7, 4), ("S_rug", 9, 4), ("ip_settee", 10, 6), ("ip_tea_table", 9, 5),
    ("ip_bookcase", 13, 6), ("ip_plant", 13, 8), ("ip_coat_rack", 4, 8), ("ip_candelabra", 9, 8),
]
L["home/3/2"] = [
    ("WALL", 6, 0, 6, 4), ("WALL", 6, 7, 6, 8),
    ("S_bed", 2, 2), ("ip_nightstand", 4, 1), ("S_wardrobe", 1, 5), ("S_rug", 3, 5), ("ip_washstand", 4, 7),
    ("ip_chest", 1, 8),
    ("ip_bed_single", 8, 2), ("ip_bed_single", 10, 2), ("S_rug", 9, 5), ("ip_chest_small", 8, 7),
    ("ip_drawers", 13, 6), ("ip_plant", 12, 8),
]
# Large house (17 x 11, door x 7 to 8, stairs at the back right): a front hall with the kitchen walled off on the left
# and a dining room on the right; upstairs a main bedroom with a bath, and the children's room with bunks.
L["home/4"] = [
    ("WALL", 6, 0, 6, 3), ("WALL", 5, 6, 5, 10), ("WALL", 11, 6, 11, 10),
    ("ip_pantry", 1, 1), ("ip_cook_hearth", 4, 1), ("ip_table_kitchen", 2, 5), ("ip_stool", 0, 5),
    ("ip_dresser", 1, 8), ("ip_barrel_stack", 3, 10),
    ("S_hearth", 8, 1), ("ip_armchair", 7, 4), ("ip_armchair", 10, 4), ("S_rug", 8, 4), ("ip_painting", 11, 1),
    ("ip_coat_rack", 6, 10), ("ip_plant", 10, 10),
    ("S_table", 14, 7), ("S_chair", 12, 7), ("S_chair", 16, 7), ("ip_dresser", 16, 10), ("ip_candelabra", 12, 10),
]
L["home/4/2"] = [
    ("WALL", 8, 0, 8, 4), ("WALL", 8, 7, 8, 10),
    ("S_bed", 2, 2), ("ip_nightstand", 4, 1), ("S_wardrobe", 6, 1), ("S_rug", 3, 5), ("ip_bathtub", 2, 8),
    ("ip_washstand", 5, 8), ("ip_drawers", 7, 10),
    ("ip_bed_bunk", 11, 2), ("ip_bed_single", 14, 7), ("S_rug", 11, 6), ("ip_chest", 10, 10), ("ip_pet_basket", 16, 10),
]
L["first_tent"] = [("ip_bed_fur", 1, 2), ("ip_chest_small", 3, 1), ("ip_brazier", 5, 2), ("ip_rug_round", 3, 4)]

# THE STRONGROOM (10 x 7): the vault in the back wall behind a teller's counter, chests and strongboxes either side.
L["strongroom"] = [
    ("ip_vault_door", 5, 2), ("ip_deposit_chest", 1, 1), ("ip_strongbox", 8, 1), ("ip_bank_chest", 8, 3),
    ("ip_teller", 3, 4), ("ip_teller", 6, 4), ("ip_gold_table", 1, 4), ("ip_ledger", 8, 5), ("ip_candelabra", 0, 6),
]
# THE SHRINE (10 x 8): the statue between candles, flowers either side, a bench to sit with your thoughts.
L["shrine"] = [
    ("ip_statue", 5, 1), ("ip_candelabra", 3, 1), ("ip_candelabra", 7, 1), ("ip_vase", 1, 2), ("ip_vase", 9, 2),
    ("ip_rug_round", 5, 3), ("ip_bench", 3, 5), ("ip_bench", 7, 5), ("ip_sconce_stand", 0, 7), ("ip_plant", 9, 7),
]
# THE HEALER'S HOUSE (12 x 9): two cots behind a screen of herbs, the healer's cabinet and counter, a bath for fevers.
L["healer_house"] = [
    ("WALL", 4, 0, 4, 5),
    ("ip_cot", 1, 2), ("ip_cot", 1, 5), ("ip_nightstand", 3, 1),
    ("ip_healer_cabinet", 6, 1), ("ip_herb_rack", 8, 1), ("ip_potion_shelf", 10, 1),
    ("ip_apothecary", 8, 4), ("ip_chair", 10, 4), ("ip_bathtub", 2, 8), ("ip_washstand", 11, 7),
    ("ip_bench", 8, 8), ("ip_plant", 11, 8),
]
L["schoolhouse"] = [
    ("ip_bookcase", 1, 1), ("ip_globe", 3, 1), ("ip_desk", 6, 2), ("ip_chair", 8, 2), ("ip_map_table", 10, 1),
    ("ip_school_desk", 3, 5), ("ip_school_desk", 5, 5), ("ip_school_desk", 7, 5), ("ip_school_desk", 9, 5),
    ("ip_school_desk", 3, 7), ("ip_school_desk", 5, 7), ("ip_school_desk", 9, 7),
    ("ip_coat_rack", 12, 8), ("ip_plant", 0, 8), ("ip_rug_round", 11, 4),
]
L["barracks"] = [
    ("ip_weapon_rack", 2, 1), ("ip_armour_stand", 4, 1), ("ip_shield_wall", 6, 1), ("ip_armour_stand", 8, 1),
    ("ip_weapon_rack", 10, 1), ("ip_arrow_barrel", 12, 1), ("ip_grindstone", 14, 1),
    ("ip_bed_bunk", 1, 5), ("ip_bed_bunk", 1, 9), ("ip_trunk", 4, 6), ("ip_trunk", 4, 9),
    ("ip_bed_bunk", 14, 5), ("ip_bed_bunk", 14, 9), ("ip_trunk", 12, 6), ("ip_trunk", 12, 9),
    ("ip_trestle", 8, 6), ("ip_bench", 8, 7), ("ip_card_table", 11, 8), ("ip_brazier", 5, 9),
]
L["warehouse"] = [
    ("ip_goods_shelf", 1, 1), ("ip_goods_shelf", 4, 1), ("ip_barrel_stack", 7, 1), ("ip_crates", 9, 1),
    ("ip_crates_sacks", 11, 1), ("ip_grain_sacks", 14, 1),
    ("ip_crates", 1, 5), ("ip_crates", 3, 5), ("ip_barrel_stack", 1, 8), ("ip_crates_sacks", 4, 8),
    ("ip_ore_cart", 10, 5), ("ip_grain_sacks", 13, 5), ("ip_barrel_stack", 14, 8), ("ip_crates", 12, 9),
    ("ip_ledger", 10, 9), ("ip_lantern_post", 5, 9),
]
L["bathhouse"] = [
    ("WALL", 5, 0, 5, 3), ("WALL", 9, 0, 9, 3),
    ("ip_bathtub", 2, 2), ("ip_bathtub", 7, 2), ("ip_bathtub", 12, 2),
    ("ip_washstand", 3, 5), ("ip_brazier", 7, 5), ("ip_washstand", 11, 5),
    ("ip_bench", 3, 8), ("ip_bench", 11, 8), ("ip_plant", 0, 9), ("ip_plant", 13, 9), ("ip_rug_long", 7, 8),
]
for _k in ("um_hall", "seam_tower"):
    L[_k] = [("ip_shard_case", 2, 1), ("ip_enchant_crystal", 5, 1), ("ip_crystal_lamp", 8, 1),
             ("ip_map_table", 5, 4), ("ip_chair", 3, 4), ("ip_chair", 7, 4), ("ip_rug_round", 5, 6),
             ("ip_bookcase", 1, 6), ("ip_globe", 9, 6), ("ip_shard_case", 8, 8)]
# THE CRAFTING HALLS (12 x 9, door x 5 to 6): the trade's two main stations against the back wall, its third and fourth
# along the sides, a worker's stool and storage, and the trade's own clutter.
_HALL = {
    "smithy": ["ip_forge", "ip_anvil", "ip_smelter", "ip_grindstone", "ip_weapon_rack", "ip_ore_cart"],
    "alchemist_lab": ["ip_alchemy_table", "ip_cauldron", "ip_potion_shelf", "ip_herb_press", "ip_herb_rack",
                      "ip_jar_shelf"],
    "tailor_loft": ["ip_loom", "ip_spinning_wheel", "ip_cloth_bolts", "ip_sewing_table", "ip_tailor_dummy",
                    "ip_chest"],
    "tannery": ["ip_tanning_frame", "ip_leather_bench", "ip_pelt_rack", "ip_skinning_table", "ip_pelt_rug",
                "ip_barrel_stack"],
    "carpenter": ["ip_carpenter_bench", "ip_lathe", "ip_woodpile", "ip_grindstone", "ip_crates", "ip_chair"],
    "engineer_shop": ["ip_engineer_bench", "ip_contraption", "ip_ore_cart", "ip_grindstone", "ip_crates",
                      "ip_crystal_lamp"],
    "jeweller": ["ip_jeweller_bench", "ip_gem_display", "ip_display_case", "ip_grindstone", "ip_strongbox",
                 "ip_crystal_lamp"],
    "enchanter_tower": ["ip_enchant_table", "ip_enchant_crystal", "ip_bookcase", "ip_book_stall", "ip_crystal_lamp",
                        "ip_shard_case"],
    "rune_yard": ["ip_rune_altar", "ip_rune_stones", "ip_crates", "ip_grindstone", "ip_brazier", "ip_chest"],
    "cookhouse": ["ip_cook_range", "ip_cook_hearth", "ip_pantry", "ip_butcher_block", "ip_table_kitchen",
                  "ip_spice_table"],
    "bakery": ["ip_cook_hearth", "ip_cook_range", "ip_pantry", "ip_grain_sacks", "ip_table_kitchen",
               "ip_goods_barrel"],
    "brewery": ["ip_keg_rack", "ip_back_bar", "ip_barrel_stack", "ip_tap", "ip_grain_sacks", "ip_dice_barrel"],
    "smokehouse": ["ip_smoke_rack", "ip_butcher_block", "ip_fishing_gear", "ip_barrel_stack", "ip_mounted_fish",
                   "ip_goods_barrel"],
    "hunting_lodge": ["ip_pelt_rack", "ip_skinning_table", "ip_arrow_barrel", "ip_weapon_rack", "ip_pelt_rug",
                      "ip_antlers"],
    "workshop": ["ip_carpenter_bench", "ip_grindstone", "ip_woodpile", "ip_crates", "ip_engineer_bench",
                 "ip_chest"],
}
for _k, (_a, _b, _c, _d, _e, _f) in _HALL.items():
    L[_k] = [(_a, 3, 1), (_b, 8, 1), ("ip_barrel_stack", 11, 1), ("ip_jar_shelf", 5, 0) if _a != "ip_jar_shelf"
             else ("ip_sconce_stand", 5, 0), ("ip_crates", 1, 3), ("ip_goods_barrel", 11, 3),
             (_c, 1, 5), ("ip_stool", 4, 4), ("ip_stool", 7, 4), (_d, 10, 5), ("ip_rug_round", 6, 5),
             (_e, 2, 8), ("ip_plant", 4, 8), ("ip_lantern_post", 8, 8), (_f, 10, 8),
             ("ip_chest_small", 0, 8), ("ip_candelabra", 11, 7)]
LAYOUTS = L


def _layout_key(rec, floor):
    from world.town.catalog import kind_of, get as item
    k = kind_of(rec["item"])
    if k == "home":
        k = f"home/{int((item(rec['item']) or {}).get('size', 1))}"
    elif k in ("house",):
        k = "home/2"
    elif k == "cabin":
        k = "home/1"
    return k + (f"/{floor + 1}" if floor else "")


def layout(rec, floor=0):
    """The furniture a room comes with, by its trade (or its style, for a settler's home). Walls are left out
    (layout_walls)."""
    from world.town.catalog import get as item
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    style = STYLE_WALLS.get((item(rec["item"]) or {}).get("style") or "timber", "timber")
    out = []
    ox, oy = _layout_shift(rec, floor)
    for i, e in enumerate(LAYOUTS.get(_layout_key(rec, floor), [])):
        if e[0] == "WALL":
            continue
        pid, x, y = e
        if pid.startswith("S_"):
            part = pid[2:]
            pid = f"ip_{style}_{part}" if style in _STYLE_NAMES else _STYLE_PLAIN[part]
        out.append({"id": i + 1, "prop": pid, "x": x0 + ox + x, "y": y0 + oy + y})
    return _snap_to_walls(rec, _touches(rec, out, floor), floor)


#: pieces that stand out in the room on purpose, never pushed to a wall
_FREESTANDING = ("table", "chair", "stool", "rug", "armchair", "footstool", "bench", "candelabra", "booth", "pelt",
                 "bar_counter", "counter")


def _snap_to_walls(rec, pieces, floor=0):
    """A pre-made piece that stands one tile short of a wall goes back against it, if nothing is in the way (Kyle,
    18 Dec 2026: "a lot of these props are too far from the wall bro"). Back wall first, then the side walls."""
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    st = stairs(rec, floor)
    fixed = set(prop_base(st)) if st else set()
    if st:
        fixed.add(stairs_tile(rec, floor))
    walls_here = {tuple(w) for w in layout_walls(rec, floor)}
    for p in pieces:
        if any(k in p["prop"] for k in _FREESTANDING):
            continue
        for dxs, dys, test in ((0, -1, lambda ax, ay, w, h: ay == y0 + 1),
                               (-1, 0, lambda ax, ay, w, h: ax == x0 + 1),
                               (1, 0, lambda ax, ay, w, h: ax + w == x0 + fw - 1)):
            ax, ay, w, h = prop_box(p)
            if not test(ax, ay, w, h):
                continue
            moved = dict(p, x=p["x"] + dxs, y=p["y"] + dys)
            others = set(fixed) | walls_here
            for q in pieces:
                if q is not p:
                    others |= set(prop_base(q))
                    qa = prop_box(q)
                    others |= {(x, y) for x in range(qa[0], qa[0] + qa[2]) for y in range(qa[1], qa[1] + qa[3])
                               if dys and y <= qa[1]}      # nothing tall behind it either
            mbox = prop_box(moved)
            new = set(prop_base(moved)) | {(x, y) for x in range(mbox[0], mbox[0] + mbox[2])
                                           for y in range(mbox[1], mbox[1] + mbox[3])}
            if not new & others:
                p["x"], p["y"] = moved["x"], moved["y"]
    return pieces


#: A SETTLER'S OWN TOUCHES (Kyle, 18 Dec 2026: "recruits just clutter their house? no difference between them?"): in a
#: home a recruit lives in, a few generic pieces (TOUCH_SWAP, in order) give way to things that suit their class.
_T = {
    "arms": ["ip_weapon_rack", "ip_armour_stand", "ip_shield_wall"],
    "holy": ["ip_statue", "ip_tapestry", "ip_sconce_stand"],
    "arcane": ["ip_bookcase", "ip_globe", "ip_enchant_crystal"],
    "wild": ["ip_hanging_plant", "ip_herb_rack", "ip_potting_bench"],
    "hunt": ["ip_antlers", "ip_pelt_rack", "ip_arrow_barrel"],
    "dark": ["ip_dragon_skull", "ip_rune_stones", "ip_cauldron"],
    "shadow": ["ip_card_table", "ip_strongbox", "ip_map_table"],
    "tinker": ["ip_engineer_bench", "ip_contraption", "ip_lathe"],
    "brew": ["ip_apothecary", "ip_potion_shelf", "ip_cauldron"],
    "rune": ["ip_rune_altar", "ip_rune_stones", "ip_bookcase"],
}
CLASS_TOUCH = {"Warrior": "arms", "Guardian": "arms", "Legionnaire": "arms", "Barbarian": "hunt", "Knight of Xoroth": "dark",
               "Paladin": "holy", "Templar": "holy", "Priest": "holy", "Sun Cleric": "holy",
               "Mage": "arcane", "Chronomancer": "arcane", "Pyromancer": "arcane", "Starcaller": "arcane",
               "Stormbringer": "arcane", "Druid": "wild", "Shaman": "wild", "Primalist": "wild",
               "Hunter": "hunt", "Ranger": "hunt", "Witch Hunter": "hunt",
               "Warlock": "dark", "Necromancer": "dark", "Cultist": "dark", "Felsworn": "dark", "Reaper": "dark",
               "Bloodmage": "dark", "Rogue": "shadow", "Tinker": "tinker", "Venomancer": "brew",
               "Witch Doctor": "brew", "Runemaster": "rune"}
TOUCH_SWAP = ["ip_plant", "ip_candelabra", "ip_coat_rack", "ip_chest_small", "ip_drawers", "ip_dresser", "ip_vase"]


def _touches(rec, pieces, floor=0, state=None):
    """Swap generic pieces in a settler's home for ones that suit their class, where each fits without clashing."""
    t = state or get_town()
    rid = next((r for r, s in t.settlers.items() if s["home"] == rec["uid"]), None)
    if rid is None:
        return pieces
    from world.town.production import _class_of
    want = list(_T.get(CLASS_TOUCH.get(_class_of(rid) or "", ""), []))
    if not want:
        return pieces
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    st = stairs(rec, floor)
    walls_here = {tuple(w) for w in layout_walls(rec, floor)}
    for target in TOUCH_SWAP:
        if not want:
            break
        for p in pieces:
            if p["prop"] != target or p.get("touch"):
                continue
            trial = dict(p, prop=want[0], touch=True)
            ax, ay, w, h = prop_box(trial)
            others = set(walls_here) | (set(prop_base(st)) if st else set())
            for q in pieces:
                if q is not p:
                    others |= set(prop_base(q))
            if ax >= x0 and ax + w <= x0 + fw and ay >= y0 - 1 and not (set(prop_base(trial)) & others):
                p.update(prop=want.pop(0), touch=True)
            break
    return pieces


def _layout_shift(rec, floor=0):
    """Floor tiles to move a pre-made layout by, when the room is bigger than the layout was drawn for: centred
    across, and down against the front wall so the door still opens onto it."""
    fw, fh = room_size(rec)
    lw, lh = LAYOUT_SIZE.get(_layout_key(rec, floor), (fw, fh))
    return max(0, (fw - lw) // 2), max(0, fh - lh)


def layout_walls(rec, floor=0):
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    out = []
    for e in LAYOUTS.get(_layout_key(rec, floor), []):
        if e[0] != "WALL":
            continue
        _w, xa, ya, xb, yb = e
        ox, oy = _layout_shift(rec, floor)
        for x in range(min(xa, xb), max(xa, xb) + 1):
            for y in range(min(ya, yb), max(ya, yb) + 1):
                out.append([x0 + ox + x, y0 + oy + y])
    return out


def check(rec, state=None, floor=0):
    """What's wrong with a room as it comes: pieces off the floor or overlapping each other or a wall, and a door or
    stairs you can't walk to from where you arrive. [] if it's all good (tools/qa_town.py runs it on every room)."""
    from collections import deque
    t = state or get_town()
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    bad, taken = [], {}
    ws = walls(rec, t, floor)
    for p in furniture(rec, t, floor):
        ax, ay, w, h = prop_box(p)
        if not (x0 <= p["x"] < x0 + fw and y0 <= p["y"] < y0 + fh) or ax < x0 - 1 or ax + w > x0 + fw + 1 or ay < y0 - 2:
            bad.append(f"{p['prop']} at {p['x'] - x0},{p['y'] - y0} is off the floor")
        for tile in prop_base(p):
            if tile in taken:
                bad.append(f"{p['prop']} at {p['x'] - x0},{p['y'] - y0} overlaps {taken[tile]}")
                break
            if tile in ws:
                bad.append(f"{p['prop']} at {p['x'] - x0},{p['y'] - y0} stands in a wall")
                break
            taken[tile] = p["prop"]
    tm = build(rec, t, floor)
    start = tm.arrival
    if start is None or not tm.is_walkable(*start):
        return bad + ["you'd arrive inside something"]
    seen = {start}
    q = deque([start])
    while q:
        x, y = q.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if (nx, ny) not in seen and tm.is_walkable(nx, ny):
                seen.add((nx, ny))
                q.append((nx, ny))
    for goal in list(tm.exit_tiles) + ([tm.stairs_tile] if tm.stairs_tile else []):
        if goal not in seen:
            bad.append(f"the way out at {goal[0] - x0},{goal[1] - y0} can't be reached")
    open_floor = sum(1 for x in range(x0, x0 + fw) for y in range(y0, y0 + fh) if tm.is_walkable(x, y))
    if len(seen) < open_floor * 0.85:
        bad.append(f"part of the room is shut off ({len(seen)} of {open_floor} tiles can be walked to)")
    return bad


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
    """The walls on this floor, as a set of tiles: the ones you've built, or the room's own if it comes furnished and
    you haven't changed them."""
    t = state or get_town()
    key = room_key(rec, floor)
    if key in t.interior_walls:
        return {tuple(w) for w in t.interior_walls[key]}
    if is_free_build(rec, t):
        return set()
    return {tuple(w) for w in layout_walls(rec, floor)}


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
    key = room_key(rec, floor)
    if key not in t.interior_walls:
        t.interior_walls[key] = [list(w) for w in walls(rec, t, floor)]
    t.interior_walls[key].append([int(x), int(y)])
    return None


def take_down_wall(rec, x, y, state=None, wallet=None, floor=0):
    t = state or get_town()
    key = room_key(rec, floor)
    if key not in t.interior_walls:
        t.interior_walls[key] = [list(w) for w in walls(rec, t, floor)]
    lst = t.interior_walls[key]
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
    # one tile's width out of the middle of the face, its full height: the same wall the room's back wall is, which is
    # drawn two tiles wide and two tall, so a tile of it is a column half its width (never stretched)
    w = face.width // 2
    face = face.crop((face.width // 4, 0, face.width // 4 + w, face.height)).resize((PX, 2 * PX))
    face.save(out_h)
    side = Image.open(ROOT / ART_WALLS / f"wall_{style}_side.png").convert("RGBA")
    tile = Image.new("RGBA", (PX, 2 * PX), (0, 0, 0, 0))
    sw = int(PX * 0.7)
    strip = side.resize((sw, 2 * PX))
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


# ---------------------------------------------------------------------- people inside (Kyle: "And we can have NPCs
# inside the inn and tavern too?")
#: settlers spend their evening inside the inn and their working morning inside their hall, and townsfolk work inside
#: their building (world/town/settlers._location, world/town/townsfolk._people). Where each one stands comes from here:
#: the worker's spot by the room's main counter or station first, then seats (the tiles beside stools, chairs, benches
#: and tables), then the rest of the open floor, nearest the middle.
SEATS = ("stool", "chair", "bench", "booth", "settee", "armchair", "table", "trestle", "card_table", "dice_barrel")
#: the piece a room's worker stands by (the innkeeper at the desk), else the first piece set out
WORKER_AT = {"inn": "ip_inn_desk", "strongroom": "ip_teller", "healer_house": "ip_apothecary"}
_SPOTS = {}


def people_spots(rec, state=None, floor=0):
    """Map tiles people can stand on in this room, best first: the worker's spot, then seats, then the open floor."""
    t = state or get_town()
    pieces = furniture(rec, t, floor)
    key = (rec["uid"], floor, rec["item"], repr(pieces), repr(sorted(walls(rec, t, floor))))
    if _SPOTS.get(rec["uid"], (None,))[0] == key:
        return _SPOTS[rec["uid"]][1]
    tm = build(rec, t, floor)
    W, H, x0, y0, fw, fh, dx, dw = frame(rec)
    keep_clear = {tm.arrival} | set(tm.exit_tiles)
    if tm.stairs_tile:
        keep_clear |= {tm.stairs_tile, (tm.stairs_tile[0] - 1, tm.stairs_tile[1])}
    keep_clear |= {(x, y0 + fh - 1) for x in range(dx - 1, dx + dw + 1)}      # the way in from the door

    def ok(xy):
        return xy not in keep_clear and tm.is_walkable(*xy) and x0 <= xy[0] < x0 + fw and y0 <= xy[1] < y0 + fh

    from world.town.catalog import kind_of
    out = []
    want = WORKER_AT.get(kind_of(rec["item"]))
    first = next((p for p in pieces if p["prop"] == want), None) or next((p for p in pieces if not p.get("fixed")), None)
    if first is not None:
        ax, ay, w, h = prop_box(first)
        for xy in [(first["x"], first["y"] + 1), (ax - 1, first["y"]), (ax + w, first["y"]), (first["x"] + 1, first["y"] + 1)]:
            if ok(xy):
                out.append(xy)
                break
    for p in pieces:
        if not any(s in p["prop"] for s in SEATS):
            continue
        ax, ay, w, h = prop_box(p)
        for xy in [(p["x"], p["y"] + 1), (ax - 1, p["y"]), (ax + w, p["y"])]:
            if ok(xy) and xy not in out:
                out.append(xy)
    cx, cy = x0 + fw / 2, y0 + fh / 2
    rest = sorted(((x, y) for x in range(x0, x0 + fw) for y in range(y0, y0 + fh) if ok((x, y)) and (x, y) not in out),
                  key=lambda xy: ((xy[0] - cx) ** 2 + (xy[1] - cy) ** 2, xy))
    out += rest
    _SPOTS[rec["uid"]] = (key, out)
    return out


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
