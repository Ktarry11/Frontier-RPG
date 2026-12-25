"""What the two maps of the Hush share (docs/hush_brief.md, 25 Dec 2026): white grass and white stone in the dark. Art sheets KW3, KW4 and KW6."""
from tools import caverns_kit as K

GR = "tallows/ground/"
REGION = "Eastern Kingdoms - The Hush"
FLAGS = (GR + "kw_flagstones.png", 1.02, 0.6, (0.98, 0.99, 1.04))
TILES = (GR + "kw_touch_tiles.png", 1.05, 0.6, (0.98, 0.99, 1.04))
CHALK = (GR + "kw_chalk_gravel.png", 1.0, 0.6, (0.97, 0.99, 1.04))
FLOW = (GR + "kw_flowstone.png", 1.0, 0.6, (0.97, 0.99, 1.04))
ROOTS = (GR + "kw_root_soil.png", 1.05, 0.6, (0.98, 0.99, 1.03))
_C = (0.93, 0.98, 1.08)


def pale(**over):
    s = dict(forest_floor=(GR + "kw_white_grass.png", 0.9, 0.5, _C), forest_grass=(GR + "kw_white_long.png", 0.92, 0.5, _C), fern_floor=(GR + "kw_white_grass.png", 0.85, 0.5, _C),
             root_earth=(GR + "kw_white_grass.png", 0.88, 0.5, _C), needle_mulch=(GR + "kw_white_grass.png", 0.82, 0.5, _C), bluebell=(GR + "kw_silver_moss.png", 0.98, 0.6, _C),
             road_centre=(GR + "kw_chalk_gravel.png", 0.98, 0.6, _C), road_edge=(GR + "kw_white_grass.png", 0.96, 0.5, _C),
             lake_shallow=(GR + "kw_milk_water.png", 1.0, 0.6, (0.96, 1.0, 1.05)), lake_deep=(GR + "kw_milk_water.png", 0.86, 0.7, (0.9, 0.98, 1.08)), stream_bed=GR + "kw_chalk_gravel.png", lake_mud=(GR + "kw_limestone.png", 0.92, 0.6, _C),
             beach=(GR + "kw_limestone.png", 0.96, 0.6, _C), wet_sand=(GR + "kw_flowstone.png", 0.94, 0.6, _C), rocky_ground=(GR + "kw_limestone.png", 0.84, 0.6, _C), canopy=(GR + "kw_white_long.png", 0.68, 0.5, _C),
             cliff_a=(GR + "kw_chalk_cliff.png", 0.86, 0.6, _C), cliff_b=(GR + "kw_blue_rock.png", 0.9, 0.75, (1.0, 1.0, 1.05)))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("kw_thread_tree", 11), _T("kw_thread_tree", 9), _T("kw_white_stalagmite", 9)], "mid": [_T("kw_thread_tree_young", 7), _T("kw_thread_tree", 8), _T("kw_white_stalagmite", 6)], "small": [_T("kw_puff_bush", 3), _T("kw_white_tussock", 2), _T("kw_white_mushring", 3)],
         "woods": [_T("kw_thread_tree", 11), _T("kw_thread_tree_young", 9), _T("kw_thread_tree", 9)]}
CLUTTER = [(0.014, 17, "kw_white_tussock", 2, K.where("kw_white_tussock")), (0.007, 24, "kw_puff_bush", 2, K.where("kw_puff_bush")), (0.004, 30, "kw_glow_stalks", 3, K.where("kw_glow_stalks"))]
