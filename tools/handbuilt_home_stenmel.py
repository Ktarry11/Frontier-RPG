"""
Hand-built: Stenmel (272x260), level 60 (docs/stenmel_brief.md, 27 Dec 2026). The third of the five countries behind Stenhald's North Door.

THE PLACE. It's a white desert, and it isn't sand. If you do something that's worth it then the Kharad carve you, and they stand you up out here, and you last as long as there's somebody who'll say your name. Then the wind has you. They've been doing it for four thousand years. It's all people.

    The West Gate ..... in from Regndal (12,150)              The Avenue of Names ........ whoever's still being said, down both sides (60,150)
    Meitilby .......... the town, in the bottom of the first quarry, where it's out of the wind (124,148)      The Quarry Steps .. (182,120)
    The Blank Field ... the ones that never got a face (118,42)       The King's Face ... only his face, and it's as big as a hill (222,62)
    The Reading Wall .. they come out in the morning and they read it out loud (44,60)     The Cupped Hand ... the only water there is (178,196)
    The Grinding Dunes  (62,214)          The Sand Fall ..... it goes over the edge, and it goes on going (232,218)

HARD CONTRACTS (world/homebrew_zones.py)
  (8, 150) <-> Regndal   (222, 84) <-> Behind the Face   (30, 236) <-> Under the Dune   (246, 134) <-> the Reject Pile
"""
import math

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_stenmel"
NAME, REGION = "Stenmel", "Thunvald"
W, H = 272, 260
FACE, DUNE, SPOIL = "Behind the Face", "Under the Dune", "The Reject Pile"
DOORS = {(8, 150): ("Regndal", (16, 150)), (222, 84): (FACE, (222, 92)), (30, 236): (DUNE, (30, 244)), (246, 134): (SPOIL, (246, 142))}
CAVES = {(8, 150): ("ent_gate_stone_pillars", 9, 8), (222, 84): ("ent_exit_dwarven_vault", 9, 9), (30, 236): ("ent_sinkhole_stairs", 9, 8), (246, 134): ("ent_exit_mine_adit", 9, 8)}
START = (20, 150)
SHEET = D.dunes()
S = Shapes(W, H, 9901)
# ---- the big dunes: each one's a crescent with its back to the wind, and there's a dark side to it. (x, y, how wide, which way)
_DUNES = [(30, 206, 20), (62, 196, 24), (96, 212, 22), (48, 228, 22), (84, 238, 24), (124, 230, 20), (150, 212, 18), (30, 104, 18), (70, 100, 20), (92, 78, 18), (152, 74, 20), (176, 48, 18), (150, 30, 16), (62, 26, 18), (28, 30, 16), (196, 160, 16), (232, 176, 18), (198, 236, 18), (250, 98, 14), (96, 116, 14), (146, 100, 14), (252, 200, 12), (84, 50, 14), (16, 72, 12), (184, 20, 14), (166, 242, 16), (112, 186, 16), (48, 176, 14), (248, 30, 14)]
_arc = lambda x, y, r, k: [(x + r * math.cos(a), y - r * .42 * math.sin(a) + r * .10 * abs(math.cos(a)) ** 2 * k) for a in [math.pi * (.02 + .96 * i / 8) for i in range(9)]]      # noqa: E731
CREST = S.many([S.stroke(_arc(x, y, r, 1), [.3, 1.2, 2.2, 3.0, 3.4, 3.0, 2.2, 1.2, .3], .3, seed=10 + i) for i, (x, y, r) in enumerate(_DUNES)])
LEE = S.many([S.stroke([(px, py + r * .15) for px, py in _arc(x, y, r * .94, 1)], [.3, 1.6, 3.2, 4.6, 5.4, 4.6, 3.2, 1.6, .3], .3, seed=50 + i) for i, (x, y, r) in enumerate(_DUNES)])
RIPPLE = S.many([S.stroke([(px, py - r * .13) for px, py in _arc(x, y, r * 1.02, 1)], [.2, .6, .9, 1.1, 1.2, 1.1, .9, .6, .2], .2, seed=90 + i) for i, (x, y, r) in enumerate(_DUNES)])
# ---- the first quarry, and the town's in the bottom of it. It goes down in steps, and they're all square
_Q = lambda k, s: S.poly([(92 + k, 126 + k * .8), (124, 120 + k * .8), (160 - k, 126 + k * .8), (166 - k, 148), (158 - k, 172 - k * .8), (126, 178 - k * .8), (94 + k, 170 - k * .8), (86 + k, 148)], .5, 8, seed=s)      # noqa: E731
PIT = _Q(0, 130)
_pit = [_Q(k * 3.4, 131 + k) for k in range(4)]
PITSTEPS = S.many([_pit[k] - _pit[k].grow(-1.0) for k in range(4)])
TOWN = _pit[3]
# ---- the new one: it's square, and it goes down like stairs for a giant, because it is
_N = lambda k, s: S.rect(162 + k * 5, 98 + k * 3.8, 206 - k * 5, 138 - k * 1.2, .25, s)      # noqa: E731
QUARRY = _N(0, 140)
_new = [_N(k, 141 + k) for k in range(4)]
QSTEPS = S.many([_new[k] - _new[k].grow(-1.0) for k in range(4)])
BLOCKS = S.many([S.rect(x, y, x + w, y + h, .15, 146 + i) for i, (x, y, w, h) in enumerate(((170, 104, 5, 3), (188, 102, 6, 3.4), (196, 116, 4, 3), (168, 124, 4, 3)))])
# ---- the Reading Wall. It's one wall, and it goes back and forward, and you read it like a page
WALL = S.many([S.stroke([(26, y), (66, y + .6)], 1.35, .1, seed=150 + i) for i, y in enumerate((46, 56, 66, 76))] + [S.stroke([(66, 46), (69, 51), (66, 56)], 1.35, .1, seed=155), S.stroke([(26, 56), (23, 61), (26, 66)], 1.35, .1, seed=156), S.stroke([(66, 66), (69, 71), (66, 76)], 1.35, .1, seed=157)])
READING = S.poly([(18, 40), (74, 40), (76, 84), (18, 84)], 1.0, 5, seed=158)
# ---- the Cupped Hand, and what's in it
POOL = S.ell(178, 194, 11, 7, 0, .6, 160)
PALM = S.many([S.ell(178, 196, 18, 12.5, 0, .5, 161)] + [S.stroke(p, w, .2, seed=162 + i) for i, (p, w) in enumerate((([(164, 188), (158, 176), (160, 168)], [4.4, 3.8, 3.0]), ([(172, 185), (168, 171), (171, 163)], [4.4, 3.8, 3.0]), ([(181, 184), (180, 170), (183, 162)], [4.4, 3.8, 3.0]), ([(190, 187), (192, 174), (195, 167)], [4.2, 3.6, 2.8]), ([(194, 198), (206, 194), (212, 187)], [4.6, 4.2, 3.4])))])
GREEN = S.ell(178, 196, 24, 17, 0, 2.0, 170) - PALM.grow(.5)
# ---- the Sand Fall
VOID = S.poly([(206, 280), (208, 246), (222, 228), (244, 220), (262, 216), (290, 214), (290, 280)], 1.6, 6, seed=171)
FALLS = S.many([S.stroke(p, w, .8, seed=172 + i) for i, (p, w) in enumerate((([(224, 212), (228, 226), (234, 244), (238, 270)], [6, 7, 6, 5]), ([(246, 206), (248, 220), (252, 240), (254, 270)], [4.6, 5.4, 4.6, 4]), ([(212, 232), (216, 246), (220, 270)], [3.4, 4, 3.4])))])
SLIDE = S.many([S.stroke([(208, 180), (218, 198), (226, 216)], [3, 8, 9], 1.4, seed=176), S.stroke([(250, 176), (250, 194), (248, 214)], [2, 6, 7], 1.2, seed=177), S.stroke([(190, 222), (202, 230), (212, 238)], [2, 5, 5], 1.2, seed=178)])
# ---- the King's Face: he's lying on his back, and it's drifted up over his ears
KING = S.poly([(196, 50), (204, 32), (222, 26), (240, 32), (248, 50), (246, 68), (236, 80), (222, 84), (208, 80), (198, 68)], 1.0, 7, seed=180)
BLANK = S.poly([(94, 24), (140, 22), (146, 58), (120, 66), (92, 60)], 2.0, 5, seed=181)
AVENUE = S.poly([(12, 142), (92, 143), (92, 157), (12, 158)], .8, 6, seed=182)
RIM = S.many([S.stroke([(-10, 3), (70, 5), (150, 2), (282, 5)], 6.0, 2.4, seed=190), S.stroke([(2, -10), (4, 70), (2, 136)], 5.0, 2.0, seed=191), S.stroke([(2, 164), (4, 220), (2, 270)], 5.0, 2.0, seed=192), S.stroke([(270, -10), (268, 100), (270, 208)], 5.0, 2.0, seed=193), S.stroke([(-10, 257), (90, 256), (204, 258)], 5.0, 2.0, seed=194)])
KNOBS = S.many([S.ell(x, y, a, b, r, 1.8, 200 + i) for i, (x, y, a, b, r) in enumerate(((232, 130, 8, 5, 0), (260, 130, 7, 5, 0), (18, 228, 7, 5, 0), (42, 236, 6, 4, 0), (110, 92, 8, 4, 0), (206, 10, 10, 5, 0), (76, 132, 6, 4, 0), (76, 166, 6, 4, 0), (140, 192, 7, 4, 0), (262, 58, 6, 9, 0)))])
WOOD = S.many([S.ell(x, y, a, b, 0, 1.2, 220 + i) for i, (x, y, a, b) in enumerate(((158, 204, 4, 4), (200, 206, 4, 4), (166, 210, 5, 3), (190, 212, 5, 3)))])
ROADS = {"in": ([(8, 150), (20, 150), (56, 150), (90, 149), (106, 149)], 2.8), "town": ([(106, 149), (126, 149), (146, 149)], 2.4), "east": ([(146, 149), (166, 148), (184, 146), (214, 146), (246, 144)], 2.2), "quarry": ([(184, 146), (184, 136), (184, 124)], 2.2), "north": ([(126, 142), (126, 122), (122, 104), (122, 84), (118, 62), (118, 46)], 2.1), "read": ([(56, 150), (52, 128), (46, 106), (46, 86), (46, 71)], 2.0), "face": ([(122, 84), (150, 88), (184, 86), (206, 94), (222, 93)], 2.1), "hand": ([(126, 156), (128, 176), (140, 182), (156, 198)], 2.1),
         "fall": ([(198, 206), (208, 204), (214, 200)], 2.0), "fall2": ([(214, 146), (222, 164), (232, 190), (236, 200)], 2.0), "dunes": ([(128, 176), (106, 200), (76, 214), (54, 212), (38, 222), (36, 240), (30, 244)], 1.9), "west": ([(20, 150), (22, 176), (24, 196), (38, 222)], 1.8), "stag": ([(222, 93), (246, 88), (258, 72), (254, 40), (238, 18), (200, 20), (160, 14), (130, 22)], 1.7), "low": ([(76, 214), (110, 246), (150, 248), (184, 230), (192, 216)], 1.8)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=VOID, water=POOL, water_deep=2.2, wood=WOOD, clear=S.many([PIT, QUARRY, AVENUE, READING, KING.grow(4), BLANK, PALM.grow(3)]), rock=S.many([RIM, KNOBS, KING, BLOCKS, WALL]) - S.ell(178, 196, 0.1, 0.1, 0, .1, 299))
