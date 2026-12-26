"""
Hand-built: the Undelivered's dungeon and its cave (docs/undelivered_brief.md, 24 Dec 2026).

THE DEAD LETTER OFFICE (156x196), level 26-30. It's a rack of pigeonholes, and every hole's as big as a barn. There's a hall up the middle and four holes down each side, and
somebody's sorted every letter that ever went astray by what it says inside.
    The Counter ............. south      Parcels ......... south-east   1 Something for You to Sign For
    Bills ................... south-west 2 The Franking Machine         Complaints ...... east    3 A Strongly Worded Letter
    Love .................... west       4 The Poison Pen               Bad News ........ north-east (locked, and he keeps it clean)
    Children's .............. north-west                               The Big Desk .... north   5 The Postmaster General
    Yours ................... the hole behind the desk                  (heroic only: The Chain Letter)
THE INKWELL (124x132), level 25-28. It's an inkwell, on its side of the desk: a neck to come in by, and a fat round bottle with a black pool in the bottom of it.

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_undelivered_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR and START.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each, grid, ring

OFFICE, INKWELL = "The Dead Letter Office", "The Inkwell"
FLOORS = (OFFICE, INKWELL)
REGION = {f: "The Long Address" for f in FLOORS}
SIZE = {OFFICE: (156, 196), INKWELL: (124, 132)}
DOOR = {OFFICE: (78, 195), INKWELL: (62, 131)}
START = {OFFICE: (78, 187), INKWELL: (62, 123)}
OUTSIDE = {OFFICE: (190, 28), INKWELL: (30, 128)}
FAST = (78, 2)
DESC = {
    OFFICE: "It's all pigeonholes, and they go up out of sight. Somewhere in here there's a man reading, and every so often you can hear him turn over a page.",
    INKWELL: "It's black, and it's quiet, and it smells like the first day of school. Something at the bottom's writing the same word, over and over again.",
}
CS, SK, DW, PL = "caelora/ground/cs_", "sky/ground/", "deadwind/ground/dw_", "plaguelands/ground/pl_"
_bare = dict(edge=[], bits=[])
_RACK = [("ip_mail_wall", 5), ("mail_sacks", 3), ("ip_mail_wall", 5), ("cs_scroll_crate", 3)]


def _hole(col, row):
    """A pigeonhole: which side it's on, and how far up."""
    x0 = 6 if col == 0 else 106
    y0 = 18 + row * 42
    return rect(x0, y0, x0 + 44, y0 + 34, 3)


