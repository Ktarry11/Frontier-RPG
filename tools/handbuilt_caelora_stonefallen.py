"""
Hand-built Stonefallen (248x220), levels 31-38: the low road after the Rootdark (project doc
claude/caelora_24_48_brief.md).

Kyle, 15 Dec 2026: "maybe lvl 35 ish that is facing an elemental assault so the zone is snowy etc. Fold it into the
story", then "A bound frost titan", "A thaw camp" and "make the camp like frostpunk style". The Kharad giants chained an
elemental lord of winter under Vorgrun Hall when their halls were new. The chains are failing. Its breath has frozen
the Stonefallen solid, islands, ruins, the very cloud between them, and its servants come up out of every crack. The
only warm place left is the camp round the great furnace, and the fuel won't last.

ONE IDENTITY: the frozen giants. Everything is white and blue: snow over Kharad paving, ice hanging off every island's
underside, the giants' colossi half buried, the cloud frozen hard enough to walk on. One line of glacier, the titan's
Breath, runs across the whole map from Vorgrun Hall's doors east, and the cold is worst along it. Round the camp the snow
gives way to thawed mud and grass in a ring, as far as the furnace's heat reaches and no further.

    The Hollow Stair ...... east: where the tunnel up from the Rootdark comes out into the cold (31)
    Kindlewatch Isle ...... the camp's island; the thaw ring round it (the camp itself is its own map) (31-32)
    The Giants' Steps ..... north: a colossal stair and the giants' kneeling statues, half buried (32-33)
    The Rimefields ........ south: the giants' terraced fields, frozen in their rows (33-34)
    The Frozen Cloud ...... south-west: cloud frozen solid between the islands, walkable (34-35)
    The Chainfall ......... west: where the chains that held the titan come up out of the rock, snapped (35-36)
    Vorgrun ............... north-west: the hall's island, Vorgrun Hall's doors, the Breath strongest (36-38)

HARD CONTRACTS (world/portal_manager.py)
  portals  the Rootdark (247,112), the Hollow Stair's tunnel; Kindlewatch (160,112), the camp's gate
  portals  the Sleeping Tomb (150,18); the Rime Cellars (176,196); the Snapped Chain (70,128)
  portals  Vorgrun Hall: the Upper Hall (40,26), the great doors; the Frozen Deep (26,66), the Breath's mouth
  later    the Veyrward March (1,46)
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_stonefallen"
NAME = "The Stonefallen"
W, H = 248, 220
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(247, 112): "The Rootdark", (160, 112): "Kindlewatch", (150, 18): "The Sleeping Tomb",
           (176, 196): "The Rime Cellars", (70, 128): "The Snapped Chain",
           (40, 26): "Vorgrun Hall: The Upper Hall", (26, 66): "Vorgrun Hall: The Frozen Deep",
           (1, 46): "The Veyrward March"}
ARRIVALS = [(242, 112), (160, 117), (150, 22), (176, 192), (70, 124), (40, 31), (26, 70), (6, 46)]
#: the Frozen Deep's own door, where the Breath comes out of the rock under the hall (tools/handbuilt_vorgrun_deep.py)
VORGRUN_DEEP_DOOR = (26, 66)
LATER_PORTALS = {}
START = (242, 112)

# ---------------------------------------------------------------- the islands
STAIR = [(198, 86), (226, 80), (246, 94), (247, 130), (232, 146), (206, 142), (194, 116)]
CAMP_ISLE = [(138, 94), (168, 88), (188, 102), (186, 136), (160, 148), (136, 138), (130, 116)]
STEPS = [(108, 8), (160, 4), (198, 16), (202, 48), (178, 66), (130, 64), (102, 44)]
RIMEFIELDS = [(118, 158), (170, 154), (204, 168), (200, 206), (152, 216), (110, 206), (100, 180)]
CHAINFALL = [(38, 94), (86, 86), (110, 106), (102, 136), (66, 142), (32, 126)]
VORGRUN = [(4, 16), (70, 6), (98, 28), (94, 66), (58, 80), (12, 68), (2, 40)]
ISLANDS = (STAIR, CAMP_ISLE, STEPS, RIMEFIELDS, CHAINFALL, VORGRUN)
#: the frozen cloud: walkable, between the Rimefields and the Chainfall
FROZEN_CLOUD = [(30, 150), (90, 138), (112, 162), (104, 200), (58, 212), (20, 190)]

#: the lobes, each with a cache behind its cover (tools/build_stonefallen_secrets.py)
LOBES = [
    ([(208, 6), (220, 4), (224, 14), (212, 18)], 0.4),
    ([(222, 200), (234, 196), (238, 208), (226, 214)], 0.4),
    ([(4, 98), (14, 94), (16, 106), (5, 108)], 0.4),
]
NECKS = [
    ([(232, 112), (252, 112)], 4.0),             # the tunnel mouth out of the Rootdark, run out to the map's edge
    ([(196, 22), (214, 12)], 1.8),
    ([(198, 196), (228, 204)], 1.8),
    ([(36, 108), (10, 100)], 1.8),
    ([(10, 46), (-4, 46)], 3.0),                 # the road west to the Veyrward March, run out to the map's edge
]
#: the giants' spans, iced over
BRIDGES = [
    ([(196, 116), (184, 116)], 2.8),             # the Hollow Stair to Kindlewatch Isle
    ([(158, 92), (160, 62)], 2.6),               # Kindlewatch Isle up to the Giants' Steps
    ([(160, 146), (160, 160)], 2.6),             # Kindlewatch Isle down to the Rimefields
    ([(132, 118), (106, 118)], 2.6),             # Kindlewatch Isle west to the Chainfall
    ([(104, 36), (94, 36)], 2.6),                # the Giants' Steps west to Vorgrun
    ([(62, 90), (58, 76)], 2.6),                 # the Chainfall up to Vorgrun
]
#: the titan's breath: one line of glacier from Vorgrun Hall's doors east across the whole map
BREATH = [(40, 30), (70, 34), (100, 38), (128, 46), (158, 50), (186, 36), (212, 12)]
MESAS = []
LINKS = []


def _wob(gx, gy, amp=1.0):
    return amp * (1.4 * _puff(gx, gy, 2.9) + 0.6 * np.sin(0.39 * gx + 0.21 * gy) + 0.5 * np.sin(0.63 * gy - 0.27 * gx))


def _warp(gx, gy, amp):
    return (gx + amp * _fbm(gx, gy, 2.1) + 0.5 * amp * _puff(gx, gy, 3.3),
            gy + amp * _fbm(gx, gy, 4.7) + 0.5 * amp * _puff(gx, gy, 5.9))


def _rock_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 2.0)
    c = np.minimum.reduce([_poly(wx, wy, P) for P in ISLANDS]) + _wob(gx, gy)
    for pts, amp in LOBES:
        c = np.minimum(c, _poly(gx, gy, pts) + _wob(gx, gy, amp))
    for pts, hw in NECKS:
        c = np.minimum(c, _seg_dist(gx, gy, pts) - hw)
    return c


def _cloud_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 5.0)
    billow = 2.6 * _puff(gx, gy, 4.4) + 1.8 * _puff(1.7 * gx, 1.7 * gy, 8.1)
    return _poly(wx, wy, FROZEN_CLOUD) + billow


def bridge_mask(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.shape(gx), 99.0)
    for pts, hw in BRIDGES:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw)
    return out


_GRID_R = 4
_CACHE = {}


def _cached(name, fn):
    if name not in _CACHE:
        xs = (np.arange((W + 4) * _GRID_R) + 0.5) / _GRID_R - 2.0
        ys = (np.arange((H + 4) * _GRID_R) + 0.5) / _GRID_R - 2.0
        GX, GY = np.meshgrid(xs, ys)
        _CACHE[name] = np.asarray(fn(GX, GY), np.float32)
    return _CACHE[name]


def _sample(arr, gx, gy):
    from scipy.ndimage import map_coordinates
    fx = (np.asarray(gx, float) + 2.0) * _GRID_R - 0.5
    fy = (np.asarray(gy, float) + 2.0) * _GRID_R - 0.5
    shp = np.shape(fx)
    return map_coordinates(arr, [np.ravel(fy), np.ravel(fx)], order=1, mode="nearest").reshape(shp)


def _smoothed(name, raw, tiles):
    def fn(GX, GY):
        from scipy.ndimage import gaussian_filter
        return gaussian_filter(np.asarray(raw(GX, GY), np.float32), tiles * _GRID_R, mode="nearest")
    return _cached(name, fn)


def rock_field(gx, gy):
    return _sample(_smoothed("rock", _rock_raw, 1.6), gx, gy)


def cloud_field(gx, gy):
    """Negative on the Frozen Cloud (smoothed)."""
    return _sample(_smoothed("cloudraw", _cloud_raw, 1.4), gx, gy)


def _sea_exact(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum.reduce([rock_field(gx, gy), cloud_field(gx, gy), bridge_mask(gx, gy) + 0.1 * _fbm(gx, gy, 1.0)])
    edge = np.maximum.reduce([-0.5 - gx, gx - (W - 0.5), 1.0 - gy, gy - (H - 2.0)])
    return np.maximum(land, edge * 3.0)


def sea(gx, gy):
    return _sample(_cached("sea", _sea_exact), gx, gy)


def _cloudness_exact(gx, gy):
    from tools.bake_ashenvale import smoothstep
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    other = np.minimum(rock_field(gx, gy), bridge_mask(gx, gy))
    return (1 - smoothstep(-1.2, 0.8, cloud_field(gx, gy))) * smoothstep(-1.5, 1.5, other)


def cloudness(gx, gy):
    return _sample(_cached("cloud", _cloudness_exact), gx, gy)


def ground_suppress(gx, gy):
    c = cloudness(gx, gy)
    t = np.clip((c - 0.2) / 0.4, 0, 1)
    return t * t * (3 - 2 * t)


#: a hard white sky: the storm far-sky, pale, the island undersides hung with ice
SKY = {"far": "sky_far_storm", "parallax": 0.30, "drift": 6.0, "wisps": 0.7, "sun": 0.18, "far_tiles": 10,
       "underside": 6.0, "side_drop": 3.4, "side_dark": 0.62, "side_col": (150, 176, 196), "lip_light": 26.0,
       "cloud": cloudness, "cloud_lift": 0.14}


def satyr_field(P, wp):
    """The Frozen Cloud (the "satyr" layer, painted as frozen cloud)."""
    return 1.75 * cloudness(P.gx, P.gy)


def plaza_field(P, wp):
    """The giants' iced spans, over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, np.minimum(rock_field(P.gx, P.gy), cloud_field(P.gx, P.gy)))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


