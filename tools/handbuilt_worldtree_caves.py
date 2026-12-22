"""
Hand-built caves of the World Tree and Aurelion's sky (docs/worldtree_brief.md). Caves, not dungeons: bosses pinned by the map, trash
rolled from the cave's own table (zone.fixed_spawns = False). Kyle, 20 and 21 Nov 2026: "remember that this is high level zone - so
multiple floors are okay", "hallway simulators are boring and uninspired". Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

  THE GOLEM VAULT     under the Golem Fields, 50-51, first floor of two. What you remember: an army of golems laid out in rows, and there's one
                      missing from the front rank.
  THE STORM-WELL      its second floor, 51. What you remember: the storm. It's in the floor, going round, and he's stood in the middle of it
                      on the end of four bridges.
  THE HEARTHDEEP      under the Threefold Forge, 58-59, first floor of two. What you remember: the table over the Confluence. It's got a
                      bench for giants, chairs for people and perches for whatever had wings, and they all ate at it.
  THE WELLSPRING      its second floor, 59. What you remember: there's a marker at the head of every seedbed, like you'd do for beans.
  THE HOLLOW ENGINE   on the Dead Engines, 58-59. What you remember: the Governor's laid out the whole crew's tools for the morning shift.
  THE KNOTHOLLOW      off the Lower Boughs, 44-45. What you remember: there's a whole branch inside the tree, with the leaves still on, that
                      came down and got grown over.
  SHRIEKHOLLOW        off the Middle Boughs, 45-47. What you remember: a shaft you can see the forest floor through, and wind chimes all
                      round it that the harpies have made out of what people were carrying.

The old modules (handbuilt_golem_vault.py and so on) hand these on under the names they've always had, with `hand_on`.
HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan, and the two Deep Stairs (DOWN).
THE BUILDING is tools/cave_kit.py.
"""
import math

from tools.cave_kit import CaveKit, lobes, rect, room

VAULT, WELL, HEARTH, SPRING, ENGINE, KNOT, SHRIEK = ("The Golem Vault", "The Storm-Well", "The Hearthdeep", "The Wellspring", "The Hollow Engine",
                                                     "The Knothollow", "Shriekhollow")
CAVES = (VAULT, WELL, HEARTH, SPRING, ENGINE, KNOT, SHRIEK)
SLUG = {VAULT: "golem_vault", WELL: "storm_well", HEARTH: "hearthdeep", SPRING: "wellspring", ENGINE: "hollow_engine", KNOT: "knothollow", SHRIEK: "shriekhollow"}
BAKED = {n: f"assets/tiles/{'worldtree' if n in (KNOT, SHRIEK) else 'sky'}/baked_{SLUG[n]}" for n in CAVES}
PARENT = {VAULT: "The Celestial Expanse", WELL: "The Celestial Expanse", HEARTH: "The Fading Firmament", SPRING: "The Fading Firmament",
          ENGINE: "The Fading Firmament", KNOT: "The Lower Boughs", SHRIEK: "The Middle Boughs"}
#: the Deep Stairs, on down to the second floors: (the stair's tile, where you stand when you've come back up it)
DOWN = {VAULT: ((70, 141), (70, 137)), HEARTH: ((74, 145), (74, 141))}
SK, WT, CS = "sky/ground/", "worldtree/ground/", "caelora/ground/"


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, **kw)


