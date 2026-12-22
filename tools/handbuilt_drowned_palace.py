"""
Hand-built THE DROWNED PALACE, levels 59-60: Azshara's second dungeon, Queen Azshara's palace in Zin-Azshari, its door
at the head of the Drowned Court off East Azshara's shore (docs/azshara_brief.md). Two floors, two maps, one dungeon.

Kyle, 18 Nov 2026, picking it: the name "The Drowned Palace"; "Naga up, ghosts down" (the naga hold the flooded halls,
the Highborne dead keep the vault under them); and the set piece "Sunken palace, dry vault": the first floor is the
palace half fallen into the sea, its halls cut by deep channels you cross on fallen columns, and the second is a dry
air pocket under the sea, gold and violet and untouched, held up by the queen's wards, with Azshara's empty throne at
the end. On the second floor the walls ARE the sea: beyond the wards there's nothing but deep water.

THE FLOODED HALLS (180x150), 59-60: the naga's. In at the bottom from the Drowned Court, out by the flooded stair.
    the Sunken Gate -> the Siren's Court (Lady Ssiriss on her coral dais in the pool, one fallen column out to her)
    -> the Collapsed Gallery (a long hall gone into the sea: three ledges and two fallen columns, back and forth across
    the channel) -> the Drowned Archive (the Drowned Chamberlain among the swollen shelves) -> the Throne of Tides
    (Tidelord Vashj'ren on the coral throne, a moat round it) -> the flooded stair down
        1 Lady Ssiriss             a four-armed siren queen: charms and drowns
        2 The Drowned Chamberlain  the palace steward, still keeping the ledger: locks you in, collects
        3 Tidelord Vashj'ren       the naga warlord: the tide comes in with him

THE QUEEN'S VAULT (170x140), 59-60: the Highborne dead's.
    the Air Pocket -> the Moonguard Processional (the Moonguard Revenant at its end) -> the Arcanum (Magistrix Elaria
    the Undying at the cracked well) -> the Hall of Mirrors and the treasuries -> the Queen's Throne Room (the Echo of
    the Queen before Azshara's empty throne) -> the fast exit up to the Drowned Court
        4 The Moonguard Revenant   the queen's knight, drowned in its armour: shield wall, then the charge
        5 Magistrix Elaria         the sorceress at the well: blue fire, and she drinks the well to heal
        6 Echo of the Queen        moonlight and water in the queen's shape: calls her court, then the sea

Rebuilt 22 Dec 2026 (Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"):
the same rooms, bosses, fights, loot and quests on tools/cave_kit.py. The fallen columns were three tiles wide and they're seven. What you
remember: upstairs, dinner's still laid the whole length of the Collapsed Gallery, and the sea's come up through the middle of the table. Downstairs,
there's ten thousand years of presents heaped round the empty throne, and nobody's opened one.

HARD CONTRACTS (world/portal_manager.py)
  (90,149) <-> East Azshara (178,92), the Vault door in the Drowned Court
  STAIR_DOWN (162,12) on the Flooded Halls <-> STAIR_UP (20,2) on the Queen's Vault
  FAST_EXIT (164,117) on the Queen's Vault -> East Azshara, past the Echo of the Queen
"""
from tools.cave_kit import CaveKit, lobes, rect, room

NAME = "The Drowned Palace"
HALLS, VAULT = NAME, "The Drowned Palace: The Queen's Vault"
FLOORS = (HALLS, VAULT)
BAKED = {HALLS: "assets/tiles/azshara/baked_drowned_halls", VAULT: "assets/tiles/azshara/baked_queens_vault"}
REGION = "East Azshara"
DOOR, STAIR_DOWN, STAIR_UP, FAST_EXIT = (90, 149), (162, 12), (20, 2), (164, 117)
AZ = "azshara/ground/az_"

