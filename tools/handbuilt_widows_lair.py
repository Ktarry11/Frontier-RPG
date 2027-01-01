"""
Hand-built WIDOW'S LAIR: the spider hive under the Skittering Dark in Silverpine North. Broodmother Silka 17, Weaver Skitter 18 and Matriarch
Velaxis 19. Its trash is random.

The hive with rooms budding off its middle, as it's always been: the Web Heart in the centre, Silka's and Skitter's lairs either side, the Larder,
the Husk Pit and two nurseries behind them, and the Matriarch's Spire at the top, with more than one way to all of it. Rebuilt 22 Dec 2026 on
tools/cave_kit.py.

What you remember: look at the map. It's a web, you're walking on the threads, and there's nothing under them.

HARD CONTRACTS (world/portal_manager.py)
  portal (65,106) <-> Silverpine North (150,84). A cave's way out adds three to where you land.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Widow's Lair"
REGION = "Silverpine North"
BAKED = "assets/tiles/widows_lair/baked"
PORTAL = (65, 106)
SLUG = {NAME: "widows_lair"}
DESC = {NAME: "The spider hive under the Skittering Dark. Most of it's a hole. They've spun a web across it thick enough to walk on, and that's the way in, "
              "and they can feel you doing it."}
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


_SILK = [("spider_nest", 4), ("web_tangle", 5), ("cocoon_victim", 5), ("spider_husk", 4), ("web_tent_peak", 5)]
_RAYS = (90, 137, 183, 217, 248, 292, 323, 357, 43)
_PT = lambda a, k: (65 + 48 * k * math.cos(math.radians(a)), 58 + 42 * k * math.sin(math.radians(a)))
PLANS = {
    NAME: dict(
        seed=1171, size=(130, 116), start=(65, 101),
        rooms={"_under_hole": room(lobes((65, 58, 56, 48)), "hole", **_quiet), **{f"_under_r{i}": room(_line(65, 58, *_PT(a, 1.0), 5.4), "web", **_quiet) for i, a in enumerate(_RAYS)}, **{f"_under_s{i}": room(_line(*_PT(a, .66), *_PT(b, .66), 5), "web", **_quiet) for i, (a, b) in enumerate(zip(_RAYS, _RAYS[1:] + _RAYS[:1]))},
               "The Silk Mouth": room(lobes((65, 98, 19, 11)), "earth", edge=_SILK), "The Web Heart": room(lobes((65, 58, 14, 11)), "web", edge=[]), "Silka's Egg Chamber": room(lobes((20, 68, 17, 15)), "earth", edge=_SILK), "Skitter's Lair": room(lobes((110, 68, 17, 15)), "earth", edge=_SILK), "The Larder": room(lobes((16, 38, 13, 10)), "earth", edge=_SILK), "The Husk Pit": room(lobes((114, 38, 13, 10)), "earth", edge=_SILK), "The West Nursery": room(lobes((34, 18, 14, 10)), "earth", edge=_SILK), "The East Nursery": room(lobes((96, 18, 14, 10)), "earth", edge=_SILK), "Matriarch's Spire": room(lobes((65, 15, 20, 12)), "silk", edge=_SILK), "_c1": room(lobes((24, 98, 9, 7)), "earth", **_quiet), "_c2": room(lobes((106, 98, 9, 7)), "earth", **_quiet)},
        links=[([(65, 98), (65, 106)], 8, "earth"), ([(65, 90), (65, 80)], 8, "web"), ([(65, 40), (65, 24)], 8, "web"), ([(48, 17), (38, 17)], 8, "earth"), ([(82, 17), (92, 17)], 8, "earth"), ([(18, 54), (17, 46)], 7, "earth"), ([(112, 54), (113, 46)], 7, "earth"), ([(20, 32), (28, 24)], 7, "earth"), ([(110, 32), (102, 24)], 7, "earth"), ([(22, 82), (24, 94)], 6, "earth"), ([(108, 82), (106, 94)], 6, "earth")],
        solid_floors=("hole",), glows=[("web", (200, 210, 230), 1.4, .08), ("silk", (200, 180, 230), 2.0, .12)],
        floors={"earth": ("deadwind/ground/dw_cave_floor", 1.35), "web": ("deadwind/ground/dw_web_floor", 1.55), "silk": ("deadwind/ground/dw_web_floor", 1.25), "hole": ("deadwind/ground/dw_black_rock", .14)}, walls={"wall": ("deadwind/ground/dw_rock_wall", .84)}, cfg=dict(ao=0.44, lip_col=(0.56, 0.54, 0.60), deep_dark=0.38, foam_col=(60, 58, 70)),
        bosses=[(20, 68, "Broodmother Silka"), (110, 68, "Weaver Skitter"), (65, 15, "Matriarch Velaxis")], final="Matriarch Velaxis",
        dressing=[("web_curtain", 65, 5, 7, "core"), ("spider_nest", 52, 12, 5, "core"), ("spider_nest", 78, 12, 5, "core"), ("dw_egg_sacs", 14, 64, 5, "core"), ("dw_egg_sacs", 26, 62, 5, "core"), ("dw_web_mass", 112, 58, 7, "core"), *_ring("cocoon_victim", 5, 65, 58, 11, 9, (45, 135, 225, 315)), *[("web_bridge_a", x, y, 6, "wall") for x, y in ((46, 72), (84, 72), (44, 46), (86, 46))], *[("cocoon_victim", x, y, 6, "wall") for x, y in ((52, 78), (78, 80), (40, 60), (91, 60), (54, 34), (77, 34))]],
        bits=[("bones_3", 1)]),
}

CHESTS = [(24, 98), (106, 98), (75, 6), (20, 29), (16, 48)]
# in packs, like every other dungeon's (31 Dec 2026: it was still rolling them as you walked, like a cave)
HATCH, WEAVER, WARDEN, STALKER = "Lair Hatchling", "Silkbound Weaver", "Brood Warden", "Venom Stalker"
PACKS = [
    (17, [(65, 91, HATCH), (62, 93, HATCH), (68, 93, WEAVER)]),
    (17, [(65, 77, HATCH), (62, 79, WEAVER), (68, 79, HATCH)]),
    (17, [(53, 95, STALKER), (50, 97, HATCH), (56, 97, HATCH)]),
    (17, [(65, 57, WARDEN), (62, 59, WEAVER), (68, 59, HATCH), (65, 61, HATCH)]),
    (17, [(44, 57, HATCH), (41, 59, STALKER), (47, 59, HATCH)]),
    (17, [(88, 57, WEAVER), (85, 59, HATCH), (91, 59, STALKER)]),
    (18, [(31, 62, WARDEN), (28, 64, HATCH), (34, 64, HATCH)]),
    (18, [(20, 80, HATCH), (17, 82, HATCH), (23, 82, HATCH), (20, 84, HATCH)]),
    (18, [(24, 95, WEAVER), (21, 97, STALKER), (27, 97, HATCH)]),
    (18, [(99, 62, STALKER), (96, 64, STALKER), (102, 64, WEAVER)]),
    (18, [(111, 79, WEAVER), (108, 81, HATCH), (114, 81, WARDEN)]),
    (18, [(106, 95, STALKER), (103, 97, HATCH), (109, 97, WEAVER)]),
    (18, [(14, 38, WEAVER), (11, 40, STALKER), (17, 40, WARDEN)]),
    (18, [(115, 38, STALKER), (112, 40, WARDEN), (118, 40, HATCH)]),
    (19, [(36, 17, HATCH), (33, 19, HATCH), (39, 19, HATCH), (36, 21, WARDEN)]),
    (19, [(95, 17, HATCH), (92, 19, HATCH), (98, 19, WEAVER), (95, 21, HATCH)]),
    (19, [(65, 35, WARDEN), (62, 37, WEAVER), (68, 37, STALKER)]),
    (19, [(50, 17, WARDEN), (47, 19, STALKER), (53, 19, WEAVER)]),
    (19, [(80, 17, WARDEN), (77, 19, WEAVER), (83, 19, STALKER), (80, 21, STALKER)]),
]
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS,
                   door=PORTAL, size=(130, 116))
KIT = CaveKit("widows_lair", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_widows_lair():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_widows_lair()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(getattr(z, "trash_spawns", None) or []), "| skipped", [k[1:] for k in SKIPPED])
