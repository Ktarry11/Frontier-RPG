"""What the two maps of the Tallows share (docs/tallows_brief.md, 25 Dec 2026): hills of old candle wax, honey and cream, under a roof you can't see. Art sheets KW2, KW4 and KW6."""
from tools import caverns_kit as K

GR = "tallows/ground/"
REGION = "Eastern Kingdoms - The Tallows"
COBBLE = (GR + "kw_wax_cracked.png", 0.98, 0.6, (1.0, 0.94, 0.84))
PLANKS = (GR + "kw_wax_planks.png", 1.0, 0.7, (1.0, 1.0, 1.0))
IVORY = (GR + "kw_temple_floor.png", 0.98, 0.7, (1.0, 0.99, 0.96))
BRICK = (GR + "kw_sooty_brick.png", 1.05, 0.7, (1.0, 1.0, 1.0))
ASH = (GR + "kw_wick_ash.png", 1.0, 0.75, (1.0, 1.0, 1.0))
HONEY = (GR + "kw_wax_honey.png", 0.98, 0.75, (1.0, 1.0, 1.0))


def waxland(**over):
    s = dict(forest_floor=(GR + "kw_wax_cream.png", 0.92, 0.6, (1.0, 0.95, 0.85)), forest_grass=(GR + "kw_wick_grass.png", 0.86, 0.6, (1.0, 0.95, 0.85)), fern_floor=(GR + "kw_wax_cream.png", 0.8, 0.6, (1.0, 0.92, 0.78)),
             root_earth=(GR + "kw_wax_cracked.png", 0.72, 0.6, (1.0, 0.94, 0.84)), needle_mulch=(GR + "kw_wax_cream.png", 0.74, 0.6, (1.0, 0.92, 0.8)), bluebell=(GR + "kw_wax_honey.png", 0.8, 0.6, (1.0, 1.0, 1.0)),
             road_centre=(GR + "kw_wax_cracked.png", 1.04, 0.6, (1.0, 0.97, 0.9)), road_edge=(GR + "kw_wax_cream.png", 0.98, 0.6, (1.0, 0.95, 0.86)),
             lake_shallow=(GR + "kw_wax_liquid.png", 1.05, 0.8, (1.02, 1.0, 0.95)), lake_deep=(GR + "kw_wax_liquid.png", 0.86, 0.85, (1.0, 0.92, 0.82)), stream_bed=GR + "kw_wax_honey.png", lake_mud=(GR + "kw_wax_honey.png", 0.86, 0.6, (1.0, 1.0, 1.0)),
             beach=(GR + "kw_wax_cream.png", 0.94, 0.6, (1.0, 0.93, 0.8)), wet_sand=(GR + "kw_wax_honey.png", 0.84, 0.6, (1.0, 1.0, 1.0)), rocky_ground=(GR + "kw_wax_cracked.png", 0.8, 0.6, (1.0, 0.95, 0.86)), canopy=(GR + "kw_wax_cream.png", 0.66, 0.6, (1.0, 0.9, 0.76)),
             cliff_a=(GR + "kw_wax_cliff.png", 0.95, 0.75, (1.0, 0.95, 0.86)), cliff_b=(GR + "kw_soot_rock.png", 0.95, 0.75, (1.0, 1.0, 1.0)))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("kw_wax_tree", 10), _T("kw_wax_pillar", 10), _T("kw_wax_tree", 9)], "mid": [_T("kw_wax_tree", 7), _T("kw_wax_pillar", 7), _T("kw_wax_stumps", 4)], "small": [_T("kw_wax_mushrooms", 3), _T("kw_wick_reeds", 3), _T("kw_wax_stumps", 3)],
         "woods": [_T("kw_wax_tree", 10), _T("kw_wax_tree", 8), _T("kw_wax_pillar", 9)]}
DEAD = {"big": [_T("kw_wax_tree_dead", 10), _T("kw_wax_pillar", 10), _T("kw_wax_tree_dead", 9)], "mid": [_T("kw_wax_tree_dead", 7), _T("kw_wax_pillar", 7), _T("kw_wax_stumps", 4)], "small": [_T("kw_wax_mushrooms", 3), _T("kw_wax_stumps", 3), _T("kw_wick_reeds", 3)],
        "woods": [_T("kw_wax_tree_dead", 10), _T("kw_wax_tree_dead", 8), _T("kw_wax_stumps", 5)]}
CLUTTER = [(0.012, 17, "kw_wick_reeds", 2, K.where("kw_wick_reeds")), (0.008, 24, "kw_wax_mushrooms", 2, K.where("kw_wax_mushrooms")), (0.006, 30, "kw_wax_stumps", 2, K.where("kw_wax_stumps"))]
