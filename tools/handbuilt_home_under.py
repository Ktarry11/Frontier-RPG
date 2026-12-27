"""
Hand-built: the World Below the World (240x232), level 37-40, prestige 5 (docs/world_below_brief.md, 27 Dec 2026).

THE PLACE. It's the Barrens, from underneath, and it's night. You're standing on the other side of the same ground, foot to foot with whoever's up there. Every fire that they've lit shines through it, and so the stars are under your feet. The gold road's a
milky way. The oases are windows, with somebody's noon in them. It's the Central Barrens' own map turned over, east for west, so if you know the one then you'll find your way about in the other.

    The Other Crossroads ... the town, under the brightest lights there are (120,115)     The Long Gulf ......... where the sea would be, all down the west (14,120)
    The Five Windows ....... the Forgotten Pools, from below (176,64)                     The Low Herd ......... the Kodo Graveyard (76,92)
    The Great Window ....... the Lushwater Oasis, from below (180,152)                    The Khan's Dark ...... where the Kolkar camps would be, and every star's out (46,72)
    The Broken Window ...... Raider's Rest, from below (62,166)                           The Thornfall ......... Bramblescar and Agama'gor (122,200)
    Dreadmist, Hanging ..... the peak, going the other way (206,26)

HARD CONTRACTS (world/homebrew_zones.py)
  (120, 8) <-> Central Barrens   (182, 178) <-> the Well of Embers   (212, 30) <-> the Deepest Well   (78, 84) <-> the Kodo Road
"""
from tools import under_kit as D
from tools.under_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/under/baked"
NAME, REGION = "The World Below the World", D.REGION
W, H = 240, 232
EMBERS, DEEP, HERD = "The Well of Embers", "The Deepest Well", "The Kodo Road"
HOST = ("Central Barrens", (0, 0))
DOORS = {(120, 8): ("Central Barrens", (120, 17)), (182, 178): (EMBERS, (182, 187)), (212, 30): (DEEP, (205, 34)), (78, 84): (HERD, (78, 92))}
CAVES = {(120, 8): ("ent_un_well", 8, 8), (182, 178): ("ent_un_embers", 9, 9), (212, 30): ("ent_un_deep", 7, 6), (78, 84): ("ent_un_road", 8, 8)}
START = (120, 17)
SHEET = D.under()
S = Shapes(W, H, 2101)


def m(x, y):
    """Where a place in the Central Barrens is on this side: turned over, east for west, and a bit smaller."""
    return 240 - .8 * x, .775 * y


def _line(pts, w, seed, rough=.6):
    return S.stroke([m(*p) for p in pts], w, rough, seed=seed)


def _ell(x, y, rx, ry, turn=0, rough=1.0, seed=1):
    cx, cy = m(x, y)
    return S.ell(cx, cy, rx * .8, ry * .775, -turn, rough, seed)


