"""
Hand-built: Isbrodd (252x308), level 60 (docs/isbrodd_brief.md, 27 Dec 2026). The third of the four far countries.

THE PLACE. It's a mountain. It's flowers at the bottom, and it's rock in the middle, and it's snow at the top, and there's sky down both sides of it. Everybody's tied to somebody. There's a hut up there, at the end, and it's got a book in it that you sign, and there's a notice on the door to say that there's nothing to see.

    The Flower Alp ...... up out of Regndal, and it hums (126,270)       Taubo .............. the town. It's on three shelves, and there's a rope round it (126,208)
    The Switchbacks ..... left, and right, and left (126,170)           The Halfway Stone ... you're allowed to turn round here (74,166)
    The Pin ............. somebody's put a nail in the mountain (190,160)       The Blue Fall ....... it's a river, and it's in no hurry (72,122)
    The Shoulder ........ (164,112)                                      The Last Hut ........ (126,84)
    The Knife ........... don't look left, and don't look right (126,52)         The Top ............. (126,22)

HARD CONTRACTS (world/homebrew_zones.py)
  (126, 296) <-> Regndal   (126, 80) <-> the Last Hut   (56, 110) <-> the Ice Chimney   (190, 104) <-> the Nest
"""
import math

import numpy as np

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_isbrodd"
NAME, REGION = "Isbrodd", "Thunvald"
W, H = 252, 308
HUT, CHIMNEY, NEST = "The Last Hut", "The Ice Chimney", "The Nest Under the Ledge"
DOORS = {(126, 296): ("Regndal", (126, 288)), (126, 80): (HUT, (126, 89)), (56, 110): (CHIMNEY, (60, 118)), (190, 104): (NEST, (190, 112))}
CAVES = {(126, 296): ("ent_gate_standing_stones", 9, 8), (126, 80): ("ent_isb_last_hut", 14, 12), (56, 110): ("ent_exit_ice_tunnel", 9, 8), (190, 104): ("ent_exit_cave_daylight", 9, 8)}
START = (126, 284)
_FE = "feralas/ground/fe_"
SHEET = K.sheet(forest_floor=g("clover", 1.30, .85, (1.04, 1.02, .84)), forest_grass=g("flower_turf", 1.28, .95), fern_floor=g("clover", 1.04, .8), root_earth=g("rutted_path", 1.0, .7), needle_mulch=g("clover", .96, .8), bluebell=g("flower_turf", 1.22, 1.0), road_centre=g("scree", 1.44, .45, (1.04, 1.0, .94)), road_edge=g("scree", 1.12, .5),
                lake_shallow=(_FE + "sea_shallow.png", 1.12, .8), lake_deep=(_FE + "sea_shallow.png", .86, .9), stream_bed=g("river_stones", 1.0), lake_mud=g("river_stones", .9), beach=g("river_stones", 1.1, .7), wet_sand=g("river_stones", .9, .7),
                rocky_ground=g("scree", 1.14, .6), canopy=g("clover", .58, .8), cliff_a=g("scree", 1.12, .5, (.98, 1.0, 1.04)), cliff_b=g("block_wall", .92, .4, (.96, 1.0, 1.06)))
