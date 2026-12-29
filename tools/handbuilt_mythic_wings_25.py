"""
Hand-built: the mythic wings of Thunvald's old road and its capital (docs/mythic_design.md, 28 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE OUTSIDE OF THE DOOR (190x176), The Night Hall. It's the lane, as it looks to somebody who's been let down by it. There are eleven doors, and there's a light in every window.
    The End of the Lane    The Lane, right round (1 The One Who Knocks)    eleven doorsteps    The Last House (2 The Door That's Never Been Opened)
THE FIRST GRAVE (180x180), The Long Barrow. It was here before the barrow was. There's a ring of stones, and there's a ring inside it, and you've got to go right round to get in.
    The Cut    The Outer Ring    The Gap in the Stones (1 The Dog Who Dug It)    The Middle (2 The First One They Ever Put In)
UNDER THE TABLE (206x168), The Long Feast. It's where everything goes that gets dropped at that table, and there's four hundred years of it, and there are boots.
    Under the Cloth    The Near Boots    The Bones (1 The Hound Who's Had All of Them)    The Far Boots    The Middle Leg (2 What's Been Holding On to Their Ankles)
"""
import numpy as np

from tools.cave_kit import contours, heaps, lobes, petals, poly, rect, room
from tools.handbuilt_home_kvernfoss_deeps import _box, _cog

LANE, GRAVE, TABLE = "The Night Hall: The Outside of the Door", "The Long Barrow: The First Grave", "The Long Feast: Under the Table"
FLOORS = (LANE, GRAVE, TABLE)
OUTSIDE = {
    "The Night Hall": ("The Night Hall", (96, 12), (96, 17)),
    "The Long Barrow": ("The Long Barrow", (44, 88), (44, 93)),
    "The Long Feast": ("The Long Feast", (169, 115), (169, 120)),
}
SLUG = {LANE: "outsidedoor", GRAVE: "firstgrave", TABLE: "undertable"}
SIZE = {LANE: (190, 176), GRAVE: (180, 180), TABLE: (206, 168)}
DOOR = {LANE: (95, 175), GRAVE: (90, 179), TABLE: (103, 167)}
START = {LANE: (95, 167), GRAVE: (90, 171), TABLE: (103, 159)}
DESC = {
    LANE: "It's snowing, and it's Lamp Lane, and it isn't. There's a door, and a step, and there's a lamp in the window, and you can see right in. They're having their supper. You can hear somebody laughing at something. You put your hand on the latch. You hear the bolts go across, one, and two, and three. There's another house farther on. There's somebody standing outside of that one already.",
    GRAVE: "It's very old. The stones are only stones, and nobody's cut them, and they've been stood up on their ends in a ring. There's a dip in the grass in the middle. Somebody's laid flowers all along the edge of it, and they've come out blue. You can hear digging. It's quick, and it's light, and every so often it stops, and there's a sniff.",
    TABLE: "It's dark, and it's warm, and it smells of gravy. There's a cloth hanging down on both sides, with a fringe on it as long as ropes. There are boots, two and two and two, all the way up to the end. One of them's tapping. There's a chicken leg over there that you could've made a boat out of, and there's something chewing on it.",
}
TH = "thunvald/th_"
_bare = dict(edge=[], bits=[])
_WOOD = [("th_wind_pine", 8), ("vot_fallen_log", 4)]
_STONES = [("th_runestone", 7), ("th_worn_statue", 8)]
_DROPS = [("dh_barrels", 4), ("th_barrel_and_mug", 7)]
#: eleven steps round the lane, by the clock
_ANG = [np.radians(a) for a in (122, 156, 188, 212, 236, 304, 328, 352, 24, 58)]
_STEPS = [(round(95 + 62 * np.cos(a)), round(82 + 48 * np.sin(a))) for a in _ANG]


def _glow(cx, cy, tx, ty, a, b):
    """A window's light on the snow: narrow at the sill, and wide where it gives out."""
    dx, dy = tx - cx, ty - cy
    n = (dx * dx + dy * dy) ** .5
    dx, dy = dx / n, dy / n

    def f(x, y):
        u, v = (x - cx) * dx + (y - cy) * dy, np.abs(-(x - cx) * dy + (y - cy) * dx)
        return np.minimum(np.minimum(u, b - u), a * (.45 + .75 * u / b) - v)
    return f