PLANS = {}
PLANS[OFFICE] = dict(
    seed=2011,
    rooms={
        "The Long Hall": room(rect(56, 60, 100, 188, 3), "boards", edge=_RACK), "The Big Desk": room(rect(52, 14, 104, 54, 4), "wax", edge=[("ip_bookcase", 5), ("dm_bookcase", 5), ("spirit_brazier", 4)]),
        "Parcels": room(_hole(1, 3), "planks", edge=[("ip_crates", 4), ("stv_crate_stack", 4), ("ip_trunk", 3)]), "Bills": room(_hole(0, 3), "tile", edge=[("ip_gold_table", 4), ("ip_ledger", 3), ("ip_mail_wall", 5)]),
        "Complaints": room(_hole(1, 2), "red", edge=[("ip_mail_wall", 5), ("ip_chair", 3), ("ip_mail_wall", 5)]), "Love": room(_hole(0, 2), "rose", edge=[("mg_flower_hedge", 3), ("ip_mail_wall", 5), ("ip_music_box", 2)]),
        "Bad News": room(_hole(1, 1), "slate", edge=[("ip_mail_wall", 5), ("dw_iron_lamp", 5)]), "Children's": room(_hole(0, 1), "patch", edge=[("ip_crates", 3), ("ip_mail_wall", 5), ("ip_rocking_chair", 3)]),
        "Yours": room(_hole(1, 0), "paper", edge=[("ip_mail_wall", 5), ("ip_bench", 2)]), "Unreadable": room(_hole(0, 0), "stain", edge=[("ip_mail_wall", 5), ("mail_sacks", 3)]),
        "_runner": room(rect(74, 50, 82, 186), "runner", **_bare), "_seal": room(lobes((78, 34, 14, 11)), "seal", **_bare),
    },
    links=[([(46, 162), (62, 162)], 11, "tile"), ([(94, 162), (110, 162)], 11, "planks"), ([(46, 120), (62, 120)], 11, "rose"), ([(94, 120), (110, 120)], 11, "red"), ([(46, 78), (62, 78)], 9, "patch"), ([(94, 78), (110, 78)], 9, "slate"),
           ([(46, 36), (58, 36)], 7, "stain"), ([(98, 36), (110, 36)], 7, "paper"), ([(78, 64), (78, 50)], 13, "boards"), ([(78, 18), (78, 2)], 6, "wax")],
    pools=[], more_doors=[FAST],
    floors={"boards": (CS + "library_wood", .9), "runner": (PL + "cathedral_runner", .8), "planks": (CS + "inn_planks", .8), "tile": (CS + "star_marble", .8), "red": (CS + "carpet_silver", .6), "rose": (CS + "rose_sand", .85), "slate": (CS + "blue_slate", .72),
            "patch": (CS + "patchwork_rugs", .85), "paper": (CS + "loft_chalk", .92), "stain": (CS + "blue_slate", .5), "wax": ("mulgore/ground/mu_red_mud", .78), "seal": ("mulgore/ground/mu_red_mud", 1.05)},
    walls={"wall": (CS + "wall_study_blue", .4)}, glows=[("seal", (255, 150, 120), 3.0, .18)],
    bosses=[(128, 161, "Something for You to Sign For"), (28, 161, "The Franking Machine"), (128, 119, "A Strongly Worded Letter"), (28, 119, "The Poison Pen"), (78, 32, "The Postmaster General")],
    heroic_bosses=[(128, 35, "The Chain Letter")], final="The Postmaster General",
    dressing=[*each(4, ("ip_inn_desk", 66, 172), ("ip_inn_desk", 90, 172), ("cv_court_desk", 78, 22), ("ab_lectern", 62, 30), ("ab_lectern", 94, 30)), *each(5, ("gs_lantern_post", 70, 138), ("gs_lantern_post", 86, 138), ("gs_lantern_post", 70, 96), ("gs_lantern_post", 86, 96)),
              *each(4, ("parcel_cart", 64, 118), ("parcel_cart", 92, 84), ("nb_cart", 66, 74), ("parcel_cart", 118, 150), ("cs_trunk_stack", 142, 152)), *each(3, ("ip_desk", 20, 152), ("ip_desk", 36, 152), ("ip_desk", 118, 128), ("mail_sacks", 92, 128), ("mail_sacks", 64, 100), ("ip_rocking_chair", 28, 72))],
    bits=[], chests=[(128, 78), (24, 80), (24, 36), (140, 34)],
)
PLANS[INKWELL] = dict(
    seed=2012,
    rooms={"The Neck": room(lobes((62, 112, 16, 11)), "glass", edge=[("uf_blueprint_lectern", 3), ("gs_lantern_post", 5)]), "The Bottle": room(lobes((60, 56, 42, 32), (92, 40, 17, 14)), "glass", edge=[("cs_scroll_crate", 3), ("uc_lectern", 3), ("gs_lantern_post", 5), ("ip_chair", 3)]),
           "_ink": room(lobes((60, 54, 32, 23)), "ink", **_bare), "_isle": room(lobes((60, 44, 19, 13)), "stain", **_bare), "_way": room(poly((54, 44), (66, 44), (70, 72), (66, 100), (56, 100), (52, 72)), "stain", **_bare), "The Blotter": room(lobes((20, 104, 13, 11)), "glass", edge=[("cs_scroll_crate", 3)])},
    links=[([(62, 112), (62, 128)], 13, "glass"), ([(62, 106), (61, 86)], 14, "glass"), ([(50, 112), (30, 106)], 9, "glass")], pools=[(34, 52, 8, 12, 0), (88, 58, 9, 9, 0), (62, 25, 13, 4, 0)], water=(DW + "black_pond", .8, DW + "black_pond", 1.0), solid_pools=0.75,
    floors={"glass": (CS + "blue_flagstones", .5), "ink": (DW + "black_rock", .7), "stain": (CS + "blue_slate", .75)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("pool", (110, 140, 255), 3.0, .26)],
    bosses=[(60, 42, "The Last Drop")], final="The Last Drop", fixed_spawns=False,
    dressing=[*each(4, ("ab_lectern", 48, 40), ("ab_lectern", 72, 40)), *each(5, ("gs_lantern_post", 52, 72), ("gs_lantern_post", 70, 72))],
    bits=[], chests=[(16, 104), (102, 40), (24, 72)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
SC, FB, CC, PP, RM = "Sorting Clerk, Night Shift", "Flock of Final Reminders", "Second-Class Porter", "Paper Cut", "Red-Ink Man"
TRASH = {OFFICE: [(78, 174, 26, (SC, CC, SC, PP)), (68, 152, 26, (CC, CC, PP, SC)), (112, 154, 27, (CC, CC, CC, PP)), (140, 168, 27, (CC, SC, CC, PP)), (16, 152, 27, (RM, FB, FB, RM)), (40, 170, 27, (FB, FB, RM, SC)), (78, 128, 27, (SC, PP, FB, CC)), (112, 112, 28, (FB, PP, PP, RM)),
                  (142, 126, 28, (PP, RM, PP, FB)), (16, 112, 28, (PP, PP, SC, PP)), (42, 128, 28, (SC, PP, FB, PP)), (78, 98, 28, (RM, SC, SC, FB)), (30, 82, 28, (CC, SC, CC, SC)), (126, 74, 29, (RM, RM, SC, FB)), (78, 70, 29, (SC, RM, CC, FB, PP)), (62, 44, 29, (RM, SC, FB, SC))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 6, "size": 0.3, "fall": 5, "wind": 1, "sway": 6, "spin": 0}
for _f, _p in PLANS.items():
    _s = "office" if _f == OFFICE else "inkwell"
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="undelivered_" + _s, baked=f"assets/tiles/undelivered/baked_{_s}",
              packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .2}, particles=_DUST))
KIT = CaveKit("undelivered_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
