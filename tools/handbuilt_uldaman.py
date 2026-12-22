"""
Hand-built Uldaman, the Badlands' dungeon (40-45), two floors, off Badlands North's dig (claude/badlands_gorge_steppes_brief.md).

Kyle, 8 Dec 2026: the Badlands are 35-47 with "caves or even a dungeon if needed. Dont make them bare bones". Uldaman is
the titan vault under the old dwarven dig. It woke at the Integration. Its stone keepers walked out to catalogue what
had come through, and its records describe a world that isn't Azeroth. The guard holds: the records show THAT two
worlds met, never why, and never point at the player.

ULDAMAN: THE EXCAVATION (160x120, 40-43), in at the bottom from Badlands North's titan doors
    the Dig Face, the dwarves' scaffolds where they broke through -> west, the Trogg Warrens (Revelosh) -> east, the
    Shadowforge Camp (Galgann Firehammer) -> both join the Long Gallery, the old dwarven cut, pillared -> north, the
    Map Chamber (Ironaya, at the sealed stair) -> the stair down
ULDAMAN: THE HALL OF RECORDS (150x120, 43-45)
    the Stair of Ages -> the Catalogue Galleries, a long pillared hall of shelved stone tablets (the Obsidian Sentinel at
    the far end) -> south-west, the Reading Room (the Archivist) -> the Chamber of Khaz'mul (Archaedas) -> the fast exit
    up to Badlands North

Rebuilt 22 Dec 2026 (Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible")
on tools/cave_kit.py: the same rooms, bosses, fights, loot and quests. What you remember: the troggs have copied the dwarves' camp, tents in a row,
tool rack, map table and all, and they've no idea what any of it's for. Downstairs the shelves are full from one end of the hall to the other, and
they've got the next one ready.

HARD CONTRACTS (world/portal_manager.py)
  The Excavation (80,119) <-> Badlands North (46,16); its STAIR_DOWN <-> the Hall's STAIR_UP; the Hall's FAST_EXIT
  -> Badlands North.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

EXC = "Uldaman"
HALL = "Uldaman: The Hall of Records"
FLOORS = (EXC, HALL)
REGION = "Badlands North"
BAKED = {EXC: "assets/tiles/badlands/baked_uldaman_excavation", HALL: "assets/tiles/badlands/baked_uldaman_records"}
DESC = {
    EXC: "The old dwarven dig under the Badlands, where the Explorers' League broke into something they couldn't read. "
         "Troggs pour up out of the deep galleries, the Shadowforge have camped in the east cut, and the stone doors "
         "at the top of the dig have opened on their own.",
    HALL: "The vault under the dig: long halls of carved stone tablets, every one of them full, and stone keepers "
          "still at work on them. The newest tablets describe a world with one moon, and they're still being written.",
}
DOOR = {EXC: (80, 119)}
STAIR_DOWN = {EXC: (150, 8)}
STAIR_UP = {HALL: (20, 2)}
FAST_EXIT = {HALL: (147, 100)}
SN, CS, KV, UD = "southern_needles/materials/sn_", "caves/seamless/", "tempest/materials/kv_", "underdark/materials/ud_"

_DIG = [("sn_scaffold", 6), ("rf_supply_crates", 3), ("di_ore_cart", 3), ("di_rubble", 3), ("rf_tool_rack", 3)]
_TROGG = [("rf_trogg_nest", 3), ("bbc_skull_pile", 2), ("di_rubble", 3), ("rf_trogg_totem", 4)]
_IRON = [("di_ore_cart", 3), ("di_crane_hook", 5), ("bbc_weapon_rack", 3), ("rf_supply_crates", 3), ("di_slag_heap", 3)]
#: theirs, and the copy
_camp = [("dh_camp_hearth", 80, 104, 3, "core"), ("dw_map_table", 88, 100, 3, "core"), ("rf_tool_rack", 74, 98, 3, "core"), ("dw_canvas_tent", 94, 107, 5, "core"), ("dw_mess_table", 66, 98, 3, "core"), ("sn_pulley_hoist", 98, 100, 6, "core"), ("sf_signboard", 90, 112, 3, "core")]
_copy = [("rf_trogg_tent", x, 76, 4, "core") for x in (20, 27, 34, 41)] + [("dw_ogre_cookpot", 32, 83, 3, "core"), ("sf_signboard", 42, 84, 3, "core"), ("rf_tool_rack", 24, 84, 3, "core"), ("dw_map_table", 38, 88, 3, "core"), ("bone_pile", 28, 88, 3, "core")]
#: the records, every shelf of them, and the one that's ready
_shelves = [("fz_rune_stone" if (x // 7) % 3 else "ud_rune_stone", x, y, 4, "core") for x in range(12, 122, 7) for y in (41, 55) if not (x in range(15, 30) and y == 41 or x in range(30, 46) and y == 55 or x in range(94, 111) and y == 55 or x in range(110, 124) and y == 41)]
PLANS = {
    EXC: dict(
        region=REGION, slug="uldaman_excavation", baked=BAKED[EXC], seed=661, size=(160, 120), door=DOOR[EXC], start=(80, 113), more_doors=[STAIR_DOWN[EXC]], desc=DESC[EXC],
        rooms={"The Dig Face": room(rect(56, 92, 104, 117, 3), "plank", edge=_DIG), "The Trogg Warrens": room(lobes((32, 80, 21, 13), (16, 63, 11, 10), (45, 63, 10, 9)), "trogg", edge=_TROGG),
               "The Shadowforge Camp": room(lobes((128, 80, 21, 13), (144, 63, 11, 10), (113, 63, 10, 9)), "ash", edge=_IRON), "The Long Gallery": room(rect(34, 36, 126, 52, 2), "flag", "stone", edge=[]),
               "The Map Chamber": room(lobes((80, 17, 27, 13), (54, 13, 9, 8), (106, 13, 9, 8)), "map", "stone", edge=[("di_rune_obelisk", 5), ("rf_fallen_pillar", 4)]),
               "_c1": room(rect(4, 28, 18, 42, 1), "trogg", edge=[]), "_c2": room(rect(142, 32, 157, 45, 1), "ash", edge=[]), "_c3": room(rect(70, 59, 90, 71, 1), "flag", "stone", edge=[])},
        links=[([(64, 106), (36, 86)], 10, "scree"), ([(96, 106), (124, 86)], 10, "scree"), ([(44, 62), (44, 46)], 10, "trogg"), ([(114, 62), (114, 46)], 10, "ash"), ([(80, 44), (80, 24)], 12, "flag"), ([(106, 13), (150, 8)], 7, "scree"),
               ([(15, 60), (11, 36)], 6, "trogg"), ([(146, 60), (150, 40)], 6, "ash"), ([(80, 48), (80, 64)], 7, "flag")],
        floors={"scree": (SN + "dust_pebbles", .74), "trogg": (CS + "rf_trogg_floor_a", .90), "plank": (CS + "rf_scaffold_floor_a", .92), "flag": (SN + "stone_terrace", .80), "ash": (CS + "rf_ore_floor_a", .86), "map": (UD + "dalaran_floor", .78)},
        walls={"wall": (SN + "undercut", .74), "stone": (KV + "wall", .86)}, cfg=dict(ao=0.46, lip_col=(0.85, 0.65, 0.45), deep_dark=0.38),
        bosses=[(18, 63, "Revelosh"), (142, 63, "Galgann Firehammer"), (80, 14, "Ironaya")], final="Ironaya", chests=[(9, 33), (150, 36), (80, 66)], bits=[("den_rock_rubble", 1), ("den_leg_bones", 1)],
        packs=[
            (40, [(74, 102, "Stonevault Ambusher"), (86, 102, "Stonevault Ambusher"), (80, 98, "Stonevault Oracle")]),
            (40, [(48, 90, "Stonevault Ambusher"), (52, 94, "Stonevault Brute")]),
            (41, [(34, 82, "Stonevault Brute"), (28, 78, "Stonevault Oracle"), (40, 78, "Stonevault Ambusher")]),
            (41, [(44, 64, "Stonevault Oracle"), (40, 60, "Stonevault Brute")]),
            (41, [(112, 92, "Shadowforge Surveyor"), (116, 94, "Shadowforge Sharpshooter")]),
            (41, [(126, 82, "Shadowforge Surveyor"), (120, 78, "Shadowforge Sharpshooter"), (132, 78, "Shadowforge Surveyor")]),
            (42, [(114, 64, "Shadowforge Sharpshooter"), (118, 60, "Earthen Custodian")]),
            (42, [(46, 45, "Earthen Custodian"), (58, 44, "Stonevault Brute")]),
            (42, [(80, 45, "Earthen Custodian"), (74, 44, "Shadowforge Surveyor"), (86, 46, "Stonevault Oracle")]),
            (42, [(114, 45, "Earthen Custodian"), (100, 46, "Shadowforge Sharpshooter")]),
            (42, [(64, 16, "Earthen Custodian"), (96, 16, "Earthen Custodian")]),
        ],
        dressing=_camp + _copy + [("di_smithy", 124, 74, 6, "core"), ("di_brazier", 118, 80, 4, "core"), ("di_brazier", 138, 80, 4, "core"), ("di_forge_anvil", 132, 88, 4, "core"), ("di_vault", 146, 57, 5, "core"), ("gob_strongbox_safe", 137, 59, 3, "core"),
                                  *[("di_dwarf_statue", x, 42, 6, "core") for x in (52, 66, 94, 104)], *[("bbc_rune_pillar", x, 51, 5, "core") for x in (56, 68, 92, 102)], ("rf_fallen_pillar", 60, 47, 3, "core"), ("rf_fallen_pillar", 98, 47, 3, "core"),
                                  ("di_dwarf_statue", 62, 14, 8, "core"), ("di_dwarf_statue", 98, 14, 8, "core"), ("ud_geode_open", 70, 24, 4, "core"), ("ud_arcane_brazier", 70, 10, 4, "core"), ("ud_arcane_brazier", 90, 10, 4, "core")]),
    HALL: dict(
        region=REGION, slug="uldaman_records", baked=BAKED[HALL], seed=662, size=(150, 120), door=STAIR_UP[HALL], start=(20, 6), more_doors=[FAST_EXIT[HALL]], desc=DESC[HALL],
        rooms={"The Stair of Ages": room(rect(4, 3, 38, 25, 2), "pale", "band", edge=[("di_rune_obelisk", 6), ("ud_rune_stone", 4)]), "The Catalogue Galleries": room(rect(6, 35, 144, 57, 2), "terrace", edge=[]),
               "The Reading Room": room(lobes((38, 85, 20, 14), (20, 91, 10, 9)), "pale", "band", edge=[("bbc_bookshelf", 4), ("fz_rune_stone", 4), ("bbc_candelabra", 3)]),
               "The Chamber of Khaz'mul": room(lobes((102, 93, 29, 18), (128, 98, 12, 10)), "rune", edge=[("bbc_rune_pillar", 5), ("di_rune_obelisk", 5), ("ud_rune_stone", 4)]),
               "_c1": room(rect(108, 12, 126, 26, 1), "terrace", edge=[]), "_c2": room(rect(4, 105, 18, 117, 1), "pale", "band", edge=[])},
        links=[([(22, 18), (22, 44)], 12, "terrace"), ([(38, 50), (38, 80)], 11, "pale"), ([(102, 50), (102, 84)], 13, "rune"), ([(56, 86), (78, 91)], 8, "terrace"), ([(130, 98), (147, 100)], 8, "terrace"), ([(117, 20), (117, 42)], 6, "terrace"), ([(18, 95), (11, 111)], 6, "pale")],
        floors={"terrace": (SN + "stone_terrace", .74), "pale": (SN + "sandstone_pale", .74), "rune": (UD + "rune_floor", .90)}, walls={"wall": (KV + "wall", .84), "band": (SN + "layered_stone", .66)}, cfg=dict(ao=0.44, lip_col=(0.80, 0.80, 0.95), deep_dark=0.38),
        bosses=[(130, 47, "The Obsidian Sentinel"), (36, 82, "The Archivist"), (102, 87, "Archaedas")], final="Archaedas", chests=[(120, 17), (10, 112)], bits=[("den_rock_rubble", 1)],
        packs=[
            (43, [(14, 14, "Stone Steward"), (26, 16, "Stone Steward"), (20, 10, "Vault Warder")]),
            (43, [(24, 46, "Vault Warder"), (36, 48, "Record Keeper")]),
            (44, [(54, 46, "Stone Steward"), (58, 50, "Waking Earthen"), (52, 50, "Stone Steward")]),
            (44, [(72, 46, "Record Keeper"), (84, 48, "Vault Warder")]),
            (44, [(100, 46, "Waking Earthen"), (104, 50, "Record Keeper"), (98, 50, "Stone Steward")]),
            (44, [(118, 46, "Vault Warder"), (120, 50, "Vault Warder")]),
            (44, [(40, 66, "Record Keeper"), (44, 70, "Stone Steward")]),
            (45, [(24, 86, "Waking Earthen"), (52, 74, "Record Keeper")]),
            (45, [(100, 72, "Vault Warder"), (96, 76, "Waking Earthen")]),
            (45, [(82, 92, "Waking Earthen"), (120, 94, "Waking Earthen"), (118, 98, "Record Keeper")]),
        ],
        dressing=_shelves + [("ab_lectern", 124, 55, 3, "core"), ("rf_tool_rack", 138, 40, 3, "core"), ("mw_engineer_bench", 133, 55, 3, "core"), ("sn_scaffold", 140, 54, 5, "core"),
                             *[("ud_arcane_brazier", x, 46, 4, "core") for x in (30, 58, 86, 112)], ("bbc_warlock_desk", 38, 92, 3, "core"), ("bbc_warlock_desk", 30, 92, 3, "core"), ("bbc_warlock_desk", 46, 92, 3, "core"), ("ab_lectern", 38, 76, 3, "core"),
                             ("di_dwarf_statue", 86, 84, 8, "core"), ("di_dwarf_statue", 118, 84, 8, "core"), ("rf_summoning_circle", 102, 97, 7, False), ("ud_arcane_brazier", 92, 104, 4, "core"), ("ud_arcane_brazier", 112, 104, 4, "core"), ("vz_treasure_pile", 114, 18, 3, "core")]),
}
KIT = CaveKit("uldaman", PLANS)
BOSSES = KIT.BOSSES


def build_floor(name):
    return KIT.build(name)


def generate_floor(name):
    return KIT.generate(name)


def _trash(name):
    """The packs as (x, y, creature, level), for the content builder."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLANS[name]["packs"]]


if __name__ == "__main__":
    for n in FLOORS:
        z = generate_floor(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in KIT.E.SKIPPED if k[0] == n])
