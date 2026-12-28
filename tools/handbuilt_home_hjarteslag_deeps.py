"""
Hand-built: Hjarteslag's dungeon and its two caves (docs/hjarteslag_brief.md, 28 Dec 2026).

THE DRUMHOLD (216x216), level 60 .......... it's round, it's all storm, and there's somebody counting
    The Muster of the Storm  1 Voltgrim   The Twin Anvils  2 the Twin Strokes   The Cage  3 the tempest   The Red Chapel  4 Isgerd   The Drumskin  5 Toralf
    The Pause (heroic only): what's in between
BEHIND THE GILLS (124x120), level 60 ...... it goes in and out
THE FIRST HOOK (120x116), level 60 ........ eight hundred years ago, and it's still in

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_hjarteslag_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, poly, rect, room
from tools.deep_layouts import relay

DRUM, GILLS, HOOK = "The Drumhold", "Behind the Gills", "The First Hook"
FLOORS = (DRUM, GILLS, HOOK)
ABOVE = "Hjarteslag"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {DRUM: (216, 216), GILLS: (124, 120), HOOK: (120, 116)}
DOOR = {DRUM: (108, 215), GILLS: (62, 119), HOOK: (60, 115)}
START = {DRUM: (108, 207), GILLS: (62, 111), HOOK: (60, 107)}
OUTSIDE = {DRUM: (272, 28), GILLS: (124, 60), HOOK: (232, 157)}
DESC = {
    DRUM: "All of the hair on your arms has stood up. It's a round stone hall, and there are storms in it. They've got them in cages, up both sides, and they're throwing themselves at the bars. There's a line of giants in gray robes, sitting with their eyes shut, and they're counting. They do it out loud, all together, very low. They've got to six hundred and nine. Nobody looks up at you. If one of them loses the count, then they've all got to start again.",
    GILLS: "It's warm, and it's wet, and there's a wind in here. It comes in past you, and it smells of rain, and it waits, and then it goes back out. The walls are pale, and they're in long soft folds, like curtains, as high as a church. There's a light coming through them. You put your hand on one to steady yourself. It moves over a bit, to make room.",
    HOOK: "It's a hole, and it's very old, and it goes straight down. It's healed up round the edges as smooth as a bowl. There's a chain hanging down the middle, with rust on it as thick as bark, and every link's got a thumbprint in it. It's dark. There's something red a long way below you. The chain's swinging, a little, and there's nothing down here to push it.",
}
TH = "thunvald/th_"
RED = "thunvald/th_lava_crust"
CORAL = "sea/ground/ab_glow_coral_rock"
_STORM = [("cs_storm_rod", 7), ("vy_lightning_battery", 6), ("th_chain_bollard", 4), ("uf_storm_cage", 6)]
_CHAP = [("th_flensing_rack", 5), ("th_red_jars", 4), ("sc_brazier", 4)]
_SOFT = [("ab_glow_anemones", 4), ("dc_pillar_coral", 5), ("glow_coral_cluster", 4), ("sea_table_coral", 4)]
_RUST = [("na_chain_heap", 3), ("th_chain_link", 5), ("th_basalt", 4)]


def _oval(cx, cy, a, b, hole=0.0):
    """A link, lying down: hole is how thick its iron is."""
    def f(x, y):
        d = np.sqrt(((x - cx) / a) ** 2 + ((y - cy) / b) ** 2)
        k = (1 - d) * min(a, b)
        return np.minimum(k, hole - k) if hole else k
    return f


def _slab(x0, y0, x1, y1):
    return lambda x, y: np.minimum(np.minimum(x - x0, x1 - x), np.minimum(y - y0, y1 - y))


def _rails(x0, x1, y0, y1, xs, half=.45):
    return lambda x, y: np.minimum(half - np.min([np.abs(x - k) for k in xs], axis=0), np.minimum(np.minimum(x - x0, x1 - x), np.minimum(y - y0, y1 - y)))


def _many(*fs):
    return lambda x, y: np.max([f(x, y) for f in fs], axis=0)


def _spokes(cx, cy, r0, r1, n, w=.6, turn=0.0):
    """Lightning, going out from the middle."""
    def f(x, y):
        a = np.arctan2(y - cy, x - cx) + turn + .10 * np.sin(np.hypot(x - cx, y - cy) * .9)
        r = np.hypot(x - cx, (y - cy) * 1.32)
        return np.minimum(w - np.abs(np.sin(a * n / 2)) * r * 2 / n, np.minimum(r - r0, r1 - r))
    return f


PLANS = {}
PLANS[DRUM] = dict(
    seed=18351,
    rooms={"The Muster of the Storm": room(lobes((108, 190, 27, 17)), "slab", edge=_STORM), "The Twin Anvils": room(poly((16, 132), (52, 128), (66, 146), (58, 172), (24, 174), (12, 154)), "iron", edge=_STORM), "The Cage": room(poly((164, 128), (200, 132), (204, 154), (192, 174), (158, 172), (150, 146)), "iron", edge=_STORM), "The Long Count": room(lobes((108, 132, 27, 20)), "slab", edge=_STORM), "The Red Chapel": room(rect(12, 62, 62, 104, 5), "iron", edge=_CHAP), "The Drumskin": room(lobes((110, 56, 39, 30)), "skin", edge=_STORM), "The Pause": room(lobes((186, 78, 21, 19)), "void", edge=_STORM)},
    links=[([(108, 200), (108, 215)], 14, "slab"), ([(90, 184), (56, 164)], 11, "iron"), ([(126, 184), (160, 164)], 11, "iron"), ([(108, 180), (108, 148)], 13, "slab"), ([(60, 146), (86, 136)], 11, "iron"), ([(156, 146), (130, 136)], 11, "iron"), ([(38, 136), (38, 98)], 11, "iron"), ([(56, 78), (78, 66)], 11, "iron"), ([(108, 118), (108, 78)], 14, "slab"), ([(142, 66), (170, 74)], 11, "void")],
    pools=[(108, 132, 7, 4.6, 0), (180, 150, 8, 5.4, 0)], water=(TH + "glacier_ice", 1.3, TH + "glacier_ice", 1.7), solid_pools=True,
    floors={"slab": (TH + "studded_slabs", .86), "iron": (TH + "iron_plates", .94), "skin": (TH + "marble_sand", .96), "void": (TH + "open_sky", .42), "bolt": (TH + "glacier_ice", 1.62), "ring": (TH + "iron_plates", 1.50), "pale": (TH + "studded_slabs", 1.40), "red": (RED, 1.10), "lace": (TH + "iron_plates", .60), "dim": (TH + "open_sky", .95)}, walls={"wall": (TH + "basalt", .52)},
    floor_shapes={"m1": ("pale", _many(_oval(108, 190, 20, 12.4, 1.2), _oval(108, 190, 9, 5.6, 1.2))), "m2": ("bolt", _spokes(108, 190, 6, 16, 12)), "an": ("ring", _many(_oval(28, 152, 9, 6.6, 1.4), _oval(48, 152, 9, 6.6, 1.4))), "an2": ("bolt", _slab(30, 151.4, 46, 152.6)), "cage": ("ring", _many(_oval(180, 150, 14, 10, 1.4), *[_slab(180 + 13 * k - .5, 139, 180 + 13 * k + .5, 161) for k in (-1, 1)])), "count": ("pale", _many(*[_oval(108, 132, 22 - 4.4 * k, 15.6 - 3.1 * k, .9) for k in range(3)])),
                  "aisle": ("red", _many(_slab(20, 81.4, 52, 82.6), _slab(20, 74, 52, 74.8), _slab(20, 89.2, 52, 90))), "skin1": ("lace", _oval(110, 56, 37, 28, 2.0)), "skin2": ("ring", _many(_oval(110, 56, 27, 20.4, 1.2), _oval(110, 56, 14, 10.6, 1.2))), "skin3": ("bolt", _spokes(110, 56, 4, 25, 14, .8, .2)), **contours("pz", [(186, 78, 17, 14)], [("dim", 1.0), ("void", .90), ("dim", .60), ("void", .50), ("dim", .24)], .10, 9)},
    glows=[("slab", (110, 180, 255), 4.0, .08), ("iron", (110, 180, 255), 4.0, .06), ("skin", (150, 210, 255), 5.0, .12), ("void", (120, 110, 255), 4.0, .10)],
    bosses=[(108, 186, "Voltgrim, Warden of the Coils"), (38, 144, "The Twin Strokes"), (180, 140, "The Tempest in Irons"), (36, 80, "Isgerd Red-Hand"), (110, 52, "Toralf, Master of the Drum"), (186, 76, "The Silence Between Beats")], final="Toralf, Master of the Drum",
    dressing=[("th_gong", 110, 34, 11, "core"), ("cs_storm_rod", 82, 40, 9, "core"), ("cs_storm_rod", 138, 40, 9, "core"), ("sk_engine_pylon", 88, 196, 9, "core"), ("sk_engine_pylon", 128, 196, 9, "core"), ("uf_storm_cage", 162, 136, 8, "core"), ("uf_storm_cage", 198, 146, 8, "core"), ("uf_chained_stormstone", 20, 146, 7, "core"), ("uf_chained_stormstone", 56, 162, 7, "core"), ("vy_lightning_battery", 88, 124, 7, "core"), ("vy_lightning_battery", 128, 124, 7, "core"), ("th_war_banner", 22, 70, 8, "core"), ("th_war_banner", 50, 70, 8, "core"), ("th_flensing_rack", 18, 96, 5, "core")], bits=[], chests=[(20, 166), (194, 166), (196, 88)],
)
PLANS[GILLS] = dict(
    seed=18352,
    rooms={"The First Fold": room(lobes((62, 98, 20, 11)), "soft", edge=_SOFT), "The Left-Hand Fold": room(lobes((26, 72, 13, 22)), "soft", edge=_SOFT), "The Right-Hand Fold": room(lobes((98, 72, 13, 22)), "soft", edge=_SOFT), "Where the Wind Turns Round": room(lobes((62, 34, 30, 21)), "coral", edge=_SOFT)},
    links=[([(62, 104), (62, 119)], 12, "soft"), ([(50, 94), (32, 82)], 11, "soft"), ([(74, 94), (92, 82)], 11, "soft"), ([(28, 54), (42, 42)], 11, "soft"), ([(96, 54), (82, 42)], 11, "soft"), ([(62, 92), (62, 50)], 11, "soft")],
    pools=[(62, 26, 8, 4.6, 0), (20, 66, 4, 3, 0), (104, 78, 4, 3, 0)], water=(TH + "glacier_ice", 1.1, TH + "glacier_ice", 1.4), floors={"soft": (TH + "marble_sand", .92), "coral": (CORAL, 1.0), "fold": (TH + "marble_sand", 1.18), "seam": (TH + "red_clay", .86)}, walls={"wall": (TH + "marble_sand", .46)},
    floor_shapes={"rays": ("fold", lambda x, y: np.minimum(.55 - np.abs(((x + 2.4 * np.sin(y * .16)) % 7) - 3.5) * .9, np.where(y > 50, 9.0, -1.0))), **contours("turn", [(62, 34, 27, 18)], [("fold", 1.0), ("coral", .93), ("fold", .66), ("coral", .59)], .10, 8)},
    glows=[("coral", (110, 220, 255), 5.0, .12), ("soft", (170, 210, 255), 4.0, .06)], bosses=[(62, 42, "Gnawmother")], final="Gnawmother", fixed_spawns=False, dressing=[("ab_glow_fan", 42, 24, 7, "core"), ("ab_glass_sponge", 84, 26, 7, "core"), ("wt_glow_tree", 18, 84, 8, "core")], bits=[], chests=[(22, 90), (104, 58)],
)
PLANS[HOOK] = dict(
    seed=18353,
    rooms={"The Lip of It": room(lobes((60, 96, 18, 11)), "scar", edge=_RUST), "The Old Iron": room(lobes((24, 66, 15, 14)), "scar", edge=_RUST), "The Healed Side": room(lobes((94, 66, 17, 14)), "white", edge=_SOFT), "The Barb": room(lobes((58, 32, 28, 20)), "raw", edge=_RUST)},
    links=[([(60, 102), (60, 115)], 12, "scar"), ([(48, 90), (30, 74)], 11, "scar"), ([(72, 90), (88, 74)], 11, "scar"), ([(28, 54), (42, 42)], 11, "raw"), ([(90, 54), (74, 42)], 11, "raw")],
    pools=[(58, 24, 9, 5, 0), (18, 62, 4, 3, 0)], water=(RED, 1.2, RED, 1.5), solid_pools=True, floors={"scar": (TH + "red_clay", .72), "raw": (TH + "red_clay", .92), "white": (TH + "marble_sand", .96), "rust": (TH + "bog_iron", 1.10), "vein": (RED, 1.10)}, walls={"wall": (TH + "red_clay", .40)},
    floor_shapes={"chain": ("rust", _many(*[_oval(60, 112 - 7 * k, 2.6 if k % 2 else 3.6, 4.4, 1.1) for k in range(5)], _oval(24, 66, 10, 7.4, 1.6), _oval(58, 34, 20, 13, 2.0))), "veins": ("vein", _spokes(58, 24, 9, 24, 9, .5))},
    glows=[("raw", (255, 90, 70), 4.0, .10), ("white", (150, 220, 255), 4.0, .06)], bosses=[(58, 42, "Thrymgar, the First Hook")], final="Thrymgar, the First Hook", fixed_spawns=False, dressing=[("na_chain_heap", 40, 24, 5, "core"), ("th_chain_link", 78, 26, 6, "core"), ("ab_glow_anemones", 104, 60, 4, "core")], bits=[], chests=[(16, 72), (104, 74)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
ST, MO, TH_, AR = "Drumhold Striker", "Monk of the Long Count", "Iron Thunderer", "Arcling"
TRASH = {DRUM: [(94, 202, (ST, MO, ST)), (122, 202, (AR, AR, ST)), (76, 178, (ST, AR, ST)), (140, 178, (TH_, AR, AR)), (24, 164, (ST, ST, MO)), (52, 164, (TH_, ST, AR)), (24, 140, (AR, AR, AR, AR)), (164, 164, (TH_, MO, AR)), (194, 160, (AR, AR, TH_)), (166, 138, (TH_, TH_, AR)), (108, 164, (MO, MO, ST)), (92, 142, (MO, MO, MO, MO)), (126, 142, (MO, ST, MO)), (92, 122, (ST, MO, AR)), (124, 122, (TH_, MO, MO)), (38, 116, (ST, ST, AR)), (20, 98, (ST, MO, ST)), (54, 98, (TH_, ST, ST)), (108, 98, (ST, TH_, ST, AR)), (68, 72, (ST, MO, ST)), (86, 68, (AR, AR, ST)), (134, 70, (TH_, MO, ST)), (156, 70, (AR, AR, AR)), (174, 88, (MO, TH_, MO))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {DRUM: dict(shade={"layer": "shade_cave_vignette", "strength": .16}, weather=[{"layer": "atm_golden_motes", "strength": .14, "floor": .06, "tile": 15, "speed": (0, -12)}]), GILLS: dict(shade={"layer": "shade_cave_vignette", "strength": .12}), HOOK: dict(shade={"layer": "shade_cave_vignette", "strength": .18})}
_SLUG = {DRUM: "drumhold", GILLS: "gills", HOOK: "firsthook"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="hjarteslag_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("hjarteslag_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