_T = D._T
ALP_TREES = {"big": [_T("th_wind_pine", 11)], "mid": [_T("th_wind_pine", 8), _T("mg_shore_boulders", 4)], "small": [_T("asp_grass_tussock", 2), _T("asp_ferns", 2)], "woods": [_T("th_wind_pine", 12), _T("th_wind_pine", 10), _T("th_wind_pine", 8)]}
ALP_CLUTTER = [(0.008, 18, "asp_grass_tussock", 2, K.where("asp_grass_tussock"))]
S = Shapes(W, H, 16101)
_in = lambda A, B: A - (A - B)      # noqa: E731
# ---- the sky, down both sides. The mountain's what's left in the middle
WESTSKY = S.poly([(-20, -20), (112, -20), (112, 14), (110, 34), (118, 46), (118, 60), (100, 70), (74, 78), (52, 88), (36, 100), (28, 120), (30, 142), (20, 164), (14, 190), (-20, 206)], 2.6, 5, seed=1)
EASTSKY = S.poly([(272, -20), (140, -20), (140, 14), (142, 34), (134, 46), (134, 60), (152, 70), (180, 76), (204, 86), (220, 100), (226, 122), (216, 140), (232, 156), (238, 184), (272, 204)], 2.6, 5, seed=2)
VOID = S.many([WESTSKY, EASTSKY])
LIP = VOID.grow(3.2) - VOID
# ---- rock from the town up, and snow from the Halfway Stone up
ROCK = S.poly([(-10, 226), (30, 214), (62, 224), (92, 216), (126, 224), (160, 214), (196, 224), (226, 212), (264, 222), (264, -10), (-10, -10)], 3.4, 5, seed=3)
SNOW = S.poly([(-10, 172), (40, 160), (76, 150), (104, 158), (130, 146), (162, 154), (196, 142), (264, 152), (264, -10), (-10, -10)], 4.0, 5, seed=4)
HIGH = S.poly([(-10, 104), (70, 98), (126, 104), (190, 92), (264, 98), (264, -10), (-10, -10)], 3.4, 5, seed=5)
STREAKS = S.many([S.stroke([(x, y), (x + dx * .5 + 2, y + 9), (x + dx, y + 19)], 1.4, .7, seed=10 + i) for i, (x, y, dx) in enumerate(((44, 156, -6), (92, 158, -5), (112, 150, -3), (146, 150, 4), (176, 148, 6), (206, 148, 6), (64, 152, -7), (222, 150, 5)))])
# ---- the town's three shelves, with the walls that hold them up
SHELF1 = S.poly([(78, 214), (174, 214), (180, 226), (166, 234), (88, 234), (72, 226)], .9, 6, seed=20)
SHELF2 = S.poly([(88, 197), (164, 197), (170, 206), (160, 212), (92, 212), (82, 206)], .9, 6, seed=21)
SHELF3 = S.poly([(100, 181), (152, 181), (156, 189), (148, 195), (104, 195), (96, 189)], .9, 6, seed=22)
WALLS = S.many([S.stroke([(74, 227), (90, 234.4), (164, 234.4), (178, 227)], .8, .1, seed=23), S.stroke([(84, 207), (93, 212.4), (159, 212.4), (168, 207)], .8, .1, seed=24), S.stroke([(98, 190), (105, 195.4), (147, 195.4), (154, 190)], .8, .1, seed=25)])
STAIRS = S.many([S.poly([(122, 232), (130, 232), (130, 238), (122, 238)], .1, 9, seed=26), S.poly([(122, 211), (130, 211), (130, 217), (122, 217)], .1, 9, seed=27), S.poly([(122, 194), (130, 194), (130, 200), (122, 200)], .1, 9, seed=28)])
# ---- the rope. It goes right round, and it goes right up
ROPE = S.many([S.stroke([(68, 236), (62, 214), (76, 192), (92, 176), (126, 173), (160, 176), (176, 192), (190, 214), (184, 236), (126, 242), (68, 236)], .42, .5, seed=30), S.stroke([(126, 173), (166, 168), (86, 160), (150, 146), (100, 134), (140, 122), (112, 108), (126, 92)], .42, .3, seed=31), S.stroke([(126, 76), (125, 60), (127, 44), (126, 28)], .42, .2, seed=32)])
# ---- the Pin: it's as big as the market, and it goes right in
PIN = S.ell(192, 162, 17, 13, 0, .3, 40)
PINHEX = S.poly([(192 + 13.6 * math.cos(math.pi * k / 3), 162 + 10.4 * math.sin(math.pi * k / 3)) for k in range(6)], .1, 9, seed=41)
PINEYE = S.ell(192, 162, 6, 4.6, 0, .2, 42)
PINCRACKS = S.many([S.stroke(p, .5, .3, seed=43 + i) for i, p in enumerate(([(177, 170), (166, 178), (162, 188)], [(180, 152), (170, 146), (160, 146)], [(196, 176), (200, 188), (196, 196)], [(204, 152), (208, 144), (204, 134)]))])
CHAIN = S.many([S.ell(214 + 13 * k, 160 - 3 * k, 8.4, 5 if k % 2 else 3.2, -14, .2, 50 + 2 * k) - S.ell(214 + 13 * k, 160 - 3 * k, 5.4, 2.6 if k % 2 else 1.0, -14, .2, 51 + 2 * k) for k in range(4)])
# ---- the Blue Fall: ice, and it's stopped halfway through
FALL = S.poly([(62, 92), (88, 90), (96, 104), (90, 120), (98, 134), (88, 148), (66, 150), (56, 138), (60, 122), (52, 108)], 1.8, 5, seed=60)
SERACS = _in(S.many([S.stroke([(50, 96 + 7 * k), (74, 99 + 7 * k + 2 * math.sin(k)), (100, 95 + 7 * k)], .7, .7, seed=61 + k) for k in range(8)]), FALL)
CREV = _in(S.many([S.stroke([(64, 103 + 14 * k), (76, 105 + 14 * k), (88, 102 + 14 * k)], .8, .3, seed=70 + k) for k in range(3)]), FALL)
# ---- the Knife, and the Top
KNIFE = S.stroke([(126, 74), (125, 58), (127, 44), (126, 30)], 4.8, .7, seed=80)
KNIFELINE = S.stroke([(126, 72), (125, 58), (127, 44), (126, 32)], .5, .3, seed=81)
TOP = S.ell(126, 20, 12.4, 9.4, 0, .8, 82)
TOPRING = S.ell(126, 20, 10.4, 7.8, 0, .3, 83) - S.ell(126, 20, 9.2, 6.8, 0, .3, 84)
APRON = S.poly([(104, 82), (148, 82), (156, 94), (140, 102), (112, 102), (96, 94)], 1.4, 5, seed=85)
TARN = S.ell(196, 262, 13, 8, 0, 1.2, 90)
BROOK = S.stroke([(80, 150), (62, 176), (40, 200), (46, 232), (64, 252), (58, 280), (62, 312)], 1.5, .7, seed=91)
MEADOWS = S.many([S.ell(x, y, a, b, 0, 2.4, 95 + i) for i, (x, y, a, b) in enumerate(((36, 262, 20, 11), (96, 268, 18, 9), (160, 276, 18, 9), (214, 238, 16, 9), (84, 290, 14, 6), (196, 288, 18, 7)))])
ROADS = {"in": ([(126, 292), (126, 276), (118, 262), (134, 250), (126, 238)], 2.4), "town": ([(126, 238), (126, 224), (126, 204), (126, 188)], 2.0), "shelf1": ([(86, 224), (126, 224), (168, 224)], 1.7), "shelf2": ([(94, 205), (126, 205), (160, 205)], 1.6), "up1": ([(126, 182), (166, 170), (86, 162), (76, 164)], 2.0), "up2": ([(86, 162), (150, 148), (102, 136), (140, 124), (112, 110), (126, 100), (126, 90)], 2.0), "pin": ([(166, 170), (178, 178), (186, 178)], 1.7), "fall": ([(102, 136), (96, 128)], 1.6), "chim": ([(76, 164), (56, 152), (48, 132), (60, 118)], 1.6), "nest": ([(140, 124), (164, 116), (190, 113)], 1.7), "west": ([(118, 262), (90, 254), (64, 262), (30, 262)], 1.8), "east": ([(134, 250), (166, 254), (180, 256)], 1.8), "eastb": ([(166, 254), (196, 240), (220, 236)], 1.6)}
BRIDGE = S.stroke([(68, 258), (52, 262)], 2.6, .1, seed=100)
RIM = S.many([S.stroke([(2, 200), (4, 250), (2, 318)], 5.2, 2.0, seed=110), S.stroke([(250, 200), (248, 250), (250, 318)], 5.2, 2.0, seed=111), S.stroke([(-10, 305), (50, 303), (112, 305)], 5.4, 2.0, seed=112), S.stroke([(140, 305), (200, 303), (262, 305)], 5.4, 2.0, seed=113)])
KNOBS = S.many([S.ell(x, y, a, b, r, 1.8, 120 + i) for i, (x, y, a, b, r) in enumerate(((108, 74, 9, 6, 0), (144, 74, 9, 6, 0), (46, 104, 7, 7, 0), (66, 86, 9, 5, 0), (178, 96, 7, 6, 0), (202, 96, 8, 6, 0), (30, 186, 9, 10, 0), (54, 194, 7, 7, 0), (212, 196, 10, 8, 0), (224, 176, 7, 8, 0), (132, 160, 9, 3.6, 0), (118, 142, 9, 3.6, 0), (126, 117, 6, 3, 0), (158, 134, 7, 5, 0), (212, 122, 6, 7, 0), (44, 146, 6, 5, 0), (24, 226, 9, 6, 0), (228, 262, 7, 6, 0)))]) - S.many([KNIFE.grow(2), APRON.grow(1)])
WOOD = S.many([S.ell(x, y, a, b, 0, 2.2, 150 + i) for i, (x, y, a, b) in enumerate(((22, 244, 10, 7), (28, 286, 12, 7), (92, 246, 8, 5), (150, 262, 8, 5), (220, 284, 12, 8), (230, 216, 8, 6), (176, 292, 8, 5), (104, 292, 8, 4), (54, 220, 8, 6), (200, 222, 8, 6), (164, 242, 7, 4), (12, 214, 5, 7)))])
WATER = S.many([TARN, BROOK]) - BRIDGE
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=VOID, water=WATER, water_deep=2.2, wood=WOOD, clear=S.many([SHELF1, SHELF2, SHELF3, PIN.grow(2), FALL, KNIFE, TOP, APRON, LIP]), rock=S.many([RIM, KNOBS]))
CLEARINGS = [(126, 284, 11, 6), (126, 224, 22, 7), (126, 204, 18, 6), (126, 92, 12, 6), (60, 119, 7, 4), (190, 113, 8, 4)]
BLUEBELL_PATCHES = [(60, 270, 18, 9), (160, 270, 18, 8), (206, 248, 14, 8), (100, 256, 12, 6)]
TRODDEN = [(126, 284, 8, 5)]
LIFT, TINT = (1.18, 1.10), (1.0, 1.0, 1.0)
NPC_POSITIONS = {"isb_innkeeper": (112, 226), "isb_shop": (142, 226), "isb_smith": (106, 207), "isb_mayor": (132, 208), "isb_undead": (152, 224), "isb_goblin": (146, 207), "isb_her": (118, 191)}
SUBZONES = [("The Flower Alp", 8, 238, 236, 64, None), ("Taubo", 68, 174, 120, 64, None), ("The Switchbacks", 84, 104, 74, 70, None), ("The Halfway Stone", 48, 150, 40, 28, None), ("The Pin", 164, 140, 58, 50, None), ("The Blue Fall", 44, 86, 58, 64, None), ("The Cold Shoulder", 150, 84, 72, 54, None), ("The Last Hut", 96, 68, 60, 36, None), ("The Knife", 116, 32, 20, 38, None), ("The Top", 110, 8, 32, 24, None)]
NO_TREES = [(126, 206, 58, 32), (126, 130, 44, 44), (192, 162, 28, 22), (76, 122, 32, 36), (126, 60, 34, 50), (126, 288, 14, 8), (190, 110, 24, 18), (76, 164, 18, 12)]
CHEST_SPOTS = [(16, 268), (236, 244), (186, 280), (36, 208), (216, 214), (204, 130), (40, 126), (74, 244)]
NPCS = {"alp": (108, 262), "halfway": (78, 168), "pin": (176, 180), "fall": (100, 130), "shoulder": (168, 118), "hut": (136, 94), "bees": (190, 250)}
SPOTS = {"alp": [40, 262], "town": [126, 224], "halfway": [70, 168], "turn_a": [162, 170], "turn_b": [146, 149], "pin": [188, 180], "fall": [98, 122], "shoulder": [176, 114], "hut": [126, 92], "knife": [126, 60], "top": [126, 22], "top_b": [120, 20], "tarn": [184, 262], "door": [126, 270], "shelf3": [126, 188]}


