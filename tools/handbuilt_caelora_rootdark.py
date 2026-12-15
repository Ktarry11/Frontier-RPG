"""
Hand-built Rootdark (236x212), levels 25-31: the low road of Caelora's middle route
(project doc claude/caelora_24_48_brief.md).

Kyle, 15 Dec 2026: "People live down there" and "Hangs upside down", and then: "maybe one zone that goes INTO the
island as you're kind of doing". So this is the one zone on the route that goes under Caelora and then into it. One
identity, held the whole way: roots, rope and the dark, with the sky below your feet instead of over your head.

THE SOUTH HALF IS THE UNDERSIDE. Woven root mats hang under the islands over open sky, tied together with rope bridges,
and the under-folk have lived on them for longer than anyone up top has kept records. Things hang off every edge: their
gardens, their cocooned stores, and, glimpsed past the Rootmat's south lip, the houses of Lanternhang below.

THE NORTH HALF IS INSIDE THE ROCK. The roots go up into the island and so do the tunnels: the Gnawers' bored warrens in
the north-east, chewed toward the crystal heart, and the under-folk's old ward-hall carved into the north-west, empty
since the wardens fell. You walk in through tunnel mouths in the island's underside; there's rock to either side and no
sky at all until you come back out.

    The Hoist Foot ........ south-east: where the Tilting Fields' hoist comes down onto a mat (25)
    The Catch ............. south-west: the net that catches what falls through the Underhang's Drop (25)
    The Rootmat ........... south: the great woven mat, the under-folk's crossroads; the ladder down to Lanternhang (25-26)
    The Glowcap Shelves ... west: fungal shelves stepping up into a hollow in the underside, the under-folk's farms (26-27)
    The Chainwood ......... east: old anchor chains hanging out of the rock, roots grown through every link (27-28)
    The Warrens ........... north-east, inside: the Gnawers' bored chambers (28-30)
    The Crystal Heart ..... north, inside: what the Gnawers are chewing toward; the Marrow Shaft opens here, later
    Wardens' Hollow ....... north-west, inside: the under-folk's carved ward-hall, empty (29-31); the way on west to the
                            Stonefallen, later

HARD CONTRACTS (world/portal_manager.py)
  portals  the Tilting Fields (218,168), the Hoist Foot; the Underhang (30,166), the Catch; Lanternhang (118,198), the
           ladder off the Rootmat's south lip
  later    the Spore Gallery (24,80); the Chain Socket (228,120); the Wardens' Deep (80,19); the Marrow Shaft (108,12);
           the Stonefallen (1,40)
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_rootdark"
NAME = "The Rootdark"
W, H = 236, 212
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(218, 168): "The Tilting Fields", (30, 166): "The Underhang", (118, 198): "Lanternhang",
           (24, 80): "The Spore Gallery", (228, 120): "The Chain Socket", (80, 19): "The Wardens' Deep",
           (108, 12): "The Marrow Shaft", (1, 40): "The Stonefallen"}
ARRIVALS = [(214, 172), (30, 171), (118, 193), (28, 81), (224, 120), (80, 23), (108, 16), (5, 40)]
LATER_PORTALS = {}
START = (214, 172)

# ---------------------------------------------------------------- inside the rock
#: the island above, from the inside: everything north of this lip is rock, except where it's been hollowed
INTERIOR = [(-6, -6), (242, -6), (242, 94), (226, 99), (206, 94), (184, 97), (160, 92), (136, 96), (114, 92),
            (96, 99), (76, 93), (50, 101), (26, 95), (-6, 99)]
#: the hollows: halls and chambers cut out of the rock ("ell", cx, cy, rx, ry); the tunnels between them are the roads
HALLS = [
    # the Warrens: round chambers the Gnawers bored, none alike
    ("ell", 150, 28, 13, 9), ("ell", 184, 18, 11, 8), ("ell", 212, 44, 13, 10), ("ell", 178, 60, 12, 9),
    ("ell", 140, 62, 10, 8), ("ell", 210, 76, 9, 7), ("ell", 228, 120, 4, 3),
    # the Crystal Heart
    ("ell", 108, 22, 14, 11), ("ell", 108, 13, 3, 2),
    # Wardens' Hollow: the great hall and its side rooms, cut square-ish by people, not chewed
    ("ell", 46, 38, 21, 13), ("ell", 18, 22, 8, 7), ("ell", 80, 26, 10, 8), ("ell", 22, 62, 9, 8),
    ("ell", 80, 19, 3, 2), ("ell", 4, 40, 5, 4),
    # the Glowcap Shelves' hollow, opening south onto the sky
    ("ell", 56, 84, 28, 14), ("ell", 94, 74, 12, 9), ("ell", 26, 80, 5, 4),
]
#: the Wardens' ward-hall is squared off: pillars of rock left standing down its length
PILLARS = [(38, 31, 2.0, 1.8, 0.0), (54, 31, 2.0, 1.8, 0.0), (38, 47, 2.0, 1.8, 0.0), (54, 47, 2.0, 1.8, 0.0)]

# ---------------------------------------------------------------- the mats under the islands
HOIST_FOOT = [(186, 158), (206, 150), (226, 156), (232, 176), (222, 196), (198, 200), (184, 188), (180, 172)]
ROOTMAT = [(82, 140), (112, 128), (146, 132), (166, 146), (168, 172), (152, 190), (122, 202), (90, 194), (72, 174),
           (72, 152)]
CATCH = [(8, 150), (32, 140), (54, 148), (60, 170), (46, 190), (20, 194), (4, 178)]
SHELVES = [(14, 96), (60, 96), (92, 100), (100, 116), (80, 128), (42, 128), (16, 118)]
CHAINWOOD = [(146, 94), (178, 92), (214, 96), (234, 110), (230, 138), (206, 148), (176, 146), (156, 132), (146, 114)]
MATS = (HOIST_FOOT, ROOTMAT, CATCH, SHELVES, CHAINWOOD)

#: the lobes, each with a cache behind its cover (tools/build_rootdark_secrets.py)
LOBES = [
    ([(228, 196), (234, 192), (235, 204), (227, 206)], 0.4),
    ([(4, 196), (12, 196), (12, 206), (3, 205)], 0.4),
    ([(170, 196), (178, 194), (180, 204), (170, 206)], 0.4),
]
NECKS = [
    ([(220, 194), (230, 198)], 1.3),
    ([(22, 186), (14, 194), (8, 200)], 1.8),
    ([(158, 186), (174, 198)], 1.4),
]
#: the rope bridges between the mats
BRIDGES = [
    ([(34, 140), (40, 126)], 2.2),               # the Catch up to the Shelves
    ([(56, 164), (74, 162)], 2.4),               # the Catch to the Rootmat
    ([(88, 140), (82, 126)], 2.2),               # the Rootmat up to the Shelves
    ([(150, 138), (158, 130)], 2.2),             # the Rootmat to the Chainwood
    ([(166, 166), (182, 170)], 2.4),             # the Rootmat to the Hoist Foot
    ([(204, 150), (206, 144)], 2.2),             # the Hoist Foot up to the Chainwood
]
MESAS = []
LINKS = []


def _wob(gx, gy, amp=1.0):
    """Root-mat edges: ragged and stringy, more so than an island's."""
    return amp * (1.4 * _puff(gx, gy, 3.1) + 0.6 * np.sin(0.41 * gx + 0.19 * gy) + 0.5 * np.sin(0.67 * gy - 0.31 * gx))


