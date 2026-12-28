"""
Hand-built: Regndal (264x256), level 60 (docs/regndal_brief.md, 27 Dec 2026). The first of the five countries behind Stenhald's North Door.

THE PLACE. It's a rainforest, it's the size of a giant's idea of one, and it hasn't stopped raining. There's a gorge that goes all the way across it. The town's hung over the gorge on ropes, since it was the only place that wasn't mud. Up at the top end, where it's deepest, the rain's coming up.

    The Wet Road ...... up out of Stenhald (132,232)          Hengeby ........... the town: nine round decks round nine trees, and nothing under them (108,122)
    The Rising ..... the deepest of the gorge, and it's raining upward (160,48)     The Catching Nets .......... all along the lip of it, to see what comes up (186,58)
    The Rain-Wives' Hall .. somebody's hall, a very long time ago, and up to its windows (224,56)     The Fern Stair .... (182,134)
    Old Drip .......... the biggest tree there is, and its roots are as high as houses (206,182)     The Dry ........... under a rock. It's the only place, and you have to whisper (232,122)
    The Croc Shallows . (46,206)      The Gutter ........ a wooden river, on legs (34,136)      The Orchid Walk ... (76,36)

HARD CONTRACTS (world/homebrew_zones.py)
  (132, 246) <-> Stenhald   (226, 32) <-> the Rain-Wives' Hall   (152, 16) <-> Where It Turns Round   (206, 190) <-> Inside Old Drip
"""
import math

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_regndal"
NAME, REGION = "Regndal", "Thunvald"
W, H = 264, 256
HALL, TURNS, TREE = "The Rain-Wives' Hall", "Where It Turns Round", "Inside Old Drip"
DOORS = {(132, 246): ("Stenhald", (132, 238)), (226, 32): (HALL, (226, 40)), (152, 16): (TURNS, (152, 24)), (206, 190): (TREE, (206, 198))}
CAVES = {(132, 246): ("ent_gate_logs", 9, 8), (226, 32): ("ent_th_rain_hall", 13, 11), (152, 16): ("ent_jungle_waterfall_cave", 9, 8), (206, 190): ("ent_hollow_tree", 14, 13)}
START = (132, 234)
SHEET = D.jungle()
S = Shapes(W, H, 7701)
# ---- the gorge
DEEPEST = S.ell(158, 46, 19, 13, -12, 2.0, 1)
GORGE = S.many([DEEPEST, S.stroke([(154, 52), (148, 72), (132, 88), (116, 104), (104, 122), (84, 134), (64, 140), (48, 152)], [9, 7, 7.5, 13, 17, 14, 8, 2.5], 1.7, seed=2), S.stroke([(136, 86), (158, 96), (178, 98), (194, 90), (204, 78)], [7, 6, 6, 5, 2], 1.5, seed=3), S.ell(108, 118, 30, 19, -28, 2.0, 4)])
# ---- Hengeby. Every deck's got a tree up through the middle of it
_DECKS = [(108, 120, 11.5), (91, 112, 7.5), (125, 110, 8), (92, 132, 8), (124, 130, 8), (108, 101, 7), (76, 124, 6), (108, 142, 7.5), (139, 121, 6)]
DECKS = S.many([S.ell(x, y, r, r * .80, 0, .25, 10 + i) for i, (x, y, r) in enumerate(_DECKS)])
_way = lambda pts, w, s: S.stroke(pts, w, .12, seed=s)      # noqa: E731
WAYS = S.many([_way([(108, 120), (91, 112)], 2.2, 30), _way([(108, 120), (125, 110)], 2.2, 31), _way([(108, 120), (92, 132)], 2.2, 32), _way([(108, 120), (124, 130)], 2.2, 33), _way([(108, 116), (108, 101)], 2.2, 34), _way([(91, 112), (76, 124), (62, 122)], 2.0, 35), _way([(108, 124), (108, 142), (108, 156)], 2.4, 36), _way([(125, 110), (139, 121), (152, 124)], 2.2, 37), _way([(108, 101), (104, 88)], 2.0, 38), _way([(124, 130), (139, 121)], 1.8, 39),
               _way([(176, 86), (178, 108)], 2.2, 40), _way([(58, 128), (60, 154)], 2.2, 41), _way([(136, 72), (160, 76)], 2.2, 42)])
PLANKS = DECKS + WAYS
VOID = GORGE - PLANKS.grow(.3)
RINGS = S.many([S.ell(x, y, r * .34, r * .27, 0, .1, 50 + i) for i, (x, y, r) in enumerate(_DECKS)])
UNDER = S.many([S.ell(x + 1.5, y + 3.2, r * 1.05, r * .86, 0, .2, 60 + i) for i, (x, y, r) in enumerate(_DECKS)])
# ---- the water: two rivers, and they both go over
WEST = S.stroke([(-6, 34), (22, 42), (44, 60), (50, 82), (68, 96), (86, 104)], [6, 5, 4.6, 5, 4.4, 4], 1.6, seed=70)
LAKE = S.poly([(196, 40), (212, 28), (240, 26), (254, 40), (252, 62), (236, 74), (212, 72), (196, 60)], 2.4, 5, seed=71)
EAST = S.stroke([(212, 66), (206, 76), (196, 88)], [4, 3.6, 3.4], 1.0, seed=72)
_POOLS = [(24, 190, 13, 8), (50, 184, 10, 6), (38, 208, 14, 7), (68, 200, 11, 7), (20, 226, 11, 7), (54, 226, 13, 7), (82, 220, 9, 6), (76, 240, 11, 5)]
POOLS = S.many([S.ell(x, y, a, b, 8 * (-1) ** i, 1.8, 80 + i) for i, (x, y, a, b) in enumerate(_POOLS)])
PUDDLES = S.many([S.ell(x, y, a, b, 0, .8, 90 + i) for i, (x, y, a, b) in enumerate(((146, 198, 5, 3), (164, 214, 6, 3.4), (118, 206, 5, 3), (180, 226, 6, 3), (240, 214, 6, 4), (30, 78, 5, 3), (94, 66, 5, 3), (122, 44, 5, 3), (60, 16, 6, 3), (252, 152, 4, 5)))])
# ---- the Rain-Wives' Hall: what's left of its floor, and you can still see how it was laid
HALLFLOOR = S.many([S.poly([(214, 34), (238, 34), (240, 48), (212, 48)], .5, 7, seed=100), S.poly([(220, 46), (232, 46), (232, 78), (220, 78)], .4, 7, seed=101), S.poly([(202, 50), (222, 51), (222, 57), (202, 56)], .5, 7, seed=102), S.poly([(230, 52), (248, 50), (248, 56), (230, 58)], .5, 7, seed=103)])
_t = 2 * math.pi
SPIRAL = S.stroke([(226 + (1.2 + .62 * k) * math.cos(k * .62), 42 + (.8 + .36 * k) * math.sin(k * .62)) for k in range(17)], .55, .05, seed=104)
# ---- Old Drip, and what it's standing on. Its roots go off like the spokes of a wheel, and there's a street between each pair
_RT = [(-2.75, 34, 1.9), (-2.10, 30, 1.7), (-1.45, 29, 1.8), (-.80, 31, 1.8), (-.18, 33, 1.9), (.52, 27, 1.6), (2.62, 27, 1.6)]
ROOTS = S.many([S.ell(206, 180, 15, 10, 0, .8, 110)] + [S.stroke([(206 + math.cos(a) * r, 180 + math.sin(a) * r * .74) for r in (10, n * .5, n)] + [(206 + math.cos(a + .28) * (n + 6), 180 + math.sin(a + .28) * (n + 6) * .74)], [w * 2.1, w * 1.5, w, .5], .7, seed=111 + i) for i, (a, n, w) in enumerate(_RT)])
ROOTTOP = ROOTS.grow(-1.0)
SKIRT = S.ell(206, 182, 42, 31, 0, 3.0, 120)
# ---- the Dry, and the rock that keeps it
OVERHANG = S.stroke([(214, 128), (216, 112), (230, 104), (248, 108), (254, 122)], [3, 5.5, 7, 6, 3], 1.4, seed=130)
DUST = S.poly([(218, 118), (232, 111), (248, 116), (250, 130), (236, 137), (222, 133)], 1.6, 5, seed=131)
# ---- the Fern Stair: somebody cut it, and then the ferns had it
STAIR = S.many([S.stroke([(170, 118 + k * 4.4), (182, 115 + k * 4.4), (196, 118 + k * 4.4)], 1.05, .4, seed=140 + k) for k in range(9)])
STAIRSIDE = S.poly([(166, 114), (200, 114), (202, 158), (164, 158)], 2.4, 5, seed=150)
# ---- the Gutter
GUTTER = S.stroke([(24, 104), (34, 116), (28, 134), (38, 150), (32, 168), (40, 180)], 2.5, .25, seed=160)
GUTTERWET = S.stroke([(24, 104), (34, 116), (28, 134), (38, 150), (32, 168), (40, 180)], 1.15, .15, seed=160)
# ---- the Orchid Walk
ORCHID = S.many([S.ell(x, y, a, b, r, 2.2, 170 + i) for i, (x, y, a, b, r) in enumerate(((70, 26, 15, 7, 8), (98, 34, 14, 7, -8), (82, 48, 13, 6, 12), (116, 26, 10, 6, 0)))])
GLADES = S.many([S.ell(x, y, a, b, r, 2.6, 180 + i) for i, (x, y, a, b, r) in enumerate(((132, 206, 16, 8, 0), (164, 176, 9, 12, 0), (92, 178, 15, 8, -8), (240, 226, 14, 7, 0), (20, 60, 9, 6, 0), (190, 30, 10, 6, 0), (130, 66, 8, 7, 0), (30, 20, 12, 6, 0), (236, 88, 14, 5, 0), (70, 74, 7, 8, 0)))])
FERNS = S.many([S.ell(x, y, a, b, r, 2.6, 200 + i) for i, (x, y, a, b, r) in enumerate(((154, 142, 12, 9, 0), (118, 184, 12, 6, 0), (150, 226, 14, 6, 0), (12, 148, 9, 12, 0), (104, 58, 12, 6, 0), (246, 172, 8, 14, 0), (200, 226, 14, 6, 0), (178, 18, 10, 5, 0), (44, 100, 8, 8, 0)))])
NETBANK = S.poly([(178, 42), (190, 44), (196, 58), (188, 72), (170, 74), (174, 62), (180, 54)], 1.2, 5, seed=190)
RIM = S.many([S.stroke([(-10, 3), (60, 5), (130, 3), (200, 6), (274, 3)], 6.0, 2.2, seed=210), S.stroke([(2, -10), (4, 28)], 5.5, 1.8, seed=211), S.stroke([(3, 48), (4, 120), (2, 190), (4, 270)], 5.5, 2.0, seed=212), S.stroke([(262, -10), (260, 80), (262, 170), (260, 270)], 5.5, 2.0, seed=213), S.stroke([(-10, 253), (60, 251), (116, 254)], 5.5, 1.8, seed=214), S.stroke([(148, 254), (210, 251), (274, 254)], 5.5, 1.8, seed=215)])
KNOBS = S.many([S.ell(x, y, a, b, r, 1.8, 220 + i) for i, (x, y, a, b, r) in enumerate(((66, 58, 8, 5, 0), (134, 16, 10, 6, 0), (170, 18, 10, 6, 0), (26, 92, 9, 5, 0), (120, 170, 8, 5, 0), (252, 90, 8, 6, 0), (12, 174, 6, 5, 0), (100, 236, 8, 5, 0), (240, 240, 10, 4, 0), (160, 116, 7, 5, 0), (150, 162, 7, 4, 0), (208, 14, 9, 5, 0)))])
CLIFF = S.many([RIM, KNOBS, OVERHANG, ROOTS])
WATER = (S.many([WEST, LAKE, EAST, POOLS, PUDDLES]) - HALLFLOOR) - GORGE.grow(-1.5)
WOOD = S.many([S.ell(x, y, a, b, 0, 2.4, 240 + i) for i, (x, y, a, b) in enumerate(((16, 14, 12, 8), (248, 12, 12, 6), (38, 118, 0.1, 0.1), (128, 226, 7, 5), (174, 238, 12, 6), (240, 196, 9, 6), (84, 82, 7, 6), (62, 170, 8, 5), (150, 184, 6, 5), (212, 98, 5, 5), (112, 74, 7, 5), (44, 30, 8, 5), (220, 236, 9, 5), (12, 72, 6, 7), (30, 58, 10, 6), (74, 62, 9, 6), (28, 160, 7, 6), (56, 106, 9, 5), (146, 104, 8, 5), (166, 164, 5, 7), (140, 150, 9, 6), (94, 156, 6, 4), (122, 96, 5, 4), (196, 108, 6, 4), (244, 146, 6, 5), (252, 196, 6, 8), (204, 214, 10, 4), (152, 240, 12, 5), (106, 226, 9, 7), (92, 246, 12, 4), (136, 30, 8, 7), (206, 16, 7, 5), (14, 130, 7, 9), (240, 82, 9, 4), (140, 56, 6, 6), (92, 196, 8, 5), (118, 58, 6, 6), (12, 246, 9, 5), (150, 172, 5, 5), (200, 70, 4, 4)))])
ROADS = {"in": ([(132, 246), (132, 232), (126, 214), (118, 196), (108, 176), (108, 156)], 2.6), "east": ([(152, 124), (166, 128), (182, 134), (202, 132), (220, 128), (234, 124)], 2.2), "stair": ([(182, 134), (182, 118), (178, 108)], 2.2), "over": ([(176, 86), (182, 74), (186, 62), (184, 50)], 2.1), "hall": ([(188, 66), (202, 60), (204, 53)], 2.0), "hall2": ([(204, 53), (226, 54), (226, 40)], 2.2), "nets": ([(184, 50), (180, 32), (164, 26), (152, 24)], 2.0),
         "north": ([(104, 88), (110, 66), (108, 46), (96, 34), (74, 28), (52, 22)], 2.0), "slip": ([(160, 76), (172, 78), (180, 76)], 1.8), "slip2": ([(110, 66), (124, 72), (136, 72)], 1.8), "west": ([(62, 122), (48, 122), (38, 128), (34, 144), (42, 164), (56, 172), (60, 188)], 2.0), "west2": ([(60, 154), (54, 164)], 1.8), "low": ([(56, 172), (84, 178), (108, 176)], 2.0), "croc": ([(60, 188), (66, 212), (62, 234)], 1.8), "croc2": ([(52, 196), (36, 196), (26, 206), (36, 220)], 1.6),
         "tree": ([(126, 214), (150, 210), (172, 206), (190, 204), (206, 200)], 2.3), "treeup": ([(182, 134), (184, 150), (174, 166), (166, 188), (172, 206)], 2.0), "far": ([(206, 200), (228, 204), (246, 186), (250, 160), (246, 138), (234, 128)], 1.9), "hallback": ([(234, 112), (228, 92), (226, 78), (226, 58)], 2.0)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=VOID, water=WATER, water_deep=2.4, wood=WOOD - S.ell(38, 118, 3, 3, 0, .1, 299), clear=PLANKS.grow(1) + HALLFLOOR + DUST + STAIRSIDE + NETBANK + GUTTER, rock=(CLIFF - PLANKS.grow(1)) - DUST)
