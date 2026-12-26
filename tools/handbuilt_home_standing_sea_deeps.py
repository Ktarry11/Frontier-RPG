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

BIG, DRUM, BOX = "The Big One", "The Thunder Hole", "The Breathing Cave"
FLOORS = (BIG, DRUM, BOX)
FRIDAY, SEA = "Under the Wave", "The Standing Sea"
REGION = {BIG: SEA, DRUM: FRIDAY, BOX: SEA}
SIZE = {BIG: (180, 192), DRUM: (120, 116), BOX: (156, 92)}
DOOR = {BIG: (74, 191), DRUM: (60, 115), BOX: (78, 91)}
START = {BIG: (74, 183), DRUM: (60, 107), BOX: (78, 83)}
OUTSIDE = {BIG: (150, 26), DRUM: (72, 146), BOX: (200, 74)}
FAST = (84, 92)
DESC = {
    BIG: "You're inside the wave. It's green, and it's cold, and there are ships hanging in it with their lamps still lit. It's very quiet. It's the quiet that you get in a room when somebody's holding up one finger, and everybody's stopped to hear.",
    DRUM: "It's a sea cave, and the swell gets in underneath it. You put your foot down, and it says 'boom', a long way under you, and there's a puff of spray up at the back. Then something in here says 'boom' back.",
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
        "The Green Step": room(poly((58, 162), (90, 162), (96, 176), (86, 186), (60, 186), (52, 176)), "pale", edge=_REEF), "The Patience's Deck": room(poly((100, 120), (152, 104), (168, 112), (152, 132), (108, 144), (94, 134)), "deck", edge=_WRECK),
        "The Cold Pocket": room(lobes((30, 126, 18, 15)), "pale", edge=[("fe_clam_basin", 3)]), "The Long Bend": room(poly((146, 78), (128, 52), (100, 38), (66, 34), (40, 44), (28, 62), (42, 74), (58, 58), (92, 56), (116, 70), (134, 92)), "blue", edge=_WRECK),
        "The Quiet": room(lobes((80, 90, 21, 14)), "deep", edge=[("fe_coral_brazier", 3)]), "The One Behind It": room(lobes((164, 40, 13, 18)), "deep", edge=[]),
    },
    links=[([(74, 172), (74, 186)], 13, "pale"), ([(76, 166), (92, 148), (110, 134)], 13, "blue"), ([(64, 166), (44, 146), (34, 134)], 11, "blue"), ([(150, 110), (150, 94), (142, 80)], 13, "blue"), ([(34, 66), (44, 82), (64, 88)], 11, "blue"), ([(134, 58), (150, 48), (162, 42)], 9, "deep")],
    pools=[], floors={"pale": ("cold_lands/ground/cl_river_ice", .74), "blue": (WT + "wt_sea", .8), "deep": (FE + "fe_sea_deep", .95), "deck": ("worldtree/ground/wt_heartwood_floor", .62)}, walls={"wall": (FE + "fe_sea_deep", .34)}, glows=[("deep", (150, 220, 255), 3.0, .16), ("pale", (170, 255, 250), 3.0, .08)],
    bosses=[(86, 154, "The Shark at the Very Front"), (138, 118, "Captain Tull, One Arm Up"), (62, 46, "The Undertow"), (82, 88, "The Big One, Listening"), (165, 38, "The Seventh Wave")], final="The Big One, Listening",
    dressing=[*each(5, ("stv_boat_wreck", 120, 58), ("stv_boat_wreck", 110, 126)), *each(4, ("stv_ships_bell", 150, 112), ("stv_anchor", 36, 54), ("stv_rowboat", 62, 176), ("dh_rowboat", 26, 118)), *each(3, ("stv_buoy", 86, 180), ("sn_rope_coil", 124, 136))], bits=[], chests=[(24, 132), (96, 94), (158, 116)],
)
PLANS[DRUM] = dict(
    seed=3702,
    rooms={"The Way In": room(lobes((60, 98, 12, 9)), "sand", edge=[("sn_driftwood_salt", 3)]), "The Skin": room(lobes((58, 50, 36, 26), (84, 38, 16, 13)), "shelf", edge=[("cv_tide_rocks", 4), ("cv_driftwood", 3)]), "_wet": room(lobes((58, 48, 22, 15)), "wet", **_bare), "The Blowhole": room(lobes((22, 18, 12, 9)), "sand", edge=[("cv_tide_rocks", 4)])},
    links=[([(60, 98), (60, 110)], 13, "sand"), ([(60, 94), (59, 74)], 13, "sand"), ([(38, 34), (28, 24)], 9, "shelf")], pools=[(34, 58, 8, 5, 0), (84, 58, 8, 5, 0), (90, 34, 6, 4, 0)], water=(FE + "fe_sea_shallow", .95, FE + "fe_sea_mid", .95), solid_pools=0.8,
    floors={"sand": (FE + "fe_beach_sand", .8), "shelf": ("caverns/ground/cv_g1_19", .9), "wet": ("caverns/ground/cv_g1_15", .85)}, walls={"wall": (FE + "fe_sea_cliff", .45)}, glows=[("wet", (170, 230, 255), 4.0, .18)],
    bosses=[(60, 42, "Old Thump, Who Keeps Time")], final="Old Thump, Who Keeps Time", fixed_spawns=False, dressing=[*each(11, ("cv_splash", 58, 32)), *each(5, ("stv_boat_wreck", 30, 44))], bits=[], chests=[(18, 18), (92, 46)],
)
PLANS[BOX] = dict(
    seed=3703,
    rooms={"The Way In": room(lobes((78, 74, 12, 8)), "sand", edge=[("fe_clam_basin", 3)]), "The Folds": room(poly((44, 22), (70, 12), (104, 16), (118, 32), (108, 52), (76, 56), (48, 48)), "shelf", edge=[("fe_clam_basin", 3), ("cv_tide_rocks", 4)]), "The Low Note": room(lobes((22, 38, 16, 17)), "deep", edge=[("sea_tube_sponges", 5)]), "The High Notes": room(lobes((138, 24, 12, 13)), "sand", edge=[("sea_tube_sponges", 5)])},
    links=[([(78, 74), (78, 86)], 13, "sand"), ([(78, 68), (78, 48)], 13, "sand"), ([(50, 36), (30, 38)], 13, "shelf"), ([(112, 32), (130, 26)], 9, "shelf")], pools=[(98, 34, 7, 5, 0)], water=(FE + "fe_sea_shallow", .95, FE + "fe_sea_mid", .95), solid_pools=0.8,
    floors={"sand": (FE + "fe_beach_sand", .8), "shelf": ("caverns/ground/cv_g1_19", .95), "deep": (FE + "fe_sea_deep", .95)}, walls={"wall": (FE + "fe_sea_deep", .34)}, glows=[("deep", (150, 220, 255), 4.0, .2)],
    bosses=[(22, 38, "The Eel With a Tune in Him")], final="The Eel With a Tune in Him", fixed_spawns=False, dressing=[*each(8, ("sea_tube_sponges", 20, 26), ("sea_tube_sponges", 78, 18)), *each(6, ("sea_sea_fan", 60, 24), ("sea_sea_fan", 104, 46))], bits=[], chests=[(142, 26), (58, 44)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
BA, LF, CW, SG, SK = "Sailor, Still Bailing", "Lantern-Fish That Got Lost", "Pocket of Cold Water", "Siren Who's Forgotten Hers", "Crab in the Captain's Hat"
TRASH = {BIG: [(72, 174, 37, (CW, CW, LF)), (34, 128, 37, (LF, LF, LF)), (106, 136, 37, (CW, CW, BA)), (118, 128, 38, (BA, BA, CW)), (150, 106, 38, (BA, BA, BA)), (138, 80, 38, (SG, CW, CW)), (108, 50, 38, (LF, SG, LF)), (82, 44, 39, (CW, CW, SG)), (40, 72, 39, (SG, SG, CW))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 9, "size": 0.35, "fall": -3, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {BIG: "hollow", DRUM: "drum", BOX: "box"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="standingsea_" + _s, baked=f"assets/tiles/standing_sea/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("standingsea_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