def _boot(cx, cy, s, up):
    """The sole of a boot, looked at from above."""
    d = -1 if up else 1

    def f(x, y):
        v = (y - cy) * d
        toe = 1 - np.sqrt(((x - cx) / (s * .52)) ** 2 + ((v - s * .42) / (s * .72)) ** 2)
        heel = 1 - np.sqrt(((x - cx) / (s * .42)) ** 2 + ((v + s * .78) / (s * .38)) ** 2)
        return np.maximum(toe, heel) * s * .5
    return f


def build(ring, grid, each):
    P = {}
    # ============================================================================================ THE OUTSIDE OF THE DOOR
    P[LANE] = dict(
        seed=2501, cfg=dict(ao=.30, depth=.60, deep_dark=.46),
        rooms={"The End of the Lane": room(lobes((95, 156, 18, 11)), "snow", edge=_WOOD), "The Lane": room(lobes((95, 82, 74, 58)), "snow", edge=_WOOD), "The Last House": room(lobes((95, 72, 26, 20)), "yard", edge=[])},
        links=[([(95, 156), (95, 174)], 12, "snow"), ([(95, 150), (95, 132)], 13, "snow")],
        pools=[], water=(TH + "glacier_ice", .9, TH + "glacier_ice", .7),
        floors={"snow": (TH + "packed_snow", .74), "yard": (TH + "packed_snow", .88), "path": (TH + "rutted_path", .80), "light": (TH + "gold_grass", 1.12), "step": (TH + "studded_slabs", 1.05), "ice": (TH + "glacier_ice", .72), "door": (TH + "red_clay", 1.12), "bolt": (TH + "iron_plates", 1.2)}, walls={"wall": (TH + "pine_needles", .46)},
        floor_shapes={"lane": ("path", lambda x, y: 4.6 - np.abs(np.sqrt(((x - 95) / 1.32) ** 2 + (y - 82) ** 2) - 34) + .8 * np.sin(np.arctan2(y - 82, x - 95) * 9)), "in": ("path", _box(95, 126, 4.6, 14)),
                      **{f"lit{i}": ("light", _glow(x, y, 95, 82, 7.4, 15)) for i, (x, y) in enumerate(_STEPS)}, **{f"step{i}": ("step", _box(x, y, 6.2, 3.0)) for i, (x, y) in enumerate(_STEPS)},
                      "mat": ("step", _box(95, 72, 17, 12)), "mat_i": ("door", _box(95, 72, 15.6, 10.6)), **{f"plank{i}": ("path", _box(95 - 11.6 + i * 5.8, 72, .35, 10.4)) for i in range(5)}, **{f"bolt{i}": ("bolt", _box(95, 65.6 + i * 6.4, 14.6, .9)) for i in range(3)}},
        glows=[("yard", (255, 200, 120), 6.0, .16)],
        dressing=[*[("th_stump_house" if i % 2 else "th_mound_door", x, y - 3 if y < 82 else y + 4, 11, "core") for i, (x, y) in enumerate(_STEPS)], *each(6, ("th_crystal_torch", 74, 60), ("th_crystal_torch", 116, 60), ("th_crystal_torch", 88, 140), ("th_crystal_torch", 102, 140))],
        chests=[(107, 156), (152, 104), (38, 104)], bosses=[(95, 128, "The One Who Knocks"), (95, 72, "The Door That's Never Been Opened")], final="The Door That's Never Been Opened", bits=[],
        effects=dict(particles={"sprites": ["p_snow"], "count": 60, "size": 0.22, "fall": 26, "wind": 5, "sway": 14, "spin": 0}),
    )
    # ============================================================================================ THE FIRST GRAVE
    P[GRAVE] = dict(
        seed=2502, cfg=dict(ao=.34, depth=.66, deep_dark=.42),
        rooms={"The Cut": room(poly((78, 152), (102, 152), (106, 166), (100, 176), (80, 176), (74, 166)), "chalk", edge=_STONES),
               "_south": room(poly((24, 84), (40, 84), (44, 108), (62, 128), (90, 134), (118, 128), (136, 108), (140, 84), (156, 84), (152, 118), (130, 142), (90, 152), (50, 142), (28, 118)), "turf", edge=_STONES),
               "_west": room(poly((24, 86), (28, 54), (48, 32), (84, 22), (84, 38), (58, 46), (44, 62), (40, 86)), "turf", edge=_STONES), "The Outer Ring": room(poly((156, 86), (152, 54), (132, 32), (96, 22), (84, 22), (84, 38), (96, 38), (122, 46), (136, 62), (140, 86)), "turf", edge=_STONES),
               "The Middle": room(lobes((90, 88, 32, 26)), "grass", edge=[("th_runestone", 7)])},
        links=[([(90, 166), (90, 178)], 12, "chalk"), ([(90, 158), (90, 142)], 13, "chalk"), ([(90, 30), (90, 66)], 13, "chalk")],
        pools=[], water=(TH + "glacier_ice", .9, TH + "glacier_ice", .7),
        floors={"chalk": (TH + "marble_sand", .86), "turf": (TH + "clover", .74), "grass": (TH + "clover", .92), "flower": (TH + "flower_turf", 1.0), "earth": (TH + "plowed", .86), "deep": (TH + "plowed", .56), "bone": (TH + "marble_sand", 1.08), "blue": (TH + "glacier_ice", .94)}, walls={"wall": (TH + "scree", .52)},
        floor_shapes={"walk": ("chalk", lambda x, y: 1.5 - np.abs(np.sqrt(((x - 90) / 1.10) ** 2 + (y - 88) ** 2) - 55) + .5 * np.sin(np.arctan2(y - 88, x - 90) * 13)), **contours("dip", [(90, 88, 26, 20)], [("flower", 1.0), ("grass", .84), ("blue", .76), ("flower", .70), ("earth", .58), ("deep", .40)], .035, 4),
                      "him": ("bone", lambda x, y: 1 - np.sqrt(((x - 90 - 1.2 * np.sin(y * .4)) / 2.6) ** 2 + ((y - 88) / 6.4) ** 2)), **heaps("dug", [("earth", 104, 52, 6), ("earth", 76, 56, 5), ("deep", 90, 49, 5), ("earth", 32, 96, 5), ("earth", 146, 72, 5)], 6)},
        glows=[("grass", (170, 210, 255), 5.0, .14), ("chalk", (230, 236, 255), 4.0, .06)],
        dressing=[*ring(("th_runestone", "th_worn_statue", "th_runestone"), 8, 90, 88, 47, 40, range(18, 360, 36)), *each(6, ("th_crystal_torch", 80, 162), ("th_crystal_torch", 100, 162))],
        chests=[(34, 112), (146, 112), (110, 98)], bosses=[(90, 44, "The Dog Who Dug It"), (90, 88, "The First One They Ever Put In")], final="The First One They Ever Put In", bits=[],
    )
    # ============================================================================================ UNDER THE TABLE
    _pairs = [(x, y, up) for y, up in ((104, False), (28, True)) for x in (28, 38, 58, 68, 138, 148, 168, 178)]
    P[TABLE] = dict(
        seed=2503,
        rooms={"Under the Cloth": room(poly((82, 138), (124, 138), (130, 150), (120, 164), (86, 164), (76, 150)), "board", edge=_DROPS), "The Near Boots": room(rect(16, 92, 190, 116, 6), "board", edge=_DROPS), "The Bones": room(lobes((103, 76, 22, 13)), "rug", edge=[]), "The Far Boots": room(rect(16, 16, 190, 54, 6), "board", edge=_DROPS)},
        links=[([(103, 152), (103, 166)], 12, "board"), ([(103, 144), (103, 108)], 13, "board"), ([(103, 98), (103, 48)], 13, "rug")],
        pools=[], water=(TH + "tarred_planks", .8, TH + "tarred_planks", .6),
        floors={"board": (TH + "tarred_planks", .96), "rug": (TH + "red_clay", .90), "rugb": (TH + "red_clay", 1.12), "gold": (TH + "gold_grass", 1.10), "sole": (TH + "tarred_planks", .60), "crumb": (TH + "carved_sand", 1.02), "gravy": (TH + "peat_bog", .90), "leg": (TH + "log_wall", 1.36), "leg_i": (TH + "log_wall", 1.06), "bone": (TH + "marble_sand", 1.12), "cloth": ("caelora/ground/cs_patchwork_rugs", .92)}, walls={"wall": (TH + "tarred_planks", .52)},
        floor_shapes={**{f"boot{i}": ("sole", _boot(x, y, 7.4, up)) for i, (x, y, up) in enumerate(_pairs)}, **{f"fringe{i}": ("cloth", _box(20 + i * 8.4, 118.4, 2.6, 3.4)) for i in range(21) if not 9 <= i <= 10}, **{f"fringe_n{i}": ("cloth", _box(20 + i * 8.4, 15.4, 2.6, 3.0)) for i in range(21)},
                      **heaps("mess", [("crumb", 84, 104, 6), ("crumb", 122, 100, 5), ("gravy", 44, 42, 9), ("gravy", 160, 44, 7), ("crumb", 24, 46, 5), ("crumb", 182, 98, 5)], 8), "runner": ("gold", lambda x, y: np.minimum(.6 - np.abs(np.abs(x - 103) - 5.2), np.minimum(y - 50, 98 - y))),
                      **petals("foot", 103, 35, 17, 13, [("gold", 1.0), ("rug", .90), ("rugb", .70)], 12, .06), "leg": ("leg", _cog(103, 35, 9.4, 8, .8, 0, .78)), "leg_i": ("leg_i", _cog(103, 35, 6.4, 1, 0, 0, .78)), "leg_ii": ("leg", _cog(103, 35, 3.4, 1, 0, 0, .78)),
                      **{f"b{i}": ("bone", _box(x, y, 6, .9, t)) for i, (x, y, t) in enumerate(((92, 72, .5), (114, 80, -.4), (96, 84, -.9), (112, 70, .9)))}},
        glows=[("rug", (255, 170, 110), 5.0, .12), ("board", (255, 190, 120), 4.0, .04)],
        dressing=[*each(6, ("th_crystal_torch", 84, 146), ("th_crystal_torch", 122, 146), ("th_crystal_torch", 82, 24), ("th_crystal_torch", 124, 24)), *each(9, ("th_barrel_and_mug", 84, 48), ("th_barrel_and_mug", 124, 106))],
        chests=[(24, 100), (182, 48), (124, 156)], bosses=[(103, 76, "The Hound Who's Had All of Them"), (103, 36, "What's Been Holding On to Their Ankles")], final="What's Been Holding On to Their Ankles", bits=[],
    )
    return P


