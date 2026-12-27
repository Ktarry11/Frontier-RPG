"""
Hand-built: Arrebol's quarry and its two caves (docs/arrebol_brief.md, 27 Dec 2026).

THE LONG EVENING (190x188), level 24 ..... they've dug straight down through the evenings, and every floor of it's older than the last
    The Adit    The Tally Yard  1 Gangmaster Ulick Sorrell    The Gold Face  2 The Afternoon, Let Out    The Riddle  3 The Riddling Engine
    The Salon   4 Lady Honoria Ashlar    The Black Seam  5 The Night Underneath    The Top Step (heroic only)  The Very First Evening
THE WEDDING CUT (112x118), level 22-23 ... somebody's opened one good evening, from forty years ago, and it hasn't finished
THE DARK SHIFT (118x116), level 23-24 ... the old workings, where it's stayed dark

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_arrebol_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room

QUARRY, CUT, SHIFT = "The Long Evening", "The Wedding Cut", "The Dark Shift"
FLOORS = (QUARRY, CUT, SHIFT)
ABOVE = "Arrebol"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {QUARRY: (190, 188), CUT: (112, 118), SHIFT: (118, 116)}
DOOR = {QUARRY: (96, 187), CUT: (56, 117), SHIFT: (30, 115)}
START = {QUARRY: (96, 179), CUT: (56, 109), SHIFT: (30, 107)}
OUTSIDE = {QUARRY: (182, 34), CUT: (20, 60), SHIFT: (192, 120)}
DESC = {
    QUARRY: "It goes down in steps, and every step's a different color. There's last week, by your boots, and it's rose. There's a cold green one for the big storms, and there's a gold as thick as a door. Somebody's painted the years on the wall in white, going down, and after a while they've stopped.",
    CUT: "There's music. It's a fiddle, and somebody's stamping. You come round the corner and there's nobody there, there's only a stripe of gold in the wall as high as your chest, and the light's pouring out of it across the floor, and it's warm, and it smells of oranges.",
    SHIFT: "There's a row of pegs for lamps, and the lamps are all still on them. Whoever worked here didn't take one when they left. It's dark past the third prop. It isn't only that there's no light. You hold your own lamp out, and the dark comes up to the edge of it, and waits.",
}
AR = "arrebol/ground/ar_"
_bare = dict(edge=[], bits=[])
_YARD = [("vot_crate_stack", 5), ("gob_ore_cart", 5), ("cs_salvaged_blocks", 4)]
_ROCKS = [("ar_boulder", 5), ("ar_rock", 6), ("ar_hoodoo", 7)]
_BLACK = [("ar_rock_night", 6), ("ar_spire_night", 9), ("ar_rock_night", 5)]


def _layers(pts, cx, cy, *kf):
    """The same hole again and again, each one a bit smaller, with an older evening at the bottom of it."""
    return {f"_l{cx}_{i}": room(poly(*[(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in pts]), f, **_bare) for i, (k, f) in enumerate(kf)}


_FACE = ((12, 96), (28, 84), (58, 82), (76, 94), (78, 116), (62, 130), (30, 132), (12, 118))
_SEAM = ((114, 26), (134, 12), (164, 12), (180, 28), (178, 52), (160, 64), (130, 62), (114, 48))
PLANS = {}
PLANS[QUARRY] = dict(
    seed=2211,
    rooms={"The Adit": room(poly((76, 158), (116, 158), (124, 170), (114, 183), (78, 183), (68, 170)), "rose", edge=_YARD), "_ad": room(poly((82, 163), (110, 163), (115, 170), (108, 178), (84, 178), (77, 170)), "cream", **_bare),
           "The Tally Yard": room(rect(18, 146, 54, 174, 5), "tangerine", edge=_YARD), "_ty": room(rect(24, 152, 48, 168, 4), "trod", **_bare),
           "The Gold Face": room(poly(*_FACE), "carmine", edge=_ROCKS), **_layers(_FACE, 45, 107, (.84, "rose"), (.68, "cream"), (.50, "gold"), (.24, "bright")),
           "The Riddle": room(poly((14, 32), (32, 18), (60, 18), (74, 34), (70, 54), (50, 64), (26, 60), (14, 48)), "violet", edge=[("sn_scaffold", 7), ("cs_lift_pulley", 5), *_YARD]), "_r1": room(poly((22, 35), (36, 25), (56, 25), (66, 36), (62, 50), (48, 57), (30, 54), (22, 46)), "rose", **_bare), "_r2": room(lobes((44, 41, 13, 9)), "trod", **_bare),
           "The Salon": room(rect(96, 84, 136, 116, 4), "boards", edge=[("bs_bookshelf", 5), ("sm_bookshelf", 6), ("ar_jars", 3)]), "_rug": room(rect(105, 91, 127, 109, 3), "rug", **_bare),
           "The Waiting Room": room(rect(146, 96, 176, 122, 4), "boards", edge=[("vot_crate_stack", 5), ("ar_jars", 3), ("cs_salvaged_blocks", 4)]),
           "The Black Seam": room(poly(*_SEAM), "violet", edge=_BLACK), **_layers(_SEAM, 147, 38, (.86, "dusk"), (.72, "night"), (.30, "pit")),
           "The Top Step": room(lobes((92, 20, 17, 12)), "cream", edge=[("ar_boulder", 4), ("ar_hoodoo", 6)]), "_t1": room(lobes((92, 20, 11, 7)), "gold", **_bare), "_t2": room(lobes((92, 19, 5, 3.4)), "bright", **_bare)},
    links=[([(96, 176), (96, 186)], 13, "rose"), ([(78, 166), (50, 160)], 11, "tangerine"), ([(36, 150), (40, 126)], 12, "carmine"), ([(42, 88), (44, 58)], 12, "violet"), ([(68, 46), (88, 62), (108, 88)], 11, "violet"), ([(132, 104), (150, 110)], 10, "boards"), ([(120, 88), (130, 72), (138, 56)], 12, "dusk"), ([(120, 34), (104, 24)], 9, "violet")],
    pools=[], water=(AR + "teal", 1.0, AR + "teal", .7),
    floors={**{c: (AR + c, .86) for c in ("rose", "cream", "tangerine", "carmine", "violet", "gold")}, "bright": (AR + "gold", 1.2), "trod": (AR + "trod", .82), "night": (AR + "night", .8), "dusk": (AR + "violet", .55), "pit": (AR + "night", .34), "boards": ("round_road/ground/rr_floorboards", .92), "rug": (AR + "violet", .8)}, walls={"wall": (AR + "wall", .66)},
    glows=[("bright", (255, 214, 120), 8.0, .34), ("gold", (255, 200, 110), 5.0, .14), ("boards", (255, 190, 110), 4.0, .16), ("cream", (255, 210, 170), 4.0, .08), ("dusk", (120, 100, 200), 4.0, .10)],
    bosses=[(36, 160, "Gangmaster Ulick Sorrell"), (45, 104, "The Afternoon, Let Out"), (44, 40, "The Riddling Engine"), (116, 100, "Lady Honoria Ashlar"), (147, 36, "The Night Underneath"), (92, 20, "The Very First Evening")], final="The Night Underneath",
    dressing=[("cv_court_desk", 116, 90, 5, "core"), ("cs_lift_tower", 28, 152, 8, "core"), ("gob_ore_cart", 88, 166, 5, "core"), ("gob_ore_cart", 106, 172, 5, "core"), ("cs_lift_tower", 62, 98, 8, "core"), ("sn_scaffold", 28, 112, 7, "core")], bits=[], chests=[(166, 104), (24, 168), (100, 12)],
)
PLANS[CUT] = dict(
    seed=2212,
    rooms={"The Way In": room(poly((42, 92), (70, 92), (76, 102), (68, 113), (44, 113), (36, 102)), "rose", edge=_ROCKS), "The Kitchens": room(rect(12, 60, 40, 84, 5), "tangerine", edge=[("ar_jars", 3), ("ar_boulder", 4), ("bs_barrel_cluster", 5)]), "The Orange Trees": room(poly((70, 62), (88, 54), (102, 64), (100, 80), (84, 88), (70, 78)), "carmine", edge=[("cs_tub_tree", 6), ("ar_boulder", 4)]),
           "The Dance": room(poly((26, 16), (44, 8), (72, 8), (90, 18), (88, 38), (70, 50), (42, 50), (26, 36)), "cream", edge=[("ar_jars", 3), ("cs_tub_tree", 6), ("ar_hoodoo", 6)]), "_d1": room(lobes((58, 28, 23, 14)), "gold", **_bare), "_d2": room(lobes((58, 28, 14, 8)), "bright", **_bare)},
    links=[([(56, 108), (56, 116)], 11, "rose"), ([(42, 98), (28, 80)], 10, "tangerine"), ([(70, 98), (84, 82)], 10, "carmine"), ([(28, 64), (42, 42)], 10, "cream"), ([(86, 58), (76, 42)], 10, "cream")],
    pools=[], water=(AR + "teal", 1.0, AR + "teal", .7), floors={**{c: (AR + c, .88) for c in ("rose", "cream", "tangerine", "carmine", "gold")}, "bright": (AR + "gold", 1.2)}, walls={"wall": (AR + "wall", .72)},
    glows=[("bright", (255, 214, 120), 9.0, .32), ("gold", (255, 200, 110), 6.0, .16), ("cream", (255, 210, 170), 4.0, .08)], bosses=[(58, 27, "The Guest Who Stayed On")], final="The Guest Who Stayed On", fixed_spawns=False, dressing=[("si_rug_cushions", 44, 34, 4, False), ("si_rug_cushions", 72, 34, 4, False)], bits=[], chests=[(18, 78), (94, 72)],
)
PLANS[SHIFT] = dict(
    seed=2213,
    rooms={"The Lamp Pegs": room(rect(16, 86, 46, 110, 4), "carmine", edge=_YARD), "The Third Prop": room(poly((58, 70), (76, 62), (92, 70), (92, 88), (76, 96), (60, 88)), "violet", edge=[("sn_scaffold", 7), ("ar_rock", 5)]), "The Bunks": room(rect(12, 44, 40, 66, 4), "boards", edge=[("vot_crate_stack", 5), ("bs_barrel_cluster", 5)]),
           "Where It Stayed": room(poly((54, 14), (72, 8), (96, 10), (108, 24), (102, 42), (82, 50), (60, 44), (50, 30)), "dusk", edge=_BLACK), "_w": room(lobes((79, 28, 19, 12)), "night", **_bare), "_w2": room(lobes((80, 27, 9, 5.5)), "pit", **_bare)},
    links=[([(30, 104), (30, 114)], 11, "carmine"), ([(44, 96), (64, 84)], 10, "violet"), ([(28, 88), (26, 64)], 10, "carmine"), ([(38, 52), (58, 34)], 10, "dusk"), ([(78, 66), (80, 46)], 10, "dusk")],
    pools=[], water=(AR + "teal", 1.0, AR + "teal", .7), floors={"carmine": (AR + "carmine", .7), "violet": (AR + "violet", .66), "dusk": (AR + "violet", .46), "night": (AR + "night", .7), "pit": (AR + "night", .32), "boards": ("round_road/ground/rr_floorboards", .7)}, walls={"wall": (AR + "wall_night", .7)},
    glows=[("boards", (255, 190, 110), 4.0, .16), ("carmine", (255, 170, 110), 4.0, .10), ("dusk", (110, 100, 200), 4.0, .10)], bosses=[(80, 28, "Old Wednesday")], final="Old Wednesday", fixed_spawns=False, dressing=[], bits=[], chests=[(18, 60), (88, 76)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
CU, SI, HO, AF, DK = "Ashlar Cutter", "Ashlar Sifter", "Quarry Hound", "Bit of an Afternoon", "Dark Off the Seam"
TRASH = {QUARRY: [(88, 164, 23, (CU, HO, CU)), (106, 172, 23, (CU, CU, HO)), (64, 162, 23, (CU, SI, CU)), (28, 152, 23, (CU, HO, CU, HO)), (46, 170, 23, (CU, CU, SI)), (38, 138, 24, (SI, CU, SI)), (24, 100, 24, (AF, SI, AF)), (64, 96, 24, (AF, AF, CU, AF)), (62, 118, 24, (AF, SI, AF, AF)), (28, 122, 24, (AF, CU, AF)), (44, 74, 24, (SI, AF, SI, CU)),
                  (28, 40, 24, (SI, CU, SI, CU)), (60, 34, 24, (SI, SI, CU, SI)), (86, 60, 24, (HO, CU, HO, CU)), (102, 94, 24, (CU, HO, CU, HO)), (130, 110, 24, (CU, CU, HO, SI)), (160, 110, 24, (CU, SI, CU, SI)), (132, 70, 24, (DK, DK, DK)), (126, 40, 24, (DK, DK, DK, DK)), (168, 42, 24, (DK, DK, DK, DK))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_ember"], "count": 12, "size": 0.28, "fall": 10, "wind": 2, "sway": 12, "spin": 0}
_SLUG = {QUARRY: "quarry", CUT: "cut", SHIFT: "shift"}
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="arrebol_" + _s, baked=f"assets/tiles/arrebol/baked_{_s}", packs=packs(_f_), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .16 if _f_ != SHIFT else .26}, **({} if _f_ == SHIFT else dict(particles=_DUST))))
KIT = CaveKit("arrebol_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
