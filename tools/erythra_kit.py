"""What Erythra's map is made of (docs/erythra_brief.md): red snow in rings, the pine wood that's under it, and white where it's gone."""
from tools import caverns_kit as K

EY = "erythra/ground/ey_"
SP = "silverpine/materials/sp_"
REGION = "Erythra"


def g(name, bright=1.0, color=1.0, tint=(1.0, 1.0, 1.0)):
    return (EY + name + ".png", bright, color, tint)


def w(name, bright=1.0, color=1.0, tint=(1.0, 1.0, 1.0)):
    return (SP + name + ".png", bright, color, tint)


SNOW, SOFT, DEEP, PACKED, WHITE, FROST, IRON = g("snow", 1.02), g("soft", 1.0), g("deep", .95), g("packed", .92), g("white", .98), g("frost", .95), g("iron", 1.0)
PINE, MULCH, FERN = w("pine_floor", 1.55, .9, (1.06, .94, .9)), w("needle_mulch", 1.5, .9, (1.08, .92, .88)), w("fern_floor", 1.5, 1.0, (1.0, .98, .9))


def red(**over):
    s = dict(forest_floor=SNOW, forest_grass=g("snow", 1.0), fern_floor=SOFT, root_earth=g("deep", .9), needle_mulch=g("snow", .84), bluebell=SOFT, road_centre=PACKED, road_edge=g("packed", .82), lake_shallow=g("deep", .7), lake_deep=g("deep", .55), stream_bed=DEEP, lake_mud=DEEP, beach=SOFT, wet_sand=DEEP, rocky_ground=g("deep", .72), canopy=g("deep", .6),
             cliff_a=g("wall", 1.0), cliff_b=g("wall", .8))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("ey_pine_tall", 10), _T("ey_pine_trio", 9), _T("ey_tip", 7)], "mid": [_T("ey_tips", 6), _T("ey_tip", 5), _T("ey_pine_bent", 7)], "small": [_T("ey_tip", 3), _T("ey_boulder", 3)], "woods": [_T("ey_pine_tall", 11), _T("ey_pine_trio", 10), _T("ey_pines_red", 8), _T("ey_dead", 8)]}
CLUTTER = [(0.006, 20, "ey_tip", 2, K.where("ey_tip")), (0.003, 34, "ey_boulder", 2, K.where("ey_boulder"))]
