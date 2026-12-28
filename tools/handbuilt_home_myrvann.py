"""
Hand-built: Myrvann (268x260), level 60 (docs/myrvann_brief.md, 27 Dec 2026). The last of the five countries behind Stenhald's North Door.

THE PLACE. It's a fen, and it's always about a quarter past dusk. There are a thousand and one pools, and they all look the same, and one of them's the wrong one. There are lights out on the water. The town's not on any map, and everybody you ask gives you different directions, and they're all very sorry about it.

    The Plank Road .... in from Holmgang, and it doesn't go straight (134,30)        The Thousand Pools  all down the west of it (60,120)
    Vakaby ............ the town. It's on a raft of reeds, and it's tied up (146,142)      The Wrong Pool .... (62,176)
    The Iron Beds ..... it grows back (220,132)       The Cuttings ...... where they dig the peat, in strips (216,206)
    The Sunk Longship . (112,218)                     The Sunk Muster ... it went down with everybody in it (218,52)
    The Brown Row ..... nothing goes bad in here, it only goes brown (170,214)       The Night Water ... where they go when they can't sleep (150,96)

HARD CONTRACTS (world/homebrew_zones.py)
  (134, 14) <-> Holmgang   (218, 46) <-> the Sunk Muster   (244, 116) <-> Where It Grows Back   (26, 218) <-> the Hollow Bank
"""
import math

import numpy as np

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_myrvann"
NAME, REGION = "Myrvann", "Thunvald"
W, H = 268, 260
MUSTER, GROWS, BANK = "The Sunk Muster", "Where It Grows Back", "The Hollow Bank"
DOORS = {(134, 14): ("Holmgang", (134, 22)), (218, 46): (MUSTER, (218, 54)), (244, 116): (GROWS, (244, 124)), (26, 218): (BANK, (26, 226))}
CAVES = {(134, 14): ("ent_gate_logs", 9, 8), (218, 46): ("ent_sunken_crypt_stairs", 12, 10), (244, 116): ("ent_exit_mine_adit", 9, 8), (26, 218): ("ent_mangrove_cave", 10, 9)}
START = (134, 26)
_FE = "feralas/ground/fe_"
SHEET = K.sheet(forest_floor=g("peat_bog", 1.14, .85, (.96, 1.02, .96)), forest_grass=(_FE + "marsh_grass.png", .84, .75, (.94, 1.0, .94)), fern_floor=(_FE + "mist_moss.png", .96, .8), root_earth=(_FE + "river_mud.png", 1.10, .8), needle_mulch=(_FE + "mist_moss.png", .86, .8), bluebell=(_FE + "marsh_grass.png", .98, .8), road_centre=g("tarred_planks", 1.55, .8), road_edge=(_FE + "river_mud.png", .96, .8),
                lake_shallow=(_FE + "reed_water.png", 1.05, .5, (1.06, .98, 1.14)), lake_deep=(_FE + "river_deep.png", 1.02, .35, (1.12, 1.0, 1.24)), stream_bed=(_FE + "river_mud.png", .9), lake_mud=(_FE + "river_mud.png", .84), beach=(_FE + "river_mud.png", 1.0), wet_sand=(_FE + "river_mud.png", .84),
                rocky_ground=(_FE + "moss_stones.png", .86, .7), canopy=(_FE + "marsh_grass.png", .52, .7), cliff_a=(_FE + "river_mud.png", 1.0, .8), cliff_b=(_FE + "loam_roots.png", .80, .7))