# ---------------------------------------------------------------- the ground
_T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tiles")


def _tile(rel):
    return (os.path.join(_T, rel + ".png"), 0.5, None, None)


GROUNDS = {
    "glacier":  "cold_lands/ground/cl_glacier_ice",        # the Breath
    "iceroad":  "cold_lands/ground/cl_river_ice",          # the Breath where a road crosses it
    "paving":   "cold_lands/ground/cl_stone_frost",        # the giants' paving under frost
    "scree":    "cold_lands/ground/cl_scree_snow",         # the Steps' broken stone
    "furrow":   "cold_lands/ground/cl_ochre_snow",         # the Rimefields' rows under snow (greyed below)
    "thaw":     "cold_lands/ground/cl_mud_bank",           # the thaw ring round the camp
    "grass":    "cold_lands/ground/cl_silver_grass",       # grass showing through where the heat reaches
    "moraine":  "cold_lands/ground/cl_moraine",            # the Chainfall's churned rock
}
EXTRA_MATERIALS = {f"sf_{k}": (f"sf_{k}", _tile(v)) for k, v in GROUNDS.items()}
#: the furrows are earth showing through snow, not red earth: greyed toward the snow
EXTRA_MATERIALS["sf_furrow"] = ("sf_furrow", (os.path.join(_T, GROUNDS["furrow"] + ".png"), 0.5, (28, 0.18, 0.92), None))

