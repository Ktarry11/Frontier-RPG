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

CUP, PUMP, MOUTH = "The First Spring", "The Pump House", "The Old Mouth"
FLOORS = (CUP, PUMP, MOUTH)
VALLEY, HEAD = "The Backwater", "The Headwaters"
REGION = {CUP: HEAD, PUMP: HEAD, MOUTH: VALLEY}
SIZE = {CUP: (176, 156), PUMP: (112, 116), MOUTH: (152, 112)}
DOOR = {CUP: (86, 155), PUMP: (56, 115), MOUTH: (76, 111)}
START = {CUP: (86, 147), PUMP: (56, 107), MOUTH: (76, 103)}
OUTSIDE = {CUP: (112, 12), PUMP: (22, 60), MOUTH: (34, 194)}
FAST = (86, 9)
DESC = {
    CUP: "It's a temple, and it's very old, and nobody's swept it for sixty years. There are blue tiles, and there are pillars, and there's a stone font in the middle that you could sail a boat on. The water's coming in at the door behind you, and it's going up the walls.",
    PUMP: "There's a brass plate on the wall, and it says, 'This Pump Has Been Installed For Your Convenience.' Something in the next room goes clunk, and then it goes clunk again.",
    MOUTH: "It smells of low tide, and it's smelled of low tide for a year. There's weed hanging up where the water used to be, and it's gone crisp. All the little pools have got a notice next to them.",
}
CS, FE, MU, PL, SK, DW = "caelora/ground/cs_", "feralas/ground/fe_", "mulgore/ground/", "plaguelands/ground/pl_", "sky/ground/", "deadwind/ground/dw_"
_bare = dict(edge=[], bits=[])
PLANS = {}
PLANS[CUP] = dict(
    seed=3301,
    rooms={
        "The Flooded Porch": room(rect(68, 130, 104, 150, 3), "stone", edge=[("gz_bronze_urn", 3), ("ip_vase", 2)]), "The Great Font": room(poly((58, 72), (74, 62), (98, 62), (114, 72), (118, 94), (106, 110), (66, 110), (54, 94)), "stone", edge=[("gz_bronze_urn", 3), ("ip_vase", 2)]),
        "The Drift": room(lobes((24, 108, 18, 15)), "wet", edge=[("ip_crates", 3), ("stv_barrel_stack", 3), ("stv_cargo_net", 3)]), "The Dry Shelf": room(lobes((24, 58, 16, 13)), "wet", edge=[("ip_vase", 2), ("gz_bronze_urn", 3)]),
        "The Broken Colonnade": room(poly((138, 50), (158, 46), (166, 62), (162, 108), (144, 114), (134, 96)), "tile", edge=[("shipwreck_fragment", 5), ("stv_anchor", 4)]), "Tarn's Head": room(poly((56, 14), (72, 5), (102, 5), (118, 14), (112, 36), (62, 36)), "tile", edge=[("gz_bronze_urn", 3)]),
        "_ring": room(lobes((86, 86, 23, 17)), "tile", **_bare),
    },
    links=[([(86, 142), (86, 152)], 13, "stone"), ([(86, 138), (86, 104)], 13, "stone"), ([(62, 98), (44, 104), (32, 106)], 11, "wet"), ([(24, 98), (22, 80), (24, 64)], 9, "wet"), ([(110, 96), (126, 100), (140, 98)], 11, "stone"), ([(150, 54), (136, 36), (112, 24)], 11, "tile"), ([(86, 70), (86, 28)], 13, "stone")],
    pools=[(86, 86, 14, 9, 0), (152, 78, 5, 8, 0), (104, 22, 7, 5, 0)], water=(FE + "river_shallow", 1.0, FE + "river_deep", 1.0), solid_pools=0.8, more_doors=[FAST],
    floors={"stone": (CS + "marble_grid", .58), "tile": (CS + "blue_silver_paving", .66), "wet": (FE + "river_gravel", .9)}, walls={"wall": (DW + "rock_wall", .42)}, glows=[("tile", (150, 205, 255), 3.0, .14)],
    bosses=[(22, 106, "Mags Rustbucket, in the Big Suit"), (86, 64, "The Shoal, All Together"), (148, 62, "Captain Oakes, Still Going Down"), (86, 18, "Old Mother Tarn, Who Wants It Back")], heroic_bosses=[(24, 56, "The First Drop")], final="Old Mother Tarn, Who Wants It Back",
    dressing=[*each(5, ("sm_stone_column", 64, 76), ("sm_stone_column", 108, 76), ("sm_stone_column", 64, 98), ("sm_stone_column", 108, 98), ("sm_stone_column", 140, 104)), *each(3, ("gz_bronze_urn", 72, 134), ("gz_bronze_urn", 100, 134), ("stv_buoy", 96, 146)), *each(5, ("stv_boat_wreck", 154, 100), ("dh_wrecked_skiff", 34, 116))], bits=[], chests=[(14, 100), (160, 54), (66, 32)],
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
        "The Doorstep": room(lobes((76, 96, 13, 8)), "sand", edge=[("stv_buoy", 3), ("dw_bone_heap", 3)]), "The Shell": room(lobes((74, 56, 34, 23), (98, 48, 15, 12)), "shingle", edge=[("stv_boat_wreck", 5), ("stv_cargo_net", 3), ("dw_bone_heap", 3)]),
        "The Long Pools": room(poly((8, 70), (20, 58), (38, 60), (46, 74), (42, 96), (24, 102), (10, 92)), "sand", edge=[("dw_bone_heap", 3), ("stv_buoy", 3)]), "The Wrack Line": room(poly((112, 30), (128, 24), (144, 32), (146, 54), (134, 62), (116, 54)), "sand", edge=[("stv_barrel_stack", 3), ("stv_buoy", 3)]), "The Sill": room(lobes((62, 14, 18, 9)), "rock", edge=[("stv_cargo_net", 3)]), "_back": room(lobes((74, 50, 18, 12)), "rock", **_bare),
    },
    links=[([(76, 96), (76, 108)], 13, "sand"), ([(76, 92), (75, 76)], 13, "sand"), ([(52, 66), (36, 76)], 10, "sand"), ([(106, 46), (122, 42)], 10, "sand"), ([(68, 36), (64, 22)], 9, "rock"), ([(76, 14), (104, 18), (122, 32)], 7, "rock")],
    pools=[(24, 76, 8, 6, 0), (34, 90, 6, 4, 0), (96, 62, 6, 4, 0), (54, 60, 5, 4, 0), (134, 44, 6, 7, 0)], water=(FE + "sea_shallow", .9, FE + "sea_mid", .9), solid_pools=0.8,
    floors={"sand": (FE + "deep_sand", 1.3), "shingle": ("backwater/shingle_even", .85), "rock": ("backwater/tide_rock_even", .9)}, walls={"wall": (FE + "sea_cliff", .42)}, glows=[("rock", (190, 230, 255), 3.0, .14)],
    bosses=[(74, 48, "The Landlord of the Low Tide")], final="The Landlord of the Low Tide", fixed_spawns=False, dressing=[*each(4, ("ek_signpost", 58, 54), ("ek_signpost", 90, 54), ("ek_signpost", 68, 88))], bits=[], chests=[(16, 88), (122, 32), (56, 14)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
FL, HE, CR, SD, WC, PN = "Homeward Drop", "Hill Herring", "Captain's Man", "Salvage Hand", "Wall-Climbing Crayfish", "Font Maiden"
TRASH = {CUP: [(86, 134, 22, (HE, HE, FL)), (86, 116, 22, (SD, SD, HE)), (48, 104, 23, (SD, SD, SD, FL)), (68, 104, 22, (WC, HE, HE)), (112, 88, 23, (WC, WC, HE)), (22, 80, 23, (HE, HE, HE, WC)), (128, 100, 23, (CR, CR, HE)), (150, 104, 23, (CR, CR, CR)), (86, 48, 24, (PN, WC, HE)), (72, 30, 24, (PN, PN, WC)), (128, 34, 24, (CR, PN, CR))]}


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
