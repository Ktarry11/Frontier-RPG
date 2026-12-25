"""
Hand-built: the Open Cage's dungeon and its cave (docs/open_cage_brief.md, 24 Dec 2026).

THE CLUTCH (150x186), level 15-19. It's the one egg in the nest that never hatched, and it's as big as a town hall. The shell's cracked right across, and something's been
living in it. The place is the egg, seen from the side: you come in at the bottom and the crack's across the middle, and there's one way over it.
    The Bottom of the Egg ... south          1 The Weaver, Who Never Finishes
    The Larder .............. west, outside  2 Auntie Magpie
    The Rolling Room ........ east, outside  3 Somebody Else's Egg
    The Yolk ................ the middle     4 What Was Going to Be a Bird
    The Top of the Egg ...... over the crack 5 The Cuckoo, Who's Been Fed        (heroic only: The One That Jumped)
INSIDE THE BELL (120x128), level 14-17. You climb up the rope, and it's a bell, and it's the shape of one. It's been humming the same note since the last time.

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_open_cage_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR and START.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each, grid, ring

CLUTCH, BELL = "The Clutch", "Inside the Bell"
FLOORS = (CLUTCH, BELL)
REGION = {f: "The Open Cage" for f in FLOORS}
SIZE = {CLUTCH: (150, 186), BELL: (120, 128)}
DOOR = {CLUTCH: (75, 185), BELL: (60, 127)}
START = {CLUTCH: (75, 177), BELL: (60, 119)}
OUTSIDE = {CLUTCH: (104, 68), BELL: (152, 68)}
FAST = (75, 2)
DESC = {
    CLUTCH: "It's a nest, and somebody's been building it for eleven years. There are walls to it now, and halls, and it's all been woven out of branches as thick as your leg. It's warm in here. Something very big is asking for its dinner.",
    BELL: "It's one long note, and it's so low that you feel it in your teeth. The rope goes up, and there's something sitting on the end of it.",
}
CS, SK, DW = "caelora/ground/cs_", "sky/ground/", "deadwind/ground/dw_"
_bare = dict(edge=[], bits=[])
_NEST = [("wt_harpy_nest", 4), ("den_eggshell_pile", 3), ("cs_bird_nest", 4)]
PLANS = {}
PLANS[CLUTCH] = dict(
    seed=1911,
    rooms={
        "The Woven Gate": room(lobes((75, 164, 22, 14)), "straw", edge=_NEST), "The Larder": room(lobes((22, 142, 16, 14)), "straw", edge=[("ip_grain_sacks", 3), ("ip_crates_sacks", 3), ("wt_seed_pod", 4)]), "The Rolling Room": room(poly((110, 124), (136, 118), (146, 134), (138, 160), (116, 158), (106, 142)), "plank", edge=[("den_eggshell_pile", 3), ("sf_egg_cluster", 3)]),
        "The Cold Nest": room(lobes((58, 100, 32, 21)), "nest", edge=_NEST), "_cold": room(lobes((58, 102, 18, 11)), "shell", **_bare), "The Ledge": room(poly((100, 62), (130, 48), (146, 58), (142, 82), (116, 92), (98, 82)), "plank", edge=[("cs_bird_nest", 4)]),
        "The High Nest": room(poly((28, 22), (52, 10), (94, 10), (112, 26), (102, 48), (66, 56), (34, 46)), "nest", edge=_NEST), "_warm": room(lobes((70, 32, 22, 13)), "straw", **_bare),
    },
    links=[([(75, 168), (75, 181)], 13, "straw"), ([(62, 160), (42, 152), (30, 146)], 11, "straw"), ([(90, 158), (104, 148), (118, 142)], 11, "plank"), ([(26, 132), (34, 118), (44, 108)], 11, "straw"), ([(116, 128), (102, 112), (82, 104)], 11, "straw"), ([(84, 92), (98, 84), (112, 76)], 11, "plank"), ([(114, 58), (106, 48), (92, 38)], 13, "plank"), ([(75, 16), (75, 2)], 6, "straw")],
    pools=[], more_doors=[FAST],
    floors={"shell": (SK + "sk_white_stone", .74), "straw": (CS + "roost_straw", .8), "plank": (CS + "platform_planks", .8), "nest": (SK + "vy_nest_floor", .86)},
    walls={"wall": (SK + "vy_nest_floor", .34)}, glows=[("shell", (255, 236, 200), 3.0, .12)],
    bosses=[(75, 158, "The Weaver, Who Never Finishes"), (22, 140, "Auntie Magpie"), (126, 138, "Somebody Else's Egg"), (58, 98, "What Was Going to Be a Bird"), (68, 30, "The Cuckoo, Who's Been Fed")],
    heroic_bosses=[(124, 70, "The One That Jumped")], final="The Cuckoo, Who's Been Fed",
    dressing=[*each(6, ("wt_wyvern_nest", 40, 92), ("wt_wyvern_nest", 78, 112)), *each(5, ("sf_egg_cluster", 34, 104), ("st_harpy_nest", 92, 168), ("den_eggshell_pile", 72, 88)), *ring(("ip_grain_sacks", "ip_crates_sacks", "wt_seed_pod"), 4, 70, 32, 26, 16, (20, 160, 200, 240, 300, 340)),
              *each(4, ("den_eggshell_pile", 134, 58), ("den_eggshell_pile", 112, 84), ("gs_lantern_post", 62, 170), ("gs_lantern_post", 88, 170)), *each(3, ("ip_trunk", 14, 136), ("ip_chest_small", 28, 132), ("ip_music_box", 14, 148))],
    bits=[], chests=[(138, 54), (34, 28), (14, 142), (138, 154)],
)
PLANS[BELL] = dict(
    seed=1912,
    rooms={"The Mouth of the Bell": room(poly((6, 122), (114, 122), (104, 104), (96, 92), (24, 92), (16, 104)), "bronze", edge=[("sn_rope_coil", 3), ("gs_lantern_post", 5), ("stv_rope_coil", 3), ("wt_rope_hooks", 4)]),
           "The Waist": room(poly((24, 96), (96, 96), (90, 56), (80, 36), (40, 36), (30, 56)), "bronze", edge=[("wt_rope_hooks", 4), ("gs_lantern_post", 5), ("sn_rope_coil", 3)]),
           "The Crown": room(lobes((60, 30, 26, 18)), "plate", edge=[("sun_silenced_bell", 5), ("spirit_brazier", 4)]), "_rope": room(rect(56, 30, 64, 122), "rope", **_bare), "_r1": room(rect(22, 90, 98, 94), "plate", **_bare), "_r2": room(rect(33, 56, 87, 60), "plate", **_bare),
           "_c1": room(lobes((108, 70, 7, 7)), "plate", **_bare), "_c2": room(lobes((12, 70, 7, 7)), "plate", **_bare)},
    links=[([(88, 72), (108, 70)], 5, "bronze"), ([(32, 72), (12, 70)], 5, "bronze")], pools=[],
    floors={"bronze": (SK + "ae_bronze_floor", .62), "plate": (SK + "ae_engine_plates", .85), "rope": (CS + "rope_net", .9)}, walls={"wall": (SK + "ae_bronze_floor", .28)}, glows=[("plate", (255, 200, 110), 2.4, .12)],
    bosses=[(60, 28, "The Clapper")], final="The Clapper", fixed_spawns=False,
    dressing=[*each(6, ("sk_temple_bell", 24, 112), ("sk_temple_bell", 96, 112), ("sk_ancient_bell", 74, 78)), *each(5, ("sk_ancient_bell", 44, 68), ("stv_ships_bell", 44, 104), ("stv_ships_bell", 76, 104))],
    bits=[], chests=[(108, 68), (12, 68), (10, 118), (110, 118)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
FB, NW, ET, YD, GA = "Fledgling With a Big Mouth", "Nest-Weaver", "Egg-Tipper", "Dribble of Yolk", "Magpie on Commission"
TRASH = {CLUTCH: [(66, 168, 15, (NW, NW, FB, ET)), (86, 160, 15, (FB, ET, NW, FB)), (36, 146, 15, (ET, NW, ET, FB)), (108, 146, 15, (ET, ET, NW, FB)), (18, 150, 16, (GA, GA, GA, ET)), (130, 152, 16, (ET, NW, ET, ET)), (36, 110, 16, (YD, YD, FB, NW)), (80, 104, 16, (YD, FB, YD, ET)), (58, 86, 17, (YD, YD, NW, FB)), (108, 78, 17, (FB, FB, GA, ET)), (134, 74, 17, (FB, GA, FB, NW)), (104, 46, 18, (FB, FB, ET, FB)), (48, 36, 18, (FB, NW, FB, GA))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 6, "size": 0.3, "fall": 5, "wind": 1, "sway": 6, "spin": 0}
for _f, _p in PLANS.items():
    _s = "clutch" if _f == CLUTCH else "bell"
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="open_cage_" + _s, baked=f"assets/tiles/open_cage/baked_{_s}",
              packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .16}, particles=_DUST))
KIT = CaveKit("open_cage_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
