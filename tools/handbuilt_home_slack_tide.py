"""
Hand-built The Slack Tide (232x208), level 42-44, in the sky off Caelora (docs/slack_tide_brief.md, 25 Dec 2026).

THE PLACE. It's a big green island in the sky with a fishing town in the middle of it, and a chain of little ones going off to the south-east, with rope walks between them. All the way round the edge of every one of them there's a beach,
and that's what's wrong. The tide up here's made of cloud. It comes in twice a day. It went out nine days ago, and there's nothing past the sand now but a great deal of air.

    Slackwater ........... the middle (96,82): the town        The West Point ....... (28,82): the bridge to the Veyrward March
    The Boat Meadow ...... the north-west (72,52)       The Puddle Field ........ the north-east (122,52)
    Rainless ............. the south-west (72,112): the farms         The Bell Sands .......... the south-east (124,112)
    The Long Hem ......... the south (96,160)       The Skerries ........... four islets, out to the Thunderhead

HARD CONTRACTS (world/homebrew_zones.py)
  (20, 82) <-> The Veyrward March   (220, 132) <-> The Thunderhead   (126, 44) <-> The Puddle
"""
from tools import slacktide_kit as D
from tools.slacktide_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/slack_tide/baked_kite"
NAME, REGION = "The Slack Tide", D.REGION
W, H = 232, 208
HEAD, PUDDLE = "The Thunderhead", "The Puddle"
DOORS = {(20, 82): ("The Veyrward March", (27, 83)), (220, 132): (HEAD, (213, 133)), (126, 44): (PUDDLE, (126, 51))}
CAVES = {(20, 82): ("ent_gate_rope_bridge", 7, 7), (220, 132): ("ent_gate_rope_bridge", 7, 7), (126, 44): ("ent_jungle_waterfall_cave", 9, 8)}
START = (27, 83)
SHEET = D.isle()
S = Shapes(W, H, 857)
ISLE = S.poly([(12, 74), (26, 62), (34, 44), (52, 34), (62, 18), (84, 10), (106, 14), (120, 8), (146, 18), (160, 36), (156, 54), (174, 66), (178, 88), (164, 104), (168, 122), (150, 138), (130, 142), (120, 160), (104, 176), (86, 174), (72, 158), (52, 150), (42, 130), (30, 122), (32, 104), (14, 94)], 3.0, True, seed=1)
INNER = ISLE.grow(-9)
#: the skerries: where they are, and how big
SKERRIES = [(126, 181, 13, 8, 0.3), (158, 188, 16, 9, -0.2), (190, 174, 15, 10, 0.5), (213, 143, 12, 14, -0.3)]
ISLETS = S.many([S.ell(x, y, rx, ry, r, 2.2, 10 + i) for i, (x, y, rx, ry, r) in enumerate(SKERRIES)])
STRING = S.many([S.stroke(p, 2.6, 0.1, smooth=False, seed=20 + i) for i, p in enumerate(([(96, 164), (112, 177)], [(140, 183), (146, 185)], [(170, 189), (178, 181)], [(200, 165), (206, 154)]))])
LAND = ISLE + ISLETS + STRING + S.rect(10, 77, 30, 89, 0.4, 30) + S.rect(204, 126, 226, 138, 0.4, 31)
AIR = S.rect(-20, -20, W + 20, H + 20) - LAND
GREENS = S.many([S.ell(x, y, rx - 5, ry - 4, r, 1.4, 14 + i) for i, (x, y, rx, ry, r) in enumerate(SKERRIES)])
SAND = (ISLE - INNER + ISLETS) - GREENS
POOLS = S.many([S.stroke([(118, 64), (128, 74), (140, 78), (152, 88)], [1.8, 1.4, 1.2, 0.8], 0.6, seed=73), S.ell(118, 62, 10, 5, 0, 1.0, 40), S.ell(140, 70, 6, 3.4, 0, 0.8, 41), S.ell(106, 44, 5, 3.0, 0, 0.6, 42)])
PLOTS = S.many([S.rect(52, 96, 66, 106, 0.4, 43), S.rect(70, 96, 84, 106, 0.4, 44), S.rect(60, 110, 74, 120, 0.4, 45), S.rect(78, 110, 90, 120, 0.4, 46), S.rect(72, 124, 88, 134, 0.4, 47)])
YARD = S.ell(96, 82, 19, 12, 0, 1.2, 48)
FLOWERS = S.many([S.ell(78, 52, 13, 8, 0, 2.4, 49), S.ell(120, 104, 14, 9, 0, 2.4, 50), S.ell(98, 142, 8, 7, 0, 2.0, 51)])
ROADS = {"across": ([(18, 83), (40, 86), (64, 80), (96, 83), (124, 88), (148, 80), (168, 82)], 2.4), "down": ([(88, 20), (92, 38), (86, 56), (96, 83), (100, 104), (92, 126), (98, 146), (96, 166)], 2.4), "farms": ([(94, 112), (76, 108), (58, 116), (50, 130)], 1.6), "bells": ([(118, 88), (130, 104), (134, 122)], 1.6), "puddle": ([(100, 60), (112, 54), (126, 52)], 1.8)}
WOODS = S.many([S.ell(60, 66, 10, 6, 0, 2.0, 60), S.ell(84, 36, 7, 5, 0, 1.6, 61), S.ell(142, 58, 8, 6, 0, 1.8, 62), S.ell(136, 96, 9, 6, 0, 2.0, 63), S.ell(112, 126, 8, 6, 0, 1.8, 64), S.ell(46, 98, 6, 5, 0, 1.4, 65), S.ell(46, 52, 7, 6, 0.3, 1.6, 68), S.ell(140, 34, 8, 6, 0, 1.6, 69), S.ell(158, 94, 6, 6, 0, 1.4, 70), S.ell(56, 138, 7, 5, 0, 1.4, 71), S.ell(110, 28, 6, 4, 0, 1.4, 72)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=AIR, water=POOLS, water_deep=1.6, wood=WOODS, clear=YARD.grow(4) + PLOTS.grow(1) + SAND,
                rock=S.many([S.ell(126, 40, 9, 4, 0, 1.0, 66)]) - S.rect(122, 42, 131, 54, 0.3, 67))
CLEARINGS = [(27, 83, 8, 6), (213, 133, 8, 6), (126, 51, 8, 6), (96, 82, 24, 15)]
BLUEBELL_PATCHES = [(66, 82, 6, 4), (128, 82, 6, 4)]
TRODDEN = [(96, 82, 14, 8)]
LIFT, TINT = (1.06, 1.16), (1.0, 1.0, 0.99)
NPC_POSITIONS = {"slk_innkeeper": (86, 76), "slk_shop": (108, 76), "slk_smith": (112, 86), "slk_radio": (98, 74), "slk_gale": (84, 88), "slk_reeve": (96, 90), "slk_net": (76, 80), "slk_cook": (90, 94), "slk_boats": (118, 80), "slk_kite": (104, 94), "slk_well": (102, 84), "slk_teacher": (82, 82)}
SUBZONES = [("Slackwater", 72, 66, 50, 34, None), ("The West Point", 12, 70, 40, 28, None), ("The Boat Meadow", 50, 30, 44, 36, None), ("The Puddle Field", 98, 30, 52, 36, None), ("Rainless", 46, 92, 46, 46, None), ("The Bell Sands", 102, 92, 52, 44, None), ("The Long Hem", 78, 138, 38, 36, None), ("The Skerries", 108, 124, 122, 78, None)]
NO_TREES = [(27, 83, 11, 8), (213, 133, 11, 9), (126, 50, 11, 9), (96, 82, 27, 18)]
CHEST_SPOTS = [(64, 46), (134, 76), (54, 100), (142, 104), (92, 150), (128, 176), (160, 194), (194, 168), (158, 80)]


def dress(L):
    # ---- Slackwater: a fishing town with its boats hung up
    K.put(L, [("bd_dock_house", 86, 70, 9), ("bd_boat_shed", 108, 70, 7), ("bd_boat_shed", 76, 76, 7), ("cs_patched_cottage", 118, 74, 8), ("cs_patched_cottage", 78, 92, 8)], road_ok=True, nudge=5)
    K.put(L, [("ek_farm_well", 104, 88, 4), ("goods_table", 104, 80, 3), ("pw_drying_net", 72, 84, 4), ("stv_fish_net", 118, 90, 3), ("ip_barrel_stack", 112, 92, 3), ("ip_crates", 90, 90, 3), ("campfire_ring", 94, 96, 3), ("ip_bench", 88, 98, 3), ("gs_lantern_post", 90, 80, 5), ("gs_lantern_post", 104, 76, 5), ("cs_lens_telescope", 80, 86, 4), ("stv_ships_bell", 112, 80, 4)], nudge=5)
    # ---- the Boat Meadow
    K.put(L, [("stv_rowboat", 70, 58, 4), ("dh_rowboat", 80, 60, 4), ("wt_rowboat", 88, 54, 4), ("cv_rowboat", 76, 44, 4), ("stv_dock_winch", 84, 46, 4), ("ae_skiff_small", 64, 56, 6)], nudge=5)
    # ---- round the edge: where the tide used to come to
    K.put(L, [("stv_buoy", 40, 72, 3), ("stv_buoy", 60, 42, 3), ("stv_anchor", 122, 24, 4), ("stv_buoy", 150, 62, 3), ("stv_anchor", 164, 92, 4), ("dh_wrecked_skiff", 142, 126, 5), ("stv_buoy", 120, 150, 3), ("stv_anchor", 70, 142, 4), ("stv_buoy", 46, 116, 3), ("sn_rope_coil", 34, 90, 3), ("dw_bone_heap", 158, 74, 3), ("stv_boat_wreck", 62, 130, 5)], nudge=5)
    # ---- Rainless
    K.put(L, [("bd_cart_shed", 94, 108, 7)], road_ok=True, nudge=5)
    K.put(L, [("ek_farm_cart", 68, 108, 4), ("cs_wheelbarrow", 76, 122, 3), ("ek_dead_oak", 58, 112, 7), ("cs_haystack", 86, 106, 4), ("ip_barrel_stack", 90, 122, 3)], nudge=5)
    # ---- the Bell Sands and the Hem
    K.put(L, [("sk_temple_bell", 138, 112, 6), ("sk_temple_bell", 124, 126, 5), ("stv_ships_bell", 114, 112, 4), ("ek_signpost", 100, 152, 4), ("gs_lantern_post", 92, 160, 5)], nudge=5)
    # ---- the Skerries
    K.put(L, [("gs_lantern_post", 118, 176, 5), ("stv_buoy", 134, 184, 3), ("ip_crates", 150, 184, 3), ("dh_wrecked_skiff", 164, 192, 5), ("gs_lantern_post", 186, 170, 5), ("stv_barrel_stack", 194, 180, 3), ("gs_lantern_post", 208, 148, 5), ("sn_rope_coil", 216, 142, 3)], nudge=4)


dress_module(globals(), SPEC, rock_h=1.4, chasm_d=5.0, dark=0.0,
             floor=[("sky", ("slack_tide/far_sky.png", 1.18, 1.0, (1.0, 1.0, 1.0)), AIR)],
             ground=[("sand", (D.SK + "sk_lake_sand.png", 1.06, 0.8, (1.0, 0.99, 0.94)), SAND, 7.0, 2.2), ("yard", (D.SK + "sk_cobble_path.png", 1.0, 0.8, (1.0, 0.99, 0.96)), YARD, 8.0, 1.4, True), ("plots", (D.SK + "sk_farm_earth.png", 1.05, 0.8, (1.04, 1.0, 0.94)), PLOTS, 8.0, 0.5, True),
                     ("flowers", (D.SK + "sk_heather.png", 1.0, 0.85, (1.0, 1.0, 1.0)), FLOWERS, 5.0, 3.0), ("string", D.PLANKS, STRING, 11.0, 0.3, True)],
             glows=[(S.many([S.ell(90, 82, 1, 1), S.ell(104, 78, 1, 1), S.ell(94, 96, 1, 1)]), (255, 200, 120), 6.0, 0.24)])
K.install(globals(), SPEC, "There's a beach, and there are boats on it, and nets, and a man with his trousers rolled up. He's looking out to sea. There isn't one. The sand stops, and then there's about nine miles of nothing.", 8517, D.TREES, D.CLUTTER, spacing=8.5, grove_keep=0.45)
