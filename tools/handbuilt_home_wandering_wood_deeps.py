"""
Hand-built: the Wandering Wood's dungeon and its two caves (docs/wandering_wood_brief.md, 25 Dec 2026).

THE HOUSE THAT STAYED (152x172), level 14-16. It's a cottage, and a tree's got his arms round it. It's the house that you'd draw when you were six: a pointed roof, a chimney with smoke coming out,
four windows and a door.
    The Doorstep (the way in)     The Front Room (west)  1 The Draft Under the Door     The Kitchen (east)  2 Ivy, Making Itself at Home     The Landing     The Loft (the roof)  3 The Front Tree,
    Holding On     Up the Chimney (heroic only)  The First Frost
THE HOLLOW LOG (132x96), level 10-12 ..... a fallen tree, lying down, with the stumps of its branches on it
THE NEST (112x112), level 13-15 .......... a nest from straight above, with three eggs in it

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_wandering_wood_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

HOUSE, LOG, NEST = "The House That Stayed", "The Hollow Log", "The Nest"
FLOORS = (HOUSE, LOG, NEST)
WOOD, WINTER = "The Wandering Wood", "The Winter Ground"
REGION = {HOUSE: WINTER, LOG: WOOD, NEST: WINTER}
SIZE = {HOUSE: (152, 172), LOG: (132, 96), NEST: (112, 112)}
DOOR = {HOUSE: (72, 171), LOG: (66, 95), NEST: (56, 111)}
START = {HOUSE: (72, 163), LOG: (66, 87), NEST: (56, 103)}
OUTSIDE = {HOUSE: (104, 24), LOG: (46, 92), NEST: (62, 78)}
FAST = (72, 25)
DESC = {
    HOUSE: "It's a very small house, and it's a good deal bigger on the inside than it was. There are roots coming up through the boards, and there's a branch in through the window, and somebody's hung a cup on it. It's warm. There's a kettle on.",
    LOG: "It's dark, and it's round, and it smells of mushrooms. You can hear chewing. It isn't loud, but there's a great deal of it, and it stops when you do.",
    NEST: "It's sticks, all the way round and up over your head, and it's lined with somebody's good blanket. There are three eggs in it. They're each about as big as you are.",
}
WT, CL, AS, FE = "worldtree/ground/", "cold_lands/ground/", "aspen/materials/", "feralas/ground/"
_bare = dict(edge=[], bits=[])
_HOME = [("ip_drawers", 3), ("ip_chair", 3), ("ip_barrel_stack", 3)]


def _win(x0, y0):
    """A window: four panes, and the light coming in at them."""
    return {f"_w{x0}_{y0}_{i}": room(rect(x0 + dx, y0 + dy, x0 + dx + 5, y0 + dy + 5, 0), "pane", **_bare) for i, (dx, dy) in enumerate(((0, 0), (6, 0), (0, 6), (6, 6)))}


PLANS = {}
PLANS[HOUSE] = dict(
    seed=3601,
    rooms={
        "The Doorstep": room(rect(62, 142, 82, 162, 2), "path", edge=[("fe_woodpile", 3)]), "The Front Room": room(rect(18, 108, 64, 144, 2), "boards", edge=_HOME), "The Kitchen": room(rect(80, 108, 126, 144, 2), "boards", edge=[("ip_barrel_stack", 3), ("ip_drawers", 3)]),
        "The Landing": room(rect(18, 78, 126, 98, 2), "boards", edge=_HOME), "The Loft": room(poly((72, 18), (138, 74), (6, 74)), "loft", edge=[]),
        "Up the Chimney": room(rect(108, 12, 124, 40, 1), "frost", edge=[]), "_smoke1": room(lobes((128, 10, 8, 6)), "frost", **_bare), "_smoke2": room(lobes((140, 18, 7, 6)), "frost", **_bare),
        "_rug": room(lobes((41, 126, 12, 9)), "rug", **_bare), "_mat": room(rect(66, 144, 78, 149, 0), "rug", **_bare), "_hall": room(rect(64, 108, 80, 144, 0), "boards", **_bare),
        **_win(24, 82), **_win(109, 82), **_win(24, 112), **_win(109, 112),
    },
    links=[([(72, 156), (72, 166)], 13, "path"), ([(72, 112), (72, 92)], 13, "boards"), ([(72, 84), (72, 66)], 13, "loft"), ([(116, 36), (116, 62)], 9, "frost")], more_doors=[FAST],
    pools=[], floors={"path": (AS + "asp_snow_patch", .85), "boards": (WT + "wt_heartwood_floor", .74), "loft": (WT + "wt_carved_bark", .8), "rug": ("caelora/ground/cs_patchwork_rugs", .8), "pane": (CL + "cl_golden_meadow", 1.0), "frost": (CL + "cl_glacier_ice", .8)},
    walls={"wall": (WT + "wt_root_bark", .42)}, glows=[("pane", (255, 226, 150), 3.0, .34), ("rug", (255, 200, 140), 3.0, .14), ("frost", (190, 226, 255), 3.0, .16)],
    bosses=[(40, 126, "The Draft Under the Door"), (104, 126, "Ivy, Making Itself at Home"), (72, 48, "The Front Tree, Holding On")], heroic_bosses=[(116, 22, "The First Frost")], final="The Front Tree, Holding On",
    dressing=[*each(3, ("ip_chair", 30, 134), ("ip_tea_table", 34, 137), ("ip_bench", 54, 136)), *each(4, ("ip_map_table", 98, 134), ("fe_shelf_stump", 118, 136)), *each(4, ("ip_drawers", 44, 84), ("ip_drawers", 98, 84)), *each(5, ("fe_nurse_log", 40, 66), ("asp_aspen_stump", 100, 68)), *each(3, ("ip_drawers", 56, 68), ("ip_crates", 88, 68), ("ip_crates", 28, 70))], bits=[], chests=[(22, 140), (122, 140), (24, 70)],
)
PLANS[LOG] = dict(
    seed=3602,
    rooms={"The Way In": room(rect(57, 72, 75, 90, 2), "rot", edge=[("fe_shelf_stump", 3)]), "The Log": room(rect(12, 34, 120, 62, 9), "heart", edge=[("fe_giant_mushrooms", 3), ("fe_nurse_log", 3)]), "_end": room(lobes((112, 48, 9, 13)), "ring", **_bare), "_r2": room(lobes((112, 48, 5, 8)), "heart", **_bare),
           "The Knot": room(rect(28, 10, 44, 34, 3), "rot", edge=[("fe_giant_mushrooms", 3)]), "The Stub": room(rect(84, 14, 98, 34, 3), "rot", edge=[("fe_egg_cluster", 3)])},
    links=[([(66, 84), (66, 56)], 13, "rot"), ([(36, 28), (36, 42)], 11, "rot"), ([(91, 28), (91, 42)], 9, "rot")], pools=[], floors={"heart": (WT + "wt_heartwood_floor", .62), "rot": (WT + "wt_rot_bark", .85), "ring": (WT + "wt_carved_bark", .9)}, walls={"wall": (WT + "wt_root_bark", .4)}, glows=[("rot", (200, 255, 180), 2.0, .07)],
    bosses=[(24, 48, "Old Weevil, Who's Nearly Through")], final="Old Weevil, Who's Nearly Through", fixed_spawns=False, dressing=[], bits=[], chests=[(36, 14), (91, 18)],
)
PLANS[NEST] = dict(
    seed=3603,
    rooms={"The Way In": room(rect(47, 90, 65, 106, 2), "sticks", edge=[("asp_deadfall_pile", 3)]), "The Nest": room(lobes((56, 48, 40, 37)), "sticks", edge=[("asp_deadfall_pile", 3), ("fe_driftwood", 3)]), "_bowl": room(lobes((56, 48, 27, 25)), "down", **_bare),
           **{f"_egg{i}": room(lobes((x, y, 6, 8)), "egg", **_bare) for i, (x, y) in enumerate(((49, 53), (63, 51), (57, 38)))}},
    links=[([(56, 98), (56, 80)], 13, "sticks")], pools=[], floors={"sticks": (WT + "wt_nest_litter", .85), "down": ("frontier_town/interiors/floor_fur_carpet", .8), "egg": (CL + "cl_snow_wind", .95)}, walls={"wall": (WT + "wt_root_bark", .4)}, glows=[("egg", (255, 240, 210), 3.0, .16)],
    bosses=[(56, 34, "The Heron Who Lost Them")], final="The Heron Who Lost Them", fixed_spawns=False, dressing=[], bits=[], chests=[(24, 60), (88, 60)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
MO, IV, DR, RT, SP = "Mouse of the House", "Ivy Indoors", "Bit of a Draft", "Root in the Floorboards", "Spider Behind the Dresser"
TRASH = {HOUSE: [(72, 150, 14, (MO, MO, MO)), (56, 116, 14, (DR, DR, MO)), (88, 116, 14, (IV, IV, SP)), (104, 138, 14, (IV, MO, MO)), (72, 92, 15, (RT, RT, DR)), (38, 90, 15, (SP, SP, MO)), (106, 92, 15, (IV, RT, IV)), (56, 66, 16, (RT, RT, DR))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 7, "size": 0.3, "fall": 3, "wind": 2, "sway": 6, "spin": 0}
_SLUG = {HOUSE: "house", LOG: "log", NEST: "nest"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="wanderwood_" + _s, baked=f"assets/tiles/wandering_wood/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("wanderwood_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
