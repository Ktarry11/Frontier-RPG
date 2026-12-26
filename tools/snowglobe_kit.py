"""What the two maps of the Glass Vale share (docs/snow_globe_brief.md, Christmas Day 2026): the valley under the glass, and the hall. Old art, all of it."""
from tools import caverns_kit as K

CL, AS, CS, SK, WT = "cold_lands/ground/", "aspen/materials/", "caelora/ground/", "sky/ground/", "worldtree/ground/"
REGION = "Kalimdor - The Glass Vale"
WOOD = (CS + "cs_library_wood.png", 0.98, 0.8, (1.08, 0.96, 0.86))
STAIR = (SK + "sk_ancient_slabs.png", 0.95, 0.7, (1.0, 1.0, 1.04))
GLASS = (CL + "cl_river_ice.png", 1.12, 0.9, (0.98, 1.0, 1.04))


def snow(**over):
    s = dict(canopy=(CL + "cl_snow_steppe.png", 0.7, 0.7, (0.94, 1.0, 1.1)), forest_floor=(CL + "cl_snow_steppe.png", 0.98, 0.8, (1.0, 1.0, 1.02)), forest_grass=(CL + "cl_snow_wind.png", 0.98, 0.8, (1.0, 1.0, 1.02)), fern_floor=(AS + "asp_snow_packed.png", 0.98, 0.8, (1.0, 1.0, 1.02)),
             root_earth=(AS + "asp_snow_patch.png", 1.0, 0.8, (1.0, 1.0, 1.02)), needle_mulch=(CL + "cl_snow_wind.png", 0.95, 0.8, (1.0, 1.0, 1.02)), bluebell=(CL + "cl_snow_wind.png", 1.02, 0.8, (1.0, 1.0, 1.02)),
             road_centre=(CL + "cl_river_ice.png", 0.98, 0.7, (0.94, 1.0, 1.08)), road_edge=(CL + "cl_river_ice.png", 1.06, 0.6, (0.96, 1.0, 1.06)),
             lake_shallow=(CL + "cl_river_ice.png", 1.1, 0.8, (0.98, 1.0, 1.04)), lake_deep=(AS + "asp_pond_ice.png", 1.05, 0.9, (0.98, 1.0, 1.04)), stream_bed=CL + "cl_river_ice.png", lake_mud=(CL + "cl_snow_wind.png", 0.95, 0.7, (1.0, 1.0, 1.04)),
             beach=(CL + "cl_snow_wind.png", 1.0, 0.8, (1.0, 1.0, 1.02)), wet_sand=(CL + "cl_snow_wind.png", 0.95, 0.8, (1.0, 1.0, 1.02)), rocky_ground=(CL + "cl_stone_frost.png", 1.0, 0.7, (1.0, 1.0, 1.02)),
             cliff_a=(CL + "cl_river_ice.png", 0.9, 0.6, (0.96, 1.0, 1.06)), cliff_b=(CL + "cl_river_ice.png", 0.8, 0.6, (0.96, 1.0, 1.06)))
    s.update(over)
    return K.sheet(**s)


def shelf(**over):
    """The hall: painted wood, and a bit of dust."""
    w = lambda k, t=(1.04, 0.98, 0.9): (CS + "cs_library_wood.png", k, 0.8, t)      # noqa: E731
    s = dict(forest_floor=w(0.98), forest_grass=w(1.06), fern_floor=w(0.9), root_earth=w(0.94), needle_mulch=w(1.0), bluebell=w(1.08), canopy=w(0.8), road_centre=(SK + "sk_deck_pale.png", 0.62, 0.6, (1.04, 0.96, 0.86)), road_edge=w(1.02), cliff_a=w(0.6), cliff_b=w(0.5))
    for q in ("rocky_ground", "beach", "wet_sand", "lake_mud", "cliff_a", "cliff_b"):
        s.setdefault(q, w(0.7))
    s.update(over)
    return snow(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("ps_snow_pines", 8)], "mid": [_T("asp_pine_tall", 7), _T("ps_snow_pines", 7)], "small": [_T("asp_pine_young", 4), _T("ps_snow_boulder", 3)], "woods": [_T("ps_snow_pines", 8), _T("asp_pine_tall", 8), _T("asp_pine_young", 5)]}
CLUTTER = [(0.012, 22, "asp_pine_young", 3, K.where("asp_pine_young")), (0.010, 24, "ps_snow_boulder", 2, K.where("ps_snow_boulder"))]