#: the army: three ranks either side of the aisle, and nobody in the front rank's fourth place
_ranks = [("sk_dormant_golem", x, y, 4, "core") for y in (21, 31, 41) for x in (22, 32, 42, 52, 88, 98, 108, 118) if (x, y) != (98, 41)]
P_VAULT = _plan(
    VAULT, 1201, size=(140, 142), more_doors=[DOWN[VAULT][0]], door=(70, 0), start=(70, 5),
    desc="The Kharad's vault under the Golem Fields. The golems that were never sent out are laid out in the first hall in their ranks, dusty, and all facing "
         "the same way. There's a gap in the front rank, and the floor's clean where it lay.",
    rooms={
        "The Muster Hall": room(rect(12, 11, 128, 48, 3), "stone", edge=[]),
        "The Wrights' Hall": room(rect(8, 60, 46, 98, 2), "granite", "wall_bronze", [("kh_ore_pile", 3), ("kh_quarry_blocks", 3), ("kh_table", 3), ("kh_urn", 3), ("di_bellows", 3)]),
        "The Assembly Floor": room(rect(56, 60, 84, 98, 2), "inlay", edge=[]),
        "The Sleepers' Hall": room(rect(94, 60, 132, 98, 2), "gold", edge=[]),
        "The Deep Hall": room(lobes((70, 121, 44, 14)), "granite", edge=[]),
    },
    links=[([(70, 44), (70, 64)], 12, "inlay"), ([(28, 44), (28, 64)], 12, "granite"), ([(112, 44), (112, 64)], 12, "gold"), ([(42, 79), (60, 79)], 9, "inlay"), ([(80, 79), (98, 79)], 9, "inlay"),
           ([(28, 94), (38, 114)], 11, "granite"), ([(70, 94), (70, 114)], 12, "inlay"), ([(112, 94), (102, 114)], 11, "granite"), ([(70, 141), (70, 121)], 6, "granite")],
    floors={"stone": (SK + "ae_engraved_stone", .74), "inlay": (SK + "sk_broken_inlay", .76), "granite": (SK + "kh_quartz_granite", .74), "gold": (SK + "kh_gold_marble", .66)},
    walls={"wall": (SK + "sk_ancient_wall", .66), "wall_bronze": (SK + "kh_bronze_wall", .62)},
    bosses=[(27, 74, "Vault-Thane Brask")], final="Vault-Thane Brask", chests=[(14, 94), (126, 94), (36, 124)], bits=[("den_rock_rubble", 1)],
    dressing=_ranks + [
        *[("kh_brazier", x, y, 4, "core") for x in (62, 78) for y in (19, 31, 43)], ("kh_standard", 16, 20, 5, "core"), ("kh_standard", 124, 20, 5, "core"),
        ("kh_forge", 27, 66, 6, "core"), ("kh_crane", 40, 68, 5, "core"), ("di_forge_anvil", 18, 80, 3, "core"), ("kh_table", 36, 88, 3, "core"),
        # the last one, half built
        ("kh_scaffold", 70, 79, 9, "core"), ("kh_crane", 61, 68, 5, "core"), ("sk_golem_core", 79, 90, 4, "core"), ("kh_ore_pile", 61, 92, 3, "core"),
        # the crews, on their biers beside their work
        *[("kh_bench", x, y, 3, "core") for y in (69, 79, 89) for x in (102, 112, 122)], ("kh_ancestor_statue", 98, 66, 5, "core"), ("kh_ancestor_statue", 128, 66, 5, "core"), ("kh_urn", 98, 92, 3, "core"),
        ("kh_lantern", 50, 116, 5, "core"), ("kh_lantern", 90, 116, 5, "core"), ("kh_ancestor_statue", 38, 112, 6, "core"), ("kh_ancestor_statue", 103, 112, 6, "core"), ("sk_obelisk", 60, 130, 5, "core"), ("sk_obelisk", 81, 130, 5, "core"),
        ("ent_door_stairs_down", 70, 139, 5, False),
    ])

