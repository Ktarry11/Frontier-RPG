"""
Hand-built The Wandering Wood (216x208), level 10-13, in the Eastern Kingdoms off Tirisfal (docs/wandering_wood_brief.md, 25 Dec 2026).

THE PLACE. It's an old wood that's gone gold, on the shore of a lake. Every autumn it gets up and it walks south, and in the spring it walks back. It does about a mile a night. The people who live in it hold on to the crockery. Six weeks
ago it stopped at the edge of the water, and it hasn't moved since, and it's starting to drop its leaves. There are bays in the shoreline where a root's already gone in.

    The South Road ....... (108,176): the way in from Tirisfal                     Tanglefoot ......... the middle (108,106): the town
    The Near Groves ...... the south-east and south-west (150,140), (66,140)       The East Grove, The West Grove ..... (166,98), (50,98)
    The High Groves ...... the north-east and north-west (142,58), (74,58)         The Front of the Wood ... the north (108,22), out to the Winter Ground

HARD CONTRACTS (world/homebrew_zones.py)
  (108, 200) <-> Eastern Tirisfal   (108, 10) <-> The Winter Ground   (46, 92) <-> The Hollow Log
"""
from tools import wanderwood_kit as D
from tools.wanderwood_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/wandering_wood/baked_leaf"
NAME, REGION = "The Wandering Wood", D.REGION
W, H = 216, 208
WINTER, LOG = "The Winter Ground", "The Hollow Log"
DOORS = {(108, 200): ("Eastern Tirisfal", (108, 192)), (108, 10): (WINTER, (108, 17)), (46, 92): (LOG, (46, 99))}
CAVES = {(108, 10): ("ent_gate_logs", 7, 7), (108, 200): ("ent_gate_logs", 7, 7), (46, 92): ("ent_hollow_tree", 8, 8)}
START = (108, 192)
SHEET = D.autumn()
S = Shapes(W, H, 911)
LEAF = S.poly([(92, 10), (124, 8), (134, 24), (156, 26), (178, 36), (188, 56), (180, 74), (198, 86), (206, 108), (194, 128), (180, 136), (186, 156), (166, 174), (142, 170), (126, 180), (92, 184), (74, 176), (50, 178), (30, 164), (36, 146), (22, 134), (12, 112), (18, 88), (34, 78), (28, 58), (42, 38), (62, 30), (78, 34)], 3.6, True, seed=1)
BAYS = S.many([S.ell(150, 30, 10, 7, 0.4, 1.8, 50), S.ell(20, 100, 6, 9, 0, 1.6, 51), S.ell(196, 112, 8, 6, 0, 1.6, 52), S.ell(38, 168, 9, 6, 0.4, 1.6, 53)]) + S.stroke([(186, 74), (170, 76), (156, 72)], [5, 3, 1.4], 1.0, seed=54) + S.stroke([(130, 182), (134, 168), (130, 158)], [4, 2.4, 1.2], 1.0, seed=55)
STALK = S.stroke([(108, 160), (106, 176), (108, 206)], [9, 8, 9], 0.8, seed=2)
LAND = LEAF + STALK + S.rect(98, -8, 118, 20, 0.6, 3)
LAKE = S.rect(-20, -20, W + 20, H + 20) - LAND + (BAYS - STALK.grow(3))
ROADS = {"mid": ([(108, 198), (107, 176), (98, 156), (102, 134), (108, 106), (116, 82), (106, 58), (112, 36), (108, 14)], 2.4), "ne": ([(110, 66), (128, 72), (146, 62), (164, 46)], 1.8), "nw": ([(98, 96), (82, 80), (72, 58), (54, 48)], 1.8), "e": ([(118, 106), (138, 98), (156, 106), (184, 104)], 1.8), "w": ([(98, 108), (78, 112), (62, 102), (46, 99)], 1.8),
         "se": ([(103, 140), (126, 136), (146, 146), (166, 150)], 1.8), "sw": ([(99, 158), (80, 156), (64, 142), (46, 146)], 1.8)}
