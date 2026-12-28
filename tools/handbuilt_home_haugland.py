"""
Hand-built: Haugland (268x252), level 60 (docs/haugland_brief.md, 27 Dec 2026). The second country of Thunvald's old road.

THE PLACE. After Barskog you come out from under the trees, and there's all that sky. It's green downs, with the evening on them, and the turf's as short as a carpet. It's covered in round hills, and it takes you a little while to see that they're too round. Every one of them's got a front door. There are more people in Haugland who are dead than there are who aren't, by about forty to one, and they've still got the vote.

    The Chalk Road .... white, all the way up from the woods (134,232)      Tingstad .......... the town, in the hollow, and all of its doors look at somebody's mound (134,150)
    Kings' Row ........ seven big ones along the west, with their doors to the road     The Speaking Ground  a ring of steps cut in the turf (150,80)
    The Long Barrow ... the biggest there is, and it's got a light on (212,66)          The Chalk Man ..... he's cut in the hillside, and he's lying down, and he's got his back to you (222,140)
    The Dogs' Mounds .. small ones (78,214)      The Rope Sheds .... (190,214)      The Deep Graves ... the oldest, and you can see through the bottom of them (234,214)
    The Turned Stones . (238,24)      The Dew Pond ...... (92,112)

HARD CONTRACTS (world/homebrew_zones.py)
  (134, 240) <-> Barskog   (208, 88) <-> the Long Barrow   (248, 192) <-> the Hanging Graves   (24, 34) <-> the Crowned Sett
"""
import math

import numpy as np

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_haugland"
NAME, REGION = "Haugland", "Thunvald"
W, H = 268, 252
BARROW, GRAVES, SETT = "The Long Barrow", "The Hanging Graves", "The Crowned Sett"
DOORS = {(134, 240): ("Barskog", (134, 232)), (208, 88): (BARROW, (208, 96)), (248, 192): (GRAVES, (248, 200)), (24, 34): (SETT, (24, 42))}
CAVES = {(134, 240): ("ent_gate_standing_stones", 9, 8), (208, 88): ("ent_th_long_barrow", 14, 11), (248, 192): ("ent_exit_stone_stairs", 8, 7), (24, 34): ("ent_exit_root_hollow", 8, 7)}
START = (134, 228)
SHEET = D.downs()
S = Shapes(W, H, 6601)
# ---- Kings' Row, and the rest of them. (x, y, how wide, how deep)
_KINGS = [(38, 208, 17, 13), (32, 170, 18, 13), (38, 132, 17, 12), (32, 96, 18, 13), (50, 62, 16, 11), (84, 40, 17, 12), (120, 24, 16, 10)]
_OTHERS = [(92, 184, 11, 8), (176, 184, 12, 9), (90, 144, 10, 7), (190, 118, 11, 8), (100, 80, 11, 8), (166, 30, 12, 8), (204, 28, 11, 8), (112, 206, 9, 6), (160, 214, 10, 7), (246, 104, 11, 8), (72, 104, 8, 6), (66, 150, 8, 6)]
_DOGS = [(66, 224, 4.2, 3), (76, 229, 3.6, 2.6), (87, 224, 4.4, 3), (72, 214, 3.8, 2.8), (83, 212, 4, 3), (94, 214, 3.4, 2.6), (98, 226, 3.8, 2.8)]
_ALL = _KINGS + _OTHERS + _DOGS
_dome = lambda x, y, a, b, i: S.ell(x, y, a, b, 0, .5, 100 + i)      # noqa: E731
MOUNDS = S.many([_dome(*m, i) for i, m in enumerate(_ALL)])
LONG = S.stroke([(172, 62), (196, 70), (222, 72), (250, 62)], [9, 13.5, 13.5, 9], .5, seed=50)
MOUNDS = MOUNDS + LONG
KERB = MOUNDS.grow(1.5) - MOUNDS
SHADOW = S.many([_dome(x + a * .55, y + b * .30, a, b, i) for i, (x, y, a, b) in enumerate(_ALL)] + [S.stroke([(179, 67), (203, 75), (229, 77), (257, 67)], [9, 13.5, 13.5, 9], .5, seed=50)]) - MOUNDS
# ---- the Speaking Ground: six steps down, and there's a stone in the middle to stand on
RING = S.ell(148, 82, 26, 19, 0, .4, 60)
_step = [S.ell(148, 82, 26 - 4.0 * k, 19 - 2.9 * k, 0, .3, 61 + k) for k in range(7)]
STEPS = S.many([_step[k] - _step[k].grow(-1.1) for k in range(6)])
STAGE = _step[6]
# ---- the Chalk Man. He's on his side, and it's his back. It's three hundred feet from his hair to his heels
_L = lambda pts, w, s: S.stroke(pts, w * 2.1, .15, seed=s)      # noqa: E731
CHALKMAN = S.many([_L([(194, 139), (195, 134), (200, 132), (205, 134), (207, 139), (204, 143), (198, 144), (194, 139)], .72, 70), _L([(199, 137), (201, 136), (202, 138.5), (200, 139.5)], .5, 71), _L([(206, 135), (213, 128), (224, 124), (236, 125), (246, 130), (252, 138), (251, 146), (243, 151), (232, 154), (221, 157)], .78, 72),
                   _L([(221, 157), (219, 160.5), (224, 162), (236, 160.5), (247, 159.5), (253, 157), (257, 158), (257, 162), (251, 163.5), (243, 163.6)], .72, 73), _L([(221, 157), (219, 152), (226, 148), (232, 145)], .7, 74), _L([(205, 143), (212, 147), (220, 147.5), (226, 148)], .7, 75),
                   _L([(211, 134), (215, 139), (214, 146), (208, 151.5), (202, 150), (199, 146.5)], .72, 76), _L([(217, 130), (228, 128.4), (239, 130.6), (245, 135)], .5, 77)])
