"""
Hand-built The Tallows (224x204), level 37-39 (docs/tallows_brief.md, 25 Dec 2026).

THE PLACE. Three thousand years of candle wax, run down and set. There's one great candle on the hill in the middle that nobody lit, and everything else has come down off it in long soft shoulders, with
valleys in between them. The town's in the lee of one of them. There are warm pools in the west, and a frozen fall of amber in the north-west, as high as a cathedral.

    The Dark Door ...... the way in from the Underdark (206,122)         Wick End ........... the town (150,130)
    The Wickwood ....... trees of tallow, all alight (174,58)            The First Flame .... the great candle on its hill (108,72)
    The Slow Fall ...... the amber falls (50,42)                         The Saucers ........ the warm pools (56,108)
    The Honey Hill ..... the hives (104,164)                             Saucer Lane ........ the road to the Cold Stubs (182,172)

HARD CONTRACTS (world/homebrew_zones.py)
  (216, 122) <-> the Crystalline Underdark   (8, 134) <-> the Long Gutter   (184, 172) <-> the Cold Stubs
"""
from tools import tallows_kit as D
from tools.tallows_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/tallows/baked_tallows"
NAME, REGION = "The Tallows", D.REGION
W, H = 224, 204
UNDERDARK, GUTTER, STUBS = "The Crystalline Underdark", "The Long Gutter", "The Cold Stubs"
DOORS = {(216, 122): (UNDERDARK, (208, 122)), (8, 134): (GUTTER, (16, 134)), (184, 172): (STUBS, (184, 179))}
CAVES = {(216, 122): ("ent_gate_crystal_arch", 7, 6), (8, 134): ("ent_gate_standing_stones", 7, 6), (184, 172): ("ent_root_cave", 8, 7)}
START = (208, 122)
SHEET = D.waxland()
S = Shapes(W, H, 1501)
POOLS = S.many([S.ell(46, 98, 11, 7, 10, 1.4, 1), S.ell(64, 116, 9, 6, -15, 1.4, 2), S.ell(40, 120, 7, 5, 0, 1.2, 3), S.ell(56, 80, 6, 4, 0, 1.2, 4), S.ell(78, 98, 5, 3.4, 0, 1.0, 5)])
WET = POOLS
TOWNSITE = S.poly([(130, 118), (150, 110), (172, 116), (180, 130), (172, 146), (150, 152), (130, 144), (124, 130)], 1.6, 6, seed=6)
SQUARE = S.ell(152, 130, 9, 7, 0, 1.0, 7)
SUMMIT = S.ell(108, 78, 13, 10, 0, 1.4, 8)
AMBER = S.poly([(34, 46), (50, 42), (68, 48), (74, 62), (58, 70), (40, 64)], 1.6, 6, seed=9)
HIVES = S.ell(104, 164, 17, 11, 0, 1.6, 10)
# the shoulders: long arms of wax that came down off the great candle and set
ARMS = S.stroke([(108, 58), (122, 48), (134, 34), (140, 14)], [8, 7, 6, 6], 1.4, seed=11) + S.stroke([(92, 66), (82, 56), (84, 38), (90, 14)], [6, 6, 6, 7], 1.4, seed=12) + S.stroke([(122, 84), (136, 88), (150, 86), (168, 92), (184, 88)], [6, 6, 5, 5, 4], 1.4, seed=13)
ARMS = ARMS + S.stroke([(94, 90), (90, 106), (92, 122), (84, 138), (70, 148), (54, 150)], [6, 5.4, 5, 5, 5, 4], 1.4, seed=14) + S.stroke([(116, 94), (114, 108), (112, 124), (118, 140)], [5, 4.4, 4, 3], 1.2, seed=15)
RIM = S.poly([(-20, -20), (250, -20), (250, 104), (222, 108), (210, 96), (208, 74), (200, 52), (202, 30), (188, 18), (166, 22), (152, 14), (128, 6), (110, 14), (92, 8), (74, 18), (66, 30), (46, 32), (30, 38), (20, 56), (24, 74), (14, 92), (16, 116), (-20, 120)], 3.0, 5, seed=16)
RIM = RIM + S.poly([(-20, 150), (14, 150), (28, 158), (32, 172), (50, 182), (70, 178), (84, 188), (110, 190), (134, 184), (152, 188), (172, 194), (196, 190), (204, 172), (200, 152), (208, 138), (250, 134), (250, 224), (-20, 224)], 3.0, 5, seed=17)
CUTS = S.rect(177, 169, 191, 184, 0.3, 18)
SPURS = S.many([S.ell(186, 106, 7, 4, 0, 1.4, 19), S.ell(150, 168, 7, 4, 10, 1.4, 20), S.ell(34, 142, 6, 4, 0, 1.4, 21), S.ell(152, 62, 6, 5, 0, 1.4, 22), S.ell(76, 164, 6, 5, 0, 1.4, 23)])
ROADS = {"main": ([(222, 122), (204, 123), (188, 126), (172, 130), (152, 131), (130, 132), (122, 148), (104, 150), (88, 152), (70, 160), (48, 160), (30, 148), (18, 136), (2, 134)], 2.4), "wood": ([(162, 122), (178, 108), (192, 88), (184, 70), (172, 58)], 1.6), "flame": ([(142, 120), (132, 106), (124, 98), (108, 88)], 1.7),
         "saucers": ([(48, 160), (44, 144), (52, 132), (54, 108), (50, 88), (52, 62)], 1.5), "hives": ([(104, 150), (104, 164)], 1.3), "lane": ([(162, 142), (170, 158), (184, 178)], 1.5)}
