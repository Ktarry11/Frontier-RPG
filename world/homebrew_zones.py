"""
The homebrew levelling zones (tools/levelling_zone.py builds what's in them): one row a zone, and every table in the game that has to know about a map reads it
from here. Kyle, 24 Dec 2026: "build a bunch more leveling zones from 1 to 60... Actually more home brew like underdark."

  open       {map name: module in tools/}        painted open maps, with PORTALS and SUBZONES
  deeps      the cave_kit module with the dungeon and the caves (DOOR, START, OUTSIDE), or None
  dungeon    which of the deeps is a dungeon (the rest are caves)
  doors      [(old map, door tile, landing on the old map, picture, (wide, tall), new map, landing on the new map)]: cut into maps that were here already
  biome, background, effects     the look; see world/tile_textures.py, world/combat_backgrounds.py, world/zone_effects.py
"""
import importlib

ZONES = {
    "The Underbed": dict(
        open={"The Underbed": "handbuilt_underbed"}, deeps="handbuilt_underbed_deeps", dungeon=("The Pumphouse",),
        doors=[("Durotar", (25, 67), (25, 70), "cave_entrances/ent_sinkhole_stairs", (7, 6), "The Underbed", (190, 94)),
               ("Central Barrens", (262, 46), (262, 49), "cave_entrances/ent_sinkhole_stairs", (7, 6), "The Underbed", (10, 94))],
        biome="mythical_forest", backgrounds={"The Underbed": "hb_underbed", "The Pumphouse": "cb_tithe_yards", "The Long Drop": "drowned_seep"}, effects="UNDERBED"),
    "The Quiet Kingdom": dict(
        open={"The Quiet Kingdom": "handbuilt_home_quiet_kingdom"}, deeps="handbuilt_home_quiet_kingdom_deeps", dungeon=("The King's Second Funeral",),
        doors=[("Silverpine North", (95, 7), (95, 10), "cave_entrances/ent_way_angels", (7, 7), "The Quiet Kingdom", (10, 111)),
               ("Eastern Tirisfal", (72, 13), (72, 16), "cave_entrances/ent_way_graveyard", (7, 7), "The Quiet Kingdom", (198, 111))],
        biome="mythical_forest", backgrounds={"The Quiet Kingdom": "hb_quiet_kingdom", "The King's Second Funeral": "cb_undercroft", "The Paupers' Vault": "dw_depths"}, effects="QUIET_KINGDOM"),
    "The Open Cage": dict(
        open={"The Open Cage": "handbuilt_home_open_cage"}, deeps="handbuilt_home_open_cage_deeps", dungeon=("The Clutch",),
        doors=[("The Gilded Canopy", (20, 63), (20, 66), "cave_entrances/ent_way_floating_arch", (7, 7), "The Open Cage", (196, 147)),
               ("The Lenswold", (126, 12), (126, 15), "cave_entrances/ent_gate_ae_marble_arch", (7, 7), "The Open Cage", (104, 16))],
        biome="mythical_forest", backgrounds={"The Open Cage": "hb_open_cage", "The Clutch": "bs_egg_cave", "Inside the Bell": "cb_bonded_stores"}, effects="OPEN_CAGE"),
    "The Undelivered": dict(
        open={"The Undelivered": "handbuilt_home_undelivered", "The Long Address": "handbuilt_home_long_address"}, deeps="handbuilt_home_undelivered_deeps", dungeon=("The Dead Letter Office",),
        doors=[("Eastern Hillsbrad", (64, 11), (64, 14), "cave_entrances/ent_way_crates", (7, 7), "The Undelivered", (10, 85)),
               ("Arathi West", (109, 10), (109, 13), "cave_entrances/ent_way_farm_wall", (7, 7), "The Long Address", (214, 93)),
               ("The Undelivered", (112, 144), (112, 147), "cave_entrances/ent_way_covered_bridge", (7, 7), "The Long Address", (10, 85))],
        biome="mythical_forest", backgrounds={"The Undelivered": "hb_undelivered", "The Long Address": "hb_undelivered", "The Dead Letter Office": "cb_athenaeum_sealed_wing", "The Inkwell": "dw_depths"}, effects="UNDELIVERED"),
    # a real place, for once, and the only one of these that isn't homebrew from top to bottom (docs/dustwallow_brief.md)
    "Dustwallow Marsh": dict(
        open={"The Drowned Road": "handbuilt_home_dustwallow_road", "Where Theramore Was": "handbuilt_home_dustwallow_rim", "The Wyrmbog": "handbuilt_home_dustwallow_wyrmbog", "Brackenwall Village": "handbuilt_home_brackenwall"},
        deeps="handbuilt_home_dustwallow_deeps", dungeon=("The Foundations", "The Foundations: The Lock-Up", "The Foundations: The Deep Moorings"),
        doors=[("Southern Barrens", (255, 163), (255, 166), "cave_entrances/ent_way_boardwalk", (7, 7), "The Drowned Road", (11, 92)),
               ("The Drowned Road", (44, 168), (44, 158), "", (1, 1), "Brackenwall Village", (70, 15)),
               ("The Drowned Road", (228, 119), (221, 120), "", (1, 1), "Where Theramore Was", (11, 100)),
               ("Where Theramore Was", (64, 206), (64, 195), "", (1, 1), "The Wyrmbog", (64, 13))],
        biome="swamp", backgrounds={"The Drowned Road": "wl_bayou", "Where Theramore Was": "cb_wrack_shore", "The Wyrmbog": "bs_burn_line", "Brackenwall Village": "wl_bayou", "The Foundations": "cb_undercroft",
                     "The Foundations: The Lock-Up": "cb_levy_vaults", "The Foundations: The Deep Moorings": "cb_cistern_grotto", "The Hag's Larder": "wl_bayou", "The Emberden": "bs_egg_cave"}, effects="DUSTWALLOW"),
    # a lake with the roof's stars in it, and the quarter of it where they've gone out (docs/low_sky_brief.md)
    "The Low Sky": dict(
        open={"The Low Sky": "handbuilt_home_low_sky", "The Dark Quarter": "handbuilt_home_dark_quarter"}, deeps="handbuilt_home_low_sky_deeps", dungeon=("The Cabinet of Stars",),
        doors=[("Badlands South", (52, 142), (52, 145), "cave_entrances/ent_sinkhole_stairs", (7, 6), "The Low Sky", (11, 120)),
               ("The Gorge Rim", (38, 94), (38, 97), "cave_entrances/ent_sinkhole_stairs", (7, 6), "The Dark Quarter", (209, 129)),
               ("The Low Sky", (228, 121), (221, 122), "", (1, 1), "The Dark Quarter", (112, 11))],
        biome="mythical_forest", backgrounds={"The Low Sky": "hb_low_sky", "The Dark Quarter": "hb_dark_quarter", "The Cabinet of Stars": "cb_athenaeum_sealed_wing", "The Flue": "dw_gorge", "The Spinning Room": "cb_strangled_sanctuary"}, effects="LOW_SKY"),
    # a river that turned round (docs/backwater_brief.md)
    "The Backwater": dict(
        open={"The Backwater": "handbuilt_home_backwater", "The Headwaters": "handbuilt_home_headwaters"}, deeps="handbuilt_home_backwater_deeps", dungeon=("The First Spring",),
        doors=[("Silverpine South", (143, 127), (143, 130), "cave_entrances/ent_way_boardwalk", (7, 7), "The Backwater", (11, 79)),
               ("Western Hillsbrad", (129, 12), (129, 15), "cave_entrances/ent_way_covered_bridge", (7, 7), "The Headwaters", (213, 151)),
               ("The Backwater", (158, 10), (158, 17), "", (1, 1), "The Headwaters", (84, 196))],
        biome="mythical_forest", backgrounds={"The Backwater": "hb_backwater", "The Headwaters": "hb_headwaters", "The First Spring": "cb_cistern_grotto", "The Millward Waterworks": "cb_undercroft", "The Old Mouth": "coast"}, effects="BACKWATER"),
    # a beach in the sky, and the tide's gone out (docs/slack_tide_brief.md)
    "The Slack Tide": dict(
        open={"The Slack Tide": "handbuilt_home_slack_tide", "The Thunderhead": "handbuilt_home_thunderhead"}, deeps="handbuilt_home_slack_tide_deeps", dungeon=("The Weather House",),
        doors=[("The Veyrward March", (220, 104), (220, 107), "cave_entrances/ent_way_floating_arch", (7, 7), "The Slack Tide", (27, 83)),
               ("The Drydock Reach", (193, 14), (193, 17), "cave_entrances/ent_way_eagles", (7, 7), "The Thunderhead", (205, 35)),
               ("The Slack Tide", (220, 132), (213, 133), "", (1, 1), "The Thunderhead", (21, 165))],
        biome="mythical_forest", backgrounds={"The Slack Tide": "hb_slack_tide", "The Thunderhead": "hb_thunderhead", "The Weather House": "cb_athenaeum_sealed_wing", "The Puddle": "drowned_seep", "The Still Middle": "sky"}, effects="SLACK_TIDE"),
    # a salt flat that holds the sky you used to have (docs/old_light_brief.md)
    "The Old Light": dict(
        open={"The Salt Mirror": "handbuilt_home_salt_mirror", "The Red Lagoon": "handbuilt_home_red_lagoon"}, deeps="handbuilt_home_old_light_deeps", dungeon=("The Cut", "The Cut: Under the Salt"),
        doors=[("The Stonefallen", (178, 14), (178, 17), "cave_entrances/ent_way_eagles", (7, 7), "The Salt Mirror", (214, 180)),
               ("The Veyrward March", (50, 10), (50, 13), "cave_entrances/ent_way_floating_arch", (7, 7), "The Red Lagoon", (108, 196)),
               ("The Salt Mirror", (12, 180), (20, 178), "cave_entrances/ent_way_ribcage", (1, 1), "The Red Lagoon", (204, 17))],
        biome="savanna", backgrounds={"The Salt Mirror": "hb_salt_mirror", "The Red Lagoon": "hb_red_lagoon", "The Cut": "cb_undercroft", "The Cut: Under the Salt": "sky", "The Old Shore": "coast", "The Morning Sun": "bd_slot_canyons"}, effects="OLD_LIGHT"),
    # a man's shadow, and there isn't a man (docs/long_shadow_brief.md)
    "The Long Shadow": dict(
        open={"The Long Shadow": "handbuilt_home_long_shadow", "The Old Herd": "handbuilt_home_old_herd"}, deeps="handbuilt_home_long_shadow_deeps", dungeon=("The Drover's Rest",),
        doors=[("Central Barrens", (23, 116), (23, 119), "cave_entrances/ent_way_rock_arch", (7, 7), "The Long Shadow", (210, 75)),
               ("Desolace North", (189, 97), (189, 100), "cave_entrances/ent_way_ribcage", (7, 7), "The Old Herd", (17, 23)),
               ("The Long Shadow", (6, 74), (13, 75), "cave_entrances/ent_way_baobab", (1, 1), "The Old Herd", (215, 23))],
        biome="savanna", backgrounds={"The Long Shadow": "hb_long_shadow", "The Old Herd": "hb_old_herd", "The Drover's Rest": "cb_severed_vein", "The Lambing Cave": "bd_slot_canyons", "The Bell Cave": "cb_severed_vein"}, effects="LONG_SHADOW"),
    # a wood that walks (docs/wandering_wood_brief.md)
    "The Wandering Wood": dict(
        open={"The Wandering Wood": "handbuilt_home_wandering_wood", "The Winter Ground": "handbuilt_home_winter_ground"}, deeps="handbuilt_home_wandering_wood_deeps", dungeon=("The House That Stayed",),
        doors=[("Eastern Tirisfal", (32, 24), (32, 27), "cave_entrances/ent_way_oaks", (7, 7), "The Wandering Wood", (108, 192)),
               ("Silverpine North", (17, 48), (17, 51), "cave_entrances/ent_way_icefall", (7, 7), "The Winter Ground", (186, 67)),
               ("The Wandering Wood", (108, 10), (108, 17), "cave_entrances/ent_way_snowdrift", (1, 1), "The Winter Ground", (104, 192))],
        biome="mythical_forest", backgrounds={"The Wandering Wood": "hb_wandering_wood", "The Winter Ground": "hb_winter_ground", "The House That Stayed": "cb_loftwood", "The Hollow Log": "cb_rootward", "The Nest": "cb_rootmothers_hollow"}, effects="WANDERING_WOOD"),
    # a wave that stopped to listen (docs/standing_sea_brief.md)
    "The Standing Sea": dict(
        open={"Under the Wave": "handbuilt_home_under_the_wave", "The Standing Sea": "handbuilt_home_standing_sea"}, deeps="handbuilt_home_standing_sea_deeps", dungeon=("The Big One",),
        doors=[("Northern Stranglethorn", (28, 126), (28, 129), "cave_entrances/ent_way_longship", (7, 7), "Under the Wave", (110, 180)),
               ("Arathi East", (95, 6), (95, 9), "cave_entrances/ent_way_longship", (7, 7), "The Standing Sea", (212, 161)),
               ("Under the Wave", (110, 6), (110, 13), "cave_entrances/ent_way_ribcage", (1, 1), "The Standing Sea", (17, 169))],
        biome="coastal", backgrounds={"Under the Wave": "hb_under_the_wave", "The Standing Sea": "cv_stopped_sea", "The Big One": "cv_stopped_sea", "The Thunder Hole": "cb_cistern_grotto", "The Breathing Cave": "drowned_seep"}, effects="STANDING_SEA"),
    # the bottom of every well (docs/wishing_well_brief.md)
    "The Wishing Well": dict(
        open={"The Sunken Queen": "handbuilt_home_the_penny", "The Falling Star": "handbuilt_home_falling_star"}, deeps="handbuilt_home_wishing_well_deeps", dungeon=("The Unanswered",),
        doors=[("Southern Barrens", (94, 58), (94, 61), "cave_entrances/ent_exit_wishing_well", (6, 6), "The Sunken Queen", (110, 192)),
               ("Ashenvale East", (102, 132), (102, 135), "cave_entrances/ent_exit_wishing_well", (6, 6), "The Falling Star", (43, 180)),
               ("The Sunken Queen", (110, 12), (110, 19), "", (1, 1), "The Falling Star", (203, 28))],
        biome="mythical_forest", backgrounds={"The Sunken Queen": "hb_sunken_queen", "The Falling Star": "hb_falling_star", "The Unanswered": "mg_empty_glade", "The Frog's Well": "cb_cistern_grotto", "The Birthday Table": "cb_lenswold"}, effects="WISHING_WELL"),
    # a valley under a giant's glass, and the hall it stands beside (docs/snow_globe_brief.md)
    "The Glass Vale": dict(
        open={"The Glass Vale": "handbuilt_home_snow_globe", "The Giant's Hall": "handbuilt_home_mantelpiece"}, deeps="handbuilt_home_snow_globe_deeps", dungeon=("The Great Cat's Den",),
        doors=[("Durotar", (104, 73), (104, 76), "cave_entrances/ent_way_snowdrift", (7, 7), "The Glass Vale", (30, 95)),
               ("Western Tirisfal", (113, 18), (113, 21), "cave_entrances/ent_way_crags", (7, 7), "The Glass Vale", (178, 95)),
               ("The Glass Vale", (104, 204), (104, 196), "", (1, 1), "The Giant's Hall", (64, 42))],
        biome="mythical_forest", backgrounds={"The Glass Vale": "hb_glass_vale", "The Giant's Hall": "cv_lodge", "The Great Cat's Den": "cv_lodge", "The Walnut": "st_heartwood", "The Midwinter Chest": "cb_athenaeum_academy"}, effects={"The Glass Vale": "SNOW_GLOBE", "The Giant's Hall": "MANTELPIECE"}),
    # the fog that came in with a fishing village in it (docs/darkshore_brief.md). Ratchet's boat puts in at the town, and the town's the way between the two halves (Kyle, 25 Dec 2026)
    "Darkshore": dict(
        open={"Darkshore North": "handbuilt_home_darkshore_north", "Darkshore South": "handbuilt_home_darkshore_south", "Auberdine": "handbuilt_home_auberdine"}, deeps="handbuilt_home_darkshore_deeps", dungeon=("The Lamplit House",),
        doors=[("Ratchet", (58, 19), (55, 20), "cave_entrances/ent_dock_nightelf", (6, 5), "Auberdine", (22, 62)),
               ("Ashenvale West", (66, 12), (66, 15), "cave_entrances/ent_way_elven_wings", (7, 6), "Darkshore South", (112, 220)),
               ("Auberdine", (102, 10), (102, 17), "", (1, 1), "Darkshore North", (106, 214)),
               ("Auberdine", (104, 106), (104, 98), "", (1, 1), "Darkshore South", (104, 18))],
        biome="coastal", backgrounds={"Darkshore North": "hb_darkshore", "Darkshore South": "hb_darkshore", "Auberdine": "cb_wrack_shore", "The Lamplit House": "dm_evening_before", "Cliffspring Falls": "mg_drowned_moon", "Blackwood Den": "cb_rootmothers_hollow"}, effects="DARKSHORE"),
    # the stair with one more step on it every morning (docs/hinterlands_brief.md)
    "The Hinterlands": dict(
        open={"Hinterlands West": "handbuilt_home_hinterlands_west", "Hinterlands East": "handbuilt_home_hinterlands_east"}, deeps="handbuilt_home_hinterlands_deeps", dungeon=("Jintha'Alor", "The Stair Under the Stair"),
        doors=[("Eastern Hillsbrad", (144, 18), (144, 21), "cave_entrances/ent_way_eagles", (7, 6), "Hinterlands West", (16, 160)),
               ("Western Plaguelands South", (172, 92), (172, 95), "cave_entrances/ent_way_barricade", (7, 6), "Hinterlands West", (92, 18)),
               ("Arathi East", (81, 8), (81, 11), "cave_entrances/ent_way_crags", (7, 6), "Hinterlands East", (208, 210)),
               ("Hinterlands West", (218, 112), (210, 112), "cave_entrances/ent_way_redwood", (1, 1), "Hinterlands East", (16, 112))],
        biome="mythical_forest", backgrounds={"Hinterlands West": "hb_hinterlands", "Hinterlands East": "hb_hinterlands", "Jintha'Alor": "mountain", "The Stair Under the Stair": "dark_dungeon", "The Weaver's Cut": "bs_egg_cave", "Skulk Rock": "mossy_dungeon"}, effects="HINTERLANDS"),
    # three thousand years of candle wax, past the place where the light stops (docs/tallows_brief.md)
    "The Tallows": dict(
        open={"The Tallows": "handbuilt_home_tallows", "The Long Gutter": "handbuilt_home_long_gutter"}, deeps="handbuilt_home_tallows_deeps", dungeon=("The Dipping House",),
        doors=[("The Crystalline Underdark", (10, 152), (15, 153), "cave_entrances/ent_gate_crystal_arch", (7, 6), "The Tallows", (208, 122)),
               ("The Tallows", (8, 134), (16, 134), "cave_entrances/ent_way_mushrooms", (1, 1), "The Long Gutter", (192, 60))],
        biome="crystal", backgrounds={"The Tallows": "hb_tallows", "The Long Gutter": "hb_tallows", "The Dipping House": "fire_dungeon", "The Cold Stubs": "dark_dungeon"}, effects="TALLOWS"),
    # white sheep, white grass, and nobody there knows (docs/hush_brief.md)
    "The Hush": dict(
        open={"The White Fold": "handbuilt_home_white_fold", "The Far Bells": "handbuilt_home_far_bells"}, deeps="handbuilt_home_hush_deeps", dungeon=("The Last Lamp", "The Last Lamp: Under the Oil"),
        doors=[("The Long Gutter", (40, 222), (42, 214), "", (1, 1), "The White Fold", (198, 30)),
               ("The White Fold", (8, 152), (16, 152), "", (1, 1), "The Far Bells", (208, 96))],
        biome="crystal", backgrounds={"The White Fold": "hb_hush", "The Far Bells": "hb_hush", "The Last Lamp": "dw_depths", "The Last Lamp: Under the Oil": "dw_depths", "The Moonmilk": "glittervein"}, effects="HUSH"),
    # a pilgrim road that goes in a circle, and you've to have been round once (docs/round_road_brief.md; prestige 1, world/zone_gates.py)
    "Wendway": dict(
        open={"Wendway": "handbuilt_home_round_road"}, deeps="handbuilt_home_round_road_deeps", dungeon=("The Eighty-Eighth",),
        doors=[("Ashenvale East", (137, 183), (137, 187), "cave_entrances/ent_rr_red_gate", (8, 8), "Wendway", (116, 198))],
        biome="mythical_forest", backgrounds={"Wendway": "rr_cedar_road", "The Red Valley": "rr_red_gorge", "The Vine Bridge": "rr_red_gorge", "The Cape": "coast", "The Eighty-Eighth": "rr_staff_hall", "The Whirl": "coast", "The Kitchen on the Pass": "rr_staff_hall"}, effects="ROUND_ROAD"),
    # dyers' country, and the color's been running out of it (docs/colorless_country_brief.md; prestige 1, world/zone_gates.py)
    "Madderfell": dict(
        open={"Madderfell": "handbuilt_home_colorless"}, deeps="handbuilt_home_colorless_deeps", dungeon=("The Vat House",),
        doors=[("The Twin Colossals", (60, 66), (60, 70), "cave_entrances/ent_cc_arch", (8, 8), "Madderfell", (112, 196))],
        biome="mythical_forest", backgrounds={"Madderfell": "cc_country", "The Madder Ring": "cc_madder", "The Weld Ring": "cc_weld", "The Woad Ring": "cc_woad", "The Vat House": "cc_vats", "The Hare Warren": "cc_warren", "The Ochre Pit": "cc_ochre"}, effects="COLORLESS"),
    # a wood that's the wrong way up, and the old lady who planted it (docs/upside_down_brief.md; prestige 1, world/zone_gates.py)
    "Underbough": dict(
        open={"Underbough": "handbuilt_home_upside"}, deeps="handbuilt_home_upside_deeps", dungeon=("The Crown",),
        doors=[("Eastern Hillsbrad", (28, 14), (28, 18), "cave_entrances/ent_ud_arch", (8, 7), "Underbough", (112, 195))],
        biome="mythical_forest", backgrounds={"Underbough": "cb_rootward", "The Hanging Water": "cb_glimmerpools", "The Low Wood": "fe_giant_forest", "The Crown": "ud_crown", "The Larder": "cb_rootmothers_hollow", "Under the Pond": "cb_glimmerpools"}, effects="UPSIDE"),
    # a city under sixty feet of water, with the lamps still lit, and the people who live on its roofs (docs/drowned_cathedral_brief.md; prestige 5, world/zone_gates.py)
    "Vespermere": dict(
        open={"Vespermere": "handbuilt_home_drowned"}, deeps="handbuilt_home_drowned_deeps", dungeon=("Evensong",),
        doors=[("Eastern Plaguelands East", (80, 55), (80, 59), "cave_entrances/ent_dn_boat", (8, 7), "Vespermere", (116, 212))],
        biome="gothic", backgrounds={"Vespermere": "dn_roofs", "The Copper Quarter": "dn_copper", "The Steeples": "dn_water", "Evensong": "dn_nave", "The Attic": "dn_attic", "The Font": "dn_font"}, effects="DROWNED"),
    # one skeleton, and a town in the skull of it, and his hand's closing (docs/bone_country_brief.md; prestige 5, world/zone_gates.py)
    "Ossara": dict(
        open={"Ossara": "handbuilt_home_bone"}, deeps="handbuilt_home_bone_deeps", dungeon=("The Long Bone",),
        doors=[("The Abyssal Sands", (156, 136), (156, 140), "cave_entrances/ent_bn_tusks", (9, 8), "Ossara", (13, 90))],
        biome="savanna", backgrounds={"Ossara": "bn_flats", "The Ribwoods": "bn_ribwood", "The Canal": "bn_canal", "The Basin": "bn_canal", "The Long Bone": "bn_marrow", "The Ear": "bn_hollow", "The Knuckle": "bn_hollow"}, effects="BONE"),
    # the Barrens, from underneath, at night, and the stars are our campfires (docs/world_below_brief.md; prestige 5, world/zone_gates.py)
    "Nadir": dict(
        open={"Nadir": "handbuilt_home_under"}, deeps="handbuilt_home_under_deeps", dungeon=("The Well of Embers",),
        doors=[("Central Barrens", (176, 132), (176, 136), "cave_entrances/ent_un_well", (6, 6), "Nadir", (120, 17))],
        biome="crystal", backgrounds={"Nadir": "un_plain", "The Khan's Dark": "un_dark", "The Five Windows": "un_window", "The Great Window": "un_window", "The Broken Window": "un_window", "The Well of Embers": "un_embers", "The Deepest Well": "un_well", "The Kodo Road": "un_well"}, effects="UNDER"),
    # THUNVALD (docs/thunvald_plan.md). It's shut until you've beaten the Fallen Bluff on Unbound (world/zone_gates.ZONE_NEEDS_RAID)
    # a fjord, and the sea falls off the end of it (docs/skarhavn_brief.md; 60)
    "Skarhavn": dict(
        open={"Skarhavn": "handbuilt_home_skarhavn"}, deeps="handbuilt_home_skarhavn_deeps", dungeon=("The Upturned Keel", "The Upturned Keel: Under the Shelf"),
        doors=[("Aurelion", (222, 95), (222, 98), "cave_entrances/ent_dock_ae_skiff_platform", (6, 6), "Skarhavn", (131, 210))], biome="nautical", backgrounds={"Skarhavn": "th_fjord", "The Shingle": "th_shingle", "The Pier's End": "th_edge", "The Quiet Fleet": "th_fell", "The High Grass": "th_fell", "The Low Fell": "th_fell", "The Upturned Keel": "th_keel", "The Salting Cellar": "th_salt", "The Bell Pool": "th_pool"}, effects="SKARHAVN"),
    # golden steppe under statues a mile high, and a town that keeps itself in the shade of one (docs/vidmark_brief.md; 60)
    "Vidmark": dict(
        open={"Vidmark": "handbuilt_home_vidmark"}, deeps="handbuilt_home_vidmark_deeps", dungeon=("The Hollow Reeve", "The Hollow Reeve: Inside His Head"),
        doors=[("Skarhavn", (45, 10), (45, 14), "cave_entrances/ent_way_longship", (8, 7), "Vidmark", (14, 114))], biome="savanna", backgrounds={"Vidmark": "th_steppe", "Langskygge": "th_shade", "The Reeve": "th_boots", "The Mother": "th_boots", "The Drummer": "th_boots", "The Short One": "th_shins", "The Bright Side": "th_shins", "The Hollow Reeve": "th_hollow", "Under Her Apron": "th_apron", "The Short One's Quarry": "th_quarry"}, effects="VIDMARK"),
    # one farm, and the barley's as tall as trees (docs/sunnavang_brief.md; 60)
    "Sunnavang": dict(
        open={"Sunnavang": "handbuilt_home_sunnavang"}, deeps="handbuilt_home_sunnavang_deeps", dungeon=("The Tithe Barn", "The Tithe Barn: The Rafters"),
        doors=[("Durotar", (103, 38), (103, 42), "coastal_props/zeppelin_orc", (12, 8), "Sunnavang", (34, 130))], biome="savanna",
        backgrounds={"Sunnavang": "th_farm", "The Standing Barley": "th_barley", "The Lying-Down": "th_barley", "The Red Acre": "th_red", "The Cabbage Rows": "th_cabbage", "The Furrows": "th_furrows", "The Tithe Barn": "th_barn", "The Mole Run": "th_mole", "The Turnip Cellar": "th_cellar"}, effects="SUNNAVANG"),
    # nine mills on one river, and it's so loud that they talk with their hands (docs/kvernfoss_brief.md; 60)
    "Kvernfoss": dict(
        open={"Kvernfoss": "handbuilt_home_kvernfoss"}, deeps="handbuilt_home_kvernfoss_deeps", dungeon=("The Ninth Mill", "The Ninth Mill: The Wheel's Back"),
        doors=[("Sunnavang", (128, 10), (128, 14), "cave_entrances/ent_gate_kharad", (8, 7), "Kvernfoss", (24, 246))], biome="mythical_forest",
        backgrounds={"Kvernfoss": "th_gorge", "The Headrace": "th_lastfall", "The Millpond": "th_milltown", "The Drying Green": "th_washing", "The White Bank": "th_flour", "The Last Fall": "th_lastfall", "The Ninth Mill": "th_millroom", "Behind the Last Fall": "th_behind", "The Old Race": "th_dryrace"}, effects="KVERNFOSS"),
    # a winter forest that's dark by three, and there's a lamp in every window (docs/barskog_brief.md; 60)
    "Barskog": dict(
        open={"Barskog": "handbuilt_home_barskog"}, deeps="handbuilt_home_barskog_deeps", dungeon=("The Night Hall", "The Night Hall: The Ride"),
        doors=[("Hinterlands West", (194, 22), (194, 26), "cave_entrances/ent_exit_kharad_stair", (9, 8), "Barskog", (26, 216))], biome="mythical_forest",
        backgrounds={"Barskog": "th_wood", "Kveldsro": "th_village", "Lamp Lane": "th_lane", "The Birch Rooms": "th_birches", "The Elk Ford": "th_ford", "The Stillness": "th_still", "The Night Hall": "th_hall", "Inside the Grandmother": "th_rings", "The Winter Den": "th_den"}, effects="BARSKOG"),
    # green downs full of barrows, and the dead have still got the vote (docs/haugland_brief.md; 60)
    "Haugland": dict(
        open={"Haugland": "handbuilt_home_haugland"}, deeps="handbuilt_home_haugland_deeps", dungeon=("The Long Barrow", "The Long Barrow: The House of Kings"),
        doors=[("Barskog", (80, 34), (80, 38), "cave_entrances/ent_way_redwood", (9, 8), "Haugland", (134, 228))], biome="savanna",
        backgrounds={"Haugland": "th_mounds", "Tingstad": "th_tingstad", "The Speaking Ground": "th_speaking", "The Deep Graves": "th_deepgraves", "The Turned Stones": "th_turned", "The Long Barrow": "th_longbarrow", "The Hanging Graves": "th_hanging", "The Crowned Sett": "th_sett"}, effects="HAUGLAND"),
    # one roof, and a whole city under it, and a fire that's never been out (docs/stenhald_brief.md; 60)
    "Stenhald": dict(
        open={"Stenhald": "handbuilt_home_stenhald"}, deeps="handbuilt_home_stenhald_deeps", dungeon=("The Long Feast", "The Long Feast: The King's End"),
        doors=[("Haugland", (145, 7), (145, 11), "cave_entrances/ent_way_eagles", (9, 8), "Stenhald", (132, 264)), ("Vidmark", (227, 110), (227, 114), "cave_entrances/ent_gate_standing_stones", (9, 8), "Stenhald", (16, 152)), ("Kvernfoss", (44, 12), (44, 16), "cave_entrances/ent_gate_standing_stones", (9, 8), "Stenhald", (247, 152))], biome="mythical_forest",
        backgrounds={"Stenhald": "th_longfire", "The High Seat": "th_highseat", "The Sledge Yard": "th_sledgeyard", "The Woodpile": "th_woodpile", "The Roof-Slide": "th_roofslide", "The Midden": "th_midden", "The Ash Heap": "th_ashheap", "The Long Feast": "th_feast", "The Chimney Stair": "th_chimney", "Under the Boards": "th_boards"}, effects="STENHALD"),
    # a rainforest with a town hung up in it on ropes, and at the deep end the rain's coming up (docs/regndal_brief.md; 60)
    "Regndal": dict(
        open={"Regndal": "handbuilt_home_regndal"}, deeps="handbuilt_home_regndal_deeps", dungeon=("The Rain-Wives' Hall", "The Rain-Wives' Hall: The Low Water"),
        doors=[("Stenhald", (158, 36), (158, 43), "cave_entrances/ent_th_north_door", (14, 13), "Regndal", (132, 238))], biome="mythical_forest",
        backgrounds={"Regndal": "th_canopyfloor", "Hengeby": "th_ropetown", "The Rising": "th_deepgorge", "The Catching Nets": "th_deepgorge", "The Rain-Wives' Hall": "th_drownedtemple", "The Rain-Wives' Hall: The Low Water": "th_drownedtemple", "Where It Turns Round": "th_turnsround", "Inside Old Drip": "th_insidedrip", "The Croc Shallows": "th_shallows", "The Orchid Walk": "th_orchidwalk", "The Dry": "th_thedry"}, effects="REGNDAL"),
    # sixty islands with a ring on every one, and whoever wins was right (docs/holmgang_brief.md; 60)
    "Holmgang": dict(
        open={"Holmgang": "handbuilt_home_holmgang"}, deeps="handbuilt_home_holmgang_deeps", dungeon=("The Losers' Hall", "The Losers' Hall: Under the Lake"),
        doors=[("Regndal", (10, 110), (15, 111), "cave_entrances/ent_way_buttress", (9, 8), "Holmgang", (256, 150))], biome="mythical_forest",
        backgrounds={"Holmgang": "th_duelisle", "Skjoldby": "th_shieldcamp", "The Seconds' Camp": "th_shieldcamp", "The Clear Water": "th_glasslake", "The Losers' Hall": "th_glasslake", "The Losers' Hall: Under the Lake": "th_glasslake", "The Oath Stone": "th_oathstone", "What Was Sworn": "th_sworn", "The Shield Cellar": "th_shieldcellar", "The Reed Isles": "th_reedisles", "The Near Shore": "th_nearshore"}, effects="HOLMGANG"),
    # white sand, and every grain of it was a statue of somebody (docs/stenmel_brief.md; 60)
    "Stenmel": dict(
        open={"Stenmel": "handbuilt_home_stenmel"}, deeps="handbuilt_home_stenmel_deeps", dungeon=("Behind the Face", "Behind the Face: The Gallery"),
        doors=[("Regndal", (256, 148), (252, 150), "cave_entrances/ent_way_angels", (9, 8), "Stenmel", (16, 150))], biome="desert",
        backgrounds={"Stenmel": "th_whitedunes", "Meitilby": "th_carversquarter", "The Quarry Steps": "th_carversquarter", "The Sand Fall": "th_sandfall", "Behind the Face": "th_insideface", "Behind the Face: The Gallery": "th_insideface", "The Avenue of Names": "th_avenue", "The Blank Field": "th_blankfield", "Under the Dune": "th_underdune", "The Reject Pile": "th_rejectpile"}, effects="STENMEL"),
    # they farm lightning, and they put it up in jars, and this year it's coming up (docs/tordenvik_brief.md; 60)
    "Tordenvik": dict(
        open={"Tordenvik": "handbuilt_home_tordenvik"}, deeps="handbuilt_home_tordenvik_deeps", dungeon=("The Jar House", "The Jar House: The Roof"),
        doors=[("Holmgang", (8, 108), (12, 110), "cave_entrances/ent_way_war_axe", (9, 8), "Tordenvik", (258, 150))], biome="mythical_forest",
        backgrounds={"Tordenvik": "th_stormcoast", "Gnistby": "th_rodtown", "The Long Rods": "th_longrods", "The Struck Field": "th_longrods", "The Jar House": "th_jarhouse", "The Jar House: The Roof": "th_jarhouse", "The Kettle Stacks": "th_kettlestacks", "The Cloud Stairs": "th_undercloud", "The Glass Wood": "th_glasswood", "Where It Went In": "th_glassroots", "Where the Thunder Goes": "th_muttercave"}, effects="TORDENVIK"),
    # a fen with a thousand and one pools, and everybody gives you the wrong directions, and they're sorry about it (docs/myrvann_brief.md; 60)
    "Myrvann": dict(
        open={"Myrvann": "handbuilt_home_myrvann"}, deeps="handbuilt_home_myrvann_deeps", dungeon=("The Sunk Muster", "The Sunk Muster: The Officers' End"),
        doors=[("Holmgang", (96, 246), (96, 240), "cave_entrances/ent_way_boardwalk", (9, 8), "Myrvann", (134, 22))], biome="mythical_forest",
        backgrounds={"Myrvann": "th_fen", "Vakaby": "th_stilts", "The Night Water": "th_stilts", "The Iron Beds": "th_ironworks", "The Cuttings": "th_cuttings", "The Brown Row": "th_cuttings", "The Wrong Pool": "th_wrongpool", "The Sunk Muster": "th_sunkhall", "The Sunk Muster: The Officers' End": "th_sunkhall", "Where It Grows Back": "th_rustcave", "The Hollow Bank": "th_eelbank"}, effects="MYRVANN"),
    # two mountains with fire in them, and a town on an anvil, and what's left over goes off the edge at night (docs/glodmark_brief.md; 60)
    "Glodmark": dict(
        open={"Glodmark": "handbuilt_home_glodmark"}, deeps="handbuilt_home_glodmark_deeps", dungeon=("The Linkworks", "The Linkworks: The Casting Floor"),
        doors=[("Stenmel", (266, 200), (260, 200), "cave_entrances/ent_way_obsidian", (9, 8), "Glodmark", (18, 138))], biome="mythical_forest",
        backgrounds={"Glodmark": "th_clinker", "Smidjeby": "th_linkworks", "The Two Chimneys": "th_chimneys", "The Red River": "th_chimneys", "The Warm Steps": "th_warmsteps", "The Ash Orchard": "th_ashorchard", "The Black Glass": "th_blackglass", "The Long Pour": "th_longpour", "The Linkworks": "th_linkworks", "The Linkworks: The Casting Floor": "th_linkworks", "Inside the Chimney": "th_flue", "The Cider Vault": "th_cidervault"}, effects="GLODMARK"),
    # tundra, and it's night, and the northern lights are under you (docs/nordglim_brief.md; 60)
    "Nordglim": dict(
        open={"Nordglim": "handbuilt_home_nordglim"}, deeps="handbuilt_home_nordglim_deeps", dungeon=("The Unlit", "The Unlit: Where It Sat Down"),
        doors=[("Tordenvik", (154, 6), (154, 12), "cave_entrances/ent_way_crags", (9, 8), "Nordglim", (70, 239))], biome="mythical_forest",
        backgrounds={"Nordglim": "th_tundra", "Farandby": "th_sledgetown", "The Great Window": "th_greatwindow", "The Breathing Holes": "th_greatwindow", "The Dark Patch": "th_unlit", "The Unlit": "th_unlit", "The Unlit: Where It Sat Down": "th_unlit", "Under the Drum": "th_underdrum", "Old Hibbe's Sleep": "th_bearden"}, effects="NORDGLIM"),
    # a mountain, and everybody's tied to somebody, and there's a hut at the top where they say that there's nothing to see (docs/isbrodd_brief.md; 60)
    "Isbrodd": dict(
        open={"Isbrodd": "handbuilt_home_isbrodd"}, deeps="handbuilt_home_isbrodd_deeps", dungeon=("The Last Hut", "The Last Hut: The Path Outside"),
        doors=[("Regndal", (146, 7), (146, 12), "cave_entrances/ent_way_icefall", (9, 8), "Isbrodd", (126, 287))], biome="mythical_forest",
        backgrounds={"Isbrodd": "th_highpath", "The Flower Alp": "th_alp", "Taubo": "th_alp", "The Blue Fall": "th_snowline", "The Cold Shoulder": "th_snowline", "The Last Hut": "th_lasthut", "The Last Hut: The Path Outside": "th_lasthut", "The Knife": "th_snowline", "The Top": "th_thetop", "The Ice Chimney": "th_icechimney", "The Nest Under the Ledge": "th_ledgenest"}, effects="ISBRODD"),
    # it's the underneath, and everything that anybody's ever dropped comes by here, and they've got a net out (docs/dypnatt_brief.md; 60)
    "Dypnatt": dict(
        open={"Dypnatt": "handbuilt_home_dypnatt"}, deeps="handbuilt_home_dypnatt_deeps", dungeon=("Under the Dropped Stitch", "Under the Dropped Stitch: The Eye of the Needle"),
        doors=[("Myrvann", (62, 180), (62, 185), "cave_entrances/ent_exit_wishing_well", (6, 5), "Dypnatt", (40, 45))], biome="mythical_forest",
        backgrounds={"Dypnatt": "th_underside", "Fangnett": "th_nettown", "The Bottom of the Pool": "th_rootroad", "The Found Shelf": "th_rootroad", "The Hollow Root": "th_rootroad", "The Coffin Loft": "th_coffinloft", "The Umbrella Yard": "th_underside", "The Dropped Stitch": "th_underside", "Under the Dropped Stitch": "th_dropped", "Under the Dropped Stitch: The Eye of the Needle": "th_dropped", "The King's Side of the Loft": "th_kingsloft", "Inside the Hollow Root": "th_hollowroot"}, effects="DYPNATT"),
    # a harbor with no water in it, and the brightest city in the sky (docs/sotviken_brief.md; 60)
    "Sotviken": dict(
        open={"Sotviken": "handbuilt_home_sotviken"}, deeps="handbuilt_home_sotviken_deeps", dungeon=("The Long Store", "The Long Store: The Offices"),
        doors=[("Nordglim", (218, 6), (218, 12), "cave_entrances/ent_way_mammoth", (9, 8), "Sotviken", (124, 239))], biome="mythical_forest",
        backgrounds={"Sotviken": "th_lamptown", "Lysby": "th_lamptown", "The White Basin": "th_skyquay", "The Old Slip": "th_skyquay", "The Try-Works": "th_renderyard", "The Sweepings": "th_renderyard", "The Red Gardens": "th_rosegarden", "The Tenter Fields": "th_sailfield", "The Throwers' Rock": "th_sailfield", "The Long Store": "th_longstore", "The Long Store: The Offices": "th_longstore", "Down the Runs": "th_redrun", "Down the Runs: The Cistern": "th_redrun", "The Lamp Cellar": "th_lampcellar"}, effects="SOTVIKEN"),
    # a fortress on a rock, and a white country at the other end of the chains (docs/hjarteslag_brief.md; 60)
    "Hjarteslag": dict(
        open={"Hjarteslag": "handbuilt_home_hjarteslag"}, deeps="handbuilt_home_hjarteslag_deeps", dungeon=("The Drumhold", "The Drumhold: The Drumskin"),
        doors=[("Sotviken", (240, 10), (240, 17), "cave_entrances/ent_way_ribcage", (9, 8), "Hjarteslag", (154, 249))], biome="mythical_forest",
        backgrounds={"Hjarteslag": "th_paledowns", "Ankerfast": "th_chainfort", "The Great Links": "th_chainfort", "The Drumfield": "th_drumfield", "The Lantern Reef": "th_lanternreef", "The Gold Meres": "th_goldmeres", "The Red Cut": "th_redcut", "The Drumhold": "th_drumhold", "The Drumhold: The Drumskin": "th_drumskin", "Behind the Gills": "th_gills", "The First Hook": "th_firsthook", "The First Hook: The Barb": "th_firsthook"}, effects="HJARTESLAG"),
    # a gold crown as wide as a country, with nothing over it but the stars (docs/kongsfall_brief.md; 60)
    "Kongsfall": dict(
        open={"Kongsfall": "handbuilt_home_kongsfall"}, deeps="handbuilt_home_kongsfall_deeps", dungeon=("The Long Audience", "The Long Audience: The Cloakroom"),
        doors=[("Hjarteslag", (297, 25), (297, 31), "cave_entrances/ent_gate_standing_stones", (9, 8), "Kongsfall", (160, 283))], biome="mythical_forest",
        backgrounds={"Kongsfall": "th_crownband", "The Waiting": "th_waiting", "The High Steps": "th_highsteps", "The Barley Point": "th_kingsbarley", "The Fjord Point": "th_kingssea", "The Snow Point": "th_kingssnow", "The Wood Point": "th_kingswood", "The Fire Point": "th_kingsfire", "The Bare Point": "th_barepoint", "The Long Audience": "th_longaudience", "The Long Audience: The Cloakroom": "th_cloakroom", "Under the Gold": "th_underthegold", "The Cave With No Rock in It": "th_norock"}, effects="KONGSFALL"),
    # hills made out of evenings, one thin stripe of color for each (docs/arrebol_brief.md; off the Crownlands, 22-24, and open to anybody)
    "Arrebol": dict(
        open={"Arrebol": "handbuilt_home_arrebol"}, deeps="handbuilt_home_arrebol_deeps", dungeon=("The Long Evening",),
        doors=[("The Crownlands", (184, 94), (184, 98), "cave_entrances/ent_ar_way", (8, 8), "Arrebol", (104, 166))],
        biome="savanna", backgrounds={"Arrebol": "ar_hills", "The Blue Week": "ar_week", "The Early Dark": "ar_dark", "Cutter's Row": "ar_quarry", "The Long Evening": "ar_quarry", "The Black Seam": "ar_seam", "The Wedding Cut": "ar_cut", "The Dark Shift": "ar_shift"}, effects="ARREBOL"),
    # a valley under forty years of warm red snow (docs/erythra_brief.md; prestige 5, world/zone_gates.py)
    "Erythra": dict(
        open={"Erythra": "handbuilt_home_erythra"}, deeps="handbuilt_home_erythra_deeps", dungeon=("The Warmworks",),
        doors=[("The Undelivered", (148, 12), (148, 16), "cave_entrances/ent_ey_way", (8, 8), "Erythra", (106, 167))],
        biome="mythical_forest", backgrounds={"Erythra": "ey_snow", "The Sunk Wood": "ey_wood", "Old Harrow": "ey_wood", "The White Edge": "ey_white", "The Takings": "ey_white", "The Warmworks": "ey_works", "The Long Flue": "ey_flue", "The Cold Cellar": "ey_cellar"}, effects="ERYTHRA"),
    # a sea that's turned to stone, and the fish still swim in it (docs/petrified_sea_brief.md; prestige 1, world/zone_gates.py)
    "Malachar": dict(
        open={"Malachar": "handbuilt_home_petrified"}, deeps="handbuilt_home_petrified_deeps", dungeon=("Full Fathom Five",),
        doors=[("East Azshara", (150, 172), (150, 168), "cave_entrances/ent_pt_hull", (8, 7), "Malachar", (118, 199))],
        biome="coast", backgrounds={"Malachar": "pt_swell", "The High Reef": "pt_reef", "Full Fathom Five": "pt_deep", "The Air Pocket": "pt_deep", "The Swim-Through": "pt_reef"}, effects="PETRIFIED"),
}


