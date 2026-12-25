"""What the two maps of the Standing Sea share (docs/standing_sea_brief.md, 25 Dec 2026): a fishing village, and the wave that stopped over it. Old art, all of it."""
from tools import caverns_kit as K

FE, WT, MG, PL, SK, CL = "feralas/ground/", "worldtree/ground/", "moonglade/ground/", "plaguelands/ground/", "sky/ground/", "cold_lands/ground/"
REGION = "The Eastern Kingdoms - The Standing Sea"
PLANKS = (MG + "mg_boardwalk.png", 1.25, 0.6, (1.06, 1.0, 0.92))


def shore(**over):
    s = dict(forest_floor=(FE + "fe_beach_sand.png", 1.02, 0.8, (1.0, 1.0, 0.98)), forest_grass=(SK + "sk_lake_sand.png", 0.98, 0.75, (1.0, 1.0, 0.98)), fern_floor=(CL + "cl_silver_grass.png", 1.05, 0.7, (1.0, 1.02, 0.94)),
             root_earth=(PL + "pl_pebble_beach.png", 1.1, 0.8, (1.0, 1.0, 1.0)), needle_mulch=(FE + "fe_beach_sand.png", 0.95, 0.8, (1.0, 1.0, 1.0)), bluebell=(WT + "wt_reef_sand.png", 0.95, 0.8, (1.0, 1.0, 1.0)),
             road_centre=(FE + "fe_shingle.png", 1.25, 0.6, (1.04, 1.0, 0.94)), road_edge=(PL + "pl_pebble_beach.png", 1.1, 0.7, (1.0, 1.0, 0.98)),
             lake_shallow=(WT + "wt_lagoon_shallow.png", 0.92, 0.85, (0.96, 1.0, 1.04)), lake_deep=(WT + "wt_sea.png", 0.8, 0.9, (0.92, 1.0, 1.06)), stream_bed=MG + "mg_shallows_sand.png", lake_mud=(FE + "fe_wet_sand.png", 1.0, 0.7, (1.0, 1.0, 1.0)),
             beach=(FE + "fe_beach_sand.png", 1.0, 0.8, (1.0, 1.0, 1.0)), wet_sand=(PL + "pl_pebble_beach.png", 0.9, 0.7, (1.0, 1.0, 1.02)), rocky_ground=(FE + "fe_tide_rock.png", 1.0, 0.8, (1.0, 1.0, 1.0)), canopy=(CL + "cl_silver_grass.png", 0.7, 0.7, (0.96, 1.02, 0.94)),
             cliff_a=(FE + "fe_sea_cliff.png", 1.0, 0.7, (1.0, 1.0, 1.02)), cliff_b=(FE + "fe_sea_cliff.png", 0.86, 0.7, (1.0, 1.0, 1.02)))
    s.update(over)
    return K.sheet(**s)


def water(**over):
    """The wave itself: you can walk on it, because it's stopped."""
    s = dict(forest_floor=(WT + "wt_lagoon_shallow.png", 0.96, 0.9, (0.94, 1.0, 1.06)), forest_grass=(FE + "fe_sea_mid.png", 1.35, 0.75, (0.9, 1.0, 1.15)), fern_floor=(MG + "mg_shallows_sand.png", 1.05, 0.9, (0.92, 1.02, 1.1)),
             root_earth=(WT + "wt_sea.png", 1.0, 0.9, (0.96, 1.0, 1.06)), needle_mulch=(FE + "fe_sea_shallow.png", 0.95, 0.8, (0.9, 1.0, 1.12)), bluebell=(FE + "fe_falls_foam.png", 1.15, 0.5, (1.0, 1.0, 1.04)),
             road_centre=(FE + "fe_falls_foam.png", 1.3, 0.35, (1.0, 1.0, 1.04)), road_edge=(WT + "wt_sea.png", 1.15, 0.8, (0.98, 1.0, 1.04)), canopy=(FE + "fe_sea_deep.png", 1.2, 0.9, (0.96, 1.0, 1.04)),
             cliff_a=(FE + "fe_sea_deep.png", 1.2, 0.9, (0.96, 1.0, 1.05)), cliff_b=(FE + "fe_sea_deep.png", 1.0, 0.9, (0.96, 1.0, 1.05)))
    s.update(over)
    return shore(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("fe_dead_snag", 6)], "mid": [_T("asp_pine_krummholz", 4)], "small": [_T("fe_reeds", 3), _T("sn_driftwood_salt", 2)], "woods": [_T("asp_pine_krummholz", 5), _T("asp_pine_bent", 5)]}
CLUTTER = [(0.012, 20, "fe_tide_pool", 2, K.where("fe_tide_pool")), (0.010, 24, "sn_driftwood_salt", 2, K.where("sn_driftwood_salt"))]
