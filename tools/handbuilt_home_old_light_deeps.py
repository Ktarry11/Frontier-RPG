"""
Hand-built: the Old Light's dungeon, on two floors, and its two caves (docs/old_light_brief.md, 26 Dec 2026).

THE CUT (188x198), level 35-36 .......... the hole that they're cutting in the salt. A plane came down on the flat on the first night, and it went through, and it healed over. They've dug round it so carefully that the hole's the shape of it:
    The Tail, where you come in    The Aisle    The Port Wing  1 Cutter-Boss Rusk    The Starboard Wing  2 The Salt That Healed    First Class    The Nose  3 First Officer Whitlock    and the stair down
UNDER THE SALT (200x182), level 36-37 .... the other side of the floor. There isn't one. There's the old sky, and there are salt causeways across it from one star to the next, and it's the Southern Cross
    The First Step    The Middle    The Left Hand  4 What Looks Up    The Right Hand  5 The Moon You Had    The Small One    The Top of the Sky  6 Captain Lowell Pruitt    The Pointer (heroic only)  The Last Night of It
THE OLD SHORE (132x120), level 33-35 ..... the reef inside of Fish Island: a scallop, with its hinge at the door and five ribs
THE MORNING SUN (136x124), level 35-37 ... a boiling pool in the middle and the steam gone out from it in rays

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_old_light_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each, ring

CUT, UNDER, SHORE, SUN = "The Cut", "The Cut: Under the Salt", "The Old Shore", "The Morning Sun"
FLOORS = (CUT, UNDER, SHORE, SUN)
MIRROR, LAGOON = "The Salt Mirror", "The Red Lagoon"
REGION = {CUT: MIRROR, UNDER: MIRROR, SHORE: MIRROR, SUN: LAGOON}
SIZE = {CUT: (188, 198), UNDER: (200, 182), SHORE: (132, 120), SUN: (136, 124)}
DOOR = {CUT: (94, 197), UNDER: (100, 181), SHORE: (66, 119), SUN: (68, 123)}
START = {CUT: (94, 188), UNDER: (100, 172), SHORE: (66, 111), SUN: (68, 115)}
OUTSIDE = {CUT: (46, 30), SHORE: (110, 86), SUN: (26, 66)}
#: a floor under a floor: {it: (the one above, the hole in that one's floor, where you stand when you come back up)}
BELOW = {UNDER: (CUT, (94, 16), (94, 24))}
FAST = (100, 24)
DESC = {
    CUT: "It's a trench in the salt, and it's ten feet deep, and it's lit with miners' lamps. It goes dead straight, and there's a row of little square windows cut in the wall on both sides. No, they aren't cut. That's where they were. The salt's kept the shape of them.",
    UNDER: "You climb down through the hole, and you're standing on a ledge, and that's the end of the ground. It's night. It's a clear night, and there's no moon, and there are roads of salt going out across it with nothing under them. A long way out, there's somebody in a white shirt with his back to you.",
    SHORE: "It's cool, and it's dry, and it smells of the sea. The walls are all coral. You can put your hand flat on a clam that's as wide as you are. There hasn't been any water in here for forty thousand years, and something's just splashed.",
    SUN: "It's roaring. It's like standing next to a train. The floor's yellow, and it's hot through your boots, and there's a pool in the middle of it that jumps. Every couple of minutes it draws all of its breath in, and then there's a long moment when you can hear your own heart.",
}
SF, OL, SK, SN = "shimmering_flats/materials/", "old_light/ground/", "sky/ground/", "southern_needles/materials/"
_LAMPS = [("ds_salt_pinnacles", 4), ("si_salt_stack", 3)]
_WING = [("ds_salt_pinnacles", 5), ("ip_crates", 3)]
_REEF = [("stv_brain_coral", 3), ("stv_coral_outcrop", 4), ("dc_pillar_coral", 5)]
_HOT = [("st_steam_vents", 4), ("sk_mist_fountain", 3)]
_bare = dict(edge=[], bits=[])

PLANS = {}
PLANS[CUT] = dict(
    seed=5501,
    rooms={
        "The Tail": room(poly((82, 160), (106, 160), (134, 180), (130, 188), (108, 184), (106, 194), (82, 194), (80, 184), (58, 188), (54, 180)), "salt", edge=_LAMPS), "The Aisle": room(rect(82, 86, 106, 164, 1), "aisle", edge=[("ip_bench", 3)]),
        "The Port Wing": room(poly((86, 88), (86, 116), (24, 146), (12, 138), (14, 130)), "wing", edge=_WING), "The Starboard Wing": room(poly((102, 88), (102, 116), (164, 146), (176, 138), (174, 130)), "wing", edge=_WING),
        "First Class": room(rect(82, 50, 106, 92, 1), "aisle", edge=[("ip_chair", 3)]), "The Nose": room(poly((80, 54), (80, 32), (87, 16), (94, 10), (101, 16), (108, 32), (108, 54)), "salt", edge=_LAMPS),
    },
    links=[([(94, 188), (94, 150)], 13, "salt"), ([(94, 160), (94, 108)], 13, "aisle"), ([(94, 114), (94, 60)], 13, "aisle"), ([(92, 102), (60, 118)], 13, "wing"), ([(96, 102), (128, 118)], 13, "wing"), ([(94, 62), (94, 30)], 13, "salt")],
    pools=[], floors={"salt": (SF + "sf_salt_white", .84), "aisle": (SF + "sf_salt_dark", 1.0), "wing": (SF + "sf_salt_plates", .8)}, walls={"wall": (SK + "sk_white_stone", .44)}, glows=[("salt", (200, 224, 255), 4.0, .14), ("aisle", (255, 206, 140), 4.0, .16)],
    bosses=[(38, 130, "Cutter-Boss Rusk"), (150, 130, "The Salt That Healed"), (94, 38, "First Officer Whitlock")], final="First Officer Whitlock",
    dressing=[*each(5, ("gs_lantern_post", 86, 176), ("gs_lantern_post", 102, 176), ("gs_lantern_post", 86, 126), ("gs_lantern_post", 102, 126), ("gs_lantern_post", 86, 74), ("gs_lantern_post", 102, 74)), *each(4, ("si_salt_sledge", 60, 122), ("si_salt_sledge", 124, 118), ("si_salt_stack", 26, 136))], bits=[], chests=[(18, 138), (170, 138), (128, 182)],
)
PLANS[UNDER] = dict(
    seed=5502,
    rooms={
        "The First Step": room(lobes((100, 158, 17, 14)), "salt", edge=_LAMPS), "The Middle": room(lobes((100, 88, 14, 11)), "salt", edge=_LAMPS), "The Left Hand": room(lobes((40, 92, 20, 17)), "star", edge=_LAMPS), "The Right Hand": room(lobes((162, 78, 20, 17)), "star", edge=_LAMPS),
        "The Small One": room(lobes((132, 116, 11, 9)), "star", edge=_LAMPS), "The Top of the Sky": room(lobes((100, 30, 27, 19)), "star", edge=_LAMPS), "The Pointer": room(lobes((26, 150, 16, 14)), "star", edge=_LAMPS),
    },
    links=[([(100, 154), (102, 118), (100, 90)], 12, "salt"), ([(98, 88), (70, 94), (44, 92)], 12, "salt"), ([(102, 88), (132, 80), (158, 78)], 12, "salt"), ([(100, 86), (98, 60), (100, 34)], 13, "salt"), ([(104, 132), (120, 124), (130, 116)], 9, "salt"), ([(38, 98), (28, 122), (26, 148)], 10, "salt")], more_doors=[FAST],
    pools=[], floors={"salt": (SF + "sf_salt_glazed", .86), "star": (OL + "ol_mirror_night", .92)}, walls={"wall": (OL + "ol_mirror_night", .62)}, glows=[("salt", (200, 220, 255), 6.0, .22), ("star", (150, 170, 255), 5.0, .07)],
    bosses=[(38, 90, "What Looks Up"), (164, 76, "The Moon You Had"), (100, 34, "Captain Lowell Pruitt")], heroic_bosses=[(26, 150, "The Last Night of It")], final="Captain Lowell Pruitt",
    dressing=[*each(5, ("gs_lantern_post", 92, 158), ("gs_lantern_post", 108, 158)), *each(3, ("ip_chair", 92, 24), ("ip_chair", 108, 24))], bits=[], chests=[(136, 118), (178, 76), (22, 92)],
)
PLANS[SHORE] = dict(
    seed=5503,
    rooms={"The Hinge": room(poly((54, 88), (78, 88), (86, 102), (78, 114), (54, 114), (46, 102)), "sand", edge=_REEF), "The First Rib": room(lobes((22, 66, 13, 12)), "reef", edge=_REEF), "The Second Rib": room(lobes((38, 34, 14, 13)), "reef", edge=_REEF), "The Deep Rib": room(lobes((68, 24, 17, 15)), "bed", edge=_REEF), "The Fourth Rib": room(lobes((100, 36, 14, 13)), "reef", edge=_REEF), "The Last Rib": room(lobes((112, 68, 13, 12)), "reef", edge=_REEF)},
    links=[([(58, 96), (26, 68)], 10, "sand"), ([(62, 92), (42, 40)], 10, "sand"), ([(66, 92), (68, 32)], 12, "bed"), ([(70, 92), (96, 42)], 10, "sand"), ([(74, 96), (108, 70)], 10, "sand")],
    pools=[(20, 66, 6, 4, 0), (104, 34, 6, 4, 0), (114, 72, 5, 3, 0)], water=("echo_isles/materials/vot_water_shallow", .8, "feralas/ground/fe_sea_mid", .7), solid_pools=0.6,
    floors={"sand": ("feralas/ground/fe_beach_sand", .74), "reef": ("shimmering_flats/materials/cen_limestone_wet", .82), "bed": (SF + "sf_salt_ripple", .72)}, walls={"wall": ("shimmering_flats/materials/cen_limestone_wet", .36)}, glows=[("bed", (170, 220, 255), 4.0, .16)],
    bosses=[(68, 24, "The Reef, Remembering")], final="The Reef, Remembering", fixed_spawns=False, dressing=[*each(4, ("stv_clam", 60, 100), ("stv_clam", 104, 74), ("dc_giant_clam", 34, 28))], bits=[], chests=[(16, 60), (106, 28), (118, 62)],
)
PLANS[SUN] = dict(
    seed=5504,
    rooms={"The Way In": room(rect(58, 98, 78, 118, 3), "red", edge=_HOT), "The Roaring Floor": room(lobes((68, 58, 32, 25)), "yellow", edge=_HOT), "The West Ray": room(lobes((16, 60, 10, 9)), "red", edge=_HOT), "The North-West Ray": room(lobes((34, 20, 11, 9)), "red", edge=_HOT), "The North-East Ray": room(lobes((104, 20, 11, 9)), "red", edge=_HOT), "The East Ray": room(lobes((120, 62, 10, 9)), "red", edge=_HOT)},
    links=[([(68, 108), (68, 74)], 13, "red"), ([(44, 60), (16, 60)], 10, "red"), ([(52, 44), (34, 20)], 10, "red"), ([(84, 44), (104, 20)], 10, "red"), ([(92, 60), (120, 62)], 10, "red")],
    pools=[(68, 50, 10, 7, 0), (46, 68, 5, 3, 0), (92, 70, 5, 3, 0)], water=(SF + "sf_salt_thin_mud", .9, "stonetalon/materials/st_mudflow", .95), solid_pools=True,
    floors={"red": (SN + "sn_shaded_red", .95), "yellow": (SF + "sf_alkali_yellow", .82)}, walls={"wall": (SN + "sn_layered_stone", .42)}, glows=[("pool", (255, 214, 150), 6.0, .3)],
    bosses=[(68, 66, "The One That Goes at Dawn")], final="The One That Goes at Dawn", fixed_spawns=False, dressing=[*ring("sk_mist_fountain", 4, 68, 56, 24, 18, (200, 250, 290, 340))], bits=[], chests=[(14, 60), (106, 18), (122, 62)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
PG, CC, CR, SG = "Passenger, Row Thirty", "Salt-Cutter", "Cabin Crew", "Block That Got Up"
RF, HM, FL, BL = "Reflection With Nobody Over It", "Homesick Light", "Falling Passenger", "Blackout"
TRASH = {CUT: [(94, 176, 35, (CC, CC, PG)), (66, 182, 35, (PG, PG, PG)), (94, 150, 35, (PG, PG, CR, PG)), (94, 126, 35, (CR, PG, PG)), (72, 106, 35, (CC, CC, SG)), (54, 122, 35, (CC, SG, CC)), (116, 106, 36, (SG, SG, CC)), (134, 122, 36, (SG, SG, SG)), (94, 90, 36, (CR, CR, PG, PG)), (94, 66, 36, (CR, CR, CR))],
         UNDER: [(100, 146, 36, (RF, RF, FL)), (100, 112, 36, (HM, HM, RF)), (130, 114, 36, (FL, FL, FL)), (72, 94, 36, (RF, BL, RF)), (130, 82, 36, (HM, HM, BL)), (100, 84, 37, (BL, RF, HM)), (99, 62, 37, (FL, FL, BL, FL)), (28, 124, 37, (HM, BL, HM))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 7, "size": 0.3, "fall": -2, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {CUT: "cut", UNDER: "under", SHORE: "shore", SUN: "sun"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="old_light_" + _s, baked=f"assets/tiles/old_light/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .14}, particles=_DUST))
KIT = CaveKit("old_light_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