CLEARINGS = [(132, 234, 11, 6), (226, 41, 11, 5), (152, 25, 9, 5), (206, 199, 12, 5), (184, 58, 9, 10), (108, 160, 10, 4), (56, 124, 7, 4), (156, 124, 7, 5), (52, 198, 7, 4)]
BLUEBELL_PATCHES = [(84, 36, 40, 18), (182, 136, 20, 22)]
TRODDEN = [(108, 160, 10, 4), (184, 58, 8, 10), (132, 234, 9, 5)]
LIFT, TINT = (1.28, 1.12), (.94, 1.02, .98)
NPC_POSITIONS = {"rgn_innkeeper": (100, 124), "rgn_shop": (121, 113), "rgn_smith": (88, 136), "rgn_plumb": (113, 125), "rgn_troll": (128, 133), "rgn_gnome": (112, 146), "rgn_oldman": (90, 116)}
SUBZONES = [("The Wet Road", 104, 162, 56, 88, None), ("Hengeby", 68, 92, 82, 62, None), ("The Rising", 134, 26, 42, 58, None), ("The Catching Nets", 176, 34, 22, 44, None), ("The Rain-Wives' Hall", 198, 24, 58, 56, None), ("The Fern Stair", 160, 104, 46, 56, None), ("The Dry", 208, 98, 48, 44, None), ("Old Drip", 160, 146, 92, 70, None), ("The Croc Shallows", 8, 176, 88, 74, None), ("The Gutter", 8, 96, 52, 78, None), ("The Orchid Walk", 40, 10, 88, 52, None)]
NO_TREES = [(108, 122, 46, 34), (226, 50, 34, 30), (206, 180, 34, 24), (234, 126, 24, 24), (182, 136, 22, 26), (158, 46, 26, 22), (186, 58, 14, 18), (30, 140, 10, 44), (132, 236, 14, 9)]
CHEST_SPOTS = [(16, 62), (128, 34), (250, 74), (246, 224), (12, 238), (92, 200), (164, 138), (196, 22)]
NPCS = {"nets": (186, 54), "dry": (232, 124), "gutter": (40, 144), "orchid": (90, 38), "croc": (60, 194), "tree": (194, 202), "sister": (210, 54)}
SPOTS = {"drop": [178, 48], "drop_b": [142, 60], "nets": [188, 66], "hall": [226, 50], "hall_b": [240, 53], "stair": [182, 124], "stair_b": [182, 148], "dry": [240, 126], "tree": [206, 202], "tree_b": [174, 168], "tree_c": [230, 202], "croc": [38, 197], "croc_b": [64, 226], "gutter_a": [36, 126], "gutter_b": [40, 160], "orchid": [74, 30], "orchid_b": [104, 40], "town": [108, 124], "deck": [108, 102], "wet": [128, 218], "north": [110, 60]}


