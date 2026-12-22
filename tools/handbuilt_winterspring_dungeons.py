"""
Hand-built Winterspring's two dungeons, both off Winterspring South, both two floors (docs/winterspring_brief.md). Kyle, 4 Dec 2026: "58-60
and 60 - both with heroics too". Rebuilt 22 Dec 2026 (Kyle: "make them more unique or beautiful etc. Make them memorable when possible",
"keep in mind movement when possible"). Same rooms, bosses, fights, loot and quests; about a dozen things on each floor before, and two-tile
passages. THE BUILDING is tools/cave_kit.py.

MAZTHORIL (58-60): the blue dragonflight's caves. The cold pouring out of them is the flight trying to keep a clutch alive that came through
the Integration frozen solid.
  THE ICE HALLS     the Frozen Gate -> the Warden's Hall (Frostwarden Ylthas) -> the Crystal Gallery, west to the Shard Nursery (the
                    Shardmother) -> the Rime Walk -> Neltheria's Study (Arcanist Neltheria) -> the stair down. EVERY FIRE STAND IN IT IS EMPTY.
  THE DEEP LAIR     the Melt Steps -> the Hoard (Hoardkeeper Rimescale) -> the Clutch Cavern (Azurmaw) -> the fast exit up to the Slopes.
                    What you remember: they've carried every fire in the mountain down here and stood them round the eggs, and none of it's
                    working.

DARKWHISPER GORGE (60): the Watchers' seal, breaking.
  THE GORGE         the Broken Seal (Gatewarden Zhaarok) -> the Whispering Narrows -> the Whisperer's Hollow (the Whisperer) -> the Fel-Lit
                    Ledge -> the Pit (Grothak, on the rim of it) -> the stair down. The Watchers used to sit and listen to it: there's a chair
                    in front of every crack in the wall.
  THE RIFT          the Rift's Edge -> the Watcher's Chains (the Bound Watcher) -> FIVE DOORS, one behind the other, that the Watchers kept
                    building in front of it, every one of them broken from the far side -> the Breach (Lord Ixarath) -> the fast exit.

HARD CONTRACTS (world/portal_manager.py)
  Mazthoril (80,129) <-> Winterspring South (42,92); its STAIR_DOWN <-> the Deep Lair's STAIR_UP; the Lair's FAST_EXIT -> Winterspring South.
  The same for Darkwhisper Gorge (85,119) <-> Winterspring South (124,158).
"""
import math

from tools.cave_kit import CaveKit, lobes, rect, room

MAZ = "Mazthoril"
LAIR = "Mazthoril: The Deep Lair"
DWG = "Darkwhisper Gorge"
RIFT = "Darkwhisper Gorge: The Rift"
DUNGEONS = {MAZ: (MAZ, LAIR), DWG: (DWG, RIFT)}
FLOORS = (MAZ, LAIR, DWG, RIFT)
REGION = "Winterspring South"
BAKED = {MAZ: "assets/tiles/winterspring/baked_mazthoril_halls", LAIR: "assets/tiles/winterspring/baked_mazthoril_lair",
         DWG: "assets/tiles/winterspring/baked_darkwhisper_gorge", RIFT: "assets/tiles/winterspring/baked_darkwhisper_rift"}
DESC = {
    MAZ: "The blue dragonflight's caves under the mountain: halls of ice and blue crystal, frost runes on the floor, "
         "and a cold coming up from below that's colder than it should be.",
    LAIR: "The dragons' lair at the root of the mountain: a frozen hoard, a crack of sky in the roof, and in the "
          "deepest cavern something the flight would die to keep.",
    DWG: "A black gorge where the Watchers sealed something away long ago. The seal is broken, and the demons are "
         "walking out through it.",
    RIFT: "The end of the gorge, where the seal held and the rift is open. Fel light rises out of the ground, and the "
          "ice has turned black.",
}
DOOR = {MAZ: (80, 129), DWG: (85, 119)}
STAIR_DOWN = {MAZ: (150, 10), DWG: (150, 14)}
STAIR_UP = {LAIR: (20, 2), RIFT: (20, 2)}
FAST_EXIT = {LAIR: (147, 92), RIFT: (147, 100)}

