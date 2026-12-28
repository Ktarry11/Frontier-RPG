"""
Hand-built: Dypnatt (292x260), level 60 (docs/dypnatt_brief.md, 27 Dec 2026). The last of the four far countries.

THE PLACE. It's the underneath. There's rock over your head, and there's nothing under your feet but rope. Everything that's ever been dropped in Thunvald comes by here in the end, and they've got a net out. If it was you that fell then they've got a blanket, and there's soup, and nobody asks you how you did it.

    The Bottom of the Pool ... down out of Myrvann, on a rope (40,44)       The Found Shelf ......... it's in case somebody comes for it (92,88)
    Fangnett ................. the town. It's a net (146,134)              The Coffin Loft ......... they hang down through the roof (150,42)
    The Umbrella Yard ........ it's the slag (238,48)                      The White Curtain ....... it's the sand (248,130)
    The Down-Growing Wood .... it grows down (56,196)                      Where the Rain Starts ... (146,220)
    The Dropped Stitch ....... there's a hole in the big net (236,208)     The Hollow Root ......... (24,126)

HARD CONTRACTS (world/homebrew_zones.py)
  (40, 34) <-> Myrvann   (236, 190) <-> Under the Dropped Stitch   (150, 28) <-> the Coffin Loft   (20, 118) <-> the Hollow Root
"""
import math

import numpy as np

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_dypnatt"
NAME, REGION = "Dypnatt", "Thunvald"
W, H = 292, 260
STITCH, LOFT, ROOT = "Under the Dropped Stitch", "The King's Side of the Loft", "Inside the Hollow Root"
DOORS = {(40, 34): ("Myrvann", (40, 43)), (236, 190): (STITCH, (236, 197)), (150, 28): (LOFT, (150, 37)), (20, 118): (ROOT, (28, 124))}
CAVES = {(40, 34): ("ent_exit_wishing_well", 9, 8), (236, 190): ("ent_exit_spider_web_b", 11, 10), (150, 28): ("ent_exit_crypt_stairs", 9, 8), (20, 118): ("ent_exit_root_hollow", 9, 8)}
START = (40, 48)
_FE = "feralas/ground/fe_"
SHEET = K.sheet(forest_floor=g("root_moss", 1.08, .8, (.92, 1.0, 1.06)), forest_grass=(_FE + "mist_moss.png", .92, .8, (.90, 1.0, 1.08)), fern_floor=(_FE + "mist_moss.png", 1.06, .8), root_earth=(_FE + "loam_roots.png", 1.0, .8), needle_mulch=g("root_moss", .94, .8), bluebell=(_FE + "mist_moss.png", 1.16, .8), road_centre=g("tarred_planks", 1.55, .7), road_edge=(_FE + "loam_roots.png", .90, .8),
                lake_shallow=(_FE + "reed_water.png", 1.1, .7, (.92, 1.0, 1.16)), lake_deep=(_FE + "sea_shallow.png", .80, .8), stream_bed=(_FE + "river_mud.png", .9), lake_mud=(_FE + "river_mud.png", .9), beach=(_FE + "river_mud.png", 1.0), wet_sand=(_FE + "river_mud.png", .86),
                rocky_ground=(_FE + "loam_roots.png", .92, .8), canopy=(_FE + "mist_moss.png", .54, .8), cliff_a=(_FE + "loam_roots.png", .86, .9), cliff_b=(_FE + "loam_roots.png", .60, .9))