def _mod(name):
    return importlib.import_module("tools." + name)


def deeps(z):
    return _mod(z["deeps"]) if z.get("deeps") else None


def maps(make):
    """{map name: tilemap}, through the generator's own _map."""
    out = {}
    for z in ZONES.values():
        for name, m in z["open"].items():
            out[name] = make(name, lambda m=m: _mod(m).generate())
        d = deeps(z)
        for f in d.FLOORS if d else ():
            out[f] = make(f, lambda f=f, d=d: d.generate_floor(f))
    return out


def links():
    """[(map, x, y, to, tx, ty)] both ways. The portal manager stands you two tiles below a landing."""
    out = []
    for z in ZONES.values():
        for m in z["open"].values():
            mod = _mod(m)
            olds = {(d[5], d[0]): d for d in z["doors"]}
            for (x, y), (to, _back) in mod.DOORS.items():
                d = olds.get((mod.NAME, to))
                if d:
                    out += [(mod.NAME, x, y, to, d[2][0], d[2][1] - 2), (to, *d[1], mod.NAME, *d[6])]
        d = deeps(z)
        for f in d.FLOORS if d else ():
            if f in getattr(d, "BELOW", {}):                    # a floor under a floor: its way in is a hole in the one above
                up, (hx, hy), (lx, ly) = d.BELOW[f]
                out += [(up, hx, hy, f, d.START[f][0], d.START[f][1] - 2), (f, *d.DOOR[f], up, lx, ly - 2)]
                for ex in d.PLANS[f].get("more_doors") or ():
                    if ex not in [b[1] for b in d.BELOW.values() if b[0] == f]:
                        out.append((f, *ex, d.REGION[f], *_way_out(z, d, f)))
                continue
            door, back = d.OUTSIDE[f], _mod(z["open"][d.REGION[f]]).DOORS[d.OUTSIDE[f]][1]
            out += [(d.REGION[f], *door, f, d.START[f][0], d.START[f][1] - 2), (f, *d.DOOR[f], d.REGION[f], back[0], back[1] - 2)]
            for ex in d.PLANS[f].get("more_doors") or ():
                if ex not in [b[1] for b in getattr(d, "BELOW", {}).values() if b[0] == f]:
                    out.append((f, *ex, d.REGION[f], back[0], back[1] - 2))
    return out