SX, SY = 74, 92
P_WELL = _plan(
    WELL, 1203, size=(148, 142), door=(74, 0), start=(74, 5),
    desc="The Golem Vault's lowest floor, where the Kharad bound a storm and fed it into every golem's core and every ward on the islands. You can hear it "
         "from the stair. It's in the floor, and it's still going round.",
    rooms={
        "The Binding Hall": room(lobes((SX, 22, 32, 14)), "inlay", edge=[]),
        "The Core Racks": room(rect(6, 14, 34, 42, 2), "granite", "wall_bronze", []),
        "The Well": room(lobes((SX, SY, 62, 44)), "stone", edge=[]),
        "_dais": room(lobes((SX, SY, 15, 11)), "rune", edge=[]),
    },
    links=[([(30, 26), (48, 24)], 10, "granite"), ([(SX, 32), (SX, 56)], 13, "inlay"), ([(54, 30), (38, 62)], 11, "stone"), ([(94, 30), (110, 62)], 11, "stone"), ([(18, 38), (24, 74)], 9, "stone")],
    floors={"stone": (SK + "ae_engraved_stone", .74), "inlay": (SK + "sk_broken_inlay", .74), "granite": (SK + "kh_quartz_granite", .74), "rune": (SK + "ae_rune_floor", .86)},
    walls={"wall": (SK + "sk_ancient_wall", .62), "wall_bronze": (SK + "kh_bronze_wall", .62)},
    pools=[(47, 74, 21, 13, 0), (101, 74, 21, 13, 0), (47, 111, 21, 13, 0), (101, 111, 21, 13, 0)], water=(SK + "sk_cloud_storm", .66, SK + "sk_vortex", .62), solid_pools=0.96, glows=[("pool", (120, 170, 255), 3.0, .44)],
    bosses=[(SX, SY - 2, "Stormwright Yrvald")], final="Stormwright Yrvald", chests=[(10, 38), (74, 130), (128, 92)], bits=[],
    dressing=[
        *[("kh_chained_stone", x, y, 6, "core") for x, y in ((52, 18), (62, 13), (87, 13), (97, 18), (54, 29), (95, 29))],
        ("kh_lightning_core", 14, 22, 5, "core"), ("kh_wind_core", 27, 22, 5, "core"), ("kh_water_core", 14, 34, 5, "core"), ("kh_earth_core", 27, 35, 5, "core"),
        # the leads it's on
        ("kh_gravity_engine", SX - 9, SY - 6, 4, "core"), ("kh_gravity_engine", SX + 9, SY - 6, 4, "core"), ("vy_lightning_spire", SX - 9, SY + 7, 4, "core"), ("vy_lightning_spire", SX + 9, SY + 7, 4, "core"),
        *[("kh_thunder_tower", x, y, 7, "core") for x, y in ((22, 72), (126, 72), (22, 114), (126, 114), (62, 130), (87, 130))], *[("kh_chain_anchor", x, y, 5, "core") for x, y in ((66, 60), (83, 60), (18, 92), (131, 88), (66, 124), (83, 124))],
        ("kh_lantern", 40, 60, 5, "core"), ("kh_lantern", 109, 60, 5, "core"),
    ])

