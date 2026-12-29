"""
Hand-built: Skarhavn's dungeon and its two caves (docs/skarhavn_brief.md, 27 Dec 2026).

THE UPTURNED KEEL (244x150), level 60 .... one ship, from the stern to the prow, hanging by her keel under the shelf. The planks that you're walking on are the underside of her deck, and there's sky through the hatches
    The Steering Hold  1 Skarde Hook-Hand    The Rowing Deck  2 The Hand on the Rope  3 The Bench That Kept Rowing    The Mast-Step  4 The Eel    The Prow  5 Hraudung    The Bare Sea Bed (heroic only)  The Ebb
THE SALTING CELLAR (116x112), level 60 ... six rooms cut out of the salt, all of them the same, and that's the trouble with it
THE BELL POOL (112x104), level 60 ........ one round pool, with a bell in it as big as a house

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_skarhavn_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, poly, rect, room
from tools.deep_layouts import relay

KEEL, CELLAR, BELL = "The Upturned Keel", "The Salting Cellar", "The Bell Pool"
FLOORS = (KEEL, CELLAR, BELL)
ABOVE = "Skarhavn"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {KEEL: (244, 150), CELLAR: (116, 112), BELL: (112, 104)}
DOOR = {KEEL: (36, 149), CELLAR: (58, 111), BELL: (56, 103)}
START = {KEEL: (36, 141), CELLAR: (58, 103), BELL: (56, 95)}
OUTSIDE = {KEEL: (232, 112), CELLAR: (24, 156), BELL: (170, 26)}
DESC = {
    KEEL: "It takes you a moment. There's a row of benches, and they're over your head. There's an anchor, and it's fallen up. The planks under your feet have got a hatch in them, and it's open, and you look down through it, and there's a bird. It's a long way below you. Somewhere farther along in the dark there are a great many people breathing in, all together, and then breathing out.",
    CELLAR: "It's white. The floor's white, and the walls are, and so's the light. There's a room with barrels in it. There's a door in the far side of it, and you go through, and there's a room with barrels in it. Somebody's humming, and it might be in the next one.",
    BELL: "There's a round black pool, and it isn't quite still. There are rings going out across it from the middle, one after another, very slowly. You kneel down, and you see it. It's green, and it's as big as a house, and there's something sleek and silver going round and round it with its feet tucked in.",
}
TH = "thunvald/th_"
_bare = dict(edge=[], bits=[])
_STORES = [("stv_barrel_stack", 5), ("vot_crate_stack", 5), ("th_tarred_logs", 5)]
_BENCH = [("th_shield_rack", 6), ("stv_barrel_stack", 5), ("th_tarred_logs", 5)]
_SALT = [("si_salt_stack", 5), ("dh_barrels", 4), ("th_barrel_and_mug", 6)]
_REEF = [("ashx_ice_stalagmites", 5), ("th_runestone", 7), ("ps_ice_boulder_frozen", 5)]


def _ribs(x0, x1, step, y0, y1, bend):
    """Her ribs, one after another, bowed the way that they'd bow if you were looking up at them."""
    mid = (x0 + x1) / 2

    def f(x, y):
        v = (y - (y0 + y1) / 2) / ((y1 - y0) / 2)
        u = x + bend * (v * v - .5) * np.sign(mid - x) * np.clip(np.abs(mid - x) / 20, 0, 1)
        d = np.abs(((u - x0) % step) - step / 2)
        return np.where((x > x0) & (x < x1), .95 - d, -1.0)
    return f