def dress(L):
    # ---- Hengeby: a tree to every deck, and the houses hang on to them
    for i, (x, y, r) in enumerate(_DECKS):
        D.on_top(L, ("fe_vine_giant", "stv_tree_vined", "th_root_tree")[i % 3], x, round(y + r * .16), (24, 17, 18, 18, 17, 16, 15, 17, 15)[i])
    K.put(L, [("sc_small_houses", 117, 121, 13), ("sc_box_houses", 98, 112, 7), ("sc_small_houses", 85, 113, 11), ("th_smithy", 97, 130, 9), ("th_stilt_house", 130, 109, 10), ("sc_box_houses", 129, 127, 7), ("th_cottage", 113, 100, 8), ("th_stilt_house", 72, 122, 9), ("sc_lift", 141, 119, 11), ("sc_box_houses", 103, 140, 7)], road_ok=True, nudge=2)
    K.put(L, [("sc_street_lamp", x, y, 5) for x, y in ((103, 126), (115, 126), (88, 117), (121, 116), (90, 138), (131, 136), (104, 104), (105, 148), (78, 128), (137, 125))] + [("sc_soup_cauldron", 107, 127, 4), ("sc_barrel_rack", 119, 117, 4), ("cs_washing_line", 96, 138, 5), ("th_barrel_and_mug", 101, 118, 4), ("sc_crates_small", 122, 135, 3), ("sc_loom", 105, 106, 4), ("cs_washing_line", 122, 106, 5)], road_ok=True, nudge=2)
    # ---- where you come in, and what's by the road
    K.put(L, [("sc_carved_post", 124, 238, 7), ("sc_carved_post", 140, 238, 7), ("sc_street_lamp", 124, 224, 6), ("sc_street_lamp", 116, 190, 6), ("th_giant_cart", 142, 222, 8), ("th_orchid_boulder", 114, 214, 7), ("stv_log_mossy", 138, 212, 4), ("fe_root_bridge_tree", 98, 192, 14), ("sc_brazier", 101, 158, 5), ("sc_brazier", 115, 158, 5)], nudge=5)
    # ---- the Nets: they put a boom out over it, and they wait
    K.put(L, [("sc_lift", 190, 50, 14), ("th_fish_rack", 192, 60, 8), ("th_fish_rack", 190, 70, 8), ("stv_cargo_net", 180, 68, 5), ("sc_crates_small", 188, 46, 4), ("th_winch_house", 174, 72, 11), ("stv_fish_net", 184, 76, 4), ("sc_barrel_rack", 178, 80, 5), ("sc_street_lamp", 180, 58, 6)], road_ok=True, nudge=3)
    # ---- the Rain-Wives' Hall: the posts are still up
    K.put(L, [("sc_carved_post", x, y, 11) for x, y in ((214, 38), (238, 38), (217, 62), (235, 62), (217, 72), (235, 72))] + [("th_stone_face", 246, 47, 10), ("th_stone_hand", 206, 46, 7), ("th_stone_ring", 243, 68, 9), ("stv_lily_pads", 208, 64, 4), ("stv_lily_pads", 246, 60, 5), ("stv_lily_pads", 210, 40, 4), ("stv_moss_curtain", 214, 50, 6), ("sc_brazier", 220, 44, 5), ("sc_brazier", 232, 44, 5)], shore_ok=True, nudge=5)
    # ---- the Dry
    K.put(L, [("sc_hearth", 240, 118, 7), ("sc_long_table", 230, 131, 5), ("sc_loom", 246, 124, 5), ("cs_washing_line", 224, 122, 6), ("cs_washing_line", 246, 133, 6), ("sc_shield_bench", 224, 130, 4), ("sc_barrel_rack", 236, 117, 4)], nudge=3)
    # ---- the Fern Stair
    K.put(L, [("th_worn_statue", 167, 122, 10), ("th_worn_statue", 198, 122, 10), ("stv_tree_fern", 166, 134, 8), ("fe_tree_fern", 200, 140, 8), ("stv_tree_fern", 166, 150, 8), ("fe_tree_fern", 199, 156, 8), ("stv_fern_clump", 174, 130, 3), ("stv_fern_clump", 190, 142, 3), ("stv_fern_clump", 173, 146, 3), ("stv_fern_clump", 192, 128, 3)], nudge=4)
    # ---- Old Drip. You can't see the top. Nobody's ever been able to see the top
    D.on_top(L, "fe_giant_tree", 206, 183, 48)
    K.put(L, [("th_orchid_boulder", 172, 184, 8), ("th_orchid_boulder", 240, 200, 8), ("stv_mushroom_ring", 226, 166, 4), ("sc_street_lamp", 199, 208, 6), ("sc_street_lamp", 216, 206, 6), ("stv_fig_hollow", 164, 200, 9), ("fe_giant_mushrooms", 184, 160, 7), ("fe_giant_mushrooms", 236, 178, 7)], nudge=5)
    # ---- the Shallows
    K.put(L, [("th_stilt_house", 60, 184, 12), ("stv_mangrove", 34, 188, 11), ("stv_mangrove", 80, 208, 11), ("stv_mangrove", 14, 208, 11), ("stv_mangrove", 44, 236, 12), ("stv_lily_pads", 26, 192, 4), ("stv_lily_pads", 42, 210, 5), ("stv_lily_pads", 56, 228, 5), ("stv_lily_pads", 72, 202, 4), ("stv_lily_pads", 20, 228, 4), ("ps_reed_clump", 52, 212, 4), ("ps_reed_clump", 30, 216, 4), ("ps_reed_clump", 70, 234, 4), ("ps_reed_clump", 86, 226, 4), ("fe_nurse_log", 40, 200, 5)], shore_ok=True, nudge=6)
    # ---- the Gutter
    K.put(L, [("cs_valve_wheel", 24, 108, 8), ("sn_scaffold", 38, 120, 8), ("sn_scaffold", 24, 144, 8), ("sn_scaffold", 42, 156, 8), ("th_watermill_b", 48, 178, 14), ("th_tarred_logs", 44, 138, 5), ("sc_barrel_rack", 44, 170, 5)], nudge=5)
    # ---- the Orchid Walk
    K.put(L, [("th_orchid_boulder", x, y, h) for x, y, h in ((60, 30, 9), (86, 28, 8), (106, 30, 9), (72, 46, 8), (92, 50, 8), (120, 32, 7))] + [("stv_bromeliad", x, y, 3) for x, y in ((66, 36), (80, 32), (98, 28), (112, 38), (84, 54), (100, 46), (56, 38))] + [("stv_liana_arch", 96, 40, 7), ("stv_liana_arch", 62, 24, 7), ("stv_ginger_flower", 76, 38, 4), ("stv_ginger_flower", 110, 26, 4)], nudge=5)
    # ---- small falls, off everything
    K.put(L, [("fe_small_falls", x, y, h) for x, y, h in ((30, 40, 8), (52, 74, 8), (76, 98, 9), (68, 62, 7), (258, 100, 8), (10, 120, 8))], nudge=8, shore_ok=True)


