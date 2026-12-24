"""
Hand-built The Last Open Shop (116x104), level 60: the yard behind Old Gorrum's (docs/caverns_of_time_brief.md, 24 Dec 2026).

THE BACK YARD. Everybody thinks that there's one old orc left in Orgrimmar, and that he's got a shop. Go in, past the rope and the nails and the very nice hat, and
out through the back. There's a square there, with houses all round it, and an oak that came up through the middle of the old auction house and took the roof with it. The
upstairs windows open onto the branches now. Forty people live here. They hang their washing on the tree.

    The Back Door ........ south (58,100): into the shop, and out to the city
    The Oak .............. the middle (58,48): the old auction house, with a tree in it
    Washing Row .......... west (20,50)
    The Allotments ....... north (58,14)
    The Dry Dock ......... east (96,52): where the stream comes through, and somebody's building a boat

HARD CONTRACTS (world/portal_manager.py): (58, 100) <-> The Grown-Over City
"""
from tools import caverns_kit as K
from tools.handbuilt_caverns_grown import CLUTTER, SHEET, TREES, _F, _O, _P  # noqa: F401
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/caverns/baked_openshop"
NAME = "The Last Open Shop"
W, H = 116, 104
DOORS = {(58, 100): ("The Grown-Over City", (58, 95))}
START = (58, 95)
S = Shapes(W, H, 191)
YARD = S.many([S.rect(14, 24, 102, 76, 2.0, 1), S.stroke([(58, 74), (58, 106)], [12, 9], 1.2, seed=2), S.ell(58, 16, 34, 12, 0, 2.0, 3)])
ROCK = S.outside(YARD)
#: the old auction house: a square of flagstones, broken where the oak came up
FLOOR = S.rect(42, 36, 74, 62, 0.4, 4)
ROOTS = S.many([S.stroke([(58, 48), (46, 42), (36, 44), (26, 38)], [3.0, 1.8, 1.2, 0.5], 0.8, seed=5), S.stroke([(58, 48), (70, 40), (80, 42), (90, 34)], [3.0, 1.8, 1.2, 0.5], 0.8, seed=6), S.stroke([(58, 48), (48, 58), (40, 66), (30, 68)], [3.0, 1.8, 1.2, 0.5], 0.8, seed=7),
                S.stroke([(58, 48), (68, 58), (74, 68), (84, 70)], [3.0, 1.8, 1.2, 0.5], 0.8, seed=8), S.ell(58, 47, 4, 3)])
STREAM = S.stroke([(100, 20), (93, 34), (96, 50), (90, 62), (94, 80)], [2.4, 2.2, 3.4, 2.4, 2.2], 0.8, smooth=True, seed=9)
BEDS = S.many([S.rect(30 + 12 * i, 9, 39 + 12 * i, 14, 0.6, 20 + i) for i in range(5)])
ROADS = {"in": ([(58, 102), (58, 84), (58, 72)], 2.8), "ring_w": ([(58, 72), (36, 70), (26, 50), (34, 32), (58, 28)], 2.4), "ring_e": ([(58, 72), (76, 70), (84, 52), (80, 34), (58, 28)], 2.4), "beds": ([(58, 28), (58, 17)], 2.0), "dock": ([(84, 52), (90, 51), (100, 50)], 2.0)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 58, 100, 6, 6)], fords=[(90, 51, 4)], thicket=None,
                rock=ROCK, water=STREAM - S.ell(90, 51, 5, 2.6), water_deep=9.0)
CLEARINGS = [(58, 50, 46, 30), (58, 94, 8, 8)]
BLUEBELL_PATCHES = [(22, 70, 7, 4)]
TRODDEN = [(58, 74, 14, 5), (30, 50, 6, 10)]
LIFT, TINT = (1.06, 1.20), (1.03, 1.02, 0.92)
NPC_POSITIONS = {"cos_innkeeper": (36, 66), "cos_grocer": (76, 66), "cos_smith": (32, 34), "cos_washer": (24, 54), "cos_climber": (62, 54), "cos_boat": (98, 56), "cos_beans": (46, 16), "cos_mayor": (58, 68), "cos_drummer": (70, 32), "cos_wolf": (58, 82),
                 "cos_reader": (46, 40), "cos_hunter": (61, 89)}
