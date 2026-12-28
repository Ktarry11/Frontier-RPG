"""
Hand-built: Myrvann's dungeon and its two caves (docs/myrvann_brief.md, 27 Dec 2026).

THE SUNK MUSTER (208x216), level 60 ....... they came to fetch somebody back, three hundred years ago, the whole hall of them, and they took the wrong turning
    The Doormat  1 the signpost   The Larder  2 the butter   The Long Benches  3 the roll-call   The Armory  4 the nail   The High Table  5 the Recruiter
    The Low Window (heroic only): the Wrong Pool, from underneath
WHERE IT GROWS BACK (128x112), level 60 ... they take it away on a cart, and in the morning it's all there again
THE HOLLOW BANK (132x108), level 60 ....... it's under the willows, and it goes a good deal farther than you'd think

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_myrvann_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, poly, rect, room
from tools.deep_layouts import relay

MUSTER, GROWS, BANK = "The Sunk Muster", "Where It Grows Back", "The Hollow Bank"
FLOORS = (MUSTER, GROWS, BANK)
ABOVE = "Myrvann"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {MUSTER: (208, 216), GROWS: (128, 112), BANK: (132, 108)}
DOOR = {MUSTER: (104, 215), GROWS: (24, 111), BANK: (66, 107)}
START = {MUSTER: (104, 207), GROWS: (24, 103), BANK: (66, 99)}
OUTSIDE = {MUSTER: (218, 46), GROWS: (244, 116), BANK: (26, 218)}
DESC = {
    MUSTER: "You go down through the roof. It was a hall, with two hundred men in it, on their way to fetch somebody back, and they'd asked the way. It's all still here. There's a loaf on the table. There's a hat on the peg. Nothing goes bad in Myrvann, it only goes brown, so it's all the one color, like a drawing that's been left in the sun. They're sitting up straight. One of them turns his head.",
    GROWS: "It's red. The walls are red, and the drips are red, and there's a crust on the floor, and it crunches. You can taste it. They scraped it back to the rock on Monday. If you stand still, and you hold your breath, then you can hear it coming in. It's a very small sort of a creak.",
    BANK: "There's a hole in under the roots, and you've got to do it on your stomach. Then it opens out. It's a tunnel, and it's been worn as smooth as a pipe by something going up and down it for longer than there's been a town. There's a scale on the floor. You could use it for a tray.",
}
TH, FE = "thunvald/th_", "feralas/ground/fe_"
_HALL = [("sc_shield_bench", 4), ("dh_barrels", 4), ("th_shield_rack", 6)]
_WET = [("fe_reeds", 4), ("ps_reed_clump", 3), ("fe_nurse_log", 4)]
_IRON = [("cs_salvaged_blocks", 5), ("sc_crates_small", 4), ("cs_salvaged_blocks", 4)]


def _disc(cx, cy, r, hole=0.0, flat=.84):
    def f(x, y):
        d = np.sqrt((x - cx) ** 2 + ((y - cy) / flat) ** 2)
        return np.minimum(r - d, d - hole) if hole else r - d
    return f


def _benches(x0, x1, y0, n, gap, wide=.8):
    def f(x, y):
        v = y - y0
        k = np.abs(np.mod(v + gap * .5, gap) - gap * .5)
        return np.minimum(wide - k, np.minimum(np.minimum(x - x0, x1 - x), np.minimum(v + wide, (n - 1) * gap + wide - v)))
    return f


def _slab(x0, y0, x1, y1):
    return lambda x, y: np.minimum(np.minimum(x - x0, x1 - x), np.minimum(y - y0, y1 - y))


def _wiggle(cx, y0, y1, half, amp=6.0, wide=1.0, k=.16):
    """Where the eel's been."""
    return lambda x, y: np.minimum(wide - np.abs(y - (y0 + y1) / 2 - amp * np.sin((x - cx) * k)) * .8, half - np.abs(x - cx))


