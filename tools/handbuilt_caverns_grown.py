"""
Hand-built The Grown-Over City (200x200), level 60: what's under the Quiet Azeroth (docs/caverns_of_time_brief.md, 23 Dec 2026).

ORGRIMMAR, TWO HUNDRED YEARS ON. It's our own Orgrimmar to the tile (tools/handbuilt_orgrimmar.py: the hammer's print and the seven
cracks), and nobody ever knocked it down. They only got fewer. The rain filled up the market until it was a lake, the lake found its way
down the avenue to the gate, and there's an oak growing up through the middle of the lot that's older than the empty houses. If you know
the city then you'll know where you are the whole time, and that's the horrible part.

One light's on. It's in the Low Homes. There's an old orc there who still opens up his shop.

    The Drowned Market ... the hammer's print: a lake, with the Oak on its island (102,96)
    The Avenue ........... the river runs down it to the gate (100,130..195)
    The Low Homes ........ south-west: the Last Open Shop (44,150)
    The Cold Forges ...... the west: nobody's lit one since the war that never came
    The Quiet Lodge ...... north-west: the shamans' valley, and a pool that somebody still keeps clean
    The Roost ............ the north: wild wyverns, who think that it's theirs
    The Hall of Nobody ... north-east: a throne room with its roof off
    The Orchard .......... the east: the Cleft was dark, and then the roof fell in

HARD CONTRACTS (world/portal_manager.py)
  (100, 197) <-> The Quiet Azeroth (158,6)
  (34, 184) <-> Under the Drag
"""
from tools import caverns_kit as K
from tools import handbuilt_orgrimmar as OG
from tools.zone_shapes import ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/caverns/baked_grown"
NAME = "The Grown-Over City"
W, H = 200, 200
DOORS = {(100, 197): ("The Quiet Azeroth", (100, 191)), (34, 184): ("Under the Drag", (34, 179)), (44, 146): ("The Last Open Shop", (44, 150))}
START = (100, 191)
_F, _O, _P, _S = "feralas/ground/", "orgrimmar_city/materials/", "plaguelands/ground/", "sky/ground/"
GREEN = (1.0, 1.02, 0.88)
RED = (1.05, 0.95, 0.88)
SHEET = K.sheet(
    forest_floor=(_F + "fe_moss.png", 1.12, 0.85, GREEN), forest_grass=(_S + "sk_ruin_moss.png", 0.92, 0.72, GREEN), fern_floor=(_F + "fe_moss.png", 1.02, 0.8, GREEN), root_earth=("caverns/ground/cv_g2_25.png", 0.80, 1.0, (1.06, 0.92, 0.96)), needle_mulch=(_F + "fe_moss.png", 0.98, 0.85, GREEN),
    bluebell=("moonglade/ground/mg_petal_carpet.png", 1.0, 0.8, (1.05, 1.0, 0.9)), road_centre=("caverns/ground/cv_g2_26.png", 1.36, 1.0, (0.91, 1.07, 1.10)), road_edge=("caverns/ground/cv_g2_25.png", 1.12, 1.0, (0.92, 1.02, 1.14)), mossy_cobble=("caverns/ground/cv_g2_26.png", 1.20, 1.0, (0.91, 1.07, 1.10)), plaza_stone=("caverns/ground/cv_g2_26.png", 1.30, 1.0, (0.91, 1.07, 1.10)),
    rocky_ground=(_F + "fe_moss.png", 0.8, 0.8, GREEN), cliff_a=(_O + "vot_cliff_a.png", 0.8, 0.8, (1.0, 0.96, 0.9)), cliff_b=(_O + "vot_cliff_b.png", 0.76, 0.8, (1.0, 0.96, 0.9)),
    lake_shallow=("caverns/ground/cv_g2_28.png", 1.23, 1.0, (0.84, 1.08, 1.12)), lake_deep=("moonglade/ground/mg_lake_mid.png", 0.7, 0.75, (0.9, 1.05, 0.95)), stream_bed="moonglade/ground/mg_shallows_stone.png",
    beach=(_P + "pl_mossy_flag.png", 1.0, 0.8, RED), wet_sand=(_P + "pl_mossy_flag.png", 0.9, 0.8, RED), satyr_earth=("caverns/ground/cv_g2_25.png", 0.78, 1.0, (1.06, 0.92, 0.96)))
