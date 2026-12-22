"""
Hand-built Wetlands caves (claude/wetlands_plan.md, "Caves"). Caves, not dungeons: three bosses pinned by the map, trash rolled from the
cave's own table (zone.fixed_spawns = False). Kyle, 8 Dec 2026: "Dont make them bare bones", "still want quality". Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

  THELGEN ROCK      under the crag in Wetlands North (96,44), 31-33. THE TRIDENT. The Shaft, the Fork, and three ways on: the Slime Pits, the
                    Wellspring where the ooze comes up, and an old Dwarven Dig. What you remember: Foreman Grisk's put a fence of spikes
                    right across the dig, and he's on the wrong side of it, and they're pointing at him.
  THE DROWNED PENS  under Grim Batol's foot in Wetlands South (168,70), 35-37. THE CELL ROW. One long flooded hall of pens, the Handlers'
                    Barracks off it, and the Breeding Floor. What you remember: there's a board on every pen with a number on it, and
                    somebody's crossed the numbers out and written names.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

THELGEN, PENS = "Thelgen Rock", "The Drowned Pens"
CAVES = (THELGEN, PENS)
SLUG = {THELGEN: "thelgen_rock", PENS: "drowned_pens"}
BAKED = {n: f"assets/tiles/wetlands/baked_{SLUG[n]}" for n in CAVES}
PARENT = {THELGEN: "Wetlands North", PENS: "Wetlands South"}
SP, TF = "silverpine/materials/sp_", "tirisfal/materials/tf_"


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, **kw)


_OOZE = [("fr_ooze_pool", 3), ("fz_flesh_sac", 4), ("den_glow_mushrooms", 3), ("den_stalagmite_pair", 4), ("fz_ooze_fall", 5), ("den_stalactites", 3)]
P_THELGEN = _plan(
    THELGEN, 1283, size=(146, 134), door=(73, 133), start=(73, 129),
    desc="The ooze cave under the crag. It's what's getting into the town's well, and there's a lot more of it down here. Off to the east the walls go square, and "
         "somebody's hammering, very slowly.",
    rooms={
        "The Shaft": room(lobes((73, 116, 18, 11)), "mud"),
        "The Fork": room(lobes((73, 84, 25, 16)), "mud"),
        "The Slime Pits": room(lobes((27, 50, 22, 22)), "slime", "wall_wet", _OOZE),
        "The Wellspring": room(lobes((74, 28, 30, 18)), "slime", "wall_wet", []),
        "The Dwarven Dig": room(rect(104, 34, 140, 88, 2), "flag", "wall_cut", []),
    },
    links=[([(73, 108), (73, 94)], 15, "mud"), ([(56, 78), (40, 64)], 13, "mud"), ([(73, 72), (74, 42)], 14, "mud"), ([(92, 80), (110, 76)], 13, "flag"), ([(40, 36), (52, 30)], 11, "slime"), ([(98, 32), (112, 40)], 11, "flag")],
    floors={"mud": (SP + "bog_mud", .76), "slime": (SP + "cave_floor", .74), "flag": (SP + "flagstone", .72)},
    walls={"wall": (SP + "cave_wall", .66), "wall_wet": (SP + "rock_wall", .60), "wall_cut": (TF + "stone_wall", .60)},
    pools=[(22, 44, 8, 6, 0), (32, 60, 8, 5, 0), (62, 26, 9, 6, 0), (88, 26, 9, 6, 0)], water=(TF + "plague_slime", .92, TF + "plague_slime", .66), glows=[("pool", (150, 230, 80), 2.8, .38)],
    bosses=[(74, 28, "The Mother of Ooze"), (122, 50, "Foreman Grisk"), (30, 50, "The Slime-Glutted Lurker")], final="The Mother of Ooze", chests=[(12, 56), (134, 82), (58, 90)],
    edge=[("den_stalagmite_pair", 4), ("den_glow_mushrooms", 3), ("fz_collapsed_support", 4), ("den_stalactites", 3)], bits=[("den_rock_rubble", 1), ("den_leg_bones", 1)],
    dressing=[
        # his fence
        *[("stv_stakes", x, 66, 4, "core") for x in (108, 114, 130, 136)], ("di_brazier", 110, 56, 4, "core"), ("di_brazier", 134, 56, 4, "core"), ("di_ore_cart", 132, 42, 3, "core"), ("rf_tool_rack", 122, 38, 3, "core"), ("dh_bedrolls", 112, 44, 2, "core"), ("den_campfire_ashes", 118, 58, 2, False),
        ("di_rubble", 110, 82, 3, "core"), ("di_dwarf_statue", 136, 38, 5, "core"), ("di_dwarf_statue", 108, 38, 5, "core"), ("den_dead_recruit", 124, 78, 2, "core"), ("den_backpack", 116, 74, 2, "core"), ("di_steam_pipes", 135, 76, 4, "core"),
        # where it comes up
        ("fz_ooze_fall", 74, 13, 7, "core"), ("fz_flesh_sac", 52, 20, 5, "core"), ("fz_flesh_sac", 97, 20, 5, "core"), ("fz_flesh_sac", 60, 40, 4, "core"), ("fz_flesh_sac", 90, 40, 4, "core"), ("dw_black_well", 74, 40, 4, "core"),
        ("fz_collapsed_support", 64, 112, 4, "core"), ("rf_supply_crates", 83, 114, 3, "core"), ("den_torch", 62, 80, 3, "core"),
    ])

#: a pen: its cage, its board, its water
_pens = []
for _i, _x in enumerate((30, 50, 70, 90)):
    for _y in (47, 87):
        _pens += [(("kennel_cage_empty", "di_cage")[(_i + _y) % 2], _x - 5, _y, 4, "core"), ("cs_note_board", _x + 5, _y, 3, "core")]
P_PENS = _plan(
    PENS, 1289, size=(172, 134), door=(0, 66), start=(5, 66),
    desc="The Dragonmaw's pens under Grim Batol's foot, flooded to the shin. Every pen's open. There's a board on each one, and somebody's got very nice "
         "handwriting for an orc.",
    rooms={
        "The Flooded Stair": room(rect(4, 58, 20, 76, 1), "crypt", edge=[]),
        "The Pen Row": room(rect(16, 56, 114, 78, 1), "crypt", edge=[]),
        **{f"_pen{i}": room(rect(x - 8, y0, x + 8, y1, 1), "flag", edge=[]) for i, (x, y0, y1) in enumerate([(x, a, b) for a, b in ((38, 58), (76, 95)) for x in (30, 50, 70, 90)])},
        "The Last Cell": room(rect(80, 8, 112, 32, 2), "flag", "wall_cut", []),
        "The Handlers' Barracks": room(rect(44, 104, 100, 126, 2), "flag", "wall_cut", []),
        "The Breeding Floor": room(lobes((139, 66, 29, 30)), "crypt", "wall_cut", []),
    },
    links=[([(104, 60), (100, 26)], 11, "flag"), ([(102, 74), (92, 110)], 11, "flag"), ([(110, 67), (124, 67)], 16, "crypt"), ([(108, 22), (130, 28), (138, 44)], 10, "crypt"), ([(96, 114), (128, 106), (138, 88)], 10, "crypt")],
    floors={"crypt": (TF + "crypt_floor", .74), "flag": (SP + "flagstone", .72)},
    walls={"wall": (TF + "stone_wall", .60), "wall_cut": (TF + "stone_wall", .52)},
    pools=[(34, 67, 13, 5, 0), (62, 67, 13, 5, 0), (90, 67, 12, 5, 0), (139, 82, 13, 7, 0), (139, 50, 13, 6, 0)], water=(TF + "pond_shallow", .86, TF + "pond_deep", .72), glows=[("pool", (120, 180, 190), 1.8, .18)],
    bosses=[(140, 66, "Kaelthrasa the Unchained"), (72, 116, "Pen-Master Grukhar"), (96, 18, "Chainscale")], final="Kaelthrasa the Unchained", chests=[(48, 122), (106, 12), (162, 70)], bits=[("den_leg_bones", 1)],
    dressing=_pens + [
        *[("rf_brazier", x, y, 4, "core") for x, y in ((40, 58), (60, 58), (80, 58), (40, 77), (60, 77), (80, 77))],
        # the last of them, still on it
        ("stv_chain_heap", 84, 14, 4, "core"), ("stv_chain_heap", 108, 26, 4, "core"), ("kh_chain_anchor", 86, 28, 5, "core"), ("cs_note_board", 96, 12, 4, "core"), ("fz_carcass_heap", 106, 14, 3, "core"),
        # the handlers'
        ("vot_fire_pit", 72, 122, 3, "core"), ("bbc_weapon_rack", 50, 108, 4, "core"), ("bbc_weapon_rack", 94, 108, 4, "core"), *[("dh_bedrolls", x, 110, 2, "core") for x in (60, 66, 80, 86)], ("vot_war_banner", 56, 107, 4, "core"), ("vot_war_banner", 89, 107, 4, "core"), ("dw_names_board", 72, 107, 4, "core"), ("dw_mess_table", 58, 120, 4, "core"),
        # the floor
        *[("den_egg_cluster", x, y, 4, "core") for x, y in ((120, 52), (158, 52), (120, 82), (158, 82))], *[("den_eggshell_pile", x, y, 2, False) for x, y in ((126, 60), (152, 74), (150, 58))], *[("kh_chain_anchor", x, y, 5, "core") for x, y in ((124, 44), (154, 44), (124, 90), (154, 90))], ("fz_carcass_heap", 160, 66, 4, "core"),
    ])

KIT = CaveKit("wetlands", {THELGEN: P_THELGEN, PENS: P_PENS})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
PORTAL = {n: p["door"] for n, p in KIT.plans.items()}
PORTALS = {n: [d] for n, d in PORTAL.items()}
START = {n: p["start"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate
