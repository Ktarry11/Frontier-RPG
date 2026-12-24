"""
Hand-built The Open Cage (208x200), level 14-18, hung in the sky off Caelora between the Gilded Canopy and the Lenswold (docs/open_cage_brief.md, 24 Dec 2026).

THE DRAWING. It's a birdcage. You can see the whole of it on the map: the hook at the top, the gold bars coming down off it, a perch across the middle, a swing, a mirror, a
bell, a dish of seed and a dish of water, and a tray at the bottom for what falls. The bars are roads, seven tiles across. The door's open, and whatever lived in it has gone.

    The Hook ................ the top (104,16): out to the Lenswold
    The Swing ............... the middle (104,76): hung off the hook on two ropes, with a nest on it
    The Mirror .............. west (56,76)              The Bell ............ east (152,76): you can climb up inside it
    The Seed Dish ........... the perch's west end (28,118)
    The Perch ............... right across (y 118)      The Water Dish ...... the east end (180,118)
    The Open Door ........... south-east (192,146): the door itself, swung out over nothing, and the way to the Gilded Canopy
    Husk .................... the middle of the tray (104,176): the village
    The Feather ............. the west of the tray (44,176): one of hers      The Cuttlebone ...... the east of it (160,176)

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
#: the bars, each one from the hook down to the tray: how far out it stands where it's straight
OUT = {"west": -84, "midwest": -48, "mideast": 48, "east": 84}


def _bar(dx, foot=166):
    return [(CX + dx * f, y) for f, y in ((0.0, 17), (0.30, 21), (0.60, 31), (0.84, 48), (0.97, 70), (1.0, 92), (1.0, 118), (1.0, foot))]


S = Shapes(W, H, 451)
BARS = S.many([S.stroke(_bar(dx), [8, 7, 7, 7, 7, 7, 7, 7], 0.12, seed=2 + i) for i, dx in enumerate(OUT.values())])
HOOK = S.ell(CX, 16, 13, 10, 0, 0.2, 10)
PERCH = S.rect(16, 111, 192, 125, 0.4, 11) + S.ell(CX, 118, 13, 11, 0, 0.3, 12)
ROPES = S.many([S.stroke([(CX - 3, 22), (CX - 17, 66)], 6, 0.12, seed=13), S.stroke([(CX + 3, 22), (CX + 17, 66)], 6, 0.12, seed=14)])
SWING = S.rect(CX - 27, 68, CX + 27, 84, 0.3, 15)
NEST = S.ell(CX, 76, 21, 16, 0, 1.0, 16)
#: a chain that somebody hung off the swing, so you needn't go all the way round
CHAIN = S.rect(CX - 3.5, 82, CX + 3.5, 114, 0.1, 17)
MIRROR = S.ell(56, 76, 16, 18, 0, 0.2, 18)
BELLTOP = S.many([S.poly([(144, 60), (160, 60), (166, 84), (171, 92), (133, 92), (138, 84)], 0.3, seed=19), S.ell(152, 62, 9, 8, 0, 0.2, 20)])
SEED = S.ell(28, 118, 19, 15, 0, 0.5, 21)
DISH = S.ell(180, 118, 19, 15, 0, 0.3, 22)
WATERD = S.ell(181, 116, 9.5, 6.5, 0, 0.3, 23)
TRAY = S.poly([(8, 160), (60, 156), (150, 156), (200, 160), (197, 188), (150, 195), (58, 195), (11, 188)], 0.8, seed=24)
DOOR = S.many([S.rect(184, 143, 206, 150, 0.1, 25), S.ell(197, 144, 9, 8, 0, 0.2, 26)])
LAND = BARS + HOOK + PERCH + ROPES + SWING + NEST + CHAIN + MIRROR + BELLTOP + SEED + DISH + TRAY + DOOR
AIR = S.rect(-20, -20, 230, 220) - LAND
#: hers. It's forty tiles long, and it's one of the small ones
FEATHER = S.poly([(20, 181), (27, 173), (40, 167.5), (55, 165.5), (68, 168), (76, 171), (66, 178), (52, 184), (36, 187), (25, 186)], 0.5, seed=27) - S.many([S.stroke(p, 1.1, 0.1, seed=40 + i) for i, p in enumerate(
    ([(41, 164), (47, 173)], [(60, 188), (54, 178.5)], [(33, 191), (31, 182)]))])
QUILL = S.stroke([(12, 182), (30, 179), (50, 176), (74, 171)], [1.6, 1.3, 1.0, 0.5], 0.05, seed=28)
WHITE = S.ell(164, 176, 25, 9, -10, 1.2, 29)
GOLD = BARS + ROPES + HOOK + CHAIN + DOOR
ROADS = {"tray": ([(20, 163), (60, 162), (104, 165), (150, 163), (188, 163)], 2.6), "perch": ([(30, 118), (180, 118)], 2.4)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=AIR, water=WATERD, water_deep=2.4)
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


def _at(dx, y):
    """Where a bar is at that height."""
    pts = _bar(dx)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if y0 <= y <= y1:
            return x0 + (x1 - x0) * (y - y0) / (y1 - y0)
    return pts[-1][0]


def dress(L):
    # ---- the bars: a lamp on the edge every so often, first one side and then the other
    for i, dx in enumerate(OUT.values()):
        K.put(L, [("gs_lantern_post", round(_at(dx, y)) + (3 if (j + i) % 2 else -3), y, 5) for j, y in enumerate((36, 56, 100, 138, 152)) if not (abs(dx) == 48 and y == 56)], solid=False, nudge=2)
    # ---- the hook
    K.put(L, [("spirit_brazier", 95, 15, 3), ("spirit_brazier", 113, 15, 3), ("fe_hippogryph_nest", 97, 21, 3)], nudge=3)
    # ---- the swing: what's left of everybody else's nest
    K.put(L, [("wt_wyvern_nest", 88, 72, 5), ("den_eggshell_pile", 118, 82, 4), ("cs_bird_nest", 122, 72, 5), ("st_harpy_nest", 84, 82, 4), ("den_eggshell_pile", 92, 67, 3), ("wt_harpy_nest", 114, 88, 4), ("ip_grain_sacks", 101, 88, 3)], nudge=4)
    # ---- the mirror
    K.put(L, [("vz_water_mirror", 56, 66, 9), ("cv_court_mirror", 46, 74, 4), ("gz_mirror_monolith", 66, 72, 5), ("sf_egg_cluster", 48, 86, 3)], nudge=4)
    # ---- the bell
    K.put(L, [("sk_temple_bell", 140, 84, 6), ("stv_ships_bell", 164, 84, 4), ("sn_rope_coil", 146, 90, 3), ("stv_rope_coil", 160, 90, 3)], nudge=4)
    # ---- the seed dish: hills of it
    K.put(L, [("cs_haystack", 20, 112, 5), ("ek_haystack", 36, 110, 5), ("ip_grain_sacks", 24, 126, 4), ("wt_seed_pod", 40, 118, 4), ("wt_seed_pod", 16, 120, 5), ("ip_crates_sacks", 30, 130, 3), ("cs_haystack", 28, 108, 4)], nudge=4)
    # ---- the water dish
    K.put(L, [("ip_bench", 172, 126, 3), ("na_clothes_nest", 190, 124, 3), ("wt_rope_post", 184, 127, 3)], nudge=4)
    # ---- the perch: scratched, all the way along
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
             ground=[("gold", (_S + "ae_bronze_floor.png", 0.90, 0.70, (1.04, 0.99, 0.88)), GOLD - SWING - PERCH - TRAY - NEST - MIRROR - BELLTOP - SEED - DISH, 9.0, 0.7, True), ("wood", (_C + "cs_heartwood_boards.png", 0.86, 0.72, (1.0, 0.98, 0.96)), PERCH - SEED - DISH, 8.0, 0.7, True),
                     ("swing", (_C + "cs_platform_planks.png", 1.0, 0.9, (1.0, 1.0, 1.0)), SWING - NEST, 8.0, 0.7, True), ("nest", (_S + "vy_nest_floor.png", 1.12, 0.95, (1.06, 1.0, 0.92)), NEST, 9.0, 1.6, True),
                     ("glass", (_S + "ae_glass_walk.png", 0.92, 0.72, (1.0, 1.0, 1.02)), MIRROR, 9.0, 0.7, True), ("bronze", (_S + "ae_bronze_floor.png", 0.96, 1.0, (1.0, 0.94, 0.86)), BELLTOP, 9.5, 0.7, True),
                     ("seed", (_C + "cs_white_scree.png", 1.0, 0.9, (1.12, 0.94, 0.58)), SEED, 9.0, 1.6, True), ("rimw", (_S + "ae_marble_cobbles.png", 1.0, 0.9, (1.0, 1.0, 1.02)), DISH, 9.0, 0.8, True),
                     ("down", (_S + "vy_down_floor.png", 1.08, 0.9, (1.0, 1.0, 1.04)), FEATHER, 9.0, 1.8, True), ("quill", (_C + "cs_marble_grid.png", 1.06, 0.5, (1.0, 0.98, 0.92)), QUILL, 12.0, 0.4, True),
                     ("white", (_C + "cs_white_gravel.png", 1.12, 0.6, (1.0, 1.0, 1.0)), WHITE, 9.0, 3.0, True)],
             glows=[(GOLD, (255, 214, 120), 2.2, 0.10), (S.many([S.ell(96, 167, 1, 1), S.ell(112, 167, 1, 1), S.ell(92, 188, 1, 1), S.ell(120, 188, 1, 1)]), (255, 200, 120), 6.0, 0.3)])
K.install(globals(), SPEC, "It takes you a minute. The gold road goes up, and it curves over, and it meets some other gold roads at the top, and there's a hook. Then you see the mirror, and the little bell. You're in a birdcage. The door's open.", 4517, TREES, CLUTTER, spacing=8.5, grove_keep=0.45)