_WD = g("tarred_planks", 1.95, .85, (1.06, 1.0, .90))
dress_module(globals(), SPEC, rock_h=4.6, chasm_d=11.0, dark=.52, deep_col=(66, 128, 118), sunk=[(STAIR, -.9), (PLANKS, -.7), (POOLS.grow(4), .6), (GUTTER, -1.2), (HALLFLOOR, -.6)],
             ground=[("skirt", ("feralas/ground/fe_loam_roots.png", 1.22, .75), SKIRT, 4.0, 4.0, False), ("orchid", g("clover", 1.10, 1.0, (1.10, .92, 1.16)), ORCHID, 4.4, 3.0, False), ("glade", g("clover", 1.10, .95), GLADES, 4.0, 3.4, False), ("ferns", ("feralas/ground/fe_swordfern.png", 1.16, .95), FERNS, 4.2, 3.0, False), ("netbank", g("river_stones", .96, .8), NETBANK, 4.2, 1.4, False), ("side", ("feralas/ground/fe_swordfern.png", .96), STAIRSIDE, 4.0, 2.4, False), ("stair", g("block_wall", 1.08, .7), STAIR, 6.4, .3, True), ("dust", g("cracked_clay", 1.24, .8), DUST, 4.6, 1.4, True),
                     ("hall", ("feralas/ground/fe_marble_moss.png", .96, .85), HALLFLOOR, 6.0, .4, True), ("spiral", ("feralas/ground/fe_moss_stones.png", .66), SPIRAL, 7.0, .2, True), ("gutter", g("tarred_planks", 1.4), GUTTER, 7.0, .3, True), ("gwet", ("feralas/ground/fe_sea_mid.png", 1.3, .7), GUTTERWET, 8.0, .3, True), ("plank", _WD, PLANKS, 9.0, .3, True), ("ring", ("worldtree/ground/wt_root_bark.png", .8), RINGS, 9.4, .4, True)],
             floor=[("down", ("feralas/ground/fe_deep_shade.png", .92, 1.0, (.80, 1.10, 1.06)), VOID), ("sky", g("open_sky", 1.10), DEEPEST.grow(-3.0)), ("bark", ("worldtree/ground/wt_root_bark.png", 1.06, .9), ROOTS), ("barktop", ("worldtree/ground/wt_lichen_bark.png", 1.12, .85), ROOTTOP), ("fallw", g("falling_water", .98), S.stroke([(82, 102), (88, 108)], 3.4, .6, seed=300)), ("falle", g("falling_water", .98), S.stroke([(200, 84), (195, 92)], 2.8, .6, seed=301))],
             shades=[(UNDER, (.42, .50, .50), 1.6), (S.ell(206, 184, 30, 22, 0, 2, 302), (.82, .86, .84), 8.0)], glows=[(DEEPEST.grow(-2), (196, 236, 240), 9.0, .46), (S.many([S.ell(x, y, 2, 1.6) for x, y in ((117, 121), (98, 112), (85, 113), (130, 110), (129, 127), (72, 122), (103, 140))]), (255, 184, 96), 5.0, .34), (S.ell(240, 119, 3, 2), (255, 170, 80), 8.0, .5), (HALLFLOOR, (150, 220, 190), 4.0, .10)])
D.K.install(globals(), SPEC, "It's like walking into somebody's mouth. It's hot, and it's green, and it's dripping, and it's so loud that it takes you a minute to work out that the noise is only rain. The leaves are as big as sails. There are trees going up past where you can see, and there's one that you took for a hill. A long way up in front of you, over nothing, there's a row of lit windows. They're swinging a little.", 77011, D.JUNGLE_TREES, D.JUNGLE_CLUTTER, spacing=6, grove_keep=.9)
