"""
Hand-built: the Tallows' dungeon and its cave (docs/tallows_brief.md, 25 Dec 2026).

THE DIPPING HOUSE (216x188), level 39-41 ... a candle works, laid out the way that a candle's made. You come in at the front, and you go along the line: melt it, pour it, dip it, hang it up to dry. There's one
big hall in the middle with the drying racks in it, and you can see across it from every other room. The King's put his chair where the finished ones used to come off.
    The Front Step  1 Sir Sconce, Who Has the Door    The Pouring Floor  2 The Batch That Went Wrong    The Drying Hall  3 Her Dusty Majesty    The Long Room  4 Mother Dip, Who Makes Them All
    The Finished Room  5 King Guttering the Twentieth    The Box Room (heroic only)  The Last Inch
THE COLD STUBS (136x124), level 38-40 ..... a burial cave, all shelves, that goes around in one ring like the rim of a saucer

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_tallows_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

HOUSE, STUBS = "The Dipping House", "The Cold Stubs"
FLOORS = (HOUSE, STUBS)
WAX, GUTTER = "The Tallows", "The Long Gutter"
REGION = {HOUSE: GUTTER, STUBS: WAX}
SIZE = {HOUSE: (216, 188), STUBS: (136, 124)}
DOOR = {HOUSE: (40, 187), STUBS: (68, 123)}
START = {HOUSE: (40, 179), STUBS: (68, 115)}
OUTSIDE = {HOUSE: (62, 44), STUBS: (184, 172)}
FAST = (100, 98)
DESC = {
    HOUSE: "It's hot, and it's loud, and it smells like every candle that you've ever blown out. There's a line of vats going away from you, and there's a paddle going around in each of them. Somebody's put up a notice by the door with the birthdays on it. It stops two years ago.",
    STUBS: "It's cool in here, and it's very quiet. It's shelves, all the way up, and on every one of them there's a saucer, and in every saucer there's a little bit of wax. Somebody's dusted the first four rows. The smoke's lying along the fifth one, and it's looking at you.",
}
GR = "tallows/ground/"
_VAT = [("kw_tallow_vat", 4), ("kw_candle_crates", 3)]
_RACK = [("kw_candle_rack", 4), ("kw_candle_mould", 3)]
_SHELF = [("kw_stub_shelf", 4), ("kw_wax_stumps", 3)]

PLANS = {}
PLANS[HOUSE] = dict(
    seed=5301,
    rooms={
        "The Front Step": room(rect(20, 150, 62, 184, 2), "plank", edge=[("kw_candle_lamp", 4), ("kw_coat_line", 4)]), "The Melting Floor": room(poly((14, 96), (40, 92), (56, 98), (58, 130), (44, 138), (16, 134)), "brick", edge=_VAT),
        "The Pouring Floor": room(rect(16, 24, 66, 66, 3), "brick", edge=_VAT), "The Drying Hall": room(poly((82, 70), (100, 60), (134, 60), (150, 72), (150, 118), (134, 130), (100, 130), (82, 118)), "tin", edge=_RACK),
        "The Long Room": room(rect(86, 14, 178, 38, 2), "plank", edge=_RACK), "The Finished Room": room(poly((172, 84), (190, 74), (208, 86), (210, 116), (194, 130), (174, 120)), "ivory", edge=[("kw_candle_cage", 4), ("kw_wax_pillar", 7)]),
        "The Store": room(rect(92, 148, 142, 176, 2), "straw", edge=[("kw_candle_crates", 3), ("kw_wax_cart", 4)]), "The Box Room": room(rect(172, 150, 204, 176, 2), "ash", edge=[("kw_candle_crates", 3)]),
    },
    links=[([(38, 152), (36, 132)], 11, "plank"), ([(36, 98), (38, 60)], 11, "brick"), ([(54, 112), (86, 104)], 11, "brick"), ([(62, 40), (92, 28)], 11, "brick"), ([(60, 56), (92, 78)], 9, "tin"), ([(116, 36), (116, 64)], 11, "tin"), ([(116, 126), (116, 152)], 11, "straw"), ([(170, 34), (190, 56), (190, 82)], 11, "ivory"), ([(146, 100), (176, 102)], 9, "ivory"), ([(192, 124), (190, 154)], 9, "ash")],
    pools=[], floors={"plank": (GR + "kw_wax_planks", .95), "brick": (GR + "kw_sooty_brick", 1.0), "tin": (GR + "kw_tin_sheets", .85), "ivory": (GR + "kw_temple_floor", .9), "straw": (GR + "kw_straw", .85), "ash": (GR + "kw_wick_ash", .85)}, walls={"wall": (GR + "kw_soot_rock", .6)},
    glows=[("brick", (255, 150, 70), 5.0, .2), ("ivory", (255, 214, 130), 6.0, .26), ("tin", (255, 190, 110), 4.0, .14), ("plank", (255, 190, 110), 4.0, .14)],
    bosses=[(40, 164, "Sir Sconce, Who Has the Door"), (42, 44, "The Batch That Went Wrong"), (116, 94, "Her Dusty Majesty"), (140, 24, "Mother Dip, Who Makes Them All"), (191, 100, "King Guttering the Twentieth"), (188, 164, "The Last Inch")], final="King Guttering the Twentieth",
    dressing=[*each(7, ("kw_candle_throne", 191, 90)), *each(5, ("kw_tallow_vat", 30, 34), ("kw_tallow_vat", 54, 34), ("kw_tallow_vat", 28, 112), ("kw_tallow_vat", 44, 120), ("kw_candle_rack", 96, 84), ("kw_candle_rack", 136, 84), ("kw_candle_rack", 96, 106), ("kw_candle_rack", 136, 106)), *each(4, ("kw_candle_lamp", 178, 96), ("kw_candle_lamp", 204, 96), ("kw_candle_mould", 104, 22), ("kw_candle_mould", 162, 22))], bits=[],
    chests=[(20, 128), (136, 170), (96, 20), (200, 118)],
)


def _ring(cx, cy, rx, ry, a0, a1, step=15):
    import math
    n = max(2, int(abs(a1 - a0) / step))
    return [(round(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 1), round(cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 1)) for i in range(n + 1)]


PLANS[STUBS] = dict(
    seed=5302,
    rooms={"The Dusted Rows": room(poly((54, 94), (82, 94), (86, 116), (50, 116)), "ivory", edge=_SHELF), "Grandmothers": room(lobes((26, 62, 15, 14)), "ash", edge=_SHELF), "The Little Ones": room(lobes((110, 62, 15, 14)), "ash", edge=_SHELF), "The First Saucer": room(poly((48, 12), (88, 12), (96, 28), (82, 42), (54, 42), (40, 28)), "wax", edge=_SHELF)},
    links=[(_ring(68, 64, 40, 34, 90, 270), 10, "ash"), (_ring(68, 64, 40, 34, 90, -90), 10, "ash")],
    pools=[], floors={"ivory": (GR + "kw_temple_floor", .85), "ash": (GR + "kw_wick_ash", .85), "wax": (GR + "kw_wax_cream", .7)}, walls={"wall": (GR + "kw_soot_rock", .5)}, glows=[("ivory", (255, 214, 150), 4.0, .2), ("wax", (170, 180, 210), 4.0, .14)],
    bosses=[(68, 26, "The Smoke That Stayed")], final="The Smoke That Stayed", fixed_spawns=False, dressing=[*each(4, ("kw_stub_shelf", 60, 104), ("kw_stub_shelf", 78, 104))], bits=[], chests=[(18, 56), (120, 68)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
PG, VH, BW, SN = "Poured Guard", "Vat Hand", "Batch-Wax", "King's Snuffer"
TRASH = {HOUSE: [(36, 140, 39, (PG, VH, PG)), (28, 104, 39, (VH, VH, BW)), (48, 126, 39, (VH, PG, VH)), (38, 78, 40, (PG, PG, PG)), (28, 56, 40, (BW, BW, VH)), (72, 108, 40, (VH, BW, VH)), (94, 74, 40, (PG, VH, PG)), (138, 120, 40, (SN, PG, SN)), (116, 160, 40, (SN, SN, VH)), (78, 34, 40, (BW, VH, BW)), (102, 28, 40, (VH, PG, VH, BW)), (166, 30, 41, (PG, PG, BW, PG)), (190, 60, 41, (PG, SN, PG, SN)), (160, 102, 41, (PG, PG, SN))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 6, "size": 0.3, "fall": -4, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {HOUSE: "house", STUBS: "stubs"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="tallows_" + _s, baked=f"assets/tiles/tallows/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("tallows_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