_WET = [("az_barnacle_statue", 5), ("sea_barnacle_rock", 3), ("dm_column_r", 5), ("sea_kelp_clump", 4), ("az_coral_cluster", 4)]
_SEA = [("az_coral_cluster", 4), ("sea_table_coral", 3), ("kf_kelp_stalk", 5), ("sea_sea_fan", 4)]
_SHELVES = [("vz_drowned_shelf", 5), ("vz_drowned_shelf", 5), ("dm_reading_desk", 3), ("sea_kelp_clump", 4)]
#: dinner, laid from one end of the gallery to the other, with the sea through the middle of it
_dinner = [("dm_banquet_w", 43, y, 3, "core") for y in (78, 84, 90, 96, 106)] + [("dm_chair", x, y, 2, "core") for y in (81, 87, 93) for x in (39, 47)] + \
          [("dm_banquet_w", 17, y, 3, "core") for y in (62, 68, 74, 86)] + [("dm_chair", x, y, 2, "core") for y in (65, 71) for x in (13, 21)] + [("dm_banquet_r", 43, y, 3, "core") for y in (62,)] + [("dm_chair", 39, 66, 2, "core")]
#: what's been brought her
_presents = [(n, x, y, h, "core") for n, x, y, h in (
    ("dm_tribute_chest", 138, 110, 3), ("vz_treasure_pile", 144, 107, 5), ("az_relic_crate", 151, 108, 4), ("dm_tribute_chest", 155, 111, 3), ("ae_belongings", 138, 127, 4), ("vz_treasure_pile", 145, 129, 5), ("dm_tribute_chest", 151, 128, 3), ("az_relic_crate", 155, 124, 4),
    ("dm_tribute_chest", 130, 107, 3), ("az_relic_crate", 130, 130, 4), ("vz_treasure_pile", 124, 107, 4), ("ae_belongings", 123, 130, 4), ("dm_tribute_chest", 116, 106, 3), ("dm_tribute_chest", 115, 130, 3), ("az_relic_crate", 107, 107, 3), ("dm_harp", 137, 104, 4), ("dm_orrery", 137, 133, 4))]
