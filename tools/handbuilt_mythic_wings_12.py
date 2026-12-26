"""
Hand-built: the twelfth mythic wings (docs/mythic_design.md, 25 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.
Places, every one of them, and none of them the shape of a thing.

THE OLDEST STREET (196x124), The Coral Throne. The Queen's been digging under her own throne, and she's found a street.
    The Dig Head    The Street (1 the Overseer)    The House With Its Lamp Lit    The Potter's    The Door at the End (2 the Sentinel)
THE GRAND SALOON (172x176), The Drowned Fleet. A liner that came down on the reef with her lamps lit, and the gate between one deck and the next.
    The Lower Gate    The Purser's Hall (1 the Purser)    The Cabins    The Promenade    The Grand Saloon (2 everyone from below)
THE HOUSE OF THE NINE (184x162), The Drowned Lantern. The council voted to stay. Nine of them had voted to go, and nobody's ever asked what became of the nine.
    The Bricked Porch    The Usher's Hall (1 the Usher)    Nine Beds    The Window Garden    The Lamp Room (2 the ninth lamp)
THE GIFT HOUSE (166x176), The Drowned Moon. Before they were frightened of it they'd loved it, and this is where they brought it things.
    The Dry Shore    The Stepping Island (1 the Novice)    The Boat Shed    The Singing Stone    The Gift House (2 how it was)
THE ORANGERY (186x152), The Festival House. The cousin who gave the party, and why nobody's seen him all evening.
    The Back Passage    The Linen Hall (1 the Housekeeper)    The Quiet Rooms    The Rose Walk    The Orangery (2 the Host)
THE SHUT GALLERY (178x170), The Hive's Throat. All the hives in Silithus used to scream. This is where they've put it.
    The Wax Plug    The Waxers' Cell (1 the Waxer)    The Nest of Ears    The Wall of First Words    The Shut Gallery (2 the scream)
THE WHITE PASTURE (192x164), The Hollow Below: The Ancient Burial Grounds. Where the herds thought that they were going.
    The Cleft    The Drover's Fire (1 the Drover)    The Gate of Horns    The Calving Hollow    The White Pasture (2 the First Mother)
THE SLIPWAY (156x186), The Hour That Stuck. The lifeboat's crew went out too, and they've been going out ever since.
    The Boathouse    The Slip (1 the Coxswain)    The Shingle    The Net Loft    Under the Wave (2 the ninth wave)
"""
from tools.cave_kit import lobes, poly, rect, room
from tools.handbuilt_mythic_wings_4 import _arc

