"""
Hand-built Burning Steppes caves (claude/badlands_gorge_steppes_brief.md). Caves, not dungeons: bosses pinned by the map, trash
rolled from the cave's own table (zone.fixed_spawns = False), no set packs. Blackrock Mountain stays a sealed door.

Rebuilt 22 Dec 2026 (Kyle: "make them more unique or beautiful etc. Make them memorable when possible", and of the way they're
walked, "keep in mind movement when possible. That's why I don't like tight spirals"). Same names, bosses, loot and quests.

  THE DREADMAUL DEN   under Dreadmaul Rock in the East Steppes (168,20), 53-54. THE COIL. It still winds round and down like the
                      scouts said, but it's a road wide enough for a cart, and there's a hole knocked through on every side
                      where somebody got impatient. What you remember: the warlord's toy village. It's made of real tents.
  THE KURGAN          under the kurgan field in the West Steppes (22,124), 56-57. THE CROSS. A long passage with a stone rider
                      every few steps and all of them turned to look at you, a square tomb with a whole herd buried standing
                      up round it, facing in, and a grave at the end of every arm.
  THE EMBER CLUTCH    under the brood's rise on the Scorch (176,18), 59-60. THE HONEYCOMB. Egg-chambers packed together in the
                      hot rock, each opening into its neighbours, so there's no one way through. What you remember: one egg's
                      gone cold, and somebody's built fires round it and wrapped it up in stolen blankets.

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_burning_steppes_caves
HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan.
"""
import math

from tools.cave_kit import CaveKit, lobes, rect, room

DEN, KURGAN, CLUTCH = "The Dreadmaul Den", "The Kurgan", "The Ember Clutch"
CAVES = (DEN, KURGAN, CLUTCH)
SLUG = {DEN: "dreadmaul_den", KURGAN: "kurgan", CLUTCH: "ember_clutch"}
BAKED = {n: f"assets/tiles/burning_steppes/baked_{SLUG[n]}" for n in CAVES}
PARENT = {DEN: "The East Steppes", KURGAN: "The West Steppes", CLUTCH: "The Scorch"}
CS, ST, BD = "caves/seamless/", "stonetalon/materials/st_", "badlands/materials/"


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, **kw)


def _arc(cx, cy, rx, ry, a0, a1, step=15):
    n = max(2, int(abs(a1 - a0) / step) + 1)
    return [(round(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), 1),
             round(cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1))), 1)) for i in range(n)]


# ============================================================================================ THE DREADMAUL DEN
CX, CY = 74, 60
_OGRE = [("bone_pile", 3), ("dw_ogre_banner", 4), ("fe_ogre_skull_totem", 4), ("fe_woodpile", 3), ("dw_carcass_heap", 3),
         ("loot_crate_barrel", 3), ("dw_ogre_hut", 5), ("dw_skull_totem", 4)]
#: the coil's own wall, lit as you go: a brazier or a heap every so often, on the inside of the bend
_road = []
for _i, (_x, _y) in enumerate(_arc(CX, CY, 47, 39, 78, 395, 17)):
    _road.append((("ritual_brazier", 4), ("bone_pile", 2), ("fe_woodpile", 3), ("ritual_brazier", 4), ("dw_ogre_banner", 4))[_i % 5])
    _road[-1] = (_road[-1][0], round(_x), round(_y), _road[-1][1], "core")
