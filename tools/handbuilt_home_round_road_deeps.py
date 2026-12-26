"""
Hand-built: the Round Road's dungeon and its two caves (docs/round_road_brief.md, 26 Dec 2026).

THE EIGHTY-EIGHTH (184x200), level 24-26 ... the last temple, up in the cloud. A gate with somebody on each side of it, a court with a bell, a long store where everybody put things down, and the hall where you leave your staff.
    The Gate  1 The One Who Says Ah  2 The One Who Says Um    The Bell Court  3 The Bell Nobody's Rung    The Store  4 Everything They Were Carrying    The Staff Hall  5 Everybody's Staff
    The Guest Rooms (heroic only)  The Landlady, Who'd Rather You Stayed
THE WHIRL (128x120), level 23-24 .......... behind the falling water at the Cape: a pool, a shelf and the falls that the carp's trying to get up
THE KITCHEN ON THE PASS (112x104), level 24-25 ... four rooms, and one that you're not to look in

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_round_road_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

LAST, WHIRL, KITCHEN = "The Eighty-Eighth", "The Whirl", "The Kitchen on the Pass"
FLOORS = (LAST, WHIRL, KITCHEN)
ROAD = "The Round Road"
REGION = {f: ROAD for f in FLOORS}
SIZE = {LAST: (184, 200), WHIRL: (128, 120), KITCHEN: (112, 104)}
DOOR = {LAST: (92, 199), WHIRL: (24, 119), KITCHEN: (56, 103)}
START = {LAST: (92, 191), WHIRL: (24, 111), KITCHEN: (56, 95)}
OUTSIDE = {LAST: (120, 86), WHIRL: (212, 92), KITCHEN: (150, 18)}
DESC = {
    LAST: "It's dark, and it's all wood, and somebody's been keeping the candles lit. There are walking staffs on the walls. They go up past where the light does. You can hear one of them knocking on the floor, a long way in, quite patiently.",
    WHIRL: "It's a noise first, and then it's wet, and then you're behind it. The whole of the sea's going round, just there, on the other side of the water. Something enormous goes up past you in the dark, and a moment later it comes down.",
    KITCHEN: "It's warm in here. There's a pot on, and there's a cushion, and it smells wonderful. There's a paper door at the back with a light behind it. \"I'll only be a minute, dear,\" says somebody.",
}
RR, FE = "round_road/ground/", "feralas/ground/"
_TEMPLE = [("rr_staff_rack", 3), ("rr_stone_lantern", 5)]
_STAFFS = [("rr_staff_rack", 3), ("rr_staff_rack", 3), ("rr_staff_heap", 5)]
_GOODS = [("ash_travel_trunks", 3), ("rr_hat_stand", 4), ("rr_firewood", 3)]
_ROCK = [("fe_moss_boulder", 4), ("fe_river_boulders", 4)]
_KITCHEN = [("rr_persimmon_rack", 4), ("rr_firewood", 3)]

PLANS = {}
PLANS[LAST] = dict(
    seed=5601,
    rooms={
        "The Gate": room(rect(66, 164, 118, 194, 3), "paving", edge=_TEMPLE), "The Bell Court": room(poly((52, 118), (132, 116), (138, 128), (134, 146), (50, 148), (46, 132)), "gravel", edge=[("rr_stone_lantern", 5), ("rr_jizo_row", 3)]),
        "The Store": room(poly((12, 74), (60, 70), (64, 88), (58, 104), (14, 106), (8, 90)), "boards", edge=_GOODS), "The Staff Hall": room(rect(60, 14, 128, 60, 4), "boards", edge=_STAFFS), "The Long Gallery": room(rect(120, 74, 172, 90, 2), "boards", edge=_TEMPLE),
        "_runner": room(rect(88, 160, 96, 196), "boards"), "_isle_a": room(lobes((68, 130, 8, 5), (62, 134, 5, 4)), "moss"), "_isle_b": room(lobes((116, 138, 9, 4), (122, 134, 5, 4)), "moss"), "_bell_step": room(rect(82, 118, 102, 134, 3), "paving"),
        "_aisle": room(rect(18, 84, 56, 91), "matting"), "_ring": room(rect(76, 20, 112, 46, 6), "matting"), "_middle": room(rect(82, 25, 106, 41, 4), "dark"), "_gallery_run": room(rect(122, 79, 170, 85), "matting"), "_tea_room": room(rect(160, 26, 170, 36), "gravel"),
        "The Guest Rooms": room(poly((140, 24), (170, 22), (176, 36), (172, 54), (144, 56), (138, 40)), "matting", edge=[("rr_hat_stand", 4)]),
    },
    links=[([(92, 170), (92, 142)], 13, "paving"), ([(62, 124), (40, 114), (36, 98)], 12, "boards"), ([(122, 122), (140, 108), (146, 86)], 12, "boards"), ([(54, 80), (70, 68), (84, 52)], 13, "boards"), ([(126, 80), (114, 68), (106, 52)], 13, "boards"), ([(122, 38), (146, 40)], 8, "matting")],
    pools=[(128, 124, 5, 3, 0), (56, 122, 4, 3, 0)], water=(RR + "rr_river", .8, RR + "rr_river", .6), solid_pools=0.7, floors={"moss": (RR + "rr_moss", .95), "dark": (RR + "rr_floorboards", .5), "paving": (RR + "rr_temple_paving", .9), "gravel": (RR + "rr_raked_gravel", .85), "boards": (RR + "rr_floorboards", .85), "matting": (RR + "rr_matting", .62)}, walls={"wall": (RR + "rr_floorboards", .3)},
    glows=[("boards", (255, 190, 110), 4.0, .2), ("matting", (255, 205, 140), 5.0, .26), ("gravel", (190, 205, 235), 4.0, .1)],
    bosses=[(78, 176, "The One Who Says Ah"), (106, 176, "The One Who Says Um"), (92, 128, "The Bell Nobody's Rung"), (34, 86, "Everything They Were Carrying"), (94, 32, "Everybody's Staff"), (158, 38, "The Landlady, Who'd Rather You Stayed")], final="Everybody's Staff",
    dressing=[*each(8, ("rr_staff_heap", 74, 22), ("rr_staff_heap", 114, 22)), *each(7, ("rr_bell_shelter", 92, 122)), *each(8, ("rr_maple_red", 66, 130), ("rr_maple_gold", 118, 136)), *each(7, ("rr_maple_red", 124, 138)), *each(6, ("rr_wayside_shrine", 94, 20)), *each(5, ("rr_stone_lantern", 72, 48), ("rr_stone_lantern", 116, 48), ("rr_stone_lantern", 60, 130), ("rr_stone_lantern", 126, 130)), *each(4, ("rr_water_basin", 108, 138), ("rr_steps", 92, 160))], bits=[], chests=[(16, 98), (166, 80), (124, 20)],
)
PLANS[WHIRL] = dict(
    seed=5602,
    rooms={"The Way In": room(lobes((24, 104, 12, 11)), "stones", edge=_ROCK), "Behind the Water": room(poly((22, 74), (52, 66), (80, 74), (84, 90), (56, 98), (26, 92)), "wet", edge=_ROCK), "The Dry Shelf": room(poly((92, 78), (112, 72), (120, 86), (114, 102), (96, 104), (88, 92)), "stones", edge=_ROCK), "_bank_a": room(lobes((34, 88, 10, 5), (74, 92, 9, 4)), "stones"), "_bank_b": room(lobes((48, 44, 12, 5), (88, 24, 9, 6)), "stones"), "_moss": room(lobes((40, 24, 8, 5), (90, 42, 7, 5)), "moss"), "The Last Ten Feet": room(poly((36, 14), (88, 10), (104, 28), (94, 50), (46, 54), (28, 34)), "wet", edge=_ROCK)},
    links=[([(24, 106), (38, 84)], 11, "stones"), ([(76, 84), (98, 88)], 9, "stones"), ([(58, 74), (64, 46)], 11, "wet")],
    pools=[(52, 82, 10, 5, 12), (70, 24, 15, 7, 0), (108, 90, 4, 3, 0), (40, 38, 4, 3, 20)], water=(RR + "rr_river", .7, RR + "rr_sea", .7), solid_pools=0.7,
    floors={"moss": (RR + "rr_moss", .85), "stones": (RR + "rr_river_stones", .8), "wet": (RR + "rr_cliff", .8)}, walls={"wall": (RR + "rr_cliff", .4)}, glows=[("wet", (150, 215, 235), 4.0, .16)],
    bosses=[(68, 42, "The Carp That Got Up the Falls")], final="The Carp That Got Up the Falls", fixed_spawns=False, dressing=[*each(7, ("fe_small_falls", 66, 14))], bits=[], chests=[(114, 82), (30, 88)],
)
PLANS[KITCHEN] = dict(
    seed=5603,
    rooms={"The Way In": room(rect(42, 82, 70, 98, 2), "matting", edge=[("rr_hat_stand", 4)]), "The Warm Room": room(rect(34, 52, 78, 74, 3), "matting", edge=_KITCHEN), "_boards": room(rect(34, 66, 78, 74), "boards"), "_hearth": room(rect(50, 56, 62, 63), "earth"), "_mat": room(rect(48, 20, 72, 32, 2), "matting"), "The Yard": room(poly((8, 44), (24, 38), (28, 56), (24, 74), (8, 70)), "earth", edge=[("rr_firewood", 3), ("fe_bone_pile", 3)]), "The Other Room": room(rect(30, 14, 90, 40, 3), "boards", edge=[("fe_bone_pile", 3)])},
    links=[([(56, 86), (56, 68)], 9, "matting"), ([(40, 60), (20, 58)], 8, "earth"), ([(62, 58), (62, 32)], 9, "boards")],
    pools=[], floors={"matting": (RR + "rr_matting", .62), "boards": (RR + "rr_floorboards", .6), "earth": (RR + "rr_path", .8)}, walls={"wall": (RR + "rr_floorboards", .28)}, glows=[("matting", (255, 200, 130), 5.0, .3), ("boards", (200, 90, 70), 3.0, .12)],
    bosses=[(60, 26, "The Old Woman With the Good Knife")], final="The Old Woman With the Good Knife", fixed_spawns=False, dressing=[*each(3, ("tau_cook_fire", 56, 62))], bits=[], chests=[(82, 20), (14, 50)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
WK, LA, BU, HO = "Walker Who Nearly Got There", "Temple Lantern", "Bundle That Nobody Wanted", "Hornet in the Rafters"
TRASH = {LAST: [(92, 156, 24, (WK, WK, LA)), (66, 140, 24, (LA, LA, WK)), (118, 140, 24, (WK, LA, WK)), (48, 118, 25, (WK, HO, WK)), (52, 96, 25, (BU, BU, BU)), (18, 82, 25, (BU, HO, BU)), (138, 110, 25, (WK, WK, HO)), (156, 82, 25, (LA, WK, LA, WK)), (132, 82, 25, (HO, HO, HO)), (70, 66, 25, (WK, BU, WK, BU)), (112, 66, 25, (WK, WK, LA, WK)), (72, 34, 25, (WK, WK, WK)), (118, 34, 25, (LA, WK, WK))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 6, "size": 0.3, "fall": -2, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {LAST: "last", WHIRL: "whirl", KITCHEN: "kitchen"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="round_road_" + _s, baked=f"assets/tiles/round_road/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("round_road_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