SLOPE = S.ell(226, 143, 38, 26, 0, 2.0, 79)
# ---- the Deep Graves: they're square, and they go all the way down
_DEEP = [(214, 206, 5, 3.4), (228, 201, 4.6, 3.2), (240, 210, 4.4, 3.2), (220, 219, 5, 3.4), (235, 224, 4.8, 3.4), (250, 222, 4.4, 3.2), (208, 230, 4.4, 3)]
DEEP = S.many([S.rect(x - a, y - b, x + a, y + b, .12, 90 + i) for i, (x, y, a, b) in enumerate(_DEEP)])
SPOIL = DEEP.grow(2.8)
# ---- where it's been plowed once, a very long time ago, and it's gone back to grass and kept the steps: and there's cowslips on the ones that get the sun
LYNCHETS = S.many([S.stroke([(x0, y0 + k * 4.4), (x1, y0 + k * 4.4 + bend), (x2, y0 + k * 4.4 + bend * .4)], [1.2, 2.2, 1.0], .4, seed=300 + n * 10 + k) for n, (x0, x1, x2, y0, bend, rows) in enumerate(((176, 214, 252, 112, -4, 1), (150, 182, 204, 44, 5, 3), (74, 96, 118, 122, 4, 2), (62, 84, 112, 60, -3, 2), (216, 236, 256, 176, 3, 2), (92, 112, 126, 180, 3, 2), (146, 170, 196, 192, -3, 1), (170, 200, 222, 122, 4, 1))) for k in range(rows)])
COWSLIPS = S.many([S.ell(x, y, a, b, r, 2.4, 400 + i) for i, (x, y, a, b, r) in enumerate(((72, 84, 9, 5, 20), (116, 60, 10, 5, -10), (184, 50, 13, 4, 8), (222, 184, 14, 5, 6), (108, 188, 10, 5, 0), (156, 204, 9, 4, 0), (58, 190, 5, 9, 0), (180, 128, 10, 5, -14), (116, 104, 10, 6, 0), (254, 70, 5, 9, 0), (30, 58, 9, 6, 0), (164, 116, 9, 4, 0), (18, 150, 6, 9, 0), (232, 46, 14, 4, 0)))])
DEWPOND = S.ell(92, 114, 9, 6.4, 0, .6, 98)
TOWN = S.poly([(100, 140), (116, 130), (146, 130), (170, 138), (176, 152), (164, 168), (134, 172), (106, 166), (98, 154)], 1.8, 5, seed=99)
SHEDS = S.poly([(172, 202), (196, 200), (202, 212), (196, 224), (174, 224), (168, 212)], 1.4, 4, seed=97)
TURNED = S.ell(238, 26, 20, 12, 0, 1.6, 96)
HEADLAND = S.ell(134, 230, 13, 9, 0, 1.4, 95)
RIM = (S.poly([(-20, -20), (300, -20), (300, 5), (220, 8), (120, 4), (40, 8), (-20, 5)], 2.0, 6, seed=80) + S.poly([(-20, 0), (6, 14), (5, 80), (7, 150), (5, 200), (7, 246), (-20, 260)], 2.0, 6, seed=81) + S.poly([(300, 0), (262, 14), (264, 90), (261, 160), (264, 236), (300, 260)], 2.0, 6, seed=82) + S.poly([(-20, 272), (-20, 243), (60, 242), (120, 247), (150, 247), (210, 242), (300, 243), (300, 272)], 1.6, 6, seed=83))
WOODLOT = S.many([S.ell(x, y, a, b, 0, 1.6, 200 + i) for i, (x, y, a, b) in enumerate(((14, 236, 9, 7), (250, 240, 9, 5), (16, 14, 8, 6), (257, 178, 5, 6), (64, 182, 7, 5), (200, 176, 6, 4), (140, 48, 7, 4)))])
ROADS = {"chalk": ([(134, 240), (134, 228), (126, 214), (130, 198), (140, 184), (136, 170), (134, 156)], 2.6), "row": ([(134, 152), (112, 156), (84, 162), (62, 170), (56, 190), (58, 208)], 2.2), "row2": ([(62, 170), (58, 148), (60, 122), (56, 98), (70, 80), (78, 62), (102, 48), (130, 42)], 2.2), "speak": ([(134, 150), (136, 130), (142, 114), (148, 100)], 2.4),
         "barrow": ([(142, 114), (164, 106), (186, 100), (208, 98)], 2.4), "man": ([(170, 150), (184, 152), (194, 150)], 1.8), "east": ([(134, 154), (160, 156), (176, 164), (196, 164), (206, 184), (206, 198)], 2.2), "sheds": ([(206, 186), (192, 196), (184, 208)], 2.0), "deep": ([(206, 198), (222, 210), (238, 216), (248, 204)], 1.8), "dogs": ([(126, 214), (104, 218), (86, 219)], 1.6),
         "turn": ([(208, 98), (232, 94), (250, 84), (258, 60), (248, 42), (238, 32)], 1.8), "north": ([(130, 42), (142, 22), (146, 8)], 2.2), "north2": ([(148, 64), (150, 46), (146, 30)], 2.0), "sett": ([(56, 80), (28, 70), (22, 52), (24, 42)], 1.6), "pond": ([(112, 156), (104, 134), (94, 122)], 1.6)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=DEEP, wood=WOODLOT, clear=TOWN + RING.grow(2) + SLOPE + HEADLAND + SPOIL + SHEDS + DEWPOND.grow(1), rock=RIM + MOUNDS)