CLEARINGS = [(20, 150, 10, 7), (222, 93, 12, 5), (30, 245, 9, 5), (246, 143, 9, 5), (126, 149, 28, 13)]
BLUEBELL_PATCHES = [(178, 206, 18, 6)]
TRODDEN = [(126, 149, 24, 10)]
LIFT, TINT = (1.26, 1.05), (1.07, 1.0, .90)
NPC_POSITIONS = {"stm_innkeeper": (110, 146), "stm_shop": (140, 146), "stm_smith": (146, 156), "stm_carver": (126, 152), "stm_apprentice": (118, 154), "stm_dwarf": (134, 158), "stm_undead": (112, 160)}
SUBZONES = [("The Avenue of Names", 8, 134, 82, 32, None), ("Meitilby", 90, 120, 72, 58, None), ("The Quarry Steps", 162, 96, 48, 48, None), ("The Blank Field", 86, 14, 66, 54, None), ("The King's Face", 190, 20, 64, 76, None), ("The Reading Wall", 14, 38, 64, 50, None), ("The Cupped Hand", 150, 160, 58, 56, None), ("The Grinding Dunes", 8, 186, 128, 66, None), ("The Sand Fall", 204, 172, 60, 60, None)]
NO_TREES = [(126, 149, 46, 34), (184, 118, 28, 26), (222, 56, 34, 36), (46, 62, 34, 28), (178, 192, 40, 32), (50, 150, 46, 12), (118, 42, 36, 28), (238, 214, 34, 30)]
CHEST_SPOTS = [(258, 24), (100, 178), (152, 60), (12, 96), (118, 250), (256, 160), (12, 200), (160, 130)]
NPCS = {"avenue": (40, 153), "read": (46, 62), "blank": (112, 50), "face": (206, 97), "hand": (162, 196), "dunes": (76, 210), "fall": (232, 200)}
SPOTS = {"avenue": [56, 150], "avenue_b": [28, 146], "town": [126, 152], "read": [40, 71], "read_b": [52, 51], "blank": [122, 44], "blank_b": [104, 34], "quarry": [184, 128], "face": [222, 95], "hand": [166, 200], "hand_b": [192, 208], "dunes": [60, 214], "dunes_b": [92, 228], "fall": [218, 204], "fall_b": [240, 206], "bench": [126, 156], "north": [122, 84], "east": [250, 86]}


