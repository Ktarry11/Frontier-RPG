"""
Hand-built: the Slack Tide's dungeon and its two caves (docs/slack_tide_brief.md, 25 Dec 2026).

THE OFFICE OF TOMORROW'S WEATHER (184x164), level 44-46. This is where they decide it. It's the little picture that they'd put on the map: a sun with a cloud in front.
    The Front Desk (south, in the cloud)     Showers (the cloud's left)  1 Scattered Showers     Fronts (the cloud's right)  2 The Cold Front
    The Forecast Room (the edge of the sun)  3 The Forecaster, Who's Never Wrong     The Sun  4 Director Fayre, Who Only Does Fine     The Red Ray (heroic only, the west)  Red Sky in the Morning
    eight rays, and every one of them's somebody's office
THE PUDDLE (112x116), level 42-44 ........ a drop of rain, just about to land, and it's all the tide that's left
THE STILL MIDDLE (140x132), level 44-46 .. a storm from straight above, with two arms going round, and nothing at all in the middle

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_slack_tide_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each, ring
from tools.handbuilt_mythic_wings_4 import _arc

OFFICE, PUDDLE, STILL = "The Weather House", "The Puddle", "The Still Middle"
FLOORS = (OFFICE, PUDDLE, STILL)
TIDE, HEAD = "The Slack Tide", "The Thunderhead"
REGION = {OFFICE: HEAD, PUDDLE: TIDE, STILL: HEAD}
SIZE = {OFFICE: (184, 164), PUDDLE: (112, 116), STILL: (140, 132)}
DOOR = {OFFICE: (72, 163), PUDDLE: (56, 115), STILL: (70, 131)}
START = {OFFICE: (72, 155), PUDDLE: (56, 107), STILL: (70, 123)}
OUTSIDE = {OFFICE: (108, 18), PUDDLE: (126, 44), STILL: (108, 92)}
FAST = (108, 33)
DESC = {
    OFFICE: "It's a big, bright, quiet house, and all of the windows are open. There's a wall of drawers in the hall, and every one of them has got a kind of weather written on it. There's a woman at a desk with a smile on. There's a card in front of her, and it says 'Tomorrow: Fine'.",
    PUDDLE: "It's cool, and it's damp, and there's a noise that you haven't heard since you got here, and it takes you a second. It's dripping. There's a cloud in here. It's about as big as a barn, and it's gone right up against the back wall.",
    STILL: "It's roaring, and you can't hear yourself think, and you put your head down and you push. Then it stops. It doesn't fade. You've just walked out of the side of it. It's sunny, and there's a chair.",
}
SK, CS, PL, DW = "sky/ground/", "caelora/ground/cs_", "plaguelands/ground/pl_", "deadwind/ground/dw_"
_bare = dict(edge=[], bits=[])
_DESK = [("ip_desk", 3), ("ip_drawers", 3), ("ae_orb_lantern", 4)]


def _ray(deg, cx=108, cy=62, r0=22, r1=56, w=5.5):
    a = math.radians(deg)
    ux, uy = math.cos(a), math.sin(a)
    return poly((cx + ux * r0 + uy * (w + 1.5), cy + uy * r0 - ux * (w + 1.5)), (cx + ux * r1 + uy * (w - 2), cy + uy * r1 - ux * (w - 2)), (cx + ux * r1 - uy * (w - 2), cy + uy * r1 + ux * (w - 2)), (cx + ux * r0 - uy * (w + 1.5), cy + uy * r0 + ux * (w + 1.5)))


PLANS = {}
PLANS[OFFICE] = dict(
    seed=3401,
    rooms={
        "The Front Hall": room(rect(54, 126, 90, 156, 3), "marble", edge=_DESK), "The Rain Room": room(rect(12, 104, 46, 134, 3), "tile", edge=[("ip_drawers", 3), ("sk_mist_fountain", 4)]), "The Cold Store": room(rect(100, 108, 138, 138, 3), "tile", edge=[("ip_drawers", 3), ("ab_storm_pillar", 5)]),
        "The Chart Room": room(rect(48, 80, 94, 108, 3), "marble", edge=_DESK), "The Director's Hall": room(poly((82, 42), (98, 26), (128, 26), (146, 42), (146, 66), (128, 82), (98, 82), (82, 66)), "bronze", edge=[("ae_orb_lantern", 4), ("ip_desk", 3), ("cs_lens_telescope", 4)]),
        "The Glass Case": room(rect(24, 30, 50, 54, 2), "red", edge=[("ae_orb_lantern", 4), ("ip_drawers", 3)]), "_dais": room(lobes((114, 52, 17, 14)), "gold", **_bare), "_carpet": room(rect(66, 100, 78, 158, 2), "carpet", **_bare),
    },
    links=[([(72, 146), (72, 158)], 13, "marble"), ([(58, 126), (48, 122), (38, 120)], 11, "marble"), ([(86, 126), (98, 124), (108, 124)], 11, "marble"), ([(72, 130), (72, 100)], 13, "marble"), ([(88, 92), (100, 84), (106, 74)], 13, "bronze"), ([(86, 50), (68, 46), (44, 42)], 9, "red")], more_doors=[FAST],
    pools=[(24, 112, 6, 4, 0), (32, 126, 5, 3, 0)], water=(SK + "vy_rain_pool", .9, SK + "sk_lake_deep", .8), solid_pools=0.8,
    floors={"marble": (CS + "marble_grid", .66), "tile": (CS + "glazed_tiles", .6), "bronze": (SK + "ae_marble_bronze", .8), "gold": (SK + "ae_gold_floor", .74), "carpet": (SK + "ab_blue_carpet", .8), "red": (SK + "sk_cloud_dusk", .8)}, walls={"wall": (SK + "ab_wall_white_gold", .36)},
    glows=[("gold", (255, 226, 140), 5.0, .26), ("red", (255, 130, 100), 4.0, .24)],
    bosses=[(28, 120, "Scattered Showers"), (120, 122, "The Cold Front"), (72, 94, "The Forecaster, Who's Never Wrong"), (114, 50, "Director Fayre, Who Only Does Fine")], heroic_bosses=[(36, 42, "Red Sky in the Morning")], final="Director Fayre, Who Only Does Fine",
    dressing=[*each(3, ("ip_desk", 62, 140), ("ip_desk", 84, 140), ("ip_bench", 60, 150), ("ip_bench", 84, 150)), *ring("ae_orb_lantern", 4, 114, 52, 25, 22, (20, 160, 200, 340)), *each(4, ("cs_lens_telescope", 54, 86), ("ip_map_table", 84, 98))], bits=[], chests=[(140, 52), (16, 130), (132, 134)],
)
PLANS[PUDDLE] = dict(
    seed=3402,
    rooms={"The Way In": room(lobes((56, 102, 12, 9)), "wet", edge=[("dw_bone_heap", 3)]), "The Drop": room(lobes((56, 54, 34, 27), (32, 74, 16, 13)), "moss", edge=[("sk_mist_fountain", 4), ("stv_buoy", 3), ("ip_barrel_stack", 3)]), "The Back Wall": room(lobes((84, 18, 15, 10)), "wet", edge=[("sk_mist_fountain", 4)]), "_shine": room(lobes((56, 52, 18, 13)), "bright", **_bare)},
    links=[([(56, 102), (56, 112)], 13, "wet"), ([(56, 98), (56, 80)], 13, "wet"), ([(72, 34), (80, 24)], 11, "wet")], pools=[(76, 66, 9, 6, 0), (34, 44, 7, 5, 0), (28, 80, 6, 4, 0)], water=(SK + "vy_rain_pool", .95, SK + "sk_lake_deep", .85), solid_pools=0.8,
    floors={"wet": (SK + "sk_lake_sand", .7), "moss": (SK + "sk_cloud_moss", .85), "bright": (SK + "sk_cloud_solid", .8)}, walls={"wall": (SK + "sk_island_rock", .4)}, glows=[("bright", (220, 240, 255), 4.0, .16)],
    bosses=[(56, 50, "The Last Bit of the Tide")], final="The Last Bit of the Tide", fixed_spawns=False, dressing=[*each(5, ("stv_rowboat", 40, 78), ("dh_wrecked_skiff", 78, 52)), *each(9, ("sk_mist_fountain", 56, 36))], bits=[], chests=[(90, 18), (24, 70)],
)
PLANS[STILL] = dict(
    seed=3403,
    rooms={"The Way In": room(rect(61, 112, 79, 126, 3), "storm", edge=[("ab_storm_pillar", 5)]), "The Middle of It": room(lobes((70, 62, 19, 16)), "calm", edge=[("sk_bellflowers", 3)]), "The First Arm": room(lobes((122, 26, 11, 10)), "storm", edge=[("ab_storm_pillar", 5)]), "The Second Arm": room(lobes((18, 98, 11, 10)), "storm", edge=[("ab_storm_pillar", 5)])},
    links=[([(70, 116), (70, 100)], 13, "storm"), (_arc(70, 62, 44, 36, 0, 360, 36), 15, "storm"), ([(114, 62), (122, 44), (122, 28)], 11, "storm"), ([(26, 62), (18, 80), (18, 96)], 11, "storm"), ([(70, 27), (70, 48)], 11, "calm")],
    pools=[], floors={"storm": (SK + "sk_cloud_storm", .9), "calm": (SK + "sk_spring_grass", .6)}, walls={"wall": (SK + "vy_storm_rock", .34)}, glows=[("calm", (255, 246, 200), 4.0, .14), ("storm", (170, 180, 255), 1.6, .08)],
    bosses=[(70, 58, "Perfectly Calm")], final="Perfectly Calm", fixed_spawns=False, dressing=[*each(3, ("ip_chair", 76, 66), ("ip_tea_table", 80, 62))], bits=[], chests=[(122, 24), (18, 100)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
CL, DZ, GU, TH, SU, AP = "Clerk With Good News", "Bit of Drizzle", "Gust in a Hurry", "Thunder, Filed", "Sunbeam, On Duty", "Apology Slip"
TRASH = {OFFICE: [(72, 144, 44, (CL, CL, AP)), (40, 122, 44, (DZ, DZ, CL, DZ)), (104, 126, 44, (GU, GU, CL, AP)), (72, 116, 45, (CL, AP, AP, SU)), (56, 100, 45, (DZ, GU, CL, CL)), (90, 88, 45, (SU, SU, CL, AP)), (104, 72, 46, (SU, TH, SU, CL)), (136, 62, 46, (TH, TH, SU, AP)), (96, 40, 46, (SU, SU, CL, TH)), (58, 46, 46, (AP, AP, SU, SU))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_MIST = {"sprites": ["p_mote_arcane"], "count": 9, "size": 0.35, "fall": -4, "wind": 6, "sway": 6, "spin": 0}
_SLUG = {OFFICE: "office", PUDDLE: "puddle", STILL: "still"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="slacktide_" + _s, baked=f"assets/tiles/slack_tide/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .1}, particles=_MIST))
KIT = CaveKit("slacktide_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
