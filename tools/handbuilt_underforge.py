"""
Hand-built THE UNDERFORGE OF THE FIRST HOUSE, the Celestial raid: four maps (tools/build_underforge.py,
claude/raid_tier1_design.md).

Kyle, 13 Dec 2026: "Do 3 wings", and on the layout: "I want the raid to look like a raid. Not generic same shape over
and over". REBUILT 23 Dec 2026 ("We can rework these raids and raid zones properly"), on the kit the rebuilt dungeons use.
Giants built it and giants worked in it, so from above every map is something a giant put down. What you'd tell a friend:

  THE BREACH          a round shield, with a hole knocked in the middle. The seal over the crack WAS a shield: somebody laid
                      it over the hole and left it there. You can walk out on what's left of it, over the dark. The hub: west
                      to the Watch, east to the Foundry, south to the First House's door, shut until both wings are done.
  THE THANES' WATCH   a hammer, standing on its haft. The gate yard and the gatehouse are the grip, the Longhall's the haft
                      and the Skald's Ring is in the head of it. The tables are laid for the whole watch, every place, and
                      there's nobody left to sit at them but the one on the gate.
  THE FOUNDRY         an anvil. You come in along the horn of it. Down on the line there's a row of frames, all for the same
                      lancer, and he's stood at the end of the row, finished.
  THE STORM HEART     a bolt of lightning, running down out of Ilvane's forge to the Engine. There's a chair pulled up to
                      the Engine, and a book open next to it. Somebody used to come and sit with it.

HARD CONTRACTS (world/portal_manager.py, data/raids/raids.json "doors")
  the Sunward Crown's seal (178, 63) <-> the Breach's stair (75, 0), arrive (75, 6)
  the Breach's west door (0, 70) <-> the Watch's yard (141, 166), arrive (135, 166)
  the Breach's east door (149, 70) <-> the Foundry's gauge hall (0, 44), arrive (5, 44)
  the Breach's south door (75, 139) <-> the Storm Heart's First House door (80, 0), arrive (80, 6); shut until both wings
  the Storm Heart's way out past the Engine (80, 209) -> the Sunward Crown's seal
THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room

BREACH, WATCH = "The Underforge of the First House", "The Underforge: The Thanes' Watch"
FOUNDRY, HEART = "The Underforge: The Foundry", "The Underforge: The Storm Heart"
FLOORS = (BREACH, WATCH, FOUNDRY, HEART)
REGION = "The Sunward Crown"
UF, OUT = "underforge/ground/uf_", "assets/tiles/underforge/baked_"
DESC = {
    BREACH: "Under the crack in the old Kharad seal: a crater of broken stone round a drop into the dark, and three ways "
            "on.",
    WATCH: "The Kharad's longhall over the seal, where their wardens have kept watch longer than anyone up top "
           "remembers.",
    FOUNDRY: "The First House's forge floor, still running. Molten crystal pours down the middle of it, and nobody's "
             "fed it in an age.",
    HEART: "Where the First House kept what it made. The storm in here has been waiting a long time.",
}


P_BREACH = dict(
    region=REGION, slug="underforge_breach", baked=OUT + "breach", seed=907, size=(150, 140), door=(75, 0), start=(75, 6),
    more_doors=[(0, 70), (149, 70), (75, 139)], desc=DESC[BREACH],
    rooms={
        "The Seal Stair": room(rect(64, 2, 86, 26), "seal", "wall_seal", []),
        "_under_rim": room(lobes((75, 70, 54, 50)), "masonry", "wall", []),
        "_under_face": room(lobes((75, 70, 48, 44)), "seal", "wall", []),
        "_under_band": room(lobes((75, 70, 37, 34)), "shards", "wall", []),
        "_under_hole": room(lobes((75, 70, 27, 24), (66, 58, 17, 13), (87, 80, 17, 13)), "void", "wall", []),
        # what's left of the shield, out over the drop
        "_plate1": room(poly((60, 40), (74, 38), (78, 56), (68, 62), (58, 54)), "seal", "wall", []),
        "_plate2": room(poly((104, 66), (105, 82), (88, 84), (82, 76), (90, 68)), "seal", "wall", []),
        "_plate3": room(poly((46, 84), (58, 74), (66, 82), (62, 98), (50, 98)), "seal", "wall", []),
        "The Kharad Stair": room(rect(2, 60, 26, 80), "slabs", "wall_hall", []),
        "The Glass Road": room(rect(124, 60, 147, 80), "plates", "wall_forge", []),
        "The First House's Door": room(rect(60, 114, 90, 137), "conduit", "wall_storm", []),
        "_cell1": room(lobes((22, 24, 11, 9)), "masonry", "wall", []), "_cell2": room(lobes((128, 118, 11, 9)), "masonry", "wall", []),
    },
    links=[([(30, 28), (42, 38)], 7, "masonry"), ([(118, 112), (108, 102)], 7, "masonry"), ([(8, 70), (0, 70)], 7, "slabs"),
           ([(140, 70), (149, 70)], 7, "plates"), ([(75, 130), (75, 139)], 7, "conduit")],
    floors={"masonry": (UF + "fallen_masonry", .74), "seal": (UF + "seal_cracked", .74), "shards": (UF + "seal_shards", .80), "void": (UF + "breach_void", .62),
            "slabs": (UF + "hall_slabs", .92), "plates": (UF + "forge_plates", .95), "conduit": (UF + "conduit_stone", 1.0)},
    walls={"wall": (UF + "breach_rock", .66), "wall_seal": (UF + "seal_wall", .52), "wall_hall": (UF + "hall_wall_carved", .72), "wall_forge": (UF + "foundry_brick", .74),
           "wall_storm": (UF + "storm_wall", .74)},
    solid_floors=("void",), glows=[("shards", (90, 160, 255), 2.4, .24)], areas={"The Crater": (21, 20, 129, 120)},
    bosses=[], final=None, chests=[(20, 23), (130, 119)],
    packs=[(60, [(42, 70, "Gale Wisp"), (39, 66, "Gale Wisp"), (42, 75, "Crystal-Grafted Apprentice"), (37, 74, "Crystal-Grafted Apprentice")])],
    edge=[], bits=[],
    dressing=[
        ("uf_seal_banner", 67, 12, 6, "core"), ("uf_seal_banner", 83, 12, 6, "core"), ("uf_runestone", 67, 23, 5, "core"), ("uf_runestone", 83, 23, 5, "core"),
        # it was chained down as well
        *[("uf_chain_anchor", x, y, 5, "core") for x, y in ((40, 46), (110, 46), (36, 98), (110, 98), (92, 34), (56, 108))],
        ("sk_fallen_column", 33, 56, 4, "core"), ("sk_broken_column", 116, 56, 6, "core"), ("sk_rune_plate", 96, 104, 5, False), ("sk_fallen_column", 100, 32, 4, "core"),
        ("uf_warden_statue", 9, 66, 7, "core"), ("uf_warden_statue", 20, 66, 7, "core"), ("uf_forge_lantern", 131, 66, 6, "core"), ("uf_forge_lantern", 142, 66, 6, "core"),
        ("uf_warden_statue", 65, 126, 8, "core"), ("uf_warden_statue", 85, 126, 8, "core"),
        ("uf_chained_stormstone", 52, 44, 5, "core"), ("sk_broken_column", 98, 90, 5, "core"),
        # what's come down with it, and what's been left lying about since
        ("ab_crane", 118, 86, 7, "core"), ("ab_rivet_bin", 113, 90, 3, "core"), ("uf_crystal_cart", 118, 42, 4, "core"), ("ab_chain_coil", 45, 50, 3, "core"), ("ab_chain_coil", 101, 110, 3, "core"),
        ("sk_mosaic_fragment", 50, 32, 4, "core"), ("sk_fallen_column", 44, 106, 4, "core"), ("sk_broken_column", 30, 84, 5, "core"), ("sk_rune_plate", 50, 96, 4, False),
        ("uf_ingot_rack", 18, 21, 3, "core"), ("uf_shield_rack", 27, 21, 4, "core"), ("uf_smith_bench", 124, 115, 3, "core"), ("uf_lancer_frame", 133, 116, 5, "core"),
        ("uf_seal_banner", 6, 79, 5, "core"), ("uf_seal_banner", 22, 79, 5, "core"), ("ab_casting_mould", 130, 79, 3, "core"), ("uf_mould_rack", 142, 79, 3, "core")])

_BAY_Y = (58, 72, 86, 100, 114)
_bunks = [(("uf_shield_rack", "uf_horn_stand")[i % 2], 40, y + 6, 4, "core") for i, y in enumerate(_BAY_Y)] + \
         [(("uf_horn_stand", "uf_shield_rack")[i % 2], 101, y + 6, 4, "core") for i, y in enumerate(_BAY_Y)]
_tables = [("ab_banquet_table", x, y, 6, "core") for y in (72, 90, 108) for x in (60, 81)]
P_WATCH = dict(
    region=REGION, slug="underforge_watch", baked=OUT + "watch", seed=919, size=(142, 190), door=(141, 166), start=(135, 166), desc=DESC[WATCH],
    rooms={
        "The Gate Yard": room(rect(40, 150, 138, 182, 4), "setts", "wall", []),
        "The Gatehouse": room(rect(50, 129, 91, 149), "runes", "wall_carved", []),
        "The Longhall": room(rect(50, 54, 91, 128), "worn", "wall", []),
        "_hearths": room(rect(66, 60, 75, 122), "ash", "wall", []),
        "The West Alcoves": room(rect(35, _BAY_Y[0], 49, _BAY_Y[0] + 9), "rushes", "wall_timber", []),
        **{f"_w{i}": room(rect(35, y, 49, y + 9), "rushes", "wall_timber", []) for i, y in enumerate(_BAY_Y[1:])},
        "The East Alcoves": room(rect(92, _BAY_Y[0], 106, _BAY_Y[0] + 9), "rushes", "wall_timber", []),
        **{f"_e{i}": room(rect(92, y, 106, y + 9), "rushes", "wall_timber", []) for i, y in enumerate(_BAY_Y[1:])},
        "_head": room(rect(10, 10, 131, 53, 5), "slabs", "wall_carved", []),
        "The Skald's Ring": room(lobes((70, 32, 25, 18)), "runes", "wall_carved", []),
    },
    links=[([(70, 124), (70, 134)], 12, "worn"), ([(70, 144), (70, 156)], 12, "runes"), ([(70, 46), (70, 62)], 14, "worn")],
    floors={"setts": (UF + "yard_setts", .86), "runes": (UF + "hall_runes", 1.0), "worn": (UF + "hall_slabs_worn", .92), "ash": (UF + "hearth_ash", .90),
            "rushes": (UF + "hall_rushes", .92), "slabs": (UF + "hall_slabs", .86)},
    walls={"wall": (UF + "hall_wall", .68), "wall_carved": (UF + "hall_wall_carved", .72), "wall_timber": (UF + "timber_wall", .62)},
    bosses=[(70, 139, "Skarnvald, the Gate-Thane"), (70, 30, "Skald-Chief Vey'thrar")], final="Skald-Chief Vey'thrar",
    chests=[(18, 46), (123, 46)], areas={"The West Alcoves": (35, 58, 49, 123), "The East Alcoves": (92, 58, 106, 123)},
    packs=[(60, [(96, 166, "Kharad Seal-Warden"), (90, 161, "Thunderhall Hound"), (90, 171, "Thunderhall Hound")]),
           (60, [(70, 104, "Rune-Hewn Sentry"), (66, 99, "Rune-Hewn Sentry"), (75, 99, "Gale Wisp"), (70, 95, "Bound Choir Singer")]),
           (60, [(70, 68, "Bound Choir Singer"), (65, 65, "Bound Choir Singer"), (75, 65, "Kharad Seal-Warden")])],
    edge=[], bits=[],
    dressing=_bunks + _tables + [
        ("uf_longhall_hearth", 70, 82, 5, "core"), ("uf_longhall_hearth", 70, 118, 5, "core"),
        *[("uf_thane_pillar", x, y, 8, "core") for x in (53, 88) for y in (69, 83, 97, 111, 126)],
        # the head of the hammer: the ring in the middle of it, a drum either side
        *[("uf_runestone", int(70 + dx), int(32 + dy), 6, "core") for dx, dy in ((-22, -6), (-22, 8), (22, -6), (22, 8), (-11, -11), (11, -11))],
        ("uf_thane_throne", 70, 20, 8, "core"), ("uf_skald_drum", 38, 34, 7, "core"), ("uf_skald_drum", 103, 34, 7, "core"),
        ("ab_standard", 18, 22, 6, "core"), ("ab_standard", 123, 22, 6, "core"), ("uf_horn_stand", 28, 48, 4, "core"), ("uf_horn_stand", 113, 48, 4, "core"),
        ("uf_warden_statue", 26, 22, 8, "core"), ("uf_warden_statue", 115, 22, 8, "core"),
        # the gate
        ("uf_warden_statue", 55, 137, 8, "core"), ("uf_warden_statue", 86, 137, 8, "core"), ("uf_seal_banner", 60, 147, 5, "core"), ("uf_seal_banner", 81, 147, 5, "core"),
        ("uf_chained_stormstone", 50, 172, 7, "core"), ("ab_armour_rack", 86, 158, 5, "core"), ("ab_lance_rack", 112, 178, 5, "core"), ("uf_horn_stand", 128, 158, 4, "core"),
        ("uf_horn_stand", 128, 176, 4, "core"), ("uf_forge_lantern", 78, 178, 6, "core"), ("uf_forge_lantern", 104, 157, 6, "core")])

_ROW = [("uf_lancer_frame", x, 114, 7, "core") for x in (138, 126, 114, 102, 90, 78, 66)]
P_FOUNDRY = dict(
    region=REGION, slug="underforge_foundry", baked=OUT + "foundry", seed=929, size=(200, 142), door=(0, 44), start=(5, 44), desc=DESC[FOUNDRY],
    rooms={
        "The Gauge Hall": room(poly((0, 39), (18, 33), (44, 24), (44, 64), (18, 55), (0, 49)), "soot", "wall_pipe", []),
        "The Hammer Floor": room(rect(42, 20, 184, 66), "plates", "wall", []),
        "_hot": room(rect(52, 25, 174, 34), "grate", "wall", []),
        "_melt": room(rect(46, 51, 180, 57), "molten", "wall", []),
        "_b1": room(rect(64, 49, 73, 59), "engine", "wall", []), "_b2": room(rect(108, 49, 118, 59), "engine", "wall", []), "_b3": room(rect(152, 49, 161, 59), "engine", "wall", []),
        "The Crucible Pit": room(poly((76, 64), (150, 64), (136, 78), (132, 92), (138, 106), (88, 106), (94, 92), (90, 78)), "tiles", "wall_crystal", []),
        "_ladle": room(lobes((113, 75, 9, 6)), "molten", "wall_crystal", []),
        "The Assembly Line": room(rect(50, 104, 156, 134, 2), "plates", "wall", []),
        "_belt": room(rect(54, 121, 152, 127), "engine", "wall", []),
        "The Lancer Bay": room(rect(14, 102, 48, 136, 4), "hot", "wall_pipe", []),
        "The Smiths' Gallery": room(rect(158, 96, 197, 138, 9), "grafted", "wall_crystal", []),
        "_pit": room(lobes((178, 126, 10, 6)), "molten", "wall_crystal", []),
    },
    links=[([(46, 119), (54, 119)], 11, "plates"), ([(152, 116), (162, 116)], 11, "grafted")],
    floors={"soot": (UF + "soot_stone", .95), "plates": (UF + "forge_plates", .92), "grate": (UF + "forge_grate", .62), "engine": (UF + "engine_plates", .95),
            "molten": (UF + "molten_crystal", .95), "tiles": (UF + "crucible_tiles", .70), "hot": (UF + "hot_iron", .82), "grafted": (UF + "grafted_floor", .88)},
    walls={"wall": (UF + "foundry_brick", .66), "wall_pipe": (UF + "foundry_pipes", .62), "wall_crystal": (UF + "crystal_wall", .50)},
    solid_floors=("molten",), glows=[("molten", (255, 130, 40), 3.6, .46), ("grate", (255, 120, 40), 1.6, .20)],
    bosses=[(113, 42, "The Foundry Sentinel"), (113, 95, "Calyx, the Living Crucible"), (178, 112, "Corvane the Grafted"), (30, 118, "Lancer Prime Kaedris")],
    final="Corvane the Grafted", chests=[(178, 26), (22, 132)],
    packs=[(60, [(60, 40, "Forge-Bound Golem"), (56, 36, "Forge Slag Crawler"), (56, 44, "Forge Slag Crawler")]),
           (60, [(162, 40, "First House Bombardier"), (166, 44, "First House Bombardier"), (158, 45, "Crystal-Grafted Apprentice"), (166, 37, "Molten Shard")]),
           (60, [(142, 119, "Crystal-Grafted Apprentice"), (146, 116, "Crystal-Grafted Apprentice"), (140, 124, "Molten Shard"), (147, 123, "Forge Slag Crawler")])],
    edge=[], bits=[],
    dressing=_ROW + [
        ("uf_forge_lantern", 20, 42, 6, "core"), ("uf_forge_lantern", 20, 52, 6, "core"), ("ab_casting_mould", 34, 37, 4, "core"), ("ab_workbench", 34, 56, 4, "core"),
        # the face of the anvil: the presses along the back, everything that feeds them along the front
        *[("uf_hammer_press", x, 31, 8, "core") for x in (64, 86, 140, 162)], ("ab_furnace", 113, 29, 9, "core"), ("uf_ingot_rack", 75, 30, 4, "core"), ("uf_ingot_rack", 151, 30, 4, "core"),
        ("uf_quench_trough", 84, 64, 4, "core"), ("uf_quench_trough", 140, 64, 4, "core"), ("ab_crane", 98, 48, 7, "core"), ("ab_crane", 130, 48, 7, "core"),
        ("ab_rivet_bin", 52, 63, 4, "core"), ("ab_ore_cart", 176, 63, 4, "core"), ("ab_slag_heap", 178, 46, 4, "core"), ("uf_pour_channel", 172, 62, 4, "core"),
        # the waist, and what it pours into
        ("uf_great_crucible", 98, 76, 9, "core"), ("uf_mould_rack", 131, 84, 4, "core"), ("ab_slag_heap", 98, 103, 4, "core"), ("uf_quench_trough", 129, 103, 4, "core"),
        # the line
        *[("ab_conveyor", x, 126, 4, "core") for x in (64, 84, 104, 124)], ("ab_limb_rack", 74, 133, 4, "core"), ("ab_crystal_lathe", 94, 133, 4, "core"), ("ab_assembly_cradle", 114, 133, 5, "core"),
        ("ab_broken_construct", 134, 133, 5, "core"), ("uf_crystal_cart", 58, 132, 4, "core"),
        # his bay
        ("ab_lance_rack", 22, 108, 5, "core"), ("ab_lance_rack", 40, 108, 5, "core"), ("uf_forge_lantern", 18, 122, 6, "core"), ("ab_armour_rack", 40, 133, 5, "core"),
        # the smiths
        ("uf_grafted_anvil", 166, 108, 7, "core"), ("uf_grafted_anvil", 190, 108, 7, "core"), ("uf_smith_bench", 166, 130, 4, "core"), ("uf_smith_bench", 191, 130, 4, "core"), ("uf_crystal_cart", 178, 102, 4, "core")])

_BOLT = [(80, 62), (56, 82), (94, 90), (66, 112), (80, 128)]
P_HEART = dict(
    region=REGION, slug="underforge_heart", baked=OUT + "heart", seed=937, size=(160, 210), door=(80, 0), start=(80, 6), more_doors=[(80, 209)], desc=DESC[HEART],
    rooms={
        "_under_void": room(lobes((80, 96, 64, 38)), "void", "wall", []),
        "_under_cradle": room(lobes((80, 162, 48, 39)), "plates", "wall_storm", []),
        "_under_moat": room(lobes((80, 162, 34, 27)), "storm", "wall_storm", []),
        "The First House's Door": room(rect(70, 2, 90, 16), "conduit", "wall_storm", []),
        "Ilvane's Forge": room(rect(44, 14, 116, 64, 15), "forge", "wall", []),
        "_anvil_floor": room(lobes((80, 40, 20, 15)), "engine", "wall", []),
        "_core": room(lobes((80, 162, 19, 15)), "engine", "wall_storm", []),
        "_cell1": room(lobes((136, 38, 10, 9)), "conduit", "wall_storm", []), "_cell2": room(lobes((18, 176, 10, 9)), "conduit", "wall_storm", []),
    },
    links=[(_BOLT, 11, "scorch"), ([(80, 122), (80, 148)], 9, "scorch"), ([(80, 176), (80, 192)], 9, "scorch"), ([(44, 162), (64, 162)], 8, "scorch"), ([(96, 162), (116, 162)], 8, "scorch"),
           ([(110, 38), (130, 38)], 8, "conduit"), ([(24, 174), (38, 170)], 8, "conduit"), ([(80, 196), (80, 209)], 8, "conduit")],
    floors={"void": (UF + "storm_void_deep", .85), "storm": (UF + "storm_void", 1.0), "plates": (UF + "forge_plates", .80), "conduit": (UF + "conduit_stone", .98), "forge": (UF + "slag_floor", .95),
            "engine": (UF + "engine_plates", .95), "scorch": (UF + "storm_scorch", .98)},
    walls={"wall": (UF + "foundry_brick", .66), "wall_storm": (UF + "storm_wall", .74)},
    solid_floors=("void", "storm"), glows=[("storm", (150, 120, 255), 3.4, .40), ("scorch", (110, 150, 255), 1.6, .18)],
    areas={"The Conduit Way": (30, 66, 130, 124), "The Cradle": (32, 123, 128, 201)},
    bosses=[(80, 44, "Forgemaster Ilvane Ostra"), (80, 160, "Thrundvar, the Engine That Hungers")], final="Thrundvar, the Engine That Hungers", chests=[(138, 38), (16, 176)],
    packs=[(60, [(58, 82, "Ghost of the First House"), (62, 79, "Ghost of the First House"), (62, 85, "First House Lancer")]),
           (60, [(90, 90, "Living Lightning"), (84, 88, "Living Lightning"), (86, 92, "Hunger-Wrought")]),
           (60, [(80, 130, "Hunger-Wrought"), (74, 128, "Ghost of the First House"), (86, 128, "Living Lightning"), (80, 134, "Forge-Bound Golem")])],
    edge=[], bits=[],
    dressing=[
        ("uf_ilvane_anvil", 80, 36, 8, "core"), ("uf_blueprint_lectern", 66, 27, 5, "core"), ("uf_blueprint_lectern", 94, 27, 5, "core"), ("uf_forge_lantern", 58, 34, 7, "core"),
        ("uf_forge_lantern", 102, 34, 7, "core"), ("uf_forge_lantern", 58, 54, 7, "core"), ("uf_forge_lantern", 102, 54, 7, "core"), ("ab_test_core", 104, 45, 5, "core"), ("uf_lancer_frame", 55, 45, 6, "core"),
        ("uf_ingot_rack", 66, 60, 4, "core"), ("uf_quench_trough", 94, 60, 4, "core"),
        # out over the storm
        *[("uf_lightning_rod", x, y, 12, "wall") for x, y in ((34, 88), (124, 84), (44, 112), (112, 114))],
        # the Engine: chained down eight ways round, caged, and somebody's chair
        ("uf_engine_cradle", 80, 156, 9, "core"), ("ab_officer_chair", 90, 166, 3, "core"), ("ab_lectern", 93, 163, 4, "core"),
        *[("uf_chain_anchor", x, y, 5, "core") for x, y in ((67, 156), (68, 170), (93, 172))],
        *[("uf_storm_cage", x, y, 7, "core") for x, y in ((45, 144), (115, 144), (45, 184), (115, 184))], ("uf_defaced_banner", 38, 156, 7, "core"), ("uf_defaced_banner", 122, 156, 7, "core"),
        ("uf_dead_conduit", 58, 194, 7, "core"), ("uf_dead_conduit", 102, 194, 7, "core"), ("vy_lightning_spire", 58, 134, 6, "core"), ("vy_lightning_spire", 102, 134, 6, "core"),
        ("uf_warden_statue", 73, 13, 7, "core"), ("uf_warden_statue", 87, 13, 7, "core")])

PLANS = {BREACH: P_BREACH, WATCH: P_WATCH, FOUNDRY: P_FOUNDRY, HEART: P_HEART}
KIT = CaveKit("underforge", PLANS)
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
#: the packs as the sims fight them (tools/fit_raids.py)
PACKS = {n: [spots for _lvl, spots in p["packs"]] for n, p in PLANS.items()}
build, generate = KIT.build, KIT.generate


def build_floor(name):
    return KIT.build(name)


def generate_floor(name):
    return KIT.generate(name)