_T = D._T
UNDER_TREES = {"big": [_T("dyp_hanging_tree", 12)], "mid": [_T("dyp_hanging_tree", 9)], "small": [_T("asp_ferns", 2)], "woods": [_T("dyp_hanging_tree", 13), _T("dyp_hanging_tree", 11), _T("dyp_hanging_tree", 9)]}
UNDER_CLUTTER = [(0.012, 18, "asp_ferns", 2, K.where("asp_ferns"))]
S = Shapes(W, H, 17101)
_in = lambda A, B: A - (A - B)      # noqa: E731
_limb = lambda pts, w, s: S.stroke(pts, w, 1.2, seed=s)      # noqa: E731
# ---- what there is to stand on. The rest of it isn't anything
POOLEND = S.ell(40, 46, 20, 14, 0, 1.6, 1)
FOUND = S.ell(92, 90, 21, 13, 0, 1.6, 2)
LOFTPAD = S.poly([(126, 36), (150, 26), (174, 36), (172, 52), (150, 58), (128, 52)], 2.0, 5, seed=3)
YARD = S.poly([(212, 36), (238, 26), (266, 38), (266, 60), (240, 70), (214, 60)], 2.0, 5, seed=4)
CURTAIN = S.poly([(228, 116), (250, 106), (270, 120), (270, 144), (248, 154), (228, 144)], 2.0, 5, seed=5)
WOODPAD = S.poly([(16, 186), (36, 168), (66, 164), (92, 178), (98, 204), (80, 228), (48, 236), (20, 222)], 3.0, 5, seed=6)
RAINPAD = S.poly([(118, 212), (142, 202), (170, 208), (180, 226), (160, 242), (128, 240), (114, 228)], 2.4, 5, seed=7)
ROOTPAD = S.ell(26, 124, 17, 14, 0, 1.8, 8)
BIGNET = S.ell(236, 210, 34, 26, 0, .3, 9)
NETHOLE = S.poly([(230, 214), (240, 209), (250, 214), (248, 224), (238, 228), (229, 223)], 1.0, 5, seed=10)
_oct = lambda r, q, s: S.poly([(146 + r * math.cos(math.pi * (k + .5) / 6), 136 + q * math.sin(math.pi * (k + .5) / 6)) for k in range(12)], .2, 9, seed=s)      # noqa: E731
TOWNNET = _oct(44, 32, 12)
BOARDS = _oct(15, 10.4, 13)
WALK = _oct(33, 23.6, 14) - _oct(28.6, 20, 15)
SPOKES = S.many([S.stroke([(146 + 13 * math.cos(t), 136 + 9 * math.sin(t)), (146 + 31 * math.cos(t), 136 + 22 * math.sin(t))], 1.7, .1, seed=16 + i) for i, t in enumerate([math.pi * k / 3 + .26 for k in range(6)])])
# ---- roots, as thick as a street. It's how you get about
LIMBS = S.many([_limb([(48, 54), (62, 70), (80, 84)], 4.2, 30), _limb([(104, 96), (116, 108), (124, 118)], 4.4, 31), _limb([(148, 54), (152, 74), (148, 92), (146, 108)], 4.0, 32), _limb([(180, 116), (196, 96), (210, 80), (224, 64)], 4.2, 33), _limb([(188, 138), (208, 134), (232, 130)], 4.2, 34), _limb([(176, 156), (194, 170), (210, 190)], 4.2, 35),
                _limb([(146, 164), (150, 184), (146, 206)], 4.0, 36), _limb([(114, 154), (100, 168), (84, 182)], 4.2, 37), _limb([(78, 98), (56, 106), (38, 118)], 4.0, 38), _limb([(26, 136), (30, 156), (38, 172)], 4.0, 39), _limb([(250, 66), (258, 88), (252, 110)], 3.8, 40), _limb([(248, 150), (252, 170), (244, 188)], 3.8, 41), _limb([(94, 206), (108, 214), (120, 220)], 3.8, 42), _limb([(176, 224), (192, 220), (206, 214)], 3.8, 43),
                _limb([(100, 80), (114, 66), (130, 50)], 3.6, 44), _limb([(172, 44), (192, 50), (214, 50)], 3.6, 45)])
