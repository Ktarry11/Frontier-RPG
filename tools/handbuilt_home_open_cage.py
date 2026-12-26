"""
Hand-built The Open Cage (208x200), level 14-18, hung in the sky off Caelora between the Gilded Canopy and the Lenswold (docs/open_cage_brief.md, 24 Dec 2026).

THE PLACE. It's an aviary, and it's half a mile across. The old Aetherians hung a garden in the sky, and they put a dome of gold bars over the top of it, to keep one bird in. There's a lawn, and there's a wood, and there's a promenade right across
the middle, and there's a pool for looking at herself in and another one for her bath. The ribs of the dome come down between them, and you can walk along those. The door's open, and whatever lived in it has gone.

Everybody who lives here has their own names for it, and they're all out of a birdcage.

    The Hook ................ the crown gate, at the top (104,16): out to the Lenswold
    The Swing ............... the middle (104,76): a round terrace, with a nest on it as big as a house
    The Mirror .............. the pool, west (56,76)      The Bell ............ the bell tower, east (152,76): you can climb up inside it
    The Seed Dish ........... the promenade's west end (28,118)
    The Perch ............... right across (y 118)      The Water Dish ...... the east end (180,118)
    The Open Door ........... south-east (192,146): a gate as high as a hill, swung out over nothing, and the way to the Gilded Canopy
    Husk .................... the lower lawn (104,176): the village
    The Feather ............. the west of it (44,176): one of hers      The Cuttlebone ...... the east of it (160,176)

HARD CONTRACTS (world/homebrew_zones.py)
  (199, 141) <-> The Gilded Canopy      (104, 10) <-> The Lenswold      (104, 68) <-> The Clutch      (152, 68) <-> Inside the Bell
"""
from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/open_cage/baked"
NAME = "The Open Cage"
REGION = "Caelora - The Open Cage"
W, H = 208, 200
CANOPY, LENS, CLUTCH, BELL = "The Gilded Canopy", "The Lenswold", "The Clutch", "Inside the Bell"
DOORS = {(199, 141): (CANOPY, (196, 147)), (104, 10): (LENS, (104, 16)), (104, 68): (CLUTCH, (104, 75)), (152, 68): (BELL, (152, 75))}
CAVES = {(199, 141): ("ent_gate_rope_bridge", 7, 7), (104, 10): ("ent_gate_ae_crystal_pylons", 8, 8), (104, 68): ("caverns/props/cv_first_egg", 10, 10), (152, 68): ("ent_sea_bell_post", 9, 9)}
START = (196, 147)
_S, _C, _P = "sky/ground/", "caelora/ground/", "plaguelands/ground/"
SHEET = K.sheet(
    forest_floor=(_C + "cs_roost_straw.png", 1.0, 0.9, (1.0, 1.0, 0.98)), forest_grass=(_S + "sk_gold_grass.png", 0.94, 0.75, (1.0, 1.0, 0.96)), fern_floor=(_S + "sk_spring_grass.png", 0.95, 0.9, (1.0, 1.0, 0.98)),
    root_earth=(_C + "cs_petal_earth.png", 1.0, 0.9, (1.0, 1.0, 1.0)), needle_mulch=(_S + "vy_nest_floor.png", 1.05, 0.9, (1.04, 1.0, 0.96)), bluebell=(_C + "cs_gold_moss_flowers.png", 1.0, 0.9, (1.0, 1.0, 1.0)),
    road_centre=(_C + "cs_cart_track.png", 1.0, 0.9, (1.0, 0.98, 0.94)), road_edge=(_C + "cs_camp_straw.png", 0.96, 0.9, (1.0, 0.98, 0.94)),
    lake_shallow=(_S + "sk_river_shallows.png", 1.0, 1.0, (0.96, 1.0, 1.06)), lake_deep=(_S + "sk_lake_deep.png", 1.0, 1.0, (0.96, 1.0, 1.06)), stream_bed=_S + "sk_river_shallows.png",
    beach=(_S + "ae_marble_cobbles.png", 1.0, 0.9, (1.0, 1.0, 1.0)), wet_sand=(_S + "ae_marble_cobbles.png", 0.94, 0.9, (1.0, 1.0, 1.02)), rocky_ground=(_C + "cs_camp_straw.png", 0.9, 0.9, (1.0, 1.0, 1.0)),
    cliff_a=(_S + "sk_cloud_sun.png", 0.95, 1.0, (1.0, 1.0, 1.0)), cliff_b=(_S + "sk_cloud_sun.png", 0.95, 1.0, (1.0, 1.0, 1.0)), satyr_earth=(_C + "cs_petal_earth.png", 1.0, 0.9, (1.0, 1.0, 1.0)))
