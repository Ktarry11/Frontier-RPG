"""
Hand-built The Unnamed Shore (200x180), level 60: the first map of the First Morning (docs/caverns_of_time_brief.md, 23 Dec 2026).

THE FOOTPRINTS. The world's about a day old. The moss is so green that it hurts, the ferns are as tall as houses, and nothing
runs away from you, because nothing's been given a reason to yet. Something walked across it this morning, out of the sea and
up toward the hills, while the ground was still soft. Each print's a warm lake now with a beach of its own, and there's
already something living in every one of them. Nobody's seen what made them. It only had the one walk to make up its mind
what shape it was, so no two of the prints are the same.

    The Unnamed Door ..... the south-west bank (22,148)
    The Warm Shallows .... the south: sandbars and a sea you can see the bottom of
    First Fire ........... the west (30,92): Oryon's oldest camp, on the first print's heel (its own map later; the ring's here)
    The Prints ........... from the shore (92,136) up to the north-east (164,28): five of them, each a different foot
    The Tall Ferns ....... the north-west: ferns with a floor of their own
    The Nursery .......... the east (170,96): where the animals leave their young, because nobody's told them not to
    The Hill Road ........ north-east (194,18): on to the Unfinished Hills

HARD CONTRACTS (world/portal_manager.py)
  (6, 148)  <-> The Long Lodge        (196, 18) <-> The Unfinished Hills
"""
import math

from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/caverns/baked_shore"
NAME = "The Unnamed Shore"
W, H = 200, 180
DOORS = {(6, 148): ("The Long Lodge", (12, 148)), (196, 18): ("The Unfinished Hills", (191, 19)), (9, 94): ("First Fire", (14, 94))}
START = (12, 148)
_M = "moonglade/ground/"
SHEET = K.sheet(
    forest_floor=("caverns/ground/cv_g1_25.png", 1.08, 0.8, (0.85, 1.05, 1.32)), forest_grass=(_M + "mg_grass.png", 1.24, 1.1, (1.06, 1.04, 0.84)),
    fern_floor=("caverns/ground/cv_g1_30.png", 1.12, 0.8, (0.92, 1.10, 0.91)), root_earth=(_M + "mg_moss.png", 1.3, 1.1, (1.06, 1.04, 0.84)),
    needle_mulch=("caverns/ground/cv_g1_26.png", 1.12, 0.8, (0.97, 1.04, 0.94)), bluebell=(_M + "mg_wildflowers.png", 1.2, 1.15, (1.06, 1.0, 1.0)),
    road_centre=(_M + "mg_garden_loam.png", 1.25, 0.9, (1.1, 1.0, 0.86)), road_edge=(_M + "mg_garden_loam.png", 1.1, 0.9, (1.06, 1.0, 0.88)),
    lake_shallow=("caverns/ground/cv_g1_29.png", 0.72, 1.0, (1.02, 0.98, 1.01)), lake_deep=(_M + "mg_lake_mid.png", 0.86, 0.95, (0.9, 1.08, 1.0)),
    stream_bed="moonglade/ground/mg_river_stones.png", beach=("shimmering_flats/materials/tan_sand_gold.png", 0.94, 0.58, (1.05, 0.98, 0.95)),
    wet_sand=("shimmering_flats/materials/tan_sand_gold.png", 0.94, 0.58, (1.05, 0.98, 0.95)), rocky_ground="moonglade/ground/mg_river_stones.png",
    cliff_a=("feralas/ground/fe_moss_stones.png", 1.05, 1.1, (0.98, 1.06, 0.9)), cliff_b=("feralas/ground/fe_moss_stones.png", 0.95, 1.1, (0.98, 1.06, 0.9)),
    satyr_earth=(_M + "mg_garden_loam.png", 1.2, 0.9, (1.08, 1.0, 0.88)))
ROADS = {
    "in": ([(4, 148), (22, 146), (40, 138), (62, 132)], 2.4),
    "fire": ([(40, 138), (34, 118), (30, 96)], 2.2),
    "town": ([(30, 96), (18, 94), (8, 94)], 2.0),
    "west": ([(30, 96), (46, 84), (66, 78), (92, 84)], 2.0),
    "prints": ([(62, 132), (78, 116), (92, 100), (92, 84), (108, 66), (128, 56), (140, 40)], 2.4),
    "hill": ([(140, 40), (158, 46), (176, 36), (186, 22), (198, 18)], 2.4),
    "nursery": ([(92, 100), (118, 104), (146, 104), (166, 96)], 2.2),
    "round": ([(166, 96), (182, 78), (184, 56), (176, 36)], 1.8),
    "ferns": ([(66, 78), (58, 56), (46, 38), (30, 28)], 1.8),
    "strand": ([(62, 132), (92, 146), (124, 140), (150, 132), (166, 118), (166, 96)], 2.0),
}
S = Shapes(W, H, 151)


