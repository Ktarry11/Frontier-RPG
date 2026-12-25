"""
Hand-built The Penny (220x212), level 20-23, at the bottom of a well in the Southern Barrens (docs/wishing_well_brief.md, 25 Dec 2026).

THE DRAWING. It's a penny. It's the first one that anybody ever threw in, and it's lying on the bottom, and it's as big as a county. There's a copper rim, and there's a queen's head on it, looking
west, with her crown on. There's a town where her ear would be.

    The Rim .............. all the way round, in copper        Under the Rope ...... the south (110,184): the way down        The Milled Edge ..... the north (110,24): the way to the star
    Ha'penny ............. the ear (118,104): the town         Her Crown ........... the top of the head (110,58)             Her Nose .......... the west (70,104)
    Her Good Name ........ the east (178,110), where the writing goes                                                       The Date .......... the south-west (56,160)

HARD CONTRACTS (world/homebrew_zones.py)
  (110, 200) <-> Southern Barrens   (110, 12) <-> The Falling Star   (176, 66) <-> The Bucket
"""
from tools import wishingwell_kit as D
from tools.wishingwell_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/wishing_well/baked_penny"
NAME, REGION = "The Penny", D.REGION
W, H = 220, 212
STAR, BUCKET = "The Falling Star", "The Bucket"
DOORS = {(110, 200): ("Southern Barrens", (110, 192)), (110, 12): (STAR, (110, 19)), (176, 66): (BUCKET, (176, 73))}
CAVES = {(110, 200): ("ent_exit_wellstone", 7, 7), (110, 12): ("ent_gate_crystal_arch", 7, 7), (176, 66): ("ent_exit_wellstone", 7, 7)}
START = (110, 192)
SHEET = D.penny()
S = Shapes(W, H, 967)
COIN = S.ell(110, 106, 94, 92, 0, 0.6, 1)
INNER = S.ell(110, 106, 83, 81, 0, 0.5, 2)
RIM = COIN - INNER
TAGS = S.rect(101, 186, 119, 212, 0.6, 3) + S.rect(101, 2, 119, 24, 0.6, 4)
WET = S.rect(-20, -20, W + 20, H + 20) - COIN - TAGS
HEAD = S.poly([(82, 72), (80, 84), (74, 92), (62, 106), (66, 111), (74, 112), (70, 118), (76, 121), (72, 126), (78, 130), (76, 138), (84, 145), (98, 144), (102, 152), (96, 164), (84, 172), (110, 179), (140, 174), (152, 164), (146, 150), (144, 136), (152, 118), (153, 98), (148, 82), (142, 72)], 0.6, 4, seed=5)
CROWN = S.poly([(80, 71), (74, 50), (88, 60), (95, 42), (106, 57), (114, 38), (122, 57), (133, 42), (138, 60), (152, 50), (144, 71)], 0.4, 4, seed=6)
BUN = S.ell(158, 98, 9, 9, 0, 0.6, 7)
YARD = S.ell(120, 104, 16, 10, 0, 1.0, 8)
EYE = S.ell(88, 98, 3.2, 1.8, 0, 0.2, 9)
ROADS = {"up": ([(110, 196), (110, 180), (116, 160), (120, 132), (120, 104), (118, 84), (112, 62), (110, 40), (110, 16)], 2.2), "east": ([(122, 104), (150, 98), (170, 88), (176, 73)], 1.8), "nose": ([(116, 106), (96, 108), (74, 105)], 1.7), "date": ([(114, 164), (86, 172), (58, 158)], 1.7)}
WOODS = S.many([S.ell(44, 90, 5, 8, 0, 1.2, 20), S.ell(176, 128, 6, 9, 0, 1.2, 21), S.ell(60, 56, 6, 5, 0, 1.2, 22), S.ell(164, 160, 6, 4, 0, 1.2, 23), S.ell(48, 132, 5, 5, 0, 1.2, 24)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 110, 200, 9, 10), ("ell", 110, 12, 9, 9)], fords=[], thicket=None, chasm=None, water=WET + EYE, water_deep=2.6, wood=WOODS, clear=YARD.grow(3) + RIM.grow(1),
                rock=S.ell(176, 62, 9, 4, 0, 1.0, 25) - S.rect(171, 63, 181, 76, 0.3, 26))
