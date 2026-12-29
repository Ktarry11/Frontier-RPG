"""
Hand-built: Sunnavang's dungeon and its two caves (docs/sunnavang_brief.md, 27 Dec 2026).

THE TITHE BARN (210x196), level 60 ...... a barn, and you're about as big as a mouse, so you go the way that a mouse goes: in by the cat-door and along by the wall
    The Cat-Door   1 Long-Tail and Company, under the boards   2 The Weevil, behind the sacks   3 The Hay Devil, up in the loft   4 The Flail, on the threshing floor   5 The Old Woman, in the last bay   By the Stove (heroic only)
THE MOLE RUN (132x128), level 60 ........ a spiral, patted smooth, and there's a library at the bottom
THE TURNIP CELLAR (112x118), level 60 ... steps, and shelves, and barrels, and one of them's got its lid off

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_sunnavang_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import math

import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, petals, poly, rect, room
from tools.deep_layouts import relay

BARN, MOLE, CELLAR = "The Tithe Barn", "The Mole Run", "The Turnip Cellar"
FLOORS = (BARN, MOLE, CELLAR)
ABOVE = "Sunnavang"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {BARN: (210, 196), MOLE: (132, 128), CELLAR: (112, 118)}
DOOR = {BARN: (30, 195), MOLE: (66, 127), CELLAR: (56, 117)}
START = {BARN: (30, 187), MOLE: (66, 119), CELLAR: (56, 109)}
OUTSIDE = {BARN: (150, 34), MOLE: (22, 200), CELLAR: (252, 24)}
DESC = {
    BARN: "There's a curtain of old sacking, and you push it to one side with both hands. It's dark, and it's warm, and it smells of bread before it's bread. There's a floorboard in front of you as wide as a road. A long way up there are bars of light with dust going through them, like fish. Something's going up and down in the middle of it all. *Whump.* It waits. *Whump.*",
    MOLE: "The earth's been patted flat by somebody with good hands. It goes round, and it goes down, and it goes round. There's a shelf at about the height of your knee, with a row of stones on it, and every one's a different sort of smooth. It's completely black at the bottom. Somebody down there clears his throat.",
    CELLAR: "It's cold, and there's a red light coming up the stairs. There are shelves as high as houses, with jars along them, and every one's got a little glow to it. They're all ticking, very slowly, and not one of them's out of time. Something at the bottom says, \"Is that *stairs?*\"",
}
TH = "thunvald/th_"
_bare = dict(edge=[], bits=[])
_SACKS = [("vot_crate_stack", 6), ("th_barley_sheaf", 9), ("dh_barrels", 5), ("th_barrel_and_mug", 8)]
_HAY = [("cs_haystack", 11), ("th_barley_sheaf", 9), ("cs_hay_cart", 7)]
_EARTH = [("asp_grass_tussock", 3), ("cs_salvaged_blocks", 4)]
_STORE = [("dh_barrels", 6), ("th_barrel_and_mug", 8), ("vot_crate_stack", 6), ("th_red_jars", 7)]


def _box(cx, cy, a, b, turn=0.0):
    def f(x, y):
        u, v = x - cx, y - cy
        u, v = u * np.cos(turn) + v * np.sin(turn), -u * np.sin(turn) + v * np.cos(turn)
        p = ((np.abs(u) / a) ** 12 + (np.abs(v) / b) ** 12) ** (1 / 12)
        return (1 - p) * min(a, b) * .6
    return f


def _swirl(cx, cy, r, arms, wide=.30, flat=.72):
    """Something that's been going round and round on it."""
    def f(x, y):
        u, v = x - cx, (y - cy) / flat
        d = np.sqrt(u * u + v * v)
        a = np.arctan2(v, u)
        s = np.cos(arms * (a - 2.6 * np.log(np.maximum(d, 1.2) / 2.0)))
        return np.where((d < r) & (d > 1.6), (s - (1 - 2 * wide)) * 1.2, -1.0)
    return f


PLANS = {}
PLANS[BARN] = dict(
    seed=6301,
    rooms={"The Cat-Door": room(poly((14, 168), (46, 168), (50, 180), (42, 190), (18, 190), (10, 180)), "board", edge=_SACKS), "Under the Boards": room(poly((10, 118), (48, 114), (54, 128), (48, 148), (14, 150), (8, 134)), "dirt", edge=_SACKS), "The Good Sacks": room(poly((12, 60), (44, 56), (54, 70), (50, 92), (20, 96), (8, 80)), "sack", edge=_SACKS), "The Loft": room(poly((18, 14), (78, 10), (90, 22), (82, 40), (34, 42), (14, 32)), "hay", edge=_HAY),
           "The Threshing Floor": room(rect(82, 74, 146, 122, 8), "board", edge=_HAY), "The Winnowing Door": room(poly((84, 146), (140, 146), (146, 160), (136, 174), (88, 174), (78, 160)), "slab", edge=_SACKS), "The Last Bay": room(poly((160, 68), (188, 60), (202, 80), (202, 114), (188, 134), (160, 126), (152, 98)), "hay", edge=_HAY), "By the Stove": room(poly((152, 16), (190, 14), (200, 28), (192, 44), (154, 44), (144, 30)), "slab", edge=_SACKS)},
    links=[([(30, 184), (30, 194)], 11, "board"), ([(30, 174), (30, 144)], 11, "board"), ([(26, 122), (28, 90)], 10, "dirt"), ([(38, 64), (36, 48), (44, 34)], 10, "sack"), ([(76, 32), (96, 48), (108, 80)], 12, "board"), ([(44, 178), (66, 170), (86, 162)], 11, "board"), ([(112, 150), (114, 116)], 13, "board"), ([(140, 98), (160, 98)], 13, "board"), ([(178, 68), (176, 40)], 10, "slab")],
    pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7),
    floors={"board": (TH + "tarred_planks", 1.36), "dirt": (TH + "rutted_path", .92), "sack": (TH + "carved_sand", .92), "hay": (TH + "stubble", 1.12), "slab": (TH + "studded_slabs", 1.02), "gold": (TH + "gold_grass", 1.22), "red": (TH + "red_clay", 1.0), "ash": (TH + "ember_ash", .9), "dark": (TH + "tarred_planks", .72), "grain": (TH + "cracked_clay", 1.22), "quilt": ("caelora/ground/cs_patchwork_rugs", 1.0)}, walls={"wall": (TH + "log_wall", .86)},
    floor_shapes={**{f"crack{i}": ("dark", _box(30, 121 + i * 7.5, 24, .7)) for i in range(4)}, **heaps("spill", [("grain", 24, 76, 11), ("grain", 40, 84, 6), ("grain", 26, 176, 4), ("grain", 130, 168, 7)], 11), "devil": ("dark", _swirl(50, 26, 24, 3, .34, .52)), **contours("thresh", [(114, 98, 21, 14)], [("gold", 1.18), ("board", .98), ("gold", .70), ("board", .46), ("gold", .22)], .035, 4),
                  "sill": ("dark", _box(112, 160, 25, 8.4)), "sill_in": ("slab", _box(112, 160, 23.4, 7)), "wind": ("grain", _swirl(112, 160, 9, 2, .3, .7)), **petals("last", 180, 98, 17, 15, [("red", 1.0), ("ash", .78), ("red", .56), ("gold", .26)], 9, .14), "rug": ("quilt", _box(172, 29, 15, 8.5)), "rug_h": ("red", lambda x, y: np.minimum(_box(172, 29, 16.4, 9.8)(x, y), -_box(172, 29, 15, 8.5)(x, y)))},
    glows=[("hay", (255, 204, 120), 5.0, .08)],
    bosses=[(30, 132, "Long-Tail and Company"), (30, 76, "The Weevil in the Good Sack"), (52, 26, "The Hay Devil in the Loft"), (114, 98, "The Flail That Nobody's Holding"), (180, 98, "The Old Woman of the Last Sheaf"), (172, 29, "Mistress Soot, Who Sleeps on the Sacks")], final="The Old Woman of the Last Sheaf",
    dressing=[("th_barrel_and_mug", 18, 174, 8, "core"), ("th_beehive", 92, 80, 7, "core"), ("th_crystal_torch", 88, 116, 7, "core"), ("th_crystal_torch", 140, 80, 7, "core"), ("th_giant_cart", 136, 150, 10, "core"), ("th_red_jars", 194, 74, 8, "core"), ("th_fire_pit", 154, 24, 7, "core"), ("th_feast_table", 188, 38, 7, "core"), ("th_barley_sheaf", 164, 76, 10, "core"), ("th_barley_sheaf", 196, 116, 10, "core")], bits=[], chests=[(46, 144), (14, 66), (134, 168)],
)
_TURN = [(66 + (50 - t * 5.6) * math.cos(1.35 + t * 1.02), 60 + (46 - t * 5.3) * math.sin(1.35 + t * 1.02)) for t in np.arange(0, 6.3, .45)]
PLANS[MOLE] = dict(
    seed=6302,
    rooms={"The Front Mat": room(lobes((66, 114, 13, 8)), "earth", edge=_EARTH), "The Library": room(lobes((66, 58, 17, 13), (60, 62, 10, 8)), "smooth", edge=_EARTH), "The Larder": room(lobes((17, 24, 11, 9)), "earth", edge=_EARTH), "The Guest Room": room(lobes((116, 100, 10, 9)), "earth", edge=_EARTH)},
    links=[([(66, 116), (66, 126)], 11, "earth"), ([(66, 114), *_TURN, (68, 58)], 9, "earth"), ([(20, 28), (30, 34)], 8, "earth"), ([(112, 96), (98, 80), (88, 64)], 8, "earth")],
    pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7), floors={"earth": (TH + "plowed", 1.12), "smooth": (TH + "rutted_path", 1.10), "stone": (TH + "river_stones", 1.05), "velvet": (TH + "peat_bog", .82), "worm": (TH + "red_clay", .9)}, walls={"wall": (TH + "plowed", .52)},
    floor_shapes={**contours("shelf", [(66, 58, 14, 10)], [("stone", 1.18), ("smooth", .98), ("velvet", .60), ("smooth", .30)], .04, 6), **petals("mat", 66, 114, 7, 4, [("worm", 1.0), ("stone", .6)], 8, .05), **heaps("tip", [("stone", 17, 24, 6), ("worm", 116, 100, 5)], 7)},
    glows=[("smooth", (150, 130, 255), 5.0, .10)], bosses=[(66, 57, "The Gentleman in the Velvet Coat")], final="The Gentleman in the Velvet Coat", fixed_spawns=False, dressing=[("th_crystal_torch", 54, 112, 5, "core"), ("th_worn_statue", 80, 50, 6, "core")], bits=[], chests=[(14, 22), (120, 102)],
)
PLANS[CELLAR] = dict(
    seed=6303,
    rooms={"The Top of the Stairs": room(rect(44, 94, 68, 112, 4), "slab", edge=_STORE), "The Long Shelves": room(rect(16, 58, 96, 80, 3), "slab", edge=_STORE), "The Turnip Bin": room(poly((20, 14), (62, 10), (92, 16), (98, 32), (86, 46), (32, 46), (14, 34)), "earth", edge=_STORE)},
    links=[([(56, 104), (56, 116)], 11, "slab"), ([(56, 98), (56, 72)], 11, "step"), ([(26, 62), (32, 38)], 10, "slab"), ([(86, 62), (80, 38)], 10, "slab")],
    pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7), floors={"slab": (TH + "studded_slabs", .92), "step": (TH + "block_wall", 1.10), "earth": (TH + "plowed", 1.05), "red": (TH + "red_clay", 1.10), "pale": (TH + "marble_sand", .95), "leaf": (TH + "clover", 1.1), "vein": (TH + "veined_stone", 1.0)}, walls={"wall": (TH + "block_wall", .58)},
    floor_shapes={**{f"step{i}": ("vein", _box(56, 78 + i * 4, 5.2, .55)) for i in range(5)}, **{f"rack{i}": ("step", _box(24 + i * 16, 69, 1.4, 8.5)) for i in range(5)}, "drip": ("red", lambda x, y: 1.5 + .5 * np.sin(y * .7) - np.abs(x - 72 + (y - 60) * .55 + 2 * np.sin(y * .23)) - np.where((y < 74) & (y > 30), 0, 9)), **contours("bin", [(56, 29, 14, 9)], [("red", 1.25), ("earth", 1.05), ("leaf", .72), ("pale", .44)], .10, 9)},
    glows=[("slab", (255, 90, 60), 3.0, .05)], bosses=[(56, 28, "The Turnip That Got Up")], final="The Turnip That Got Up", fixed_spawns=False, dressing=[("th_red_jars", 32, 62, 9, "core"), ("th_red_jars", 48, 62, 9, "core"), ("th_red_jars", 64, 62, 9, "core"), ("th_red_jars", 80, 62, 9, "core"), ("th_barrel_and_mug", 74, 22, 9, "core")], bits=[], chests=[(20, 76), (92, 76)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
RA, WE, CH, RE = "Barn Rat", "Sack-Weevil", "Handful of Chaff", "Red Handful"
TRASH = {BARN: [(34, 178, (RA, RA, RA)), (30, 160, (RA, RA, RA, RA)), (18, 122, (RA, RA, WE)), (44, 120, (RA, WE, RA)), (28, 104, (WE, WE, RA)), (44, 90, (WE, WE, WE)), (18, 64, (WE, RA, WE, RA)), (38, 52, (CH, WE, CH)), (28, 24, (CH, CH, CH)), (76, 22, (CH, CH, RA, CH)), (94, 46, (CH, RA, CH, WE)), (66, 170, (RA, WE, RA, RA)), (96, 166, (WE, CH, RA, WE)), (128, 152, (CH, CH, WE, RA)),
                (112, 134, (RE, CH, RE)), (92, 86, (RE, WE, CH)), (138, 112, (RE, RE, CH)), (150, 98, (RE, RE, RE)), (166, 84, (RE, RE, CH, RE)), (166, 114, (RE, CH, RE, RE)), (178, 54, (RA, RA, RA, RA, RA))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {BARN: dict(shade={"layer": "shade_cave_vignette", "strength": .12}, weather=[{"layer": "atm_golden_motes", "strength": .24, "floor": .10, "tile": 14, "speed": (1, 1)}]), MOLE: dict(shade={"layer": "shade_cave_vignette", "strength": .18}), CELLAR: dict(shade={"layer": "shade_cave_vignette", "strength": .16})}
_SLUG = {BARN: "barn", MOLE: "mole", CELLAR: "turnip"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="sunnavang_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("sunnavang_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
