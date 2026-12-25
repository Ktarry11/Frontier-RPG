"""What the two maps of the Slack Tide share (docs/slack_tide_brief.md, 25 Dec 2026): an island in the sky with a beach, and no sea. Old art, all of it."""
from tools import caverns_kit as K

SK, CS, PL, MG, DW, FE = "sky/ground/", "caelora/ground/", "plaguelands/ground/", "moonglade/ground/", "deadwind/ground/", "feralas/ground/"
REGION = "Caelora - The Slack Tide"
PLANKS = (SK + "sk_deck_pale.png", 0.96, 0.8, (1.0, 0.98, 0.94))


def isle(**over):
    s = dict(forest_floor=(SK + "sk_spring_grass.png", 0.96, 0.85, (1.0, 1.0, 0.96)), forest_grass=(SK + "sk_wind_grass.png", 0.98, 0.85, (1.0, 1.0, 0.98)), fern_floor=(SK + "sk_dew_grass.png", 0.98, 0.85, (1.0, 1.0, 0.98)),
             root_earth=(SK + "sk_turf_stones.png", 1.0, 0.85, (1.0, 1.0, 0.98)), needle_mulch=(SK + "sk_clover.png", 0.95, 0.85, (1.0, 1.0, 0.98)), bluebell=(SK + "sk_skyflower_meadow.png", 1.0, 0.9, (1.0, 1.0, 1.0)),
             road_centre=(SK + "sk_pale_path.png", 1.0, 0.85, (1.0, 0.99, 0.95)), road_edge=(SK + "sk_lake_sand.png", 1.0, 0.8, (1.0, 0.98, 0.94)),
             lake_shallow=(SK + "sk_river_shallows.png", 1.0, 1.0, (0.96, 1.0, 1.06)), lake_deep=(SK + "sk_lake_deep.png", 1.0, 1.0, (0.96, 1.0, 1.06)), stream_bed=SK + "sk_river_shallows.png",
             beach=(SK + "sk_lake_sand.png", 1.05, 0.8, (1.0, 0.99, 0.95)), wet_sand=(SK + "sk_lake_sand.png", 0.92, 0.8, (1.0, 0.99, 0.97)), rocky_ground=(SK + "sk_white_stone.png", 0.96, 0.7, (1.0, 1.0, 1.0)),
             cliff_a=(SK + "sk_island_rock.png", 0.9, 0.8, (1.0, 1.0, 1.02)), cliff_b=(SK + "sk_island_rock.png", 0.82, 0.8, (1.0, 1.0, 1.02)), satyr_earth=(SK + "sk_pale_path.png", 0.96, 0.85, (1.0, 0.99, 0.96)))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("sk_wind_tree", 9), _T("sk_sky_birch", 9)], "mid": [_T("sk_blossom_tree", 7), _T("sk_silver_tree", 7)], "small": [_T("sk_bellflowers", 3)], "woods": [_T("sk_wind_tree", 8), _T("sk_sky_birch", 8), _T("sk_silver_tree", 7)]}
CLUTTER = [(0.012, 20, "sk_bellflowers", 3, K.where("sk_bellflowers"))]