_twig = lambda x, y, a, n, s: S.stroke([(x, y), (x + math.cos(a) * n * .5, y + math.sin(a) * n * .5 + 1.4), (x + math.cos(a) * n, y + math.sin(a) * n)], .9, .6, seed=s)      # noqa: E731
TWIGS = S.many([_twig(x, y, a, n, 50 + i) for i, (x, y, a, n) in enumerate(((62, 70, 2.4, 13), (116, 108, 2.6, 12), (152, 74, .3, 14), (196, 96, 3.6, 13), (208, 134, 1.3, 13), (194, 170, -.4, 14), (150, 184, .5, 13), (100, 168, 3.5, 13), (56, 106, 4.2, 14), (30, 156, 3.0, 11), (258, 88, .2, 12), (252, 170, .4, 12), (108, 214, 1.8, 12), (192, 220, 1.4, 13), (114, 66, 3.9, 12), (192, 50, 4.6, 12), (206, 84, .6, 11), (126, 160, 1.9, 10)))])
LAND = S.many([POOLEND, FOUND, LOFTPAD, YARD, CURTAIN, WOODPAD, RAINPAD, ROOTPAD, BIGNET, TOWNNET, LIMBS]) - NETHOLE
VOID = S.poly([(-30, -30), (W + 30, -30), (W + 30, H + 30), (-30, H + 30)], .1, 9, seed=70) - LAND
# ---- rope: the mesh of the two nets, and the lines that hold them up
MESH = _in(S.many([S.stroke([(146 - 50 + 6.4 * k, 100), (146 - 50 + 6.4 * k + 22, 172)], .46, .1, seed=71 + k) for k in range(-3, 17)] + [S.stroke([(146 + 50 - 6.4 * k, 100), (146 + 50 - 6.4 * k - 22, 172)], .46, .1, seed=95 + k) for k in range(-3, 17)]), TOWNNET)
MESH2 = _in(S.many([S.ell(236, 210, r, r * .765, 0, .2, 120 + i) - S.ell(236, 210, r - .95, (r - .95) * .765, 0, .2, 120 + i) for i, r in enumerate((13, 19, 25, 31))] + [S.stroke([(236 + 6 * math.cos(t), 210 + 5 * math.sin(t)), (236 + 34 * math.cos(t), 210 + 26 * math.sin(t))], .46, .1, seed=130 + i) for i, t in enumerate([math.pi * k / 9 + .1 for k in range(18)])]), BIGNET - NETHOLE.grow(1))
EDGE = (TOWNNET - TOWNNET.grow(-1.0)) + (BIGNET - BIGNET.grow(-1.0))
GUYS = S.many([S.stroke(p, .36, .1, seed=150 + i) for i, p in enumerate(([(104, 126), (70, 118)], [(108, 118), (88, 104)], [(186, 122), (220, 108)], [(188, 150), (228, 146)], [(110, 156), (94, 176)], [(166, 164), (170, 206)], [(126, 164), (124, 210)], [(166, 106), (172, 56)], [(126, 106), (128, 56)], [(204, 204), (180, 222)], [(262, 194), (262, 150)], [(212, 192), (182, 160)]))])
# ---- what's coming down
SANDFALL = S.stroke([(280, -10), (278, 60), (279, 130), (277, 270)], 3.0, 1.0, seed=170)
SANDHEAP = S.ell(262, 126, 9, 7, 0, 1.2, 171)
RAINPOOLS = S.many([S.ell(x, y, a, b, 0, .8, 172 + i) for i, (x, y, a, b) in enumerate(((134, 222, 7, 4.4), (152, 230, 8, 4.8), (164, 218, 6, 4), (146, 214, 4.4, 3)))])
SPLASHES = S.many([S.ell(x, y, r, r * .8, 0, .5, 180 + i) for i, (x, y, r) in enumerate(((224, 44, 2.6), (246, 40, 2.2), (256, 52, 2.8), (236, 60, 2.4), (220, 54, 1.8)))])
ROADS = {"pool": ([(40, 48), (50, 56), (62, 70), (80, 84), (92, 90)], 1.8), "in": ([(92, 90), (104, 96), (116, 108), (124, 118), (134, 128)], 1.9), "loft": ([(150, 38), (148, 54), (152, 74), (148, 92), (146, 108), (146, 124)], 1.8), "yard": ([(162, 128), (180, 116), (196, 96), (210, 80), (224, 64), (238, 50)], 1.8), "curt": ([(162, 136), (188, 138), (208, 134), (232, 130), (246, 130)], 1.8), "big": ([(160, 144), (176, 156), (194, 170), (210, 190), (222, 198), (236, 198)], 1.8), "rain": ([(146, 148), (146, 164), (150, 184), (146, 206), (146, 210)], 1.7), "wood": ([(134, 144), (114, 154), (100, 168), (84, 182), (60, 196)], 1.8), "root": ([(92, 90), (78, 98), (56, 106), (38, 118), (28, 124)], 1.7)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=VOID, water=RAINPOOLS, water_deep=1.6, wood=WOODPAD.grow(-6), clear=S.many([TOWNNET, BIGNET, LIMBS, YARD, CURTAIN, LOFTPAD, RAINPAD, POOLEND, FOUND, ROOTPAD]), rock=None)
CLEARINGS = [(40, 48, 12, 7), (92, 90, 12, 7), (60, 196, 10, 6), (28, 125, 8, 5), (150, 40, 9, 5)]
BLUEBELL_PATCHES = [(40, 206, 12, 8), (74, 208, 12, 7), (60, 180, 10, 6)]
TRODDEN = [(40, 48, 8, 5)]
LIFT, TINT = (1.16, 1.10), (.94, 1.0, 1.06)
NPC_POSITIONS = {"dyp_innkeeper": (138, 134), "dyp_shop": (156, 134), "dyp_smith": (154, 141), "dyp_tora": (146, 142), "dyp_pip": (134, 140), "dyp_gnome": (142, 130), "dyp_orc": (150, 130)}
SUBZONES = [("The Bottom of the Pool", 18, 28, 46, 34, None), ("The Found Shelf", 70, 74, 44, 32, None), ("Fangnett", 100, 102, 92, 68, None), ("The Coffin Loft", 122, 22, 56, 40, None), ("The Umbrella Yard", 208, 22, 62, 52, None), ("The White Curtain", 224, 102, 52, 56, None), ("The Down-Growing Wood", 14, 160, 88, 80, None), ("Where the Rain Starts", 112, 198, 72, 48, None), ("The Dropped Stitch", 200, 180, 74, 60, None), ("The Hollow Root", 6, 106, 40, 36, None)]
NO_TREES = [(146, 136, 48, 36), (236, 210, 36, 28), (238, 48, 32, 26), (248, 130, 26, 28), (150, 42, 28, 20), (146, 222, 36, 24), (40, 46, 22, 16), (92, 90, 22, 14), (26, 124, 18, 15), (60, 196, 12, 8)]
CHEST_SPOTS = [(26, 48), (76, 92), (168, 48), (262, 44), (266, 138), (24, 212), (122, 230), (264, 210)]
NPCS = {"shelf": (98, 88), "loft": (158, 46), "yard": (232, 52), "curtain": (242, 126), "wood": (64, 192), "rain": (140, 208), "stitch": (222, 198)}
SPOTS = {"pool": [44, 50], "shelf": [86, 92], "town": [146, 137], "loft": [142, 46], "yard": [244, 50], "curtain": [252, 134], "wood": [58, 198], "wood_b": [72, 192], "rain": [148, 222], "rain_b": [126, 230], "stitch": [226, 204], "net_e": [262, 214], "edge": [176, 136], "root": [30, 126], "walk_n": [146, 114], "walk_s": [146, 156]}