CX = 104
S = Shapes(W, H, 451)
GARDEN = S.poly([(84, 8), (124, 8), (150, 22), (174, 44), (190, 72), (198, 100), (200, 126), (196, 152), (200, 172), (186, 192), (150, 197), (104, 194), (58, 197), (22, 192), (8, 172), (12, 150), (8, 126), (10, 100), (18, 72), (34, 44), (58, 22)], 0.6, 4, seed=1)
RIM = GARDEN - GARDEN.grow(-5)
#: the ribs of the dome, from the crown down to the wall
RIBS = [[(98, 22), (74, 34), (50, 52), (32, 78), (18, 104)], [(100, 26), (84, 46), (76, 70), (72, 94), (70, 116)], [(108, 26), (124, 46), (132, 70), (136, 94), (138, 116)], [(110, 22), (134, 34), (158, 52), (176, 78), (190, 104)], [(70, 122), (62, 140), (40, 160), (24, 184)], [(138, 122), (146, 140), (168, 160), (184, 184)]]
BARS = S.many([S.stroke(p, 5.0, 0.1, seed=2 + i) for i, p in enumerate(RIBS)])
HOOK = S.ell(CX, 16, 15, 10, 0, 0.3, 10)
PERCH = S.rect(12, 112, 196, 124, 0.3, 11) + S.ell(CX, 118, 14, 11, 0, 0.3, 12)
NEST = S.ell(CX, 76, 19, 15, 0, 1.2, 16)
SWING = S.ell(CX, 76, 26, 21, 0, 0.4, 15)
CHAIN = S.rect(CX - 4, 94, CX + 4, 112, 0.1, 17) + S.rect(CX - 4, 24, CX + 4, 60, 0.1, 18)
MIRROR = S.ell(54, 74, 12, 14, 0.2, 0.8, 19)
BELLTOP = S.ell(152, 77, 17, 17, 0, 0.3, 20)
SEED = S.ell(28, 118, 17, 14, 0, 0.8, 21)
DISH = S.ell(180, 118, 17, 14, 0, 0.5, 22)
WATERD = S.ell(181, 115, 11, 7, 0, 0.8, 23) + S.ell(54, 72, 9, 10, 0.2, 0.8, 30)
TRAY = S.poly([(66, 152), (142, 152), (152, 172), (140, 190), (68, 190), (56, 172)], 1.4, True, seed=24)
DOOR = S.rect(184, 142, 208, 151, 0.1, 25) + S.ell(198, 145, 9, 8, 0, 0.2, 26)
LAND = GARDEN + DOOR
AIR = S.rect(-20, -20, 230, 220) - LAND
GROVES = S.many([S.ell(x, y, a, b, r, 1.8, 90 + i) for i, (x, y, a, b, r) in enumerate([(66, 36, 7, 5, -0.6), (142, 36, 7, 5, 0.6), (34, 92, 7, 6, 0), (178, 90, 6, 6, 0), (88, 102, 6, 4, 0), (122, 100, 6, 4, 0), (30, 144, 9, 6, 0), (172, 156, 6, 5, 0), (164, 134, 8, 4, 0), (48, 134, 7, 4, 0), (90, 40, 5, 6, 0), (118, 40, 5, 6, 0)])])
BEDS = S.many([S.ell(x, y, a, b, 0, 1.8, 110 + i) for i, (x, y, a, b) in enumerate([(66, 60, 6, 5), (142, 58, 5, 4), (104, 138, 18, 6), (36, 78, 5, 6), (160, 104, 9, 4), (54, 102, 9, 4), (160, 146, 6, 4)])])
#: hers. It's forty tiles long, and it's one of the small ones
FEATHER = S.poly([(20, 181), (27, 173), (40, 167.5), (55, 165.5), (68, 168), (76, 171), (66, 178), (52, 184), (36, 187), (25, 186)], 0.5, seed=27) - S.many([S.stroke(p, 1.1, 0.1, seed=40 + i) for i, p in enumerate(
    ([(41, 164), (47, 173)], [(60, 188), (54, 178.5)], [(33, 191), (31, 182)]))])
