"""
Hand-built The Emberdeep, 55-58: inside the volcano. SEVEN BOSSES, island hopping. Rebuilt 22 Dec 2026 (Kyle: "make them more unique or
beautiful etc. Make them memorable when possible", "keep in mind movement when possible") on the shape he settled in November: "can we keep it
volcano shaped? ... I still want islands. Don't forget you enter from the NORTH and go south", and "There is not enough landmass and too much
lava!" So it's still one round caldera, the islands are where they were, and they're bigger. The causeways were three tiles wide and they're
seven now, with a crust either side you can walk on. It had one prop in it. Every island's made of something different now.

What you remember: there's a ferry. Somebody ran a boat across a lake of lava, and the landing's still there, with the bell and the board with
the sailings up on it, and the boat's tied up at it burnt down to the waterline.

THE CHAIN, north to south:

    north door -> 1 Cinderhound -> 2 Thrass (west)  -> 4 The Serpent -> 5 Ysmel -> 7 The Caldera
                               \\-> 3 Vok (east)    ->/        \\-> 6 The Mountain's Heart (optional)

EVERY BOSS TEACHES SOMETHING (combat/encounters/batch4.py): the alpha that a long fight's a lost one, Thrass a healing check with a clock, Vok
armour and dodge together, the Serpent when to stop hitting, Ysmel your weakest resistance, and at the end the volcano gets up.

HARD CONTRACTS (world/portal_manager.py): (85, 6) <-> The Ashen Reach (115, 132), the door in the volcano's north face. The Firstborn Ember
stands at (113, 140) on heroic (data/dungeons/heroic_only_bosses.json). THE BUILDING is tools/cave_kit.py; the lake is one of its solid floors.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

NAME, PARENT = "The Emberdeep", "The Ashen Reach"
BAKED = "assets/tiles/emberdeep/baked"
CS, ST, TM = "caves/seamless/", "stonetalon/materials/st_", "tempest/materials/"

_SPIKE = [("lava_spikes", 4), ("rf_obsidian_spikes", 4), ("rf_lava_stalagmite", 4)]
#: name: (lobes, what it's made of, what's round the edge)
ISLANDS = {
    "The Landing Shelf": (((85, 36, 24, 17), (66, 30, 12, 9), (104, 30, 12, 9)), "basalt", [("rf_obsidian_spikes", 4), ("st_obsidian_boulder", 3), ("rf_lava_stalagmite", 3)]),
    "Thrass's Steam": (((42, 64, 22, 17), (58, 54, 12, 10)), "steam", [("st_steam_vents", 4), ("st_fumarole", 5), ("rf_steam_vent", 3)]),
    "The Basalt Shelf": (((128, 66, 23, 18), (112, 56, 12, 10)), "column", [("rf_fallen_pillar", 4), ("st_obsidian_boulder", 4), ("rf_golem_husk", 3)]),
    "The Serpent's Coil": (((72, 100, 27, 15), (48, 96, 14, 12), (96, 104, 14, 12)), "glass", [("rf_obsidian_spikes", 5), ("st_obsidian_boulder", 4)]),
    "The Oracle's Ring": (((128, 126, 24, 20),), "ash", [("rf_brazier", 3), ("rf_skull_spears", 4), ("rf_fallen_pillar", 4)]),
    "The Mountain's Heart": (((31, 125, 17, 14),), "cinder", [("st_cinder_cone", 5), ("rf_lava_stalagmite", 4), ("lava_spikes", 5)]),
    "The Caldera Floor": (((85, 156, 30, 19), (66, 149, 13, 10), (107, 149, 13, 10)), "heart", _SPIKE),
}
STEPPING = {"_step_a": (28, 38, 8, 7), "_step_b": (144, 36, 8, 7), "_step_c": (20, 92, 8, 7), "_step_d": (152, 98, 8, 7), "_step_e": (86, 123, 7, 5)}
ROADS = [([(85, 8), (85, 36)], 9), ([(85, 36), (62, 48), (42, 64)], 7), ([(85, 36), (108, 48), (128, 66)], 7), ([(42, 64), (48, 82), (50, 96)], 7), ([(128, 66), (118, 86), (98, 104)], 7), ([(96, 104), (112, 114), (120, 114)], 7),
         ([(48, 96), (40, 112), (31, 125)], 7), ([(134, 138), (124, 146), (108, 150)], 8), ([(66, 32), (46, 36), (28, 38)], 5), ([(104, 32), (126, 34), (144, 36)], 5), ([(38, 68), (26, 80), (20, 92)], 5), ([(134, 70), (146, 84), (152, 98)], 5),
         ([(74, 104), (80, 114), (86, 123)], 5)]
_all = [e for v in ISLANDS.values() for e in v[0]] + list(STEPPING.values())
_shore = lobes(*[(cx, cy, rx + 2.6, ry + 2.4) for cx, cy, rx, ry in _all])
#: rocks standing out of the lake, where nobody can get to them
_reefs = [(n, x, y, h, "wall") for n, x, y, h in (
    ("lava_spikes", 85, 72, 7), ("st_cinder_cone", 96, 80, 9), ("rf_obsidian_spikes", 74, 78, 6), ("lava_spikes", 20, 58, 6), ("rf_lava_stalagmite", 104, 76, 5), ("lava_spikes", 150, 62, 6), ("st_cinder_cone", 60, 131, 9), ("rf_obsidian_spikes", 108, 128, 5),
    ("lava_spikes", 66, 118, 5), ("rf_lava_stalagmite", 100, 122, 5), ("st_cinder_cone", 148, 152, 8), ("lava_spikes", 134, 158, 6), ("lava_spikes", 24, 108, 5), ("rf_obsidian_spikes", 40, 152, 6), ("lava_spikes", 138, 104, 5), ("rf_obsidian_spikes", 74, 60, 5))]
PLAN = dict(
    region=PARENT, slug="emberdeep", baked=BAKED, seed=557, size=(170, 180), door=(85, 6), start=(85, 10),
    desc="Inside the volcano: a round lake of lava with islands stood in it, and no two of them made of the same thing. Somebody used to run a ferry.",
    rooms={"_under_lake": room(lobes((85, 96, 80, 82)), "lava", edge=[], bits=[]), "_under_shore": room(_shore, "crust", edge=[], bits=[]),
           "The Ember Gate": room(rect(74, 2, 96, 17, 2), "basalt", edge=[], bits=[]),
           **{n: room(lobes(*v[0]), v[1], edge=v[2]) for n, v in ISLANDS.items()}, **{n: room(lobes(e), "basalt", edge=[], bits=[]) for n, e in STEPPING.items()},
           # the hole in the Ring: you go round it, and she stands on the near side
           "_hole_shore": room(lobes((128, 131, 11.5, 8.5)), "crust", edge=[], bits=[]), "_hole": room(lobes((128, 131, 9, 6.2)), "lava", edge=[], bits=[])},
    links=[(p, w + 4, "crust") for p, w in ROADS] + [(p, w, "basalt") for p, w in ROADS],
    solid_floors=("lava",),
    floors={"lava": (CS + "rf_lava_floor_a", 1.28), "crust": (CS + "rf_ash_floor_a", .74), "basalt": (CS + "rf_basalt_floor_a", 1.15), "steam": (ST + "steaming_ground", 1.0), "column": (ST + "basalt", .74), "glass": (ST + "obsidian", .88), "ash": (ST + "ash_plain", .62),
            "cinder": (ST + "scoria", .62), "heart": (CS + "rf_molten_floor_a", .62)},
    walls={"wall": (CS + "rf_basalt_wall_a", .72)},
    cfg=dict(ao=0.50, lip_col=(1.0, 0.52, 0.30), deep_dark=0.42), glows=[("lava", (255, 104, 26), 3.4, .32)],
    bosses=[(85, 36, "Pack-Alpha Cinderhound"), (42, 64, "Thrass, the Geyser Spirit"), (128, 66, "Basalt Guardian Vok"), (72, 100, "The Molten Serpent"), (128, 114, "Flame Oracle Ysmel"), (31, 125, "The Mountain's Heart"), (85, 156, "The Caldera")],
    final="The Caldera",
    chests=[(28, 38), (144, 36), (20, 92), (152, 98), (86, 123), (62, 150), (106, 152)],
    bits=[("den_rock_rubble", 1), ("st_obsidian_boulder", 1)],
    packs=[
        (55, [(85, 14, "Fire Sprite"), (80, 20, "Fire Sprite"), (90, 20, "Cinder Hound")]),
        (55, [(85, 28, "Cinder Hound"), (76, 32, "Fire Sprite"), (94, 32, "Cinder Hound")]),
        (55, [(68, 44, "Flame Elemental"), (60, 50, "Fire Sprite"), (52, 56, "Flame Elemental")]),
        (55, [(38, 58, "Steam Elemental"), (48, 68, "Geyser Spirit"), (40, 74, "Steam Elemental")]),
        (56, [(104, 44, "Ash Wraith"), (112, 52, "Ash Wraith"), (120, 60, "Obsidian Shardling")]),
        (56, [(134, 72, "Basalt Guardian"), (120, 76, "Obsidian Shardling")]),
        (56, [(46, 82, "Magma Elemental"), (50, 94, "Earth Elemental")]),
        (56, [(118, 86, "Magma Elemental"), (104, 96, "Earth Elemental")]),
        (56, [(62, 102, "Sulphur Crawler"), (82, 102, "Molten Serpent"), (94, 106, "Sulphur Crawler")]),
        (57, [(42, 112, "Earth Elemental"), (34, 120, "Basalt Guardian")]),
        (57, [(110, 114, "Ember Swarm"), (122, 120, "Flame Oracle"), (136, 120, "Ash Wraith")]),
        (57, [(128, 138, "Ember Swarm"), (116, 134, "Flame Oracle")]),
        (58, [(108, 142, "Smoke Drake"), (96, 150, "Smoke Drake"), (85, 142, "Lava Lord")]),
        (58, [(68, 154, "Magma Elemental"), (102, 154, "Magma Elemental"), (85, 168, "Lava Lord")]),
    ],
    dressing=_reefs + [
        # the ferry
        ("em_landing", 102, 23, 6, "wall"), ("em_burnt_ferry", 110, 19, 3, "wall"), ("dw_names_board", 96, 31, 3, "core"), ("rf_brazier", 107, 31, 3, "core"), ("stv_ships_bell", 102, 32, 3, "core"),
        ("rf_brazier", 77, 13, 4, "core"), ("rf_brazier", 93, 13, 4, "core"), ("bone_pile", 78, 40, 3, "core"), ("bone_pile", 94, 41, 3, "core"), ("den_nest_mound", 85, 28, 4, "core"),
        # thrass's: the pools it comes up out of
        ("st_fumarole", 42, 54, 7, "core"), ("st_steam_vents", 52, 72, 5, "core"), ("st_steam_vents", 30, 60, 5, "core"),
        # the basalt shelf: what he's guarding is the ones that didn't get finished
        ("rf_golem_husk", 118, 62, 5, "core"), ("rf_golem_husk", 138, 62, 5, "core"), ("rf_golem_husk", 122, 76, 5, "core"), ("rf_golem_husk", 136, 77, 5, "core"),
        ("rf_lava_fissure", 60, 104, 4, False), ("rf_lava_fissure", 88, 98, 4, False),
        # the ring
        ("rf_obsidian_throne", 128, 111, 6, "core"), ("rf_brazier", 116, 116, 4, "core"), ("rf_brazier", 140, 116, 4, "core"), ("rf_cult_circle", 128, 120, 5, False),
        # the heart: it's coming up through the middle of the island
        ("st_cinder_cone", 31, 117, 9, "core"), ("rf_lava_fissure", 24, 128, 4, False), ("rf_lava_fissure", 39, 128, 4, False),
        ("rf_lava_fissure", 72, 158, 5, False), ("rf_lava_fissure", 98, 160, 5, False), ("rf_lava_fissure", 85, 147, 5, False), ("st_cinder_cone", 70, 146, 8, "core"), ("st_cinder_cone", 100, 146, 8, "core"),
    ])

KIT = CaveKit("emberdeep", {NAME: PLAN})
W, H = PLAN["size"]
PORTAL = PLAN["door"]
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES[NAME], KIT.CHESTS[NAME], KIT.ROOM_NAMES[NAME]
TRASH = []


def build_emberdeep():
    return KIT.build(NAME)


def generate_emberdeep():
    zone = KIT.generate(NAME)
    TRASH[:] = list(zone.trash_spawns)
    return zone


if __name__ == "__main__":
    z = generate_emberdeep()
    print(z.name, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns))