def dress(L):
    K.put(L, [("sc_street_lamp", 52, 44, 6), ("sc_street_lamp", 28, 50, 6), ("sn_rope_coil", 48, 40, 3), ("sc_shield_bench", 34, 54, 4), ("sn_pulley_hoist", 30, 42, 8)], nudge=3)
    # ---- the Found Shelf: it's in rows, and everything's got a ticket on it
    K.put(L, [("sc_barrel_rack", 80, 84, 4), ("sc_crates_small", 86, 82, 4), ("sc_crates_small", 104, 84, 4), ("th_giant_cart", 102, 97, 6), ("dh_anvil", 82, 97, 3), ("sc_garden_bowl", 90, 84, 3), ("sc_street_lamp", 94, 82, 6), ("th_worn_statue", 76, 90, 7), ("sc_supply_cart", 88, 100, 4)], nudge=3)
    # ---- Fangnett: it's all hung, and it goes up and down a bit when anybody sneezes
    K.put(L, [("sc_box_houses", 128, 122, 7), ("th_stump_house", 164, 122, 8), ("sc_box_houses", 172, 134, 7), ("sc_box_houses", 120, 136, 7), ("th_stump_house", 126, 152, 8), ("th_smithy", 164, 152, 8), ("sc_box_houses", 146, 160, 7), ("sc_long_table", 146, 134, 4), ("sc_soup_cauldron", 139, 140, 4), ("cs_washing_line", 136, 116, 5), ("cs_washing_line", 158, 160, 5)], road_ok=True, nudge=4)
    K.put(L, [("sc_street_lamp", round(146 + 31 * math.cos(t)), round(137 + 22 * math.sin(t)), 6) for t in [math.pi * k / 4 + .1 for k in range(8)]], road_ok=True, nudge=2)
    # ---- the Loft: they were buried a good deal too deep
    K.put(L, [("dyp_coffin", x, y, 5) for x, y in ((132, 42), (140, 38), (160, 38), (168, 44), (134, 51), (166, 52))] + [("sc_street_lamp", 146, 50, 6), ("sc_shield_bench", 156, 52, 4)], nudge=3)
    # ---- the Umbrella Yard
    K.put(L, [("dyp_umbrella", x, y, h) for x, y, h in ((222, 40, 7), (236, 38, 8), (250, 42, 7), (258, 56, 7), (242, 62, 7), (224, 58, 7))] + [("ab_slag_heap", 254, 36, 4), ("ab_slag_heap", 216, 50, 4), ("sc_street_lamp", 230, 46, 6), ("cv_burn_coal_cart", 246, 56, 4)], nudge=3)
    # ---- the White Curtain
    K.put(L, [("sc_supply_cart", 240, 136, 4), ("sc_barrel_rack", 236, 120, 4), ("th_worn_statue", 262, 138, 6), ("sn_scaffold", 254, 118, 7), ("sc_street_lamp", 244, 118, 6), ("sc_crates_small", 246, 144, 4)], nudge=3)
    # ---- the Down-Growing Wood, Where the Rain Starts, and the big net
    K.put(L, [("sc_street_lamp", 66, 202, 6), ("sn_rope_coil", 58, 190, 3), ("th_beehive", 46, 198, 4), ("sc_shield_bench", 72, 198, 4)], nudge=3)
    K.put(L, [("sc_garden_bowl", 142, 218, 3), ("sc_garden_bowl", 158, 224, 3), ("sc_garden_bowl", 130, 230, 3), ("sc_garden_bowl", 168, 228, 3), ("sc_street_lamp", 136, 208, 6), ("sc_street_lamp", 170, 212, 6), ("sc_shield_bench", 126, 220, 4)], shore_ok=True, nudge=3)
    K.put(L, [("sc_street_lamp", 212, 200, 6), ("sc_street_lamp", 258, 202, 6), ("sc_street_lamp", 216, 224, 6), ("sc_street_lamp", 260, 222, 6), ("sn_rope_coil", 218, 208, 3), ("sc_loom", 226, 194, 5), ("sn_rope_coil", 254, 216, 3)], nudge=3)
    K.put(L, [("sc_street_lamp", 34, 120, 6), ("sc_barrel_rack", 20, 132, 4)], nudge=3)


