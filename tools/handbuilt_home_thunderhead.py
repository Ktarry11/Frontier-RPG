"""
Hand-built The Thunderhead (224x208), level 44-46, in the sky off Caelora (docs/slack_tide_brief.md, 25 Dec 2026).

THE DRAWING. It's a storm cloud, the proper kind, the sort that a child would be told to come in from: flat on the top like an anvil, with a narrow middle, and a great heap of lobes at the
bottom. You're walking about on it. There's nine days of bad weather in here, and it's all been put away in order, and it hasn't been let out.

    The Low Billows ...... the bottom left (40,160): the way up from the Slack Tide        The Filing ........ the bottom middle (112,164)
    The Sulk ............. the bottom right (176,158)      The Updraft ........ the narrow middle (108,104): the Still Middle
    The Long Shelf ....... the top left (44,38)       The Forecourt ........ the top middle (108,36): the Office of Tomorrow's Weather       The Leading Edge ..... the top right (180,38): out to the Drydock Reach

HARD CONTRACTS (world/homebrew_zones.py)
  (14, 164) <-> The Slack Tide   (212, 34) <-> The Drydock Reach   (108, 18) <-> The Office of Tomorrow's Weather   (108, 92) <-> The Still Middle
"""
from tools import slacktide_kit as D
from tools.slacktide_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/slack_tide/baked_storm"
NAME, REGION = "The Thunderhead", D.REGION
W, H = 224, 208
TIDE, OFFICE, STILL = "The Slack Tide", "The Office of Tomorrow's Weather", "The Still Middle"
DOORS = {(14, 164): (TIDE, (21, 165)), (212, 34): ("The Drydock Reach", (205, 35)), (108, 18): (OFFICE, (108, 25)), (108, 92): (STILL, (108, 99))}
CAVES = {(14, 164): ("ent_gate_rope_bridge", 7, 7), (212, 34): ("ent_gate_rope_bridge", 7, 7), (108, 18): ("ent_gate_ae_marble_arch", 10, 10), (108, 92): ("ent_gate_basalt_storm", 9, 9)}
START = (21, 165)
SHEET = D.isle(forest_floor=(D.SK + "sk_cloud_solid.png", 0.94, 0.7, (0.98, 1.0, 1.04)), forest_grass=(D.SK + "sk_cloud_solid.png", 0.86, 0.7, (0.96, 0.99, 1.06)), fern_floor=(D.SK + "sk_cloud_shadow.png", 0.96, 0.7, (0.98, 1.0, 1.04)), root_earth=(D.SK + "sk_cloud_solid.png", 0.9, 0.7, (0.97, 1.0, 1.05)),
               needle_mulch=(D.SK + "sk_cloud_shadow.png", 0.9, 0.7, (0.97, 1.0, 1.05)), bluebell=(D.SK + "sk_cloud_moss.png", 0.96, 0.8, (1.0, 1.0, 1.0)), road_centre=(D.SK + "ae_marble_cobbles.png", 0.96, 0.8, (1.0, 1.0, 1.02)), road_edge=(D.SK + "sk_cloud_solid.png", 1.02, 0.7, (1.0, 1.0, 1.0)),
               lake_shallow=(D.SK + "vy_rain_pool.png", 0.92, 0.8, (0.96, 1.0, 1.06)), lake_deep=(D.SK + "sk_lake_deep.png", 0.8, 0.8, (0.94, 1.0, 1.08)), beach=(D.SK + "sk_cloud_shadow.png", 0.9, 0.7, (0.96, 1.0, 1.05)), wet_sand=(D.SK + "sk_cloud_shadow.png", 0.84, 0.7, (0.96, 1.0, 1.06)))
S = Shapes(W, H, 863)
TOP = S.poly([(2, 24), (24, 14), (70, 10), (150, 10), (202, 14), (222, 24), (216, 46), (186, 56), (148, 64), (128, 74), (90, 74), (70, 64), (34, 56), (8, 46)], 1.8, seed=1)
NECK = S.poly([(88, 66), (130, 66), (134, 100), (142, 134), (78, 134), (84, 100)], 1.8, seed=2)
HEAP = S.many([S.ell(x, y, rx, ry, 0, 2.0, 3 + i) for i, (x, y, rx, ry) in enumerate(((40, 164, 32, 20), (74, 148, 26, 20), (112, 158, 40, 28), (150, 148, 26, 20), (182, 162, 32, 21), (92, 182, 30, 14), (142, 184, 30, 14)))])
LAND = TOP + NECK + HEAP + S.rect(6, 158, 26, 171, 0.4, 20) + S.rect(200, 28, 220, 41, 0.4, 21)
AIR = S.rect(-20, -20, W + 20, H + 20) - LAND
RAIN = S.many([S.ell(60, 168, 9, 4.6, 0, 1.0, 30), S.ell(120, 176, 12, 5, 0, 1.0, 31), S.ell(178, 170, 11, 5, 0, 1.0, 32), S.ell(150, 34, 9, 4, 0, 1.0, 33), S.ell(66, 40, 8, 4, 0, 1.0, 34)])
DARK = S.many([S.ell(176, 156, 26, 16, 0, 3.0, 40), S.ell(112, 150, 22, 12, 0, 3.0, 41), S.ell(108, 116, 16, 12, 0, 3.0, 42), S.ell(48, 34, 20, 9, 0, 3.0, 43)])
FORE = S.ell(108, 38, 20, 10, 0, 1.0, 44)
ROADS = {"up": ([(16, 165), (46, 160), (80, 150), (104, 138), (108, 112), (114, 88), (108, 60), (108, 24)], 2.6), "east": ([(108, 42), (150, 44), (184, 38), (214, 35)], 2.4), "west": ([(108, 42), (74, 46), (40, 36)], 2.0), "sulk": ([(108, 142), (144, 150), (178, 156)], 2.0)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=AIR, water=RAIN, water_deep=1.6)
CLEARINGS = [(21, 165, 9, 7), (205, 35, 9, 7), (108, 26, 10, 7), (108, 100, 9, 6)]
BLUEBELL_PATCHES = [(30, 172, 8, 4), (190, 48, 8, 4)]
TRODDEN = []
LIFT, TINT = (1.02, 1.08), (0.98, 1.0, 1.03)
NPC_POSITIONS = {"slk_clerk": (120, 44), "slk_porter": (96, 44), "slk_pilot": (194, 42), "slk_soggy": (52, 152), "slk_rod": (100, 122), "slk_sulk": (166, 158)}
SUBZONES = [("The Low Billows", 6, 140, 62, 48, None), ("The Filing", 78, 136, 70, 62, None), ("The Sulk", 150, 136, 68, 52, None), ("The Updraft", 78, 66, 64, 68, None), ("The Long Shelf", 2, 10, 76, 54, None), ("The Forecourt", 82, 10, 54, 54, None), ("The Leading Edge", 140, 10, 82, 54, None)]
NO_TREES = [(21, 165, 12, 9), (205, 35, 12, 9), (108, 28, 20, 14), (108, 98, 12, 9)]
CHEST_SPOTS = [(16, 32), (72, 20), (206, 24), (200, 160), (92, 188), (146, 190), (34, 178), (136, 118), (84, 70)]
_T = D._T
TREES = {"big": [_T("ab_storm_pillar", 7)], "mid": [_T("sk_mist_fountain", 5)], "small": [_T("sk_bellflowers", 3)], "woods": [_T("sk_mist_fountain", 5)]}


