"""
Hand-built: the Colorless Country (224x208), level 43-46, prestige 1 (docs/colorless_country_brief.md, 26 Dec 2026).

THE PLACE. A wide bowl of grey hills with three rings of standing stones in it, and inside each ring everything's the one color, blazing. A thin stream leaks out of each ring between two of the stones and runs down to
the bottom of the bowl, red and yellow and blue, and the three of them meet at the Vat House's back door.

    Motley ............. the town, in the south (112,170)                 The Pale Wood ...... grey trees, thick, in the west (32,126)
    The Madder Ring .... red, in the north-west (44,54)                   The Chalk Downs .... white hills, in the south-east (182,176)
    The Weld Ring ...... yellow, in the north-east (178,46)               The Blank .......... white, and nothing on it, in the north (112,24)
    The Woad Ring ...... blue, in the east (190,118)                      The Run ............ the bottom of the bowl (112,100)

HARD CONTRACTS (world/homebrew_zones.py)
  (112, 203) <-> The Twin Colossals   (112, 78) <-> the Vat House   (204, 190) <-> the Hare Warren   (12, 90) <-> the Ochre Pit
"""
from tools import colorless_kit as D
from tools.colorless_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/colorless/baked"
NAME, REGION = "The Colorless Country", D.REGION
W, H = 224, 208
VATS, WARREN, OCHRE = "The Vat House", "The Hare Warren", "The Ochre Pit"
HOST = ("The Twin Colossals", (0, 0))
DOORS = {(112, 203): ("The Twin Colossals", (112, 195)), (112, 78): (VATS, (112, 85)), (204, 190): (WARREN, (197, 188)), (12, 90): (OCHRE, (19, 92))}
CAVES = {(112, 203): ("ent_cc_arch", 8, 8), (112, 78): ("ent_cc_vat_house", 13, 11), (204, 190): ("ent_cc_warren", 7, 6), (12, 90): ("ent_cc_pit", 7, 6)}
START = (112, 195)
SHEET = D.country()
S = Shapes(W, H, 1601)
RED = S.ell(44, 54, 21, 17, 0, 1.6, 2)
YELLOW = S.ell(178, 46, 22, 16, 10, 1.6, 3)
BLUE = S.ell(190, 118, 17, 21, 0, 1.6, 4)
RED_IN, YELLOW_IN, BLUE_IN = S.ell(42, 52, 12, 9, 0, 2.2, 5), S.ell(180, 44, 13, 8, 0, 2.2, 6), S.ell(192, 116, 9, 12, 0, 2.2, 7)
RUN = S.ell(112, 102, 26, 17, 0, 2.2, 8)
POOL = S.ell(112, 104, 9, 5, 0, 1.0, 9)
RED_RUN = S.stroke([(58, 64), (66, 74), (78, 78), (86, 88), (98, 94), (106, 103)], [1.6, 1.8, 1.6, 2.0, 2.0, 2.6], 0.6, seed=10)
YELLOW_RUN = S.stroke([(164, 56), (154, 66), (144, 70), (136, 82), (126, 90), (117, 102)], [1.6, 1.8, 1.6, 2.0, 2.0, 2.6], 0.6, seed=11)
BLUE_RUN = S.stroke([(176, 124), (164, 122), (154, 114), (142, 114), (130, 108), (117, 106)], [1.6, 1.8, 1.6, 2.0, 2.0, 2.6], 0.6, seed=12)
TOWN = S.ell(112, 168, 25, 15, 0, 1.6, 13)
SQUARE = S.ell(112, 168, 10, 6, 0, 0.8, 14)
DOWNS = S.poly([(150, 162), (166, 152), (188, 152), (208, 160), (216, 178), (206, 196), (184, 200), (162, 192), (148, 180)], 3.0, 5, seed=15)
WHITE = S.poly([(76, 16), (94, 8), (116, 12), (138, 6), (152, 20), (144, 36), (126, 44), (104, 40), (86, 42), (72, 30)], 3.6, 5, seed=16)
WET = POOL
ROADS = {"in": ([(112, 207), (112, 180)], 2.4), "north": ([(112, 158), (110, 140), (112, 122)], 2.2), "west": ([(92, 166), (72, 156), (54, 142), (42, 124), (34, 104), (38, 84), (44, 70)], 2.0), "pit": ([(34, 100), (22, 94)], 1.4),
         "top": ([(58, 44), (76, 38), (98, 32), (124, 30), (146, 34), (160, 40)], 1.8), "east": ([(190, 60), (194, 78), (190, 98)], 2.0), "down": ([(186, 138), (184, 152), (180, 170), (162, 176), (136, 172)], 2.0), "warren": ([(180, 172), (196, 186)], 1.4),
         "cross": ([(54, 142), (74, 128), (92, 114)], 1.7), "cross2": ([(132, 112), (150, 128), (172, 140), (184, 146)], 1.7), "up": ([(112, 88), (110, 62), (112, 38)], 1.7)}
