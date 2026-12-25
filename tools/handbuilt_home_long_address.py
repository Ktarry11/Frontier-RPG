"""
Hand-built The Long Address (224x168), level 26-29, over the edge from the Undelivered (docs/undelivered_brief.md, 24 Dec 2026).

THE DRAWING. It's the front of the envelope, and you'd never know: green downs under white cliffs, with oak hangers and a windmill, and long lines cut in the turf down to the
chalk, the way people cut horses and giants. It's only from the
map that you can see it's handwriting. There's a stamp in the top right-hand corner, a postmark beside it, and the ink's been knocked over at the bottom left.

    The Address ............. the middle (112,92): three lines of it
    The Stamp ............... the top right corner (190,34): the Dead Letter Office
    The Cancelled Ground .... next to it (140,44): two rings and four long waves
    The Sender's Corner ..... the top left (44,36): a cottage with nobody in it
    The Blot ................ the bottom left corner (36,134): the Inkwell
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
L_, T_, R_, B_ = 12, 14, 212, 156
S = Shapes(W, H, 613)
SHEETP = S.rect(L_, T_, R_, B_, 5.0, 1) + S.rect(-8, 78, 20, 93, 0.3, 2) + S.rect(204, 86, 232, 101, 0.3, 3)
STAMP = S.rect(168, 16, 212, 54, 0.05, 30)
#: the perforations: a bite out of the edge every four tiles, where it's stuck over the paper
BITES = S.many([S.ell(168, y, 1.4, 1.4) for y in range(18, 55, 4)] + [S.ell(x, 54, 1.4, 1.4) for x in range(170, 213, 4)])
STAMPRIM = STAMP - S.rect(171.5, 19.5, 208.5, 50.5)
FRANK = S.many([S.ring(166, 48, 13, 0.9, 0.1, 33), S.ring(166, 48, 9.5, 0.7, 0.1, 34)] + [S.stroke([(x, 44 + 4 * i + (1.6 if (x // 6) % 2 else -1.6)) for x in range(116, 153, 6)], 1.0, 0.05, seed=35 + i) for i in range(4)])


def _hand(x0, x1, y, amp, seed):
    """A line of somebody's handwriting."""
    import math
    import random
    r = random.Random(seed)
    pts, x, k = [], x0, 0
    while x < x1:
        pts.append((x, y + math.sin(k * 1.35) * amp * r.uniform(0.5, 1.15) + (r.uniform(-4, -2) if r.random() < .14 else 0)))
        x, k = x + 1.9, k + 1
    return S.stroke(pts, 1.0, 0.05, seed=seed)


#: three lines, a good long way apart, with a road's width between the words
ADDRESS = S.many([_hand(70, 100, 78, 2.6, 61), _hand(110, 158, 78, 2.6, 62), _hand(62, 92, 98, 2.6, 63), _hand(102, 128, 98, 2.6, 64), _hand(138, 164, 98, 2.6, 65), _hand(70, 112, 118, 2.6, 66), _hand(124, 160, 118, 2.6, 67)])
#: whoever sent it, very small, in the top corner
SENDER = S.many([S.stroke([(x, y) for x in range(22, 22 + ln, 7)], 0.7, 0.15, smooth=False, seed=80 + i) for i, (y, ln) in enumerate(((24, 34), (30, 42), (36, 28)))])
BLOT = S.many([S.ell(33, 143, 9, 6, 0, 1.0, 70), S.ell(47, 137, 4.6, 3.2, 20, 0.6, 71), S.ell(20, 146, 3.6, 3, 0, 0.6, 72), S.ell(54, 148, 3, 2.4, 0, 0.4, 73), S.ell(60, 142, 1.8, 1.5, 0, 0.3, 74), S.ell(25, 121, 2.6, 2.0, 0, 0.3, 75)])
STAIN = S.many([S.ell(36, 140, 22, 13, 0, 3.0, 76), S.ell(60, 146, 8, 5, 0, 1.6, 77)])
LINES = ADDRESS + FRANK + SENDER
ROCK = S.rect(-20, -20, 250, 190) - SHEETP
ROADS = {"main": ([(-2, 85), (24, 87), (58, 88), (104, 88), (134, 88), (172, 90), (226, 93)], 2.6), "stamp": ([(172, 90), (182, 74), (188, 60), (190, 36)], 2.2), "blot": ([(44, 88), (44, 108), (38, 122), (32, 134)], 2.2),
         "corner": ([(36, 86), (40, 66), (46, 48)], 1.8)}
