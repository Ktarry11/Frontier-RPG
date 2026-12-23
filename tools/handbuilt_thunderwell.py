"""
Hand-built THE THUNDERWELL, levels 30-34: the Stormbelt's dungeon, under the Eye (project doc
claude/caelora_24_48_brief.md). One map, five bosses.

Kyle, 15 Dec 2026: the Stormbelt is an "Endless thunderstorm" with crystal mines run by Ascendancy press-gangs. The
Thunderwell is why. The Kharad built it, ages ago, as a storm-engine: it drew the lightning down into a well of crystal
and kept the storms off their islands. The Ascendancy found it, restarted it and turned it round. Now it pulls the
storm down on purpose, every bolt charging crystal for the Admiralty's warships, and it never stops pulling.

A CIRCUIT, the only plan of its kind on the route: the engine was built like one, and the Ascendancy has wired it like
one. Straight traces at right angles between pads, every room a part:
    The Intake ............ south-west: the way in from the Eye, the press-gangs' muster floor
        1 Press-Captain Orrel Dask      the press-gangs' captain, east of the intake on the press floor
    The Press Floor ....... south: where the prisoners are sorted for the mines
    The Capacitor Banks ... south-east: rows of coils holding the charge, the storm bottled in them
        2 The Bottled Tempest           a storm elemental they caught and stoppered in crystal; it got out
    The Charging Rail ..... the middle: one long hall where crystal rides the rail under the lightning
    The Artificers' Gallery north-west: the Ascendancy's engineers and their workshop
        3 Chief Artificer Maren Coyle   who rebuilt the engine and turned it round
    The Relay ............. north: the junction every trace runs through
        4 Stormwright Ilsabeth Quist    the Ascendancy's storm-caller, who keeps the engine pulling
    The Well .............. north-east: the well itself, an octagon round the shaft
        5 The Thunderwell's Heart       the storm the engine has pulled down, caught at the bottom and furious
    then the fast exit, one way, out of the well's east side and back up into the Eye

The traces loop (the intake, the press floor, the banks and the rail make one circuit; the rail, the gallery and the
relay another), so a party can take the middle bosses in either order.

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: there's one live wire set into the floor. It starts by the
prisoners' cages at the door, runs through every hall in the place, and it's going where you're going.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (0,112) <-> the Stormbelt (100,82), the Eye
  FAST_EXIT (149,40) -> the Stormbelt, past the Heart
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Thunderwell"
BAKED = "assets/tiles/sky/baked_thunderwell"
REGION = "The Stormbelt"
DOOR = (0, 112)
FAST_EXIT = (149, 40)
SLUG = {NAME: "thunderwell"}
DESC = {NAME: "The Kharad's storm-engine under the Eye, rewired by the Ascendancy. One live wire runs through the floor of every hall, past "
              "the cages and the coils and along the charging rail, and it ends at the well where the storm comes down."}
EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.42},
               light={"layer": "light_crystal_cave", "strength": 0.30, "breathe": 0.40},
               particles={"sprites": ["p_spark_lightning"], "count": 5, "size": 0.35, "fall": 0, "wind": 3,
                          "sway": 8, "spin": 30})
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


_COIL = [("ae_engine_pylon", 6), ("cs_storm_rod", 5), ("kh_lantern", 5)]
PLANS = {
    NAME: dict(
        seed=1301, size=(150, 130), door=DOOR, start=(6, 112), more_doors=[FAST_EXIT],
        rooms={"The Intake": room(poly((3, 98), (34, 98), (42, 106), (42, 119), (34, 127), (3, 127)), "plates", edge=[("ae_supply_crates", 5), ("ab_standard", 5), ("ae_crystal_crates", 4), ("ab_rivet_bin", 3)]),
               "The Press Floor": room(rect(52, 96, 88, 126, 4), "iron", edge=[("ab_chain_coil", 3), ("ab_standard", 5), ("ab_workbench", 4)]),
               "The Capacitor Banks": room(rect(98, 88, 146, 127, 8), "iron", edge=_COIL), "The Charging Rail": room(rect(8, 56, 140, 76, 4), "plates", edge=_COIL),
               "The Artificers' Gallery": room(poly((14, 8), (38, 8), (48, 18), (48, 36), (38, 46), (14, 46), (4, 36), (4, 18)), "bronze", edge=[("ab_workbench", 4), ("ae_gauge_panel", 5), ("ab_plate_shelves", 5), ("ab_limb_rack", 4), ("ae_gear_bank", 5)]),
               "The Relay": room(poly((60, 22), (78, 22), (88, 32), (88, 42), (78, 50), (60, 50), (52, 42), (52, 32)), "bronze", edge=_COIL), "The Well": room(poly((108, 8), (130, 8), (144, 20), (144, 42), (130, 52), (108, 52), (96, 42), (96, 20)), "kharad", edge=[("kh_obelisk", 6), ("kh_lantern", 5), ("kh_ancestor_statue", 7), ("kh_urn", 3)]),
               "_c1": room(rect(36, 82, 46, 90, 2), "iron", **_quiet), "_c2": room(rect(90, 80, 99, 85, 1), "iron", **_quiet), "_c3": room(rect(80, 6, 91, 14, 2), "kharad", **_quiet),
               "_rail": room(rect(12, 60, 136, 65, 0), "rail", **_quiet),
               "_pit": room(poly((114, 19), (125, 19), (132, 26), (132, 33), (125, 39), (114, 39), (107, 33), (107, 26)), "storm", **_quiet),
               **{f"_vat{x}_{y}": room(rect(x, y, x + 6, y + 6, 2), "charge", **_quiet) for x in (107, 119, 131) for y in (97, 111)},
               # the wire, from the cages to the well: four wide, set in the floor
               **{f"_wire{i}": room(rect(*r, 0), "live", **_quiet) for i, r in enumerate([(12, 111, 101, 114), (101, 105, 104, 114), (104, 105, 126, 108), (126, 69, 129, 108), (28, 69, 129, 72), (28, 27, 31, 72), (31, 34, 103, 37), (100, 28, 107, 37)])}},
        links=[([(40, 112), (54, 112)], 9, "plates"), ([(86, 110), (100, 110)], 9, "iron"), ([(18, 100), (18, 74)], 9, "plates"), ([(128, 92), (128, 74)], 9, "iron"), ([(29, 58), (29, 44)], 9, "bronze"), ([(70, 58), (70, 48)], 9, "bronze"), ([(46, 34), (54, 34)], 9, "bronze"), ([(86, 35), (98, 35)], 9, "kharad"), ([(140, 34), (149, 40)], 7, "kharad"), ([(41, 74), (41, 84)], 5, "iron"), ([(94, 74), (94, 82)], 5, "iron"), ([(72, 24), (82, 11)], 5, "kharad")],
        solid_floors=("storm", "charge"), glows=[("live", (110, 180, 255), 2.2, .24), ("storm", (100, 150, 255), 4.0, .32), ("charge", (90, 220, 255), 2.2, .34)],
        floors={"plates": (SK + "ae_engine_plates", .92), "iron": (SK + "ab_iron_plates", 1.0), "bronze": (SK + "ae_hot_metal", .96), "kharad": (SK + "ae_grand_paving", .66), "rail": (SK + "ab_rail_floor", .86), "live": (SK + "ae_rune_floor", .68), "storm": (SK + "ae_gravity_well", 1.15), "charge": (SK + "ae_coolant", .90)},
        walls={"wall": (SK + "ab_wall_foundry_pipes", .56)}, cfg=dict(ao=0.40, lip_col=(0.72, 0.62, 0.44), deep_dark=0.42, foam_col=(180, 220, 255)),
        bosses=[(70, 106, "Press-Captain Orrel Dask"), (116, 107, "The Bottled Tempest"), (24, 22, "Chief Artificer Maren Coyle"), (70, 42, "Stormwright Ilsabeth Quist"), (120, 45, "The Thunderwell's Heart")], final="The Thunderwell's Heart",
        heroic_bosses=[(74, 68, "Railmaster Odo Pryce")], chests=[(41, 87), (95, 83), (86, 9)],
        dressing=[*_rows("ab_cage", 5, (8, 16), (104, 121)), *_rows("ab_cage", 5, (58, 82), (102, 110, 118)), ("ab_interrogation_chair", 70, 99, 4, "core"), ("ae_storm_artillery", 34, 104, 7, "core"), ("ae_storm_collector", 122, 93, 8, "core"), ("ae_crystal_boiler", 140, 106, 7, "core"),
                  *_rows("cs_crystal_haul_cart", 4, (22, 52, 104), (62,), False), *_rows("ab_gantry_pillar", 8, (44, 84, 122), (59,)), ("ae_crystal_engine", 24, 13, 8, "core"), ("ab_assembly_cradle", 14, 16, 5, "core"), ("ab_assembly_cradle", 36, 16, 5, "core"), ("ab_test_core", 14, 38, 5, "core"), ("ae_engine_bench", 40, 34, 5, "core"),
                  ("ae_heart_engine", 70, 27, 7, "core"), ("kh_lightning_core", 120, 14, 10, "core"), *_ring("ab_storm_pillar", 7, 120, 30, 19, 15, (35, 145, 215, 325)), ("kh_face_monolith", 104, 46, 6, "core"), ("kh_face_monolith", 137, 46, 6, "core")],
        bits=[]),
}
PACKS = {
    NAME: [
            (30, [(23, 105, "Press-Ganger"), (27, 103, "Press-Ganger"), (25, 108, "Ascendancy Artificer"), (21, 108, "Press-Ganger")]),
            (30, [(31, 120, "Press-Ganger"), (35, 116, "Press-Ganger"), (33, 124, "Loose Spark"), (29, 124, "Loose Spark")]),
            (31, [(61, 113, "Press-Ganger"), (65, 111, "Press-Ganger"), (63, 118, "Ascendancy Artificer"), (59, 118, "Loose Spark")]),
            (31, [(77, 119, "Press-Ganger"), (79, 116, "Storm Construct"), (75, 123, "Loose Spark"), (81, 123, "Loose Spark")]),
            (32, [(103, 99, "Charged Elemental"), (107, 99, "Loose Spark"), (101, 107, "Loose Spark"), (105, 107, "Storm Construct")]),
            (32, [(137, 114, "Charged Elemental"), (133, 114, "Storm Construct"), (139, 122, "Loose Spark"), (135, 122, "Loose Spark"), (141, 118, "Loose Spark")]),
            (32, [(115, 122, "Storm Construct"), (117, 122, "Charged Elemental"), (113, 122, "Loose Spark"), (119, 122, "Loose Spark")]),
            (32, [(41, 68, "Storm Construct"), (45, 68, "Ascendancy Artificer"), (43, 64, "Press-Ganger"), (47, 64, "Press-Ganger")]),
            (33, [(60, 74, "Charged Elemental"), (64, 74, "Storm Construct"), (62, 71, "Loose Spark"), (66, 71, "Loose Spark"), (58, 71, "Loose Spark")]),
            (33, [(91, 70, "Storm Construct"), (95, 70, "Ascendancy Artificer"), (93, 66, "Press-Ganger"), (97, 66, "Press-Ganger")]),
            (33, [(111, 72, "Charged Elemental"), (115, 72, "Storm Construct"), (113, 68, "Loose Spark"), (117, 68, "Loose Spark")]),
            (33, [(15, 28, "Ascendancy Artificer"), (19, 28, "Ascendancy Artificer"), (17, 32, "Storm Construct"), (13, 32, "Loose Spark")]),
            (33, [(37, 25, "Ascendancy Artificer"), (41, 23, "Storm Construct"), (39, 28, "Press-Ganger"), (35, 28, "Press-Ganger")]),
            (34, [(60, 38, "Ascendancy Artificer"), (64, 38, "Storm Construct"), (58, 26, "Charged Elemental"), (66, 26, "Loose Spark")]),
            (34, [(101, 39, "Charged Elemental"), (103, 45, "Storm Construct"), (101, 34, "Loose Spark"), (105, 34, "Loose Spark"), (105, 48, "Loose Spark")]),
            (34, [(137, 39, "Charged Elemental"), (136, 45, "Storm Construct"), (137, 34, "Loose Spark"), (134, 34, "Loose Spark")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED, desc=DESC[_n], effects=EFFECTS, packs=PACKS[_n])
KIT = CaveKit("thunderwell", PLANS)
SKIPPED = KIT.E.SKIPPED
SPEC = PLANS[NAME]
BOSSES = {}


def build(name=NAME):
    zone, b = KIT.build(name)
    BOSSES.clear()
    BOSSES.update({n: (x, y) for (x, y, n) in zone.boss_positions + zone.heroic_boss_positions})
    return zone, b


def generate(name=NAME):
    return KIT.generate(name)


def trash():
    """The packs as (x, y, creature, level)."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in SPEC["packs"]]


def trash_names():
    return {m for p in trash() for (_x, _y, m, _l) in p}


if __name__ == "__main__":
    for n in PLANS:
        z = KIT.generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == n])