THAW = (160, 116, 28.0)            # the furnace's reach: the thaw ring's centre and radius
FIELD_ROWS = [(150, 184, 34, 20, -8)]


def _region(gx, gy, poly, soft=4.0):
    from tools.bake_ashenvale import smoothstep
    return 1.0 - smoothstep(-soft, 1.0, _poly(gx, gy, poly))


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P.gx, P.gy
    rd = road_dist(gx, gy)
    core = smoothstep(-0.6, 0.6, rd)
    over_gap = smoothstep(-1.5, 0.5, rock_field(gx, gy))
    land = (1 - core) * (1 - over_gap)
    path = core * (1 - over_gap)
    n = P.noise(5.0, "sf_mix", octaves=2)
    a = smoothstep(0.40, 0.62, n)
    n2 = P.noise(11.0, "sf_mix2", octaves=2)
    wx, wy = _warp(gx, gy, 2.5)
    breath = 1.0 - smoothstep(5.0, 10.0, _seg_dist(wx, wy, BREATH) + 2.5 * _fbm(gx, gy, 3.1))
    near_hall = 1.0 - smoothstep(30.0, 90.0, np.hypot(gx - 40, gy - 30))
    breath = np.clip(breath * (0.7 + 0.6 * near_hall), 0, 1)
    d = np.hypot(gx - THAW[0], gy - THAW[1]) + 3.0 * _fbm(gx, gy, 2.7)
    thaw = 1.0 - smoothstep(THAW[2] - 8.0, THAW[2], d)
    steps = _region(gx, gy, STEPS)
    vorg = _region(gx, gy, VORGRUN)
    chain = _region(gx, gy, CHAINFALL)
    rime = _region(gx, gy, RIMEFIELDS)
    rows = np.zeros_like(gx, dtype=np.float32)
    for (cx, cy, hl, hw, ang) in FIELD_ROWS:
        r = np.radians(ang)
        u = np.cos(r) * (gx - cx) + np.sin(r) * (gy - cy)
        v = -np.sin(r) * (gx - cx) + np.cos(r) * (gy - cy)
        inside = 1.0 - smoothstep(-1.0, 1.0, np.maximum(np.abs(u) - hl, np.abs(v) - hw))
        stripe = smoothstep(0.1, 0.5, np.sin(v * 1.3 + 0.9 * _fbm(gx, gy, 6.3))) * smoothstep(0.35, 0.6, n)
        rows = np.maximum(rows, inside * stripe)
    out = {
        "sf_glacier": (3.6 * breath * land - 0.4).astype(np.float32),
        "sf_iceroad": (4.0 * breath * path - 0.4).astype(np.float32),
        "sf_paving": (3.0 * np.maximum(vorg * a, steps * (1 - a) * smoothstep(0.55, 0.7, n2)) * land * (1 - breath) - 1.0)
        .astype(np.float32),
        "sf_scree": (3.0 * steps * a * smoothstep(0.5, 0.65, n2) * land * (1 - breath) - 1.0).astype(np.float32),
        "sf_moraine": (3.0 * chain * a * smoothstep(0.45, 0.6, n2) * land * (1 - breath) - 1.0).astype(np.float32),
        "sf_furrow": (3.4 * rime * rows * land * (1 - breath) - 0.6).astype(np.float32),
        "sf_thaw": (3.6 * thaw * (1 - a * 0.6) * land - 0.6).astype(np.float32),
        "sf_grass": (3.4 * thaw * a * land - 0.8).astype(np.float32),
    }
    return out