P_HEARTH = _plan(
    HEARTH, 1207, size=(148, 146), more_doors=[DOWN[HEARTH][0]], door=(74, 0), start=(74, 5),
    desc="The roots of the Threefold Forge. Three flues come down into the stone, and each one's cut for a different sort of person. They all come out at the "
         "same place. There's a table.",
    rooms={
        "The Bellows Stair": room(rect(60, 4, 88, 18, 1), "granite", edge=[]),
        "The Ash Hall": room(rect(14, 22, 134, 46, 4), "ash", edge=[("ff_burnt_crystal", 4), ("sk_cold_brazier", 4), ("kh_quarry_blocks", 3), ("ff_dim_shards", 3), ("ff_cold_forge", 4)]),
        "The Giants' Flue": room(rect(8, 58, 46, 100, 2), "granite", edge=[("kh_quarry_blocks", 3), ("kh_ore_pile", 3), ("kh_urn", 3), ("kh_ancestor_statue", 5)]),
        "The Cutters' Works": room(rect(55, 58, 93, 100, 1), "forge", edge=[("ae_engine_bench", 3), ("ae_crystal_crates", 3), ("ae_instrument_shelf", 4), ("ff_salvage", 4)]),
        "The Singers' Gallery": room(lobes((122, 79, 20, 23)), "talon", "wall_veyr", [("vy_prayer_stone", 4), ("vy_wind_chimes", 4), ("vy_watch_perch", 5), ("vy_baskets", 3)]),
        "The Confluence": room(lobes((74, 124, 48, 15)), "heat", edge=[]),
    },
    links=[([(74, 14), (74, 28)], 13, "granite"), ([(27, 42), (27, 62)], 13, "granite"), ([(74, 42), (74, 62)], 12, "forge"), ([(121, 42), (121, 62)], 13, "talon"), ([(42, 79), (59, 79)], 9, "forge"), ([(89, 79), (106, 79)], 9, "forge"),
           ([(27, 96), (40, 118)], 12, "granite"), ([(74, 96), (74, 114)], 12, "forge"), ([(121, 98), (108, 118)], 12, "talon"), ([(74, 145), (74, 124)], 6, "heat")],
    floors={"ash": (SK + "ff_crystal_ash", .70), "granite": (SK + "kh_quartz_granite", .74), "forge": (SK + "ae_forge_floor", .80), "talon": (SK + "vy_talon_stone", .78), "heat": (SK + "ae_engraved_stone", .70)},
    walls={"wall": (SK + "kh_citadel_wall_clean", .60), "wall_veyr": (SK + "vy_carved_wall", .64)},
    bosses=[(74, 127, "The Bellows-Warden"), (74, 82, "Salvage-Master Corin Hask")], final="The Bellows-Warden", chests=[(20, 28), (130, 90), (34, 124)], bits=[("den_rock_rubble", 1)],
    dressing=[
        # the table, and who sat at it
        ("ab_banquet_table", 74, 117, 7, "core"), ("kh_bench", 60, 116, 5, "core"), ("ae_captain_chair", 70, 122, 3, "core"), ("ae_captain_chair", 79, 122, 3, "core"), ("vy_watch_perch", 89, 117, 5, "core"),
        ("di_forge_anvil", 48, 124, 5, "core"), ("kh_forge", 40, 116, 6, "core"), ("vy_storm_altar", 106, 117, 6, "core"), ("ab_furnace", 98, 129, 5, "core"), ("kh_lantern", 58, 131, 4, "core"), ("kh_lantern", 91, 131, 4, "core"),
        ("sk_giant_stair", 27, 66, 7, "core"), ("kh_kneeling_statue", 27, 88, 6, "core"), ("ae_crystal_heater", 74, 66, 4, "core"), ("ae_engine_bench", 64, 74, 3, "core"), ("ae_engine_bench", 85, 74, 3, "core"), ("ab_crystal_lathe", 64, 92, 4, "core"), ("ae_hover_cart", 84, 92, 4, "core"),
        ("vy_wind_engine", 122, 72, 6, "core"), ("vy_nest_bowl", 114, 88, 4, "core"), ("vy_nest_bowl", 130, 84, 4, "core"), ("ff_giant_hand", 44, 34, 5, "core"), ("ff_cold_forge", 104, 34, 5, "core"),
        ("ent_door_stairs_down", 74, 143, 5, False),
    ])

#: a bed, its seeds, and the marker at its head
_beds = []
for _x0 in (16, 104):
    for _j, _y in enumerate((52, 64, 76, 88)):
        _beds += [("kh_obelisk", _x0 - 3, _y, 3, "core"), *[("ff_dim_shards", _x0 + 4 + 7 * i, _y, 3, "core") for i in range(4)]]