UD, CS, AV, ST = "underdark/materials/ud_", "caves/seamless/", "ashenvale/materials/av_", "stonetalon/materials/st_"
_ICE = [("ud_ice_stalagmites", 5), ("ps_glacier_seracs", 5), ("ud_frozen_crate", 2), ("ps_snow_boulder", 3)]
_CRYS = [("ud_crystal_cyan", 4), ("ud_crystal_spire", 5), ("ud_crystal_violet", 4), ("ud_lattice_growth", 4)]
_FEL = [("fw_fel_crystals", 4), ("fw_demon_bones", 3), ("fw_fel_obelisk", 5), ("rf_obsidian_spikes", 4)]
_ROCK = [("rf_obsidian_spikes", 4), ("st_obsidian_boulder", 3), ("fw_dead_ironwood", 5), ("fw_demon_bones", 3)]
_cold = [("sk_cold_brazier", x, y, 4, "core") for x, y in ((72, 122), (89, 122), (66, 112), (95, 112), (66, 80), (94, 80), (36, 62), (66, 62), (96, 62), (126, 62), (50, 20), (76, 20), (102, 20), (114, 32), (142, 32))]
_pillars = [(n, x, y, 7, "core") for x in (24, 52, 80, 108, 136) for y, n in ((66, "ud_crystal_spire"), (75, "ud_crystal_spire"))]
#: every fire in the mountain, no two makes the same next to each other, in a ring round the eggs with room to walk between them
_KINDS = ("kh_brazier", "di_brazier", "na_barrel_brazier", "fm_silver_brazier", "ip_brazier", "gs_brazier", "ps_stone_hearth", "orc_brazier", "ritual_brazier")
_fires = [(_KINDS[i % 9], round(86 + 25 * math.cos(a)), round(97 + 11.5 * math.sin(a)), 4, "core") for i in range(18) for a in (i * 2 * math.pi / 18 + .17,)]
#: the five doors: whatever they had to hand, and later on whatever was left
_DOORS = [("ek_ruined_gatehouse", 52), ("fw_highborne_arch", 61), ("sk_ruin_gate", 70), ("di_ruined_gate", 79), ("bh_gate_blown", 88)]
_doors = [(n, 75, y, 7, "wall") for n, y in _DOORS] + [("rf_fallen_pillar", x, y, 3, "wall") for x, y in ((69, 56), (81, 65), (69, 74), (81, 83))]
#: a chair in front of every crack
_chairs = [(n, x, y + dy, h, "core" if dy else "wall") for x, y in ((52, 60), (66, 74), (36, 38), (22, 48), (58, 28), (72, 28), (86, 28)) for n, dy, h in (("ab_whispering_crack", 0, 4), ("dm_chair", 4, 3))]