def dress(L):
    K.put(L, [("sc_carved_post", 118, 284, 7), ("sc_carved_post", 134, 284, 7), ("sc_street_lamp", 122, 262, 6), ("th_beehive", 184, 246, 4), ("th_beehive", 196, 248, 4), ("th_beehive", 190, 242, 4), ("sc_shield_bench", 100, 258, 4), ("th_cottage", 28, 256, 9), ("th_cottage", 216, 232, 9), ("sc_long_table", 176, 262, 4), ("th_giant_cart", 144, 284, 7)], nudge=5)
    # ---- Taubo: three shelves, and there's a rope round it
    K.put(L, [("th_stump_house", 84, 222, 9), ("sc_box_houses", 102, 220, 8), ("sc_box_houses", 152, 220, 8), ("th_stilt_house", 170, 222, 10), ("sc_long_table", 134, 230, 4), ("sc_barrel_rack", 92, 230, 4), ("sc_street_lamp", 116, 220, 6), ("sc_street_lamp", 136, 220, 6), ("cs_washing_line", 164, 230, 5)], road_ok=True, nudge=4)
    K.put(L, [("th_smithy", 98, 204, 8), ("sc_box_houses", 114, 202, 7), ("sc_box_houses", 140, 202, 7), ("th_stump_house", 156, 204, 8), ("sc_street_lamp", 130, 201, 6)], road_ok=True, nudge=4)
    K.put(L, [("sc_bell_tower", 126, 184, 10), ("sc_box_houses", 108, 187, 7), ("sc_box_houses", 144, 187, 7), ("sn_rope_coil", 118, 194, 3), ("sn_rope_coil", 136, 194, 3)], road_ok=True, nudge=4)
    # ---- the way up: somebody's put a post in at every turn, and there's something hung on each of them
    K.put(L, [("sc_carved_post", x, y, 6) for x, y in ((168, 172), (84, 158), (152, 144), (98, 137), (142, 120), (110, 107))] + [("sn_rope_coil", x, y, 3) for x, y in ((172, 170), (90, 166), (146, 152), (106, 140))] + [("sc_street_lamp", x, y, 6) for x, y in ((160, 166), (94, 162), (106, 132))], nudge=3)
    K.put(L, [("th_runestone", 70, 160, 8), ("sn_hide_tent", 82, 172, 7), ("sc_shield_bench", 66, 172, 4), ("sc_street_lamp", 88, 172, 6), ("sn_cairn", 60, 166, 4)], nudge=4)
    # ---- the Pin: they hang their washing on it
    K.put(L, [("cs_washing_line", 176, 172, 5), ("cs_washing_line", 206, 174, 5), ("sn_scaffold", 172, 158, 8), ("th_chain_bollard", 214, 170, 4), ("sc_street_lamp", 170, 180, 6)], nudge=4)
    K.put(L, [("sn_hide_tent", 104, 126, 7), ("sn_rope_railing", 98, 116, 4), ("sc_street_lamp", 104, 120, 6), ("sn_hide_tent", 174, 122, 7), ("sn_cairn", 160, 114, 4), ("sn_cairn", 180, 108, 4), ("sn_cairn", 150, 124, 4)], nudge=4)
    # ---- the Last Hut, the Knife and the Top
    K.put(L, [("sc_street_lamp", 116, 92, 6), ("sc_street_lamp", 138, 90, 6), ("th_tarred_logs", 108, 94, 5), ("sc_shield_bench", 144, 96, 4), ("sc_carved_post", 120, 98, 7), ("sc_carved_post", 132, 98, 7)], nudge=3)
    K.put(L, [("sn_cairn", 132, 15, 5), ("sc_shield_bench", 120, 16, 4), ("th_war_banner", 126, 13, 7)], shore_ok=True, nudge=2)


