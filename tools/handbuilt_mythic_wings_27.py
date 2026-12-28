"""
Hand-built: the mythic wings of Thunvald's four far countries (docs/mythic_design.md, 28 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE PATTERN FLOOR (196x160), The Linkworks. You cast a link from a pattern, and this is it, laid out on the floor. It's two of them, one through the other.
    The Office    The First Link, right round    Where They Cross (1 The Pattern-Maker, Who Only Did Small Ones)    The Second Link    The Flaw (2 The Link That Cracked)
WHAT IT'S DREAMING ABOUT (190x176), The Unlit. It's the longest night that there's ever been, and it's having a nap, and it's having a very nice dream.
    The Edge of the Blanket    The Hay Meadow (1 The Sheep It's Been Counting)    The Brook    The Orchard    The Middle of the Afternoon (2 The Summer It Dreams About)
THE WARDENS' ROOM (184x164), The Last Hut. Everybody who's been to the top has drawn a picture of it, and somebody's taken every one of them off them, and kept it.
    The Coats    The Left-Hand Wall    The Right-Hand Wall    The Easel (1 The Warden Who Kept One)    The Floor at the End (2 The Drawing That Finished Itself)
THE WOOL BASKET (176x176), Under the Dropped Stitch. Somebody's knitting is going to need more wool than that.
    The Handle    The Odd Ends    The Weave (1 The Cat Who Got At It)    The Ball (2 The Ball of Wool, All of It)
"""
import numpy as np

from tools.cave_kit import contours, heaps, lobes, petals, poly, rect, room
from tools.handbuilt_home_kvernfoss_deeps import _box, _cog

LINK, DREAM = "The Linkworks: The Pattern Floor", "The Unlit: What It's Dreaming About"
WALL, WOOL = "The Last Hut: The Wardens' Room", "Under the Dropped Stitch: The Wool Basket"
FLOORS = (LINK, DREAM, WALL, WOOL)
OUTSIDE = {
    "The Linkworks": ("The Linkworks", (36, 63), (36, 68)),
    "The Unlit": ("The Unlit", (174, 70), (174, 75)),
    "The Last Hut": ("The Last Hut", (37, 65), (37, 70)),
    "Under the Dropped Stitch": ("Under the Dropped Stitch", (38, 67), (38, 72)),
}
SLUG = {LINK: "patternfloor", DREAM: "itsdream", WALL: "wardensroom", WOOL: "woolbasket"}
SIZE = {LINK: (196, 160), DREAM: (190, 176), WALL: (184, 164), WOOL: (176, 176)}
DOOR = {LINK: (30, 159), DREAM: (95, 175), WALL: (92, 163), WOOL: (88, 3)}
START = {LINK: (30, 151), DREAM: (95, 167), WALL: (92, 155), WOOL: (88, 11)}
DESC = {
    LINK: "It's all been drawn out on the boards in chalk, as neat as anything, at the proper size. You walk along the line for a while before you see that it's a curve, and you walk a good deal farther before you see that it's a *link*. There's another one going through it. Somebody's written a number, and rubbed it out, and written a bigger one. There's a small one in brass on the desk, for scale. It'd go round your finger.",
    DREAM: "You push at the dark, and it lifts up, like the edge of a blanket, and there's sun coming in. It's four o'clock on a hot afternoon, and there's a hay field, and bees, and somebody's left a jug in the shade. You've got your coat on. You can hear something breathing, right behind the sky, very slow. A sheep goes by, and it jumps over nothing, and it goes round the back and it does it again.",
    WALL: "It's a long low room, and it's been papered with drawings. There's charcoal, and there's chalk, and there's one that's been done in jam. They've each got a name on, and a date. You start to look at the first one, and there's a cough. There's a man sitting there in a warden's coat. He's got one in his lap, and he's got both of his hands over it.",
    WOOL: "It's a basket. You could've put a village in it. There's gray in here, and there's red, and there's a green that you've only ever seen on a duck, all in loops as thick as your waist. There's one ball that's still wound, right down at the bottom, and the end of it goes up past you and out over the rim, and it's twitching. Somewhere up there, somebody's just finished a row.",
}
TH = "thunvald/th_"
_bare = dict(edge=[], bits=[])
_WORKS = [("th_chain_link", 8), ("sk_giant_gear", 8), ("vot_crate_stack", 5)]
_COATS = [("dh_barrels", 4), ("vot_crate_stack", 5)]