ISLETS = []
#: frozen pools: the Rimefields' cistern, a meltwater pool in the thaw ring
LAKES = {"pools": [(184, 180, 5, 3, 0.2, 0.4), (176, 128, 3, 2, 0.0, 1.1)]}
DEEP_SHRINK = {"pools": 5.0}
RIVERS = []
FORDS = []
WOODS = []
BELTS = []
CLEARINGS = [
    (238, 112, 8, 6),           # the Hollow Stair's tunnel mouth
    (160, 114, 10, 8),          # the camp's gate
    (150, 22, 6, 5),            # the Sleeping Tomb's door
    (176, 192, 6, 5),           # the Rime Cellars
    (70, 124, 6, 5),            # the Snapped Chain
    (40, 30, 10, 8),            # Vorgrun Hall's doors
]
BLUEBELL_PATCHES = [(150, 130, 4, 3), (172, 100, 3, 2)]
CORRUPT_PATCHES = []
BURNED_PATCHES = [(166, 120, 4, 3), (150, 104, 3, 2)]
PAVED_PATCHES = [(40, 32, 10, 7), (150, 24, 6, 4)]
LUSH = 0.0
DARK_SUPPRESS = 0.8
GRADE = (0.88, 1.04)
DROP = None

GAPS = [("ell", 244, 112, 4, 3), ("ell", 160, 113, 4, 3), ("ell", 150, 19, 3, 2), ("ell", 176, 197, 3, 2),
        ("ell", 70, 129, 3, 2), ("ell", 40, 27, 4, 3), ("ell", 3, 46, 4, 3)]

