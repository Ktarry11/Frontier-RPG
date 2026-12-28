"""
Hand-built: Kvernfoss's dungeon and its two caves (docs/kvernfoss_brief.md, 27 Dec 2026).

THE NINTH MILL (204x220), level 60 ....... the works of it, from the water up to the stones. The dust's in the air, and nobody's stopped it for five weeks
    The Tail-Water   1 The eel in the wheel-pit   2 The great spur wheel, and you go in between the teeth   3 The damsel, who shakes the grain down
    4 The dust, up in the bolting loft   5 The Runner, on the stone floor   The Attic (heroic only), where the little old quern is
BEHIND THE LAST FALL (124x112), level 60 .. it's dry, and it's quiet, and everything that nobody's ever heard has gone in there
THE OLD RACE (150x96), level 60 .......... a mill stream with no stream in it, and there are otters

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_kvernfoss_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, petals, poly, rect, room
from tools.deep_layouts import relay

MILL, BEHIND, RACE = "The Ninth Mill", "Behind the Last Fall", "The Old Race"
FLOORS = (MILL, BEHIND, RACE)
ABOVE = "Kvernfoss"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {MILL: (204, 220), BEHIND: (124, 112), RACE: (150, 96)}
DOOR = {MILL: (102, 219), BEHIND: (62, 111), RACE: (18, 95)}
START = {MILL: (102, 211), BEHIND: (62, 103), RACE: (18, 87)}
OUTSIDE = {MILL: (218, 222), BEHIND: (160, 250), RACE: (14, 118)}
DESC = {
    MILL: "It's worse inside. It's in the floor, and it's in the ladder when you put your hand on it, and it's in your back teeth. Everything's turning. There's a wheel over your head as big as a town square, and its teeth go by, one at a time, and each of them's an oak tree. It's all white with dust. There's a hat on a peg, and there's a cup of tea on the sill, and it's got five weeks of flour in it.",
    BEHIND: "You go in under the water, and you come out on the other side of it, and it stops. You think that you've gone deaf. You say \"Hello?\" and it's so loud that you jump. It's dry. There's a lamp, and there's a bed made out of a coat, and there's a very big man sitting up in it with his leg tied to an oar. He's looking at you as if you were the sun coming up.",
    RACE: "There used to be a river in here. They dug it to feed a tenth mill, and it's as straight as a street, and as wide, and there's nothing in it but gravel. It smells of fish. There's a slide in the mud, and it's been used a good deal. Somebody up ahead whistles, and somebody else whistles back.",
}
TH = "thunvald/th_"
_SACKS = [("vot_crate_stack", 6), ("dh_barrels", 5), ("th_barrel_and_mug", 7), ("th_barley_sheaf", 8)]
_WORKS = [("sk_giant_gear", 10), ("th_tarred_logs", 6), ("sk_giant_gear", 8), ("sn_scaffold", 9)]
_WET = [("asp_ferns", 3), ("cs_salvaged_blocks", 5), ("asp_ferns", 4)]


def _box(cx, cy, a, b, turn=0.0):
    def f(x, y):
        u, v = x - cx, y - cy
        u, v = u * np.cos(turn) + v * np.sin(turn), -u * np.sin(turn) + v * np.cos(turn)
        p = ((np.abs(u) / a) ** 12 + (np.abs(v) / b) ** 12) ** (1 / 12)
        return (1 - p) * min(a, b) * .6
    return f


def _cog(cx, cy, r, teeth, deep=2.2, hole=0.0, flat=.86, turn=0.0):
    """A wheel with teeth on it, lying flat."""
    def f(x, y):
        u, v = x - cx, (y - cy) / flat
        d, a = np.sqrt(u * u + v * v), np.arctan2(v, u) + turn
        edge = r + deep * np.clip(np.cos(a * teeth) * 2.4, -1, 1) - d
        return np.minimum(edge, d - hole) if hole else edge
    return f


def _spokes(cx, cy, r, n, wide=1.1, inner=2.0, flat=.86, turn=0.0):
    def f(x, y):
        u, v = x - cx, (y - cy) / flat
        d, a = np.sqrt(u * u + v * v), np.arctan2(v, u) + turn
        near = np.abs(np.sin(a * n / 2)) * d * 2 / n
        return np.where((d < r) & (d > inner), wide - near, -1.0)
    return f


def _furrows(cx, cy, r, n=9, flat=.80):
    """What a millstone's cut with: nine harps of straight grooves, and all of them lean the same way."""
    def f(x, y):
        u, v = x - cx, (y - cy) / flat
        d, a = np.sqrt(u * u + v * v), np.arctan2(v, u)
        w = 2 * np.pi / n
        k = (np.mod(a, w) - w * .5)
        s = d * np.sin(k + .5)
        return np.where((d < r) & (d > r * .22), .34 - np.abs(np.mod(s, 2.3) - 1.15) * .62, -1.0)
    return f


