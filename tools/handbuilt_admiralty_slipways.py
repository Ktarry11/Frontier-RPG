"""
Hand-built THE ADMIRALTY YARDS: THE SLIPWAYS, levels 43-45: the Drydock Reach's dungeon, first wing (project doc
claude/caelora_24_48_brief.md). One map, four bosses.

Kyle, 15 Dec 2026: the Admiralty Yards in "Two wings": the yards (slipways, the foundry) and the flagship itself, half
built in its cradle. This is the yards: the Admiralty's own covered slips under the Great Slip, where the hulls the Keel
Guild never sees are framed, and the foundry that pours their plate. The Guild's crews aren't allowed in. The Admiralty
works these slips with its own: press-ganged labour, constructs, and officers from the Academy.

A TRIDENT, the only plan of its kind on the route: three long covered slipway halls side by side, a hull being framed
in each, their heads joined in the mould loft across the top, where the hulls are drawn out full-size on the floor
before a timber's cut. Launch ways cross between the halls halfway down, and the plate foundry hangs off the west
slip's foot.
    The Gate Shed ......... the south: the doors in from the Great Slip, where the gangs are mustered
    The East Slip ......... the first hall, a hull's ribs going up in it
        1 Yard Bosun Harrow Quaile      drives the press-gangs, with a whip and a ledger
    The Middle Slip ....... the second hall, the keel laid and the frames half set
        2 The Riveting Engine           the Admiralty's construct riveter, built to work all night; it doesn't stop
    The Mould Loft ........ the north: the long loft across all three heads, the hulls drawn on its floor
        3 Master Loftsman Severin Ash   draws every hull the Admiralty builds, and has started drawing something else
    The West Slip ......... the third hall, the newest hull, barely begun
    The Plate Foundry ..... the south-west: the furnaces that pour the plate
        4 Commodore Ilona Sarth         the Mistress of the Yards, who answers to the Rear Admiral and no one else
    then the fast exit, one way, out of the foundry's west door and back up onto the Great Slip

The launch ways loop (the east and middle slips, the middle and west slips), so a party can take the east and middle
bosses in either order; the loft and the west slip are the only way down to the foundry.

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: each hall is open to the sky down its middle, with a hull hung over it, and
you walk the staging either side. And the loft's floor has the hulls drawn on it full size, and then one drawing that isn't a hull. It's a tree.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (75,129) <-> the Drydock Reach (104,193), the Great Slip
  FAST_EXIT (0,116) -> the Drydock Reach, past Commodore Sarth
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Admiralty Yards: The Slipways"
BAKED = "assets/tiles/sky/baked_admiralty_slipways"
REGION = "The Drydock Reach"
DOOR = (75, 129)
FAST_EXIT = (0, 116)
SLUG = {NAME: "admiralty_slipways"}
DESC = {NAME: "The Admiralty's own covered slips under the Great Slip: three long halls open to the sky down the middle with a hull hung in each, "
              "the mould loft across their heads where every hull is drawn out full size, and the foundry that pours their plate."}
EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.40},
               light={"layer": "light_ember_underglow", "strength": 0.18, "breathe": 0.2},
               particles={"sprites": ["p_ash"], "count": 4, "size": 0.35, "fall": 2, "wind": 3, "sway": 6, "spin": 12})
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


_YARD = [("ab_rivet_bin", 3), ("ae_supply_crates", 5), ("ab_chain_coil", 3), ("ab_workbench", 4), ("ab_standard", 5)]
_SLIPS = {"The West Slip": 12, "The Middle Slip": 58, "The East Slip": 104}
PLANS = {
    NAME: dict(
        seed=1431, size=(150, 130), door=DOOR, start=(75, 124), more_doors=[FAST_EXIT],
        rooms={"The Gate Shed": room(rect(54, 104, 96, 127, 4), "iron", edge=_YARD), **{n: room(rect(x, 24, x + 34, 98, 2), "deck", edge=[]) for n, x in _SLIPS.items()}, "The Mould Loft": room(rect(8, 2, 142, 19, 3), "loft", edge=[]),
               "The Plate Foundry": room(lobes((26, 115, 24, 12), (9, 114, 8, 9)), "slag", edge=[("ab_slag_heap", 4), ("ab_rivet_bin", 3), ("ab_casting_mould", 4)]),
               **{f"_sky{x}": room(poly((x + 17, 32), (x + 23, 40), (x + 23, 84), (x + 20, 91), (x + 14, 91), (x + 11, 84), (x + 11, 40)), "sky", **_quiet) for x in _SLIPS.values()}, **{f"_way{x}": room(rect(x + 10, 58, x + 24, 65, 0), "iron", **_quiet) for x in _SLIPS.values()},
               # the loft's drawings, full size: two hulls, and the thing Ash has started on instead
               "_h1": room(poly((14, 10), (22, 6), (44, 6), (56, 10), (44, 15), (22, 15)), "chalk", **_quiet), "_h1i": room(poly((17, 10), (23, 7), (43, 7), (52, 10), (43, 14), (23, 14)), "loft", **_quiet), "_h1k": room(rect(20, 10, 50, 10, 0), "chalk", **_quiet),
               "_h2": room(poly((62, 10), (68, 6), (86, 6), (96, 10), (86, 15), (68, 15)), "chalk", **_quiet), "_h2i": room(poly((65, 10), (69, 7), (85, 7), (92, 10), (85, 14), (69, 14)), "loft", **_quiet), "_h2k": room(rect(67, 10, 90, 10, 0), "chalk", **_quiet),
               "_tr": room(rect(106, 9, 130, 11, 0), "chalk", **_quiet), **{f"_t{i}": room(poly(*p), "chalk", **_quiet) for i, p in enumerate([((109, 9), (102, 4), (100, 6), (106, 12)), ((109, 12), (102, 17), (100, 15), (106, 9)), ((107, 9), (99, 9), (99, 12), (107, 12)), ((117, 9), (124, 3), (127, 4), (120, 11)), ((117, 12), (124, 18), (127, 17), (120, 10)), ((125, 9), (133, 3), (136, 5), (128, 12)), ((125, 12), (133, 18), (136, 16), (128, 9)), ((129, 9), (139, 9), (139, 12), (129, 12))])},
               "_c1": room(rect(134, 104, 145, 113, 2), "iron", **_quiet), "_c2": room(rect(48, 36, 54, 42, 0), "iron", **_quiet), "_c3": room(rect(96, 80, 101, 86, 0), "iron", **_quiet)},
        links=[([(75, 108), (75, 94)], 13, "iron"), ([(92, 116), (121, 116), (121, 94)], 11, "iron"), *[([(x + 17, 28), (x + 17, 16)], 13, "loft") for x in _SLIPS.values()], ([(42, 61), (62, 61)], 8, "iron"), ([(88, 61), (108, 61)], 8, "iron"), ([(29, 94), (29, 108)], 13, "slag"), ([(6, 116), (0, 116)], 7, "slag"), ([(124, 112), (138, 109)], 6, "iron"), ([(51, 39), (60, 39)], 5, "iron"), ([(90, 83), (98, 83)], 5, "iron")],
        solid_floors=("sky",), glows=[("sky", (150, 190, 255), 2.6, .22), ("slag", (255, 130, 50), 1.4, .08)],
        floors={"iron": (SK + "ab_iron_plates", 1.05), "deck": (CG + "inn_planks", .66), "loft": (CG + "plank_walk", .66), "chalk": (CG + "loft_chalk", 1.0), "slag": (SK + "ab_slag_stone", .74), "sky": (SK + "sk_cloud_shadow", .92)}, walls={"wall": (SK + "ab_wall_black_stone", .66)}, cfg=dict(ao=0.40, lip_col=(0.70, 0.62, 0.48), deep_dark=0.42, foam_col=(190, 210, 245)),
        bosses=[(121, 61, "Yard Bosun Harrow Quaile"), (75, 61, "The Riveting Engine"), (88, 16, "Master Loftsman Severin Ash"), (24, 116, "Commodore Ilona Sarth")], final="Commodore Ilona Sarth", heroic_bosses=[(29, 61, "Shipwright Dorcas Fenn")], chests=[(140, 108), (51, 38), (98, 83)],
        dressing=[("ab_warship_great", 121, 80, 17, "wall"), ("ab_ship_ribs", 121, 50, 12, "wall"), ("ab_ship_ribs", 75, 79, 13, "wall"), ("ab_ship_ribs", 75, 49, 11, "wall"), ("ae_dock_cradle", 29, 79, 12, "wall"), ("ae_dock_cradle", 29, 49, 10, "wall"),
                  *[("ab_gantry_pillar", x + dx, y, 8, "core") for x in _SLIPS.values() for dx in (4, 30) for y in (34, 50, 72, 88)], *[("ab_crane", x + 5, 43, 7, "core") for x in _SLIPS.values()], *[("ab_rivet_bin", x + 30, 80, 3, "core") for x in _SLIPS.values()], ("ab_chain_coil", 16, 64, 3, "core"),
                  *_rows("ab_cage", 5, (60, 90), (110, 118)), ("ab_lectern", 58, 15, 4, "core"), ("ab_war_table", 98, 6, 5, "core"), ("ab_plate_shelves", 12, 5, 5, "core"), ("ab_plate_shelves", 138, 15, 5, "core"), ("ab_furnace", 16, 107, 8, "core"), ("ab_furnace", 40, 108, 8, "core"), ("ab_crucible", 44, 119, 6, "core"), ("ab_quench_tank", 14, 122, 5, "core")]),
}
PACKS = {
    NAME: [
            (43, [(63, 120, "Pressed Yardhand"), (67, 118, "Pressed Yardhand"), (65, 123, "Admiralty Overseer"), (61, 123, "Pressed Yardhand")]),
            (43, [(85, 120, "Pressed Yardhand"), (89, 118, "Pressed Yardhand"), (87, 123, "Rivet Drone"), (83, 123, "Rivet Drone")]),
            (43, [(107, 90, "Pressed Yardhand"), (110, 88, "Admiralty Overseer"), (114, 90, "Pressed Yardhand"), (109, 93, "Rivet Drone")]),
            (44, [(129, 75, "Yard Construct"), (132, 77, "Rivet Drone"), (136, 75, "Rivet Drone"), (134, 81, "Pressed Yardhand"), (129, 81, "Pressed Yardhand")]),
            (44, [(108, 35, "Admiralty Overseer"), (109, 33, "Yard Construct"), (111, 35, "Pressed Yardhand"), (112, 32, "Rivet Drone")]),
            (44, [(62, 91, "Yard Construct"), (63, 92, "Rivet Drone"), (65, 91, "Rivet Drone"), (66, 93, "Pressed Yardhand")]),
            (44, [(84, 75, "Admiralty Overseer"), (86, 75, "Yard Construct"), (88, 75, "Pressed Yardhand"), (85, 77, "Pressed Yardhand"), (87, 77, "Rivet Drone")]),
            (44, [(27, 15, "Admiralty Overseer"), (30, 16, "Admiralty Overseer"), (34, 15, "Yard Construct"), (29, 18, "Pressed Yardhand")]),
            (45, [(123, 13, "Admiralty Overseer"), (126, 14, "Yard Construct"), (130, 13, "Admiralty Overseer"), (125, 16, "Rivet Drone")]),
            (45, [(16, 35, "Yard Construct"), (18, 36, "Rivet Drone"), (20, 35, "Rivet Drone"), (18, 38, "Admiralty Overseer")]),
            (45, [(38, 75, "Foundry Scald"), (40, 75, "Yard Construct"), (43, 75, "Foundry Scald"), (41, 77, "Pressed Yardhand"), (39, 77, "Pressed Yardhand")]),
            (45, [(38, 98, "Foundry Scald"), (41, 102, "Foundry Scald"), (34, 98, "Admiralty Overseer"), (39, 106, "Yard Construct")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED, desc=DESC[_n], effects=EFFECTS, packs=PACKS[_n])
KIT = CaveKit("admiralty_slipways", PLANS)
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
