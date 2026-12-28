"""
Hand-built: Nordglim (292x260), level 60 (docs/nordglim_brief.md, 27 Dec 2026). The second of the four far countries.

THE PLACE. It's flat, and it's white, and it's night, and the northern lights are under you. There's ice, as clear as a window, and it's all going on down there, green and violet, and very slow. The people here follow the herd. They've got their town on sledges. There's a track, and it goes off in front of you, and it goes off behind you, and nobody's ever thought to ask what shape it is.

    The South Marker .... up out of Tordenvik (70,238)            The Long Track ...... it goes past everything
    Farandby ............ the town. It's on runners (210,186)       The Great Window .... (146,126)
    The Standing Herd ... it's only stones (66,72)                  The Shed Wood ....... antlers, and there are a thousand years of them (54,150)
    The Breathing Holes . (142,212)                                 The Dark Patch ...... there's nothing under this one (152,42)
    The Drum Hills ...... (244,76)                                  The Last Fire ....... somebody's always kept it in (258,136)

HARD CONTRACTS (world/homebrew_zones.py)
  (70, 248) <-> Tordenvik   (152, 28) <-> the Unlit   (262, 60) <-> Under the Drum   (24, 104) <-> Old Hibbe's Sleep
"""
import math

import numpy as np

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_nordglim"
NAME, REGION = "Nordglim", "Thunvald"
W, H = 292, 260
UNLIT, DRUM, SLEEP = "The Unlit", "Under the Drum", "Old Hibbe's Sleep"
DOORS = {(70, 248): ("Tordenvik", (70, 240)), (152, 28): (UNLIT, (152, 37)), (262, 60): (DRUM, (262, 68)), (24, 104): (SLEEP, (32, 108))}
CAVES = {(70, 248): ("ent_gate_standing_stones", 9, 8), (152, 28): ("ent_exit_ice_tunnel", 12, 10), (262, 60): ("ent_exit_root_hollow", 9, 8), (24, 104): ("ent_savanna_cave", 10, 9)}
START = (70, 236)
_ICE = (.86, .96, 1.12)
SHEET = K.sheet(forest_floor=g("packed_snow", 1.06, .7, (.92, .97, 1.06)), forest_grass=g("packed_snow", .99, .6, (.92, .97, 1.05)), fern_floor=g("packed_snow", 1.12, .6, (.92, .97, 1.06)), root_earth=g("packed_snow", .92, .5), needle_mulch=g("packed_snow", .96, .5), bluebell=g("silver_grass", 1.10, .5, (.94, 1.0, 1.06)), road_centre=g("frost_soil", .84, .8), road_edge=g("frost_soil", .98, .7),
                lake_shallow=g("glacier_ice", .82, .8, _ICE), lake_deep=g("glacier_ice", .50, .9, (.72, .92, 1.14)), stream_bed=g("glacier_ice", .7), lake_mud=g("glacier_ice", .9), beach=g("packed_snow", 1.1, .6), wet_sand=g("glacier_ice", 1.0, .6),
                rocky_ground=g("frost_soil", .92, .7), canopy=g("packed_snow", .74, .6), cliff_a=g("basalt", 1.30, .6, (.90, .97, 1.12)), cliff_b=g("glacier_ice", .92, .7))
