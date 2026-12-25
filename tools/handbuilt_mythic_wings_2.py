"""
Hand-built: the second eight mythic wings (docs/mythic_design.md, 24 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE LISTENING EAR (160x150), Razorfen Kraul. The Kraul grew out of a dead god's blood, and this part of it's his ear. The quilboar have been whispering in it for a thousand years.
    The Lobe    The Bowl (1 Old Wax)    The Fold    The Drum (2 What the Boar God Heard)
THE BETTING FLOOR (156x150), Durnholde Keep. There used to be fights down here, and there used to be a crowd. The crowd hasn't gone home, and there's a lot of money on you.
    The Turnstile    The Counter (1 the Bookmaker)    The Ring (2 the Undefeated)
THE STORM NURSERY (150x166), the Thunderwell. You don't catch a storm that size. You've got to raise one from small. It's shaped like what it's for.
    The Cloakroom    The Cots (1 Matron Volta)    The Big Boys' Room (2 the Runt)
THE AXE (150x170), Thunder Axe Fortress. The orcs named the fortress after the axe, and nobody ever asked which axe. You're walking up the handle.
    The Pommel    The Haft (1 the Grindstone)    The Blade (2 the Axe That Was Here First)
THE STAFF ROOM (150x140), Scholomance. The one door that the students were never let through. It's an apple, from above, and somebody's had a bite of it.
    The Corridor    The Good Chairs (1 the Supply Teacher)    The Marking (2 the Inspector of Schools)
THE NINTH RING (160x160), the Eighth Ring. There were only ever plans for a ninth. This is the plans. The floor's paper, and so is the drop.
    The Title Block    The First Draft (1 the Draughtsman's First Mistake)    The Final Version (2 the Ring Nobody Built)
THE THIRD FUNERAL (140x166), the King's Second Funeral. There's another booking after the king's. It's yours. The place is an hourglass, and it's running.
    The Bottom Half    The Neck (1 the Undertaker, Measuring You)    The Top Half (2 The One in Your Place)
TANK NINE (120x170), the Pumphouse. It was full before they'd finished connecting it. From above it's a bottle, and there's no label.
    The Hatch    The Shoulders (1 the Last Man Sent to Look)    The Bottom (2 Number Nine)
"""
import math

from tools.cave_kit import lobes, poly, rect, room