WOODS = S.many([S.ell(22, 118, 11, 9, 0, 2.2, 20), S.ell(46, 110, 7, 6, 0, 2.0, 21), S.ell(24, 142, 12, 8, 10, 2.2, 22), S.ell(60, 128, 6, 6, 0, 2.0, 23), S.ell(42, 160, 11, 7, 0, 2.2, 24), S.ell(70, 176, 9, 6, 0, 2.0, 25), S.ell(18, 166, 9, 8, 0, 2.0, 26),
                S.ell(84, 62, 9, 5, 0, 1.8, 27), S.ell(140, 52, 7, 6, 0, 1.8, 28), S.ell(150, 94, 9, 6, 0, 1.8, 29), S.ell(152, 142, 6, 5, 0, 1.6, 30), S.ell(206, 80, 7, 8, 0, 1.8, 31), S.ell(82, 142, 7, 5, 0, 1.6, 32), S.ell(16, 66, 6, 8, 0, 1.6, 33)])
RIM = S.poly([(-20, -20), (24, -20), (30, 14), (14, 34), (6, 56), (-20, 60)], 3.0, 5, seed=34) + S.poly([(196, -20), (200, 14), (214, 30), (246, 40), (246, -20)], 3.0, 5, seed=35) + S.poly([(-20, 180), (16, 184), (40, 180), (66, 192), (96, 198), (98, 230), (-20, 230)], 3.0, 5, seed=36) + S.poly([(126, 230), (128, 199), (150, 200), (176, 206), (246, 206), (246, 230)], 2.6, 5, seed=37) + S.poly([(214, 92), (220, 120), (214, 146), (246, 150), (246, 90)], 2.4, 5, seed=38)
TORS = S.many([S.ell(92, 78, 6, 4, 20, 1.2, 39), S.ell(136, 128, 5, 4, 0, 1.2, 40), S.ell(68, 98, 6, 5, 0, 1.4, 41), S.ell(156, 78, 5, 4, 0, 1.2, 42), S.ell(94, 48, 5, 3, 0, 1.0, 43)])
DRIFTS = S.many([S.ell(60, 30, 8, 5, 0, 2.2, 44), S.ell(162, 20, 7, 4, 0, 2.0, 45), S.ell(76, 110, 8, 5, 20, 2.2, 46), S.ell(130, 150, 8, 4, 0, 2.0, 47), S.ell(96, 184, 7, 4, 0, 2.0, 48), S.ell(206, 62, 6, 7, 0, 2.0, 49), S.ell(30, 88, 7, 5, 0, 2.0, 50), S.ell(142, 184, 7, 5, 0, 2.0, 51)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 112, 200, 9, 9)], fords=[], thicket=None, chasm=None, water=WET, water_deep=2.4,
                wood=WOODS, clear=TOWN.grow(1) + RED.grow(1) + YELLOW.grow(1) + BLUE.grow(1) + RUN + WHITE + DOWNS, rock=RIM + TORS)
CLEARINGS = [(112, 195, 8, 7), (112, 88, 8, 5), (197, 188, 6, 5), (19, 92, 6, 5), (112, 168, 23, 13), (44, 54, 14, 11), (178, 46, 15, 10), (190, 118, 11, 14)]
BLUEBELL_PATCHES = [(128, 142, 8, 5), (66, 146, 6, 4), (150, 160, 6, 4)]
TRODDEN = [(112, 172, 14, 6)]
LIFT, TINT = (1.18, 1.18), (1.0, 1.0, 1.0)
NPC_POSITIONS = {"clr_innkeeper": (98, 166), "clr_shop": (124, 164), "clr_smith": (130, 172), "clr_mayor": (112, 162), "clr_daughter": (92, 174), "clr_painter": (118, 176), "clr_troll": (104, 178), "clr_undead": (134, 164), "clr_child": (106, 170), "clr_bees": (88, 166), "clr_tailor": (122, 180)}
SUBZONES = [("Motley", 84, 152, 58, 44, None), ("The Madder Ring", 20, 34, 48, 42, None), ("The Weld Ring", 154, 28, 48, 38, None), ("The Woad Ring", 170, 94, 42, 48, None), ("The Pale Wood", 6, 100, 66, 74, None), ("The Chalk Downs", 146, 148, 74, 54, None), ("The Blank", 70, 6, 84, 40, None), ("The Run", 82, 70, 60, 52, None)]
NO_TREES = [(112, 168, 28, 17), (44, 54, 24, 20), (178, 46, 25, 19), (190, 118, 20, 24), (112, 100, 28, 24), (112, 24, 42, 20), (182, 176, 36, 25), (112, 198, 9, 12), (19, 92, 9, 7), (197, 188, 8, 7)]
CHEST_SPOTS = [(24, 160), (12, 120), (76, 22), (150, 12), (204, 96), (210, 170), (66, 88), (150, 104)]
#: people who aren't in the town, and the places that quests send you to (tools/colorless_data.py, tools/colorless_quests.py)
NPCS = {"madder": (52, 60), "weld": (170, 54), "woad": (180, 128), "wood": (56, 146), "downs": (168, 170)}
SPOTS = {"red_gap": [62, 68], "yellow_gap": [160, 60], "blue_gap": [172, 124], "blank": [112, 24], "pool": [124, 108], "stream_red": [76, 78], "door_a": [94, 166], "door_b": [130, 168], "door_c": [116, 182], "stream_yellow": [144, 72], "stream_blue": [152, 116], "wall": [112, 156], "down_top": [184, 164]}