_T = D._T
TUNDRA_TREES = {"big": [_T("nor_antler_tree", 9)], "mid": [_T("nor_antler_tree", 6), _T("ent_side_standing_stones_a", 5)], "small": [_T("asp_grass_tussock", 2), _T("sn_dead_shrub", 2)], "woods": [_T("nor_antler_tree", 10), _T("nor_antler_tree", 8), _T("nor_antler_tree", 6)]}
TUNDRA_CLUTTER = [(0.007, 18, "asp_grass_tussock", 2, K.where("asp_grass_tussock")), (0.004, 27, "sn_dead_shrub", 2, K.where("sn_dead_shrub"))]
S = Shapes(W, H, 15101)
_ring = lambda a, b, n=44: [(146 + a * math.cos(2 * math.pi * k / n), 130 + b * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]      # noqa: E731
# ---- the Long Track. It goes on ahead of you, and it goes on behind you. (Look at it from a long way up.)
TRACK = S.stroke(_ring(112, 86), 5.6, .7, seed=1)
RUTS = S.many([S.stroke(_ring(110, 84.4), .5, .3, seed=2), S.stroke(_ring(114, 87.6), .5, .3, seed=3), S.stroke(_ring(112, 86), .4, .4, seed=4)])
# ---- the windows. It's all going on underneath
GREAT = S.poly([(96, 118), (112, 98), (140, 90), (172, 92), (198, 108), (204, 128), (190, 150), (160, 162), (128, 160), (104, 146)], 2.4, 5, seed=10)
W2 = S.poly([(92, 184), (112, 176), (132, 180), (136, 194), (116, 200), (96, 196)], 1.8, 5, seed=11)
W3 = S.poly([(82, 60), (104, 54), (118, 66), (110, 80), (90, 80)], 1.8, 5, seed=12)
W4 = S.poly([(206, 76), (222, 70), (232, 84), (224, 98), (210, 94)], 1.6, 5, seed=13)
DARK = S.poly([(124, 40), (140, 24), (168, 24), (184, 38), (178, 58), (152, 64), (130, 58)], 2.0, 5, seed=14)
WINDOWS = S.many([GREAT, W2, W3, W4])
_wave = lambda x0, x1, y, a, k, ph, w, s: S.stroke([(x, y + a * math.sin((x - x0) * k + ph) + a * .4 * math.sin((x - x0) * k * 2.3 + ph)) for x in np.linspace(x0, x1, 26)], w, .3, seed=s)      # noqa: E731
_in = lambda A, B: A - (A - B)      # noqa: E731
GREENS = _in(S.many([_wave(92, 208, 112, 7, .075, .2, 2.2, 20), _wave(92, 208, 137, 8, .06, 2.0, 2.0, 21), _wave(84, 140, 187, 4, .14, .5, 1.5, 22), _wave(78, 122, 67, 4, .15, 1.0, 1.5, 23), _wave(202, 236, 82, 4, .2, 0, 1.4, 24)]), WINDOWS.grow(-1.2))
VIOLETS = _in(S.many([_wave(92, 208, 122, 8, .07, 1.2, 1.7, 25), _wave(92, 208, 150, 5, .08, .4, 1.4, 26), _wave(84, 140, 192, 3, .14, 1.6, 1.0, 27), _wave(78, 122, 73, 3, .15, 2.2, 1.0, 28), _wave(202, 236, 89, 3, .2, 1.1, 1.0, 29)]), WINDOWS.grow(-1.2))
HEART = _in(S.many([_wave(92, 208, 112, 7, .075, .2, .8, 20), _wave(92, 208, 137, 8, .06, 2.0, .7, 21), _wave(84, 140, 187, 4, .14, .5, .5, 22), _wave(78, 122, 67, 4, .15, 1.0, .5, 23)]), WINDOWS.grow(-1.6))
CRACKS = _in(S.many([S.stroke(p, .3, .3, seed=30 + i) for i, p in enumerate(([(100, 124), (122, 130), (140, 122), (166, 132), (200, 126)], [(140, 92), (146, 110), (142, 130), (152, 158)], [(176, 96), (170, 116), (180, 140), (172, 156)], [(110, 178), (116, 190), (112, 200)], [(134, 30), (150, 42), (166, 38), (182, 44)], [(150, 26), (150, 42), (146, 62)], [(92, 58), (100, 68), (98, 80)]))]), WINDOWS + DARK)
# ---- the town: it's a line of sledges, drawn up in a curve with their backs to the wind
CAMP = S.poly([(182, 172), (206, 160), (236, 164), (248, 182), (238, 204), (208, 212), (184, 202)], 2.4, 5, seed=40)
CAMPFIRE = S.ell(212, 188, 11, 7.6, 0, .5, 41)
RUNNERS = S.many([S.stroke([(x - 6, y + 1), (x + 6, y + 1)], .5, .05, seed=42 + i) + S.stroke([(x - 6, y - 1.6), (x + 6, y - 1.6)], .5, .05, seed=60 + i) for i, (x, y) in enumerate(((194, 172), (212, 168), (230, 172), (238, 186), (228, 202), (208, 206), (190, 198)))])
# ---- the Shed Wood, and the Drum Hills, and the Breathing Holes
SHED = S.poly([(28, 128), (52, 118), (78, 132), (84, 156), (66, 176), (38, 174), (26, 154)], 2.8, 5, seed=80)
DRUMS = S.many([S.ell(x, y, a, b, r, 1.2, 81 + i) for i, (x, y, a, b, r) in enumerate(((238, 56, 13, 8, 0), (264, 78, 13, 8, 0), (244, 100, 12, 7, 0), (268, 108, 10, 6, 0), (222, 44, 9, 6, 0)))])
DRUMTOP = S.many([S.ell(x, y - .6, a * .68, b * .66, r, .6, 91 + i) for i, (x, y, a, b, r) in enumerate(((238, 56, 13, 8, 0), (264, 78, 13, 8, 0), (244, 100, 12, 7, 0), (268, 108, 10, 6, 0), (222, 44, 9, 6, 0)))])
DRUMLACE = DRUMS - S.many([S.ell(x, y, a - 1.2, b - 1.0, r, 1.2, 81 + i) for i, (x, y, a, b, r) in enumerate(((238, 56, 13, 8, 0), (264, 78, 13, 8, 0), (244, 100, 12, 7, 0), (268, 108, 10, 6, 0), (222, 44, 9, 6, 0)))])
_H = [(126, 212, 3.4), (142, 218, 4.2), (158, 210, 3.6), (150, 228, 3.0), (134, 230, 3.2), (170, 222, 3.2), (118, 224, 2.6), (144, 206, 2.4)]
HOLES = S.many([S.ell(x, y, r, r * .78, 0, .3, 100 + i) for i, (x, y, r) in enumerate(_H)])
HOLERIM = S.many([S.ell(x, y, r + 1.5, (r + 1.5) * .78, 0, .3, 100 + i) for i, (x, y, r) in enumerate(_H)]) - HOLES
STONEHERD = S.poly([(40, 60), (62, 48), (82, 56), (80, 82), (62, 94), (42, 86)], 2.4, 5, seed=110)
FIREHILL = S.ell(260, 138, 16, 11, 0, 1.4, 111)
BEARHILL = S.ell(24, 98, 17, 13, 0, 1.6, 112)
ROADS = {"in": ([(70, 246), (70, 232), (74, 218), (80, 206)], 2.3), "town": ([(226, 196), (212, 188), (200, 180)], 1.9), "town_e": ([(238, 188), (252, 176), (258, 158), (258, 144)], 1.8), "holes": ([(130, 214), (142, 212), (166, 214)], 1.7), "dark": ([(150, 46), (152, 38)], 2.0), "shed": ([(36, 140), (54, 146), (70, 152)], 1.8), "herd": ([(52, 96), (58, 80), (64, 70)], 1.8), "bear": ([(38, 112), (32, 108)], 1.7), "drum": ([(248, 92), (254, 78), (262, 68)], 1.8), "win": ([(80, 206), (92, 172), (100, 152)], 1.7), "win_n": ([(152, 46), (150, 70), (148, 92)], 1.7), "win_e": ([(200, 180), (200, 164), (194, 148)], 1.7)}
RIM = S.many([S.stroke([(-10, 3), (80, 5), (170, 3), (302, 5)], 5.6, 2.4, seed=120), S.stroke([(2, -10), (4, 80), (2, 170), (4, 270)], 5.0, 2.0, seed=121), S.stroke([(290, -10), (288, 90), (290, 180), (288, 270)], 5.0, 2.0, seed=122), S.stroke([(-10, 257), (30, 255), (58, 257)], 5.0, 1.8, seed=123), S.stroke([(82, 257), (170, 255), (302, 257)], 5.0, 1.8, seed=124)])
KNOBS = S.many([S.ell(x, y, a, b, r, 1.8, 130 + i) for i, (x, y, a, b, r) in enumerate(((136, 14, 9, 6, 0), (168, 14, 9, 6, 0), (28, 30, 11, 7, 0), (270, 26, 11, 7, 0), (20, 210, 8, 9, 0), (276, 224, 8, 8, 0), (190, 238, 12, 5, 0), (104, 240, 9, 5, 0), (276, 50, 6, 5, 0), (250, 48, 6, 4, 0)))])
WOOD = SHED.grow(-3) + S.many([S.ell(x, y, a, b, 0, 1.6, 150 + i) for i, (x, y, a, b) in enumerate(((100, 22, 8, 4), (204, 24, 8, 4), (276, 164, 5, 7), (50, 214, 7, 5), (240, 232, 10, 4), (14, 176, 5, 8)))])
SASTRUGI = S.many([S.stroke([(x, y), (x + 8, y - 1.6), (x + 17, y - 1.0)], .55, .25, seed=170 + i) for i, (x, y) in enumerate(((40, 22), (60, 32), (92, 38), (190, 56), (108, 36), (216, 116), (222, 126), (60, 108), (76, 104), (70, 118), (84, 214), (172, 196), (164, 186), (150, 178), (196, 222), (252, 214), (258, 222), (100, 212), (232, 144), (222, 150), (70, 190), (44, 194), (30, 188), (128, 76), (160, 78), (180, 74), (196, 66)))])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=HOLES, water=None, water_deep=2.4, wood=WOOD, clear=S.many([TRACK.grow(1), WINDOWS.grow(1), DARK.grow(2), CAMP, STONEHERD, DRUMS, FIREHILL, HOLERIM.grow(1), BEARHILL]), rock=S.many([RIM, KNOBS]))
CLEARINGS = [(70, 238, 10, 6), (152, 38, 9, 5), (262, 69, 7, 4), (32, 108, 7, 4), (212, 188, 18, 10)]
BLUEBELL_PATCHES = [(180, 180, 10, 6), (110, 206, 9, 5), (236, 122, 8, 6), (80, 100, 8, 5)]
TRODDEN = [(70, 238, 8, 5), (212, 188, 14, 8)]
LIFT, TINT = (1.0, 1.06), (.95, .99, 1.04)
NPC_POSITIONS = {"nor_innkeeper": (206, 178), "nor_shop": (224, 179), "nor_smith": (228, 191), "nor_first": (214, 182), "nor_last": (200, 192), "nor_dwarf": (218, 196), "nor_troll": (196, 184)}
SUBZONES = [("The Long Track", 8, 14, 276, 238, None), ("The South Marker", 44, 212, 54, 40, None), ("Farandby", 180, 158, 70, 56, None), ("The Great Window", 94, 88, 112, 76, None), ("The Dark Patch", 120, 16, 66, 50, None), ("The Standing Herd", 38, 46, 46, 50, None), ("The Shed Wood", 24, 116, 62, 62, None), ("The Breathing Holes", 110, 200, 68, 36, None), ("The Drum Hills", 208, 34, 74, 82, None), ("The Last Fire", 242, 124, 38, 30, None)]
NO_TREES = [(70, 238, 14, 10), (152, 38, 34, 24), (148, 126, 58, 40), (212, 186, 38, 28), (60, 72, 26, 26), (246, 78, 36, 38), (260, 138, 18, 14), (142, 218, 34, 16), (24, 100, 18, 14)]
CHEST_SPOTS = [(20, 24), (112, 26), (276, 36), (276, 190), (218, 236), (92, 248), (16, 232), (180, 74)]
NPCS = {"stones": (62, 90), "shed": (60, 150), "window": (106, 160), "holes": (138, 212), "dark": (146, 58), "drum": (252, 90), "fire": (254, 144)}
SPOTS = {"stones": [60, 72], "mitten": [48, 118], "shed": [45, 161], "window": [148, 124], "window_b": [180, 132], "holes": [144, 212], "dark": [152, 48], "drum": [240, 56], "fire": [258, 140], "camp": [212, 188], "track_e": [256, 110], "track_n": [118, 48], "off": [98, 206], "front": [170, 213], "marker": [70, 226]}