EAR, BETS, NURSERY, AXE = "Razorfen Kraul: The God's Hollow", "Durnholde Keep: The Fighting Pit", "The Thunderwell: The Breaking Cages", "Thunder Axe Fortress: The Axe Barrow"
STAFF, NINTH, THIRD, TANK = "Scholomance: The Examination Hall", "The Eighth Ring: The Ninth Ring", "The King's Second Funeral: The Waiting Crypt", "The Pumphouse: The Ninth Tank"
FLOORS = (EAR, BETS, NURSERY, AXE, STAFF, NINTH, THIRD, TANK)
OUTSIDE = {
    "Razorfen Kraul": ("Razorfen Kraul", (166, 36), (166, 41)),
    "Durnholde Keep": ("Durnholde Keep", (63, 47), (63, 52)),
    "The Thunderwell": ("The Thunderwell", (121, 39), (121, 44)),
    "Thunder Axe Fortress": ("Thunder Axe Fortress", (115, 19), (115, 24)),
    "Scholomance": ("Scholomance", (95, 5), (95, 10)),
    "The Eighth Ring": ("The Eighth Ring", (186, 76), (186, 81)),
    "The King's Second Funeral": ("The King's Second Funeral", (85, 14), (85, 19)),
    "The Pumphouse": ("The Pumphouse", (80, 13), (80, 18)),
}
SLUG = {EAR: "ear", BETS: "bets", NURSERY: "breakingcages", AXE: "axe", STAFF: "staff", NINTH: "ninth", THIRD: "third", TANK: "tank"}
SIZE = {EAR: (174, 166), BETS: (170, 170), NURSERY: (180, 150), AXE: (160, 176), STAFF: (156, 172), NINTH: (160, 160), THIRD: (150, 172), TANK: (150, 170)}
DOOR = {EAR: (30, 165), BETS: (26, 169), NURSERY: (24, 149), AXE: (80, 175), STAFF: (36, 171), NINTH: (80, 159), THIRD: (75, 171), TANK: (28, 169)}
START = {EAR: (30, 157), BETS: (26, 161), NURSERY: (24, 141), AXE: (80, 167), STAFF: (36, 163), NINTH: (80, 151), THIRD: (75, 163), TANK: (28, 161)}
DESC = {
    EAR: "The thorns are older in here, and they're as thick as trees, and they've all grown leaning the one way. There are little stones on every ledge, thousands of them, and each one's got a mark scratched on it. The ground's warm. There's somebody whispering, a long way in, and it's a great many people.",
    BETS: "It's the pit, the one that they bricked up. There are benches going up all round it, and there's sand in the bottom, and it's been raked. The cells are on the way in. Somebody's cut a row of notches in the back of one of the doors, low down, where a boy could reach.",
    NURSERY: "It's an iron gantry with cages along both sides of it, and there's a storm in every one. They're only small. They've been put on short chains. They go quiet when they hear your boots, and they all move to the back. There's a much bigger cage at the far end, and it isn't quiet.",
    AXE: "It's a barrow, cut down into the ridge, and it's older than the fortress. There are handprints on both of the walls, hundreds of them, all at the height that an orc would put his hand to steady himself. There's a stone block at the far end, and there's an axe in it. The air's got an edge.",
    STAFF: "It's a long cold room with rows of small desks, and there's a sheet of paper on each one, face down. There's a clock, and it's got no hands. Somebody's walking up and down between the rows, very slowly, and there's a desk at the front with your name on it.",
    NINTH: "The floor's blue, and the walls are a white line, and if you look at your hand then somebody's written its measurements next to it.",
    THIRD: "It's a crypt, and it's new. The mortar's still damp. There's a black cloth down the middle, and there are candles, and there are people standing along both of the walls with their hats off. They turn round when you come in. There's a name on the bier, and it's yours.",
    TANK: "You climb in through the hatch, and it's dark, and it's dripping. There's a ladder on the far side with a lamp at the bottom. The lamp's still lit. It's moving about.",
}
MG, DW, PL, CS, SK, UF, AZ, NA = "moonglade/ground/mg_", "deadwind/ground/dw_", "plaguelands/ground/pl_", "caelora/ground/cs_", "sky/ground/", "underforge/ground/uf_", "azshara/ground/az_", "mulgore/ground/"
_bare = dict(edge=[], bits=[])