P_SPRING = _plan(
    SPRING, 1213, size=(142, 138), door=(71, 0), start=(71, 5),
    desc="Under the forge, where the wellstones were grown: giants' stone beds, Aetherian-cut seeds, and the Veyr's wind-ways cut round all of it. Every bed "
         "has a marker at the head of it. It's very tidy, for a place nobody's been in.",
    rooms={
        "The Singing Stair": room(rect(54, 8, 88, 32, 2), "temple", edge=[]),
        "The West Seedbeds": room(rect(8, 40, 46, 98, 2), "bed", edge=[]),
        "The East Seedbeds": room(rect(96, 40, 134, 98, 2), "bed", edge=[]),
        "The Motherstone": room(lobes((71, 70, 23, 21)), "vein", edge=[]),
        "The Singing Channel": room(rect(14, 108, 128, 124, 5), "rune", "wall_veyr", []),
    },
    links=[([(60, 26), (34, 46)], 11, "temple"), ([(82, 26), (108, 46)], 11, "temple"), ([(71, 28), (71, 54)], 12, "vein"), ([(42, 70), (54, 70)], 9, "vein"), ([(88, 70), (100, 70)], 9, "vein"),
           ([(27, 94), (30, 112)], 11, "rune"), ([(115, 94), (112, 112)], 11, "rune"), ([(71, 86), (71, 112)], 11, "rune")],
    floors={"temple": (SK + "kh_temple_floor_clean", .72), "bed": (SK + "kh_mineral_mosaic", .72), "rune": (SK + "vy_rune_platform", .78), "vein": (SK + "sk_crystal_veins", .84)},
    walls={"wall": (SK + "kh_relief_wall_clean", .60), "wall_veyr": (SK + "vy_carved_wall", .64)},
    pools=[(71, 66, 11, 7, 0)], water=(SK + "sk_sky_pool", .92, SK + "sk_sky_pool", .66), glows=[("pool", (130, 200, 255), 3.4, .44)],
    bosses=[(71, 80, "The Unsung"), (34, 58, "The Seedbed Warden")], final="The Unsung", chests=[(12, 94), (130, 94), (22, 116)], bits=[],
    dressing=_beds + [
        ("cs_wellstone_dim", 71, 62, 8, "core"), ("ae_crystal_crates", 56, 78, 3, "core"), ("ae_crystal_crates", 87, 78, 3, "core"), ("cs_crystal_saw_rig", 88, 64, 4, "core"),
        *[("vy_wind_chimes", x, y, 5, "core") for x, y in ((58, 14), (84, 14), (36, 114), (54, 114), (88, 114), (106, 114))], *[("vy_prayer_stone", x, 121, 4, "core") for x in (24, 45, 97, 118)],
        ("kh_lantern", 58, 28, 4, "core"), ("kh_lantern", 84, 28, 4, "core"), ("kh_quarry_blocks", 12, 46, 3, "core"), ("kh_quarry_blocks", 130, 46, 3, "core"), ("kh_lantern", 27, 46, 4, "core"), ("kh_lantern", 115, 46, 4, "core"), ("vy_rune_pillar_lit", 71, 114, 5, "core"),
    ])

#: the morning shift's tools: a bench, a rack and a chair for each of them
_shift = []
for _y in (105, 116):
    for _x in (96, 106, 116, 126):
        _shift += [("ab_workbench" if (_x + _y) % 4 else "ae_engine_bench", _x, _y, 3, "core"), ("ab_officer_chair", _x + 1, _y + 4, 2, "core")]
