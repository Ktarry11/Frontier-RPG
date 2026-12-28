"""
Hand-built: Vidmark's dungeon and its two caves (docs/vidmark_brief.md, 27 Dec 2026).

THE HOLLOW REEVE (172x250), level 60 ..... a man, a mile high, and you're inside. You go in at the boot and you come out at the eye
    The Left Boot  1 Grimulf    The Knee  2 The Draft    The Belt  3 Keeper Aldis    The Chest  4 The Heart    Behind the Mouth  5 What He'd Rather You Didn't Know    The Left Eye (heroic only)
UNDER HER APRON (116x108), level 60 ...... four hundred and six hooks, and one bed
THE SHORT ONE'S QUARRY (116x112), 60 ..... cut down in squares, and stopped in the middle of one

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_vidmark_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, petals, poly, rect, room
from tools.deep_layouts import relay

REEVE, APRON, SHORT = "The Hollow Reeve", "Under Her Apron", "The Short One's Quarry"
FLOORS = (REEVE, APRON, SHORT)
ABOVE = "Vidmark"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {REEVE: (172, 250), APRON: (116, 108), SHORT: (116, 112)}
DOOR = {REEVE: (52, 249), APRON: (58, 107), SHORT: (58, 111)}
START = {REEVE: (52, 241), APRON: (58, 99), SHORT: (58, 103)}
OUTSIDE = {REEVE: (52, 86), APRON: (206, 64), SHORT: (196, 190)}
DESC = {
    REEVE: "It's as big as a cathedral, and it's a boot. There's a stair going up the inside of the shin, and it goes up until it's as thin as a thread. All the way up the walls he's doing things. He's killing a bear, and he's building a bridge, and he's lifting a horse. You can hear brushes, hundreds of them, a long way over your head, all going round and round.",
    APRON: "It's warm, and it smells of bread. There's a row of hooks at the height of your chest, and then there's a row that's lower down, and then lower. Every one's got a name over it, done in burnt wood. There's a light at the end, and there's somebody snoring, and it makes the hooks rattle.",
    SHORT: "It goes down in steps, and every step's as square as a box. There's a scaffold, and a ladder, and a coat on a nail. Somewhere at the bottom somebody's working. It goes tap, and tap, and tap. You wait for the next one.",
}
TH = "thunvald/th_"
_bare = dict(edge=[], bits=[])
_DEEDS = [("th_ancestor", 8), ("th_worn_statue", 7), ("th_shield_rack", 6)]
_WORKS = [("th_tarred_logs", 5), ("cs_salvaged_blocks", 4), ("vot_crate_stack", 5), ("sn_scaffold", 7)]
_HOME = [("dh_barrels", 4), ("th_barrel_and_mug", 6), ("vot_crate_stack", 5), ("th_beehive", 5)]


def _box(cx, cy, a, b, turn=0.0, r=.12):
    """A square cut, with its corners just taken off."""
    def f(x, y):
        u, v = x - cx, y - cy
        u, v = u * np.cos(turn) + v * np.sin(turn), -u * np.sin(turn) + v * np.cos(turn)
        p = ((np.abs(u) / a) ** 12 + (np.abs(v) / b) ** 12) ** (1 / 12)
        return (1 - p) * min(a, b) * .6
    return f


def _bars(cx, cy, half, reach, step, sag):
    """His ribs, from the breastbone round to the sides."""
    def f(x, y):
        u = np.abs(x - cx) / half
        d = (y - cy) - sag * u * u
        k = np.abs((d % step) - step / 2)
        return np.where((np.abs(d) < reach) & (u < 1.05) & (u > .24), 1.0 - k, -1.0)
    return f


PLANS = {}
PLANS[REEVE] = dict(
    seed=6201,
    rooms={"The Left Boot": room(poly((30, 212), (44, 204), (64, 204), (72, 214), (72, 232), (58, 240), (36, 238), (24, 228)), "boot", edge=_WORKS), "The Right Boot": room(poly((118, 196), (136, 192), (152, 200), (156, 212), (146, 222), (126, 224), (114, 216), (112, 204)), "boot", edge=_WORKS),
           "The Knee": room(lobes((56, 178, 16, 11)), "stone", edge=_WORKS), "The Other Knee": room(lobes((122, 172, 14, 10)), "stone", edge=_WORKS), "The Belt": room(rect(44, 138, 128, 160, 4), "slab", edge=_DEEDS), "The Chest": room(poly((34, 78), (60, 70), (112, 70), (138, 78), (132, 104), (122, 130), (50, 130), (40, 104)), "pale", edge=_DEEDS),
           "His Open Hand": room(lobes((17, 130, 13, 10)), "stone", edge=_DEEDS), "The Hand on the Staff": room(lobes((154, 62, 12, 9)), "stone", edge=_DEEDS), "Behind the Mouth": room(poly((62, 22), (74, 12), (98, 12), (110, 22), (112, 42), (100, 56), (72, 56), (60, 42)), "marble", edge=_DEEDS),
           "_mouth": room(lobes((86, 17, 14, 4)), "sky", **_bare), "The Left Eye": room(lobes((144, 30, 18, 12)), "marble", edge=[("th_runestone", 6), ("ab_ship_ribs", 6)])},
    links=[([(52, 232), (52, 248)], 12, "boot"), ([(68, 224), (96, 222), (118, 210)], 9, "boot"), ([(54, 210), (56, 182)], 12, "stone"), ([(130, 202), (122, 176)], 12, "stone"), ([(58, 172), (64, 152)], 12, "stone"), ([(120, 168), (108, 152)], 12, "stone"), ([(86, 144), (86, 122)], 13, "slab"), ([(42, 88), (26, 104), (18, 124)], 10, "stone"), ([(130, 92), (146, 84), (154, 68)], 10, "stone"),
           ([(86, 78), (86, 50)], 13, "marble"), ([(106, 34), (132, 32)], 9, "marble")],
    pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7), solid_floors=("sky",),
    floors={"boot": (TH + "tarred_planks", .98), "stone": (TH + "block_wall", .96), "slab": (TH + "studded_slabs", 1.02), "pale": (TH + "marble_sand", .88), "marble": (TH + "marble_sand", 1.0), "sky": (TH + "open_sky", 1.2), "rib": (TH + "block_wall", 1.28), "iron": (TH + "iron_plates", 1.05), "red": (TH + "red_clay", 1.05), "ember": (TH + "ember_ash", 1.0), "vein": (TH + "veined_stone", 1.0), "gold": (TH + "cracked_clay", 1.2), "lace": (TH + "scree", 1.1)}, walls={"wall": (TH + "block_wall", .56)},
    floor_shapes={**contours("knee", [(56, 178, 10, 7)], [("rib", 1.10), ("stone", .92), ("rib", .50), ("stone", .34)], .03, 2), **heaps("fallen", [("lace", 126, 170, 7), ("lace", 146, 206, 6), ("lace", 118, 208, 4), ("lace", 40, 82, 5)], 5),
                  "strap": ("iron", _box(86, 149, 41, 6.4)), "strap_hi": ("gold", _box(86, 143.4, 40, .5)), "strap_lo": ("gold", _box(86, 154.6, 40, .5)), **petals("boss", 86, 149, 11, 7.4, [("gold", 1.0), ("iron", .88), ("rib", .55), ("iron", .40)], 12, .05),
                  "ribs": ("rib", _bars(86, 100, 46, 27, 9.0, -11)), "bone": ("rib", _box(86, 100, 3.4, 30)), **contours("heart", [(87, 102, 12, 8), (82, 109, 8, 6)], [("vein", 1.42), ("red", 1.12), ("ember", .80), ("red", .52)], .06, 5),
                  "aisle": ("slab", _box(86, 40, 5.5, 17)), "hall": ("slab", _box(86, 37, 19, 7)), "hall_in": ("marble", _box(86, 37, 16.5, 4.8)), "staff": ("boot", _box(154, 62, 3.4, 10)),
                  **contours("nest", [(144, 30, 9, 6)], [("lace", 1.4), ("gold", 1.1), ("sky", .55)], .10, 8)},
    glows=[("sky", (170, 214, 255), 8.0, .32), ("pale", (255, 214, 180), 5.0, .06)],
    bosses=[(48, 222, "Grimulf, Who Minds the Boot"), (56, 178, "The Draft in His Knee"), (86, 149, "Keeper Aldis of the Polish"), (86, 104, "The Heart They Gave Him"), (86, 40, "What He'd Rather You Didn't Know"), (144, 30, "What's Nesting in His Eye")], final="What He'd Rather You Didn't Know",
    dressing=[("cs_washing_line", 62, 212, 5, "core"), ("dh_barrels", 34, 226, 3, "core"), ("dh_barrels", 134, 214, 3, "core"), ("sn_scaffold", 52, 120, 8, "core"), ("sn_scaffold", 122, 118, 8, "core"), ("th_crystal_torch", 70, 142, 6, "core"), ("th_crystal_torch", 102, 142, 6, "core"), ("th_crystal_torch", 64, 80, 6, "core"), ("th_crystal_torch", 108, 80, 6, "core"), ("th_crystal_torch", 52, 98, 6, "core"), ("th_crystal_torch", 122, 98, 6, "core")], bits=[], chests=[(12, 126), (160, 58), (148, 212)],
)
PLANS[APRON] = dict(
    seed=6202,
    rooms={"The Low Hooks": room(poly((44, 82), (72, 82), (78, 92), (70, 102), (46, 102), (38, 92)), "wood", edge=_HOME), "The Kitchen": room(rect(12, 52, 44, 78, 4), "slab", edge=_HOME), "The Pantry": room(rect(78, 56, 104, 78, 4), "wood", edge=_HOME), "The Big Bed": room(rect(28, 10, 92, 44, 6), "wood", edge=_HOME), "_quilt": room(rect(38, 15, 82, 39, 3), "quilt", **_bare)},
    links=[([(58, 96), (58, 106)], 11, "wood"), ([(46, 88), (32, 72)], 10, "wood"), ([(70, 88), (88, 74)], 10, "wood"), ([(28, 56), (42, 38)], 10, "wood"), ([(92, 60), (80, 38)], 10, "wood")],
    pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7), floors={"wood": (TH + "tarred_planks", 1.34), "slab": (TH + "studded_slabs", 1.02), "quilt": ("caelora/ground/cs_patchwork_rugs", 1.0), "rug": (TH + "red_clay", 1.0), "gold": (TH + "gold_grass", 1.2)}, walls={"wall": (TH + "log_wall", .82)},
    floor_shapes={**petals("mat", 58, 92, 12, 6.6, [("rug", 1.0), ("gold", .82), ("rug", .62), ("gold", .34)], 10, .05), "hem": ("rug", _box(60, 27, 23.4, 13.4)), "hem2": ("gold", _box(60, 27, 22.6, 12.6)), "sheet": ("quilt", _box(60, 27, 21.6, 11.6)), **petals("rag", 28, 65, 9, 6, [("rug", 1.0), ("gold", .7), ("rug", .4)], 8, .08)},
    glows=[("quilt", (255, 200, 130), 6.0, .16), ("wood", (255, 180, 110), 4.0, .06)], bosses=[(60, 26, "The Bear That She Let In")], final="The Bear That She Let In", fixed_spawns=False, dressing=[("th_fire_pit", 28, 60, 6, "core"), ("th_feast_table", 22, 72, 6, "core"), ("th_crystal_torch", 34, 36, 6, "core"), ("th_crystal_torch", 86, 36, 6, "core")], bits=[], chests=[(98, 62), (16, 70)],
)
PLANS[SHORT] = dict(
    seed=6203,
    rooms={"The Top Step": room(rect(42, 84, 74, 106, 3), "scree", edge=_WORKS), "The Pit": room(rect(16, 14, 100, 74, 3), "stone", edge=_WORKS), "The Mason's Hut": room(rect(84, 82, 106, 102, 3), "wood", edge=_WORKS)},
    links=[([(58, 98), (58, 110)], 11, "scree"), ([(58, 90), (58, 68)], 13, "scree"), ([(70, 94), (88, 94)], 8, "scree")],
    pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7), floors={"scree": (TH + "scree", 1.06), "stone": (TH + "block_wall", 1.02), "pale": (TH + "marble_sand", .96), "wood": (TH + "tarred_planks", 1.2), "dark": (TH + "block_wall", .72), "chip": (TH + "carved_sand", 1.0)}, walls={"wall": (TH + "scree", .60)},
    floor_shapes={**{f"step{i}": (f, _box(58 + i * 1.2, 43 - i * .5, 39 - i * 5.2, 27 - i * 4.0)) for i, f in enumerate(("scree", "stone", "pale", "dark", "stone"))}, "block": ("chip", _box(63, 41, 9, 6.5)), "half": ("pale", lambda x, y: np.minimum(_box(63, 41, 8, 5.6)(x, y), (x - 62.4 + .6 * np.sin(y * 2.1)))), **heaps("spoil", [("chip", 26, 64, 5), ("pale", 90, 24, 5), ("chip", 92, 62, 4)], 3)},
    glows=[("scree", (255, 236, 200), 4.0, .06)], bosses=[(60, 38, "The Stroke He Didn't Strike")], final="The Stroke He Didn't Strike", fixed_spawns=False, dressing=[("sn_scaffold", 34, 30, 9, "core"), ("sn_scaffold", 84, 46, 9, "core"), ("th_stone_face", 42, 60, 8, "core"), ("cs_cutters_rack", 48, 90, 4, "core"), ("th_crystal_torch", 70, 88, 6, "core")], bits=[], chests=[(98, 90), (22, 20)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
WA, PO, DR, DE = "Boot-Warden", "Polisher on the Ladders", "Draft on the Stair", "Carved Deed"
TRASH = {REEVE: [(62, 232, (WA, PO, WA)), (86, 222, (WA, WA, PO)), (132, 212, (WA, PO, WA, PO)), (56, 196, (DR, PO, DR)), (126, 190, (DR, DR, PO, DR)), (122, 172, (WA, DR, WA, DR)), (52, 148, (PO, WA, PO, WA)), (118, 148, (PO, PO, DR, WA)), (86, 132, (DE, PO, DE)), (56, 112, (DE, DE, PO, DE)), (118, 112, (DE, DR, DE, PO)), (60, 86, (PO, DE, PO, PO)), (112, 86, (DE, DE, DE, DR)),
                 (17, 128, (DE, PO, DE, PO)), (154, 62, (DE, DE, DR, DE)), (86, 66, (DE, DR, PO, DE)), (132, 36, (DR, DR, DR, DR))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {REEVE: dict(shade={"layer": "shade_cave_vignette", "strength": .14}, weather=[{"layer": "atm_golden_motes", "strength": .14, "floor": .06, "tile": 16, "speed": (0, -2)}]), APRON: dict(shade={"layer": "shade_cave_vignette", "strength": .10}), SHORT: dict(shade={"layer": "shade_cave_vignette", "strength": .08}, weather=[{"layer": "shade_dust_haze", "strength": .10, "floor": .04, "tile": 20, "speed": (1, 0)}])}
_SLUG = {REEVE: "reeve", APRON: "apron", SHORT: "short"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="vidmark_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("vidmark_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
