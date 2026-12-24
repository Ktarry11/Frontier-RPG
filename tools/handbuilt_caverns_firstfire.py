"""
Hand-built First Fire (124x106), level 60: the first town there ever was (docs/caverns_of_time_brief.md, 24 Dec 2026).

THE FIRE ON THE WATER. Oryon lit it in the middle of a lake, because nobody had told either of them that you couldn't. It's been alight ever since,
on a flat stone with the water going round it, and people came and sat down on the bank. Then somebody put a skin up over a stick to keep the dew off. So the
town goes round the lake, and every door in it faces the fire.

    The Way In ........... east (120,54): out to the Ring of First Fire
    The Fire ............. the middle (60,52), out along the stepping stones
    The First Doors ...... round the bank: the inn, the first shop, the first bench
    The Shell Beach ...... west (14,60)
    The Fern Beds ........ north: where things are grown on purpose for the first time

HARD CONTRACTS (world/portal_manager.py): (120, 54) <-> The Unnamed Shore
"""
from tools import caverns_kit as K
from tools.handbuilt_caverns_shore import CLUTTER, SHEET, TREES, _M  # noqa: F401
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/caverns/baked_firstfire"
NAME = "First Fire"
W, H = 124, 106
DOORS = {(120, 54): ("The Unnamed Shore", (115, 54))}
START = (115, 54)
S = Shapes(W, H, 171)
LAKE = S.ell(60, 52, 20, 15, 0, 1.6, 1)
STONE = S.many([S.ell(60, 51, 6.4, 4.8, 0, 0.7, 2)] + [S.ell(x, y, 1.9, 1.5, 0, 0.3, 3 + i) for i, (x, y) in enumerate(((60, 58), (61, 61.4), (60, 64.6), (61, 67.6)))]
                + [S.stroke([(60, 54), (61, 61), (60, 69)], 1.3, 0.2, seed=9)])
SEA = S.poly([(-6, 34), (6, 38), (13, 48), (11, 60), (16, 72), (10, 84), (14, 96), (8, 112), (-6, 112)], 2.0, smooth=True, seed=10)
BANK = LAKE.grow(8.0) - LAKE
BEDS = S.many([S.rect(38 + 13 * i, 12, 47 + 13 * i, 19, 0.6, 20 + i) for i in range(4)])
ROCK = S.many([S.stroke([(92, -4), (100, 10), (112, 14), (128, 12)], [10, 8, 7, 8], 1.4, seed=30), S.stroke([(128, 82), (112, 84), (100, 94), (96, 110)], [9, 7, 7, 9], 1.4, seed=31),
               S.stroke([(-4, 10), (12, 10), (22, 2)], [8, 6, 6], 1.4, seed=32)])
ROADS = {"in": ([(122, 54), (104, 54), (90, 54)], 2.4), "north": ([(90, 54), (82, 36), (60, 28), (38, 36), (30, 54)], 2.2), "south": ([(90, 54), (82, 70), (60, 78), (38, 70), (30, 54)], 2.2),
         "beach": ([(30, 54), (18, 58)], 2.0), "beds": ([(60, 28), (60, 20)], 1.8), "fire": ([(60, 78), (60, 69)], 2.0), "wood": ([(82, 70), (92, 80), (86, 94)], 1.8)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 3, "south": 3, "east": 4},
                gaps=[("ell", 120, 54, 8, 7)], fords=[], thicket=None, rock=ROCK, water=(LAKE - STONE) + SEA, water_deep=3.0)
CLEARINGS = [(60, 52, 36, 32), (112, 54, 10, 8)]
BLUEBELL_PATCHES = [(104, 38, 9, 6), (30, 88, 10, 6)]
TRODDEN = [(60, 76, 22, 5), (90, 54, 6, 8)]
LIFT, TINT = (1.08, 1.32), (1.02, 1.03, 0.96)
NPC_POSITIONS = {"cft_innkeeper": (40, 74), "cft_shop": (80, 74), "cft_smith": (88, 44), "cft_firekeeper": (57, 50), "cft_potter": (36, 36), "cft_gardener": (52, 22), "cft_boat": (20, 62), "cft_teller": (70, 80),
                 "cft_painter": (100, 60), "cft_dog": (50, 80), "cft_hunter": (108, 50)}