def _warp(gx, gy, amp):
    return (gx + amp * _fbm(gx, gy, 2.3) + 0.5 * amp * _puff(gx, gy, 3.6),
            gy + amp * _fbm(gx, gy, 5.1) + 0.5 * amp * _puff(gx, gy, 6.2))


def interior_raw(gx, gy):
    """Negative inside the rock above (the island's insides), with a wavy lip."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    return _poly(gx, gy, INTERIOR) + 1.2 * _wob(gx, gy, 0.7)


def _rock_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 2.0)
    c = np.minimum.reduce([_poly(wx, wy, P) for P in MATS]) + _wob(gx, gy)
    for pts, amp in LOBES:
        c = np.minimum(c, _poly(gx, gy, pts) + _wob(gx, gy, amp))
    for pts, hw in NECKS:
        c = np.minimum(c, _seg_dist(gx, gy, pts) - hw)
    return np.minimum(c, interior_raw(gx, gy))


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


def rock_field(gx, gy):
    def fn(GX, GY):
        from scipy.ndimage import gaussian_filter
        return gaussian_filter(np.asarray(_rock_raw(GX, GY), np.float32), 1.4 * _GRID_R, mode="nearest")
    return _sample(_cached("rock", fn), gx, gy)


def inside(gx, gy):
    """0..1, how far inside the island's rock a point is (1 well inside the lip)."""
    from tools.bake_ashenvale import smoothstep

    def fn(GX, GY):
        from scipy.ndimage import gaussian_filter
        return gaussian_filter(np.asarray(interior_raw(GX, GY), np.float32), 1.0 * _GRID_R, mode="nearest")
    return 1.0 - smoothstep(-4.0, 1.0, _sample(_cached("inside", fn), gx, gy))


