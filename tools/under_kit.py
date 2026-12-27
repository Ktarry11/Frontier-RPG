"""What the World Below the World's map is made of (docs/world_below_brief.md): dark glass with lights in it, and the Barrens' own grass and trees with their colors turned round."""
from tools import caverns_kit as K

UN = "under/ground/un_"
REGION = "The World Below the World"


def g(name, bright=1.0, color=1.0, tint=(1.0, 1.0, 1.0)):
    return (UN + name + ".png", bright, color, tint)


GLASS, STARS, BLAZE, DARK, ROAD, WINDOW, GRASS, TALL, TEAL, ASH, VOID = g("glass", 1.9), g("stars", 1.9), g("blaze", 2.1), g("dark", 1.5), g("road", 2.3), g("window", 1.5), g("grass", 0.8), g("tall", 1.2), g("teal", 1.25), g("cold", 1.5), g("void", 1.4)


def under(**over):
    s = dict(forest_floor=GLASS, forest_grass=g("glass", 2.1), fern_floor=GRASS, root_earth=g("glass", 1.7), needle_mulch=g("glass", 1.8), bluebell=TEAL, road_centre=ROAD, road_edge=g("blaze", 1.9), lake_shallow=WINDOW, lake_deep=g("window", 1.9), stream_bed=WINDOW, lake_mud=TEAL, beach=TEAL, wet_sand=TEAL, rocky_ground=DARK, canopy=TALL, cliff_a=g("wall", 0.95), cliff_b=g("wall", 0.75))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("un_umbrella_acacia", 9), _T("un_acacia_tree", 9), _T("un_baobab", 10)], "mid": [_T("un_umbrella_acacia", 7), _T("un_acacia_tree", 7), _T("un_dead_tree_vulture", 6)], "small": [_T("un_thorn_scrub", 3), _T("un_golden_grass_tuft", 2)], "woods": [_T("un_umbrella_acacia", 9), _T("un_acacia_tree", 8), _T("un_green_oak", 8)]}
CLUTTER = [(0.007, 18, "un_golden_grass_tuft", 2, K.where("un_golden_grass_tuft")), (0.004, 26, "un_thorn_scrub", 2, K.where("un_thorn_scrub")), (0.002, 40, "un_termite_mound", 3, K.where("un_termite_mound"))]