def _foot(x, y, r, turn, toes, long=1.25, spread=0.42, seed=1, toe=0.40):
    """One print: a pad with however many toes it had decided on by then."""
    c, s = math.cos(turn), math.sin(turn)
    out = [S.ell(x, y, r * 0.74, r * long * 0.62, math.degrees(turn) + 90, 1.2, seed)]
    for i in range(toes):
        a = turn + (i - (toes - 1) / 2) * spread
        d = r * long * (1.22 - 0.07 * abs(i - (toes - 1) / 2))
        out.append(S.ell(x + d * math.cos(a), y + d * math.sin(a), r * toe * 0.56, r * toe * 0.92, math.degrees(a) + 90, 0.6, seed + 1 + i))
    return S.many(out)


#: hoof, paw, three claws, something with six toes, and the last one's a hand
PRINTS = S.many([
    S.ell(103, 131, 5.4, 9.5, 24, 0.9, 1) + S.ell(114, 125, 5.4, 9.5, 24, 0.9, 2),
    _foot(70, 100, 10, -1.0, 4, seed=10), _foot(122, 84, 11, -0.9, 3, 1.5, 0.62, 20, 0.52),
    _foot(100, 44, 10, -0.75, 6, 1.1, 0.34, 30, 0.30), _foot(158, 66, 10.5, -0.6, 5, 1.35, 0.46, 40, 0.46)])
SEA = S.poly([(-6, 166), (20, 162), (44, 154), (66, 150), (84, 160), (106, 158), (128, 152), (150, 146), (168, 134), (184, 124), (206, 118), (206, 188), (-6, 188)], 2.2, smooth=True, seed=50)
BARS = S.many([S.ell(60, 168, 12, 2.6, -8, 1.0, 51), S.ell(98, 171, 14, 2.4, 4, 1.0, 52), S.ell(142, 164, 13, 2.8, -14, 1.0, 53), S.ell(176, 150, 11, 2.6, -24, 1.0, 54), S.ell(28, 173, 9, 2.0, 0, 0.8, 55)])
ROCK = S.many([S.stroke([(-4, 60), (8, 66), (12, 78), (4, 90)], [6, 5, 4, 5], 1.2, seed=60), S.stroke([(60, -4), (70, 12), (66, 26)], [7, 5, 2.4], 1.2, seed=61),
               S.stroke([(140, -4), (138, 12), (150, 22)], [8, 5, 2.4], 1.2, seed=62), S.stroke([(204, 66), (194, 74), (196, 92)], [6, 4, 3], 1.2, seed=63),
               S.ell(138, 118, 4, 3, 10, 0.8, 64), S.ell(44, 66, 3.6, 3, 0, 0.8, 65), S.ell(86, 62, 3, 4, 0, 0.8, 66)])
RIMS = PRINTS.grow(1.7)
LEAF = S.many([S.ell(x, y, r, r * 0.8, 30 * i, 4, 70 + i) for i, (x, y, r) in enumerate(((40, 44, 24), (24, 60, 12), (62, 34, 13)))])
FLOWERS = S.many([S.ell(170, 98, 17, 12, 0, 4, 80), S.ell(146, 88, 8, 6, 0, 3, 81)])

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={},
                rock_rim={"north": 5, "west": 4}, gaps=[("ell", 5, 148, 9, 8), ("ell", 196, 18, 9, 9), ("ell", 30, 94, 12, 10), ("ell", 10, 94, 8, 6)], fords=[], thicket=None,
                rock=ROCK, water=(SEA - BARS) + PRINTS, water_deep=3.4)
