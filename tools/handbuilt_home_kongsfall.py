"""
Hand-built: Kongsfall (320x290), level 60 (docs/kongsfall_brief.md, 28 Dec 2026). The last of Thunvald's countries, and the highest.

THE PLACE. It's a crown. It's as wide as a country, and it's hanging in the black, and it's broken on the one side. The band's gold and white marble, and there's a town on it, and there are seven points, and every one of
them's a piece of somewhere else. There's no weather. The stars are out at noon. There's a line of people, and it goes all the way along the band and up the middle, and there's somebody asleep in it.

    The Waiting ....... that's the town, and it's the line (160,234)              The High Steps ... up the middle, and at the top there's a door (160,110)
    The Barley Point .. (30,120)   The Fjord Point .. (72,110)                    The Snow Point ... (116,100)
    The Wood Point .... (204,100)  The Fire Point ... (246,110)                   The Bare Point ... it's come off (292,110)
    The Fourth Chain .. it's how you got here (160,272)                           The Long Band .... out along the gold, both ways (50,200) (270,200)

HARD CONTRACTS (world/homebrew_zones.py)
  (160, 283) <-> Hjarteslag   (160, 17) <-> the Long Audience   (22, 208) <-> Under the Gold   (297, 83) <-> the Cave With No Rock in It   (171, 30) <-> the Eighteen Thrones, the raid
"""
import math

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_kongsfall"
NAME, REGION = "Kongsfall", "Thunvald"
W, H = 320, 290
AUDIENCE, GOLD, NOROCK = "The Long Audience", "Under the Gold", "The Cave With No Rock in It"
DOORS = {(160, 283): ("Hjarteslag", (160, 275)), (160, 17): (AUDIENCE, (160, 26)), (22, 208): (GOLD, (32, 206)), (297, 83): (NOROCK, (296, 89)), (171, 30): ("The Eighteen Thrones", (171, 35))}
CAVES = {(160, 283): ("ent_gate_standing_stones", 9, 8), (160, 17): ("ent_exit_tower_door", 11, 10), (22, 208): ("ent_exit_mine_adit", 9, 8), (297, 83): ("ent_exit_tower_door", 8, 7), (171, 30): ("ent_et_kings_doors", 11, 11)}
START = (160, 272)


def a(path, bright=1.0, color=1.0, tint=(1.0, 1.0, 1.0)):
    return (path + ".png", bright, color, tint)


_MAR = a("sky/ground/ae_marble_bronze", .98, .9)
_GLD = a("sky/ground/sk_gold_sandstone", 1.06, 1.05, (1.04, 1.0, .86))
SHEET = K.sheet(forest_floor=_GLD, forest_grass=_GLD, fern_floor=_GLD, root_earth=a("sky/ground/sk_gold_sandstone", .84), needle_mulch=_GLD, bluebell=a("sky/ground/ae_gold_fragments", 1.0), road_centre=a("sky/ground/sk_gold_sandstone", 1.22, .9), road_edge=a("sky/ground/sk_gold_sandstone", 1.12, .9),
                lake_shallow=("feralas/ground/fe_sea_mid.png", 1.0, .9, (.86, .98, 1.1)), lake_deep=("feralas/ground/fe_sea_mid.png", .66, 1.0, (.80, .94, 1.14)), stream_bed=g("river_stones", .9), lake_mud=g("pebble_beach", .9), beach=g("pebble_beach", 1.0), wet_sand=g("pebble_beach", .84),
                rocky_ground=a("sky/ground/sk_gold_sandstone", .92), canopy=g("birch_leaves", .7), cliff_a=a("sky/ground/sk_gold_cliff", .78, 1.0), cliff_b=a("sky/ground/sk_gold_cliff", 1.0, 1.0))