# the oases: windows, and you go round them
POOLS = [_ell(70, 73, 8.5, 6.5, 0, .8, 2), _ell(92, 81, 8.5, 6.5, 0, .8, 3), _ell(62, 88, 6, 5, 0, .8, 4), _ell(79, 94, 7, 5.6, 0, .8, 5), _ell(100, 98, 6, 4.4, 0, .8, 6)]
GREAT, BROKEN, ISLE = _ell(76, 197, 17, 10, 0, 1.0, 7), _ell(223, 215, 16, 9.6, 0, 1.0, 8), _ell(226, 213, 4.2, 3.2, 0, .6, 9)
WATER = S.many(POOLS) + GREAT + (BROKEN - ISLE)
GLADES = S.many([S.ell(*m(80, 84), 30, 21, 0, 2.0, 10), S.ell(*m(76, 197), 25, 15, 0, 2.0, 11), S.ell(*m(223, 215), 23, 14, 0, 2.0, 12)])
# the sea's a drop, down here
GULF = S.poly([(-20, -20), (2, -20), (34, 10), (31, 30), (34, 50), (30, 74), (33, 100), (27, 122), (32, 146), (26, 170), (30, 188), (22, 204), (10, 214), (12, 252), (-20, 252)], 2.0, 5, seed=13)
PIER = S.stroke([(26, 206), (10, 209)], [2.4, 2.4], .3, seed=14)
HOLE = S.ell(12, 209, 6, 5, 0, .5, 15)
# Dreadmist, going down instead of up, and the ridges
PEAK = S.many([_ell(16, 14, 18, 14, 0, 1.6, 16), _ell(60, 16, 12, 9, 0, 1.4, 17), _ell(22, 40, 14, 14, 0, 1.4, 18), _ell(68, 40, 9, 14, -10, 1.4, 19), _ell(46, 30, 11, 4, 0, 1.0, 20)]) - S.stroke([(212, 29), (205, 35), (203, 42)], [5.0, 4.6, 4.0], .4, seed=21)
RIDGES = S.many([_line(p, w, 30 + i) for i, (p, w) in enumerate((([(198, 18), (206, 36), (212, 56)], [1.2, 3.0, 1.2]), ([(212, 84), (218, 110), (221, 144)], [1.0, 3.4, 1.0]), ([(40, 100), (28, 98)], [2.4, 1.4]), ([(38, 124), (54, 130)], [3.0, 2.2]), ([(14, 122), (18, 142), (12, 156)], [1.0, 2.8, 1.2]), ([(40, 148), (50, 168)], [1.2, 2.4]), ([(102, 56), (118, 62)], [3.4, 1.8]),
                                                               ([(114, 98), (124, 86), (138, 88)], [2.0, 3.0, 1.6]), ([(174, 92), (184, 104)], [2.6, 1.6]), ([(92, 166), (108, 174)], [3.6, 2.0]), ([(52, 212), (76, 215), (96, 210)], [2.6, 3.6, 2.2]), ([(98, 224), (103, 218)], [2.4, 2.0]), ([(14, 238), (34, 256), (56, 280)], [1.2, 3.2, 1.0]), ([(58, 243), (86, 244)], [3.4, 3.0]), ([(106, 253), (122, 262), (140, 270)], [1.0, 2.8, 1.0]),
                                                               ([(168, 268), (184, 260), (196, 252)], [1.0, 2.8, 1.0]), ([(168, 226), (182, 232)], [3.0, 1.8]), ([(228, 172), (244, 182)], [3.2, 1.8]), ([(227, 235), (234, 250), (240, 264)], [1.0, 2.6, 1.0]))) ])
