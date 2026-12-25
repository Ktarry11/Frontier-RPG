"""
Hand-built: Darkshore's dungeon and its two caves (docs/darkshore_brief.md, 25 Dec 2026).

THE LAMPLIT HOUSE (168x186), level 16-18. The great house under Ameth'Aran. It went into the ground whole on the night of the Sundering, and they've come back to it in the fog, and they've lit the lamps.
    The Front Door    The Long Hall    The Dining Room  1 Housekeeper Ysille    The Music Room  2 The Evening Choir    The Head of the Stair  3 Watch-Captain Theladris
    The Moonwell  4 The Held Breath    The Observatory (heroic only)  Star-Reader Velanor
CLIFFSPRING FALLS (132x124), level 14-16 ..... the cave behind the waterfall, with the stream running down the middle of it, and the naga who've dammed it
BLACKWOOD DEN (140x122), level 15-17 ......... the furbolgs' winter den, dug in under the roots

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_darkshore_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

HOUSE, FALLS, DEN = "The Lamplit House", "Cliffspring Falls", "Blackwood Den"
FLOORS = (HOUSE, FALLS, DEN)
NORTH, SOUTH = "Darkshore North", "Darkshore South"
REGION = {HOUSE: SOUTH, FALLS: NORTH, DEN: SOUTH}
SIZE = {HOUSE: (168, 186), FALLS: (132, 124), DEN: (140, 122)}
DOOR = {HOUSE: (84, 185), FALLS: (66, 123), DEN: (44, 121)}
START = {HOUSE: (84, 177), FALLS: (66, 115), DEN: (44, 113)}
OUTSIDE = {HOUSE: (128, 54), FALLS: (146, 56), DEN: (166, 178)}
FAST = (84, 92)
DESC = {
    HOUSE: "It's dry in here, and it oughtn't to be. There's a long hall with a carpet down it, and every lamp's been lit. Somebody's laid the table. The fog comes in under the doors, about as high as your ankles, and it goes about the place as though it's got things to do.",
    FALLS: "You come in through the water, and it's cold enough to make you shout. The stream runs down the middle of the cave, and there's far too little of it. Somebody further up has built something across it.",
    DEN: "It smells of bear, and wet leaves, and honey. They've dug it out by hand, and there are claw marks all the way up the walls, as neat as a plowed field. It ought to be full of sleeping people. They're all awake.",
}
MG, FE, SK, CS, PL = "moonglade/ground/", "feralas/ground/", "sky/ground/", "caelora/ground/", "plaguelands/ground/"
_bare = dict(edge=[], bits=[])
_RUIN = [("broken_column", 4), ("ash_elf_statue_head", 3)]
_HOME = [("ip_drawers", 3), ("ip_chair", 2)]
_NET = [("sn_driftwood_salt", 3), ("fe_clam_basin", 3)]
_FUR = [("ash_log_pile", 3), ("skull_tusk_cluster", 2)]

PLANS = {}
PLANS[HOUSE] = dict(
    seed=5101,
    rooms={
        "The Front Door": room(rect(72, 154, 96, 180, 2), "flag", edge=_RUIN), "The Long Hall": room(rect(64, 104, 104, 154, 1), "flag", edge=[("ip_candelabra", 4)]), "_runner": room(rect(79, 98, 89, 176, 0), "runner", **_bare),
        "The Dining Room": room(rect(16, 104, 54, 142, 2), "wood", edge=_HOME), "The Music Room": room(rect(114, 104, 152, 142, 2), "wood", edge=[("ip_chair", 2)]), "_rugw": room(lobes((35, 123, 12, 10)), "rug", **_bare), "_ruge": room(lobes((133, 123, 12, 10)), "rug", **_bare),
        "The Head of the Stair": room(rect(74, 80, 94, 106, 0), "flag", edge=[]), "The Moonwell": room(lobes((84, 48, 36, 30)), "moon", edge=_RUIN), "_rim": room(lobes((84, 44, 18, 14)), "pale", **_bare),
        "The Observatory": room(rect(128, 26, 156, 60, 3), "wood", edge=[("ip_drawers", 3)]),
    },
    links=[([(84, 160), (84, 146)], 15, "flag"), ([(70, 124), (48, 124)], 9, "flag"), ([(98, 124), (120, 124)], 9, "flag"), ([(84, 110), (84, 64)], 13, "flag"), ([(112, 46), (134, 44)], 9, "moon")],
    pools=[(84, 42, 12, 9, 0)], water=(MG + "mg_moonwell_water", .85, MG + "mg_moonwell_water", .65), solid_pools=0.8,
    floors={"flag": (MG + "mg_barrow_flags", .9), "runner": (SK + "ae_royal_carpet", .6), "wood": (MG + "mg_boardwalk", .7), "rug": (SK + "ab_blue_carpet", .55), "moon": (MG + "mg_moon_flags", .72), "pale": (MG + "mg_pale_stone", .85)}, walls={"wall": (MG + "mg_cliff_wall", .42)},
    glows=[("rug", (200, 215, 255), 5.0, .2), ("pale", (150, 195, 255), 6.0, .26), ("runner", (210, 215, 255), 3.0, .08)],
    bosses=[(35, 122, "Housekeeper Ysille"), (133, 122, "The Evening Choir"), (84, 96, "Watch-Captain Theladris"), (84, 64, "The Held Breath"), (144, 42, "Star-Reader Velanor")], final="The Held Breath",
    dressing=[*each(4, ("ip_candelabra", 22, 110), ("dm_harp", 142, 112), ("cs_lens_telescope", 148, 32), ("ash_elune_statue", 84, 24)), *each(6, ("ab_banquet_table", 26, 134), ("ab_banquet_table", 44, 134))], bits=[], chests=[(48, 136), (118, 110), (152, 54)],
)
PLANS[FALLS] = dict(
    seed=5102,
    rooms={"The Way In": room(lobes((66, 104, 13, 11)), "wet", edge=_NET), "Behind the Water": room(poly((24, 72), (38, 62), (62, 62), (86, 58), (90, 74), (76, 88), (50, 90), (30, 86)), "wet", edge=_NET), "The Drying Rocks": room(poly((12, 40), (26, 32), (44, 38), (46, 54), (30, 62), (14, 56)), "stone", edge=_NET), "The Weir": room(poly((58, 30), (76, 18), (104, 16), (122, 30), (124, 54), (106, 62), (84, 54), (64, 48)), "stone", edge=[("fe_coral_totem", 4)])},
    links=[([(66, 106), (62, 84)], 13, "wet"), ([(42, 72), (30, 52)], 9, "wet"), ([(34, 42), (62, 36), (78, 38)], 9, "stone"), ([(76, 66), (84, 48)], 9, "wet")],
    pools=[(56, 78, 8, 4, 0), (94, 28, 13, 5, 0), (22, 44, 4, 4, 0), (76, 60, 3, 4, 0)], water=(MG + "mg_shallows_stone", .7, FE + "fe_sea_mid", .7), solid_pools=0.7,
    floors={"wet": (MG + "mg_river_stones", .75), "stone": (FE + "fe_tide_rock", .8)}, walls={"wall": (FE + "fe_sea_cliff", .42)}, glows=[("stone", (150, 210, 255), 2.4, .1)],
    bosses=[(92, 44, "Lady Vesthra of the Weir")], final="Lady Vesthra of the Weir", fixed_spawns=False, dressing=[*each(4, ("fe_coral_brazier", 104, 40), ("grotto_fishing_net", 24, 56))], bits=[], chests=[(20, 52), (114, 54)],
)
PLANS[DEN] = dict(
    seed=5103,
    rooms={"The Way In": room(lobes((44, 102, 13, 10)), "earth", edge=_FUR), "The Common Hearth": room(poly((30, 60), (46, 52), (70, 54), (86, 62), (82, 78), (66, 86), (42, 86), (30, 76)), "leaf", edge=[("ip_barrel_stack", 3)]), "The Larder": room(poly((10, 40), (24, 34), (36, 42), (34, 56), (18, 62), (8, 54)), "earth", edge=[("ip_barrel_stack", 3)]), "The Sleeping Shelves": room(poly((94, 66), (118, 60), (128, 74), (122, 92), (100, 94), (90, 82)), "leaf", edge=[]), "The Elder's Hollow": room(poly((70, 30), (84, 16), (108, 14), (122, 26), (118, 42), (98, 48), (76, 46)), "moss", edge=[("ash_glow_mushrooms", 3)])},
    links=[([(44, 104), (52, 80)], 13, "earth"), ([(40, 64), (24, 52)], 9, "earth"), ([(76, 72), (104, 78)], 11, "leaf"), ([(66, 62), (84, 38)], 9, "earth"), ([(110, 70), (108, 42)], 9, "earth")],
    pools=[], floors={"earth": (MG + "mg_barrow_earth", .85), "leaf": (MG + "mg_dew_litter", .85), "moss": (MG + "mg_glow_moss", .7)}, walls={"wall": (MG + "mg_root_floor", .4)}, glows=[("moss", (160, 220, 255), 3.0, .16), ("leaf", (255, 190, 120), 2.6, .12)],
    bosses=[(98, 30, "Den-Mother Urshka")], final="Den-Mother Urshka", fixed_spawns=False, dressing=[*each(4, ("ash_furbolg_bonfire", 58, 68), ("den_leg_bones", 16, 44))], bits=[], chests=[(18, 54), (116, 84)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
SV, GS, WG, HM, LP = "Servant Who Stayed On", "Guest, Late for Dinner", "Watchman of Ameth'Aran", "Hound of the House", "Lamp-Mist"
TRASH = {HOUSE: [(84, 158, 16, (SV, SV, HM)), (72, 138, 16, (GS, SV, GS)), (97, 134, 16, (HM, HM, WG)), (42, 112, 16, (SV, GS, SV)), (125, 134, 17, (GS, GS, LP)), (84, 118, 17, (WG, WG, HM)), (62, 56, 17, (LP, LP, WG)), (106, 58, 17, (LP, WG, LP))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 6, "size": 0.3, "fall": -2, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {HOUSE: "house", FALLS: "falls", DEN: "den"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="darkshore_" + _s, baked=f"assets/tiles/darkshore/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
PLANS[HOUSE]["effects"] = dict(shade={"layer": "shade_cave_vignette", "strength": .1}, weather=[{"layer": "atm_ground_fog", "strength": 0.2, "floor": 0.2, "tile": 18, "speed": (3, 1)}], particles=_DUST)
KIT = CaveKit("darkshore_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
