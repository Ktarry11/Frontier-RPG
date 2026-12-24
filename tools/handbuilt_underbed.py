"""
Hand-built The Underbed (200x156), level 9-14, under Durotar and the Barrens (docs/underbed_brief.md, 24 Dec 2026).

THE DRAWING. When the Integration came the Southfury fell through its own bed. The bed landed down here, the whole of it, bends and sandbars and boats, and the water
stayed up. So this is a river with the river taken out: you walk along the bottom, round the bends, and when you look up there's the Southfury going by, with
the sun coming down through it and the fish going over. The map IS the river's shape: one long snake of dry bed from the east bank to the west, with an old
oxbow in the north that it's cut itself off from.

    The Near Bank ........ the east (194,96): up a hundred steps of mud to Durotar
    The Sandbars ......... the first bend, south-east: long ribs of sand
    Keel-Up .............. the middle bend (104,40): the ferry came down upside down, and there's a town in it
    The Hanging Reeds .... the way down from there: they grow out of the roof
    The Drip ............. the south-west bend (56,118): the one place that the river's still coming through
    The Pumps ............ the north-west (30,30), where the oxbow was: the Venture Co., and pipes that go up
    The Far Bank ......... the west (6,96): up to the Barrens

HARD CONTRACTS (world/portal_manager.py)
  (196, 96) <-> Durotar        (4, 96) <-> Central Barrens
  (30, 16) <-> The Pumphouse   (152, 136) <-> The Long Drop
"""
from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/underbed/baked"
NAME = "The Underbed"
REGION = "Kalimdor - Under the Southfury"
W, H = 200, 156
DOORS = {(196, 96): ("Durotar", (190, 96)), (4, 96): ("Central Barrens", (10, 96)), (30, 16): ("The Pumphouse", (30, 22)), (152, 136): ("The Long Drop", (152, 131))}
CAVES = {(196, 96): ("ent_exit_salt_shaft", 7, 8), (4, 96): ("ent_exit_salt_shaft", 7, 8), (30, 16): ("ent_venture_mine", 10, 9), (152, 136): ("ent_sinkhole_stairs", 7, 6)}
START = (190, 96)
_M, _A = "moonglade/ground/", "azshara/ground/"
SHEET = K.sheet(
    forest_floor=(_A + "az_wet_sand.png", 1.0, 0.9, (1.0, 0.98, 0.9)), forest_grass=(_A + "az_shell_silt.png", 0.92, 0.9, (0.98, 1.0, 0.94)), fern_floor=(_A + "az_kelp_floor.png", 0.95, 0.8, (0.98, 1.02, 0.9)),
    root_earth=(_M + "mg_mud_shore.png", 0.95, 0.9, (1.0, 0.98, 0.92)), needle_mulch=(_A + "az_wet_sand.png", 0.92, 0.9, (1.0, 0.98, 0.9)), bluebell=(_M + "mg_moss.png", 1.05, 1.0, (0.96, 1.04, 0.92)),
    road_centre=(_M + "mg_river_stones.png", 1.05, 0.8, (1.06, 1.0, 0.9)), road_edge=(_M + "mg_pebbles.png", 1.0, 0.8, (1.04, 1.0, 0.92)),
    lake_shallow=(_M + "mg_shallows_stone.png", 1.0, 1.0, (0.94, 1.04, 1.04)), lake_deep=(_M + "mg_lake_mid.png", 0.9, 1.0, (0.9, 1.02, 1.06)),
    stream_bed=_M + "mg_river_stones.png", beach=(_M + "mg_pebbles.png", 1.0, 0.8, (1.0, 1.0, 1.0)), wet_sand=(_A + "az_shell_beach.png", 0.95, 0.9, (1.0, 1.0, 1.0)),
    rocky_ground=(_M + "mg_pebbles.png", 0.9, 0.8, (1.0, 0.98, 0.94)), cliff_a=(_A + "az_dig_earth.png", 0.62, 0.9, (1.02, 0.96, 0.92)), cliff_b=(_A + "az_dig_earth.png", 0.54, 0.9, (1.0, 0.96, 0.94)),
    satyr_earth=(_M + "mg_mud_shore.png", 0.8, 0.9, (1.0, 0.98, 0.94)))
ROADS = {
    "in": ([(198, 96), (184, 96), (172, 104), (160, 116)], 2.4),
    "bend1": ([(160, 116), (146, 120), (134, 108), (130, 86), (128, 64), (118, 50), (104, 46)], 2.4),
    "drop": ([(146, 120), (152, 134)], 1.8),
    "bend2": ([(104, 46), (88, 52), (80, 70), (76, 92), (68, 108), (56, 112)], 2.4),
    "drip": ([(56, 112), (42, 112), (28, 104), (16, 97), (2, 96)], 2.4),
    "pumps": ([(88, 52), (72, 40), (56, 34), (42, 32), (30, 26), (30, 14)], 2.2),
    "works": ([(42, 32), (38, 48), (30, 56)], 1.8),
}
S = Shapes(W, H, 211)
#: the river's old course, which is all the ground there is
COURSE = S.stroke([(208, 96), (186, 96), (170, 106), (152, 120), (136, 108), (130, 84), (126, 60), (104, 42), (84, 54), (78, 78), (72, 100), (54, 116), (34, 108), (18, 97), (-8, 96)],
                  [11, 13, 20, 24, 22, 17, 19, 29, 20, 17, 19, 27, 20, 13, 11], 2.4, seed=1)
OXBOW = S.stroke([(84, 44), (66, 36), (46, 30), (30, 28), (22, 40), (28, 54), (40, 56)], [10, 10, 13, 17, 13, 12, 9], 1.8, seed=2)
HOLE = S.ell(152, 134, 9, 8, 0, 1.0, 3)
BED = COURSE + OXBOW + HOLE
#: what the river left standing in it: islands of old bank
ISLES = S.many([S.stroke([(140, 122), (152, 112), (164, 108)], [2, 3.6, 2], 1.0, seed=4), S.ell(104, 64, 7, 4, 10, 1.0, 5), S.stroke([(74, 66), (82, 74)], [2.4, 2.4], 0.8, seed=6), S.ell(66, 122, 5, 3.4, -20, 0.8, 7),
                S.ell(38, 42, 5.4, 4, 20, 0.8, 8), S.ell(130, 96, 3.2, 4.6, 0, 0.8, 9), S.stroke([(30, 118), (40, 121)], 2.0, 0.6, seed=10)])
ROCK = (S.rect(-20, -20, 220, 176) - BED) + ISLES
POOL = S.ell(50, 118, 11, 7.4, 0, 1.6, 11)
TRICKLE = S.stroke([(60, 114), (70, 102), (77, 84), (80, 64)], [1.6, 1.3, 1.1, 0.5], 0.7, seed=12)
SUMP = S.ell(24, 44, 5, 6, 0, 0.8, 13)
PUDDLES = S.many([S.ell(170, 98, 4, 2, 0, 0.4, 14), S.ell(140, 104, 3.4, 2, 0, 0.4, 15), S.ell(118, 36, 4, 2.2, 0, 0.4, 16)])
WATER = POOL + TRICKLE + SUMP + PUDDLES
#: sandbars: long ribs laid along the first bend, the way that water leaves them
BARS = S.many([S.stroke([(176 - 7 * i, 90 + 2.2 * i), (166 - 7 * i, 104 + 2.6 * i), (164 - 7.4 * i, 118 + 1.6 * i)], [0.5, 1.7, 0.5], 0.4, seed=20 + i) for i in range(6)])
MUD = S.many([S.ell(76, 88, 13, 12, 0, 1.6, 30), S.ell(82, 64, 10, 10, 0, 1.6, 31), S.ell(62, 108, 12, 8, 0, 1.6, 32)])
SHINGLE = S.ell(104, 40, 26, 15, 0, 2.0, 33)
OIL = S.many([S.ell(30, 34, 13, 9, 0, 1.6, 34), S.ell(32, 52, 9, 6, 0, 1.2, 35)])

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 2, "south": 2},
                gaps=[("ell", 196, 96, 9, 8), ("ell", 4, 96, 9, 8), ("ell", 30, 17, 9, 10), ("ell", 152, 135, 8, 8)], fords=[], thicket=None, rock=ROCK,
                water=WATER - S.stroke([(76, 96), (68, 108)], 3.2, 0, False), water_deep=3.0)
CLEARINGS = [(190, 96, 9, 8), (104, 42, 22, 13), (30, 28, 12, 9)]
BLUEBELL_PATCHES = [(134, 82, 8, 9), (92, 60, 8, 6)]
TRODDEN = [(104, 46, 16, 7), (30, 34, 10, 7)]
LIFT, TINT = (1.0, 1.16), (0.92, 1.02, 1.06)
NPC_POSITIONS = {
    "ub_ferryman": (184, 100), "ub_innkeeper": (104, 40), "ub_shop": (92, 38), "ub_smith": (118, 44), "ub_fisher": (112, 50), "ub_captain": (98, 48), "ub_cook": (88, 46), "ub_teller": (122, 38),
    "ub_mudlark": (110, 34), "ub_listener": (60, 106), "ub_deserter": (66, 40), "ub_scout": (20, 100), "ub_guard": (126, 58), "ub_bell": (96, 34), "ub_smuggler": (134, 100), "ub_naturalist": (156, 104),
}
SUBZONES = [
    ("The Near Bank", 176, 82, 24, 26, None), ("The Sandbars", 134, 92, 42, 46, None), ("The Narrows", 112, 60, 36, 32, None), ("Keel-Up", 78, 22, 52, 34, None), ("The Hanging Reeds", 64, 56, 34, 44, None),
    ("The Drip", 30, 100, 46, 34, None), ("The Far Bank", 0, 82, 30, 26, None), ("The Pumps", 12, 12, 48, 50, None), ("The Oxbow", 60, 26, 18, 22, None),
]
NO_TREES = [(190, 96, 10, 9), (104, 42, 27, 16), (30, 30, 20, 26), (50, 118, 12, 9), (152, 134, 10, 9), (8, 96, 12, 9)]
CHEST_SPOTS = [(176, 112), (146, 104), (124, 78), (82, 86), (36, 116), (44, 26), (22, 52), (140, 128)]
TREES = {"big": [(K.AZ + "az_giant_clam.png", 5), (K.FE + "fe_sea_stack.png", 9)], "mid": [(K.FE + "fe_river_boulders.png", 5), (K.FE + "fe_driftwood.png", 4), (K.FE + "fe_reeds.png", 5)],
         "small": [(K.FE + "fe_reeds.png", 4), (K.FE + "fe_moss_boulder.png", 3)], "woods": [(K.FE + "fe_reeds.png", 5)]}
CLUTTER = [(0.012, 22, "fe_reeds", 4, K.FE), (0.020, 16, "fe_driftwood", 3, K.FE), (0.027, 14, "fe_river_boulders", 4, K.FE), (0.033, 12, "stv_fish_bones", 2, K.STV)]