#: hangers of oak along the foot of the cliffs, and copses out on the down
WOODS = S.many([S.stroke([(18, 58), (24, 68), (20, 76)], 5, 2.0, seed=90), S.stroke([(74, 18), (96, 24), (112, 18)], 6, 2.5, seed=91), S.stroke([(74, 150), (104, 148), (132, 152), (150, 147)], 6.5, 3.0, seed=92), S.stroke([(176, 152), (202, 146), (208, 122)], 6.5, 2.5, seed=93),
                S.ell(204, 72, 9, 7, 0, 2.0, 94), S.ell(96, 56, 7, 5, 0, 1.6, 95), S.ell(178, 118, 8, 6, 0, 1.6, 96), S.ell(68, 66, 6, 4, 0, 1.4, 97), S.ell(16, 106, 6, 7, 0, 1.4, 98)])
KEEP_CLEAR = ADDRESS.grow(3) + FRANK.grow(2) + SENDER.grow(2) + STAMP.grow(3) + STAIN.grow(2)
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
    # ---- the Postmark
    K.put(L, [("mail_sacks", 124, 30, 3), ("dw_wagon_wreck", 142, 28, 4), ("ip_crates", 114, 60, 3)], nudge=5)
    # ---- the Lower Edge
    K.put(L, [("parcel_cart", 180, 134, 4), ("ip_trunk", 128, 142, 3), ("mail_sacks", 200, 124, 3), ("ip_crates_sacks", 156, 146, 4), ("asp_boulder", 100, 144, 4)], nudge=5)
    # ---- the Blot
    K.put(L, [("na_candle_ring", 50, 122, 3), ("uc_lectern", 18, 134, 3), ("dw_bone_heap", 58, 152, 3), ("ip_chair", 44, 126, 3)], nudge=5)
    # ---- the Stamp: a border of lamps, and a queue rope to the door
    K.put(L, [("wt_rope_post", 184, 38, 2), ("wt_rope_post", 196, 38, 2), ("wt_rope_post", 184, 44, 2), ("wt_rope_post", 196, 44, 2), ("uf_warden_statue", 178, 28, 5), ("uf_warden_statue", 202, 28, 5), ("spirit_brazier", 174, 48, 3), ("spirit_brazier", 206, 48, 3), ("mail_sacks", 200, 40, 3)], solid=False, nudge=4)



dress_module(globals(), SPEC, rock_h=2.6,
             ground=[("stamp", (_C + "cs_blue_flagstones.png", 1.0, 0.6, (1.14, 1.0, 0.86)), STAMP - BITES, 9.0, 0.3, True), ("stamprim", (_S + "sk_white_stone.png", 1.3, 0.45, (1.02, 1.0, 0.96)), STAMPRIM - BITES, 11.0, 0.3, True),
                     ("stain", (_F + "fe_river_mud.png", 0.7, 0.7, (0.84, 0.9, 1.1)), STAIN, 5.0, 2.4, True), ("ink", (_S + "sk_white_stone.png", 1.3, 0.45, (1.02, 1.0, 0.96)), LINES, 10.0, 0.5, True)],
             glows=[(S.many([S.ell(106, 105, 1, 1)]), (255, 200, 120), 6.0, 0.3), (S.many([S.ell(174, 49, 1, 1), S.ell(206, 49, 1, 1)]), (150, 200, 255), 5.0, 0.3)])
K.install(globals(), SPEC, "It's all green down, and there's a wind. Somebody's cut the turf away in long white lines, right down to the chalk, and they loop, and they cross, and they stop, and they go on. You'd have to be a bird to see what it said.", 6119, TREES, CLUTTER, spacing=7.5, grove_keep=0.55)