_T = D._T
KON_TREES = {"big": [_T("mg_silver_birch", 11)], "mid": [_T("mg_silver_birch", 8)], "small": [_T("asp_ferns", 2)], "woods": [_T("mg_silver_birch", 12), _T("ps_snow_pines", 11), _T("mg_silver_birch", 10)]}
KON_CLUTTER = [(0.002, 27, "asp_grass_tussock", 2, K.where("asp_grass_tussock"))]
S = Shapes(W, H, 18101)
ALL = S.poly([(-20, -20), (W + 20, -20), (W + 20, H + 20), (-20, H + 20)], 0, 8, seed=1)
# ---- the band: it sags in the middle, the way that a crown does if you're looking up at somebody
_bow = lambda x, d=0.0: 233 + d - 37 * ((x - 160) / 130) ** 2      # noqa: E731
_run = lambda d, x0=30, x1=290, n=30: [(x0 + (x1 - x0) * i / (n - 1), _bow(x0 + (x1 - x0) * i / (n - 1), d)) for i in range(n)]      # noqa: E731
BAND = S.stroke(_run(0), 44, .5, seed=2)
RIMS = S.many([S.stroke(_run(d, 26, 294), 4.4, .2, seed=3 + i) for i, d in enumerate((-19, 19))])
STUDS = S.many([S.ell(x, _bow(x, d), 2.6, 2.2, 0, .1, 6 + i) for i, (x, d) in enumerate([(x, d) for d in (-19, 19) for x in range(40, 290, 20)])])
# ---- the points: (where it leaves the band, where the jewel is, how big, how wide at the bottom)
PTS = {"barley": ((40, 196), (27, 100), 17, 17), "fjord": ((80, 212), (70, 66), 18, 17), "snow": ((120, 222), (114, 44), 18, 17), "high": ((160, 226), (160, 34), 24, 19), "wood": ((200, 222), (206, 44), 18, 17), "fire": ((240, 212), (250, 66), 18, 17), "bare": ((280, 196), (294, 98), 18, 17)}


def _point(k, seed, grow=0.0):
    (bx, by), (tx, ty), r, w = PTS[k]
    return S.many([S.poly([(bx - w - grow, by), (tx - 9.5 - grow, ty + 6), (tx + 9.5 + grow, ty + 6), (bx + w + grow, by)], .6, 8, seed=seed), S.ell(tx, ty, r + grow, r * .92 + grow, 0, .5, seed + 1)])


