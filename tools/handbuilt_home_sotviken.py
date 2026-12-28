"""
Hand-built: Sotviken (284x260), level 60 (docs/sotviken_brief.md, 28 Dec 2026). The first of the last three countries.

THE PLACE. It's a harbor, and there isn't any water in it. There's a bay, and it's full to the brim with cloud, and the boats come in from over your head. All round the bay there's a town, and it goes up in rings like the seats of a theater, and there's a lamp on every corner of it. It's the best-lit town that there is. It's warm, it's clean, and there are roses out in the snow.

    The Lamp Road ..... in from Nordglim, and there's a lamp every ten paces (124,238)     Lysby ............. the town, in rings (118,120)
    The White Basin ... that's the bay (206,122)                                          The Ropewalk ...... it's one shed, and it's half a mile long (120,28)
    The Try-Works ..... six pots, and they never go out (190,226)                         The Tenter Fields . where it's stretched to dry (54,206)
    The Red Gardens ... (38,124)                                                          The Throwers' Rock  you practice on that (34,50)
    The Old Slip ...... nobody uses it (236,38)                                           The Sweepings ..... where they put it when they've swept it up (250,228)

HARD CONTRACTS (world/homebrew_zones.py)
  (124, 250) <-> Nordglim   (150, 56) <-> the Long Store   (150, 212) <-> Down the Runs   (16, 176) <-> the Lamp Cellar
"""
import math

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_sotviken"
NAME, REGION = "Sotviken", "Thunvald"
W, H = 284, 260
STORE, RUNS, CELLAR = "The Long Store", "Down the Runs", "The Lamp Cellar"
DOORS = {(124, 250): ("Nordglim", (124, 241)), (150, 56): (STORE, (150, 65)), (150, 212): (RUNS, (150, 205)), (16, 176): (CELLAR, (26, 178))}
CAVES = {(124, 250): ("ent_gate_standing_stones", 9, 8), (150, 56): ("ent_th_store_gate", 15, 12), (150, 212): ("ent_exit_mine_adit", 9, 8), (16, 176): ("ent_exit_root_hollow", 9, 8)}
START = (124, 238)
_RS = (1.24, .74, .72)
SHEET = K.sheet(forest_floor=g("packed_snow", .96, .6, (1.0, .97, 1.0)), forest_grass=g("packed_snow", .93, .6, (1.02, .96, .98)), fern_floor=g("packed_snow", .92, .7, (1.07, .93, .94)), root_earth=g("basalt", 1.20, .5), needle_mulch=g("packed_snow", .88, .6), bluebell=g("packed_snow", .92, .9, (1.14, .84, .84)), road_centre=g("block_wall", 1.02, .5, (1.04, 1.0, .96)), road_edge=g("basalt", 1.22, .5),
                lake_shallow=g("cloud_floor", 1.0, .8), lake_deep=g("cloud_floor", .9, .8), stream_bed=g("river_stones", .8), lake_mud=g("basalt", 1.0), beach=g("basalt", 1.2, .6), wet_sand=g("basalt", 1.0, .6),
                rocky_ground=g("packed_snow", .86, .6, (1.02, .96, .98)), canopy=g("pine_needles", .46, .5), cliff_a=g("basalt", 1.06, .7, (1.04, .98, 1.0)), cliff_b=g("packed_snow", .70, .7, (1.12, .90, .90)))
