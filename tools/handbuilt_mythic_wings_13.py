"""
Hand-built: the thirteenth mythic wings (docs/mythic_design.md, 25 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.
Places, every one of them, and none of them the shape of a thing.

THE CLAY PIT (188x176), The Makers' Yard. Where they dug the clay that everything was made of.
    The Cart Track    The Top Bench (1 the Digger)    The Red Bench    The Blue Bench    The Bottom of the Pit (2 the rest of the clay)
THE MUSEUM (176x154), The Ninth Generation. The Legion keeps one room with what's left of the world in it, and it's got the last of the people who fought.
    The Cloakroom    The Gallery of Arms (1 the Curator)    The Long Case    The Map Room    The Rotunda (2 the Last Soldier)
THE RIVER GATE (166x174), The Old Drag. The night the river came, somebody'd held the gate shut until the Drag was empty. She's still holding it.
    The Porters' Steps    The Wheel House (1 the Warden)    The Flooded Alley    Chandlers' Row    The River Gate (2 the river)
THE FOUNDERS' TABLE (182x150), The Spire's Root. The people who built the bottom of the city sat down to one supper when they'd finished, and it's been kept laid.
    The Hod Stair    The Pay Hall (1 the Paymaster)    The Drawing Office    The Stone Yard    The Founders' Table (2 the one who laid it)
THE HARBOR BOOK (172x176), The Tide-Spire. What the carvings say. It's a list of everybody who went out, and it's got a mark by the ones who came home.
    The Sill    The Reading Hall (1 the Scribe)    The Outward Walk    The Homeward Walk    The Roll-Taker's Stair    The Middle of the Spire (2 the Harbormaster)
"""
from tools.cave_kit import lobes, poly, rect, room

CLAY = "The Makers' Yard: The Clay Pit"
GLASS = "The Ninth Generation: The Museum"
GATE = "The Old Drag: The River Gate"
MASONS = "The Spire's Root: The Founders' Table"
HARBOR = "The Tide-Spire: The Harbor Book"
FLOORS = (CLAY, GLASS, GATE, MASONS, HARBOR)
OUTSIDE = {
    "The Makers' Yard": ("The Makers' Yard", (56, 44), (56, 49)),
    "The Ninth Generation": ("The Ninth Generation", (188, 59), (188, 64)),
    "The Old Drag": ("The Old Drag", (116, 99), (116, 104)),
    "The Spire's Root": ("The Spire's Root", (139, 35), (139, 40)),
    "The Tide-Spire": ("The Tide-Spire", (84, 62), (84, 67)),
}
SLUG = {CLAY: "claypit", GLASS: "museum", GATE: "rivergate", MASONS: "founderstable", HARBOR: "harborbook"}
SIZE = {CLAY: (188, 176), GLASS: (176, 154), GATE: (166, 174), MASONS: (182, 150), HARBOR: (172, 176)}
DOOR = {CLAY: (96, 175), GLASS: (140, 153), GATE: (32, 173), MASONS: (40, 149), HARBOR: (86, 175)}
START = {CLAY: (96, 167), GLASS: (140, 145), GATE: (32, 165), MASONS: (40, 141), HARBOR: (86, 167)}
DESC = {
    CLAY: "It's a quarry, and it goes down in steps, and every step's a different color. There's red, and there's blue, and there's a white seam as bright as snow. There are shovel cuts in the walls, and they're each as long as a barn. Somebody's left a barrow. It's got rainwater in it, and there are ducks on it.",
    GLASS: "It's cool in here, and it's very clean. There's a rope to stand behind. There are swords in cases, and a cradle, and half a loaf of bread, and they've each got a small white card. In the round room at the end there's something under a glass dome with a light on it, and it's green. It's the only green thing for a thousand miles.",
    GATE: "There's red rock overhead, and there's a street under it with its feet in the water. You can hear the river. It isn't running, it's leaning. There are lanterns strung all the way down, and they're all lit, because somebody'd told her that the last ones out would need to see.",
    MASONS: "It's a dining hall, under all that rock, and there's gold on the ceiling. There's a table that goes from one end to the other. Some of the chairs are as high as a house, and some of them have got steps up to them. The candles are lit, and there's steam coming off the soup. There are boot marks down the middle of the cloth.",
    HARBOR: "It's the inside of the spire. It's white, and it goes up out of sight, and every inch of it's been carved. The carving's lit from behind, in blue, and the light's going round and round like something being read. It's names, thousands and thousands of them. There's a clear green pool in the middle of the floor, and it's the shape of a harbor.",
}
CS, SK, FE, KW, SN, CL = "caelora/ground/cs_", "sky/ground/", "feralas/ground/fe_", "tallows/ground/kw_", "southern_needles/materials/", "cold_lands/ground/cl_"
DW, PL, UF, NA, WT, MG, FT, DM, CV, SE, AZ = "deadwind/ground/dw_", "plaguelands/ground/pl_", "underforge/ground/uf_", "mulgore/ground/", "worldtree/ground/", "moonglade/ground/mg_", "frontier_town/", "dire_maul/ground/dm_", "caverns/ground/cv_", "sea/ground/", "azshara/ground/az_"
_bare = dict(edge=[], bits=[])


