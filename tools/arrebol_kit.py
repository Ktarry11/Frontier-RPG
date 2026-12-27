"""What Arrebol's map is made of (docs/arrebol_brief.md): one stripe for every evening that there's ever been."""
from tools import caverns_kit as K

AR = "arrebol/ground/ar_"
REGION = "Arrebol"
#: from the bottom of a hill to the top of it, and then it starts again. A thick one's a long summer evening
ORDER = ("violet", "carmine", "tangerine", "gold", "cream", "rose", "carmine", "teal", "cream", "gold", "tangerine", "rose", "violet", "cream")


def g(name, bright=1.0, color=1.0, tint=(1.0, 1.0, 1.0)):
    return (AR + name + ".png", bright * 1.2, color * 1.06, tint)


TROD, NIGHT = g("trod", .98), g("night", 1.0)


def dusty(**over):
    s = dict(forest_floor=g("cream", .94), forest_grass=g("cream", .96), fern_floor=g("gold", .92), root_earth=g("rose", .84), needle_mulch=g("tangerine", .84), bluebell=g("gold", 1.0), road_centre=TROD, road_edge=g("trod", .86), lake_shallow=g("teal", .7), lake_deep=g("teal", .5), stream_bed=g("teal", .8), lake_mud=g("rose", .7), beach=g("cream", 1.0), wet_sand=g("rose", .8),
             rocky_ground=g("carmine", .7), canopy=g("carmine", .5), cliff_a=g("wall", 1.0), cliff_b=g("wall", .78))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("cs_wind_pine", 8), _T("ar_hoodoo", 8), _T("cs_wind_pine", 7)], "mid": [_T("cs_wind_pine", 6), _T("ar_boulder", 5), _T("ar_spire", 7)], "small": [_T("ar_tuft", 3), _T("ar_boulder", 3), _T("sn_dead_shrub", 3)], "woods": [_T("cs_wind_pine", 9), _T("cs_wind_pine", 8), _T("ar_hoodoo", 8)]}
CLUTTER = [(0.012, 21, "ar_tuft", 2, K.where("ar_tuft")), (0.003, 33, "ar_boulder", 2, K.where("ar_boulder")), (0.003, 45, "sn_dead_shrub", 2, K.where("sn_dead_shrub"))]