_N = (.62, .80, 1.10)
dress_module(globals(), SPEC, rock_h=3.0, chasm_d=7.0, dark=.0, deep_col=(40, 62, 110), sunk=[(BOARDS, -.6), (WALK, -.5), (SPOKES, -.5), (MESH, -.35), (MESH2, -.35), (EDGE, -.8), (SANDHEAP, -1.2), (SPLASHES, .5), (GUYS, -.4), (TWIGS, -.6)],
             ground=[("limb", (_FE + "loam_roots.png", 1.06, .9, (1.0, .98, 1.0)), LIMBS + TWIGS, 4.0, .8, False), ("town", g("open_sky", .80, .5, (.80, .92, 1.10)), TOWNNET, 5.0, .4, True), ("big", g("open_sky", .74, .5, (.78, .90, 1.10)), BIGNET, 5.0, .4, True), ("walk", g("tarred_planks", 1.55, .7), WALK, 7.0, .2, True), ("spoke", g("tarred_planks", 1.4, .7), SPOKES, 6.8, .2, True), ("boards", g("tarred_planks", 1.75, .7), BOARDS, 7.2, .2, True),
                     ("mesh", g("stubble", 1.42, .8, (1.06, .98, .82)), MESH, 6.0, .1, True), ("mesh2", g("stubble", 1.42, .8, (1.06, .98, .82)), MESH2, 6.0, .1, True), ("edge", g("stubble", 1.7, .8, (1.06, .98, .80)), EDGE, 6.4, .1, True), ("guys", g("stubble", 1.6, .8, (1.06, .98, .80)), GUYS, 8.0, .1, True),
                     ("sand", g("marble_sand", 1.30, .4), CURTAIN.grow(-4), 4.4, 3.0, False), ("heap", g("marble_sand", 1.60, .3), SANDHEAP, 5.0, 1.2, False), ("ash", g("ember_ash", 1.0, .6), YARD.grow(-3), 4.4, 2.6, False), ("spl", g("lava_crust", 1.3, 1.2), SPLASHES, 5.4, .5, False), ("loft", (_FE + "loam_roots.png", 1.20, .7), LOFTPAD.grow(-3), 4.4, 2.4, False)],
             floor=[("below", g("open_sky", .62, .62, _N), VOID), ("fall", g("marble_sand", 1.3, .3), _in(SANDFALL, VOID))],
             shades=[], glows=[(SPLASHES, (255, 130, 50), 2.6, .5), (S.many([S.ell(x, y, .55, .45, 0, .1, 240 + i) for i, (x, y) in enumerate(((16, 20), (22, 26), (12, 84), (66, 34), (110, 24), (190, 20), (278, 90), (200, 74), (106, 128), (12, 160), (106, 186), (196, 244), (214, 248), (90, 246), (184, 188), (282, 170), (96, 40), (230, 90), (70, 140), (74, 146), (80, 142)))]), (255, 176, 70), 1.3, .95),
                               (S.many([S.ell(146 + 31 * math.cos(t), 136 + 22 * math.sin(t), 1.4, 1.1, 0, .1, 270 + i) for i, t in enumerate([math.pi * k / 4 + .1 for k in range(8)])] + [S.ell(x, y - 1, 1.3, 1.0, 0, .1, 280 + i) for i, (x, y) in enumerate(((52, 44), (28, 50), (94, 82), (146, 50), (230, 46), (244, 118), (66, 202), (136, 208), (170, 212), (212, 200), (258, 202), (216, 224), (260, 222), (34, 120)))]), (255, 196, 110), 5.0, .48)])
D.K.install(globals(), SPEC, "You come down the rope for a long time, and there's blue, and there's more blue, and then there's a hand, and it's got you by the belt. \"There we go,\" says somebody. You're standing on a root. It's as wide as a street. Over your head there's rock, with trees growing out of it, and they're all growing down. You look at your feet. You look past your feet. There are some very small lights. That's a town. That's somebody's town, with a road going to it, and it's about four miles away. It's straight down.", 171011, UNDER_TREES, UNDER_CLUTTER, spacing=9, grove_keep=.7)