ROADS = {
    "stair":     ([(242, 112), (220, 114), (198, 116), (184, 116), (172, 116), (160, 116)], 2.6),
    "steps":     ([(160, 108), (158, 92), (160, 62), (152, 40), (150, 22)], 2.2),
    "steps_w":   ([(152, 40), (126, 34), (104, 36), (90, 36), (64, 34), (40, 30)], 2.2),
    "rime":      ([(160, 124), (160, 146), (160, 162), (166, 182), (176, 196)], 2.2),
    "rime_w":    ([(160, 162), (130, 176), (110, 178), (90, 172), (70, 168), (54, 150), (60, 136)], 2.0),
    "chain":     ([(150, 118), (132, 118), (106, 118), (84, 120), (70, 126)], 2.2),
    "chain_n":   ([(84, 120), (70, 104), (62, 90), (58, 76), (48, 52), (40, 30)], 2.2),
    "west":      ([(40, 30), (20, 40), (3, 46)], 2.0),
    "stair_n":   ([(220, 114), (224, 96)], 1.8),
}


class _Spec(E.Spec):
    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=[], woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the people out in the cold (tools/build_stonefallen_people.py writes their records); most live in Kindlewatch
NPC_POSITIONS = {
    "sf_tunnel_warden":  (234, 118),   # at the Hollow Stair's mouth: the camp's lookout on the way in
    "sf_fuel_runner":    (190, 128),   # a fuel runner hauling crystal to the camp
    "sf_step_mason":     (176, 40),    # a Kharad mason sheltering among the Steps
    "sf_rime_farmer":    (140, 176),   # the last farmer on the Rimefields
    "sf_cloud_walker":   (96, 164),    # who walks the Frozen Cloud for a living
    "sf_chain_keeper":   (82, 112),    # a Kharad chain-keeper, counting the snapped links
    "sf_hall_watcher":   (62, 44),     # who watches Vorgrun Hall's doors
}
RECRUIT_SPOTS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [
    ("The Hollow Stair", 192, 76, 56, 74, None),
    ("Kindlewatch Isle", 128, 86, 62, 64, None),
    ("The Giants' Steps", 100, 0, 106, 70, None),
    ("The Rimefields", 98, 150, 110, 70, None),
    ("The Frozen Cloud", 16, 136, 98, 80, None),
    ("The Chainfall", 28, 84, 86, 60, None),
    ("Vorgrun", 0, 0, 100, 84, None),
]

