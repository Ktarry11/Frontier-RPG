"""
Hand-built: the eleventh mythic wings (docs/mythic_design.md, 25 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.
Places, every one of them, and none of them the shape of a thing.

THE HALL OF BEATEN KINGS (182x150), Dire Maul: The Gordok Commons. Where the Gordok put the last one, every time that there's a new one.
    The Way Down    The Long Feast (1 the Tally-Keeper)    The Bone Cellar    The Trophy Gallery    The First Chair (2 the first of them)
THE LOCKED GARDEN (170x170), Dire Maul: The Warpwood Quarter. The one bed that the shadow never got into, because she'd locked it.
    The Potting Shed    The Yew Walk (1 the Under-Gardener)    The Lily Court    The Bee Wall    The Rose Garden (2 the rose)
UNDERNEATH (176x172), The Barrow Dens. They'd all said that it opens from underneath. This is underneath.
    The Foot of the Bed    The Slipper Shore (1 the First Sleeper)    The Night-Light    The Ones Who Fell Out    Who They Were Talking To (2 it)
THE HOUSE WITH A LIGHT ON (178x160), The Empty Glade. The moon left out everybody but one.
    The Garden Gate    The Orchard (1 the Dog)    The Wash-House    The Boat Pond    The House With a Light On (2 the girl who waved)
THE HANDMAIDENS' GALLERY (188x140), The Drowned Palace. They were on the wrong side of the door when the sea came.
    The Sealed Lock    The Mirror Hall (1 the Chamber-Guard)    The Queen's Bath    The Robing Gallery    The Balcony Under the Sea (2 Azenda)
THE MORNING AFTER (180x166), Dire Maul: The Evening Before. The door out of the last evening, and what's on the other side of it.
    The Porter's Lodge    The Street of Lamps (1 the Lamplighter)    The Baker's Yard    The Market Steps    The East Gate (2 the morning)
THE GENERAL'S ROOMS (184x142), The Ascendant Spire. Ardane went north, and she locked her rooms, and she left somebody in them.
    The Anteroom    The Map Floor (1 the Aide)    The Private Library    The Terrace    The Armory (2 what she left standing)
SURVEY CAMP NINE (172x172), The Black Chimneys. The camp that the Deepcallers never came back from. There's still air in it, and there's still somebody on the line.
    The Air Lock    The Bell Tents (1 the Cook)    The Sample Racks    The Whale-Fall    The Line Room (2 the voice)
"""
from tools.cave_kit import lobes, poly, rect, room