YARD = S.ell(108, 104, 17, 14, 0, 1.4, 5)
RED = S.many([S.ell(160, 98, 16, 10, 0, 3.0, 6), S.ell(74, 58, 14, 9, 0, 2.6, 7), S.ell(146, 142, 12, 8, 0, 2.4, 8), S.ell(108, 34, 9, 12, 0, 2.0, 9)])
GOLD = S.many([S.ell(54, 104, 16, 9, 0, 3.0, 10), S.ell(142, 58, 12, 9, 0, 2.6, 11), S.ell(70, 140, 13, 9, 0, 2.4, 12)])
WOODS = S.many([S.ell(128, 50, 7, 5, 0, 1.8, 20), S.ell(88, 48, 7, 5, 0, 1.8, 21), S.ell(150, 84, 9, 5, 0, 2.0, 22), S.ell(160, 110, 10, 4, 0, 1.8, 23), S.ell(66, 88, 8, 5, 0, 1.8, 24), S.ell(60, 114, 10, 4, 0, 1.8, 25), S.ell(130, 128, 7, 4, 0, 1.6, 26), S.ell(86, 130, 7, 4, 0, 1.6, 27),
                S.ell(152, 150, 8, 4, 0, 1.6, 28), S.ell(62, 150, 8, 4, 0, 1.6, 29), S.ell(94, 88, 5, 5, 0, 1.4, 30), S.ell(124, 88, 5, 5, 0, 1.4, 31), S.ell(156, 60, 5, 6, 0, 1.4, 32), S.ell(62, 66, 5, 4, 0, 1.2, 33), S.ell(174, 54, 8, 7, 0, 1.8, 36), S.ell(48, 50, 8, 6, 0, 1.8, 37), S.ell(30, 122, 6, 7, 0, 1.6, 38), S.ell(188, 96, 6, 5, 0, 1.4, 39), S.ell(52, 166, 9, 5, 0, 1.6, 40), S.ell(164, 162, 9, 5, 0, 1.6, 41), S.ell(120, 34, 6, 5, 0, 1.4, 42), S.ell(84, 26, 6, 5, 0, 1.4, 43)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 108, 200, 9, 10), ("ell", 108, 10, 9, 9)], fords=[], thicket=None, chasm=None, water=LAKE, water_deep=2.6, wood=WOODS, clear=YARD.grow(3),
                rock=S.ell(46, 87, 9, 4, 0, 1.0, 34) - S.rect(41, 88, 51, 102, 0.3, 35))
CLEARINGS = [(108, 192, 8, 8), (108, 17, 8, 7), (46, 99, 8, 6), (108, 104, 20, 17)]
BLUEBELL_PATCHES = [(134, 146, 6, 4), (82, 60, 5, 3), (176, 100, 5, 3)]
TRODDEN = [(108, 104, 15, 11)]
LIFT, TINT = (1.05, 1.1), (1.02, 1.0, 0.97)
NPC_POSITIONS = {"wwd_innkeeper": (102, 94), "wwd_shop": (116, 95), "wwd_smith": (120, 108), "wwd_walker": (106, 102), "wwd_crockery": (97, 102), "wwd_cook": (112, 114), "wwd_leaf": (100, 112), "wwd_post": (118, 101), "wwd_old": (94, 108), "wwd_teacher": (110, 90), "wwd_wheel": (122, 114)}
SUBZONES = [("Tanglefoot", 84, 82, 48, 42, None), ("The South Road", 92, 160, 32, 48, None), ("The Front of the Wood", 88, 0, 40, 42, None), ("The High Groves", 30, 38, 156, 40, None), ("The East Grove", 134, 78, 72, 42, None), ("The West Grove", 12, 78, 70, 42, None), ("The Near Groves", 26, 120, 162, 60, None)]
NO_TREES = [(108, 192, 10, 12), (108, 15, 10, 11), (46, 98, 10, 9), (108, 104, 21, 18)]
CHEST_SPOTS = [(146, 66), (70, 50), (176, 92), (38, 108), (158, 144), (54, 132), (116, 30), (92, 72), (128, 140)]