#: the frozen trees: snow pines on the Steps' lee and the Chainfall, dead frozen trees along the Breath
TREES = {"The Giants' Steps": [("ps_snow_pines", 7)], "The Chainfall": [("ps_snow_pines", 7)],
         "The Hollow Stair": [("ps_frozen_dead_tree", 7)], "The Rimefields": [("ps_frozen_dead_tree", 7)],
         "Vorgrun": [("ps_frozen_dead_tree", 8)], None: [("ps_snow_pines", 7)]}
NO_TREES = {"Kindlewatch Isle", "The Frozen Cloud"}


def _grid():
    ys, xs = np.mgrid[0:H, 0:W]
    return xs + 0.5, ys + 0.5


def drop_mask(L=None):
    return sea(*_grid()) > 0


def on_a_bridge(pad=1.5):
    return bridge_mask(*_grid()) < pad


def on_the_cloud():
    gx, gy = _grid()
    return (cloud_field(gx, gy) < 0) & (rock_field(gx, gy) > 0.5)


def on_the_breath(pad=5.0):
    gx, gy = _grid()
    return _seg_dist(gx, gy, BREATH) < pad


def in_a_camp():
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (cx, cy, rx, ry) in [(238, 112, 7, 5), (160, 113, 7, 5), (150, 20, 5, 4), (176, 195, 5, 4),
                             (70, 127, 5, 4), (40, 28, 7, 5), (4, 46, 4, 4)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The Kharad giants' islands, frozen solid: their colossi half buried, the cloud between "
                             "them frozen hard enough to walk on, and a line of glacier running from the doors of "
                             "Vorgrun Hall, where something they chained is breathing.",
                             "Caelora - The Stonefallen", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.place_links(L, LINKS)
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, list(NPC_POSITIONS.values()) + list(RECRUIT_SPOTS.values()) + CHEST_SPOTS
                      + list(LATER_PORTALS))
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.free_mask[drop_mask(L)] = False
    L.free_mask[on_a_bridge()] = False
    L.free_mask[in_a_camp()] = False
    cloud = on_the_cloud()
    keep = L.free_mask.copy()
    L.free_mask[cloud] = False
    place_trees(L)
    sprinkle(L)
    L.free_mask = L.free_mask | (keep & cloud)
    cloud_dress(L, cloud)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


def _subzone_at(x, y):
    hit = None
    for (key, sx, sy, sw, sh, _d) in SUBZONES:
        if sx <= x < sx + sw and sy <= y < sy + sh:
            hit = key
    return hit


_PROP_INDEX = {}


def _dir(name):
    for d in _DIRS:
        if os.path.exists(f"{d}{name}.png"):
            return d
    if not _PROP_INDEX:
        import glob
        for path in glob.glob("assets/tiles/*/props/*.png"):
            _PROP_INDEX.setdefault(os.path.basename(path)[:-4], os.path.dirname(path) + "/")
    if name in _PROP_INDEX:
        return _PROP_INDEX[name]
    raise FileNotFoundError(name)


