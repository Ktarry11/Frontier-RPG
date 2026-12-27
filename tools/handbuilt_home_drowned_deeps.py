"""
Hand-built: the Drowned Cathedral's dungeon and its two caves (docs/drowned_cathedral_brief.md, 26 Dec 2026).

EVENSONG (196x196), level 58-59 ... down the bell tower, and you come in at the back of the cathedral. It's full of water, and it's full of people, and the sun's coming through the windows from somewhere
    The Belfry  1 The Ringer Who Can't Let Go    The Turning Stair    The Choir Stalls  2 The Choir, All Breathing In    The Organ Loft  3 The Organ With the River in It
    The Nave (pews, and the light from the windows)  4 The Sexton Who Dug Up    The East End  5 The Bishop Who's Building a Stair    The Confessional (heroic only)  Whoever's Been Answering
THE ATTIC (124x108), level 56-57 ...... it's the only dry house left, and it's the top floor of it
THE FONT (116x108), level 57-58 ....... it's got eight sides, and it goes down

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_drowned_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

SONG, ATTIC, FONT = "Evensong", "The Attic", "The Font"
FLOORS = (SONG, ATTIC, FONT)
CITY = "The Drowned Cathedral"
REGION = {f: CITY for f in FLOORS}
SIZE = {SONG: (196, 196), ATTIC: (124, 108), FONT: (116, 108)}
DOOR = {SONG: (30, 195), ATTIC: (62, 107), FONT: (58, 107)}
START = {SONG: (30, 187), ATTIC: (62, 99), FONT: (58, 99)}
OUTSIDE = {SONG: (118, 72), ATTIC: (213, 101), FONT: (18, 134)}
DESC = {
    SONG: "You go down the ladder, and the water closes over your head, and you find that you can breathe it. It's cold, and it tastes of candles. There's a bell going, over and over. Somewhere under you there are four hundred people singing, and they're all very slightly flat.",
    ATTIC: "It's dry. There's a trunk, and there's a rocking horse, and there's a dressmaker's dummy with a hat on. It smells of apples. The stairs go down in the corner, and they go down into the water, and there are wet footprints coming up them.",
    FONT: "It's a big stone basin with eight sides, and there's a ladder on the inside. You'd thought that it'd be about as deep as your arm. There's a coin at the bottom, and it's shining, and it's a very, very long way down.",
}
DN = "drowned/ground/dn_"
_bare = dict(edge=[], bits=[])
_WALL = [("sm_stone_column", 6), ("temple_column", 6), ("ip_candelabra", 4)]
_PEWS = [("ip_bench", 3), ("sm_stone_column", 6)]


def _lit(x, y, floor, w=9, h=5, lean=4):
    """What a window's thrown on the floor."""
    return room(poly((x, y), (x + w, y), (x + w + lean, y + h), (x + lean, y + h)), floor, **_bare)


_LIGHT = {}
for _i, (_x, _c) in enumerate(((74, "red"), (90, "gold"), (106, "blue"), (122, "green"), (138, "red"), (154, "gold"))):
    _LIGHT[f"_lit_n{_i}"] = _lit(_x, 78, "light_" + _c)
    _LIGHT[f"_lit_s{_i}"] = _lit(_x + 4, 100, "light_" + {"red": "blue", "gold": "green", "blue": "red", "green": "gold"}[_c])
_STEPS = {f"_step{i}": room(rect(94 + i * 2.6, 17 + i * 3.4, 152 - i * 2.6, 20.4 + i * 3.4, 0.2), ("dry", "lead")[i % 2], **_bare) for i in range(7)}

PLANS = {}
PLANS[SONG] = dict(
    seed=6001,
    rooms={
        "The Belfry": room(rect(10, 150, 52, 184, 5), "boards", edge=[("sk_ancient_bell", 5), ("cs_lift_pulley", 5), ("cs_trunk_stack", 4)]), "_bell": room(lobes((31, 166, 12, 9)), "copper", **_bare), "The Turning Stair": room(lobes((30, 122, 15, 14)), "flag_dark", edge=[("ip_candelabra", 4)]), "_well": room(lobes((30, 122, 9, 8)), "lead", **_bare),
        "The Choir Stalls": room(rect(18, 74, 54, 106, 4), "flag", edge=_PEWS), "_stalls_a": room(rect(24, 79, 30, 101, 0.6), "boards", **_bare), "_stalls_b": room(rect(42, 79, 48, 101, 0.6), "boards", **_bare), "The Organ Loft": room(poly((16, 30), (36, 18), (60, 20), (66, 38), (52, 54), (24, 52)), "boards", edge=[("sun_temple_column", 7), ("temple_column", 6)]), "_loft": room(lobes((41, 36, 14, 10)), "mosaic", **_bare),
        "The Nave": room(rect(68, 72, 176, 112, 4), "flag", edge=_PEWS), **_LIGHT, "_aisle": room(rect(68, 88, 176, 96, 0.5), "mosaic", **_bare), "The Confessional": room(rect(84, 132, 118, 160, 4), "flag_dark", edge=[("gothic_gate", 5), ("candelabra", 4), ("sarcophagus", 4)]),
        "The East End": room(poly((86, 22), (100, 10), (146, 10), (160, 22), (160, 42), (146, 56), (100, 56), (86, 42)), "mosaic", edge=_WALL), **_STEPS,
    },
    links=[([(30, 176), (30, 192)], 13, "boards"), ([(30, 152), (30, 134)], 13, "boards"), ([(32, 112), (36, 102)], 13, "flag_dark"), ([(36, 78), (38, 50)], 13, "flag"), ([(50, 92), (74, 92)], 13, "flag"), ([(124, 76), (123, 52)], 14, "flag"), ([(104, 110), (102, 136)], 9, "flag_dark")],
    pools=[(22, 112, 4, 3, 0), (168, 80, 4, 3, 0)], water=("cold_lands/ground/cl_mere_deep", 1.0, "cold_lands/ground/cl_mere_deep", .7), solid_pools=0.7,
    floors={"boards": ("moonglade/ground/mg_boardwalk", .75), "copper": (DN + "copper", .7), "lead": (DN + "lead", .7), "flag": (DN + "flag", .85), "flag_dark": (DN + "flag_dark", .95), "mosaic": ("azshara/ground/az_drowned_mosaic", .95), "dry": (DN + "dry", .95), **{f"light_{c}": (DN + f"light_{c}", .85) for c in ("red", "gold", "blue", "green")}}, walls={"wall": (DN + "flag_dark", .42)},
    glows=[("flag", (120, 220, 220), 4.0, .14), ("mosaic", (110, 240, 225), 5.0, .2), ("boards", (255, 200, 120), 4.0, .14), ("light_red", (255, 90, 90), 3.6, .24), ("light_gold", (255, 210, 100), 3.6, .26), ("light_blue", (100, 140, 255), 3.6, .26), ("light_green", (100, 255, 160), 3.6, .2), ("dry", (255, 236, 190), 5.0, .24), ("flag_dark", (90, 160, 190), 3.0, .1)],
    bosses=[(31, 164, "The Ringer Who Can't Let Go"), (36, 90, "The Choir, All Breathing In"), (41, 34, "The Organ With the River in It"), (142, 92, "The Sexton Who Dug Up"), (123, 40, "The Bishop Who's Building a Stair"), (101, 148, "Whoever's Been Answering")], final="The Bishop Who's Building a Stair",
    dressing=[*each(3, *(("ip_bench", x, y) for x in (82, 98, 114, 130, 146, 162) for y in (86, 102))), *each(6, ("cv_court_window", 78, 74), ("cv_court_window", 110, 74), ("cv_court_window", 142, 74)), *each(5, ("vz_fallen_chandelier", 122, 106)), *each(7, ("sun_silenced_bell", 31, 156)), *each(4, ("cs_salvaged_blocks", 92, 46), ("cs_salvaged_blocks", 154, 46), ("cs_cutters_rack", 96, 52), ("cs_cutters_rack", 150, 52)), *each(7, ("dn_angel", 92, 28), ("dn_angel", 154, 28))],
    bits=[], chests=[(16, 156), (172, 108), (112, 154)],
)
_LOFT = [("ip_dresser", 4), ("cs_trunk_stack", 4), ("ip_barrel_stack", 4), ("ip_tailor_dummy", 4), ("ip_bookcase", 5)]
PLANS[ATTIC] = dict(
    seed=6002,
    rooms={"The Hatch": room(rect(50, 82, 74, 102, 2), "boards", edge=_LOFT), "The Box Room": room(rect(14, 60, 44, 86, 2), "boards", edge=_LOFT), "The Nursery": room(rect(82, 60, 112, 86, 2), "boards", edge=_LOFT), "_rug_a": room(lobes((98, 73, 8, 6)), "rug", **_bare), "Under the Ridge": room(rect(22, 14, 102, 44, 2), "boards", edge=_LOFT), "_rug_b": room(lobes((62, 29, 17, 9)), "rug", **_bare)},
    links=[([(54, 86), (40, 78)], 9, "boards"), ([(70, 86), (86, 78)], 9, "boards"), ([(28, 64), (34, 38)], 9, "boards"), ([(98, 64), (92, 38)], 9, "boards"), ([(62, 84), (62, 40)], 9, "boards")],
    pools=[(20, 66, 4, 3, 0)], water=("cold_lands/ground/cl_mere_deep", 1.0, "cold_lands/ground/cl_mere_deep", .7), solid_pools=0.6, floors={"boards": ("round_road/ground/rr_floorboards", .95), "rug": ("caelora/ground/cs_patchwork_rugs", .8)}, walls={"wall": (DN + "slate", .4)}, glows=[("boards", (255, 210, 140), 4.0, .16), ("rug", (255, 220, 160), 4.0, .16)],
    bosses=[(62, 28, "Somebody's Best Hat")], final="Somebody's Best Hat", fixed_spawns=False, dressing=[*each(4, ("ip_rocking_chair", 98, 66), ("ip_armchair", 50, 24), ("ip_music_box", 74, 24))], bits=[], chests=[(18, 80), (108, 66)],
)


def _oct(cx, cy, r, floor, **kw):
    return room(poly(*[(cx + r * 1.2 * math.cos(math.radians(22.5 + 45 * i)), cy + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]), floor, **kw)


PLANS[FONT] = dict(
    seed=6003,
    rooms={"The Rim": _oct(58, 88, 12, "lead", edge=[("ip_candelabra", 3)]), "The Shallow End": _oct(24, 62, 14, "flag", edge=_WALL), "The Deep End": _oct(92, 62, 14, "flag", edge=_WALL), "Where the Coins Go": _oct(58, 30, 24, "flag", edge=_WALL), "_coins": _oct(58, 30, 16, "mosaic", **_bare), "_gold": _oct(58, 30, 7, "light_gold", **_bare)},
    links=[([(50, 82), (34, 68)], 10, "flag"), ([(66, 82), (82, 68)], 10, "flag"), ([(28, 54), (42, 40)], 10, "flag"), ([(88, 54), (74, 40)], 10, "flag")],
    pools=[(22, 62, 5, 4, 0), (94, 62, 6, 5, 0)], water=("cold_lands/ground/cl_mere_deep", 1.0, "cold_lands/ground/cl_mere_deep", .7), solid_pools=0.7, floors={"lead": (DN + "lead", .8), "flag": (DN + "flag", .85), "mosaic": ("azshara/ground/az_drowned_mosaic", .95), "light_gold": (DN + "light_gold", .9)}, walls={"wall": (DN + "flag_dark", .45)},
    glows=[("flag", (120, 220, 220), 4.0, .16), ("mosaic", (110, 240, 225), 5.0, .22), ("light_gold", (255, 215, 110), 6.0, .34), ("lead", (170, 200, 230), 3.0, .1)], bosses=[(58, 30, "The Pike Who's Had Every Wish")], final="The Pike Who's Had Every Wish", fixed_spawns=False, dressing=[*each(6, ("priestess_statue", 40, 22), ("priestess_statue", 76, 22))], bits=[], chests=[(16, 68), (100, 68)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
PA, CH, VE, MA, JL = "Parishioner, Mid-Hymn", "Chorister, Holding the Note", "Verger With the Plate", "Mason on the Bishop's Stair", "Jelly in the Rafters"
TRASH = {SONG: [(20, 172, 58, (PA, PA, VE, PA)), (42, 158, 58, (PA, VE, PA, JL)), (30, 130, 58, (JL, PA, JL, PA)), (28, 112, 58, (VE, PA, PA, VE)), (26, 98, 58, (CH, CH, PA, CH)), (38, 64, 58, (CH, JL, CH, JL)), (30, 46, 58, (CH, CH, JL, CH)), (62, 92, 58, (PA, VE, CH, PA)), (84, 80, 58, (PA, PA, PA, CH)), (86, 104, 58, (PA, PA, VE, PA)), (112, 92, 58, (VE, PA, CH, VE)),
                (164, 92, 59, (MA, MA, VE, MA)), (124, 70, 59, (MA, CH, MA, VE)), (102, 122, 58, (JL, VE, JL, PA)), (96, 32, 59, (MA, MA, CH, MA)), (150, 34, 59, (MA, VE, MA, MA))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_ember"], "count": 5, "size": 0.25, "fall": -3, "wind": 1, "sway": 8, "spin": 0}
_SLUG = {SONG: "evensong", ATTIC: "attic", FONT: "font"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="drowned_" + _s, baked=f"assets/tiles/drowned/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("drowned_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
