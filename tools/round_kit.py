"""What the Round Road's map is made of (docs/round_road_brief.md): Kyle's sheets RR1 (buildings and props) and RR3 (ground), and some old cedars."""
from tools import caverns_kit as K

RR, FE = "round_road/ground/", "feralas/ground/"
REGION = "The Round Road"
PAVING = (RR + "rr_old_paving.png", 0.98, 0.75, (1.0, 1.0, 0.97))
TEMPLE = (RR + "rr_temple_paving.png", 0.98, 0.75, (1.0, 1.0, 0.98))
GRAVEL = (RR + "rr_raked_gravel.png", 0.96, 0.8, (1.0, 1.0, 0.98))
PLANKS = (RR + "rr_floorboards.png", 1.0, 0.7, (1.0, 0.98, 0.95))
TEA = (RR + "rr_furrows.png", 0.98, 0.8, (1.0, 0.99, 0.95))
RED = (RR + "rr_red_leaves.png", 0.96, 0.8, (1.0, 0.98, 0.95))
GOLD = (RR + "rr_gold_leaves.png", 0.98, 0.8, (1.0, 0.99, 0.94))
MOSS = (RR + "rr_moss.png", 0.98, 0.8, (0.98, 1.02, 0.96))
SEA = (RR + "rr_sea.png", 0.9, 0.85, (0.95, 1.0, 1.05))
NEEDLES = (RR + "rr_needles.png", 1.0, 0.8, (1.0, 0.99, 0.95))


def mountain(**over):
    s = dict(forest_floor=(RR + "rr_mountain_grass.png", 1.0, 0.8, (0.98, 1.01, 0.95)), forest_grass=(RR + "rr_mountain_grass.png", 1.05, 0.75, (0.99, 1.02, 0.95)), fern_floor=(FE + "fe_fern_floor.png", 1.02, 0.75, (0.98, 1.02, 0.97)),
             root_earth=(RR + "rr_path.png", 0.98, 0.8, (1.0, 0.98, 0.95)), needle_mulch=(RR + "rr_needles.png", 1.0, 0.8, (1.0, 0.99, 0.95)), bluebell=(RR + "rr_moss.png", 0.98, 0.8, (0.98, 1.03, 0.97)),
             road_centre=(RR + "rr_path.png", 1.1, 0.75, (1.03, 1.0, 0.95)), road_edge=(RR + "rr_needles.png", 1.0, 0.75, (1.0, 0.99, 0.95)),
             lake_shallow=(RR + "rr_river.png", 1.0, 0.8, (0.98, 1.02, 1.02)), lake_deep=(RR + "rr_river.png", 0.82, 0.85, (0.9, 1.0, 1.06)), stream_bed=RR + "rr_river_stones.png", lake_mud=(RR + "rr_river_stones.png", 0.98, 0.7, (1.0, 1.0, 0.97)),
             beach=(FE + "fe_shingle.png", 0.98, 0.75, (1.0, 0.99, 0.96)), wet_sand=(RR + "rr_river_stones.png", 0.96, 0.75, (1.0, 0.99, 0.97)), rocky_ground=(RR + "rr_cliff.png", 1.05, 0.8, (1.0, 1.0, 0.98)), canopy=(FE + "fe_deep_shade.png", 0.9, 0.8, (0.98, 1.02, 0.97)),
             cliff_a=(RR + "rr_cliff.png", 1.22, 0.75, (0.99, 1.0, 0.99)), cliff_b=(FE + "fe_granite_cliff.png", 1.02, 0.75, (0.99, 1.0, 0.98)))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("rr_cedar", 12), _T("rr_cedar", 11), _T("fe_red_cedar", 10)], "mid": [_T("rr_cedar", 9), _T("fe_red_cedar", 8), _T("rr_maple_gold", 7)], "small": [_T("fe_swordferns", 2), _T("fe_flower_shrub", 3), _T("rr_tea_bush", 2)],
         "woods": [_T("rr_cedar", 12), _T("rr_cedar", 10), _T("fe_red_cedar", 9)]}
CLUTTER = [(0.012, 17, "fe_swordferns", 2, K.where("fe_swordferns")), (0.008, 24, "fe_fern_rocks", 2, K.where("fe_fern_rocks"))]
