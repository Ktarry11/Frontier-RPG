"""
Hand-built: Sunnavang (276x232), level 60 (docs/sunnavang_brief.md, 27 Dec 2026). The first country of Thunvald's farm road.

THE PLACE. One farm. You come down in it on a burning zeppelin, and you're a day and a half getting out of the first field. The barley's as tall as an oak wood, and it's sown in rows, and you walk down between them with the light coming in from a long way up. The hedges are cliffs. There's a cabbage that somebody's lived in. All of it's laid out like a quilt, and it's
all just somebody's work: that one wants cutting, and that one's been cut, and that one's been plowed. There's one that's red. There's one with nothing in it but flowers.

    The Lying-Down ... where the zeppelin came down, and what it flattened (44,120)     The Standing Barley .. the rest of that field (west)
    Sunnavang ........ the farmyard (140,48)                                              The Cabbage Rows ..... (236,38)
    Tall Tom ......... a scarecrow, in the clover (136,118)                               The Duck Pond ........ (166,128)
    The Red Acre ..... (238,106)     The Stooks .. what's been cut (46,196)               The Furrows ........... and what's at the end of one (140,196)
    The Fallow ....... nothing's been put on it, not ever (236,190)

HARD CONTRACTS (world/homebrew_zones.py)
  (26, 128) <-> Durotar, by the zeppelin   (150, 34) <-> the Tithe Barn   (22, 200) <-> the Mole Run   (252, 24) <-> the Turnip Cellar
"""
import math

import numpy as np

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_sunnavang"
NAME, REGION = "Sunnavang", "Thunvald"
W, H = 276, 232
BARN, MOLE, CELLAR = "The Tithe Barn", "The Mole Run", "The Turnip Cellar"
DOORS = {(26, 128): ("Durotar", (34, 128)), (150, 34): (BARN, (150, 42)), (22, 200): (MOLE, (22, 208)), (252, 24): (CELLAR, (252, 32))}
CAVES = {(150, 34): ("ent_th_barn", 19, 20), (22, 200): ("ent_cc_warren", 9, 8), (252, 24): ("ent_exit_root_hollow", 9, 8)}
START = (46, 124)
SHEET = D.farm()
S = Shapes(W, H, 6201)
# ---- the hedges. Nobody planted them in a straight line, and somebody's been over them with a billhook as big as a bridge
HEDGE = S.many([S.stroke([(-10, 3), (60, 5), (140, 2), (210, 6), (290, 3)], 5.5, 2.0, seed=1), S.stroke([(-10, 229), (70, 227), (150, 230), (290, 227)], 5.5, 2.0, seed=2), S.stroke([(2, -10), (4, 80), (2, 160), (4, 240)], 5.0, 2.0, seed=3), S.stroke([(274, -10), (272, 70), (274, 150), (272, 240)], 5.0, 2.0, seed=4),
                S.stroke([(92, -6), (95, 40), (90, 96), (94, 160)], 3.6, 1.6, seed=5), S.stroke([(94, 160), (92, 196), (96, 238)], 3.4, 1.6, seed=6), S.stroke([(94, 86), (130, 82), (188, 86)], 3.6, 1.6, seed=7), S.stroke([(188, -6), (192, 40), (188, 86), (194, 140), (190, 158)], 3.6, 1.6, seed=8), S.stroke([(188, 68), (230, 72), (282, 68)], 3.4, 1.6, seed=9),
                S.stroke([(-6, 164), (40, 162), (94, 160), (140, 156), (190, 158)], 3.6, 1.6, seed=10), S.stroke([(190, 158), (186, 200), (190, 240)], 3.4, 1.6, seed=11), S.stroke([(190, 150), (236, 146), (284, 150)], 3.4, 1.6, seed=12)])
# ---- the barley: rows, and every row's a wood
_cos, _sin = math.cos(math.radians(12)), math.sin(math.radians(12))


def _row(k, x0, x1, half=3.4):
    y = -6 + k * 14.0
    return S.stroke([(x0, y - (x0 - 46) * .18), ((x0 + x1) / 2, y - ((x0 + x1) / 2 - 46) * .18 + 1.2), (x1, y - (x1 - 46) * .18)], half, 1.0, seed=100 + k * 3 + int(x0))


