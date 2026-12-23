"""
Hand-built Stormbelt (200x176), levels 29-33: the high road after the Tilting Fields (project doc
claude/caelora_24_48_brief.md).

Kyle, 15 Dec 2026: "Endless thunderstorm": islands inside a storm that never stops, rain-black rock, lightning rods,
crystal mines run by Ascendancy press-gangs. The storm has a reason. Under the Eye stands the Thunderwell, an old
Kharad storm-engine that drew lightning down into a well of crystal, and the Ascendancy has started it again: every
bolt it pulls down charges crystal for the Admiralty's warships (the thread from the Tilting Fields). The engine
never stops pulling, so the storm never stops coming.

ONE IDENTITY, ONE SHAPE: a hurricane seen from above. The islands lie along two spiral arms that wind inward to the
Eye, each arm cut into islands joined by spans, open sky in the bands between. The rain is everywhere, the rock is
black with it, and the lightning lands on whatever stands highest. The Eye in the middle is calm, dry and sunlit:
the one quiet place in the zone, and the engine that makes the storm stands in it.

    the outer arm (from the Tilting Fields, east):
    The Breakwater ........ east: where the storm starts; rain grass, the gate of Rodhaven (29)
    The Glass Fields ...... south and west: sand the lightning has fused to glass (30)
    The Drowned Terraces .. north, the arm's inner end: terraces the rain pours off, pools everywhere (31-32)
    the other arm (from the west):
    The Press Yards ....... west and north: the Ascendancy's crystal mines and its press-gangs (31)
    The Rod Forest ........ north-east: the Kharad's old lightning towers in rows, struck all day (32)
    The Eyewall ........... south, the arm's inner end: the worst of the storm, scorched black (32-33)
    The Eye .............. the middle: calm, dry, the sun out, the Thunderwell (33)

HARD CONTRACTS (world/portal_manager.py)
  portals  the Tilting Fields (199,88), from the Fields' west exit; Rodhaven (174,104), its gate
  later    Strikeglass Hollow (41,99); the Flooded Adit (36,46); the Thunderwell (100,82);
           the Veyrward March (0,88)
"""
import math
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_stormbelt"
NAME = "The Stormbelt"
W, H = 200, 176
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(199, 88): "The Tilting Fields", (174, 104): "Rodhaven", (41, 99): "Strikeglass Hollow",
           (36, 46): "The Flooded Adit", (100, 82): "The Thunderwell", (0, 88): "The Veyrward March"}
ARRIVALS = [(194, 88), (171, 105), (41, 102), (36, 49), (100, 85), (5, 88)]
LATER_PORTALS = {}
START = (194, 88)

# ---------------------------------------------------------------- the spiral
C = (100.0, 88.0)
YS = 0.86                         # the spiral's squash north to south
R_OUT, R_IN = 86.0, 30.0
HALF = 7.0                        # each arm's half-width
EYE_R = 17.0


def spiral(theta, theta0):
    """A point on an arm: radius falls from R_OUT to R_IN over one full turn."""
    r = R_OUT - (R_OUT - R_IN) * (theta - theta0) / (2 * math.pi)
    return (C[0] + r * math.cos(theta), C[1] + YS * r * math.sin(theta))


def arm(theta0, a, b, n=40):
    return [spiral(theta0 + math.pi * (a + (b - a) * i / n), theta0) for i in range(n + 1)]


P = math.pi
#: the islands: name -> (the arm's start angle, from, to) in half-turns along the arm
ISLES = {
    "The Breakwater":       (0.0, 0.00, 0.62),
    "The Glass Fields":     (0.0, 0.74, 1.38),
    "The Drowned Terraces": (0.0, 1.50, 2.00),
    "The Press Yards":      (P, 0.00, 0.62),
    "The Rod Forest":       (P, 0.74, 1.38),
    "The Eyewall":          (P, 1.50, 2.00),
}
LINES = {k: arm(t0, a, b) for k, (t0, a, b) in ISLES.items()}


def _on(name, frac):
    t0, a, b = ISLES[name]
    return spiral(t0 + P * (a + (b - a) * frac), t0)


def _ip(p):
    return (int(round(p[0])), int(round(p[1])))