P_DEN = _plan(
    DEN, 781, size=(148, 128), door=(74, 127), start=(74, 123),
    desc="The Dreadmaul ogres' den under their rock. The road winds round and down to the warlord's hall in the middle, unless "
         "you use the holes in the walls, which is what the ogres do. It smells of smoke and old meat.",
    rooms={
        "The First Turn": room(lobes((74, 108, 18, 10)), "dirt"),
        "Old Spit's Kitchen": room(lobes((24, 48, 15, 17), (32, 34, 9, 8)), "ash", edge=[]),
        "The Kennels": room(lobes((74, 16, 22, 10)), "straw", edge=[]),
        "The Storm Shelf": room(lobes((124, 52, 15, 16)), "dark", edge=[]),
        "The Warlord's Hall": room(lobes((74, 60, 20, 15)), "hall", "wall_hall", []),
        "The Little Village": room(lobes((108, 96, 14, 11)), "grass", edge=[]),
    },
    links=[(_arc(CX, CY, 52, 44, 90, 380), 10, "dirt"),                  # the first turn, nearly all the way round
           (_arc(CX, CY, 34, 28, 20, 275), 9, "dirt"),                   # the second, back round to the north
           ([(121, 76), (106, 70)], 8, "dirt"), ([(76, 33), (75, 48)], 8, "hall"),
           # the holes in the walls
           ([(74, 102), (74, 86)], 6, "dirt"), ([(36, 62), (44, 62)], 6, "dirt"), ([(74, 24), (74, 34)], 6, "dirt"),
           ([(55, 62), (44, 64)], 6, "hall"), ([(92, 60), (112, 54)], 6, "dirt"),
           ([(90, 108), (100, 102)], 7, "dirt"), ([(112, 88), (118, 80)], 7, "dirt")],
    floors={"dirt": (CS + "rf_trogg_floor_a", .92), "ash": (CS + "rf_ash_floor_a", .95), "straw": (CS + "keep_kennel_a", .86),
            "dark": (CS + "castle_floor_a", .70), "hall": (CS + "rf_scaffold_floor_a", .82), "grass": ("tirisfal/materials/tf_withered_meadow", .80)},
    walls={"wall": (CS + "cave_wall_2_a", .66), "wall_hall": (CS + "dg_wall_a", .74)},
    solid_pools=True,
    pools=[(22, 46, 5.5, 3.6, 0)], water=(CS + "rf_ash_floor_a", .60, CS + "rf_lava_floor_a", 1.0),
    glows=[("pool", (255, 120, 40), 3.2, .60)],
    bosses=[(30, 54, "Old Spit"), (124, 50, "Stormcaller Mok'gash"), (74, 58, "Warlord Krull Dreadmaul")],
    final="Warlord Krull Dreadmaul", chests=[(66, 12), (132, 62), (112, 101)],
    edge=_OGRE, bits=[("bone_pile", 1), ("skull_pile", 1), ("den_leg_bones", 1), ("den_rock_rubble", 1)],
    dressing=_road + [
        # the kitchen: three spits over one fire pit, and the pantry
        ("fe_ogre_spit", 18, 41, 5, "core"), ("fe_ogre_spit", 28, 40, 5, "core"), ("fe_ogre_spit", 16, 55, 5, "core"),
        ("dw_ogre_cookpot", 36, 44, 4, "core"), ("dw_carcass_heap", 22, 61, 3, "core"), ("dw_carcass_heap", 34, 32, 3, "core"),
        ("pl_butcher_block", 32, 62, 3, "core"), ("fe_smokehouse", 26, 32, 5, "core"),
        # the kennels
        ("kennel_cage_worg", 58, 13, 3, "core"), ("kennel_cage_empty", 64, 20, 3, "core"), ("kennel_cage_worg", 84, 13, 3, "core"),
        ("kennel_cage_worg", 90, 19, 3, "core"), ("dw_bone_nest", 80, 21, 2, "core"), ("den_nest_mound", 68, 12, 2, "core"),
        # the altar and what it calls down
        ("fz_rune_stone", 116, 44, 4, "core"), ("fz_rune_stone", 132, 44, 4, "core"), ("fr_ritual_circle", 124, 60, 4, False),
        ("dw_skull_totem", 116, 60, 4, "core"), ("dw_skull_totem", 133, 58, 4, "core"), ("ritual_brazier", 120, 40, 4, "core"),
        ("ritual_brazier", 129, 40, 4, "core"),
        # the hall: his chair, his table, and his dinner
        ("bbc_throne", 74, 51, 5, "core"), ("banquet_table", 64, 60, 4, "core"), ("dw_ogre_banner", 68, 50, 5, "core"),
        ("dw_ogre_banner", 81, 50, 5, "core"), ("dw_carcass_heap", 84, 60, 4, "core"), ("fe_ogre_bonfire", 62, 68, 4, "core"),
        ("fe_ogre_bonfire", 86, 68, 4, "core"), ("bone_pile", 90, 56, 3, "core"),
        # the little village: every tent he's ever stolen, set out in a street, with a fence round it and a horse in the yard
        ("nb_ger_small", 100, 92, 3, "core"), ("nb_ger_small", 106, 89, 3, "core"), ("nb_ger_small", 112, 90, 3, "core"),
        ("nb_ger_large", 117, 96, 4, "core"), ("nb_corral", 101, 101, 3, "core"), ("nb_cart", 108, 104, 2, "core"),
        ("nb_nine_banners", 108, 96, 2, "core"), ("dw_horse_skeleton", 115, 103, 2, "core"), ("nb_felt_rack", 98, 97, 2, "core"),
    ])