_T = D._T
SOT_TREES = {"big": [_T("mg_pine", 9), _T("th_basalt", 7)], "mid": [_T("mg_pine", 7), _T("th_wind_pine", 7)], "small": [_T("sot_rose_bush", 3), _T("sn_dead_shrub", 2)], "woods": [_T("mg_pine", 11), _T("mg_pine", 9), _T("th_wind_pine", 9)]}
SOT_CLUTTER = [(0.005, 18, "sot_rose_bush", 2, K.where("sot_rose_bush")), (0.004, 27, "sn_dead_shrub", 2, K.where("sn_dead_shrub"))]
S = Shapes(W, H, 17101)
CX, CY = 212, 122
_at = lambda r, t, k=.92: (CX + r * math.cos(math.radians(t)), CY + r * k * math.sin(math.radians(t)))      # noqa: E731
_arc = lambda r, a, b, n=26: [_at(r, a + (b - a) * i / (n - 1)) for i in range(n)]      # noqa: E731
# ---- the White Basin. It's round, and it's open on the one side, and it's full of cloud
BASIN = S.many([S.ell(CX, CY, 50, 46, 0, 1.0, 1), S.poly([(CX, 88), (252, 78), (300, 70), (300, 176), (250, 168), (CX, 158)], 2.0, 5, seed=2)])
BASINDEEP = S.many([S.ell(CX + 6, CY, 34, 30, 0, 1.4, 3), S.poly([(CX, 104), (252, 98), (300, 92), (300, 154), (250, 148), (CX, 142)], 2.0, 5, seed=4)])
WISPS = S.many([S.stroke([(x, y), (x + 12, y - 2), (x + 26, y + 1)], .9, .5, seed=5 + i) for i, (x, y) in enumerate(((190, 100), (214, 92), (236, 110), (196, 142), (224, 132), (244, 146), (250, 88), (206, 118), (176, 122)))])
# ---- the quay goes all the way round, and there are five fingers on it
QUAY = S.many([S.stroke(_arc(56, 58, 302, 40), 6.4, .3, seed=20), S.poly([(228, 70), (262, 62), (276, 64), (272, 76), (240, 80), (230, 82)], .8, 6, seed=21), S.poly([(228, 176), (240, 166), (272, 170), (278, 184), (260, 186), (230, 180)], .8, 6, seed=22)])
QUAYEDGE = S.stroke(_arc(50.6, 58, 302, 40), .8, .2, seed=23)
PIERS = S.many([S.stroke([_at(54, t), _at(26, t)], 2.4, .1, seed=24 + i) for i, t in enumerate((112, 146, 180, 214, 248))])
PIERHEADS = S.many([S.ell(*_at(25, t), 4.0, 3.4, 0, .2, 30 + i) for i, t in enumerate((112, 146, 180, 214, 248))])
SHADOWS = S.many([S.ell(*p, a, b, r, .6, 36 + i) for i, (p, a, b, r) in enumerate((((168, 92), 9, 3.4, 24), ((232, 112), 11, 4, -8), ((170, 160), 8, 3.0, -28)))])
# ---- Lysby. It's four rings, and there's a stair down through all of them, and down the middle of every stair there's a run
RINGS = (76, 95, 114, 133)
_END = {76: 236, 95: 234, 114: 224, 133: 216}      # so that they stop short of the Ropewalk
TERRACES = [S.stroke(_arc(r, 124, _END[r], 34), 9.4, .3, seed=40 + i) for i, r in enumerate(RINGS)]
TOWN = S.many(TERRACES)
RISERS = S.many([S.stroke(_arc(r + 8.4, 126, _END[r] - 2, 34), .8, .2, seed=46 + i) for i, r in enumerate(RINGS)])
_ST = (128, 144, 162, 180, 198, 216, 232)
STAIRS = S.many([S.stroke([_at(60, t), _at({216: 122, 232: 101}.get(t, 141), t)], 2.6, .1, seed=52 + i) for i, t in enumerate(_ST)])
RUN = S.many([S.stroke([_at(58, t), _at({216: 120}.get(t, 140), t)], .55, .05, seed=60 + i) for i, t in enumerate(_ST[1::2])] + [S.stroke(_arc(63.4, 124, 236, 30), .55, .1, seed=66)])
SQUARE = S.ell(*_at(95, 180), 15, 11, 0, .5, 67)
SQRING = S.ell(*_at(95, 180), 12.6, 9.0, 0, .5, 68) - S.ell(*_at(95, 180), 11.2, 7.8, 0, .5, 68)
# ---- the Ropewalk: it's one floor, and it's as straight as they could get it
WALK = S.poly([(48, 20), (204, 20), (204, 37), (48, 37)], .1, 8, seed=70)
STRANDS = S.many([S.stroke([(52, y), (200, y)], .34, .05, seed=71 + i) for i, y in enumerate((23.6, 26.0, 31.0, 33.4))])
SLEEPERS = S.many([S.stroke([(x, 21), (x, 36)], .5, .05, seed=76 + i) for i, x in enumerate(range(58, 200, 14))])
# ---- the Try-Works: six pots, in two rows
YARD = S.poly([(160, 198), (184, 190), (222, 194), (232, 212), (226, 246), (196, 252), (162, 246), (154, 222)], 1.8, 6, seed=90)
_POTS = [(172 + 21 * i, 212 + 23 * k) for k in range(2) for i in range(3)]
POTS = S.many([S.ell(x, y, 6.0, 4.8, 0, .2, 91 + i) for i, (x, y) in enumerate(_POTS)])
POTRIM = S.many([S.ell(x, y, 7.8, 6.4, 0, .2, 91 + i) for i, (x, y) in enumerate(_POTS)]) - POTS
CHAN = S.many([S.stroke([(172, 218), (172, 230)], .5, .05, seed=98), S.stroke([(193, 218), (193, 230)], .5, .05, seed=99), S.stroke([(214, 218), (214, 230)], .5, .05, seed=100), S.stroke([(162, 224), (224, 224)], .6, .05, seed=101)])
# ---- the Tenter Fields: rows and rows of it, stretched out flat, and it's the color of the inside of a shell
TENTER = S.poly([(18, 192), (50, 182), (92, 190), (98, 214), (84, 240), (40, 244), (16, 226)], 2.6, 5, seed=110)
_HIDES = [(26 + 15 * i + (4 if k % 2 else 0), 196 + 11.5 * k) for k in range(4) for i in range(5) if not (k == 3 and i in (0, 4))]
HIDES = S.many([S.poly([(x - 5.4, y - 3.2), (x + 5.0, y - 3.6), (x + 5.6, y + 3.2), (x - 5.0, y + 3.4)], .2, 8, seed=111 + i) for i, (x, y) in enumerate(_HIDES)])
HIDELIGHT = S.many([S.stroke([(x - 3.6, y - 1.4), (x + 3.6, y - 1.8)], .7, .3, seed=140 + i) for i, (x, y) in enumerate(_HIDES)])
# ---- the Red Gardens: from the top of the town it's a rose
GARDEN = S.ell(38, 122, 27, 27, 0, 1.6, 170)
_petal = lambda r, t, a, b: S.ell(38 + r * math.cos(t), 122 + r * math.sin(t), a, b, math.degrees(t) + 90, .3, int(171 + t * 10 + r))      # noqa: E731
BEDS = S.many([_petal(19.4, k * 2 * math.pi / 8, 6.2, 3.6) for k in range(8)] + [_petal(10.6, (k + .5) * 2 * math.pi / 6, 4.4, 2.7) for k in range(6)] + [S.ell(38, 122, 3.6, 3.4, 0, .2, 169)])
WALKS = GARDEN - BEDS
# ---- the Throwers' Rock, and there's a ring cut in it for how good you are
ROCK = S.ell(34, 48, 22, 17, 0, 1.6, 200)
TARGET = S.many([S.ell(34, 46, r, r * .78, 0, .2, 201 + i) - S.ell(34, 46, r - 1.1, (r - 1.1) * .78, 0, .2, 201 + i) for i, r in enumerate((13.5, 9, 4.6))])
# ---- the Old Slip: it's the first one, and it's only wood
SLIP = S.poly([(224, 22), (254, 20), (262, 40), (254, 58), (236, 62), (222, 48)], 1.6, 5, seed=210)
SLIPWAY = S.poly([(236, 34), (248, 33), (254, 60), (250, 72), (242, 72), (240, 60)], .3, 7, seed=211)
RIBS = S.many([S.stroke([(235 + .9 * i, 37 + 4.4 * i), (250 + .7 * i, 36 + 4.4 * i)], .5, .05, seed=212 + i) for i in range(8)])
# ---- the Sweepings
HEAPS = [S.ell(250, 230, 21, 14, -6, 1.8, 230 + i) if i == 0 else S.ell(*p, 1.8, 230 + i) for i, p in enumerate((None, (246, 226, 14, 9, -6), (242, 222, 8, 5, -6), (268, 210, 9, 6, 0), (226, 246, 9, 5, 0)))]
HEAP = S.many([HEAPS[0], HEAPS[3], HEAPS[4]])
DRIFTS = S.many([S.stroke([(x, y), (x + 7, y - 2), (x + 15, y - .6)], 1.3, .6, seed=240 + i) for i, (x, y) in enumerate(((70, 60), (88, 66), (20, 86), (58, 96), (12, 154), (52, 160), (104, 214), (114, 226), (134, 232), (108, 44), (170, 48), (196, 52), (60, 176), (238, 200), (222, 14), (8, 236), (84, 150), (74, 82), (142, 240), (262, 192), (66, 142)))])
ROADS = {"in": ([(124, 250), (124, 236), (122, 218), _at(133, 142)], 2.4), "gard": ([_at(139, 180), (66, 122), (40, 122)], 2.0), "gard_n": ([(38, 98), (36, 82), (34, 64)], 1.8), "gard_s": ([(38, 146), (32, 164), (28, 178)], 1.8), "tent": ([(122, 218), (104, 212), (84, 214)], 1.9), "tent2": ([(28, 178), (34, 190)], 1.7), "tent3": ([(22, 202), (92, 203)], 1.5), "tent4": ([(24, 226), (86, 226)], 1.5), "tent5": ([(92, 203), (92, 214), (86, 226)], 1.5),
         "walk": ([_at(120, 216), _at(139, 208), (84, 50), (80, 38)], 2.0), "walkb": ([(50, 28.6), (202, 28.6)], 2.0), "rock": ([(48, 29), (40, 32), (34, 40)], 1.8), "store": ([_at(76, 236), (160, 62), (150, 66)], 2.3), "store2": ([(150, 66), (146, 50), (146, 37)], 1.9), "slip": ([(202, 29), (218, 34), (236, 38)], 1.9), "slip2": ([(246, 60), (244, 70)], 2.2), "slip3": ([_at(57, 294), (246, 72)], 2.0),
         "try": ([_at(57, 112), (188, 186), (184, 200), (182, 224), (182, 242)], 2.2), "tryb": ([(162, 224), (226, 224)], 2.0), "runs": ([(160, 214), (150, 205), _at(76, 128)], 1.9), "sweep": ([(226, 224), (238, 208), (252, 196), (252, 180)], 1.9), "sweep2": ([(238, 208), (258, 214), (268, 222)], 1.7)}