KINGS = "Dire Maul: The Hall of Beaten Kings"
ROSE = "Dire Maul: The Locked Garden"
UNDER = "The Barrow Dens: Underneath"
WINDOW = "The Empty Glade: The House With a Light On"
MAIDS = "The Drowned Palace: The Handmaidens' Gallery"
MORNING = "Dire Maul: The Morning After"
ARMOR = "The Ascendant Spire: The General's Rooms"
LINE = "The Black Chimneys: Survey Camp Nine"
FLOORS = (KINGS, ROSE, UNDER, WINDOW, MAIDS, MORNING, ARMOR, LINE)
OUTSIDE = {
    "Dire Maul: The Gordok Commons": ("Dire Maul: The Gordok Commons", (123, 6), (123, 11)),
    "Dire Maul: The Warpwood Quarter": ("Dire Maul: The Warpwood Quarter", (77, 84), (77, 89)),
    "The Barrow Dens": ("The Barrow Dens", (138, 82), (138, 87)),
    "The Empty Glade": ("The Empty Glade", (122, 142), (122, 147)),
    "The Drowned Palace": ("The Drowned Palace: The Queen's Vault", (114, 5), (114, 10)),
    "Dire Maul: The Evening Before": ("Dire Maul: The Evening Before", (109, 7), (109, 12)),
    "The Ascendant Spire": ("The Ascendant Spire: The Command Spire", (107, 5), (107, 10)),
    "The Black Chimneys": ("The Black Chimneys", (104, 27), (104, 32)),
}
SLUG = {KINGS: "beatenkings", ROSE: "lockedgarden", UNDER: "underneath", WINDOW: "lighton", MAIDS: "handmaidens", MORNING: "morningafter", ARMOR: "generalsrooms", LINE: "campnine"}
SIZE = {KINGS: (182, 150), ROSE: (170, 170), UNDER: (176, 172), WINDOW: (178, 160), MAIDS: (188, 140), MORNING: (180, 166), ARMOR: (184, 142), LINE: (172, 172)}
DOOR = {KINGS: (24, 149), ROSE: (140, 169), UNDER: (88, 171), WINDOW: (26, 159), MAIDS: (20, 139), MORNING: (32, 165), ARMOR: (160, 141), LINE: (146, 171)}
START = {KINGS: (24, 141), ROSE: (140, 161), UNDER: (88, 163), WINDOW: (26, 151), MAIDS: (20, 131), MORNING: (32, 157), ARMOR: (160, 133), LINE: (146, 163)}
DESC = {
    KINGS: "It's a palace hall, and there's marble under the bones. There's a row of skulls down each side, on spikes, and every one of them's wearing a crown that somebody made out of whatever was handy. They're in order. There's a very big chair at the end with nobody's skull next to it.",
    ROSE: "It's a garden with a wall round it, and it's all in flower. There are yews as straight as soldiers, and there's a pool with lilies on, and there isn't a weed in it. It smells so good that your eyes water. There's one rose in the middle of the lawn. It's as tall as a house, and it's turned to look at you.",
    UNDER: "You've climbed down through a bed. It's dark, and it's enormous, and there's a floor like still water with stars in it. There are other beds, a long way up over your head, hanging the wrong way round like bats. There's somebody breathing in here. You breathe out, and it breathes in.",
    WINDOW: "There's a lane, and there's a white fence, and it's all blue with moonlight. Every house that you've seen in this place has been empty. There's one at the end of the lane with a lamp in the window. There's somebody standing at it, and she's waving.",
    MAIDS: "It's a long gallery with a glass wall, and there's the whole of the sea on the other side of it, lit up blue. There are fish going by. There's gold on everything, and there are mirrors, and there are forty dresses on forty stands. There's a door at the end with scratches all down it, at the height of a woman's hands.",
    MORNING: "It's early, and it's gold, and there's dew on the marble. It's the best morning that you've ever seen. The shutters are still closed. Somebody's left a broom against a wall, and there's bread cooling on a sill. There isn't a sound. There's a line of light along the edge of the sky, and it's a good deal too bright.",
    ARMOR: "It's all white marble and blue sky. There's a map of the whole of the Bastions on the floor, in gold, and somebody's drawn a line across it going north and then off the edge. There's a dust sheet on every chair. There's a suit of armor at the end of the room, on a stand. It's the only thing that's been polished.",
    LINE: "There's a dome of air here, with tents in it, and a stove, and a string of little lamps. The black chimneys go up all round it like a forest. There's a table laid for eleven. There's a telephone on a post, and it's ringing. The wire's been cut, about a foot from the box.",
}
CS, SK, FE, KW, SN, CL = "caelora/ground/cs_", "sky/ground/", "feralas/ground/fe_", "tallows/ground/kw_", "southern_needles/materials/", "cold_lands/ground/cl_"
DW, PL, UF, NA, WT, MG, FT, DM, CV, SE, AZ = "deadwind/ground/dw_", "plaguelands/ground/pl_", "underforge/ground/uf_", "mulgore/ground/", "worldtree/ground/", "moonglade/ground/mg_", "frontier_town/", "dire_maul/ground/dm_", "caverns/ground/cv_", "sea/ground/", "azshara/ground/az_"
_bare = dict(edge=[], bits=[])


