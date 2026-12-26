"""
Hand-built: the ninth mythic wings (docs/mythic_design.md, 25 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.
Places, every one of them, and none of them the shape of a thing.

THE LOW-TIDE STAIR (170x176), Sunken Grotto of the Deep. Wide steps going down under the shrine, one below the other, which only come out of the water at the lowest tide of the year.
    The Weed Step    The Old Quay (1 the Tide-Caller)    The Pilgrims' Pool    The Blind Arcade    The Face in the Rock (2 the one it was all facing)
THE GRANARY OF VEYL (168x150), The Hanging Deep. Where the four hundred went when the ground began to tilt. It's all the one great barn, and it's got four bays to it.
    The Barred Door    The Threshing Floor (1 the Alderman)    The Sack Store    The Seed Room    The Great Bin (2 the four hundred)
THE EMPTY CHAIR (168x160), The Lamplit House. The back stair, the kitchens, and the small dining room where there's one place too many.
    The Back Stair    The Great Kitchen (1 the Cook)    The Cold Larder    The Linen Room    The Small Dining Room (2 the guest)
THE BOTTOM OF THE DIG (166x172), The Broodspiral. Where the spiral had been going all this time.
    The Last Turn    The Spoil Heaps    The Sappers' Hollow    The Cleared Ground (1 the one that got there)    The Black Door (2 what's behind it)
THE ASKING ROOM (156x164), Shadowpine Altar. The room under the altar where the Circle sat down and wrote out what it wanted.
    The Robing Stair    The Hall of Thirteen Seats (1 the Clerk)    The Kennel    The Well of the Moon (2 what they'd asked for)
THE VOLUNTEERS' WARD (172x160), Plague Depths. They'd put up a notice, and people had come.
    The Front Desk    The Long Ward (1 the Matron)    The Day Room    The Dispensary    Bed Forty (2 the last of them)
THE KINGS' ROW (178x132), Vorgrun Hall: The Upper Hall. The barrow behind the throne: one long hall with a king in every bay, and one who'd rather that you didn't look.
    The Barrow Mouth    The Shield Wall (1 the Shield-Maid)    The Kings' Seats    The Singers' Bench    The Last Chair (2 Halvard)
THE ROOM IT GOT RIGHT (150x164), The Deep Bloom. One room, where there isn't a thing out of place.
    The Spore Lock    The Stacks That Go Nowhere (1 the Under-Librarian)    The Cloakroom    The Study Carrels    The Reading Room (2 the reader)
"""
from tools.cave_kit import lobes, poly, rect, room

STAIR = "Sunken Grotto of the Deep: The Low-Tide Stair"
GRANARY = "The Hanging Deep: The Granary of Veyl"
KITCHEN = "The Lamplit House: The Empty Chair"
DIG = "The Broodspiral: The Bottom of the Dig"
ASKING = "Shadowpine Altar: The Asking Room"
WARD = "Plague Depths: The Volunteers' Ward"
BARROW = "Vorgrun Hall: The Kings' Row"
READER = "The Deep Bloom: The Room It Got Right"
FLOORS = (STAIR, GRANARY, KITCHEN, DIG, ASKING, WARD, BARROW, READER)
OUTSIDE = {
    "Sunken Grotto of the Deep": ("Sunken Grotto of the Deep", (76, 30), (76, 35)),
    "The Hanging Deep": ("The Hanging Deep", (68, 134), (68, 139)),
    "The Lamplit House": ("The Lamplit House", (79, 48), (79, 53)),
    "The Broodspiral": ("The Broodspiral", (133, 63), (133, 68)),
    "Shadowpine Altar": ("Shadowpine Altar", (117, 23), (117, 28)),
    "Plague Depths": ("Plague Depths", (131, 33), (131, 38)),
    "Vorgrun Hall: The Upper Hall": ("Vorgrun Hall: The Upper Hall", (95, 6), (95, 11)),
    "The Deep Bloom": ("The Deep Bloom", (78, 45), (78, 50)),
}
SLUG = {STAIR: "lowtide", GRANARY: "granary", KITCHEN: "emptychair", DIG: "bottomdig", ASKING: "askingroom", WARD: "volunteers", BARROW: "kingsrow", READER: "roomright"}
SIZE = {STAIR: (170, 176), GRANARY: (168, 150), KITCHEN: (168, 160), DIG: (166, 172), ASKING: (156, 164), WARD: (172, 160), BARROW: (178, 132), READER: (150, 164)}
DOOR = {STAIR: (24, 175), GRANARY: (150, 149), KITCHEN: (34, 159), DIG: (82, 171), ASKING: (78, 163), WARD: (30, 159), BARROW: (166, 131), READER: (75, 163)}
START = {STAIR: (24, 167), GRANARY: (150, 141), KITCHEN: (34, 151), DIG: (82, 163), ASKING: (78, 155), WARD: (30, 151), BARROW: (166, 123), READER: (75, 155)}
DESC = {
    STAIR: "The water's gone out, and it's gone out a good deal further than it ought to. There are steps going down where it was, cut very square, with weed hanging off them. Something's breathing down there, in time with the tide.",
    GRANARY: "It's a granary, and it's lying at a slant, and the corn's all run down to one end of it. There's a door at the top with nine bars across it. They're all on the inside. There are shoes on the floor, hundreds of them, set out neatly in pairs.",
    KITCHEN: "It's the part of the house that the guests never saw. The fires are lit, and there's soup on, and there's a bell on the wall that keeps ringing for the small dining room. The table in there's laid for nine. There were only ever eight of them.",
    DIG: "The comb stops. It's bare rock from here, and it's been chewed very carefully, the way that you'd clear the earth off something you didn't want to scratch. There's a wall at the end, and it's black, and it's as flat as glass. They've brushed it clean.",
    ASKING: "It's a small stone hall with thirteen seats in it, and there are claw marks on twelve. There's a table, and there's a pen, and there's a sheet of vellum with a very short sentence written on it. It's been signed. The moon's shining in from somewhere, and you're a hundred feet underground.",
    WARD: "It's a hospital ward, and it's very clean. There are twenty beds down each side, and they've all been made. There's a jug on every table, and there's a card on the end of every bed with a line going up, and up, and then not anywhere. There's somebody in the last one.",
    BARROW: "It's a barrow behind the throne, and it's built for giants. The kings are all here, sitting up in their chairs, each one with his sword across his knees. There's ice down their beards. The last chair in the row's been turned to face the wall.",
    READER: "You'd got used to it being wrong. The shelves in here are the right height, and the chairs have got four legs, and there's a lamp, and it's lit. It's a reading room, and it's perfect. There's somebody sitting at the table with her back to you.",
}
CS, SK, FE, KW, SN, CL = "caelora/ground/cs_", "sky/ground/", "feralas/ground/fe_", "tallows/ground/kw_", "southern_needles/materials/", "cold_lands/ground/cl_"
DW, PL, UF, NA, WT, MG, FT, DM = "deadwind/ground/dw_", "plaguelands/ground/pl_", "underforge/ground/uf_", "mulgore/ground/", "worldtree/ground/", "moonglade/ground/mg_", "frontier_town/", "dire_maul/ground/dm_"
_bare = dict(edge=[], bits=[])