CAVES = {(58, 100): ("ent_exit_tower_door", 6, 6)}
SUBZONES = [("The Back Door", 44, 78, 28, 26, None), ("The Oak", 40, 34, 36, 30, None), ("Washing Row", 12, 26, 28, 50, None), ("The Allotments", 24, 2, 68, 24, None), ("The Dry Dock", 78, 26, 28, 54, None)]
NO_TREES = [(58, 50, 48, 30), (58, 92, 9, 12), (58, 14, 34, 10)]
CHEST_SPOTS = []


def dress(L):
    K.put(L, [("fe_giant_tree", 58, 48, 22)], nudge=3, road_ok=True)
    K.put(L, [("orc_house_large", 24, 44, 10), ("orc_townhouse", 20, 64, 9), ("orc_house_large", 40, 32, 9), ("orc_covered_market", 80, 64, 8), ("orc_townhouse", 78, 30, 9), ("orc_barracks_longhouse", 36, 62, 10), ("orc_wyvern_roost", 96, 34, 8), ("orc_smokehouse", 98, 66, 8)], nudge=5)
    K.put(L, [("moj_forge", 28, 32, 4), ("pw_drying_net", 24, 58, 5), ("pw_drying_net", 34, 50, 5), ("orc_town_well", 70, 74, 4), ("wt_rowboat", 102, 54, 5), ("na_beam_stack", 98, 48, 3), ("goods_table", 76, 70, 4), ("gs_crates", 84, 74, 3), ("stv_troll_war_drum", 68, 34, 4),
              ("stv_cookfire_orc", 48, 72, 3), ("dw_mess_table", 44, 74, 3), ("ud_broken_column", 44, 38, 5), ("ud_broken_column", 72, 38, 5), ("ud_broken_column", 44, 60, 5), ("ud_broken_column", 72, 60, 5), ("dm_bookcase", 48, 38, 4), ("stv_crate_stack", 52, 84, 3),
              ("gs_lantern_post", 52, 78, 5), ("gs_lantern_post", 64, 78, 5), ("gs_lantern_post", 30, 42, 5), ("gs_lantern_post", 84, 42, 5), ("gs_lantern_post", 50, 26, 5), ("gs_lantern_post", 66, 26, 5), ("gs_lantern_post", 30, 72, 5), ("sk_fruit_tree", 88, 20, 7), ("sk_fruit_tree", 28, 20, 7)], nudge=5)
    K.flat(L, [("mg_garden_beds", 34 + 12 * i, 13, 4) for i in range(5)])


dress_module(globals(), SPEC, rock_h=3.0,
             ground=[("flags", (_P + "pl_mossy_flag.png", 0.95, 0.8, (1.04, 1.0, 0.9)), FLOOR, 4.0, 0.5, True), ("beds", ("moonglade/ground/mg_garden_loam.png", 0.9, 0.9), BEDS, 4.0, 0.8, True), ("roots", ("worldtree/ground/wt_root_bark.png", 0.9, 0.9), ROOTS, 9.0, 0.8, True)],
             glows=[(S.ell(58, 72, 10, 5), (255, 200, 120), 9.0, 0.22), (S.ell(58, 48, 14, 10), (255, 240, 180), 10.0, 0.14)])
K.install(globals(), SPEC, "There's a whole square back here, with washing out. An oak's come up through the old auction house, and somebody's hung a swing on it.", 9381, TREES, CLUTTER, spacing=7.0, grove_keep=0.4)
_generate = generate                                    # noqa: F821  (install puts it here)


def generate():
    z = _generate()
    z.is_town = True
    return z
