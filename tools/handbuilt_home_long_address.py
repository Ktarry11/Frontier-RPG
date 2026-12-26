"""
Hand-built The Long Address (224x168), level 26-29, over the edge from the Undelivered (docs/undelivered_brief.md, 24 Dec 2026).

THE PLACE. High chalk down, all of it, with white cliffs under the edge, oak hangers and a windmill. Somebody's cut long lines in the turf down to the chalk, the way people cut
horses and giants, and the grass has had most of them back. You'd have to be a bird to see that it's handwriting. There's a great old court of blue tile up in the corner with
steps to it, a double ring of bank and ditch beside that, and a black tarn at the bottom of the hill.

    The Address ............. the middle (112,92): what's left of it
    The Stamp ............... the blue court (190,34): the Dead Letter Office
    The Cancelled Ground .... next to it (140,44): the old double ring
    The Sender's Corner ..... the north-west (44,36): a cottage with nobody in it
    The Blot ................ the black tarn (36,134): the Inkwell
    The Lower Edge .......... the south-east (170,132): birches, and the road to Arathi

HARD CONTRACTS (world/homebrew_zones.py)
  (4, 84) <-> The Undelivered (112,144)      (220, 92) <-> Arathi West      (190, 28) <-> The Dead Letter Office      (30, 128) <-> The Inkwell
"""
from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/undelivered/baked_front"
NAME = "The Long Address"
REGION = "The Eastern Kingdoms - The Undelivered"
W, H = 224, 168
BACK, ARATHI, OFFICE, INKWELL = "The Undelivered", "Arathi West", "The Dead Letter Office", "The Inkwell"
DOORS = {(4, 84): (BACK, (10, 85)), (220, 92): (ARATHI, (214, 93)), (190, 28): (OFFICE, (190, 35)), (30, 128): (INKWELL, (30, 135))}
CAVES = {(4, 84): ("ent_gate_tollgate", 8, 8), (220, 92): ("ent_gate_tollgate", 8, 8), (190, 28): ("caverns/props/cv_burn_toll_gate", 11, 10), (30, 128): ("ent_sinkhole_stairs", 8, 7)}
START = (10, 85)
_C, _D, _P, _S, _M = "caelora/ground/", "deadwind/ground/", "plaguelands/ground/", "sky/ground/", "mulgore/ground/"
_F, _MGG = "feralas/ground/", "moonglade/ground/"
CREAM = (1.06, 0.99, 0.84)
SHEET = K.sheet(
    forest_floor=(_F + "fe_highland_meadow.png", 1.36, 0.55, (0.98, 1.02, 0.94)), forest_grass=(_F + "fe_lush_grass.png", 1.7, 0.5, (1.0, 1.02, 0.9)), fern_floor=(_F + "fe_marsh_grass.png", 1.4, 0.5, (1.02, 1.0, 0.92)),
    root_earth=(_MGG + "mg_clover.png", 1.3, 0.35, (1.12, 1.0, 0.8)), needle_mulch=(_F + "fe_leaf_litter.png", 0.96, 0.5, (0.94, 1.0, 0.86)), bluebell=(_F + "fe_highland_meadow.png", 1.0, 0.7, (0.9, 0.94, 1.12)),
    road_centre=(_P + "pl_dirt_road.png", 1.2, 0.7, (1.1, 1.0, 0.86)), road_edge=(_P + "pl_dirt_road.png", 1.0, 0.5, (1.0, 1.0, 0.82)),
    lake_shallow=(_D + "dw_black_pond.png", 1.3, 0.6, (0.7, 0.78, 1.2)), lake_deep=(_D + "dw_black_pond.png", 0.95, 0.6, (0.7, 0.76, 1.2)), stream_bed=_D + "dw_black_pond.png",
    beach=(_F + "fe_river_mud.png", 0.86, 0.7, (0.86, 0.9, 1.08)), wet_sand=(_F + "fe_river_mud.png", 0.62, 0.7, (0.8, 0.88, 1.12)), rocky_ground=(_S + "sk_white_stone.png", 1.0, 0.5, (1.0, 0.99, 0.94)),
    cliff_a=(_S + "sk_white_stone.png", 1.3, 0.6, (1.0, 0.99, 0.95)), cliff_b=(_S + "sk_white_stone.png", 1.2, 0.6, (1.0, 0.99, 0.95)), satyr_earth=(_F + "fe_leaf_litter.png", 0.9, 0.5, (0.94, 1.0, 0.86)))
