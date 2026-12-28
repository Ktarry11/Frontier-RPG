"""
Hand-built: Tordenvik's dungeon and its two caves (docs/tordenvik_brief.md, 27 Dec 2026).

THE JAR HOUSE (208x220), level 60 ........ six hundred years of lightning, on shelves, with the year on
    The Loading Floor   The Bottling Room  1 the Bottler   The First Shelves  2 Old Crackle   The Long Shelves  3 Flash, and After
    The Mast Room  4 the Mast   The Cloud Door  5 the Storm Queen   The Empties (heroic only)
WHERE IT WENT IN (132x120), level 60 ..... under the Glass Wood, and it's all roots, and the roots are glass
WHERE THE THUNDER GOES (128x112), level 60 it's got to go somewhere

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_tordenvik_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import math

import numpy as np

from tools.cave_kit import CaveKit, contours, lobes, poly, rect, room
from tools.deep_layouts import relay

JARS, WENTIN, THUNDER = "The Jar House", "Where It Went In", "Where the Thunder Goes"
FLOORS = (JARS, WENTIN, THUNDER)
ABOVE = "Tordenvik"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {JARS: (208, 220), WENTIN: (132, 120), THUNDER: (128, 112)}
DOOR = {JARS: (104, 219), WENTIN: (66, 119), THUNDER: (64, 111)}
START = {JARS: (104, 211), WENTIN: (66, 111), THUNDER: (64, 103)}
OUTSIDE = {JARS: (226, 32), WENTIN: (236, 196), THUNDER: (48, 176)}
DESC = {
    JARS: "You can hear it before you're in the door. It's a hum. It's shelves, and they go up into the dark, and every shelf's got a row of jars on it as big as barrels, and every one of the jars has got a light in it. They're labeled. They've got the year, and the field. You go down between them, and they get a bit brighter as you go past, one after the other, as if they were turning round to look.",
    WENTIN: "It went in at the top of the wood, a hundred years ago, and it was in a hurry. It's a tunnel, and it's glass. It goes off in every direction, and it gets thinner, and it's got all the little hairs on it like a root. You put your hand on the wall. There's something still in there, a very long way off, going round and round.",
    THUNDER: "You see the flash, and you wait, and you hear the bang. And then where does it go? It comes in here. It rolls down between the black pillars, and it goes round the back, and it lies down. There's a lot of it. It's all muttering. You'd better not drop anything.",
}
TH, FE, SKY, UF = "thunvald/th_", "feralas/ground/fe_", "sky/ground/", "underforge/ground/"
_JARS = [("sc_barrel_rack", 5), ("cs_storm_rod", 6), ("sc_crates_small", 4)]
_ROCK = [("cs_salvaged_blocks", 5), ("ent_side_standing_stones_a", 5), ("cs_salvaged_blocks", 4)]
_GLASS = [("pt_glass_blue", 5), ("cs_crystal_tree_blue", 8), ("pt_glass_blue", 4)]


def _disc(cx, cy, r, hole=0.0, flat=.84):
    def f(x, y):
        d = np.sqrt((x - cx) ** 2 + ((y - cy) / flat) ** 2)
        return np.minimum(r - d, d - hole) if hole else r - d
    return f


def _shelves(x0, x1, y0, n, gap, wide=.9):
    def f(x, y):
        v = y - y0
        k = np.abs(np.mod(v + gap * .5, gap) - gap * .5)
        return np.minimum(wide - k, np.minimum(np.minimum(x - x0, x1 - x), np.minimum(v + wide, (n - 1) * gap + wide - v)))
    return f


def _forked(cx, cy, arms, reach, wide=.8, seed=1, flat=.84):
    """It comes down in the middle, and it goes looking for the way out."""
    segs = []

    def go(x, y, a, n, w, depth, s):
        for k in range(3):
            a2 = a + math.sin(s * 12.9 + k * 7.3) * .5
            x2, y2 = x + math.cos(a2) * n / 3, y + math.sin(a2) * n / 3 * flat
            segs.append((x, y, x2, y2, w * (1 - k * .22)))
            x, y = x2, y2
            if depth and k:
                for t in (-1, 1):
                    if (s + k + t) % 3:
                        go(x, y, a + t * .7, n * .5, w * .55, depth - 1, s * 3 + k + t + 2)
    for i in range(arms):
        go(cx, cy, i * 2 * math.pi / arms + .4, reach, wide, 1, seed + i)

    def f(x, y):
        out = np.full(np.shape(x), -9.0)
        for (ax, ay, bx, by, w) in segs:
            dx, dy = bx - ax, by - ay
            t = np.clip(((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy + 1e-6), 0, 1)
            out = np.maximum(out, w - np.hypot(x - ax - t * dx, y - ay - t * dy))
        return out
    return f


def _hexes(cx, cy, r, size=3.0, lead=.26):
    """Six-sided, all of them: it's only the lines between."""
    def f(x, y):
        u, v = (x - cx) / size, (y - cy) / (size * .84)
        q, s = u * 2 / 3, -u / 3 + v * math.sqrt(3) / 3
        z = -q - s
        rq, rs, rz = np.round(q), np.round(s), np.round(z)
        dq, ds, dz = np.abs(rq - q), np.abs(rs - s), np.abs(rz - z)
        rq = np.where((dq > ds) & (dq > dz), -rs - rz, rq)
        rs = np.where((ds >= dq) & (ds > dz), -rq - rz, rs)
        a, b = q - rq, s - rs
        edge = np.maximum(np.maximum(np.abs(a - b), np.abs(a + 2 * b)), np.abs(2 * a + b))
        return np.minimum((edge - .5 * 2 + lead) * size * .6, r - np.hypot(x - cx, (y - cy) / .84))
    return f


