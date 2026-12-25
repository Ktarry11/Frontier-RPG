"""
Hand-built: the Hinterlands' dungeon and its two caves (docs/hinterlands_brief.md, 25 Dec 2026).

JINTHA'ALOR (200x216), level 50-52 ... the stair. Back and forth up the mountain, a landing on each side, with a flight between each two, and it gets newer as it goes up, until the last step's still wet.
    The Skull Gate    The First Landing  1 Toll-Keeper Mazj'in    The Kennels  2 Old Gnasher    The Drum Pit    The Prayer Landing  3 Vile Priestess Hexx    The Shut Door (the wind that's in there)  4 The Wind Under the Stair
    The Top Step  5 Step Nine Thousand and One    The Empty Seat (heroic only)  What They Thought Was Up There
THE STAIR UNDER THE STAIR (208x208), level 51-52 ... everybody who was ever thrown off the top came down here, and they've built it again, downward. One great shaft, with a ledge all the way around it, and an island in the middle where they land.
    The Way Down    The Shelf of Sandals  2 Ix'wani, Who Pairs the Sandals    The Ledge  1 The First One Over    The Other Temple  4 High Priest Mal'kiri    Where They Land  3 Everybody Who Landed
    The Bottom Step  5 Somebody Who's Still Falling    The Place He Stood (heroic only)  The Hand in Your Back
THE WEAVER'S CUT (132x120), level 48-50 .... a crack under Shadra'Alor, hung with web from end to end
SKULK ROCK (128x124), level 49-51 .......... a hill that somebody split, with something green and slow in the bottom of it

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_hinterlands_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

STAIR, CUT, ROCK, UNDER = "Jintha'Alor", "The Weaver's Cut", "Skulk Rock", "The Stair Under the Stair"
FLOORS = (STAIR, UNDER, CUT, ROCK)
WEST, EAST = "Hinterlands West", "Hinterlands East"
REGION = {STAIR: EAST, UNDER: EAST, CUT: WEST, ROCK: EAST}
SIZE = {UNDER: (208, 208), STAIR: (200, 216), CUT: (132, 120), ROCK: (128, 124)}
DOOR = {UNDER: (104, 207), STAIR: (44, 215), CUT: (60, 119), ROCK: (40, 123)}
START = {UNDER: (104, 199), STAIR: (44, 207), CUT: (60, 111), ROCK: (40, 115)}
OUTSIDE = {UNDER: (104, 176), STAIR: (28, 176), CUT: (138, 146), ROCK: (138, 86)}
FAST = (118, 134)
DESC = {
    UNDER: "It goes down. It's the same steps, one for one, only they're going the wrong way, and they're cut out of the dark. There's a hole in the middle of it, and you can't see the bottom, and you can't see the top. Somebody goes past you, quite slowly, with his arms out. You hear him for a long time after that.",
    STAIR: "It's steps, and then it's more steps. The bottom ones are so worn that they've got a dip in the middle. There's moss on them. Further up there isn't any moss, and further than that there's stone dust, and it's still coming down.",
    CUT: "You've got to go in sideways. It opens out after that, and it's soft underfoot, and it's soft on the walls. Everything that you touch, something at the other end feels it.",
    ROCK: "Somebody hit this hill very hard, a long time ago, and it came open. It's wet all the way down, and it's green, and the green's moving. It isn't in any hurry.",
}
FE, STV, MG, PL = "feralas/ground/", "stranglethorn/materials/", "moonglade/ground/", "plaguelands/ground/"
_bare = dict(edge=[], bits=[])
_OLD = [("stv_troll_column", 5), ("stv_stone_pile", 3)]
_NEW = [("stv_troll_brazier", 3), ("stv_stone_pile", 3)]
_WEB = [("fe_egg_cluster", 3)]
_ROCK = [("fe_moss_boulder", 4), ("fe_giant_mushrooms", 4)]

PLANS = {}
PLANS[STAIR] = dict(
    seed=5201,
    rooms={
        "The Skull Gate": room(poly((24, 194), (64, 190), (72, 204), (66, 213), (22, 213), (16, 204)), "old", edge=_OLD), "The First Landing": room(poly((86, 166), (174, 160), (184, 172), (180, 188), (94, 194), (82, 182)), "old", edge=_OLD), "The Kennels": room(poly((132, 200), (152, 197), (186, 199), (190, 210), (128, 212)), "dirt", edge=[("stv_troll_skull_pile", 3), ("stv_troll_cage", 4)]),
        "The Drum Pit": room(lobes((50, 142, 25, 17)), "sand", edge=[("stv_troll_war_drum", 4), ("stv_troll_skull_fence", 3)]), "The Prayer Landing": room(rect(88, 110, 152, 142, 3), "mid", edge=[("stv_troll_fetish_rack", 4), ("stv_troll_column", 5)]), "The Shut Door": room(poly((168, 104), (186, 98), (194, 112), (190, 130), (174, 134), (164, 120)), "wind", edge=[("fe_hippogryph_nest", 5)]),
        "The Last Landing": room(poly((16, 72), (40, 66), (74, 68), (78, 92), (52, 100), (20, 96)), "new", edge=_NEW), "The Top Step": room(poly((92, 28), (144, 22), (152, 38), (148, 56), (98, 60), (88, 46)), "new", edge=_NEW), "The Empty Seat": room(poly((166, 10), (184, 8), (194, 22), (188, 40), (172, 44), (160, 28)), "wind", edge=[]),
    },
    links=[([(62, 204), (84, 196), (100, 184)], 13, "old"), ([(156, 186), (158, 202)], 10, "dirt"), ([(166, 170), (150, 152), (136, 136)], 13, "mid"), ([(92, 132), (70, 140)], 11, "mid"), ([(150, 122), (170, 118)], 9, "mid"), ([(96, 118), (76, 104), (60, 90)], 13, "mid"), ([(62, 76), (80, 62), (100, 46)], 13, "new"), ([(146, 38), (166, 28)], 9, "new")],
    pools=[], floors={"old": (STV + "stv_ruin", .82), "mid": (STV + "stv_ruin", 1.0), "new": (STV + "stv_plaza", 1.02), "sand": (STV + "stv_arena_sand", .85), "dirt": (FE + "fe_ogre_dirt", .85), "wind": (FE + "fe_marble_moss", 1.0)}, walls={"wall": (FE + "fe_granite_cliff", .5)},
    glows=[("new", (255, 205, 140), 4.0, .14), ("wind", (190, 225, 255), 5.0, .18), ("sand", (255, 170, 90), 4.0, .14)],
    bosses=[(150, 174, "Toll-Keeper Mazj'in"), (160, 205, "Old Gnasher"), (120, 122, "Vile Priestess Hexx"), (180, 116, "The Wind Under the Stair"), (124, 38, "Step Nine Thousand and One"), (178, 24, "What They Thought Was Up There")], final="Step Nine Thousand and One",
    dressing=[*each(6, ("stv_troll_altar", 120, 113), ("stv_troll_idol_head", 28, 80), ("stv_troll_idol_head", 104, 32), ("stv_troll_idol_head", 140, 30), ("stv_troll_obelisk", 96, 170), ("stv_troll_obelisk", 40, 196)), *each(5, ("stv_troll_steps", 86, 192), ("stv_troll_steps", 150, 148), ("stv_troll_steps", 76, 108), ("stv_troll_steps", 82, 58), ("stv_troll_brazier", 46, 142)), *each(4, ("ip_chair", 178, 16))], bits=[], chests=[(182, 204), (34, 146), (188, 126), (24, 90)],
)
_BONE = [("stv_troll_skull_pile", 3), ("stv_troll_column_fallen", 4)]


def _arc(a0, a1, r, cx=104, cy=104, step=12):
    import math
    n = max(2, int(abs(a1 - a0) / step))
    return [(round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 1), round(cy + r * .92 * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 1)) for i in range(n + 1)]


PLANS[UNDER] = dict(
    seed=5204,
    rooms={
        "The Way Down": room(poly((88, 178), (120, 178), (124, 204), (84, 204)), "old", edge=_BONE), "The Shelf of Sandals": room(poly((10, 118), (34, 110), (44, 124), (42, 150), (20, 154), (8, 138)), "dust", edge=[("ip_drawers", 3), ("stv_troll_baskets", 3)]), "The Ledge": room(poly((154, 140), (182, 132), (196, 146), (190, 166), (166, 172), (150, 158)), "old", edge=_BONE),
        "The Other Temple": room(poly((12, 34), (46, 22), (58, 36), (54, 60), (28, 70), (10, 56)), "dark", edge=[("stv_troll_fetish_rack", 4), ("stv_troll_column", 5)]), "Where They Land": room(lobes((104, 104, 21, 17)), "bone", edge=_BONE), "The Bottom Step": room(poly((142, 22), (176, 14), (196, 30), (192, 58), (164, 66), (142, 50)), "dark", edge=[("stv_troll_idol_head", 5)]),
        "The Place He Stood": room(poly((88, 8), (112, 6), (122, 18), (114, 32), (92, 32), (82, 20)), "pale", edge=[]),
    },
    links=[([(104, 184), (104, 164)], 13, "old"), (_arc(90, 180, 62), 13, "old"), (_arc(90, 0, 62), 13, "old"), (_arc(180, 270, 62), 13, "dark"), (_arc(0, -90, 62), 13, "dark"), ([(44, 122), (32, 130)], 11, "old"), ([(158, 136), (168, 148)], 11, "old"), ([(60, 64), (44, 50)], 11, "dark"), ([(148, 60), (160, 46)], 11, "dark"), ([(42, 104), (66, 104), (92, 104)], 9, "bone"), ([(166, 104), (142, 104), (116, 104)], 9, "bone"), ([(102, 47), (102, 26)], 9, "pale")],
    pools=[], floors={"old": (STV + "stv_ruin", .62), "dark": (STV + "stv_ruin", .46), "dust": ("tirisfal/materials/tf_crypt_floor", .8), "bone": ("tirisfal/materials/tf_bone_dirt", .8), "pale": (STV + "stv_plaza", 1.0)}, walls={"wall": ("tirisfal/materials/tf_crypt_wall", .3)},
    glows=[("bone", (130, 235, 200), 5.0, .2), ("dark", (110, 200, 190), 4.0, .1), ("pale", (255, 236, 190), 6.0, .3)],
    bosses=[(174, 152, "The First One Over"), (26, 134, "Ix'wani, Who Pairs the Sandals"), (104, 104, "Everybody Who Landed"), (34, 46, "High Priest Mal'kiri, Who Did the Pushing"), (170, 40, "Somebody Who's Still Falling"), (102, 18, "The Hand in Your Back")], final="Somebody Who's Still Falling",
    dressing=[*each(6, ("stv_troll_altar", 30, 34), ("stv_troll_idol_head", 176, 26), ("stv_troll_obelisk", 188, 156)), *each(4, ("stv_troll_steps", 104, 172), ("stv_troll_steps", 60, 150), ("stv_troll_steps", 148, 150), ("stv_troll_steps", 58, 60), ("stv_troll_steps", 150, 60), ("stv_troll_brazier", 92, 182), ("stv_troll_brazier", 116, 182))], bits=[], chests=[(14, 144), (188, 160), (18, 50), (186, 52)],
)
PLANS[CUT] = dict(
    seed=5202,
    rooms={"The Way In": room(lobes((60, 104, 12, 11)), "web", edge=_WEB), "The Long Thread": room(poly((30, 78), (48, 68), (76, 70), (96, 64), (104, 74), (92, 86), (62, 88), (38, 90)), "web", edge=_WEB), "The Larder": room(poly((10, 44), (26, 34), (42, 42), (42, 58), (24, 64), (12, 58)), "stone", edge=[("fe_bone_pile", 3)]), "The Loom": room(poly((62, 22), (86, 12), (112, 18), (122, 36), (110, 52), (82, 52), (64, 42)), "web", edge=_WEB)},
    links=[([(60, 106), (58, 82)], 11, "web"), ([(42, 80), (28, 54)], 9, "stone"), ([(92, 74), (92, 46)], 11, "web"), ([(36, 48), (68, 34)], 8, "stone")],
    pools=[(20, 48, 4, 3, 0)], water=(FE + "fe_river_shallow", .6, FE + "fe_river_deep", .6), solid_pools=0.7,
    floors={"web": (PL + "pl_web_floor" if False else "tirisfal/materials/tf_cobweb_floor", .9), "stone": ("tirisfal/materials/tf_cave_floor", .9)}, walls={"wall": (FE + "fe_granite_cliff", .4)}, glows=[("web", (200, 220, 235), 3.0, .1)],
    bosses=[(94, 32, "The Last of Shadra's Daughters")], final="The Last of Shadra's Daughters", fixed_spawns=False, dressing=[*each(4, ("fe_egg_cluster", 104, 40), ("fe_egg_cluster", 78, 30))], bits=[], chests=[(16, 56), (100, 78)],
)
PLANS[ROCK] = dict(
    seed=5203,
    rooms={"The Way In": room(lobes((40, 104, 12, 11)), "stone", edge=_ROCK), "The Split": room(poly((26, 90), (34, 60), (30, 34), (44, 28), (54, 44), (50, 70), (56, 90), (42, 98)), "stone", edge=_ROCK), "The Drip Shelf": room(poly((68, 74), (90, 68), (110, 76), (114, 92), (94, 102), (72, 96)), "slime", edge=_ROCK), "The Bottom": room(poly((68, 20), (90, 12), (112, 20), (118, 40), (102, 54), (78, 50), (66, 38)), "slime", edge=_ROCK)},
    links=[([(40, 106), (40, 84)], 12, "stone"), ([(48, 80), (76, 84)], 9, "stone"), ([(46, 40), (74, 34)], 9, "stone"), ([(96, 76), (94, 46)], 9, "slime")],
    pools=[(98, 88, 6, 4, 0), (104, 28, 6, 4, 0), (76, 42, 3, 3, 0)], water=(FE + "fe_marsh_grass" if False else "tirisfal/materials/tf_plague_slime", .6, "tirisfal/materials/tf_plague_slime", .5), solid_pools=0.7,
    floors={"stone": (FE + "fe_moss_stones", .85), "slime": (FE + "fe_moss", .8)}, walls={"wall": (FE + "fe_granite_cliff", .42)}, glows=[("slime", (160, 235, 130), 3.0, .16)],
    bosses=[(90, 30, "The Slow Green")], final="The Slow Green", fixed_spawns=False, dressing=[], bits=[], chests=[(108, 96), (38, 34)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
SL, HB, KN, SD, GU = "Step-Layer, Long Dead", "Vilebranch Headhunter", "Vilebranch Kennel Dog", "Vilebranch Soul-Drummer", "Gust That Can't Get Out"
FA, FH, FD, LG = "Fallen Axe-Bearer", "Fallen Headhunter", "Fallen Witch Doctor", "Landing Ghost"
TRASH = {UNDER: [(104, 176, 51, (FA, FH, FA)), (132, 158, 51, (FA, FA, FD)), (74, 156, 51, (FH, FD, FH)), (50, 130, 51, (LG, LG, LG)), (166, 118, 51, (FA, FH, FA, FD)), (76, 104, 51, (LG, LG, FA)), (132, 104, 51, (LG, LG, FA)), (46, 84, 52, (FD, FA, FD)), (68, 54, 52, (FA, FH, FA, FH)), (160, 84, 52, (FA, FD, FA, FD)), (136, 54, 52, (LG, LG, LG, LG)), (150, 30, 52, (FA, FA, FH, FD))], STAIR: [(56, 200, 50, (HB, HB, KN)), (106, 180, 50, (HB, SD, HB)), (128, 170, 50, (SL, SL, SL)), (140, 204, 50, (KN, KN, HB)), (150, 152, 50, (SL, SL, SL, SL)), (52, 138, 51, (SD, HB, SD, HB)), (100, 130, 51, (HB, SD, HB)), (142, 130, 51, (SL, SL, SD)), (168, 112, 51, (GU, GU, GU)), (60, 84, 51, (SL, SL, SL, SL)), (32, 86, 51, (SL, SD, SL, SD)), (82, 60, 51, (SL, SL, GU, SL)), (106, 44, 51, (SL, SL, SL))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 6, "size": 0.3, "fall": -2, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {UNDER: "under", STAIR: "stair", CUT: "cut", ROCK: "rock"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="hinterlands_" + _s, baked=f"assets/tiles/hinterlands/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("hinterlands_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
