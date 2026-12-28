"""
Hand-built: Sotviken's dungeon and its two caves (docs/sotviken_brief.md, 28 Dec 2026).

THE LONG STORE (216x216), level 60 ........ a brick warehouse, and it's got every barrel in it that there's ever going to be
    The Weighing Floor  1 the jar   The East Racks  2 the crane   The Counting Room  3 the clerk   The Rope Loft  4 the rope   The Harbormaster's Office  5 Edvard
    The Mantel Room (heroic only): there's a painting
DOWN THE RUNS (120x120), level 60 ......... it's where it goes when somebody spills it
THE LAMP CELLAR (128x104), level 60 ....... they fill them here, and it's very tidy

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_sotviken_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, poly, rect, room
from tools.deep_layouts import relay

STORE, RUNS, CELLAR = "The Long Store", "Down the Runs", "The Lamp Cellar"
FLOORS = (STORE, RUNS, CELLAR)
ABOVE = "Sotviken"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {STORE: (216, 216), RUNS: (120, 120), CELLAR: (128, 104)}
DOOR = {STORE: (108, 215), RUNS: (60, 119), CELLAR: (22, 103)}
START = {STORE: (108, 207), RUNS: (60, 111), CELLAR: (22, 95)}
OUTSIDE = {STORE: (150, 56), RUNS: (150, 212), CELLAR: (16, 176)}
DESC = {
    STORE: "It's warm, and it's dry, and somebody's put down matting so that you don't slip. There are barrels. They go up on both sides of you until you can't see the tops of them, and every one's got the same label, and it's got a very nice drawing of a whale on it. There's a big brass scale. There's a desk with a bell on it, and a card. The card says, 'PLEASE DO NOT RING. WE KNOW THAT YOU'RE HERE.'",
    RUNS: "It's round, and it's brick, and it's just high enough for one of them to walk along bent over. There's a gutter down the middle, and it's red, and it's going the same way that you are. It smells like a chemist's. Every so often it stops. It only stops for a moment, and you wait, and you notice that you've been holding your breath, and then it goes on.",
    CELLAR: "They hang on hooks, in rows, by street. There's a workbench, with a funnel on it, and a rag that's been folded in four. It's the ones that have come in for the day to be cleaned, so they ought to be out. They ought all to be out. There's one right at the back that's as bright as you like, and there's a moth sitting on it with its wings open, like somebody at a fire.",
}
TH = "thunvald/th_"
RED = "thunvald/th_lava_crust"
HARD = "frontier_town/roads/road_brick"
_STORE = [("sc_barrel_rack", 5), ("th_red_jars", 4), ("sc_barrel_rack", 4), ("sc_crates_small", 4), ("sc_barrel_rack", 5)]
_DAMP = [("th_red_jars", 3), ("sc_barrel_rack", 4)]
_LAMPS = [("sc_street_lamp", 6), ("sc_crates_small", 3), ("sc_barrel_rack", 4)]


def _oval(cx, cy, a, b, hole=0.0):
    """A link, lying down: hole is how thick its iron is."""
    def f(x, y):
        d = np.sqrt(((x - cx) / a) ** 2 + ((y - cy) / b) ** 2)
        k = (1 - d) * min(a, b)
        return np.minimum(k, hole - k) if hole else k
    return f


def _slab(x0, y0, x1, y1):
    return lambda x, y: np.minimum(np.minimum(x - x0, x1 - x), np.minimum(y - y0, y1 - y))


def _rails(x0, x1, y0, y1, xs, half=.45):
    return lambda x, y: np.minimum(half - np.min([np.abs(x - k) for k in xs], axis=0), np.minimum(np.minimum(x - x0, x1 - x), np.minimum(y - y0, y1 - y)))


def _many(*fs):
    return lambda x, y: np.max([f(x, y) for f in fs], axis=0)


PLANS = {}
PLANS[STORE] = dict(
    seed=17351,
    rooms={"The Weighing Floor": room(rect(82, 180, 136, 209, 4), "board", edge=_STORE), "The East Racks": room(rect(152, 134, 206, 180, 4), "brick", edge=_STORE), "The Counting Room": room(rect(12, 136, 66, 180, 4), "mat", edge=_STORE), "The Long Aisle": room(rect(88, 92, 130, 160, 4), "brick", edge=_STORE), "The Rope Loft": room(rect(10, 66, 66, 110, 4), "board", edge=_STORE), "The Mantel Room": room(rect(154, 66, 206, 110, 4), "mat", edge=_STORE), "The Harbormaster's Office": room(rect(70, 18, 148, 66, 4), "mat", edge=_STORE)},
    links=[([(108, 202), (108, 215)], 14, "board"), ([(90, 190), (58, 172)], 11, "brick"), ([(128, 190), (160, 172)], 11, "brick"), ([(108, 186), (108, 152)], 13, "brick"), ([(158, 146), (124, 140)], 11, "brick"), ([(38, 144), (38, 102)], 11, "board"), ([(60, 90), (94, 104)], 11, "board"), ([(108, 98), (108, 58)], 14, "mat"), ([(124, 100), (160, 90)], 11, "mat")],
    pools=[(108, 126, 9, 6, 0)], water=(RED, 1.1, RED, 1.4), solid_pools=True,
    floors={"brick": (HARD, .70), "board": (TH + "tarred_planks", 1.24), "mat": (TH + "tarred_planks", .96), "rug": ("frontier_town/roads/cover_bloodrose", .62), "gold": (TH + "gold_grass", .95), "pale": (TH + "studded_slabs", 1.30), "red": (RED, 1.25), "rope": (TH + "gold_grass", 1.20), "dark": (TH + "tarred_planks", .60)}, walls={"wall": (HARD, .52)},
    floor_shapes={"scale": ("pale", _oval(108, 194, 15, 9, 1.4)), "scale2": ("pale", _oval(108, 194, 7, 4)), "racks": ("dark", _many(*[_slab(158, 140 + 9 * k, 200, 142.6 + 9 * k) for k in range(4)])), "aisle": ("dark", _many(*[_slab(92, 98 + 10 * k, 99, 101.5 + 10 * k) for k in range(6)], *[_slab(119, 98 + 10 * k, 126, 101.5 + 10 * k) for k in range(6)])), "basin": ("pale", _oval(108, 126, 13, 9.6, 2.6)),
                  "gut": ("red", _many(_slab(107.4, 66, 108.6, 116), _slab(107.4, 136, 108.6, 180), _slab(66, 157.4, 88, 158.6))), "desk": ("rug", _slab(22, 146, 56, 170)), "desk2": ("gold", _many(_slab(22, 146, 56, 147), _slab(22, 169, 56, 170), _slab(22, 146, 23, 170), _slab(55, 146, 56, 170))), "coil1": ("rope", _many(*[_oval(38, 88, 22 - 5 * k, 16 - 3.7 * k, 1.5) for k in range(4)])),
                  "rug": ("rug", _slab(84, 26, 134, 58)), "rug2": ("gold", _many(_slab(84, 26, 134, 27.2), _slab(84, 56.8, 134, 58), _slab(84, 26, 85.2, 58), _slab(132.8, 26, 134, 58))), "rug3": ("rug", _slab(162, 76, 200, 102)), "rug4": ("gold", _many(_slab(162, 76, 200, 77), _slab(162, 101, 200, 102), _slab(162, 76, 163, 102), _slab(199, 76, 200, 102)))},
    glows=[("brick", (255, 180, 110), 4.0, .05), ("mat", (255, 190, 120), 4.0, .07), ("board", (255, 180, 110), 4.0, .05)],
    bosses=[(108, 192, "Thrumglass, the Jar That Still Beats"), (180, 158, "Old Hoister, the Crane That Walks"), (39, 158, "Hakonar, Keeper of the Red Book"), (38, 88, "The Milewyrm"), (108, 42, "Harborlord Edvard"), (180, 90, "Himmelhval, As She Was Painted")], final="Harborlord Edvard",
    dressing=[("sot_great_lamp", 88, 184, 9, "core"), ("sot_great_lamp", 130, 184, 9, "core"), ("di_crane_hook", 162, 138, 8, "core"), ("di_crane_hook", 200, 138, 8, "core"), ("sc_long_table", 26, 142, 5, "core"), ("sc_long_table", 52, 142, 5, "core"), ("sc_street_lamp", 18, 172, 6, "core"), ("sc_street_lamp", 60, 172, 6, "core"), ("sc_street_lamp", 92, 116, 6, "core"), ("sc_street_lamp", 126, 116, 6, "core"), ("sot_rose_arch", 108, 24, 8, "core"), ("sot_rose_bush", 78, 28, 4, "core"), ("sot_rose_bush", 140, 28, 4, "core"), ("sc_street_lamp", 78, 58, 6, "core"), ("sc_street_lamp", 140, 58, 6, "core"), ("sc_brazier", 160, 72, 5, "core"), ("sc_brazier", 200, 72, 5, "core"), ("sot_rose_bush", 168, 71, 4, "core"), ("sot_rose_bush", 192, 71, 4, "core")], bits=[], chests=[(18, 150), (200, 152), (198, 104)],
)
PLANS[RUNS] = dict(
    seed=17352,
    rooms={"The Grating": room(lobes((60, 98, 18, 11)), "brick", edge=_DAMP), "The Left-Hand Run": room(lobes((25, 68, 15, 16)), "brick", edge=_DAMP), "The Right-Hand Run": room(lobes((95, 68, 15, 16)), "brick", edge=_DAMP), "Where It All Ends Up": room(lobes((60, 32, 28, 20)), "tile", edge=_DAMP)},
    links=[([(60, 104), (60, 119)], 12, "brick"), ([(48, 94), (30, 78)], 11, "brick"), ([(72, 94), (90, 78)], 11, "brick"), ([(28, 56), (42, 42)], 11, "tile"), ([(92, 56), (78, 42)], 11, "tile")],
    pools=[(60, 24, 11, 6, 0), (18, 64, 4, 3, 0), (102, 64, 4, 3, 0)], water=(RED, 1.1, RED, 1.4), solid_pools=True, floors={"brick": (HARD, .62), "tile": (HARD, .86), "gut": (RED, 1.15), "lip": (TH + "studded_slabs", 1.0)}, walls={"wall": (HARD, .42)},
    floor_shapes={"lip": ("lip", _oval(60, 24, 15, 9.4, 2.2)), "gut": ("gut", _many(_slab(59.4, 88, 60.6, 119), _slab(24.4, 54, 25.6, 84), _slab(94.4, 54, 95.6, 84), _slab(59.4, 33, 60.6, 48))), **contours("rip", [(60, 24, 25, 17)], [("lip", 1.0), ("tile", .95)], .06, 8)},
    glows=[("tile", (255, 90, 70), 4.0, .08)], bosses=[(60, 42, "The Crimson Undertow")], final="The Crimson Undertow", fixed_spawns=False, dressing=[("sc_street_lamp", 76, 94, 6, "core"), ("sn_scaffold", 104, 56, 7, "core")], bits=[], chests=[(16, 74), (104, 76)],
)
PLANS[CELLAR] = dict(
    seed=17353,
    rooms={"The Filling Bench": room(rect(6, 70, 42, 98, 3), "board", edge=_LAMPS), "Lampside Street": room(rect(8, 28, 44, 58, 3), "board", edge=_LAMPS), "Ropewalk Row": room(rect(54, 48, 90, 80, 3), "board", edge=_LAMPS), "The One at the Back": room(lobes((98, 30, 22, 18)), "brick", edge=_LAMPS)},
    links=[([(22, 92), (22, 103)], 12, "board"), ([(24, 76), (24, 50)], 11, "board"), ([(36, 82), (60, 70)], 11, "board"), ([(38, 42), (60, 54)], 11, "board"), ([(80, 54), (92, 40)], 11, "brick")],
    pools=[(106, 22, 5, 3, 0)], water=(TH + "gold_grass", 1.2, TH + "gold_grass", 1.4), floors={"board": (TH + "tarred_planks", 1.10), "brick": (HARD, .74), "chalk": (TH + "studded_slabs", 1.45), "lit": (TH + "gold_grass", 1.12)}, walls={"wall": (HARD, .46)},
    floor_shapes={"rows": ("chalk", _many(*[_slab(12, 76 + 7 * k, 36, 76.6 + 7 * k) for k in range(3)], *[_slab(14, 34 + 7 * k, 38, 34.6 + 7 * k) for k in range(3)], *[_slab(59, 54 + 7 * k, 85, 54.6 + 7 * k) for k in range(4)])), "halo": ("lit", _many(*[_oval(98, 32, 18 - 5 * k, 13.5 - 3.8 * k, 1.1) for k in range(3)]))},
    glows=[("brick", (255, 200, 120), 5.0, .12), ("board", (255, 190, 110), 4.0, .04)], bosses=[(98, 36, "Everbright, the Wick That Won't Go Down")], final="Everbright, the Wick That Won't Go Down", fixed_spawns=False, dressing=[("sc_street_lamp", 12, 96, 6, "core"), ("sc_street_lamp", 40, 34, 6, "core"), ("sc_street_lamp", 84, 76, 6, "core"), ("sc_long_table", 34, 94, 4, "core")], bits=[], chests=[(82, 78), (12, 54)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
SP, BR, RD, RH, NW = "Store Porter", "Barrel-Roller", "Red Drop", "Racked Hook", "Night Watchman"
TRASH = {STORE: [(94, 204, (SP, BR, SP)), (122, 204, (SP, SP, BR)), (74, 182, (BR, SP, BR)), (144, 182, (RH, SP, RH)), (20, 176, (SP, NW, SP)), (58, 176, (NW, SP, BR)), (18, 142, (SP, SP, NW)), (160, 176, (RH, RH, SP)), (200, 174, (RH, RH, RH, RH)), (170, 142, (SP, BR, BR)), (108, 168, (BR, NW, SP)), (100, 148, (RD, RD, SP)), (118, 148, (SP, RD, BR)), (100, 108, (NW, SP, RD)), (116, 108, (RD, RD, RD, RD)), (38, 126, (BR, RH, SP)), (18, 102, (RH, RH, RH)), (58, 74, (SP, RH, BR)), (18, 74, (SP, SP, RH)), (76, 100, (BR, BR, SP)), (140, 142, (RH, SP, BR)), (108, 80, (NW, NW, SP, SP)), (80, 60, (NW, SP, BR)), (138, 60, (NW, BR, SP)), (142, 96, (RD, RD, NW))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {STORE: dict(shade={"layer": "shade_cave_vignette", "strength": .14}, weather=[{"layer": "atm_golden_motes", "strength": .20, "floor": .08, "tile": 15, "speed": (2, -4)}]), RUNS: dict(shade={"layer": "shade_cave_vignette", "strength": .18}), CELLAR: dict(shade={"layer": "shade_cave_vignette", "strength": .14})}
_SLUG = {STORE: "longstore", RUNS: "downruns", CELLAR: "lampcellar"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="sotviken_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("sotviken_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