PLANS = {}
PLANS[MUSTER] = dict(
    seed=13351,
    rooms={"The Doormat": room(rect(82, 184, 126, 208, 4), "plank", edge=_HALL), "The Larder": room(lobes((38, 152, 24, 20)), "stone", edge=[("dh_barrels", 5), ("sc_barrel_rack", 4), ("sc_crates_small", 4)]), "The Long Benches": room(rect(144, 122, 194, 174, 5), "plank", edge=_HALL), "The Middle of the Hall": room(rect(78, 96, 130, 150, 5), "plank", edge=_HALL), "The Armory": room(poly((14, 70), (50, 66), (62, 82), (56, 104), (20, 106), (8, 90)), "stone", edge=_IRON), "The Low Window": room(lobes((174, 76, 21, 18)), "mud", edge=_WET), "The High Table": room(poly((64, 24), (144, 24), (150, 40), (140, 62), (68, 62), (58, 42)), "plank", edge=_HALL)},
    links=[([(104, 204), (104, 215)], 13, "plank"), ([(88, 188), (54, 166)], 11, "stone"), ([(120, 188), (150, 166)], 11, "plank"), ([(104, 188), (104, 146)], 11, "plank"), ([(56, 142), (82, 128)], 11, "stone"), ([(148, 140), (126, 128)], 11, "plank"), ([(82, 108), (54, 94)], 11, "stone"), ([(126, 106), (160, 86)], 11, "mud"), ([(104, 100), (104, 58)], 14, "plank"), ([(44, 70), (68, 52)], 10, "stone")],
    pools=[(26, 146, 7, 5, 0), (186, 72, 7, 6, 0), (86, 196, 5, 3, 0)], water=(FE + "river_mud", .70, FE + "river_deep", .50),
    floors={"plank": (TH + "tarred_planks", 1.24), "stone": (TH + "block_wall", .74), "mud": (FE + "river_mud", .92), "bench": (TH + "log_wall", 1.05), "table": (TH + "tarred_planks", 1.85), "silt": (FE + "river_mud", .80), "rug": (FE + "leaf_litter", .90), "fire": (TH + "ember_ash", 1.0), "rust": (TH + "bog_iron", .95), "sky": (TH + "open_sky", 1.10), "lip": (FE + "mist_moss", .92)}, walls={"wall": (FE + "loam_roots", .44)},
    floor_shapes={"b1": ("bench", _benches(150, 188, 130, 6, 7.4)), "b2": ("bench", _benches(82, 97, 104, 6, 7.6)), "b3": ("bench", _benches(111, 126, 104, 6, 7.6)), "fire": ("fire", _slab(100.4, 104, 107.6, 142)), "mat": ("rug", _slab(92, 194, 116, 204)), "high": ("table", _slab(74, 40, 134, 46)), "carpet": ("rug", _slab(99, 48, 109, 62)),
                  **heaps("silt", [("silt", 128, 60, 9), ("silt", 74, 56, 8), ("silt", 148, 168, 8), ("silt", 120, 146, 7), ("silt", 84, 100, 7), ("silt", 50, 164, 7)], 51), **contours("rust", [(34, 86, 16, 13)], [("rust", 1.0), ("stone", .80), ("rust", .55), ("stone", .36)], .08, 6), "win": ("sky", _disc(172, 78, 7.4)), "winl": ("lip", _disc(172, 78, 9.4, 7.4))},
    glows=[("plank", (255, 210, 140), 4.0, .04)],
    bosses=[(104, 192, "The Signpost That Got In First"), (40, 154, "The Butter That Nobody Came Back For"), (168, 150, "Sergeant Hauk, Still Calling the Roll"), (36, 88, "The Nail That Kept On Growing"), (104, 50, "The Recruiter, Very Well Preserved"), (172, 86, "The Wrong Pool, From Underneath")], final="The Recruiter, Very Well Preserved",
    dressing=[("sc_long_table", 90, 54, 6, "core"), ("sc_long_table", 120, 54, 6, "core"), ("sc_royal_bench", 104, 34, 8, "core"), ("sc_brazier", 76, 34, 6, "core"), ("sc_brazier", 132, 34, 6, "core"), ("th_war_banner", 86, 30, 8, "core"), ("th_war_banner", 122, 30, 8, "core"), ("sc_street_lamp", 98, 150, 6, "core"), ("sc_street_lamp", 110, 150, 6, "core"), ("th_shield_rack", 20, 78, 6, "core"), ("sc_armory", 36, 76, 9, "core"), ("sc_barrel_rack", 52, 144, 5, "core"), ("fe_dead_snag", 188, 86, 9, "core")], bits=[], chests=[(20, 162), (190, 168), (14, 98)],
)
PLANS[GROWS] = dict(
    seed=13352,
    rooms={"Monday's": room(poly((10, 72), (40, 70), (48, 82), (40, 98), (12, 100)), "red", edge=_IRON), "Tuesday's": room(lobes((62, 54, 17, 14)), "red", edge=_IRON), "Wednesday's": room(lobes((104, 80, 15, 13)), "red", edge=_IRON), "What Hasn't Been Scraped": room(lobes((98, 30, 23, 17)), "crust", edge=_IRON)},
    links=[([(24, 98), (24, 111)], 12, "red"), ([(36, 76), (52, 62)], 11, "red"), ([(72, 62), (94, 76)], 11, "red"), ([(74, 48), (86, 38)], 11, "crust"), ([(104, 70), (102, 44)], 11, "crust")],
    pools=[(108, 78, 6, 4, 0)], water=(TH + "bog_iron", .72, FE + "river_mud", .7), floors={"red": (TH + "red_clay", .74), "crust": (TH + "bog_iron", 1.0), "vein": (TH + "iron_plates", .95), "band": (TH + "bog_iron", .74)}, walls={"wall": (TH + "red_clay", .40)},
    floor_shapes={**contours("grow", [(98, 30, 18, 12)], [("band", 1.0), ("crust", .84), ("band", .62), ("crust", .46), ("vein", .26)], .10, 4), **contours("g2", [(62, 54, 12, 9)], [("band", 1.0), ("red", .72), ("band", .44), ("red", .28)], .10, 8), **contours("g3", [(26, 84, 11, 9)], [("band", 1.0), ("red", .72)], .12, 9)},
    glows=[("crust", (255, 140, 70), 4.0, .10)], bosses=[(98, 34, "What Comes Back by Morning")], final="What Comes Back by Morning", fixed_spawns=False, dressing=[("sn_scaffold", 16, 82, 8, "core"), ("th_giant_cart", 38, 90, 6, "core")], bits=[], chests=[(114, 86), (70, 60)],
)
PLANS[BANK] = dict(
    seed=13353,
    rooms={"Under the Roots": room(lobes((66, 88, 16, 11)), "mud", edge=_WET), "The Long Bend": room(lobes((26, 58, 16, 14), (40, 66, 10, 8)), "mud", edge=_WET), "The Other Bend": room(lobes((106, 60, 15, 14)), "mud", edge=_WET), "Where It Turns Over": room(lobes((66, 30, 31, 19)), "clay", edge=_WET)},
    links=[([(66, 94), (66, 107)], 12, "mud"), ([(56, 84), (40, 70)], 11, "mud"), ([(76, 84), (98, 70)], 11, "mud"), ([(32, 48), (44, 38)], 11, "clay"), ([(100, 50), (88, 40)], 11, "clay")],
    pools=[(66, 24, 11, 5, 0), (22, 56, 6, 4, 0)], water=(FE + "reed_water", .84, FE + "river_deep", .6), floors={"mud": (FE + "river_mud", .96), "clay": (FE + "loam_roots", .84), "slick": (FE + "river_mud", 1.24), "moss": (FE + "mist_moss", .90)}, walls={"wall": (FE + "loam_roots", .48)},
    floor_shapes={"trail": ("slick", _wiggle(66, 34, 34, 27, 5.5, 1.5, .20)), "trail2": ("slick", _wiggle(66, 88, 88, 14, 2.4, 1.2, .3)), **contours("bed", [(66, 32, 20, 11)], [("moss", 1.0), ("clay", .78)], .12, 6)},
    glows=[("clay", (170, 210, 190), 4.0, .06)], bosses=[(66, 38, "The Eel Who Knows Where Everybody Went")], final="The Eel Who Knows Where Everybody Went", fixed_spawns=False, dressing=[("fe_nurse_log", 78, 92, 4, "core"), ("stv_rowboat", 28, 66, 4, "core")], bits=[], chests=[(114, 66), (18, 66)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
BS, BD, SI, ME = "Brown Soldier", "Brown Drummer", "Silt That Got Up", "Muster Eel"
TRASH = {MUSTER: [(94, 200, (BS, BS, SI)), (116, 198, (BS, SI, BS)), (70, 178, (ME, ME, SI)), (138, 178, (BS, BD, BS)), (28, 160, (SI, SI, ME)), (50, 144, (ME, SI, ME)), (156, 164, (BS, BS, BD)), (182, 142, (BS, BD, BS, BS)), (156, 130, (BS, BS, BS)), (104, 168, (BS, BD, BS)), (70, 136, (SI, ME, SI)), (90, 126, (BS, BD, BS)), (118, 116, (BS, BS, BD, BS)), (66, 100, (SI, BS, SI)),
                  (22, 88, (BS, BS, SI)), (48, 78, (BS, SI, BS)), (144, 96, (ME, SI, ME)), (166, 68, (ME, ME, ME, SI)), (104, 80, (BD, BS, BS, BD)), (58, 60, (SI, BS, SI)), (80, 42, (BS, BD, BS)), (128, 42, (BS, BD, BS))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {MUSTER: dict(shade={"layer": "shade_cave_vignette", "strength": .18}, weather=[{"layer": "atm_golden_motes", "strength": .14, "floor": .06, "tile": 15, "speed": (1, -1)}]), GROWS: dict(shade={"layer": "shade_cave_vignette", "strength": .16}), BANK: dict(shade={"layer": "shade_cave_vignette", "strength": .20})}
_SLUG = {MUSTER: "muster", GROWS: "growsback", BANK: "hollowbank"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="myrvann_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("myrvann_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
