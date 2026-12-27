"""What the Bone Country's map is made of (docs/bone_country_brief.md): ivory for the bones, pale meal for the ground, and red leaves between the ribs."""
from tools import caverns_kit as K

BN = "bone_country/ground/bn_"
REGION = "The Bone Country"


def g(name, bright=1.0, color=1.0, tint=(1.0, 1.0, 1.0)):
    return (BN + name + ".png", bright, color, tint)


SAND = (1.12, 0.98, 0.78)
MEAL, LOW, DRIFT, BONE, OLD, NEW = g("meal", 1.22, 1.0, SAND), g("meal_low", 1.16, 1.0, SAND), g("drift", 1.2, 1.0, SAND), g("bone", 1.6, 1.0, (1.1, 1.0, 0.86)), g("bone_old", 1.5, 1.0, (1.08, 1.0, 0.86)), g("bone_new", 1.4)
RUST, RUST_DEEP, GOLD, MOSS, SALT, CANAL, SPONGE, FLAGS = g("rust", 1.3), g("rust_deep", 1.35), g("gold", 1.4), g("moss", 1.4), g("salt", 1.3), g("canal", 1.3), g("sponge", 1.35), g("flags", 1.35)


def country(**over):
    s = dict(forest_floor=MEAL, forest_grass=g("meal", 1.34, 1.0, SAND), fern_floor=g("drift", 1.12, 1.0, SAND), root_earth=LOW, needle_mulch=g("drift", 1.26, 1.0, SAND), bluebell=GOLD, road_centre=g("meal_low", 1.5, 0.8), road_edge=g("drift", 1.4, 0.9), lake_shallow=("azshara/ground/az_sea_shallow.png", 1.35, 0.95, (0.9, 1.05, 1.0)), lake_deep=("moonglade/ground/mg_lake_mid.png", 1.5, 0.9, (0.8, 1.15, 1.05)),
             stream_bed=CANAL, lake_mud=CANAL, beach=SALT, wet_sand=CANAL, rocky_ground=LOW, canopy=RUST_DEEP, cliff_a=g("wall", 1.5), cliff_b=g("wall", 1.3))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("az_autumn_tree", 8), _T("bn_tree_thread", 8), _T("az_autumn_tree", 9)], "mid": [_T("az_autumn_tree", 6), _T("bn_tree_rust", 6), _T("bn_tree_thread", 6)], "small": [_T("bn_thorns", 3), _T("bn_salt", 2)], "woods": [_T("az_autumn_tree", 9), _T("az_autumn_tree", 8), _T("bn_tree_thread", 8), _T("bn_tree_rust", 7)]}
CLUTTER = [(0.006, 20, "bn_thorns", 2, K.where("bn_thorns")), (0.003, 34, "bn_heap", 2, K.where("bn_heap")), (0.004, 30, "bn_salt", 2, K.where("bn_salt"))]
