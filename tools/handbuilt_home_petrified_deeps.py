"""
Hand-built: the Petrified Sea's dungeon and its two caves (docs/petrified_sea_brief.md, 26 Dec 2026).

FULL FATHOM FIVE (188x184), level 53-54 ... the Company's shaft, and it's a fathom a room: green, then greener, then blue, then black, and at the bottom of it the sea's still wet
    The Shaft Head    The Green Fathom  1 The Grouper in the Shaft    The Cutting Floor  2 Ganger Holt Slade    The Blue Fathom  3 Ninety-One Needles    The Black Fathom  4 The Anchor Nobody Weighed
    The Last Fathom  5 The Last Wet Fathom    The Lamp Room (heroic only)  The Light at the Bottom
THE AIR POCKET (128x116), level 52-53 ..... a string of bubbles that never got to the top. Every room's round, and it's wet in there
THE SWIM-THROUGH (148x104), level 52-53 ... right through the inside of the reef, and it changes color as you go

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_petrified_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each, ring

FATHOM, POCKET, SWIM = "Full Fathom Five", "The Air Pocket", "The Swim-Through"
FLOORS = (FATHOM, POCKET, SWIM)
SEA = "The Petrified Sea"
REGION = {f: SEA for f in FLOORS}
SIZE = {FATHOM: (188, 184), POCKET: (128, 116), SWIM: (148, 104)}
DOOR = {FATHOM: (28, 183), POCKET: (22, 115), SWIM: (16, 103)}
START = {FATHOM: (28, 175), POCKET: (22, 107), SWIM: (16, 95)}
OUTSIDE = {FATHOM: (122, 50), POCKET: (220, 22), SWIM: (222, 118)}
DESC = {
    FATHOM: "They've cut a shaft straight down through the sea. The walls are green at the top, and there are fish in them, looking out. It's blue below that. Below that it's black. A pump's going somewhere under your feet, and there's a smell that you haven't smelled since you got here, and it's salt water.",
    POCKET: "It's a bubble. It's as round as an egg, and as big as a house, and the walls are smooth, and they're wet. There's another one after it, and another. Something breathes out, further in, and your ears pop.",
    SWIM: "There's a hole right through the reef, just wide enough for a big fish. The light comes through the walls. It's pink in here. It's red further on, and then it's gold, and then it's a color that you'd have to ask somebody the name of.",
}
PT = "petrified/ground/pt_"
_bare = dict(edge=[], bits=[])
_WORKS = [("st_ore_cart", 4), ("cs_cutters_rack", 4), ("bs_crate_stack", 4), ("cs_cut_block_stack", 4)]
_GREEN, _BLUE, _JET = [("pt_splash_green", 4), ("pt_kelp", 7), ("pt_cluster_white", 3)], [("pt_glass_blue", 5), ("pt_splash", 4), ("pt_fan_amethyst", 5)], [("pt_tree_jet", 6), ("pt_tree_jet", 7), ("pt_cluster_white", 3)]

PLANS = {}
PLANS[FATHOM] = dict(
    seed=5801,
    rooms={
        "The Shaft Head": room(lobes((28, 164, 18, 13)), "boards", edge=_WORKS), "The Green Fathom": room(poly((62, 134), (88, 128), (104, 138), (102, 158), (80, 168), (58, 158)), "green", edge=_GREEN), "_green_step": room(lobes((82, 148, 13, 10)), "foam", **_bare),
        "The Cutting Floor": room(rect(130, 128, 172, 164, 4), "blocks", edge=_WORKS), "_cut_a": room(rect(136, 133, 160, 139, 1), "foam", **_bare), "_cut_b": room(rect(142, 144, 167, 150, 1), "blue", **_bare), "_cut_c": room(rect(136, 154, 156, 160, 1), "foam", **_bare),
        "The Blue Fathom": room(lobes((150, 88, 25, 19)), "blue", edge=_BLUE), "_blue_ring": room(lobes((150, 88, 16, 12)), "crest", **_bare), "_blue_eye": room(lobes((150, 88, 8, 6)), "foam", **_bare),
        "The Black Fathom": room(poly((66, 78), (84, 68), (108, 70), (116, 86), (106, 102), (80, 104), (64, 94)), "black", edge=_JET), "The Lamp Room": room(lobes((28, 92, 17, 14)), "black", edge=_JET),
        "The Last Fathom": room(poly((42, 26), (68, 10), (116, 8), (144, 22), (142, 44), (116, 56), (70, 56), (46, 46)), "sand", edge=[("sea_kelp_clump", 5), ("sea_tube_sponges", 4), ("sea_sea_fan", 5), ("sea_barnacle_rock", 4)]),
    },
    links=[([(38, 160), (66, 150)], 13, "boards"), ([(98, 148), (118, 146), (136, 146)], 13, "green"), ([(152, 132), (152, 104)], 13, "blocks"), ([(132, 86), (108, 86)], 13, "blue"), ([(70, 90), (42, 92)], 9, "black"), ([(90, 72), (92, 50)], 13, "black")],
    pools=[(62, 30, 10, 7, 0), (124, 30, 11, 8, 0), (92, 16, 9, 4, 0), (78, 48, 6, 3, 0), (110, 49, 6, 3, 0)], water=("sea/ground/sea_lagoon_sand", .8, "moonglade/ground/mg_lake_mid", .95), solid_pools=0.75,
    floors={"boards": ("moonglade/ground/mg_boardwalk", .8), "green": (PT + "swell", 1.15), "foam": (PT + "foam", .7), "blocks": (PT + "chippings", .85), "blue": (PT + "trough", .95), "crest": (PT + "crest", .95), "black": (PT + "deep", 1.15), "sand": ("sea/ground/sea_lit_sand", .8)},
    walls={"wall": (PT + "wall", .5)},
    glows=[("green", (90, 255, 205), 4.0, .16), ("foam", (225, 245, 255), 4.0, .14), ("blue", (90, 150, 255), 5.0, .24), ("crest", (120, 180, 255), 4.0, .16), ("black", (110, 110, 220), 4.0, .14), ("sand", (120, 230, 255), 6.0, .26), ("boards", (255, 190, 110), 4.0, .18)],
    bosses=[(82, 148, "The Grouper in the Shaft"), (151, 147, "Ganger Holt Slade"), (150, 88, "Ninety-One Needles"), (90, 86, "The Anchor Nobody Weighed"), (93, 32, "The Last Wet Fathom"), (26, 92, "The Light at the Bottom")], final="The Last Wet Fathom",
    dressing=[*each(6, ("cs_lift_pulley", 20, 156)), *each(5, ("pw_brass_heap", 38, 170), ("pw_brass_heap", 104, 40), ("pw_brass_heap", 80, 38)), *each(4, ("bs_powder_barrels", 16, 166), ("cs_cut_block_stack", 166, 136), ("cs_cut_block_stack", 162, 157), ("cs_cut_block_stack", 136, 147)), *each(9, ("pt_ship_undead", 76, 76)),
              *each(5, ("pt_clam", 58, 42), ("pt_clam", 128, 42)), *each(4, ("az_giant_clam", 92, 22)), *ring("pt_splash", 4, 150, 88, 20, 15, (20, 90, 160, 230, 310))], bits=[], chests=[(18, 84), (166, 158), (136, 24)],
)
_WET = [("sea_kelp_clump", 4), ("sea_barnacle_rock", 4), ("pt_cluster_white", 3)]
PLANS[POCKET] = dict(
    seed=5802,
    rooms={"The First Bubble": room(lobes((22, 98, 13, 12)), "wet", edge=_WET), "The Second Bubble": room(lobes((56, 82, 18, 16)), "wet", edge=_WET), "The Small Ones": room(lobes((94, 94, 10, 9), (106, 86, 11, 8)), "wet", edge=_WET), "The Third Bubble": room(lobes((24, 52, 14, 13)), "wet", edge=_WET),
           "The Big Bubble": room(lobes((80, 34, 29, 23)), "wet", edge=_WET), "_shore": room(lobes((80, 32, 20, 14)), "sand", **_bare)},
    links=[([(28, 92), (44, 86)], 9, "wet"), ([(70, 86), (88, 92)], 8, "wet"), ([(46, 72), (32, 60)], 9, "wet"), ([(60, 70), (70, 50)], 11, "wet"), ([(34, 46), (54, 38)], 8, "wet")],
    pools=[(80, 24, 14, 6, 0), (56, 88, 7, 4, 0), (24, 48, 6, 4, 0)], water=("moonglade/ground/mg_lake_mid", .9, "moonglade/ground/mg_lake_mid", .7), solid_pools=0.75, floors={"wet": ("sea/ground/sea_kelp_bed", .7), "sand": ("sea/ground/sea_lit_sand", .8)}, walls={"wall": (PT + "wall", .6)},
    glows=[("wet", (110, 240, 210), 4.0, .18), ("sand", (150, 235, 255), 5.0, .2)], bosses=[(82, 38, "What's Been Breathing In Here")], final="What's Been Breathing In Here", fixed_spawns=False, dressing=[*each(5, ("rowboat_wreck", 62, 34)), *each(4, ("az_giant_clam", 100, 34))], bits=[], chests=[(112, 82), (18, 60)],
)
PLANS[SWIM] = dict(
    seed=5803,
    rooms={"The Pink Way": room(lobes((18, 84, 12, 13)), "rose", edge=[("pt_fan_rose", 5), ("pt_pillars_rose", 4)]), "The Red Bend": room(poly((40, 58), (62, 52), (74, 64), (66, 80), (44, 80)), "red", edge=[("pt_tubes_carnelian", 5), ("pt_cluster_mixed", 4)]),
           "The Gold Room": room(lobes((96, 78, 16, 13)), "amber", edge=[("pt_barrel_amber", 4), ("pt_brain_ring", 4)]), "The Violet Reach": room(poly((106, 18), (128, 12), (138, 28), (130, 46), (108, 44)), "violet", edge=[("pt_fan_amethyst", 5), ("pt_outcrop", 5)]), "The Window": room(lobes((52, 24, 24, 13)), "foam", edge=[("pt_cluster_white", 4), ("pt_splash", 4)])},
    links=[([(26, 78), (44, 70)], 10, "rose"), ([(68, 72), (86, 78)], 10, "red"), ([(104, 70), (118, 40)], 10, "amber"), ([(110, 30), (72, 26)], 11, "violet"), ([(54, 56), (52, 34)], 8, "red")],
    pools=[(54, 68, 4, 3, 0)], water=(PT + "coral_red", 1.1, PT + "coral_red", .7), solid_pools=0.6, floors={"rose": (PT + "coral_rose", .85), "red": (PT + "coral_red", .85), "amber": (PT + "coral_amber", .85), "violet": (PT + "trough", .9), "foam": (PT + "foam", .85)}, walls={"wall": (PT + "wall_deep", .5)},
    glows=[("rose", (255, 150, 190), 5.0, .24), ("red", (255, 110, 70), 5.0, .24), ("amber", (255, 205, 100), 5.0, .26), ("violet", (190, 140, 255), 5.0, .28), ("foam", (225, 240, 255), 5.0, .22)], bosses=[(50, 24, "The Moon That Swam In")], final="The Moon That Swam In", fixed_spawns=False, dressing=[*each(8, ("pt_coral_arch", 66, 22))], bits=[], chests=[(132, 20), (104, 86)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
SH, CD, JK, LT, TH = "Shaft Hand", "Diver on the Company's Clock", "Jet-Banded Krait", "Lantern With Teeth", "Trench Hag, Still Soft"
TRASH = {FATHOM: [(46, 158, 53, (SH, SH, CD, SH)), (66, 144, 53, (SH, CD, SH, SH)), (96, 156, 53, (CD, SH, CD, SH)), (118, 146, 53, (SH, SH, SH, CD)), (138, 134, 53, (SH, CD, SH, CD)), (164, 134, 53, (SH, SH, CD, SH)), (152, 116, 53, (CD, JK, CD, SH)), (134, 96, 53, (JK, JK, CD, JK)), (166, 80, 53, (JK, LT, JK, LT)), (120, 86, 54, (JK, LT, JK, JK)),
                  (76, 98, 54, (LT, LT, JK, LT)), (102, 76, 54, (LT, TH, LT, JK)), (92, 60, 54, (TH, LT, TH, LT)), (54, 36, 54, (TH, TH, LT, TH)), (130, 38, 54, (TH, TH, TH, LT)), (46, 92, 54, (LT, LT, TH, LT))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_ember"], "count": 4, "size": 0.25, "fall": -3, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {FATHOM: "fathom", POCKET: "pocket", SWIM: "swim"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="petrified_" + _s, baked=f"assets/tiles/petrified/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("petrified_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