_T = D._T
MARSH_TREES = {"big": [_T("mg_willow", 12), _T("fe_dead_snag", 11)], "mid": [_T("mg_willow", 9), _T("fe_dead_snag", 7)], "small": [_T("fe_reeds", 4), _T("ps_reed_clump", 3), _T("asp_ferns", 2)], "woods": [_T("mg_willow", 13), _T("mg_willow", 11), _T("fe_dead_snag", 12), _T("stv_mangrove", 10)]}
MARSH_CLUTTER = [(0.020, 18, "ps_reed_clump", 2, K.where("ps_reed_clump")), (0.010, 27, "fe_reeds", 3, K.where("fe_reeds")), (0.006, 30, "asp_grass_tussock", 2, K.where("asp_grass_tussock"))]
S = Shapes(W, H, 13301)
# ---- the town: a round raft of reeds, as big as a village, and it goes up and down
TOWNLAKE = S.ell(146, 142, 44, 33, 0, 2.2, 1)
RAFT = S.ell(146, 142, 32, 23, 0, 1.0, 2)
RINGWAY = S.ell(146, 142, 25, 17.6, 0, .3, 3) - S.ell(146, 142, 21.6, 15, 0, .3, 4)
GREEN = S.ell(146, 142, 10, 6.8, 0, .4, 5)
_way = lambda pts, w, s: S.stroke(pts, w, .2, seed=s)      # noqa: E731
GANGWAYS = S.many([_way([(146, 122), (148, 104)], 2.2, 10), _way([(176, 146), (196, 150)], 2.2, 11), _way([(134, 162), (128, 180)], 2.2, 12), _way([(116, 138), (96, 132)], 2.2, 13)])
TIES = S.many([_way(p, .42, 14 + i) for i, p in enumerate(([(122, 126), (108, 112)], [(170, 126), (186, 114)], [(170, 160), (184, 174)], [(120, 158), (106, 170)]))])
# ---- the Plank Road. It could have gone straight
_ZIG = [(134, 20), (134, 36), (112, 42), (116, 56), (146, 58), (150, 70), (128, 78), (130, 92), (148, 104)]
ZIG = S.stroke(_ZIG, 2.0, .15, seed=20)
# ---- the pools: a thousand and one, or as many as you'd care to count
_rng = np.random.default_rng(1001)
_keep = [(146, 142, 52, 40), (218, 52, 26, 20), (62, 176, 15, 12), (112, 218, 26, 16), (134, 40, 26, 30), (222, 134, 34, 26), (216, 206, 34, 26), (170, 214, 24, 14), (26, 224, 14, 12), (134, 22, 12, 9), (150, 96, 34, 12)]
_PL = []
for _ in range(5200):
    x, y, r = float(_rng.uniform(9, 259)), float(_rng.uniform(12, 250)), float(_rng.uniform(1.7, 4.6) if _rng.random() < .8 else _rng.uniform(4.6, 7.4))
    if x > 100 and _rng.random() < .55 or any(((x - a) / (c + r)) ** 2 + ((y - b) / (d + r)) ** 2 < 1 for a, b, c, d in _keep) or any(math.hypot(x - a, (y - b) / .82) < r + c + 2.6 for a, b, c in _PL):
        continue
    _PL.append((round(x, 1), round(y, 1), round(r, 1)))
