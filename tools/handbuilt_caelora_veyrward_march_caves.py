"""
Hand-built underground of the Veyrward March (project doc claude/caelora_24_48_brief.md). Rebuilt 22 Dec 2026 (Kyle: "make them more
unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

  THE SALLYPORTS      under the North Bastion, 37. A COMB. One long gallery under the wall with the sally tunnels going off it, and
                      the Gnawers' burrows chewed through between them. What you remember: every one of those tunnels ended in a
                      hidden door, and all the doors are gone. She's got them. Her nest is made of them.
  THE BASTION UNDERCROFT under the Fallen Bastion, 38-39. A FIGURE EIGHT. Two cloisters round one crossing, the south one open to the
                      sky where the Veyr came through. What you remember: the garrison's armour. The warleader's had every suit of
                      it stood up along the chapel walls, and it's been polished.
  THE HOLLOW NEST     inside the Roost Spires, 40-41. A SHAFT. One great draught going up the middle of the spire, and the war-birds'
                      cells all round it. What you remember: there's a row of perches along the edge of it, smallest first, and
                      it takes a moment to see that it's a queue.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

PARENT = "The Veyrward March"
SALLY, CROFT, NEST = "The Sallyports", "The Bastion Undercroft", "The Hollow Nest"
SK, UD, GZ, DW = "sky/ground/", "underdark/materials/", "gallery_zero/ground/", "deadwind/ground/"


def _plan(slug, seed, **kw):
    return dict(region=PARENT, slug=slug, baked=f"assets/tiles/sky/baked_{slug}", seed=seed, **kw)


# ============================================================================================ THE SALLYPORTS
_WALLWORK = [("ff_lance_rack", 3), ("ff_barricade", 3), ("ab_plate_shelves", 4), ("ab_rivet_bin", 3), ("sk_cold_brazier", 3), ("ff_artillery_post", 4)]
_CHEWED = [("den_rock_rubble", 3), ("den_nest_mound", 3), ("bone_pile", 3), ("den_stalagmites", 3)]
_TEETH = (16, 48, 92, 124)
P_SALLY = _plan(
    "sallyports", 931, size=(140, 116), door=(70, 1), start=(70, 6),
    desc="The North Bastion's sally tunnels: one long gallery under the wall, and the sallies going off it to where the hidden doors used "
         "to be. The doors have gone. Something's been chewing through from one tunnel to the next.",
    rooms={
        "The Guard Stair": room(rect(58, 4, 82, 15, 1), "paving"),
        "The Long Gallery": room(rect(6, 20, 134, 34, 1), "paving"),
        **{f"The {n} Sally": room(rect(x - 7, 34, x + 7, 88, 1), "paving", edge=_WALLWORK if i % 2 else [("ff_lance_rack", 3), ("ab_armour_rack", 4), ("sk_cold_brazier", 3)])
           for i, (n, x) in enumerate(zip(("West", "Inner West", "Inner East", "East"), _TEETH))},
        "The First Burrow": room(lobes((32, 60, 9, 9)), "mud", "wall_raw", _CHEWED),
        "The Second Burrow": room(lobes((108, 60, 9, 9)), "mud", "wall_raw", _CHEWED),
        "The Nest of Doors": room(lobes((70, 84, 25, 20), (70, 60, 13, 12)), "mud", "wall_raw", []),
    },
    links=[([(70, 13), (70, 24)], 9, "paving"), ([(20, 58), (44, 62)], 7, "mud"), ([(96, 62), (120, 58)], 7, "mud"),
           ([(48, 82), (60, 86)], 7, "mud"), ([(92, 82), (80, 86)], 7, "mud"), ([(16, 84), (30, 96), (52, 94)], 7, "mud"),
           ([(124, 84), (110, 96), (88, 94)], 7, "mud")],
    floors={"paving": (SK + "ae_grand_paving", .60), "mud": (GZ + "gz_dig_mud", .90)},
    walls={"wall": (SK + "sk_storm_rock", .50), "wall_raw": (UD + "ud_wet_rock", .56)},
    bosses=[(70, 86, "Gnashmother")], final="Gnashmother", chests=[(16, 84), (124, 84), (70, 56)],
    edge=_WALLWORK, bits=[("den_rock_rubble", 1), ("skull_pile", 1), ("ab_chain_coil", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.34}, light={"layer": "light_ember_underglow", "strength": 0.12, "breathe": 0.2}),
    dressing=[
        # her nest
        *[("ab_vault_door", round(70 + 19 * math.cos(math.radians(a))), round(86 + 14 * math.sin(math.radians(a))), 4, "core") for a in (0, 35, 70, 110, 145, 180, 215, 325)],
        ("den_nest_mound", 62, 80, 4, "core"), ("den_nest_mound", 79, 80, 4, "core"), ("den_egg_cluster", 60, 94, 3, "core"), ("den_egg_cluster", 80, 94, 3, "core"),
        *[("ae_candelabra", x, 23, 3, "core") for x in (30, 60, 80, 110)], ("ae_sigil_banner", 62, 8, 4, "core"), ("ae_sigil_banner", 78, 8, 4, "core"),
        ("ab_war_table", 38, 28, 4, "core"), ("ab_training_dummy", 102, 27, 3, "core"),
        *[("sk_ruin_corner", x, 85, 4, "core") for x in _TEETH[1:3]],
    ])

# ============================================================================================ THE BASTION UNDERCROFT
_STORES = [("ab_plate_shelves", 4), ("ff_salvage", 3), ("wt_sap_barrels", 3), ("sk_cold_brazier", 3), ("ab_rivet_bin", 3), ("sk_broken_column", 4)]
_ROOST = [("wt_harpy_nest", 3), ("wt_harpy_nest", 3), ("sk_ruin_corner", 4), ("wt_wind_charms", 4), ("sk_rubble_flowers", 3)]
P_CROFT = _plan(
    "undercroft", 937, size=(120, 140), door=(60, 1), start=(60, 6),
    desc="The Fallen Bastion's undercroft: two cloisters of vaults and one crossing between them, with the south roof broken in where the "
         "Veyr came through. The garrison's armour's all been stood up along the walls. Somebody's been looking after it.",
    rooms={
        "The Stores": room(rect(12, 12, 108, 26, 2), "paving"),
        "The West Vaults": room(rect(12, 26, 28, 52, 1), "paving"),
        "The East Vaults": room(rect(92, 26, 108, 52, 1), "paving"),
        "The Chapel": room(rect(40, 32, 80, 56, 2), "chapel", edge=[]),
        "The Crossing": room(poly((40, 60), (80, 60), (88, 71), (80, 82), (40, 82), (32, 71)), "paving", edge=[]),
        "The West Walk": room(rect(12, 88, 28, 128, 2), "broken", "wall_veyr", _ROOST),
        "The East Walk": room(rect(92, 88, 108, 128, 2), "broken", "wall_veyr", _ROOST),
        "The Fallen Roof": room(lobes((60, 110, 23, 18)), "nest", "wall_veyr", []),
    },
    links=[([(60, 6), (60, 16)], 9, "paving"), ([(60, 24), (60, 34)], 8, "paving"), ([(20, 50), (24, 62), (38, 68)], 8, "paving"),
           ([(100, 50), (96, 62), (82, 68)], 8, "paving"), ([(60, 54), (60, 62)], 9, "chapel"), ([(60, 80), (60, 94)], 9, "broken"),
           ([(42, 76), (24, 92)], 8, "broken"), ([(78, 76), (96, 92)], 8, "broken"), ([(26, 112), (40, 112)], 8, "broken"), ([(80, 112), (94, 112)], 8, "broken")],
    floors={"paving": (SK + "ae_grand_paving", .66), "chapel": (GZ + "gz_mosaic_worn", .70), "broken": (DW + "dw_broken_cobble", .80), "nest": (SK + "vy_nest_floor", .86)},
    walls={"wall": (SK + "sk_storm_rock", .50), "wall_veyr": (SK + "vy_carved_wall", .54)},
    bosses=[(60, 71, "Warleader Kaskra Bloodcrest")], final="Warleader Kaskra Bloodcrest", chests=[(18, 18), (102, 18), (60, 122)],
    edge=_STORES, bits=[("den_rock_rubble", 1), ("wt_fallen_leaf", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.28}, light={"layer": "light_cave_skylight", "strength": 0.2, "breathe": 0.1}),
    dressing=[
        # the garrison, stood to attention
        *[("ab_armour_rack", x, y, 4, "core") for x in (44, 76) for y in (38, 45, 52)], *[("ab_knight_statue", x, y, 4, "core") for x in (50, 70) for y in (36,)],
        ("ae_winged_guardian", 60, 38, 6, "core"), ("ae_candelabra", 54, 41, 3, "core"), ("ae_candelabra", 66, 41, 3, "core"), ("ab_scroll_brazier", 52, 53, 3, "core"),
        ("ab_scroll_brazier", 69, 53, 3, "core"),
        # the crossing: whose it was, and whose it is
        ("ae_sigil_banner", 44, 64, 4, "core"), ("ae_sigil_banner", 76, 64, 4, "core"), ("wt_skull_rack", 44, 80, 4, "core"), ("wt_skull_rack", 76, 80, 4, "core"),
        ("wt_war_totem", 38, 72, 4, "core"), ("wt_war_totem", 82, 72, 4, "core"),
        # the hole in the roof
        ("wt_wyvern_nest", 48, 104, 5, "core"), ("wt_wyvern_nest", 72, 104, 5, "core"), ("sk_fallen_column", 52, 118, 4, "core"), ("sk_dome_fragment", 72, 119, 5, "core"),
        ("sk_float_cluster", 60, 101, 4, "core"), ("wt_skull_bonfire", 60, 113, 3, "core"), ("sk_heather_clump", 44, 112, 3, "core"),
        *[("sk_stone_lantern", x, y, 4, "core") for x in (20, 100) for y in (30, 46)],
    ])

# ============================================================================================ THE HOLLOW NEST
_CELL = [("wt_harpy_nest", 3), ("wt_wind_charms", 4), ("wt_dead_stub", 4), ("sk_column_nest", 4), ("wt_fork_boulder", 3), ("wt_wyvern_nest", 4)]
SX, SY = 64, 72                                              # the shaft
_ring = [(round(SX + 44 * math.cos(math.radians(a)), 1), round(SY + 36 * math.sin(math.radians(a)), 1)) for a in range(90, 451, 20)]
P_NEST = _plan(
    "hollow_nest", 941, size=(128, 140), door=(64, 139), start=(64, 135),
    desc="The hollow inside the tallest of the Roost Spires. There's a draught going up the middle of it that'd take your hat, and the "
         "war-birds' cells are all round the edge. There's a line of small perches by the drop, and they're all in order.",
    rooms={
        "The Foot of the Spire": room(lobes((64, 124, 16, 11)), "nest"),
        "The Draught": room(lobes((SX, SY, 24, 18)), "ledge", edge=[]),
        "The Low Cells": room(lobes((24, 98, 15, 12), (104, 98, 15, 12)), "nest"),
        "The Keepers' Cells": room(lobes((17, 64, 13, 13), (111, 64, 13, 13)), "nest", edge=[("wt_bamboo_cage", 4), ("wt_harpy_nest", 3), ("wt_rope_hooks", 3), ("ff_salvage", 3)]),
        "The High Cells": room(lobes((29, 34, 14, 11), (99, 34, 14, 11)), "nest"),
        "The Matriarch's Cell": room(lobes((64, 20, 24, 16)), "down", "wall_down", []),
    },
    links=[(_ring, 8, "nest"), ([(64, 114), (64, 86)], 8, "ledge"), ([(22, 72), (44, 72)], 7, "ledge"), ([(84, 72), (106, 72)], 7, "ledge"),
           ([(64, 58), (64, 32)], 8, "ledge"), ([(40, 30), (48, 24)], 7, "down"), ([(88, 30), (80, 24)], 7, "down")],
    floors={"nest": (SK + "vy_nest_floor", .80), "ledge": (SK + "vy_feather_ledge", .76), "down": (SK + "vy_down_floor", .74)},
    walls={"wall": (SK + "vy_spire_wall", .54), "wall_down": (SK + "vy_nest_wall", .58)},
    bosses=[(64, 21, "Mother Skreeva")], final="Mother Skreeva", chests=[(18, 100), (112, 60), (28, 32)],
    edge=_CELL, bits=[("wt_fallen_leaf", 1), ("den_leg_bones", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.26}, light={"layer": "light_cave_skylight", "strength": 0.2, "breathe": 0.12}),
    dressing=[
        # the draught, and the queue for it
        ("lk_updraft", 64, 74, 7, "core"), ("lk_wind_v", 56, 68, 5, False), ("lk_wind_v", 73, 68, 5, False),
        *[("sk_column_nest", x, 86, h, "core") for x, h in zip((47, 51, 55, 72, 76, 81), (2, 2, 3, 3, 4, 5))],
        ("wt_wind_charms", 44, 64, 5, "core"), ("wt_wind_charms", 84, 64, 5, "core"),
        # hers
        ("wt_wyvern_nest", 64, 12, 7, "core"), ("wt_harpy_nest", 50, 16, 4, "core"), ("wt_harpy_nest", 79, 16, 4, "core"), ("den_egg_cluster", 54, 27, 3, "core"),
        ("den_egg_cluster", 75, 27, 3, "core"), ("bone_pile", 48, 25, 3, "core"), ("bone_pile", 82, 25, 3, "core"),
        ("sk_stone_lantern", 56, 118, 4, "core"), ("sk_stone_lantern", 73, 118, 4, "core"),
    ])

KIT = CaveKit("veyrward_march", {SALLY: P_SALLY, CROFT: P_CROFT, NEST: P_NEST})


def _exports(name):
    p = KIT.plans[name]
    return (p["size"], p["door"], p["baked"], KIT.BOSSES[name], KIT.CHESTS[name], KIT.ROOM_NAMES[name],
            lambda: KIT.build(name), lambda: KIT.generate(name))


SALLY_SIZE, SALLY_PORTAL, SALLY_BAKED, SALLY_BOSSES, SALLY_CHESTS, SALLY_ROOMS, build_sally_full, generate_sally = _exports(SALLY)
CROFT_SIZE, CROFT_PORTAL, CROFT_BAKED, CROFT_BOSSES, CROFT_CHESTS, CROFT_ROOMS, build_croft_full, generate_croft = _exports(CROFT)
NEST_SIZE, NEST_PORTAL, NEST_BAKED, NEST_BOSSES, NEST_CHESTS, NEST_ROOMS, build_nest_full, generate_nest = _exports(NEST)
CAVES = {SALLY: generate_sally, CROFT: generate_croft, NEST: generate_nest}