def _cairns():
    """There's one every so often, all the way round. They're all by the same hand."""
    return [(round(146 + 118.5 * math.cos(t)), round(130 + 92 * math.sin(t))) for t in [k * 2 * math.pi / 14 + .16 for k in range(14)]]


def dress(L):
    K.put(L, [("sn_cairn", x, y, 4) for x, y in _cairns()], nudge=3)
    K.put(L, [("sc_carved_post", 62, 236, 7), ("sc_carved_post", 78, 236, 7), ("sc_street_lamp", 76, 226, 6), ("th_worn_statue", 54, 230, 8)], nudge=3)
    # ---- Farandby: seven sledges, and there's a house on each of them, and the runners have never been taken off
    K.put(L, [("nor_sledge_tent", 194, 172, 9), ("sc_box_houses", 212, 168, 8), ("nor_sledge_tent", 230, 172, 9), ("sc_box_houses", 239, 186, 7), ("nor_sledge_tent", 228, 203, 9), ("sc_box_houses", 208, 207, 8), ("nor_sledge_tent", 190, 198, 9)], road_ok=True, nudge=3)
    K.put(L, [("th_fire_pit", 212, 187, 5), ("sc_long_table", 204, 186, 4), ("sc_shield_bench", 220, 186, 4), ("sc_freight_sledge", 184, 184, 6), ("sc_freight_sledge", 246, 198, 6), ("cs_washing_line", 202, 200, 5), ("sn_drying_rack", 236, 178, 5), ("sc_street_lamp", 186, 176, 6), ("sc_street_lamp", 222, 164, 6), ("sc_street_lamp", 244, 178, 6), ("sc_street_lamp", 218, 206, 6), ("sc_soup_cauldron", 208, 192, 4), ("sn_hide_frame", 236, 196, 5)], road_ok=True, nudge=4)
    # ---- the Standing Herd: it's only stones. They've got them facing the same way
    K.put(L, [("nor_stone_elk", x, y, h) for x, y, h in ((50, 60, 7), (62, 56, 8), (74, 62, 7), (46, 72, 7), (72, 74, 8), (54, 84, 7), (68, 86, 6))], nudge=2)
    # ---- the Shed Wood
    K.put(L, [("nor_antler_tree", x, y, h) for x, y, h in ((38, 132, 9), (50, 126, 8), (66, 130, 9), (76, 142, 8), (34, 148, 8), (44, 164, 9), (62, 168, 8), (74, 162, 9), (42, 142, 6), (68, 144, 6))] + [("sc_freight_sledge", 56, 154, 6), ("sc_street_lamp", 64, 146, 6)], nudge=3)
    # ---- the windows: they leave a lamp by the edge of them, so that nobody walks out by mistake with something heavy
    K.put(L, [("sc_street_lamp", x, y, 6) for x, y in ((98, 152), (140, 168), (196, 158), (92, 108), (206, 104), (124, 206), (88, 88), (234, 96))] + [("sc_shield_bench", 112, 164, 4), ("sc_shield_bench", 188, 158, 4)], nudge=4)
    K.put(L, [("sc_carved_post", x, y, 7) for x, y in ((120, 48), (186, 48), (136, 66), (168, 66))] + [("nor_dead_lamp", x, y, 6) for x, y in ((130, 68), (176, 66), (118, 38), (188, 36))], nudge=3)
    # ---- the Breathing Holes, the Drum Hills, and the Last Fire
    K.put(L, [("sn_drying_rack", 124, 218, 5), ("th_fish_rack", 162, 220, 5), ("sc_shield_bench", 138, 208, 4), ("sn_hide_tent", 174, 212, 7), ("sc_street_lamp", 152, 214, 6)], nudge=4)
    K.put(L, [("ent_side_standing_stones_a", 226, 60, 5), ("ent_side_standing_stones_a", 256, 92, 5), ("sn_hide_banner", 250, 64, 6), ("sn_hide_banner", 230, 90, 6), ("sc_street_lamp", 254, 74, 6)], nudge=4)
    K.put(L, [("sc_pyre", 262, 136, 7), ("sc_shield_bench", 254, 138, 4), ("sc_shield_bench", 268, 142, 4), ("th_tarred_logs", 270, 134, 5), ("sn_hide_tent", 248, 150, 7)], nudge=4)


