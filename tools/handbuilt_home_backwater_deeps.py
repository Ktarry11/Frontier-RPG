"""
Hand-built: the Backwater's dungeon and its two caves (docs/backwater_brief.md, 24 Dec 2026).

THE FIRST CUP (176x156), level 22-24. It's under Tarn's Head, and it's the jug that the river used to be poured out of. You come in at the foot, and you're a very small thing in it.
    The Foot (south)     The Drip Tray (west)  1 Mags Rustbucket, in the Big Suit     The Belly (the middle)  2 The Shoal, All Together     The Handle (east)  3 Captain Oakes, Still Going Down
    The Neck     The Lip (north)  4 Old Mother Tarn, Who Wants It Back     The Dry Shelf (heroic only, the north-west)  The First Drop
THE PUMP HOUSE (112x116), level 21-23 .. a wheel lying on its back, with four spokes, and it's going round
THE OLD MOUTH (152x112), level 18-20 ... a sea cave with no sea in it, the shape of a crab, and there's a crab in it

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_backwater_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each, ring

CUP, PUMP, MOUTH = "The First Cup", "The Pump House", "The Old Mouth"
FLOORS = (CUP, PUMP, MOUTH)
VALLEY, HEAD = "The Backwater", "The Headwaters"
REGION = {CUP: HEAD, PUMP: HEAD, MOUTH: VALLEY}
SIZE = {CUP: (176, 156), PUMP: (112, 116), MOUTH: (152, 112)}
DOOR = {CUP: (86, 155), PUMP: (56, 115), MOUTH: (76, 111)}
START = {CUP: (86, 147), PUMP: (56, 107), MOUTH: (76, 103)}
OUTSIDE = {CUP: (112, 12), PUMP: (22, 60), MOUTH: (34, 194)}
FAST = (86, 9)
DESC = {
    CUP: "It's all one piece, and it's brown, and somebody's painted blue bands round it with a brush the size of a tree. The water's going up the walls. It's a jug. You're standing in the bottom of a jug.",
    PUMP: "There's a brass plate on the wall, and it says, 'This Pump Has Been Installed For Your Convenience.' Something in the next room goes clunk, and then it goes clunk again.",
    MOUTH: "It smells of low tide, and it's smelled of low tide for a year. There's weed hanging up where the water used to be, and it's gone crisp. All the little pools have got a notice next to them.",
}
CS, FE, MU, PL, SK, DW = "caelora/ground/cs_", "feralas/ground/fe_", "mulgore/ground/", "plaguelands/ground/pl_", "sky/ground/", "deadwind/ground/dw_"
_bare = dict(edge=[], bits=[])
PLANS = {}
PLANS[CUP] = dict(
    seed=3301,
    rooms={
        "The Foot": room(poly((58, 134), (114, 134), (120, 150), (52, 150)), "clay", edge=[("gz_bronze_urn", 3), ("ip_vase", 2)]), "The Belly": room(lobes((86, 94, 48, 42)), "clay", edge=[("gz_bronze_urn", 3), ("stv_barrel_stack", 3), ("ip_vase", 2)]),
        "The Jug's Neck": room(rect(68, 24, 104, 64, 5), "clay", edge=[("gz_bronze_urn", 3)]), "The Lip": room(poly((24, 6), (54, 8), (122, 8), (112, 30), (60, 30), (44, 20)), "clay", **_bare),
        "The Drip Tray": room(lobes((20, 112, 16, 14)), "wet", edge=[("ip_crates", 3), ("stv_barrel_stack", 3), ("stv_cargo_net", 3)]), "The Dry Shelf": room(lobes((24, 64, 16, 13)), "wet", edge=[("ip_vase", 2), ("gz_bronze_urn", 3)]),
        "The Handle": room(lobes((156, 58, 16, 17)), "clay", edge=[("shipwreck_fragment", 5), ("stv_anchor", 4)]),
        "_b1": room(poly((41, 80), (131, 80), (133, 88), (39, 88)), "glaze", **_bare), "_b2": room(poly((41, 106), (131, 106), (127, 114), (45, 114)), "glaze", **_bare), "_b3": room(rect(68, 38, 104, 43, 0.4), "glaze", **_bare), "_b4": room(poly((57, 138), (115, 138), (117, 143), (55, 143)), "glaze", **_bare),
    },
    links=[([(86, 60), (86, 48)], 30, "clay"), ([(86, 130), (86, 138)], 30, "clay"), ([(104, 26), (134, 24), (152, 36), (157, 50)], 12, "clay"), ([(157, 68), (154, 90), (140, 104), (124, 106)], 12, "clay"), ([(44, 104), (30, 110)], 9, "wet"), ([(44, 82), (32, 70)], 9, "wet")],
    pools=[(86, 98, 17, 12, 0), (62, 74, 6, 4, 0), (110, 74, 6, 4, 0)], water=(FE + "river_shallow", 1.0, FE + "river_deep", 1.0), solid_pools=0.8, more_doors=[FAST],
    floors={"clay": (MU + "na_mesa_clay", .86), "glaze": (CS + "blue_silver_paving", .74), "wet": (FE + "river_gravel", .9)}, walls={"wall": (MU + "na_mesa_clay", .4)}, glows=[("glaze", (150, 205, 255), 3.0, .16)],
    bosses=[(18, 112, "Mags Rustbucket, in the Big Suit"), (86, 72, "The Shoal, All Together"), (158, 58, "Captain Oakes, Still Going Down"), (86, 20, "Old Mother Tarn, Who Wants It Back")], heroic_bosses=[(22, 64, "The First Drop")], final="Old Mother Tarn, Who Wants It Back",
    dressing=[*each(3, ("gz_bronze_urn", 72, 28), ("gz_bronze_urn", 100, 28), ("stv_buoy", 112, 120), ("stv_buoy", 58, 122)), *each(5, ("stv_boat_wreck", 118, 94), ("dh_wrecked_skiff", 52, 98))], bits=[], chests=[(30, 10), (166, 68), (118, 12)],
)
PLANS[PUMP] = dict(
    seed=3302,
    rooms={
        "The Intake": room(rect(46, 96, 66, 110, 3), "iron", edge=[("gob_pipe_tangle", 4), ("ip_crates", 3)]), "The Wheel": room(lobes((56, 54, 46, 42)), "brick", edge=[("gob_pipe_tangle", 4), ("cs_valve_wheel", 3), ("ip_ore_cart", 3)]),
        "_rim": room(lobes((56, 54, 36, 32)), "iron", **_bare), "The Hub": room(lobes((56, 54, 17, 15)), "brass", **_bare),
    },
    links=[([(56, 100), (56, 90)], 13, "iron")], pools=[(36, 37, 8, 6, 0), (76, 37, 8, 6, 0), (36, 71, 8, 6, 0), (76, 71, 8, 6, 0)], water=(FE + "river_shallow", .8, FE + "river_deep", .8), solid_pools=0.8,
    floors={"iron": (SK + "ab_iron_plates", .8), "brick": (PL + "cobble_road", .85), "brass": (CS + "marble_grid", .44)}, walls={"wall": (PL + "cobble_road", .36)}, glows=[("brass", (255, 210, 130), 4.0, .2)],
    bosses=[(56, 50, "The Convenience")], final="The Convenience", fixed_spawns=False, dressing=[*each(4, ("cs_valve_wheel", 56, 20), ("gob_pipe_tangle", 20, 54), ("gob_pipe_tangle", 92, 54))], bits=[], chests=[(18, 40), (94, 70)],
)
PLANS[MOUTH] = dict(
    seed=3303,
    rooms={
        "The Doorstep": room(rect(66, 92, 86, 107, 4), "sand", edge=[("stv_buoy", 3), ("dw_bone_heap", 3)]), "The Shell": room(lobes((76, 58, 38, 28)), "shingle", edge=[("stv_boat_wreck", 5), ("stv_cargo_net", 3), ("dw_bone_heap", 3)]),
        "The Left Claw": room(poly((8, 36), (10, 14), (26, 6), (44, 10), (32, 18), (30, 24), (44, 26), (40, 38), (24, 44)), "sand", edge=[("dw_bone_heap", 3), ("stv_buoy", 3)]), "The Right Claw": room(poly((144, 36), (142, 14), (126, 6), (108, 10), (120, 18), (122, 24), (108, 26), (112, 38), (128, 44)), "sand", edge=[("stv_barrel_stack", 3), ("stv_buoy", 3)]),
        "_l1": room(lobes((16, 62, 7, 5)), "sand", **_bare), "_l2": room(lobes((18, 82, 7, 5)), "sand", **_bare), "_r1": room(lobes((136, 62, 7, 5)), "sand", **_bare), "_r2": room(lobes((134, 82, 7, 5)), "sand", **_bare), "_back": room(lobes((76, 50, 18, 12)), "rock", **_bare),
    },
    links=[([(76, 96), (76, 82)], 13, "sand"), ([(50, 42), (34, 36)], 10, "sand"), ([(102, 42), (118, 36)], 10, "sand"), ([(42, 60), (18, 62)], 6, "sand"), ([(46, 72), (20, 81)], 6, "sand"), ([(110, 60), (134, 62)], 6, "sand"), ([(106, 72), (132, 81)], 6, "sand")],
    pools=[(54, 64, 6, 4, 0), (98, 64, 6, 4, 0), (76, 74, 7, 3, 0)], water=(FE + "sea_shallow", .9, FE + "sea_mid", .9), solid_pools=0.8,
    floors={"sand": (FE + "deep_sand", 1.3), "shingle": ("backwater/shingle_even", .85), "rock": ("backwater/tide_rock_even", .9)}, walls={"wall": (FE + "sea_cliff", .42)}, glows=[("rock", (190, 230, 255), 3.0, .12)],
    bosses=[(76, 48, "The Landlord of the Low Tide")], final="The Landlord of the Low Tide", fixed_spawns=False, dressing=[*each(4, ("ek_signpost", 58, 56), ("ek_signpost", 94, 56), ("ek_signpost", 70, 90))], bits=[], chests=[(16, 62), (134, 82)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
FL, HE, CR, SD, WC, PN = "Homeward Drop", "Hill Herring", "Captain's Man", "Salvage Hand", "Wall-Climbing Crayfish", "Painted Lady"
TRASH = {CUP: [(86, 128, 22, (HE, HE, FL)), (58, 116, 22, (SD, SD, HE)), (34, 106, 23, (SD, SD, SD, FL)), (112, 118, 22, (WC, HE, HE)), (120, 92, 23, (WC, WC, HE)), (52, 88, 23, (HE, HE, HE, WC)), (142, 100, 23, (CR, CR, HE)), (155, 82, 23, (CR, CR, CR)), (86, 56, 24, (PN, WC, HE)), (80, 40, 24, (PN, PN, WC)), (128, 26, 24, (CR, PN, CR))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_MIST = {"sprites": ["p_mote_arcane"], "count": 8, "size": 0.3, "fall": -14, "wind": 0, "sway": 4, "spin": 0}
_SLUG = {CUP: "cup", PUMP: "pump", MOUTH: "mouth"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="backwater_" + _s, baked=f"assets/tiles/backwater/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .2}, particles=_MIST))
KIT = CaveKit("backwater_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
