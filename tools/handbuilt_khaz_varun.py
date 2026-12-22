"""
Hand-built Khaz Varun, the Black Hollow, 51-56: the dead Dark Iron city. TWELVE BOSSES, two floors. Rebuilt 22 Dec 2026 (Kyle: "make
them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible") on the ground plan he
asked for: "the old dark iron city will have 12 bosses over 2 floors ... very rectangular with lots of optional off-rooms". Same names,
bosses, fights, loot and quests. It had one prop in it. It's a city now: a street with shop fronts down it, a forge with its fires still
in, cells, a shrine, and a hall with the thanes stood down both sides.

What you remember: the luggage. The city went dark in one night with everybody still inside it, and just inside the Collapsed Gate it's all
piled up against the door, trunks and carts and a birdcage, as high as you are.

    FLOOR 1 - THE UPPER WORKS (south). The Ember Road runs the full width, and everything hangs off it.
    FLOOR 2 - THE DEEPS (north), down the Great Stair at the forge end. The Deep Way does the same thing one level down, darker, and ends at
              the Hall of Ashhold.

FOUR OF THE TWELVE ARE OPTIONAL and sit in the off-rooms: the Crusher, Powderkeg Nix, the Ashwretch Brood and the Rock-Borer Queen.
EVERY BOSS TEACHES SOMETHING, and they're in order (combat/encounters/batch4.py): Hrun a dodge wall, Vaud adds, Grall a held buff, Darrok
magic into armour, the Queen armour, Maud fire, Morrun all of it at once.

HARD CONTRACTS (world/portal_manager.py): (95, 199) <-> Tempest Shallows (102, 76). Elie Khoury stands on the Ember Road at (92, 160)
(data/npcs/recruits.json) and the Mason at (54, 84) on heroic (data/dungeons/heroic_only_bosses.json). THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

NAME, PARENT = "Khaz Varun, the Black Hollow", "Tempest Shallows"
BAKED = "assets/tiles/khaz_varun/baked"
TM, CS, SK, ST = "tempest/materials/", "caves/seamless/", "sky/ground/", "stonetalon/materials/st_"

#: a street: fronts along the north side of it, lamps and statues down the middle of each lane
_front = [(n, x, 165, h, "core") for n, x, h in (("di_shop", 22, 7), ("di_inn", 54, 9), ("di_smithy_night", 72, 8), ("di_shop", 108, 7), ("di_barracks", 128, 9), ("di_vault", 168, 8))]
_lamps = [("di_brazier", x, y, 4, "core") for x in (30, 62, 78, 112, 138, 160) for y in (172,)]
#: against the inside of the door
_luggage = [("cs_trunk_stack", 84, 187, 4, "core"), ("di_ore_cart", 89, 185, 3, "core"), ("ae_belongings", 84, 193, 4, "core"), ("dw_supply_stack", 107, 187, 5, "core"), ("cs_trunk_stack", 102, 185, 3, "core"), ("vot_broken_cart", 108, 193, 4, "core"),
            ("cs_crystal_birdcage", 101, 192, 3, "core"), ("loot_crate_barrel", 81, 184, 3, "core"), ("den_backpack", 98, 183, 2, False), ("den_backpack", 91, 182, 2, False)]
_hall = [("di_dwarf_statue", x, y, 6, "core") for x in (62, 74, 86, 106, 118, 130) for y in (10,)]
_WORK = [("di_ore_cart", 3), ("di_slag_heap", 3), ("rf_tool_rack", 3), ("di_steam_pipes", 4), ("di_rubble", 3)]
_HOT = [("di_crucible", 4), ("di_slag_heap", 3), ("rf_ore_cart", 3), ("di_bellows", 4), ("di_steam_pipes", 4)]
_OLD = [("di_rubble", 3), ("di_rune_obelisk", 4), ("di_brazier", 3), ("den_stalagmite_pair", 4)]
PLAN = dict(
    region=PARENT, slug="khaz_varun", baked=BAKED, seed=521, size=(190, 200), door=(95, 199), start=(95, 194),
    desc="The old Dark Iron city under Tempest Isle: two floors of dressed stone, a forge nobody banked, and whatever's been living in it. The first thing you "
         "have to do is climb over the luggage.",
    rooms={
        "The Collapsed Gate": room(rect(78, 180, 112, 196, 1), "cobble", edge=[]),
        "The Ember Road": room(rect(14, 158, 176, 176, 2), "cobble", edge=[]),
        "The Gatehouse Hall": room(rect(58, 134, 118, 154, 2), "flag", edge=[]),
        "The Workshop": room(rect(14, 130, 52, 153, 1), "ore", edge=_WORK),
        "The Smelter": room(rect(124, 130, 174, 154, 2), "ash", "wall_hot", _HOT),
        "The Powder Magazine": room(rect(16, 104, 50, 124, 1), "flag", edge=[("gob_explosive_barrels", 3), ("st_powder_kegs", 3), ("di_rubble", 3)]),
        "The Counting Hall": room(rect(60, 106, 114, 128, 2), "flag", edge=[]),
        "The Great Forge": room(rect(122, 98, 176, 124, 2), "molten", "wall_hot", []),
        "The Deep Way": room(rect(14, 72, 176, 90, 2), "dark", "wall_deep", _OLD),
        "The Cells": room(rect(16, 48, 58, 68, 1), "dark", "wall_deep", [("di_cage", 4), ("rf_shackle_frame", 4), ("bbc_chains", 4)]),
        "The Ash Pits": room(lobes((80, 58, 17, 10), (68, 52, 8, 6), (94, 52, 8, 6)), "pits", "wall_rock", [("rf_lava_stalagmite", 3), ("bone_pile", 2), ("st_obsidian_boulder", 3)]),
        "The Borer Workings": room(rect(118, 46, 174, 68, 2), "ore", "wall_rock", [("di_mine_head", 5), ("di_ore_cart", 3), ("den_nest_mound", 3), ("di_rubble", 3)]),
        "The Shrine of Cinders": room(rect(22, 20, 74, 44, 2), "cult", "wall_deep", []),
        "The Shadow Gallery": room(rect(84, 20, 132, 44, 2), "obs", "wall_deep", []),
        "The Hall of Ashhold": room(rect(50, 4, 142, 18, 2), "black", "wall_deep", []),
    },
    links=[([(95, 190), (95, 168)], 14, "cobble"), ([(88, 164), (88, 146)], 13, "flag"), ([(36, 164), (34, 144)], 11, "ore"), ([(148, 164), (150, 144)], 12, "ash"), ([(88, 140), (88, 120)], 12, "flag"), ([(34, 136), (32, 118)], 10, "flag"),
           ([(150, 134), (150, 114)], 12, "molten"), ([(48, 142), (64, 144)], 9, "flag"), ([(112, 144), (130, 144)], 9, "flag"), ([(46, 114), (66, 116)], 9, "flag"), ([(110, 116), (128, 112)], 9, "flag"),
           # the Great Stair, down to the second floor
           ([(150, 102), (150, 80)], 14, "stair"),
           ([(34, 76), (34, 60)], 11, "dark"), ([(80, 76), (80, 60)], 12, "pits"), ([(148, 76), (148, 60)], 12, "ore"), ([(50, 74), (50, 36)], 10, "dark"), ([(110, 76), (110, 36)], 11, "obs"), ([(70, 32), (90, 32)], 9, "dark"), ([(108, 28), (104, 12)], 12, "black"),
           ([(48, 26), (58, 12)], 9, "black")],
    floors={"cobble": (TM + "tmp_cobble", .62), "flag": (TM + "kv_flagstone", 1.0), "ore": (CS + "rf_ore_floor_a", .92), "ash": (CS + "rf_ash_floor_a", .78), "molten": (CS + "rf_molten_floor_a", .66), "stair": (CS + "rf_scaffold_floor_a", .80),
            "dark": (TM + "tmp_darkstone", .72), "pits": (ST + "scoria", .60), "cult": (CS + "rf_cult_floor_a", .74), "obs": (ST + "obsidian", .70), "black": (SK + "ab_gold_black_marble", .86)},
    walls={"wall": (TM + "kv_wall", .92), "wall_hot": (CS + "rf_brick_wall_a", .80), "wall_deep": (TM + "kv_wall", .66), "wall_rock": (CS + "rf_basalt_wall_a", .62)},
    cfg=dict(ao=0.44, lip_col=(0.80, 0.62, 0.42), deep_dark=0.40),
    bosses=[(88, 146, "Gatewarden Hrun"), (32, 140, "The Crusher"), (150, 142, "Smelter-Master Vaud"), (32, 114, "Powderkeg Nix"), (88, 118, "Overseer Grall"), (150, 110, "Forge-Lord Darrok"),
            (36, 58, "The Iron Mask"), (80, 57, "The Ashwretch Brood"), (148, 56, "The Rock-Borer Queen"), (48, 32, "Flamespeaker Maud"), (108, 32, "The Shadow of the Forge"), (96, 12, "Thane Morrun the Unmade")],
    final="Thane Morrun the Unmade",
    chests=[(20, 148), (168, 148), (22, 110), (170, 104), (64, 150), (22, 62), (168, 62), (28, 26), (126, 26), (56, 10), (136, 10)],
    bits=[("den_rock_rubble", 1), ("den_leg_bones", 1)],
    packs=[
        # ---- the Ember Road, in from the gate -------------------------------------------------
        (51, [(95, 176, "Ashclaim Trespasser"), (90, 172, "Crazed Miner"), (100, 172, "Crazed Miner")]),
        (51, [(60, 168, "Crazed Miner"), (54, 165, "Masked Zealot"), (66, 165, "Crazed Miner")]),
        (51, [(130, 168, "Crazed Miner"), (136, 165, "Masked Zealot"), (124, 165, "Crazed Miner")]),
        # ---- to Gatewarden Hrun ----------------------------------------------------------------
        (52, [(88, 158, "Iron Golem"), (82, 155, "Masked Zealot"), (94, 155, "Masked Zealot")]),
        # ---- the Workshop (optional) -----------------------------------------------------------
        (52, [(40, 150, "Clockwork Sentry"), (34, 148, "Steam Automaton"), (46, 147, "Clockwork Sentry")]),
        # ---- the Smelter -----------------------------------------------------------------------
        (52, [(140, 150, "Slag Ooze"), (152, 150, "Slag Ooze"), (146, 146, "Ash-Wretch")]),
        (52, [(160, 152, "Chained Berserker"), (166, 148, "Ash-Wretch")]),
        # ---- the Counting Hall ------------------------------------------------------------------
        (53, [(76, 126, "Masked Zealot"), (88, 126, "Iron Hound"), (100, 126, "Masked Zealot")]),
        (53, [(70, 114, "Iron Golem"), (106, 114, "Iron Golem")]),
        # ---- the Powder Magazine (optional) -----------------------------------------------------
        (53, [(30, 122, "Chained Berserker"), (24, 118, "Ash-Wretch"), (38, 118, "Ash-Wretch")]),
        # ---- the Great Forge --------------------------------------------------------------------
        (53, [(138, 120, "Stone Golem"), (150, 122, "Forge Titan"), (162, 120, "Stone Golem")]),
        (54, [(144, 108, "Shadow of the Forge"), (158, 108, "Molten Thane")]),
        # ---- the Great Stair, and the Deep Way ---------------------------------------------------
        (54, [(150, 94, "Iron Hound"), (144, 88, "Deep Spider"), (156, 88, "Deep Spider")]),
        (54, [(120, 82, "Rock Borer"), (112, 80, "Rock Borer"), (128, 80, "Deep Spider")]),
        (54, [(70, 82, "Ash-Wretch"), (62, 80, "Crazed Miner"), (78, 80, "Ash-Wretch")]),
        (54, [(28, 82, "Masked Zealot"), (22, 80, "Fire-Worshipper"), (34, 80, "Masked Zealot")]),
        # ---- the Cells ----------------------------------------------------------------------------
        (54, [(44, 64, "Chained Berserker"), (28, 62, "Ash-Wretch"), (50, 60, "Ash-Wretch")]),
        # ---- the Borer Workings (optional) --------------------------------------------------------
        (54, [(136, 62, "Rock Borer"), (160, 62, "Rock Borer"), (148, 66, "Deep Spider")]),
        # ---- up to the Shrine ----------------------------------------------------------------------
        (55, [(48, 62, "Fire-Worshipper"), (42, 54, "Fire-Worshipper"), (54, 54, "Masked Zealot")]),
        (55, [(36, 38, "Fire-Worshipper"), (60, 38, "Fire-Worshipper"), (48, 42, "Molten Thane")]),
        # ---- up to the Shadow Gallery ---------------------------------------------------------------
        (55, [(108, 62, "Shadow of the Forge"), (102, 54, "Deep Spider"), (114, 54, "Deep Spider")]),
        (55, [(96, 38, "Shadow of the Forge"), (120, 38, "Iron Hound")]),
        # ---- the Hall of Ashhold ----------------------------------------------------------------------
        (56, [(80, 14, "Molten Thane"), (112, 14, "Molten Thane"), (96, 18, "Forge Titan")]),
    ],
    dressing=_front + _lamps + _luggage + _hall + [
        ("di_ruined_gate", 95, 182, 6, False), ("vot_broken_cart", 46, 170, 4, "core"), ("di_ore_cart", 122, 170, 3, "core"), ("dw_names_board", 88, 166, 4, "core"), ("di_rubble", 150, 171, 3, "core"),
        # the gatehouse
        ("di_gatehouse", 72, 140, 8, "core"), ("di_dwarf_statue", 66, 150, 6, "core"), ("di_dwarf_statue", 111, 150, 6, "core"), ("di_brazier", 80, 138, 4, "core"), ("di_brazier", 97, 138, 4, "core"), ("bbc_weapon_rack", 108, 138, 4, "core"), ("dw_mess_table", 104, 148, 4, "core"),
        # the smelter and the forge
        ("di_smeltery", 162, 138, 9, "core"), ("di_blast_furnace", 134, 138, 8, "core"), ("di_forge_anvil", 150, 104, 6, "core"), ("di_blast_furnace", 130, 106, 8, "core"), ("di_blast_furnace", 170, 106, 8, "core"), ("di_crane_hook", 138, 118, 6, "core"),
        ("di_crane_hook", 164, 118, 6, "core"), ("di_crucible", 140, 104, 4, "core"), ("di_crucible", 161, 104, 4, "core"),
        # the counting hall: the desks, all still laid out
        *[("bbc_warlock_desk", x, y, 3, "core") for x in (68, 76, 100, 108) for y in (112, 122)], ("di_vault", 88, 111, 7, "core"), ("bbc_bookshelf", 64, 110, 4, "core"), ("bbc_bookshelf", 110, 110, 4, "core"), ("vz_treasure_pile", 96, 110, 3, "core"),
        # the workshop
        ("di_steam_pipes", 32, 134, 5, "core"), ("gob_wrecked_harvester", 22, 142, 4, "core"), ("kh_scaffold", 44, 136, 6, "core"),
        # the Great Stair
        ("di_dwarf_statue", 141, 93, 6, "core"), ("di_dwarf_statue", 160, 93, 6, "core"),
        # the Deep Way: the same street, with nobody home
        *[(n, x, 78, h, "core") for n, x, h in (("di_ruined_hall", 24, 8), ("di_ruined_tower", 64, 8), ("di_ruined_hall", 96, 8), ("di_ruined_tower", 128, 8), ("di_ruined_hall", 168, 8))], *[("di_brazier", x, 87, 3, "core") for x in (44, 86, 122)],
        # the shrine
        ("rf_sacrificial_altar", 48, 24, 6, "core"), ("rf_cult_circle", 48, 34, 7, False), *[("rf_cult_banner", x, 24, 5, "core") for x in (36, 60)], *[("ritual_brazier", x, y, 4, "core") for x, y in ((30, 28), (66, 28), (30, 40), (66, 40))], ("rf_obsidian_throne", 26, 34, 5, "core"),
        # the gallery: what was cast here is still stood here
        *[("rf_golem_husk", x, y, 4, "core") for x, y in ((90, 28), (126, 28), (90, 40), (126, 40))], ("rf_void_crystals", 98, 24, 4, "core"), ("rf_void_crystals", 118, 24, 4, "core"), ("di_rune_obelisk", 96, 41, 5, "core"), ("di_rune_obelisk", 121, 41, 5, "core"),
        # the hall
        ("rf_obsidian_throne", 96, 9, 6, "core"), ("di_brazier", 80, 15, 3, "core"), ("di_brazier", 112, 15, 3, "core"), ("bone_pile", 72, 60, 3, "core"),
    ])

KIT = CaveKit("khaz_varun", {NAME: PLAN})
W, H = PLAN["size"]
PORTAL = PLAN["door"]
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES[NAME], KIT.CHESTS[NAME], KIT.ROOM_NAMES[NAME]
TRASH = []


def build_khaz_varun():
    return KIT.build(NAME)


def generate_khaz_varun():
    zone = KIT.generate(NAME)
    TRASH[:] = list(zone.trash_spawns)
    return zone


if __name__ == "__main__":
    z = generate_khaz_varun()
    print(z.name, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns))
