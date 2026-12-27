"""
Hand-built: the Bone Country's dungeon and its two caves (docs/bone_country_brief.md, 26 Dec 2026).

THE LONG BONE (204x176), level 49-50 ... in at the Break and along the inside of the thigh. It's one long bone, so it's one long shape: dry struts by the door, red the further you go, and white and wet and new at the end
    The Way In    The Dry End  1 Splint Number Nine    The Red Reach  2 The Red, Coming Back    The Loom  3 What Knits at Night    The Theater  4 Doctor Achterberg, Who Set the Leg
    The Growing End  5 What's Making Him Better    The Cold Spot (heroic only)  The Ache
THE EAR (124x112), level 47-48 ...... the drum, three small bones, and a round room with a ring in it
THE KNUCKLE (116x104), level 48-49 .. where two bones meet, and it's as smooth as a plate

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_bone_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

MARROW, EAR, KNUCKLE = "The Long Bone", "The Ear", "The Knuckle"
FLOORS = (MARROW, EAR, KNUCKLE)
COUNTRY = "The Bone Country"
REGION = {f: COUNTRY for f in FLOORS}
SIZE = {MARROW: (204, 176), EAR: (124, 112), KNUCKLE: (116, 104)}
DOOR = {MARROW: (28, 175), EAR: (62, 111), KNUCKLE: (58, 103)}
START = {MARROW: (28, 167), EAR: (62, 103), KNUCKLE: (58, 95)}
OUTSIDE = {MARROW: (170, 146), EAR: (80, 44), KNUCKLE: (134, 154)}
DESC = {
    MARROW: "It's warm. You'd been ready for a cave. The walls are all small white arches, one on another, going up out of sight, and there's something red in every one of them. You put your hand flat on the wall, and you wait, and you find that you're holding your breath. There isn't any heartbeat. It's only growing.",
    EAR: "It goes in, and it goes round, and then it gets very quiet. Your own feet sound as if they're somebody else's. There's a wall across the end, as tight as a drum, and when you clear your throat it shivers.",
    KNUCKLE: "You squeeze in between the two bones, and then you can stand up. It's round, and it's white, and it's polished like the inside of a cup. The floor's moved about an inch since the last people were here. You can see the scratches.",
}
BN = "bone_country/ground/bn_"
_bare = dict(edge=[], bits=[])
_STRUT = [("bn_arch", 7), ("bn_rack", 5)]
_RED = [("bn_marrow_spout", 5), ("bn_arch", 7), ("mu_rib_geode", 5)]
_WARD = [("cs_herb_drying_rack", 5), ("ip_dresser", 4), ("cs_cutters_rack", 4), ("ip_candelabra", 4)]
_NEW = [("bn_marrow_spout", 5), ("bn_salt", 4), ("bn_spine", 7)]

PLANS = {}
PLANS[MARROW] = dict(
    seed=7001,
    rooms={"The Way In": room(poly((14, 152), (24, 144), (42, 146), (46, 160), (38, 170), (18, 170)), "bone", edge=_STRUT), "The Dry End": room(poly((10, 104), (22, 92), (46, 90), (60, 102), (60, 122), (46, 134), (22, 132), (10, 122)), "sponge", edge=_STRUT), "_dry": room(lobes((35, 112, 13, 11)), "bone", **_bare),
           "The Red Reach": room(poly((8, 50), (20, 38), (42, 34), (58, 44), (56, 64), (40, 74), (18, 72)), "red", edge=_RED), "_pool": room(lobes((33, 54, 12, 9)), "deep", **_bare), "The Loom": room(poly((78, 24), (94, 12), (118, 14), (128, 30), (120, 48), (96, 52), (80, 42)), "gold", edge=[("dw_bone_nest", 5), ("bn_arch", 7)]), "_web": room(lobes((103, 32, 13, 10)), "bone", **_bare),
           "The Theater": room(poly((84, 88), (98, 76), (128, 76), (142, 88), (142, 106), (128, 118), (98, 118), (84, 106)), "flags", edge=_WARD), "_table": room(rect(103, 90, 123, 104, 1), "bone", **_bare), "The Cold Spot": room(lobes((108, 150, 18, 14)), "salt", edge=[("bn_crystals", 5), ("bn_heap", 4)]), "_cold": room(lobes((108, 150, 8, 6)), "teal", **_bare),
           "The Growing End": room(poly((158, 36), (172, 22), (190, 28), (198, 50), (196, 78), (184, 94), (166, 92), (154, 76), (152, 54)), "new", edge=_NEW), "_grow": room(lobes((175, 58, 14, 18)), "red", **_bare), "_heart": room(lobes((175, 56, 7, 9)), "gold", **_bare)},
    links=[([(28, 164), (28, 174)], 13, "bone"), ([(30, 148), (34, 128)], 13, "bone"), ([(34, 96), (32, 70)], 13, "sponge"), ([(52, 48), (68, 36), (84, 32)], 13, "red"), ([(106, 48), (112, 64), (112, 80)], 13, "gold"), ([(138, 96), (150, 82), (160, 72)], 13, "flags"), ([(112, 114), (110, 138)], 9, "bone")],
    pools=[(16, 116, 4, 3, 0), (48, 60, 4, 3, 0)], water=("moonglade/ground/mg_lake_mid", 1.0, "moonglade/ground/mg_lake_mid", .8), solid_pools=0.7,
    floors={"bone": (BN + "bone", .95), "sponge": (BN + "sponge", 1.0), "red": (BN + "sponge_red", .95), "deep": (BN + "sponge_red", .7), "gold": (BN + "sponge_gold", .9), "flags": (BN + "flags", .85), "salt": (BN + "salt", .8), "teal": (BN + "canal", .95), "new": (BN + "bone_new", .85)}, walls={"wall": (BN + "wall", .5), "wall_red": (BN + "wall_red", .8)},
    glows=[("red", (255, 70, 60), 4.0, .22), ("deep", (255, 60, 50), 6.0, .3), ("gold", (255, 200, 90), 5.0, .24), ("new", (255, 170, 160), 5.0, .18), ("sponge", (255, 220, 180), 3.0, .1), ("salt", (120, 230, 255), 4.0, .2), ("teal", (90, 230, 255), 5.0, .26), ("bone", (255, 236, 200), 3.0, .1), ("flags", (255, 215, 150), 4.0, .14)],
    bosses=[(35, 111, "Splint Number Nine"), (33, 54, "The Red, Coming Back"), (103, 32, "What Knits at Night"), (113, 95, "Doctor Achterberg, Who Set the Leg"), (175, 56, "What's Making Him Better"), (108, 150, "The Ache")], final="What's Making Him Better",
    dressing=[*each(9, ("na_scaffold_tower", 20, 100), ("na_scaffold_tower", 52, 126)), *each(4, ("ip_candelabra", 101, 88), ("ip_candelabra", 125, 88), ("ip_candelabra", 101, 106), ("ip_candelabra", 125, 106)), *each(5, ("cs_camp_kettle", 36, 154)), *each(8, ("bn_spine", 162, 46), ("bn_spine", 188, 70))], bits=[], chests=[(52, 98), (122, 20), (120, 156)],
)
PLANS[EAR] = dict(
    seed=7002,
    rooms={"The Way In": room(rect(46, 84, 78, 106, 6), "old", edge=[("bn_rack", 4)]), "The Drum": room(poly((36, 62), (48, 54), (76, 54), (88, 62), (84, 78), (40, 78)), "bone", edge=[("bn_arch", 6)]), "_drum": room(lobes((62, 66, 12, 7)), "flags", **_bare), "The Hammer": room(lobes((22, 44, 14, 11)), "bone", edge=[("bn_spine", 6)]), "The Anvil": room(lobes((102, 44, 14, 11)), "bone", edge=[("bn_skull", 5)]),
           "The Round Window": room(lobes((62, 24, 27, 15)), "old", edge=[("bn_crystals", 4), ("bn_rack", 5)]), "_r1": room(lobes((62, 24, 19, 11)), "bone", **_bare), "_r2": room(lobes((62, 24, 12, 7)), "teal", **_bare), "_r3": room(lobes((62, 24, 6, 3.6)), "bone", **_bare)},
    links=[([(62, 92), (62, 72)], 10, "old"), ([(44, 62), (28, 50)], 10, "bone"), ([(80, 62), (96, 50)], 10, "bone"), ([(26, 38), (42, 28)], 10, "bone"), ([(98, 38), (82, 28)], 10, "bone")],
    pools=[(20, 46, 4, 3, 0), (104, 46, 5, 3, 0)], water=("moonglade/ground/mg_lake_mid", 1.0, "moonglade/ground/mg_lake_mid", .8), solid_pools=0.6, floors={"bone": (BN + "bone", .9), "old": (BN + "bone_old", .9), "flags": (BN + "flags", .85), "teal": (BN + "canal", .9)}, walls={"wall": (BN + "wall", .45)},
    glows=[("bone", (255, 236, 200), 3.0, .12), ("teal", (100, 240, 230), 5.0, .26), ("flags", (255, 224, 170), 4.0, .16), ("old", (240, 210, 170), 3.0, .1)], bosses=[(62, 24, "The Earwig, Fully Grown")], final="The Earwig, Fully Grown", fixed_spawns=False, dressing=[], bits=[], chests=[(16, 38), (108, 38)],
)
PLANS[KNUCKLE] = dict(
    seed=7003,
    rooms={"The Gap": room(rect(42, 78, 74, 100, 6), "old", edge=[("bn_rack", 4)]), "The Cup": room(poly((16, 58), (30, 46), (86, 46), (100, 58), (92, 74), (24, 74)), "bone", edge=[("bn_arch", 7), ("bn_heap", 4)]), "_wear": room(rect(28, 57, 88, 62, 1), "new", **_bare), "The Ball": room(lobes((58, 24, 34, 15)), "bone", edge=[("bn_arch", 7), ("bn_crystals", 4)]), "_ball": room(lobes((58, 24, 22, 9)), "flags", **_bare), "_mid": room(lobes((58, 24, 10, 5)), "salt", **_bare)},
    links=[([(58, 86), (58, 68)], 10, "old"), ([(34, 52), (34, 34)], 9, "bone"), ([(82, 52), (82, 34)], 9, "bone")],
    pools=[(26, 68, 4, 2, 0), (92, 64, 4, 3, 0)], water=("moonglade/ground/mg_lake_mid", 1.0, "moonglade/ground/mg_lake_mid", .8), solid_pools=0.6, floors={"bone": (BN + "bone", .9), "old": (BN + "bone_old", .9), "new": (BN + "bone_new", .8), "flags": (BN + "flags", .85), "salt": (BN + "salt", .8)}, walls={"wall": (BN + "wall", .45)},
    glows=[("bone", (255, 236, 200), 3.0, .12), ("new", (255, 190, 180), 4.0, .14), ("salt", (190, 250, 240), 5.0, .22), ("flags", (255, 224, 170), 4.0, .16)], bosses=[(58, 24, "What Cracks the Knuckles")], final="What Cracks the Knuckles", fixed_spawns=False, dressing=[], bits=[], chests=[(24, 54), (94, 72)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
OR, SP, MO, KN, BE = "Orderly in a Red Apron", "Splint That's Had Enough", "Red Coming Up Through the Floor", "Knitter in the Struts", "Beetle That Got Into the Warm"
TRASH = {MARROW: [(34, 158, 49, (BE, BE, OR, BE)), (34, 138, 49, (OR, SP, OR, BE)), (18, 110, 49, (SP, OR, OR, SP)), (52, 108, 49, (OR, OR, SP, BE)), (32, 82, 49, (BE, MO, BE, MO)), (18, 58, 49, (MO, MO, OR, MO)), (48, 46, 49, (MO, BE, MO, MO)), (68, 36, 49, (KN, MO, KN, BE)), (90, 38, 49, (KN, KN, BE, KN)), (118, 26, 49, (KN, KN, MO, KN)),
                  (110, 62, 50, (OR, KN, OR, SP)), (92, 98, 50, (OR, OR, SP, OR)), (134, 92, 50, (SP, OR, SP, OR)), (112, 128, 50, (BE, MO, BE, KN)), (150, 82, 50, (OR, MO, SP, MO)), (162, 66, 50, (MO, KN, MO, OR)), (186, 80, 50, (MO, MO, KN, MO, KN))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_ember"], "count": 6, "size": 0.22, "fall": -2, "wind": 1, "sway": 8, "spin": 0}
_SLUG = {MARROW: "marrow", EAR: "ear", KNUCKLE: "knuckle"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="bone_" + _s, baked=f"assets/tiles/bone_country/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("bone_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