P_ENGINE = _plan(
    ENGINE, 1217, size=(148, 138), door=(74, 0), start=(74, 5),
    desc="Inside the greatest of the dead engines. The gears have stopped mid-turn and the core's burned black, but the lamps are lit, and the floor's been "
         "swept. Somebody's laid the tools out for the morning.",
    rooms={
        "The Intake": room(lobes((74, 23, 32, 15)), "plate", edge=[]),
        "The West Gear Gallery": room(rect(8, 42, 42, 88, 3), "grate", "wall_gear", []),
        "The East Gear Gallery": room(rect(106, 42, 140, 88, 3), "grate", "wall_gear", []),
        "The Black Core": room(lobes((74, 68, 26, 21)), "black", "wall_black", []),
        "The Coolant Vault": room(rect(12, 98, 60, 126, 2), "plate", edge=[]),
        "The Governor's Works": room(rect(88, 98, 136, 126, 2), "bronze", "wall_gear", []),
    },
    links=[([(54, 28), (28, 48)], 11, "plate"), ([(94, 28), (120, 48)], 11, "plate"), ([(74, 34), (74, 52)], 12, "black"), ([(38, 68), (54, 68)], 9, "grate"), ([(94, 68), (110, 68)], 9, "grate"), ([(25, 84), (28, 104)], 11, "plate"),
           ([(123, 84), (120, 104)], 11, "bronze"), ([(56, 112), (92, 112)], 11, "plate"), ([(74, 84), (74, 110)], 10, "black")],
    floors={"plate": (SK + "ae_engine_plates", .76), "grate": (SK + "ae_gear_grating", .74), "bronze": (SK + "ae_bronze_floor", .74), "black": (SK + "ff_void_cracks", .46)},
    walls={"wall": (SK + "ae_pipe_wall", .62), "wall_gear": (SK + "ae_gear_wall", .62), "wall_black": (SK + "ab_wall_black_stone", .56)},
    pools=[(36, 112, 13, 7, 0)], water=(SK + "ae_coolant", .80, SK + "ae_coolant", .54), glows=[("pool", (90, 210, 220), 2.4, .30), ("black", (150, 90, 255), 1.0, .14)],
    bosses=[(74, 68, "The Black Lattice"), (123, 64, "The Last Governor")], final="The Black Lattice", chests=[(14, 82), (54, 122), (132, 48)], bits=[],
    dressing=_shift + [
        *[("sk_giant_gear", x, y, 7, "core") for x, y in ((16, 52), (33, 60), (16, 76), (131, 54), (131, 78))], *[("ae_gear_bank", x, y, 4, "core") for x, y in ((34, 80), (113, 52), (113, 80))],
        ("ae_light_vents", 58, 16, 6, "core"), ("ae_light_vents", 91, 16, 6, "core"), ("ae_gauge_panel", 74, 14, 5, "core"), ("ae_triple_lamp", 52, 28, 5, "core"), ("ae_triple_lamp", 97, 28, 5, "core"),
        *[("ff_burnt_crystal", x, y, 5, "core") for x, y in ((58, 60), (90, 60), (58, 78), (90, 78))], ("ff_dead_engine", 74, 54, 7, "core"), ("ff_sky_rift", 66, 72, 4, "core"), ("ff_sky_rift", 84, 74, 4, "core"),
        ("ae_cooling_tower", 18, 106, 6, "core"), ("ae_cooling_tower", 55, 106, 5, "core"), ("ae_gauge_panel", 36, 102, 4, "core"), ("ae_lamp_post", 91, 101, 4, "core"), ("ae_lamp_post", 133, 101, 4, "core"), ("ae_lamp_post", 91, 123, 4, "core"), ("ae_lamp_post", 133, 123, 4, "core"),
        ("ae_speaking_tube", 111, 124, 4, "core"),
    ])