BRIDGES = S.many([PIERS, PIERHEADS])
RIM = S.many([S.stroke([(-10, 3), (80, 5), (170, 3), (294, 5)], 5.6, 2.2, seed=260), S.stroke([(2, -10), (4, 80), (2, 164)], 4.6, 1.8, seed=261), S.stroke([(2, 188), (4, 220), (2, 270)], 4.6, 1.8, seed=262), S.stroke([(282, -10), (280, 40), (281, 62)], 4.6, 1.8, seed=263), S.stroke([(282, 186), (280, 220), (282, 270)], 4.6, 1.8, seed=264), S.stroke([(-10, 257), (60, 255), (112, 257)], 5.0, 1.8, seed=265), S.stroke([(136, 257), (210, 255), (294, 257)], 5.0, 1.8, seed=266)])
KNOBS = S.many([S.ell(x, y, a, b, r, 1.6, 270 + i) for i, (x, y, a, b, r) in enumerate(((138, 48, 6, 5, 0), (163, 48, 7, 5, 0), (140, 214, 6, 6, 0), (10, 168, 5, 6, 0), (10, 188, 5, 5, 0), (64, 76, 8, 6, 0), (112, 58, 7, 4, 0), (60, 166, 7, 5, 0), (272, 40, 6, 9, 0), (112, 240, 6, 5, 0), (100, 230, 6, 4, 0), (146, 236, 6, 6, 0), (14, 90, 6, 6, 0), (186, 48, 7, 4, 0)))])
WOOD = S.many([S.ell(x, y, a, b, 0, 2.0, 290 + i) for i, (x, y, a, b) in enumerate(((78, 60, 9, 6), (14, 104, 5, 8), (60, 92, 6, 5), (10, 148, 5, 7), (68, 150, 6, 5), (112, 232, 7, 5), (120, 48, 6, 4), (12, 18, 7, 6), (208, 12, 6, 4), (270, 24, 6, 8), (240, 250, 10, 4), (56, 250, 14, 4), (72, 170, 6, 5)))])
GONE = BASIN - BRIDGES
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=GONE + POTS, water=None, water_deep=2.4, wood=WOOD, clear=S.many([QUAY, TOWN, STAIRS, SQUARE, WALK.grow(1), YARD, TENTER, GARDEN, ROCK, SLIP, SLIPWAY, HEAP]), rock=S.many([RIM, KNOBS]) - S.many([WALK.grow(1), QUAY]))
CLEARINGS = [(124, 238, 10, 6), (150, 66, 10, 5), (150, 205, 8, 4), (26, 178, 7, 4), (int(_at(95, 180)[0]), int(_at(95, 180)[1]), 15, 10)]
BLUEBELL_PATCHES = [(66, 128, 10, 8), (96, 60, 10, 5), (110, 222, 10, 5), (252, 230, 24, 16)]
TRODDEN = [(124, 238, 8, 5)]
LIFT, TINT = (1.14, 1.08), (1.04, .99, .97)
_i = lambda p: (int(round(p[0])), int(round(p[1])))      # noqa: E731
_SQ = _i(_at(95, 180))
NPC_POSITIONS = {"sot_innkeeper": (_SQ[0] - 8, _SQ[1] - 6), "sot_shop": (_SQ[0] + 9, _SQ[1] - 5), "sot_smith": (_SQ[0] + 9, _SQ[1] + 7), "sot_mayor": (_SQ[0] - 1, _SQ[1] + 3), "sot_lamp": (_SQ[0] - 10, _SQ[1] + 7), "sot_goblin": (_SQ[0] + 2, _SQ[1] + 9), "sot_undead": (_SQ[0] - 1, _SQ[1] + 17), "sot_dwarf": (_SQ[0] - 9, _SQ[1] + 13)}
SUBZONES = [("The Lamp Road", 98, 212, 48, 42, None), ("Lysby", 68, 44, 96, 160, None), ("The White Basin", 154, 64, 126, 118, None), ("The Ropewalk", 44, 14, 166, 28, None), ("The Try-Works", 152, 188, 84, 66, None), ("The Tenter Fields", 12, 178, 90, 70, None), ("The Red Gardens", 8, 92, 60, 60, None), ("The Throwers' Rock", 8, 26, 40, 58, None), ("The Old Slip", 214, 12, 62, 50, None), ("The Sweepings", 234, 188, 46, 62, None)]
NO_TREES = [(118, 122, 52, 84), (212, 122, 70, 64), (126, 28, 84, 14), (190, 222, 42, 34), (56, 212, 44, 34), (38, 122, 31, 31), (34, 48, 24, 20), (240, 42, 26, 30), (250, 226, 28, 24), (124, 238, 14, 10)]
CHEST_SPOTS = [(16, 30), (268, 54), (268, 240), (108, 250), (84, 74), (12, 134), (168, 16), (100, 194)]
NPCS = {"quay": _i(_at(58, 172)), "rope": (120, 28), "try": (182, 220), "tent": (58, 204), "rose": (38, 112), "thrower": (42, 56), "slip": (232, 46), "sweep": (240, 212)}
SPOTS = {"lamp1": list(_i(_at(133, 144))), "lamp2": list(_i(_at(114, 180))), "lamp3": list(_i(_at(76, 216))), "pier": list(_i(_at(27, 180))), "pier_n": list(_i(_at(27, 214))), "quay": list(_i(_at(58, 146))), "rose": [38, 131], "rope_w": [54, 28], "rope_e": [198, 28], "try": [204, 224], "tent": [70, 226], "tent_b": [30, 203], "rock": [34, 46], "slip": [244, 48], "slipend": [246, 68], "heap": [250, 228], "heaptop": [248, 220], "square": [_SQ[0], _SQ[1] + 6], "fleet": list(_i(_at(58, 236)))}


