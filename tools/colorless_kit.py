"""What the Colorless Country's map is made of (docs/colorless_country_brief.md): ground that we already had with the color taken out of it, and inside the rings the same ground with too much."""
from tools import caverns_kit as K

CS, MG, WS = "caelora/ground/", "moonglade/ground/", "frontier_town/ground/"
REGION = "The Colorless Country"
#: a dye: red, yellow and blue. A material's (path, how bright, how much of its own color, tint), so a grey one takes the tint whole
RED, YELLOW, BLUE = (1.55, 0.34, 0.36), (1.5, 1.22, 0.32), (0.34, 0.62, 1.6)


def grey(path, bright=1.0, warm=0.0):
    return (path + ".png", bright, 0.03, (1.0 + warm, 1.0, 1.0 - warm))


def dyed(path, dye, bright=1.0):
    return (path + ".png", bright, 0.0, dye)


POPPIES = dyed(CS + "cs_flowerbed", (1.7, 0.36, 0.34), 1.05)
MADDER = dyed(CS + "cs_manicured_turf", (1.65, 0.36, 0.34), 1.45)
WELD = (CS + "cs_gold_grassland.png", 1.15, 1.25, (1.08, 1.04, 0.8))
BUTTERCUPS = dyed(CS + "cs_flowerbed", (1.55, 1.3, 0.3), 1.15)
WOAD = (CS + "cs_sapphire_grass.png", 0.95, 1.3, (0.92, 1.0, 1.14))
HEATHER = dyed(CS + "cs_flowerbed", (0.42, 0.7, 1.6), 1.05)
CHALK, BLANK = grey(MG + "mg_sand", 1.5), grey(WS + "ft_snow_powder", 1.1)
FLAGS, RUGS = grey(CS + "cs_market_flags", 1.12), (CS + "cs_patchwork_rugs.png", 1.05, 1.2, (1.0, 1.0, 1.0))
BASIN = grey(CS + "cs_cracked_mud", 0.92)
STREAM = {"red": dyed(MG + "mg_lake_ripple", RED, 1.25), "yellow": dyed(MG + "mg_lake_ripple", YELLOW, 1.35), "blue": dyed(MG + "mg_lake_ripple", BLUE, 1.2)}


def country(**over):
    s = dict(forest_floor=grey(CS + "cs_manicured_turf", 1.3), forest_grass=grey(CS + "cs_gold_grassland", 1.02), fern_floor=grey(CS + "cs_storm_grass", 1.15), root_earth=grey(MG + "mg_footpath", 1.02), needle_mulch=grey(CS + "cs_manicured_turf", 0.95),
             bluebell=grey(CS + "cs_flower_meadow", 1.05), road_centre=grey(MG + "mg_footpath", 1.32), road_edge=grey(MG + "mg_footpath", 1.08), lake_shallow=dyed(MG + "mg_lake_ripple", (1.15, 0.62, 1.1), 1.15), lake_deep=dyed(MG + "mg_lake_mid", (0.9, 0.42, 0.95), 0.9), stream_bed=MG + "mg_river_stones.png",
             lake_mud=grey(MG + "mg_pebbles", 1.0), beach=grey(MG + "mg_pebbles", 1.1), wet_sand=grey(MG + "mg_pebbles", 0.95), rocky_ground=grey(MG + "mg_scree", 1.05), canopy=grey(MG + "mg_deep_shade", 0.95), cliff_a=grey(MG + "mg_mountain_rock", 1.2), cliff_b=grey(MG + "mg_cliff_wall", 1.05))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("cc_ancient_oak", 11), _T("cc_willow", 10), _T("cc_silver_birch", 10)], "mid": [_T("cc_blossom_tree", 8), _T("cc_silver_birch", 8), _T("cc_twisted_tree", 7)], "small": [_T("cc_fern", 2), _T("cc_flower_hedge", 3), _T("cc_gold_flowers", 2)],
         "woods": [_T("cc_ancient_oak", 11), _T("cc_pine", 11), _T("cc_silver_birch", 10), _T("cc_scorched_tree", 9)]}
CLUTTER = [(0.010, 17, "cc_fern", 2, K.where("cc_fern")), (0.007, 24, "cc_gold_flowers", 2, K.where("cc_gold_flowers")), (0.004, 28, "cc_lupins", 3, K.where("cc_lupins"))]