# where something's put its hand over them
OUT = S.poly([(34, 40), (54, 34), (72, 44), (76, 62), (66, 82), (70, 100), (54, 112), (36, 104), (33, 74)], 2.6, 5, seed=60)
OUT_ROAD = S.many([S.ell(*m(238, 78), 9, 6, 0, 1.6, 61), S.ell(*m(196, 104), 5, 4, 0, 1.2, 62), S.ell(*m(154, 252), 6, 4, 0, 1.2, 63)])
# camps: each of them's a knot of light
_CAMPS = [(150, 148, 25, 17), (46, 139, 7, 5), (221, 161, 8, 6), (125, 249, 11, 8), (172, 249, 11, 8), (195, 47, 12, 9), (26, 193, 8, 6), (283, 268, 6, 4), (150, 20, 7, 5), (150, 284, 8, 5), (92, 136, 5, 4), (130, 124, 6, 4), (100, 262, 4, 3), (196, 176, 4, 3), (40, 226, 4, 3), (118, 34, 4, 3), (256, 238, 4, 3)]
CAMPS = S.many([S.ell(*m(x, y), rx, ry, 0, 1.8, 70 + i) for i, (x, y, rx, ry) in enumerate(_CAMPS)])
SPARKS = S.many([S.ell(*m(x, y), r, r * .8, 0, .4, 100 + i) for i, (x, y, r) in enumerate(((60, 120, 1.0), (108, 116, .8), (132, 64, .9), (170, 66, .8), (176, 30, .9), (112, 200, .8), (196, 202, .9), (132, 214, .8), (188, 146, .8), (250, 206, .9), (30, 172, .8), (108, 228, .8), (210, 268, .9), (72, 264, .8), (250, 266, .8), (86, 34, .9), (160, 118, .8), (128, 178, .8), (30, 270, .9), (176, 210, .8)))])
RINGS = S.many([S.ell(x, y, 2.6, 2.1, 0, .3, 140 + i) - S.ell(x, y, 1.3, 1.0, 0, .2, 160 + i) for i, (x, y) in enumerate(((100, 30), (92, 42), (104, 50), (86, 56), (98, 64), (110, 40), (84, 32), (146, 128), (154, 138), (140, 146), (150, 156), (134, 160), (146, 170), (132, 176)))])
TOWN = S.ell(120, 115, 25, 17, 0, 1.4, 180)
ROADS = {"in": ([(120, 5), (121, 34), (124, 52), (116, 74), (118, 96), (120, 113)], 2.2), "south": ([(120, 113), (121, 136), (116, 160), (120, 184), (120, 222)], 2.2), "ratchet": ([(120, 134), (112, 152), (86, 148), (60, 152), (44, 168), (32, 196), (24, 207)], 2.0), "gold": ([(116, 92), (92, 80), (72, 64), (58, 42), (42, 24)], 2.0),
         "west": ([(120, 113), (150, 116), (176, 112), (200, 110)], 1.9), "pools": ([(124, 54), (142, 60), (154, 66)], 1.6), "pools2": ([(136, 102), (152, 84), (160, 78)], 1.5), "peak": ([(200, 110), (212, 78), (206, 52), (204, 36)], 1.7), "great": ([(198, 112), (192, 130), (184, 142)], 1.6), "embers": ([(120, 152), (146, 162), (160, 176), (182, 188)], 1.8),
         "herd": ([(98, 82), (86, 92), (78, 94)], 1.5), "broken": ([(80, 150), (76, 162)], 1.5), "khan": ([(66, 58), (58, 74), (52, 92), (62, 116), (72, 122), (96, 118), (120, 116)], 1.5), "thorn_a": ([(118, 188), (136, 194)], 1.5), "thorn_b": ([(118, 188), (102, 192)], 1.5)}