STREET = "The Coral Throne: The Oldest Street"
LINER = "The Drowned Fleet: The Grand Saloon"
NOES = "The Drowned Lantern: The House of the Nine"
GIFTS = "The Drowned Moon: The Gift House"
ORANGES = "The Festival House: The Orangery"
SCREAM = "The Hive's Throat: The Shut Gallery"
PASTURE = "The Hollow Below: The White Pasture"
SLIP = "The Hour That Stuck: The Slipway"
FLOORS = (STREET, LINER, NOES, GIFTS, ORANGES, SCREAM, PASTURE, SLIP)
OUTSIDE = {
    "The Coral Throne": ("The Coral Throne", (144, 89), (144, 94)),
    "The Drowned Fleet": ("The Drowned Fleet", (95, 9), (95, 14)),
    "The Drowned Lantern": ("The Drowned Lantern", (132, 10), (132, 15)),
    "The Drowned Moon": ("The Drowned Moon", (54, 109), (54, 114)),
    "The Festival House": ("The Festival House", (206, 85), (206, 90)),
    "The Hive's Throat": ("The Hive's Throat", (144, 73), (144, 78)),
    "The Hollow Below: The Ancient Burial Grounds": ("The Hollow Below: The Ancient Burial Grounds", (43, 94), (43, 99)),
    "The Hour That Stuck": ("The Hour That Stuck", (134, 78), (134, 83)),
}
SLUG = {STREET: "oldeststreet", LINER: "grandsaloon", NOES: "houseofnine", GIFTS: "gifthouse", ORANGES: "orangery", SCREAM: "shutgallery", PASTURE: "whitepasture", SLIP: "slipway"}
SIZE = {STREET: (196, 124), LINER: (172, 176), NOES: (184, 162), GIFTS: (166, 176), ORANGES: (186, 152), SCREAM: (178, 170), PASTURE: (192, 164), SLIP: (156, 186)}
DOOR = {STREET: (176, 123), LINER: (84, 175), NOES: (156, 161), GIFTS: (96, 175), ORANGES: (28, 151), SCREAM: (146, 169), PASTURE: (24, 163), SLIP: (44, 185)}
START = {STREET: (176, 115), LINER: (84, 167), NOES: (156, 153), GIFTS: (96, 167), ORANGES: (28, 143), SCREAM: (146, 161), PASTURE: (24, 155), SLIP: (44, 177)}
DESC = {
    STREET: "It's a street. There are doors on both sides of it, and they're all shut, and there are steps worn hollow in front of every one. The dig's only come halfway down. After that the silt's never been touched, and the paving's as bright as the day that it was laid. There's a light on in one of the houses.",
    LINER: "She was a passenger ship, and she was a grand one. There's red carpet, and gilt, and a clock over the stairs. It's all under water and it's all still lit. There's a band playing somewhere up ahead. There's an iron gate behind you with a chain round it, and there's a crowd of handprints on the other side.",
    NOES: "The rest of the city's gone violet and cold. In here it's gold. There's a carpet that somebody's mended, over and over, in different colours. There are nine pairs of shoes by the door. All of the windows have been bricked up on the outside, and somebody's painted a view on every one of them.",
    GIFTS: "There's a shore down here, and there isn't a lake. There's a white path going out over nothing, and a little temple at the end of it with every lamp lit. There are presents all along the way: combs, and toys, and bowls of milk. Some of them have been here for ten thousand years. The milk's still fresh.",
    ORANGES: "You can hardly hear the music from back here. There are white sheets hung over the doors, and they've been wrung out in vinegar. Every trolley's got a tray on it, and nobody's touched the soup. There's warm light at the far end, and glass, and the smell of oranges, and there's somebody coughing.",
    SCREAM: "It's very quiet in here. It's the only place in the whole hive where nothing's talking. The walls are amber, and they're as thick as a house, and there's light coming through them from a long way in. There's wax on the floor in drips. You can feel something in your back teeth.",
    PASTURE: "There's grass down here. It's a mile underground, and it's up to your knees, and it's white at the tips as if there was a moon. There are kodo grazing on it, hundreds of them, and you can see the flowers through their sides. It's the quietest place that you've ever stood in. One of them's looked up.",
    SLIP: "It's the bottom of the cliff. There's a boathouse with its doors open, and there's a bell ringing in it. The sea's going out and out. There's a wave standing up at the end of the beach. It's as high as the lighthouse, and it's green, and the sun's coming through it, and it hasn't come down yet.",
}
CS, SK, FE, KW, SN, CL = "caelora/ground/cs_", "sky/ground/", "feralas/ground/fe_", "tallows/ground/kw_", "southern_needles/materials/", "cold_lands/ground/cl_"
DW, PL, UF, NA, WT, MG, FT, DM, CV, SE, AZ = "deadwind/ground/dw_", "plaguelands/ground/pl_", "underforge/ground/uf_", "mulgore/ground/", "worldtree/ground/", "moonglade/ground/mg_", "frontier_town/", "dire_maul/ground/dm_", "caverns/ground/cv_", "sea/ground/", "azshara/ground/az_"
_bare = dict(edge=[], bits=[])