PLANS = {
    MAZ: dict(
        region=REGION, slug="mazthoril_halls", baked=BAKED[MAZ], seed=651, size=(160, 130), door=DOOR[MAZ], start=(80, 124), more_doors=[STAIR_DOWN[MAZ]], desc=DESC[MAZ],
        rooms={"The Frozen Gate": room(rect(60, 106, 100, 126, 3), "snow", edge=_ICE), "The Warden's Hall": room(lobes((80, 90, 26, 13), (56, 88, 10, 8), (104, 88, 10, 8)), "rune", edge=_ICE),
               "The Crystal Gallery": room(rect(12, 58, 148, 77, 3), "crys", "wall_c", edge=_CRYS), "The Shard Nursery": room(lobes((30, 36, 20, 15), (16, 45, 9, 8)), "geode", "wall_c", edge=_CRYS),
               "The Rime Walk": room(rect(28, 8, 114, 22, 2), "ice", edge=_ICE), "Neltheria's Study": room(lobes((128, 38, 22, 14), (146, 45, 9, 7)), "rune", edge=[("ud_specimen_rack", 4), ("bbc_bookshelf", 4), ("ab_quench_tank", 3), ("ud_frozen_crate", 2)]),
               "_stair": room(rect(144, 6, 156, 18, 2), "ice")},
        links=[([(80, 112), (80, 96)], 11, "snow"), ([(80, 84), (80, 70)], 12, "rune"), ([(24, 64), (24, 46)], 10, "crys"), ([(36, 30), (40, 14)], 9, "ice"), ([(106, 16), (124, 32)], 10, "ice"), ([(140, 32), (150, 14)], 8, "ice")],
        pools=[(58, 91, 5.5, 3.2, 0), (102, 91, 5.5, 3.2, 0)], water=(UD + "ice_cracked", .92, UD + "frozen_water", 1.0), glows=[("pool", (90, 160, 230), 2.4, .34)],
        floors={"snow": (UD + "snow_pack", .86), "rune": (UD + "rune_floor", 1.0), "crys": (UD + "crystal_floor_c", .92), "geode": (UD + "crystal_floor_v", .92), "ice": (UD + "ice_floor", .90)},
        walls={"wall": (UD + "ice_wall", .84), "wall_c": (UD + "crystal_wall_c", .80)}, cfg=dict(ao=0.42, lip_col=(0.75, 0.90, 1.0), deep_dark=0.40, foam_col=(225, 240, 255)),
        bosses=[(80, 86, "Frostwarden Ylthas"), (28, 34, "The Shardmother"), (130, 35, "Arcanist Neltheria")], final="Arcanist Neltheria", chests=[(144, 70), (15, 68), (32, 12)], bits=[("ps_snow_boulder", 1), ("den_rock_rubble", 1)],
        packs=[(58, [(74, 118, "Mazthoril Frostguard"), (86, 118, "Mazthoril Frostguard"), (80, 114, "Rime Elemental")]), (58, [(62, 90, "Mazthoril Frostguard"), (98, 90, "Azure Spellweaver")]),
               (59, [(30, 70, "Mazthoril Crystal Guardian"), (40, 66, "Rime Elemental"), (40, 74, "Clutch Whelp")]), (59, [(66, 70, "Azure Spellweaver"), (70, 66, "Clutch Whelp"), (70, 74, "Clutch Whelp")]),
               (59, [(96, 70, "Mazthoril Frostguard"), (92, 66, "Mazthoril Crystal Guardian")]), (59, [(116, 70, "Azure Spellweaver"), (130, 70, "Rime Elemental"), (130, 66, "Clutch Whelp")]),
               (59, [(18, 46, "Mazthoril Crystal Guardian"), (38, 42, "Mazthoril Crystal Guardian")]), (59, [(50, 16, "Rime Elemental"), (60, 14, "Azure Spellweaver")]),
               (59, [(90, 16, "Mazthoril Frostguard"), (100, 14, "Mazthoril Frostguard"), (96, 18, "Rime Elemental")]), (59, [(118, 42, "Azure Spellweaver"), (142, 42, "Azure Spellweaver")])],
        dressing=_cold + _pillars + [("ud_rune_stone", 70, 96, 5, "core"), ("ud_rune_stone", 90, 96, 5, "core"), ("ud_crystal_float", 28, 46, 5, "core"), ("ud_crystal_float", 18, 38, 4, "core"), ("ud_crystal_float", 40, 38, 4, "core"),
                                     ("ps_frozen_waterfall", 70, 12, 6, "wall"), ("ps_frozen_waterfall", 90, 12, 6, "wall"),
                                     # what she's been working on
                                     ("ud_field_desk", 130, 44, 4, "core"), ("ab_quench_tank", 118, 40, 4, "core"), ("wd_glow_egg", 134, 28, 3, "core"), ("ud_survey_tripod", 124, 46, 4, "core"), ("bbc_warlock_desk", 144, 46, 3, "core")]),
    LAIR: dict(
        region=REGION, slug="mazthoril_lair", baked=BAKED[LAIR], seed=652, size=(150, 120), door=STAIR_UP[LAIR], start=(20, 6), more_doors=[FAST_EXIT[LAIR]], desc=DESC[LAIR],
        rooms={"The Melt Steps": room(rect(6, 4, 38, 27, 2), "frost", edge=_ICE), "The Hoard": room(lobes((74, 38, 31, 17), (46, 45, 13, 10)), "gold", edge=[("vz_treasure_pile", 4), ("ud_crystal_cyan", 4), ("vz_treasure_pile", 3), ("ps_ice_boulder_frozen", 4)]),
               "The Clutch Cavern": room(lobes((86, 91, 44, 22), (126, 92, 13, 10)), "ice", "wall_c", edge=[("ps_glacier_seracs", 6), ("ud_crystal_spire", 5), ("ud_ice_stalagmites", 5)])},
        links=[([(30, 18), (50, 40)], 11, "frost"), ([(78, 46), (84, 76)], 13, "frost"), ([(128, 92), (147, 92)], 8, "ice"), ([(40, 50), (20, 64)], 8, "frost")],
        pools=[(46, 38, 4.5, 2.8, 0), (98, 42, 5, 3, 0)], water=(UD + "ice_cracked", .92, UD + "pool_deep", 1.0), glows=[("pool", (70, 130, 200), 2.2, .32)],
        floors={"frost": (UD + "frost_rock", .92), "gold": (UD + "crystal_floor_c", .84), "ice": (UD + "ice_floor", .56)}, walls={"wall": (UD + "frost_wall", .82), "wall_c": (UD + "ice_wall", .56)},
        cfg=dict(ao=0.45, lip_col=(0.75, 0.90, 1.0), deep_dark=0.45, foam_col=(225, 240, 255)),
        bosses=[(72, 34, "Hoardkeeper Rimescale"), (86, 82, "Azurmaw, Eldest of Mazthoril")], final="Azurmaw, Eldest of Mazthoril", chests=[(94, 30), (18, 66)], bits=[("ps_snow_boulder", 1), ("den_rock_rubble", 1)],
        packs=[(59, [(14, 14, "Clutch Whelp"), (24, 18, "Clutch Whelp"), (20, 13, "Rime Elemental")]), (60, [(50, 44, "Hoard Drake"), (58, 36, "Mazthoril Frostguard")]), (60, [(90, 34, "Hoard Drake"), (84, 48, "Azure Spellweaver"), (88, 44, "Clutch Whelp")]),
               (60, [(62, 84, "Mazthoril Frostguard"), (54, 90, "Mazthoril Frostguard"), (54, 98, "Azure Spellweaver")]), (60, [(116, 86, "Hoard Drake"), (118, 96, "Clutch Whelp"), (120, 92, "Clutch Whelp")]), (60, [(92, 106, "Mazthoril Crystal Guardian"), (80, 106, "Rime Elemental")])],
        dressing=[("mz_frozen_eggs", 86, 99, 6, "core"), ("mz_frozen_eggs", 77, 100, 4, "core"), ("mz_frozen_eggs", 95, 100, 4, "core"), ("moj_bedrolls", 81, 104, 2, False), ("si_rug_cushions", 91, 104, 2, False), ("dh_bedrolls", 86, 93, 2, False)] + _fires + [
            ("sk_cold_brazier", 13, 10, 4, "core"), ("sk_cold_brazier", 28, 10, 4, "core"), ("vz_treasure_pile", 62, 42, 5, "core"), ("vz_treasure_pile", 82, 41, 5, "core"), ("vz_treasure_pile", 72, 49, 5, "core"), ("ps_mammoth_skull", 60, 28, 5, "core"),
            ("ud_frozen_crate", 56, 47, 3, "core"), ("ud_frozen_crate", 100, 36, 3, "core"), ("ps_frozen_waterfall", 74, 25, 7, "wall")]),
    DWG: dict(
        region=REGION, slug="darkwhisper_gorge", baked=BAKED[DWG], seed=653, size=(170, 120), door=DOOR[DWG], start=(85, 114), more_doors=[STAIR_DOWN[DWG]], desc=DESC[DWG],
        rooms={"The Broken Seal": room(rect(60, 92, 110, 116, 3), "seal", edge=[("ps_broken_wardstone", 4), ("rf_fallen_pillar", 4), ("fw_highborne_column", 5), ("fw_fel_crystals", 3)]), "The Whispering Narrows": room(lobes((64, 80, 15, 10), (48, 67, 15, 10)), "ash", edge=_ROCK),
               "The Whisperer's Hollow": room(lobes((28, 47, 20, 14), (13, 56, 8, 7), (46, 40, 9, 7)), "fel", "wall_o", edge=_FEL), "The Fel-Lit Ledge": room(rect(50, 25, 94, 38, 2), "basalt", edge=_ROCK),
               "The Pit": room(lobes((118, 43, 31, 21), (142, 55, 11, 9)), "fel", "wall_o", edge=_FEL), "_stair": room(rect(144, 10, 156, 22, 2), "basalt")},
        links=[([(80, 100), (66, 84)], 11, "ash"), ([(40, 64), (30, 52)], 10, "ash"), ([(44, 38), (58, 32)], 9, "basalt"), ([(88, 32), (102, 36)], 11, "basalt"), ([(134, 34), (150, 18)], 8, "basalt")],
        pools=[(120, 49, 14, 7.5, 0)], solid_pools=True, water=(ST + "obsidian", .60, AV + "fel_pool_water", 1.0), glows=[("pool", (100, 210, 45), 3.4, .52)],
        floors={"seal": (UD + "rune_floor", .74), "ash": (CS + "rf_ash_floor_a", .86), "fel": (AV + "fel_earth", .92), "basalt": (ST + "basalt", .70)}, walls={"wall": (ST + "basalt_cliff", .74), "wall_o": (CS + "rf_obsidian_wall_a", .80)},
        cfg=dict(ao=0.50, lip_col=(0.60, 0.85, 0.45), deep_dark=0.42, foam_col=(200, 230, 150)),
        bosses=[(85, 101, "Gatewarden Zhaarok"), (30, 45, "The Whisperer"), (114, 34, "Grothak the Pit-Fed")], final="Grothak the Pit-Fed", chests=[(144, 58), (64, 110), (12, 58)], bits=[("den_rock_rubble", 1), ("bone_pile", 2)],
        packs=[(60, [(74, 108, "Seal-Breaker Felguard"), (96, 108, "Seal-Breaker Felguard"), (85, 109, "Rift Imp")]), (60, [(58, 82, "Whispering Eredar"), (64, 78, "Rift Imp"), (68, 82, "Rift Imp")]), (60, [(46, 68, "Pit Felhound"), (54, 64, "Pit Felhound"), (50, 71, "Whispering Eredar")]),
               (60, [(38, 54, "Whispering Eredar"), (18, 54, "Seal-Breaker Felguard")]), (60, [(62, 33, "Rift Doomguard"), (72, 31, "Rift Imp"), (70, 35, "Rift Imp")]), (60, [(86, 33, "Pit Felhound"), (91, 31, "Seal-Breaker Felguard")]), (60, [(100, 48, "Rift Doomguard"), (138, 46, "Pit Felhound"), (134, 38, "Pit Felhound")])],
        dressing=_chairs + [("ps_wardstone", 72, 97, 6, "core"), ("ps_broken_wardstone", 98, 97, 6, "core"), ("ps_broken_wardstone", 76, 111, 4, "core"), ("ps_broken_wardstone", 94, 111, 4, "core"), ("fw_summoning_dais", 24, 54, 5, "core"), ("fw_fel_brazier", 18, 42, 4, "core"), ("fw_fel_brazier", 40, 44, 4, "core"),
                            ("fw_fel_brazier", 60, 37, 4, "core"), ("fw_fel_brazier", 82, 37, 4, "core"), ("fw_shard_cage", 98, 34, 5, "core"), ("fw_shard_cage", 134, 32, 5, "core"), ("bone_pile", 108, 40, 3, "core"), ("bone_pile", 122, 38, 3, "core"), ("fw_infernal_crater", 142, 52, 4, "core")]),
    RIFT: dict(
        region=REGION, slug="darkwhisper_rift", baked=BAKED[RIFT], seed=654, size=(150, 130), door=STAIR_UP[RIFT], start=(20, 6), more_doors=[FAST_EXIT[RIFT]], desc=DESC[RIFT],
        rooms={"The Rift's Edge": room(rect(6, 4, 42, 28, 2), "basalt", edge=_ROCK), "The Watcher's Chains": room(lobes((78, 27, 27, 18), (102, 34, 10, 9)), "seal", edge=[("ps_broken_wardstone", 5), ("bbc_chains", 4), ("fw_fallen_statue", 4), ("bbc_chains", 4)]),
               "_doors": room(rect(66, 44, 84, 92, 0), "paving", edge=[]), "The Breach": room(lobes((75, 106, 44, 19), (120, 102, 15, 10)), "rift", "wall_o", edge=_FEL)},
        links=[([(36, 18), (58, 24)], 10, "basalt"), ([(75, 34), (75, 100)], 13, "paving"), ([(124, 101), (147, 100)], 8, "rift"), ([(98, 38), (116, 52)], 8, "basalt")],
        pools=[(75, 117, 26, 5, 0)], solid_pools=True, water=(ST + "obsidian", .60, AV + "fel_pool_water", 1.05), glows=[("pool", (105, 215, 45), 4.0, .60)],
        floors={"basalt": (ST + "basalt", .70), "seal": (UD + "rune_floor", .74), "paving": (UD + "dalaran_cracked", .60), "rift": (AV + "corrupt_ground", .72)}, walls={"wall": (ST + "basalt_cliff", .70), "wall_o": (CS + "rf_obsidian_wall_a", .78)},
        cfg=dict(ao=0.52, lip_col=(0.60, 0.85, 0.45), deep_dark=0.42, foam_col=(200, 230, 150)),
        bosses=[(76, 23, "The Bound Watcher"), (75, 100, "Lord Ixarath, Breaker of Seals")], final="Lord Ixarath, Breaker of Seals", chests=[(114, 50), (36, 106)], bits=[("den_rock_rubble", 1), ("bone_pile", 2)],
        packs=[(60, [(14, 18, "Rift Imp"), (26, 22, "Rift Imp"), (32, 16, "Seal-Breaker Felguard")]), (60, [(58, 30, "Fallen Watcher"), (62, 24, "Whispering Eredar")]), (60, [(96, 28, "Fallen Watcher"), (92, 34, "Fallen Watcher"), (99, 34, "Rift Imp")]),
               (60, [(72, 58, "Seal-Breaker Felguard"), (78, 59, "Whispering Eredar"), (75, 57, "Rift Imp")]), (60, [(72, 79, "Pit Felhound"), (78, 80, "Pit Felhound"), (75, 78, "Rift Doomguard")]), (60, [(46, 100, "Rift Doomguard"), (50, 106, "Seal-Breaker Felguard"), (44, 107, "Pit Felhound")]),
               (60, [(104, 98, "Rift Doomguard"), (102, 105, "Whispering Eredar"), (108, 104, "Pit Felhound")]), (60, [(124, 102, "Seal-Breaker Felguard"), (122, 97, "Rift Imp")])],
        dressing=_doors + [("ps_wardstone", 66, 20, 6, "core"), ("ps_wardstone", 87, 20, 6, "core"), ("bbc_chains", 70, 27, 4, "core"), ("bbc_chains", 83, 27, 4, "core"), ("fw_summoning_dais", 76, 32, 5, False), ("fw_shard_cage", 14, 12, 5, "core"),
                           ("fw_fel_obelisk", 56, 98, 7, "core"), ("fw_fel_obelisk", 94, 98, 7, "core"), ("fw_demon_portal", 75, 113, 8, "wall"), ("fw_infernal_crater", 120, 107, 4, "core"), ("fw_infernal_crater", 40, 108, 4, "core")]),
}
KIT = CaveKit("winterspring_dungeons", PLANS)
BOSSES = KIT.BOSSES


def build_floor(name):
    return KIT.build(name)


def generate_floor(name):
    return KIT.generate(name)


def _trash(name):
    """The packs as (x, y, creature, level), for tools/build_winterspring_dungeons_content.py."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLANS[name]["packs"]]


if __name__ == "__main__":
    for n in FLOORS:
        z = generate_floor(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns))
