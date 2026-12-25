"""What the two maps of the Wandering Wood share (docs/wandering_wood_brief.md, 25 Dec 2026): a wood that goes south for the winter, and the place that it goes to. Old art, all of it."""
from tools import caverns_kit as K

CL, AS, WT, FE, MG = "cold_lands/ground/", "aspen/materials/", "worldtree/ground/", "feralas/ground/", "moonglade/ground/"
REGION = "The Eastern Kingdoms - The Wandering Wood"
PLANKS = (WT + "wt_lashed_planks.png", 0.92, 0.8, (1.04, 1.0, 0.94))


def autumn(**over):
    s = dict(canopy=(CL + "cl_fallen_leaves.png", 0.62, 0.9, (1.0, 0.98, 0.9)), forest_floor=(AS + "asp_grass_duff.png", 1.08, 0.9, (1.04, 1.0, 0.92)), forest_grass=(AS + "asp_duff_gold.png", 1.05, 0.9, (1.04, 1.0, 0.92)), fern_floor=(CL + "cl_fallen_leaves.png", 1.05, 0.9, (1.0, 1.0, 0.96)),
             root_earth=(AS + "asp_duff_brown.png", 1.15, 0.9, (1.04, 1.0, 0.94)), needle_mulch=(FE + "fe_leaf_litter.png", 1.1, 0.9, (1.04, 1.0, 0.94)), bluebell=(CL + "cl_golden_meadow.png", 1.0, 0.9, (1.0, 1.0, 0.98)),
             road_centre=(AS + "asp_dirt_path.png", 1.15, 0.85, (1.02, 1.0, 0.95)), road_edge=(AS + "asp_shade_dirt.png", 1.25, 0.85, (1.02, 1.0, 0.95)),
             lake_shallow=(AS + "asp_pond_shallow.png", 1.1, 0.95, (0.94, 1.0, 1.08)), lake_deep=(CL + "cl_mere_deep.png", 1.5, 0.9, (0.92, 1.0, 1.05)), stream_bed=AS + "asp_creek_gravel.png",
             beach=(AS + "asp_creek_gravel.png", 1.1, 0.8, (1.02, 1.0, 0.96)), wet_sand=(AS + "asp_mud_bank.png", 1.1, 0.8, (1.02, 1.0, 0.96)), rocky_ground=(AS + "asp_granite.png", 1.0, 0.7, (1.0, 1.0, 1.0)),
             cliff_a=(AS + "asp_bedrock.png", 0.95, 0.7, (1.0, 1.0, 1.02)), cliff_b=(AS + "asp_bedrock.png", 0.85, 0.7, (1.0, 1.0, 1.02)))
    s.update(over)
    return K.sheet(**s)


def winter(**over):
    s = dict(canopy=(CL + "cl_snow_steppe.png", 0.68, 0.7, (0.94, 1.0, 1.1)), lake_mud=(CL + "cl_scree_snow.png", 0.95, 0.7, (1.0, 1.0, 1.04)), forest_floor=(CL + "cl_snow_steppe.png", 0.96, 0.8, (1.0, 1.0, 1.02)), forest_grass=(CL + "cl_snow_wind.png", 0.96, 0.8, (1.0, 1.0, 1.02)), fern_floor=(AS + "asp_snow_packed.png", 0.96, 0.8, (1.0, 1.0, 1.02)),
             root_earth=(AS + "asp_snow_patch.png", 0.98, 0.8, (1.0, 1.0, 1.02)), needle_mulch=(CL + "cl_scree_snow.png", 0.95, 0.8, (1.0, 1.0, 1.02)), bluebell=(CL + "cl_silver_grass.png", 1.1, 0.8, (1.0, 1.0, 1.02)),
             road_centre=(CL + "cl_snow_trampled.png", 0.9, 0.75, (1.02, 1.0, 0.98)), road_edge=(CL + "cl_snow_trampled.png", 0.95, 0.75, (1.0, 1.0, 1.0)),
             lake_shallow=(CL + "cl_river_ice.png", 1.1, 0.8, (0.98, 1.0, 1.04)), lake_deep=(AS + "asp_pond_ice.png", 1.05, 0.9, (0.98, 1.0, 1.04)), stream_bed=CL + "cl_river_ice.png",
             beach=(CL + "cl_scree_snow.png", 1.0, 0.8, (1.0, 1.0, 1.02)), wet_sand=(CL + "cl_scree_snow.png", 0.95, 0.8, (1.0, 1.0, 1.02)), rocky_ground=(CL + "cl_stone_frost.png", 1.0, 0.7, (1.0, 1.0, 1.02)),
             cliff_a=(AS + "asp_bedrock.png", 0.9, 0.5, (0.96, 1.0, 1.08)), cliff_b=(AS + "asp_bedrock.png", 0.8, 0.5, (0.96, 1.0, 1.08)))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("asp_aspen_clump", 8), _T("asp_aspen_tall", 8)], "mid": [_T("asp_aspen_tall", 7), _T("asp_aspen_clump", 7)], "small": [_T("asp_aspen_young", 4), _T("asp_huckleberry", 3)], "woods": [_T("asp_aspen_clump", 8), _T("asp_aspen_tall", 7), _T("fe_bigleaf_maple", 8)]}
BARE = {"big": [_T("asp_pine_tall", 8), _T("asp_aspen_bare", 7)], "mid": [_T("asp_pine_young", 5), _T("asp_aspen_bare", 6)], "small": [_T("asp_dead_scrub", 3), _T("asp_pine_young", 4)], "woods": [_T("asp_pine_tall", 8), _T("asp_pine_young", 6), _T("asp_aspen_bare", 7)]}
CLUTTER = [(0.012, 20, "asp_deadfall_pile", 2, K.where("asp_deadfall_pile")), (0.010, 24, "asp_fireweed", 3, K.where("asp_fireweed"))]
SNOWY = [(0.010, 24, "asp_dead_scrub", 2, K.where("asp_dead_scrub"))]