PLANS = {}
PLANS[JARS] = dict(
    seed=12151,
    rooms={"The Loading Floor": room(rect(84, 194, 124, 212, 3), "plank", edge=_JARS), "The Bottling Room": room(lobes((38, 162, 24, 20)), "stone", edge=_JARS), "The First Shelves": room(rect(146, 138, 192, 178, 5), "plank", edge=_JARS), "The Long Shelves": room(rect(72, 92, 136, 146, 5), "plank", edge=_JARS), "The Mast Room": room(lobes((36, 88, 24, 22)), "iron", edge=_JARS), "The Empties": room(rect(156, 60, 194, 98, 4), "stone", edge=[("sc_crates_small", 4), ("dh_barrels", 5), ("sc_crates_small", 5)]), "The Cloud Door": room(lobes((104, 40, 38, 26)), "rock", edge=_ROCK)},
    links=[([(104, 208), (104, 219)], 13, "plank"), ([(90, 198), (54, 176)], 11, "plank"), ([(118, 198), (152, 170)], 11, "plank"), ([(104, 196), (104, 144)], 11, "plank"), ([(56, 156), (76, 132)], 11, "stone"), ([(150, 148), (132, 130)], 11, "plank"), ([(76, 106), (56, 94)], 11, "iron"), ([(132, 104), (160, 86)], 11, "stone"), ([(104, 96), (104, 62)], 14, "rock"), ([(46, 70), (74, 50)], 10, "rock")],
    pools=[], water=(FE + "sea_mid", 1.0, TH + "river_stones", .8),
    floors={"plank": (TH + "tarred_planks", 1.42), "stone": (TH + "river_stones", .84), "iron": (TH + "iron_plates", 1.12), "rock": (TH + "basalt", 1.36), "shelf": (TH + "log_wall", 1.10), "jar": (SKY + "vy_lightning_glass_clean", 1.3), "scorch": (UF + "uf_storm_scorch", 1.12), "slab": (TH + "studded_slabs", 1.05), "cloud": (UF + "uf_storm_void", 1.35), "coil": (TH + "block_wall", 1.2)}, walls={"wall": (TH + "log_wall", .56)},
    floor_shapes={"sh1": ("shelf", _shelves(150, 188, 146, 5, 6.4)), "sh2": ("shelf", _shelves(76, 96, 98, 7, 7.0)), "sh3": ("shelf", _shelves(112, 132, 98, 7, 7.0)), "vat": ("slab", _disc(38, 162, 12, 9.6)), "vat2": ("jar", _disc(38, 162, 8.4)), "ring": ("coil", _disc(36, 88, 17, 15.4)), "ring2": ("coil", _disc(36, 88, 9, 7.8)), "burn": ("scorch", _disc(36, 88, 6.6)),
                  "fork": ("jar", _forked(104, 42, 7, 25, .9, 3)), "door": ("cloud", lambda x, y: np.minimum(26 - y + 1.6 * np.sin(x * .35), 30 - np.abs(x - 104))), "sill": ("slab", lambda x, y: np.minimum(1.0 - np.abs(y - 27.4 - 1.6 * np.sin(x * .35)), 30 - np.abs(x - 104)))},
    glows=[("rock", (150, 190, 255), 5.0, .14), ("iron", (255, 200, 130), 4.0, .06)],
    bosses=[(38, 164, "The Bottler"), (168, 160, "Old Crackle, In Since the First Year"), (104, 122, "Flash, and After"), (36, 90, "The Mast That's Had Enough"), (104, 46, "The Storm Queen, Come for Her Children"), (175, 80, "The Quiet Afterward")], final="The Storm Queen, Come for Her Children",
    dressing=[("cs_storm_rod", x, y, 7, "core") for x, y in ((90, 196), (118, 196), (22, 152), (54, 172), (82, 60), (126, 60))] + [("sc_street_lamp", 84, 144, 6, "core"), ("sc_street_lamp", 124, 144, 6, "core"), ("sc_freight_sledge", 116, 204, 6, "core"), ("vy_lightning_spire", 36, 80, 14, "core"), ("vy_lightning_spire", 74, 44, 12, "core"), ("vy_lightning_spire", 134, 44, 12, "core"), ("sc_crates_small", 188, 90, 5, "core"), ("sc_loom", 164, 70, 5, "core")], bits=[], chests=[(20, 176), (186, 172), (18, 76)],
)
PLANS[WENTIN] = dict(
    seed=12152,
    rooms={"The Way It Went": room(lobes((66, 100, 16, 11)), "dirt", edge=_GLASS), "The Left Root": room(lobes((28, 68, 14, 14)), "dirt", edge=_GLASS), "The Right Root": room(lobes((104, 66, 14, 14)), "dirt", edge=_GLASS), "Under the Oak": room(lobes((66, 36, 29, 22)), "glass", edge=_GLASS)},
    links=[([(66, 106), (66, 119)], 12, "dirt"), ([(54, 96), (34, 78)], 11, "dirt"), ([(78, 96), (98, 76)], 11, "dirt"), ([(66, 94), (66, 54)], 10, "glass"), ([(34, 58), (46, 46)], 10, "glass"), ([(98, 56), (86, 46)], 10, "glass")],
    pools=[], water=(FE + "sea_mid", 1.0, TH + "river_stones", .8), floors={"dirt": (FE + "loam_roots", .92), "glass": (TH + "basalt", 1.05), "vein": (SKY + "vy_lightning_glass_clean", 1.35), "root": (TH + "glacier_ice", 1.05)}, walls={"wall": (FE + "loam_roots", .56)},
    floor_shapes={"fork": ("vein", _forked(66, 38, 9, 27, 1.0, 5)), "r1": ("root", _forked(28, 68, 5, 12, .5, 2)), "r2": ("root", _forked(104, 66, 5, 12, .5, 7)), "r3": ("root", _forked(66, 100, 5, 13, .5, 11)), "trunk": ("root", _disc(66, 38, 5))},
    glows=[("glass", (160, 214, 255), 5.0, .22)], bosses=[(66, 42, "The Oak That's All Glass")], final="The Oak That's All Glass", fixed_spawns=False, dressing=[("cs_crystal_tree_blue", 44, 30, 9, "core"), ("cs_crystal_tree_blue", 88, 30, 9, "core")], bits=[], chests=[(20, 74), (112, 72)],
)
PLANS[THUNDER] = dict(
    seed=12153,
    rooms={"The Front Step": room(lobes((64, 92, 16, 11)), "rock", edge=_ROCK), "The First Echo": room(lobes((100, 64, 16, 14)), "rock", edge=_ROCK), "The Second Echo": room(lobes((26, 60, 14, 13)), "rock", edge=_ROCK), "Where It Lies Down": room(lobes((64, 32, 31, 20)), "rock", edge=_ROCK)},
    links=[([(64, 98), (64, 111)], 12, "rock"), ([(76, 88), (94, 74)], 11, "rock"), ([(52, 88), (32, 70)], 11, "rock"), ([(96, 52), (84, 42)], 11, "rock"), ([(32, 50), (44, 40)], 11, "rock")],
    pools=[], water=(FE + "sea_mid", 1.0, TH + "river_stones", .8), floors={"rock": (TH + "basalt", 1.40), "line": (TH + "basalt", .60), "ring": (TH + "river_stones", 1.1)}, walls={"wall": (TH + "basalt", .74)},
    floor_shapes={"hex": ("line", _hexes(64, 60, 90, 3.4, .20)), **contours("roll", [(64, 33, 21, 12)], [("ring", 1.0), ("rock", .86), ("ring", .56), ("rock", .42)], .08, 6)},
    glows=[("rock", (170, 180, 230), 4.0, .08)], bosses=[(64, 36, "The One Who Comes After")], final="The One Who Comes After", fixed_spawns=False, dressing=[("th_gong", 52, 90, 6, "core"), ("th_gong", 76, 90, 6, "core")], bits=[], chests=[(108, 70), (18, 64)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
JT, SP, LB, WH = "Jar With Legs", "Shelf-Spark", "Labeler on the Night Shift", "Wire Hound"
TRASH = {JARS: [(94, 202, (LB, WH, LB)), (114, 200, (SP, LB, SP)), (72, 188, (SP, SP, LB)), (136, 184, (JT, SP, JT)), (28, 170, (LB, LB, SP)), (50, 154, (LB, WH, LB)), (158, 170, (JT, JT, SP)), (182, 148, (SP, SP, SP, SP)), (156, 144, (JT, SP, JT)), (104, 172, (WH, WH, LB)), (66, 144, (JT, JT, JT)), (84, 112, (SP, JT, SP)), (122, 112, (SP, JT, SP)), (104, 102, (WH, LB, WH)),
                (64, 98, (LB, JT, LB)), (24, 78, (WH, WH, WH)), (48, 80, (JT, LB, JT)), (146, 96, (SP, JT, SP)), (166, 70, (JT, JT, JT, JT)), (104, 76, (SP, WH, SP, SP)), (60, 60, (SP, JT, SP)), (82, 34, (SP, SP, SP)), (126, 34, (SP, SP, SP))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {JARS: dict(shade={"layer": "shade_cave_vignette", "strength": .14}, weather=[{"layer": "atm_golden_motes", "strength": .18, "floor": .08, "tile": 14, "speed": (0, -4)}]), WENTIN: dict(shade={"layer": "shade_cave_vignette", "strength": .16}), THUNDER: dict(shade={"layer": "shade_cave_vignette", "strength": .18}, weather=[{"layer": "atm_waterfall_mist", "strength": .12, "floor": .05, "tile": 16, "speed": (3, 0)}])}
_SLUG = {JARS: "jarhouse", WENTIN: "wentin", THUNDER: "thundergoes"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="tordenvik_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("tordenvik_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