QUILL = S.stroke([(12, 182), (30, 179), (50, 176), (74, 171)], [1.6, 1.3, 1.0, 0.5], 0.05, seed=28)
WHITE = S.ell(164, 176, 25, 9, -10, 1.2, 29)
GOLD = BARS + HOOK + CHAIN + DOOR + RIM
ROADS = {"tray": ([(20, 163), (60, 162), (104, 165), (150, 163), (188, 160), (194, 148)], 2.2), "down": ([(104, 124), (104, 144), (104, 165)], 2.2)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=AIR, water=WATERD, water_deep=2.4, wood=GROVES, clear=TRAY.grow(-2) + PERCH + SWING + BELLTOP)
CLEARINGS = [(196, 147, 8, 6), (104, 16, 8, 6), (104, 174, 26, 14), (104, 76, 16, 10)]
TRODDEN = [(104, 174, 20, 9)]
LIFT, TINT = (1.10, 1.24), (1.0, 0.99, 0.97)
NPC_POSITIONS = {
    "oc_innkeeper": (104, 169), "oc_shop": (92, 173), "oc_smith": (117, 172), "oc_mayor": (104, 180), "oc_feeder": (96, 84), "oc_door": (188, 154), "oc_bather": (170, 122), "oc_seed": (34, 124), "oc_mirror": (56, 88), "oc_ringer": (144, 88),
    "oc_quill": (56, 182), "oc_hill": (150, 168), "oc_hook": (110, 20), "oc_nurse": (112, 184), "oc_tailor": (88, 182), "oc_perch": (104, 122), "oc_kid": (124, 180),
}
SUBZONES = [
    ("The Hook", 84, 2, 40, 28, None), ("The Swing", 77, 58, 54, 34, None), ("The Mirror", 36, 54, 40, 44, None), ("The Bell", 132, 52, 42, 44, None), ("The Seed Dish", 6, 100, 44, 36, None),
    ("The Water Dish", 160, 100, 44, 36, None), ("The Perch", 50, 106, 110, 24, None), ("The Open Door", 178, 136, 30, 20, None), ("Husk", 80, 156, 50, 42, None), ("The Feather", 6, 154, 72, 42, None), ("The Cuttlebone", 132, 154, 72, 42, None),
]
NO_TREES = [(196, 146, 12, 9), (104, 14, 14, 11), (104, 174, 28, 18), (104, 74, 14, 12), (152, 74, 12, 12)]
CHEST_SPOTS = [(44, 70), (120, 72), (162, 86), (18, 112), (190, 124), (18, 172), (70, 188), (190, 172), (136, 190)]
_AS = "assets/tiles/ashenvale/props/"
_SKP = K.K.T + "sky/props/"
TREES = {"big": [(_SKP + "sk_gold_tree.png", 9), (_SKP + "sk_sky_birch.png", 9)], "mid": [(_SKP + "sk_fruit_tree.png", 7)], "small": [(_SKP + "sk_bellflowers.png", 3)], "woods": [(_SKP + "sk_gold_tree.png", 8)]}
CLUTTER = [(0.016, 18, "sk_bellflowers", 3, _SKP), (0.018, 16, "br_golden_grass_tuft", 3, K.K.T + "barrens/props/")]