WOODS = S.many([S.ell(168, 46, 11, 8, 0, 2.2, 30), S.ell(186, 62, 8, 9, 0, 2.2, 31), S.ell(162, 72, 8, 6, 0, 2.0, 32), S.ell(120, 24, 6, 6, 0, 1.8, 33), S.ell(200, 160, 5, 6, 0, 1.6, 34), S.ell(134, 172, 7, 5, 0, 1.8, 35), S.ell(26, 104, 5, 7, 0, 1.6, 36), S.ell(72, 80, 5, 5, 0, 1.6, 37), S.ell(196, 108, 5, 4, 0, 1.4, 38), S.ell(140, 98, 6, 3.4, 0, 1.4, 39)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 216, 122, 9, 8), ("ell", 8, 134, 9, 8)], fords=[], thicket=None, chasm=None, water=WET, water_deep=2.2,
                wood=WOODS, clear=TOWNSITE.grow(2) + SUMMIT.grow(1) + AMBER.grow(1) + HIVES, rock=(RIM + ARMS + SPURS) - CUTS)
CLEARINGS = [(208, 122, 9, 7), (16, 134, 9, 7), (184, 180, 7, 5), (152, 130, 22, 14), (108, 84, 11, 7), (54, 58, 12, 8), (104, 164, 13, 8)]
BLUEBELL_PATCHES = [(174, 60, 8, 5), (64, 134, 6, 4), (124, 158, 6, 4), (196, 118, 5, 3)]
TRODDEN = [(152, 130, 18, 10), (108, 86, 7, 4)]
LIFT, TINT = (1.3, 1.28), (1.1, 0.99, 0.82)
IS_TOWN = False
NPC_POSITIONS = {"tal_innkeeper": (146, 124), "tal_shop": (161, 126), "tal_vendor_cora": (156, 134), "tal_smith": (170, 128), "tal_dipper": (133, 130), "tal_priest": (142, 141), "tal_nib": (150, 121), "tal_herbs": (138, 122), "tal_cook": (156, 122), "tal_hide": (166, 138), "tal_school": (150, 143),
                 "tal_fire": (152, 131), "tal_runner": (130, 137), "tal_watch": (143, 130)}
SUBZONES = [("Wick End", 122, 106, 62, 48, None), ("The Dark Door", 186, 106, 38, 34, None), ("The Wickwood", 146, 22, 60, 62, None), ("The First Flame", 90, 54, 40, 50, None), ("The Slow Fall", 24, 32, 62, 42, None), ("The Saucers", 20, 74, 68, 64, None), ("The Honey Hill", 80, 146, 52, 40, None), ("Saucer Lane", 156, 154, 50, 38, None)]
NO_TREES = [(208, 122, 12, 9), (16, 134, 12, 10), (184, 179, 9, 8), (152, 130, 30, 22), (108, 78, 15, 12), (54, 56, 16, 11), (104, 164, 18, 12)]
CHEST_SPOTS = [(196, 74), (112, 20), (74, 40), (34, 90), (60, 170), (130, 176), (198, 182), (134, 62)]


