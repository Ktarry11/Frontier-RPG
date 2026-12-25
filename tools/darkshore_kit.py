"""What the three maps of Darkshore share (docs/darkshore_brief.md, 25 Dec 2026): a cold grey coast, dark pines and a fog that hasn't lifted for three years. Old art, all of it."""
from tools import caverns_kit as K

FE, WT, MG, PL, SK, CL = "feralas/ground/", "worldtree/ground/", "moonglade/ground/", "plaguelands/ground/", "sky/ground/", "cold_lands/ground/"
REGION = "Kalimdor - Darkshore"
PLANKS = (MG + "mg_boardwalk.png", 0.92, 0.7, (0.96, 0.98, 1.02))
FLAGS = (MG + "mg_barrow_flags.png", 1.0, 0.75, (0.96, 0.98, 1.06))
MOON = (MG + "mg_moon_flags.png", 0.86, 0.7, (0.96, 0.98, 1.06))


def coast(**over):
    s = dict(forest_floor=(MG + "mg_forest_floor.png", 0.98, 0.75, (0.96, 0.96, 1.06)), forest_grass=(MG + "mg_dew_litter.png", 0.98, 0.75, (0.96, 0.98, 1.05)), fern_floor=(MG + "mg_fern_floor.png", 0.94, 0.75, (0.94, 0.98, 1.05)),
             root_earth=(MG + "mg_root_earth.png", 0.98, 0.8, (1.0, 0.97, 1.02)), needle_mulch=(FE + "fe_redwood_duff.png", 0.92, 0.8, (0.96, 0.95, 1.05)), bluebell=(MG + "mg_silver_meadow.png", 0.96, 0.7, (0.96, 0.98, 1.05)),
             road_centre=(MG + "mg_footpath.png", 1.18, 0.7, (1.0, 0.98, 1.0)), road_edge=(MG + "mg_pebbles.png", 1.0, 0.7, (0.98, 0.98, 1.02)),
             lake_shallow=(MG + "mg_shallows_stone.png", 0.8, 0.8, (0.92, 0.98, 1.04)), lake_deep=(FE + "fe_sea_mid.png", 0.82, 0.85, (0.92, 0.98, 1.06)), stream_bed=MG + "mg_river_stones.png", lake_mud=(MG + "mg_mud_shore.png", 0.9, 0.7, (0.98, 0.98, 1.02)),
             beach=(FE + "fe_shingle.png", 1.08, 0.75, (0.96, 0.98, 1.03)), wet_sand=(FE + "fe_wet_sand.png", 0.85, 0.75, (0.94, 0.98, 1.05)), rocky_ground=(MG + "mg_scree.png", 0.88, 0.8, (0.97, 0.98, 1.03)), canopy=(MG + "mg_deep_shade.png", 0.8, 0.8, (0.95, 0.97, 1.06)),
             cliff_a=(FE + "fe_sea_cliff.png", 0.82, 0.75, (0.95, 0.98, 1.05)), cliff_b=(MG + "mg_mountain_rock.png", 0.8, 0.75, (0.96, 0.98, 1.05)))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("mg_pine", 10), _T("fe_sitka_spruce", 10), _T("fw_ashenvale_tree", 10)], "mid": [_T("mg_pine", 7), _T("fe_sitka_spruce", 8), _T("mg_twisted_tree", 7)], "small": [_T("mg_pine", 5), _T("asp_ferns", 2), _T("dead_tree_bare", 5)], "woods": [_T("mg_pine", 10), _T("fe_sitka_spruce", 9), _T("fw_ashenvale_tree", 10)]}
CLUTTER = [(0.014, 18, "asp_ferns", 2, K.where("asp_ferns")), (0.008, 26, "fe_tide_pool", 2, K.where("fe_tide_pool"))]
