"""
Hand-built: the Long Evening's mythic wing (docs/mythic_design.md, 27 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE COLD SHELVES (196x172). It's where she kept the ones that nobody'd bid for. It's all shelves, and every jar on them has come open, and there's a pool of somebody's evening round each one.
    The Receiving Room    The Long Aisle    Wet Weather (1 The Week Nobody Went Out)    The Odd Lots (off to the side)    The Whole Collection (2 The Two Hundred and Six)
"""
from tools.cave_kit import lobes, poly, rect, room

SHELVES = "The Long Evening: The Cold Shelves"
FLOORS = (SHELVES,)
OUTSIDE = {"The Long Evening": ("The Long Evening", (161, 98), (161, 104))}
SLUG = {SHELVES: "shelves"}
SIZE = {SHELVES: (196, 172)}
DOOR = {SHELVES: (30, 171)}
START = {SHELVES: (30, 163)}
DESC = {SHELVES: "It's cold, and it goes back a long way. There are shelves on both sides, right up into the dark, and every lid's come off. There's a rose light lying on the boards by your foot, and there's a gold one a yard on, and a green one after that. They're all saying something. It takes you a moment to hear that it's 'good night'."}
AR = "arrebol/ground/ar_"
_bare = dict(edge=[], bits=[])
_RACK = [("bs_bookshelf", 5), ("ar_jars", 3), ("vot_crate_stack", 5)]
_HILL = [("ar_hoodoo", 7), ("ar_boulder", 5), ("ar_rock", 6)]


def _spilled(rows):
    """Somebody's evening on the floor: a ring of the one color, and the best of it in the middle."""
    out = {}
    for i, (x, y, r, rim, mid) in enumerate(rows):
        out[f"_sp{i}"] = room(lobes((x, y, r, r * .66)), rim, **_bare)
        out[f"_sq{i}"] = room(lobes((x + .4, y, r * .56, r * .38)), mid, **_bare)
    return out


def _rings(cx, cy, rx, ry, *floors):
    return {f"_ring{i}": room(lobes((cx, cy, rx * k, ry * k)), f, **_bare) for i, (k, f) in enumerate(floors)}


def build(ring, grid, each):
    return {SHELVES: dict(
        seed=2301,
        rooms={"The Receiving Room": room(rect(16, 142, 46, 167, 4), "boards", edge=_RACK), "The Long Aisle": room(rect(52, 112, 150, 134, 3), "boards", edge=_RACK), **{f"_plank{k}": room(rect(64 + k * 16, 113, 65.4 + k * 16, 133, .3), "dark", **_bare) for k in range(6)},
               **_spilled([(58, 123, 4.4, "rose", "cream"), (73, 118, 4.0, "gold", "bright"), (88, 128, 4.6, "teal", "cream"), (104, 119, 4.2, "violet", "rose"), (120, 127, 4.8, "tangerine", "gold"), (138, 121, 5.0, "carmine", "rose"), (24, 150, 3.6, "gold", "cream"), (38, 157, 3.8, "violet", "teal")]),
               "Wet Weather": room(poly((144, 66), (164, 58), (182, 68), (184, 92), (168, 104), (146, 98), (138, 82)), "teal", edge=_HILL), "_w1": room(lobes((162, 81, 17, 14)), "violet", **_bare), "_w2": room(lobes((162, 81, 12, 9.6)), "teal", **_bare), "_w3": room(lobes((162, 81, 7, 5.4)), "cream", **_bare),
               "The Odd Lots": room(rect(18, 74, 56, 100, 4), "boards", edge=_RACK), "_odd": room(lobes((37, 87, 11, 7)), "rose", **_bare), "_odd2": room(lobes((37, 87, 6, 3.8)), "gold", **_bare),
               "The Whole Collection": room(lobes((74, 34, 50, 27)), "carmine", edge=_HILL), **_rings(74, 34, 50, 27, (.88, "tangerine"), (.77, "gold"), (.66, "cream"), (.56, "rose"), (.46, "violet"), (.36, "teal"), (.26, "night"), (.13, "bright"))},
        links=[([(30, 158), (30, 170)], 12, "boards"), ([(40, 150), (62, 128)], 11, "boards"), ([(142, 118), (158, 98)], 12, "teal"), ([(66, 116), (46, 94)], 10, "boards"), ([(146, 74), (118, 50)], 13, "carmine")],
        pools=[], water=(AR + "teal", 1.0, AR + "teal", .7),
        floors={**{c: (AR + c, .84) for c in ("rose", "cream", "tangerine", "carmine", "violet", "gold", "teal")}, "bright": (AR + "gold", 1.2), "night": (AR + "night", .7), "boards": ("round_road/ground/rr_floorboards", .62), "dark": ("round_road/ground/rr_floorboards", .42)}, walls={"wall": (AR + "wall_night", .6)},
        glows=[("bright", (255, 214, 120), 8.0, .36), ("gold", (255, 200, 110), 4.0, .22), ("rose", (255, 150, 150), 4.0, .18), ("teal", (150, 230, 210), 4.0, .14), ("violet", (190, 140, 255), 4.0, .16), ("cream", (255, 226, 190), 4.0, .12)],
        dressing=[*each(5, ("bs_bookshelf", 70, 116), ("bs_bookshelf", 96, 116), ("bs_bookshelf", 128, 116)), *each(3, ("ar_jars", 82, 122), ("ar_jars", 112, 130), ("ar_jars", 130, 117))],
        chests=[(24, 80), (144, 130), (112, 28)], bosses=[(162, 80, "The Week Nobody Went Out"), (74, 34, "The Two Hundred and Six")], final="The Two Hundred and Six", bits=[],
        effects=dict(particles={"sprites": ["p_ember"], "count": 26, "size": 0.26, "fall": 6, "wind": 1, "sway": 14, "spin": 0}),
    )}


JAR, LOT, PROWL = "Evening With the Lid Off", "Unsold Lot", "What Keeps the Shelves"
TRASH = {SHELVES: [(28, 148, (JAR, LOT, JAR)), (64, 124, (JAR, PROWL, JAR, LOT)), (92, 122, (LOT, JAR, LOT, JAR)), (124, 122, (PROWL, JAR, PROWL, LOT)), (38, 88, (LOT, LOT, PROWL, JAR)), (150, 108, (JAR, PROWL, LOT, JAR)), (128, 58, (PROWL, LOT, PROWL, JAR)), (104, 38, (JAR, LOT, JAR, PROWL, LOT))]}
SHADES = {SHELVES: 0.16}
