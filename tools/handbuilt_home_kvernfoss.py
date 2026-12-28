"""
Hand-built: Kvernfoss (244x298), level 60 (docs/kvernfoss_brief.md, 27 Dec 2026). The second country of Thunvald's farm road.

THE PLACE. A green gorge that goes down in three steps, and a river that goes down it in one. There are nine mills, and every one's as big as a hill, and the stones never stop. You can't hear yourself. Nobody's been able to hear anything here for three hundred years, so they talk with their hands, and when somebody's across the water then they hang out their
washing. Everything's wet, and everything's got ferns on it. At the bottom the river goes round the last mill, and it goes out over the edge, and there isn't any edge on the other side.

    The Water Meadows .. where you come in (46,238)      Kvernfoss ........ the town (78,118)            The Headrace ..... the gates at the top (30,44)
    The Millpond ....... (100,50)                         The Drying Green .. everybody's washing (204,44)  The White Bank ... there's a crack in a chute (206,146)
    Courting Rock ...... the one place you can hear (160,152)     The Trout Stair ... (66,186)       The Ninth Mill ... (218,228)      The Last Fall ... (196,262)

HARD CONTRACTS (world/homebrew_zones.py)
  (14, 244) <-> Sunnavang   (218, 222) <-> the Ninth Mill   (160, 250) <-> Behind the Last Fall   (14, 118) <-> the Old Race
"""
from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_kvernfoss"
NAME, REGION = "Kvernfoss", "Thunvald"
W, H = 244, 298
MILL, BEHIND, RACE = "The Ninth Mill", "Behind the Last Fall", "The Old Race"
DOORS = {(14, 244): ("Sunnavang", (22, 246)), (218, 222): (MILL, (218, 230)), (160, 250): (BEHIND, (160, 258)), (14, 118): (RACE, (14, 126))}
CAVES = {(14, 244): ("ent_gate_pass_cairns", 9, 8), (218, 222): ("ent_th_ninth_mill", 34, 33), (160, 250): ("ent_jungle_waterfall_cave", 12, 11), (14, 118): ("ent_cc_warren", 9, 8)}
START = (24, 246)
SHEET = D.gorge()
S = Shapes(W, H, 6401)
# ---- the river, and it's all one river
RIVER = S.many([S.stroke([(52, -10), (56, 24), (84, 46), (120, 54), (150, 64), (158, 84), (157, 104), (152, 118), (126, 134), (92, 140), (70, 154), (66, 172), (67, 192), (78, 204), (106, 212), (146, 214), (172, 220), (188, 238), (198, 256), (200, 272)], 6.2, 1.4, seed=1),
                S.ell(100, 49, 27, 14, 0, 2.2, 2), S.ell(155, 112, 13, 9, 0, 1.8, 3), S.ell(68, 200, 14, 9, 0, 1.8, 4)])