#: the spans: along each arm across its breaks, radial bridges between the arms, and in to the Eye
SPANS = [
    ([_on("The Breakwater", 0.97), _on("The Glass Fields", 0.03)], 2.6),
    ([_on("The Glass Fields", 0.97), _on("The Drowned Terraces", 0.03)], 2.6),
    ([_on("The Press Yards", 0.97), _on("The Rod Forest", 0.03)], 2.6),
    ([_on("The Rod Forest", 0.97), _on("The Eyewall", 0.03)], 2.6),
    ([_on("The Glass Fields", 0.40), _on("The Press Yards", 0.02)], 2.6),     # out west, Glass Fields to the mines
    ([_on("The Breakwater", 0.30), _on("The Rod Forest", 0.75)], 2.4),        # the long span, east side
    ([_on("The Rod Forest", 0.25), _on("The Drowned Terraces", 0.75)], 2.4),  # north, the towers to the terraces
    ([_on("The Drowned Terraces", 1.0), (C[0] + EYE_R - 2, C[1])], 2.8),      # the terraces into the Eye
    ([_on("The Eyewall", 1.0), (C[0] - EYE_R + 2, C[1])], 2.8),               # the eyewall into the Eye
]
#: the necks out to the map's edges: the Fields' exit on the east, the March's on the west
NECKS = [
    ([(186, 88), (204, 88)], 4.0),
    ([(16, 88), (-4, 88)], 3.6),
    ([(170, 106), (176, 108)], 3.0),             # the gate out onto Rodhaven's spit
]
#: the lobes, each with a cache behind its cover (tools/build_stormbelt_secrets.py)
LOBES = [
    ([(184, 132), (194, 128), (196, 138), (186, 142)], 0.4),
    ([(28, 140), (40, 136), (42, 148), (30, 150)], 0.4),
    ([(110, 4), (122, 2), (124, 10), (112, 12)], 0.4),
]
LOBE_NECKS = [
    ([(176, 128), (188, 134)], 1.8),
    ([(52, 125), (36, 142)], 1.8),
    ([(112, 18), (116, 8)], 1.8),
]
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
    wx, wy = _warp(gx, gy, 1.5)
    c = np.full(np.shape(gx), 99.0)
    for pts in LINES.values():
        c = np.minimum(c, _seg_dist(wx, wy, pts) - HALF)
    c = np.minimum(c, np.hypot(wx - C[0], (wy - C[1]) / YS) - EYE_R)
    c = c + 0.9 * _wob(gx, gy)
    for pts, amp in LOBES:
        c = np.minimum(c, _poly(gx, gy, pts) + _wob(gx, gy, amp))
    for pts, hw in NECKS + LOBE_NECKS:
        c = np.minimum(c, _seg_dist(gx, gy, pts) - hw)
    return c


def bridge_mask(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.shape(gx), 99.0)
    for pts, hw in SPANS:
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
    return _sample(_smoothed("rock", _rock_raw, 1.5), gx, gy)


