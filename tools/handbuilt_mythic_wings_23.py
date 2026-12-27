"""
Hand-built: the Long Evening's mythic wing (docs/mythic_design.md, 27 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE COLD SHELVES (196x172). It's where she kept the ones that nobody'd bid for. It's all shelves, and every jar on them has come open, and there's a pool of somebody's evening round each one.
    The Receiving Room    The Long Aisle    Wet Weather (1 The Week Nobody Went Out)    The Odd Lots (off to the side)    The Whole Collection (2 The Two Hundred and Six)
"""
from tools.cave_kit import contours, heaps, lobes, petals, poly, rect, room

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


def build(ring, grid, each):
    return {SHELVES: dict(
        seed=2301,
        rooms={"The Receiving Room": room(rect(16, 142, 46, 167, 4), "boards", edge=_RACK), "The Long Aisle": room(rect(52, 112, 150, 134, 3), "boards", edge=_RACK), **{f"_plank{k}": room(rect(64 + k * 16, 113, 65.4 + k * 16, 133, .3), "dark", **_bare) for k in range(6)},
               "Wet Weather": room(poly((144, 66), (164, 58), (182, 68), (184, 92), (168, 104), (146, 98), (138, 82)), "teal", edge=_HILL), "The Odd Lots": room(rect(18, 74, 56, 100, 4), "boards", edge=_RACK), "The Whole Collection": room(lobes((74, 34, 50, 27)), "carmine", edge=_HILL), **{f"_c{f}": room(rect(74 + i, 34, 75 + i, 35), f, **_bare) for i, f in enumerate(("tangerine", "gold", "cream", "rose", "violet", "night", "bright"))}},
        links=[([(30, 158), (30, 170)], 12, "boards"), ([(40, 150), (62, 128)], 11, "boards"), ([(142, 118), (158, 98)], 12, "teal"), ([(66, 116), (46, 94)], 10, "boards"), ([(146, 74), (118, 50)], 13, "carmine")],
        pools=[], water=(AR + "teal", 1.0, AR + "teal", .7),
        floors={**{c: (AR + c, .84) for c in ("rose", "cream", "tangerine", "carmine", "violet", "gold", "teal")}, "bright": (AR + "gold", .98), "night": (AR + "night", .7), "boards": ("round_road/ground/rr_floorboards", .62), "dark": ("round_road/ground/rr_floorboards", .42)}, walls={"wall": (AR + "wall_night", .6)},
        floor_shapes={
            **heaps("spilt", [r for (x, y, a, rim, mid, dot) in ((58, 123, 4.8, "rose", "cream", "gold"), (73, 118, 4.0, "gold", "bright", "cream"), (88, 128, 4.8, "teal", "cream", "violet"), (104, 119, 4.4, "violet", "rose", "cream"), (120, 127, 5.2, "tangerine", "gold", "bright"), (138, 121, 5.4, "carmine", "rose", "cream"),
                                                               (24, 150, 3.8, "gold", "cream", "rose"), (38, 157, 4.0, "violet", "teal", "cream"), (37, 87, 10, "rose", "gold", "cream"), (27, 80, 4.0, "teal", "violet", "cream"), (48, 94, 4.0, "carmine", "tangerine", "gold")) for r in ((rim, x, y, a), (mid, x, y, a * .66), (dot, x, y, a * .34))], 3),
            **contours("rain", [(158, 78, 15, 12), (168, 86, 14, 11)], [("violet", 1.26), ("teal", 1.12), ("cream", 1.02), ("violet", .96), ("teal", .80), ("cream", .70), ("violet", .64), ("teal", .48), ("cream", .30)], .08, 5),
            **petals("sky", 74, 34, 50, 27, [("tangerine", .93), ("gold", .84), ("cream", .75), ("tangerine", .71), ("rose", .64), ("cream", .56), ("violet", .52), ("rose", .45), ("teal", .40), ("cream", .33), ("night", .30), ("violet", .20), ("bright", .16)], 14, .035),
        },
        glows=[("bright", (255, 214, 120), 8.0, .13), ("gold", (255, 200, 110), 4.0, .09), ("rose", (255, 150, 150), 4.0, .09), ("teal", (150, 230, 210), 4.0, .06), ("cream", (255, 226, 190), 4.0, .04)],
        dressing=[*each(5, ("bs_bookshelf", 70, 116), ("bs_bookshelf", 96, 116), ("bs_bookshelf", 128, 116)), *each(3, ("ar_jars", 82, 122), ("ar_jars", 112, 130), ("ar_jars", 130, 117)), *each(7, ("ar_hoodoo", 40, 34), ("ar_hoodoo", 106, 26), ("ar_spire", 74, 16), ("ar_hoodoo", 62, 52), ("ar_hoodoo", 174, 90)), *each(4, ("bs_bookshelf", 28, 90), ("ar_boulder", 90, 54))],
        chests=[(24, 80), (144, 130), (112, 28)], bosses=[(150, 82, "The Week Nobody Went Out"), (74, 34, "The Two Hundred and Six")], final="The Two Hundred and Six", bits=[],
        effects=dict(particles={"sprites": ["p_ember"], "count": 26, "size": 0.26, "fall": 6, "wind": 1, "sway": 14, "spin": 0}),
    )}


JAR, LOT, PROWL = "Evening With the Lid Off", "Unsold Lot", "What Keeps the Shelves"
TRASH = {SHELVES: [(28, 148, (JAR, LOT, JAR)), (64, 124, (JAR, PROWL, JAR, LOT)), (92, 122, (LOT, JAR, LOT, JAR)), (124, 122, (PROWL, JAR, PROWL, LOT)), (38, 88, (LOT, LOT, PROWL, JAR)), (150, 108, (JAR, PROWL, LOT, JAR)), (128, 58, (PROWL, LOT, PROWL, JAR)), (104, 38, (JAR, LOT, JAR, PROWL, LOT))]}
SHADES = {SHELVES: 0.16}