def build(ring, grid, each):
    """The plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ THE HALL OF BEATEN KINGS
    P[KINGS] = dict(
        seed=1101,
        rooms={"The Way Down": room(rect(12, 124, 36, 142, 2), "marble", edge=[]), "The Long Feast": room(rect(12, 78, 62, 108, 3), "marble", edge=[]), "The Bone Cellar": room(lobes((36, 38, 20, 15)), "bone", edge=[("dw_bone_heap", 4)]), "The Trophy Gallery": room(rect(74, 50, 166, 72, 2), "marble", edge=[]),
        "The First Chair": room(poly((96, 92), (166, 92), (172, 104), (166, 132), (100, 132), (88, 112)), "marble", edge=[("dw_bone_heap", 4)]), "_red": room(rect(108, 100, 154, 124, 2), "red", **_bare)},
        links=[([(24, 132), (24, 144)], 13, "marble"), ([(24, 128), (28, 102)], 13, "marble"), ([(36, 82), (36, 48)], 11, "bone"), ([(56, 90), (68, 76), (80, 64)], 11, "marble"), ([(52, 38), (70, 46), (82, 56)], 9, "bone"), ([(152, 66), (146, 98)], 13, "marble")],
        pools=[], floors={"marble": (CS + "marble_grid", .6), "bone": (PL + "bone_dirt", .74), "red": (PL + "cathedral_runner", .62)}, walls={"wall": (DW + "rock_wall", .36)}, glows=[("red", (255, 190, 120), 3.0, .14)],
        dressing=[*each(13, ("dm_ogre_throne", 130, 108)), *each(7, ("mu_boar_skull_spike", 143, 117)), *each(7, ("dm_column_r", 137, 106)), *each(7, ("dm_ogre_keg", 138, 121)), *each(7, ("dm_ogre_keg", 119, 105)), *each(7, ("dm_column_r", 141, 112)), *each(7, ("mu_boar_skull_spike", 120, 109)), *each(7, ("dm_ogre_keg", 122, 121)), *each(7, ("mu_boar_skull_spike", 117, 118)), *each(5, ("dm_banquet_r", 21, 92)), *each(5, ("dm_ogre_cookpot", 39, 92)), *each(5, ("dm_ogre_cookpot", 20, 100)), *each(5, ("dm_banquet_r", 40, 100)), *each(5, *[("mu_boar_skull_spike", x, y) for x in (84, 100, 116, 132) for y in (56, 71)])], chests=[(18, 104), (26, 30), (160, 128)],
        bosses=[(30, 96, "Grub, Who Counts the Kings"), (130, 112, "Gordok, the First One")], final="Gordok, the First One", bits=[],
    )
    # ============================================================================================ THE LOCKED GARDEN
    P[ROSE] = dict(
        seed=1111,
        rooms={"The Potting Shed": room(rect(128, 140, 152, 158, 2), "earth", edge=[("ip_potting_bench", 3)]), "The Yew Walk": room(rect(126, 58, 152, 126, 3), "moss", edge=[("dh_hedge", 4)]), "The Lily Court": room(lobes((84, 122, 25, 17)), "stone", edge=[("mg_lily_cluster", 3)]), "The Bee Wall": room(rect(16, 92, 42, 134, 2), "moss", edge=[("mg_flower_hedge", 4)]),
        "The Rose Garden": room(lobes((66, 44, 44, 29), (40, 54, 20, 17), (92, 38, 18, 16)), "moss", edge=[("ash_nightbloom_bush", 5), ("mg_flower_hedge", 4), ("mg_flower_hedge", 5)]), "_bed": room(lobes((66, 42, 23, 15)), "petal", **_bare)},
        links=[([(140, 150), (140, 164)], 11, "earth"), ([(140, 146), (140, 118)], 11, "earth"), ([(130, 104), (112, 114), (100, 120)], 11, "stone"), ([(62, 120), (50, 116), (38, 114)], 9, "stone"), ([(28, 98), (30, 78), (42, 62)], 11, "moss"), ([(134, 64), (118, 50), (104, 44)], 13, "moss")],
        pools=[(84, 122, 11, 7, 0)], water=(MG + "lake_moonstone", 1.0, MG + "lake_deep", .9), solid_pools=0.85,
        floors={"earth": (FE + "loam_roots", .85), "moss": (FE + "moss", .95), "stone": (CS + "marble_grid", .72), "petal": (MG + "petal_carpet", 1.0)}, walls={"wall": (FE + "moss_stones", .45)}, glows=[("petal", (255, 170, 190), 4.0, .2), ("moss", (230, 255, 190), 1.6, .06)],
        dressing=[*each(15, ("cv_giant_flower", 66, 42)), *each(5, ("ash_nightbloom_bush", 60, 56)), *each(5, ("ash_nightbloom_bush", 77, 50)), *each(5, ("ash_elune_statue", 80, 45)), *each(5, ("mg_flower_hedge", 72, 40)), *each(5, ("ash_nightbloom_bush", 56, 53)), *each(5, ("ash_elune_statue", 57, 38)), *each(7, ("dh_hedge", 130, 108)), *each(7, ("mg_blossom_tree", 148, 108)), *each(7, ("mg_blossom_tree", 129, 116)), *each(7, ("dh_hedge", 149, 116)), *each(6, ("ash_elune_statue", 72, 110), ("ash_elune_statue", 98, 110))], chests=[(146, 64), (22, 98), (104, 30)],
        bosses=[(139, 112, "Under-Gardener Pellas, Ten Thousand Springs"), (66, 46, "The Rose She Named After Herself")], final="The Rose She Named After Herself", bits=[],
    )
    # ============================================================================================ UNDERNEATH
    P[UNDER] = dict(
        seed=1121,
        rooms={"The Foot of the Bed": room(lobes((88, 154, 12, 9)), "wood", edge=[]), "The Slipper Shore": room(lobes((88, 112, 38, 17)), "night", edge=[]), "The Night-Light": room(lobes((26, 86, 14, 14)), "moon", edge=[]), "The Ones Who Fell Out": room(lobes((150, 86, 15, 14)), "night", edge=[("md_bed_askew", 5)]),
        "Who They Were Talking To": room(lobes((88, 44, 42, 28)), "night", edge=[]), "_ring": room(lobes((88, 44, 27, 18)), "moon", **_bare), "_pit": room(lobes((88, 44, 17, 11)), "black", **_bare)},
        links=[([(88, 154), (88, 166)], 11, "wood"), ([(88, 150), (88, 124)], 11, "wood"), ([(58, 106), (44, 98), (34, 92)], 9, "night"), ([(118, 106), (132, 98), (142, 92)], 9, "night"), ([(88, 98), (88, 68)], 13, "moon"), ([(28, 76), (36, 60), (50, 50)], 9, "moon"), ([(148, 76), (138, 60), (126, 50)], 9, "night")],
        pools=[], floors={"wood": (CS + "library_wood", .5), "night": (SK + "ae_night_floor", .8), "moon": (MG + "lake_moonstone", .7), "black": (DW + "black_glass", .4)}, walls={"wall": (DW + "rock_wall", .16)}, glows=[("moon", (170, 190, 255), 4.0, .24), ("night", (120, 130, 230), 2.0, .1)],
        dressing=[*each(11, ("md_bed_pile", 88, 40)), *each(5, ("mg_moon_crystals", 95, 36)), *each(5, ("md_bed_askew", 93, 53)), *each(5, ("mg_moon_crystals", 74, 41)), *each(5, ("md_bed_askew", 80, 37)), *each(5, ("mg_moon_crystals", 81, 52)), *each(5, ("md_bed_askew", 98, 41)), *each(4, ("md_bed_left", 79, 118)), *each(4, ("mg_dream_motes", 97, 118)), *each(4, ("mg_dream_motes", 78, 126)), *each(4, ("md_bed_left", 98, 126)), *each(5, ("md_bed_left", 64, 118), ("md_bed_askew", 110, 118), ("md_bed_left", 106, 100)), *each(8, ("md_bed_door", 88, 146))], chests=[(20, 92), (158, 92), (120, 34)],
        bosses=[(88, 122, "Aelthir, Who Lay Down First"), (88, 44, "Who They Were Talking To")], final="Who They Were Talking To", bits=[],
    )
    # ============================================================================================ THE HOUSE WITH A LIGHT ON
    P[WINDOW] = dict(
        seed=1131,
        rooms={"The Garden Gate": room(lobes((26, 142, 13, 9)), "grass", edge=[("mg_flower_hedge", 4)]), "The Orchard": room(lobes((60, 106, 26, 17), (76, 98, 15, 12)), "grass", edge=[("mg_blossom_tree", 7), ("mg_silver_birch", 7)]), "The Wash-House": room(lobes((108, 128, 14, 11)), "clover", edge=[("mg_flower_hedge", 4)]), "The Boat Pond": room(lobes((148, 110, 19, 17)), "clover", edge=[("mg_lily_cluster", 3), ("mg_moon_crystals", 4)]),
        "The House With a Light On": room(lobes((136, 42, 34, 25), (112, 38, 16, 14)), "petals", edge=[("mg_blossom_tree", 7), ("mg_flower_hedge", 4)]), "_yard": room(lobes((138, 44, 20, 13)), "stars", **_bare)},
        links=[([(26, 142), (26, 154)], 11, "grass"), ([(28, 138), (38, 126), (48, 116)], 11, "grass"), ([(76, 110), (90, 120), (102, 126)], 9, "grass"), ([(116, 124), (130, 116)], 9, "grass"), ([(84, 94), (104, 92), (122, 78), (130, 60)], 13, "petals"), ([(148, 98), (150, 80), (146, 60)], 9, "clover")],
        pools=[(150, 110, 9, 8, 0)], water=(MG + "lake_moonstone", 1.0, MG + "lake_deep", .9), solid_pools=0.85,
        floors={"grass": (MG + "dream_grass", .8), "clover": (MG + "clover", .8), "petals": (MG + "petal_carpet", .85), "stars": (MG + "star_flowers", .95)}, walls={"wall": (MG + "root_floor", .3)}, glows=[("stars", (200, 215, 255), 4.0, .24), ("petals", (180, 190, 255), 2.0, .12)],
        dressing=[*each(13, ("cs_cottage_round_window", 138, 38)), *each(6, ("mg_white_rabbits", 126, 46)), *each(6, ("mg_flower_hedge", 148, 35)), *each(6, ("mg_blossom_tree", 127, 41)), *each(6, ("mg_white_rabbits", 128, 35)), *each(6, ("mg_blossom_tree", 150, 47)), *each(6, ("mg_blossom_tree", 130, 50)), *each(8, ("mg_blossom_tree", 45, 108)), *each(8, ("mg_silver_birch", 63, 108)), *each(8, ("mg_silver_birch", 44, 116)), *each(8, ("mg_blossom_tree", 64, 116)), *each(4, ("mg_white_rabbits", 78, 106), ("mg_white_rabbits", 118, 80), ("sn_drying_rack", 108, 124)), *each(6, ("ash_elune_statue", 162, 100))], chests=[(100, 132), (138, 120), (104, 32)],
        bosses=[(54, 112, "Bramble, a Very Good Dog"), (138, 42, "The Girl Who Waved")], final="The Girl Who Waved", bits=[],
    )
    # ============================================================================================ THE HANDMAIDENS' GALLERY
    P[MAIDS] = dict(
        seed=1141,
        rooms={"The Sealed Lock": room(rect(8, 114, 32, 132, 2), "marble", edge=[]), "The Mirror Hall": room(rect(8, 66, 52, 98, 3), "marble", edge=[]), "The Queen's Bath": room(lobes((36, 32, 25, 17)), "tile", edge=[("az_giant_clam", 5), ("fe_coral_brazier", 4)]), "The Robing Gallery": room(rect(74, 74, 170, 96, 2), "marble", edge=[]),
        "The Balcony Under the Sea": room(poly((86, 20), (104, 10), (156, 10), (174, 22), (174, 46), (156, 56), (104, 56), (86, 46)), "tile", edge=[]), "_carpet": room(rect(78, 82, 166, 89, 0), "carpet", **_bare), "_sea": room(lobes((130, 32, 27, 16)), "sea", **_bare)},
        links=[([(20, 122), (20, 134)], 13, "marble"), ([(20, 118), (24, 92)], 13, "marble"), ([(32, 70), (34, 46)], 11, "tile"), ([(48, 82), (66, 84), (82, 85)], 13, "marble"), ([(58, 32), (74, 32), (92, 32)], 9, "tile"), ([(130, 78), (130, 50)], 13, "marble")],
        pools=[(36, 32, 11, 7, 0)], water=(FE + "river_shallow", 1.0, FE + "river_deep", 1.0), solid_pools=0.85,
        floors={"marble": (SK + "ae_marble_bronze", .72), "tile": (CS + "blue_silver_paving", .82), "carpet": (CS + "violet_flagstones", .8), "sea": (CS + "star_tiles", .8)}, walls={"wall": (FE + "sea_deep", .5)}, glows=[("sea", (150, 200, 255), 4.0, .24), ("marble", (150, 200, 255), 1.6, .08)],
        dressing=[*each(13, ("dc_throne_door", 130, 30)), *each(7, ("az_noble_statue", 123, 43)), *each(7, ("az_noble_statue", 137, 27)), *each(7, ("fe_coral_brazier", 138, 43)), *each(7, ("dc_sythara_statue", 117, 31)), *each(7, ("az_noble_statue", 140, 32)), *each(7, ("fe_coral_brazier", 121, 41)), *each(7, ("fe_coral_brazier", 139, 38)), *each(7, ("dc_sythara_statue", 15, 84)), *each(7, ("fe_coral_brazier", 33, 84)), *each(7, ("fe_coral_brazier", 14, 92)), *each(7, ("dc_sythara_statue", 34, 92)), *each(7, *[("az_noble_statue", x, 80) for x in (86, 104, 122, 140, 158)]), *each(7, ("dc_sythara_statue", 14, 74), ("dc_sythara_statue", 46, 74))], chests=[(46, 94), (164, 92), (20, 26)],
        bosses=[(24, 88, "Chamber-Guard Veloran, Faithful"), (130, 34, "Azenda, First Lady of the Bath")], final="Azenda, First Lady of the Bath", bits=[],
    )
    # ============================================================================================ THE MORNING AFTER
    P[MORNING] = dict(
        seed=1151,
        rooms={"The Porter's Lodge": room(rect(20, 140, 44, 158, 2), "marble", edge=[]), "The Street of Lamps": room(poly((16, 124), (30, 108), (92, 72), (110, 74), (112, 88), (48, 128), (28, 134)), "marble", edge=[("mg_flower_hedge", 4)]), "The Baker's Yard": room(rect(104, 112, 146, 138, 2), "stone", edge=[("ip_barrel_stack", 3), ("ip_grain_sacks", 3)]), "The Market Steps": room(rect(18, 40, 58, 66, 2), "stone", edge=[("ip_crates", 3)]),
        "The East Gate": room(poly((92, 22), (112, 10), (154, 12), (168, 28), (164, 54), (140, 62), (108, 56), (92, 42)), "gold", edge=[("ash_nightbloom_bush", 5), ("mg_flower_hedge", 5)]), "_sun": room(lobes((132, 34, 22, 14)), "sun", **_bare)},
        links=[([(32, 150), (32, 160)], 13, "marble"), ([(32, 146), (34, 128)], 13, "marble"), ([(92, 86), (108, 102), (118, 116)], 9, "stone"), ([(44, 104), (42, 84), (40, 62)], 9, "stone"), ([(104, 76), (116, 64), (124, 50)], 13, "gold"), ([(54, 50), (74, 44), (98, 36)], 9, "stone")],
        pools=[], floors={"marble": (SK + "sk_white_stone", .92), "stone": (SK + "sk_gold_sandstone", .86), "gold": (SK + "ae_marble_bronze", .95), "sun": (SK + "ae_gold_floor", .95)}, walls={"wall": (SK + "sk_gold_sandstone", .6)}, glows=[("sun", (255, 220, 150), 6.0, .3), ("gold", (255, 225, 170), 3.0, .14), ("marble", (255, 230, 190), 1.6, .08)],
        dressing=[*each(16, ("ae_great_ring_gate", 132, 32)), *each(7, ("dm_planter_w", 143, 43)), *each(7, ("dm_lamp_w", 125, 45)), *each(7, ("dm_column_w", 122, 33)), *each(7, ("dm_planter_w", 123, 28)), *each(7, ("dm_planter_w", 123, 41)), *each(7, ("dm_column_w", 141, 45)), *each(7, ("dm_lamp_w", 140, 30)), *each(7, ("dm_column_w", 144, 34)), *each(6, ("dm_lamp_w", 27, 118)), *each(6, ("dm_planter_w", 45, 118)), *each(6, ("dm_planter_w", 26, 126)), *each(6, ("dm_lamp_w", 46, 126)), *each(5, *[("ae_orb_lantern", x, y) for x, y in ((40, 114), (56, 106), (72, 98), (88, 88), (60, 122), (80, 110))]), *each(5, ("ip_statue", 112, 118), ("cs_tiered_fountain", 38, 52))], chests=[(140, 118), (24, 46), (160, 48)],
        bosses=[(36, 122, "Old Corvaren, Putting Out the Lamps"), (132, 36, "The Morning That Came")], final="The Morning That Came", bits=[],
    )
    # ============================================================================================ THE GENERAL'S ROOMS
    P[ARMOR] = dict(
        seed=1161,
        rooms={"The Anteroom": room(rect(148, 114, 172, 134, 2), "marble", edge=[]), "The Map Floor": room(rect(104, 72, 174, 106, 4), "marble", edge=[("ae_guard_statue", 6)]), "_map": room(rect(118, 80, 160, 98, 2), "gold", **_bare), "The Private Library": room(rect(116, 14, 172, 40, 2), "wood", edge=[("ip_bookcase", 5)]), "The Terrace": room(lobes((36, 102, 26, 19)), "sky", edge=[("ae_engine_pylon", 6)]),
        "The Armory": room(poly((14, 26), (32, 12), (78, 12), (94, 28), (90, 56), (70, 66), (32, 64), (14, 50)), "marble", edge=[("ae_magister_statue", 7)]), "_dais": room(lobes((54, 36, 22, 15)), "bronze", **_bare)},
        links=[([(160, 124), (160, 136)], 13, "marble"), ([(160, 118), (156, 100)], 13, "marble"), ([(142, 76), (142, 34)], 11, "marble"), ([(110, 92), (84, 98), (58, 100)], 13, "marble"), ([(38, 88), (44, 72), (48, 58)], 13, "marble"), ([(120, 26), (104, 30), (88, 36)], 9, "marble")],
        pools=[], floors={"marble": (SK + "sk_white_stone", .9), "gold": (SK + "ae_gold_floor", .8), "wood": (CS + "library_wood", .74), "sky": (SK + "sk_cloud_solid", .82), "bronze": (SK + "ae_marble_bronze", .88)}, walls={"wall": (SK + "ab_wall_white_gold", .5)}, glows=[("bronze", (190, 215, 255), 4.0, .2), ("sky", (210, 230, 255), 2.4, .1)],
        dressing=[*each(12, ("ae_golden_throne", 54, 34)), *each(7, ("ae_engine_pylon", 58, 48)), *each(7, ("ae_guard_statue", 44, 45)), *each(7, ("ae_engine_pylon", 64, 37)), *each(7, ("ae_guard_statue", 43, 36)), *each(7, ("ae_guard_statue", 63, 31)), *each(7, ("ae_magister_statue", 63, 45)), *each(7, ("ae_guard_statue", 143, 92)), *each(7, ("ae_lens_bench", 161, 92)), *each(7, ("ae_lens_bench", 142, 100)), *each(7, ("ae_guard_statue", 162, 100)), *each(7, ("ab_sky_window", 122, 76), ("ab_sky_window", 158, 76)), *each(6, ("ae_great_telescope", 26, 94), ("ip_map_table", 142, 28))], chests=[(168, 20), (20, 108), (86, 50)],
        bosses=[(152, 96, "Colonel-Adjutant Iven Marr"), (54, 38, "The Armor She Left Standing")], final="The Armor She Left Standing", bits=[],
    )
    # ============================================================================================ SURVEY CAMP NINE
    P[LINE] = dict(
        seed=1171,
        rooms={"The Air Lock": room(lobes((146, 152, 12, 10)), "sand", edge=[]), "The Bell Tents": room(lobes((128, 108, 30, 21)), "sand", edge=[("ip_crates", 3), ("ip_barrel_stack", 3)]), "The Sample Racks": room(lobes((56, 132, 21, 15)), "sand", edge=[("ab_ore_vent", 4), ("ip_crates", 3)]), "The Whale-Fall": room(poly((14, 58), (26, 42), (44, 44), (50, 84), (40, 98), (22, 92)), "bone", edge=[]),
        "The Line Room": room(lobes((112, 38, 36, 24), (90, 46, 14, 12)), "rock", edge=[("ab_vent_rock", 6), ("ab_glow_fan", 5)]), "_deep": room(lobes((114, 38, 20, 14)), "deep", **_bare)},
        links=[([(146, 152), (146, 166)], 11, "sand"), ([(142, 148), (134, 124)], 11, "sand"), ([(102, 118), (86, 126), (74, 130)], 11, "sand"), ([(44, 122), (36, 108), (34, 94)], 9, "sand"), ([(44, 62), (62, 52), (82, 48)], 11, "rock"), ([(124, 92), (120, 74), (116, 58)], 11, "rock")],
        pools=[], floors={"sand": (CS + "gold_sand", .5), "bone": (PL + "bone_dirt", .72), "rock": (DW + "black_rock", .8), "deep": (FE + "sea_deep", .85)}, walls={"wall": (FE + "sea_deep", .34)}, glows=[("deep", (120, 220, 255), 4.0, .24), ("sand", (255, 210, 150), 2.0, .1)],
        dressing=[*each(15, ("ab_black_smoker", 114, 36)), *each(6, ("ab_vent_cluster", 109, 48)), *each(6, ("ab_tube_worms", 106, 34)), *each(6, ("ab_vent_cluster", 126, 39)), *each(6, ("ab_glow_anemones", 122, 49)), *each(6, ("ab_tube_worms", 124, 35)), *each(6, ("ab_tube_worms", 127, 46)), *each(6, ("ab_glow_anemones", 101, 46)), *each(6, ("ab_vent_cluster", 101, 37)), *each(6, ("kf_air_pump", 124, 113)), *each(6, ("sn_cook_fire", 142, 113)), *each(6, ("sn_cook_fire", 123, 121)), *each(6, ("kf_air_pump", 143, 121)), *each(7, ("sn_hide_tent", 112, 100), ("sn_hide_tent", 146, 100), ("sn_hide_tent", 136, 122)), *each(8, ("pl_giant_ribs_a", 32, 60), ("pl_giant_ribs_b", 32, 76), ("pl_giant_ribs_c", 32, 90))], chests=[(150, 114), (46, 138), (138, 30)],
        bosses=[(133, 117, "Leota, Who Kept the Stove Lit"), (114, 40, "The Voice on the Line")], final="The Voice on the Line", bits=[],
    )
    return P


T0A, T0B, T0C = "King for a Week", "Mastiff That Remembers Him", "Drummer for the New One"
T1A, T1B, T1C = "Yew Clipped Like a Guardsman", "Bee as Big as a Cat", "Climbing Rose"
T2A, T2B, T2C = "Sleeper Who Went All the Way Down", "Hound That Lies on Your Feet", "Thought You Had at Three O'Clock"
T3A, T3B, T3C = "Moonbeam Looking for Somebody", "White Stag of the Lane", "Owl With a Question"
T4A, T4B, T4C = "Handmaiden, Still in Her Pearls", "Dress With Nobody in It", "Pearl-Eyed Myrmidon"
T5A, T5B, T5C = "Dog in the Road, Barking East", "Neighbor in a Dressing Gown", "First Light Down the Street"
T6A, T6B, T6C = "Officer of the Empty Post", "Dust-Sheet Sentinel", "Lancer Who Didn't Go North"
T7A, T7B, T7C = "Surveyor, Still in His Boots", "Something That Learned the Tune", "Heat-Drunk Crab"
TRASH = {
    KINGS: [(24, 132, (T0A, T0B, T0A, T0C)), (50, 88, (T0B, T0A, T0C, T0B)), (36, 40, (T0C, T0A, T0B, T0A)), (92, 62, (T0B, T0B, T0A, T0C)), (124, 62, (T0A, T0C, T0B, T0C)), (156, 66, (T0C, T0B, T0C, T0A)), (110, 122, (T0A, T0B, T0C, T0A, T0B))],
    ROSE: [(140, 150, (T1A, T1B, T1A, T1C)), (140, 86, (T1B, T1A, T1C, T1B)), (100, 130, (T1C, T1A, T1B, T1A)), (28, 112, (T1B, T1B, T1A, T1C)), (34, 78, (T1A, T1C, T1B, T1C)), (116, 52, (T1C, T1B, T1C, T1A)), (44, 56, (T1A, T1B, T1C, T1A, T1B))],
    UNDER: [(88, 152, (T2A, T2B, T2A, T2C)), (66, 108, (T2B, T2A, T2C, T2B)), (28, 84, (T2C, T2A, T2B, T2A)), (150, 82, (T2B, T2B, T2A, T2C)), (112, 106, (T2A, T2C, T2B, T2C)), (88, 82, (T2C, T2B, T2C, T2A)), (56, 40, (T2A, T2B, T2C, T2A, T2B))],
    WINDOW: [(26, 142, (T3A, T3B, T3A, T3C)), (72, 102, (T3B, T3A, T3C, T3B)), (112, 124, (T3C, T3A, T3B, T3A)), (135, 110, (T3B, T3B, T3A, T3C)), (98, 94, (T3A, T3C, T3B, T3C)), (149, 82, (T3C, T3B, T3C, T3A)), (112, 36, (T3A, T3B, T3C, T3A, T3B))],
    MAIDS: [(20, 122, (T4A, T4B, T4A, T4C)), (40, 74, (T4B, T4A, T4C, T4B)), (36, 46, (T4C, T4A, T4B, T4A)), (100, 86, (T4B, T4B, T4A, T4C)), (152, 86, (T4A, T4C, T4B, T4C)), (130, 66, (T4C, T4B, T4C, T4A)), (108, 28, (T4A, T4B, T4C, T4A, T4B))],
    MORNING: [(32, 148, (T5A, T5B, T5A, T5C)), (66, 106, (T5B, T5A, T5C, T5B)), (126, 126, (T5C, T5A, T5B, T5A)), (34, 56, (T5B, T5B, T5A, T5C)), (96, 82, (T5A, T5C, T5B, T5C)), (112, 66, (T5C, T5B, T5C, T5A)), (110, 32, (T5A, T5B, T5C, T5A, T5B))],
    ARMOR: [(160, 122, (T6A, T6B, T6A, T6C)), (124, 86, (T6B, T6A, T6C, T6B)), (142, 28, (T6C, T6A, T6B, T6A)), (142, 56, (T6B, T6B, T6A, T6C)), (82, 98, (T6A, T6C, T6B, T6C)), (34, 98, (T6C, T6B, T6C, T6A)), (74, 48, (T6A, T6B, T6C, T6A, T6B))],
    LINE: [(146, 152, (T7A, T7B, T7A, T7C)), (116, 110, (T7B, T7A, T7C, T7B)), (56, 130, (T7C, T7A, T7B, T7A)), (34, 82, (T7B, T7B, T7A, T7C)), (42, 112, (T7A, T7C, T7B, T7C)), (66, 52, (T7C, T7B, T7C, T7A)), (120, 72, (T7A, T7B, T7C, T7A, T7B))],
}
SHADES = {KINGS: 0.12, ROSE: 0.06, UNDER: 0.2, WINDOW: 0.02, MAIDS: 0.06, MORNING: 0, ARMOR: 0.02, LINE: 0.14}
