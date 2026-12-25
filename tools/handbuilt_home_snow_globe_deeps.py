"""
Hand-built: the Snow Globe's dungeon and its two caves (docs/snow_globe_brief.md, Christmas Day 2026).

THE SLEEPING CAT (184x168), level 9-11. It's a cat, curled up on the rug, and you're walking about on her. You mustn't wake her.
    The Tail (the way in)  1 The Flea Who Runs the Place     The Back     The Neck  2 The Bell She Lost     The Stripes     Between Her Shoulders  3 The Burr     The Head (heroic only)  The Mouse She Dreams About
THE WALNUT (116x112), level 6-8 ......... half of a walnut, with the nut in it
THE CRACKER (172x88), level 8-10 ........ a cracker, and nobody's pulled it

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_snow_globe_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE (the door's own tile on the map above).
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each
from tools.handbuilt_mythic_wings_4 import _arc

CAT, NUT, CRACKER = "The Sleeping Cat", "The Walnut", "The Cracker"
FLOORS = (CAT, NUT, CRACKER)
GLOBE, SHELF = "The Snow Globe", "The Mantelpiece"
REGION = {CAT: SHELF, NUT: GLOBE, CRACKER: SHELF}
SIZE = {CAT: (184, 168), NUT: (116, 112), CRACKER: (172, 88)}
DOOR = {CAT: (150, 167), NUT: (58, 111), CRACKER: (86, 87)}
START = {CAT: (150, 159), NUT: (58, 103), CRACKER: (86, 79)}
OUTSIDE = {CAT: (112, 176), NUT: (152, 48), CRACKER: (190, 142)}
FAST = (100, 60)
DESC = {
    CAT: "It's warm, and it's ginger, and it goes up and down. You're standing in it up to your knees. There's a noise like a mill a long way under you. It'd be a very good idea to tiptoe.",
    NUT: "It's a walnut, and it's as big as a church hall. It smells of the back of a cupboard. Somebody's been in here with a broom, and there's a row of little coats on a row of little pegs.",
    CRACKER: "It's cardboard, and it's round, and there's glitter on it. There's a strip of paper that runs the whole length of the floor, and it says 'DO NOT PULL', and it's been pulled about halfway.",
}
SK, CL, CS, PL, WT = "sky/ground/", "cold_lands/ground/", "caelora/ground/", "plaguelands/ground/", "worldtree/ground/"
_bare = dict(edge=[], bits=[])
PLANS = {}
PLANS[CAT] = dict(
    seed=3901,
    rooms={
        "The Tip of the Tail": room(lobes((150, 148, 12, 10)), "white", edge=[]), "The Back": room(lobes((108, 82, 58, 44)), "ginger", **_bare),
        **{f"_s{i}": room(poly(*p), "stripe", **_bare) for i, p in enumerate((((92, 40), (99, 39), (96, 62), (91, 60)), ((112, 38), (119, 39), (117, 64), (111, 62)), ((134, 44), (140, 48), (132, 68), (127, 64)), ((152, 62), (157, 70), (140, 80), (138, 74))))},
        "The Head": room(lobes((42, 106, 27, 23)), "ginger", **_bare), "_ear1": room(poly((20, 92), (22, 68), (40, 84)), "ginger", **_bare), "_ear2": room(poly((46, 84), (62, 68), (64, 94)), "ginger", **_bare), "_in1": room(poly((24, 88), (25, 76), (34, 84)), "pink", **_bare), "_in2": room(poly((51, 84), (59, 76), (60, 88)), "pink", **_bare),
        "_eye1": room(rect(26, 104, 36, 106, 0), "stripe", **_bare), "_eye2": room(rect(46, 104, 56, 106, 0), "stripe", **_bare), "_nose": room(poly((38, 112), (45, 112), (41, 116)), "pink", **_bare),
    },
    links=[([(150, 150), (150, 164)], 11, "white"), (_arc(108, 92, 62, 52, 48, 128, 30), 13, "ginger"), ([(72, 130), (72, 104)], 13, "ginger"), ([(60, 104), (76, 98)], 13, "white")],
    pools=[], floors={"ginger": (SK + "sk_gold_sandstone", .82), "stripe": ("deadwind/ground/dw_rock_wall", .6), "white": (CL + "cl_snow_wind", .95), "pink": (PL + "pl_cathedral_runner", 1.1)}, walls={"wall": (PL + "pl_cathedral_runner", .34)}, glows=[("ginger", (255, 190, 110), 3.0, .12)],
    bosses=[(112, 145, "The Flea Who Runs the Place"), (72, 104, "The Bell She Lost"), (124, 56, "The Burr She Can't Reach"), (40, 122, "The Mouse She Dreams About")], final="The Burr She Can't Reach",
    dressing=[], bits=[], chests=[(152, 96), (24, 78), (100, 108)],
)
PLANS[NUT] = dict(
    seed=3902,
    rooms={"The Way In": room(rect(49, 92, 67, 106, 2), "shell", edge=[]), "The Shell": room(lobes((58, 54, 42, 38)), "shell", edge=[]), "_west": room(lobes((42, 42, 13, 12), (38, 58, 12, 12), (45, 74, 11, 9)), "nut", **_bare), "_east": room(lobes((74, 42, 13, 12), (78, 58, 12, 12), (71, 74, 11, 9)), "nut", **_bare), "_seam": room(rect(56, 28, 60, 84, 0), "dark", **_bare)},
    links=[([(58, 98), (58, 84)], 13, "shell")], pools=[], floors={"shell": (WT + "wt_carved_bark", .82), "nut": (CS + "cs_gold_sand", .8), "dark": (WT + "wt_rot_bark", .6)}, walls={"wall": (WT + "wt_root_bark", .4)}, glows=[("nut", (255, 230, 190), 2.0, .08)],
    bosses=[(58, 40, "The Nutcracker, Off Duty")], final="The Nutcracker, Off Duty", fixed_spawns=False, dressing=[*each(3, ("ip_drawers", 26, 40), ("ip_chair", 90, 40))], bits=[], chests=[(22, 58), (94, 58)],
)
PLANS[CRACKER] = dict(
    seed=3903,
    rooms={"The Way In": room(rect(77, 62, 95, 82, 2), "card", edge=[]), "The Middle of It": room(rect(50, 18, 122, 64, 3), "red", edge=[]), **{f"_g{i}": room(rect(x, 18, x + 4, 64, 0), "gold", **_bare) for i, x in enumerate((54, 114))}, "_star": room(poly((86, 24), (90, 36), (102, 36), (92, 43), (96, 56), (86, 48), (76, 56), (80, 43), (70, 36), (82, 36)), "gold", **_bare),
           "The West End": room(poly((40, 34), (40, 48), (8, 68), (14, 58), (6, 52), (14, 45), (6, 36), (14, 28), (8, 14)), "green", edge=[]), "The East End": room(poly((132, 34), (132, 48), (164, 68), (158, 58), (166, 52), (158, 45), (166, 36), (158, 28), (164, 14)), "green", edge=[])},
    links=[([(86, 74), (86, 56)], 13, "card"), ([(30, 41), (60, 41)], 9, "gold"), ([(112, 41), (142, 41)], 9, "gold")], pools=[], floors={"card": (SK + "sk_deck_pale", .8), "red": (PL + "pl_cathedral_runner", 1.0), "gold": (SK + "ae_gold_floor", 1.0), "green": (CS + "cs_emerald_moss", .8)}, walls={"wall": (PL + "pl_cathedral_runner", .34)}, glows=[("gold", (255, 220, 130), 2.4, .18)],
    bosses=[(22, 41, "The Joke That Nobody Got")], final="The Joke That Nobody Got", fixed_spawns=False, dressing=[], bits=[], chests=[(150, 41), (116, 26)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
FL, HB, MD, PU = "Flea, On the Hop", "Hairball, Nearly Up", "Mouse, Only Dreamed", "Purr That's Got Loose"
TRASH = {CAT: [(142, 142, 9, (FL, FL, FL)), (90, 140, 9, (FL, FL, HB)), (84, 92, 10, (HB, HB, PU)), (112, 104, 10, (PU, PU, FL)), (144, 92, 10, (HB, PU, FL)), (104, 66, 10, (PU, HB, PU)), (54, 98, 11, (MD, MD, MD))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 7, "size": 0.3, "fall": 2, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {CAT: "cat", NUT: "walnut", CRACKER: "cracker"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="snowglobe_" + _s, baked=f"assets/tiles/snow_globe/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("snowglobe_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