POOLS = S.many([S.ell(x, y, r, r * .80, 0, .35, 100 + i % 400) for i, (x, y, r) in enumerate(_PL)])
WRONG = S.ell(62, 176, 5.4, 4.4, 0, .35, 501)
WRONGRING = S.ell(62, 176, 13, 10, 0, 1.2, 502)
# ---- the Night Water: it's where they go in the punts, when they can't sleep
NIGHT = S.poly([(118, 88), (136, 84), (164, 82), (184, 90), (182, 104), (160, 110), (136, 110), (120, 102)], 2.4, 5, seed=503)
STILLS = S.many([S.ell(130, 96, 4, 3, 0, .6, 504), S.ell(170, 98, 5, 3.4, 0, .6, 505)])
# ---- the Iron Beds: it comes up out of the ground red, and it lies there in terraces, and you scrape it off, and it comes back
IRON = S.poly([(196, 116), (218, 108), (244, 118), (252, 134), (244, 152), (216, 156), (198, 146), (190, 130)], 2.4, 5, seed=506)
_bed = [S.ell(222, 134, 25 - 4.4 * k, 18 - 3.2 * k, 0, 1.4, 507 + k) for k in range(5)]
TERRACE = S.many([_bed[k] - _bed[k].grow(-.8) for k in range(5)])
IRONPOOLS = S.many([S.ell(x, y, a, b, 0, .6, 515 + i) for i, (x, y, a, b) in enumerate(((222, 134, 4.4, 3), (206, 128, 3.4, 2.2), (238, 142, 3.6, 2.4), (214, 148, 3, 2), (236, 124, 3, 2)))])
# ---- the Cuttings: long straight strips, and they've filled up with the sky
CUTS = S.many([S.poly([(190 + i * 11, 188 + (i % 2) * 5), (196 + i * 11, 188 + (i % 2) * 5), (198 + i * 11, 224 - (i % 3) * 4), (192 + i * 11, 224 - (i % 3) * 4)], .3, 9, seed=520 + i) for i in range(5)])
PEATFIELD = S.poly([(184, 182), (246, 180), (250, 230), (186, 230)], 1.8, 5, seed=530)
# ---- the Longship. She was two hundred feet, and she's in up to the gunwales
_hull = lambda k: S.poly([(84 + k, 218), (96 + k * .8, 210 + k * .6), (112, 208 + k * .7), (128 - k * .8, 210 + k * .6), (142 - k, 218), (128 - k * .8, 226 - k * .6), (112, 228 - k * .7), (96 + k * .8, 226 - k * .6)], .4, 8, seed=540)      # noqa: E731
SHIP = _hull(0)
DECK = _hull(2.4)
THWARTS = S.many([S.stroke([(x, 211.6), (x, 224.4)], .55, .05, seed=541 + i) for i, x in enumerate(range(94, 134, 6))]) + S.stroke([(88, 218), (138, 218)], .6, .05, seed=549)
SHIPMUD = S.ell(112, 218, 36, 16, 0, 2.0, 550)
MUSTERMOUND = S.ell(218, 46, 25, 17, 0, 1.8, 551)
BROWN = S.poly([(150, 206), (170, 202), (180, 208), (180, 224), (160, 228), (148, 220)], 1.6, 5, seed=552)
RIM = S.many([S.stroke([(-10, 3), (60, 5), (122, 3)], 6.0, 2.2, seed=560), S.stroke([(146, 3), (200, 5), (278, 3)], 6.0, 2.2, seed=561), S.stroke([(2, -10), (4, 80), (2, 170), (4, 270)], 5.4, 2.0, seed=562), S.stroke([(266, -10), (264, 90), (266, 180), (264, 270)], 5.4, 2.0, seed=563), S.stroke([(-10, 257), (90, 255), (180, 257), (278, 255)], 5.4, 2.0, seed=564)])
KNOBS = S.many([S.ell(x, y, a, b, r, 1.6, 570 + i) for i, (x, y, a, b, r) in enumerate(((204, 34, 7, 5, 0), (234, 34, 7, 5, 0), (232, 108, 7, 4, 0), (254, 112, 6, 5, 0), (14, 212, 7, 5, 0), (38, 212, 6, 5, 0), (90, 60, 7, 4, 0), (40, 40, 9, 5, 0), (190, 80, 7, 4, 0), (250, 80, 6, 7, 0), (90, 244, 9, 4, 0), (252, 170, 5, 6, 0)))])
WATER = S.many([(TOWNLAKE - RAFT) - GANGWAYS, POOLS, NIGHT, CUTS, IRONPOOLS]) - S.many([ZIG.grow(1.2), GANGWAYS, WRONG.grow(1)])
WOOD = S.many([S.ell(x, y, a, b, 0, 2.0, 590 + i) for i, (x, y, a, b) in enumerate(((20, 20, 10, 6), (80, 18, 12, 5), (180, 16, 10, 5), (250, 20, 9, 6), (18, 100, 6, 8), (88, 92, 7, 5), (100, 170, 6, 6), (194, 170, 7, 5), (254, 200, 5, 9), (150, 240, 12, 5), (60, 236, 9, 5), (206, 240, 14, 5), (190, 60, 6, 5), (246, 60, 7, 6), (84, 148, 5, 5), (170, 32, 7, 5), (100, 32, 7, 5), (60, 60, 7, 5), (24, 150, 6, 7)))]) - ZIG.grow(3)
LEDGE = S.many([S.ell(x, y, a, b, r, 2.6, 620 + i) for i, (x, y, a, b, r) in enumerate(((60, 120, 22, 9, 10), (40, 80, 14, 8, 0), (84, 200, 12, 7, 0), (178, 180, 12, 6, 0), (206, 90, 14, 6, 0), (240, 90, 9, 7, 0), (170, 52, 12, 7, 0), (76, 36, 13, 6, 0), (36, 190, 9, 9, 0), (146, 190, 12, 6, 0)))])
ROADS = {"gang_n": ([(148, 104), (146, 122), (146, 136)], 2.0), "gang_e": ([(168, 144), (196, 150), (210, 142)], 2.0), "gang_s": ([(134, 158), (128, 180), (122, 196), (114, 206)], 2.0), "gang_w": ([(124, 138), (96, 132), (80, 124)], 2.0), "muster": ([(150, 70), (176, 70), (200, 66), (218, 58)], 1.9), "iron": ([(210, 142), (230, 130), (244, 126)], 1.8), "cut": ([(196, 150), (200, 172), (190, 200), (186, 214)], 1.9), "brown": ([(128, 180), (150, 196), (164, 212), (186, 214)], 1.8),
         "west": ([(80, 124), (66, 140), (72, 158), (66, 168)], 1.7), "west2": ([(72, 158), (46, 178), (34, 204), (28, 226)], 1.7), "north": ([(112, 42), (84, 46), (58, 48), (40, 62), (46, 90), (66, 108), (80, 124)], 1.7), "south": ([(28, 226), (52, 238), (84, 234), (112, 236), (150, 232), (186, 234), (232, 238), (244, 224), (244, 200)], 1.7), "east": ([(218, 58), (236, 70), (234, 92), (222, 104)], 1.7)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=WRONG, water=WATER, water_deep=1.4, wood=WOOD, clear=S.many([RAFT, ZIG.grow(1), IRON, PEATFIELD, SHIP.grow(1), BROWN, MUSTERMOUND, WRONGRING]), rock=S.many([RIM, KNOBS]) - ZIG.grow(3))
CLEARINGS = [(134, 24, 10, 6), (218, 55, 12, 5), (244, 125, 9, 5), (26, 227, 9, 5), (146, 142, 22, 15), (62, 176, 11, 8)]
BLUEBELL_PATCHES = [(60, 120, 24, 12), (170, 52, 14, 8)]
TRODDEN = [(134, 24, 8, 5)]
LIFT, TINT = (1.30, 1.16), (.94, 1.0, 1.05)
NPC_POSITIONS = {"myr_innkeeper": (136, 137), "myr_shop": (158, 137), "myr_smith": (162, 148), "myr_reeve": (146, 146), "myr_gran": (134, 148), "myr_gnome": (152, 152), "myr_tauren": (142, 153)}
SUBZONES = [("The Plank Road", 102, 14, 60, 74, None), ("The Night Water", 114, 82, 74, 30, None), ("Vakaby", 104, 112, 86, 64, None), ("The Sunk Muster", 190, 24, 56, 44, None), ("The Iron Beds", 188, 100, 70, 60, None), ("The Cuttings", 184, 178, 66, 56, None), ("The Brown Row", 146, 200, 38, 32, None), ("The Sunk Longship", 78, 200, 66, 36, None), ("The Wrong Pool", 46, 162, 32, 28, None), ("The Thousand Pools", 8, 28, 92, 206, None)]
NO_TREES = [(146, 142, 44, 33), (134, 50, 26, 40), (218, 50, 28, 20), (222, 134, 34, 26), (216, 206, 36, 28), (112, 218, 34, 18), (62, 176, 16, 13), (166, 214, 20, 14), (150, 96, 36, 14)]
CHEST_SPOTS = [(18, 36), (250, 44), (12, 128), (96, 100), (230, 240), (110, 60), (56, 210), (248, 176)]
NPCS = {"road": (116, 50), "iron": (212, 146), "cut": (200, 184), "ship": (112, 232), "pool": (72, 170), "punt": (148, 112), "brown": (166, 216)}
SPOTS = {"sign_a": [118, 44], "sign_b": [144, 62], "sign_c": [130, 82], "town": [146, 146], "ring_e": [166, 146], "ring_w": [124, 144], "punt": [148, 115], "punt_b": [120, 108], "iron": [226, 146], "iron_b": [204, 138], "cut": [208, 200], "ship": [112, 220], "ship_b": [96, 219], "wrong": [62, 183], "pools": [58, 128], "pools_b": [44, 92], "brown": [160, 214], "muster": [218, 60], "gate": [134, 32], "south": [110, 236]}


def dress(L):
    # ---- the Plank Road, and the signposts, and they don't agree
    K.put(L, [("sc_carved_post", x, y, 7) for x, y in ((130, 34), (108, 44), (120, 56), (150, 56), (154, 70), (124, 80), (134, 92))] + [("sc_street_lamp", x, y, 6) for x, y in ((138, 38), (112, 50), (142, 54), (146, 74), (126, 92), (152, 102))], nudge=3)
    # ---- Vakaby: every house has got its back to the road, and every house has got a lamp on
    K.put(L, [("th_stilt_house", 128, 134, 11), ("sc_box_houses", 146, 129, 8), ("th_stilt_house", 164, 134, 11), ("th_stump_house", 170, 147, 11), ("th_smithy", 158, 158, 9), ("th_stilt_house", 124, 150, 10), ("sc_box_houses", 140, 162, 7), ("sc_soup_cauldron", 146, 140, 5), ("sc_long_table", 150, 144, 5), ("sc_loom", 134, 142, 4), ("cs_washing_line", 156, 143, 5), ("sc_barrel_rack", 141, 147, 4)], road_ok=True, nudge=5)
    K.put(L, [("sc_street_lamp", round(146 + math.cos(a) * 28), round(143 + math.sin(a) * 20), 6) for a in [k * math.pi / 5 + .2 for k in range(10)]], road_ok=True, nudge=2)
    K.put(L, [("stv_rowboat", x, y, 4) for x, y in ((110, 146), (182, 138), (156, 170), (124, 116), (172, 168), (138, 98), (162, 92), (174, 100), (128, 100))] + [("stv_lily_pads", x, y, 3) for x, y in ((112, 130), (184, 156), (118, 164), (166, 120))], shore_ok=True, nudge=5)
    # ---- the lights out on the Night Water. There's somebody with each of them
    K.put(L, [("sc_street_lamp", 122, 110, 6), ("sc_street_lamp", 164, 112, 6), ("sc_street_lamp", 184, 106, 6), ("sc_shield_bench", 156, 113, 4)], nudge=3)
    # ---- the Sunk Muster: that's the top of the roof
    K.put(L, [("th_war_banner", 206, 54, 8), ("th_war_banner", 230, 54, 8), ("th_shield_rack", 202, 60, 6), ("th_shield_rack", 234, 60, 6), ("th_worn_statue", 196, 50, 9), ("th_gong", 226, 62, 6)], nudge=4)
    # ---- the Iron Beds
    K.put(L, [("th_giant_cart", 202, 150, 8), ("sc_barrel_rack", 210, 152, 5), ("th_stilt_house", 246, 146, 10), ("sn_scaffold", 232, 150, 8), ("sc_crates_small", 198, 140, 4), ("sc_street_lamp", 214, 142, 6), ("sc_street_lamp", 240, 130, 6)], nudge=5)
    # ---- the Cuttings, and it's all stacked up to dry
    K.put(L, [("th_tarred_logs", x, y, 5) for x, y in ((190, 226), (204, 224), (216, 226), (228, 222), (240, 228), (186, 194), (240, 194))] + [("th_stilt_house", 244, 212, 10), ("sc_street_lamp", 208, 184, 6), ("th_giant_cart", 196, 232, 8)], nudge=5)
    # ---- the Longship
    K.put(L, [("sc_carved_post", 82, 219, 10), ("sc_carved_post", 144, 219, 8), ("th_shield_rack", 100, 229, 5), ("th_shield_rack", 124, 229, 5), ("stv_broken_mast", 114, 218, 12), ("sc_street_lamp", 118, 234, 6), ("th_great_anchor", 78, 226, 7)], road_ok=True, nudge=3)
    # ---- the Brown Row: they've each got a chair
    K.put(L, [("sc_shield_bench", x, y, 4) for x, y in ((156, 209), (166, 207), (176, 210), (158, 222), (172, 222))] + [("sc_street_lamp", 164, 212, 6), ("mg_willow", 180, 204, 11), ("mg_willow", 150, 226, 11), ("sc_garden_bowl", 168, 225, 3)], nudge=4)
    # ---- the Wrong Pool. There's no sign. There used to be a sign
    K.put(L, [("fe_dead_snag", 74, 168, 10), ("fe_reeds", 54, 170, 4), ("fe_reeds", 71, 182, 4), ("fe_reeds", 53, 183, 4), ("ps_reed_clump", 66, 187, 3)], nudge=2)
    K.put(L, [("stv_lily_pads", 40, 118, 4), ("stv_lily_pads", 88, 70, 4), ("mg_willow", 40, 108, 12), ("mg_willow", 80, 104, 12), ("fe_sinking_tree", 34, 140, 9), ("fe_sinking_tree", 92, 188, 8), ("fe_nurse_log", 60, 150, 4)], shore_ok=True, nudge=6)