def _sea_exact(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum(rock_field(gx, gy), bridge_mask(gx, gy) + 0.1 * _fbm(gx, gy, 1.0))
    # the map's edge is open sky only outside the rock: inside, the rock simply carries on
    edge = np.maximum.reduce([-0.5 - gx, gx - (W - 0.5), 1.0 - gy, gy - (H - 2.0)])
    edge = np.where(interior_raw(gx, gy) < 0, -9.0, edge)
    return np.maximum(land, edge * 3.0)


def sea(gx, gy):
    return _sample(_cached("sea", _sea_exact), gx, gy)


#: the sky below your feet: dusk light coming up from the cloud, the undersides of the mats hanging further than an
#: island's rock would
SKY = {"far": "sky_far_dusk", "parallax": 0.30, "drift": 2.5, "wisps": 0.55, "sun": 0.10, "far_tiles": 10,
       "underside": 6.5, "side_drop": 3.6, "side_dark": 0.80, "side_col": (30, 24, 18), "lip_light": 14.0}


def plaza_field(P, wp):
    """The rope bridges (the "plaza" layer), over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


# ---------------------------------------------------------------- the ground, one region at a time
_T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tiles")


def _tile(rel):
    return (os.path.join(_T, rel + ".png"), 0.5, None, None)


GROUNDS = {
    # inside: the Warrens' bored and chewed rock, the Heart's crystal, the Hollow's carved stone
    "bored":     "caelora/ground/cs_bored_rock",
    "chewed":    "caelora/ground/cs_chewed_crystal",
    "slime":     "caelora/ground/cs_gnawer_slime",
    "gnawed":    "caelora/ground/cs_gnawed_crystal",
    "shard":     "underdark/materials/ud_shard_gravel",
    "carved":    "caelora/ground/cs_tooth_etched_stone",
    "darkrock":  "underdark/materials/ud_cavern_dark",
    "tunnel":    "underdark/materials/ud_cavern_floor",
    # the Shelves' farms: spore moss and glow lichen under the caps
    "spore":     "underdark/materials/ud_spore_moss",
    "lichen":    "underdark/materials/ud_glow_lichen",
    "fungal":    "underdark/materials/ud_fungal_mat",
    # the Chainwood: roots through everything
    "tangle":    "caelora/ground/cs_root_tangle",
    "rotroot":   "caelora/ground/cs_rot_root",
    # the mats: the weave isn't one thing; vine net where it's newer, rope net where it's thinning toward the edge,
    # glow moss and glowspeck where the under-folk let things grow
    "vine":      "worldtree/ground/wt_vine_net",
    "ropenet":   "caelora/ground/cs_rope_net",
    "glowmoss":  "caelora/ground/cs_glow_moss",
    "speck":     "caelora/ground/cs_glowspeck_earth",
    "rootmoss":  "worldtree/ground/wt_root_moss",
}
EXTRA_MATERIALS = {f"rd_{k}": (f"rd_{k}", _tile(v)) for k, v in GROUNDS.items()}


#: (cx, cy, rx, ry) for each region's ground; the masks feather out over a few tiles
WARRENS = [(150, 28, 16, 12), (184, 18, 14, 11), (212, 44, 16, 13), (178, 60, 15, 12), (140, 62, 13, 11),
           (210, 76, 12, 10), (196, 38, 10, 10), (160, 46, 10, 10), (192, 84, 8, 10), (228, 120, 6, 6)]
HEART = [(108, 22, 17, 14)]
HOLLOW = [(46, 38, 24, 16), (18, 22, 11, 10), (80, 26, 13, 11), (22, 62, 12, 11), (46, 23, 7, 6), (6, 40, 8, 6)]
GLOWCAP = [(56, 86, 32, 18), (94, 74, 15, 12), (26, 80, 8, 7), (56, 112, 40, 16)]
CHAINS = [(190, 120, 44, 28)]


def _blobs(gx, gy, blobs, soft=3.0):
    from tools.bake_ashenvale import smoothstep
    out = np.zeros(np.shape(gx), np.float32)
    for (cx, cy, rx, ry) in blobs:
        d = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
        out = np.maximum(out, 1.0 - smoothstep(1.0 - soft / max(rx, ry), 1.0, d))
    return out


def region_masks(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 1.6)
    return {"warrens": _blobs(wx, wy, WARRENS), "heart": _blobs(wx, wy, HEART), "hollow": _blobs(wx, wy, HOLLOW),
            "glowcap": _blobs(wx, wy, GLOWCAP), "chains": _blobs(wx, wy, CHAINS, 8.0)}


def extra_scores(P, S):
    """Each region lays its own ground and its own roads; nothing on a bridge."""
    from tools.bake_ashenvale import smoothstep
    rd = road_dist(P.gx, P.gy)
    core = smoothstep(-0.6, 0.6, rd)
    over_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    land = (1 - core) * (1 - over_gap)
    path = core * (1 - over_gap)
    R = region_masks(P.gx, P.gy)
    n = P.noise(5.0, "rd_mix", octaves=2)
    m = P.noise(9.0, "rd_mix2", octaves=2)
    a = smoothstep(0.38, 0.62, n)
    b = smoothstep(0.40, 0.60, m)
    ins = inside(P.gx, P.gy)
    out = {}

    def ramp(mask, k=3.2, base=-0.8):
        return (k * mask + base).astype(np.float32)

    # the Warrens: bored rock, chewed crystal through it, slime where they've been lately
    w = R["warrens"] * land
    out["rd_bored"] = ramp(w * (0.55 + 0.45 * (1 - a)))
    out["rd_chewed"] = ramp(w * a * (1 - b), 3.4)
    out["rd_slime"] = ramp(w * a * b, 3.4)
    # the Heart: crystal chewed to grit and crystal still standing
    h = R["heart"] * land
    out["rd_gnawed"] = ramp(h * (0.5 + 0.5 * a), 3.6)
    out["rd_shard"] = ramp(h * (1 - a), 3.6)
    # Wardens' Hollow: carved stone, dark rock where the carving's worn away
    o = R["hollow"] * land
    out["rd_carved"] = ramp(o * (0.6 + 0.4 * (1 - b)), 3.4)
    out["rd_darkrock"] = ramp(o * b * 0.8, 3.2)
    # the Glowcap Shelves: spore moss with glow lichen and fungal mat through it
    g = R["glowcap"] * land
    out["rd_spore"] = ramp(g * (0.6 + 0.4 * a), 3.2)
    out["rd_lichen"] = ramp(g * (1 - a) * b, 3.4)
    out["rd_fungal"] = ramp(g * (1 - a) * (1 - b), 3.2)
    # the Chainwood: tangled root, and rot where the chains have rusted into it
    c = R["chains"] * land * (1 - ins)
    out["rd_tangle"] = ramp(c * (0.6 + 0.4 * a), 3.0)
    out["rd_rotroot"] = ramp(c * (1 - a) * b, 3.2)
    # the tunnels: bare cavern floor anywhere inside the rock that's a road; the Hollow's roads are carved
    out["rd_tunnel"] = ramp(path * ins * (1 - R["hollow"]), 4.0, -0.6)
    out["rd_carved"] = np.maximum(out["rd_carved"], ramp(path * R["hollow"], 4.2, -0.6))
    # any rock floor inside that no region claims is the tunnels' floor, paler than the walls so you can see where
    # you can walk, never root mat
    stray = land * ins * (1 - np.maximum.reduce([R["warrens"], R["heart"], R["hollow"], R["glowcap"]]))
    out["rd_tunnel"] = np.maximum(out["rd_tunnel"], ramp(stray, 3.4))
    # the mats, in big patches: woven root, vine net, root moss; rope net thinning toward the rims; glow moss and
    # glowspeck in clusters
    mats = land * (1 - ins) * (1 - R["chains"]) * (1 - R["glowcap"])
    n3 = P.noise(14.0, "rd_mats", octaves=2)
    n4 = P.noise(3.5, "rd_glow", octaves=2)
    n5 = P.noise(6.0, "rd_rim", octaves=2)
    rf = rock_field(P.gx, P.gy)
    rim = smoothstep(-6.0, -2.5, rf) * (1 - smoothstep(-1.4, -0.4, rf))
    out["rd_vine"] = ramp(mats * smoothstep(0.56, 0.68, n3), 3.2)
    out["rd_rootmoss"] = ramp(mats * (1 - smoothstep(0.30, 0.42, n3)), 3.0)
    out["rd_ropenet"] = ramp(mats * rim * smoothstep(0.42, 0.58, n5), 3.6)
    out["rd_glowmoss"] = ramp(mats * smoothstep(0.70, 0.80, n4), 3.6)
    out["rd_speck"] = ramp(mats * smoothstep(0.60, 0.70, n4) * (1 - smoothstep(0.70, 0.80, n4)), 3.2)
    return out


ISLETS = []
#: glow pools on the Shelves
LAKES = {"pools": [(64, 82, 4, 3, 0.2, 0.4), (98, 72, 3, 2, 0.0, 1.1)]}
DEEP_SHRINK = {"pools": 5.0}
RIVERS = []
FORDS = []
WOODS = []
BELTS = []
CLEARINGS = [
    (210, 170, 8, 6),           # the Hoist Foot's landing
    (30, 166, 7, 6),            # under the Drop
    (118, 176, 12, 9),          # the Rootmat's crossroads
    (118, 196, 5, 4),           # the ladder down
]
#: glow moss on the mats where the under-folk have let it grow ("bluebell"); chewed mat round the burrows ("corrupt")
BLUEBELL_PATCHES = [(100, 160, 6, 4), (140, 178, 5, 3), (24, 176, 5, 3), (196, 188, 4, 3)]
CORRUPT_PATCHES = [(188, 128, 5, 4), (164, 140, 4, 3), (42, 152, 4, 3)]
BURNED_PATCHES = []
PAVED_PATCHES = [(118, 176, 12, 8), (212, 170, 6, 4)]
LUSH = 0.0
DARK_SUPPRESS = 0.6
#: dimmer than the source tiles: there's no sun down here, only the cloud's light from below and what glows
GRADE = (0.92, 0.80)
DROP = None

GAPS = HALLS + [("ell", 214, 170, 4, 3), ("ell", 30, 168, 3, 2), ("ell", 118, 195, 3, 2)]

ROADS = {
    "hoist":     ([(214, 172), (200, 176), (182, 170), (166, 168), (140, 170), (118, 176), (118, 193)], 2.4),
    "catch":     ([(30, 171), (44, 168), (60, 164), (74, 162), (96, 166), (118, 176)], 2.2),
    "shelves":   ([(96, 166), (88, 150), (84, 136), (80, 124), (70, 110), (60, 92), (56, 84)], 2.2),
    "chain":     ([(140, 170), (150, 150), (158, 134), (176, 124), (196, 118), (214, 116), (226, 120)], 2.2),
    "chain_in":  ([(176, 124), (178, 100), (178, 82), (178, 60)], 2.0),
    "warrens":   ([(178, 60), (160, 44), (150, 28), (168, 18), (184, 18), (200, 30), (212, 44), (212, 62),
                   (210, 76), (196, 72), (178, 60)], 1.8),
    "warrens_w": ([(178, 60), (158, 64), (140, 62), (122, 54), (100, 44)], 1.8),
    "heart":     ([(150, 28), (128, 24), (108, 22), (108, 14)], 1.8),
    "heart_s":   ([(108, 22), (102, 40), (100, 44), (96, 62), (94, 74)], 1.8),
    "shelf_up":  ([(94, 74), (76, 80), (56, 84), (34, 80), (26, 80)], 2.0),
    "hollow":    ([(56, 84), (34, 74), (22, 62), (28, 48), (46, 38), (64, 34), (80, 26), (100, 24), (108, 22)], 2.0),
    "hollow_nw": ([(28, 48), (20, 32), (18, 22)], 1.6),
    "west":      ([(28, 48), (14, 42), (1, 40)], 1.8),
}


class _Spec(E.Spec):
    def cliff_raw(self, gx, gy):
        """The rock above: solid wherever the island's insides are, except the halls and the tunnels (the gaps and
        the roads carve it, as they carve any rock)."""
        out = super().cliff_raw(gx, gy)
        gx = np.asarray(gx, float)
        gy = np.asarray(gy, float)
        return np.maximum(out, np.minimum(-interior_raw(gx, gy), 9.0))

    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))

    def fields(self, gx, gy):
        """The ward-hall's pillars were left standing when it was cut, so they stand inside its hollow."""
        f = super().fields(gx, gy)
        gx = np.asarray(gx, float)
        gy = np.asarray(gy, float)
        for (cx, cy, rx, ry, _rot) in PILLARS:
            d = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
            f["cliff"] = np.maximum(f["cliff"], (1.0 - d) * 3.0)
        return f


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=[], woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the people out in the Rootdark (tools/build_rootdark_people.py writes their records); most live in Lanternhang
NPC_POSITIONS = {
    "rd_hoist_hand":    (206, 176),    # the Fields' hoist hand at the bottom, who's never been this far down before
    "rd_catch_keeper":  (38, 172),     # keeps the Catch, sorts what falls through
    "rd_mat_weaver":    (104, 172),    # mends the Rootmat, always
    "rd_capfarmer":     (66, 90),      # farms glowcaps on the Shelves
    "rd_chainwatch":    (198, 124),    # watches the Chainwood
    "rd_warren_scout":  (166, 72),     # an under-folk scout in the Warrens
    "rd_last_warden":   (46, 44),      # the last of the wardens, in the Hollow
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
    ("The Glowcap Shelves", 0, 66, 108, 66, None),
    ("The Chainwood", 142, 90, 94, 60, None),
    ("The Catch", 0, 134, 64, 78, None),
    ("The Rootmat", 64, 124, 108, 88, None),
    ("The Hoist Foot", 172, 148, 64, 64, None),
    ("Wardens' Hollow", 0, 0, 92, 66, None),
    ("The Crystal Heart", 92, 0, 32, 44, None),
    ("The Warrens", 124, 0, 112, 90, None),
]

