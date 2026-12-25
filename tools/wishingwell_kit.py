"""What the two maps of the Wishing Well share (docs/wishing_well_brief.md, 25 Dec 2026): the penny at the bottom of the well, and the star that fell in after it. Old art, all of it."""
from tools import caverns_kit as K

CS, SK, FE, MG, DM, PL = "caelora/ground/", "sky/ground/", "feralas/ground/", "moonglade/ground/", "dire_maul/ground/", "plaguelands/ground/"
REGION = "Kalimdor - The Wishing Well"
COPPER = (SK + "vy_copper_plates.png", 1.2, 0.8, (1.32, 0.96, 0.74))
GOLD = (SK + "ae_gold_floor.png", 1.12, 0.9, (1.14, 1.02, 0.7))


def penny(**over):
    s = dict(forest_floor=(CS + "cs_emerald_moss.png", 0.98, 0.9, (1.0, 1.0, 0.98)), forest_grass=(FE + "fe_moss.png", 1.45, 0.9, (1.0, 1.0, 0.95)), fern_floor=(CS + "cs_glow_moss.png", 1.0, 0.85, (1.0, 1.0, 1.0)),
             root_earth=(DM + "dm_moss.png", 1.25, 0.8, (1.0, 1.0, 0.96)), needle_mulch=(FE + "fe_moss_stones.png", 1.3, 0.8, (1.0, 1.0, 0.96)), bluebell=(CS + "cs_emerald_moss.png", 1.08, 0.9, (1.02, 1.0, 0.94)),
             road_centre=(CS + "cs_mossy_courtyard.png", 1.0, 0.8, (1.0, 1.0, 0.98)), road_edge=(DM + "dm_moss.png", 1.2, 0.8, (1.0, 1.0, 0.96)),
             lake_shallow=(CS + "cs_wellstone_water.png", 0.86, 0.8, (0.92, 1.0, 1.0)), lake_deep=(MG + "mg_moonwell_water.png", 0.66, 0.85, (0.9, 1.0, 1.0)), stream_bed=CS + "cs_gold_sand.png", lake_mud=(CS + "cs_gold_sand.png", 0.92, 0.7, (1.0, 1.0, 1.0)),
             beach=(CS + "cs_gold_sand.png", 0.95, 0.8, (1.0, 1.0, 1.0)), wet_sand=(CS + "cs_gold_sand.png", 0.85, 0.7, (1.0, 1.0, 1.0)), rocky_ground=(PL + "pl_mossy_flag.png", 1.2, 0.8, (1.0, 1.0, 1.0)), canopy=(FE + "fe_moss.png", 0.9, 0.8, (1.0, 1.02, 0.94)),
             cliff_a=(PL + "pl_mossy_flag.png", 0.9, 0.7, (1.0, 1.0, 1.02)), cliff_b=(PL + "pl_mossy_flag.png", 0.78, 0.7, (1.0, 1.0, 1.02)))
    s.update(over)
    return K.sheet(**s)


def star(**over):
    s = dict(forest_floor=(CS + "cs_gold_sand.png", 1.02, 0.9, (1.12, 1.0, 0.72)), forest_grass=(SK + "sk_gold_sandstone.png", 1.1, 0.9, (1.12, 1.0, 0.76)), fern_floor=("cold_lands/ground/cl_golden_meadow.png", 1.0, 0.85, (1.0, 1.0, 0.96)),
             root_earth=(SK + "sk_gold_sandstone.png", 1.0, 0.9, (1.12, 1.0, 0.76)), needle_mulch=(CS + "cs_gold_sand.png", 0.98, 0.9, (1.12, 1.0, 0.74)), bluebell=("cold_lands/ground/cl_golden_meadow.png", 1.1, 0.85, (1.0, 1.0, 0.98)),
             road_centre=(SK + "ae_gold_floor.png", 0.92, 0.6, (1.0, 1.0, 1.0)), road_edge=(SK + "sk_gold_sandstone.png", 1.05, 0.7, (1.0, 1.0, 1.0)), canopy=("cold_lands/ground/cl_golden_meadow.png", 0.8, 0.8, (1.0, 1.0, 0.94)),
             cliff_a=(SK + "sk_gold_sandstone.png", 0.6, 0.7, (1.0, 0.96, 1.0)), cliff_b=(SK + "sk_gold_sandstone.png", 0.5, 0.7, (1.0, 0.94, 1.0)))
    s.update(over)
    return penny(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("sk_gold_tree", 8)], "mid": [_T("az_gold_tree", 6)], "small": [_T("mg_star_flowers", 3), _T("mg_gold_flowers", 3)], "woods": [_T("sk_gold_tree", 7), _T("az_gold_tree", 6)]}
CLUTTER = [(0.014, 18, "mg_star_flowers", 2, K.where("mg_star_flowers")), (0.010, 22, "mg_gold_flowers", 2, K.where("mg_gold_flowers"))]
DUST = [(0.010, 22, "mg_gold_flowers", 2, K.where("mg_gold_flowers"))]