def place_trees(L, seed=9301):
    """Small frozen groves, never on the Breath, never on the camp's island."""
    import math
    import random
    from scipy import ndimage
    rnd = random.Random(seed)
    yy, xx = np.mgrid[0:H, 0:W]
    for d in L.zone.landmarks:
        ax, ay, w, h = d["anchor_x"], d["anchor_y"], d["width_tiles"], d["height_tiles"]
        L.free_mask[max(0, ay - 2):ay + h + 6, max(0, ax - 4):ax + w + 4] = False
    for pts, hw in NECKS:
        L.free_mask[_seg_dist(xx + 0.5, yy + 0.5, pts) < hw + 3.5] = False
    ok = ndimage.binary_erosion(L.free_mask & ~on_the_breath(), np.ones((5, 5), bool))
    cands = list(zip(*np.nonzero(ok)))
    rnd.shuffle(cands)
    centres, placed = [], 0
    for cy, cx in cands:
        cx, cy = int(cx), int(cy)
        sub = _subzone_at(cx, cy)
        if sub in NO_TREES:
            continue
        if not L.free_mask[cy, cx] or any(math.hypot(cx - px, cy - py) < 22 for px, py in centres):
            continue
        kinds = TREES.get(sub) or TREES[None]
        name, h = kinds[rnd.randrange(len(kinds))]
        trunks = []
        for _ in range(30):
            if len(trunks) >= rnd.randint(2, 4):
                break
            ang, rr = rnd.uniform(0, 6.283), rnd.uniform(0.0, 4.0)
            tx, ty = int(round(cx + rr * math.cos(ang))), int(round(cy + 0.75 * rr * math.sin(ang)))
            if not (2 <= tx < W - 2 and 2 <= ty < H - 2) or not L.free_mask[ty, tx]:
                continue
            if any(math.hypot(tx - ax, ty - ay) < 2.6 for ax, ay in trunks):
                continue
            if L.prop(name, tx, ty, h + rnd.choice((-1, 0, 0, 1)), path_dir=_dir(name), solid="core", nudge=0):
                trunks.append((tx, ty))
        if len(trunks) >= 2:
            centres.append((cx, cy))
            placed += len(trunks)
            yy2, xx2 = np.ogrid[0:H, 0:W]
            L.free_mask[(xx2 - cx) ** 2 + ((yy2 - cy) / 0.8) ** 2 <= 6.0 ** 2] = False
    for d in L.zone.landmarks:
        ax, ay, w, h = d["anchor_x"], d["anchor_y"], d["width_tiles"], d["height_tiles"]
        L.free_mask[max(0, ay - 1):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.trees_placed = placed
    L.groves = len(centres)


def sprinkle(L):
    """Snow boulders and frozen rubble everywhere; ice spikes thick along the Breath; nothing on the paths."""
    import random
    rnd = random.Random(9303)
    breath = on_the_breath(7.0)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("ps_snow_boulder", 0.020, 18, 3), ("ps_bone_heap_snow", 0.026, 6, 2), ("ud_frozen_crate", 0.030, 6, 2)]
    breath_kinds = [("ashx_ice_stalagmites", 0.060, 24, 4), ("ud_ice_stalagmites", 0.090, 18, 3)]
    n = {k[0]: 0 for k in kinds + breath_kinds}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        for name, upto, cap, h in (breath_kinds if breath[y, x] else kinds):
            if r < upto:
                if n[name] < cap and L.prop(name, x, y, h, path_dir=_dir(name), solid=False, nudge=0):
                    n[name] += 1
                    L.free_mask[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = False
                break
    L.clutter = tuple(n.values())


def cloud_dress(L, cloud):
    """A few things frozen into the cloud: drifts of ice, a giant's dropped stone, a frozen crate."""
    import random
    rnd = random.Random(9307)
    ys, xs = np.nonzero(cloud & L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    placed = 0
    for i in idx[:400]:
        if placed >= 10:
            break
        x, y = int(xs[i]), int(ys[i])
        name = ("ud_ice_stalagmites", "ps_snow_boulder", "ud_frozen_crate")[placed % 3]
        if L.prop(name, x, y, 3, path_dir=_dir(name), solid=False, nudge=0):
            placed += 1
            L.free_mask[max(0, y - 4):y + 5, max(0, x - 4):x + 5] = False


CHEST_SPOTS = [(232, 92), (222, 136), (180, 134), (140, 132), (190, 30), (120, 20), (170, 56), (128, 50),
               (190, 178), (132, 200), (114, 186), (60, 196), (36, 170), (88, 150), (46, 112), (96, 100),
               (20, 56), (80, 20), (76, 60)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each lobe's cache (tools/build_stonefallen_secrets.py)
COVERS = [("ps_snow_boulder", 216, 10, 4), ("kh_kneeling_statue", 230, 206, 6), ("ud_frozen_crate", 8, 102, 3)]

#: hanging off the islands over the drop: ice and frozen chains (deco)
HANGING = [
    ("sk_sky_chain", 92, 76, 9), ("sk_sky_chain", 34, 136, 9), ("sk_sky_chain", 214, 148, 8),
]


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    for (n, x, y, h) in COVERS:
        P(n, x, y, h, nudge=0)
    for (n, x, y, h) in HANGING:
        L.deco(n, x, y, h, path_dir=_dir(n))
    # ---- the Hollow Stair: the tunnel mouth out of the Rootdark, a lookout's brazier, a giant's stair going nowhere
    P("kh_giant_steps", 224, 92, 10)
    P("sk_cold_brazier", 236, 118, 4, solid=False)
    P("kh_lantern", 230, 106, 4)
    P("kh_obelisk", 212, 132, 8)
    # ---- Kindlewatch Isle: the camp's outer palisade and gate (the camp is its own map), fuel heaps outside it,
    #      the thaw ring round it
    P("cg_palisade_tent", 148, 104, 7)
    P("ae_crystal_crates", 174, 108, 3)
    P("kh_ore_pile", 176, 124, 4)
    P("kh_ore_pile", 144, 124, 4)
    P("st_steam_vents", 170, 132, 3, solid=False)
    P("cs_log_sledge", 184, 116, 3)
    P("kh_gravity_sled", 140, 112, 4)
    # ---- the Giants' Steps: the colossal stair, kneeling colossi half buried, the face monolith, a temple's front
    P("kh_giant_steps", 150, 30, 12)
    P("kh_kneeling_statue", 124, 20, 12)
    P("kh_kneeling_statue", 180, 22, 12)
    P("kh_face_monolith", 170, 50, 10)
    P("kh_ancestor_statue", 116, 46, 10)
    P("kh_monument_arch", 136, 52, 9, road_ok=True)
    P("kh_urn", 190, 40, 3)
    # ---- the Rimefields: the giants' terraced farm, frozen in rows; a silo, a mill, a frozen cart
    P("kh_mason_yard", 120, 194, 7)
    P("kh_crane", 196, 186, 8)
    P("cs_haystack", 136, 168, 4)
    P("cs_overturned_cart", 182, 200, 3)
    P("ps_frozen_dead_tree", 112, 172, 7)
    # ---- the Chainfall: the chains that held the titan, coming up out of the rock and snapped
    P("kh_chain_anchor", 60, 104, 7)
    P("kh_chain_anchor", 92, 128, 7)
    P("kh_chained_stone", 48, 118, 7)
    P("na_chain_heap", 76, 112, 3)
    P("ab_chain_coil", 54, 132, 3)
    P("ff_snapped_anchor", 100, 110, 5)
    # ---- Vorgrun: the hall's doors, the giants' standards frozen stiff, the Breath at its strongest
    P("kh_great_doors", 40, 20, 12, nudge=1)
    P("kh_standard", 28, 34, 6)
    P("kh_standard", 54, 34, 6)
    P("kh_ancestor_shrine", 74, 22, 8)
    P("kh_throne", 18, 54, 7)
    P("ashx_ice_stalagmites", 50, 44, 5)
    P("ashx_frost_sarcophagus", 76, 50, 4)
    # the Breath's mouth, the Frozen Deep's door: ice spikes round a crack in the rock under the hall
    P("ashx_ice_stalagmites", 21, 64, 5)
    P("ud_ice_stalagmites", 31, 63, 4)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


SCREEN_LIGHT = {"layer": "light_winter_sun", "strength": 0.18, "breathe": 0.06}
SCREEN_PARTICLES = {"sprites": ["p_snowflake", "p_snow_soft"], "count": 9, "size": 0.4, "fall": 10, "wind": 16,
                    "sway": 8, "spin": 20}


def generate_stonefallen():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