S = Shapes(W, H, 613)
DOWN = S.poly([(14, 60), (26, 36), (22, 22), (48, 16), (76, 24), (100, 14), (132, 19), (156, 13), (186, 10), (211, 16), (214, 44), (204, 66), (212, 84), (213, 104), (202, 122), (211, 144), (186, 155), (156, 148), (128, 157), (96, 150), (70, 157), (40, 154), (12, 156), (16, 126), (24, 108), (13, 96)], 3.4, seed=1) \
    + S.rect(-8, 78, 26, 93, 0.3, 2) + S.rect(200, 86, 232, 101, 0.3, 3) + S.ell(30, 130, 10, 9, 0, 1.0, 4)
#: a cliff or two standing out in it, with the down going round them
STACKS = S.many([S.poly([(88, 34), (104, 38), (120, 36), (118, 43), (100, 46), (86, 42)], 1.6, seed=5), S.poly([(192, 104), (206, 108), (200, 115), (186, 112)], 1.4, seed=6), S.poly([(76, 134), (94, 132), (98, 140), (82, 142)], 1.4, seed=7), S.poly([(24, 60), (40, 62), (44, 70), (28, 70)], 1.4, seed=8)])
#: the court: blue tile, and the weather's had the edges of it
STAMP = S.poly([(170, 20), (186, 16), (208, 18), (210, 34), (207, 50), (192, 54), (174, 52), (168, 38)], 1.8, seed=30) + S.ell(172, 57, 3, 2, 0, 0.6, 31) + S.ell(164, 28, 2.4, 2, 0, 0.6, 32)
#: a double ring, as old as anything on the down, with a way in on the south-west
FRANK = S.ring(142, 46, 15, 1.1, 0.7, 33, 0.86) + S.ring(142, 46, 10.5, 0.8, 0.6, 34, 0.86) - S.ell(130, 56, 7, 6, 0, 0.6, 35) - S.ell(154, 40, 4, 4, 0, 0.6, 36)


def _hand(x0, x1, y0, y1, amp, seed, gone):
    """A line of somebody's handwriting, going along the slope. `gone`: where the turf's grown back over it."""
    import math
    import random
    r = random.Random(seed)
    pts, x, k = [], x0, 0
    while x < x1:
        f = (x - x0) / (x1 - x0)
        pts.append((x, y0 + (y1 - y0) * f + math.sin(f * math.pi) * 3 + math.sin(k * 1.15) * amp * r.uniform(0.5, 1.2)))
        x, k = x + 2.4, k + 1
    return S.stroke(pts, 0.95, 0.35, seed=seed) - S.many([S.ell(gx, y0 + (y1 - y0) * (gx - x0) / (x1 - x0) + 2, w, 8, 0, 1.0, seed + 40 + i) for i, (gx, w) in enumerate(gone)])


ADDRESS = S.many([_hand(74, 116, 80, 74, 2.8, 61, [(92, 3)]), _hand(126, 162, 74, 79, 2.6, 62, [(150, 3)]), _hand(66, 104, 104, 98, 2.6, 63, [(82, 3)]), _hand(122, 160, 101, 108, 2.8, 65, [(138, 3)]), _hand(98, 128, 120, 117, 2.4, 66, [(112, 3)])])
BLOT = S.poly([(20, 146), (24, 138), (36, 137), (42, 141), (52, 138), (57, 144), (50, 150), (36, 151), (24, 152)], 1.6, seed=70) + S.ell(22, 122, 2.6, 2.0, 0, 0.6, 75) + S.ell(62, 134, 2.6, 1.8, 20, 0.6, 74)
STAIN = S.many([S.ell(38, 143, 25, 13, 0, 4.0, 76), S.ell(60, 136, 8, 5, 0, 2.0, 77), S.ell(24, 124, 7, 6, 0, 2.0, 78)])
LINES = ADDRESS + FRANK
#: heather over the high down, and poppies and the rest of it lower
HEATH = S.many([S.ell(100, 58, 22, 7, 0, 3.0, 80), S.ell(182, 124, 16, 8, 0, 2.8, 81), S.ell(56, 74, 12, 7, 0, 2.4, 82), S.ell(150, 66, 14, 5, 0, 2.2, 83), S.ell(24, 46, 9, 6, 0, 2.0, 84), S.ell(110, 146, 18, 6, 0, 2.4, 85)])
FLOWERS = S.many([S.ell(136, 132, 20, 7, 0, 2.6, 86), S.ell(88, 118, 14, 6, 0, 2.4, 87), S.ell(196, 76, 9, 6, 0, 2.0, 88), S.ell(66, 36, 12, 6, 0, 2.2, 89)])
ROCK = (S.rect(-20, -20, 250, 190) - DOWN) + STACKS
ROADS = {"main": ([(-2, 85), (24, 87), (52, 92), (84, 88), (112, 91), (142, 88), (172, 92), (226, 93)], 2.6), "stamp": ([(172, 90), (182, 74), (188, 60), (190, 36)], 2.2), "blot": ([(44, 88), (44, 108), (38, 122), (32, 134)], 2.2),
         "corner": ([(36, 86), (40, 66), (46, 48)], 1.8)}