def dress(L):
    # ---- the Avenue: both sides, and they get more worn as you go out
    _st = ("sc_ax_statue", "sc_queen_statue", "th_ancestor", "th_worn_statue")
    for i, x in enumerate(range(24, 90, 11)):
        K.put(L, [(_st[(i + 1) % 3] if i > 2 else ("th_worn_statue", "th_stone_legs", "th_worn_statue")[i], x, 144, 13 if i > 2 else 11), (_st[i % 3] if i > 2 else ("th_stone_legs", "th_worn_statue", "th_worn_statue")[i], x + 5, 161, 13 if i > 2 else 11)], nudge=1)
    # ---- Meitilby, down in the first of the quarries
    K.put(L, [("sc_pillar_houses", 112, 142, 12), ("sc_goldsmith", 142, 142, 11), ("sc_box_houses", 128, 139, 7), ("th_smithy", 152, 156, 10), ("sc_townhouse", 104, 164, 11), ("sc_small_houses", 146, 168, 12), ("sc_loom", 116, 164, 5), ("sc_queen_statue", 126, 150, 10), ("sc_street_lamp", 118, 148, 6), ("sc_street_lamp", 134, 148, 6), ("sc_crates_small", 136, 164, 4), ("sn_scaffold", 122, 144, 9), ("sc_long_table", 126, 162, 5), ("sc_log_cradle", 108, 158, 6), ("sc_fruit_stall_small", 138, 152, 5)], road_ok=True, nudge=5)
    # ---- the new quarry
    K.put(L, [("sc_lift", 172, 118, 14), ("sc_lift", 200, 126, 14), ("sn_scaffold", 184, 110, 10), ("sn_scaffold", 178, 128, 8), ("sc_freight_sledge", 192, 132, 7), ("th_giant_cart", 176, 140, 8), ("sc_crates_small", 196, 138, 4)], nudge=5)
    # ---- the Blank Field: they're all in rows, and they've none of them got a face
    for r, y in enumerate((30, 38, 46, 54)):
        K.put(L, [(("th_worn_statue", "th_ancestor")[(r + c) % 2], 98 + c * 8 + (r % 2) * 3, y, 7) for c in range(6)], nudge=1)
    # ---- the King's Face. He was a hundred and ten feet high, and he's looking straight up
    D.on_top(L, "th_stone_face", 222, 79, 52)
    K.put(L, [("th_stone_hand", 246, 92, 12), ("sc_brazier", 212, 95, 6), ("sc_brazier", 232, 95, 6), ("sc_freight_sledge", 196, 98, 6)], nudge=4)
    # ---- the Reading Wall
    K.put(L, [("sc_street_lamp", 22, 51, 6), ("sc_street_lamp", 72, 61, 6), ("sc_street_lamp", 22, 71, 6), ("sc_shield_bench", 46, 81, 4), ("sc_shield_bench", 58, 81, 4), ("th_runestone", 34, 84, 7), ("th_gong", 66, 84, 6)], nudge=3)
    # ---- round the water
    K.put(L, [("stv_palm_young", x, y, h) for x, y, h in ((158, 206, 9), (170, 212, 10), (188, 212, 9), (200, 204, 10), (154, 190, 8), (206, 200, 8))] + [("stv_elephant_ear", 164, 208, 3), ("stv_elephant_ear", 194, 210, 3), ("ps_reed_clump", 178, 211, 4), ("sc_garden_bowl", 160, 200, 4), ("sc_barrel_rack", 156, 200, 4)], shore_ok=True, nudge=4)
    # ---- the dunes, and what's sticking up out of them
    K.put(L, [("th_stone_legs", 58, 208, 12), ("th_stone_hand", 98, 224, 9), ("th_worn_statue", 34, 214, 9), ("th_stone_face", 124, 238, 9), ("th_stone_hand", 70, 236, 8), ("th_stone_legs", 86, 96, 11), ("th_stone_face", 28, 114, 8), ("th_worn_statue", 160, 66, 9), ("th_stone_hand", 236, 170, 9), ("th_stone_legs", 252, 108, 10), ("th_worn_statue", 70, 122, 8), ("th_stone_face", 150, 224, 8)], nudge=5)
    # ---- the Fall: there's a rail, and there's a bucket on a rope
    K.put(L, [("th_chain_bollard", 214, 210, 5), ("th_chain_bollard", 236, 208, 5), ("th_winch_house", 206, 212, 11), ("sc_street_lamp", 228, 204, 6), ("th_worn_statue", 256, 208, 9)], nudge=5)