def dress(L):
    # ---- the Near Bank: a landing stage with nothing to land on
    K.put(L, [("stv_rowboat", 178, 90, 4), ("ent_side_logs_a", 186, 104, 4), ("wt_rowboat", 172, 112, 4), ("stv_anchor", 168, 92, 4)])
    # ---- the Sandbars: boats where the water put them down
    K.put(L, [("az_wreck_prow", 146, 128, 9), ("stv_rowboat", 158, 124, 4), ("wt_rowboat", 138, 118, 4), ("grotto_ship_wheel", 128, 112, 4), ("fe_sea_stack", 166, 122, 8), ("grotto_barrel_stack", 134, 124, 4)])
    # ---- Keel-Up: the ferry, bottom side up, with lamps in the portholes, and what's been built in its lee
    K.put(L, [("ent_shipwreck_hull", 104, 34, 17)], nudge=3, road_ok=True)
    K.put(L, [("orc_house_small", 88, 36, 8), ("orc_house_small", 122, 34, 8), ("wt_ruined_hut", 92, 52, 6), ("pw_drying_net", 114, 52, 5)], nudge=6)
    K.put(L, [("pw_drying_net", 82, 42, 4), ("pw_lobster_pots", 118, 50, 3), ("stv_cookfire_orc", 96, 44, 3), ("gs_lantern_post", 98, 40, 5), ("gs_lantern_post", 112, 42, 5), ("gs_lantern_post", 124, 50, 5), ("gs_lantern_post", 84, 48, 5),
              ("rf_supply_crates", 126, 44, 3), ("goods_table", 90, 42, 3), ("pw_outrigger", 128, 40, 4), ("stv_barrel_stack_orc", 110, 32, 3)], nudge=5)
    # ---- the Hanging Reeds, and the Drip with its stones worn round
    K.put(L, [("wt_vine_curtain", 74, 78, 6), ("wt_vine_curtain", 84, 82, 6), ("wt_vine_curtain", 70, 90, 6), ("wt_moss_curtain", 80, 98, 5), ("wt_vine_curtain", 88, 66, 6), ("den_glow_mushrooms", 70, 74, 4), ("den_glow_mushrooms", 86, 92, 4)])
    K.put(L, [("mg_sunken_stone", 50, 116, 5), ("wt_branch_falls", 48, 108, 9), ("fe_moss_boulder", 62, 118, 4), ("mg_cup_boulder", 38, 114, 4)], shore_ok=True)
    # ---- the Pumps: pipes, and what comes out of them
    K.put(L, [("uc_pipe_cluster", 40, 24, 5), ("sg_wellhead", 22, 30, 6), ("sg_wellhead", 38, 54, 6), ("ab_crane", 46, 38, 7), ("rf_ore_cart", 34, 40, 3), ("goods_table", 44, 30, 3), ("uc_copper_still", 20, 54, 5), ("rf_supply_crates", 50, 26, 3), ("gs_lantern_post", 26, 24, 5)])


dress_module(globals(), SPEC, rock_h=3.2,
             ground=[("bars", (_M + "mg_island_sand.png", 1.05, 0.9, (1.04, 1.0, 0.9)), BARS, 6.0, 1.0, True), ("mud", (_M + "mg_mud_shore.png", 0.86, 0.9, (1.0, 0.98, 0.92)), MUD, 3.0, 3.0, True),
                     ("shingle", (_M + "mg_pebbles.png", 1.02, 0.8, (1.04, 1.0, 0.94)), SHINGLE, 3.0, 2.4, True), ("oil", ("deadwind/ground/dw_rust_sludge.png", 0.7, 0.8), OIL, 4.0, 2.0, True)],
             glows=[(POOL, (150, 220, 235), 4.0, 0.3), (S.many([S.ell(98, 38, 1, 1), S.ell(112, 40, 1, 1), S.ell(104, 40, 3, 1), S.ell(96, 43, 1, 1), S.ell(124, 48, 1, 1), S.ell(84, 46, 1, 1)]), (255, 190, 100), 7.0, 0.42),
                    (S.many([S.ell(70, 74, 1, 1), S.ell(86, 92, 1, 1)]), (110, 190, 255), 5.0, 0.36), (OIL, (220, 255, 120), 1.6, 0.08)])
K.install(globals(), SPEC, "You're on the bottom of a river. The river's still up there, going by over your head, and there's a fish looking down at you.", 9411, TREES, CLUTTER, spacing=7.6, grove_keep=0.45)
