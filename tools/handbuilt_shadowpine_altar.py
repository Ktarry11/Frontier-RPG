"""
Hand-built SHADOWPINE ALTAR: the caverns of the curse under Fenris Isle's western ridge. Bonewarden Aldric 21, Curse Keeper Tael 22 and Alpha
Fenris 24. Its trash is random.

THE PROCESSION, as it's always been: west from the mouth to the Bone Circle, back east to the Moon Circle, and north to the Altar Ring, with a road
round either side for anyone who'd rather leave a circle out. Rebuilt 22 Dec 2026 on tools/cave_kit.py.

What you remember: the moon gets bigger. There's one in the floor of every circle, and by the last one it's full.

HARD CONTRACTS (world/portal_manager.py)
  portal (75,115) <-> Fenris Isle (30,55). A cave's way out adds three to where you land.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Shadowpine Altar"
REGION = "Fenris Isle"
BAKED = "assets/tiles/shadowpine_altar/baked"
PORTAL = (75, 115)
SLUG = {NAME: "shadowpine_altar"}
DESC = {NAME: "The caverns under Fenris Isle where the curse was made. The road up goes through three circles with the moon laid out in white stone on the "
              "floor of each, a sliver in the first, half of it in the second, and all of it where Fenris is."}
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


_BONE = [("dw_bone_heap", 4), ("rf_skull_spears", 4), ("den_leg_bones", 3), ("dw_many_ribs", 5)]
_CURSE = [("ashx_nightmare_thorns", 5), ("dw_thornbush", 5), ("vot_dead_tree", 6), ("dw_crow_perch", 6)]
PLANS = {
    NAME: dict(
        seed=1223, size=(150, 130), start=(75, 110),
        rooms={"The Altar Stair": room(lobes((78, 106, 24, 12), (98, 102, 12, 9)), "earth", edge=_CURSE), "The Bone Circle": room(lobes((34, 84, 26, 18)), "earth", edge=_BONE), "The Moon Circle": room(lobes((112, 62, 27, 19)), "earth", edge=_CURSE), "The Altar Ring": room(lobes((74, 22, 40, 18), (48, 26, 16, 12), (100, 26, 16, 12)), "earth", edge=_CURSE),
               "_m1": room(lobes((34, 84, 13, 10)), "moon", **_quiet), "_m1b": room(lobes((39, 82, 12, 9)), "earth", **_quiet), "_m2": room(lobes((112, 62, 13, 10)), "moon", **_quiet), "_m2b": room(rect(112, 51, 126, 73, 0), "earth", **_quiet), "_m3": room(lobes((74, 22, 15, 11)), "moon", **_quiet),
               "_c1": room(lobes((14, 50, 9, 7)), "earth", **_quiet), "_c2": room(lobes((132, 104, 9, 7)), "earth", **_quiet), "_c3": room(lobes((136, 30, 9, 7)), "earth", **_quiet)},
        links=[([(75, 110), (75, 115)], 9, "earth"), ([(60, 104), (46, 96)], 11, "earth"), ([(54, 78), (92, 66)], 11, "earth"), ([(100, 98), (110, 78)], 10, "earth"), ([(110, 46), (98, 34)], 11, "earth"), ([(28, 68), (30, 46), (44, 32)], 10, "earth"), ([(22, 70), (15, 54)], 6, "earth"), ([(108, 102), (128, 104)], 6, "earth"), ([(112, 26), (132, 29)], 6, "earth")],
        glows=[("moon", (190, 210, 255), 4.0, .30)],
        floors={"earth": ("plaguelands/ground/pl_scourge_cracked", .80), "moon": ("durotar_caves/materials/scholo_flag_dgsl", 1.75)}, walls={"wall": ("deadwind/ground/dw_rock_wall", .90)}, cfg=dict(ao=0.44, lip_col=(0.52, 0.56, 0.70), deep_dark=0.40),
        bosses=[(34, 82, "Bonewarden Aldric"), (112, 60, "Curse Keeper Tael"), (74, 20, "Alpha Fenris")], final="Alpha Fenris",
        dressing=[*_ring("dw_gravestone", 5, 34, 84, 19, 14, (0, 60, 120, 180, 240, 300)), ("dw_bone_rock", 34, 72, 6, "core"), *_ring("vy_prayer_stone", 6, 112, 62, 20, 15, (0, 60, 120, 180, 240, 300)), ("dw_candle_shrine", 112, 48, 6, "core"), *_ring("worgen_gargoyle", 7, 74, 22, 24, 14, (20, 160, 200, 340)), ("ashx_demon_skull_altar", 74, 10, 8, "core"), *_ring("dw_iron_lamp", 6, 74, 22, 20, 14, (50, 130)), ("dw_iron_lamp", 66, 104, 6, "core"), ("dw_iron_lamp", 88, 108, 6, "core")],
        bits=[("den_leg_bones", 1), ("bones_1", 1)]),
}

CHESTS = [(14, 50), (132, 104), (136, 30), (63, 6), (86, 6)]
PACKS = []        # its trash is random, from its table
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=False,
                   door=PORTAL, size=(150, 130))
KIT = CaveKit("shadowpine_altar", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_shadowpine_altar():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_shadowpine_altar()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(getattr(z, "trash_spawns", None) or []), "| skipped", [k[1:] for k in SKIPPED])