def _ring(stem, cx, cy, rx, ry, n, h, turn=0.0, gap=None):
    import math
    out = []
    for i in range(n):
        a = math.tau * i / n + turn
        x, y = round(cx + rx * math.cos(a)), round(cy + ry * math.sin(a))
        if gap and math.hypot(x - gap[0], y - gap[1]) < 5:
            continue                                     # where it's leaking out
        out.append((stem, x, y, h))
    return out


def dress(L):
    # ---- the three rings, each with a gap in it on the downhill side
    K.put(L, _ring("cc_moonstone", 44, 54, 21, 16, 12, 6, 0.2, SPOTS["red_gap"]) + [("cr_ring", 42, 46, 8), ("cr_oak", 30, 50, 10), ("cr_blossom_tree", 54, 46, 8), ("cr_blossom_tree", 34, 62, 8), ("cr_lupins", 48, 56, 3), ("cr_lupins", 38, 56, 3), ("cr_hedge", 50, 66, 3), ("cr_fern", 28, 58, 3), ("cr_fern", 58, 54, 3), ("cr_vat", 44, 64, 5)], nudge=4)
    K.put(L, _ring("cc_moonstone", 178, 46, 22, 15, 12, 6, 0.2, SPOTS["yellow_gap"]) + [("cy_ring", 180, 38, 8), ("cy_great_tree", 192, 44, 11), ("cy_birch", 166, 42, 9), ("cy_wheat", 176, 48, 3), ("cy_wheat", 182, 50, 3), ("cy_wheat", 188, 52, 3), ("cy_lupins", 172, 40, 3), ("cy_flowers", 184, 56, 3), ("cy_flowers", 168, 50, 3), ("cy_vat", 176, 58, 5), ("cs_shrine_hive", 194, 54, 5)], nudge=4)
    K.put(L, _ring("cc_moonstone", 190, 118, 16, 20, 12, 6, 0.2, SPOTS["blue_gap"]) + [("cb_ring", 192, 108, 8), ("cb_violet_tree", 200, 122, 10), ("cb_willow", 184, 106, 9), ("cb_willow", 192, 132, 9), ("cb_lupins", 188, 116, 3), ("cb_lupins", 196, 114, 3), ("cb_hedge", 182, 118, 3), ("cb_reeds", 188, 126, 4), ("cb_vat", 180, 112, 5)], nudge=4)
    # ---- Motley: everybody's brought something with a color in it, and put it on a wall
    K.put(L, [("cs_tailor_shop", 96, 158, 11), ("cs_refugee_longhouse", 130, 158, 11), ("cs_silk_stall", 140, 174, 6), ("cs_washing_line", 112, 154, 5), ("cs_washing_line", 122, 186, 5), ("cs_flower_box", 104, 160, 3), ("cs_fruit_stall", 84, 172, 5), ("cs_tea_kiosk", 138, 168, 5), ("cs_marble_planter", 104, 174, 3), ("cs_marble_planter", 120, 170, 3), ("cs_tiered_fountain", 112, 168, 6),
              ("cs_banner_pole", 106, 184, 6), ("cs_open_hands_banner", 118, 184, 6), ("cs_hanging_garden", 90, 160, 5), ("cs_fruit_baskets", 88, 178, 3), ("cs_mismatched_chairs", 98, 180, 5), ("cs_trunk_stack", 136, 178, 4), ("cs_notetaking_desk", 118, 172, 4), ("mg_gold_flowers", 94, 186, 3), ("mg_blossom_tree", 140, 158, 8), ("cs_great_tree", 82, 160, 10)], road_ok=True, nudge=5)
    # ---- the Pale Wood
    K.put(L, [("cc_cottage_ruin", 50, 150, 6), ("cc_overturned_cart", 44, 132, 4), ("cc_mossy_log", 34, 114, 3), ("cc_mossy_log", 30, 134, 3), ("cc_bird_nest", 52, 122, 4), ("cc_bramble", 26, 128, 4), ("cc_bramble", 38, 148, 4), ("cc_elven_pillar", 30, 104, 6)], nudge=5)
    # ---- the Chalk Downs
    K.put(L, [("cc_haystack", 160, 164, 4), ("cc_haystack", 172, 160, 4), ("cc_hay_cart", 166, 166, 4), ("cc_scarecrow", 176, 180, 5), ("cc_sky_wheat", 170, 184, 3), ("cc_sky_wheat", 176, 186, 3), ("cc_wheat_stook", 182, 186, 3), ("cc_farm_wall", 156, 172, 3), ("cc_farm_gate", 152, 174, 4), ("cc_split_outcrop", 206, 176, 5), ("cc_waymarker", 186, 160, 5), ("cc_sapling", 198, 166, 6)], nudge=5)
    # ---- the Blank: one arch, and there's nothing on the other side of it either
    K.put(L, [("cc_flower_arch", 112, 20, 8), ("cc_empty_basin", 98, 24, 4), ("cc_silver_birch", 134, 18, 9), ("cc_waymarker", 104, 36, 5)], nudge=3)
    # ---- the Run: where it all goes
    K.put(L, [("cr_vat", 96, 92, 5), ("cy_vat", 128, 90, 5), ("cb_vat", 130, 110, 5), ("cc_washing_line", 96, 106, 5), ("cc_washing_line", 124, 116, 5), ("cc_tiered_fountain", 100, 114, 6), ("cc_scorched_tree", 86, 100, 9), ("cc_scorched_tree", 138, 98, 9)], nudge=4)
    # ---- on the roads
    K.put(L, [("cc_waymarker", 108, 144, 5), ("cc_reed_bed", 98, 100, 3), ("cc_shore_boulders", 66, 84, 4), ("cc_rock_outcrop", 160, 88, 4), ("cc_rock_outcrop", 74, 48, 4), ("cc_hay_cart", 140, 146, 4), ("cc_farm_wall", 88, 150, 3)], nudge=5)


