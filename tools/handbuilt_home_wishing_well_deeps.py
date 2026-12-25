"""
Hand-built: the Wishing Well's dungeon and its two caves (docs/wishing_well_brief.md, 25 Dec 2026).

THE DANDELION (176x184), level 23-25. It's a dandelion clock. Somebody blew on it once, and wished, and there's one seed left.
    The Root (the way in)     The Stem  1 The Pony That Got Too Big     The Leaf     The Seed Head, all round     2 The Genie's Small Print  (west)    3 The Wish to Be Left Alone (east)     The Middle  4 The Wish With No Penny
    The Last Seed (heroic only)  The Last Breath Somebody Wished On
THE BUCKET (112x112), level 20-22 ....... a bucket, with its handle up and the rope still on
THE BIRTHDAY (132x116), level 22-24 ..... a birthday cake, with five candles, and one of them's still lit

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_wishing_well_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE (the door's own tile on the map above).
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each
from tools.handbuilt_mythic_wings_4 import _arc

DANDY, BUCKET, CAKE = "The Unanswered", "The Bucket", "The Birthday"
FLOORS = (DANDY, BUCKET, CAKE)
PENNY, STAR = "The Penny", "The Falling Star"
REGION = {DANDY: STAR, BUCKET: PENNY, CAKE: STAR}
SIZE = {DANDY: (176, 184), BUCKET: (112, 112), CAKE: (132, 116)}
DOOR = {DANDY: (88, 183), BUCKET: (56, 111), CAKE: (66, 115)}
START = {DANDY: (88, 175), BUCKET: (56, 103), CAKE: (66, 107)}
OUTSIDE = {DANDY: (72, 96), BUCKET: (176, 66), CAKE: (204, 104)}
FAST = (88, 76)
DESC = {
    DANDY: "It's a round stone hall, and it's very quiet, and it's full of lamps. There's one for every wish that couldn't be granted. Some of them have gone out. Somebody's written on a card for each of them, and they've all got the same word on, and it's 'Sorry'.",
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
    rooms={"The Porch": room(rect(74, 162, 102, 178, 2), "stone", edge=[]), "The Stable They Made for Him": room(poly((60, 122), (114, 122), (122, 134), (114, 150), (62, 150), (54, 136)), "straw", edge=[]), "The Terms": room(rect(16, 82, 46, 110, 2), "wood", edge=[("ip_bookcase", 3)]),
           "The Closed Room": room(rect(130, 82, 160, 110, 2), "wood", edge=[]), "The Hall of Lamps": room(lobes((88, 68, 34, 30)), "stone", edge=[("cs_crystal_lantern", 4)]), "The Quiet End": room(lobes((88, 20, 20, 12)), "stone", edge=[("cs_crystal_lantern", 4)]),
           "The Draft": room(lobes((24, 38, 14, 13)), "dark", edge=[]), "_well": room(lobes((88, 68, 15, 13)), "light", **_bare)},
    links=[([(88, 168), (88, 180)], 13, "stone"), ([(88, 166), (88, 138)], 13, "stone"), ([(62, 134), (44, 124), (34, 104)], 11, "stone"), ([(114, 134), (132, 124), (144, 104)], 11, "stone"), ([(40, 88), (54, 80), (66, 74)], 11, "stone"), ([(136, 88), (122, 80), (110, 74)], 11, "stone"), ([(88, 50), (88, 24)], 13, "stone"), ([(76, 20), (48, 24), (30, 34)], 9, "dark")],
    pools=[], floors={"stone": (CS + "cs_marble_grid", .6), "straw": ("mulgore/ground/mu_den_straw", .86), "wood": (CS + "cs_library_wood", .54), "light": (SK + "ae_marble_bronze", .84), "dark": ("deadwind/ground/dw_black_rock", 1.0)}, walls={"wall": ("deadwind/ground/dw_rock_wall", .42)}, glows=[("light", (255, 236, 180), 5.0, .26), ("stone", (255, 230, 180), 1.6, .06)],
    bosses=[(88, 136, "The Pony That Got Too Big"), (31, 96, "The Small Print"), (145, 96, "The Wish to Be Left Alone"), (88, 64, "The Wish With No Penny"), (24, 38, "The Last Breath Somebody Wished On")], final="The Wish With No Penny",
    dressing=[*each(3, ("ip_desk", 24, 88), ("ip_trunk", 138, 90), ("ip_barrel_stack", 64, 128)), *each(4, ("ip_bookcase", 20, 84), ("ip_wardrobe", 154, 88), ("cs_crystal_lantern", 68, 52), ("cs_crystal_lantern", 108, 52), ("cs_crystal_lantern", 66, 84), ("cs_crystal_lantern", 110, 84))], bits=[], chests=[(20, 106), (156, 106), (102, 18)],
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
GF, FL, HW, AP, SE = "Lamp-Moth", "Dust of an Old Wish", "Half a Wish", "Second Thought", "Wish That Wants to Go"
TRASH = {DANDY: [(88, 168, 23, (GF, GF, GF)), (72, 140, 23, (GF, GF, FL)), (104, 144, 23, (FL, FL, GF)), (36, 116, 24, (SE, FL, FL)), (130, 130, 24, (HW, HW, FL)), (56, 78, 24, (HW, AP, SE)), (120, 78, 24, (SE, SE, HW)), (88, 42, 25, (AP, AP, SE)), (80, 22, 25, (AP, HW, HW))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 10, "size": 0.35, "fall": -2, "wind": 2, "sway": 9, "spin": 0}
_SLUG = {DANDY: "unanswered", BUCKET: "bucket", CAKE: "cake"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="wishingwell_" + _s, baked=f"assets/tiles/wishing_well/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("wishingwell_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
