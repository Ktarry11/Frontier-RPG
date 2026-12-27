"""
Hand-built: Erythra's dungeon and its two caves (docs/erythra_brief.md, 27 Dec 2026).

THE WARMWORKS (200x184), level 29-30 ... it's cut into the side of the snow, and everything in it is on its way to the press
    The Loading Dock    The Tally Room  1 Foreman Nix Brisk    The Face  2 The Big Shovel    The Drying Floor (off to the side)
    The Block Store  3 The White That Got In    Her Office  4 Madam Merrick    The Press  5 What They Pressed    The Top of the Shaft (heroic only)  The Knock
THE LONG FLUE (96x156), level 27-28 ...... a chimney for a whole village, lying on its side
THE COLD CELLAR (120x112), level 28-29 ... somebody's winter store, and it's still got winter in it

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_erythra_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

WORKS, FLUE, CELLAR = "The Warmworks", "The Long Flue", "The Cold Cellar"
FLOORS = (WORKS, FLUE, CELLAR)
ABOVE = "Erythra"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {WORKS: (200, 184), FLUE: (96, 156), CELLAR: (120, 112)}
DOOR = {WORKS: (100, 183), FLUE: (46, 155), CELLAR: (60, 111)}
START = {WORKS: (100, 175), FLUE: (46, 147), CELLAR: (60, 103)}
OUTSIDE = {WORKS: (176, 112), FLUE: (186, 38), CELLAR: (26, 30)}
DESC = {
    WORKS: "It's as warm as a kitchen in here. The walls are red, and they've been cut in squares, and they're sweating. There are rails in the floor. A long way in, something very heavy comes down, and it goes up again, and everything on the shelves gives a little jump.",
    FLUE: "You climb over the edge, and you let yourself down. It's a chimney, and it's as wide as a street. It served the whole of Old Harrow. The snow pushed it over on to its side, and it's lying there underneath, and it's still drawing. You can feel the air go by you.",
    CELLAR: "There are eleven steps, and there's a shelf cut in the wall for a candle. It smells of apples. Your breath's hanging in front of you, and it doesn't go away. Somebody dug this to keep the winter in, back when there wasn't very much of it.",
}
EY = "erythra/ground/ey_"
_bare = dict(edge=[], bits=[])
_DOCK = [("vot_crate_stack", 5), ("gob_ore_cart", 5), ("cs_salvaged_blocks", 4)]
_PIPES = [("gob_pipe_tangle", 7), ("gob_boiler_tank", 7), ("gob_ore_cart", 5)]
_ICE = [("ps_ice_boulder_frozen", 6), ("ps_snow_boulder", 5), ("ey_drift", 5)]
_BLOCKS = [("cs_salvaged_blocks", 5), ("ey_boulder", 5)]
_FIRE, _DARK = "underforge/ground/uf_", "underforge/ground/uf_soot_stone"


def _steps(cx, cy, pts, *kf):
    """The same shape again, smaller, one inside another, the way that they've dug it."""
    return {f"_s{i}": room(poly(*[(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in pts]), f, **_bare) for i, (k, f) in enumerate(kf)}


_FACE = ((14, 74), (32, 64), (62, 64), (78, 76), (78, 100), (62, 114), (30, 114), (14, 102))
PLANS = {}
PLANS[WORKS] = dict(
    seed=2701,
    rooms={"The Loading Dock": room(poly((80, 154), (120, 154), (128, 166), (120, 179), (80, 179), (72, 166)), "packed", edge=_DOCK),
           "The Tally Room": room(rect(18, 132, 58, 164, 4), "boards", edge=[("bs_bookshelf", 5), ("vot_crate_stack", 5), ("uc_crate_stack", 5)]), "_mat": room(rect(28, 140, 48, 156, 2), "snow", **_bare),
           "The Face": room(poly(*_FACE), "cut", edge=[("na_scaffold_tower", 8), ("cs_lift_pulley", 5), *_BLOCKS]), **_steps(46, 89, _FACE, (.76, "deep"), (.52, "frost"), (.28, "white")),
           "The Drying Floor": room(rect(98, 84, 128, 112, 5), "boards", edge=[("cs_washing_line", 5), ("vot_crate_stack", 5)]), "_dry": room(rect(104, 90, 122, 106, 2), "soft", **_bare),
           "The Block Store": room(poly((18, 22), (34, 12), (62, 14), (74, 28), (68, 44), (46, 50), (24, 44)), "packed", edge=_ICE), "_in2": room(lobes((40, 30, 21, 14), (56, 24, 12, 7), (50, 38, 10, 7)), "frost", **_bare), "_in": room(lobes((36, 29, 17, 11), (51, 24, 11, 5), (46, 36, 7, 5), (62, 23, 5, 3)), "white", **_bare),
           "Her Office": room(rect(98, 12, 136, 44, 4), "boards", edge=[("bs_bookshelf", 5), ("sm_bookshelf", 6), ("uf_forge_lantern", 4)]), "_rug": room(rect(107, 20, 127, 36, 3), "rug", **_bare),
           "The Press": room(poly((146, 74), (158, 64), (178, 64), (190, 76), (190, 106), (178, 118), (156, 118), (144, 104)), "brick", edge=_PIPES), "_ring": room(lobes((167, 90, 18, 16)), "grate", **_bare), "_plate": room(lobes((167, 90, 14, 12)), "iron", **_bare),
           "The Top of the Shaft": room(lobes((164, 154, 22, 15)), "snow", edge=[("ey_chain", 5), ("ey_boulder", 5)]), "_sky": room(lobes((164, 154, 14, 9)), "soft", **_bare), "_mark": room(lobes((164, 154, 5, 3.4)), "iron", **_bare)},
    links=[([(100, 172), (100, 182)], 13, "packed"), ([(80, 164), (54, 150)], 11, "packed"), ([(38, 136), (40, 110)], 12, "packed"), ([(74, 92), (102, 98)], 11, "packed"), ([(44, 68), (46, 46)], 12, "packed"), ([(68, 30), (102, 28)], 11, "boards"), ([(132, 32), (150, 46), (164, 70)], 12, "brick"), ([(168, 114), (166, 142)], 9, "deep")],
    pools=[(167, 82, 9, 5, 0)], water=(EY + "deep", 1.0, EY + "deep", .7), solid_pools=1.0,
    floors={"packed": (EY + "soft", .74), "cut": (EY + "snow", .74), "snow": (EY + "snow", .9), "soft": (EY + "soft", .95), "deep": (EY + "deep", .9), "frost": (EY + "frost", .9), "white": (EY + "white", .82), "iron": (EY + "iron", 1.1), "boards": ("round_road/ground/rr_floorboards", .92), "rug": (EY + "deep", .8), "brick": (_DARK, 1.15), "grate": (_FIRE + "forge_grate", .6)}, walls={"wall": (EY + "wall", .62)},
    glows=[("grate", (255, 120, 60), 6.0, .2), ("pool", (255, 90, 80), 6.0, .4), ("soft", (255, 170, 150), 6.0, .1), ("white", (170, 210, 255), 5.0, .1), ("boards", (255, 190, 110), 4.0, .16), ("packed", (255, 130, 110), 4.0, .12)],
    bosses=[(38, 148, "Foreman Nix Brisk, Paid by the Ton"), (46, 89, "The Big Shovel"), (44, 30, "The White That Got In"), (117, 28, "Madam Merrick, Who Owns the Warm"), (167, 100, "What They Pressed"), (164, 154, "The Knock")], final="What They Pressed",
    dressing=[("cv_court_desk", 117, 18, 5, "core"), ("cv_court_desk", 30, 138, 5, "core"), *each(8, ("uf_hammer_press", 152, 86), ("uf_hammer_press", 182, 86)), *each(5, ("gob_ore_cart", 90, 160), ("gob_ore_cart", 110, 160), ("ps_ice_boulder_frozen", 34, 22))], bits=[], chests=[(114, 98), (22, 158), (180, 148)],
)
PLANS[FLUE] = dict(
    seed=2702,
    rooms={"The Hearth": room(poly((32, 126), (60, 126), (66, 138), (58, 150), (34, 150), (28, 138)), "brick", edge=[("gob_pipe_tangle", 6), ("ey_chimney", 5)]), "_ash": room(lobes((46, 138, 10, 7)), "ash", **_bare),
           "The Smoke Shelf": room(poly((8, 88), (26, 80), (44, 86), (46, 102), (30, 112), (12, 106)), "soot", edge=[("ey_chimney_stone", 5), ("ey_boulder", 4)]), "The Swept Bit": room(rect(58, 92, 86, 114, 4), "brick", edge=[("vot_crate_stack", 5), ("ey_chimney", 5)]),
           "The Bend": room(poly((48, 52), (70, 46), (86, 56), (84, 72), (64, 78), (48, 68)), "soot", edge=[("ey_chimney", 6), ("ey_boulder", 4)]), "_fallen": room(lobes((68, 61, 11, 8)), "snow", **_bare),
           "The Pot": room(lobes((38, 22, 26, 15)), "soot", edge=[("ey_chimney_stone", 6), ("ey_drift", 5)]), "_pot": room(lobes((38, 22, 17, 10)), "ash", **_bare), "_light": room(lobes((38, 21, 8, 5)), "soft", **_bare)},
    links=[([(46, 144), (46, 154)], 11, "brick"), ([(36, 130), (28, 108)], 10, "soot"), ([(58, 132), (70, 110)], 9, "brick"), ([(74, 96), (72, 72)], 9, "brick"), ([(42, 94), (56, 72)], 10, "soot"), ([(54, 52), (44, 34)], 10, "soot")],
    pools=[], water=(EY + "deep", 1.0, EY + "deep", .7), floors={"brick": ("round_road/ground/rr_floorboards", .45), "soot": (_DARK, .95), "ash": (_FIRE + "hearth_ash", .9), "snow": (EY + "snow", .9), "soft": (EY + "soft", .85)}, walls={"wall": (_DARK, .5)},
    glows=[("soft", (255, 170, 150), 8.0, .22), ("snow", (255, 130, 120), 6.0, .12), ("ash", (255, 120, 60), 4.0, .16), ("brick", (255, 140, 70), 4.0, .14)], bosses=[(38, 22, "Soot That Won't Settle")], final="Soot That Won't Settle", fixed_spawns=False, dressing=[], bits=[], chests=[(80, 106), (14, 98)],
)
PLANS[CELLAR] = dict(
    seed=2703,
    rooms={"The Eleven Steps": room(rect(48, 80, 72, 106, 4), "stone", edge=[("vot_crate_stack", 5)]), "_a": room(rect(52, 88, 68, 91, .3), "white", **_bare), "_b": room(rect(52, 95, 68, 98, .3), "white", **_bare), "The Apple Racks": room(rect(12, 48, 44, 76, 4), "boards", edge=[("bs_bookshelf", 5), ("vot_crate_stack", 5), ("bs_barrel_cluster", 5)]),
           "The Hams": room(rect(76, 48, 108, 76, 4), "stone", edge=[("bs_barrel_cluster", 5), ("ps_ice_boulder_frozen", 6), ("cs_lift_pulley", 5)]), "_rime": room(lobes((92, 62, 10, 8)), "white", **_bare),
           "The Back Wall": room(poly((26, 14), (46, 7), (76, 7), (96, 15), (94, 32), (74, 40), (46, 40), (26, 32)), "frost", edge=[("ps_ice_boulder_frozen", 7), ("ps_snow_boulder", 5), ("bs_barrel_cluster", 5)]), "_wind": room(lobes((61, 23, 22, 10)), "white", **_bare), "_hole": room(lobes((61, 21, 7, 4)), "pale", **_bare)},
    links=[([(60, 100), (60, 110)], 11, "stone"), ([(52, 86), (34, 68)], 10, "stone"), ([(68, 86), (86, 68)], 10, "stone"), ([(28, 52), (40, 30)], 10, "frost"), ([(92, 52), (82, 30)], 10, "frost")],
    pools=[], water=(EY + "frost", 1.0, EY + "frost", .8), floors={"stone": (EY + "frost", .62), "boards": ("round_road/ground/rr_floorboards", .7), "frost": (EY + "frost", .95), "white": (EY + "white", .84), "pale": (EY + "white", 1.05)}, walls={"wall": (EY + "wall_white", .55)},
    glows=[("white", (170, 210, 255), 5.0, .1), ("pale", (220, 240, 255), 7.0, .2), ("boards", (255, 190, 110), 4.0, .16)], bosses=[(61, 24, "Old January")], final="Old January", fixed_spawns=False, dressing=[], bits=[], chests=[(18, 56), (102, 70)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
SH, PR, ST, WH = "Company Shoveler", "Press-Hand", "Steam Off the Press", "White in the Works"
TRASH = {WORKS: [(90, 162, 29, (PR, SH, PR)), (112, 170, 29, (PR, PR, SH, PR)), (66, 156, 29, (SH, PR, SH)), (48, 158, 29, (PR, PR, SH, PR)), (38, 122, 29, (SH, SH, PR, SH)), (26, 78, 29, (SH, SH, PR, SH)), (64, 102, 29, (PR, SH, PR, SH)), (90, 96, 29, (PR, PR, ST, PR)), (112, 90, 29, (ST, PR, ST, PR)), (46, 56, 29, (WH, SH, WH)),
                 (28, 40, 30, (WH, WH, WH, WH)), (62, 20, 30, (WH, WH, SH, WH)), (84, 30, 30, (WH, PR, WH, PR)), (142, 38, 30, (ST, PR, ST, SH)), (158, 56, 30, (ST, ST, SH, ST)), (152, 104, 30, (ST, PR, ST, SH, ST)), (182, 74, 30, (ST, SH, ST, SH))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_STEAM = {"sprites": ["p_ember"], "count": 14, "size": 0.3, "fall": -8, "wind": 1, "sway": 10, "spin": 0}
_SLUG = {WORKS: "works", FLUE: "flue", CELLAR: "cellar"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="erythra_" + _s, baked=f"assets/tiles/erythra/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .16}, **({} if _f == CELLAR else dict(particles=_STEAM))))
KIT = CaveKit("erythra_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