BARLEY = S.many([_row(k, a, b) for k in range(0, 13) for (a, b) in ((((10, 34), (45, 84)) if k % 3 == 0 else ((10, 56), (67, 85)) if k % 3 == 1 else ((12, 24), (35, 85))))])
SCAR = S.poly([(60, 60), (70, 66), (66, 84), (70, 104), (66, 124), (58, 140), (42, 146), (24, 142), (12, 130), (14, 114), (26, 104), (40, 98), (48, 80)], 2.2, 5, seed=40)     # it came in from the northeast, and it didn't stop all at once
BARLEY = BARLEY - SCAR.grow(1.5)
RED = S.many([S.stroke([(202, 86 + i * 11), (236, 84 + i * 11), (264, 86 + i * 11)], 2.7, .8, seed=60 + i) for i in range(6)])
RED_FIELD = S.poly([(196, 76), (268, 74), (268, 143), (198, 144)], 1.4, 6, seed=61)
CABBAGE = S.poly([(197, 10), (268, 10), (268, 64), (196, 64)], 1.4, 6, seed=62)
CAB_ROWS = S.many([S.stroke([(198, 16 + i * 10), (232, 15 + i * 10), (268, 17 + i * 10)], 2.4, .5, seed=70 + i) for i in range(5)])
MEADOW = S.poly([(98, 90), (184, 90), (188, 152), (98, 153)], 1.4, 6, seed=63)
POND = S.poly([(152, 120), (164, 112), (178, 116), (182, 130), (172, 142), (158, 140), (150, 132)], 1.4, 5, seed=64)
YARD = S.poly([(102, 28), (140, 22), (180, 28), (182, 62), (150, 76), (108, 72), (100, 50)], 2.0, 5, seed=65)
PLOWED = S.poly([(98, 162), (184, 163), (182, 224), (100, 224)], 1.4, 6, seed=66)
FURROWS = S.many([S.stroke([(104 + i * 8, 164), (106 + i * 8, 194), (103 + i * 8, 224)], 1.5, .4, seed=80 + i) for i in range(10)])
HOLE = S.poly([(130, 204), (138, 200), (147, 203), (149, 212), (141, 218), (132, 214)], 1.2, 4, seed=67)
LIP = HOLE.grow(3.2)
FALLOW = S.poly([(196, 156), (268, 155), (268, 222), (195, 222)], 1.4, 6, seed=68)
STUBBLE = S.poly([(8, 168), (88, 166), (88, 222), (8, 222)], 1.4, 6, seed=69)
SWATHE = S.many([S.stroke([(10, 172 + i * 9), (48, 170 + i * 9), (88, 173 + i * 9)], 2.0, .4, seed=90 + i) for i in range(6)])
BURNT = S.ell(40, 122, 19, 14, 0, 2.0, 71)
ROADS = {"out": ([(44, 124), (62, 110), (74, 92), (84, 70), (92, 58), (104, 54)], 2.4), "yard": ([(104, 54), (124, 56), (146, 52), (168, 54), (190, 52)], 2.6), "barn": ([(146, 52), (150, 42)], 2.4), "cab": ([(190, 52), (210, 40), (236, 38), (252, 32)], 2.0), "south": ([(124, 56), (120, 84), (116, 108), (118, 134), (122, 158), (120, 176)], 2.2), "west": ([(118, 134), (92, 136), (72, 134), (50, 130)], 2.0), "tom": ([(116, 108), (136, 118), (150, 110)], 1.8),
         "east": ([(168, 54), (172, 84), (178, 104), (192, 112), (206, 114), (236, 110), (262, 112)], 2.2), "fal": ([(236, 110), (238, 130), (236, 148), (234, 172), (238, 192)], 2.0), "fur": ([(120, 176), (120, 196), (126, 208)], 1.8), "join": ([(120, 196), (150, 192), (188, 188), (214, 190), (238, 192)], 2.0), "stook": ([(120, 176), (94, 190), (66, 194), (40, 202), (22, 208)], 2.0)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=HOLE, water=POND, water_deep=3.0, wood=BARLEY, clear=YARD + MEADOW + PLOWED + FALLOW + STUBBLE + SCAR + CABBAGE, rock=HEDGE)