BRIDGES = S.many([S.poly([(133, 46), (143, 46), (143, 78), (133, 78)], .3, 9, seed=5), S.poly([(99, 124), (109, 124), (109, 152), (99, 152)], .3, 9, seed=6), S.poly([(123, 200), (133, 200), (133, 226), (123, 226)], .3, 9, seed=7)])
PLANKS = S.many([S.poly([(134.5, 52), (141.5, 52), (141.5, 71), (134.5, 71)], .2, 9, seed=8), S.poly([(100.5, 129), (107.5, 129), (107.5, 148), (100.5, 148)], .2, 9, seed=9), S.poly([(124.5, 204), (131.5, 204), (131.5, 222), (124.5, 222)], .2, 9, seed=10)])
VOID = S.poly([(146, 310), (156, 290), (168, 276), (186, 264), (206, 256), (226, 254), (240, 246), (260, 236), (260, 310)], 2.4, 5, seed=11)
STEP1 = S.stroke([(-10, 98), (40, 93), (90, 98), (140, 92), (190, 96), (254, 90)], 4.6, 2.2, seed=12)
STEP2 = S.stroke([(-10, 184), (50, 176), (110, 182), (160, 177), (206, 184), (254, 182)], 4.6, 2.2, seed=13)
RIM = S.many([S.stroke([(-10, 3), (60, 5), (140, 2), (254, 5)], 5.5, 2.2, seed=14), S.stroke([(2, -10), (4, 80), (2, 160), (4, 308)], 5.0, 2.0, seed=15), S.stroke([(242, -10), (240, 70), (242, 150), (241, 236)], 5.0, 2.0, seed=16), S.stroke([(-10, 294), (70, 292), (150, 296)], 5.5, 2.2, seed=17)])
KNOBS = S.many([S.ell(166, 146, 8, 5, 10, 1.6, 18), S.ell(226, 100, 14, 9, 0, 2.2, 19), S.ell(26, 88, 10, 7, 0, 2.2, 20), S.ell(180, 82, 10, 6, 0, 2.0, 21), S.ell(12, 168, 9, 9, 0, 2.0, 22), S.ell(94, 270, 12, 7, 0, 2.2, 23), S.ell(232, 194, 11, 9, 0, 2.2, 24)])
CLIFF = (S.many([STEP1, STEP2, RIM, KNOBS]) - RIVER.grow(1.2)) - VOID.grow(2)
WATER = (RIVER - BRIDGES) - VOID
FALL1, FALL2 = S.stroke([(157, 87), (157, 103)], 7.0, 1.2, seed=25), S.stroke([(66, 172), (67, 189)], 7.0, 1.2, seed=26)
LASTFALL = S.stroke([(198, 256), (201, 272), (203, 310)], 6.6, 1.6, seed=27)
WHITE = S.poly([(192, 116), (222, 112), (236, 126), (236, 164), (214, 172), (188, 166), (180, 148), (184, 128)], 3.0, 4, seed=28)
DRIFTS = S.many([S.stroke([(190 + i % 3 * 5, 124 + i * 8), (210, 121 + i * 8), (232 - i % 2 * 6, 126 + i * 8)], 2.0, 1.0, seed=30 + i) for i in range(6)])
GREEN = S.poly([(170, 12), (234, 12), (234, 74), (190, 76), (166, 60)], 2.0, 5, seed=36)
MEADOW = S.poly([(8, 200), (48, 196), (62, 216), (92, 222), (100, 252), (80, 266), (60, 284), (10, 284)], 3.0, 4, seed=37)
WETS = S.many([S.ell(40, 268, 13, 6, -8, 2.0, 38), S.ell(70, 238, 8, 4, 12, 1.6, 39), S.ell(22, 214, 7, 5, 0, 1.6, 40), S.ell(118, 272, 11, 5, 6, 1.8, 41)])
TOWN = S.poly([(34, 106), (70, 103), (120, 104), (134, 112), (116, 126), (84, 130), (52, 130), (34, 122)], 2.0, 5, seed=42)
SPRAY = S.many([S.ell(155, 114, 20, 14, 0, 2, 43), S.ell(68, 201, 21, 14, 0, 2, 44), S.ell(196, 256, 16, 10, 0, 2, 45)])
PINKED = S.stroke([(190, 242), (198, 256), (201, 274), (203, 310)], 3.4, 1.0, seed=46)
LEE = S.ell(160, 156, 12, 7, 0, 1.6, 47)
WOOD = S.many([S.ell(20, 66, 10, 12, 0, 3, 48), S.ell(230, 210, 9, 6, 0, 2, 49), S.ell(38, 160, 9, 6, 0, 2, 50), S.ell(134, 268, 12, 9, 0, 3, 51), S.ell(20, 14, 12, 7, 0, 3, 52), S.ell(156, 24, 11, 9, 0, 3, 53), S.ell(112, 194, 11, 5, 0, 2, 54)])
ROADS = {"in": ([(22, 246), (34, 238), (46, 220), (38, 200), (30, 184), (24, 168), (18, 150), (20, 134), (30, 122), (48, 118)], 2.3), "town": ([(48, 118), (76, 116), (104, 118), (104, 134), (104, 156), (112, 168)], 2.5), "fifth": ([(112, 168), (142, 168), (156, 160), (178, 164), (186, 176), (186, 196), (184, 206)], 2.1), "race": ([(30, 122), (14, 126)], 1.8),
         "east": ([(156, 160), (170, 156), (176, 138), (180, 126), (198, 112), (206, 98), (206, 82), (202, 62)], 2.1), "top": ([(202, 62), (172, 48), (152, 44), (138, 46), (138, 62), (138, 76)], 2.1), "second": ([(138, 46), (120, 30), (100, 28)], 1.8), "third": ([(138, 76), (128, 86), (104, 87), (72, 82), (44, 76), (34, 62), (36, 42)], 2.0),
         "west": ([(44, 76), (38, 92), (34, 106), (48, 118)], 2.1), "mead": ([(34, 238), (62, 252), (92, 256), (112, 250), (128, 244), (128, 226), (128, 206), (150, 204), (184, 206)], 2.1), "ninth": ([(184, 206), (196, 216), (206, 232), (218, 230)], 2.1), "last": ([(112, 250), (138, 254), (160, 258)], 2.0), "bank": ([(198, 112), (206, 130), (212, 150)], 1.8), "end": ([(206, 232), (212, 244)], 1.8)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=VOID, water=S.many([WATER, WETS]), water_deep=2.2, wood=WOOD, clear=TOWN + GREEN + MEADOW + WHITE + SPRAY + LEE, rock=CLIFF)
