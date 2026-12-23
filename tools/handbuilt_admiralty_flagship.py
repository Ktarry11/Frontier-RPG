"""
Hand-built THE ADMIRALTY YARDS: THE FLAGSHIP, levels 45-47: the Drydock Reach's dungeon, second wing (project doc
claude/caelora_24_48_brief.md). One map, five bosses.

Kyle, 15 Dec 2026: the Admiralty Yards in "Two wings": the yards, and the flagship itself, half built in its cradle.
This is the flagship: the Rootcutter, the biggest hull the Reach has ever laid, meant to lead the fleet that takes the
World Tree. Her keel's down, her frames are up, her batteries are mounted, and her engine's already lit, burning the
anchor crystals torn out of the Tilting Fields. She isn't finished, and she's already crewed.

AN ALMOND, the hull seen from above: the bow to the east and the stern to the west, joined by the two long batteries
down her sides (port to the north, starboard to the south), which meet at both ends and loop round the open waist.
The engine sits forward of the waist, between it and the forecastle; the stern castle, the admiral's quarters, is
reached only from the batteries' after ends.
    The Cradle ............ the south, outside the hull: the gantries and the gangway up into her
        1 Gantry-Captain Sefton Morrow  keeps the cradle, and nobody climbs into her without his say
    The Starboard Battery . the south side: the gun deck, the gangway comes up into its middle
    The Port Battery ...... the north side: the other gun deck, her heaviest guns
        2 Battery-Master Ysolde Vantry  who'll fire the first shot at the tree, and is proud of it
    The Waist ............. the middle, open to the sky: her masts, the crews' muster
    The Forecastle ........ the bow
        3 Ensign Commander Vellan Shrike the Academy's best, the flagship's first officer, and her conscience, once
    The Engine ............ forward of the waist: the anchor crystals in their cage, burning
        4 The Anchor Heart              every anchor they tore out of the Fields, fused and lit, and awake
    The Stern Castle ...... the west: the admiral's quarters and the chart room
        5 Rear Admiral Corvina Sallow   who signed the Fields' clearance orders and means to sail by midsummer
    then the fast exit, one way, out of the stern windows and down onto the Great Slip

The batteries loop: up the gangway into the starboard battery, and both ways round the hull, so a party can take the
port battery, the forecastle and the engine in either order. The stern castle opens only off the batteries' after ends.

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: you're aboard her. The whole ship's there from bow to stern with nothing
under her but cloud, and you can walk right round the guns and look over the side.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (85,109) <-> the Drydock Reach (150,189), the flagship's foot
  FAST_EXIT (0,55) -> the Drydock Reach, past the Rear Admiral
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Admiralty Yards: The Flagship"
BAKED = "assets/tiles/sky/baked_admiralty_flagship"
REGION = "The Drydock Reach"
DOOR = (85, 109)
FAST_EXIT = (0, 55)
SLUG = {NAME: "admiralty_flagship"}
DESC = {NAME: "The Rootcutter, half built in her cradle over open sky and already crewed. Gun decks run down both sides of her round the open holds, "
              "her engine burns ahead of the waist, and the Rear Admiral keeps the stern castle."}
EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.30},
               light={"layer": "light_crystal_cave", "strength": 0.20, "breathe": 0.3},
               particles={"sprites": ["p_smoke_grey"], "count": 3, "size": 0.35, "fall": 0, "wind": 6, "sway": 6,
                          "spin": 8})
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


#: her two gun decks, and where the guns stand along each
_GUNS = [(44, 26), (62, 22), (80, 20), (98, 20), (116, 22), (132, 28)]
PLANS = {
    NAME: dict(
        seed=1451, size=(170, 112), door=DOOR, start=(85, 106), more_doors=[FAST_EXIT],
        rooms={"_under_sky": room(rect(2, 2, 167, 98, 5), "sky", **_quiet), "The Cradle": room(rect(48, 95, 122, 110, 3), "iron", edge=[("ab_rivet_bin", 3), ("ae_supply_crates", 5), ("ab_chain_coil", 3), ("ae_deck_cargo", 5)]),
               "_hull": room(poly((1, 44), (8, 36), (30, 27), (56, 19), (84, 16), (112, 17), (138, 25), (156, 40), (167, 55), (156, 70), (138, 85), (112, 93), (84, 94), (56, 91), (30, 83), (8, 74), (1, 66)), "rail", **_quiet), "_deck": room(poly((3, 45), (9, 38), (31, 29), (57, 21), (84, 18), (112, 19), (137, 27), (154, 41), (164, 55), (154, 69), (137, 83), (112, 91), (84, 92), (57, 89), (31, 81), (9, 72), (3, 65)), "deck", **_quiet),
               "The Port Battery": room(poly((40, 28), (84, 19), (134, 27), (130, 36), (84, 32), (44, 38)), "deck", edge=[]), "The Starboard Battery": room(poly((40, 82), (84, 91), (134, 83), (130, 74), (84, 78), (44, 72)), "deck", edge=[]), "The Waist": room(rect(66, 42, 98, 68, 4), "deck", edge=[]), "The Engine": room(lobes((117, 55, 12, 11)), "iron", edge=[]), "The Forecastle": room(poly((134, 42), (150, 42), (160, 55), (150, 68), (134, 68)), "deck", edge=[]), "The Stern Castle": room(poly((4, 46), (10, 39), (32, 36), (38, 42), (38, 68), (32, 74), (10, 71), (4, 64)), "blue", edge=[]),
               "_red": room(rect(5, 53, 35, 57, 0), "carpet", **_quiet), **{f"_hold{i}": room(poly(*p), "hold", **_quiet) for i, p in enumerate([((44, 41), (62, 38), (62, 50), (44, 50)), ((44, 60), (62, 60), (62, 72), (44, 69)), ((101, 37), (124, 39), (126, 42), (112, 42), (104, 46), (101, 46)), ((101, 73), (124, 71), (126, 68), (112, 68), (104, 64), (101, 64))])},
               "_c1": room(rect(146, 10, 157, 18, 1), "iron", **_quiet), "_c2": room(rect(148, 88, 159, 96, 1), "iron", **_quiet), "_c3": room(rect(14, 90, 25, 97, 1), "iron", **_quiet)},
        links=[([(85, 100), (85, 88)], 13, "iron"), ([(4, 55), (0, 55)], 7, "deck"), ([(142, 31), (151, 15)], 5, "iron"), ([(144, 79), (153, 91)], 5, "iron"), ([(28, 79), (20, 93)], 5, "iron")],
        solid_floors=("sky", "hold"), glows=[("sky", (170, 200, 255), 2.0, .12)],
        floors={"sky": (SK + "sk_cloud_shadow", .86), "iron": (SK + "ab_iron_plates", 1.05), "rail": (SK + "ae_bronze_floor", .62), "deck": (CG + "inn_planks", .80), "blue": (CG + "library_wood", .80), "carpet": ("frontier_town/interiors/floor_carpet_red", .80), "hold": (SK + "ab_iron_plates", .22)}, walls={"wall": (SK + "ab_wall_black_stone", .60)}, cfg=dict(ao=0.34, lip_col=(0.78, 0.66, 0.42), deep_dark=0.40, foam_col=(180, 170, 140)),
        bosses=[(85, 102, "Gantry-Captain Sefton Morrow"), (84, 28, "Battery-Master Ysolde Vantry"), (146, 55, "Ensign Commander Vellan Shrike"), (117, 57, "The Anchor Heart"), (16, 58, "Rear Admiral Corvina Sallow")], final="Rear Admiral Corvina Sallow", heroic_bosses=[(82, 56, "Master-at-Arms Brannoc Teale")], chests=[(152, 14), (154, 92), (19, 94)],
        dressing=[*[("ae_deck_cannon", x, y + 2, 5, "core") for x, y in _GUNS], *[("ae_deck_cannon", x, 111 - y, 5, "core") for x, y in _GUNS if x != 80], ("ae_mast", 74, 50, 15, "core"), ("ae_mast", 92, 62, 15, "core"), ("ae_mast", 130, 48, 12, "core"), ("ae_mast", 46, 56, 13, "core"), ("ae_heart_engine", 117, 49, 9, "core"), ("ae_anchor_column", 108, 52, 8, "core"), ("ae_anchor_column", 126, 52, 8, "core"),
                  ("ae_ship_wheel", 40, 55, 5, "core"), ("ae_winged_guardian", 158, 55, 8, "core"), ("ab_standard", 138, 45, 6, "core"), ("ab_standard", 138, 67, 6, "core"), ("ae_capstan", 146, 47, 4, "core"), ("ab_command_seat", 9, 50, 6, "core"), ("ae_chart_desk", 24, 44, 5, "core"), ("ab_war_table", 26, 66, 5, "core"), ("ae_nav_table", 14, 66, 5, "core"), ("ae_candelabra", 32, 48, 4, "core"), ("ae_candelabra", 32, 63, 4, "core"),
                  *_rows("ab_gantry_pillar", 9, (56, 72, 98, 114), (99,)), ("ab_crane", 108, 106, 8, "core"), ("ae_ammo_rack", 70, 66, 4, "core"), ("ae_deck_cargo", 94, 46, 5, "core"), ("ae_evac_skiff", 120, 97, 8, "wall")]),
}
PACKS = {
    NAME: [
            (45, [(63, 103, "Rootcutter Marine"), (67, 101, "Rootcutter Marine"), (65, 106, "Rootcutter Gunner"), (61, 106, "Deck Construct")]),
            (45, [(103, 102, "Rootcutter Marine"), (107, 100, "Rootcutter Gunner"), (105, 105, "Rootcutter Marine"), (109, 105, "Deck Construct")]),
            (45, [(70, 84, "Rootcutter Gunner"), (73, 82, "Rootcutter Gunner"), (71, 85, "Rootcutter Marine"), (66, 85, "Rootcutter Marine")]),
            (46, [(107, 84, "Rootcutter Gunner"), (110, 83, "Rootcutter Gunner"), (108, 85, "Academy Lieutenant"), (105, 85, "Rootcutter Marine"), (111, 85, "Deck Construct")]),
            (46, [(40, 76, "Rootcutter Gunner"), (43, 74, "Rootcutter Marine"), (36, 76, "Rootcutter Marine"), (41, 79, "Deck Construct")]),
            (46, [(54, 32, "Rootcutter Gunner"), (57, 30, "Rootcutter Gunner"), (50, 32, "Rootcutter Marine"), (55, 34, "Academy Lieutenant")]),
            (46, [(111, 29, "Rootcutter Gunner"), (113, 30, "Rootcutter Gunner"), (109, 30, "Rootcutter Marine"), (112, 29, "Deck Construct"), (115, 31, "Rootcutter Marine")]),
            (46, [(75, 46, "Academy Lieutenant"), (77, 47, "Rootcutter Marine"), (83, 43, "Rootcutter Marine"), (86, 46, "Deck Construct"), (79, 48, "Rootcutter Gunner")]),
            (47, [(109, 63, "Anchor Shard"), (111, 64, "Anchor Shard"), (113, 64, "Anchor Shard"), (115, 62, "Deck Construct")]),
            (47, [(139, 57, "Academy Lieutenant"), (139, 62, "Academy Lieutenant"), (137, 59, "Rootcutter Marine"), (144, 62, "Rootcutter Marine")]),
            (47, [(38, 32, "Academy Lieutenant"), (42, 36, "Rootcutter Marine"), (38, 60, "Academy Lieutenant"), (42, 56, "Rootcutter Marine")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED, desc=DESC[_n], effects=EFFECTS, packs=PACKS[_n])
KIT = CaveKit("admiralty_flagship", PLANS)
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
