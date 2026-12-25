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
    The Bottom Half    The Neck (1 the Undertaker, Measuring You)    The Top Half (2 Your Own Good Self)
TANK NINE (120x170), the Pumphouse. It was full before they'd finished connecting it. From above it's a bottle, and there's no label.
    The Hatch    The Shoulders (1 the Last Man Sent to Look)    The Bottom (2 Number Nine)
"""
import math

from tools.cave_kit import lobes, poly, rect, room

EAR, BETS, NURSERY, AXE = "Razorfen Kraul: The Listening Ear", "Durnholde Keep: The Betting Floor", "The Thunderwell: The Storm Nursery", "Thunder Axe Fortress: The Axe Barrow"
STAFF, NINTH, THIRD, TANK = "Scholomance: The Examination Hall", "The Eighth Ring: The Ninth Ring", "The King's Second Funeral: The Third Funeral", "The Pumphouse: Tank Nine"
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
SLUG = {EAR: "ear", BETS: "bets", NURSERY: "nursery", AXE: "axe", STAFF: "staff", NINTH: "ninth", THIRD: "third", TANK: "tank"}
SIZE = {EAR: (160, 150), BETS: (156, 150), NURSERY: (150, 166), AXE: (160, 176), STAFF: (156, 172), NINTH: (160, 160), THIRD: (140, 166), TANK: (120, 170)}
DOOR = {EAR: (58, 149), BETS: (78, 149), NURSERY: (48, 165), AXE: (80, 175), STAFF: (36, 171), NINTH: (80, 159), THIRD: (70, 165), TANK: (60, 3)}
START = {EAR: (58, 141), BETS: (78, 141), NURSERY: (48, 157), AXE: (80, 167), STAFF: (36, 163), NINTH: (80, 151), THIRD: (70, 157), TANK: (60, 11)}
DESC = {
    EAR: "It's warm in here, and the thorns have flowered. Somebody's whispering, a long way in. You say 'Hello?' and the whole cave leans towards you.",
    BETS: "There's a roar when you come down the steps, and there's nobody here. A slate on the wall has your name on it, and the odds have just got worse.",
    NURSERY: "There's a row of little cots, and in every one there's a small dark cloud with its thumb in. One of them rumbles in its sleep, and somebody says, 'Shhh.'",
    AXE: "It's a barrow, cut down into the ridge, and it's older than the fortress. There are handprints on both of the walls, hundreds of them, all at the height that an orc would put his hand to steady himself. There's a stone block at the far end, and there's an axe in it. The air's got an edge.",
    STAFF: "It's a long cold room with rows of small desks, and there's a sheet of paper on each one, face down. There's a clock, and it's got no hands. Somebody's walking up and down between the rows, very slowly, and there's a desk at the front with your name on it.",
    NINTH: "The floor's blue, and the walls are a white line, and if you look at your hand then somebody's written its measurements next to it.",
    THIRD: "There's a black-edged card on the door, and it's got tomorrow's date on it. You turn it over. They've spelt your name right.",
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
        rooms={
            "The Lobe": room(lobes((58, 128, 26, 15)), "skin", edge=th), "The Bowl": room(lobes((62, 88, 34, 22), (78, 78, 20, 18)), "skin", edge=th),
            "The Fold": room(lobes((118, 82, 17, 34), (108, 44, 22, 16)), "deep", edge=th), "The Drum": room(lobes((54, 34, 32, 20)), "drum", edge=[("mu_bone_thorn_ring", 4), ("stv_war_banner", 4), ("mu_qb_bone_heap", 3)]),
            "_wax": room(lobes((62, 88, 16, 10)), "wax", **_bare), "_mid": room(lobes((54, 34, 17, 10)), "red", **_bare), "_c1": room(lobes((14, 92, 7, 6)), "skin", **_bare), "_c2": room(lobes((144, 52, 7, 6)), "deep", **_bare),
        },
        links=[([(58, 118), (60, 104)], 13, "skin"), ([(92, 84), (108, 84)], 12, "skin"), ([(90, 42), (80, 38)], 12, "deep"), ([(30, 90), (16, 92)], 5, "skin"), ([(124, 56), (142, 52)], 5, "deep")],
        pools=[(62, 88, 7, 4, 0)], water=(CS + "gold_sand", .5, CS + "gold_sand", .36), solid_pools=0.8,
        floors={"skin": (DW + "grave_earth", .95), "deep": (DW + "root_soil", .85), "wax": (CS + "gold_sand", .52), "drum": (DW + "flesh_mat", .6), "red": ("mulgore/ground/mu_red_mud", .9)},
        walls={"wall": (DW + "root_soil", .5)}, glows=[("wax", (255, 200, 90), 3.0, .28), ("red", (255, 110, 90), 2.6, .2)],
        bosses=[(92, 84, "Old Wax, Who Blocks the Way"), (54, 32, "What the Boar God Heard")], final="What the Boar God Heard",
        dressing=[*ring("mu_qb_banner", 4, 54, 34, 23, 14, (30, 90, 150, 210, 270, 330)), *each(4, ("mu_qb_bone_heap", 44, 124), ("mu_qb_bone_heap", 74, 132), ("br_dead_tree_vulture", 46, 78), ("mg_flower_hedge", 116, 100), ("mg_flower_hedge", 124, 68), ("mu_qb_bone_cage", 104, 50))],
        bits=[("dw_bone_heap", 1)], chests=[(14, 92), (144, 52), (72, 22)],
    )
    # ============================================================================================ THE BETTING FLOOR
    st = [("ip_bench", 2), ("ip_barrel_stack", 3), ("ip_bench", 2), ("ip_keg_rack", 3)]
    P[BETS] = dict(
        seed=1722,
        rooms={
            "The Turnstile": room(rect(62, 122, 94, 144, 4), "flag", edge=[("ip_ledger", 3), ("dw_iron_lamp", 5), ("ip_crates", 3)]), "The Counter": room(rect(8, 84, 40, 124, 5), "plank", edge=[("ip_strongbox", 3), ("ip_barrel_stack", 3), ("ip_keg_rack", 3)]),
            "The Ring": room(lobes((78, 56, 52, 44)), "stand", edge=st), "The Good Seats": room(rect(118, 88, 146, 118, 5), "carpet", edge=[("ip_armchair", 3), ("ip_table_round", 3), ("ip_candelabra", 4)]),
            "_track": room(lobes((78, 56, 40, 33)), "flag", **_bare), "_sand": room(lobes((78, 56, 29, 23)), "sand", **_bare), "_c1": room(lobes((14, 58, 7, 6)), "flag", **_bare), "_c2": room(lobes((142, 60, 7, 6)), "flag", **_bare),
        },
        links=[([(64, 132), (38, 114)], 9, "plank"), ([(24, 86), (30, 74), (42, 66)], 9, "flag"), ([(118, 100), (108, 86)], 9, "flag"), ([(28, 56), (16, 58)], 5, "flag"), ([(128, 56), (140, 60)], 5, "flag")],
        pools=[], floors={"flag": (PL + "mossy_flag", .72), "plank": (CS + "inn_planks", .66), "stand": (CS + "inn_planks", .5), "sand": (NA + "na_practice_sand", .95), "carpet": (PL + "cathedral_runner", .66)},
        walls={"wall": (DW + "rock_wall", .45)}, glows=[("sand", (255, 220, 150), 3.0, .24)],
        bosses=[(25, 90, "The Bookmaker, Taking All Bets"), (78, 52, "The Undefeated")], final="The Undefeated",
        dressing=[*ring("ip_bench", 2, 78, 56, 45, 37, range(0, 360, 20)), *ring(("stv_arena_standard", "vot_training_dummy"), 4, 78, 56, 34, 27, (45, 135, 225, 315)),
                  *each(4, ("ip_shop_counter", 22, 96), ("ip_gold_table", 14, 112), ("ip_card_table", 32, 112), ("stv_arena_weapon_rack", 58, 32), ("stv_arena_weapon_rack", 98, 32), ("ip_notice_board", 70, 136))],
        bits=[], chests=[(14, 58), (142, 60), (134, 104)],
    )
    # ============================================================================================ THE STORM NURSERY
    nu = [("mg_dream_cot", 3), ("ip_drawers", 3), ("uf_storm_cage", 4), ("ip_music_box", 2), ("mg_dream_cot", 3)]
    P[NURSERY] = dict(
        seed=1723,
        rooms={
            "The Cloakroom": room(rect(30, 136, 66, 160, 4), "board", edge=[("ip_coat_rack", 4), ("ip_bench", 2), ("ip_wardrobe", 4)]),
            "The Cots": room(poly((34, 140), (22, 92), (74, 92), (104, 92), (112, 72), (64, 140)), "blue", edge=nu),
            "The Big Boys' Room": room(poly((40, 78), (104, 78), (128, 14), (74, 14)), "storm", edge=[("uf_lightning_rod", 6), ("ab_chain_coil", 4), ("uf_storm_cage", 4), ("ab_storm_pillar", 6)]),
            "_rug": room(lobes((58, 110, 15, 9)), "carpet", **_bare), "_eye": room(lobes((92, 38, 16, 11)), "void", **_bare), "_c1": room(lobes((130, 98, 8, 7)), "blue", **_bare), "_c2": room(lobes((24, 46, 8, 7)), "storm", **_bare),
        },
        links=[([(48, 140), (48, 130)], 13, "board"), ([(80, 94), (80, 74)], 14, "blue"), ([(92, 102), (112, 98), (128, 98)], 5, "blue"), ([(56, 56), (28, 47)], 5, "storm")],
        pools=[], floors={"board": (CS + "inn_planks", .75), "blue": (CS + "blue_slate", .85), "carpet": (SK + "ab_blue_carpet", .9), "storm": (SK + "sk_storm_rock", .8), "void": (UF + "storm_void", 1.0)},
        walls={"wall": (UF + "storm_wall", .55)}, glows=[("void", (140, 180, 255), 5.0, .45), ("carpet", (150, 190, 255), 1.6, .1)],
        bosses=[(79, 92, "Matron Volta, Who Raises Them"), (92, 36, "The Runt of the Storm")], final="The Runt of the Storm",
        dressing=[*grid(("mg_dream_cot",), 3, (36, 46, 70, 80), (98, 118)), *each(4, ("ip_rocking_chair", 62, 116), ("ip_fireplace", 88, 90), ("ff_toy_bird", 50, 124), ("ip_washstand", 40, 130)),
                  *ring("uf_lightning_rod", 6, 92, 38, 23, 17, (20, 110, 160, 200, 340)), *each(5, ("uf_chained_stormstone", 60, 68), ("uf_chained_stormstone", 98, 66))],
        bits=[], chests=[(130, 98), (24, 46), (118, 22)],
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
        rooms={
            "The Bottom Half": room(poly((14, 158), (126, 158), (108, 118), (78, 92), (62, 92), (32, 118)), "sand", edge=tf), "The Top Half": room(poly((14, 10), (126, 10), (108, 48), (78, 76), (62, 76), (32, 48)), "marble", edge=tf),
            "The Neck": room(rect(56, 72, 84, 98, 5), "flag", **_bare), "_heap": room(lobes((70, 140, 24, 12)), "gold", **_bare), "_bier": room(lobes((70, 30, 18, 10)), "bier", **_bare), "_c1": room(lobes((126, 84, 7, 6)), "flag", **_bare), "_c2": room(lobes((14, 84, 7, 6)), "flag", **_bare),
        },
        links=[([(82, 86), (122, 84)], 5, "flag"), ([(58, 86), (18, 84)], 5, "flag"), ([(70, 78), (70, 60)], 11, "flag")],
        pools=[], floors={"sand": (AZ + "dig_sand", .8), "gold": (CS + "gold_sand", .6), "marble": (PL + "uther_marble", .62), "flag": (PL + "mossy_flag", .8), "bier": (MG + "petal_carpet", .9)},
        walls={"wall": (DW + "rock_wall", .42)}, glows=[("gold", (255, 220, 130), 2.4, .22), ("bier", (180, 200, 255), 3.0, .3)],
        bosses=[(70, 104, "The Undertaker, Measuring You"), (70, 32, "Your Own Good Self")], final="Your Own Good Self",
        dressing=[*grid(("ip_bench",), 2, (44, 52, 88, 96), (46, 52)), *grid(("ip_bench",), 2, (34, 42, 98, 106), (30, 38)), *each(5, ("ek_angel_statue", 54, 18), ("ek_angel_statue", 86, 18), ("dw_open_grave", 70, 20)), *each(4, ("uc_coffin_stack", 50, 126), ("uc_coffin_stack", 90, 126), ("ip_tailor_dummy", 60, 88), ("ip_tailor_dummy", 80, 88))],
        bits=[], chests=[(126, 84), (14, 84), (112, 18)],
    )
    # ============================================================================================ TANK NINE
    tn = [("uc_pipe_cluster", 5), ("sg_wellhead", 6), ("uc_pipe_cluster", 5)]
    P[TANK] = dict(
        seed=1728,
        rooms={
            "The Hatch": room(rect(48, 6, 72, 48, 4), "grate", edge=tn), "The Shoulders": room(poly((48, 44), (72, 44), (104, 76), (104, 96), (16, 96), (16, 76)), "sludge", edge=tn),
            "The Bottom": room(rect(16, 90, 104, 160, 10), "wet", edge=[("uc_pipe_cluster", 5), ("fe_driftwood", 3), ("dw_bone_heap", 3)]), "_black": room(lobes((60, 130, 28, 18)), "black", **_bare), "_lane": room(rect(56, 8, 64, 90), "belt", **_bare),
            "_c1": room(lobes((100, 26, 8, 7)), "grate", **_bare), "_c2": room(lobes((16, 26, 8, 7)), "grate", **_bare),
        },
        links=[([(70, 28), (96, 26)], 5, "grate"), ([(50, 28), (22, 26)], 5, "grate")],
        pools=[(34, 108, 6, 4, 0), (88, 112, 5, 4, 0), (86, 148, 6, 4, 0), (32, 148, 5, 4, 0)], water=(DW + "black_pond", .8, DW + "black_glass", .6), solid_pools=0.8,
        floors={"grate": (SK + "ab_iron_plates", .7), "sludge": (DW + "rust_sludge", .6), "wet": (DW + "cave_seep", .7), "black": (DW + "black_glass", .8), "belt": (SK + "ab_hazard_bronze", .7)},
        walls={"wall": (SK + "ab_iron_plates", .32)}, glows=[("black", (110, 160, 200), 3.4, .24)],
        bosses=[(60, 52, "The Last Man Sent to Look"), (60, 130, "Nine, Up to the Brim")], final="Nine, Up to the Brim",
        dressing=[*grid(("sg_wellhead",), 6, (26, 94), (104, 124, 144)), *each(4, ("gs_lantern_post", 52, 16), ("ab_crane", 40, 62), ("ab_crane", 80, 62), ("dw_bone_heap", 46, 116), ("dw_bone_heap", 74, 118), ("fe_driftwood", 60, 152))],
        bits=[], chests=[(100, 26), (16, 26), (60, 156)],
    )
    return P


WQ, QT, EM = "Whisper With Tusks", "Quilboar at Prayer", "Ear-Mite"
AC, PI, HB = "Voice From the Cheap Seats", "Pit Hound, Retired Undefeated", "Man With a Hot Tip"
LC, NN, TT = "Little Cloud, Up Past Its Bedtime", "Night Nurse, Third Shift", "Tantrum"
WP, OA, SP_ = "Whetted Shade", "Orc Who Died Lifting It", "Spark Off the Edge"
SU, HM2, CD = "Proctor's Shade", "Swarm of Papers", "Failed Candidate"
AN, SC, EB = "Annotation", "Scale Figure", "Rubbed-Out Wall"
FW, MR, YB = "Mourner You've Never Met", "Wreath in the Shape of You", "Sexton With a Tape Measure"
SR, OD, RT = "Search Party", "Overflow", "Something in the Dark With a Lamp"
TRASH = {
    EAR: [(58, 124, (WQ, QT, WQ, EM)), (40, 92, (EM, EM, QT, EM)), (84, 74, (QT, WQ, QT, WQ)), (118, 100, (EM, WQ, EM, QT)), (120, 66, (WQ, WQ, QT, EM)), (104, 42, (QT, EM, QT, WQ, WQ))],
    BETS: [(78, 126, (AC, HB, AC, AC)), (30, 90, (HB, AC, HB, PI)), (78, 82, (PI, AC, PI, AC)), (42, 60, (AC, AC, HB, PI)), (114, 60, (PI, PI, AC, HB)), (130, 100, (HB, AC, AC, HB)), (78, 24, (PI, AC, HB, AC, PI))],
    NURSERY: [(48, 142, (NN, LC, LC, NN)), (38, 116, (LC, LC, TT, NN)), (78, 104, (TT, NN, LC, LC)), (84, 74, (TT, TT, NN, LC)), (62, 62, (NN, TT, LC, TT)), (108, 26, (TT, LC, TT, NN, LC))],
    AXE: [(80, 162, (OA, WP, OA, SP_)), (72, 114, (WP, OA, SP_, WP)), (92, 106, (SP_, OA, WP, OA)), (26, 106, (OA, OA, WP, SP_)), (134, 106, (WP, SP_, WP, OA)), (80, 82, (SP_, WP, OA, WP)), (52, 44, (WP, OA, SP_, WP, OA))],
    STAFF: [(36, 158, (SU, CD, HM2, CD)), (78, 114, (CD, HM2, CD, SU)), (106, 114, (HM2, HM2, CD, SU)), (120, 98, (CD, SU, HM2, CD)), (26, 98, (SU, HM2, HM2, CD)), (40, 62, (CD, CD, SU, HM2)), (96, 66, (HM2, SU, CD, HM2, CD))],
    NINTH: [(80, 104, (AN, SC, AN, SC)), (36, 104, (SC, EB, AN, AN)), (124, 104, (EB, AN, SC, AN)), (24, 70, (EB, SC, EB, AN)), (136, 70, (SC, SC, AN, EB)), (52, 40, (AN, EB, AN, SC)), (108, 40, (EB, SC, AN, EB, AN))],
    THIRD: [(70, 146, (FW, FW, MR, YB)), (40, 134, (MR, FW, MR, FW)), (100, 134, (YB, FW, FW, MR)), (70, 118, (YB, YB, MR, FW)), (70, 62, (MR, FW, YB, FW)), (38, 22, (FW, MR, FW, YB)), (102, 22, (MR, YB, FW, MR, FW))],
    TANK: [(60, 26, (SR, OD, SR, RT)), (34, 84, (OD, OD, SR, RT)), (86, 84, (RT, SR, OD, OD)), (60, 100, (RT, RT, OD, SR)), (28, 128, (OD, SR, RT, OD)), (92, 128, (SR, RT, SR, OD)), (60, 152, (RT, OD, RT, OD, SR))],
}
SHADES = {EAR: .2, BETS: .2, NURSERY: .16, AXE: .22, STAFF: .2, NINTH: .06, THIRD: .16, TANK: .3}