#: the trees down here: giant mushrooms on the Shelves, roots hanging through the mats elsewhere
TREE_KINDS = {
    "The Glowcap Shelves": [("ud_shroom_canopy", 9), ("ud_shroom_tall_violet", 9), ("cs_lantern_fungus", 6)],
    "The Chainwood": [("sk_trailing_roots", 8)],
    "The Rootmat": [("sk_trailing_roots", 8)],
    "The Catch": [("sk_trailing_roots", 7)],
    "The Hoist Foot": [("sk_trailing_roots", 7)],
    None: [("sk_trailing_roots", 7)],
}
#: no groves inside the rock
NO_TREES = {"Wardens' Hollow", "The Crystal Heart", "The Warrens"}


def _grid():
    ys, xs = np.mgrid[0:H, 0:W]
    return xs + 0.5, ys + 0.5


def drop_mask(L=None):
    return sea(*_grid()) > 0


def on_a_bridge(pad=1.5):
    return bridge_mask(*_grid()) < pad


def inside_mask():
    return inside(*_grid()) > 0.5


def in_a_camp():
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (cx, cy, rx, ry) in [(212, 170, 7, 5), (30, 167, 5, 5), (118, 178, 9, 6), (118, 196, 4, 3), (24, 80, 4, 4),
                             (228, 120, 4, 4), (80, 20, 4, 3), (108, 13, 4, 3), (4, 40, 4, 4)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The underside of Caelora and the rock inside it: root mats hung over open sky on rope, "
                             "and tunnels going up into the dark where the Gnawers have been chewing.",
                             "Caelora - The Rootdark", PORTALS, ARRIVALS, NPC_POSITIONS)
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
    """Any prop in the game: Caelora's and the sky's first, then buildings, then every zone's props folder."""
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