#: hangers of oak along the foot of the cliffs, and copses out on the down
WOODS = S.many([S.stroke([(18, 58), (24, 68), (20, 76)], 5, 2.0, seed=90), S.stroke([(74, 18), (96, 24), (112, 18)], 6, 2.5, seed=91), S.stroke([(74, 150), (104, 148), (132, 152), (150, 147)], 6.5, 3.0, seed=92), S.stroke([(176, 152), (202, 146), (208, 122)], 6.5, 2.5, seed=93),
                S.ell(204, 72, 9, 7, 0, 2.0, 94), S.ell(96, 56, 7, 5, 0, 1.6, 95), S.ell(178, 118, 8, 6, 0, 1.6, 96), S.ell(68, 66, 6, 4, 0, 1.4, 97), S.ell(16, 106, 6, 7, 0, 1.4, 98)])
KEEP_CLEAR = ADDRESS.grow(3) + FRANK.grow(2) + STAMP.grow(3) + STAIN.grow(2)
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 2, "south": 2}, gaps=[("ell", 4, 84, 9, 9), ("ell", 220, 92, 9, 9), ("ell", 190, 29, 8, 7), ("ell", 30, 129, 7, 7)], fords=[],
                thicket=None, rock=ROCK, water=BLOT, water_deep=2.0, wood=WOODS, clear=KEEP_CLEAR)
CLEARINGS = [(10, 85, 10, 8), (214, 93, 10, 8), (190, 36, 12, 10), (46, 44, 9, 7)]
TRODDEN = [(46, 46, 6, 4)]
LIFT, TINT = (1.06, 1.2), (1.0, 0.99, 0.96)
#: tools/undelivered_data.py ELSEWHERE stands them here
NPC_POSITIONS = {"un_hand": (100, 108), "un_blotter": (54, 128), "un_doorman": (182, 42)}
SUBZONES = [
    ("The Stamp", 164, 14, 50, 44, None), ("The Cancelled Ground", 108, 14, 56, 50, None), ("The Sender's Corner", 12, 14, 70, 48, None), ("The Blot", 12, 112, 52, 46, None), ("The Address", 56, 64, 112, 62, None), ("The Lower Edge", 64, 126, 150, 32, None),
]
NO_TREES = [(110, 78, 54, 6), (113, 98, 56, 6), (116, 118, 50, 6), (134, 50, 24, 10), (36, 30, 24, 9), (10, 85, 12, 9), (214, 93, 12, 9), (190, 34, 16, 14), (46, 44, 11, 9)]
CHEST_SPOTS = [(20, 50), (94, 22), (206, 60), (200, 146), (120, 146), (76, 150), (18, 108)]
_MG, _AZ, _ASP = K.K.T + "moonglade/props/", K.K.T + "azshara/props/", K.K.T + "aspen/props/"
_SK = K.K.T + "sky/props/"
#: oak, crab-apple and hawthorn, with a few birches, and heather under them
TREES = {"big": [(_SK + "sk_fruit_tree.png", 11), (_MG + "mg_ancient_oak.png", 12)], "mid": [(_MG + "mg_blossom_tree.png", 8), (_SK + "sk_fruit_tree.png", 9), (_MG + "mg_silver_birch.png", 9)], "small": [(_ASP + "asp_wildflowers.png", 3), (_MG + "mg_berry_bush.png", 3)],
         "woods": [(_SK + "sk_fruit_tree.png", 10), (_MG + "mg_ancient_oak.png", 11), (_MG + "mg_blossom_tree.png", 8)]}
CLUTTER = [(0.020, 14, "asp_wildflowers", 3, _ASP), (0.016, 17, "asp_grass_tussock", 3, _ASP), (0.007, 24, "asp_boulder", 3, _ASP), (0.012, 19, "sk_heather_clump", 3, K.K.T + "sky/props/")]