def build(ring, grid, each):
    """The plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ THE OLDEST STREET
    P[STREET] = dict(
        seed=1201,
        rooms={"The Dig Head": room(rect(162, 94, 190, 118, 2), "silt", edge=[("az_dig_scaffold", 5)]), "The Street": room(rect(22, 62, 188, 84, 2), "paving", edge=[]), "_dig": room(rect(118, 62, 188, 84, 0), "silt", **_bare), "The House With Its Lamp Lit": room(rect(70, 28, 102, 50, 1), "house", edge=[]), "The Potter's": room(rect(56, 98, 90, 116, 1), "house", edge=[("ip_crates", 3)]),
        "The Door at the End": room(poly((10, 24), (22, 10), (46, 10), (58, 24), (56, 46), (42, 54), (22, 54), (10, 42)), "mosaic", edge=[])},
        links=[([(176, 108), (176, 118)], 13, "silt"), ([(176, 98), (176, 76)], 13, "silt"), ([(86, 66), (86, 46)], 9, "paving"), ([(72, 82), (72, 104)], 9, "paving"), ([(34, 68), (34, 46)], 13, "mosaic")],
        pools=[], floors={"silt": (AZ + "wet_sand", .62), "paving": (SE + "dc_old_paving", .8), "house": (SE + "dc_causeway", .85), "mosaic": (AZ + "drowned_mosaic", .95)}, walls={"wall": (FE + "sea_deep", .42)}, glows=[("mosaic", (130, 240, 235), 4.0, .22), ("house", (255, 214, 150), 2.4, .16), ("paving", (120, 190, 255), 1.4, .08)],
        dressing=[*each(15, ("az_drowned_spire", 34, 28)), *each(7, ("az_drowned_obelisk", 46, 30)), *each(7, ("kf_ancient_column", 25, 24)), *each(7, ("sea_glow_clam", 24, 29)), *each(7, ("kf_ancient_column", 43, 25)), *each(7, ("sea_glow_clam", 22, 38)), *each(7, ("az_drowned_obelisk", 39, 42)), *each(7, ("az_drowned_obelisk", 47, 37)), *each(7, ("kf_ancient_column", 30, 41)), *each(6, ("az_dig_scaffold", 125, 70)), *each(6, ("az_relic_crate", 143, 70)), *each(6, ("az_relic_crate", 124, 78)), *each(6, ("az_dig_scaffold", 144, 78)), *each(7, *[("kf_ancient_column", x, 64) for x in (32, 50, 68, 104, 118)]), *each(5, ("az_dig_cart", 150, 66), ("az_dig_scaffold", 134, 64), ("az_relic_crate", 160, 80), ("sea_glow_clam", 76, 32), ("az_relic_crate", 62, 104))], chests=[(98, 32), (84, 112), (186, 66)],
        bosses=[(134, 74, "Overseer Szalith, Who Found the Street"), (34, 32, "The Sentinel Nobody Chained")], final="The Sentinel Nobody Chained", bits=[],
    )
    # ============================================================================================ THE GRAND SALOON
    P[LINER] = dict(
        seed=1211,
        rooms={"The Lower Gate": room(rect(66, 148, 102, 170, 1), "iron", edge=[("ip_trunk", 3)]), "The Purser's Hall": room(rect(60, 102, 108, 134, 2), "carpet", edge=[]), "The Cabins": room(rect(10, 92, 38, 144, 1), "wood", edge=[("ip_trunk", 3)]), "The Promenade": room(rect(130, 34, 156, 136, 2), "deck", edge=[]),
        "The Grand Saloon": room(rect(22, 14, 108, 70, 6), "parquet", edge=[]), "_carpet": room(rect(42, 28, 88, 56, 4), "carpet", **_bare)},
        links=[([(84, 156), (84, 170)], 13, "iron"), ([(84, 152), (84, 128)], 11, "iron"), ([(66, 116), (34, 116)], 9, "wood"), ([(102, 118), (136, 118)], 11, "carpet"), ([(136, 46), (102, 44)], 11, "parquet"), ([(26, 98), (30, 64)], 9, "wood")],
        pools=[], floors={"iron": (CV + "g2_24", .8), "carpet": (CV + "g2_33", .72), "wood": (CV + "g1_02", .8), "deck": (CV + "g1_20", .7), "parquet": (CV + "g1_02", 1.0)}, walls={"wall": (FE + "sea_deep", .4)}, glows=[("parquet", (255, 214, 150), 3.6, .2), ("carpet", (255, 190, 150), 1.8, .1), ("deck", (140, 200, 255), 2.0, .12)],
        dressing=[*each(11, ("cv_court_chandelier", 64, 38)), *each(6, ("sm_candelabra", 76, 49)), *each(6, ("sm_stone_column", 71, 50)), *each(6, ("sm_candelabra", 56, 50)), *each(6, ("dm_banquet_w", 58, 36)), *each(6, ("dm_banquet_w", 54, 49)), *each(6, ("dm_banquet_w", 74, 40)), *each(6, ("sm_candelabra", 72, 34)), *each(6, ("sm_stone_column", 51, 42)), *each(5, ("cv_court_desk", 75, 118)), *each(5, ("ip_trunk", 93, 118)), *each(5, ("ip_trunk", 74, 126)), *each(5, ("cv_court_desk", 94, 126)), *each(6, *[("dm_banquet_w", x, y) for x, y in ((32, 24), (98, 26), (34, 62), (96, 62))]), *each(5, *[("md_bed_left", 15, y) for y in (98, 110, 128, 140)]), *each(6, ("cv_rowboat", 150, 50), ("cv_rowboat", 150, 76), ("cv_rowboat", 150, 102), ("dm_stopped_clock", 84, 104))], chests=[(34, 140), (134, 132), (104, 20)],
        bosses=[(84, 122, "Mister Aldous Hale, Purser"), (64, 42, "Everyone From Below")], final="Everyone From Below", bits=[],
    )
    # ============================================================================================ THE HOUSE OF THE NINE
    P[NOES] = dict(
        seed=1221,
        rooms={"The Bricked Porch": room(rect(142, 134, 170, 156, 2), "paving", edge=[("ab_dark_lightpost", 5)]), "The Usher's Hall": room(poly((92, 104), (104, 92), (150, 92), (162, 104), (154, 122), (104, 122)), "paving", edge=[]), "Nine Beds": room(rect(14, 92, 66, 124, 3), "carpet", edge=[]), "The Window Garden": room(lobes((30, 48, 19, 20)), "garden", edge=[("dc_pillar_coral", 5), ("ab_glow_anemones", 3)]),
        "The Lamp Room": room(lobes((120, 42, 40, 27)), "tile", edge=[]), "_warm": room(lobes((120, 42, 26, 17)), "gold", **_bare)},
        links=[([(156, 144), (156, 156)], 13, "paving"), ([(156, 140), (146, 116)], 11, "paving"), ([(100, 108), (62, 108)], 11, "carpet"), ([(34, 96), (30, 62)], 11, "garden"), ([(44, 46), (84, 42)], 11, "tile")],
        pools=[], floors={"paving": (SE + "ab_oaren_paving", .9), "carpet": (CV + "g2_08", .95), "garden": (SE + "dc_glow_meadow", .85), "tile": (SK + "ae_marble_bronze", .8), "gold": (SK + "ae_gold_floor", .9)}, walls={"wall": (FE + "sea_deep", .36)}, glows=[("gold", (255, 206, 120), 6.0, .34), ("tile", (255, 214, 140), 3.0, .16), ("carpet", (255, 210, 150), 2.0, .12), ("garden", (140, 255, 230), 1.8, .1)],
        dressing=[*each(14, ("dc_oaren_lantern_shrine", 120, 40)), *each(6, ("dm_reading_desk", 134, 41)), *each(6, ("dm_reading_desk", 113, 54)), *each(6, ("ab_glow_anemones", 130, 51)), *each(6, ("ab_glow_anemones", 107, 49)), *each(6, ("dc_oaren_lightpost", 111, 38)), *each(6, ("dc_oaren_lightpost", 108, 42)), *each(6, ("dc_oaren_lightpost", 124, 53)), *each(6, ("dm_reading_desk", 130, 36)), *each(7, ("ab_dark_lightpost", 125, 104)), *each(7, ("ab_oaren_shrine", 143, 104)), *each(7, ("ab_oaren_shrine", 124, 112)), *each(7, ("ab_dark_lightpost", 144, 112)), *each(5, *[("md_bed_left", x, y) for y in (98, 118) for x in (22, 34, 46, 58)], ("md_bed_askew", 62, 108)), *each(5, ("ab_oaren_ring", 30, 36), ("ip_bench", 40, 60))], chests=[(20, 108), (18, 60), (152, 50)],
        bosses=[(134, 108, "Usher Meloue, Who Took Them Their Supper"), (120, 44, "The Ninth Lamp, Still Gold")], final="The Ninth Lamp, Still Gold", bits=[],
    )
    # ============================================================================================ THE GIFT HOUSE
    P[GIFTS] = dict(
        seed=1231,
        rooms={"The Dry Shore": room(poly((30, 146), (56, 138), (126, 140), (146, 150), (138, 164), (40, 164)), "beach", edge=[("mg_moon_crystals", 4), ("cv_rowboat", 4)]), "The Stepping Island": room(lobes((88, 104, 19, 13)), "marble", edge=[]), "The Boat Shed": room(lobes((22, 82, 15, 12)), "beach", edge=[("cv_rowboat", 4)]), "The Singing Stone": room(lobes((146, 70, 14, 14)), "clover", edge=[("mg_lily_cluster", 3), ("mg_moon_crystals", 4)]),
        "The Gift House": room(poly((40, 36), (56, 16), (110, 12), (126, 30), (122, 52), (104, 62), (62, 62), (42, 54)), "mosaic", edge=[]), "_moon": room(lobes((82, 36, 23, 15)), "moon", **_bare)},
        links=[([(96, 156), (96, 170)], 13, "beach"), ([(96, 146), (90, 112)], 9, "marble"), ([(86, 96), (84, 56)], 9, "marble"), ([(48, 50), (28, 74)], 7, "marble"), ([(118, 44), (138, 62)], 7, "marble")],
        pools=[], floors={"beach": (CV + "g1_18", .62), "marble": (AZ + "marble_road", .8), "clover": (MG + "clover", .85), "mosaic": (AZ + "moon_mosaic", .95), "moon": (MG + "star_flowers", 1.0)}, walls={"wall": (CV + "g1_23", .5)}, glows=[("moon", (210, 225, 255), 6.0, .34), ("marble", (200, 215, 255), 2.4, .16), ("mosaic", (190, 205, 255), 2.0, .12), ("beach", (170, 190, 240), 1.2, .06)],
        dressing=[*each(13, ("az_moon_arch", 82, 34)), *each(6, ("mg_moon_crystals", 68, 37)), *each(6, ("mg_moon_crystals", 75, 48)), *each(6, ("ash_elune_statue", 75, 31)), *each(6, ("ash_elune_statue", 89, 46)), *each(6, ("ash_elune_statue", 71, 45)), *each(6, ("pw_pearl_basket", 92, 42)), *each(6, ("pw_pearl_basket", 92, 38)), *each(5, ("mg_moon_crystals", 79, 100)), *each(5, ("mg_lily_cluster", 97, 100)), *each(5, ("mg_lily_cluster", 78, 108)), *each(5, ("mg_moon_crystals", 98, 108)), *each(3, ("ip_crates", 74, 146), ("mg_white_rabbits", 116, 150), ("pw_pearl_basket", 108, 146)), *each(6, ("az_drowned_obelisk", 146, 60))], chests=[(16, 88), (152, 80), (50, 46)],
        bosses=[(88, 104, "Novice Aelyra, Who Learned Its Name"), (82, 38, "The Moon in the Water, as It Was")], final="The Moon in the Water, as It Was", bits=[],
    )
    # ============================================================================================ THE ORANGERY
    P[ORANGES] = dict(
        seed=1241,
        rooms={"The Back Passage": room(rect(16, 112, 40, 146, 1), "tile", edge=[("ip_crates", 3)]), "The Linen Hall": room(rect(14, 64, 62, 94, 2), "wood", edge=[]), "The Quiet Rooms": room(rect(82, 98, 126, 128, 2), "tile", edge=[]), "The Rose Walk": room(rect(146, 78, 172, 134, 2), "gravel", edge=[("mg_flower_hedge", 4)]),
        "The Orangery": room(poly((88, 26), (98, 12), (162, 12), (174, 26), (174, 48), (162, 60), (98, 60), (88, 48)), "marble", edge=[]), "_bed": room(rect(112, 24, 150, 48, 4), "flowers", **_bare)},
        links=[([(28, 134), (28, 146)], 11, "tile"), ([(28, 118), (34, 88)], 11, "tile"), ([(56, 84), (74, 100), (88, 110)], 9, "wood"), ([(120, 114), (152, 114)], 9, "tile"), ([(158, 84), (156, 54)], 11, "gravel"), ([(56, 72), (76, 56), (94, 42)], 11, "wood")],
        pools=[], floors={"tile": (CV + "g2_08", .8), "wood": (CV + "g1_02", .85), "gravel": (CV + "g2_23", .7), "marble": (CV + "g1_35", .85), "flowers": (CV + "g2_06", .95)}, walls={"wall": (CV + "g2_27", .42)}, glows=[("flowers", (255, 214, 140), 6.0, .3), ("marble", (255, 222, 160), 2.6, .14), ("tile", (170, 200, 255), 1.2, .07)],
        dressing=[*each(15, ("dm_glasshouse_w", 130, 34)), *each(8, ("ps_golden_tree", 140, 35)), *each(8, ("ps_golden_tree", 119, 36)), *each(8, ("dm_planter_w", 135, 48)), *each(8, ("dm_planter_w", 123, 48)), *each(8, ("ps_golden_sapling", 123, 33)), *each(8, ("ps_golden_tree", 138, 30)), *each(5, ("cv_washing", 29, 76)), *each(5, ("cv_rain_drum", 47, 76)), *each(5, ("cv_rain_drum", 28, 84)), *each(5, ("cv_washing", 48, 84)), *each(5, *[("md_bed_left", x, 104) for x in (90, 104, 118)], *[("md_bed_left", x, 122) for x in (90, 118)]), *each(6, ("dm_lamp_w", 150, 82), ("dm_lamp_w", 168, 106), ("dm_lamp_w", 150, 128), ("dm_harp", 20, 70))], chests=[(20, 90), (122, 102), (166, 130)],
        bosses=[(38, 80, "Mistress Oriane, With All the Keys"), (130, 38, "Lord Ilmaren, Who Gave the Party")], final="Lord Ilmaren, Who Gave the Party", bits=[],
    )
    # ============================================================================================ THE SHUT GALLERY
    P[SCREAM] = dict(
        seed=1251,
        rooms={"The Wax Plug": room(lobes((146, 150, 14, 11)), "clay", edge=[("si_hive_chimney", 5)]), "The Waxers' Cell": room(lobes((130, 108, 27, 18)), "wax", edge=[("si_hive_chimney", 5)]), "The Nest of Ears": room(lobes((62, 136, 21, 14), (48, 126, 13, 11)), "clay", edge=[("si_hive_crystal", 5)]), "The Wall of First Words": room(poly((16, 62), (30, 54), (42, 64), (40, 102), (24, 108), (14, 96)), "clay", edge=[]),
        "The Shut Gallery": room(poly((62, 30), (84, 14), (146, 12), (164, 28), (160, 52), (132, 62), (78, 58)), "amber", edge=[("si_hive_crystal", 5)]), "_heart": room(lobes((114, 36, 26, 15)), "bright", **_bare)},
        links=[([(146, 152), (146, 164)], 11, "clay"), ([(144, 144), (136, 122)], 11, "clay"), ([(108, 116), (92, 126), (78, 132)], 9, "clay"), ([(42, 120), (34, 104), (30, 94)], 9, "clay"), ([(36, 66), (52, 52), (72, 42)], 11, "amber"), ([(126, 94), (118, 74), (114, 56)], 11, "wax")],
        pools=[], floors={"clay": (AZ + "rock_hill", .5), "wax": (CV + "g1_06", .8), "amber": (CV + "g1_11", .8), "bright": (CV + "g1_09", 1.0)}, walls={"wall": (AZ + "scorched", .4)}, glows=[("bright", (255, 190, 90), 6.0, .36), ("amber", (255, 180, 80), 3.0, .18), ("wax", (255, 210, 140), 1.8, .1)],
        dressing=[*each(15, ("si_hive_crystal_large", 114, 34)), *each(7, ("si_hive_chimney", 103, 33)), *each(7, ("si_hive_crystal", 125, 37)), *each(7, ("si_hive_crystal_large", 124, 43)), *each(7, ("si_hive_crystal", 105, 45)), *each(7, ("si_hive_chimney", 101, 35)), *each(7, ("si_hive_crystal_large", 120, 31)), *each(7, ("si_hive_crystal", 108, 47)), *each(7, ("si_hive_chimney", 122, 47)), *each(6, ("si_word_wall", 124, 111)), *each(6, ("si_hive_chimney", 142, 111)), *each(6, ("si_hive_chimney", 123, 119)), *each(6, ("si_word_wall", 143, 119)), *each(7, ("si_word_wall", 22, 64), ("si_word_wall", 34, 64), ("si_word_wall", 20, 98)), *each(5, ("si_unjoined_mound", 62, 128))], chests=[(74, 142), (30, 80), (72, 32)],
        bosses=[(133, 115, "Waxer Tzik, Who Seals the Cracks"), (114, 38, "The Scream")], final="The Scream", bits=[],
    )
    # ============================================================================================ THE WHITE PASTURE
    P[PASTURE] = dict(
        seed=1261,
        rooms={"The Cleft": room(lobes((24, 144, 12, 11)), "rock", edge=[("cv_spare_boulders", 4)]), "The Drover's Fire": room(lobes((52, 102, 23, 16)), "grass", edge=[("cv_giant_fern", 3), ("cv_spare_boulders", 4)]), "The Gate of Horns": room(lobes((34, 42, 21, 15)), "rock", edge=[("cv_beast_skull", 4)]), "The Calving Hollow": room(lobes((124, 142, 24, 13)), "grass", edge=[("cv_giant_fern", 3), ("mg_lily_cluster", 3)]),
        "The White Pasture": room(poly((92, 30), (112, 12), (166, 12), (184, 34), (182, 88), (160, 110), (118, 106), (96, 84), (88, 54)), "flowers", edge=[("cv_giant_fern", 3)]), "_white": room(lobes((136, 50, 27, 18), (152, 78, 18, 13)), "white", **_bare)},
        links=[([(24, 146), (24, 158)], 11, "rock"), ([(26, 136), (32, 120), (42, 110)], 9, "rock"), ([(48, 90), (42, 70), (36, 54)], 11, "rock"), ([(52, 40), (74, 42), (98, 48)], 13, "flowers"), ([(70, 104), (88, 96), (108, 84)], 11, "grass"), ([(134, 102), (128, 132)], 11, "grass")],
        pools=[(170, 74, 8, 10, 0)], water=(MG + "lake_moonstone", 1.0, MG + "lake_deep", .9), solid_pools=0.85,
        floors={"rock": (DW + "gorge_floor", .8), "grass": (CV + "g2_09", .6), "flowers": (CV + "g2_01", .72), "white": (CV + "g2_06", .95)}, walls={"wall": (DW + "rock_wall", .42)}, glows=[("white", (225, 240, 255), 6.0, .3), ("flowers", (200, 225, 255), 3.0, .16), ("grass", (190, 210, 240), 1.6, .08)],
        dressing=[*each(17, ("az_crystal_tree", 134, 46)), *each(5, ("mg_flower_hedge", 128, 43)), *each(5, ("mg_flower_hedge", 147, 50)), *each(5, ("mg_moon_crystals", 143, 54)), *each(5, ("mg_flower_hedge", 145, 44)), *each(5, ("cv_giant_fern", 139, 60)), *each(5, ("mg_moon_crystals", 129, 60)), *each(5, ("cv_giant_fern", 120, 50)), *each(5, ("cv_firepit", 41, 99)), *each(5, ("cv_saddle_pile", 59, 99)), *each(5, ("cv_saddle_pile", 40, 107)), *each(5, ("cv_firepit", 60, 107)), *each(6, ("pl_giant_ribs_a", 24, 34), ("pl_giant_ribs_b", 34, 30), ("pl_giant_ribs_c", 44, 34)), *each(3, ("mg_white_rabbits", 118, 136), ("mg_white_rabbits", 156, 98))], chests=[(28, 50), (140, 146), (108, 24)],
        bosses=[(50, 103, "Old Hashka, Who Followed the Herd"), (134, 50, "The First Mother of the Herd")], final="The First Mother of the Herd", bits=[],
    )
    # ============================================================================================ THE SLIPWAY
    P[SLIP] = dict(
        seed=1271,
        rooms={"The Boathouse": room(rect(24, 152, 64, 180, 1), "plank", edge=[("ip_barrel_stack", 3)]), "The Slip": room(rect(30, 98, 58, 146, 1), "stone", edge=[]), "The Shingle": room(poly((12, 62), (34, 54), (106, 62), (120, 76), (108, 90), (24, 92), (12, 80)), "shingle", edge=[("cv_driftwood", 3), ("cv_tide_rocks", 4)]), "The Net Loft": room(rect(88, 112, 124, 138, 1), "plank", edge=[("pw_drying_net", 4), ("pw_lobster_pots", 3)]),
        "Under the Wave": room(poly((52, 22), (72, 10), (126, 12), (142, 28), (134, 46), (104, 54), (66, 48)), "sand", edge=[]), "_glass": room(lobes((98, 30, 28, 14)), "glass", **_bare)},
        links=[([(44, 166), (44, 180)], 13, "plank"), ([(44, 156), (44, 138)], 13, "stone"), ([(44, 104), (46, 82)], 13, "stone"), ([(94, 80), (104, 98), (106, 118)], 9, "shingle"), ([(80, 70), (88, 56), (94, 44)], 13, "sand")],
        pools=[], floors={"plank": (CV + "g2_11", .8), "stone": (CV + "g1_19", .95), "shingle": (CV + "g1_36", .8), "sand": (CV + "g1_18", .85), "glass": (CV + "g1_29", .95)}, walls={"wall": (CV + "g1_16", .6)}, glows=[("glass", (150, 255, 225), 6.0, .32), ("sand", (190, 250, 235), 3.0, .16), ("shingle", (255, 224, 180), 1.6, .08)],
        dressing=[*each(18, ("cv_wave_great", 98, 28)), *each(7, ("cv_splash", 108, 27)), *each(7, ("cv_tide_rocks", 85, 32)), *each(7, ("cv_splash", 92, 25)), *each(7, ("cv_wave_small", 111, 38)), *each(7, ("cv_tide_rocks", 91, 41)), *each(7, ("cv_wave_small", 103, 42)), *each(7, ("cv_wave_small", 89, 38)), *each(7, ("cv_tide_rocks", 108, 30)), *each(6, ("cv_rowboat", 35, 118)), *each(6, ("cv_tide_rocks", 53, 118)), *each(6, ("cv_tide_rocks", 34, 126)), *each(6, ("cv_rowboat", 54, 126)), *each(6, ("cv_boat_on_swell", 36, 98), ("cv_gulls", 60, 58), ("cv_washing", 96, 116), ("cv_rain_drum", 58, 156))], chests=[(28, 176), (118, 134), (18, 74)],
        bosses=[(44, 122, "Coxswain Joss Tull"), (98, 32, "The Ninth Wave")], final="The Ninth Wave", bits=[],
    )
    return P


T0A, T0B, T0C = "Pick-Hand of the Court", "Reader Who Got the First Line", "Silt That Remembers Feet"
T1A, T1B, T1C = "Dancer in Evening Dress", "Steward, Saying It's Nothing", "Stoker Who Got as Far as the Gate"
T2A, T2B, T2C = "Bricklayer Who Never Asked", "Lamp That Leans on the Glass", "Lantern-Moth of the Deep"
T3A, T3B, T3C = "Somebody Who's Brought Flowers", "Rower With No Water", "Bit of the Old Lake"
T4A, T4B, T4C = "Maid With a Cloth Over Her Mouth", "Gentleman Who's Quite All Right", "Moth Off the Sheets"
T5A, T5B, T5C = "Plugger With Both Ears Full", "Listener That Heard Too Much", "Splinter of the Old Noise"
T6A, T6B, T6C = "Grey Bull of the Outer Herd", "Lost Light on the Grass", "Rider Who Followed Them In"
T7A, T7B, T7C = "Lifeboatman in a Cork Jacket", "Gull That's Seen It Before", "Foam Off the Top"
TRASH = {
    STREET: [(174, 104, (T0A, T0B, T0A, T0C)), (162, 72, (T0B, T0A, T0C, T0B)), (104, 72, (T0C, T0A, T0B, T0A)), (84, 38, (T0B, T0B, T0A, T0C)), (72, 106, (T0A, T0C, T0B, T0C)), (60, 74, (T0C, T0B, T0C, T0A)), (34, 54, (T0A, T0B, T0C, T0A, T0B))],
    LINER: [(84, 158, (T1A, T1B, T1A, T1C)), (66, 108, (T1B, T1A, T1C, T1B)), (24, 108, (T1C, T1A, T1B, T1A)), (24, 134, (T1B, T1B, T1A, T1C)), (142, 112, (T1A, T1C, T1B, T1C)), (142, 62, (T1C, T1B, T1C, T1A)), (96, 46, (T1A, T1B, T1C, T1A, T1B))],
    NOES: [(156, 142, (T2A, T2B, T2A, T2C)), (112, 104, (T2B, T2A, T2C, T2B)), (52, 108, (T2C, T2A, T2B, T2A)), (28, 108, (T2B, T2B, T2A, T2C)), (30, 52, (T2A, T2C, T2B, T2C)), (72, 44, (T2C, T2B, T2C, T2A)), (94, 50, (T2A, T2B, T2C, T2A, T2B))],
    GIFTS: [(100, 152, (T3A, T3B, T3A, T3C)), (62, 152, (T3B, T3A, T3C, T3B)), (86, 78, (T3C, T3A, T3B, T3A)), (24, 82, (T3B, T3B, T3A, T3C)), (144, 72, (T3A, T3C, T3B, T3C)), (56, 42, (T3C, T3B, T3C, T3A)), (110, 28, (T3A, T3B, T3C, T3A, T3B))],
    ORANGES: [(28, 128, (T4A, T4B, T4A, T4C)), (54, 72, (T4B, T4A, T4C, T4B)), (104, 114, (T4C, T4A, T4B, T4A)), (158, 120, (T4B, T4B, T4A, T4C)), (158, 92, (T4A, T4C, T4B, T4C)), (72, 58, (T4C, T4B, T4C, T4A)), (102, 36, (T4A, T4B, T4C, T4A, T4B))],
    SCREAM: [(146, 148, (T5A, T5B, T5A, T5C)), (116, 102, (T5B, T5A, T5C, T5B)), (62, 138, (T5C, T5A, T5B, T5A)), (30, 86, (T5B, T5B, T5A, T5C)), (54, 50, (T5A, T5C, T5B, T5C)), (120, 76, (T5C, T5B, T5C, T5A)), (142, 30, (T5A, T5B, T5C, T5A, T5B))],
    PASTURE: [(24, 142, (T6A, T6B, T6A, T6C)), (64, 96, (T6B, T6A, T6C, T6B)), (34, 44, (T6C, T6A, T6B, T6A)), (78, 44, (T6B, T6B, T6A, T6C)), (108, 72, (T6A, T6C, T6B, T6C)), (126, 142, (T6C, T6B, T6C, T6A)), (158, 96, (T6A, T6B, T6C, T6A, T6B))],
    SLIP: [(46, 164, (T7A, T7B, T7A, T7C)), (38, 142, (T7B, T7A, T7C, T7B)), (30, 74, (T7C, T7A, T7B, T7A)), (98, 78, (T7B, T7B, T7A, T7C)), (106, 126, (T7A, T7C, T7B, T7C)), (74, 38, (T7C, T7B, T7C, T7A)), (124, 36, (T7A, T7B, T7C, T7A, T7B))],
}
SHADES = {STREET: 0.06, LINER: 0.06, NOES: 0.04, GIFTS: 0.02, ORANGES: 0.08, SCREAM: 0.08, PASTURE: 0.02, SLIP: 0.02}