_CHEW = [("wt_shelf_fungus", 3), ("wt_root_knuckle", 3), ("wt_sap_drip", 3), ("wt_pale_mushrooms", 3), ("wt_seed_pod", 3), ("wt_dark_sap_split", 4)]
P_KNOT = _plan(
    KNOT, 1223, size=(144, 142), door=(72, 0), start=(72, 5),
    desc="A great knot in the World Tree's trunk, rotted hollow behind its face. You can hear chewing. A long way in there's a branch as thick as a road, lying "
         "on its side with the leaves still on it, and wood all round it where the tree closed up.",
    rooms={
        "The Knot": room(lobes((72, 20, 28, 14)), "wood"),
        "The Borer Galleries": room(lobes((28, 52, 19, 16), (72, 56, 17, 13), (118, 52, 18, 16)), "litter"),
        "The Sapwell": room(lobes((98, 98, 32, 19)), "sap", "wall_sap", []),
        "The Heartward Bore": room(lobes((38, 112, 31, 20)), "wood", "wall_heart", []),
    },
    links=[([(52, 26), (36, 42)], 11, "litter"), ([(72, 32), (72, 46)], 12, "litter"), ([(92, 26), (110, 42)], 11, "litter"), ([(44, 54), (58, 56)], 9, "litter"), ([(86, 56), (102, 54)], 9, "litter"), ([(116, 64), (108, 84)], 12, "sap"),
           ([(74, 66), (86, 86)], 11, "sap"), ([(70, 104), (62, 108)], 13, "wood"), ([(28, 64), (32, 96)], 10, "wood")],
    floors={"wood": (WT + "wt_heartwood_floor", .74), "litter": (WT + "wt_rot_bark", .76), "sap": (WT + "wt_sap_seep", .74)},
    walls={"wall": (WT + "wt_trunk_wall", .60), "wall_sap": (WT + "wt_trunk_moss_wall", .60), "wall_heart": (WT + "wt_high_trunk_wall", .56)},
    pools=[(84, 96, 8, 5, 0), (114, 102, 8, 5, 0)], water=(WT + "wt_sap_pool", .98, WT + "wt_sap_pool", .80), glows=[("pool", (255, 190, 70), 2.8, .40)],
    bosses=[(98, 96, "Gnawmother Ixx"), (20, 112, "The Amber Glut")], final="Gnawmother Ixx", chests=[(16, 48), (128, 48), (126, 94)],
    edge=_CHEW, bits=[("wt_fallen_leaf", 1)],
    dressing=[
        # the branch the tree swallowed: the limb, and its leaves, all lying the one way
        ("wt_fallen_branch", 30, 100, 8, "core"), ("wt_side_branch", 42, 99, 7, "core"), ("wt_fallen_branch", 54, 102, 8, "core"), *[("wt_leaf_crown", x, y, 4, "core") for x, y in ((24, 124), (34, 128), (46, 127), (56, 122))], ("wt_gold_branch_tip", 62, 116, 5, "core"),
        ("wt_blossoms", 28, 118, 2, False), ("wt_blossoms", 50, 120, 2, False), *[("wt_fallen_leaf", x, y, 2, False) for x, y in ((34, 108), (44, 114), (40, 120), (54, 112))], ("wt_sap_blister", 13, 106, 5, "core"), ("wt_sap_blister", 14, 118, 4, "core"),
        # her nest
        *[("wt_rot_sac", x, y, 4, "core") for x, y in ((82, 86), (98, 82), (114, 88), (106, 112), (90, 112))], ("wt_sap_blister", 74, 100, 5, "core"), ("wt_sap_drip", 122, 98, 4, "core"),
        ("wt_knot_hole", 60, 14, 5, "core"), ("wt_knot_hole", 85, 14, 5, "core"), ("wt_bark_pool", 72, 56, 4, "core"), ("wt_rot_pit", 28, 52, 3, "core"), ("wt_rot_pit", 118, 52, 3, "core"),
    ])