S = OG.S
LAND = OG._FLOOR + S.ell(34, 182, 7, 6, 0, 1.0, 250)
ROCK = S.outside(LAND)
#: the lake in the print of the hammer's head, and the oak's island
ISLE = S.ell(102, 97, 13, 9, 8, 1.4, 251)
QUAY = OG.HEAD - OG.HEAD.grow(-5.0)
LAKE = OG.HEAD.grow(-5.0) - ISLE - S.stroke([(102, 97), (92, 108), (84, 122)], 4.2, 0.6, seed=252) - S.stroke([(110, 94), (122, 88), (134, 88)], 4.2, 0.6, seed=253)
RIVER = S.stroke([(103, 112), (101, 126), (104, 140), (97, 154), (94, 168), (97, 180), (96, 192), (94, 206)], [4, 5, 6, 7, 6, 5, 5, 6], 1.0, seed=254) - S.stroke([(84, 150), (112, 148)], 4.0, 0, False) - S.stroke([(80, 174), (112, 173)], 4.0, 0, False)
POOL = OG.POOL + S.ell(166, 100, 7, 4, 10, 0.8, 255)
WATER = (LAKE + RIVER + POOL) & LAND
ROADS = {
    "avenue": ([(100, 198), (106, 184), (106, 168), (112, 150), (112, 130), (116, 118)], 3.0),
    "quay_e": ([(116, 118), (132, 112), (134, 92), (126, 72), (100, 74)], 2.4), "quay_w": ([(116, 118), (96, 124), (78, 122), (70, 104), (72, 84), (100, 74)], 2.4),
    "low": ([(78, 122), (64, 134), (48, 148), (38, 166), (34, 184)], 2.6), "pens": ([(130, 114), (142, 128), (160, 148), (170, 166)], 2.2), "forge": ([(70, 102), (52, 102), (30, 94)], 2.4),
    "wisdom": ([(74, 82), (60, 64), (44, 48)], 2.4), "wyvern": ([(97, 74), (92, 56), (92, 30)], 2.4), "honor": ([(126, 74), (142, 60), (162, 42)], 2.6), "cleft": ([(134, 94), (150, 100), (172, 94)], 2.2),
}
PETALS = S.many([S.ell(x, y, rx, ry, 0, 2.4, 260 + i) for i, (x, y, rx, ry) in enumerate(((36, 40, 12, 8), (168, 98, 16, 9), (158, 140, 12, 8), (90, 34, 10, 7), (24, 96, 9, 6)))]) & LAND
RUBBLE = S.many([S.ell(x, y, rx, ry, 0, 2.0, 270 + i) for i, (x, y, rx, ry) in enumerate(((44, 100, 13, 7), (160, 48, 14, 9), (126, 150, 8, 5), (60, 58, 9, 6), (52, 142, 10, 6)))]) & LAND
#: green on top of the rock as well, except where it's fallen away
CAP = ROCK.grow(-2.4)
SUNFALL = S.many([S.ell(102, 94, 18, 12), S.ell(170, 96, 14, 9), S.ell(46, 44, 12, 9), S.ell(160, 44, 14, 9)])

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 100, 196, 8, 6), ("ell", 34, 182, 5, 5)], fords=[], thicket=None,
                rock=ROCK, water=WATER, water_deep=1.8)
CLEARINGS = [(44, 150, 14, 10), (102, 97, 12, 8), (160, 44, 12, 8), (100, 188, 8, 6)]
LIFT, TINT = (1.03, 1.2), (1.0, 1.0, 0.95)
CAVES = {(44, 146): ("cv_open_shop", 11, 11), (34, 184): ("ent_door_stairs_down", 6, 5)}
NPC_POSITIONS = {"cvo_shopkeeper": (46, 152), "cvo_granddaughter": (40, 158), "cvo_ferry": (92, 122), "cvo_door_hunter": (108, 188), "cvo_beekeeper": (160, 104), "cvo_roostwife": (96, 40), "cvo_historian": (152, 52), "cvo_poolkeeper": (60, 46)}
SUBZONES = [
    ("The Gate That Fell In", 66, 168, 70, 32, None), ("The Avenue", 72, 118, 58, 50, None), ("The Drowned Market", 64, 64, 76, 54, None), ("The Low Homes", 16, 122, 56, 70, None), ("The Cold Forges", 8, 78, 54, 40, None),
    ("The Quiet Lodge", 10, 10, 56, 66, None), ("The Roost", 68, 2, 48, 60, None), ("The Hall of Nobody", 128, 14, 66, 56, None), ("The Orchard", 142, 76, 52, 42, None), ("The Open Pens", 136, 118, 56, 70, None),
]
NO_TREES = [(44, 152, 15, 11), (102, 97, 6, 4), (160, 44, 12, 9), (104, 186, 9, 10)]
CHEST_SPOTS = [(24, 26), (90, 16), (182, 28), (186, 106), (174, 172), (18, 88), (36, 130), (120, 168), (134, 20), (70, 178)]
TREES = {"big": [(K.STV + "stv_tree_buttress.png", 11), (K.STV + "stv_tree_vined.png", 11), (K.FE + "fe_giant_tree.png", 13)], "mid": [(K.STV + "stv_tree_vined.png", 9), (K.STV + "stv_tree_buttress.png", 8)],
         "small": [(K.FE + "fe_tree_fern.png", 5)], "woods": [(K.STV + "stv_tree_buttress.png", 10)]}