def build(ring, grid, each):
    """The plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ THE LOW-TIDE STAIR
    P[STAIR] = dict(
        seed=901,
        rooms={"The Weed Step": room(lobes((24, 158, 13, 9)), "wet", edge=[]), "The Old Quay": room(poly((14, 146), (30, 124), (84, 112), (112, 114), (118, 128), (84, 136), (52, 150)), "stone", edge=[("fe_coral_totem", 4)]), "The Pilgrims' Pool": room(lobes((140, 108, 18, 14)), "stone", edge=[("fe_clam_basin", 3)]), "The Blind Arcade": room(poly((22, 94), (32, 72), (100, 66), (120, 74), (118, 90), (66, 96), (36, 106)), "stone", edge=[]),
        "The Face in the Rock": room(poly((82, 48), (92, 26), (120, 14), (152, 22), (160, 46), (146, 64), (108, 60)), "stone", edge=[("fe_coral_brazier", 4)]), "_deep": room(lobes((126, 42, 21, 14)), "deep", **_bare)},
        links=[([(24, 158), (24, 170)], 13, "wet"), ([(28, 154), (40, 142)], 13, "wet"), ([(106, 122), (124, 114)], 11, "wet"), ([(128, 100), (112, 88)], 11, "wet"), ([(60, 124), (54, 98)], 9, "wet"), ([(148, 98), (150, 78), (142, 56)], 9, "wet"), ([(66, 74), (78, 58), (94, 48)], 9, "stone")],
        pools=[(144, 110, 7, 6, 0)], water=(FE + "river_shallow", .8, FE + "river_deep", .8), solid_pools=0.8,
        floors={"wet": (FE + "river_gravel", .7), "stone": (CS + "marble_grid", .44), "deep": (FE + "sea_deep", .7)}, walls={"wall": (FE + "sea_deep", .26)}, glows=[("deep", (120, 210, 220), 4.0, .2)],
        dressing=[*each(11, ("ash_elf_statue_head", 128, 40)), *each(6, ("dc_sythara_statue", 115, 49)), *each(6, ("dc_sythara_statue", 121, 38)), *each(6, ("az_giant_clam", 139, 48)), *each(6, ("fe_coral_brazier", 120, 55)), *each(6, ("dc_sythara_statue", 137, 38)), *each(6, ("fe_coral_brazier", 116, 42)), *each(4, ("fe_coral_totem", 31, 134)), *each(4, ("stv_anchor", 49, 134)), *each(4, ("stv_anchor", 30, 142)), *each(4, ("fe_coral_totem", 50, 142)), *each(5, *[("sm_stone_column", x, y) for x, y in ((40, 82), (54, 78), (68, 76), (82, 74), (96, 73), (108, 75))]), *each(4, ("stv_anchor", 78, 118), ("stv_rowboat", 98, 130), ("fe_coral_totem", 150, 34))], chests=[(20, 142), (150, 114), (152, 50)],
        bosses=[(40, 138, "Sesska, Who Reads the Tide"), (128, 44, "What the Shrine Was Facing")], final="What the Shrine Was Facing", bits=[],
    )
    # ============================================================================================ THE GRANARY OF VEYL
    P[GRANARY] = dict(
        seed=911,
        rooms={"The Barred Door": room(rect(140, 124, 160, 140, 2), "wood", edge=[]), "The Threshing Floor": room(rect(124, 92, 158, 122, 2), "wood", edge=[("ip_grain_sacks", 4)]), "The Seed Room": room(rect(84, 18, 120, 46, 2), "stone", edge=[("ip_crates_sacks", 3)]), "The Sack Store": room(rect(84, 104, 120, 134, 2), "wood", edge=[("ip_grain_sacks", 3), ("ip_crates_sacks", 3)]),
        "The Nave of the Barn": room(rect(60, 56, 136, 90, 1), "wood", edge=[]), "The Great Bin": room(poly((10, 30), (46, 26), (62, 44), (62, 100), (46, 118), (10, 112)), "straw", edge=[("ip_grain_sacks", 4)]), "_corn": room(lobes((32, 70, 17, 30)), "corn", **_bare)},
        links=[([(150, 132), (150, 144)], 13, "wood"), ([(150, 130), (148, 116)], 13, "wood"), ([(132, 98), (124, 84)], 13, "wood"), ([(102, 42), (102, 62)], 11, "wood"), ([(102, 108), (102, 84)], 11, "wood")],
        pools=[], floors={"wood": (CS + "platform_planks", .56), "stone": (CS + "marble_grid", .46), "straw": (CS + "roost_straw", .62), "corn": (CS + "gold_sand", .7)}, walls={"wall": (SK + "sk_storm_rock", .3)}, glows=[("corn", (255, 220, 150), 2.4, .1)],
        dressing=[*each(12, ("gz_shaft_winch", 34, 56)), *each(4, ("cs_crystal_lantern", 23, 66)), *each(4, ("ip_grain_sacks", 42, 52)), *each(4, ("ip_grain_sacks", 23, 55)), *each(4, ("ip_grain_sacks", 27, 70)), *each(4, ("ip_barrel_stack", 21, 60)), *each(4, ("ip_barrel_stack", 46, 57)), *each(4, ("cs_crystal_lantern", 42, 71)), *each(4, ("ip_barrel_stack", 43, 67)), *each(5, ("bs_ships_bell", 137, 108)), *each(5, ("ip_grain_sacks", 155, 108)), *each(5, ("ip_grain_sacks", 136, 116)), *each(5, ("bs_ships_bell", 156, 116)), *each(5, *[("sm_stone_column", x, y) for x in (76, 92, 108, 124) for y in (62, 84)]), *each(4, ("ip_barrel_stack", 154, 98), ("ip_crates", 90, 128), ("ip_desk", 90, 26), ("ip_crates_sacks", 112, 128))], chests=[(114, 110), (114, 40), (18, 104)],
        bosses=[(146, 112, "Alderman Pell, Who Barred the Door"), (34, 60, "The Four Hundred")], final="The Four Hundred", bits=[],
    )
    # ============================================================================================ THE EMPTY CHAIR
    P[KITCHEN] = dict(
        seed=921,
        rooms={"The Back Stair": room(rect(22, 136, 46, 152, 2), "stone", edge=[]), "The Great Kitchen": room(rect(16, 88, 70, 116, 3), "tile", edge=[("ip_barrel_stack", 4)]), "The Cold Larder": room(rect(98, 110, 130, 136, 2), "stone", edge=[("ip_crates", 3), ("ip_barrel_stack", 3)]), "The Linen Room": room(rect(18, 38, 46, 64, 2), "wood", edge=[("ip_wardrobe", 3)]),
        "The Small Dining Room": room(rect(86, 28, 146, 72, 4), "wood", edge=[("ip_candelabra", 4)]), "_rug": room(rect(98, 38, 134, 62, 2), "rug", **_bare)},
        links=[([(34, 144), (34, 154)], 13, "stone"), ([(34, 142), (36, 110)], 11, "stone"), ([(64, 106), (84, 116), (102, 122)], 9, "stone"), ([(32, 92), (32, 60)], 9, "wood"), ([(42, 50), (64, 48), (90, 50)], 9, "wood"), ([(114, 114), (116, 92), (116, 68)], 13, "wood")],
        pools=[], floors={"stone": (DW + "black_rock", 1.05), "tile": (CS + "glazed_tiles", .5), "wood": (CS + "library_wood", .52), "rug": (PL + "cathedral_runner", .56)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("rug", (255, 210, 150), 3.0, .14), ("tile", (255, 190, 120), 2.0, .1)],
        dressing=[*each(9, ("cv_court_throne", 116, 44)), *each(4, ("ip_chair", 106, 41)), *each(4, ("ip_chair", 105, 55)), *each(4, ("ip_statue", 127, 55)), *each(4, ("ip_candelabra", 110, 57)), *each(4, ("ip_chair", 130, 45)), *each(4, ("ip_candelabra", 123, 42)), *each(4, ("ip_candelabra", 123, 58)), *each(4, ("ip_statue", 106, 48)), *each(5, ("ip_orcish_hearth", 27, 100)), *each(5, ("ip_barrel_stack", 45, 100)), *each(5, ("ip_barrel_stack", 26, 108)), *each(5, ("ip_orcish_hearth", 46, 108)), *each(4, ("ip_map_table", 40, 100), ("ip_map_table", 56, 100), ("ip_drawers", 24, 94), ("ip_wardrobe", 24, 44), ("ip_wardrobe", 34, 44)), *each(3, ("ip_chair", 100, 44), ("ip_chair", 100, 56), ("ip_chair", 132, 44), ("ip_chair", 132, 56), ("ip_chair", 108, 36), ("ip_chair", 124, 36), ("ip_chair", 108, 64), ("ip_chair", 124, 64))], chests=[(22, 110), (124, 130), (140, 34)],
        bosses=[(36, 104, "Mistress Aluneth, Dinner for Nine"), (116, 48, "The Guest in the Ninth Chair")], final="The Guest in the Ninth Chair", bits=[],
    )
    # ============================================================================================ THE BOTTOM OF THE DIG
    P[DIG] = dict(
        seed=931,
        rooms={"The Last Turn": room(lobes((82, 154, 11, 9)), "resin", edge=[]), "The Spoil Heaps": room(lobes((36, 124, 18, 14), (48, 114, 11, 9)), "rock", edge=[("sn_stone_pile", 3)]), "The Sappers' Hollow": room(lobes((130, 120, 17, 14)), "resin", edge=[("sf_egg_cluster", 4)]), "The Cleared Ground": room(poly((54, 78), (112, 78), (122, 92), (110, 106), (58, 106), (46, 92)), "rock", edge=[]),
        "The Black Door": room(poly((40, 26), (62, 14), (104, 14), (126, 26), (120, 52), (46, 52)), "rock", edge=[]), "_glass": room(rect(54, 16, 112, 30, 2), "glass", **_bare)},
        links=[([(82, 154), (82, 166)], 13, "resin"), ([(78, 150), (62, 134), (48, 124)], 11, "resin"), ([(86, 150), (104, 134), (120, 124)], 11, "resin"), ([(42, 114), (50, 100), (60, 96)], 11, "rock"), ([(126, 110), (118, 100), (106, 96)], 11, "rock"), ([(83, 82), (83, 46)], 13, "rock")],
        pools=[], floors={"resin": (CS + "gold_sand", .52), "rock": (DW + "black_rock", .85), "glass": (DW + "black_glass", .5)}, walls={"wall": (DW + "rock_wall", .26)}, glows=[("glass", (170, 130, 255), 4.0, .2)],
        dressing=[*each(13, ("si_shut_gate", 83, 26)), *each(5, ("resin_pillar", 74, 36)), *each(5, ("sn_split_stone", 76, 40)), *each(5, ("sn_split_stone", 92, 34)), *each(5, ("resin_pillar", 94, 25)), *each(5, ("sf_egg_cluster", 92, 38)), *each(5, ("sf_egg_cluster", 97, 29)), *each(5, ("sn_split_stone", 75, 22)), *each(5, ("resin_pillar", 74, 88)), *each(5, ("sn_stone_pile", 92, 88)), *each(5, ("sn_stone_pile", 73, 96)), *each(5, ("resin_pillar", 93, 96)), *each(4, ("sn_stone_pile", 58, 84), ("sn_stone_pile", 108, 84), ("sn_stone_pile", 28, 130), ("sf_egg_cluster", 138, 126)), *each(5, ("sn_split_stone", 46, 44), ("sn_split_stone", 120, 44))], chests=[(26, 122), (142, 114), (52, 42)],
        bosses=[(83, 92, "The Digger That Got There"), (83, 30, "What Knocked From the Other Side")], final="What Knocked From the Other Side", bits=[],
    )
    # ============================================================================================ THE ASKING ROOM
    P[ASKING] = dict(
        seed=941,
        rooms={"The Robing Stair": room(rect(66, 140, 90, 156, 2), "stone", edge=[]), "The Hall of Thirteen Seats": room(lobes((78, 104, 30, 21)), "stone", edge=[]), "The Kennel": room(rect(16, 58, 42, 92, 2), "dirt", edge=[("fe_bone_pile", 3)]), "The Witness Box": room(rect(116, 62, 140, 88, 2), "wood", edge=[]),
        "The Well of the Moon": room(lobes((78, 38, 34, 25)), "stone", edge=[]), "_moon": room(lobes((78, 38, 18, 14)), "moon", **_bare)},
        links=[([(78, 148), (78, 158)], 13, "stone"), ([(78, 146), (78, 118)], 11, "stone"), ([(62, 92), (48, 84), (36, 82)], 9, "stone"), ([(94, 92), (108, 84), (122, 80)], 9, "stone"), ([(30, 62), (36, 46), (50, 40)], 9, "dirt"), ([(128, 66), (120, 50), (106, 42)], 9, "wood"), ([(78, 90), (78, 54)], 13, "stone")],
        pools=[], floors={"stone": (CS + "marble_grid", .4), "dirt": (PL + "sorrow_gravel", .55), "wood": (CS + "library_wood", .44), "moon": (MG + "lake_moonstone", .95)}, walls={"wall": (DW + "rock_wall", .24)}, glows=[("moon", (200, 220, 255), 5.0, .3)],
        dressing=[*each(11, ("moonwell_altar", 78, 34)), *each(6, ("bbc_candelabra", 86, 46)), *each(6, ("mg_moonstone", 87, 33)), *each(6, ("ash_elune_statue", 70, 49)), *each(6, ("ash_elune_statue", 89, 35)), *each(6, ("mg_moonstone", 64, 35)), *each(6, ("bbc_candelabra", 67, 45)), *each(6, ("bbc_candelabra", 71, 33)), *each(4, ("ip_chair", 69, 118)), *each(4, ("bbc_candelabra", 87, 118)), *each(4, ("bbc_candelabra", 68, 126)), *each(4, ("ip_chair", 88, 126)), *each(3, *[("ip_chair", x, y) for x, y in ((56, 98), (56, 110), (64, 118), (92, 118), (100, 110), (100, 98), (92, 90), (64, 90))]), *each(4, ("ip_desk", 78, 96), ("ip_desk", 128, 70), ("ab_chain_coil", 24, 64), ("ab_chain_coil", 34, 78), ("bbc_candelabra", 52, 24), ("bbc_candelabra", 104, 24))], chests=[(22, 86), (134, 82), (104, 54)],
        bosses=[(78, 122, "The Clerk of the Thirteenth Seat"), (78, 38, "What the Circle Asked For")], final="What the Circle Asked For", bits=[],
    )
    # ============================================================================================ THE VOLUNTEERS' WARD
    P[WARD] = dict(
        seed=951,
        rooms={"The Front Desk": room(rect(18, 134, 44, 152, 2), "tile", edge=[]), "The Long Ward": room(rect(20, 92, 128, 116, 2), "tile", edge=[]), "The Day Room": room(rect(18, 40, 50, 66, 2), "wood", edge=[("ip_chair", 3)]), "The Dispensary": room(rect(138, 62, 162, 90, 2), "tile", edge=[("ip_drawers", 3)]),
        "Bed Forty": room(poly((74, 18), (118, 18), (130, 30), (126, 60), (72, 62), (64, 32)), "tile", edge=[]), "_drain": room(lobes((98, 40, 17, 12)), "sick", **_bare)},
        links=[([(30, 142), (30, 154)], 13, "tile"), ([(30, 140), (32, 110)], 11, "tile"), ([(34, 96), (34, 60)], 9, "wood"), ([(122, 104), (138, 96), (148, 84)], 9, "tile"), ([(46, 52), (58, 46), (72, 44)], 9, "wood"), ([(98, 96), (98, 56)], 13, "tile"), ([(150, 66), (142, 50), (122, 42)], 9, "tile")],
        pools=[], floors={"tile": (CS + "marble_grid", .5), "wood": (CS + "library_wood", .46), "sick": (PL + "sorrow_gravel", .7)}, walls={"wall": (DW + "rock_wall", .32)}, glows=[("sick", (170, 230, 120), 3.0, .16)],
        dressing=[*each(9, ("md_bed_pile", 98, 34)), *each(5, ("cv_red_statue", 87, 36)), *each(5, ("md_bed_left", 108, 45)), *each(5, ("cv_red_statue", 87, 30)), *each(5, ("cv_red_statue", 102, 46)), *each(5, ("ip_drawers", 112, 38)), *each(5, ("md_bed_left", 91, 46)), *each(4, ("md_bed_left", 27, 100)), *each(4, ("ip_drawers", 45, 100)), *each(4, ("ip_drawers", 26, 108)), *each(4, ("md_bed_left", 46, 108)), *each(4, *[("md_bed_left", x, 96) for x in (46, 58, 70, 82, 112)], *[("md_bed_left", x, 113) for x in (46, 58, 70, 82, 94, 106)]), *each(4, ("ip_desk", 24, 138), ("ip_wardrobe", 144, 66), ("md_bed_left", 98, 24), ("ip_drawers", 76, 26), ("ip_drawers", 118, 26))], chests=[(24, 60), (156, 84), (72, 54)],
        bosses=[(36, 104, "Matron Vail, on Her Rounds"), (98, 38, "The Volunteer in Bed Forty")], final="The Volunteer in Bed Forty", bits=[],
    )
    # ============================================================================================ THE KINGS' ROW
    P[BARROW] = dict(
        seed=961,
        rooms={"The Barrow Mouth": room(lobes((164, 112, 11, 9)), "snow", edge=[]), "The Shield Wall": room(rect(134, 56, 160, 104, 2), "stone", edge=[("ip_weapon_mount", 4)]), "The Kings' Seats": room(rect(52, 56, 132, 84, 2), "stone", edge=[]), "The Singers' Bench": room(rect(52, 14, 132, 38, 2), "stone", edge=[]),
        **{f"_b{i}": room(rect(x, 80, x + 12, 98, 1), "stone", **_bare) for i, x in enumerate((60, 78, 96, 114))},
        "The Last Chair": room(lobes((28, 56, 21, 26)), "snow", edge=[("ud_ice_stalagmites", 4)]), "_ice": room(lobes((28, 56, 12, 15)), "ice", **_bare)},
        links=[([(166, 112), (166, 126)], 13, "snow"), ([(164, 110), (152, 98)], 13, "snow"), ([(136, 68), (124, 68)], 15, "stone"), ([(110, 60), (110, 32)], 9, "stone"), ([(56, 26), (40, 34), (32, 44)], 9, "snow"), ([(56, 70), (42, 64)], 13, "snow")],
        pools=[], floors={"stone": (CS + "marble_grid", .46), "snow": (CL + "snow_wind", .74), "ice": (CL + "river_ice", .72)}, walls={"wall": (CL + "river_ice", .22)}, glows=[("ice", (190, 225, 255), 4.0, .2)],
        dressing=[*each(11, ("ae_golden_throne", 28, 52)), *each(6, ("ud_ice_stalagmites", 40, 54)), *each(6, ("ud_ice_stalagmites", 14, 54)), *each(6, ("ud_ice_stalagmites", 19, 49)), *each(6, ("orc_brazier", 37, 64)), *each(6, ("ab_knight_statue", 18, 63)), *each(6, ("ab_knight_statue", 38, 49)), *each(6, ("orc_brazier", 22, 66)), *each(6, ("ab_knight_statue", 141, 86)), *each(6, ("ip_weapon_mount", 159, 86)), *each(6, ("ip_weapon_mount", 140, 94)), *each(6, ("ab_knight_statue", 160, 94)), *each(6, *[("ab_knight_statue", x, 94) for x in (66, 84, 102, 120)]), *each(5, *[("sm_stone_column", x, 60) for x in (62, 80, 98, 124)]), *each(4, ("uc_bench", 70, 20), ("uc_bench", 88, 20), ("uc_bench", 106, 20), ("uc_bench", 122, 20), ("ab_chain_coil", 18, 40))], chests=[(126, 34), (120, 88), (20, 74)],
        bosses=[(150, 90, "Ingrith, Who Held the Row"), (28, 56, "King Halvard, Who Stopped the Song")], final="King Halvard, Who Stopped the Song", bits=[],
    )
    # ============================================================================================ THE ROOM IT GOT RIGHT
    P[READER] = dict(
        seed=971,
        rooms={"The Spore Lock": room(lobes((75, 146, 12, 9)), "moss", edge=[("mg_glow_mushroom_ring", 3)]), "The Stacks That Go Nowhere": room(rect(44, 98, 106, 122, 3), "wood", edge=[]), "The Cloakroom": room(rect(12, 74, 34, 102, 2), "wood", edge=[("ip_wardrobe", 3)]), "The Study Carrels": room(rect(116, 72, 138, 104, 2), "wood", edge=[("ip_desk", 3)]),
        "The Reading Room": room(rect(38, 22, 112, 66, 5), "mosaic", edge=[("dm_bookcase", 4), ("dm_bookcase", 4)]), "_rug": room(rect(56, 32, 94, 56, 2), "rug", **_bare)},
        links=[([(75, 146), (75, 158)], 13, "moss"), ([(75, 144), (75, 116)], 13, "moss"), ([(48, 106), (38, 96), (28, 90)], 9, "wood"), ([(102, 106), (112, 98), (122, 92)], 9, "wood"), ([(75, 102), (75, 60)], 13, "wood"), ([(24, 78), (30, 62), (44, 50)], 9, "wood"), ([(126, 76), (120, 60), (106, 48)], 9, "wood")],
        pools=[], floors={"moss": (FE + "moss", .6), "wood": (CS + "library_wood", .56), "mosaic": (CS + "library_mosaic", .7), "rug": (PL + "cathedral_runner", .6)}, walls={"wall": (FE + "moss_stones", .3)}, glows=[("rug", (255, 220, 160), 3.0, .16), ("moss", (170, 220, 150), 1.8, .08)],
        dressing=[*each(13, ("cs_great_tree", 75, 42)), *each(5, ("fe_giant_mushrooms", 66, 50)), *each(5, ("cs_orrery", 86, 45)), *each(5, ("ip_bookcase", 85, 41)), *each(5, ("fe_giant_mushrooms", 88, 52)), *each(5, ("cs_orrery", 62, 45)), *each(5, ("fe_giant_mushrooms", 81, 55)), *each(5, ("ip_bookcase", 66, 106)), *each(5, ("fe_giant_mushrooms", 84, 106)), *each(5, ("fe_giant_mushrooms", 65, 114)), *each(5, ("ip_bookcase", 85, 114)), *grid("ip_bookcase", 4, (52, 62, 88, 98), (104, 116)), *each(4, ("dm_reading_desk", 75, 40), ("ip_candelabra", 52, 30), ("ip_candelabra", 98, 30), ("ab_lectern", 60, 58)), *each(3, ("ip_chair", 66, 42), ("ip_chair", 84, 42))], chests=[(18, 96), (132, 98), (104, 60)],
        bosses=[(75, 110, "The Under-Librarian It Grew"), (75, 46, "Somebody It Remembered")], final="Somebody It Remembered", bits=[],
    )
    return P


T0A, T0B, T0C = "Stair-Bound Myrmidon", "Barnacle Pilgrim", "Cold Off the Bottom Step"
T1A, T1B, T1C = "Miller's Boy, Still Holding On", "Neighbor From Four Doors Down", "Weevil Swarm"
T2A, T2B, T2C = "Kitchen Maid, Run Off Her Feet", "Footman With Nine Plates", "Bell That Won't Leave Off"
T3A, T3B, T3C = "Sapper of the Last Turn", "Brush-Footed Scourer", "Hum From Behind the Door"
T4A, T4B, T4C = "Circle Member, Second Seat", "Hound From the Kennel", "Moonlight, Coming Down the Stair"
T5A, T5B, T5C = "Orderly Who Doesn't Blink", "Volunteer, Bed Eleven", "Sister With the Tray"
T6A, T6B, T6C = "Shield-Brother of the Row", "Kharad Youth in a Dead Man's Mail", "Last Breath of a King"
T7A, T7B, T7C = "Borrowed Face", "Spore-Grown Page", "Shelf With Roots"
TRASH = {
    STAIR: [(24, 158, (T0A, T0B, T0A, T0C)), (60, 128, (T0B, T0A, T0C, T0B)), (100, 122, (T0C, T0A, T0B, T0A)), (92, 86, (T0B, T0B, T0A, T0C)), (68, 78, (T0A, T0C, T0B, T0C)), (150, 84, (T0C, T0B, T0C, T0A)), (108, 40, (T0A, T0B, T0C, T0A, T0B))],
    GRANARY: [(150, 134, (T1A, T1B, T1A, T1C)), (134, 104, (T1B, T1A, T1C, T1B)), (112, 78, (T1C, T1A, T1B, T1A)), (102, 34, (T1B, T1B, T1A, T1C)), (104, 120, (T1A, T1C, T1B, T1C)), (70, 74, (T1C, T1B, T1C, T1A)), (44, 46, (T1A, T1B, T1C, T1A, T1B))],
    KITCHEN: [(34, 144, (T2A, T2B, T2A, T2C)), (56, 108, (T2B, T2A, T2C, T2B)), (114, 124, (T2C, T2A, T2B, T2A)), (32, 72, (T2B, T2B, T2A, T2C)), (62, 50, (T2A, T2C, T2B, T2C)), (116, 90, (T2C, T2B, T2C, T2A)), (96, 62, (T2A, T2B, T2C, T2A, T2B))],
    DIG: [(82, 152, (T3A, T3B, T3A, T3C)), (42, 122, (T3B, T3A, T3C, T3B)), (128, 118, (T3C, T3A, T3B, T3A)), (64, 90, (T3B, T3B, T3A, T3C)), (102, 94, (T3A, T3C, T3B, T3C)), (83, 64, (T3C, T3B, T3C, T3A)), (66, 42, (T3A, T3B, T3C, T3A, T3B))],
    ASKING: [(78, 148, (T4A, T4B, T4A, T4C)), (66, 104, (T4B, T4A, T4C, T4B)), (28, 76, (T4C, T4A, T4B, T4A)), (128, 76, (T4B, T4B, T4A, T4C)), (46, 42, (T4A, T4C, T4B, T4C)), (78, 70, (T4C, T4B, T4C, T4A)), (98, 40, (T4A, T4B, T4C, T4A, T4B))],
    WARD: [(30, 142, (T5A, T5B, T5A, T5C)), (64, 104, (T5B, T5A, T5C, T5B)), (100, 104, (T5C, T5A, T5B, T5A)), (34, 54, (T5B, T5B, T5A, T5C)), (150, 76, (T5A, T5C, T5B, T5C)), (98, 76, (T5C, T5B, T5C, T5A)), (80, 50, (T5A, T5B, T5C, T5A, T5B))],
    BARROW: [(164, 112, (T6A, T6B, T6A, T6C)), (128, 72, (T6B, T6A, T6C, T6B)), (100, 64, (T6C, T6A, T6B, T6A)), (84, 76, (T6B, T6B, T6A, T6C)), (66, 24, (T6A, T6C, T6B, T6C)), (118, 32, (T6C, T6B, T6C, T6A)), (48, 60, (T6A, T6B, T6C, T6A, T6B))],
    READER: [(75, 146, (T7A, T7B, T7A, T7C)), (56, 110, (T7B, T7A, T7C, T7B)), (94, 110, (T7C, T7A, T7B, T7A)), (24, 86, (T7B, T7B, T7A, T7C)), (126, 86, (T7A, T7C, T7B, T7C)), (75, 78, (T7C, T7B, T7C, T7A)), (50, 44, (T7A, T7B, T7C, T7A, T7B))],
}
SHADES = {STAIR: 0.16, GRANARY: 0.12, KITCHEN: 0.12, DIG: 0.18, ASKING: 0.16, WARD: 0.14, BARROW: 0.1, READER: 0.12}