def dress(L):
    # ---- Wick End
    K.put(L, [("kw_inn", 146, 119, 14), ("kw_temple", 141, 138, 11), ("kw_smithy", 172, 124, 10), ("kw_market", 160, 121, 9), ("kw_workshop", 131, 127, 10), ("kw_stump_hut", 170, 136, 8), ("kw_burrow", 153, 148, 7), ("kw_tower", 133, 116, 12), ("kw_stump_hut", 163, 147, 8)], road_ok=True, nudge=4)
    K.put(L, [("kw_candle_lamp", 144, 128, 4), ("kw_candle_lamp", 162, 132, 4), ("kw_candle_lamp", 127, 134, 4), ("kw_candle_lamp", 178, 126, 4), ("kw_wax_well", 154, 127, 3), ("kw_candle_stall", 158, 136, 4), ("kw_candle_rack", 128, 128, 4), ("kw_wax_table", 150, 125, 3), ("kw_coat_line", 168, 141, 4),
              ("kw_candle_crates", 164, 126, 3), ("kw_wax_cart", 176, 132, 4), ("kw_snuffer_stand", 139, 129, 3)], road_ok=True, nudge=5)
    # ---- the First Flame, and the wax that's still coming down off it
    K.put(L, [("kw_great_candle", 108, 80, 18), ("kw_stub_shelf", 98, 86, 4), ("kw_stub_shelf", 118, 86, 4), ("kw_wax_mound", 96, 78, 4), ("kw_wax_mound", 121, 77, 4)], road_ok=True, nudge=3)
    # ---- the Slow Fall
    K.put(L, [("kw_wax_falls", 50, 44, 13), ("kw_wax_falls", 38, 48, 9), ("kw_wax_falls", 64, 47, 9), ("kw_wax_boulder", 44, 60, 4), ("kw_wax_boulder", 68, 58, 4)], nudge=4)
    # ---- the Saucers, the hives, the lane
    K.put(L, [("kw_wax_arch", 62, 100, 7), ("kw_wick_reeds", 38, 106, 3), ("kw_wick_reeds", 70, 110, 3), ("kw_wax_mushrooms", 48, 110, 3), ("kw_wax_boulder", 60, 90, 4), ("kw_wax_hive", 96, 160, 7), ("kw_wax_hive", 114, 158, 6), ("kw_wax_hive", 104, 170, 7), ("kw_wax_mushrooms", 92, 168, 3),
              ("kw_stub_fence", 176, 166, 3), ("kw_stub_fence", 192, 166, 3), ("kw_stub_shelf", 178, 180, 4), ("kw_candle_lamp", 202, 119, 4), ("kw_candle_lamp", 24, 131, 4), ("kw_wax_mound", 76, 156, 4), ("kw_wax_arch", 184, 84, 7)], nudge=5)


dress_module(globals(), SPEC, rock_h=3.2, dark=0.0,
             ground=[("town", D.COBBLE, TOWNSITE, 4.0, 1.8, True), ("square", D.PLANKS, SQUARE, 3.0, 1.0, True), ("summit", D.IVORY, SUMMIT, 2.6, 2.4, True), ("amber", D.HONEY, AMBER, 3.4, 2.4, True), ("hives", D.HONEY, HIVES, 3.4, 2.4, True)],
             glows=[(S.many([S.ell(x, y, 1, 1) for x, y in ((108, 74), (144, 126), (162, 130), (127, 132), (178, 124), (174, 58), (166, 46), (186, 62), (202, 118), (24, 130))]), (255, 196, 110), 9.0, 0.34)])
K.install(globals(), SPEC, "It's warm, and it smells of birthdays. The hills are the color of butter, and they've got folds in them, like a cloth that somebody's dropped. There's a light on the top of the tallest one that you could see from anywhere. There are other lights too, small ones, going along the road, and they stop when they meet each other, and they bob.", 15011, D.TREES, D.CLUTTER, spacing=5.6, grove_keep=0.75)