def _sea_exact(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum(rock_field(gx, gy), bridge_mask(gx, gy) + 0.1 * _fbm(gx, gy, 1.0))
    edge = np.maximum.reduce([-0.5 - gx, gx - (W - 0.5), 1.0 - gy, gy - (H - 2.0)])
    return np.maximum(land, edge * 3.0)


def sea(gx, gy):
    return _sample(_cached("sea", _sea_exact), gx, gy)


#: the storm's sky: the storm far-sky, no sun to speak of, the islands' sides wet and dark
SKY = {"far": "sky_far_storm", "parallax": 0.30, "drift": 9.0, "wisps": 0.9, "sun": 0.05, "far_tiles": 10,
       "underside": 6.0, "side_drop": 3.4, "side_dark": 0.74, "side_col": (60, 66, 80), "lip_light": 12.0}


def plaza_field(P_, wp):
    """The spans, over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P_.gx, P_.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P_.gx, P_.gy))) * over_the_gap


# ---------------------------------------------------------------- the ground
_T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tiles")


def _tile(rel, rec=None):
    return (os.path.join(_T, rel + ".png"), 0.5, rec, None)


GROUNDS = {
    "glass":   "sky/ground/vy_lightning_glass_clean",       # the Glass Fields: sand fused by the lightning
    "cracks":  "sky/ground/vy_lightning_cracks",      # where the bolts land: the Rod Forest, the Glass Fields
    "pools":   "sky/ground/vy_rain_pool_clean",             # the Drowned Terraces
    "puddle":  "tirisfal/materials/tf_mud_puddles",   # the Drowned Terraces, between the pools
    "slate":   "caelora/ground/cs_blue_slate",        # the Press Yards' spoil
    "gravel":  "sky/ground/vy_slate_gravel_clean",          # the Press Yards' tracks and heaps
    "scorch":  "underforge/ground/uf_storm_scorch",   # the Eyewall
    "eye":     "sky/ground/sk_dew_grass",             # the Eye: dry grass in the sun
    "eyestone": "sky/ground/sk_ancient_slabs",        # the Eye: the old paving round the engine
}
EXTRA_MATERIALS = {f"sb_{k}": (f"sb_{k}", _tile(v)) for k, v in GROUNDS.items()}
#: the lightning glass is drawn violet; out here it's storm glass, so it's pulled toward the rain's blue-grey
EXTRA_MATERIALS["sb_glass"] = ("sb_glass", _tile(GROUNDS["glass"], rec=(212, 0.28, 0.92)))
EXTRA_MATERIALS["sb_cracks"] = ("sb_cracks", _tile(GROUNDS["cracks"], rec=(208, 0.40, 0.90)))


def _along(gx, gy, name, soft=3.0):
    from tools.bake_ashenvale import smoothstep
    return 1.0 - smoothstep(HALF - 1.0, HALF + soft, _seg_dist(gx, gy, LINES[name]))


def extra_scores(P_, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P_.gx, P_.gy
    rd = road_dist(gx, gy)
    core = smoothstep(-0.6, 0.6, rd)
    over_gap = smoothstep(-1.5, 0.5, rock_field(gx, gy))
    land = (1 - core) * (1 - over_gap)
    path = core * (1 - over_gap)
    n = P_.noise(5.0, "sb_mix", octaves=2)
    m = P_.noise(11.0, "sb_mix2", octaves=2)
    a = smoothstep(0.40, 0.62, n)
    b = smoothstep(0.45, 0.62, m)
    eye = 1.0 - smoothstep(EYE_R - 4.0, EYE_R + 1.0, np.hypot(gx - C[0], (gy - C[1]) / YS) + 1.5 * _fbm(gx, gy, 2.2))
    glass = _along(gx, gy, "The Glass Fields")
    rods = _along(gx, gy, "The Rod Forest")
    pools = _along(gx, gy, "The Drowned Terraces")
    yards = _along(gx, gy, "The Press Yards")
    wall = _along(gx, gy, "The Eyewall")
    out = {
        "sb_glass": (3.4 * glass * a * land - 0.8),
        "sb_cracks": (3.2 * np.maximum(glass * (1 - a) * b, rods * a * b) * land - 1.0),
        "sb_pools": (3.6 * pools * a * b * land - 0.8),
        "sb_puddle": (3.0 * pools * (1 - a) * land - 0.8),
        "sb_slate": (3.2 * yards * (0.5 + 0.5 * a) * land - 0.8),
        "sb_gravel": (3.6 * yards * path - 0.4),
        "sb_scorch": (3.4 * wall * (0.55 + 0.45 * a) * land - 0.6),
        "sb_eye": (4.2 * eye * land - 0.4),
        "sb_eyestone": (4.4 * eye * path - 0.2),
    }
    return {k: v.astype(np.float32) for k, v in out.items()}


ISLETS = []
#: a few rain pools on the Drowned Terraces and the Breakwater
LAKES = {"pools": [(*_ip(_on("The Drowned Terraces", 0.35)), 3, 2, 0.3, 0.4),
                   (*_ip(_on("The Drowned Terraces", 0.70)), 3, 2, 0.6, 1.1),
                   (*_ip(_on("The Breakwater", 0.55)), 3, 2, 0.1, 0.7)]}
DEEP_SHRINK = {"pools": 5.0}
RIVERS = []
FORDS = []
WOODS = []
BELTS = []
_EYE_DOOR = (100, 82)
CLEARINGS = [
    (190, 88, 6, 5),            # in from the Tilting Fields
    (172, 102, 6, 5),           # Rodhaven's gate
    (41, 102, 5, 4),            # Strikeglass Hollow
    (36, 49, 5, 4),             # the Flooded Adit
    (100, 86, 7, 5),            # the Thunderwell's door, in the Eye
    (12, 88, 5, 4),             # out to the Veyrward March
]
BLUEBELL_PATCHES = []
CORRUPT_PATCHES = []
BURNED_PATCHES = []
PAVED_PATCHES = [(100, 86, 6, 4)]
LUSH = 0.0
DARK_SUPPRESS = 0.6
GRADE = (0.80, 0.96)
DROP = None

GAPS = [("ell", 196, 88, 4, 3), ("ell", 174, 105, 3, 2), ("ell", 41, 99, 3, 2), ("ell", 36, 45, 3, 2),
        ("ell", 100, 81, 3, 2), ("ell", 3, 88, 4, 3)]


def _road(name, a=0.02, b=0.98, n=10):
    return [_ip(_on(name, a + (b - a) * i / n)) for i in range(n + 1)]


ROADS = {
    "breakwater": ([(196, 88), (186, 88)] + _road("The Breakwater", 0.0, 0.97), 2.4),
    "glass":      (_road("The Glass Fields", 0.03, 0.97), 2.2),
    "terraces":   (_road("The Drowned Terraces", 0.03, 1.0) + [(C[0] + EYE_R - 2, C[1])], 2.2),
    "yards":      ([(4, 88), (16, 88)] + _road("The Press Yards", 0.0, 0.97), 2.2),
    "rods":       (_road("The Rod Forest", 0.03, 0.97), 2.2),
    "eyewall":    (_road("The Eyewall", 0.03, 1.0) + [(C[0] - EYE_R + 2, C[1])], 2.2),
    "eye":        ([(C[0] - EYE_R + 2, C[1]), (C[0], C[1] + 2), (C[0] + EYE_R - 2, C[1])], 2.4),
    "door":       ([(C[0], C[1] + 2), _EYE_DOOR], 2.0),
    "rodhaven":   ([_ip(_on("The Breakwater", 0.28)), (172, 102)], 2.0),
}


class _Spec(E.Spec):
    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=[], woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the people out in the storm (tools/build_stormbelt_people.py writes their records); most live in Rodhaven
NPC_POSITIONS = {
    "sb_stormwarden":   (186, 94),    # at the Breakwater's edge, where the Fields' span comes in
    "sb_glass_picker":  _ip(_on("The Glass Fields", 0.5)),     # picks the good glass out of the Glass Fields
    "sb_terrace_keeper": _ip(_on("The Drowned Terraces", 0.5)),  # the last family on the terraces
    "sb_escaped_miner": _ip(_on("The Press Yards", 0.30)),     # got out of the mines, hiding in the spoil
    "sb_rodkeeper":     _ip(_on("The Rod Forest", 0.5)),       # a Kharad who still tends the towers
    "sb_eye_watcher":   (92, 94),     # in the Eye, watching the engine
}
RECRUIT_SPOTS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}


def _box(name):
    xs = [p[0] for p in LINES[name]]
    ys = [p[1] for p in LINES[name]]
    return (name, int(min(xs) - HALF), int(min(ys) - HALF), int(max(xs) - min(xs) + 2 * HALF),
            int(max(ys) - min(ys) + 2 * HALF), None)


#: the arms' boxes overlap where the spiral turns, so the later entry wins: the Eye last, inner arms after outer
SUBZONES = [_box(n) for n in ("The Breakwater", "The Press Yards", "The Glass Fields", "The Rod Forest",
                              "The Drowned Terraces", "The Eyewall")] + \
           [("The Eye", int(C[0] - EYE_R), int(C[1] - EYE_R * YS), int(2 * EYE_R), int(2 * EYE_R * YS), None)]

TREES = {"The Breakwater": [("ps_frozen_dead_tree", 6)], "The Rod Forest": [("ps_frozen_dead_tree", 6)],
         "The Drowned Terraces": [("ps_frozen_dead_tree", 6)], None: [("ps_frozen_dead_tree", 6)]}
NO_TREES = {"The Eye", "The Glass Fields", "The Press Yards", "The Eyewall"}


def _grid():
    ys, xs = np.mgrid[0:H, 0:W]
    return xs + 0.5, ys + 0.5


def drop_mask(L=None):
    return sea(*_grid()) > 0


def on_a_bridge(pad=1.5):
    return bridge_mask(*_grid()) < pad


def in_the_eye(pad=0.0):
    gx, gy = _grid()
    return np.hypot(gx - C[0], (gy - C[1]) / YS) < EYE_R + pad


def in_a_camp():
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (cx, cy, rx, ry) in [(190, 88, 6, 5), (172, 103, 5, 4), (41, 100, 5, 4), (36, 47, 5, 4),
                             (100, 83, 5, 4), (8, 88, 5, 4)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Islands inside a storm that never stops, strung along the arms of a hurricane: rain-black "
                             "rock, sand fused to glass, the Kharad's lightning towers, the Ascendancy's mines, and at "
                             "the middle the calm of the Eye, where the engine that makes the storm stands.",
                             "Caelora - The Stormbelt", PORTALS, ARRIVALS, NPC_POSITIONS)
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
    place_trees(L)
    sprinkle(L)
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


def place_trees(L, seed=9401):
    """A few dead, lightning-split trees in small stands, never in the Eye or on the glass."""
    import random
    from scipy import ndimage
    rnd = random.Random(seed)
    for d in L.zone.landmarks:
        ax, ay, w, h = d["anchor_x"], d["anchor_y"], d["width_tiles"], d["height_tiles"]
        L.free_mask[max(0, ay - 2):ay + h + 6, max(0, ax - 4):ax + w + 4] = False
    ok = ndimage.binary_erosion(L.free_mask & ~in_the_eye(3.0), np.ones((5, 5), bool))
    cands = list(zip(*np.nonzero(ok)))
    rnd.shuffle(cands)
    centres, placed = [], 0
    for cy, cx in cands:
        cx, cy = int(cx), int(cy)
        sub = _subzone_at(cx, cy)
        if sub in NO_TREES:
            continue
        if not L.free_mask[cy, cx] or any(math.hypot(cx - px, cy - py) < 24 for px, py in centres):
            continue
        name, h = (TREES.get(sub) or TREES[None])[0]
        trunks = []
        for _ in range(20):
            if len(trunks) >= rnd.randint(1, 3):
                break
            ang, rr = rnd.uniform(0, 6.283), rnd.uniform(0.0, 3.5)
            tx, ty = int(round(cx + rr * math.cos(ang))), int(round(cy + 0.75 * rr * math.sin(ang)))
            if not (2 <= tx < W - 2 and 2 <= ty < H - 2) or not L.free_mask[ty, tx]:
                continue
            if any(math.hypot(tx - ax, ty - ay) < 2.6 for ax, ay in trunks):
                continue
            if L.prop(name, tx, ty, h + rnd.choice((-1, 0, 1)), path_dir=_dir(name), solid="core", nudge=0):
                trunks.append((tx, ty))
        if trunks:
            centres.append((cx, cy))
            placed += len(trunks)
            yy2, xx2 = np.ogrid[0:H, 0:W]
            L.free_mask[(xx2 - cx) ** 2 + ((yy2 - cy) / 0.8) ** 2 <= 6.0 ** 2] = False
    for d in L.zone.landmarks:
        ax, ay, w, h = d["anchor_x"], d["anchor_y"], d["width_tiles"], d["height_tiles"]
        L.free_mask[max(0, ay - 1):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.trees_placed = placed


def sprinkle(L):
    """Storm boulders everywhere, lightning breaks on the glass and in the Rod Forest, storm rods on the high ground;
    nothing in the Eye but what was built there."""
    import random
    rnd = random.Random(9403)
    eye = in_the_eye(2.0)
    ys, xs = np.nonzero(L.free_mask & ~eye)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("cs_storm_boulder", 0.022, 20, 3), ("cs_storm_rod", 0.030, 12, 6), ("sk_lightning_breach", 0.036, 8, 3)]
    n = {k[0]: 0 for k in kinds}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        for name, upto, cap, h in kinds:
            if r < upto:
                if n[name] < cap and L.prop(name, x, y, h, path_dir=_dir(name), solid=False, nudge=0):
                    n[name] += 1
                    L.free_mask[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = False
                break
    L.clutter = tuple(n.values())


CHEST_SPOTS = [_ip(_on(nm, f)) for nm, f in (("The Breakwater", 0.15), ("The Breakwater", 0.80),
                                              ("The Glass Fields", 0.25), ("The Glass Fields", 0.75),
                                              ("The Drowned Terraces", 0.20), ("The Press Yards", 0.15),
                                              ("The Press Yards", 0.75), ("The Rod Forest", 0.15),
                                              ("The Rod Forest", 0.85), ("The Eyewall", 0.40))]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each lobe's cache (tools/build_stormbelt_secrets.py)
COVERS = [("cs_storm_boulder", 190, 136, 4), ("cs_storm_rod", 35, 145, 6), ("sk_lightning_breach", 116, 6, 3)]

#: nothing hangs off these islands: the storm has torn it all away
HANGING = []


def dress(L):
    def Pr(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    for (n, x, y, h) in COVERS:
        Pr(n, x, y, h, nudge=0)
    for (n, x, y, h) in HANGING:
        L.deco(n, x, y, h, path_dir=_dir(n))
    # ---- the Breakwater: the storm's edge, a stormwarden's shelter, a storm rod over Rodhaven's gate
    Pr("ae_shield_pylon", 189, 92, 7)
    Pr("cs_storm_rod", 168, 98, 7)
    Pr("mg_rain_barrel", 182, 96, 3)
    # ---- the Glass Fields: lightning holes, a picker's cart
    x, y = _ip(_on("The Glass Fields", 0.35))
    Pr("sk_lightning_breach", x, y, 4)
    x, y = _ip(_on("The Glass Fields", 0.62))
    Pr("cs_crystal_haul_cart", x, y, 3)
    # ---- the Drowned Terraces: a rain barrel, a drowned farmhouse
    x, y = _ip(_on("The Drowned Terraces", 0.20))
    Pr("tb_home_frost_1", x + 3, y, 7)
    x, y = _ip(_on("The Drowned Terraces", 0.55))
    Pr("mg_rain_barrel", x, y + 3, 3)
    # ---- the Press Yards: the mine heads, the haul carts, the cages, the Ascendancy's artillery over all of it
    Pr("di_mine_head", 50, 43, 9)
    Pr("gz_shaft_winch", 22, 60, 6)
    Pr("ab_ore_cart", 34, 53, 3)
    Pr("ab_cage", 26, 74, 4)
    Pr("ab_cage", 34, 76, 4)
    x, y = _ip(_on("The Press Yards", 0.55))
    Pr("ae_storm_artillery", x, y, 8)
    Pr("ae_crystal_crates", 46, 40, 3)
    # ---- the Rod Forest: the Kharad's lightning towers in rows
    for f in (0.12, 0.30, 0.48, 0.66, 0.84):
        x, y = _ip(_on("The Rod Forest", f))
        Pr("kh_thunder_tower", x + (3 if f < 0.5 else -3), y - 1, 10)
    # ---- the Eyewall: the storm's worst; wind-torn rods, storm pillars
    for f in (0.25, 0.55, 0.85):
        x, y = _ip(_on("The Eyewall", f))
        Pr("ab_storm_pillar", x, y + 2, 6)
    # ---- the Eye: calm, the engine, the Ascendancy's collectors round it
    Pr("kh_lightning_core", 100, 79, 11, nudge=0)
    Pr("ae_storm_collector", 88, 84, 7)
    Pr("ae_storm_collector", 112, 84, 7)
    Pr("kh_obelisk", 94, 96, 5)
    Pr("kh_obelisk", 106, 96, 5)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


SCREEN_SHADE = {"layer": "shade_storm_gloom", "strength": 0.30}
SCREEN_PARTICLES = {"sprites": ["p_raindrop", "p_rain_splash"], "count": 14, "size": 0.4, "fall": 28, "wind": 10,
                    "sway": 2, "spin": 0}


def generate_stormbelt():
    L = build_layout()
    register_baked(L.zone)
    L.zone.shade = dict(SCREEN_SHADE)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
