"""
Hand-built: the World Below the World's dungeon and its two caves (docs/world_below_brief.md, 27 Dec 2026).

THE WELL OF EMBERS (200x184), level 39-40 ... it's a great round shaft with a floor every so often, and a fire that somebody stole on every floor
    The Mouth    The First Fire  1 The Hand Over the Fire    The Old Watch  2 Sergeant Ruk, Still at His Post    The Drop  3 The Two Who Fell Together
    The Lamp Room  4 What Eats the Lamps    The Khan's Ring  5 The Khan Underfoot    Lower Down (heroic only)  The First Dark
THE DEEPEST WELL (116x112), level 37-38 ... it's got a bottom, and there's a crocolisk asleep on it
THE KODO ROAD (128x108), level 38-39 ...... where they go

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_under_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

EMBERS, DEEP, HERD = "The Well of Embers", "The Deepest Well", "The Kodo Road"
FLOORS = (EMBERS, DEEP, HERD)
BELOW = "The World Below the World"
REGION = {f: BELOW for f in FLOORS}
SIZE = {EMBERS: (200, 184), DEEP: (116, 112), HERD: (128, 108)}
DOOR = {EMBERS: (100, 183), DEEP: (58, 111), HERD: (16, 107)}
START = {EMBERS: (100, 175), DEEP: (58, 103), HERD: (16, 99)}
OUTSIDE = {EMBERS: (182, 178), DEEP: (212, 30), HERD: (78, 84)}
DESC = {
    EMBERS: "There's a red light in here, and it moves. You go round the first turn, and there's a campfire on the floor, burning by itself, with nobody at it. There's a kettle on it. There are six bedrolls laid out round it, and they're empty. Somebody carried this down here whole.",
    DEEP: "You'd thought that you were at the bottom already. There are steps cut in the side, and they're worn, and the water at the end of them is as black as a slate. There isn't a light in it at all.",
    HERD: "It's a road, as wide as a river, and it's been trodden down flat. The marks in it are as big as cartwheels. They all go the one way. You put your hand on the ground, and it's humming.",
}
UN = "under/ground/un_"
_bare = dict(edge=[], bits=[])
_ROCK = [("un_sandstone_boulders", 5), ("un_termite_mound", 5), ("un_thorn_scrub", 3)]
_CAMP = [("un_kolkar_tent", 7), ("un_sandstone_boulders", 5), ("un_tauren_totem", 5)]
_LAMPS = [("un_harpy_eyrie", 5), ("un_sandstone_spire", 7), ("un_dead_tree_vulture", 6)]


def _fire(x, y, i, r=5):
    """A camp's worth of light, lifted whole."""
    return {f"_f{i}": room(lobes((x, y, r, r * .72)), "stars", **_bare), f"_g{i}": room(lobes((x, y, r * .5, r * .36)), "road", **_bare)}


def _ring(x, y, rx, ry, floor, n, i, wide=2.6):
    return {f"_r{i}_{k}": room(lobes((x + rx * math.cos(2 * math.pi * k / n), y + ry * math.sin(2 * math.pi * k / n), wide, wide * .75)), floor, **_bare) for k in range(n)}


PLANS = {}
PLANS[EMBERS] = dict(
    seed=8001,
    rooms={"The Mouth": room(poly((84, 158), (116, 158), (122, 168), (114, 178), (86, 178), (78, 168)), "glass", edge=_ROCK), "The First Fire": room(poly((78, 118), (92, 108), (118, 108), (130, 120), (124, 138), (108, 146), (88, 144), (76, 134)), "glass", edge=_CAMP), **_fire(103, 126, 0, 8),
           "The Old Watch": room(poly((20, 108), (32, 96), (54, 96), (62, 110), (56, 128), (36, 134), (20, 124)), "glass", edge=[("un_crossroads_watchtower", 8), ("un_caravan_wagon", 5), ("un_hitching_trough", 4)]), **_fire(41, 114, 1, 7),
           "The Drop": room(poly((18, 44), (34, 30), (58, 32), (70, 46), (62, 64), (40, 72), (20, 62)), "grass", edge=_ROCK), "_hollow": room(lobes((43, 50, 12, 9)), "cold", **_bare),
           "The Lamp Room": room(poly((92, 22), (110, 12), (136, 16), (144, 32), (132, 48), (106, 50), (92, 38)), "glass", edge=_LAMPS), **{k: v for i, (x, y) in enumerate(((103, 26), (118, 20), (133, 27), (128, 41), (108, 42))) for k, v in _fire(x, y, 10 + i, 3.4).items()},
           "The Khan's Ring": room(poly((146, 74), (162, 62), (184, 68), (192, 86), (188, 110), (170, 122), (150, 114), (142, 94)), "cold", edge=_CAMP), **_ring(167, 92, 15, 18, "road", 12, 0), "_seat": room(lobes((167, 92, 8, 7)), "glass", **_bare),
           "Lower Down": room(lobes((162, 154, 22, 14)), "cold", edge=[("un_kodo_skull", 4), ("un_dead_tree_vulture", 6)]), "_lower": room(lobes((162, 154, 11, 7)), "void", **_bare)},
    links=[([(100, 172), (100, 182)], 13, "glass"), ([(100, 162), (102, 142)], 13, "glass"), ([(82, 122), (58, 114)], 13, "glass"), ([(40, 100), (42, 66)], 13, "glass"), ([(64, 44), (84, 36), (98, 32)], 13, "grass"), ([(138, 42), (152, 56), (160, 72)], 13, "glass"), ([(168, 116), (164, 144)], 9, "cold")],
    pools=[(114, 170, 4, 2, 0), (24, 56, 4, 3, 0)], water=("moonglade/ground/mg_lake_mid", .6, "moonglade/ground/mg_lake_mid", .5), solid_pools=0.7,
    floors={"glass": (UN + "glass", 1.7), "stars": (UN + "blaze", 1.7), "road": (UN + "road", 2.2), "grass": (UN + "grass", .7), "cold": (UN + "cold", 1.4), "void": (UN + "void", 1.0)}, walls={"wall": (UN + "wall", .4)},
    glows=[("stars", (255, 150, 60), 6.0, .34), ("road", (255, 180, 80), 5.0, .42), ("glass", (90, 120, 230), 4.0, .16), ("grass", (90, 130, 255), 4.0, .14), ("void", (60, 60, 160), 4.0, .1)],
    bosses=[(103, 126, "The Hand Over the Fire"), (41, 114, "Sergeant Ruk, Still at His Post"), (43, 50, "The Two Who Fell Together"), (118, 31, "What Eats the Lamps"), (167, 92, "The Khan Underfoot"), (162, 154, "The First Dark")], final="The Khan Underfoot",
    dressing=[*each(3, ("cs_camp_kettle", 96, 120), ("cs_camp_kettle", 36, 108)), *each(6, ("un_tauren_tipi", 86, 112), ("un_tauren_tipi", 120, 138))], bits=[], chests=[(26, 102), (54, 36), (178, 150)],
)
PLANS[DEEP] = dict(
    seed=8002,
    rooms={"The Steps": room(rect(44, 84, 72, 106, 5), "glass", edge=[("un_thorn_scrub", 3)]), "_s0": room(rect(48, 92, 68, 95, .3), "dark", **_bare), "_s1": room(rect(48, 98, 68, 101, .3), "dark", **_bare), "The Shelf": room(poly((14, 56), (28, 46), (44, 52), (42, 72), (24, 78), (12, 68)), "grass", edge=_ROCK), "The Other Shelf": room(poly((72, 52), (90, 46), (104, 58), (100, 74), (82, 78), (72, 70)), "grass", edge=_ROCK),
           "The Bottom": room(lobes((58, 26, 32, 16)), "glass", edge=[("un_kodo_skeleton", 7), ("un_mossy_boulder", 5)]), "_b": room(lobes((58, 26, 21, 10)), "void", **_bare), "_lamp": room(lobes((58, 26, 4, 2.6)), "road", **_bare)},
    links=[([(52, 88), (36, 70)], 10, "glass"), ([(64, 88), (82, 70)], 10, "glass"), ([(30, 52), (42, 36)], 10, "grass"), ([(88, 52), (74, 36)], 10, "grass")],
    pools=[(22, 66, 5, 3, 0), (94, 62, 4, 4, 0)], water=("moonglade/ground/mg_lake_mid", .6, "moonglade/ground/mg_lake_mid", .5), solid_pools=0.6, floors={"glass": (UN + "glass", 1.7), "dark": (UN + "dark", 2.6), "grass": (UN + "teal", .9), "void": (UN + "void", 1.2), "road": (UN + "road", 2.2)}, walls={"wall": (UN + "wall", .4)},
    glows=[("glass", (90, 120, 230), 4.0, .16), ("grass", (80, 200, 220), 4.0, .14), ("road", (255, 180, 80), 8.0, .5), ("void", (70, 80, 200), 4.0, .12)], bosses=[(58, 26, "Old Slow Water")], final="Old Slow Water", fixed_spawns=False, dressing=[], bits=[], chests=[(18, 58), (100, 66)],
)
PLANS[HERD] = dict(
    seed=8003,
    rooms={"The Trodden Way": room(poly((8, 84), (24, 78), (30, 90), (26, 104), (8, 104)), "ash", edge=[("un_kodo_skull", 4)]), "The Long Walk": room(poly((14, 46), (40, 36), (76, 40), (98, 52), (96, 70), (66, 66), (36, 62), (22, 74)), "ash", edge=[("un_kodo_skeleton", 7), ("un_kodo_skull", 4), ("un_golden_grass_tuft", 3)]), "_path": room(poly((22, 56), (40, 46), (76, 50), (94, 58), (92, 63), (74, 57), (40, 54), (26, 62)), "stars", **_bare),
           "Where They Lie Down": room(lobes((98, 24, 24, 15)), "grass", edge=[("un_umbrella_acacia", 8), ("un_kodo_skeleton", 7)]), "_down": room(lobes((98, 24, 14, 8)), "stars", **_bare), "The Calves": room(lobes((52, 88, 18, 11)), "grass", edge=[("un_golden_grass_tuft", 3), ("un_kodo_skull", 3)])},
    links=[([(18, 88), (22, 66)], 12, "ash"), ([(92, 54), (96, 36)], 12, "ash"), ([(24, 88), (44, 88)], 9, "ash"), ([(60, 80), (70, 64)], 9, "ash")],
    pools=[(112, 30, 4, 3, 0)], water=("moonglade/ground/mg_lake_mid", .6, "moonglade/ground/mg_lake_mid", .5), solid_pools=0.6, floors={"ash": (UN + "glass", 1.9), "stars": (UN + "blaze", 1.8), "grass": (UN + "tall", .85)}, walls={"wall": (UN + "wall", .4)},
    glows=[("ash", (100, 120, 220), 4.0, .14), ("stars", (255, 190, 110), 5.0, .3), ("grass", (80, 120, 255), 4.0, .16)], bosses=[(98, 24, "The One at the Back")], final="The One at the Back", fixed_spawns=False, dressing=[], bits=[], chests=[(52, 94), (120, 20)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
SN, LG, WK, OU, HY = "One Who Puts Them Out", "Soldier, Let Go", "Kolkar, Let Go", "Fire-Carrier", "Hyena at the Embers"
TRASH = {EMBERS: [(90, 168, 39, (HY, HY, LG, HY)), (112, 152, 39, (LG, SN, LG, HY)), (86, 128, 39, (OU, LG, LG, SN)), (120, 122, 39, (OU, OU, LG, HY)), (70, 116, 39, (LG, LG, SN, LG)), (28, 116, 39, (LG, LG, LG, SN)), (50, 104, 39, (LG, OU, LG, LG)), (40, 82, 39, (HY, SN, HY, SN)), (30, 40, 39, (SN, SN, LG, SN)), (56, 60, 39, (LG, HY, LG, HY)),
                  (82, 36, 40, (OU, SN, OU, SN)), (100, 16, 40, (OU, OU, SN, OU)), (136, 34, 40, (SN, OU, SN, OU)), (152, 58, 40, (WK, SN, WK, OU)), (152, 104, 40, (WK, WK, OU, WK)), (184, 100, 40, (WK, WK, SN, WK, OU)), (178, 74, 40, (WK, SN, WK, SN))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_ember"], "count": 14, "size": 0.3, "fall": -8, "wind": 1, "sway": 10, "spin": 0}
_SLUG = {EMBERS: "embers", DEEP: "deep", HERD: "herd"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="under_" + _s, baked=f"assets/tiles/under/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .16}, particles=_DUST))
KIT = CaveKit("under_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