_SD = (1.03, 1.0, .95)
dress_module(globals(), SPEC, rock_h=3.4, chasm_d=9.0, dark=0.0, deep_col=(150, 190, 235), sunk=[(CREST, -2.0), (_pit[0], 1.1), (_pit[1], 1.1), (_pit[2], 1.1), (_pit[3], 1.1), (_new[0], 1.6), (_new[1], 1.6), (_new[2], 1.6), (_new[3], 1.6), (PALM, -.9), (SLIDE, .8)],
             ground=[("crest", g("marble_sand", 1.72, .5, _SD), CREST, 3.6, 1.6, False), ("ripple", g("marble_sand", 1.36, .5, _SD), RIPPLE, 3.4, 1.4, False), ("avenue", g("block_wall", 1.74, .4, _SD), AVENUE, 4.6, 1.4, False), ("pit", g("block_wall", 1.60, .4, _SD), PIT, 4.6, .5, False), ("pits", g("basalt", 1.5, .4), PITSTEPS, 5.4, .3, False), ("town", g("cracked_clay", 1.62, .35, _SD), TOWN, 4.6, .6, False), ("quarry", g("block_wall", 1.78, .35, _SD), QUARRY, 5.0, .4, False), ("qstep", g("basalt", 1.5, .4), QSTEPS, 5.6, .3, False),
                     ("reading", g("cracked_clay", 1.60, .3, _SD), READING, 4.2, 1.6, False), ("blank", g("cracked_clay", 1.50, .3, _SD), BLANK, 4.2, 2.6, False), ("palm", g("studded_slabs", 1.60, .3, _SD), PALM, 5.4, .5, False), ("green", g("clover", 1.10), GREEN, 4.6, 2.2, False), ("slide", g("marble_sand", 1.30, .5, _SD), SLIDE, 4.4, 2.0, True)],
             floor=[("rim", g("scree", 1.62, .4, _SD), S.many([RIM, KNOBS])), ("king", g("marble_sand", 1.40, .5), KING), ("block", g("veined_stone", 1.2, .4), BLOCKS), ("wall", g("veined_stone", 1.30, .5), WALL), ("sky", g("open_sky", 1.12), VOID), ("fall", g("falling_water", 1.12, .25, (1.08, 1.0, .90)), FALLS)],
             shades=[(LEE, (.74, .80, .92), 1.4), (S.many([S.ell(x + 3, y + 1, 5, 2, 0, .4, 230 + i) for i, (x, y) in enumerate([(24 + 11 * k, 145) for k in range(6)] + [(29 + 11 * k, 162) for k in range(6)])]), (.78, .82, .92), 1.4)], glows=[(FALLS, (255, 250, 236), 4.0, .30), (POOL, (170, 240, 240), 3.0, .22)])
D.K.install(globals(), SPEC, "It stops raining between one step and the next one. You look back, and it's coming down behind you like a door. In front of you it's white, all the way out, and it's so bright that you put your hand up. You think that it's snow. You pick some up, and it's warm. There's a thing in it about as big as a pea. You turn it over on your palm, and it's an ear.", 99011, D.DUNE_TREES, D.DUNE_CLUTTER, spacing=26, grove_keep=.25)
