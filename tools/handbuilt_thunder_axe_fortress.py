"""
Hand-built THUNDER AXE FORTRESS, levels 34-38: Desolace North's dungeon, the Burning Blade's stronghold on the ridge
(claude/desolace_brief.md; Kyle, 20 Dec 2026: "Both now", Thunder Axe Fortress at about 34-38). One map, five bosses and
one more on heroic.

The canon: the fortress is older than anyone in Desolace. The Highborne built it on the ridge before the Sundering, round
a moonwell, with a library under the north wall. It stood empty for ten thousand years until the Burning Blade came west
out of Ashenvale and took it. They poisoned the moonwell to feed their warlocks, dug kennels into the ridge for their
hounds, and under the great hall they found a pit that goes down a long way. Whatever they're calling up from it is why
the fires on the ridge burn green.

Kyle, 20 Dec 2026 on caves and dungeons: "No spirals or half spirals", "Try some more creative builds", and a page of
hand-drawn cave maps for ideas. The fortress itself is built, so its rooms are built: walls cut square, then broken. What
the Blade dug is organic: the kennels are lobed burrows with stalls of rock left standing between them, and the pit is a
cavern round a fel lake with fingers of rock pushing into it.

    The Burned Gate ......... the gatehouse, its doors burned off      1 Gate-Burner Urzog
    The Outer Yard .......... the courtyard, the Blade's camp in it, broken wall lying across it in lumps
    The Kennel Cut .......... west: burrows dug into the ridge          2 Houndmaster Skarra
    The Fouled Moonwell ..... east: the old court round the well       3 Felweaver Ishkara
    The Hall of Axes ........ north: the great hall, pillared           4 Blademaster Torvash
    The Sunken Library ...... north-west, off the kennels' far burrow  Archivist Sael'thera (heroic only)
    The Fel Pit ............. under the hall, down the stair            5 Warlord Kazhrok
                              then the fast exit, east, out onto the ridge

The ways loop: the yard reaches the hall straight up the middle, round the west through the kennels, or round the east
through the moonwell court, so a party can take the first four bosses in more than one order.

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: look at the map. The gate and the yard are the haft, the great hall's the eye,
and the kennels and the moonwell are the two blades.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (85,159) <-> Desolace North (100,22)
  FAST_EXIT (169,16) -> Desolace North, past Warlord Kazhrok
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Thunder Axe Fortress"
BAKED = "assets/tiles/desolace/baked_thunder_axe_fortress"
REGION = "Desolace North"
DOOR = (85, 159)
FAST_EXIT = (169, 16)
LEVELS = (34, 38)
SLUG = {NAME: "thunder_axe_fortress"}
DESC = {NAME: "A Highborne fortress on the ridge, laid out in the shape of the axe it's named for. The Burning Blade burned the gate off, fouled the "
              "moonwell, dug kennels for their hounds, and found a pit under the hall that goes down a long way."}
EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.3},
               light={"layer": "light_crystal_cave", "strength": 0.1, "breathe": 0.3},
               particles={"sprites": ["p_ember"], "count": 5, "size": 0.35, "fall": -3, "wind": 1, "sway": 5,
                          "spin": 0})
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


def _line(x0, y0, x1, y1, w=2.0):
    """A straight line on the floor, from one point to another."""
    far = math.hypot(x1 - x0, y1 - y0)
    dx, dy = (y1 - y0) / far * w / 2, -(x1 - x0) / far * w / 2
    return poly((x0 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1 - dx, y1 - dy), (x0 - dx, y0 - dy))


_BLADE = [("bbc_fel_barrels", 4), ("horde_spike_banner", 5), ("bbc_weapon_rack", 4), ("bbc_tent", 6), ("bbc_skull_pile", 3)]
PLANS = {
    NAME: dict(
        seed=1341, size=(170, 160), door=DOOR, start=(85, 154), more_doors=[FAST_EXIT],
        rooms={"The Burned Gate": room(rect(66, 137, 104, 157, 3), "burnt", edge=[]), "The Outer Yard": room(rect(64, 90, 106, 132, 2), "flags", edge=_BLADE), "The Hall of Axes": room(poly((66, 42), (104, 42), (110, 48), (110, 78), (104, 84), (66, 84), (60, 78), (60, 48)), "stone", edge=[]),
               "The Kennel Cut": room(poly((52, 48), (52, 78), (40, 84), (26, 98), (16, 112), (6, 96), (2, 78), (2, 50), (6, 32), (16, 18), (26, 30), (40, 43)), "earth", edge=[("hg_kennel", 5), ("den_leg_bones", 3), ("bbc_cage", 5), ("den_rock_rubble", 4)]), "The Fouled Moonwell": room(poly((118, 48), (118, 78), (130, 84), (144, 98), (154, 112), (164, 96), (168, 78), (168, 50), (164, 34), (154, 28), (144, 34), (130, 43)), "elf", edge=[("fw_highborne_column", 6), ("fw_corrupted_tree", 7), ("fw_fel_mushrooms", 4)]),
               "The Sunken Library": room(rect(28, 4, 60, 27, 4), "elf", edge=[("sm_bookshelf", 6), ("fe_ruin_window", 6), ("sm_bookshelf", 6)]), "The Fel Pit": room(lobes((116, 18, 30, 15), (92, 20, 14, 11), (146, 14, 12, 9)), "fel", edge=[("bbc_fel_pylon", 5), ("fw_fel_crystals", 5), ("fw_demon_bones", 4), ("bbc_obsidian_spikes", 5)]),
               "_run": room(rect(82, 46, 88, 157, 0), "carpet", **_quiet), "_well": room(lobes((144, 66, 11, 9)), "ooze", **_quiet), "_lake": room(lobes((118, 14, 13, 5)), "ooze", **_quiet), "_edgew": room(poly((6, 34), (10, 36), (6, 52), (6, 78), (10, 95), (6, 95), (3, 78), (3, 50)), "steel", **_quiet), "_edgee": room(poly((164, 36), (160, 38), (164, 52), (164, 78), (160, 95), (164, 95), (167, 78), (167, 50)), "steel", **_quiet),
               "_c1": room(rect(112, 122, 123, 131, 2), "flags", **_quiet), "_c2": room(rect(44, 122, 55, 131, 2), "flags", **_quiet), "_c3": room(rect(6, 4, 17, 12, 1), "elf", **_quiet)},
        links=[([(85, 156), (85, 159)], 9, "burnt"), ([(85, 142), (85, 126)], 13, "burnt"), ([(85, 94), (85, 80)], 15, "flags"), ([(64, 63), (48, 63)], 16, "stone"), ([(106, 63), (122, 63)], 16, "stone"), ([(66, 96), (32, 88)], 9, "earth"), ([(104, 96), (138, 88)], 9, "elf"), ([(94, 46), (96, 26)], 11, "fel"), ([(18, 24), (32, 16)], 8, "elf"), ([(152, 16), (169, 16)], 7, "fel"), ([(102, 126), (116, 126)], 6, "flags"), ([(68, 126), (52, 126)], 6, "flags"), ([(32, 8), (14, 8)], 5, "elf")],
        solid_floors=("ooze",), glows=[("ooze", (140, 240, 70), 3.4, .38)],
        floors={"burnt": ("ashenvale/materials/av_scorched", 1.10), "flags": ("azshara/ground/az_mossy_flag", .72), "stone": (CG + "vault_floor", .76), "earth": ("azshara/ground/az_dig_earth", .78), "elf": ("azshara/ground/az_marble_terrace", .64), "fel": (DS + "fel_basin", 1.05), "carpet": ("frontier_town/interiors/floor_carpet_red", .72), "steel": (CG + "silver_marble", .72), "ooze": ("deadwind/ground/dw_toxic_water", .86)}, walls={"wall": (DS + "ridge_stone", .54)}, cfg=dict(ao=0.42, lip_col=(0.62, 0.56, 0.48), deep_dark=0.40, foam_col=(200, 240, 130)),
        bosses=[(85, 147, "Gate-Burner Urzog"), (22, 64, "Houndmaster Skarra"), (144, 80, "Felweaver Ishkara"), (85, 58, "Blademaster Torvash"), (118, 25, "Warlord Kazhrok")], final="Warlord Kazhrok", heroic_bosses=[(44, 16, "Archivist Sael'thera")], chests=[(118, 127), (49, 127), (11, 8)],
        dressing=[("burned_house_ruin", 72, 143, 6, "core"), ("bbc_fel_brazier", 76, 153, 5, "core"), ("bbc_fel_brazier", 94, 153, 5, "core"), ("horde_spike_banner", 98, 143, 6, "core"), ("bbc_fel_bonfire", 74, 112, 6, "core"), ("bbc_fel_bonfire", 96, 106, 6, "core"), *_rows("fw_highborne_column", 7, (72, 98), (96, 122)), *_rows("mg_elven_pillar", 8, (68, 102), (50, 64, 78)), ("bbc_throne", 85, 46, 7, "core"), *_rows("war_banner", 6, (76, 94), (46,)), *_rows("bbc_fel_brazier", 5, (76, 94), (72,)),
                  ("na_chain_pillar", 22, 52, 6, "core"), ("na_chain_pillar", 22, 76, 6, "core"), ("bbc_cage", 36, 56, 5, "core"), ("bbc_cage", 36, 70, 5, "core"), ("fw_demon_bones", 14, 64, 4, "core"), ("dw_carcass_heap", 28, 86, 5, "core"), ("ashx_corrupt_moonwell", 144, 68, 10, "wall"), *_ring("fw_highborne_arch", 8, 144, 66, 18, 16, (270,)), *_ring("fw_fel_obelisk", 6, 144, 66, 15, 12, (30, 150, 210, 330)), ("fw_fallen_statue", 150, 96, 6, "core"), ("bbc_summon_circle", 132, 78, 5, False),
                  ("ab_scroll_brazier", 36, 20, 5, "core"), ("ab_scroll_brazier", 52, 20, 5, "core"), ("ab_lectern", 44, 9, 5, "core"), ("fw_demon_portal", 134, 9, 9, "core"), ("fw_summoning_dais", 100, 16, 6, "core"), ("bbc_idol", 140, 20, 6, "core")]),
}
PACKS = {
    NAME: [
            (34, [(71, 150, "Burning Blade Gatewatch"), (73, 150, "Burning Blade Gatewatch"), (79, 150, "Burning Blade Cutthroat"), (81, 150, "Burning Blade Cutthroat")]),
            (34, [(73, 120, "Burning Blade Gatewatch"), (75, 119, "Burning Blade Cutthroat"), (71, 123, "Burning Blade Gatewatch"), (77, 118, "Burning Blade Cutthroat")]),
            (35, [(95, 119, "Burning Blade Gatewatch"), (97, 117, "Burning Blade Felcaller"), (93, 120, "Burning Blade Cutthroat"), (99, 119, "Burning Blade Gatewatch"), (96, 115, "Fortress Felhound")]),
            (35, [(75, 101, "Burning Blade Gatewatch"), (77, 103, "Burning Blade Felcaller"), (73, 104, "Burning Blade Cutthroat"), (79, 100, "Fortress Felhound")]),
            (35, [(95, 96, "Burning Blade Cutthroat"), (97, 98, "Burning Blade Gatewatch"), (93, 99, "Burning Blade Felcaller"), (99, 95, "Burning Blade Cutthroat"), (96, 93, "Fortress Felhound")]),
            (35, [(29, 84, "Fortress Felhound"), (31, 82, "Fortress Felhound"), (28, 86, "Burning Blade Cutthroat"), (32, 85, "Fortress Felhound")]),
            (36, [(25, 43, "Fortress Felhound"), (29, 41, "Fortress Felhound"), (23, 47, "Burning Blade Felcaller"), (30, 45, "Fortress Felhound"), (23, 43, "Burning Blade Cutthroat")]),
            (36, [(134, 87, "Moon-Drowned Sentinel"), (138, 91, "Moon-Drowned Sentinel"), (132, 82, "Burning Blade Felcaller"), (140, 84, "Moon-Drowned Sentinel")]),
            (36, [(154, 74, "Moon-Drowned Sentinel"), (158, 67, "Moon-Drowned Sentinel"), (152, 60, "Burning Blade Felcaller"), (160, 62, "Moon-Drowned Sentinel"), (156, 78, "Moon-Drowned Sentinel")]),
            (37, [(69, 73, "Burning Blade Bladesworn"), (71, 74, "Burning Blade Felcaller"), (68, 70, "Burning Blade Bladesworn"), (72, 70, "Pit Imp")]),
            (37, [(101, 73, "Burning Blade Bladesworn"), (99, 73, "Burning Blade Felcaller"), (102, 70, "Burning Blade Bladesworn"), (98, 70, "Pit Imp"), (101, 74, "Pit Imp")]),
            (37, [(65, 52, "Burning Blade Bladesworn"), (68, 52, "Pit Voidwalker"), (79, 52, "Burning Blade Bladesworn"), (76, 52, "Pit Voidwalker")]),
            (37, [(35, 20, "Unquiet Highborne"), (37, 23, "Moon-Drowned Sentinel"), (43, 21, "Unquiet Highborne"), (44, 24, "Moon-Drowned Sentinel")]),
            (38, [(93, 21, "Pit Imp"), (95, 19, "Pit Infernal"), (92, 18, "Pit Voidwalker"), (96, 22, "Pit Imp")]),
            (38, [(133, 19, "Pit Infernal"), (134, 18, "Pit Voidwalker"), (130, 20, "Pit Imp"), (137, 13, "Pit Infernal"), (135, 21, "Pit Imp")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED, desc=DESC[_n], effects=EFFECTS, packs=PACKS[_n])
KIT = CaveKit("thunder_axe_fortress", PLANS)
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