def dress(L):
    # ---- the wall of it: a gold spire at the foot of every bar, and a lamp here and there along the ribs
    K.put(L, [("ps_wardstone", x, y, 9) for x, y in ((60, 24), (36, 46), (20, 74), (12, 102), (14, 150), (12, 176), (56, 194), (150, 194), (194, 176), (194, 102), (188, 74), (172, 46), (148, 24))], solid=False, nudge=3)
    K.put(L, [("gs_lantern_post", x, y, 5) for x, y in ((60, 46), (82, 62), (128, 62), (148, 46), (76, 100), (134, 100), (56, 146), (152, 146), (84, 110), (124, 110))], solid=False, nudge=2)
    # ---- the crown gate
    K.put(L, [("spirit_brazier", 95, 15, 3), ("spirit_brazier", 113, 15, 3), ("fe_hippogryph_nest", 97, 21, 3)], nudge=3)
    # ---- the high nest: what's left of everybody else's nest
    K.put(L, [("wt_wyvern_nest", 88, 72, 5), ("den_eggshell_pile", 118, 82, 4), ("cs_bird_nest", 122, 72, 5), ("st_harpy_nest", 84, 82, 4), ("den_eggshell_pile", 92, 67, 3), ("wt_harpy_nest", 114, 88, 4), ("ip_grain_sacks", 101, 88, 3)], nudge=4)
    # ---- the mirror pool
    K.put(L, [("cv_court_mirror", 42, 74, 5), ("gz_mirror_monolith", 66, 72, 5), ("sf_egg_cluster", 48, 86, 3)], nudge=4)
    # ---- the bell tower
    K.put(L, [("sk_temple_bell", 140, 84, 7), ("stv_ships_bell", 164, 84, 4), ("sn_rope_coil", 146, 90, 3), ("stv_rope_coil", 160, 90, 3)], nudge=4)
    # ---- the seed court: hills of it
    K.put(L, [("cs_haystack", 20, 112, 5), ("ek_haystack", 36, 110, 5), ("ip_grain_sacks", 24, 126, 4), ("wt_seed_pod", 40, 118, 4), ("wt_seed_pod", 16, 120, 5), ("ip_crates_sacks", 30, 130, 3), ("cs_haystack", 28, 108, 4)], nudge=4)
    # ---- the bathing pool
    K.put(L, [("ip_bench", 172, 126, 3), ("na_clothes_nest", 190, 124, 3), ("wt_rope_post", 184, 127, 3)], nudge=4)
    # ---- the promenade: scratched, all the way along
    K.put(L, [("nb_eagle_perch", 66, 114, 5), ("dw_crow_perch", 84, 122, 5), ("dh_hawk_perch", 124, 114, 5), ("nb_eagle_perch", 142, 122, 5), ("sk_column_nest", 104, 111, 5)], nudge=4)
    # ---- the door
    K.put(L, [("cv_court_cage", 188, 148, 4)], nudge=3)
    # ---- Husk: houses made of a birdcage's litter
    K.put(L, [("cs_sky_roost", 104, 165, 11), ("cs_granary", 84, 172, 9), ("vy_nest_bowl", 126, 172, 8), ("cs_hanging_house", 80, 190, 8), ("cs_patched_cottage", 132, 190, 7)], road_ok=True, nudge=4)
    K.put(L, [("cs_haystack", 92, 192, 4), ("cs_bough_swing", 128, 184, 6), ("goods_table", 98, 176, 3), ("goods_table", 110, 177, 3), ("ip_grain_sacks", 88, 177, 3), ("ip_crates_sacks", 121, 176, 3), ("wt_seed_pod", 96, 188, 4),
              ("cs_crystal_birdcage", 112, 189, 3), ("den_eggshell_pile", 70, 191, 4), ("wt_seed_pod", 76, 160, 5), ("cs_haystack", 136, 162, 5), ("ip_grain_sacks", 14, 164, 4), ("wt_seed_pod", 192, 164, 5), ("cs_bird_nest", 14, 186, 5), ("ek_haystack", 194, 186, 5), ("gs_lantern_post", 96, 166, 5), ("gs_lantern_post", 112, 166, 5), ("gs_lantern_post", 92, 187, 5), ("gs_lantern_post", 120, 187, 5), ("na_clothes_nest", 84, 186, 3)], nudge=5)
    # ---- the feather, and what she kept her beak sharp on
    K.put(L, [("uf_blueprint_lectern", 60, 186, 3), ("wt_rope_post", 24, 190, 3), ("sn_rope_coil", 30, 189, 3)], nudge=4)
    K.put(L, [("na_rope_cart", 152, 164, 4), ("den_eggshell_pile", 184, 172, 4), ("ip_grain_sacks", 142, 178, 3)], nudge=4)