PLANS = {}
PLANS[KEEL] = dict(
    seed=6101,
    rooms={"_under hatch a": room(rect(84, 66, 104, 82, 3), "sky", **_bare), "_under hatch b": room(rect(114, 66, 134, 82, 3), "sky", **_bare), "The Steering Hold": room(poly((14, 74), (24, 56), (48, 46), (62, 46), (62, 102), (48, 102), (24, 92)), "deck", edge=_STORES), "The Rowing Deck": room(rect(72, 40, 146, 108, 4), "deck", edge=_BENCH),
           "_ua": room(rect(84, 66, 104, 82, 3), "sky", **_bare), "_ub": room(rect(114, 66, 134, 82, 3), "sky", **_bare), "The Mast-Step": room(lobes((170, 74, 16, 24)), "bilge", edge=[("ab_ship_ribs", 7), ("stv_barrel_stack", 5)]), "_ms": room(lobes((170, 74, 7, 7)), "sky", **_bare),
           "The Prow": room(poly((194, 46), (210, 50), (226, 62), (236, 74), (226, 86), (210, 98), (194, 102)), "frost", edge=[("th_shield_rack", 6), ("ashx_ice_stalagmites", 5), ("th_war_banner", 7)]), "The Bare Sea Bed": room(lobes((108, 19, 26, 10)), "pebble", edge=[("shipwreck_fragment", 5), ("th_great_anchor", 9)])},
    links=[([(36, 132), (36, 148)], 13, "deck"), ([(36, 96), (36, 136)], 13, "deck"), ([(58, 58), (76, 56)], 12, "deck"), ([(58, 90), (76, 92)], 12, "deck"), ([(142, 56), (162, 62)], 12, "bilge"), ([(142, 92), (162, 86)], 12, "bilge"), ([(182, 74), (200, 74)], 13, "frost"), ([(108, 46), (108, 24)], 10, "pebble")],
    pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7), solid_floors=("sky",),
    floors={"deck": (TH + "tarred_planks", 1.02), "bilge": (TH + "tarred_planks", .66), "frost": (TH + "tarred_planks", 1.16), "pebble": (TH + "pebble_beach", .96), "sky": (TH + "open_sky", 1.12), "rib": (TH + "log_wall", 1.0), "ice": (TH + "glacier_ice", .8), "foam": (TH + "foam_sand", .96), "rime": (TH + "frost_soil", 1.05)}, walls={"wall": (TH + "log_wall", .62)},
    floor_shapes={"ribs_a": ("rib", _ribs(16, 62, 12, 40, 108, 5)), "ribs_b": ("rib", _ribs(72, 146, 12, 40, 108, 6)), "ribs_c": ("rib", _ribs(156, 236, 11, 40, 108, 6)),
                  **contours("bilge", [(166, 66, 9, 9), (173, 84, 10, 9)], [("rime", 1.5), ("bilge", 1.36), ("ice", 1.22), ("bilge", .80), ("rime", .72)], .12, 5), **contours("rime", [(214, 74, 17, 19)], [("rime", 1.06), ("frost", .98), ("ice", .86), ("rime", .60), ("ice", .52)], .08, 3, jag=.20), **contours("low", [(98, 19, 14, 8), (120, 20, 13, 7)], [("foam", 1.20), ("pebble", 1.04), ("foam", .72), ("pebble", .60)], .12, 4)},
    glows=[("sky", (150, 200, 255), 7.0, .26), ("frost", (150, 200, 255), 4.0, .10)],
    bosses=[(40, 74, "Skarde Hook-Hand"), (94, 53, "The Hand on the Rope"), (124, 95, "The Bench That Kept Rowing"), (170, 92, "The Eel in the Mast-Step"), (216, 74, "Hraudung, Who Wouldn't Turn Back"), (108, 18, "The Ebb")], final="Hraudung, Who Wouldn't Turn Back",
    dressing=[("th_fish_rack", 26, 66, 7, "core"), ("th_flensing_rack", 28, 86, 7, "core"), ("stv_ships_bell", 84, 48, 6, "core"), ("th_chain_bollard", 140, 74, 6, "core"), ("th_crystal_torch", 76, 74, 6, "core"), ("th_crystal_torch", 109, 60, 6, "core"), ("th_crystal_torch", 109, 90, 6, "core"), ("th_crystal_torch", 200, 60, 6, "core"), ("th_crystal_torch", 200, 90, 6, "core"),
              ("cs_pergola_bench", 84, 98, 5, "core"), ("cs_pergola_bench", 98, 100, 5, "core"), ("cs_pergola_bench", 112, 100, 5, "core"), ("cs_pergola_bench", 100, 48, 5, "core"), ("cs_pergola_bench", 116, 48, 5, "core"), ("cs_pergola_bench", 130, 50, 5, "core")], bits=[], chests=[(20, 74), (138, 46), (184, 60)],
)
_CELLS = {(c, r): (12 + c * 34, 10 + r * 32) for c in range(3) for r in range(3) if (c, r) not in ((0, 2), (2, 2))}
PLANS[CELLAR] = dict(
    seed=6102,
    rooms={**{("The Last Barrel" if k == (1, 0) else "The First Room" if k == (1, 2) else f"_cell{k[0]}{k[1]}"): room(rect(x, y, x + 24, y + 22, 3), "salt", edge=_SALT) for k, (x, y) in _CELLS.items()}},
    links=[([(58, 88), (58, 110)], 10, "salt"), ([(58, 78), (58, 62)], 8, "salt"), ([(46, 53), (30, 53)], 8, "salt"), ([(70, 53), (86, 53)], 8, "salt"), ([(24, 46), (24, 30)], 8, "salt"), ([(92, 46), (92, 30)], 8, "salt"), ([(34, 21), (48, 21)], 8, "salt"), ([(82, 21), (68, 21)], 8, "salt")],
    pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7), floors={"salt": (TH + "packed_snow", .92), "brine": (TH + "marble_sand", .98), "blue": (TH + "glacier_ice", 1.0)}, walls={"wall": (TH + "packed_snow", .56)},
    floor_shapes={k: v for (c, r), (x, y) in _CELLS.items() for k, v in contours(f"cell{c}{r}", [(x + 12, y + 11, 8, 6.5)], [("brine", 1.12), ("salt", 1.0), ("brine", .55)] + ([("blue", .30)] if (c, r) == (1, 0) else []), .05, c + r * 3).items()},
    glows=[("salt", (220, 236, 255), 5.0, .10)], bosses=[(58, 20, "The Cook Who Went for a Barrel")], final="The Cook Who Went for a Barrel", fixed_spawns=False, dressing=[("th_crystal_torch", 50, 78, 6, "core"), ("th_crystal_torch", 66, 14, 6, "core"), ("th_fire_pit", 66, 26, 5, "core")], bits=[], chests=[(18, 58), (100, 16)],
)
PLANS[BELL] = dict(
    seed=6103,
    rooms={"The Way Down": room(poly((44, 80), (68, 80), (74, 90), (66, 99), (46, 99), (38, 90)), "moss", edge=_REEF), "The Water's Edge": room(lobes((56, 42, 47, 34)), "moss", edge=_REEF), "_shingle": room(lobes((56, 42, 34, 23)), "pebble", **_bare), "The Holt": room(lobes((94, 78, 13, 10)), "pine", edge=[("th_root_tree", 9), ("th_orchid_boulder", 5)])},
    links=[([(56, 94), (56, 102)], 11, "moss"), ([(56, 84), (56, 68)], 12, "moss"), ([(82, 62), (92, 74)], 9, "pine")],
    pools=[(56, 42, 21, 13, 0)], water=(TH + "river_stones", .62, "feralas/ground/fe_sea_mid", .60), solid_pools=.8,
    floors={"moss": (TH + "root_moss", .82), "pebble": (TH + "pebble_beach", 1.0), "pine": (TH + "pine_needles", .82), "wet": (TH + "pebble_beach", .72), "veined": (TH + "veined_stone", .9)}, walls={"wall": (TH + "basalt", .70)},
    floor_shapes={**contours("rings", [(56, 42, 26, 17)], [("veined", 1.52), ("moss", 1.42), ("pebble", 1.24), ("wet", 1.14), ("pebble", 1.06), ("wet", .98)], .03, 2)},
    glows=[("pool", (120, 210, 230), 7.0, .30)], bosses=[(94, 77, "Mother of the Holt")], final="Mother of the Holt", fixed_spawns=False, dressing=[("sk_ancient_bell", 56, 48, 14, "wall"), ("th_crystal_torch", 44, 74, 6, "core"), ("th_crystal_torch", 68, 74, 6, "core")], bits=[], chests=[(14, 42), (92, 26)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
HK, GT, OA, LO, BI, WI = "Hookman of Skarde's", "Gutter of Skarde's", "Oarsman of the Keel", "Lookout of the Keel", "What Lives in the Bilge", "Keel-Wight"
TRASH = {KEEL: [(36, 124, (HK, GT, HK)), (36, 106, (HK, HK, GT, GT)), (24, 78, (GT, HK, GT)), (54, 60, (HK, GT, HK, HK)), (54, 90, (OA, LO, OA)), (80, 52, (OA, OA, LO, OA)), (80, 98, (OA, LO, OA, OA)), (109, 74, (LO, WI, LO)), (128, 54, (OA, OA, WI, LO)), (142, 66, (WI, OA, WI, OA)), (98, 96, (OA, OA, OA, LO)),
                (158, 60, (BI, BI, WI)), (182, 64, (BI, WI, BI, BI)), (158, 88, (BI, BI, BI)), (190, 78, (WI, OA, WI, OA)), (204, 58, (OA, LO, WI, OA)), (204, 90, (WI, WI, OA, LO)), (92, 20, (WI, BI, WI, BI))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {KEEL: dict(shade={"layer": "shade_cave_vignette", "strength": .20}, weather=[{"layer": "wx_sea_spray", "strength": .10, "floor": .04, "tile": 16, "speed": (3, 1)}]), CELLAR: dict(shade={"layer": "shade_cave_vignette", "strength": .06}, weather=[{"layer": "wx_snow_light", "strength": .16, "floor": .06, "tile": 14, "speed": (1, 2)}]),
        BELL: dict(shade={"layer": "shade_cave_vignette", "strength": .14}, weather=[{"layer": "uw_caustics_a", "strength": .16, "floor": .06, "tile": 14, "speed": (1, 1)}])}
_SLUG = {KEEL: "keel", CELLAR: "cellar", BELL: "bell"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="skarhavn_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("skarhavn_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