_NT = (.92, 1.0, 1.06)
dress_module(globals(), SPEC, rock_h=2.6, chasm_d=3.0, dark=0.0, deep_col=(150, 190, 235), sunk=[(IRON, .6), (_bed[1], .5), (_bed[2], .5), (_bed[3], .5), (ZIG, -.7), (GANGWAYS, -.6), (RAFT, -.5), (SHIP, -1.2), (DECK, 1.0), (MUSTERMOUND, -.9)],
             ground=[("ledge", (_FE + "marsh_grass.png", .98, .8, _NT), LEDGE, 4.0, 3.2, False), ("raft", (_FE + "marsh_grass.png", 1.10, .55, (1.10, 1.0, .72)), RAFT, 5.0, .8, False), ("ringw", g("tarred_planks", 1.7, .8), RINGWAY, 7.0, .3, True), ("green", g("rutted_path", 1.0, .7), GREEN, 5.0, 1.0, False), ("ties", g("log_wall", 1.0), TIES, 8.0, .2, True), ("iron", g("bog_iron", .96, .85), IRON, 4.8, 2.2, False), ("terr", g("red_clay", .72, .8), TERRACE, 5.6, .3, False),
                     ("peat", (_FE + "river_mud.png", 1.0, .8), PEATFIELD, 4.2, 2.4, False), ("shipmud", (_FE + "river_mud.png", .92, .8), SHIPMUD, 4.2, 3.0, False), ("ship", g("tarred_planks", 1.15, .9), SHIP, 7.0, .3, True), ("deck", g("tarred_planks", 1.75, .8), DECK, 7.6, .3, True), ("thw", g("tarred_planks", 1.0, .9), THWARTS, 8.4, .2, True), ("mound", (_FE + "mist_moss.png", 1.06, .8), MUSTERMOUND, 4.2, 2.6, False), ("brown", g("root_moss", 1.0, .8), BROWN, 4.2, 2.4, False),
                     ("wring", (_FE + "marsh_grass.png", 1.06, .8, _NT), WRONGRING, 4.2, 2.2, False), ("zig", g("tarred_planks", 1.7, .8), ZIG, 9.0, .3, True), ("gang", g("tarred_planks", 1.7, .8), GANGWAYS, 9.0, .3, True)],
             floor=[("sky", g("open_sky", 1.16), WRONG)],
             shades=[(S.ell(150, 134, 40, 28, 0, 2, 640) - RAFT, (.80, .86, .94), 5.0)], glows=[(WRONG, (190, 220, 255), 1.6, .34), (S.many([S.ell(146 + math.cos(k * math.pi / 5 + .2) * 28, 142 + math.sin(k * math.pi / 5 + .2) * 20, 1.4, 1.1, 0, .1, 650 + k) for k in range(10)]), (255, 190, 96), 6.0, .42), (S.many([S.ell(x, y, 1.4, 1.1, 0, .1, 670 + i) for i, (x, y) in enumerate(((138, 97), (162, 91), (174, 99), (128, 99), (110, 145), (182, 137), (156, 169), (124, 115)))]), (255, 200, 120), 5.0, .50), (IRONPOOLS, (255, 120, 60), 2.0, .22),
                                                                                                                       (S.many([S.ell(x, y, 1.2, 1.0, 0, .1, 680 + i) for i, (x, y) in enumerate(((138, 37), (112, 49), (142, 53), (146, 73), (126, 91), (152, 101), (214, 141), (240, 129), (208, 183), (118, 233), (164, 211)))]), (255, 190, 100), 5.0, .34)])
D.K.install(globals(), SPEC, "It's getting dark. It's been getting dark for some time. There's a road made of planks, and it goes off across the wet, and it turns a corner for no reason. It's all water, in little round pools, as far as you can see, and every one of them's got the same bit of sky in it. There's a signpost. It says 'NOTHING OUT HERE,' and somebody's added, 'SORRY.' There's a light, a long way off. It's gone out. There's another one.", 133011, MARSH_TREES, MARSH_CLUTTER, spacing=11, grove_keep=.5)