POINTS = {k: _point(k, 20 + 4 * i) for i, k in enumerate(PTS)}
INNER = {k: S.many([S.poly([(PTS[k][0][0] - PTS[k][3] + 4, PTS[k][0][1] - 24), (PTS[k][1][0] - 6.4, PTS[k][1][1] + 8), (PTS[k][1][0] + 6.4, PTS[k][1][1] + 8), (PTS[k][0][0] + PTS[k][3] - 4, PTS[k][0][1] - 24)], .9, 7, seed=60 + 4 * i), S.ell(*PTS[k][1], PTS[k][2] - 4, (PTS[k][2] - 4) * .92, 0, .8, 61 + 4 * i)]) for i, k in enumerate(PTS)}
# ---- it's broken: the last point's come away, and there's a slab or two still hanging in the gap
CRACK = S.poly([(262, 168), (274, 160), (288, 166), (304, 156), (318, 160), (318, 146), (302, 142), (288, 152), (272, 146), (258, 156)], 1.6, 5, seed=100)
SLABS = S.many([S.poly([(281, 144), (290, 143), (291, 151), (282, 153)], .6, 6, seed=101), S.poly([(280, 154), (288, 153), (290, 161), (281, 162)], .6, 6, seed=102), S.stroke([(286, 140), (285, 168)], 6.4, .3, seed=103)])
CHUNKS = S.many([S.ell(x, y, p, q, r, .7, 104 + i) for i, (x, y, p, q, r) in enumerate(((262, 132, 4, 3, 20), (312, 180, 5, 3, -14), (306, 204, 3, 2.4, 0), (314, 134, 3, 2.4, 10), (270, 118, 3, 2, 0), (308, 60, 4, 3, 24)))])
SPUR = S.poly([(150, 250), (170, 250), (168, 290), (152, 290)], .3, 8, seed=112)
LINKS = S.many([S.ell(160, y, 6.4, 5.0, 0, .1, 113 + i) - S.ell(160, y, 3.4, 2.4, 0, .1, 113 + i) for i, y in enumerate((262, 271, 280))])
LAND = S.many([BAND, SPUR, *[POINTS[k] for k in PTS]]) - CRACK
LAND = S.many([LAND, SLABS])
GONE = ALL - LAND
# ---- the stars, and there's a ring of them joining up the points, as if somebody'd meant to put it back
_tips = [PTS[k][1] for k in PTS]
SIGNS = S.many([S.stroke([_tips[i], _tips[i + 1]], .7, .02, seed=120 + i) for i in range(6)]) - LAND
STARS = S.many([S.ell(x, y, r, r, 0, .05, 130 + i) for i, (x, y, r) in enumerate(((50, 60, 1.0), (92, 24, 1.4), (136, 14, .9), (186, 12, 1.0), (230, 26, 1.4), (276, 48, 1.0), (14, 50, 1.2), (306, 26, 1.1), (30, 20, .9), (60, 250, 1.2), (24, 270, 1.0), (100, 274, 1.4), (222, 276, 1.2), (270, 256, 1.0), (300, 276, 1.4), (8, 160, 1.0), (52, 140, .8), (96, 130, .9), (226, 134, .8), (262, 140, .7), (138, 90, .8), (184, 96, .9)))]) - LAND
MILK = S.many([S.stroke([(-10, 250), (70, 276), (150, 296)], 17, 3.0, seed=160), S.stroke([(200, 296), (270, 262), (330, 226)], 17, 3.0, seed=161), S.stroke([(-10, 40), (60, 16), (140, -6)], 15, 3.0, seed=162), S.stroke([(190, -6), (260, 10), (330, 60)], 15, 3.0, seed=163)]) - LAND
# ---- the Waiting. The line's let into the floor, and it goes back and forth, and it's been walked on so much that it shines
SQUARE = S.poly([(108, 220), (212, 220), (216, 247), (160, 251), (104, 247)], .8, 8, seed=170)
_ys = (246, 241, 236, 231, 226)
_snake = [(160, 262)] + [p for i, y in enumerate(_ys) for p in (((132, y), (188, y)) if i % 2 == 0 else ((188, y), (132, y)))]
LINE = S.many([S.stroke([(160, 280), (160, 250)], 1.8, .05, seed=171), S.stroke([(160, 249), (132, 246), (188, 246), (188, 241), (132, 241), (132, 236), (188, 236), (188, 231), (132, 231), (132, 226), (160, 226), (160, 40)], 1.8, .05, False, seed=172)])
STEPS = S.many([S.stroke([(160 - (17 - i * .62), 206 - i * 10.6), (160 + (17 - i * .62), 206 - i * 10.6)], 1.3, .05, seed=173 + i) for i in range(15)])
HIGHGOLD = S.many([S.ell(160, 34, 20, 18.6, 0, .2, 190) - S.ell(160, 34, 17.6, 16.2, 0, .2, 190), S.ell(160, 34, 10, 9, 0, .2, 191) - S.ell(160, 34, 8.4, 7.4, 0, .2, 191)])
# ---- a bit of the sea that he brought with him, and a pool of the fire
SEA = S.many([S.ell(70, 62, 11, 9.4, 0, .6, 200), S.stroke([(70, 66), (73, 100), (76, 140)], 6.0, .8, seed=201)])
FIRE = S.many([S.ell(250, 62, 10, 8.4, 0, .8, 204), S.stroke([(250, 70), (246, 96), (247, 126)], 3.0, .8, seed=205)])
FURROWS = S.many([S.stroke([(30 + i * 3.6 - 14, 88 - abs(i - 3) * 1.4), (42 + i * 4.4 - 16, 176)], 1.1, .1, seed=210 + i) for i in range(8)])
JEWELS = S.many([S.ell(*PTS[k][1], r, r * .9, 0, .1, 220 + i) for i, (k, r) in enumerate((("barley", 5), ("snow", 5.6), ("wood", 5), ("bare", 4)))])
ROADS = {"up": ([(160, 284), (160, 262), (160, 248)], 2.6), "band_w": ([(110, _bow(110)), (70, _bow(70)), (34, 203)], 2.6), "band_e": ([(210, _bow(210)), (250, _bow(250)), (286, 196)], 2.6),
         "barley": ([(46, 206), (40, 186), (32, 140), (27, 104)], 1.9), "fjord": ([(84, 218), (86, 196), (82, 150), (80, 100), (80, 76)], 1.7), "snow": ([(120, 226), (120, 200), (116, 120), (114, 50)], 1.9), "wood": ([(200, 226), (200, 200), (204, 120), (206, 50)], 1.9),
         "fire": ([(236, 218), (234, 196), (238, 150), (240, 100), (241, 78)], 1.7), "bare": ([(280, 198), (285, 170), (285, 140), (292, 104), (297, 88)], 1.9)}