CLEARINGS = [(22, 246, 11, 6), (218, 230, 14, 5), (160, 258, 10, 5), (14, 126, 9, 5), (80, 116, 40, 9), (160, 158, 10, 5)]
BLUEBELL_PATCHES = [(204, 44, 28, 26), (42, 240, 24, 24), (160, 156, 12, 6)]
TRODDEN = [(80, 117, 36, 6), (204, 44, 14, 10)]
LIFT, TINT = (1.18, 1.10), (.97, 1.02, 1.02)
NPC_POSITIONS = {"kvf_innkeeper": (62, 114), "kvf_shop": (92, 114), "kvf_smith": (116, 112), "kvf_reeve": (78, 120), "kvf_hands": (86, 124), "kvf_gunner": (70, 124)}
SUBZONES = [("The Headrace", 8, 8, 58, 78, None), ("The Millpond", 66, 8, 100, 82, None), ("The Drying Green", 166, 8, 70, 84, None), ("Kvernfoss", 34, 100, 104, 36, None), ("The White Bank", 180, 104, 58, 70, None), ("Courting Rock", 146, 134, 34, 36, None), ("The Trout Stair", 40, 152, 60, 62, None), ("The Water Meadows", 8, 192, 112, 96, None), ("The Ninth Mill's Yard", 180, 186, 56, 62, None), ("The Last Fall", 140, 236, 98, 54, None)]
NO_TREES = [(80, 116, 48, 18), (204, 44, 38, 36), (208, 140, 32, 34), (44, 240, 38, 44), (218, 226, 24, 22), (160, 154, 16, 12), (160, 258, 20, 10)]
CHEST_SPOTS = [(16, 36), (228, 22), (118, 20), (228, 172), (14, 206), (100, 284), (174, 192), (18, 160)]
NPCS = {"first": (40, 46), "third": (98, 88), "fourth": (184, 124), "fifth": (134, 166), "trout": (95, 200), "meadow": (50, 236), "eighth": (150, 206)}
SPOTS = {"gate": [44, 30], "pond": [84, 74], "second": [106, 30], "lines": [198, 30], "lines_b": [220, 46], "lines_c": [186, 62], "first_step": [44, 44], "third_step": [96, 90], "fifth_step": [134, 170], "eighth_step": [146, 206], "rock": [160, 158], "white": [214, 144], "white_b": [198, 160], "stair": [52, 200], "seventh": [112, 248], "ninth": [212, 240], "last": [178, 262], "last_b": [220, 246], "meadow": [70, 252], "town": [82, 116], "sixth": [48, 156]}


