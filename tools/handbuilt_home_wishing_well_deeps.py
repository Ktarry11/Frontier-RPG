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

DANDY, BUCKET, CAKE = "The Unanswered", "The Frog's Well", "The Birthday Table"
FLOORS = (DANDY, BUCKET, CAKE)
PENNY, STAR = "The Sunken Queen", "The Falling Star"
REGION = {DANDY: STAR, BUCKET: PENNY, CAKE: STAR}
SIZE = {DANDY: (176, 184), BUCKET: (112, 112), CAKE: (132, 116)}
DOOR = {DANDY: (88, 183), BUCKET: (56, 111), CAKE: (66, 115)}
START = {DANDY: (88, 175), BUCKET: (56, 103), CAKE: (66, 107)}
OUTSIDE = {DANDY: (72, 96), BUCKET: (176, 66), CAKE: (204, 104)}
FAST = (88, 76)
DESC = {
    DANDY: "It's a round stone hall, and it's very quiet, and it's full of lamps. There's one for every wish that couldn't be granted. Some of them have gone out. Somebody's written on a card for each of them, and they've all got the same word on, and it's 'Sorry'.",
    BUCKET: "It's a well inside a well. The walls are old round brick, and there's moss all the way up, and there's a wooden landing with a bucket on a hook. Somebody's left a comb on the side. There's a pair of eyes in the water, and they're looking at you as if you might be royalty.",
    CAKE: "It's a long room, and it's been got ready for a party. There's bunting up, and there's a table with forty places laid, and nobody ever sat down. There are five candles at the far end, in iron stands, each of them as tall as a door. Four of them have been blown out.",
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
    rooms={"The Way In": room(rect(47, 92, 65, 106, 2), "brick", edge=[]), "The Landing": room(rect(36, 72, 76, 86, 1), "wood", edge=[("ip_barrel_stack", 3)]), "The Well Floor": room(lobes((54, 42, 34, 27), (80, 34, 20, 18)), "moss", edge=[("mg_lily_cluster", 3)]), "The Pantry": room(rect(4, 74, 24, 92, 1), "brick", edge=[("ip_barrel_stack", 3)])},
    links=[([(56, 98), (56, 108)], 11, "brick"), ([(56, 96), (56, 80)], 13, "wood"), ([(56, 76), (56, 60)], 13, "wood"), ([(40, 80), (18, 82)], 7, "wood")], pools=[(72, 32, 17, 10, 0), (30, 46, 5, 4, 0)], water=(MG + "mg_lake_moonstone", 1.0, MG + "mg_lake_deep", .9), solid_pools=0.8,
    floors={"brick": ("plaguelands/ground/pl_mossy_flag", .9), "wood": (WT + "wt_heartwood_floor", .8), "moss": (FE + "fe_moss_stones", .8)}, walls={"wall": ("plaguelands/ground/pl_mossy_flag", .4)}, glows=[("pool", (160, 220, 255), 3.0, .2), ("moss", (200, 240, 220), 2.0, .1)],
    bosses=[(52, 48, "The Frog, Not a Prince")], final="The Frog, Not a Prince", fixed_spawns=False, dressing=[*each(8, ("gz_buckets_rope", 44, 28)), *each(4, ("mg_lily_cluster", 60, 30), ("mg_lily_cluster", 82, 40))], bits=[], chests=[(10, 84), (92, 46)],
)
PLANS[CAKE] = dict(
    seed=3803,
    rooms={"The Hall Door": room(rect(54, 92, 78, 108, 1), "wood", edge=[]), "Long Table Feast": room(rect(14, 46, 118, 86, 3), "wood", edge=[("ip_barrel_stack", 3), ("ip_trunk", 3)]), "_cloth": room(rect(30, 58, 102, 74, 1), "cloth", **_bare), "The Top End": room(poly((34, 14), (98, 14), (106, 26), (98, 40), (34, 40), (26, 26)), "stone", edge=[])},
    links=[([(66, 98), (66, 112)], 13, "wood"), ([(66, 94), (66, 80)], 13, "wood"), ([(66, 50), (66, 34)], 15, "stone")], pools=[],
    floors={"wood": (WT + "wt_heartwood_floor", .74), "cloth": ("plaguelands/ground/pl_cathedral_runner", .85), "stone": (CS + "cs_star_tiles", .75)}, walls={"wall": ("deadwind/ground/dw_rock_wall", .4)}, glows=[("stone", (255, 200, 100), 6.0, .3), ("cloth", (255, 214, 150), 2.4, .12)],
    bosses=[(66, 28, "The Candle That Won't Go Out")], final="The Candle That Won't Go Out", fixed_spawns=False, dressing=[*each(6, *[("dm_banquet_w", x, 64) for x in (36, 52, 80, 96)]), *each(5, ("sn_streamers", 30, 50), ("sn_streamers", 66, 50), ("sn_streamers", 102, 50)), *each(8, ("sm_candelabra", 38, 24), ("sm_candelabra", 50, 20), ("sm_candelabra", 82, 20), ("sm_candelabra", 94, 24)), *each(11, ("sm_candelabra", 66, 22))], bits=[], chests=[(20, 80), (112, 80)],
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