WOOD = S.many([S.ell(x, y, p, q, 0, 1.2, 240 + i) for i, (x, y, p, q) in enumerate(((196, 60, 3.4, 5), (216, 58, 3.4, 5), (196, 40, 3.4, 5), (216, 38, 3.4, 5), (194, 176, 3, 7), (211, 170, 3, 8), (197, 130, 2.6, 7), (212, 120, 2.4, 7)))])
KNOBS = S.many([S.ell(x, y, p, q, 0, 1.0, 260 + i) for i, (x, y, p, q) in enumerate(((104, 46, 4, 3), (125, 40, 4, 3), (110, 160, 3, 4), (128, 176, 3, 4), (240, 52, 3.4, 2.6), (262, 58, 3, 3), (252, 170, 3, 4), (302, 104, 3, 3), (284, 100, 3, 2.6), (56, 196, 4, 2.4), (264, 196, 4, 2.4)))])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=S.many([GONE, SEA, FIRE]), water=None, water_deep=2.4, wood=WOOD, clear=S.many([SQUARE, SPUR, SLABS, LINE.grow(1.5)]), rock=KNOBS)
CLEARINGS = [(171, 35, 4, 3), (160, 272, 5, 5), (160, 28, 9, 4), (32, 206, 6, 4), (297, 86, 5, 3), (160, 236, 30, 12)]
BLUEBELL_PATCHES = [(60, 214, 16, 8), (258, 214, 16, 8)]
TRODDEN = [(160, 272, 5, 5)]
LIFT, TINT = (1.10, 1.02), (1.0, .99, 1.04)
NPC_POSITIONS = {"kon_innkeeper": (124, 230), "kon_shop": (198, 229), "kon_smith": (204, 241), "kon_usher": (160, 218), "kon_first": (166, 228), "kon_last": (164, 256), "kon_tailor": (116, 241)}
SUBZONES = [("The Waiting", 100, 212, 120, 48, None), ("The Fourth Chain", 146, 260, 28, 30, None), ("The High Steps", 136, 8, 48, 204, None), ("The Barley Point", 8, 80, 40, 108, None), ("The Fjord Point", 50, 46, 42, 150, None), ("The Snow Point", 94, 24, 42, 180, None), ("The Wood Point", 184, 24, 42, 180, None), ("The Fire Point", 228, 46, 42, 150, None), ("The Bare Point", 272, 76, 46, 90, None), ("The Long Band", 4, 176, 96, 70, None), ("The Broken Side", 220, 176, 96, 70, None)]
NO_TREES = [(160, 236, 58, 18), (160, 120, 24, 110), (27, 130, 22, 60), (70, 110, 22, 70), (246, 110, 22, 70), (290, 120, 26, 50)]
CHEST_SPOTS = [(20, 96), (60, 56), (106, 34), (214, 34), (260, 76), (290, 112), (60, 226), (262, 226)]
NPCS = {"barley": (38, 150), "fjord": (84, 128), "snow": (120, 112), "wood": (206, 92), "fire": (238, 122), "bare": (289, 116), "band": (92, 232), "broken": (248, 222)}
SPOTS = {"line_end": [160, 262], "line_mid": [160, 236], "steps": [160, 130], "top": [160, 44], "barley": [27, 104], "fjord": [82, 74], "snow": [114, 52], "wood": [206, 52], "fire": [242, 80], "bare": [292, 104], "slabs": [285, 152], "west": [44, 204], "east": [276, 202]}