dress_module(globals(), SPEC, rock_h=1.0, chasm_d=3.2, dark=0.0,
             floor=[("cloud", (_S + "sk_cloud_sun.png", 0.98, 1.0, (0.96, 0.99, 1.06)), AIR)],
             ground=[("gold", (_S + "ae_bronze_floor.png", 0.90, 0.70, (1.04, 0.99, 0.88)), GOLD - SWING - PERCH - BELLTOP - SEED - DISH, 9.0, 0.7, True), ("wood", (_C + "cs_heartwood_boards.png", 0.86, 0.72, (1.0, 0.98, 0.96)), PERCH - SEED - DISH, 8.0, 0.7, True),
                     ("swing", (_C + "cs_platform_planks.png", 1.0, 0.9, (1.0, 1.0, 1.0)), SWING - NEST, 8.0, 0.7, True), ("nest", (_S + "vy_nest_floor.png", 1.12, 0.95, (1.06, 1.0, 0.92)), NEST, 9.0, 1.6, True),
                     ("glass", (_S + "ae_glass_walk.png", 0.92, 0.72, (1.0, 1.0, 1.02)), MIRROR, 9.0, 0.9, True), ("bronze", (_S + "ae_bronze_floor.png", 0.96, 1.0, (1.0, 0.94, 0.86)), BELLTOP, 9.5, 0.7, True),
                     ("seed", (_C + "cs_white_scree.png", 1.0, 0.9, (1.12, 0.94, 0.58)), SEED, 9.0, 1.6, True), ("rimw", (_S + "ae_marble_cobbles.png", 1.0, 0.9, (1.0, 1.0, 1.02)), DISH, 9.0, 0.8, True),
                     ("beds", (_C + "cs_gold_moss_flowers.png", 1.05, 0.9, (1.0, 1.0, 1.0)), BEDS, 5.0, 3.0), ("yard", (_C + "cs_petal_earth.png", 1.0, 0.9, (1.0, 1.0, 1.0)), TRAY, 5.0, 3.0), ("down", (_S + "vy_down_floor.png", 1.08, 0.9, (1.0, 1.0, 1.04)), FEATHER, 9.0, 1.8, True), ("quill", (_C + "cs_marble_grid.png", 1.06, 0.5, (1.0, 0.98, 0.92)), QUILL, 12.0, 0.4, True),
                     ("white", (_C + "cs_white_gravel.png", 1.12, 0.6, (1.0, 1.0, 1.0)), WHITE, 9.0, 3.0, True)],
             glows=[(GOLD, (255, 214, 120), 2.2, 0.10), (S.many([S.ell(96, 167, 1, 1), S.ell(112, 167, 1, 1), S.ell(92, 188, 1, 1), S.ell(120, 188, 1, 1)]), (255, 200, 120), 6.0, 0.3)])
K.install(globals(), SPEC, "It's a garden in the sky, and somebody's put gold bars over the whole of it. They come up out of the walls, as thick as towers, and they go up through the clouds, and they meet. There's a promenade, and a pool, and a nest as big as a house. There's nobody in it. The gate's as high as a hill, and it's open.", 4517, TREES, CLUTTER, spacing=8.5, grove_keep=0.45)
