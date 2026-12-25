"""
Hand-built: the Slack Tide's dungeon and its two caves (docs/slack_tide_brief.md, 25 Dec 2026).

THE OFFICE OF TOMORROW'S WEATHER (184x164), level 44-46. This is where they decide it. It's the little picture that they'd put on the map: a sun with a cloud in front.
    The Front Desk (south, in the cloud)     Showers (the cloud's left)  1 Scattered Showers     Fronts (the cloud's right)  2 The Cold Front
    The Forecast Room (the edge of the sun)  3 The Man Who Said It Wouldn't Rain     The Sun  4 Director Fayre, Who Only Does Fine     The Red Ray (heroic only, the west)  Red Sky in the Morning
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

OFFICE, PUDDLE, STILL = "The Office of Tomorrow's Weather", "The Puddle", "The Still Middle"
FLOORS = (OFFICE, PUDDLE, STILL)
TIDE, HEAD = "The Slack Tide", "The Thunderhead"
REGION = {OFFICE: HEAD, PUDDLE: TIDE, STILL: HEAD}
SIZE = {OFFICE: (184, 164), PUDDLE: (112, 116), STILL: (140, 132)}
DOOR = {OFFICE: (72, 163), PUDDLE: (56, 115), STILL: (70, 131)}
START = {OFFICE: (72, 155), PUDDLE: (56, 107), STILL: (70, 123)}
OUTSIDE = {OFFICE: (108, 18), PUDDLE: (126, 44), STILL: (108, 92)}
FAST = (108, 33)
DESC = {
    OFFICE: "It's a big, bright, quiet room, and there's a woman at a desk with a smile on. There's a card in front of her. It says 'Tomorrow: Fine'. There's another one behind it, and you can see through it, and that says 'Tomorrow: Fine' as well.",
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
        "The Sun": room(lobes((108, 62, 31, 29)), "sun", edge=[("ae_orb_lantern", 4), ("ip_desk", 3), ("cs_lens_telescope", 4)]), **{f"_ray{i}": room(_ray(d), "ray", **_bare) for i, d in enumerate((270, 315, 0, 40, 225))},
        "The Red Ray": room(lobes((36, 40, 14, 12)), "red", edge=[("ae_orb_lantern", 4), ("ip_drawers", 3)]),
        "The Front Desk": room(lobes((72, 134, 27, 19)), "cloud", edge=_DESK), "Showers": room(lobes((30, 126, 23, 18)), "cloud", edge=[("ip_drawers", 3), ("sk_mist_fountain", 4)]), "Fronts": room(lobes((118, 130, 25, 18)), "cloud", edge=[("ip_drawers", 3), ("ab_storm_pillar", 5)]),
        "The Forecast Room": room(lobes((64, 104, 25, 16)), "cloud", edge=_DESK), "_puff": room(lobes((98, 110, 16, 12)), "cloud", **_bare), "_disc": room(lobes((108, 60, 19, 17)), "gold", **_bare), "_carpet": room(rect(66, 122, 78, 160, 2), "carpet", **_bare),
    },
    links=[([(72, 146), (72, 158)], 13, "cloud"), ([(84, 104), (94, 84)], 13, "sun"), ([(84, 46), (48, 40)], 9, "red")], more_doors=[FAST],
    pools=[(26, 134, 6, 4, 0), (38, 120, 5, 3, 0)], water=(SK + "vy_rain_pool", .9, SK + "sk_lake_deep", .8), solid_pools=0.8,
    floors={"sun": (SK + "ae_marble_bronze", .82), "gold": (SK + "ae_gold_floor", .78), "ray": (SK + "ae_bronze_floor", .84), "cloud": (SK + "sk_cloud_solid", .8), "carpet": (SK + "ab_blue_carpet", .8), "red": (SK + "sk_cloud_dusk", .85)}, walls={"wall": (SK + "ab_wall_white_gold", .36)},
    glows=[("gold", (255, 226, 140), 6.0, .34), ("ray", (255, 214, 120), 2.4, .16), ("red", (255, 130, 100), 4.0, .26)],
    bosses=[(30, 128, "Scattered Showers"), (120, 130, "The Cold Front"), (64, 102, "The Man Who Said It Wouldn't Rain"), (108, 58, "Director Fayre, Who Only Does Fine")], heroic_bosses=[(36, 40, "Red Sky in the Morning")], final="Director Fayre, Who Only Does Fine",
    dressing=[*each(3, ("ip_desk", 62, 140), ("ip_desk", 84, 140), ("ip_bench", 60, 132), ("ip_bench", 86, 132)), *ring("ae_orb_lantern", 4, 108, 60, 24, 22, (20, 70, 200, 250, 290, 340)), *each(4, ("cs_lens_telescope", 48, 102), ("ip_map_table", 76, 98))], bits=[], chests=[(108, 20), (150, 62), (77, 32)],
)
PLANS[PUDDLE] = dict(
    seed=3402,
    rooms={"The Way In": room(rect(47, 96, 65, 110, 3), "wet", edge=[("dw_bone_heap", 3)]), "The Drop": room(poly((56, 6), (64, 24), (80, 44), (92, 62), (92, 78), (80, 92), (56, 98), (32, 92), (20, 78), (20, 62), (32, 44), (48, 24)), "moss", edge=[("sk_mist_fountain", 4), ("stv_buoy", 3), ("ip_barrel_stack", 3)]),
           "_shine": room(poly((34, 58), (42, 48), (46, 52), (38, 64), (36, 74), (30, 72)), "bright", **_bare)},
    links=[([(56, 100), (56, 90)], 13, "wet")], pools=[(64, 74, 14, 8, 0), (44, 82, 6, 3, 0), (58, 40, 6, 4, 0)], water=(SK + "vy_rain_pool", .95, SK + "sk_lake_deep", .85), solid_pools=0.8,
    floors={"wet": (SK + "sk_lake_sand", .7), "moss": (SK + "sk_cloud_moss", .85), "bright": (SK + "sk_cloud_solid", .72)}, walls={"wall": (SK + "sk_island_rock", .4)}, glows=[("bright", (220, 240, 255), 3.0, .1)],
    bosses=[(56, 56, "The Last Bit of the Tide")], final="The Last Bit of the Tide", fixed_spawns=False, dressing=[*each(4, ("stv_rowboat", 34, 84), ("dh_wrecked_skiff", 80, 64))], bits=[], chests=[(56, 16), (84, 84)],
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
TRASH = {OFFICE: [(72, 142, 44, (CL, CL, AP)), (50, 130, 44, (DZ, DZ, CL, DZ)), (94, 132, 44, (GU, GU, CL, AP)), (78, 114, 45, (CL, AP, AP, SU)), (46, 106, 45, (DZ, GU, CL, CL)), (92, 88, 45, (SU, SU, CL, AP)), (128, 74, 46, (SU, TH, SU, CL)), (90, 56, 46, (TH, TH, SU, AP)), (108, 40, 46, (SU, SU, CL, TH)), (146, 62, 46, (AP, AP, SU, SU))]}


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