RIM = (S.poly([(-20, -20), (260, -20), (260, 6), (214, 4), (176, 8), (140, 4), (128, 3), (108, 3), (84, 8), (56, 4), (20, 6), (-20, 4)], 2.4, 5, seed=190) + S.poly([(260, 0), (236, 14), (238, 60), (234, 104), (238, 150), (234, 196), (237, 252), (260, 252)], 2.2, 5, seed=191)
       + S.poly([(8, 252), (14, 222), (50, 227), (90, 224), (112, 229), (130, 229), (150, 224), (196, 227), (260, 224), (260, 252)], 2.2, 5, seed=192))
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 120, 9, 8, 7)], fords=[], thicket=None, chasm=GULF - PIER - HOLE, bridges=None, water=WATER, wood=None, clear=TOWN + OUT, rock=RIM + PEAK + RIDGES)
CLEARINGS = [(120, 17, 7, 6), (182, 187, 6, 5), (205, 34, 6, 5), (78, 92, 6, 5), (120, 115, 22, 14)]
BLUEBELL_PATCHES = [(150, 40, 8, 6), (200, 90, 7, 6), (90, 170, 7, 6)]
TRODDEN = []
LIFT, TINT = (1.0, 1.0), (1.0, 1.0, 1.0)
NPC_POSITIONS = {"wbw_innkeeper": (106, 112), "wbw_shop": (134, 110), "wbw_smith": (136, 120), "wbw_mayor": (122, 108), "wbw_stars": (112, 122), "wbw_troll": (104, 120), "wbw_orc": (128, 124), "wbw_undead": (116, 104), "wbw_tauren": (100, 116), "wbw_runner": (126, 116), "wbw_widow": (114, 116)}
SUBZONES = [("The Other Crossroads", 94, 96, 52, 36, None), ("The Five Windows", 150, 44, 54, 44, None), ("The Great Window", 154, 132, 54, 60, None), ("The Broken Window", 36, 150, 52, 36, None), ("The Low Herd", 68, 78, 26, 24, None), ("The Khan's Dark", 32, 30, 48, 84, None), ("The Thornfall", 92, 180, 58, 36, None), ("Dreadmist, Hanging", 182, 4, 54, 46, None), ("The Long Gulf", 4, 114, 32, 108, None)]
NO_TREES = [(120, 115, 28, 20), (54, 74, 24, 40), (78, 92, 10, 9), (120, 17, 9, 8), (24, 206, 12, 6)]
CHEST_SPOTS = [(228, 60), (226, 210), (50, 218), (150, 20), (40, 122), (214, 140), (92, 210), (168, 104)]
NPCS = {"windows": (156, 70), "herd": (84, 98), "broken": (74, 160), "thorn": (124, 190), "gulf": (32, 192)}
SPOTS = {"cluster": [120, 116], "gold_a": [92, 80], "gold_b": [72, 64], "gold_c": [58, 44], "window": [170, 84], "great": [178, 142], "khan": [50, 72], "thorn_a": [140, 194], "thorn_b": [102, 194], "pier": [24, 207], "peak": [202, 42], "west_camp": [203, 108], "ratchet_light": [16, 209], "square": [120, 120]}