CLEARINGS = [(150, 42, 14, 5), (22, 208, 12, 5), (252, 32, 10, 5), (44, 122, 18, 14), (140, 54, 34, 10), (34, 128, 8, 5)]
BLUEBELL_PATCHES = [(236, 190, 30, 28), (128, 122, 18, 14)]
TRODDEN = [(140, 54, 28, 8), (44, 124, 14, 10)]
LIFT, TINT = (1.22, 1.14), (1.05, 1.0, .92)
NPC_POSITIONS = {"snv_innkeeper": (120, 52), "snv_shop": (166, 50), "snv_smith": (174, 58), "snv_farmer": (138, 58), "snv_wife": (130, 62), "snv_daughter": (156, 60), "snv_captain": (50, 118), "snv_mate": (38, 112), "snv_cook": (54, 130)}
SUBZONES = [("The Standing Barley", 8, 8, 82, 150, None), ("The Lying-Down", 14, 98, 56, 48, None), ("Sunnavang", 100, 20, 84, 56, None), ("The Cabbage Rows", 194, 8, 74, 58, None), ("Tall Tom", 98, 90, 50, 62, None), ("The Duck Pond", 148, 90, 38, 62, None), ("The Red Acre", 196, 74, 72, 70, None), ("The Stooks", 8, 166, 82, 58, None), ("The Furrows", 98, 162, 86, 62, None), ("The Fallow", 194, 154, 74, 68, None)]
NO_TREES = [(140, 48, 46, 30), (140, 120, 48, 34), (140, 192, 46, 34), (232, 190, 40, 36), (46, 196, 44, 32), (42, 122, 28, 24), (232, 38, 40, 30), (232, 110, 40, 38)]
CHEST_SPOTS = [(18, 20), (78, 150), (108, 220), (262, 214), (206, 60), (262, 82), (12, 90), (180, 96)]
NPCS = {"cabbage": (228, 44), "tom": (128, 124), "pond": (150, 142), "red": (206, 116), "fallow": (230, 196), "furrow": (124, 214), "stook": (54, 200)}
SPOTS = {"crash": [46, 128], "crash_b": [58, 122], "yard": [142, 60], "tom": [140, 126], "pond": [146, 128], "red_a": [220, 104], "red_b": [250, 126], "fallow": [244, 200], "fallow_b": [212, 178], "furrow": [126, 206], "furrow_b": [156, 180], "stook": [44, 188], "stook_b": [74, 208], "cab": [216, 28], "cab_b": [246, 52], "row_a": [30, 50], "row_b": [62, 37], "row_c": [30, 78]}


def _barley(L):
    """An ear on every stalk that the rows have got room for, at the height that it really is."""
    near = SCAR.grow(3)
    for k in range(0, 13):
        spans = ((10, 34), (45, 84)) if k % 3 == 0 else ((10, 56), (67, 85)) if k % 3 == 1 else ((12, 24), (35, 85))
        for a, b in spans:
            x = a + 3
            while x < b - 1:
                y = -6 + k * 14.0 - (x - 46) * .18
                if 14 < y < 158 and float(np.ravel(near(np.array([[float(x)]]), np.array([[float(y)]])))[0]) < 0:
                    D.on_top(L, "cs_sky_wheat", int(x), int(y + 3), 11 + (int(x) * 7 + k) % 4)
                x += 6