# ============================================================================================ THE KURGAN
TX, TY = 70, 62
_GRAVE = [("dw_gravestone", 3), ("bone_pile", 2), ("dw_horse_skeleton", 3), ("fz_rune_stone", 4), ("candelabra", 3), ("nb_felt_rack", 3)]
#: the herd: standing up, all the way round him, facing in
_herd = [("dw_horse_skeleton", round(x), round(y), 4, "core") for x, y in _arc(TX, TY + 1, 17, 14, 20, 160, 28) + _arc(TX, TY + 1, 17, 14, 200, 340, 28)]
#: the stone riders down the passage, one either side every few steps
_stones = [(n, x, y, 4, "core") for y, n in zip(range(94, 124, 7), ("fz_rune_stone", "dw_warning_cairn", "fz_rune_stone",
                                                                     "fz_rune_stone", "dw_warning_cairn")) for x in (65, 76)]
P_KURGAN = _plan(
    KURGAN, 787, size=(140, 132), door=(70, 131), start=(70, 127),
    desc="A burial mound that came through with the steppe: a long passage in, a square tomb, and graves off it like the arms of a "
         "cross. The stones along the passage have all been turned round to look at you.",
    rooms={
        "The Dromos": room(rect(61, 88, 79, 128, 1), "flag", edge=[]),
        "The Central Tomb": room(rect(47, 42, 93, 82, 3), "stone", "wall_tomb", []),
        "_the dais": room(rect(62, 54, 78, 69, 3), "gold", "wall_tomb"),
        "The North Grave": room(lobes((70, 15, 19, 11)), "earth", "wall_tomb"),
        "The West Grave": room(lobes((18, 62, 14, 14)), "earth", "wall_tomb", []),
        "The East Grave": room(lobes((122, 62, 14, 14)), "earth", "wall_tomb"),
        "The Horse Grave": room(lobes((112, 104, 18, 13)), "grass", edge=[]),
        "The Child's Grave": room(lobes((29, 104, 14, 11)), "grass", edge=[]),
    },
    links=[([(70, 80), (70, 90)], 9, "flag"), ([(70, 44), (70, 22)], 8, "stone"), ([(49, 62), (28, 62)], 8, "stone"),
           ([(91, 62), (112, 62)], 8, "stone"),
           # the holes the riders come and go by, from grave to grave behind the tomb
           ([(20, 50), (28, 30), (54, 16)], 7, "earth"), ([(120, 50), (112, 30), (86, 16)], 7, "earth"),
           ([(20, 74), (26, 96)], 7, "earth"), ([(120, 74), (114, 94)], 7, "earth"),
           ([(40, 106), (62, 108)], 6, "flag"), ([(78, 108), (96, 106)], 6, "flag")],
    floors={"flag": (CS + "castle_floor_a", .74), "stone": (CS + "castle_floor_b_a", .80), "earth": ("tirisfal/materials/tf_graveyard_earth", .74),
            "gold": ("sky/ground/ae_gold_floor", .66), "grass": ("tirisfal/materials/tf_withered_meadow", .66)},
    walls={"wall": (CS + "cave_wall_1_b", .62), "wall_tomb": (CS + "castle_wall_dark_a", .84)},
    bosses=[(18, 60, "The Balbal Warden"), (112, 102, "The Horse Queen"), (70, 62, "Tarqitai, the Gilded Rider")],
    final="Tarqitai, the Gilded Rider", chests=[(70, 10), (130, 60), (24, 108)],
    edge=_GRAVE, bits=[("den_leg_bones", 1), ("skull_pile", 1), ("den_rock_rubble", 1)],
    dressing=_herd + _stones + [
        ("vz_treasure_pile", 63, 56, 3, "core"), ("vz_treasure_pile", 77, 56, 3, "core"), ("ritual_brazier", 51, 48, 4, "core"),
        ("ritual_brazier", 89, 48, 4, "core"), ("ritual_brazier", 51, 79, 4, "core"), ("ritual_brazier", 89, 79, 4, "core"),
        ("sm_sarcophagus", 70, 57, 3, "core"),
        # the warden's grave: a ring of empty places where the others stood
        ("fz_rune_stone", 9, 56, 5, "core"), ("fz_rune_stone", 9, 68, 5, "core"), ("fz_rune_stone", 18, 51, 5, "core"),
        ("fz_rune_stone", 18, 74, 5, "core"), ("den_torch", 26, 55, 2, "core"), ("den_torch", 26, 70, 2, "core"),
        # the queen's: her horses, her tent, her cart
        ("nb_ger_large", 122, 98, 5, "core"), ("dw_horse_skeleton", 103, 99, 3, "core"), ("dw_horse_skeleton", 103, 107, 3, "core"),
        ("dw_horse_skeleton", 110, 113, 3, "core"), ("dw_horse_skeleton", 119, 111, 3, "core"), ("nb_cart", 125, 106, 3, "core"),
        ("nb_nine_banners", 112, 95, 4, "core"),
        # the small one: somebody's kept a lamp lit here, and nothing in the mound comes near it
        ("dw_gravestone", 29, 98, 2, "core"), ("ps_bog_lantern_post", 25, 100, 3, "core"), ("nb_ovoo", 35, 100, 4, "core"),
        ("ps_ivory_figurine", 29, 103, 2, "core"), ("fe_flower_shrub", 22, 104, 2, "core"),
        ("fz_collapsed_support", 64, 91, 4, "core"), ("fz_collapsed_support", 77, 91, 4, "core"),
    ])