def _way_out(z, d, f):
    """Where the fast way out of a deep floor puts you: in front of the dungeon's own door."""
    while f in d.BELOW:
        f = d.BELOW[f][0]
    x, y = _mod(z["open"][d.REGION[f]]).DOORS[d.OUTSIDE[f]][1]
    return x, y - 2


def install_doors(zones):
    """The holes that lead down to a new zone, cut into the old maps on every launch after the maps are ready."""
    for z in ZONES.values():
        for old, (x, y), (ox, oy), art, (w, h), new, _to in z["doors"]:
            tm = zones.get(old)
            if tm is None or any(lm.get("homebrew") == new for lm in tm.landmarks):
                continue
            if not art:                                         # both maps are ours, and this one's drawn its own way out
                continue
            tm.set_tile(x, y, "portal", "interaction")
            tm.collision_layer[y][x] = None
            for lm in tm.landmarks:                              # a tree that was there first, hanging over the doorstep, is cut down to a smaller one on the same spot
                lw, lh, foot = lm["width_tiles"], lm["height_tiles"], lm["anchor_y"] + lm["height_tiles"]
                if not lm.get("homebrew") and lh >= 5 and lm["anchor_x"] + 1 <= ox < lm["anchor_x"] + lw - 1 and lm["anchor_y"] <= oy + 1 and foot > oy + 4:
                    k = (foot - oy - 2) / lh
                    nw = max(2, round(lw * k))
                    lm.update(anchor_x=lm["anchor_x"] + (lw - nw) // 2, anchor_y=oy + 2, width_tiles=nw, height_tiles=foot - oy - 2)
            tm.landmarks.append({"sprite_key": f"assets/tiles/{art}.png", "homebrew": new, "anchor_x": x - w // 2, "anchor_y": y - h + 2, "width_tiles": w, "height_tiles": h, "rotation": 0})


def biomes():
    return {n: z["biome"] for z in ZONES.values() for n in z["open"]}


def backgrounds():
    return {n: b for z in ZONES.values() for n, b in z["backgrounds"].items()}


def dungeons():
    return [n for z in ZONES.values() for n in z["dungeon"]]          # a dungeon's floors in the order you go down them