_AU = (.80, .98, 1.06)
dress_module(globals(), SPEC, rock_h=3.4, chasm_d=2.2, dark=.10, deep_col=(40, 70, 110), sunk=[(TRACK, .5), (RUTS, .4), (WINDOWS, .5), (DARK, .7), (DRUMS, -2.2), (DRUMTOP, -.4), (FIREHILL, -1.2), (BEARHILL, -1.4), (RUNNERS, -.3), (HOLERIM, -.5), (CAMPFIRE, .3)],
             ground=[("sast", g("packed_snow", 1.30, .4, (.95, .99, 1.05)), SASTRUGI, 4.0, .6, False), ("track", g("frost_soil", .92, .7, (.98, .97, 1.02)), TRACK, 4.4, 2.2, False), ("ruts", g("frost_soil", .62, .7), RUTS, 5.0, .5, False), ("camp", g("frost_soil", 1.02, .7), CAMP, 4.6, 2.4, False), ("fire", g("ember_ash", 1.0, .6), CAMPFIRE, 5.2, .8, False), ("runners", g("tarred_planks", 1.3, .7), RUNNERS, 6.4, .2, True),
                     ("win", g("open_sky", .30, .9, (.62, .86, 1.18)), WINDOWS, 5.6, .5, False), ("viol", g("glacier_ice", 1.0, .5, (1.06, .62, 1.34)), VIOLETS, 6.0, 1.9, False), ("green", g("glacier_ice", 1.18, .5, (.52, 1.22, .92)), GREENS, 6.4, 1.9, False), ("heart", g("glacier_ice", 1.7, .4, (.80, 1.20, 1.0)), HEART, 6.8, 1.0, False), ("dark", g("open_sky", .10, .5, (.8, .9, 1.1)), DARK, 5.6, .5, False), ("cracks", g("glacier_ice", 1.7, .3), CRACKS, 7.2, .2, True),
                     ("shed", g("silver_grass", .98, .4, (.98, 1.0, 1.02)), SHED, 4.2, 3.0, False), ("drum", g("marble_sand", .96, .5, (1.04, .95, .84)), DRUMS, 5.0, .8, False), ("drumt", g("marble_sand", 1.18, .5, (1.06, .97, .84)), DRUMTOP, 5.4, .6, False), ("lace", g("log_wall", 1.1), DRUMLACE, 5.8, .3, True), ("herd", g("silver_grass", 1.06, .4), STONEHERD, 4.2, 2.6, False), ("fireh", g("ember_ash", 1.12, .4), FIREHILL, 4.8, 1.8, False), ("bear", g("packed_snow", 1.26, .5), BEARHILL, 4.8, 1.8, False), ("hrim", g("packed_snow", 1.44, .4), HOLERIM, 5.4, .5, False)],
             floor=[("hole", g("open_sky", .26, .9, (.6, .86, 1.2)), HOLES)],
             shades=[(DARK.grow(4), (.62, .68, .82), 5.0)], glows=[(GREENS, (50, 220, 150), 12.0, .34), (VIOLETS, (120, 70, 230), 10.0, .24), (GREENS, (90, 255, 170), 3.4, .46), (VIOLETS, (170, 100, 255), 3.4, .36), (HEART, (190, 255, 220), 1.2, .36), (HOLES, (120, 220, 230), 1.6, .22), (S.many([S.ell(212, 185, 2, 1.5, 0, .1, 200), S.ell(262, 134, 2.4, 1.8, 0, .1, 201)]), (255, 160, 70), 7.0, .55), (S.many([S.ell(x, y - 1, 1.3, 1.0, 0, .1, 210 + i) for i, (x, y) in enumerate(((186, 176), (222, 164), (244, 178), (218, 206), (98, 152), (140, 168), (196, 158), (92, 108), (206, 104), (124, 206), (88, 88), (234, 96), (152, 214), (254, 74), (64, 146), (76, 226)))]), (255, 190, 100), 4.6, .36)])
D.K.install(globals(), SPEC, "It's flat, and it's white, and it goes on. The stars are out. There's a green light on the snow in front of you, and it's moving, and you look up to see where it's coming from, and there's nothing there. It's coming from underneath. The ice is as clear as a window. It's all going on down there, green, and violet, in great slow curtains, and it isn't making a sound. There's a track going by. It's very old, and it's very wide, and something's just been along it.", 151011, TUNDRA_TREES, TUNDRA_CLUTTER, spacing=14, grove_keep=.55)