CLEARINGS = [(110, 192, 8, 8), (110, 19, 8, 7), (176, 73, 8, 6), (120, 104, 19, 13)]
BLUEBELL_PATCHES = [(66, 150, 6, 4), (170, 108, 5, 6)]
TRODDEN = [(120, 104, 14, 8)]
LIFT, TINT = (1.04, 1.08), (1.0, 1.0, 1.0)
NPC_POSITIONS = {"wsh_innkeeper": (112, 97), "wsh_shop": (128, 98), "wsh_smith": (133, 106), "wsh_warden": (120, 101), "wsh_clerk": (108, 104), "wsh_sorter": (124, 110), "wsh_young": (113, 111), "wsh_cook": (131, 112), "wsh_small": (106, 110), "wsh_bell": (121, 93), "wsh_no": (116, 114)}
SUBZONES = [("Ha'penny", 98, 88, 44, 32, None), ("Under the Rope", 90, 174, 40, 38, None), ("Her Crown", 72, 36, 82, 38, None), ("The Milled Edge", 92, 0, 36, 34, None), ("Her Nose", 56, 84, 40, 64, None), ("The Date", 28, 140, 64, 44, None), ("Her Good Name", 154, 56, 52, 116, None)]
NO_TREES = [(110, 192, 11, 14), (110, 18, 11, 13), (176, 72, 10, 9), (120, 104, 22, 15), (110, 60, 40, 16)]
CHEST_SPOTS = [(36, 106), (184, 124), (62, 168), (150, 60), (74, 60), (158, 98), (96, 168), (138, 30)]


def dress(L):
    # ---- Ha'penny: a town where the ear is
    K.put(L, [("fe_cabin", 112, 95, 8), ("fe_small_cabin", 129, 95, 7), ("cs_patched_cottage", 104, 113, 8), ("fe_small_cabin", 134, 115, 7)], road_ok=True, nudge=5)
    K.put(L, [("ek_farm_well", 120, 106, 5), ("coin_chest", 126, 107, 3), ("ip_drawers", 106, 101, 3), ("ip_drawers", 109, 101, 3), ("gs_lantern_post", 114, 103, 5), ("gs_lantern_post", 127, 102, 5), ("goods_table", 130, 101, 3), ("ip_bench", 116, 111, 3), ("gz_buckets_rope", 101, 105, 3), ("tau_cook_fire", 128, 113, 4), ("ek_signpost", 121, 116, 4)], nudge=4)
    # ---- the rope
    K.put(L, [("cs_rope_ladder", 104, 186, 7), ("gz_buckets_rope", 118, 186, 4), ("ek_signpost", 116, 178, 4)], nudge=4)
    # ---- what people have thrown in
    K.put(L, [("coin_chest", 50, 152, 3), ("cs_star_bench", 184, 104, 4), ("cs_star_fountain", 110, 74, 6), ("cs_wellstone_dim", 146, 56, 4), ("cs_wellstone_dim", 78, 56, 4), ("ae_gold_doorway", 114, 52, 6), ("gz_buckets_rope", 60, 120, 3), ("coin_chest", 170, 140, 3), ("cs_star_bench", 52, 104, 4), ("ek_signpost", 72, 100, 4), ("cs_field_wellstone", 178, 84, 4), ("cs_wellstone_cracked", 142, 172, 4), ("coin_chest", 88, 36, 3)], nudge=5)


dress_module(globals(), SPEC, rock_h=2.0, dark=0.0,
             ground=[("rim", D.COPPER, RIM + TAGS, 8.0, 0.4), ("head", (D.CS + "cs_gold_sand.png", 0.98, 0.7, (1.02, 1.0, 0.94)), HEAD + BUN, 9.0, 0.8), ("crown", D.GOLD, CROWN, 9.0, 0.3), ("yard", (D.CS + "cs_mossy_courtyard.png", 1.0, 0.7, (1.02, 1.0, 0.96)), YARD, 10.0, 1.0, True)],
             glows=[(CROWN, (255, 220, 130), 3.0, 0.10), (S.many([S.ell(x, y, 1, 1) for x, y in ((114, 102), (127, 101), (128, 113))]), (255, 200, 120), 7.5, 0.4), (S.ell(110, 106, 40, 60), (210, 235, 255), 30.0, 0.12)])
K.install(globals(), SPEC, "It's quiet, and it's green, and there's a round blue bit of sky a very long way up. You're standing on a coin. It's got a queen on it, and you're about as big as one of her eyelashes. Something small goes 'plink', a good way off, and somebody shouts, 'Got one!'", 9617, D.TREES, D.CLUTTER, spacing=9.0, grove_keep=0.5)
