"""
Hand-built: the Standing Sea's dungeon and its two caves (docs/standing_sea_brief.md, 25 Dec 2026).

THE BIG ONE (180x192), level 37-39. It's inside the wave, and it's an ear. It's the whole of the secret, if anybody ever looks at the map.
    The Lobe (the way in)     The Bowl  1 The Shark at the Very Front     The Little Flap     Round the Rim  2 Captain Tull, One Arm Up  /  3 The Undertow     The Inner Fold     The Way In to It  4 The Big One
    The One Behind It (heroic only)  The Seventh Wave
THE BIG DRUM (120x116), level 34-36 ..... a drum from above, with two sticks lying across it
THE SQUEEZEBOX (156x92), level 36-38 .... an accordion, pulled right out

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_standing_sea_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

BIG, DRUM, BOX = "The Big One", "The Big Drum", "The Squeezebox"
FLOORS = (BIG, DRUM, BOX)
FRIDAY, SEA = "Under the Wave", "The Standing Sea"
REGION = {BIG: SEA, DRUM: FRIDAY, BOX: SEA}
SIZE = {BIG: (180, 192), DRUM: (120, 116), BOX: (156, 92)}
DOOR = {BIG: (74, 191), DRUM: (60, 115), BOX: (78, 91)}
START = {BIG: (74, 183), DRUM: (60, 107), BOX: (78, 83)}
OUTSIDE = {BIG: (150, 26), DRUM: (72, 146), BOX: (200, 74)}
FAST = (84, 92)
DESC = {
    BIG: "It's quiet in here. It isn't an empty sort of quiet. It's the quiet that you get in a room when somebody's holding up one finger, and everybody's stopped to hear.",
    DRUM: "It's round, and the floor gives. You put your foot down, and it says 'boom', a long way under you. Something in here says 'boom' back.",
    BOX: "It's all folds. The walls go in, and they go out, and there's a wind that goes up it and comes down it again. It's very nearly a tune.",
}
WT, FE, MG = "worldtree/ground/", "feralas/ground/", "moonglade/ground/"
_bare = dict(edge=[], bits=[])
_WRECK = [("stv_barrel_stack", 3), ("sn_driftwood_salt", 3), ("stv_buoy", 3)]
_REEF = [("fe_coral_totem", 3), ("fe_clam_basin", 3)]

PLANS = {}
PLANS[BIG] = dict(
    seed=3701,
    rooms={
        "The Lobe": room(lobes((74, 164, 26, 20)), "pale", edge=_REEF), "The Bowl": room(lobes((88, 124, 26, 20)), "blue", edge=_WRECK), "The Little Flap": room(lobes((48, 118, 13, 12)), "pale", edge=[("fe_clam_basin", 3)]),
        "Round the Rim": room(poly((120, 132), (140, 104), (148, 72), (140, 42), (118, 24), (88, 18), (58, 26), (40, 48), (36, 74), (54, 76), (58, 56), (72, 42), (90, 36), (112, 40), (126, 56), (130, 76), (122, 98), (106, 116)), "blue", edge=_WRECK),
        "The Inner Fold": room(lobes((92, 64, 15, 12)), "foam", edge=[]),
        "The Way In to It": room(lobes((84, 89, 16, 9)), "deep", edge=[("fe_coral_brazier", 3)]),
        "The One Behind It": room(lobes((164, 40, 13, 18)), "deep", edge=[]),
    },
    links=[([(76, 164), (84, 130)], 15, "pale"), ([(86, 120), (48, 118)], 11, "blue"), ([(94, 122), (122, 116)], 13, "blue"), ([(48, 66), (90, 64)], 11, "foam"), ([(90, 64), (86, 90)], 9, "foam"), ([(136, 52), (162, 42)], 9, "deep")],
    pools=[], floors={"pale": ("cold_lands/ground/cl_river_ice", .92), "blue": (WT + "wt_sea", .8), "deep": (FE + "fe_sea_deep", .95), "foam": ("cold_lands/ground/cl_snow_wind", .8)}, walls={"wall": (FE + "fe_sea_deep", .34)}, glows=[("deep", (150, 220, 255), 3.0, .16), ("pale", (170, 255, 250), 3.0, .08)],
    bosses=[(98, 122, "The Shark at the Very Front"), (138, 70, "Captain Tull, One Arm Up"), (62, 34, "The Undertow"), (84, 87, "The Big One, Listening"), (165, 38, "The Seventh Wave")], final="The Big One, Listening",
    dressing=[*each(5, ("stv_boat_wreck", 124, 34), ("stv_boat_wreck", 142, 90)), *each(4, ("stv_ships_bell", 104, 30), ("stv_anchor", 44, 56), ("stv_rowboat", 60, 172), ("dh_rowboat", 102, 134)), *each(3, ("stv_buoy", 88, 168), ("sn_rope_coil", 132, 60))], bits=[], chests=[(42, 122), (94, 60), (58, 156)],
)
PLANS[DRUM] = dict(
    seed=3702,
    rooms={"The Way In": room(rect(51, 88, 69, 110, 2), "sand", edge=[("sn_driftwood_salt", 3)]), "The Skin": room(lobes((60, 50, 38, 34)), "rim", edge=[]), "_skin": room(lobes((60, 50, 31, 27)), "skin", **_bare),
           "_stick1": room(poly((30, 20), (35, 17), (92, 64), (88, 70)), "stick", **_bare), "_nob1": room(lobes((33, 19, 5, 5)), "stick", **_bare), "_stick2": room(poly((90, 20), (85, 17), (28, 64), (32, 70)), "stick", **_bare), "_nob2": room(lobes((87, 19, 5, 5)), "stick", **_bare)},
    links=[([(60, 98), (60, 74)], 13, "sand")], pools=[], floors={"sand": (FE + "fe_beach_sand", .85), "rim": (WT + "wt_carved_bark", .85), "skin": ("sky/ground/sk_lake_sand", .95), "stick": (WT + "wt_heartwood_floor", .9)}, walls={"wall": (FE + "fe_sea_cliff", .45)}, glows=[("skin", (255, 220, 170), 3.0, .08)],
    bosses=[(60, 38, "Old Thump, Who Keeps Time")], final="Old Thump, Who Keeps Time", fixed_spawns=False, dressing=[], bits=[], chests=[(28, 52), (92, 52)],
)
_PLEATS = {f"_p{i}": room(rect(42 + i * 9, 14 + (6 if i % 2 else 0), 50 + i * 9, 62 - (6 if i % 2 else 0), 1), "red" if i % 2 == 0 else "dark", **_bare) for i in range(8)}
PLANS[BOX] = dict(
    seed=3703,
    rooms={"The Way In": room(rect(69, 64, 87, 86, 2), "sand", edge=[("fe_clam_basin", 3)]), "The Folds": room(rect(40, 16, 116, 60, 1), "dark", edge=[]), **_PLEATS, "The Buttons": room(rect(10, 10, 40, 66, 5), "wood", edge=[]), "The Keys": room(rect(114, 10, 146, 66, 5), "wood", edge=[]),
           **{f"_b{i}{j}": room(lobes((18 + i * 7, 20 + j * 9, 2, 2)), "pearl", **_bare) for i in range(3) for j in range(5)}, **{f"_k{j}": room(rect(126, 15 + j * 7, 142, 20 + j * 7, 0), "pearl", **_bare) for j in range(7)}},
    links=[([(78, 76), (78, 50)], 13, "sand"), ([(34, 38), (122, 38)], 15, "dark")], pools=[], floors={"sand": (FE + "fe_beach_sand", .8), "red": (WT + "wt_carved_bark", .9), "dark": (WT + "wt_rot_bark", .6), "wood": (WT + "wt_heartwood_floor", .75), "pearl": ("cold_lands/ground/cl_snow_wind", .95)}, walls={"wall": (FE + "fe_sea_deep", .34)}, glows=[("pearl", (255, 245, 225), 2.0, .12)],
    bosses=[(24, 38, "The Eel With a Tune in Him")], final="The Eel With a Tune in Him", fixed_spawns=False, dressing=[], bits=[], chests=[(136, 38), (120, 16)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
BA, LF, CW, SG, SK = "Sailor, Still Bailing", "Lantern-Fish That Got Lost", "Pocket of Cold Water", "Siren Who's Forgotten Hers", "Crab in the Captain's Hat"
TRASH = {BIG: [(74, 160, 37, (CW, CW, LF)), (88, 134, 37, (SK, SK, BA)), (50, 118, 37, (LF, LF, LF)), (120, 118, 38, (BA, BA, SK)), (142, 92, 38, (BA, BA, BA)), (134, 44, 38, (SG, CW, CW)), (100, 28, 38, (LF, SG, LF)), (46, 52, 39, (CW, CW, SG)), (66, 66, 39, (SG, SG, CW))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 9, "size": 0.35, "fall": -3, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {BIG: "ear", DRUM: "drum", BOX: "box"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="standingsea_" + _s, baked=f"assets/tiles/standing_sea/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("standingsea_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