_SN = (.96, .99, 1.04)
dress_module(globals(), SPEC, rock_h=4.6, chasm_d=9.0, dark=.0, deep_col=(150, 190, 235), sunk=[(SHELF1, -1.0), (SHELF2, -1.4), (SHELF3, -1.6), (WALLS, -.4), (PIN, -2.2), (PINHEX, -1.0), (PINEYE, 1.6), (FALL, -.8), (SERACS, -.8), (CREV, 1.6), (KNIFELINE, -.8), (TOPRING, -.4), (CHAIN, -1.4), (ROPE, -.3)],
             ground=[("mead", g("flower_turf", 1.44, 1.15), MEADOWS, 4.0, 3.0, False), ("rock", g("scree", 1.24, .45, (1.0, 1.0, 1.02)), ROCK, 4.2, 3.4, False), ("streak", g("packed_snow", 1.02, .5, _SN), STREAKS, 4.6, 1.6, False), ("snow", g("packed_snow", 1.02, .5, _SN), SNOW, 4.4, 3.4, False), ("high", g("packed_snow", 1.16, .4, _SN), HIGH, 4.8, 3.4, False), ("lip", g("scree", .96, .4, (.96, 1.0, 1.06)), LIP, 5.0, 1.0, False),
                     ("sh", g("block_wall", 1.22, .5, (1.06, 1.0, .90)), S.many([SHELF1, SHELF2, SHELF3]), 5.6, .6, False), ("wall", g("block_wall", 1.30, .5), WALLS, 7.0, .2, True), ("stair", g("block_wall", 1.56, .4), STAIRS, 7.4, .2, True), ("fall", g("glacier_ice", 1.06, .9, (.86, .98, 1.10)), FALL, 5.6, 1.0, False), ("serac", g("glacier_ice", 1.7, .4), SERACS, 6.2, .5, False), ("crev", g("open_sky", .26, .9, (.6, .9, 1.2)), CREV, 6.6, .2, True),
                     ("pin", g("iron_plates", 1.06, .6), PIN, 7.0, .2, True), ("pinh", g("iron_plates", 1.46, .5, (1.04, 1.0, .96)), PINHEX, 7.6, .2, True), ("pine", g("iron_plates", .42), PINEYE, 8.0, .2, True), ("pinc", g("basalt", .50), PINCRACKS, 5.4, .2, True), ("chain", g("iron_plates", 1.24, .6), CHAIN, 9.0, .2, True),
                     ("apron", g("block_wall", 1.30, .4, (1.04, 1.0, .94)), APRON, 5.4, 1.2, False), ("knife", g("scree", 1.40, .35, (.98, 1.0, 1.06)), KNIFE, 5.6, .8, False), ("knifel", g("packed_snow", 1.5, .3), KNIFELINE, 6.2, .3, False), ("top", g("packed_snow", 1.34, .3, _SN), TOP, 5.8, .8, False), ("topr", g("block_wall", 1.4, .4), TOPRING, 6.6, .2, True), ("bridge", g("tarred_planks", 1.6, .8), BRIDGE, 9.0, .2, True), ("rope", g("log_wall", 1.9, .7, (1.10, .96, .70)), ROPE, 9.4, .1, True)],
             floor=[("cloud", g("open_sky", 1.50, .60, (1.0, 1.02, 1.04)), VOID)],
             shades=[], glows=[(S.many([S.ell(x, y - 1, 1.3, 1.0, 0, .1, 210 + i) for i, (x, y) in enumerate(((116, 220), (136, 220), (130, 201), (160, 166), (94, 162), (106, 132), (88, 172), (170, 180), (104, 120), (116, 92), (138, 90)))]), (255, 200, 120), 4.2, .28)])
D.K.install(globals(), SPEC, "It's all flowers. There are bees, and there's a brook, and somebody's got a cow with a bell on. You think, 'Well, this is nice.' Then you look up. You go on looking up. There's some rock, and there's some more rock, and there's a town, and there's snow, and there's a very small light, right at the end of it. There's a rope across the road. There's a sign on it. It says, 'NOBODY GOES UP ON THEIR OWN.'", 161011, ALP_TREES, ALP_CLUTTER, spacing=11, grove_keep=.55)