def dress(L):
    # ---- the Forecourt: a very nice front, and a queue barrier with nobody in it
    K.put(L, [("ae_guard_statue", 94, 28, 6), ("ae_guard_statue", 122, 28, 6), ("ae_orb_lantern", 98, 38, 4), ("ae_orb_lantern", 118, 38, 4), ("wt_rope_post", 102, 34, 2), ("wt_rope_post", 114, 34, 2), ("ip_notice_board", 126, 40, 3), ("ip_bench", 90, 40, 3)], nudge=4)
    # ---- the Filing: weather, in boxes, in order
    K.put(L, [("ip_drawers", x, y, 3) for x, y in ((92, 152), (98, 152), (126, 152), (132, 152), (92, 162), (98, 162), (126, 162), (132, 162))] + [("ip_crates", 88, 174, 3), ("ip_crates", 138, 172, 3), ("ab_shield_dome", 112, 164, 6), ("ip_ledger", 112, 152, 3), ("ip_bookcase", 104, 146, 4), ("ip_bookcase", 122, 146, 4)], nudge=4)
    # ---- the Sulk
    K.put(L, [("ab_storm_pillar", 166, 148, 7), ("ab_storm_pillar", 192, 150, 7), ("ab_storm_pillar", 184, 172, 6), ("vz_water_mirror", 178, 160, 5), ("ip_chair", 172, 164, 3)], nudge=5)
    # ---- the Low Billows
    K.put(L, [("stv_rowboat", 34, 158, 4), ("stv_buoy", 48, 172, 3), ("gs_lantern_post", 26, 158, 5), ("stv_cargo_net", 56, 156, 3), ("dh_wrecked_skiff", 66, 158, 5), ("campfire_ring", 48, 154, 3)], nudge=5)
    # ---- the Updraft
    K.put(L, [("ab_storm_pillar", 94, 80, 7), ("ab_storm_pillar", 124, 82, 7), ("ab_storm_pillar", 92, 112, 6), ("ab_storm_pillar", 126, 116, 6), ("ip_crates", 98, 126, 3)], nudge=5)
    # ---- the top
    K.put(L, [("sk_mist_fountain", 30, 28, 5), ("sk_mist_fountain", 52, 22, 5), ("cs_lens_telescope", 24, 40, 5), ("sk_mist_fountain", 160, 24, 5), ("cs_lens_telescope", 186, 28, 5), ("gs_lantern_post", 198, 42, 5), ("ae_skiff_small", 190, 50, 6), ("ip_bench", 176, 44, 3)], nudge=5)


dress_module(globals(), SPEC, rock_h=1.4, chasm_d=4.0, dark=0.0,
             floor=[("sky", ("slack_tide/far_sky.png", 1.12, 1.0, (1.0, 1.0, 1.0)), AIR)],
             ground=[("dark", (D.SK + "sk_cloud_storm.png", 0.96, 0.8, (0.98, 1.0, 1.05)), DARK, 4.0, 4.0), ("fore", (D.SK + "ae_avenue_marble.png", 0.96, 0.8, (1.0, 1.0, 1.02)), FORE, 8.0, 0.8, True)],
             glows=[(DARK, (170, 190, 255), 5.0, 0.16), (S.many([S.ell(48, 155, 1, 1), S.ell(26, 160, 1, 1), S.ell(98, 40, 1, 1), S.ell(118, 40, 1, 1)]), (255, 214, 150), 6.0, 0.3)])
K.install(globals(), SPEC, "Your foot goes in as far as the ankle, and then it holds. It's a cloud, and it's a big one. It rumbles. You don't hear it so much as sit on it. There's a small brass sign on a post, and it says, 'Quiet, Please.'", 8623, TREES, D.CLUTTER, spacing=10.0, grove_keep=0.35)