def dress(L):
    K.put(L, [("kh_lantern", x, y, 8) for x, y in ((119, 246), (129, 246), (119, 236), (129, 236), (117, 226), (127, 226), (116, 216), (126, 214))], nudge=2)
    # ---- Lysby: a row of houses on every ring, and a lamp at the head of every stair
    for r, kinds in zip(RINGS, (("sot_row", "di_shop", "sot_tall_house"), ("sot_townhouse", "sot_row", "di_inn"), ("sot_tall_house", "sot_townhouse", "sot_row"), ("sot_townhouse", "di_shop", "sot_row"))):
        ts = [t for t in (136, 153, 171, 189, 207, 224) if t < _END[r] - 3 and not (r == 95 and t in (171, 189))]
        K.put(L, [(kinds[(i + r) % 3], *_i(_at(r + 3, t)), {"sot_tall_house": 12, "sot_townhouse": 11}.get(kinds[(i + r) % 3], 9)) for i, t in enumerate(ts)], road_ok=True, nudge=3)
        K.put(L, [("sc_street_lamp", *_i(_at(r - 4, t + 2.6 * 95 / r)), 7) for t in _ST if t < _END[r]], road_ok=True, nudge=2)
        K.put(L, [("sot_rose_bush", *_i(_at(r - 3, t)), 3) for t in (140, 167, 193, 220)], road_ok=True, nudge=2)
    K.put(L, [("sot_great_lamp", _SQ[0], _SQ[1] + 2, 15), ("sot_inn", _SQ[0] - 8, _SQ[1] - 9, 11), ("sot_counting_house", _SQ[0] + 9, _SQ[1] - 9, 12), ("sc_shield_bench", _SQ[0] + 6, _SQ[1] - 1, 4), ("sot_rose_bush", _SQ[0] - 12, _SQ[1] + 2, 3), ("sot_rose_bush", _SQ[0] + 13, _SQ[1] + 2, 3), ("cs_washing_line", *_i(_at(114, 153)), 5), ("cs_washing_line", *_i(_at(76, 198)), 5)], road_ok=True, nudge=3)
    # ---- the quay: what's come in, and what it came in on
    K.put(L, [("di_crane_warehouse", *_i(_at(64, 128)), 10), ("di_crane_warehouse", *_i(_at(64, 196)), 10), ("di_crane_warehouse", *_i(_at(64, 250)), 10), ("th_flensing_rack", *_i(_at(60, 158)), 5), ("th_flensing_rack", *_i(_at(60, 228)), 5), ("th_red_jars", *_i(_at(60, 166)), 4), ("th_red_jars", *_i(_at(60, 188)), 4), ("th_red_jars", *_i(_at(61, 206)), 4), ("di_crane_hook", *_i(_at(57, 138)), 9), ("di_crane_hook", *_i(_at(57, 222)), 9), ("th_chain_bollard", *_i(_at(54, 120)), 4), ("th_chain_bollard", *_i(_at(54, 240)), 4), ("sc_crates_small", *_i(_at(62, 176)), 4)], road_ok=True, shore_ok=True, nudge=4)
    K.put(L, [("kh_lantern", *_i(_at(54, t + 5)), 8) for t in (112, 146, 180, 214, 248)], road_ok=True, shore_ok=True, nudge=2)
    for t in (112, 146, 214, 248):
        x, y = _i(_at(20, t))
        D.on_top(L, "sot_ship_hunter" if t in (146, 248) else "sot_ship_cutter", x + 6, y + 3, 11 if t in (146, 248) else 9)
    D.on_top(L, "sot_ship_great", 244, 122, 22)
    # the harbor gate: they're ribs, and nobody's ever told you what of
    D.on_top(L, "ent_town_whalerib_gate", *_i(_at(52, 180)), 13)
    for t in (150, 171, 198, 224):
        D.on_top(L, "sot_float_light", *_i(_at(104, t)), 4)
    for t in (162, 207):
        D.on_top(L, "sot_float_light", *_i(_at(123, t)), 4)
    K.put(L, [("th_great_anchor", 264, 72, 7), ("sot_beacon", 246, 76, 15), ("sot_beacon", 252, 176, 15), ("th_chain_link", 266, 176, 5)], shore_ok=True, nudge=4)
    # ---- the Ropewalk: posts down both sides, and a roof on every third one
    K.put(L, [("sc_carved_post", x, y, 7) for x in range(54, 204, 18) for y in (22, 38)], road_ok=True, nudge=1)
    K.put(L, [("sn_pulley_hoist", 206, 34, 9), ("di_crane_warehouse", 52, 20, 9), ("sot_row", 88, 45, 8), ("th_giant_cart", 176, 43, 7), ("sc_street_lamp", 72, 40, 6), ("sc_street_lamp", 126, 40, 6), ("sc_street_lamp", 180, 40, 6)], nudge=3)
    # ---- the Try-Works
    K.put(L, [("sc_fire_tower", 160, 206, 13), ("sc_fire_tower", 228, 206, 13), ("ip_smelter", 162, 242, 8), ("ip_smelter", 224, 242, 8), ("th_red_jars", 182, 208, 4), ("th_red_jars", 204, 208, 4), ("sc_barrel_rack", 203, 244, 4), ("sc_barrel_rack", 184, 247, 4), ("cv_burn_coal_cart", 204, 232, 4), ("th_flensing_rack", 183, 195, 5), ("sc_brazier", 182, 230, 4), ("sc_brazier", 204, 216, 4)], road_ok=True, nudge=3)
    # ---- the Tenter Fields, the Red Gardens, the Throwers' Rock
    K.put(L, [("sc_carved_post", x - 7, int(y) + 3, 5) for x, y in _HIDES[::3]] + [("sot_townhouse", 96, 192, 10), ("sot_tall_house", 20, 238, 11), ("ent_side_whalerib_a", 92, 221, 7), ("ent_side_whalerib_a", 38, 188, 7), ("th_flensing_rack", 88, 238, 5), ("cs_washing_line", 60, 244, 5)], nudge=3)
    K.put(L, [("sot_rose_bush", *_i((38 + 19.4 * math.cos(k * math.pi / 4) + dx, 122 + 19.4 * math.sin(k * math.pi / 4) + 1)), 4) for k in range(8) for dx in (-2.4, 2.4)] + [("sot_rose_bush", *_i((38 + 10.6 * math.cos((k + .5) * math.pi / 3), 122 + 10.6 * math.sin((k + .5) * math.pi / 3) + 1)), 4) for k in range(6)] + [("sot_rose_arch", 64, 120, 8), ("sot_rose_arch", 38, 96, 8), ("sc_shield_bench", 50, 118, 4), ("sc_street_lamp", 46, 108, 6), ("sc_street_lamp", 30, 136, 6), ("sc_garden_bowl", 38, 122, 4)], nudge=1)
    K.put(L, [("sot_hook_rack", 22, 60, 5), ("sot_hook_rack", 50, 48, 5), ("th_shield_rack", 26, 34, 5), ("th_war_banner", 44, 34, 8), ("sc_shield_bench", 30, 64, 4), ("kh_obelisk", 16, 46, 10)], nudge=3)
    # ---- the Old Slip, and the Sweepings
    K.put(L, [("bd_dock_house", 230, 32, 9), ("ab_ship_ribs", 259, 52, 8), ("th_runestone", 226, 54, 6), ("sc_street_lamp", 252, 30, 6), ("sc_shield_bench", 232, 52, 4)], nudge=3)
    D.on_top(L, "bn_ribs", 262, 30, 9)
    K.put(L, [("th_red_heap", 262, 222, 7), ("th_red_heap", 236, 238, 6), ("th_red_heap", 268, 206, 5), ("th_giant_cart", 240, 206, 7), ("sc_street_lamp", 246, 200, 6), ("sc_shield_bench", 234, 218, 4)], nudge=3)