dress_module(globals(), SPEC, rock_h=4.0, dark=0.0,
             ground=[("white", D.BLANK, WHITE, 3.0, 2.8, True), ("downs", D.CHALK, DOWNS, 3.0, 2.8, True), ("drifts", D.CHALK, DRIFTS, 3.0, 2.6, True), ("basin", D.BASIN, RUN, 3.0, 2.6, True),
                     ("red", D.MADDER, RED, 4.0, 1.2, True), ("poppies", D.POPPIES, RED_IN, 7.0, 2.4, True), ("yellow", D.WELD, YELLOW, 4.0, 1.2, True), ("buttercups", D.BUTTERCUPS, YELLOW_IN, 7.0, 2.4, True), ("blue", D.WOAD, BLUE, 4.0, 1.2, True), ("heather", D.HEATHER, BLUE_IN, 7.0, 2.4, True),
                     ("red_run", D.STREAM["red"], RED_RUN, 5.0, 0.7, True), ("yellow_run", D.STREAM["yellow"], YELLOW_RUN, 5.0, 0.7, True), ("blue_run", D.STREAM["blue"], BLUE_RUN, 5.0, 0.7, True),
                     ("town", D.FLAGS, TOWN, 4.0, 1.8, True), ("square", D.RUGS, SQUARE, 6.0, 0.8, True)],
             glows=[(RED_RUN + RED_IN, (255, 70, 60), 4.0, 0.16), (YELLOW_RUN + YELLOW_IN, (255, 220, 70), 4.0, 0.16), (BLUE_RUN + BLUE_IN, (70, 130, 255), 4.0, 0.18), (SQUARE, (255, 214, 150), 6.0, 0.2)])
K.install(globals(), SPEC, "It's as if somebody had drawn it in pencil. The grass is grey, and the trees are, and so's the sky. Your own hands look much too bright. A long way off there's a ring of tall stones on a hill, and everything inside it is red.", 16011, D.TREES, D.CLUTTER, spacing=5.8, grove_keep=0.8)