def dress(L):
    _barley(L)
    # ---- the Lying-Down: a zeppelin, on its side, and what the crew have made out of the rest of it
    K.put(L, [("zeppelin_orc", 32, 118, 21), ("si_tent_large", 54, 112, 7), ("dw_wagon_wreck", 44, 134, 5), ("vot_crate_stack", 58, 126, 3), ("dh_barrels", 34, 134, 3), ("cs_camp_kettle", 48, 124, 3), ("vot_crate_stack", 24, 112, 3), ("kw_bell_post", 62, 118, 5), ("cs_washing_line", 52, 138, 5)], nudge=6)
    # ---- the farmyard. It's a farmyard. The gate's as high as Orgrimmar's
    K.put(L, [("th_longhouse", 118, 46, 17), ("th_stable", 172, 46, 14), ("th_cottage", 106, 64, 11), ("th_smithy", 178, 66, 13), ("th_giant_cart", 134, 46, 9), ("th_feast_table", 140, 66, 8), ("th_feast_table", 152, 68, 8), ("th_fire_pit", 146, 60, 7), ("th_beehive", 112, 74, 6), ("th_beehive", 120, 76, 6), ("th_barrel_and_mug", 126, 56, 6), ("th_barley_sheaf", 164, 38, 8), ("th_barley_sheaf", 136, 36, 8), ("th_gong", 162, 62, 8), ("th_red_jars", 178, 40, 7)], road_ok=True, nudge=6)
    # ---- the cabbages: you could keep a family in one, and there's one that does
    K.put(L, [("cs_sky_cabbage", x, y, h) for x, y, h in ((204, 22, 10), (218, 20, 9), (234, 22, 11), (206, 34, 9), (222, 34, 11), (262, 38, 10), (204, 48, 11), (238, 50, 10), (252, 48, 9), (264, 56, 10), (212, 60, 9), (228, 60, 10), (246, 62, 11))] + [("cs_hay_cart", 226, 50, 5), ("cs_camp_kettle", 232, 46, 3)], nudge=5)
    # ---- the clover, and Tall Tom, and the ducks
    D.on_top(L, "ek_scarecrow", 138, 122, 27)
    K.put(L, [("th_beehive", 106, 98, 6), ("th_beehive", 112, 102, 6), ("th_barley_sheaf", 176, 98, 6), ("th_tarred_logs", 146, 146, 6), ("th_giant_cart", 106, 146, 9)], nudge=6)
    # ---- the Red Acre: it wasn't sown any different
    for i in range(6):
        for x in range(203, 264, 9):
            K.put(L, [("th_red_barley", x + (i % 2) * 4, 89 + i * 11, 10 + (x + i) % 3)], nudge=2)
    K.put(L, [("th_red_heap", 200, 126, 8), ("th_red_jars", 200, 106, 8), ("th_giant_cart", 208, 124, 9), ("th_red_heap", 262, 118, 8)], nudge=5)
    # ---- the Stooks
    K.put(L, [("th_barley_sheaf", x, y, 9) for x, y in ((16, 180), (32, 176), (50, 178), (68, 176), (82, 182), (26, 190), (62, 190), (80, 198), (36, 214), (54, 212), (72, 218), (14, 218))] + [("cs_haystack", 46, 206, 12), ("th_giant_cart", 66, 204, 9)], nudge=5)
    # ---- the Furrows: he unhitched the oxen, and he's not been back for the plow
    K.put(L, [("th_great_anchor", 138, 198, 13), ("th_tarred_logs", 128, 196, 6), ("th_worn_statue", 176, 218, 8), ("th_barrel_and_mug", 116, 206, 5)], nudge=5)
    # ---- the Fallow: a small old stone, and a small old hut
    K.put(L, [*[("cs_sky_wheat", x, y, 3) for y in (194, 199, 204, 209) for x in range(222, 254, 5)], ("th_cottage", 240, 184, 10), ("th_runestone", 212, 204, 7), ("th_beehive", 226, 182, 5), ("th_beehive", 256, 200, 5), ("th_wind_pine", 262, 170, 11), ("th_wind_pine", 204, 214, 10)], nudge=6)


dress_module(globals(), SPEC, rock_h=6.4, chasm_d=8.0, dark=0.0, deep_col=(150, 190, 235), sunk=[(LIP, .6), (FURROWS, .35)],
             ground=[("yard", g("rutted_path", 1.10), YARD, 4.0, 3.0, False), ("meadow", g("clover", 1.18), MEADOW, 4.2, 2.4, False), ("cab", g("plowed", 1.04), CABBAGE, 3.6, 1.6, False), ("cabr", g("clover", 1.05, .9), CAB_ROWS, 3.0, 1.2, False), ("redf", g("red_clay", .96), RED_FIELD, 4.0, 1.8, False), ("plow", g("plowed", 1.12), PLOWED, 3.8, 1.6, False), ("furr", g("rutted_path", 1.30), FURROWS, 4.6, .9, False),
                     ("fallow", g("flower_turf", 1.16), FALLOW, 4.4, 2.0, False), ("stub", g("stubble", 1.18), STUBBLE, 4.0, 1.6, False), ("swathe", g("gold_grass", 1.24, 1.05, (1.05, 1.0, .85)), SWATHE, 3.4, 1.2, False), ("scar", g("gold_grass", 1.02), SCAR, 3.4, 2.4, False), ("burnt", g("ember_ash", .92, .6), BURNT, 4.2, 4.0, False), ("lip", g("cracked_clay", .96), LIP, 4.4, 1.0, False)],
             floor=[("hedge", g("root_moss", 1.12), HEDGE), ("down", g("open_sky", 1.4), HOLE)],
             shades=[(BARLEY.grow(3), (.80, .84, .92), .5)], glows=[(HOLE, (170, 210, 255), 5.0, .4), (S.many([S.ell(146, 59, 2, 2), S.ell(48, 124, 2, 2)]), (255, 180, 100), 6.0, .22), (RED, (255, 70, 40), 5.0, .10)])
D.K.install(globals(), SPEC, "It's a wood, and it's gold, and all of the trees are the same. They go up and up without a branch on them. There's a light wind in the tops, and it sounds like the sea. You put your hand on one, and it's hollow, and it's got a joint in it like a finger. You look up for a while before you understand. It's got an ear on it. It's barley.", 62011, D.FARM_TREES, D.FARM_CLUTTER, spacing=13, grove_keep=.10)