def build(ring, grid, each):
    """The eight plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ THE LISTENING EAR
    th = [("mu_bone_thorn_bush", 4), ("br_thorn_scrub", 3), ("mg_flower_hedge", 3), ("mu_bone_thorn_ring", 4)]
    P[EAR] = dict(
        seed=1721,
        rooms={"The Thorn Gate": room(lobes((30, 148, 11, 9)), "earth", edge=[]), "The Whispering Rows": room(lobes((36, 84, 17, 13), (26, 72, 11, 10), (48, 94, 11, 9)), "earth", edge=[]), "The Offering Ledge": room(lobes((62, 26, 18, 10), (78, 22, 10, 8)), "earth", edge=[]), "The Bone Garden": room(lobes((112, 134, 19, 11), (128, 126, 11, 10)), "earth", edge=[]), "The Hollow": room(lobes((124, 62, 32, 27), (102, 50, 15, 13), (146, 76, 14, 14)), "flower", edge=[]), "_scar": room(lobes((124, 62, 15, 11)), "blood", **_bare)},
        links=[([(30, 148), (30, 160)], 11, "earth"), ([(30, 146), (44, 128), (38, 110), (38, 92)], 11, "earth"), ([(28, 66), (36, 44), (54, 30)], 9, "earth"), ([(82, 24), (100, 28), (110, 42)], 9, "earth"), ([(52, 92), (74, 80), (98, 66)], 13, "earth"), ([(54, 98), (76, 116), (98, 130)], 9, "earth"), ([(130, 120), (142, 104), (142, 86)], 9, "earth")],
        pools=[], floors={"earth": (NA + "mu_red_mud", .62), "flower": (NA + "mu_red_grass", .7), "blood": (NA + "mu_red_mud", .4)}, walls={"wall": (NA + "mu_red_mud", .24)}, glows=[("blood", (255, 110, 90), 4.0, .24), ("flower", (255, 190, 170), 1.6, .08)],
        bosses=[(41, 118, "The Stone They Prayed To"), (124, 62, "What the Boar God Heard")], final="What the Boar God Heard",
        dressing=[*each(5, ("mu_bone_thorn_ring", 124, 44), ("mu_bone_thorn_bush", 104, 44), ("mu_bone_thorn_bush", 150, 84), ("ashx_nightmare_thorns", 146, 60), ("mu_bone_thorn_bush", 22, 142)), *each(4, ("mu_qb_skull_totem", 24, 78), ("mu_qb_skull_totem", 34, 76), ("mu_qb_skull_totem", 44, 86), ("na_bone_altar", 66, 22), ("mu_qb_bone_heap", 116, 130), ("mu_qb_bone_heap", 104, 138), ("mu_qb_skull_totem", 108, 72)), *each(3, ("mu_bone_scatter", 132, 122), ("mu_bone_scatter", 74, 28))], bits=[], chests=[(20, 70), (82, 20), (124, 138)],
    )
    # ============================================================================================ THE BETTING FLOOR
    st = [("ip_bench", 2), ("ip_barrel_stack", 3), ("ip_bench", 2), ("ip_keg_rack", 3)]
    P[BETS] = dict(
        seed=1722,
        rooms={"The Bricked Stair": room(rect(14, 146, 38, 162, 2), "stone", edge=[]), "The Holding Cells": room(rect(12, 64, 34, 116, 2), "stone", edge=[]), "The Stands": room(lobes((102, 78, 54, 48)), "wood", edge=[]), "_wall": room(lobes((102, 78, 40, 34)), "stone", **_bare), "The Pit": room(lobes((102, 78, 34, 28)), "sand", **_bare), "_blood": room(lobes((102, 78, 13, 9)), "blood", **_bare), "The Lords' Box": room(rect(84, 10, 122, 28, 3), "box", edge=[])},
        links=[([(26, 154), (26, 164)], 13, "stone"), ([(26, 152), (24, 132), (22, 108)], 11, "stone"), ([(28, 74), (44, 70), (62, 74)], 11, "wood"), ([(28, 106), (46, 106), (64, 100)], 9, "wood"), ([(102, 38), (102, 22)], 11, "wood")],
        pools=[], floors={"stone": (DW + "black_rock", 1.05), "wood": (CS + "library_wood", .58), "sand": (CS + "gold_sand", .62), "blood": (NA + "mu_red_mud", .62), "box": (PL + "cathedral_runner", .62)}, walls={"wall": (DW + "rock_wall", .34)}, glows=[("sand", (255, 210, 140), 2.4, .14)],
        bosses=[(24, 134, "The Keeper of the Pit"), (102, 78, "The Undefeated")], final="The Undefeated",
        dressing=[*each(4, ("uc_cage_cell", 17, 70), ("uc_cage_cell", 17, 84), ("uc_cage_cell", 17, 98), ("stv_arena_weapon_rack", 24, 112)), *ring("ip_bench", 3, 102, 78, 47, 41, (20, 50, 78, 128, 232, 310, 340)), *each(4, ("orc_brazier", 78, 62), ("orc_brazier", 126, 62), ("orc_brazier", 78, 94), ("orc_brazier", 126, 94)), *each(4, ("dm_throne", 103, 15), ("ip_candelabra", 90, 15), ("ip_candelabra", 116, 15)), *each(3, ("vot_training_dummy", 92, 58), ("na_shackle_stake", 112, 58))], bits=[], chests=[(30, 90), (150, 92), (116, 24)],
    )
    # ============================================================================================ THE STORM NURSERY
    nu = [("mg_dream_cot", 3), ("ip_drawers", 3), ("uf_storm_cage", 4), ("ip_music_box", 2), ("mg_dream_cot", 3)]
    P[NURSERY] = dict(
        seed=1723,
        rooms={"The Lift": room(rect(12, 128, 36, 142, 2), "iron", edge=[]), "The Long Gantry": room(rect(16, 54, 128, 84, 3), "iron", edge=[]), **{f"_g{i}{j}": room(lobes((x, y, 9, 8)), "coil", **_bare) for i, x in enumerate((46, 74, 102)) for j, y in enumerate((36, 102))}, "The Great Cage": room(lobes((148, 68, 24, 27)), "coil", edge=[]), "_bars": room(lobes((148, 68, 15, 17)), "glass", **_bare), "The Control Gallery": room(rect(132, 114, 164, 128, 3), "iron", edge=[])},
        links=[([(24, 134), (24, 144)], 13, "iron"), ([(24, 132), (24, 108), (26, 76)], 11, "iron"), *[([(x, 66), (x, y)], 7, "iron") for x in (46, 74, 102) for y in (36, 102)], ([(118, 68), (138, 68)], 13, "iron"), ([(148, 120), (148, 88)], 9, "iron")],
        pools=[], floors={"iron": (SK + "ab_iron_plates", .8), "coil": (SK + "ae_night_floor", .7), "glass": (SK + "ae_night_floor", 1.15)}, walls={"wall": (SK + "sk_storm_rock", .34)}, glows=[("glass", (170, 210, 255), 5.0, .3), ("coil", (150, 190, 255), 3.0, .2)],
        bosses=[(24, 106, "Stormwright Volta"), (148, 66, "The Storm That Wouldn't Break")], final="The Storm That Wouldn't Break",
        dressing=[*[("uf_storm_cage", x, y, 5, "core") for x in (46, 74, 102) for y in (32, 104)], *each(5, ("ab_storm_pillar", 130, 50), ("ab_storm_pillar", 130, 86), ("ab_storm_pillar", 164, 50), ("ab_storm_pillar", 164, 86)), *each(4, ("ab_chain_coil", 32, 60), ("ab_chain_coil", 60, 80), ("cs_storm_rod", 88, 58), ("cs_storm_rod", 116, 80), ("cs_valve_wheel", 138, 118), ("ip_desk", 156, 118))], bits=[], chests=[(18, 60), (160, 124), (168, 68)],
    )
    # ============================================================================================ THE AXE
    ax = [("orc_brazier", 4), ("war_banner", 4), ("horde_spike_banner", 4), ("stv_arena_weapon_rack", 3)]
    P[AXE] = dict(
        seed=1724,
        rooms={"The Barrow Door": room(rect(68, 154, 92, 168, 2), "stone", edge=[]), "The Hall of Hands": room(rect(56, 96, 104, 130, 4), "stone", edge=[]), "The West Cairns": room(lobes((26, 108, 13, 12), (20, 92, 10, 10)), "earth", edge=[]), "The East Cairns": room(lobes((134, 108, 13, 12), (140, 92, 10, 10)), "earth", edge=[]), "The Block": room(lobes((80, 42, 38, 28)), "stone", edge=[]), "_worn": room(lobes((80, 42, 22, 15)), "pale", **_bare)},
        links=[([(80, 160), (80, 170)], 13, "stone"), ([(80, 158), (80, 124)], 11, "stone"), ([(62, 112), (34, 108)], 9, "earth"), ([(98, 112), (126, 108)], 9, "earth"), ([(80, 102), (80, 62)], 13, "stone"), ([(22, 86), (30, 64), (50, 50)], 7, "earth"), ([(138, 86), (130, 64), (110, 50)], 7, "earth")],
        pools=[], floors={"stone": (DW + "black_rock", 1.1), "earth": (NA + "mu_red_mud", .5), "pale": (SK + "ab_iron_plates", .7)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("pale", (200, 220, 255), 3.0, .18)],
        bosses=[(80, 142, "Keeper of the Edge"), (80, 42, "The Axe That Was Here First")], final="The Axe That Was Here First",
        dressing=[*each(4, ("mu_rr_cairn_pulled", 22, 104), ("mu_rr_cairn_pulled", 32, 114), ("mu_rr_cairn_pulled", 16, 90), ("mu_rr_cairn_pulled", 138, 104), ("mu_rr_cairn_pulled", 128, 114), ("mu_rr_cairn_pulled", 144, 90), ("orc_brazier", 62, 100), ("orc_brazier", 98, 100), ("orc_brazier", 62, 126), ("orc_brazier", 98, 126)), *each(4, ("stv_axe_rack", 56, 32), ("stv_axe_rack", 104, 32)), *each(5, ("nb_nine_banners", 80, 22)), *each(3, ("fe_bone_pile", 62, 54), ("fe_bone_pile", 100, 56))], bits=[], chests=[(20, 98), (140, 98), (108, 44)],
    )
    # ============================================================================================ THE STAFF ROOM
    sr = [("ip_bookcase", 4), ("ip_armchair", 3), ("ip_drawers", 3), ("ip_candelabra", 4)]
    P[STAFF] = dict(
        seed=1725,
        rooms={"The Waiting Room": room(rect(22, 146, 50, 164, 3), "wood", edge=[]), "The Examination Hall": room(rect(60, 86, 132, 134, 4), "wood", edge=[]), "The Marking Room": room(rect(14, 84, 40, 108, 3), "runner", edge=[]), "The Dissecting Theater": room(lobes((92, 36, 34, 24)), "tile", edge=[]), "_floor": room(lobes((92, 36, 17, 11)), "stain", **_bare)},
        links=[([(36, 156), (36, 166)], 13, "wood"), ([(36, 152), (38, 130), (52, 116), (70, 112)], 11, "wood"), ([(34, 128), (26, 114), (26, 100)], 9, "wood"), ([(26, 90), (30, 66), (50, 48), (66, 42)], 9, "tile"), ([(100, 92), (94, 54)], 13, "tile")],
        pools=[], floors={"wood": (CS + "library_wood", .55), "runner": (PL + "cathedral_runner", .5), "tile": (CS + "marble_grid", .55), "stain": (PL + "cathedral_runner", .34)}, walls={"wall": (DW + "rock_wall", .34)}, glows=[("stain", (170, 230, 170), 2.6, .14)],
        bosses=[(40, 126, "The Invigilator"), (92, 36, "The Last Examiner")], final="The Last Examiner",
        dressing=[*grid("ip_desk", 3, (70, 84, 98, 112, 126), (94, 106, 126)), *each(4, ("ip_bookcase", 18, 87), ("ip_bookcase", 28, 87), ("ip_bookcase", 36, 87), ("cv_burn_blackboard", 92, 17), ("uc_jar_shelf", 68, 28), ("uc_jar_shelf", 116, 28), ("ip_candelabra", 78, 46), ("ip_candelabra", 106, 46)), *each(3, ("ip_bench", 28, 150), ("ip_bench", 44, 150), ("ip_desk", 20, 102))], bits=[], chests=[(34, 104), (126, 116), (112, 46)],
    )
    # ============================================================================================ THE NINTH RING
    nr = [("cs_storm_rod", 5), ("cs_lens_telescope", 5), ("na_drafting_table", 3), ("cs_orrery", 6)]
    P[NINTH] = dict(
        seed=1726,
        rooms={
            "The Title Block": room(rect(66, 130, 94, 156, 2), "paper", edge=[("na_drafting_table", 3), ("ip_ledger", 3)]), "The First Draft": room(lobes((80, 78, 66, 58)), "paper", edge=nr),
            "_r1": room(lobes((80, 78, 57, 50)), "line", **_bare), "_r2": room(lobes((80, 78, 54, 47)), "paper", **_bare), "_r3": room(lobes((80, 78, 41, 35)), "line", **_bare), "_r4": room(lobes((80, 78, 38, 32)), "paper", **_bare),
            "The Final Version": room(lobes((80, 78, 24, 20)), "real", **_bare), "_c1": room(lobes((150, 140, 7, 6)), "paper", **_bare), "_c2": room(lobes((10, 140, 7, 6)), "paper", **_bare),
        },
        links=[([(80, 138), (80, 124)], 13, "paper"), ([(120, 118), (146, 138)], 5, "paper"), ([(40, 118), (14, 138)], 5, "paper")],
        pools=[(48, 78, 5, 9, 0), (112, 78, 5, 9, 0), (80, 44, 9, 4, 0)], water=(SK + "ae_glass_walk", .7, UF + "storm_void", .8), solid_pools=0.85,
        floors={"paper": (CS + "blue_slate", .62), "line": (AZ + "wet_marble", 1.05), "real": (SK + "ae_avenue_marble", .95)}, walls={"wall": (CS + "blue_slate", .3)},
        glows=[("line", (200, 225, 255), 1.6, .3), ("real", (255, 235, 190), 3.0, .22), ("pool", (120, 160, 255), 3.0, .3)],
        bosses=[(80, 130, "The Draughtsman's First Mistake"), (80, 78, "The Ring Nobody Built")], final="The Ring Nobody Built",
        dressing=[*ring(("cs_storm_rod", "na_drafting_table", "cs_lens_telescope"), 5, 80, 78, 47, 41, (0, 40, 140, 180, 220, 320)), *ring("ae_sigil_banner", 4, 80, 78, 31, 26, (45, 135, 225, 315)), *each(4, ("uf_blueprint_lectern", 72, 142), ("uf_blueprint_lectern", 88, 142))],
        bits=[], chests=[(150, 140), (10, 140), (80, 30)],
    )
    # ============================================================================================ THE THIRD FUNERAL
    tf = [("uc_coffin_stack", 4), ("spirit_brazier", 4), ("ek_angel_statue", 5), ("mg_flower_hedge", 3)]
    P[THIRD] = dict(
        seed=1727,
        rooms={"The Grave Stair": room(rect(65, 148, 85, 164, 2), "earth", edge=[]), "The Preparing Room": room(rect(18, 110, 48, 136, 2), "stone", edge=[]), "The Flower Store": room(rect(102, 110, 132, 136, 2), "stone", edge=[]), "The Procession": room(rect(64, 62, 86, 136, 2), "stone", edge=[]), "_run": room(rect(71, 44, 79, 138, 0), "black", **_bare), "The Waiting Crypt": room(poly((44, 22), (60, 12), (90, 12), (106, 22), (106, 46), (90, 56), (60, 56), (44, 46)), "stone", edge=[]), "_bier": room(rect(62, 24, 88, 40, 2), "black", **_bare)},
        links=[([(75, 156), (75, 166)], 13, "earth"), ([(75, 154), (75, 130)], 11, "stone"), ([(68, 122), (42, 122)], 9, "stone"), ([(82, 122), (108, 122)], 9, "stone"), ([(75, 68), (75, 48)], 13, "stone")],
        pools=[], floors={"earth": (PL + "sorrow_gravel", .7), "stone": (CS + "marble_grid", .52), "black": (CS + "violet_flagstones", .4)}, walls={"wall": (DW + "rock_wall", .32)}, glows=[("black", (220, 210, 255), 2.4, .12)],
        bosses=[(75, 142, "The Undertaker Below"), (75, 34, "The One in Your Place")], final="The One in Your Place",
        dressing=[*grid("sarcophagus", 3, (68, 82), (74, 90, 106)), *each(4, ("uc_coffin_stack", 24, 114), ("uc_coffin_stack", 24, 130), ("ip_desk", 40, 114), ("ip_statue", 52, 28), ("ip_statue", 98, 28), ("bbc_candelabra", 60, 44), ("bbc_candelabra", 90, 44)), *each(3, ("dh_hedge", 108, 116), ("dh_hedge", 120, 116), ("ip_bench", 60, 50), ("ip_bench", 90, 50))], bits=[], chests=[(42, 132), (126, 130), (98, 18)],
    )
    # ============================================================================================ TANK NINE
    tn = [("uc_pipe_cluster", 5), ("sg_wellhead", 6), ("uc_pipe_cluster", 5)]
    P[TANK] = dict(
        seed=1728,
        rooms={"The Hatch": room(rect(18, 146, 38, 162, 2), "iron", edge=[]), "The Valve Room": room(rect(92, 134, 130, 156, 2), "iron", edge=[]), "The Catwalk": room(lobes((78, 68, 58, 50)), "iron", edge=[]), "_inside": room(lobes((78, 68, 45, 38)), "wet", **_bare), "The Bottom": room(lobes((78, 68, 20, 16)), "black", **_bare)},
        links=[([(28, 154), (28, 164)], 13, "iron"), ([(28, 152), (30, 132), (40, 108)], 11, "iron"), ([(110, 140), (108, 122), (100, 108)], 9, "iron"), ([(24, 68), (132, 68)], 7, "iron"), ([(78, 22), (78, 112)], 7, "iron")],
        pools=[(50, 46, 9, 7, 0), (106, 46, 9, 7, 0), (50, 90, 9, 7, 0), (106, 90, 9, 7, 0)], water=(DW + "black_pond", .5, DW + "black_pond", .4), solid_pools=0.8,
        floors={"iron": (SK + "ab_iron_plates", .66), "wet": (SK + "ab_iron_plates", .42), "black": (DW + "black_glass", .5)}, walls={"wall": (SK + "ab_iron_plates", .22)}, glows=[("black", (120, 170, 220), 3.0, .16)],
        bosses=[(30, 130, "The Last Man Sent to Look"), (78, 66, "Nine, Up to the Brim")], final="Nine, Up to the Brim",
        dressing=[*each(4, ("uc_pipe_cluster", 98, 138), ("cs_valve_wheel", 110, 138), ("cs_valve_wheel", 122, 138), ("gob_boiler_tank", 124, 150), ("uc_pipe_cluster", 28, 62), ("uc_pipe_cluster", 128, 76), ("gob_pipe_tangle", 78, 24)), *each(3, ("stv_dock_lantern", 74, 58), ("sn_rope_coil", 34, 150), ("ip_crates", 100, 152))], bits=[], chests=[(126, 144), (126, 60), (68, 112)],
    )
    return P


WQ, QT, EM = "Whisper With Tusks", "Quilboar at Prayer", "Thorn Louse"
AC, PI, HB = "Shade in the Stands", "Old Pit Hound", "Pit Enforcer"
LC, NN, TT = "Caged Squall", "Cage Attendant", "Half-Grown Thunderhead"
WP, OA, SP_ = "Whetted Shade", "Orc Who Died Lifting It", "Spark Off the Edge"
SU, HM2, CD = "Proctor's Shade", "Swarm of Papers", "Failed Candidate"
AN, SC, EB = "Annotation", "Scale Figure", "Rubbed-Out Wall"
FW, MR, YB = "Black-Veiled Mourner", "Grave Wreath", "Gravedigger's Shade"
SR, OD, RT = "Search Party", "Black Water", "Something in the Dark With a Lamp"
TRASH = {
    EAR: [(30, 148, (WQ, QT, WQ, EM)), (38, 86, (EM, EM, QT, EM)), (28, 70, (QT, WQ, QT, WQ)), (64, 28, (EM, WQ, EM, QT)), (78, 80, (WQ, WQ, QT, EM)), (110, 132, (WQ, EM, WQ, QT)), (138, 98, (QT, EM, QT, WQ, WQ))],
    BETS: [(26, 156, (AC, HB, AC, AC)), (28, 84, (HB, AC, HB, PI)), (56, 72, (PI, AC, PI, AC)), (60, 102, (AC, AC, HB, PI)), (102, 120, (PI, PI, AC, HB)), (148, 80, (HB, AC, AC, HB)), (102, 32, (PI, AC, HB, AC, PI))],
    NURSERY: [(24, 128, (NN, LC, LC, NN)), (34, 66, (LC, LC, TT, NN)), (60, 66, (TT, NN, LC, LC)), (88, 72, (TT, TT, NN, LC)), (74, 102, (NN, TT, LC, TT)), (114, 62, (LC, NN, TT, LC)), (146, 118, (TT, LC, TT, NN, LC))],
    AXE: [(80, 162, (OA, WP, OA, SP_)), (72, 114, (WP, OA, SP_, WP)), (92, 106, (SP_, OA, WP, OA)), (26, 106, (OA, OA, WP, SP_)), (134, 106, (WP, SP_, WP, OA)), (80, 82, (SP_, WP, OA, WP)), (52, 44, (WP, OA, SP_, WP, OA))],
    STAFF: [(36, 158, (SU, CD, HM2, CD)), (78, 114, (CD, HM2, CD, SU)), (106, 114, (HM2, HM2, CD, SU)), (120, 98, (CD, SU, HM2, CD)), (26, 98, (SU, HM2, HM2, CD)), (40, 62, (CD, CD, SU, HM2)), (96, 66, (HM2, SU, CD, HM2, CD))],
    NINTH: [(80, 104, (AN, SC, AN, SC)), (36, 104, (SC, EB, AN, AN)), (124, 104, (EB, AN, SC, AN)), (24, 70, (EB, SC, EB, AN)), (136, 70, (SC, SC, AN, EB)), (52, 40, (AN, EB, AN, SC)), (108, 40, (EB, SC, AN, EB, AN))],
    THIRD: [(75, 156, (FW, MR, FW, YB)), (34, 122, (MR, FW, YB, MR)), (116, 122, (YB, FW, MR, FW)), (75, 112, (MR, MR, FW, YB)), (75, 84, (FW, YB, MR, YB)), (75, 66, (YB, MR, YB, FW)), (56, 40, (FW, MR, YB, FW, MR))],
    TANK: [(28, 154, (SR, OD, SR, RT)), (40, 104, (OD, OD, SR, RT)), (28, 74, (RT, SR, OD, OD)), (78, 26, (RT, RT, OD, SR)), (128, 62, (OD, SR, RT, OD)), (108, 146, (SR, RT, SR, OD)), (80, 100, (RT, OD, RT, OD, SR))],
}
SHADES = {EAR: .2, BETS: .2, NURSERY: .16, AXE: .22, STAFF: .2, NINTH: .06, THIRD: .16, TANK: .3}