def build(ring, grid, each):
    """The plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ THE CLAY PIT
    P[CLAY] = dict(
        seed=1301,
        rooms={"The Cart Track": room(lobes((96, 156, 15, 11)), "gravel", edge=[("cv_spare_boulders", 4)]), "The Top Bench": room(poly((14, 118), (28, 110), (164, 112), (176, 122), (168, 134), (24, 134)), "white", edge=[("cv_spare_boulders", 4)]), "The Red Bench": room(poly((10, 60), (28, 48), (44, 58), (46, 90), (34, 98), (14, 92)), "red", edge=[("cv_spare_boulders", 4)]), "The Blue Bench": room(poly((146, 54), (166, 46), (180, 60), (178, 92), (156, 98), (146, 86)), "blue", edge=[("cv_spare_boulders", 4)]),
        "The Bottom of the Pit": room(lobes((96, 50, 36, 28), (112, 72, 18, 14)), "ochre", edge=[("cv_giant_fern", 3)]), "_seam": room(lobes((96, 50, 24, 17)), "wet", **_bare)},
        links=[([(96, 158), (96, 170)], 13, "gravel"), ([(96, 148), (96, 126)], 13, "white"), ([(28, 122), (26, 90)], 11, "red"), ([(164, 122), (164, 90)], 11, "blue"), ([(38, 74), (56, 66), (70, 58)], 11, "red"), ([(150, 72), (134, 64), (120, 58)], 11, "blue")],
        pools=[(120, 76, 7, 5, 0)], water=(MG + "lake_moonstone", 1.0, MG + "lake_deep", .9), solid_pools=0.85,
        floors={"gravel": (CV + "g2_23", .75), "white": (CV + "g2_03", .8), "red": (CV + "g2_21", .9), "blue": (SE + "dc_court_silt", .95), "ochre": (CV + "g1_28", .75), "wet": (CV + "g2_02", .95)}, walls={"wall": (CV + "g1_12", .55)}, glows=[("wet", (255, 226, 180), 4.0, .2), ("white", (255, 245, 225), 1.8, .1), ("blue", (150, 190, 255), 2.0, .12), ("red", (255, 170, 130), 1.8, .1)],
        dressing=[*each(17, ("cv_spare_peak", 96, 48)), *each(6, ("cv_clay_animals", 103, 46)), *each(6, ("cv_clay_animals", 89, 47)), *each(6, ("cv_clay_shelf", 87, 57)), *each(6, ("cv_clay_shelf", 110, 52)), *each(6, ("cv_clay_shelf", 109, 56)), *each(6, ("cv_spare_boulders", 82, 50)), *each(6, ("cv_clay_animals", 91, 61)), *each(6, ("cv_spare_boulders", 104, 61)), *each(6, ("cv_rain_drum", 87, 120)), *each(6, ("cv_spare_boulders", 105, 120)), *each(6, ("cv_spare_boulders", 86, 128)), *each(6, ("cv_rain_drum", 106, 128)), *each(7, ("cv_great_hammer", 40, 118), ("cv_rain_drum", 150, 118), ("cv_great_chisel", 28, 60)), *each(6, ("cv_clay_animals", 164, 58))], chests=[(20, 86), (172, 88), (20, 128)],
        bosses=[(96, 124, "The Digger, Who Wasn't Called In"), (96, 52, "The Rest of the Clay")], final="The Rest of the Clay", bits=[],
    )
    # ============================================================================================ THE MUSEUM
    P[GLASS] = dict(
        seed=1311,
        rooms={"The Cloakroom": room(rect(128, 128, 154, 148, 1), "tile", edge=[]), "The Gallery of Arms": room(rect(98, 86, 164, 118, 2), "marble", edge=[]), "The Long Case": room(rect(18, 100, 80, 118, 1), "marble", edge=[]), "The Map Room": room(rect(14, 52, 46, 84, 2), "wood", edge=[("ip_bookcase", 5)]),
        "The Rotunda": room(poly((74, 26), (90, 12), (132, 12), (148, 26), (148, 52), (132, 66), (90, 66), (74, 52)), "black", edge=[]), "_disc": room(lobes((111, 38, 25, 18)), "disc", **_bare)},
        links=[([(140, 138), (140, 148)], 13, "tile"), ([(140, 134), (138, 112)], 9, "tile"), ([(104, 106), (74, 109)], 9, "marble"), ([(28, 106), (28, 78)], 9, "marble"), ([(40, 66), (60, 50), (82, 42)], 11, "wood")],
        pools=[], floors={"tile": (CV + "g2_24", .8), "marble": (CV + "g2_31", .95), "wood": (CV + "g2_34", .9), "black": (CV + "g2_32", 1.0), "disc": (CV + "g2_33", .8)}, walls={"wall": (CV + "g2_13", .5)}, glows=[("disc", (170, 255, 170), 5.0, .28), ("marble", (255, 200, 170), 1.8, .1), ("black", (190, 230, 190), 2.0, .1)],
        dressing=[*each(14, ("cv_burn_seedling", 111, 36)), *each(6, ("cv_burn_statue", 98, 39)), *each(6, ("cv_burn_statue", 122, 44)), *each(6, ("cv_court_bust", 104, 51)), *each(6, ("cv_burn_old_arms", 104, 35)), *each(6, ("cv_burn_old_arms", 118, 32)), *each(6, ("cv_court_bust", 119, 51)), *each(5, ("cv_burn_old_arms", 128, 102)), *each(5, ("cv_court_bust", 146, 102)), *each(5, ("cv_court_bust", 127, 110)), *each(5, ("cv_burn_old_arms", 147, 110)), *each(5, *[("cv_court_bust", x, 90) for x in (106, 120, 134, 148, 160)], *[("cv_burn_statue", x, 103) for x in (28, 44, 60)]), *each(6, ("cv_burn_old_arms", 104, 112), ("cv_hide_map", 30, 56), ("cv_first_egg", 72, 104)), *each(4, ("cv_court_screen", 134, 131), ("cv_stopped_clock", 150, 132))], chests=[(20, 114), (42, 80), (160, 114)],
        bosses=[(137, 106, "Curator Yazreth, Do Not Touch"), (111, 40, "The Last Soldier, Under Glass")], final="The Last Soldier, Under Glass", bits=[],
    )
    # ============================================================================================ THE RIVER GATE
    P[GATE] = dict(
        seed=1321,
        rooms={"The Porters' Steps": room(rect(18, 142, 46, 168, 2), "brick", edge=[("ip_trunk", 3), ("ip_crates", 3)]), "The Wheel House": room(poly((20, 104), (32, 92), (62, 92), (70, 106), (62, 124), (28, 124)), "iron", edge=[]), "The Flooded Alley": room(rect(92, 118, 122, 154, 1), "wet", edge=[("ip_barrel_stack", 3), ("pw_lobster_pots", 3)]), "Chandlers' Row": room(rect(98, 62, 154, 88, 2), "brick", edge=[]),
        "The River Gate": room(poly((22, 26), (36, 12), (106, 12), (120, 26), (116, 48), (96, 60), (44, 60), (24, 46)), "wet", edge=[("cv_tide_rocks", 4)]), "_sluice": room(lobes((70, 36, 32, 16)), "river", **_bare)},
        links=[([(32, 154), (32, 168)], 13, "brick"), ([(34, 146), (40, 120)], 11, "brick"), ([(64, 108), (82, 122), (98, 134)], 9, "wet"), ([(112, 122), (120, 104), (124, 84)], 11, "wet"), ([(104, 72), (96, 60), (88, 50)], 11, "brick"), ([(46, 96), (50, 76), (56, 54)], 11, "iron")],
        pools=[], floors={"brick": (CV + "g2_28", .7), "iron": (CV + "g2_16", .75), "wet": (CV + "g1_19", .95), "river": (CV + "g1_29", .8)}, walls={"wall": (CV + "g2_21", .42)}, glows=[("river", (150, 220, 255), 5.0, .26), ("wet", (150, 200, 255), 1.8, .1), ("brick", (255, 200, 130), 2.0, .14), ("iron", (255, 190, 120), 2.0, .14)],
        dressing=[*each(16, ("uc_sluice_gate", 70, 34)), *each(6, ("cv_tide_rocks", 62, 31)), *each(6, ("ip_barrel_stack", 80, 44)), *each(6, ("dw_iron_lamp", 63, 48)), *each(6, ("dw_iron_lamp", 59, 45)), *each(6, ("dw_iron_lamp", 80, 38)), *each(6, ("cv_tide_rocks", 77, 46)), *each(6, ("dw_iron_lamp", 36, 103)), *each(6, ("ip_barrel_stack", 54, 103)), *each(6, ("ip_barrel_stack", 35, 111)), *each(6, ("dw_iron_lamp", 55, 111)), *each(6, ("cv_shop_counter", 110, 67), ("cv_shop_counter", 126, 67), ("cv_shop_counter", 142, 67)), *each(5, *[("dw_iron_lamp", x, y) for x, y in ((24, 146), (42, 160), (100, 124), (116, 142), (104, 82), (134, 82), (150, 72))])], chests=[(148, 82), (118, 148), (30, 50)],
        bosses=[(45, 107, "Warden Grekka, Both Hands on the Wheel"), (70, 38, "The River, Leaning on the Door")], final="The River, Leaning on the Door", bits=[],
    )
    # ============================================================================================ THE FOUNDERS' TABLE
    P[MASONS] = dict(
        seed=1331,
        rooms={"The Hod Stair": room(rect(28, 122, 52, 144, 1), "stone", edge=[("sn_stone_pile", 3)]), "The Pay Hall": room(rect(16, 78, 66, 106, 2), "stone", edge=[]), "The Drawing Office": room(rect(92, 94, 140, 122, 2), "wood", edge=[("ip_bookcase", 5)]), "The Stone Yard": room(poly((10, 32), (22, 20), (42, 22), (48, 36), (42, 54), (20, 56), (10, 46)), "rubble", edge=[("sn_stone_pile", 4), ("cv_spare_boulders", 4)]),
        "The Founders' Table": room(rect(74, 14, 172, 62, 6), "marble", edge=[]), "_cloth": room(rect(92, 28, 154, 46, 2), "gold", **_bare)},
        links=[([(40, 132), (40, 144)], 13, "stone"), ([(40, 126), (40, 100)], 11, "stone"), ([(60, 94), (78, 102), (98, 108)], 9, "stone"), ([(128, 98), (134, 78), (134, 56)], 11, "wood"), ([(28, 82), (28, 50)], 11, "stone"), ([(44, 38), (62, 38), (80, 38)], 11, "marble")],
        pools=[], floors={"stone": (SK + "sk_ancient_slabs", .7), "wood": (CV + "g1_02", .85), "rubble": (CV + "g1_33", .7), "marble": (CV + "g1_35", .9), "gold": (CV + "g2_08", .95)}, walls={"wall": (SK + "sk_storm_rock", .34)}, glows=[("gold", (255, 214, 140), 5.0, .26), ("marble", (255, 224, 170), 2.4, .14), ("stone", (170, 200, 255), 1.4, .08)],
        dressing=[*each(15, ("dm_banquet_w", 123, 34)), *each(7, ("cv_antler_chair", 132, 44)), *each(7, ("sm_candelabra", 137, 35)), *each(7, ("sm_stone_column", 119, 48)), *each(7, ("cv_antler_chair", 113, 35)), *each(7, ("sm_stone_column", 131, 46)), *each(7, ("sm_candelabra", 133, 30)), *each(7, ("sm_candelabra", 116, 31)), *each(4, ("ip_trunk", 31, 88)), *each(4, ("ip_crates", 49, 88)), *each(4, ("ip_crates", 30, 96)), *each(4, ("ip_trunk", 50, 96)), *each(7, *[("dm_banquet_w", x, y) for x, y in ((96, 26), (150, 26), (96, 52), (150, 52))]), *each(6, ("ip_desk", 26, 84), ("ip_desk", 56, 84), ("ip_map_table", 116, 100), ("cv_great_chisel", 28, 28), ("cv_great_hammer", 38, 48))], chests=[(20, 102), (136, 116), (166, 20)],
        bosses=[(40, 92, "Paymaster Orsine Kelt"), (123, 38, "Old Bramwold, Who Laid the Table")], final="Old Bramwold, Who Laid the Table", bits=[],
    )
    # ============================================================================================ THE HARBOR BOOK
    P[HARBOR] = dict(
        seed=1341,
        rooms={"The Sill": room(rect(72, 150, 100, 170, 2), "silt", edge=[("kf_kelp_stalk", 6)]), "The Reading Hall": room(lobes((86, 126, 24, 15)), "pale", edge=[("kf_ancient_column", 7)]), "The Outward Walk": room(poly((14, 70), (26, 58), (36, 66), (40, 100), (32, 114), (18, 108)), "kelp", edge=[("kf_kelp_stalk", 6), ("kf_gas_bladders", 4)]), "The Homeward Walk": room(poly((136, 66), (146, 58), (158, 70), (154, 108), (140, 114), (132, 100)), "kelp", edge=[("kf_kelp_stalk", 6), ("kf_abalone", 4)]), "The Roll-Taker's Stair": room(lobes((86, 22, 24, 12)), "pale", edge=[("kf_ancient_column", 7)]),
        "The Middle of the Spire": room(lobes((86, 72, 31, 25)), "mosaic", edge=[]), "_harbor": room(lobes((86, 72, 20, 15)), "water", **_bare)},
        links=[([(86, 156), (86, 170)], 13, "silt"), ([(86, 152), (86, 134)], 11, "pale"), ([(66, 122), (48, 116), (30, 104)], 9, "pale"), ([(106, 122), (124, 116), (144, 104)], 9, "pale"), ([(26, 66), (38, 42), (66, 26)], 9, "pale"), ([(148, 66), (134, 42), (106, 26)], 9, "pale"), ([(86, 26), (86, 56)], 13, "mosaic")],
        pools=[], floors={"silt": (SE + "kf_silt", .8), "pale": (AZ + "marble_road", .82), "kelp": (SE + "kf_hall_lightfall", .85), "mosaic": (AZ + "drowned_mosaic", .9), "water": (CV + "g1_29", .95)}, walls={"wall": (SE + "kf_kelp_wall", .45)}, glows=[("water", (150, 255, 235), 6.0, .3), ("mosaic", (150, 220, 255), 3.0, .16), ("pale", (170, 210, 255), 2.4, .14), ("kelp", (200, 255, 160), 1.8, .1)],
        dressing=[*each(16, ("az_drowned_obelisk", 86, 70)), *each(6, ("kf_ancient_column", 75, 73)), *each(6, ("sea_glow_clam", 76, 79)), *each(6, ("sea_glow_clam", 92, 82)), *each(6, ("sea_glow_clam", 76, 67)), *each(6, ("az_tide_altar", 81, 84)), *each(6, ("kf_ancient_column", 96, 71)), *each(6, ("kf_naga_shrine", 77, 124)), *each(6, ("az_dig_scaffold", 95, 124)), *each(6, ("az_dig_scaffold", 76, 132)), *each(6, ("kf_naga_shrine", 96, 132)), *each(7, ("az_tide_altar", 86, 14)), *each(5, ("kf_mooring_post", 58, 72), ("kf_mooring_post", 114, 72))], chests=[(20, 104), (152, 104), (104, 20)],
        bosses=[(86, 128, "Scribe Vezhari, Who Can Read Some of It"), (86, 74, "The Harbormaster")], final="The Harbormaster", bits=[],
    )
    return P


T0A, T0B, T0C = "Lump With One Good Arm", "Barrow Boy, Baked Hard", "Duck That Got Finished First"
T1A, T1B, T1C = "Museum Guard, Asleep on His Feet", "School Party, Second Form", "Infernal Off a Plinth"
T2A, T2B, T2C = "Porter With Somebody's Trunk", "Eel From Under the Gate", "Red Water, Running"
T3A, T3B, T3C = "Bailiff With an Inventory", "Prier-Up of Gems", "Chair That Pushed Itself Back"
T4A, T4B, T4C = "Rubbing-Taker of the Hand", "Name That Came Loose", "Kelp-Grown Bollard"
TRASH = {
    CLAY: [(98, 156, (T0A, T0B, T0A, T0C)), (54, 122, (T0B, T0A, T0C, T0B)), (142, 122, (T0C, T0A, T0B, T0A)), (28, 74, (T0B, T0B, T0A, T0C)), (162, 72, (T0A, T0C, T0B, T0C)), (56, 66, (T0C, T0B, T0C, T0A)), (114, 68, (T0A, T0B, T0C, T0A, T0B))],
    GLASS: [(140, 140, (T1A, T1B, T1A, T1C)), (110, 94, (T1B, T1A, T1C, T1B)), (58, 111, (T1C, T1A, T1B, T1A)), (30, 96, (T1B, T1B, T1A, T1C)), (30, 66, (T1A, T1C, T1B, T1C)), (62, 48, (T1C, T1B, T1C, T1A)), (134, 28, (T1A, T1B, T1C, T1A, T1B))],
    GATE: [(32, 152, (T2A, T2B, T2A, T2C)), (84, 122, (T2B, T2A, T2C, T2B)), (106, 134, (T2C, T2A, T2B, T2A)), (117, 102, (T2B, T2B, T2A, T2C)), (134, 76, (T2A, T2C, T2B, T2C)), (48, 76, (T2C, T2B, T2C, T2A)), (102, 34, (T2A, T2B, T2C, T2A, T2B))],
    MASONS: [(40, 130, (T3A, T3B, T3A, T3C)), (56, 100, (T3B, T3A, T3C, T3B)), (114, 110, (T3C, T3A, T3B, T3A)), (134, 78, (T3B, T3B, T3A, T3C)), (28, 64, (T3A, T3C, T3B, T3C)), (28, 38, (T3C, T3B, T3C, T3A)), (82, 24, (T3A, T3B, T3C, T3A, T3B))],
    HARBOR: [(86, 156, (T4A, T4B, T4A, T4C)), (74, 132, (T4B, T4A, T4C, T4B)), (28, 90, (T4C, T4A, T4B, T4A)), (144, 90, (T4B, T4B, T4A, T4C)), (48, 38, (T4A, T4C, T4B, T4C)), (122, 38, (T4C, T4B, T4C, T4A)), (86, 26, (T4A, T4B, T4C, T4A, T4B))],
}
SHADES = {CLAY: 0.04, GLASS: 0.06, GATE: 0.06, MASONS: 0.02, HARBOR: 0.06}