def dress(L):
    # ---- the mills, from the top. There ought to be nine
    K.put(L, [("th_watermill", 32, 36, 26), ("th_watermill_b", 108, 27, 20), ("th_watermill", 104, 84, 19), ("th_watermill_b", 184, 120, 25), ("th_watermill_b", 128, 164, 22), ("th_watermill", 38, 154, 24), ("th_watermill", 106, 243, 23), ("th_watermill_b", 154, 202, 20)], nudge=8, fraction=.24, road_ok=True, shore_ok=True)
    # ---- the town: it's half of it dug into the rock, to get out of the noise
    K.put(L, [("th_longhouse", 58, 111, 17), ("th_smithy", 118, 109, 13), ("th_cottage", 88, 108, 11), ("th_stump_house", 42, 126, 11), ("th_feast_table", 70, 128, 8), ("th_fire_pit", 78, 127, 7), ("th_barrel_and_mug", 48, 116, 6), ("th_giant_cart", 98, 126, 8), ("th_gong", 128, 118, 8), ("cs_washing_line", 100, 112, 8), ("th_barley_sheaf", 108, 114, 6), ("th_tarred_logs", 36, 114, 6)], road_ok=True, nudge=6)
    # ---- the gates at the top, and what's by them
    K.put(L, [("cs_valve_wheel", 46, 20, 10), ("th_tarred_logs", 40, 60, 6), ("th_giant_cart", 22, 46, 9), ("th_worn_statue", 70, 26, 11), ("sn_scaffold", 66, 14, 11)], nudge=6)
    # ---- everybody's washing, and it's all got something to say
    K.put(L, [("cs_washing_line", x, y, h) for x, y, h in ((180, 24, 12), (198, 22, 13), (218, 24, 12), (188, 38, 13), (210, 38, 14), (228, 42, 12), (180, 56, 12), (214, 54, 13), (228, 66, 12), (190, 70, 11))] + [("th_beehive", 232, 28, 6), ("th_barrel_and_mug", 196, 52, 6), ("th_cottage", 174, 40, 11)], nudge=5)
    # ---- the White Bank
    K.put(L, [("th_giant_cart", 226, 136, 9), ("dh_barrels", 194, 132, 5), ("cs_haystack", 216, 162, 6), ("th_wind_pine", 230, 156, 9), ("th_barrel_and_mug", 204, 120, 6)], nudge=6)
    # ---- Courting Rock: there's a bench, and there are a good many initials
    K.put(L, [("th_runestone", 166, 152, 9), ("vot_fallen_log", 152, 154, 3), ("ip_lantern_post", 174, 158, 7)], nudge=5)
    # ---- the Trout Stair and the meadows
    K.put(L, [("th_runestone", 40, 196, 7), ("ash_footbridge", 58, 222, 7), ("mg_willow", 30, 222, 13), ("mg_willow", 84, 238, 13), ("mg_willow", 54, 272, 14), ("mg_willow", 18, 262, 12), ("ps_reed_clump", 30, 262, 5), ("ps_reed_clump", 52, 262, 5), ("ps_reed_clump", 72, 230, 5), ("ps_reed_clump", 110, 266, 5), ("th_barley_sheaf", 28, 232, 7), ("th_giant_cart", 40, 254, 9), ("th_tarred_logs", 78, 262, 6)], nudge=6)
    # ---- the last yard. It's very tidy. Nobody's swept it for five weeks, and it's still very tidy
    K.put(L, [("th_red_jars", 194, 212, 7), ("th_red_jars", 234, 238, 7), ("th_red_heap", 200, 200, 7), ("th_giant_cart", 226, 244, 8), ("dh_barrels", 206, 206, 4), ("ip_lantern_post", 206, 226, 7)], nudge=6)
    K.put(L, [("th_worn_statue", 146, 262, 9), ("kw_bell_post", 172, 256, 6)], nudge=5)
    # ---- small water, on its way to the big water
    K.put(L, [("fe_small_falls", x, y, h) for x, y, h in ((12, 26, 8), (150, 34, 8), (76, 78, 8), (232, 88, 9), (20, 180, 9), (118, 188, 8), (172, 190, 8), (222, 196, 9), (86, 276, 9), (152, 176, 7))], nudge=8, shore_ok=True)
    # ---- where it goes over
    D.on_top(L, "ps_frozen_waterfall", 157, 105, 18)
    D.on_top(L, "ps_frozen_waterfall", 67, 191, 18)


dress_module(globals(), SPEC, rock_h=6.0, chasm_d=8.0, dark=0.0, deep_col=(150, 190, 235), sunk=[(DRIFTS, -.5), (PLANKS, -.8), (MEADOW, .3)],
             ground=[("town", g("river_stones", 1.12, .8), TOWN, 3.6, 3.0, False), ("green", g("clover", 1.16), GREEN, 4.0, 2.4, False), ("mead", g("silver_grass", 1.12, 1.15, (.94, 1.05, .86)), MEADOW, 4.0, 2.6, False), ("white", g("marble_sand", 1.14, .45), WHITE, 4.4, 2.6, False), ("drift", g("marble_sand", 1.28, .3), DRIFTS, 4.6, 1.6, False),
                     ("spray", g("river_stones", .92, .9, (.86, 1.0, 1.04)), SPRAY, 3.6, 2.4, False), ("lee", g("flower_turf", 1.22), LEE, 4.4, 2.0, False), ("plank", g("tarred_planks", 1.75), PLANKS, 9.0, .3, True)],
             floor=[("down", g("open_sky", 1.35), VOID), ("fall", g("falling_water", 1.02), S.many([FALL1, FALL2, LASTFALL]))],
             shades=[], glows=[(S.many([S.ell(156, 107, 9, 4), S.ell(67, 194, 9, 4)]), (245, 252, 255), 6.0, .62), (S.ell(198, 256, 6, 2), (245, 252, 255), 5.0, .4), (PINKED, (255, 120, 130), 2.5, .34), (VOID, (190, 220, 255), 4.0, .3)])
D.K.install(globals(), SPEC, "You feel it in your teeth before you hear it. You come up over the last of the plowed land, and it's *green*, and the whole of it's shaking. There's a river coming down through the middle in three jumps, and every one of them's as high as a cathedral. There's a wheel going round with a rainbow in it. There's a giant on the other side of the water. She's seen you. She puts both hands up over her head, and she does something very complicated with them, and she waits for you to answer.", 64011, D.GORGE_TREES, D.GORGE_CLUTTER, spacing=11, grove_keep=.35)