# ============================================================================================ THE EMBER CLUTCH
#: the cells: (x, y, rx, ry). Six to a neighbour, less the ones that are full of fire
CELLS = [(22, 114, 13, 11), (52, 114, 13, 11), (82, 114, 13, 11), (112, 114, 13, 11),
         (37, 90, 13, 11), (67, 90, 13, 11), (97, 90, 13, 11), (127, 90, 13, 11),
         (22, 66, 13, 11), (52, 66, 13, 11), (82, 66, 13, 11), (112, 66, 14, 11),
         (37, 42, 13, 11), (67, 42, 13, 11), (127, 42, 13, 11), (22, 19, 13, 11)]
_FIRE = (5, 10, 14)                                         # cells with a pool of it in the middle
_necks = []
for _i, _a in enumerate(CELLS):
    for _b in CELLS[_i + 1:]:
        if math.hypot(_a[0] - _b[0], (_a[1] - _b[1]) * 1.05) < 32:
            _necks.append(([_a[:2], _b[:2]], 7, "ash"))
_eggs = []
for _i, (_x, _y, _rx, _ry) in enumerate(CELLS):
    if _i in (0, 3, 12, 11) or _i in _FIRE:                 # the way in, the cold cell, and the bosses' own
        continue
    _eggs += [("fe_egg_cluster" if _i % 2 else "den_egg_cluster", _x - 7, _y + 4, 3, "core"),
              ("den_egg_cluster" if _i % 3 else "fe_egg_cluster", _x + 7, _y - 4, 3, "core"),
              ("rf_lava_stalagmite", _x + (6 if _i % 2 else -6), _y + (6 if _i % 2 else -6), 4, "core")]