CLEARINGS = [(134, 230, 12, 7), (208, 99, 13, 6), (248, 202, 9, 5), (24, 43, 9, 5), (136, 150, 26, 12)]
BLUEBELL_PATCHES = [(80, 218, 22, 12), (92, 114, 16, 12)]
TRODDEN = [(136, 150, 22, 9), (134, 230, 8, 5)]
LIFT, TINT = (1.18, 1.04), (1.06, 1.0, .90)
NPC_POSITIONS = {"hgl_innkeeper": (122, 154), "hgl_shop": (152, 152), "hgl_smith": (162, 160), "hgl_speaker": (136, 146), "hgl_digger": (128, 164), "hgl_tauren": (146, 164), "hgl_dead": (112, 160)}
SUBZONES = [("The Chalk Road", 112, 192, 44, 50, None), ("Tingstad", 96, 128, 82, 46, None), ("Kings' Row", 8, 48, 60, 176, None), ("The Speaking Ground", 118, 58, 60, 46, None), ("The Long Barrow", 164, 46, 94, 50, None), ("The Chalk Man", 184, 112, 76, 58, None), ("The Dogs' Mounds", 58, 204, 48, 34, None), ("The Rope Sheds", 164, 196, 40, 34, None), ("The Deep Graves", 202, 190, 58, 46, None), ("The Turned Stones", 214, 10, 46, 34, None), ("The Dew Pond", 74, 100, 38, 30, None)]
NO_TREES = [(136, 150, 46, 30), (148, 82, 34, 26), (226, 141, 46, 30), (230, 214, 34, 28), (80, 219, 26, 16), (184, 212, 22, 18), (238, 26, 26, 18), (92, 114, 14, 10), (208, 98, 18, 10), (134, 230, 18, 12)]
CHEST_SPOTS = [(12, 118), (72, 128), (224, 114), (110, 98), (258, 128), (70, 24), (186, 48), (152, 200)]
NPCS = {"row": (62, 164), "dogs": (90, 219), "ropes": (184, 214), "man": (196, 150), "pond": (102, 122), "turned": (232, 34), "deep": (224, 211)}
SPOTS = {"stage": [148, 84], "row_a": [54, 208], "row_b": [54, 172], "row_c": [58, 134], "row_d": [54, 98], "king_e": [70, 70], "king_f": [98, 52], "man": [230, 128], "man_b": [208, 133], "deep": [226, 213], "deep_b": [242, 216], "turned": [240, 30], "dogs": [80, 219], "pond": [92, 123], "sheds": [186, 206], "town": [136, 152], "north": [146, 14], "barrow": [208, 100], "wide": [176, 140]}