CLEARINGS = [(12, 148, 10, 8), (30, 94, 14, 11), (170, 96, 18, 13), (188, 20, 10, 9)]
BLUEBELL_PATCHES = [(170, 98, 14, 10), (54, 118, 9, 6), (118, 30, 10, 6)]
TRODDEN = [(30, 94, 11, 8), (12, 148, 7, 5)]
LIFT, TINT = (1.08, 1.36), (1.02, 1.03, 0.96)
NPC_POSITIONS = {
    "cvs_door_hunter": (16, 143), "cvs_elder": (28, 88), "cvs_namer": (36, 92), "cvs_cook": (24, 96), "cvs_wader": (68, 138),
    "cvs_nursemaid": (164, 90), "cvs_tracker": (134, 46),
}
CAVES = {(9, 94): ("ent_gate_kodo_tusks", 8, 7), (196, 18): ("ent_gate_standing_stones", 11, 9)}
SUBZONES = [
    ("The Unnamed Door", 0, 134, 40, 26, None), ("The Ring of First Fire", 14, 78, 34, 30, None), ("The Warm Shallows", 40, 142, 150, 36, None),
    ("The Tall Ferns", 8, 14, 60, 56, None), ("The First Print", 90, 114, 36, 30, None), ("The Prints", 84, 26, 94, 74, None),
    ("The Nursery", 146, 82, 50, 38, None), ("The Hill Road", 166, 6, 32, 34, None),
]
NO_TREES = [(12, 148, 9, 7), (30, 94, 13, 10), (190, 20, 9, 8), (170, 96, 12, 9)]
CHEST_SPOTS = [(20, 40), (60, 60), (84, 70), (142, 74), (182, 104), (120, 146), (48, 146), (176, 60), (100, 20), (64, 168)]
TREES = {"big": [(K.FE + "fe_tree_fern.png", 13), (K.WT + "wt_ferns.png", 7), (K.CV + "cv_giant_fern.png", 11), (K.CV + "cv_four_leaf_tree.png", 13), (K.FE + "fe_vine_giant.png", 14)],
         "mid": [(K.FE + "fe_tree_fern.png", 10), (K.CV + "cv_giant_toadstools.png", 7), (K.CV + "cv_giant_dandelion.png", 8), (K.WT + "wt_palm.png", 8), (K.STV + "stv_elephant_ear.png", 6)],
         "small": [(K.FE + "fe_bigleaf_bush.png", 5), (K.FE + "fe_swordferns.png", 4), (K.STV + "stv_bromeliad.png", 3)],
         "woods": [(K.STV + "stv_tree_fern.png", 14)]}
CLUTTER = [(0.018, 40, "fe_swordferns", 4, K.FE), (0.030, 26, "wt_ferns", 4, K.WT), (0.034, 10, "cv_giant_flower", 5, K.CV), (0.037, 8, "cv_seed_pod", 5, K.CV), (0.040, 22, "fe_dream_flowers", 3, K.FE), (0.048, 14, "mg_glow_mushroom_ring", 3, K.MG),
           (0.054, 12, "fe_moss_boulder", 4, K.FE), (0.058, 8, "fe_nurse_log", 4, K.FE)]


def dress(L):
    # ---- First Fire's ring: skins, a fire that's never been out, and the first stones anybody stood up
    K.put(L, [("cv_leaf_shelter", 22, 86, 8), ("cv_leaf_shelter", 39, 86, 7), ("mu_split_tent", 20, 100, 6), ("stv_cookfire_orc", 30, 92, 4), ("stv_hide_rack", 42, 98, 5),
              ("wt_stone_cairn", 34, 102, 4), ("stv_tusk_arch", 40, 110, 8)])
    # ---- the Warm Shallows
    K.put(L, [("az_giant_clam", 58, 158, 4), ("az_coral_arch", 96, 163, 7), ("az_coral_cluster", 74, 163, 4), ("stv_sea_fans", 118, 163, 4), 
              ("az_giant_clam", 170, 146, 4), ("stv_driftwood", 86, 152, 3), ("stv_shells", 132, 146, 2)], solid=False, shore_ok=True)
    # ---- the Nursery: nests, out in the open, with nobody minding them
    K.put(L, [("cv_first_egg", 160, 100, 6), ("wt_wyvern_nest", 176, 90, 5), ("fe_hippogryph_nest", 182, 100, 5), ("cv_warm_stone", 168, 106, 4), ("stv_raptor_nest", 154, 92, 4)])
    # ---- the Hill Road: one block of cut stone, all by itself
    K.put(L, [("sk_crystal_slab", 180, 28, 5), ("sk_dais", 186, 12, 4)])


dress_module(globals(), SPEC, rock_h=2.4, sunk=[(PRINTS, 1.4)],
             ground=[("rim", ("shimmering_flats/materials/tan_sand_gold.png", 0.94, 0.58, (1.05, 0.98, 0.95)), RIMS, 3.4, 2.2),
                     ("strand", ("shimmering_flats/materials/tan_sand_gold.png", 0.94, 0.58, (1.05, 0.98, 0.95)), SEA.grow(6.0), 3.4, 3.4),
                     ("bars", ("shimmering_flats/materials/tan_sand_gold.png", 0.94, 0.58, (1.05, 0.98, 0.95)), BARS.grow(1.0), 9.0, 1.0),
                     ("flowers", (_M + "mg_wildflowers.png", 1.25, 1.2, (1.08, 1.0, 1.0)), FLOWERS, 2.6, 5.0)],
             glows=[(PRINTS, (180, 255, 230), 3.0, 0.10), (SEA, (190, 255, 240), 5.0, 0.06)])
K.install(globals(), SPEC, "The world's about a day old, and it's too bright to look at. Nothing here's ever been afraid of anything.", 9301,
          TREES, CLUTTER, spacing=6.4, grove_keep=0.6)