CLUTTER = [(0.010, 26, "mg_star_flowers", 3, K.MG), (0.020, 24, "mg_lupins", 3, K.MG), (0.014, 14, "fe_tree_fern", 4, K.FE)]


def dress(L):
    K.put(L, [("fe_giant_tree", 102, 96, 22)], nudge=1)
    # ---- the houses that are still standing, and what's growing on them
    old = [("orc_great_gatehouse", 120, 180, 15), ("orc_wall_tower", 82, 182, 12), ("orc_house_large", 84, 156, 10), ("orc_townhouse", 124, 146, 11), ("orc_covered_market", 134, 122, 9), ("orc_house_large", 34, 100, 10),
           ("ff_cold_forge", 44, 92, 7), ("moj_forge", 22, 90, 7), ("orc_townhouse", 60, 148, 11), ("plain_orc_house_a", 30, 142, 8), ("cv_ivy_hut", 36, 56, 8), ("orc_spirit_lodge", 28, 30, 11), ("cv_ivy_roost", 86, 22, 10),
           ("cv_ivy_roost", 104, 30, 10), ("cv_ivy_gate_tower", 176, 34, 11), ("cv_ivy_gate_tower", 146, 32, 11), ("moj_kodo_pen", 160, 156, 8), ("cv_ivy_great_hall", 180, 98, 14), ("cv_ivy_hut", 150, 142, 8)]
    K.put(L, old, nudge=5)
    K.put(L, [("wt_vine_curtain", 120, 178, 5), ("fe_vine_tangle", 84, 153, 5), ("fe_vine_tangle", 124, 142, 5), ("wt_vine_curtain", 34, 97, 5), ("fe_vine_tangle", 60, 144, 5), ("wt_vine_curtain", 28, 26, 5), ("fe_vine_tangle", 180, 94, 5), ("fe_vine_tangle", 86, 18, 5)], solid=False, nudge=0)
    # ---- the Last Open Shop: the one that's been looked after
    K.put(L, [("cv_shop_counter", 54, 154, 6), ("orc_town_well", 36, 152, 4), ("stv_cookfire_orc", 44, 156, 3), ("gs_lantern_post", 50, 150, 5), ("gs_lantern_post", 36, 146, 5), ("mg_garden_beds", 28, 160, 5), ("wt_rowboat", 90, 126, 4)], nudge=4)
    # ---- the Hall of Nobody
    K.put(L, [("uc_throne", 160, 34, 7), ("stv_war_banner", 152, 36, 5), ("stv_war_banner", 168, 36, 5), ("ud_broken_column", 150, 48, 5), ("ud_broken_column", 170, 48, 5), ("ud_broken_column", 156, 54, 4), ("orc_brazier", 164, 40, 3)], nudge=4)
    K.put(L, [("cv_ivy_statue", 112, 160, 9), ("cv_ivy_barricade", 110, 178, 6), ("cv_rain_drum", 144, 52, 5), ("cv_ivy_weapons", 38, 96, 4), ("cv_flower_cauldron", 28, 98, 4), ("cv_bone_signpost", 112, 168, 5), ("cv_anvil_tree", 50, 98, 7), ("cs_root_arch", 60, 116, 7), ("wt_root_arch", 140, 66, 8), ("sk_fruit_tree", 158, 94, 7), ("sk_fruit_tree", 170, 104, 7), ("sk_fruit_tree", 182, 106, 7), ("cv_ivy_statue", 158, 86, 8), ("mg_moonwell", 48, 40, 5)], nudge=5)


dress_module(globals(), SPEC, rock_h=5.0,
             ground=[("quay", ("caverns/ground/cv_g2_26.png", 1.30, 1.0, (0.91, 1.07, 1.10)), QUAY, 4.0, 1.2), ("isle", (_F + "fe_moss.png", 1.2, 0.9, GREEN), ISLE, 6.0, 1.0), ("rubble", ("caverns/ground/cv_g2_25.png", 0.84, 1.0, (1.06, 0.92, 0.96)), RUBBLE, 2.6, 4.0),
                     ("petal", ("moonglade/ground/mg_petal_carpet.png", 1.9, 0.9, (1.08, 1.0, 0.86)), PETALS, 2.4, 5.0)],
             floor=[("cap", ("caverns/ground/cv_g2_27.png", 0.87, 1.0, (1.13, 1.01, 0.75)), CAP)], glows=[(SUNFALL, (255, 240, 180), 12.0, 0.16), (S.ell(44, 150, 6, 5), (255, 190, 100), 9.0, 0.30)])
K.install(globals(), SPEC, "It's Orgrimmar. There's a river down the avenue and trees through the roofs, and somewhere there's one light on.", 9361, TREES, CLUTTER, spacing=6.2, grove_keep=0.75)