PLANS = {}
PLANS[MILL] = dict(
    seed=6501,
    rooms={"The Tail-Water": room(poly((82, 194), (122, 194), (128, 204), (120, 214), (84, 214), (76, 204)), "slab", edge=_WET), "The Wheel-Pit": room(poly((22, 150), (62, 146), (74, 160), (70, 184), (52, 194), (24, 190), (12, 172)), "stone", edge=_WET), "The Pit Floor": room(rect(126, 142, 190, 188, 7), "plank", edge=_WORKS), "The Great Spur": room(lobes((102, 112, 30, 25)), "plank", edge=_WORKS),
           "The Hopper Room": room(poly((14, 84), (48, 80), (58, 94), (54, 116), (22, 120), (10, 104)), "grain", edge=_SACKS), "The Bolting Loft": room(poly((16, 26), (66, 20), (76, 34), (70, 54), (24, 58), (10, 42)), "flour", edge=_SACKS), "The Stone Floor": room(poly((106, 20), (166, 18), (180, 34), (178, 60), (160, 72), (110, 70), (96, 54), (94, 34)), "plank", edge=_SACKS), "The Attic": room(poly((158, 92), (188, 88), (196, 104), (188, 122), (162, 122), (152, 108)), "plank", edge=_SACKS)},
    links=[([(102, 210), (102, 219)], 12, "slab"), ([(84, 202), (66, 184)], 11, "slab"), ([(118, 200), (142, 184)], 11, "plank"), ([(64, 162), (82, 128)], 11, "stone"), ([(136, 152), (120, 128)], 12, "plank"), ([(78, 104), (52, 100)], 11, "plank"), ([(34, 84), (38, 54)], 11, "grain"), ([(70, 40), (100, 42)], 12, "flour"), ([(116, 92), (126, 68)], 11, "plank"), ([(166, 66), (174, 94)], 10, "plank")],
    pools=[(34, 176, 13, 9, 0)], water=(TH + "falling_water", .80, TH + "river_stones", .7),
    floors={"slab": (TH + "block_wall", .98), "stone": (TH + "river_stones", .98), "plank": (TH + "tarred_planks", 1.46), "grain": (TH + "cracked_clay", 1.16), "flour": (TH + "marble_sand", 1.20), "gold": (TH + "gold_grass", 1.20), "iron": (TH + "iron_plates", 1.30), "wheel": (TH + "log_wall", 1.35), "dark": (TH + "tarred_planks", .66), "rock": (TH + "scree", 1.25), "groove": (TH + "basalt", 1.0), "red": (TH + "red_clay", 1.12), "salt": ("bone_country/ground/bn_salt", 1.0)}, walls={"wall": (TH + "log_wall", .78)},
    floor_shapes={"spur": ("wheel", _cog(102, 112, 21, 26, 1.8, 13.5)), "arms": ("wheel", _spokes(102, 112, 15, 8, 1.3, 3)), "hub": ("iron", _cog(102, 112, 5, 8, .5)), "pit_a": ("wheel", _cog(148, 162, 10, 14, 1.4, 5.5, .86, .1)), "pit_b": ("iron", _cog(168.5, 168, 7, 10, 1.3, 2.6, .86, .3)), "pit_c": ("wheel", _cog(170, 152, 5.5, 8, 1.2, 2)),
                  **heaps("chute", [("gold", 32, 98, 14), ("flour", 28, 40, 9), ("flour", 56, 34, 8), ("flour", 164, 30, 5), ("salt", 172, 106, 13)], 21), **{f"sieve{i}": ("dark", _box(43, 27 + i * 6.2, 24, .6)) for i in range(5)}, "bed": ("rock", _cog(136, 45, 21, 1, 0, 0, .80)), "cut": ("groove", _furrows(136, 45, 20)), "eye": ("red", _cog(136, 45, 4.4, 1, 0, 0, .80)), "spill": ("red", lambda x, y: np.minimum(2.2 + .9 * np.sin(x * .5) - np.abs(y - 45 - 3 * np.sin(x * .16)), np.minimum(x - 154, 176 - x)))},
    glows=[("flour", (255, 236, 200), 5.0, .10)],
    bosses=[(48, 164, "The Eel in the Wheel-Pit"), (102, 112, "The Great Spur Wheel, Off Its Shaft"), (32, 100, "The Damsel, Who Never Stops Talking"), (44, 40, "The Dust, Waiting for a Candle"), (136, 45, "The Runner"), (174, 106, "Nobody Said When")], final="The Runner",
    dressing=[("sk_giant_gear", 134, 176, 13, "core"), ("sk_giant_gear", 184, 178, 11, "core"), ("th_giant_cart", 90, 200, 9, "core"), ("th_crystal_torch", 84, 92, 7, "core"), ("th_crystal_torch", 124, 94, 7, "core"), ("th_barrel_and_mug", 20, 92, 8, "core"), ("vot_crate_stack", 66, 28, 6, "core"), ("th_red_jars", 108, 32, 8, "core"), ("th_red_jars", 170, 62, 8, "core"), ("th_red_heap", 166, 42, 7, "core"), ("th_crystal_torch", 112, 64, 7, "core"), ("th_crystal_torch", 158, 24, 7, "core"), ("th_beehive", 188, 116, 6, "core")], bits=[], chests=[(20, 184), (184, 148), (16, 110)],
)
PLANS[BEHIND] = dict(
    seed=6502,
    rooms={"The Dry Ledge": room(lobes((62, 94, 22, 11), (46, 90, 10, 8)), "stone", edge=_WET), "The Whispering Way": room(lobes((26, 62, 13, 11)), "stone", edge=_WET), "The Other Ear": room(lobes((100, 60, 12, 12)), "stone", edge=_WET), "Where It All Goes": room(lobes((62, 30, 27, 17), (44, 26, 12, 10), (82, 34, 12, 10)), "wet", edge=_WET)},
    links=[([(62, 100), (62, 111)], 12, "stone"), ([(46, 88), (30, 68)], 9, "stone"), ([(80, 88), (98, 68)], 9, "stone"), ([(28, 54), (44, 34)], 9, "stone"), ([(98, 52), (82, 36)], 9, "stone")],
    pools=[(62, 14, 14, 4, 0)], water=(TH + "falling_water", .95, TH + "river_stones", .8), floors={"stone": (TH + "river_stones", .92), "wet": (TH + "basalt", 1.35), "vein": (TH + "veined_stone", 1.15), "sky": (TH + "open_sky", 1.05)}, walls={"wall": (TH + "basalt", .72)},
    floor_shapes={**contours("ring", [(62, 31, 20, 12)], [("vein", 1.2), ("wet", 1.0), ("vein", .78), ("wet", .60), ("vein", .38), ("wet", .20)], .05, 7), **contours("say", [(26, 62, 8, 6)], [("vein", 1.0), ("stone", .66)], .05, 3), **contours("hear", [(100, 60, 8, 7)], [("vein", 1.0), ("stone", .66)], .05, 4)},
    glows=[("wet", (120, 200, 255), 4.0, .10)], bosses=[(62, 30, "Everything That Nobody Heard")], final="Everything That Nobody Heard", fixed_spawns=False, dressing=[("th_crystal_torch", 74, 90, 5, "core"), ("th_barrel_and_mug", 50, 92, 5, "core")], bits=[], chests=[(18, 62), (108, 62)],
)
PLANS[RACE] = dict(
    seed=6503,
    rooms={"The Sluice": room(poly((8, 68), (30, 66), (34, 80), (28, 90), (8, 90)), "stone", edge=_WET), "The Mud Slide": room(lobes((60, 30, 13, 11)), "mud", edge=_WET), "The Holt": room(lobes((122, 44, 20, 15), (134, 36, 10, 9)), "reed", edge=_WET), "The Fish Room": room(lobes((96, 80, 13, 9)), "stone", edge=_WET)},
    links=[([(18, 82), (18, 95)], 10, "stone"), ([(24, 72), (48, 54), (74, 50), (106, 46)], 12, "stone"), ([(60, 50), (60, 34)], 9, "mud"), ([(88, 50), (94, 76)], 9, "stone")],
    pools=[(122, 40, 7, 4, 0)], water=("feralas/ground/fe_sea_mid", .95, TH + "river_stones", .8), floors={"stone": (TH + "river_stones", 1.02), "mud": (TH + "peat_bog", 1.12), "reed": (TH + "silver_grass", .98), "smooth": (TH + "rutted_path", 1.02), "log": (TH + "tarred_planks", 1.2)}, walls={"wall": (TH + "scree", .62)},
    floor_shapes={**petals("bed", 122, 46, 15, 11, [("smooth", 1.0), ("reed", .74), ("mud", .46)], 11, .08), "slide": ("smooth", lambda x, y: np.minimum(2.4 - np.abs(x - 60 - 2.4 * np.sin(y * .3)), np.minimum(y - 20, 50 - y))), **{f"stop{i}": ("log", _box(40 + i * 17, 57 - i * 3.4, 1.0, 7, .22)) for i in range(4)}},
    glows=[("reed", (170, 220, 160), 4.0, .06)], bosses=[(122, 50, "The Old Dog Otter")], final="The Old Dog Otter", fixed_spawns=False, dressing=[("th_tarred_logs", 28, 74, 5, "core"), ("vot_fallen_log", 110, 40, 3, "core")], bits=[], chests=[(60, 24), (100, 84)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
CR, WA, CO, FL, MO = "Wheel-Pit Crab", "Loose Water", "Slipped Cog", "Heap of Flour", "Flour Moth"
TRASH = {MILL: [(102, 200, (CR, CR, CR)), (76, 194, (CR, WA, CR)), (28, 158, (CR, CR, WA, CR)), (62, 178, (WA, WA, CR)), (126, 192, (CR, CO, CR)), (138, 152, (CO, CO, CR)), (158, 176, (CO, CO, CO)), (182, 162, (CO, WA, CO)), (74, 144, (WA, CR, WA)), (128, 138, (CO, CO, WA, CO)), (84, 108, (CO, CO, CO)), (120, 118, (CO, CO, MO)), (62, 102, (MO, FL, MO)),
                (22, 112, (FL, FL, MO)), (46, 88, (FL, MO, FL)), (36, 68, (MO, MO, FL, MO)), (20, 34, (MO, FL, FL)), (62, 48, (FL, FL, MO, FL)), (84, 42, (FL, MO, CO, FL)), (120, 80, (CO, CO, FL)), (112, 28, (CO, FL, CO)), (162, 60, (FL, CO, FL, CO)), (172, 82, (FL, FL, FL, FL, FL))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {MILL: dict(shade={"layer": "shade_cave_vignette", "strength": .12}, weather=[{"layer": "atm_golden_motes", "strength": .30, "floor": .14, "tile": 13, "speed": (2, 1)}]), BEHIND: dict(shade={"layer": "shade_cave_vignette", "strength": .16}), RACE: dict(shade={"layer": "shade_cave_vignette", "strength": .16})}
_SLUG = {MILL: "ninth", BEHIND: "lastfall", RACE: "oldrace"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="kvernfoss_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("kvernfoss_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