def place_trees(L, seed=9127):
    """Small groves of one kind: giant caps on the Shelves, hanging roots on the mats; none inside the rock."""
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
    ok = ndimage.binary_erosion(L.free_mask & ~inside_mask(), np.ones((5, 5), bool))
    cands = list(zip(*np.nonzero(ok)))
    rnd.shuffle(cands)
    centres, placed = [], 0
    for cy, cx in cands:
        cx, cy = int(cx), int(cy)
        sub = _subzone_at(cx, cy)
        if sub in NO_TREES:
            continue
        gap = 14 if sub == "The Glowcap Shelves" else 24
        if not L.free_mask[cy, cx] or any(math.hypot(cx - px, cy - py) < gap for px, py in centres):
            continue
        kinds = TREE_KINDS.get(sub) or TREE_KINDS[None]
        name, h = kinds[rnd.randrange(len(kinds))]
        trunks = []
        want = rnd.randint(3, 5) if sub == "The Glowcap Shelves" else rnd.randint(2, 3)
        for _ in range(30):
            if len(trunks) >= want:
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
            yy, xx = np.ogrid[0:H, 0:W]
            L.free_mask[(xx - cx) ** 2 + ((yy - cy) / 0.8) ** 2 <= 6.0 ** 2] = False
    for d in L.zone.landmarks:
        ax, ay, w, h = d["anchor_x"], d["anchor_y"], d["width_tiles"], d["height_tiles"]
        L.free_mask[max(0, ay - 1):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.trees_placed = placed
    L.groves = len(centres)


def sprinkle(L):
    """Mats: small caps, root knots, the odd glow lily. Inside: crystal and rubble, chewed boulders in the Warrens."""
    import random
    rnd = random.Random(9131)
    ins = inside_mask()
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    out_kinds = [("ud_shroom_small", 0.012, 16, 2), ("cs_glow_mushrooms", 0.022, 12, 3), ("cs_root_knot", 0.030, 12, 3),
                 ("cs_glow_lilies", 0.036, 8, 2)]
    in_kinds = [("cs_crystal_dark", 0.014, 10, 3),
                ("cs_gnawed_crystal_boulder", 0.028, 10, 3), ("ud_stalagmites", 0.040, 12, 3),
                ("ud_lichen_boulder", 0.050, 8, 3)]
    n = {k[0]: 0 for k in out_kinds + in_kinds}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        for name, upto, cap, h in (in_kinds if ins[y, x] else out_kinds):
            if r < upto:
                if n[name] < cap and L.prop(name, x, y, h, path_dir=_dir(name), solid=False, nudge=0):
                    n[name] += 1
                    L.free_mask[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = False
                break
    L.clutter = tuple(n.values())


CHEST_SPOTS = [(222, 186), (192, 194), (150, 182), (86, 184), (100, 140), (18, 184), (48, 140), (30, 112),
               (88, 108), (30, 72), (64, 72), (16, 28), (84, 30), (68, 46), (118, 30), (136, 20), (192, 14),
               (222, 46), (188, 64), (138, 70), (218, 78), (220, 134), (162, 108), (200, 100)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each lobe's cache (tools/build_rootdark_secrets.py)
COVERS = [("cs_root_knot", 229, 198, 3), ("cs_root_knot", 8, 202, 3), ("cs_root_wall", 174, 199, 5)]

#: what hangs off the mats' edges over the sky: the under-folk's gardens and stores, roots trailing down, and past the
#: Rootmat's south lip the roofs of Lanternhang below. Deco only, over the drop.
HANGING = [
    ("cs_hanging_garden", 70, 182, 5), ("cs_root_cocoon", 64, 150, 5), ("cs_hanging_garden", 168, 156, 5),
    ("cs_root_cocoon", 3, 160, 5), ("cs_hanging_house", 104, 208, 9), ("cs_hanging_house", 134, 209, 8),
    ("cs_root_cocoon", 178, 152, 5), ("sk_root_chunk", 196, 206, 5), ("cs_hanging_garden", 234, 168, 5),
    ("sk_root_chunk", 60, 200, 4), ("cs_root_cocoon", 104, 124, 5), ("cs_hanging_garden", 142, 150, 4),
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
    # ---- the Hoist Foot: the Fields' hoist comes down here; the crate it lowered, the counterweight, a lantern rail
    P("ae_chain_hoist", 220, 162, 7)
    P("cs_rope_rail_lantern", 208, 164, 4, solid=False)
    P("cs_rope_rail_lantern", 208, 180, 4, solid=False)
    P("ft_counterweight", 226, 182, 5)
    P("ae_crystal_crates", 200, 186, 3)
    P("cs_root_arch", 190, 172, 6, road_ok=True)
    # ---- the Catch: the net under the Drop, and everything that's ever come through it, sorted into piles
    P("cs_rope_ladder", 30, 160, 5, solid=False)
    P("sf_scrap_heap", 20, 172, 4)
    P("cs_overturned_cart", 44, 178, 3)
    P("ff_snapped_anchor", 14, 160, 4)
    P("cs_crystal_haul_cart", 46, 156, 3)
    P("cs_hay_cart", 24, 184, 3)
    P("cs_branch_lantern", 40, 164, 5, solid=False)
    # ---- the Rootmat: the crossroads under the great root, the weavers' frames, the ladder down to Lanternhang
    P("cs_root_heart", 118, 150, 9)
    P("cs_root_wall", 100, 146, 6)
    P("cs_root_wall", 136, 146, 6)
    P("cs_branch_lantern", 110, 172, 5, solid=False)
    P("cs_branch_lantern", 126, 172, 5, solid=False)
    P("cs_rope_rail_lantern", 112, 190, 4, solid=False)
    P("cs_rope_rail_lantern", 124, 190, 4, solid=False)
    P("wt_root_offerings", 90, 176, 4)
    P("cs_root_knot", 150, 160, 4)
    P("cs_root_cocoon", 84, 160, 5)
    # ---- the Glowcap Shelves: the farms; shelves of fungus stepping up into the hollow, spore vents, glow pools
    for (x, y) in [(40, 82), (48, 76), (72, 78), (80, 90)]:
        P("ud_fungal_shelf", x, y, 6)
    P("ud_spore_vent", 64, 92, 3, solid=False)
    P("ud_spore_vent", 32, 90, 3, solid=False)
    P("ud_glow_pool", 82, 70, 3, solid=False)
    P("ud_moss_curtain", 92, 66, 6)
    P("cs_glow_moss_curtain", 34, 74, 6)
    P("ud_fungal_node", 100, 80, 4)
    P("cs_lantern_fungus", 44, 104, 6)
    P("cs_lantern_fungus", 76, 112, 6)
    # ---- the Chainwood: the old anchor chains hanging out of the rock, their sockets, the roots grown through
    for (x, y, h) in [(160, 106, 12), (174, 114, 10), (190, 106, 13), (206, 112, 11), (214, 100, 12), (184, 136, 10),
                      (214, 134, 11), (166, 128, 9)]:
        P("sk_sky_chain", x, y, h)
    P("cs_chain_anchor", 196, 132, 5)
    P("cs_chain_pile", 168, 126, 3)
    P("ab_chain_coil", 216, 140, 3)
    P("cs_root_knot", 150, 116, 4)
    P("cs_gnawer_burrow", 222, 112, 3, solid=False)
    P("cs_root_bridge", 186, 98, 6, road_ok=True)
    # ---- the Warrens: burrows, chewed crystal, slime-glazed rock, the Gnawers' piles of what they couldn't eat
    for (x, y) in [(142, 22), (192, 14), (220, 40), (170, 64), (136, 66), (214, 80)]:
        P("cs_gnawer_burrow", x, y, 3, solid=False)
    P("cs_gnawed_crystal_boulder", 160, 30, 4)
    P("cs_gnawed_crystal_boulder", 204, 50, 4)
    P("cs_gnawed_root", 176, 22, 4)
    P("ud_cocooned_shape", 188, 60, 4)
    P("ud_cocooned_shape", 216, 72, 4)
    # ---- the Crystal Heart: the last crystal standing, and what's left of the root that held it
    P("ud_crystal_spire", 100, 18, 7)
    P("ud_crystal_violet", 116, 18, 5)
    P("ud_crystal_cyan", 98, 28, 4)
    P("cs_root_crystal", 118, 28, 5)
    P("cs_crystal_burst", 108, 30, 4)
    # ---- Wardens' Hollow: the ward-hall, carved by people, and empty
    P("wt_root_temple", 46, 29, 12, nudge=1)
    P("ud_statue_armless", 30, 40, 6)
    P("ud_statue_armless", 62, 40, 6)
    P("ud_rune_stone", 46, 46, 4)
    P("ud_fallen_arch", 74, 24, 6)
    P("ud_broken_column", 86, 30, 5)
    P("ud_masonry_rubble", 22, 58, 3)
    P("cs_chained_gate", 20, 24, 5)
    P("ud_arcane_brazier", 38, 46, 4)
    P("ud_arcane_brazier", 54, 46, 4)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: no sun: a vignette, the cloud's light coming up, and spores drifting up past you
SCREEN_SHADE = {"layer": "shade_canopy_dapple", "strength": 0.30}
SCREEN_LIGHT = {"layer": "light_cave_skylight", "strength": 0.16, "breathe": 0.10}
SCREEN_PARTICLES = {"sprites": ["p_seed_glow"], "count": 5, "size": 0.35, "fall": -5, "wind": 4, "sway": 8,
                    "spin": 0}


def generate_rootdark():
    L = build_layout()
    register_baked(L.zone)
    L.zone.shade = dict(SCREEN_SHADE)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