T0A, T0B, T0C = "Somebody at the Window", "Hound That's Not Allowed In", "Cold That Stands on the Step"
T1A, T1B, T1C = "Bearer With No Handles", "Stone Off the Ring", "Owl of the First Night"
T2A, T2B, T2C = "Dropped Drumstick", "Boot That's Tapping", "Rat With a Napkin On"
TRASH = {
    LANE: [(92, 156, (T0B, T0A, T0B)), (60, 118, (T0C, T0A, T0C)), (130, 118, (T0A, T0B, T0A, T0B)), (28, 82, (T0B, T0B, T0C, T0A)), (160, 82, (T0C, T0A, T0A, T0C)), (62, 40, (T0A, T0C, T0B, T0A)), (128, 40, (T0B, T0C, T0A, T0B))],
    GRAVE: [(90, 160, (T1C, T1A, T1C)), (60, 138, (T1B, T1A, T1A)), (120, 138, (T1C, T1B, T1C, T1A)), (32, 92, (T1A, T1A, T1B, T1C)), (148, 92, (T1B, T1C, T1B, T1A)), (50, 44, (T1A, T1B, T1A, T1C)), (130, 44, (T1C, T1C, T1A, T1B))],
    TABLE: [(103, 146, (T2C, T2A, T2C)), (48, 104, (T2B, T2C, T2A)), (158, 104, (T2A, T2C, T2C, T2B)), (80, 104, (T2C, T2A, T2C, T2C)), (48, 36, (T2B, T2B, T2A, T2C)), (158, 36, (T2A, T2B, T2C, T2B))],
}
SHADES = {LANE: 0.20, GRAVE: 0.12, TABLE: 0.24}
