"""What the two maps of the Backwater share (docs/backwater_brief.md, 24 Dec 2026): a green valley in the hills behind Silverpine and Hillsbrad, with one thing wrong with it. Old art, all of it."""
from tools import caverns_kit as K

FE, PL, MG, CS, DW, ST = "feralas/ground/", "plaguelands/ground/", "moonglade/ground/", "caelora/ground/", "deadwind/ground/", "stranglethorn/ground/"
REGION = "The Eastern Kingdoms - The Backwater"
PLANKS = (MG + "mg_boardwalk.png", 1.0, 0.8, (1.04, 1.0, 0.94))
FLAGS = (PL + "pl_mossy_flag.png", 1.04, 0.8, (1.04, 1.02, 0.96))


def valley(**over):
    s = dict(forest_floor=(FE + "fe_highland_meadow.png", 1.0, 0.86, (1.0, 1.0, 0.94)), forest_grass=(FE + "fe_lush_grass.png", 1.05, 0.8, (1.04, 1.0, 0.9)), fern_floor=(MG + "mg_grass_long.png", 1.02, 0.85, (1.06, 1.02, 0.86)),
             root_earth=(FE + "fe_moss.png", 1.05, 0.8, (1.06, 1.0, 0.86)), needle_mulch=(FE + "fe_leaf_litter.png", 1.0, 0.85, (1.02, 1.0, 0.94)), bluebell=(MG + "mg_petal_carpet.png", 1.05, 0.8, (1.04, 1.0, 0.94)),
             road_centre=(FE + "fe_mud_trail.png", 1.2, 0.8, (1.06, 1.0, 0.92)), road_edge=(FE + "fe_loam_roots.png", 1.15, 0.8, (1.04, 1.0, 0.92)),
             lake_shallow=(FE + "fe_river_shallow.png", 1.05, 0.95, (0.94, 1.0, 1.06)), lake_deep=(FE + "fe_river_deep.png", 1.0, 1.0, (0.92, 1.0, 1.1)), stream_bed=FE + "fe_river_gravel.png",
             beach=(FE + "fe_river_gravel.png", 1.1, 0.8, (1.04, 1.0, 0.94)), wet_sand=(FE + "fe_river_mud.png", 1.1, 0.8, (1.04, 1.0, 0.94)), rocky_ground=(FE + "fe_granite.png", 1.0, 0.7, (1.0, 1.0, 1.0)),
             cliff_a=(FE + "fe_granite_cliff.png", 1.0, 0.7, (1.0, 1.0, 1.02)), cliff_b=(FE + "fe_granite_cliff.png", 0.86, 0.7, (1.0, 1.0, 1.02)))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("mg_ancient_oak", 9), _T("br_green_oak", 9), _T("ek_willow", 8)], "mid": [_T("mg_silver_birch", 6), _T("nb_fen_willow", 6)], "small": [_T("cs_young_tree", 4), _T("mg_silver_birch", 5)], "woods": [_T("br_green_oak", 8), _T("mg_silver_birch", 7), _T("ek_willow", 8)]}
PINES = {"big": [_T("mg_pine", 9), _T("asp_pine_tall", 9)], "mid": [_T("mg_silver_birch", 6), _T("asp_pine_young", 5)], "small": [_T("asp_pine_young", 4), _T("asp_pine_bent", 4)], "woods": [_T("mg_pine", 8), _T("asp_pine_tall", 8), _T("mg_silver_birch", 7)]}
CLUTTER = [(0.010, 22, "fe_reeds", 3, K.where("fe_reeds")), (0.010, 22, "mg_reed_bed", 3, K.where("mg_reed_bed"))]
