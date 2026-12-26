"""
Hand-built The Winter Ground (212x208), level 13-16, in the Eastern Kingdoms off Silverpine (docs/wandering_wood_brief.md, 25 Dec 2026).

THE PLACE. It's a white valley with hills all round it, where the wind can't get in. It's where the wood goes in the winter, and it's empty. There's a chain of frozen ponds down the middle, with a stream between them, and there's a dip in the
snow for every tree. There's one tree in it. He's the one who goes in front, and he got here six weeks ago, and he's sat down at the top of it with a house in his arms.

    The Mouth ............ the south (104,172): the way in from the wood                The Ponds .......... the middle (104,118)
    The Side Valley ...... the east (178,96): the road to Silverpine, and the timber men's camp        The Upper Vale ..... the north (104,60)
    The House That Stayed  the very top (104,28)                                        Halfway ............ the camp by the ponds (78,128)

HARD CONTRACTS (world/homebrew_zones.py)
  (104, 200) <-> The Wandering Wood   (186, 60) <-> Silverpine North   (104, 24) <-> The House That Stayed   (62, 78) <-> The Nest
"""
from tools import wanderwood_kit as D
from tools.wanderwood_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/wandering_wood/baked_mitten"
NAME, REGION = "The Winter Ground", D.REGION
W, H = 212, 208
WOOD, HOUSE, NEST = "The Wandering Wood", "The House That Stayed", "The Nest"
DOORS = {(104, 200): (WOOD, (104, 192)), (186, 60): ("Silverpine North", (186, 67)), (104, 24): (HOUSE, (104, 32)), (62, 78): (NEST, (62, 85))}
CAVES = {(104, 200): ("ent_gate_snow_logs", 7, 7), (186, 60): ("ent_gate_snow_logs", 7, 7), (104, 24): ("ent_root_cave", 9, 8), (62, 78): ("ent_hollow_tree", 8, 8)}
START = (104, 192)
SHEET = D.winter()
S = Shapes(W, H, 923)
HAND = S.poly([(44, 164), (32, 146), (40, 126), (30, 104), (38, 82), (34, 58), (50, 40), (72, 34), (84, 18), (104, 14), (126, 20), (136, 36), (152, 48), (150, 70), (164, 84), (160, 108), (170, 126), (158, 150), (166, 168), (146, 182), (120, 188), (86, 190), (60, 182)], 3.2, True, seed=1)
THUMB = S.stroke([(146, 142), (166, 126), (182, 104), (186, 70)], [15, 17, 18, 12], 2.4, seed=2)
LAND = HAND + THUMB + S.rect(94, 182, 114, 212, 0.4, 4) + S.rect(177, 54, 195, 76, 0.4, 5) + S.rect(95, 16, 113, 34, 0.4, 6)
ROCK = S.rect(-20, -20, W + 20, H + 20) - LAND + S.ell(62, 73, 10, 4, 0, 1.0, 7) - S.rect(57, 74, 67, 88, 0.3, 8)
DIPS = S.many([S.ell(x, y, 2.8, 2.0, 0, 0.8, 200 + i) for i, (x, y) in enumerate(S.scatter(40, 40, 160, 178, 24, seed=9, jitter=0.6))])
STAR = S.many([S.ell(x, y, a, b, r, 1.2, 60 + i) for i, (x, y, a, b, r) in enumerate([(98, 78, 10, 5, 0.3), (112, 98, 7, 5, -0.3), (100, 116, 11, 7, 0.2), (88, 142, 6, 4, 0), (112, 136, 8, 4, 0.4)])]) + S.stroke([(96, 60), (99, 78), (111, 96), (101, 116), (110, 136), (116, 152)], [0.8, 1.4, 1.4, 1.6, 1.4, 0.8], 0.5, seed=75)
ROADS = {"up": ([(104, 198), (104, 176), (126, 150), (134, 118), (128, 84), (104, 62), (104, 30)], 2.4), "thumb": ([(128, 146), (152, 134), (172, 112), (184, 88), (186, 64)], 2.2), "camp": ([(104, 172), (80, 150), (72, 128), (66, 104), (62, 86)], 1.9)}
YARD = S.ell(76, 130, 10, 7, 0, 1.0, 80)
WOODS = S.many([S.ell(70, 58, 8, 6, 0, 1.8, 20), S.ell(142, 66, 6, 8, 0, 1.6, 21), S.ell(60, 148, 5, 5, 0, 1.4, 22), S.ell(146, 104, 5, 7, 0, 1.4, 23), S.ell(92, 46, 6, 4, 0, 1.2, 24), S.ell(120, 44, 6, 4, 0, 1.2, 25), S.ell(172, 140, 5, 4, 0, 1.0, 26), S.ell(44, 98, 6, 7, 0, 1.6, 27), S.ell(48, 168, 8, 5, 0, 1.6, 28), S.ell(152, 172, 8, 5, 0, 1.6, 29), S.ell(46, 54, 6, 6, 0, 1.4, 30), S.ell(150, 124, 6, 5, 0, 1.4, 31)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=None, water=STAR, water_deep=1.2, wood=WOODS, clear=YARD.grow(3), rock=ROCK)
CLEARINGS = [(104, 192, 8, 7), (186, 67, 7, 7), (104, 33, 9, 6), (62, 85, 8, 6), (76, 130, 12, 9)]
BLUEBELL_PATCHES = [(130, 136, 6, 4), (76, 100, 5, 3)]
TRODDEN = [(76, 130, 10, 6), (104, 34, 8, 4)]
LIFT, TINT = (1.0, 1.05), (0.99, 1.0, 1.02)
NPC_POSITIONS = {}
SUBZONES = [("The Mouth", 40, 158, 128, 50, None), ("Halfway", 50, 114, 36, 34, None), ("The Ponds", 80, 82, 60, 54, None), ("The Side Valley", 142, 54, 56, 96, None), ("The Upper Vale", 50, 16, 106, 64, None)]
NO_TREES = [(104, 194, 11, 10), (186, 66, 10, 10), (104, 32, 12, 10), (62, 84, 10, 9), (76, 130, 14, 11)]
CHEST_SPOTS = [(140, 54), (58, 104), (152, 128), (84, 180), (142, 178), (176, 124), (112, 72), (90, 142)]


def dress(L):
    # ---- the front of the house that you can see: there's washing out
    K.put(L, [("ek_dead_oak", 86, 32, 12), ("ek_dead_oak", 122, 32, 12), ("ps_frozen_waterfall", 70, 44, 8), ("ps_glacier_seracs", 140, 46, 7), ("sn_streamers", 114, 42, 4), ("gs_lantern_post", 98, 38, 5), ("fe_woodpile", 112, 34, 3), ("ip_bench", 96, 42, 3)], nudge=5)
    # ---- Halfway: some of them walked on ahead to wait
    K.put(L, [("ds_unclaimed_tent", 68, 124, 6), ("sn_hide_tent", 84, 124, 7), ("ek_farm_cart", 70, 136, 4), ("tau_cook_fire", 77, 132, 4), ("ip_crates", 84, 136, 3), ("gs_lantern_post", 74, 126, 5), ("sn_rope_coil", 88, 131, 3)], road_ok=True, nudge=5)
    # ---- the Mouth
    K.put(L, [("sn_cairn", 96, 184, 3), ("sn_cairn", 112, 184, 3), ("ek_signpost", 110, 172, 4), ("asp_aspen_fallen", 66, 176, 4), ("asp_boulder_split", 148, 172, 5), ("asp_elk_skull", 130, 180, 3), ("asp_boulder", 56, 166, 5)], nudge=5)
    # ---- the Side Valley: Hallow and Sons
    K.put(L, [("asp_aspen_stump", 164, 118, 3), ("sn_plank_stack", 172, 126, 3), ("tau_timber_stack", 160, 130, 4), ("sn_scaffold", 180, 108, 5), ("wm_hide_lean_to", 188, 92, 5), ("sn_cook_fire", 182, 98, 3), ("ip_crates", 176, 88, 3), ("fe_woodpile", 170, 104, 3), ("ek_farm_cart", 178, 116, 4)], nudge=5)
    # ---- the vale and the ponds
    K.put(L, [("asp_boulder_lichen", 84, 66, 5), ("asp_talus_pile", 142, 84, 5), ("asp_boulder", 60, 116, 4), ("sn_cairn", 118, 58, 3), ("asp_snag_standing", 128, 60, 6), ("asp_beaver_lodge", 88, 88, 4), ("asp_elk_skull", 122, 134, 3)], nudge=5)


dress_module(globals(), SPEC, rock_h=2.6, dark=0.0,
             ground=[("dips", (D.CL + "cl_snow_trampled.png", 0.82, 0.7, (0.94, 1.0, 1.08)), DIPS, 4.0, 1.8), ("yard", (D.CL + "cl_snow_trampled.png", 0.92, 0.75, (1.02, 1.0, 0.98)), YARD, 8.0, 1.4, True)],
             glows=[(S.many([S.ell(98, 39, 1, 1), S.ell(77, 131, 1, 1), S.ell(74, 127, 1, 1), S.ell(182, 98, 1, 1), S.ell(104, 28, 4, 2)]), (255, 190, 110), 7.0, 0.36)])
K.install(globals(), SPEC, "It's all white, and it's very still, and there ought to be a wood here. There's a dip in the snow for every tree, and they're all empty. There's a light on, though, a long way up at the top, and there's somebody's washing out, and it's frozen stiff.", 9217, D.BARE, D.SNOWY, spacing=9.0, grove_keep=0.5)
