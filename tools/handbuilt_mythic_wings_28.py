"""
Hand-built: the mythic wings of Thunvald's far north (docs/mythic_design.md, 28 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE TIN ROOM (212x170), The Long Store. It's where they put the labels on. It's four tins with their lids off, from above, and each one's bigger than the last.
    The Label Shop    The Smallest Size    The Handy Size    The Family Size (1 The Label-Painter, Who'd Never Seen Her)    The Largest Size (2 The Whale on the Label)
THE PIPE LOFT (176x190), The Drumhold. Before there was a hammer, they used to sing her to sleep. It's an organ, lying on its back: a keyboard as long as a street, and seven pipes.
    The Keys    Seven Pipes, short to long    The Last Pipe (1 The Organist, Who Played Her to Sleep)    The Swell (2 The Lullaby, Which Nobody Finished)
NUMBER THREE (160x200), The Long Audience. It's where the third in line went in, and he's still in there. It's a 3, with a gold line let into the floor for the whole of its length.
    The Tail    The Bottom Turn    The Middle (1 Number Two, Who Hasn't Finished)    The Top Turn    The Other End (2 Number Three, Who Asked for More Time)
"""
import numpy as np

from tools.cave_kit import lobes, rect, room
from tools.handbuilt_home_kvernfoss_deeps import _box, _cog

TIN, LOFT, THREE = "The Long Store: The Tin Room", "The Drumhold: The Pipe Loft", "The Long Audience: Number Three"
FLOORS = (TIN, LOFT, THREE)
OUTSIDE = {
    "The Long Store": ("The Long Store", (233, 66), (233, 71)),
    "The Drumhold": ("The Drumhold", (134, 10), (134, 15)),
    "The Long Audience": ("The Long Audience", (158, 61), (158, 66)),
}
SLUG = {TIN: "tinroom", LOFT: "pipeloft", THREE: "numberthree"}
SIZE = {TIN: (212, 170), LOFT: (176, 190), THREE: (160, 200)}
DOOR = {TIN: (34, 169), LOFT: (24, 189), THREE: (36, 199)}
START = {TIN: (34, 161), LOFT: (24, 181), THREE: (36, 191)}
DESC = {
    TIN: "It smells of paste. There's a tin with its lid off, and it's as big as a duck pond, and there's a bigger one after that. They're all as bright as a mirror inside. There are labels everywhere, stacks of them, and drifts of them, and they're all of the same whale. She's jumping over the moon. She's got a little pink cheek. She's got her eyes shut, and she's *smiling*, on every single one.",
    LOFT: "You'd thought that it was a street, and you're a good way along it before you see that the stones are black and white. They go down a bit when you tread on them. There are seven long brass alleys going off it, side by side, a short one, and a longer one, and so on. You step on a white one by mistake. A long way off, at the top of the last alley, something very deep and very soft says, *Oh*.",
    THREE: "There's a gold line on the floor, and you follow it, since that's what you do with them. It goes round a long bend. There are chairs all along both sides, and there's a clock over every chair, and they've all stopped at a different time. There's somebody talking. He's been at it for a good while, by the sound of it, and he's saying, 'And that brings me to my second point.'",
}
TH = "thunvald/th_"
_TINS = [("th_red_jars", 4), ("vot_crate_stack", 5), ("dh_barrels", 4)]


def _ring(cx, cy, rx, ry, w):
    """The rim of a tin."""
    def f(x, y):
        return w - np.abs(np.hypot((x - cx) / rx, (y - cy) / ry) - 1) * min(rx, ry)
    return f


def _disc(cx, cy, rx, ry):
    def f(x, y):
        return (1 - np.hypot((x - cx) / rx, (y - cy) / ry)) * min(rx, ry)
    return f


def _whale(cx, cy, s):
    """The one off the label: a fat body, a tail up at the back, and a fin."""
    body, tail, tail2, fin = _disc(cx + 3 * s, cy, 13 * s, 6.4 * s), _disc(cx - 13 * s, cy - 6 * s, 3.2 * s, 5.2 * s), _disc(cx - 17 * s, cy - 8.6 * s, 5.0 * s, 2.4 * s), _disc(cx + 3 * s, cy + 6.2 * s, 2.2 * s, 5 * s)

    def f(x, y):
        neck = np.minimum(2.6 * s - np.abs((y - cy) - (x - cx + 7 * s) * .55), np.minimum(x - (cx - 14 * s), cx - x))
        return np.maximum.reduce([body(x, y), tail(x, y), tail2(x, y), fin(x, y), neck])
    return f


