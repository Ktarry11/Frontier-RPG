"""What Thunvald's zones share (docs/thunvald_plan.md, 27 Dec 2026): the giants' own ground, and their things at the size that they made them. Every zone lays its own sheet out of these, so no two look alike."""
from tools import caverns_kit as K

TH = "thunvald/th_"


def g(name, bright=1.0, color=1.0, tint=(1.0, 1.0, 1.0)):
    return (TH + name + ".png", bright, color, tint)


def fjord(**over):
    """Skarhavn: turf, black pebbles and cold clear water."""
    s = dict(forest_floor=g("flower_turf", .92, .82), forest_grass=g("silver_grass", 1.04), fern_floor=g("clover", .98, .8), root_earth=g("river_stones", 1.0, .9), needle_mulch=g("pine_needles", .92, .7), bluebell=g("flower_turf", .98), road_centre=g("rutted_path", .96, .8), road_edge=g("scree", .9),
             lake_shallow=("feralas/ground/fe_sea_mid.png", 1.12, .85, (.9, 1.0, 1.06)), lake_deep=("feralas/ground/fe_sea_mid.png", .74, .95, (.82, .96, 1.1)), stream_bed=g("river_stones", .9), lake_mud=g("pebble_beach", .8), beach=g("pebble_beach", 1.12), wet_sand=g("pebble_beach", .86),
             rocky_ground=g("river_stones", 1.0, .85), canopy=g("pine_needles", .6), cliff_a=g("basalt", 1.55, .9, (1.0, 1.02, 1.08)), cliff_b=g("scree", .95))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
FJORD_TREES = {"big": [_T("mg_pine", 11), _T("fe_sitka_spruce", 12), _T("th_wind_pine", 11)], "mid": [_T("mg_pine", 8), _T("th_wind_pine", 8), _T("fe_sitka_spruce", 8)], "small": [_T("mg_pine", 5), _T("asp_ferns", 2), _T("th_wind_pine", 5)], "woods": [_T("mg_pine", 12), _T("fe_sitka_spruce", 13), _T("fe_sitka_spruce", 10)]}
FJORD_CLUTTER = [(0.012, 18, "asp_ferns", 2, K.where("asp_ferns")), (0.004, 27, "asp_grass_tussock", 2, K.where("asp_grass_tussock"))]