def dress(L):
    # ---- the Other Crossroads: what a town looks like when it's been built to match
    K.put(L, [("un_crossroads_watchtower", 104, 100, 9), ("un_crossroads_watchtower", 136, 100, 9), ("un_tauren_tipi", 100, 110, 8), ("un_kolkar_tent", 140, 114, 8), ("un_quilboar_hut", 110, 100, 7), ("un_tauren_tipi", 130, 102, 8), ("un_caravan_wagon", 138, 126, 6), ("un_caravan_wagon", 102, 126, 6), ("un_signpost", 122, 118, 5), ("un_hitching_trough", 112, 128, 5),
              ("un_tauren_totem", 118, 98, 6), ("un_tauren_totem", 124, 98, 6), ("un_hitching_trough", 134, 130, 5), ("un_kolkar_tent", 96, 120, 7)], road_ok=True, nudge=5)
    # ---- the windows
    K.put(L, [("un_baobab", 188, 56, 11), ("un_dead_tree_vulture", 200, 66, 7), ("un_green_oak", 166, 60, 8), ("un_mossy_boulder", 182, 78, 6), ("un_baobab", 198, 156, 11), ("un_green_oak", 160, 144, 8), ("un_agave_spike", 170, 164, 4), ("un_mossy_boulder", 206, 150, 6), ("un_baobab", 74, 176, 10), ("un_agave_spike", 46, 160, 4), ("un_green_oak", 48, 176, 8), ("un_agave_spike", 158, 58, 4), ("un_golden_grass_tuft", 60, 180, 3)], nudge=5)
    # ---- the Low Herd
    K.put(L, [("un_kodo_skeleton", 90, 88, 8), ("un_kodo_skeleton", 72, 100, 8), ("un_kodo_skull", 86, 80, 4), ("un_kodo_skull", 92, 98, 4), ("un_kodo_skeleton", 88, 104, 7), ("un_dead_tree_vulture", 70, 90, 6)], nudge=5)
    # ---- the Khan's Dark: tents, and nothing lit
    K.put(L, [("un_kolkar_tent", 46, 60, 8), ("un_kolkar_tent", 60, 88, 8), ("un_kolkar_tent", 44, 92, 8), ("un_kodo_tusk_gate", 58, 50, 9), ("un_kolkar_tent", 52, 104, 7), ("un_kodo_skull", 54, 78, 5), ("un_sandstone_spire", 40, 76, 8), ("un_dead_tree_vulture", 66, 72, 6), ("un_raptor_nest", 42, 48, 5)], nudge=5)
    # ---- the Thornfall
    K.put(L, [("un_razorfen_bramble_gate", 134, 186, 8), ("un_quilboar_hut", 142, 200, 7), ("un_quilboar_hut", 148, 192, 7), ("un_razorfen_bramble_gate", 106, 186, 8), ("un_quilboar_hut", 98, 200, 7), ("un_quilboar_hut", 94, 192, 7), ("un_thorn_scrub", 128, 204, 4), ("un_thorn_scrub", 112, 206, 4), ("un_tauren_totem", 144, 186, 5)], nudge=5)
    # ---- Dreadmist, the raptors' ground, and by the roads
    K.put(L, [("un_harpy_eyrie", 198, 44, 6), ("un_harpy_eyrie", 216, 40, 6), ("un_sandstone_arch", 208, 60, 8), ("un_raptor_nest", 98, 38, 5), ("un_raptor_nest", 90, 50, 5), ("un_raptor_nest", 106, 58, 5), ("un_raptor_nest", 142, 152, 5), ("un_raptor_nest", 148, 164, 5), ("un_sandstone_spire", 140, 72, 8), ("un_sandstone_arch", 130, 78, 7), ("un_sandstone_boulders", 152, 100, 6), ("un_kodo_tusk_gate", 206, 104, 9),
              ("un_tauren_totem", 198, 106, 6), ("un_sandstone_boulders", 218, 128, 6), ("un_cactus", 164, 124, 5), ("un_cactus", 60, 136, 5), ("un_cactus", 172, 206, 5), ("un_termite_mound", 160, 210, 6), ("un_termite_mound", 80, 134, 6), ("un_sandstone_boulders", 188, 214, 6), ("un_dead_tree_vulture", 206, 196, 7), ("un_signpost", 116, 178, 5), ("un_signpost", 126, 56, 5), ("un_caravan_wagon", 90, 142, 6), ("un_kodo_skeleton", 60, 210, 7)], nudge=5)


dress_module(globals(), SPEC, rock_h=3.4, dark=0.92, deep_col=(1, 2, 10), floor=[("tops", D.g("dark", 3.0), (RIDGES + PEAK).grow(0.8)), ("rim", D.g("dark", 2.2), RIM.grow(0.8))],
             ground=[("glades", D.TEAL, GLADES, 3.0, 3.0, False), ("camps", D.STARS, CAMPS.grow(3), 2.4, 4.0, True), ("camps_in", D.BLAZE, CAMPS, 4.0, 3.0, True), ("sparks", D.BLAZE, SPARKS, 4.0, 1.4, True), ("rings", D.TALL, RINGS, 3.0, 0.6, False), ("out", D.ASH, OUT, 6.0, 3.0, True), ("out_road", D.ASH, OUT_ROAD, 6.0, 2.0, True), ("pier", ("moonglade/ground/mg_boardwalk.png", 0.8, 0.6, (0.7, 0.85, 1.3)), PIER, 4.0, 0.5, True)],
             glows=[(WATER, (150, 230, 255), 7.0, 0.46), (CAMPS, (255, 160, 70), 8.0, 0.24), (SPARKS, (255, 190, 100), 3.4, 0.42), (HOLE, (255, 180, 90), 5.0, 0.4)])
K.install(globals(), SPEC, "You climb down a well for the best part of an hour, and then you find that you're climbing up. You put your head out. It's night, and it's very quiet, and there isn't a star in the sky. They're all in the ground.", 21011, D.TREES, D.CLUTTER, spacing=8.5, grove_keep=0.6)