def _oval(cx, cy, rx, ry, w):
    """The line of a link: a ring with straight sides."""
    def f(x, y):
        dx = np.maximum(np.abs(x - cx) - (rx - ry), 0)
        return w - np.abs(np.hypot(dx, y - cy) - ry)
    return f


def _wind(cx, cy, r, step, ang, wide):
    """Wool wound on a ball: bowed lines, all the one way, inside a round."""
    c, s = np.cos(ang), np.sin(ang)

    def f(x, y):
        u, v = ((x - cx) * c + (y - cy) / .8 * s) / r, (-(x - cx) * s + (y - cy) / .8 * c) / r
        return np.minimum(wide - np.abs(((v * r / np.sqrt(np.clip(1.06 - u * u, .06, 2))) % step) - step / 2), (1 - np.hypot(u, v)) * r)
    return f


def build(ring, grid, each):
    P = {}
    # ============================================================================================ THE PATTERN FLOOR
    P[LINK] = dict(
        seed=2701,
        rooms={"The Office": room(rect(14, 126, 48, 154, 4), "board", edge=_WORKS), "The First Link": room(lobes((66, 66, 54, 40)), "board", edge=_WORKS), "The Second Link": room(lobes((156, 66, 34, 36)), "iron", edge=_WORKS)},
        links=[([(30, 146), (30, 158)], 12, "board"), ([(32, 132), (38, 96)], 13, "board"), ([(112, 66), (130, 66)], 14, "iron")],
        pools=[], water=(TH + "lava_crust", 1.0, TH + "lava_crust", .8),
        floors={"board": (TH + "tarred_planks", 1.16), "iron": (TH + "iron_plates", .96), "chalk": (TH + "marble_sand", 1.24), "link": (TH + "iron_plates", 1.36), "hot": (TH + "lava_crust", 1.34), "ash": (TH + "ember_ash", 1.0), "brass": (TH + "gold_grass", 1.22), "crack": (TH + "lava_crust", 1.9)}, walls={"wall": (TH + "iron_plates", .46)},
        floor_shapes={"l1o": ("chalk", _oval(66, 66, 42, 26, 6.6)), "l1": ("link", _oval(66, 66, 42, 26, 5.6)), "l1i": ("board", _oval(66, 66, 42, 26, 1.0)), "l2o": ("chalk", _oval(144, 66, 40, 22, 6.6)), "l2": ("hot", _oval(144, 66, 40, 22, 5.6)), "l2i": ("ash", _oval(144, 66, 40, 22, 1.2)), "over": ("chalk", _box(108, 66, 6.6, 11)), "over_i": ("link", _box(108, 66, 5.6, 11)),
                      "dim": ("chalk", _box(66, 32, 42, .35)), "dim_a": ("chalk", _box(24, 32, .35, 2.6)), "dim_b": ("chalk", _box(108, 32, .35, 2.6)), "desk": ("brass", _cog(38, 134, 3, 1, 0)), "desk_i": ("board", _cog(38, 134, 1.7, 1, 0)),
                      "crack": ("crack", lambda x, y: np.minimum(1.1 - np.abs(x - 170 - 3.4 * np.sin(y * .7) - 1.4 * np.sin(y * 2.1)), 13 - np.abs(y - 66)))},
        glows=[("iron", (255, 130, 60), 6.0, .16)],
        dressing=[*each(6, ("th_crystal_torch", 20, 132), ("th_crystal_torch", 44, 132), ("th_crystal_torch", 66, 58), ("th_crystal_torch", 66, 78)), *each(8, ("th_fire_pit", 148, 42), ("th_fire_pit", 148, 92))],
        chests=[(66, 68), (44, 148), (182, 78)], bosses=[(121, 66, "The Pattern-Maker, Who Only Did Small Ones"), (160, 66, "The Link That Cracked")], final="The Link That Cracked", bits=[],
    )
    # ============================================================================================ WHAT IT'S DREAMING ABOUT
    _HAY = [("th_barley_sheaf", 8), ("th_beehive", 6)]
    P[DREAM] = dict(
        seed=2702, cfg=dict(ao=.30, depth=.80, deep_dark=.22),
        rooms={"The Edge of the Blanket": room(lobes((95, 156, 15, 11)), "dark", edge=[]), "The Hay Meadow": room(lobes((95, 116, 32, 17)), "hay", edge=_HAY), "The Brook": room(lobes((34, 96, 20, 22), (30, 72, 14, 14)), "grass", edge=[("th_beehive", 6), ("th_wind_pine", 9)]), "The Orchard": room(lobes((156, 96, 20, 22), (160, 72, 14, 14)), "grass", edge=[("th_wind_pine", 9), ("th_barley_sheaf", 8)]),
               "The Middle of the Afternoon": room(lobes((95, 46, 44, 30)), "grass", edge=_HAY)},
        links=[([(95, 156), (95, 174)], 12, "dark"), ([(95, 150), (95, 126)], 13, "grass"), ([(70, 112), (46, 102)], 12, "grass"), ([(120, 112), (144, 102)], 12, "grass"), ([(95, 106), (95, 70)], 13, "grass")],
        pools=[(30, 84, 6, 9, 0)], water=("feralas/ground/fe_sea_mid", 1.1, TH + "river_stones", .9),
        floors={"dark": (TH + "basalt", .62), "grass": (TH + "clover", 1.16), "hay": (TH + "stubble", 1.22), "flower": (TH + "flower_turf", 1.20), "gold": (TH + "gold_grass", 1.30), "sun": (TH + "marble_sand", 1.28), "warm": (TH + "cracked_clay", 1.12), "path": (TH + "red_clay", .92)}, walls={"wall": (TH + "basalt", .60)},
        floor_shapes={**{f"row{i}": ("gold", (lambda k: lambda x, y: np.minimum(.8 - np.abs(y - 104 - k * 5 - 1.6 * np.sin(x * .12)), 28 - np.abs(x - 95)))(i)) for i in range(6)}, **heaps("flowers", [("flower", 40, 108, 8), ("flower", 26, 60, 6), ("flower", 164, 104, 8), ("flower", 150, 74, 7), ("flower", 66, 34, 7), ("flower", 126, 60, 7)], 4),
                      **petals("sun", 95, 46, 32, 23, [("gold", 1.0), ("grass", .86), ("gold", .72), ("warm", .56), ("path", .36)], 14, .17)},
        glows=[("grass", (255, 236, 160), 6.0, .20), ("hay", (255, 226, 140), 5.0, .20)],
        dressing=[*each(9, ("th_barley_sheaf", 74, 112), ("th_barley_sheaf", 116, 112)), *each(8, ("th_barrel_and_mug", 158, 92), ("th_fish_rack", 40, 74))],
        chests=[(46, 114), (170, 82), (128, 34)], bosses=[(95, 108, "The Sheep It's Been Counting"), (95, 46, "The Summer It Dreams About")], final="The Summer It Dreams About", bits=[],
        effects=dict(particles={"sprites": ["p_mote"], "count": 40, "size": 0.2, "fall": -3, "wind": 4, "sway": 16, "spin": 0}),
    )
    # ============================================================================================ THE WARDENS' ROOM
    _TINTS = ("sea", "gold", "green", "white", "red", "night")
    _pics = [(x, y) for x in (22, 42) for y in (50, 72, 94, 116)] + [(x, y) for x in (142, 162) for y in (50, 72, 94, 116)]
    P[WALL] = dict(
        seed=2703,
        rooms={"The Coats": room(rect(76, 130, 108, 158, 4), "board", edge=_COATS), "The Left-Hand Wall": room(rect(10, 38, 56, 126, 4), "board", edge=[]), "The Right-Hand Wall": room(rect(128, 38, 174, 126, 4), "board", edge=[]), "The Easel": room(rect(76, 80, 108, 114, 4), "board", edge=[]), "The Floor at the End": room(poly((66, 10), (118, 10), (122, 18), (122, 52), (112, 62), (72, 62), (62, 52), (62, 18)), "board", edge=[])},
        links=[([(92, 150), (92, 162)], 12, "board"), ([(92, 136), (92, 106)], 13, "board"), ([(80, 104), (50, 104)], 11, "board"), ([(104, 104), (134, 104)], 11, "board"), ([(92, 88), (92, 54)], 13, "board")],
        pools=[], water=(TH + "tarred_planks", .8, TH + "tarred_planks", .6),
        floors={"board": (TH + "tarred_planks", 1.24), "paper": (TH + "marble_sand", 1.14), "sea": (TH + "glacier_ice", .90), "gold": (TH + "gold_grass", 1.12), "green": (TH + "clover", 1.0), "white": (TH + "packed_snow", 1.04), "red": (TH + "red_clay", 1.0), "night": (TH + "basalt", 1.0), "dark": (TH + "tarred_planks", .70)}, walls={"wall": (TH + "log_wall", .74)},
        floor_shapes={**{f"p{i}": ("paper", _box(x, y, 7.6, 8.2)) for i, (x, y) in enumerate(_pics)}, **{f"s{i}": (_TINTS[(i * 5 + i // 4) % 6], _box(x, y - 2, 6.4, 4.6)) for i, (x, y) in enumerate(_pics)}, **{f"h{i}": (_TINTS[(i * 5 + i // 4 + 2) % 6], (lambda x0, y0, k: lambda x, y: np.minimum(_box(x0, y0, 6.4, 6.8)(x, y), y - y0 - 1 - 1.6 * np.sin(x * .8 + k)))(x, y, i)) for i, (x, y) in enumerate(_pics)},
                      "rug": ("dark", _box(92, 94, 11, 11)), "easel": ("paper", _box(92, 94, 8, 9)), "big": ("dark", _box(92, 35, 26, 21)), "bigp": ("paper", _box(92, 35, 25, 20)), "bigs": ("sea", _box(92, 31, 23, 13.6)), "sunn": ("gold", _cog(104, 24, 4.6, 12, 1.0, 0, .9)),
                      **{f"hill{i}": (k, (lambda b, a, f, q: lambda x, y: np.minimum(_box(92, 35, 23, 17.6)(x, y), y - b - a * np.sin(x * f + q)))(b, a, f, q)) for i, (k, b, a, f, q) in enumerate((("night", 34, 2.6, .23, .4), ("green", 39, 2.0, .31, 1.6), ("gold", 44, 1.4, .42, .2), ("white", 48.5, .8, .6, 2.0)))}},
        glows=[("board", (255, 210, 140), 5.0, .08)],
        dressing=[*each(6, ("th_crystal_torch", 80, 136), ("th_crystal_torch", 104, 136), ("th_crystal_torch", 16, 104), ("th_crystal_torch", 168, 104), ("th_crystal_torch", 32, 42), ("th_crystal_torch", 152, 42))],
        chests=[(32, 84), (152, 84), (68, 56)], bosses=[(92, 92, "The Warden Who Kept One"), (92, 36, "The Drawing That Finished Itself")], final="The Drawing That Finished Itself", bits=[],
    )
    # ============================================================================================ THE WOOL BASKET
    P[WOOL] = dict(
        seed=2704, cfg=dict(ao=.34, depth=.60, deep_dark=.44),
        rooms={"The Handle": room(poly((48, 12), (128, 12), (136, 22), (124, 32), (52, 32), (40, 22)), "cane", edge=[]), "The Red End": room(lobes((36, 62, 20, 17)), "red", edge=[]), "The Green End": room(lobes((140, 62, 20, 17)), "green", edge=[]), "The Weave": room(lobes((88, 66, 18, 14)), "cane", edge=[]), "The Ball": room(lobes((88, 128, 44, 35)), "wool", edge=[])},
        links=[([(88, 20), (88, 2)], 12, "cane"), ([(88, 26), (88, 60)], 13, "cane"), ([(74, 66), (48, 64)], 11, "cane"), ([(102, 66), (128, 64)], 11, "cane"), ([(88, 74), (88, 104)], 13, "cane")],
        pools=[], water=(TH + "carved_sand", .8, TH + "carved_sand", .6),
        floors={"cane": (TH + "carved_sand", .92), "caned": (TH + "carved_sand", .62), "wool": (TH + "cloud_floor", .76), "wool2": (TH + "cloud_floor", .98), "red": (TH + "red_clay", .96), "red2": (TH + "red_clay", 1.24), "green": (TH + "clover", .92), "green2": (TH + "clover", 1.22), "gold": (TH + "gold_grass", 1.16), "blue": (TH + "glacier_ice", .92)}, walls={"wall": (TH + "carved_sand", .46)},
        floor_shapes={"wr": ("red2", _wind(36, 62, 19, 3.6, .5, .9)), "wg": ("green2", _wind(140, 62, 19, 3.6, -.6, .9)), "w1": ("wool2", _wind(88, 128, 42, 5.2, .35, 1.3)), "w2": ("blue", lambda x, y: np.minimum(_wind(88, 128, 42, 5.2, -.95, 1.3)(x, y), 11 - np.abs((x - 88) * .8 + (y - 128) * .7))), "w3": ("wool2", _wind(88, 128, 15, 3.0, 1.5, .7)),
                      "yarn": ("wool2", lambda x, y: np.minimum(1.5 - np.abs(x - 88 - 9 * np.sin(y * .085)), np.minimum(y - 12, 106 - y))), "yarn_r": ("red2", lambda x, y: np.minimum(1.0 - np.abs(y - 64 - 3 * np.sin(x * .3)), np.minimum(x - 50, 80 - x))), "yarn_g": ("green2", lambda x, y: np.minimum(1.0 - np.abs(y - 66 - 3 * np.sin(x * .27)), np.minimum(x - 96, 128 - x))),
                      **{f"cane{i}": ("caned", (lambda k: lambda x, y: np.minimum(np.minimum(.5 - np.abs(((x * (1 if k else -1) + y * 1.4) % 7) - 3.5), 34 - y), np.minimum(y - 10, 46 - np.abs(x - 88))))(i)) for i in range(2)}},
        glows=[("wool", (220, 226, 255), 6.0, .10), ("cane", (255, 216, 160), 4.0, .06)],
        dressing=[*each(6, ("th_crystal_torch", 60, 22), ("th_crystal_torch", 116, 22), ("th_crystal_torch", 58, 108), ("th_crystal_torch", 118, 108))],
        chests=[(28, 58), (148, 58), (88, 156)], bosses=[(88, 66, "The Cat Who Got At It"), (88, 126, "The Ball of Wool, All of It")], final="The Ball of Wool, All of It", bits=[],
    )
    return P


T0A, T0B, T0C = "Compass, Walking", "Off-Cut", "Apprentice With a Ruler"
T1A, T1B, T1C = "Bee That Isn't in a Hurry", "Haycock", "Bull From the Next Field"
T2A, T2B, T2C = "Warden on His Break", "Charcoal Smudge", "Drawing of a Goat"
T3A, T3B, T3C = "Loose End", "Knitting Needle", "Moth, at Last"
TRASH = {
    LINK: [(30, 138, (T0C, T0A, T0C)), (34, 100, (T0A, T0B, T0A)), (30, 62, (T0B, T0B, T0C, T0A)), (66, 40, (T0A, T0C, T0A, T0C)), (66, 94, (T0C, T0B, T0C, T0A)), (98, 78, (T0B, T0A, T0B, T0C))],
    DREAM: [(95, 154, (T1A, T1A, T1A)), (95, 134, (T1B, T1A, T1B)), (36, 104, (T1A, T1C, T1A)), (154, 104, (T1B, T1B, T1A, T1C)), (30, 68, (T1C, T1A, T1A, T1B)), (160, 72, (T1C, T1C, T1A)), (95, 88, (T1A, T1B, T1C, T1A))],
    WALL: [(92, 144, (T2A, T2B, T2A)), (92, 122, (T2B, T2C, T2B, T2C)), (32, 104, (T2C, T2B, T2A)), (152, 104, (T2A, T2A, T2B, T2C)), (32, 60, (T2B, T2B, T2C, T2C)), (152, 60, (T2C, T2A, T2C, T2B)), (92, 72, (T2A, T2B, T2A, T2C))],
    WOOL: [(88, 22, (T3C, T3A, T3C)), (60, 22, (T3A, T3B, T3A)), (116, 22, (T3B, T3C, T3B)), (36, 62, (T3A, T3A, T3B, T3C)), (140, 62, (T3C, T3B, T3A, T3C)), (88, 94, (T3B, T3A, T3B, T3A)), (60, 128, (T3C, T3C, T3A, T3B))],
}
SHADES = {LINK: 0.18, DREAM: 0.0, WALL: 0.16, WOOL: 0.16}
