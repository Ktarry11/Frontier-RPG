"""
Hand-built: the Wishing Well's dungeon and its two caves (docs/wishing_well_brief.md, 25 Dec 2026).

THE DANDELION (176x184), level 23-25. It's a dandelion clock. Somebody blew on it once, and wished, and there's one seed left.
    The Root (the way in)     The Stem  1 What They Had Instead of a Pony     The Leaf     The Seed Head, all round     2 The Genie's Small Print  (west)    3 The Wish to Be Left Alone (east)     The Middle  4 The Wish With No Penny
    The Last Seed (heroic only)  The Breath That Blew It
THE BUCKET (112x112), level 20-22 ....... a bucket, with its handle up and the rope still on
THE BIRTHDAY (132x116), level 22-24 ..... a birthday cake, with five candles, and one of them's still lit

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_wishing_well_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE (the door's own tile on the map above).
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each
from tools.handbuilt_mythic_wings_4 import _arc

DANDY, BUCKET, CAKE = "The Dandelion", "The Bucket", "The Birthday"
FLOORS = (DANDY, BUCKET, CAKE)
PENNY, STAR = "The Penny", "The Falling Star"
REGION = {DANDY: STAR, BUCKET: PENNY, CAKE: STAR}
SIZE = {DANDY: (176, 184), BUCKET: (112, 112), CAKE: (132, 116)}
DOOR = {DANDY: (88, 183), BUCKET: (56, 111), CAKE: (66, 115)}
START = {DANDY: (88, 175), BUCKET: (56, 103), CAKE: (66, 107)}
OUTSIDE = {DANDY: (72, 96), BUCKET: (176, 66), CAKE: (204, 104)}
FAST = (88, 76)
DESC = {
    DANDY: "It's a dandelion clock, and you're about as big as a greenfly. It's white, and it's soft, and it goes up a long way. There's somebody's breath still in here. It's warm, and it smells of apples.",
    BUCKET: "It's the bucket. It's wood, and there's a hoop round it, and it's hanging a little bit to the one side. Somebody's left it a third full. There's a pair of eyes in the water, and they're looking at you as if you might be royalty.",
    CAKE: "It's icing. It's up to your ankles. There are five candles, each of them as tall as a church, and four of them have been blown out. There's writing on it, in blue, and it says 'Happy Birth', and then it runs out of cake.",
}
WT, FE, CS, SK, CL, MG = "worldtree/ground/", "feralas/ground/", "caelora/ground/", "sky/ground/", "cold_lands/ground/", "moonglade/ground/"
_bare = dict(edge=[], bits=[])
_FL = [("mg_star_flowers", 3), ("mg_star_flowers", 3)]


def _ray(deg, r0, r1):
    a = math.radians(deg)
    return [(round(88 + r0 * math.cos(a)), round(70 + r0 * math.sin(a))), (round(88 + r1 * math.cos(a)), round(70 + r1 * math.sin(a)))]


_RAYS = [0, 30, 60, 120, 150, 180, 210, 240, 270, 300, 330]
_puff = {f"_f{d}": room(lobes((round(88 + 58 * math.cos(math.radians(d))), round(70 + 54 * math.sin(math.radians(d))), 8, 7)), "fluff", **_bare) for d in _RAYS}
PLANS = {}
PLANS[DANDY] = dict(
    seed=3801,
    rooms={"The Root": room(lobes((88, 168, 14, 10)), "leaf", edge=_FL), "The Stem": room(rect(79, 122, 97, 164, 4), "stem", **_bare), "The Leaf": room(poly((92, 154), (112, 146), (120, 136), (134, 136), (140, 124), (150, 126), (158, 112), (152, 134), (140, 146), (118, 158), (94, 162)), "leaf", edge=_FL),
           "The Middle": room(lobes((88, 70, 17, 16)), "down", edge=[]), **_puff},
    links=[([(88, 168), (88, 180)], 13, "stem"), ([(88, 128), (88, 118)], 11, "stem"), (_arc(88, 70, 45, 42, 0, 360, 60), 11, "fluff"), *[(_ray(d, 45, 58), 7, "stem") for d in _RAYS], (_ray(270, 14, 42), 9, "stem")],
    pools=[], floors={"stem": (FE + "fe_moss", .95), "leaf": (CS + "cs_emerald_moss", .8), "fluff": (CL + "cl_snow_wind", .92), "down": (SK + "sk_cloud_gold", .95)}, walls={"wall": (FE + "fe_moss_stones", .3)}, glows=[("down", (255, 240, 190), 6.0, .3), ("fluff", (250, 252, 255), 3.0, .16)],
    bosses=[(88, 138, "What They Had Instead of a Pony"), (43, 74, "The Small Print"), (133, 74, "The Wish to Be Left Alone"), (88, 68, "The Wish With No Penny"), (30, 70, "The Breath That Blew It")], final="The Wish With No Penny",
    dressing=[*each(3, ("mg_star_flowers", 82, 150), ("mg_star_flowers", 94, 128))], bits=[], chests=[(154, 120), (146, 70), (88, 16)],
)
PLANS[BUCKET] = dict(
    seed=3802,
    rooms={"The Way In": room(rect(47, 92, 65, 106, 2), "sand", edge=[]), "The Bucket": room(poly((22, 40), (90, 40), (82, 94), (30, 94)), "wood", edge=[("ip_barrel_stack", 3)]), "_hoop": room(rect(24, 52, 88, 57, 0), "iron", **_bare), "_hoop2": room(rect(27, 78, 85, 83, 0), "iron", **_bare), "_wet": room(lobes((56, 45, 33, 7)), "water", **_bare)},
    links=[([(56, 98), (56, 88)], 13, "sand"), (_arc(56, 42, 36, 32, 180, 360, 30), 7, "iron"), ([(56, 12), (56, 4)], 5, "rope")], pools=[], floors={"sand": (CS + "cs_gold_sand", .85), "wood": (WT + "wt_heartwood_floor", .8), "iron": (SK + "ab_iron_plates", .7), "water": (CS + "cs_wellstone_water", .8), "rope": ("southern_needles/materials/sn_rope_matting", .85)}, walls={"wall": ("plaguelands/ground/pl_mossy_flag", .4)}, glows=[("water", (160, 220, 255), 3.0, .16)],
    bosses=[(56, 54, "The Frog, Not a Prince")], final="The Frog, Not a Prince", fixed_spawns=False, dressing=[], bits=[], chests=[(24, 28), (76, 88)],
)
_CX = (26, 46, 66, 86, 106)
PLANS[CAKE] = dict(
    seed=3803,
    rooms={"The Plate": room(lobes((66, 98, 58, 9)), "plate", edge=[]), "The Cake": room(rect(16, 52, 116, 96, 4), "sponge", edge=[]), "_jam": room(rect(16, 72, 116, 77, 0), "jam", **_bare), "The Icing": room(rect(14, 44, 118, 58, 3), "icing", **_bare), **{f"_drip{i}": room(rect(x - 4, 56, x + 4, 56 + 6 + (i * 5) % 9, 3), "icing", **_bare) for i, x in enumerate((24, 40, 58, 78, 96, 110))},
           **{f"_c{i}": room(rect(x - 4, 20, x + 4, 46, 1), "blue" if i % 2 else "pink", **_bare) for i, x in enumerate(_CX)}, "The Flame": room(poly((66, 4), (72, 12), (71, 18), (66, 21), (61, 18), (60, 12)), "flame", **_bare)},
    links=[([(66, 100), (66, 112)], 13, "plate"), ([(66, 98), (66, 80)], 13, "plate")], pools=[],
    floors={"plate": (CS + "cs_star_tiles", .75), "sponge": (CS + "cs_gold_sand", .88), "jam": ("plaguelands/ground/pl_cathedral_runner", .9), "icing": (CL + "cl_snow_wind", .96), "pink": ("plaguelands/ground/pl_cathedral_runner", 1.0), "blue": (SK + "ab_blue_carpet", .95), "flame": (SK + "ae_gold_floor", 1.0)}, walls={"wall": ("deadwind/ground/dw_rock_wall", .34)}, glows=[("flame", (255, 200, 100), 9.0, .5), ("icing", (255, 246, 240), 2.0, .1)],
    bosses=[(66, 36, "The Candle That Won't Go Out")], final="The Candle That Won't Go Out", fixed_spawns=False, dressing=[], bits=[], chests=[(26, 28), (106, 28)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
GF, FL, HW, AP, SE = "Greenfly in a Hurry", "Bit of Fluff With Opinions", "Half a Wish", "Second Thought", "Seed That Wants to Go"
TRASH = {DANDY: [(88, 166, 23, (GF, GF, GF)), (118, 150, 23, (GF, GF, FL)), (88, 122, 23, (FL, FL, GF)), (62, 104, 24, (SE, FL, FL)), (114, 104, 24, (HW, HW, FL)), (48, 48, 24, (HW, AP, SE)), (128, 48, 24, (SE, SE, HW)), (74, 30, 25, (AP, AP, SE)), (102, 30, 25, (AP, HW, HW))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 10, "size": 0.35, "fall": -2, "wind": 2, "sway": 9, "spin": 0}
_SLUG = {DANDY: "dandelion", BUCKET: "bucket", CAKE: "cake"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="wishingwell_" + _s, baked=f"assets/tiles/wishing_well/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("wishingwell_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