CAVES = {(120, 54): ("ent_gate_kodo_tusks", 9, 8)}
SUBZONES = [("The Way In", 96, 40, 28, 28, None), ("The Fire", 40, 36, 40, 32, None), ("The First Doors", 24, 24, 74, 62, None), ("The Shell Beach", 0, 34, 24, 66, None), ("The Fern Beds", 30, 2, 62, 24, None)]
NO_TREES = [(60, 52, 40, 34), (112, 54, 11, 8)]
CHEST_SPOTS = []


def dress(L):
    K.put(L, [("stv_cookfire_orc", 60, 49, 6)], nudge=2, road_ok=True)
    K.put(L, [("br_tauren_tipi", 38, 68, 11), ("br_tauren_tipi", 82, 68, 10), ("br_tauren_tipi", 30, 44, 9), ("br_tauren_tipi", 44, 30, 9), ("br_tauren_tipi", 76, 30, 9), ("br_tauren_tipi", 94, 36, 9), ("mu_split_tent", 26, 62, 7), ("mu_split_tent", 70, 86, 7),
              ("mu_split_tent", 46, 86, 7), ("mu_split_tent", 96, 66, 7)], nudge=4)
    K.put(L, [("stv_hide_rack", 30, 72, 5), ("stv_hide_rack", 88, 80, 5), ("wt_stone_cairn", 92, 48, 4), ("moj_forge", 86, 40, 5), ("stv_tusk_arch", 60, 90, 9), ("mu_kodo_ribcage", 104, 72, 6), ("stv_troll_baskets", 78, 80, 3), ("ash_log_pile", 34, 82, 3),
              ("stv_cookfire_orc", 46, 76, 3), ("goods_table", 76, 76, 4), ("stv_shells", 18, 70, 2), ("wt_rowboat", 22, 78, 4), ("stv_hide_rack", 24, 52, 5)], nudge=5)
    K.put(L, [("az_giant_clam", 10, 58, 4), ("stv_turtle_shell", 12, 82, 4), ("stv_driftwood", 16, 44, 3)], solid=False, shore_ok=True)
    K.flat(L, [("mg_garden_beds", 42, 17, 4), ("mg_garden_beds", 55, 17, 4), ("mg_garden_beds", 68, 17, 4), ("mg_garden_beds", 81, 17, 4)])


dress_module(globals(), SPEC, rock_h=2.6,
             ground=[("bank", ("shimmering_flats/materials/tan_sand_gold.png", 0.94, 0.58, (1.05, 0.98, 0.95)), BANK, 3.0, 2.6), ("strand", ("shimmering_flats/materials/tan_sand_gold.png", 0.94, 0.58, (1.05, 0.98, 0.95)), SEA.grow(6.0), 3.4, 3.4),
                     ("stone", (_M + "mg_pebbles.png", 1.1, 0.8, (1.05, 1.0, 0.94)), STONE, 9.0, 0.8), ("beds", (_M + "mg_garden_loam.png", 1.0, 0.95), BEDS, 4.0, 0.8, True)],
             glows=[(S.ell(60, 51, 5, 4), (255, 180, 90), 9.0, 0.42), (LAKE, (255, 214, 150), 3.0, 0.10)])
K.install(globals(), SPEC, "There's a fire burning in the middle of the lake, and the water doesn't seem to mind. Everybody's door faces it.", 9361, TREES, CLUTTER, spacing=7.0, grove_keep=0.5)
_generate = generate                                    # noqa: F821  (install puts it here)


def generate():
    z = _generate()
    z.is_town = True
    return z
