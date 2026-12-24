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
    CLUTCH: "It's warm in here, and the light comes through the walls, all gold. Something very big is asking for its dinner.",
    BELL: "It's one long note, and it's so low that you feel it in your teeth. The rope goes up, and there's something sitting on the end of it.",
}
CS, SK, DW = "caelora/ground/cs_", "sky/ground/", "deadwind/ground/dw_"
_bare = dict(edge=[], bits=[])
_NEST = [("wt_harpy_nest", 4), ("den_eggshell_pile", 3), ("cs_bird_nest", 4)]
PLANS = {}
PLANS[CLUTCH] = dict(
    seed=1911,
    rooms={
        "The Bottom of the Egg": room(poly((52, 178), (98, 178), (122, 152), (130, 118), (128, 96), (112, 86), (98, 96), (84, 85), (66, 96), (52, 86), (38, 96), (22, 90), (20, 118), (28, 152)), "shell", edge=_NEST),
        "The Top of the Egg": room(poly((24, 74), (38, 82), (52, 70), (66, 82), (84, 69), (98, 82), (112, 70), (126, 78), (116, 42), (96, 16), (75, 9), (54, 16), (34, 42)), "shell", edge=_NEST),
        "The Way Over": room(rect(70, 60, 80, 104, 2), "plank", **_bare), "The Larder": room(lobes((14, 156, 12, 13)), "straw", edge=[("ip_grain_sacks", 3), ("ip_crates_sacks", 3), ("wt_seed_pod", 4)]),
        "The Rolling Room": room(lobes((136, 156, 12, 13)), "straw", edge=[("den_eggshell_pile", 3), ("sf_egg_cluster", 3)]), "_yolk": room(lobes((75, 122, 30, 21)), "yolk", **_bare), "_nest": room(lobes((75, 34, 24, 16)), "nest", **_bare),
        "_c1": room(lobes((10, 60, 7, 7)), "straw", **_bare), "_c2": room(lobes((140, 60, 7, 7)), "straw", **_bare),
    },
    links=[([(30, 152), (16, 156)], 8, "straw"), ([(120, 152), (134, 156)], 8, "straw"), ([(34, 58), (12, 60)], 5, "straw"), ([(116, 58), (138, 60)], 5, "straw"), ([(75, 14), (75, 2)], 6, "shell")],
    pools=[(54, 112, 5, 3, 0), (96, 134, 5, 3, 0)], water=(SK + "sk_gold_sap", .8, SK + "sk_gold_sap", 1.0), solid_pools=0.75, more_doors=[FAST],
    floors={"shell": (SK + "sk_white_stone", .92), "yolk": ("worldtree/ground/wt_sap_pool", .62), "straw": (CS + "roost_straw", .8), "plank": (CS + "platform_planks", .85), "nest": (SK + "vy_nest_floor", .95)},
    walls={"wall": (SK + "sk_gold_sandstone", .5)}, glows=[("yolk", (255, 200, 90), 5.0, .26), ("nest", (255, 220, 160), 3.0, .1)],
    bosses=[(75, 156, "The Weaver, Who Never Finishes"), (14, 156, "Auntie Magpie"), (136, 156, "Somebody Else's Egg"), (75, 116, "What Was Going to Be a Bird"), (75, 34, "The Cuckoo, Who's Been Fed")],
    heroic_bosses=[(100, 56, "The One That Jumped")], final="The Cuckoo, Who's Been Fed",
    dressing=[*each(6, ("wt_wyvern_nest", 40, 128), ("wt_wyvern_nest", 110, 112)), *each(5, ("sf_egg_cluster", 34, 106), ("st_harpy_nest", 116, 134), ("den_eggshell_pile", 44, 100), ("den_eggshell_pile", 102, 102)), *ring(("ip_grain_sacks", "ip_crates_sacks", "wt_seed_pod"), 4, 75, 34, 27, 19, (0, 40, 140, 180, 220, 320)),
              *each(4, ("den_eggshell_pile", 60, 62), ("den_eggshell_pile", 92, 60), ("gs_lantern_post", 66, 100), ("gs_lantern_post", 84, 100), ("cs_bird_nest", 46, 160), ("cs_bird_nest", 104, 162)), *each(3, ("ip_trunk", 8, 150), ("ip_chest_small", 18, 148), ("ip_music_box", 8, 162))],
    bits=[], chests=[(8, 60), (142, 60), (4, 158), (146, 160)],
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
TRASH = {CLUTCH: [(62, 168, 15, (NW, NW, FB, ET)), (92, 166, 15, (FB, ET, NW, FB)), (42, 146, 15, (ET, NW, ET, FB)), (108, 146, 15, (ET, ET, NW, FB)), (26, 154, 16, (GA, GA, GA, ET)), (124, 154, 16, (ET, NW, ET, ET)), (36, 116, 16, (YD, YD, FB, NW)),
                  (114, 122, 16, (YD, FB, YD, ET)), (75, 98, 17, (YD, YD, NW, FB)), (75, 66, 17, (FB, FB, GA, ET)), (46, 56, 17, (FB, GA, FB, NW)), (104, 40, 18, (FB, FB, ET, FB)), (48, 32, 18, (FB, NW, FB, GA))]}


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