PLANS = {
    HALLS: dict(
        region=REGION, slug="drowned_halls", baked=BAKED[HALLS], seed=691, size=(180, 150), door=DOOR, start=(90, 143), more_doors=[STAIR_DOWN],
        desc="Queen Azshara's palace in Zin-Azshari, half fallen into the sea. The naga hold its flooded halls.",
        rooms={"_under_gallery": room(rect(8, 36, 52, 114), "sea", edge=[]), "_under_tides": room(lobes((120, 30, 40, 24)), "sea", edge=[]),
               "The Sunken Gate": room(rect(64, 119, 116, 145, 3), "barnacle", edge=_WET), "_basin_w": room(lobes((77, 132, 5, 6)), "sea", edge=[]), "_basin_e": room(lobes((103, 132, 5, 6)), "sea", edge=[]),
               "The Siren's Court": room(lobes((90, 93, 32, 20)), "mosaic", edge=_WET), "_pool": room(lobes((90, 92, 22, 12)), "sea", edge=[]), "_dais": room(lobes((90, 90, 10, 6.5)), "coral", edge=[]), "_column": room(rect(86, 92, 94, 108), "marble", edge=[]),
               "_ledge_e": room(rect(36, 73, 52, 114), "seaweed", edge=[]), "_ledge_w": room(rect(8, 53, 25, 91), "seaweed", edge=[]), "_ledge_n": room(rect(36, 36, 52, 67), "seaweed", edge=[]), "_landing": room(rect(8, 36, 52, 47), "seaweed", edge=[]),
               "The Drowned Archive": room(rect(6, 5, 66, 32, 2), "kelp", edge=_SHELVES), "_isle": room(lobes((120, 27, 15, 10)), "coral", edge=_SEA), "_near": room(lobes((87, 25, 10, 9)), "marble", edge=_SEA), "_far": room(lobes((153, 23, 10, 9)), "marble", edge=_SEA)},
        areas={"The Collapsed Gallery": (8, 36, 52, 114), "The Throne of Tides": (78, 6, 160, 54)},
        links=[([(90, 126), (90, 106)], 11, "barnacle"), ([(66, 100), (44, 100)], 9, "marble"), ([(44, 80), (16, 80)], 7, "marble"), ([(16, 58), (44, 58)], 7, "marble"), ([(26, 40), (26, 24)], 11, "kelp"), ([(60, 18), (88, 24)], 10, "kelp"), ([(88, 27), (120, 27)], 7, "marble"),
               ([(120, 27), (153, 23)], 7, "marble"), ([(153, 22), (162, 12)], 8, "marble")],
        solid_floors=("sea",), glows=[("sea", (40, 130, 150), 2.6, .24)],
        floors={"sea": (AZ + "sea_deep", .92), "marble": (AZ + "wet_marble", .92), "barnacle": (AZ + "barnacle_marble", .86), "mosaic": (AZ + "drowned_mosaic", .92), "seaweed": (AZ + "seaweed_marble", .88), "kelp": (AZ + "kelp_floor", .84), "coral": (AZ + "coral_stone", .92)},
        walls={"wall": (AZ + "tidepool_rock", .55)}, cfg=dict(ao=0.46, lip_col=(0.70, 0.90, 0.95), deep_dark=0.42),
        bosses=[(90, 90, "Lady Ssiriss"), (35, 14, "The Drowned Chamberlain"), (120, 25, "Tidelord Vashj'ren")], final="Tidelord Vashj'ren", chests=[(68, 92), (12, 57), (158, 26)], bits=[("sea_sea_stars", 1), ("den_rock_rubble", 1)],
        packs=[
            (59, [(82, 136, "Zin-Azshari Myrmidon"), (98, 136, "Zin-Azshari Myrmidon"), (90, 130, "Zin-Azshari Siren")]),
            (59, [(80, 124, "Zin-Azshari Royal Guard"), (100, 124, "Zin-Azshari Tidecaller")]),
            (59, [(70, 100, "Zin-Azshari Siren"), (72, 92, "Zin-Azshari Siren"), (68, 96, "Zin-Azshari Royal Guard")]),
            (59, [(110, 100, "Zin-Azshari Myrmidon"), (110, 92, "Drowned Highborne"), (112, 96, "Zin-Azshari Tidecaller")]),
            (60, [(90, 84, "Zin-Azshari Royal Guard"), (82, 84, "Zin-Azshari Siren")]),
            (59, [(42, 100, "Hydra Spawn"), (42, 92, "Hydra Spawn"), (42, 86, "Zin-Azshari Tidecaller")]),
            (60, [(18, 74, "Zin-Azshari Myrmidon"), (18, 66, "Drowned Highborne"), (18, 60, "Zin-Azshari Siren")]),
            (60, [(42, 50, "Zin-Azshari Royal Guard"), (42, 44, "Hydra Spawn")]),
            (60, [(20, 22, "Drowned Highborne"), (24, 18, "Drowned Highborne"), (16, 18, "Zin-Azshari Tidecaller")]),
            (60, [(48, 22, "Drowned Highborne"), (52, 16, "Zin-Azshari Siren"), (44, 18, "Drowned Highborne")]),
            (60, [(88, 22, "Zin-Azshari Royal Guard"), (92, 26, "Zin-Azshari Royal Guard"), (86, 18, "Zin-Azshari Tidecaller")]),
            (60, [(114, 32, "Zin-Azshari Myrmidon"), (122, 32, "Hydra Spawn"), (118, 33, "Zin-Azshari Siren")]),
            (60, [(148, 22, "Zin-Azshari Royal Guard"), (150, 20, "Zin-Azshari Myrmidon")]),
        ],
        dressing=_dinner + [("vz_flooded_stair", 90, 139, 6, False), ("vz_drowned_colonnade", 71, 123, 6, "core"), ("vz_drowned_colonnade", 109, 123, 6, "core"), ("az_naga_banner", 82, 122, 5, "core"), ("az_naga_banner", 99, 122, 5, "core"),
                            ("vz_coral_throne", 90, 88, 5, "core"), ("vz_fallen_chandelier", 74, 107, 5, "core"), ("vz_naga_shrine", 113, 84, 5, "core"), ("vz_naga_shrine", 67, 84, 5, "core"), ("az_giant_clam", 80, 77, 4, "core"), ("az_giant_clam", 100, 77, 4, "core"),
                            ("vz_drowned_shelf", 20, 20, 5, "core"), ("vz_drowned_shelf", 48, 20, 5, "core"), ("vz_drowned_shelf", 34, 28, 5, "core"), ("dm_reading_desk", 35, 10, 4, "core"), ("dm_stopped_clock", 28, 9, 5, "core"), ("dm_stopped_clock", 43, 9, 5, "core"),
                            ("dc_throne_door", 120, 20, 6, "core"), ("vz_coral_throne", 120, 23, 6, "core"), ("dc_sythara_statue", 110, 24, 6, "core"), ("dc_sythara_statue", 130, 24, 6, "core"), ("vz_naga_shrine", 87, 20, 5, "core"), ("vz_naga_shrine", 150, 17, 5, "core"),
                            # what's sticking up out of the sea
                            ("az_drowned_spire", 30, 72, 7, "wall"), ("dm_column_r", 30, 98, 6, "wall"), ("dm_column_r", 31, 52, 5, "wall"), ("az_drowned_spire", 103, 44, 7, "wall"), ("az_drowned_obelisk", 136, 45, 7, "wall"), ("dm_column_r", 104, 14, 6, "wall"), ("dm_column_r", 138, 13, 6, "wall"), ("vz_fallen_chandelier", 29, 86, 4, "wall")]),
    VAULT: dict(
        region=REGION, slug="queens_vault", baked=BAKED[VAULT], seed=692, size=(170, 140), door=STAIR_UP, start=(20, 6), more_doors=[FAST_EXIT],
        desc="A dry vault under the sea, held up by the queen's wards, gold and violet and untouched. The Highborne dead still keep it for her.",
        rooms={"The Air Pocket": room(rect(4, 3, 38, 28, 2), "wet", edge=[("dm_planter_w", 3), ("az_coral_cluster", 4), ("dm_column_w", 5)]), "The Moonguard Processional": room(rect(42, 6, 138, 28, 2), "moon", edge=[]),
               "The Arcanum": room(lobes((122, 64, 31, 20)), "violet", edge=[("vz_artifact_pedestal", 4), ("dm_pylon_live", 5), ("az_arcane_crystal", 4), ("dm_bookcase", 5)]), "The Hall of Mirrors": room(rect(24, 49, 90, 77, 2), "slab", edge=[]),
               "The Queen's Throne Room": room(rect(12, 98, 158, 136, 4), "paving", edge=[]), "_t1": room(rect(22, 82, 42, 94, 1), "slab", edge=[]), "_t2": room(rect(68, 82, 88, 94, 1), "slab", edge=[]), "_t3": room(rect(142, 34, 158, 46, 1), "violet", edge=[])},
        links=[([(32, 16), (50, 16)], 11, "wet"), ([(126, 22), (124, 50)], 12, "moon"), ([(100, 64), (82, 64)], 11, "violet"), ([(55, 68), (55, 106)], 12, "slab"), ([(150, 117), (164, 117)], 8, "paving"), ([(32, 74), (32, 86)], 6, "slab"), ([(78, 74), (78, 86)], 6, "slab"), ([(138, 54), (148, 42)], 6, "violet")],
        pools=[(122, 68, 9, 5.5, 0)], solid_pools=True, water=(AZ + "wet_marble", .9, AZ + "arcane_water", 1.0), glows=[("pool", (120, 120, 255), 3.0, .46)],
        floors={"wet": (AZ + "wet_marble", .90), "moon": (AZ + "moon_mosaic", .92), "violet": (AZ + "violet_tile", .90), "slab": (AZ + "plaza_slab", .84), "paving": (AZ + "highborne_paving", .88)}, walls={"wall": (AZ + "sea_deep", .86)},
        cfg=dict(ao=0.35, lip_col=(0.75, 0.95, 1.0), deep_dark=0.55),
        bosses=[(126, 17, "The Moonguard Revenant"), (122, 55, "Magistrix Elaria the Undying"), (140, 117, "Echo of the Queen")], final="Echo of the Queen", chests=[(28, 90), (82, 90), (152, 38)], bits=[],
        packs=[
            (59, [(14, 18, "Vault Hound"), (24, 20, "Vault Hound"), (20, 16, "Tormented Courtier")]),
            (59, [(50, 16, "Moonguard Sentinel"), (52, 20, "Moonguard Sentinel"), (48, 12, "Highborne Spellbinder")]),
            (60, [(82, 16, "Moonguard Sentinel"), (84, 20, "Queen's Handmaiden"), (80, 12, "Tormented Courtier")]),
            (60, [(102, 16, "Arcane Sentry"), (104, 20, "Moonguard Sentinel")]),
            (60, [(104, 66, "Mana Wyrm"), (106, 72, "Mana Wyrm"), (100, 64, "Highborne Spellbinder")]),
            (60, [(138, 66, "Ley Beast"), (136, 74, "Arcane Sentry"), (140, 60, "Highborne Spellbinder")]),
            (60, [(122, 78, "Arcane Sentry"), (116, 80, "Mana Wyrm")]),
            (60, [(70, 62, "Queen's Handmaiden"), (74, 66, "Tormented Courtier"), (66, 66, "Highborne Spellbinder")]),
            (60, [(40, 64, "Moonguard Sentinel"), (44, 68, "Vault Hound"), (36, 60, "Queen's Handmaiden")]),
            (60, [(40, 112, "Moonguard Sentinel"), (40, 122, "Moonguard Sentinel"), (34, 117, "Highborne Spellbinder")]),
            (60, [(82, 110, "Queen's Handmaiden"), (82, 124, "Tormented Courtier"), (88, 117, "Arcane Sentry")]),
            (60, [(112, 112, "Moonguard Sentinel"), (112, 122, "Ley Beast"), (118, 117, "Queen's Handmaiden")]),
        ],
        dressing=_presents + [("vz_vault_door", 20, 11, 6, "core"), *[("az_noble_statue", x, y, 6, "core") for x in (54, 70, 86, 102) for y in (12, 27)], *[("dm_lamp_w", x, y, 5, "core") for x in (62, 78, 94, 110) for y in (12, 27)],
                              ("vz_ancient_well", 122, 77, 6, "core"), ("dm_orrery", 106, 54, 5, "core"), ("dm_reading_desk", 138, 54, 4, "core"),
                              # the mirrors, and a chair in front of every one
                              *[("vz_water_mirror", x, 55, 6, "core") for x in (32, 44, 56, 68, 80)], *[("dm_chair", x, 60, 2, "core") for x in (32, 44, 56, 68, 80)], *[("dm_candelabrum", x, 75, 4, "core") for x in (40, 68, 86)], ("dm_harp", 28, 73, 4, "core"),
                              ("vz_treasure_pile", 36, 88, 5, "core"), ("vz_treasure_pile", 74, 88, 5, "core"), ("vz_treasure_pile", 148, 41, 4, "core"), ("dm_tribute_chest", 25, 86, 3, "core"), ("dm_tribute_chest", 85, 86, 3, "core"),
                              ("vz_queens_throne", 149, 118, 9, "core"), *[("dm_column_w", x, y, 7, "core") for x in (22, 40, 72, 88, 104) for y in (106, 133)], *[("dm_lamp_w", x, y, 5, "core") for x in (31, 64, 80, 96) for y in (106, 133)], ("dm_fountain_w", 28, 119, 6, "core")]),
}
KIT = CaveKit("drowned_palace", PLANS)
BOSSES = KIT.BOSSES


def build_floor(name):
    return KIT.build(name)


def generate_floor(name):
    return KIT.generate(name)


def _trash(name):
    """The packs as (x, y, creature, level), for tools/build_drowned_palace_content.py."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLANS[name]["packs"]]


if __name__ == "__main__":
    for n in FLOORS:
        z = generate_floor(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in KIT.E.SKIPPED if k[0] == n])