P_CLUTCH = _plan(
    CLUTCH, 793, size=(148, 132), door=(22, 131), start=(22, 127),
    desc="The black dragonflight's egg-chambers in the hot rock under the brood's rise, packed together like a honeycomb. The eggs "
         "are warm, and some of them are moving. Only one of them isn't.",
    rooms={
        **{f"_cell {i}": room(lobes(c), "ash" if c[1] > 80 else "basalt", "wall" if c[1] > 80 else "wall_hot") for i, c in enumerate(CELLS)},
        "The Throat": room(lobes((22, 114, 13, 11)), "ash", edge=[("rf_obsidian_spikes", 3), ("dw_ember_ash", 2)]),
        "The Warm Cells": room(lobes((67, 90, 13, 11)), "ash", edge=[]),
        "The Cold Cell": room(lobes((112, 114, 13, 11)), "cold", edge=[]),
        "Scaldmaw's Watch": room(lobes((37, 42, 13, 11)), "basalt", "wall_hot", edge=[("dw_bone_nest", 3), ("dw_carcass_heap", 3), ("rf_obsidian_spikes", 4)]),
        "The Twins' Roost": room(lobes((112, 66, 14, 11)), "basalt", "wall_hot", edge=[("fe_hippogryph_nest", 4), ("dw_carcass_heap", 3)]),
        "The Brood Chamber": room(lobes((94, 24, 27, 16)), "glass", "wall_hot", []),
    },
    links=_necks + [([(67, 42), (80, 30)], 8, "basalt"), ([(127, 42), (112, 30)], 8, "basalt"), ([(34, 19), (68, 20)], 7, "basalt")],
    floors={"ash": (CS + "rf_ash_floor_a", .92), "basalt": (CS + "rf_basalt_floor_a", .95), "cold": (ST + "ash_plain", .74),
            "glass": (ST + "obsidian", .78)},
    walls={"wall": (CS + "rf_obsidian_wall_a", .80), "wall_hot": (CS + "rf_lava_wall_a", .70)},
    pools=[(67, 90, 6, 4.6, 0), (82, 66, 6.4, 4.8, 0), (127, 42, 6, 4.6, 0), (76, 14, 6, 4, 0), (112, 14, 6, 4, 0)],
    water=(ST + "obsidian", .80, CS + "rf_molten_floor_a", 1.05), glows=[("pool", (255, 116, 34), 3.6, .72)],
    bosses=[(37, 42, "Scaldmaw the Clutchkeeper"), (112, 66, "The Ashwing Twins"), (94, 25, "Vaelathra, Brood of the Scorch")],
    final="Vaelathra, Brood of the Scorch", chests=[(22, 18), (138, 90), (52, 118)],
    bits=[("den_eggshell_pile", 1), ("bone_pile", 1), ("den_rock_rubble", 1)], edge=[],
    cfg=dict(foam_col=(255, 170, 80), lip_col=(0.95, 0.55, 0.3)),
    dressing=_eggs + [
        # the cold cell: one egg, four fires, and every blanket she's ever stolen
        ("fe_egg_cluster", 112, 113, 2, "core"), ("campfire_ring", 105, 109, 3, "core"),
        ("campfire_ring", 119, 109, 3, "core"), ("campfire_ring", 105, 119, 3, "core"), ("campfire_ring", 119, 119, 3, "core"),
        ("nb_felt_rack", 108, 106, 3, "core"), ("nb_felt_rack", 116, 106, 3, "core"), ("nb_felt_rack", 122, 114, 3, "core"),
        ("si_rug_cushions", 112, 117, 3, "core"),
        # the brood chamber: the last of them, banked up along the back wall
        *[("fe_egg_cluster", x, 13, 4, "core") for x in (84, 94, 104)], ("den_egg_cluster", 89, 11, 3, "core"), ("den_egg_cluster", 99, 11, 3, "core"),
        ("rf_lava_stalagmite", 72, 28, 5, "core"), ("rf_lava_stalagmite", 116, 28, 5, "core"), ("rf_obsidian_spikes", 80, 35, 4, "core"),
        ("rf_obsidian_spikes", 108, 35, 4, "core"), ("dw_bone_heap", 86, 34, 3, "core"), ("dw_carcass_heap", 102, 34, 3, "core"),
        ("lava_spikes", 62, 86, 3, "core"), ("lava_spikes", 88, 62, 3, "core"), ("dw_fume_vent", 121, 38, 3, "core"),
    ])

KIT = CaveKit("burning_steppes", {DEN: P_DEN, KURGAN: P_KURGAN, CLUTCH: P_CLUTCH})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
PORTALS = {n: [p["door"]] for n, p in KIT.plans.items()}
START = {n: p["start"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate
