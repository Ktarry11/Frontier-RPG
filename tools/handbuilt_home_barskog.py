"""
Hand-built: Barskog (280x240), level 60 (docs/barskog_brief.md, 27 Dec 2026). The first country of Thunvald's old road.

THE PLACE. It's a forest, in the winter, and it's dark by three in the afternoon. The big trees are so big that what you see of them is a wall with bark on it. You go round. In between there are little ones, that are only as big as pines. It's all blue, and it doesn't make a sound. And then there's a yellow window. There's one in every house, and it's left lit all night, and it isn't for anybody in the house.

    The Stair's Head ... two stone men with no faces, and the way down (26,214)     Lamp Lane .......... from there to the village
    Kveldsro ........... eleven houses, eleven windows (150,58)                     The Long Trunk ..... the Grandmother, who came down in the autumn, all the way across the country
    The Root-Hole ...... where she was standing (52,64)                             The Elk Ford ....... the river's frozen, and you can see down (196,112)
    The Birch Rooms .... (240,150)     The Huntsman's Table .. a stump (226,206)    The Stillness ...... there's nothing there (120,196)

HARD CONTRACTS (world/homebrew_zones.py)
  (26, 222) <-> Hinterlands West, by the giants' stair   (238, 36) <-> the Night Hall   (124, 101) <-> Inside the Grandmother   (24, 136) <-> the Winter Den
"""
import math

import numpy as np

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_barskog"
NAME, REGION = "Barskog", "Thunvald"
W, H = 280, 240
HALL, INSIDE, DEN = "The Night Hall", "Inside the Grandmother", "The Winter Den"
DOORS = {(26, 222): ("Hinterlands West", (26, 216)), (238, 36): (HALL, (238, 44)), (124, 101): (INSIDE, (124, 109)), (24, 136): (DEN, (24, 144))}
CAVES = {(26, 222): ("ent_exit_kharad_stair", 9, 8), (238, 36): ("ent_moonlit_arch", 10, 10), (124, 101): ("ent_hollow_tree", 9, 10), (24, 136): ("ent_druid_grove_cave", 9, 8)}
START = (26, 212)
SHEET = D.boreal()
S = Shapes(W, H, 6301)
# ---- the big ones: only the foot of each. There's a good deal of forest that's just the gaps between them
_BIG = [(20, 24, 13, 10), (92, 22, 12, 9), (196, 20, 13, 9), (262, 66, 11, 9), (104, 52, 8, 7), (196, 66, 9, 7), (88, 136, 12, 10), (54, 176, 13, 10), (150, 150, 11, 9), (196, 164, 12, 10), (266, 118, 10, 9), (156, 214, 12, 9), (90, 222, 11, 8), (262, 222, 11, 9), (30, 104, 9, 8), (234, 88, 9, 7), (12, 172, 9, 10), (120, 126, 7, 6), (186, 224, 8, 6), (62, 22, 7, 6), (150, 20, 9, 6)]
BIG = S.many([S.ell(x, y, a, b, (x * 7) % 40 - 20, 1.6, 100 + i) for i, (x, y, a, b) in enumerate(_BIG)])
ROOTS = S.many([S.stroke([(x + a * .7 * math.cos(t), y + b * .7 * math.sin(t)), (x + a * 1.25 * math.cos(t + .18), y + b * 1.3 * math.sin(t + .18)), (x + a * 1.75 * math.cos(t + .05), y + b * 1.8 * math.sin(t + .05))], [2.4, 1.5, .5], .5, seed=300 + i * 9 + k) for i, (x, y, a, b) in enumerate(_BIG) for k, t in enumerate(np.linspace(.4 + i, 6.0 + i, 6))])
# ---- the Grandmother, lying down. She goes from one side to the other, and they've cut three gates through her
TRUNK = S.stroke([(66, 70), (106, 86), (150, 98), (200, 122), (252, 138), (292, 146)], [9.5, 8.6, 7.6, 6.4, 4.8, 3.4], .8, seed=1)
GATES = S.many([S.poly([(92, 66), (100, 66), (98, 98), (88, 96)], .5, seed=2), S.poly([(158, 86), (167, 88), (164, 118), (154, 114)], .5, seed=3), S.poly([(222, 116), (230, 118), (226, 144), (218, 142)], .5, seed=4)])
TRUNK = TRUNK - GATES
BOUGHS = S.many([S.stroke([(196, 122), (204, 106), (216, 98)], [2.6, 1.8, .8], .5, seed=5), S.stroke([(210, 128), (214, 144), (208, 156)], [2.4, 1.6, .7], .5, seed=6), S.stroke([(240, 136), (252, 124), (258, 108)], [2.2, 1.4, .6], .5, seed=7), S.stroke([(248, 140), (252, 154), (262, 164)], [2.0, 1.3, .6], .5, seed=8)])
HOLE = S.poly([(34, 58), (44, 50), (58, 52), (64, 62), (60, 74), (48, 78), (36, 72)], 1.8, 5, seed=9)
TORN = HOLE.grow(6.5)
DISC = S.many([S.stroke([(66, 70), (70 + 4 * math.cos(t), 68 + 13 * math.sin(t)), (66 + 7 * math.cos(t), 68 + 17 * math.sin(t))], [2.6, 1.6, .5], .5, seed=20 + k) for k, t in enumerate(np.linspace(-1.5, 1.5, 7))])
# ---- the river's frozen, and there's snow blown off it in the middle
RIVER = S.stroke([(170, -8), (176, 22), (170, 46), (180, 74), (192, 104), (204, 134), (196, 160), (178, 184), (172, 212), (176, 250)], [5.5, 6.5, 6, 7, 9, 7, 6.5, 6, 7, 7], 1.4, seed=30)
CLEAR_ICE = S.stroke([(176, 60), (184, 82), (194, 108), (202, 132), (196, 156)], [2.0, 3.4, 5.2, 3.6, 1.6], 1.2, seed=31)
KVELD = S.poly([(112, 44), (132, 36), (160, 40), (166, 58), (152, 74), (124, 74), (108, 62)], 2.0, 5, seed=32)
BIRCHES = S.poly([(218, 156), (236, 148), (258, 150), (270, 164), (264, 186), (240, 190), (220, 180)], 2.0, 5, seed=33)
TABLE = S.ell(226, 206, 14, 10, 0, .5, 34)
STILL = S.ell(120, 192, 19, 14, 0, 1.6, 35)
HEADLAND = S.ell(26, 212, 15, 11, 0, 1.6, 36)
RIM = (S.poly([(-20, -20), (310, -20), (310, 4), (220, 7), (120, 3), (40, 7), (-20, 4)], 2.2, 6, seed=80) + S.poly([(-20, 0), (5, 14), (4, 80), (7, 150), (4, 200), (6, 236), (-20, 250)], 2.0, 6, seed=81) + S.poly([(310, 0), (274, 14), (277, 90), (273, 160), (276, 226), (310, 250)], 2.2, 6, seed=82) + S.poly([(-20, 260), (-20, 233), (14, 233), (40, 231), (150, 234), (230, 231), (310, 234), (310, 260)], 2.0, 6, seed=83))
SAPLINGS = S.many([S.ell(x, y, a, b, 0, 1.6, 200 + i) for i, (x, y, a, b) in enumerate(((38, 40, 9, 7), (120, 20, 11, 7), (226, 22, 8, 6), (84, 108, 10, 7), (56, 128, 11, 8), (60, 154, 9, 6), (24, 184, 8, 6), (72, 200, 11, 8), (120, 158, 10, 7), (150, 182, 8, 7), (140, 118, 9, 5), (222, 104, 8, 6), (250, 98, 8, 6), (240, 128, 7, 4), (204, 190, 8, 7), (210, 40, 9, 7), (254, 26, 7, 6), (102, 206, 7, 5), (136, 224, 9, 5), (206, 214, 7, 7), (180, 144, 6, 5), (40, 90, 7, 5), (12, 58, 6, 9), (264, 142, 7, 5)))])
ROADS = {"lane": ([(26, 212), (40, 204), (44, 190), (36, 172), (34, 152), (46, 138), (66, 126), (74, 110), (90, 96), (94, 80), (100, 68), (116, 62), (132, 60)], 2.4), "den": ([(34, 152), (24, 144)], 1.8), "vill": ([(116, 62), (132, 60), (148, 56), (162, 60), (174, 66)], 2.4), "gate": ([(162, 60), (160, 82), (160, 102), (158, 122), (166, 138), (178, 150)], 2.2), "inside": ([(100, 100), (112, 106), (124, 108), (142, 116), (158, 122)], 2.0), "hall": ([(174, 66), (186, 48), (210, 54), (228, 52), (238, 44)], 2.0),
         "still": ([(166, 138), (150, 166), (138, 180), (122, 192)], 2.0), "back": ([(122, 192), (100, 190), (78, 184), (72, 164), (66, 142), (66, 126)], 2.0), "birch": ([(178, 150), (206, 146), (222, 140), (226, 128), (228, 112), (214, 78), (210, 54)], 2.0), "rooms": ([(222, 140), (230, 160), (244, 168)], 2.0), "table": ([(244, 168), (240, 188), (228, 200)], 2.0), "root": ([(100, 68), (84, 56), (70, 50)], 1.8)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=HOLE, wood=SAPLINGS, clear=KVELD + STILL.grow(3) + TABLE.grow(3) + HEADLAND + RIVER + TORN, rock=RIM + BIG + TRUNK + BOUGHS)
CLEARINGS = [(26, 212, 12, 8), (238, 46, 12, 6), (124, 109, 11, 6), (24, 145, 10, 5), (140, 58, 24, 11)]
BLUEBELL_PATCHES = [(244, 168, 26, 20)]
TRODDEN = [(140, 58, 20, 9), (26, 212, 9, 6)]
LIFT, TINT = (1.12, 1.04), (.88, .94, 1.05)
NPC_POSITIONS = {"bsk_innkeeper": (132, 62), "bsk_shop": (152, 62), "bsk_smith": (160, 54), "bsk_lamps": (144, 60), "bsk_brother": (120, 58), "bsk_singer": (138, 68), "bsk_dwarf": (126, 68), "bsk_troll": (150, 70), "bsk_dead": (114, 66)}
SUBZONES = [("The Stair's Head", 8, 198, 38, 30, None), ("Kveldsro", 108, 34, 62, 42, None), ("The Root-Hole", 28, 44, 46, 42, None), ("The Elk Ford", 176, 92, 34, 44, None), ("The Birch Rooms", 214, 146, 58, 46, None), ("The Huntsman's Table", 208, 194, 38, 26, None), ("The Stillness", 98, 174, 44, 36, None), ("Lamp Lane", 24, 128, 50, 72, None), ("The Long Trunk", 74, 70, 120, 42, None)]
NO_TREES = [(140, 56, 36, 24), (26, 212, 20, 16), (50, 64, 24, 22), (120, 192, 26, 20), (226, 206, 20, 15), (238, 46, 14, 10)]
CHEST_SPOTS = [(14, 38), (80, 40), (252, 48), (108, 146), (70, 220), (266, 186), (216, 166), (126, 28)]
NPCS = {"ford": (185, 120), "birch": (238, 172), "table": (214, 200), "root": (76, 52), "stair": (34, 208), "lane": (42, 146), "trunk": (112, 104)}
SPOTS = {"village": [140, 67], "window": [122, 64], "ford": [194, 113], "birch": [250, 164], "birch_b": [232, 180], "table": [222, 212], "still": [120, 194], "still_b": [110, 186], "root": [74, 58], "stair": [26, 206], "lane_a": [44, 190], "lane_b": [36, 162], "lane_c": [66, 126], "lane_d": [84, 100], "trunk": [140, 106], "gate": [160, 100], "north": [80, 38], "hall": [228, 52]}
LAMPS = [(40, 200), (48, 188), (32, 166), (42, 150), (60, 124), (80, 110), (88, 92), (106, 62), (170, 60), (190, 46), (218, 50)]


def dress(L):
    # ---- the Stair's Head: they were put here to see who came up, and that's all worn off
    K.put(L, [("th_ancestor", 16, 214, 17), ("th_ancestor", 38, 216, 17), ("th_runestone", 14, 204, 6)], nudge=5)
    # ---- Lamp Lane: one to a bend
    K.put(L, [("ip_lantern_post", x, y, 6) for x, y in LAMPS], nudge=4)
    # ---- Kveldsro. Every one of them's got a lit window, and it's on the side that faces the wood
    K.put(L, [("th_stump_house", 132, 56, 14), ("th_cottage", 116, 54, 11), ("th_longhouse", 150, 50, 14), ("th_stump_house", 162, 68, 12), ("th_cottage", 146, 76, 10), ("th_stump_house", 118, 76, 12), ("th_smithy", 166, 48, 11), ("th_fire_pit", 140, 64, 6), ("th_feast_table", 134, 70, 6), ("th_tarred_logs", 126, 48, 6), ("th_tarred_logs", 156, 78, 6), ("th_gong", 128, 66, 6), ("ip_lantern_post", 146, 66, 6), ("ip_lantern_post", 124, 62, 6), ("th_barrel_and_mug", 154, 58, 5)], road_ok=True, nudge=6)
    # ---- the Root-Hole
    K.put(L, [("vot_fallen_log", 78, 62, 8), ("th_runestone", 32, 84, 7), ("vot_fallen_log", 40, 46, 7), ("th_giant_cart", 84, 50, 9)], nudge=5)
    # ---- the Birch Rooms
    K.put(L, [("mg_silver_birch", x, y, h) for x, y, h in ((222, 162, 15), (232, 154, 16), (246, 152, 15), (260, 158, 16), (268, 170, 14), (262, 182, 16), (250, 188, 15), (236, 188, 14), (222, 176, 15), (240, 164, 13), (254, 172, 14))] + [("th_worn_statue", 246, 178, 8)], nudge=5)
    # ---- the Huntsman's Table: somebody felled this one, once, and it was before anybody was writing it down
    K.put(L, [("th_stone_ring", 226, 208, 13), ("th_fire_pit", 214, 210, 5), ("th_war_banner", 240, 202, 7)], nudge=4)
    # ---- the Elk Ford, and what's under the ice
    K.put(L, [("th_runestone", 206, 118, 6), ("vot_fallen_log", 184, 128, 6), ("th_giant_cart", 178, 112, 8)], nudge=5)
    # ---- the Stillness: there isn't anything here. There's one lamp, and it's out
    K.put(L, [("ps_fallen_lantern", 120, 188, 3)], nudge=3)


dress_module(globals(), SPEC, rock_h=7.2, chasm_d=9.0, dark=0.0, deep_col=(140, 176, 224), sunk=[(TORN, .9), (ROOTS, -.8), (TABLE, -1.2), (RIVER, .5)],
             ground=[("roots", ("worldtree/ground/wt_root_bark.png", .92, .8), ROOTS + DISC, 5.0, .5, False), ("vill", g("frost_soil", 1.08), KVELD, 4.0, 3.0, False), ("leaves", g("birch_leaves", 1.06), BIRCHES, 4.2, 3.0, False), ("still", ("frontier_town/ground/ft_snow_powder.png", 1.16, .8, (.94, 1.0, 1.10)), STILL, 5.0, 2.4, False), ("table", ("worldtree/ground/wt_carved_bark.png", 1.24, .9), TABLE, 4.6, .4, False),
                     ("torn", g("frost_soil", .72), TORN, 4.6, 2.2, False), ("ice", ("cold_lands/ground/cl_river_ice.png", 1.0, .95), RIVER, 5.0, .9, False), ("clearice", g("glacier_ice", 1.10), CLEAR_ICE, 5.0, 1.2, False), ("head", g("block_wall", .98), HEADLAND, 4.4, 2.0, False)],
             floor=[("rim", g("pine_needles", .62, .8, (.86, .96, 1.10)), RIM), ("top", ("worldtree/ground/wt_root_bark.png", 1.05, .75), BIG), ("up", ("worldtree/ground/wt_root_bark.png", .52, .7, (.86, .94, 1.12)), BIG.grow(-2.2)), ("upper", ("worldtree/ground/wt_root_bark.png", .24, .6, (.80, .92, 1.2)), BIG.grow(-4.6)), ("log", ("worldtree/ground/wt_lichen_bark.png", 1.16, .9), TRUNK + BOUGHS), ("down", g("open_sky", 1.2), HOLE)],
             shades=[(BIG.grow(9), (.70, .78, .92), .7)], glows=[(HOLE, (170, 210, 255), 7.0, .45), (S.many([S.ell(x, y, 1.4, 1.4) for x, y in LAMPS]), (255, 176, 84), 5.0, .34), (S.many([S.ell(x, y, 2, 1.6) for x, y in ((132, 60), (116, 58), (150, 56), (162, 70), (146, 78), (118, 78), (140, 64))]), (255, 176, 84), 6.0, .36), (CLEAR_ICE, (120, 200, 255), 4.0, .14)])
D.K.install(globals(), SPEC, "You come up off the last step on your hands and knees, and it's dark. It wasn't dark a minute ago. It's snowing, a little, straight down. You put your hand on a wall to get your breath, and it's got bark on it. You look to the left of it, and to the right of it, and it's a tree. There isn't a sound. A long way in, there's one yellow window.", 63011, D.BOREAL_TREES, D.BOREAL_CLUTTER, spacing=13, grove_keep=.35)