def dress(L):
    K.put(L, [("mail_sacks", 16, 90, 3), ("ek_signpost", 24, 91, 4), ("mail_sacks", 208, 88, 3), ("parcel_cart", 198, 98, 4), ("ek_signpost", 200, 88, 4)], nudge=4)
    # ---- the Sender's Corner: a cottage, and the washing's still out
    K.put(L, [("ek_cottage_small", 46, 41, 9)], road_ok=True, nudge=4)
    K.put(L, [("ip_bench", 37, 46, 3), ("ek_farm_cart", 60, 46, 4), ("mailbox_orc", 53, 48, 4), ("ek_haystack", 66, 32, 5), ("ip_rocking_chair", 40, 50, 3)], nudge=5)
    # ---- the Address: whoever dug it left their things
    K.put(L, [("cv_court_desk", 116, 108, 4), ("cs_scroll_crate", 150, 88, 3), ("mail_sacks", 66, 108, 3), ("gs_lantern_post", 106, 104, 5), ("nb_cart", 168, 108, 4)], nudge=5)
    # ---- sheep country: hurdles, ricks and a mill, with somebody's washing nowhere to be seen
    K.put(L, [("cs_windmill", 146, 140, 12)], road_ok=True, nudge=6)
    K.put(L, [("ek_haystack", 158, 136, 5), ("ek_farm_fence", 132, 136, 3), ("ek_farm_fence", 138, 136, 3), ("ek_farm_fence", 126, 136, 3), ("ek_scarecrow", 120, 132, 5), ("ek_haystack", 80, 54, 5), ("ek_farm_fence", 84, 66, 3), ("ek_farm_fence", 90, 66, 3)], nudge=5)
    # ---- the double ring
    K.put(L, [("mail_sacks", 124, 30, 3), ("dw_wagon_wreck", 142, 28, 4), ("ip_crates", 114, 60, 3)], nudge=5)
    # ---- the Lower Edge
    K.put(L, [("parcel_cart", 180, 134, 4), ("ip_trunk", 128, 142, 3), ("mail_sacks", 200, 124, 3), ("ip_crates_sacks", 156, 146, 4), ("asp_boulder", 100, 144, 4)], nudge=5)
    # ---- the Blot
    K.put(L, [("na_candle_ring", 50, 122, 3), ("uc_lectern", 18, 134, 3), ("dw_bone_heap", 58, 152, 3), ("ip_chair", 44, 126, 3)], nudge=5)
    # ---- the blue court: lamps round it, and a queue rope to the door
    K.put(L, [("wt_rope_post", 184, 38, 2), ("wt_rope_post", 196, 38, 2), ("wt_rope_post", 184, 44, 2), ("wt_rope_post", 196, 44, 2), ("uf_warden_statue", 178, 28, 5), ("uf_warden_statue", 202, 28, 5), ("spirit_brazier", 174, 48, 3), ("spirit_brazier", 206, 48, 3), ("mail_sacks", 200, 40, 3)], solid=False, nudge=4)



dress_module(globals(), SPEC, rock_h=2.6,
             ground=[("heath", (_S + "sk_heather.png", 0.92, 0.7, (1.0, 1.0, 1.0)), HEATH, 3.0, 2.6), ("flowers", ("aspen/materials/asp_wildflower.png", 1.05, 0.8, (1.0, 1.0, 0.98)), FLOWERS, 3.0, 2.4),
                     ("stamp", (_C + "cs_blue_flagstones.png", 1.0, 0.6, (1.14, 1.0, 0.86)), STAMP, 5.0, 1.2, True),
                     ("stain", (_F + "fe_river_mud.png", 0.7, 0.7, (0.84, 0.9, 1.1)), STAIN, 5.0, 2.4, True), ("ink", (_S + "sk_white_stone.png", 1.3, 0.45, (1.02, 1.0, 0.96)), LINES, 6.0, 0.8, True)],
             glows=[(S.many([S.ell(106, 105, 1, 1)]), (255, 200, 120), 6.0, 0.3), (S.many([S.ell(174, 49, 1, 1), S.ell(206, 49, 1, 1)]), (150, 200, 255), 5.0, 0.3)])
K.install(globals(), SPEC, "It's all green down, and there's a wind. Somebody's cut the turf away in long white lines, right down to the chalk, and they loop, and they cross, and they stop, and they go on. You'd have to be a bird to see what it said.", 6119, TREES, CLUTTER, spacing=7.5, grove_keep=0.55)
