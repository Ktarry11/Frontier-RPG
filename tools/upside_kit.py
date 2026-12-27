"""What the Upside-Down Forest's map is made of (docs/upside_down_brief.md): bark and roots and leaf mould to walk on, and four colors of treetops a long way down."""
from tools import caverns_kit as K

FE, WT, MG, AZ, SK, CS, DW = "feralas/ground/fe_", "worldtree/ground/wt_", "moonglade/ground/mg_", "azshara/ground/az_", "sky/ground/sk_", "caelora/ground/cs_", "deadwind/ground/dw_"
REGION = "The Upside-Down Forest"
BARK, DAPPLED, MOSSY = (WT + "root_moss.png", 1.2, 0.95, (1.0, 1.0, 0.95)), (WT + "dappled_bark.png", 1.12, 0.95, (1.05, 1.0, 0.92)), (WT + "bark_moss.png", 1.25, 1.0, (0.96, 1.04, 0.9))
ROOTS, LOAM, LITTER = (MG + "root_earth.png", 1.5, 1.0, (1.06, 1.0, 0.86)), (FE + "loam_roots.png", 1.75, 1.0, (1.06, 1.0, 0.9)), (FE + "leaf_litter.png", 1.3, 0.95, (1.05, 1.0, 0.92))
GREEN, GOLD, RED, PINK = (FE + "fern_floor.png", 1.5, 1.05, (0.95, 1.05, 0.9)), (AZ + "leaf_gold.png", 1.5, 1.05, (1.05, 1.05, 0.85)), (AZ + "leaf_floor.png", 1.4, 1.05, (1.05, 0.95, 0.95)), (CS + "flowerbed.png", 1.4, 0.8, (1.3, 0.8, 1.1))
MOSS, SOFT = (MG + "moss.png", 1.1, 0.95, (1.0, 1.0, 0.95)), (FE + "sorrel_moss.png", 1.1, 0.95, (1.0, 1.0, 0.95))


def wood(**over):
    s = dict(forest_floor=LOAM, forest_grass=ROOTS, fern_floor=LITTER, root_earth=LOAM, needle_mulch=LITTER, bluebell=MOSS, road_centre=DAPPLED, road_edge=BARK, lake_shallow=(MG + "lake_mid.png", 1.0, 0.9, (1.0, 1.0, 1.0)), lake_deep=(MG + "lake_mid.png", 0.8, 0.9, (1.0, 1.0, 1.0)),
             stream_bed=MG + "river_stones.png", lake_mud=LOAM, beach=LOAM, wet_sand=LOAM, rocky_ground=BARK, canopy=(MG + "deep_shade.png", 1.0, 0.8, (1.05, 1.0, 0.9)), cliff_a=(WT + "bark_moss.png", 0.95, 0.9, (1.04, 1.0, 0.92)), cliff_b=(WT + "root_moss.png", 0.85, 0.9, (1.04, 1.0, 0.92)))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("ud_tree_green", 11), _T("ud_tree_gold", 11), _T("ud_tree_old", 10)], "mid": [_T("ud_tree_snag", 8), _T("ud_tree_red", 9), _T("cs_root_knot", 5)], "small": [_T("wt_ferns", 3), _T("wt_pale_mushrooms", 3), _T("wt_fallen_leaf", 2)],
         "woods": [_T("ud_tree_green", 12), _T("ud_tree_gold", 11), _T("ud_tree_red", 11), _T("ud_tree_old", 11), _T("ud_tree_birch", 10)]}
CLUTTER = [(0.010, 17, "wt_ferns", 2, K.where("wt_ferns")), (0.006, 24, "wt_fallen_leaf", 2, K.where("wt_fallen_leaf")), (0.005, 26, "wt_pale_mushrooms", 2, K.where("wt_pale_mushrooms")), (0.003, 34, "wt_lichen_tuft", 2, K.where("wt_lichen_tuft"))]