def dress(L):
    # ---- the Waiting: tents that turned into houses, all of them on the way to somewhere
    K.put(L, [("ae_field_pavilion", 114, 232, 9), ("ae_refugee_pavilion", 206, 232, 9), ("ae_house_small", 104, 244, 9), ("ae_house_small", 216, 244, 9), ("cs_canopy_shop", 200, 246, 7), ("cs_bakery_cart", 122, 247, 5), ("ae_soup_table", 128, 226, 4), ("cs_washing_line", 108, 224, 5), ("ae_soldier_tent", 212, 222, 6), ("ae_bench", 194, 238, 3), ("ae_bench", 126, 238, 3), ("ae_orb_lantern", 144, 222, 7), ("ae_orb_lantern", 176, 222, 7), ("ae_belongings", 196, 224, 3), ("ae_belongings", 118, 236, 3), ("ae_lamp_post", 150, 256, 7), ("ae_lamp_post", 170, 256, 7)], road_ok=True, nudge=4)
    # ---- and the line. It goes back and forth, and there's room to walk up the middle of it (tools/kongsfall_art.py: line)
    K.put(L, [(f"kon_line_{1 + (j * 4 + i * 3 + j // 2) % 10}", x + (j % 2), y, (6, 3, 4, 3, 6, 4, 4, 3, 6, 3)[(j * 4 + i * 3 + j // 2) % 10]) for j, y in enumerate(_ys) for i, x in enumerate((137, 147, 174, 184))], road_ok=True, nudge=1)
    # ---- the High Steps
    K.put(L, [("ae_gold_pillar", x, y, 10) for y in (196, 168, 140, 112, 84, 62) for x in (160 - int(16 - (206 - y) * .058), 160 + int(16 - (206 - y) * .058))], road_ok=True, nudge=2)
    K.put(L, [("ae_winged_guardian", 144, 40, 11), ("ae_winged_guardian", 176, 40, 11), ("ae_ceremonial_brazier", 150, 30, 5), ("ae_ceremonial_brazier", 170, 30, 5)], road_ok=True, nudge=3)
    # ---- what each of them brought from home
    K.put(L, [("th_barley_sheaf", 18, 108, 8), ("th_barley_sheaf", 38, 100, 8), ("th_barley_sheaf", 24, 134, 7), ("th_barley_sheaf", 46, 168, 8), ("th_beehive", 40, 124, 6), ("th_longship", 60, 92, 9), ("th_fish_rack", 88, 104, 5), ("th_chain_bollard", 86, 74, 4), ("ps_snow_pines", 104, 60, 9), ("ps_snow_pines", 126, 58, 9), ("ps_snow_pines", 126, 140, 8), ("th_war_banner", 106, 92, 7), ("th_basalt", 262, 74, 7), ("th_basalt", 236, 60, 7), ("th_basalt", 252, 140, 7), ("sn_dead_shrub", 284, 118, 3), ("sn_dead_shrub", 300, 112, 3), ("ae_rubble", 278, 176, 4), ("ae_rubble", 290, 184, 4)], nudge=4)
    # ---- the band, out both ways, and what's left of the far end
    K.put(L, [("ae_avenue_column", x, int(_bow(x, d)), 9) for x in (56, 80, 240, 264) for d in (-13, 15)] + [("ae_leaning_tower", 292, 206, 13), ("ae_broken_ring", 256, 230, 8), ("ae_guard_statue", 48, 194, 9), ("ae_guard_statue", 36, 218, 9), ("ae_crystal_memorial", 70, 232, 6), ("ae_star_globe", 88, 214, 7), ("ae_sun_dial", 228, 218, 5)], road_ok=True, nudge=4)
    K.put(L, [("th_chain_link", 148, 270, 5), ("th_chain_link", 172, 276, 5)], road_ok=True, shore_ok=True, nudge=3)


_LAVA = g("lava_crust", 2.0, 1.5)
dress_module(globals(), SPEC, rock_h=3.4, chasm_d=4.0, dark=.0, deep_col=(46, 40, 86), sunk=[(BAND, -1.0), (RIMS, -2.2), (STUDS, -3.0), (SPUR, -.6), (STEPS, -.6), (HIGHGOLD, -1.0)],
             ground=[("bandm", _MAR, BAND, 4.0, .6, False), ("rims", a("sky/ground/sk_gold_cliff", 1.12, 1.0), RIMS, 5.0, .3, True), ("studs", g("glacier_ice", 1.3, 1.3, (.70, .92, 1.3)), STUDS, 6.0, .2, True),
                     ("barley", g("gold_grass", 1.16), INNER["barley"], 4.4, 1.0, False), ("furrow", g("plowed", .92), FURROWS & INNER["barley"], 5.0, .3, False), ("fjord", g("pebble_beach", 1.0), INNER["fjord"], 4.4, 1.0, False), ("snow", g("packed_snow", 1.0, .5), INNER["snow"], 4.4, 1.0, False), ("wood", g("birch_leaves", 1.10), INNER["wood"], 4.4, 1.0, False), ("fire", g("basalt", 1.0), INNER["fire"], 4.4, 1.0, False), ("bare", g("cracked_clay", .82, .3), INNER["bare"], 4.4, 1.0, False),
                     ("high", a("moonglade/ground/mg_night_sky", 1.0, .9), INNER["high"], 4.4, .6, False), ("steps", a("sky/ground/sk_gold_sandstone", 1.3), STEPS, 5.6, .2, True), ("highg", a("sky/ground/sk_gold_cliff", 1.24), HIGHGOLD, 6.0, .2, True),
                     ("square", a("sky/ground/ae_marble_cobbles", 1.02, .9), SQUARE, 5.0, .4, True), ("spur", g("iron_plates", .84, .5), SPUR, 5.4, .3, True), ("links", g("iron_plates", 1.4, .5), LINKS, 6.0, .2, True), ("line", a("sky/ground/sk_gold_sandstone", 1.52, 1.0), LINE, 6.6, .2, True),
                     ("slab", _MAR, SLABS, 5.0, .4, False), ("jewel", g("glacier_ice", 1.5, 1.3, (.7, .94, 1.3)), JEWELS, 7.0, .2, True)],
             floor=[("sky", a("moonglade/ground/mg_night_sky", .62, 1.0, (.86, .84, 1.0)), GONE), ("milk", a("frontier_town/interiors/floor_starfield", 1.15, 1.1), MILK), ("signs", g("glacier_ice", 1.3, .6), SIGNS), ("stars", g("marble_sand", 1.7, .1), STARS), ("chunks", a("sky/ground/sk_gold_cliff", .9), CHUNKS - LAND), ("sea", ("feralas/ground/fe_sea_mid.png", 1.9, 1.0, (.86, .98, 1.14)), SEA), ("fires", _LAVA, FIRE)],
             shades=[], glows=[(STUDS, (110, 190, 255), 2.4, .34), (JEWELS, (110, 190, 255), 5.0, .44), (FIRE, (255, 130, 60), 4.0, .34), (LINE, (255, 226, 150), 2.0, .24), (STARS, (220, 230, 255), 2.6, .40), (HIGHGOLD, (255, 220, 140), 4.0, .22)])
D.K.install(globals(), SPEC, "You've come up the last link, and you look up to see what the weather's doing, and there isn't any. There isn't anything. It's black, and it's noon, and there are more stars than you'd thought there were. You're standing on gold. There's a woman in front of you with a folding chair, and there's a man in front of her, and it goes on like that, back and forth across the square, and away up a long flight of steps. She looks round. 'Is this the end of it?' you ask her. 'It is now,' she says, and she moves her bag.", 181013, KON_TREES, KON_CLUTTER, spacing=14, grove_keep=.55)