def _door(L, x, y, a, b):
    """The door's at the foot of it, and it's on the side that the road's on."""
    k = max(4, round(a * .52))
    D.on_top(L, "th_mound_door", x + (1 if x < 134 else -1) * round(a * .10), round(y + b * .98), k)


def dress(L):
    for m in _KINGS + _OTHERS:
        _door(L, *m)
    for (x, y, a, b) in _DOGS:
        D.on_top(L, "th_mound_door", x, round(y + b), 2)
    # ---- somebody to each king, on the top of his hill, so that you'll know him
    for i, (x, y, a, b) in enumerate(_KINGS):
        D.on_top(L, ("th_ancestor", "th_worn_statue", "th_runestone")[i % 3], x, y - 1, (11, 9, 8)[i % 3])
    for x, y in ((186, 66), (208, 64), (232, 66)):
        D.on_top(L, "th_runestone", x, y, 6)
    # ---- the Chalk Road: a stone each side, every so often
    K.put(L, [("ent_side_standing_stones_a", x, y, 6) for x, y in ((127, 232), (141, 232), (118, 212), (134, 206), (124, 194), (146, 188), (130, 178))] + [("th_giant_cart", 146, 222, 8)], nudge=4)
    # ---- Tingstad
    K.put(L, [("th_longhouse", 136, 140, 14), ("th_cottage", 112, 146, 11), ("th_stump_house", 158, 144, 11), ("th_cottage", 118, 170, 10), ("th_smithy", 168, 162, 11), ("th_longhouse", 146, 174, 12), ("th_fire_pit", 140, 158, 6), ("th_feast_table", 126, 158, 6), ("th_barrel_and_mug", 116, 152, 5), ("th_war_banner", 148, 146, 7), ("th_gong", 130, 144, 6), ("ip_lantern_post", 144, 152, 6), ("ip_lantern_post", 122, 164, 6), ("uc_coffin_stack", 134, 168, 6)], road_ok=True, nudge=6)
    # ---- the Speaking Ground
    K.put(L, [("th_runestone", 148, 80, 7), ("th_war_banner", 126, 70, 8), ("th_war_banner", 170, 70, 8), ("th_gong", 164, 98, 6), ("th_ancestor", 130, 98, 9)], nudge=4)
    # ---- outside the Long Barrow: he's had it all put out, and it's all been polished
    K.put(L, [("th_war_banner", 194, 98, 9), ("th_war_banner", 222, 98, 9), ("th_shield_rack", 188, 104, 6), ("th_shield_rack", 228, 102, 6), ("th_fire_pit", 200, 104, 6), ("th_fire_pit", 216, 104, 6)], nudge=5)
    # ---- the Rope Sheds
    K.put(L, [("th_cottage", 180, 204, 11), ("th_brewhouse", 194, 210, 12), ("sn_rope_coil", 172, 214, 5), ("sn_rope_coil", 178, 220, 5), ("sn_rope_coil", 188, 222, 6), ("uc_coffin_stack", 198, 220, 7), ("th_tarred_logs", 170, 206, 5)], nudge=5)
    # ---- the Deep Graves: a winch to every one, and somebody goes round on a Friday and turns them
    K.put(L, [("th_chain_bollard", x, y, 5) for x, y in ((206, 210), (221, 204), (233, 206), (228, 226), (243, 226), (214, 224))] + [("sn_rope_coil", 212, 213, 4), ("sn_rope_coil", 244, 214, 4), ("th_runestone", 256, 208, 7), ("uc_coffin_stack", 204, 220, 6)], nudge=5)
    # ---- the Turned Stones: they've every one of them got their back to the north
    K.put(L, [("ent_side_standing_stones_b", x, y, h) for x, y, h in ((222, 24, 9), (229, 18, 8), (238, 16, 10), (247, 18, 8), (254, 25, 9), (226, 32, 8), (250, 33, 8))], nudge=4)
    # ---- the Dogs' Mounds, and the Dew Pond
    K.put(L, [("th_runestone", 80, 208, 5), ("th_wind_pine", 62, 212, 8)], nudge=4)
    K.put(L, [("ent_side_standing_stones_a", 82, 108, 5), ("ps_reed_clump", 98, 109, 3), ("ps_reed_clump", 86, 119, 3)], nudge=4)


_CH = ("tallows/ground/kw_chalk_gravel.png", 1.34, .55)
_TF = (1.10, 1.06, .74)
dress_module(globals(), SPEC, rock_h=3.2, chasm_d=10.0, dark=0.0, deep_col=(150, 186, 226), sunk=[(RING, 1.0), (_step[2], 1.0), (_step[4], 1.0), (SPOIL, -.5)],
             ground=[("lynchets", g("gold_grass", 1.10, .9), LYNCHETS, 4.4, 1.0, False), ("cowslips", g("flower_turf", 1.22, 1.0, (1.10, 1.04, .76)), COWSLIPS, 4.2, 3.4, False), ("town", g("rutted_path", 1.10, .75), TOWN, 4.0, 3.0, False), ("slope", g("flower_turf", 1.06, .8, (1.04, 1.06, .74)), SLOPE, 4.4, 4.0, False), ("dogs", g("clover", 1.08), S.ell(81, 219, 23, 13, 0, 1.6, 94), 4.2, 3.0, False), ("kerb", g("block_wall", 1.10, .7), KERB, 3.6, .3, False), ("ring", g("clover", .96, .95, (1.06, 1.0, .82)), RING, 4.0, .4, False), ("steps", _CH, STEPS, 5.2, .3, False), ("stage", g("studded_slabs", 1.10), STAGE, 4.4, .4, False),
                     ("chalkman", ("colorless/ground/cc_chalk.png", 1.12, .4), CHALKMAN, 5.6, .3, False), ("spoil", g("plowed", 1.0), SPOIL, 4.4, .8, False), ("sheds", g("stubble", 1.08), SHEDS, 4.2, 2.4, False), ("turned", g("silver_grass", .86, .8), TURNED, 4.4, 3.0, False), ("pond", ("feralas/ground/fe_sea_mid.png", 1.30, .7), DEWPOND, 5.0, .7, False), ("head", g("block_wall", 1.0), HEADLAND, 4.4, 2.0, False)],
             floor=[("rim", ("tallows/ground/kw_chalk_gravel.png", 1.0, .6), RIM), ("mound", g("silver_grass", 1.02, 1.0, (1.02, 1.08, .70)), MOUNDS), ("mound2", g("silver_grass", 1.12, 1.0, _TF), MOUNDS.grow(-2.4)), ("mound3", g("silver_grass", 1.22, 1.0, (1.14, 1.06, .72)), MOUNDS.grow(-5.0)), ("mound4", g("gold_grass", 1.12, .9), MOUNDS.grow(-8.2)), ("down", g("open_sky", 1.15), DEEP)],
             shades=[(SHADOW, (.58, .66, .84), .8)], glows=[(DEEP, (190, 220, 255), 6.0, .40), (S.many([S.ell(208, 90, 3, 2)]), (255, 190, 96), 8.0, .5), (S.many([S.ell(x, y, 2, 1.6) for x, y in ((136, 144), (112, 150), (158, 148), (118, 173), (146, 177))]), (255, 184, 92), 5.0, .3)])
D.K.install(globals(), SPEC, "You come out from under the last tree, and you'd forgotten that there was a sky. It's evening, and it's all green, and it goes on for miles. It's lumpy. You look at one of the lumps for a while, and it's very round, and it's got a door. You look at the next one. There's a stone on the top of it, and somebody's put a chair outside, and there's a plate on the chair.", 66011, D.DOWNS_TREES, D.DOWNS_CLUTTER, spacing=17, grove_keep=.3)