_RED = g("lava_crust", 1.20, 1.0, (1.30, .50, .44))
_L = [_i(_at(r - 4, t + 2.6 * 95 / r)) for r in RINGS for t in _ST if t < _END[r]] + [_i(_at(54, t + 5)) for t in (112, 146, 180, 214, 248)] + [(119, 245), (129, 245), (119, 235), (129, 235), (117, 225), (127, 225), (46, 107), (30, 135), (92, 219), (38, 187), (72, 39), (126, 39), (180, 39), (252, 29), (246, 199)]
dress_module(globals(), SPEC, rock_h=4.0, chasm_d=2.6, dark=.0, deep_col=(168, 176, 196), sunk=[(TERRACES[3], -3.2), (TERRACES[2], -2.4), (TERRACES[1], -1.6), (TERRACES[0], -.8), (BRIDGES, -.9), (POTRIM, -1.2), (HIDES, -.6), (HEAPS[0], -1.6), (HEAPS[1], -2.6), (HEAPS[2], -3.4), (HEAPS[3], -1.6), (HEAPS[4], -1.4), (BEDS, -.5), (ROCK, -1.4), (WALK, -.5)],
             ground=[("drift", g("packed_snow", .80, 1.0, (1.34, .62, .60)), DRIFTS, 3.8, 1.4, False), ("quay", g("tarred_planks", 1.18, .7), QUAY, 5.0, .4, True), ("qedge", g("studded_slabs", 1.20, .5), QUAYEDGE, 6.4, .2, True), ("pier", g("tarred_planks", 1.42, .7), PIERS, 6.0, .2, True), ("pierh", g("tarred_planks", 1.56, .7), PIERHEADS, 6.2, .2, True),
                     ("t0", g("block_wall", 1.22, .4, (1.05, 1.0, .95)), TOWN, 5.2, .5, True), ("riser", g("basalt", .86, .6), RISERS, 6.0, .2, True), ("stair", g("studded_slabs", 1.34, .4), STAIRS, 6.6, .2, True), ("sq", g("veined_stone", 1.20, .4), SQUARE, 6.8, .3, True), ("sqr", g("iron_plates", 1.30, .4, (1.10, 1.0, .82)), SQRING, 7.2, .2, True), ("run", _RED, RUN, 8.0, .1, True),
                     ("walk", g("tarred_planks", 1.30, .8), WALK, 5.6, .2, True), ("sleep", g("tarred_planks", .82, .7), SLEEPERS, 6.0, .1, True), ("strand", g("gold_grass", 1.36, .5), STRANDS, 7.4, .1, True),
                     ("yard", g("studded_slabs", .86, .5), YARD, 5.0, .8, False), ("rimp", g("iron_plates", 1.10, .5), POTRIM, 7.0, .2, True), ("chan", _RED, CHAN, 7.4, .1, True),
                     ("tent", g("packed_snow", .74, .5, (.94, .97, 1.04)), TENTER, 4.4, 2.6, False), ("hide", g("marble_sand", 1.10, .5, (1.02, .96, 1.04)), HIDES, 6.4, .2, True), ("hidel", g("marble_sand", 1.34, .5, (1.06, .98, 1.10)), HIDELIGHT, 6.8, .5, False),
                     ("garden", g("pebble_beach", 1.62, .35, (1.04, .99, .95)), GARDEN, 4.6, .8, False), ("beds", ("frontier_town/roads/cover_bloodrose.png", 1.35, 1.0, (1.0, 1.0, 1.0)), BEDS, 5.6, .4, True), ("rock", g("basalt", 1.44, .5), ROCK, 4.6, 1.4, False), ("target", g("marble_sand", 1.50, .3), TARGET, 6.0, .2, True),
                     ("slip", g("frost_soil", 1.06, .6), SLIP, 4.4, 1.6, False), ("slipw", g("tarred_planks", 1.06, .5, (1.02, 1.0, .96)), SLIPWAY, 6.2, .3, True), ("ribs", g("tarred_planks", .66, .5), RIBS, 7.0, .1, True), ("heap", g("packed_snow", .80, 1.2, (1.46, .50, .48)), HEAP, 4.8, 1.8, False), ("heap2", g("packed_snow", .92, 1.2, (1.46, .56, .54)), HEAPS[1], 5.2, 1.2, False), ("heap3", g("packed_snow", 1.04, 1.1, (1.40, .64, .60)), HEAPS[2], 5.6, 1.0, False)],
             floor=[("cloud", g("cloud_floor", 1.02, .7, (.98, .99, 1.05)), GONE), ("cloudd", g("cloud_floor", .84, .8, (.88, .94, 1.10)), BASINDEEP - BRIDGES), ("wisp", g("cloud_floor", 1.24, .5), WISPS - BRIDGES), ("shad", g("cloud_floor", .56, .8, (.86, .92, 1.10)), SHADOWS - BRIDGES), ("pots", _RED, POTS)],
             shades=[], glows=[(POTS, (255, 96, 60), 4.0, .34), (RUN, (255, 84, 60), 1.6, .30), (CHAN, (255, 84, 60), 1.6, .30), (HEAP, (255, 90, 80), 3.0, .10), (S.many([S.ell(x, y, 1.5, 1.1, 0, .1, 400 + i) for i, (x, y) in enumerate(_L)]), (255, 176, 104), 5.4, .44), (S.ell(_SQ[0], _SQ[1], 4, 3, 0, .1, 460), (255, 190, 120), 11.0, .50)])
D.K.install(globals(), SPEC, "It's the light that you notice. There's a lamp, and there's another one, and it goes on like that all the way down the hill, and every window in the town's got one in it, and they're all the same warm color. It smells of roses. Somebody's swept the road. There's a woman going by with a shopping basket, and she says good evening to you, and she means it. A shadow goes over the pair of you, and she doesn't look up. It's a boat.", 171011, SOT_TREES, SOT_CLUTTER, spacing=13, grove_keep=.5)