RX, RY = 72, 38
#: round the shaft, all the way
_chimes = [(("vy_wind_chimes", "wt_wind_charms")[i % 2], round(RX + 25 * math.cos(i * math.pi / 5 + .31)), round(RY + 16 * math.sin(i * math.pi / 5 + .31)) + 2, 4, "core") for i in range(10)]
P_SHRIEK = _plan(
    SHRIEK, 1229, size=(146, 148), door=(72, 0), start=(72, 5),
    desc="A hollow in the World Tree's trunk, rotted out round a shaft. It's all wind and tinkling. The harpies have hung chimes right round the drop, and if you "
         "look at one closely it's buckles and spoons and somebody's keys.",
    rooms={
        "The Roost": room(lobes((RX, RY, 46, 29)), "wood", edge=[]),
        "The Throat": room(lobes((28, 84, 18, 15), (72, 86, 18, 13), (116, 84, 18, 15)), "nest", edge=[("wt_harpy_nest", 4), ("wt_shelf_fungus", 3), ("wt_skull_rack", 4), ("st_harpy_nest", 4), ("wt_knot_hole", 4)]),
        "The Eyrie": room(lobes((108, 122, 27, 16)), "nest", "wall_eyrie", []),
        "The Rotdark": room(lobes((38, 126, 29, 14)), "rot", "wall_rot", []),
    },
    links=[([(48, 58), (34, 74)], 11, "nest"), ([(72, 62), (72, 78)], 12, "nest"), ([(96, 58), (110, 74)], 11, "nest"), ([(44, 86), (56, 86)], 9, "nest"), ([(88, 86), (100, 86)], 9, "nest"), ([(116, 96), (112, 110)], 12, "nest"),
           ([(78, 96), (92, 114)], 10, "nest"), ([(28, 96), (34, 116)], 11, "rot"), ([(64, 126), (84, 124)], 10, "rot")],
    floors={"wood": (WT + "wt_heartwood_floor", .70), "nest": (WT + "wt_nest_litter", .76), "rot": (WT + "wt_rot_mushrooms", .64)},
    walls={"wall": (WT + "wt_trunk_wall", .58), "wall_eyrie": (WT + "wt_high_trunk_wall", .60), "wall_rot": (WT + "wt_trunk_moss_wall", .44)},
    pools=[(RX, RY, 17, 11, 0)], water=(WT + "wt_drop_canopy", .72, WT + "wt_drop_mist", .84), solid_pools=0.96, glows=[("pool", (190, 225, 200), 2.2, .24)],
    bosses=[(108, 121, "Matron Vyssa"), (34, 126, "Old Splinterheart")], final="Matron Vyssa", chests=[(14, 84), (130, 84), (60, 128)], bits=[("den_leg_bones", 1)],
    dressing=_chimes + [
        *[("wt_harpy_nest", x, y, 5, "core") for x, y in ((36, 30), (109, 30), (40, 50), (105, 50))], ("wt_skull_rack", 54, 18, 4, "core"), ("wt_skull_rack", 91, 18, 4, "core"),
        # the matron's
        ("wt_wyvern_nest", 108, 110, 7, "core"), ("wt_harpy_nest", 92, 118, 4, "core"), ("wt_harpy_nest", 125, 118, 4, "core"), ("vy_wind_chimes", 98, 110, 4, "core"), ("vy_wind_chimes", 119, 110, 4, "core"), ("cs_trunk_stack", 124, 128, 3, "core"), ("vy_hanging_cage", 95, 130, 4, "core"),
        # the dark
        *[("wt_rot_fungus", x, y, 4, "core") for x, y in ((18, 120), (28, 135), (50, 134), (56, 118))], ("wt_rot_sac", 20, 130, 4, "core"), ("wt_dark_sap_split", 38, 114, 5, "core"), ("cs_rot_stump", 28, 116, 5, "core"), ("wt_pale_mushrooms", 44, 118, 3, "core"),
    ])

KIT = CaveKit("worldtree", {VAULT: P_VAULT, WELL: P_WELL, HEARTH: P_HEARTH, SPRING: P_SPRING, ENGINE: P_ENGINE, KNOT: P_KNOT, SHRIEK: P_SHRIEK})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
build, generate = KIT.build, KIT.generate


def hand_on(name, exits):
    """What the cave's old module used to say, for whoever still asks it. `exits`: door tile -> the map it goes to."""
    p = KIT.plans[name]
    starts = {p["door"]: p["start"], **({DOWN[name][0]: DOWN[name][1]} if name in DOWN else {})}
    return dict(NAME=name, W=p["size"][0], H=p["size"][1], BAKED=p["baked"], BAKED_DIR=p["baked"], PARENT=p["region"], DESC=p["desc"], PORTAL=p["door"],
                PORTALS=dict(exits), ARRIVALS=starts, BOSSES=KIT.BOSSES[name], CHESTS=KIT.CHESTS[name], ROOM_NAMES=KIT.ROOM_NAMES[name])
