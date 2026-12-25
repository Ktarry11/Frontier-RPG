"""What the two maps of the Hinterlands share (docs/hinterlands_brief.md, 25 Dec 2026): high green forest over granite, with a sea at the bottom of it. Old art, all of it."""
from tools import caverns_kit as K

FE, MG, AS, STV = "feralas/ground/", "moonglade/ground/", "aspen/materials/", "stranglethorn/materials/"
REGION = "Eastern Kingdoms - The Hinterlands"
PLANKS = (STV + "stv_planks.png", 0.92, 0.7, (1.0, 0.98, 0.95))
RUIN = (FE + "fe_marble_moss.png", 0.95, 0.75, (0.98, 1.0, 0.98))
STEPS = (STV + "stv_ruin.png", 1.0, 0.7, (1.0, 0.99, 0.94))
PLAZA = (STV + "stv_plaza.png", 1.0, 0.7, (1.02, 1.0, 0.95))


def highland(**over):
    s = dict(forest_floor=(FE + "fe_highland_meadow.png", 1.08, 0.8, (0.98, 1.02, 0.96)), forest_grass=(FE + "fe_lush_grass.png", 1.0, 0.75, (0.98, 1.02, 0.96)), fern_floor=(FE + "fe_fern_floor.png", 1.08, 0.75, (0.98, 1.02, 0.97)),
             root_earth=(FE + "fe_loam_roots.png", 1.0, 0.8, (1.0, 0.98, 0.95)), needle_mulch=(FE + "fe_forest_floor.png", 1.08, 0.8, (1.0, 0.98, 0.95)), bluebell=(FE + "fe_sorrel_moss.png", 0.98, 0.7, (0.98, 1.03, 0.97)),
             road_centre=(FE + "fe_mud_trail.png", 1.14, 0.75, (1.03, 1.0, 0.95)), road_edge=(FE + "fe_needle_path.png", 1.02, 0.75, (1.0, 0.99, 0.95)),
             lake_shallow=(FE + "fe_river_shallow.png", 0.96, 0.8, (0.96, 1.02, 1.03)), lake_deep=(FE + "fe_river_deep.png", 0.96, 0.85, (0.94, 1.0, 1.05)), stream_bed=FE + "fe_river_gravel.png", lake_mud=(FE + "fe_moss_stones.png", 0.98, 0.7, (1.0, 1.0, 0.97)),
             beach=(FE + "fe_beach_sand.png", 0.98, 0.75, (1.0, 0.99, 0.96)), wet_sand=(FE + "fe_shingle.png", 0.96, 0.75, (1.0, 0.99, 0.97)), rocky_ground=(FE + "fe_granite.png", 0.95, 0.8, (1.0, 1.0, 0.98)), canopy=(FE + "fe_deep_shade.png", 0.92, 0.8, (0.98, 1.02, 0.97)),
             cliff_a=(FE + "fe_granite_cliff.png", 0.95, 0.75, (0.99, 1.0, 0.99)), cliff_b=(AS + "asp_granite_lichen.png", 0.86, 0.75, (0.99, 1.0, 0.98)))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("fe_red_cedar", 11), _T("fe_sitka_spruce", 11), _T("asp_pine_tall", 10)], "mid": [_T("fe_sitka_spruce", 8), _T("asp_pine_tall", 7), _T("fe_red_cedar", 8)], "small": [_T("asp_pine_young", 4), _T("fe_swordferns", 2), _T("fe_flower_shrub", 3)],
         "woods": [_T("fe_red_cedar", 11), _T("fe_sitka_spruce", 10), _T("asp_pine_tall", 9)]}
CLUTTER = [(0.014, 17, "fe_swordferns", 2, K.where("fe_swordferns")), (0.008, 24, "fe_fern_rocks", 2, K.where("fe_fern_rocks")), (0.006, 30, "fe_highland_flowers", 2, K.where("fe_highland_flowers"))]
