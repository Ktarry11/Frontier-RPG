"""
Hand-built DUN GAROK: the Stormpike's fort cut into Hillsbrad's southern ridge, 25-28. Gatewarden Brannic, Rifle-Sergeant Dunmar, Shrine-Keeper
Morgrin and Thane Korrin Stonewatch.

THE GAUNTLET OF GATES, as it's always been. Wide, narrow, wide, narrow: the Outer Gate, the Muster Yard, the Inner Gate, the Great Hall, the Vault
Door and the Crypt. The one way round anything is the sally port, from the yard up the east wall to the Barracks. A fort and not a dungeon, so it's
on Eastern Hillsbrad's ore and its trash is random. Rebuilt 22 Dec 2026 on tools/cave_kit.py.

What you remember: the fire. There's a trench of coals the whole length of the great hall, and everything's red down there.

HARD CONTRACTS (world/portal_manager.py)
  portal (55,96) <-> Eastern Hillsbrad (95,139); you arrive two north of it.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Dun Garok"
REGION = "Eastern Hillsbrad"
BAKED = "assets/tiles/dun_garok/baked"
PORTAL = (55, 96)
SLUG = {NAME: "dun_garok"}
DESC = {NAME: "A dwarven hold cut square into the ridge, with three gates one behind another. The coals in the great hall have never been let go out, and "
              "past the last gate the old thanes are all still sat in their chairs."}
EFFECTS = {}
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


_DWARF = [("di_brazier", 4), ("dh_weapon_rack", 4), ("dh_barrels", 4)]
PLANS = {
    NAME: dict(
        seed=1271, size=(110, 100), start=(55, 92),
        rooms={"The Outer Gate": room(rect(42, 76, 68, 89, 2), "slab", edge=[]), "The Muster Yard": room(rect(12, 54, 86, 73, 3), "flag", edge=_DWARF), "The Inner Gate": room(rect(44, 44, 66, 51, 0), "slab", edge=[]), "The Great Hall": room(rect(16, 25, 68, 42, 3), "flag", edge=[]), "The Barracks": room(rect(76, 26, 105, 50, 3), "boards", edge=[("wm_bunks", 5), ("ab_lance_rack", 4), ("dh_weapon_rack", 4)]), "The Vault Door": room(rect(34, 16, 58, 22, 0), "slab", edge=[]), "The Crypt of Dun Garok": room(rect(14, 3, 80, 13, 2), "slab", edge=[]),
               "_coal1": room(rect(22, 32, 36, 35, 1), "coal", **_quiet), "_coal2": room(rect(46, 32, 62, 35, 1), "coal", **_quiet), "_run": room(rect(52, 54, 58, 92, 0), "slab", **_quiet), "_c1": room(rect(94, 60, 104, 68, 1), "boards", **_quiet), "_c2": room(rect(4, 80, 14, 88, 1), "slab", **_quiet), "_c3": room(rect(90, 5, 101, 13, 1), "slab", **_quiet)},
        links=[([(55, 96), (55, 84)], 9, "slab"), ([(55, 80), (55, 68)], 11, "slab"), ([(55, 58), (55, 47)], 9, "slab"), ([(55, 46), (42, 38)], 9, "slab"), ([(82, 62), (90, 46)], 7, "slab"), ([(66, 36), (80, 38)], 7, "slab"), ([(42, 28), (46, 19)], 8, "slab"), ([(46, 18), (46, 10)], 8, "slab"), ([(84, 66), (98, 64)], 5, "slab"), ([(18, 70), (10, 84)], 5, "slab"), ([(76, 8), (94, 9)], 5, "slab")],
        solid_floors=("coal",), glows=[("coal", (255, 110, 40), 4.4, .46)],
        floors={"slab": (CG + "vault_floor", .72), "flag": (CG + "cellar_flags", .72), "boards": ("durotar_caves/materials/mh_library_dgsl", .84), "coal": ("ashenvale/materials/av_ember_ash", 1.5)}, walls={"wall": (CG + "wall_cellar", .54)}, cfg=dict(ao=0.42, lip_col=(0.74, 0.60, 0.46), deep_dark=0.40, foam_col=(255, 180, 110)),
        bosses=[(55, 82, "Gatewarden Brannic"), (90, 36, "Rifle-Sergeant Dunmar"), (46, 19, "Shrine-Keeper Morgrin"), (47, 8, "Thane Korrin Stonewatch")], final="Thane Korrin Stonewatch",
        dressing=[*_rows("kh_brazier", 5, (45, 65), (79,)), *_rows("gob_cannon", 4, (22, 34, 74), (58,)), *_rows("dh_training_dummy", 4, (24, 34), (68,)), ("ab_war_table", 74, 67, 5, "core"), *_rows("kh_brazier", 5, (47, 63), (45,)), *_rows("kh_obelisk", 7, (22, 42, 64), (28,)), *_rows("ab_banquet_table", 5, (28, 54), (39,)), ("kh_forge", 32, 28, 5, "core"), *_rows("kh_brazier", 4, (37, 55), (17,)),
                  # the thanes, still in their chairs
                  *_rows("kh_throne", 5, (20, 29, 38, 56, 65, 74), (6,)), *_rows("kh_urn", 2, (24, 34, 61, 70), (11,)), ("dh_barrels", 100, 62, 3, "core"), ("kh_quarry_blocks", 7, 82, 3, "core")],
        bits=[]),
}

CHESTS = [(29, 33), (54, 33), (99, 64), (9, 84), (95, 9), (22, 4), (60, 4)]
PACKS = []        # its trash is random, from its table
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=False,
                   door=PORTAL, size=(110, 100))
KIT = CaveKit("dun_garok", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_dun_garok():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_dun_garok()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(getattr(z, "trash_spawns", None) or []), "| skipped", [k[1:] for k in SKIPPED])