def _smile(cx, cy, s):
    """Its belly, its shut eye, and the smile."""
    def f(x, y):
        smile = np.minimum(.55 * s - np.abs(np.hypot(x - (cx + 10 * s), y - (cy - 1.4 * s)) - 3.2 * s), np.minimum(y - (cy - .4 * s), 3.4 * s - np.abs(x - (cx + 10 * s))))
        eye = np.minimum(.4 * s - np.abs(np.hypot(x - (cx + 8.6 * s), y - (cy - 3.0 * s)) - 1.1 * s), y - (cy - 3.0 * s))
        return np.maximum(smile, eye)
    return f


#: the seven pipes: left edge, and how far up each one goes
_PIPES = [(12 + 22 * i, top) for i, top in enumerate((122, 114, 105, 95, 88, 82, 10))]
_KEYS = (10, 142, 166, 172)


def build(ring, grid, each):
    P = {}
    # ============================================================================================ THE TIN ROOM
    T = [("a", 34, 92, 15, 12), ("b", 72, 58, 20, 16), ("c", 72, 112, 25, 20), ("d", 154, 82, 48, 39)]
    P[TIN] = dict(
        seed=2801,
        rooms={"The Label Shop": room(rect(10, 128, 50, 164, 4), "board", edge=_TINS), "The Smallest Size": room(lobes((34, 92, 15, 12)), "rim", edge=[]), "The Handy Size": room(lobes((72, 58, 20, 16)), "rim", edge=[]), "The Family Size": room(lobes((84, 112, 25, 20)), "rim", edge=[]), "The Largest Size": room(lobes((156, 82, 48, 39)), "rim", edge=[])},
        links=[([(34, 154), (34, 168)], 12, "board"), ([(32, 134), (34, 100)], 11, "belt"), ([(40, 84), (60, 66)], 11, "belt"), ([(74, 68), (80, 98)], 11, "belt"), ([(100, 106), (122, 94)], 13, "belt")],
        pools=[], water=(TH + "iron_plates", .7, TH + "iron_plates", .5),
        floors={"board": (TH + "tarred_planks", 1.14), "belt": (TH + "tarred_planks", .72), "rim": (TH + "iron_plates", 1.40), "red": (TH + "red_clay", .98), "gold": (TH + "gold_grass", 1.24), "tin": (TH + "marble_sand", 1.12), "moon": (TH + "marble_sand", 1.30), "whale": (TH + "glacier_ice", .92), "ink": (TH + "basalt", .7), "paper": (TH + "marble_sand", 1.26), "cheek": (TH + "red_clay", 1.7)}, walls={"wall": (TH + "iron_plates", .42)},
        floor_shapes={
            "a_g": ("gold", _disc(34, 92, 12.4, 9.8)), "a_r": ("red", _disc(34, 92, 11.2, 8.8)), "a_w": ("whale", _whale(35, 93, .46)),
            "b_g": ("gold", _disc(72, 58, 17, 13.4)), "b_r": ("red", _disc(72, 58, 15.6, 12.2)), "b_m": ("moon", _disc(76, 60, 6.6, 6.2)), "b_w": ("whale", _whale(73, 56, .62)),
            "c_g": ("gold", _disc(84, 112, 21.6, 17)), "c_r": ("red", _disc(84, 112, 20, 15.6)), "c_m": ("moon", _disc(90, 114, 9, 8)), "c_w": ("whale", _whale(85, 110, .82)),
            "d_t": ("tin", _ring(156, 82, 43.6, 34.8, .9)), "d_g": ("gold", _disc(156, 82, 40.5, 32.2)), "d_r": ("red", _disc(156, 82, 38, 30)), "d_m": ("moon", _disc(170, 88, 17, 15.5)), "d_w": ("whale", _whale(158, 78, 1.62)), "d_c": ("cheek", _disc(180.5, 77.5, 2.4, 1.7)), "d_s": ("ink", _smile(158, 78, 1.62)),
            **{f"roll{i}": ("tin", (lambda k: lambda x, y: np.minimum(.8 - np.abs((x - 14 - k * 9)), np.minimum(y - 134, 150 - y)))(i)) for i in range(4)}, **{f"sheet{i}": ("paper", _box(x, y, 2.6, 2.0)) for i, (x, y) in enumerate(((20, 156), (44, 142), (42, 158), (18, 140)))}},
        glows=[("rim", (255, 220, 190), 5.0, .10)],
        dressing=[*each(6, ("th_crystal_torch", 16, 132), ("th_crystal_torch", 46, 132), ("th_crystal_torch", 58, 48), ("th_crystal_torch", 64, 122), ("th_crystal_torch", 122, 62), ("th_crystal_torch", 190, 62), ("th_crystal_torch", 122, 108), ("th_crystal_torch", 190, 108)), *each(4, ("th_red_jars", 200, 82), ("th_red_jars", 156, 48))],
        chests=[(16, 148), (72, 48), (192, 96)], bosses=[(92, 110, "The Label-Painter, Who'd Never Seen Her"), (160, 82, "The Whale on the Label")], final="The Whale on the Label", bits=[],
    )
    # ============================================================================================ THE PIPE LOFT
    kx0, ky0, kx1, ky1 = _KEYS
    P[LOFT] = dict(
        seed=2802, cfg=dict(ao=.34, depth=.66, deep_dark=.36),
        rooms={"The Keys": room(rect(kx0, ky0, kx1, ky1, 2), "white", edge=[]), **{f"_p{i}": room(rect(x, top, x + 16, 146, 5), "brass", edge=[]) for i, (x, top) in enumerate(_PIPES)}, "The Swell": room(lobes((62, 42, 46, 30)), "velvet", edge=[])},
        links=[([(24, 166), (24, 188)], 12, "white"), ([(152, 20), (124, 22), (100, 32)], 12, "brass")],
        pools=[], water=(TH + "basalt", .6, TH + "basalt", .5),
        floors={"white": (TH + "marble_sand", 1.26), "black": (TH + "basalt", .58), "gap": (TH + "basalt", .9), "brass": (TH + "carved_sand", 1.10), "shine": (TH + "gold_grass", 1.30), "lip": (TH + "iron_plates", .62), "velvet": (TH + "red_clay", .66), "velvet2": (TH + "red_clay", .86), "night": (TH + "basalt", .84), "star": (TH + "marble_sand", 1.3)}, walls={"wall": (TH + "tarred_planks", .46)},
        floor_shapes={
            "gaps": ("gap", lambda x, y: np.minimum(.5 - np.abs(((x - kx0) % 7.8) - 3.9), np.minimum(y - ky0, ky1 - y))),
            "blacks": ("black", lambda x, y: np.minimum(np.minimum(np.minimum(1.9 - np.abs(((x - kx0) % 7.8) - 3.9), 17 - (y - ky0)), y - ky0 - 4), np.where(np.isin(np.floor((x - kx0) / 7.8).astype(int) % 7, (2, 6)), -1.0, 1.9))),
            **{f"lip{i}": ("lip", _box(x + 8, 128 if i < 6 else 128, 6.2, 2.4)) for i, (x, _t) in enumerate(_PIPES)}, **{f"lipd{i}": ("night", _box(x + 8, 129, 5.0, 1.2)) for i, (x, _t) in enumerate(_PIPES)},
            **{f"sh{i}": ("shine", (lambda x0, t: lambda x, y: np.minimum(1.1 - np.abs(x - x0 - 4), np.minimum(y - t - 3, 124 - y)))(x, top)) for i, (x, top) in enumerate(_PIPES)},
            **{f"sw{i}": ("velvet2", _ring(62, 42, r, r * .65, .8)) for i, r in enumerate((38, 28, 18, 9))}, "moon": ("star", _disc(62, 42, 5, 4))},
        glows=[("brass", (255, 214, 140), 5.0, .12), ("velvet", (190, 170, 255), 6.0, .12)],
        dressing=[*each(6, ("th_crystal_torch", 22, 42), ("th_crystal_torch", 102, 50), ("th_crystal_torch", 62, 16), ("th_crystal_torch", 62, 68), ("th_crystal_torch", 160, 168), ("th_crystal_torch", 90, 168))],
        chests=[(42, 118), (86, 98), (34, 30)], bosses=[(152, 100, "The Organist, Who Played Her to Sleep"), (62, 42, "The Lullaby, Which Nobody Finished")], final="The Lullaby, Which Nobody Finished", bits=[],
        effects=dict(particles={"sprites": ["p_mote"], "count": 34, "size": 0.2, "fall": -4, "wind": 0, "sway": 18, "spin": 0}),
    )
    # ============================================================================================ NUMBER THREE
    low, high = [(76 + 46 * np.cos(t), 138 + 42 * np.sin(t)) for t in np.radians(np.linspace(152, -90, 24))], [(76 + 40 * np.cos(t), 56 + 38 * np.sin(t)) for t in np.radians(np.linspace(90, -150, 24))]
    way = [(int(round(x)), int(round(y))) for x, y in low + high]

    def along(w):
        """How near you are to the gold line."""
        def f(x, y):
            best = None
            for (ax, ay), (bx, by) in zip(way[:-1], way[1:]):
                dx, dy = bx - ax, by - ay
                t = np.clip(((x - ax) * dx + (y - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
                d = np.hypot(x - ax - t * dx, y - ay - t * dy)
                best = d if best is None else np.minimum(best, d)
            return w - best
        return f

    def border(at, w):
        g = along(0)
        return lambda x, y: w - np.abs(-g(x, y) - at)
    P[THREE] = dict(
        seed=2803,
        rooms={"The Tail": room(lobes((36, 162, 17, 14)), "marble", edge=[]), "The Bottom Turn": room(lobes((112, 152, 15, 15)), "marble", edge=[]), "The Middle": room(lobes((62, 96, 26, 13)), "marble", edge=[]), "The Top Turn": room(lobes((112, 52, 14, 15)), "marble", edge=[]), "The Other End": room(lobes((44, 36, 28, 23)), "marble", edge=[])},
        links=[([(36, 166), (36, 199)], 12, "marble"), (way, 21, "marble")],
        pools=[], water=("moonglade/ground/mg_night_sky", .5, "moonglade/ground/mg_night_sky", .4),
        floors={"marble": ("moonglade/ground/mg_night_sky", 1.0), "carpet": (TH + "red_clay", .74), "gold": ("sky/ground/sk_gold_sandstone", 1.46), "clock": (TH + "marble_sand", 1.16), "hand": (TH + "basalt", .6)}, walls={"wall": (TH + "basalt", .46)},
        floor_shapes={"carpet": ("carpet", along(4.4)), "trim": ("gold", border(4.9, .5)), "line": ("gold", along(.9)),
                      "dial": ("clock", _disc(44, 36, 17, 14)), "rim": ("gold", _ring(44, 36, 17, 14, .9)), "h1": ("hand", lambda x, y: np.minimum(.7 - np.abs(x - 44), np.minimum(y - 25, 37 - y))), "h2": ("hand", lambda x, y: np.minimum(.7 - np.abs((y - 36) - (x - 44) * .45), np.minimum(x - 43, 53 - x)))},
        glows=[("marble", (130, 140, 255), 4.0, .08)],
        dressing=[*[("ae_bench", int(round(cx + rx * np.cos(np.radians(d)))), int(round(cy + ry * np.sin(np.radians(d)))), 3, "core") for cx, cy, rx, ry, ds in ((76, 138, 54, 50, (110, 80, 45, 15, -20)), (76, 56, 48, 46, (30, 0, -30, -75, -100))) for d in ds],
                  *each(6, ("ae_candelabra", 46, 100), ("ae_candelabra", 24, 154), ("ae_candelabra", 22, 28), ("ae_candelabra", 66, 24), ("ae_candelabra", 60, 52), ("ae_candelabra", 122, 152), ("ae_candelabra", 122, 56))],
        chests=[(118, 160), (118, 44), (26, 46)], bosses=[(60, 96, "Number Two, Who Hasn't Finished"), (44, 36, "Number Three, Who Asked for More Time")], final="Number Three, Who Asked for More Time", bits=[],
    )
    return P


T0A, T0B, T0C = "Tin With Its Lid Up", "Drift of Labels", "Hand From the Packing Line"
T2A, T2B, T2C = "Chair You Weren't Offered", "Stopped Minute", "Long Pause"
T1A, T1B, T1C = "Very Low Note", "Very High Note", "Keeper of the Bellows"
TRASH = {
    TIN: [(34, 146, (T0C, T0B, T0C)), (33, 116, (T0B, T0B, T0A)), (34, 92, (T0A, T0A, T0C)), (72, 58, (T0A, T0B, T0A, T0C)), (78, 86, (T0B, T0C, T0B)), (130, 80, (T0A, T0B, T0B, T0A))],
    LOFT: [(24, 160, (T1B, T1B, T1C)), (62, 158, (T1C, T1A, T1C)), (108, 158, (T1B, T1C, T1A, T1B)), (148, 156, (T1A, T1C, T1A)), (64, 126, (T1B, T1B, T1B)), (108, 110, (T1A, T1B, T1A)), (152, 60, (T1C, T1A, T1B, T1C)), (110, 30, (T1A, T1B, T1B, T1A))],
    THREE: [(36, 178, (T2A, T2A, T2B)), (54, 172, (T2B, T2B, T2C)), (88, 178, (T2A, T2C, T2A)), (114, 156, (T2A, T2B, T2A, T2C)), (118, 122, (T2B, T2C, T2B)), (98, 92, (T2A, T2A, T2B)), (112, 68, (T2C, T2C, T2B)), (106, 30, (T2A, T2B, T2A, T2C)), (78, 18, (T2B, T2C, T2B, T2C))],
}
SHADES = {TIN: 0.12, LOFT: 0.18, THREE: 0.10}