def dress(L):
    # ---- Tanglefoot: everything's on wheels, or it's tied to something
    K.put(L, [("cs_patched_cottage", 100, 92, 8), ("fe_small_cabin", 118, 92, 7), ("fe_cabin", 92, 114, 8), ("bd_cart_shed", 124, 104, 7)], road_ok=True, nudge=5)
    K.put(L, [("ek_farm_cart", 114, 104, 4), ("ek_farm_cart", 96, 98, 4), ("na_rope_cart", 118, 118, 4), ("sn_rope_coil", 104, 98, 3), ("ip_crates", 122, 98, 3), ("ip_barrel_stack", 98, 118, 3), ("tau_cook_fire", 112, 111, 4), ("ek_signpost", 105, 117, 4), ("gs_lantern_post", 101, 106, 5), ("gs_lantern_post", 115, 99, 5), ("cs_wheelbarrow", 90, 104, 3), ("fe_woodpile", 126, 111, 3)], nudge=5)
    # ---- where it's walked: the holes that the roots came out of
    K.put(L, [("fe_dig_mound", 104, 170, 3), ("fe_dig_mound", 112, 182, 3), ("fe_sinking_tree", 100, 164, 5), ("asp_aspen_fallen", 116, 166, 4), ("fe_dig_mound", 102, 190, 3)], nudge=4)
    # ---- the groves
    K.put(L, [("fe_garden_bed", 168, 90, 4), ("fe_garden_bed", 174, 90, 4), ("cs_haystack", 164, 104, 4), ("fe_rail_fence", 170, 108, 4), ("fe_giant_mushrooms", 60, 98, 5), ("fe_shelf_stump", 40, 104, 4), ("asp_aspen_stump", 56, 108, 3), ("fe_nurse_log", 70, 96, 4)], nudge=5)
    K.put(L, [("asp_aspen_stump", 142, 48, 3), ("asp_aspen_stump", 150, 52, 3), ("asp_aspen_fallen", 146, 60, 4), ("fe_woodpile", 138, 62, 3), ("sn_plank_stack", 152, 62, 3), ("asp_beaver_lodge", 64, 52, 5), ("asp_beaver_dam", 72, 66, 4), ("fe_giant_tree_hollow", 84, 56, 9)], nudge=5)
    K.put(L, [("fe_egg_cluster", 154, 136, 3), ("fe_giant_tree", 140, 138, 9), ("ds_unclaimed_tent", 66, 132, 6), ("sn_cook_fire", 72, 134, 3), ("ip_crates", 60, 136, 3), ("fe_nurse_log", 78, 144, 4)], nudge=5)
    # ---- the front of it: as far as it got
    K.put(L, [("fe_root_bridge_tree", 100, 28, 8), ("fe_root_bridge_tree", 118, 30, 8), ("fe_giant_tree", 96, 20, 13), ("fe_giant_tree", 122, 20, 13), ("fe_giant_tree", 168, 118, 11), ("fe_giant_tree", 44, 120, 11), ("fe_giant_tree", 74, 162, 11), ("gs_lantern_post", 113, 20, 5), ("sn_cairn", 102, 18, 3)], nudge=4)


dress_module(globals(), SPEC, rock_h=1.6, dark=0.0,
             ground=[("red", (D.CL + "cl_fallen_leaves.png", 1.1, 1.0, (1.06, 0.98, 0.92)), RED, 5.0, 4.0), ("gold", (D.WT + "wt_gold_leaves.png", 0.95, 0.9, (1.02, 1.0, 0.96)), GOLD, 5.0, 4.0), ("yard", (D.AS + "asp_dirt_path.png", 1.12, 0.85, (1.02, 1.0, 0.95)), YARD, 9.0, 1.6, True)],
             glows=[(S.many([S.ell(101, 107, 1, 1), S.ell(115, 100, 1, 1), S.ell(112, 111, 1, 1), S.ell(113, 21, 1, 1)]), (255, 196, 120), 7.0, 0.3)])
K.install(globals(), SPEC, "There's a wood in front of you, and it's all gone gold, and there's a road going into it. There's another road behind you, as wide as a field, where nothing's growing at all. It takes you a minute. It's where the wood was yesterday. It's where it was all summer.", 9117, D.TREES, D.CLUTTER, spacing=6.0, grove_keep=0.7)
