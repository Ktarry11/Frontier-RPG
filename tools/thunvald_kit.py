"""What Thunvald's zones share (docs/thunvald_plan.md, 27 Dec 2026): the giants' own ground, and their things at the size that they made them. Every zone lays its own sheet out of these, so no two look alike."""
from tools import caverns_kit as K

TH = "thunvald/th_"


def g(name, bright=1.0, color=1.0, tint=(1.0, 1.0, 1.0)):
    return (TH + name + ".png", bright, color, tint)


def on_top(L, name, x, foot, height):
    """Something standing where nobody walks: on a plinth, or a cliff. It goes exactly where it's put, and it stops nobody."""
    from PIL import Image
    path = K.where(name) + name + ".png"
    w, h = Image.open(path).size
    wide = max(1, round(height * w / h))
    L.z.add_landmark(path, x - wide // 2, foot - height + 1, wide, height, solid=False)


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


def steppe(**over):
    """Vidmark: gold, to the horizon, and green wherever a shadow lies."""
    s = dict(forest_floor=g("gold_grass", 1.02), forest_grass=g("gold_grass", 1.12), fern_floor=g("stubble", .98, .9), root_earth=g("stubble", 1.02), needle_mulch=g("gold_grass", .92), bluebell=g("flower_turf", .98), road_centre=g("rutted_path", 1.08), road_edge=g("cracked_clay", .86),
             lake_shallow=g("reeds", 1.0), lake_deep=("feralas/ground/fe_sea_mid.png", .86, .8, (1.0, 1.0, .96)), stream_bed=g("river_stones", .9), lake_mud=g("peat_bog", .9), beach=g("cracked_clay", 1.0), wet_sand=g("peat_bog", .9),
             rocky_ground=g("gold_grass", .96), canopy=g("stubble", .7), cliff_a=g("block_wall", 1.22), cliff_b=g("scree", .96))
    s.update(over)
    return K.sheet(**s)


STEPPE_TREES = {"big": [_T("th_wind_pine", 9)], "mid": [_T("th_wind_pine", 6), _T("asp_grass_tussock", 3)], "small": [_T("asp_grass_tussock", 3), _T("sn_dead_shrub", 3)], "woods": [_T("th_wind_pine", 10), _T("th_wind_pine", 8)]}
STEPPE_CLUTTER = [(0.020, 18, "asp_grass_tussock", 2, K.where("asp_grass_tussock")), (0.002, 27, "sn_dead_shrub", 2, K.where("sn_dead_shrub"))]


def farm(**over):
    """Sunnavang: stubble and clover, plowed earth, and hedges that are cliffs."""
    s = dict(forest_floor=g("stubble", 1.02, .95), forest_grass=g("clover", 1.06), fern_floor=g("stubble", 1.08, .9), root_earth=g("plowed", 1.0), needle_mulch=g("stubble", .94), bluebell=g("flower_turf", 1.02), road_centre=g("rutted_path", 1.05), road_edge=g("plowed", .95),
             lake_shallow=g("reeds", 1.02), lake_deep=("feralas/ground/fe_sea_mid.png", .92, .8, (.96, 1.02, .98)), stream_bed=g("river_stones", .95), lake_mud=g("peat_bog", .95), beach=g("clover", .9), wet_sand=g("peat_bog", 1.0),
             rocky_ground=g("stubble", .98), canopy=g("gold_grass", .74, 1.0, (1.06, .98, .72)), cliff_a=g("root_moss", .92, .95), cliff_b=g("root_moss", .74))
    s.update(over)
    return K.sheet(**s)


FARM_TREES = {"big": [_T("cs_sky_wheat", 11), _T("cs_sky_wheat", 12)], "mid": [_T("cs_sky_wheat", 8), _T("asp_grass_tussock", 3)], "small": [_T("asp_grass_tussock", 3), _T("th_barley_sheaf", 5)], "woods": [_T("cs_sky_wheat", 12), _T("cs_sky_wheat", 13), _T("cs_sky_wheat", 10)]}
FARM_CLUTTER = [(0.012, 18, "asp_grass_tussock", 2, K.where("asp_grass_tussock"))]


def boreal(**over):
    """Barskog: snow, needles and frozen ground, and trunks as wide as towers."""
    s = dict(forest_floor=g("packed_snow", 1.0, .50, (.98, .99, 1.03)), forest_grass=("frontier_town/ground/ft_snow_powder.png", 1.0, .50, (.98, .99, 1.03)), fern_floor=g("packed_snow", .92, .55), root_earth=g("packed_snow", .84, .6), needle_mulch=g("packed_snow", .88, .6), bluebell=g("birch_leaves", .98), road_centre=g("frost_soil", 1.06), road_edge=g("packed_snow", .82, .6),
             lake_shallow=g("glacier_ice", .96), lake_deep=g("glacier_ice", .72), stream_bed=g("river_stones", .9), lake_mud=g("frost_soil", .85), beach=g("packed_snow", 1.0), wet_sand=g("frost_soil", .9),
             rocky_ground=g("packed_snow", .86, .6), canopy=g("pine_needles", .50, .9, (.86, .98, 1.10)), cliff_a=("worldtree/ground/wt_lichen_bark.png", .92, .82), cliff_b=("worldtree/ground/wt_root_bark.png", .80, .85))
    s.update(over)
    return K.sheet(**s)


BOREAL_TREES = {"big": [_T("ps_snow_pines", 12), _T("mg_silver_birch", 13)], "mid": [_T("ps_snow_pines", 9), _T("mg_silver_birch", 9)], "small": [_T("ps_snow_pines", 6), _T("asp_ferns", 2)], "woods": [_T("ps_snow_pines", 15), _T("ps_snow_pines", 13), _T("mg_silver_birch", 14)]}
BOREAL_CLUTTER = [(0.006, 18, "asp_grass_tussock", 2, K.where("asp_grass_tussock"))]


def gorge(**over):
    """Kvernfoss: wet green everything, and white water."""
    s = dict(forest_floor=g("flower_turf", 1.12, .95, (.92, 1.02, .92)), forest_grass=g("clover", 1.12), fern_floor=g("root_moss", 1.28, .95), root_earth=g("flower_turf", 1.04, .9), needle_mulch=g("clover", .98), bluebell=g("flower_turf", 1.10), road_centre=g("rutted_path", 1.02, .75), road_edge=g("river_stones", .96),
             lake_shallow=("feralas/ground/fe_sea_mid.png", 1.36, .75, (.90, 1.06, 1.06)), lake_deep=("feralas/ground/fe_sea_mid.png", 1.04, .85, (.80, 1.02, 1.10)), stream_bed=g("river_stones", 1.0), lake_mud=g("river_stones", .84), beach=g("river_stones", 1.08), wet_sand=g("river_stones", .86),
             rocky_ground=g("river_stones", 1.0), canopy=g("root_moss", .80), cliff_a=g("root_moss", 1.12, .8), cliff_b=g("scree", 1.10, .7, (.96, 1.0, .98)))
    s.update(over)
    return K.sheet(**s)


GORGE_TREES = {"big": [_T("mg_willow", 12), _T("fe_bigleaf_maple", 13), _T("mg_ancient_oak", 12)], "mid": [_T("mg_willow", 8), _T("fe_bigleaf_maple", 8)], "small": [_T("asp_ferns", 3), _T("asp_ferns", 2), _T("asp_willow_thicket", 4)], "woods": [_T("fe_bigleaf_maple", 14), _T("mg_ancient_oak", 13), _T("fe_bigleaf_maple", 12)]}
GORGE_CLUTTER = [(0.022, 18, "asp_ferns", 2, K.where("asp_ferns")), (0.006, 27, "ps_reed_clump", 2, K.where("ps_reed_clump"))]


def downs(**over):
    """Haugland: short green turf with the evening on it, and white chalk wherever it's been worn through."""
    turf = (1.10, 1.06, .74)
    s = dict(forest_floor=g("silver_grass", 1.02, 1.0, turf), forest_grass=g("silver_grass", 1.14, 1.0, turf), fern_floor=g("flower_turf", 1.0, .9, (1.06, 1.02, .84)), root_earth=g("silver_grass", .94, 1.0, turf), needle_mulch=g("silver_grass", .96, 1.0, turf), bluebell=g("flower_turf", 1.12), road_centre=("tallows/ground/kw_chalk_gravel.png", 1.16, .7), road_edge=("tallows/ground/kw_chalk_gravel.png", .96, .8),
             lake_shallow=("feralas/ground/fe_sea_mid.png", 1.20, .7, (1.0, 1.02, 1.0)), lake_deep=("feralas/ground/fe_sea_mid.png", .92, .8), stream_bed=("tallows/ground/kw_chalk_gravel.png", .9), lake_mud=("tallows/ground/kw_chalk_gravel.png", 1.0), beach=("tallows/ground/kw_chalk_gravel.png", 1.1), wet_sand=("tallows/ground/kw_chalk_gravel.png", .9),
             rocky_ground=g("silver_grass", .98, 1.0, turf), canopy=g("silver_grass", .66, 1.0, turf), cliff_a=("tallows/ground/kw_chalk_gravel.png", 1.02, .7), cliff_b=g("scree", 1.0))
    s.update(over)
    return K.sheet(**s)


DOWNS_TREES = {"big": [_T("th_wind_pine", 9)], "mid": [_T("th_wind_pine", 7), _T("asp_grass_tussock", 3)], "small": [_T("asp_grass_tussock", 3), _T("asp_grass_tussock", 2)], "woods": [_T("th_wind_pine", 10), _T("mg_ancient_oak", 11)]}
DOWNS_CLUTTER = [(0.012, 18, "asp_grass_tussock", 2, K.where("asp_grass_tussock"))]


def hearth(**over):
    """Stenhald: snow on the doorstep, and boards, slabs and firelight inside. Everything that stands up out of the ground's a wall of whole trees."""
    s = dict(forest_floor=g("packed_snow", .98, .5, (1.0, .99, 1.01)), forest_grass=("frontier_town/ground/ft_snow_powder.png", .98, .5, (1.0, .99, 1.01)), fern_floor=g("packed_snow", .90, .55), root_earth=g("frost_soil", 1.02), needle_mulch=g("packed_snow", .86, .6), bluebell=g("frost_soil", 1.0), road_centre=g("rutted_path", 1.04, .7), road_edge=g("frost_soil", .92),
             lake_shallow=g("glacier_ice", .96), lake_deep=g("glacier_ice", .72), stream_bed=g("river_stones", .9), lake_mud=g("frost_soil", .85), beach=g("packed_snow", 1.0), wet_sand=g("frost_soil", .9),
             rocky_ground=g("packed_snow", .84, .6), canopy=g("pine_needles", .50, .9, (.86, .98, 1.10)), cliff_a=g("log_wall", 1.02), cliff_b=g("log_wall", .70))
    s.update(over)
    return K.sheet(**s)


HEARTH_TREES = {"big": [_T("ps_snow_pines", 12)], "mid": [_T("ps_snow_pines", 9)], "small": [_T("ps_snow_pines", 6)], "woods": [_T("ps_snow_pines", 14), _T("ps_snow_pines", 12)]}


def jungle(**over):
    """Regndal: leaves, moss, black mud, and green water, and it's raining on all of it."""
    s = dict(forest_floor=g("root_moss", 1.20, .95, (.88, 1.06, .90)), forest_grass=g("jungle_floor", 1.42, .85), fern_floor=("feralas/ground/fe_swordfern.png", .92, .85), root_earth=("feralas/ground/fe_loam_roots.png", 1.10, .75), needle_mulch=g("jungle_floor", 1.24, .8), bluebell=("feralas/ground/fe_moss_stones.png", 1.08, .9), road_centre=g("rutted_path", .98, .78), road_edge=("feralas/ground/fe_loam_roots.png", .80, .7),
             lake_shallow=("feralas/ground/fe_reed_water.png", 1.18, .85), lake_deep=("feralas/ground/fe_river_deep.png", .96, .85), stream_bed=g("river_stones", .8), lake_mud=g("peat_bog", .92), beach=g("river_stones", .92), wet_sand=g("peat_bog", .84),
             rocky_ground=g("root_moss", .84), canopy=g("jungle_floor", .60), cliff_a=("feralas/ground/fe_moss_stones.png", .98, .85), cliff_b=g("scree", .84, .8, (.90, 1.0, .92)))
    s.update(over)
    return K.sheet(**s)


JUNGLE_TREES = {"big": [_T("fe_vine_giant", 14), _T("stv_tree_buttress", 11), _T("stv_tree_vined", 12), _T("fe_moss_curtain_tree", 12)], "mid": [_T("stv_tree_cluster", 9), _T("stv_tree_fern", 7), _T("fe_tree_fern", 7)], "small": [_T("stv_elephant_ear", 4), _T("stv_fern_clump", 3), _T("stv_ginger_flower", 3), _T("stv_bromeliad", 2)], "woods": [_T("fe_vine_giant", 15), _T("stv_tree_vined", 13), _T("stv_tree_buttress", 13), _T("stv_tree_cluster", 11)]}
JUNGLE_CLUTTER = [(0.020, 18, "stv_fern_clump", 2, K.where("stv_fern_clump")), (0.008, 27, "stv_elephant_ear", 3, K.where("stv_elephant_ear")), (0.003, 30, "stv_ginger_flower", 2, K.where("stv_ginger_flower"))]


def lake(**over):
    """Holmgang: short grass, clean sand, and water that you can see right down through."""
    s = dict(forest_floor=g("silver_grass", 1.16, .95, (.96, 1.06, .92)), forest_grass=g("flower_turf", 1.18, .95), fern_floor=g("clover", 1.06, .9), root_earth=g("pine_needles", 1.10, .8), needle_mulch=g("pine_needles", 1.02, .8), bluebell=g("flower_turf", 1.24), road_centre=g("rutted_path", 1.14, .7), road_edge=g("pebble_beach", 1.10, .7),
             lake_shallow=("feralas/ground/fe_sea_shallow.png", 1.14, .80, (.92, 1.02, 1.06)), lake_deep=("feralas/ground/fe_sea_mid.png", 1.26, .85, (.84, 1.0, 1.10)), stream_bed=g("pebble_beach", 1.1), lake_mud=g("pebble_beach", 1.0), beach=g("pebble_beach", 1.24, .7), wet_sand=g("pebble_beach", .98, .7),
             rocky_ground=g("river_stones", 1.10, .8), canopy=g("pine_needles", .56, .9, (.90, 1.0, 1.04)), cliff_a=g("basalt", 1.70, .8, (1.0, 1.02, 1.06)), cliff_b=g("scree", 1.06, .8))
    s.update(over)
    return K.sheet(**s)


LAKE_TREES = {"big": [_T("mg_silver_birch", 12), _T("fe_sitka_spruce", 13), _T("mg_pine", 11)], "mid": [_T("mg_silver_birch", 9), _T("mg_pine", 8)], "small": [_T("ps_reed_clump", 3), _T("asp_ferns", 2), _T("mg_pine", 5)], "woods": [_T("fe_sitka_spruce", 14), _T("mg_pine", 12), _T("mg_silver_birch", 13)]}
LAKE_CLUTTER = [(0.010, 18, "asp_grass_tussock", 2, K.where("asp_grass_tussock")), (0.004, 27, "ps_reed_clump", 2, K.where("ps_reed_clump"))]


def dunes(**over):
    """Stenmel: white sand, and every grain of it was somebody."""
    s = dict(forest_floor=g("marble_sand", 1.52, .5, (1.02, 1.0, .97)), forest_grass=g("carved_sand", 1.62, .4, (1.02, 1.0, .97)), fern_floor=g("marble_sand", 1.44, .5), root_earth=g("marble_sand", 1.38, .55), needle_mulch=g("marble_sand", 1.46, .45), bluebell=g("marble_sand", 1.56, .5), road_centre=g("block_wall", 1.70, .40, (1.03, 1.0, .95)), road_edge=g("marble_sand", 1.34, .55),
             lake_shallow=("feralas/ground/fe_sea_shallow.png", 1.20, .85), lake_deep=("feralas/ground/fe_sea_mid.png", 1.24, .85), stream_bed=g("marble_sand", 1.0, .5), lake_mud=g("carved_sand", .92, .6), beach=g("marble_sand", 1.5, .5), wet_sand=g("marble_sand", 1.1, .6),
             rocky_ground=g("scree", 1.56, .4), canopy=g("marble_sand", .82, .5), cliff_a=g("block_wall", 1.80, .4, (1.03, 1.0, .94)), cliff_b=g("scree", 1.60, .4, (1.03, 1.0, .95)))
    s.update(over)
    return K.sheet(**s)


DUNE_TREES = {"big": [_T("th_worn_statue", 9)], "mid": [_T("th_worn_statue", 6), _T("ent_side_standing_stones_a", 5)], "small": [_T("asp_grass_tussock", 2)], "woods": [_T("stv_palm_young", 7), _T("stv_screw_pine", 8)]}
DUNE_CLUTTER = [(0.002, 18, "asp_grass_tussock", 2, K.where("asp_grass_tussock"))]


def storm(**over):
    """Tordenvik: wet black rock, and grass that's been struck so often that it's gone gold."""
    s = dict(forest_floor=("caelora/ground/cs_storm_grass.png", .92, .70, (.90, 1.0, .96)), forest_grass=("caelora/ground/cs_storm_wet_grass.png", .94, .70, (.90, 1.0, .96)), fern_floor=g("silver_grass", .98, .8), root_earth=g("basalt", 1.30, .8), needle_mulch=g("silver_grass", .90, .8), bluebell=g("silver_grass", 1.10, .8), road_centre=g("pebble_beach", 1.06, .7), road_edge=g("basalt", 1.22, .8),
             lake_shallow=("feralas/ground/fe_sea_mid.png", 1.0, .8), lake_deep=("feralas/ground/fe_sea_mid.png", .72, .8), stream_bed=g("river_stones", .9), lake_mud=g("basalt", 1.1), beach=g("pebble_beach", 1.02, .7), wet_sand=g("pebble_beach", .86, .7),
             rocky_ground=g("basalt", 1.34, .8), canopy=g("silver_grass", .60, .8), cliff_a=g("basalt", 1.18, .9, (.96, 1.0, 1.10)), cliff_b=g("basalt", .92, .9))
    s.update(over)
    return K.sheet(**s)


STORM_TREES = {"big": [_T("asp_snag_charred", 12), _T("ff_dead_crystal_tree", 9)], "mid": [_T("asp_snag_charred", 8), _T("th_wind_pine", 8)], "small": [_T("asp_grass_tussock", 3), _T("asp_grass_tussock", 2)], "woods": [_T("cs_crystal_tree_blue", 12), _T("cs_crystal_tree_blue", 10), _T("asp_snag_charred", 11)]}
STORM_CLUTTER = [(0.012, 18, "asp_grass_tussock", 2, K.where("asp_grass_tussock"))]
