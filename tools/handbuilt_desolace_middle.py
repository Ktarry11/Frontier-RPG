"""
Hand-built Desolace Middle (220x180), levels 33-37: THE LONG WALK (claude/desolace_brief.md).
Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

A ROAD THE KODO MADE, THAT GOES OUT ONTO THE SALT AND STOPS. For thousands of years the herds walked one line across this country to die in the
Bone Fields, and they've worn it into the ground, sixty paces wide and as deep as a man. Then Death Valley landed across the end of it. The
dead herd still walks. They come down out of the hills, through the Bone Fields and straight on, out over a white salt sea that wasn't there
before, and their bones lie across it nose to tail, closer and closer together, all facing the same way.
(The Barrens already has a Kodo Graveyard, so Desolace's is the Bone Fields.)

    The road in .......... north edge (94,2): down from Desolace North
    The Old Kodo Trail ... the north-east: where the groove comes down out of the hills
    The Bone Fields ...... (156,50): the great graveyard, and the way down under it (156,58)
    Freewater ............ (76,62): the Unclaimed's camp on a spring, the centaur who quit the war
    The Shadowprey Road .. west to the coast (20,96), the town's door, with Maraudine scouts working it
    The Desert Gold ...... (60,124): the superbloom, gold and primrose in the middle of the grey
    Gelkis Village ....... the south-west (46,150): the Gelkis round their stones and drums
    Magram Village ....... the east (194,110): the Magram's stakes and trophies, on the salt's shore
    The Saltglass ........ the whole south-east: white crust cracked into plates, mirror pools and salt pinnacles. The Salt Sink
                           (162,150) goes down under it
    The road south ....... south edge (106,177): on to Desolace South

HARD CONTRACTS (world/portal_manager.py): (94,2) Desolace North, (20,96) Shadowprey Village, (106,177) Desolace South, (162,150) the Salt Sink,
(156,58) the Hollow Below. The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from tools.handbuilt_central_barrens import _gauss
from world.chunk_paths import exists as _chunk_exists  # noqa: E402

BAKED_DIR = "assets/tiles/desolace/baked_middle"
NAME = "Desolace Middle"
W, H = 220, 180
DW = "assets/tiles/deadwind/props/"
SN = "assets/tiles/southern_needles/props/"
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"
DS = "assets/tiles/desolace/props/"
ASP = "assets/tiles/aspen/props/"

DOORS = {(94, 2): ("Desolace North", (94, 5)), (20, 96): ("Shadowprey Village", (23, 96)),
         (106, 177): ("Desolace South", (106, 174)), (162, 150): ("The Salt Sink", (162, 147)),
         (156, 58): ("The Hollow Below: The Ancient Burial Grounds", (156, 61))}
BUILT = {"Desolace North", "Shadowprey Village", "Desolace South", "The Salt Sink",
         "The Hollow Below: The Ancient Burial Grounds"}
PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest in BUILT}
ARRIVALS = [a for xy, (dest, a) in DOORS.items() if dest in BUILT] + [(161, 61)]   # out of the Hollow Below's far end
LATER_PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest not in BUILT}
START = (94, 6)


def coast_x(gy):
    """The grey sea down the west side, with Shadowprey's bay."""
    gy = np.asarray(gy, float)
    return (13.0 + 2.6 * np.sin(0.08 * gy + 1.1) + 1.2 * np.sin(0.27 * gy + 0.4)
            - 4.0 * _gauss(gy, 96, 8) + 5.0 * _gauss(gy, 40, 12) + 4.0 * _gauss(gy, 160, 10))


def sea(gx, gy):
    gx = np.asarray(gx, float)
    return coast_x(gy) - gx


ROADS = {
    # the road down the middle, north to south, along the salt's west shore
    "trail":      ([(94, 2), (96, 20), (102, 38), (108, 54), (112, 72), (112, 92), (108, 112), (104, 132), (102, 152), (106, 177)], 3.2),
    # west to Shadowprey on the coast
    "shadowprey": ([(112, 92), (96, 94), (78, 98), (56, 100), (38, 98), (23, 96)], 3.0),
    # east over the old trail to the Magram
    "magram":     ([(112, 92), (134, 92), (152, 94), (172, 101), (188, 108)], 2.4),
    # up to the Bone Fields
    "bones":      ([(108, 54), (126, 52), (142, 52)], 2.4),
    # south-west to the Gelkis
    "gelkis":     ([(104, 132), (90, 138), (72, 144), (54, 150)], 2.4),
    # a track to the Unclaimed's spring
    "freewater":  ([(102, 38), (90, 48), (80, 58)], 2.0),
}
RIVERS, FORDS, WOODS, BELTS = [], [], [], []
#: the springs the graft didn't swallow: Freewater, the Gelkis', the Magram's, one in the Desert Gold
LAKES = {"spring": [(72, 66, 5, 3, 0.3, 0.4), (40, 156, 4, 3, 0.2, 1.1), (200, 118, 4, 3, 0.6, 2.0), (66, 118, 3, 2, 0.0, 0.7)]}
DEEP_SHRINK = {"spring": 2.6}
S = Shapes(W, H, seed=33)
WALK = [(224, -8), (208, 10), (190, 24), (172, 40), (157, 54), (148, 72), (145, 92), (146, 112), (150, 130), (156, 146), (166, 160)]
TRAIL = S.stroke(WALK[:9], (17, 16, 15, 17, 19, 15, 14, 13, 9), rough=1.4, seed=1)
SALT = S.poly([(122, 128), (128, 120), (142, 117), (156, 119), (172, 124), (186, 130), (198, 134), (204, 146), (240, 146), (240, 200), (122, 200), (118, 168), (116, 150), (118, 138)],
              rough=2.6, seed=2)
PLATES = S.cracked(S.scatter(108, 108, 232, 196, 7.5, seed=3, jitter=0.34), 0.55, wander=0.25, seed=4) & SALT.grow(-1)
POOLS = S.many([S.ell(x, y, a, b, r, 1.0, seed=5 + i) for i, (x, y, a, b, r) in enumerate([(132, 142, 7, 3, 10), (178, 142, 8, 3.4, -8), (142, 160, 9, 3.6, 5), (188, 158, 7, 3, 0), (128, 156, 4, 2, 0)])])
BONEFIELD = S.ell(156, 50, 24, 17, -10, 2.0, seed=12)
HILLS = S.many([S.poly([(-10, -20), (86, -20), (86, 4), (70, 9), (52, 6), (36, 14), (28, 28), (14, 30)], 2.2, seed=13), S.poly([(102, -20), (188, -20), (190, 8), (176, 18), (160, 26), (146, 24), (130, 14), (112, 8), (102, 4)], 2.4, seed=14),
                S.poly([(240, 14), (240, 98), (212, 94), (206, 78), (212, 58), (200, 46), (194, 36), (208, 24)], 2.4, seed=15), S.poly([(240, 122), (240, 150), (214, 148), (212, 130)], 1.8, seed=16),
                S.poly([(20, 200), (18, 170), (40, 172), (66, 166), (92, 172), (96, 200)], 2.2, seed=17), S.poly([(114, 200), (114, 176), (140, 174), (170, 170), (200, 174), (240, 168), (240, 200)], 1.6, seed=18),
                S.ell(40, 78, 9, 7, 10, 1.6, seed=19), S.ell(128, 74, 7, 9, 0, 1.6, seed=20), S.ell(184, 74, 11, 9, 0, 1.8, seed=21), S.ell(56, 40, 8, 6, 0, 1.5, seed=22),
                S.ell(90, 118, 6, 5, 0, 1.4, seed=23), S.ell(172, 88, 6, 4, 0, 1.2, seed=24), S.ell(30, 126, 6, 7, 0, 1.4, seed=25)])
CLEARINGS = [(156, 50, 18, 12), (76, 62, 10, 7), (46, 150, 11, 8), (194, 110, 10, 8), (60, 124, 18, 11), (26, 96, 6, 6)]
BLUEBELL_PATCHES = [(60, 124, 22, 13)]
CORRUPT_PATCHES = []
BURNED_PATCHES, PAVED_PATCHES = [], []
LUSH = 0.0
GAPS = [("ell", 94, 3, 6, 5), ("ell", 22, 96, 6, 5), ("ell", 106, 176, 6, 5), ("ell", 162, 149, 5, 4), ("ell", 76, 62, 9, 7), ("ell", 46, 150, 10, 7), ("ell", 194, 110, 9, 7)]
SPEC = ZoneSpec(NAME, W, H, ROADS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, clearings=CLEARINGS, gaps=GAPS, rock=HILLS - TRAIL.grow(1.5) - BONEFIELD, road_corridor=1.6)


def _herd():
    """The ones that didn't get to the other side. Each lies where it dropped, facing the way it was going, and the last ones all but touch."""
    from tools.terrain_painter import Painter
    pts, out, d, nxt, rnd = Painter.spline(WALK), [], 0.0, 0.0, np.random.default_rng(3)
    start = int(np.argmin(np.hypot(pts[:, 0] - 145, pts[:, 1] - 86)))
    for i in range(start + 1, len(pts)):
        d += float(np.hypot(*(pts[i] - pts[i - 1])))
        if d >= nxt:
            x, y = pts[i] + rnd.uniform(-2.6, 2.6, 2)
            if SPEC.road_dist(np.array([[x]]), np.array([[y]]))[0, 0] < -3 and np.hypot(x - 162, y - 149) > 5.5:
                out.append(("desolace/decals/ds_kodo_bones_%d.png" % (int(rnd.integers(3))), float(x) - 4, float(y) - 4.6, 8, 9.2))
            nxt = d + max(4.6, 13 - d * 0.13)
    return out


def plaza_field(P, wp):
    """No paving out here: the Unclaimed's swept ground round their spring."""
    return P.blob(76, 62, 6, 4, 0.6, wp)


def satyr_field(P, wp):
    """Trodden ground: the Gelkis' and the Magram's camps."""
    return np.maximum(P.blob(46, 150, 9, 6, 0.6, wp), P.blob(194, 110, 8, 6, 0.6, wp))


_DSG = "assets/tiles/desolace/ground/"


def _g(name):
    return (_DSG + name + ".png", 0.5, None, None)


EXTRA_MATERIALS = {
    "ds_warm":     ("ds_ash_warm", _g("ds_ash_warm")),
    "ds_pale":     ("ds_ash_pale2", _g("ds_ash_pale")),
    "ds_crack":    ("ds_ash_cracked2", _g("ds_ash_cracked")),
    "ds_sage":     ("ds_sagebrush", _g("ds_sagebrush")),
    "ds_yellow":   ("ds_yellow_grass", _g("ds_yellow_grass")),
    "ds_pave":     ("ds_desert_pavement", _g("ds_desert_pavement")),
    "ds_bones":    ("ds_bone_dust2", _g("ds_bone_dust")),
    "ds_hooves":   ("ds_hoof_trampled2", _g("ds_hoof_trampled")),
    # the superbloom
    "ds_bgold":    ("ds_bloom_gold", _g("ds_bloom_gold")),
    "ds_bprim":    ("ds_bloom_primrose", _g("ds_bloom_primrose")),
    "ds_bmix":     ("ds_bloom_mixed", _g("ds_bloom_mixed")),
    "ds_bedge":    ("ds_bloom_edge", _g("ds_bloom_edge")),
    "ds_bseed":    ("ds_bloom_seed", _g("ds_bloom_seed")),
    # the salt pan
    "ds_borax":    ("ds_borax_crust", _g("ds_borax_crust")),
    "ds_smud":     ("ds_salt_mud", _g("ds_salt_mud")),
    "ds_mirror":   ("ds_mirror_flat", _g("ds_mirror_flat")),
    "ds_mpools":   ("ds_mirror_pools", _g("ds_mirror_pools")),
    "ds_scliff":   ("ds_salt_cliff", _g("ds_salt_cliff")),
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P.gx, P.gy
    off_road = smoothstep(-0.6, -2.4, road_dist(gx, gy))
    land = 1.0 - smoothstep(-6.0, -2.0, sea(gx, gy))
    k = off_road * land

    def patches(scale, key, lo, hi):
        return smoothstep(lo, hi, P.noise(scale, key, octaves=3))

    def ell(cx, cy, rx, ry):
        return 1.0 - smoothstep(0.75, 1.05, np.hypot((gx - cx) / rx, (gy - cy) / ry))

    def rough(cx, cy, rx, ry, key, amt=0.45):
        """An ellipse whose edge wanders, so the bloom and the pan read as country and not a stamp."""
        warp = amt * (P.noise(7, key, octaves=3) - 0.5) + 0.25 * amt * (P.noise(2.5, key + "f", octaves=2) - 0.5)
        return 1.0 - smoothstep(0.70, 1.0, np.hypot((gx - cx) / rx, (gy - cy) / ry) + warp)

    bloom = np.maximum(rough(60, 124, 26, 16, "dm_bl"), 0.8 * rough(40, 112, 9, 6, "dm_bl2"))
    bloom = np.maximum(bloom, 0.7 * rough(82, 134, 8, 5, "dm_bl3"))
    bloom_core = rough(60, 124, 17, 10, "dm_blc", 0.6)
    pan = np.maximum.reduce([rough(150, 140, 34, 22, "dm_pn"), rough(178, 152, 14, 10, "dm_pn2"),
                             0.85 * rough(126, 150, 10, 7, "dm_pn3")])
    pan_core = rough(150, 140, 22, 14, "dm_pnc", 0.7)
    special = np.maximum(bloom, pan)
    waste = 1.0 - special
    bones = np.maximum(rough(156, 50, 24, 16, "dm_bf"), ell(186, 24, 9, 6))
    springs = np.maximum.reduce([ell(72, 66, 10, 7), ell(40, 156, 8, 6), ell(200, 118, 8, 6)])
    camps = np.maximum(ell(46, 150, 12, 9), ell(194, 110, 11, 8))
    # the old trail: a worn band from the north-east hills down to the Bone Fields and on to the pan
    t = np.clip(((gx - 210) * (156 - 210) + (gy - 8) * (50 - 8)) / ((156 - 210) ** 2 + (50 - 8) ** 2), 0, 1)
    d1 = np.hypot(gx - (210 + t * (156 - 210)), gy - (8 + t * (50 - 8)))
    t2 = np.clip(((gx - 156) * (150 - 156) + (gy - 50) * (130 - 50)) / ((150 - 156) ** 2 + (130 - 50) ** 2), 0, 1)
    d2 = np.hypot(gx - (156 + t2 * (150 - 156)), gy - (50 + t2 * (130 - 50)))
    trail = 1.0 - smoothstep(2.0, 5.0, np.minimum(d1, d2))
    return {
        "ds_warm":   (2.0 * patches(26, "dm_warm", 0.50, 0.62) * waste * k - 0.55).astype(np.float32),
        "ds_pale":   (2.0 * patches(22, "dm_pale", 0.56, 0.68) * waste * k - 0.55).astype(np.float32),
        "ds_crack":  (2.0 * patches(14, "dm_crack", 0.62, 0.74) * waste * k - 0.55).astype(np.float32),
        "ds_sage":   (2.0 * patches(11, "dm_sage", 0.64, 0.75) * waste * k - 0.55).astype(np.float32),
        "ds_pave":   (2.0 * patches(18, "dm_pave", 0.66, 0.78) * waste * k - 0.55).astype(np.float32),
        "ds_yellow": (1.50 * springs * patches(5, "dm_yel", 0.35, 0.55) * k - 0.50).astype(np.float32),
        "ds_bones":  (2.3 * np.maximum(bones * patches(6, "dm_bn", 0.15, 0.40), 0.9 * trail * waste) * k
                      - 0.40).astype(np.float32),
        "ds_hooves": (1.55 * camps * k - 0.50).astype(np.float32),
        # the superbloom: gold at the heart, primrose and mixed through it, seed heads and a ragged edge round it
        "ds_bgold":  (2.1 * bloom_core * patches(7, "dm_bg", 0.35, 0.60) * k - 0.40).astype(np.float32),
        "ds_bprim":  (2.0 * bloom_core * patches(7, "dm_bp", 0.55, 0.72) * k - 0.40).astype(np.float32),
        "ds_bmix":   (1.7 * bloom * k - 0.45).astype(np.float32),
        "ds_bedge":  (1.6 * (bloom - bloom_core).clip(0, 1) * k - 0.25).astype(np.float32),
        "ds_bseed":  (1.8 * bloom * patches(5, "dm_bs", 0.68, 0.80) * k - 0.40).astype(np.float32),
        # the salt pan: white crust everywhere, salt mud round the rim, mirror flats and pools at the heart
        "ds_borax":  (1.8 * pan * land - 0.40).astype(np.float32),
        "ds_smud":   (1.6 * (pan - pan_core).clip(0, 1) * patches(6, "dm_sm", 0.35, 0.60) * land
                      - 0.30).astype(np.float32),
        "ds_mirror": (2.2 * pan_core * patches(9, "dm_mf", 0.45, 0.65) * land - 0.40).astype(np.float32),
        "ds_mpools": (2.3 * pan_core * patches(6, "dm_mp", 0.66, 0.78) * land - 0.40).astype(np.float32),
        # the pan's walls are salt; the rest stay grey
        "ds_scliff": (np.maximum(S["cliff_a"], S["cliff_d"]) + 0.6 * ell(160, 140, 44, 32)
                      - 0.6 * (1 - ell(160, 140, 44, 32))).astype(np.float32),
    }




dress_module(globals(), SPEC, sunk=[(TRAIL, 1.5), (SALT, 0.9)], rock_h=2.6, decals=_herd(),
             ground=[("hooves", ("desolace/ground/ds_hoof_trampled.png", 0.92), TRAIL - SALT, 1.7, 2.0),
                     ("bones", "desolace/ground/ds_bone_dust.png", BONEFIELD, 1.8, 4.0),
                     ("salt", ("shimmering_flats/materials/sf_salt_white.png", 1.0), SALT, 1.9, 2.0),
                     ("plate", ("shimmering_flats/materials/sf_salt_dark.png", 0.72), PLATES, 2.6, 0.2),
                     ("mirror", "desolace/ground/ds_mirror_flat.png", POOLS, 2.8, 1.4),
                     ("shore", "desolace/ground/ds_salt_mud.png", SALT.grow(3.2) - SALT, 1.2, 2.0)])

NPC_POSITIONS = {
    "dm_unclaimed_elder": (74, 58),
    "dm_unclaimed_scout": (84, 60),
    "dm_unclaimed_herbalist": (70, 70),
    "dm_unclaimed_smith": (82, 68),
    "dm_unclaimed_water_keeper": (66, 64),
    "dm_unclaimed_guard": (88, 52),
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(162, 150): ("ent_salt_sinkhole", 8, 6),
         (156, 58): ("ent_burial_barrow", 8, 6)}        # the Hollow Below: under the oldest graves, south of the ring

SUBZONES = [
    ("The Long Grey", 0, 0, 220, 180, "Desolace Middle"),
    ("The Old Kodo Trail", 160, 0, 60, 34, None),
    ("The Bone Fields", 130, 28, 54, 40, None),
    ("Freewater", 60, 48, 34, 30, None),
    ("The Shadowprey Road", 14, 86, 96, 20, None),
    ("The Desert Gold", 32, 108, 58, 32, None),
    ("Gelkis Village", 22, 136, 48, 34, None),
    ("Magram Village", 172, 92, 48, 34, None),
    ("The Saltglass", 114, 120, 82, 44, None),
]

TREES = {
    "big":   [(DS + "ds_dead_mesquite.png", 6), (DW + "dw_dead_tree.png", 4)],
    "mid":   [(DS + "ds_dead_mesquite.png", 5), (DS + "ds_creosote.png", 4), (DS + "ds_desert_holly.png", 3)],
    "small": [(DS + "ds_creosote.png", 3), (SN + "sn_desert_sage.png", 3), (DS + "ds_desert_holly.png", 2)],
    "woods": [(DW + "dw_dead_tree.png", 6)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The old kodo trail runs down the middle of the grey. Their bones lie where they "
                             "fell, and lately something walks the trail that has no weight to it.",
                             "Kalimdor - Desolace", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, NPC_POSITIONS.values())
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    open_ground(L)
    E.scatter_trees(L, TREES, seed=8201, spacing=10.5, grove_keep=0.2)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


#: kept clear of trees: the camps, the doors, the Bone Fields, the bloom and the pan
NO_TREES = [(156, 50, 20, 13), (76, 62, 11, 8), (46, 150, 12, 9), (194, 110, 11, 9), (150, 140, 30, 19),
            (60, 124, 20, 12), (94, 6, 6, 6), (24, 96, 7, 6), (106, 172, 6, 6), (176, 152, 14, 10)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Ground clutter: grey stones and old bones along the trail. Less is more."""
    import random
    rnd = random.Random(8203)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"stones": 0, "bones": 0, "split": 0, "skull": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["stones"] < 14 and r < 0.012:
            n["stones"] += bool(L.prop("asp_boulder", x, y, 2, path_dir=ASP, solid=False, nudge=0))
        elif n["bones"] < 14 and r < 0.022:
            n["bones"] += bool(L.prop("sn_rib_bones", x, y, 3, path_dir=SN, solid=False, nudge=0))
        elif n["split"] < 8 and r < 0.028:
            n["split"] += bool(L.prop("asp_boulder_split", x, y, 2, path_dir=ASP, solid=False, nudge=0))
        elif n["skull"] < 8 and r < 0.032:
            n["skull"] += bool(L.prop("sn_kodo_skull", x, y, 3, path_dir=SN, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (40, 40), (130, 14), (206, 60), (170, 84), (140, 104), (96, 120), (32, 116), (24, 170), (70, 168),
    (126, 164), (196, 166), (206, 136), (56, 84),
]


def chests(L):
    z = L.z
    for (x, y) in CHEST_SPOTS:
        best = min(((dx * dx + dy * dy, x + dx, y + dy) for dx in range(-6, 7) for dy in range(-6, 7)
                    if z.is_walkable(x + dx, y + dy) and z.collision_layer[y + dy][x + dx] is None),
                   default=None)
        if best:
            L.chest(best[1], best[2])


def dress(L):
    P = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DS, **kw)       # noqa: E731
    D = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DW, **kw)       # noqa: E731
    S = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=SN, **kw)       # noqa: E731
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)       # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)      # noqa: E731

    # ---- the road in from the north, and the road out south
    C("ent_gate_kodo_tusks", 94, 6, 7, solid=False, road_ok=True)
    C("ent_gate_kodo_tusks", 106, 173, 7, solid=False, road_ok=True)
    P("ds_watch_post", 100, 12, 6, solid="core", nudge=8)
    # ---- the Old Kodo Trail: cairns the herds' keepers left along it, and the first bones
    P("ds_spirit_cairn", 200, 14, 4, solid="core", nudge=6)
    P("ds_spirit_cairn", 184, 28, 4, solid="core", nudge=6)
    P("ds_kodo_spine", 192, 22, 4, solid="core", nudge=6)
    P("ds_spirit_cairn", 168, 40, 4, solid="core", nudge=6)
    # ---- the Bone Fields: the great graveyard
    P("ds_kodo_ribcage", 150, 44, 7, solid="core", nudge=6)
    P("ds_kodo_ribcage", 166, 56, 6, solid="core", nudge=6)
    P("ds_kodo_skull_giant", 158, 40, 6, solid="core", nudge=6)
    P("ds_kodo_skull_giant", 142, 56, 5, solid="core", nudge=6)
    P("ds_kodo_spine", 170, 46, 5, solid="core", nudge=6)
    P("ds_kodo_spine", 146, 62, 4, solid="core", nudge=6)
    P("ds_kodo_ribcage", 138, 38, 5, solid="core", nudge=6)
    P("ds_horn_ring", 156, 50, 5, solid="core", nudge=6)
    P("ds_burial_marker", 164, 38, 5, solid="core", nudge=6)
    P("ds_kodo_skull_giant", 172, 62, 4, solid="core", nudge=6)
    S("sn_kodo_skull", 146, 64, 3, solid="core")
    S("sn_kodo_skull", 136, 48, 3, solid="core")
    # ---- Freewater: the Unclaimed's camp on the spring
    P("ds_unclaimed_tent", 70, 56, 6, solid="core", nudge=8)
    P("ds_unclaimed_tent", 86, 64, 6, solid="core", nudge=8)
    P("ds_unclaimed_tent", 64, 70, 5, solid="core", nudge=8)
    P("ds_earthmother_shrine", 78, 54, 5, solid="core", nudge=8)
    P("ds_desert_spring", 78, 72, 3, solid="core", nudge=8)
    P("ds_water_trough", 66, 62, 3, solid="core", nudge=8)
    P("ds_jars_baskets", 84, 72, 3, solid="core", nudge=8)
    P("ds_watch_post", 92, 50, 6, solid="core", nudge=8)
    # ---- the Shadowprey Road: the gate to the village on the coast, a cairn halfway
    C("ent_gate_kodo_tusks", 26, 96, 7, solid=False, road_ok=True)
    D("dw_warning_cairn", 64, 96, 4, solid="core")
    S("sn_kodo_skull", 46, 104, 3, solid="core")
    # ---- the Desert Gold: the superbloom, phacelia and gold among a few Joshua trees
    P("ds_joshua_tall", 48, 116, 6, solid="core")
    P("ds_joshua_stand", 74, 130, 6, solid="core")
    P("ds_joshua_short", 56, 134, 4, solid="core")
    P("ds_joshua_short", 72, 114, 4, solid="core")
    for (x, y) in ((54, 120), (64, 128), (60, 116), (68, 124), (50, 128), (44, 124), (78, 122)):
        P("ds_desert_gold" if (x + y) % 2 else "ds_phacelia", x, y, 2, solid=False)
    # ---- Gelkis Village: drums and standing stones round their spring
    P("ds_gelkis_stones", 46, 146, 6, solid="core", nudge=8)
    P("ds_gelkis_totem", 38, 142, 6, solid="core", nudge=8)
    P("ds_gelkis_drum", 54, 156, 4, solid="core", nudge=8)
    P("ds_gelkis_totem", 58, 144, 5, solid="core", nudge=8)
    B("moj_tent_medium", 30, 152, 6, solid="core", nudge=8)
    B("moj_tent_small", 50, 164, 5, solid="core", nudge=8)
    # ---- Magram Village: stakes, trophies and banners
    P("ds_magram_banner", 190, 104, 6, solid="core", nudge=8)
    P("ds_magram_trophies", 200, 108, 5, solid="core", nudge=8)
    P("ds_magram_stakes", 184, 116, 4, solid="core", nudge=8)
    P("ds_magram_stakes", 206, 116, 4, solid="core", nudge=8)
    P("ds_magram_banner", 196, 122, 5, solid="core", nudge=8)
    B("moj_tent_medium", 204, 100, 6, solid="core", nudge=8)
    B("moj_tent_small", 186, 98, 5, solid="core", nudge=8)
    # ---- the Saltglass: salt pinnacles standing out of the pan, and a ghost kodo's bones where it lost its way
    for (x, y, h) in ((136, 132, 6), (166, 134, 7), (142, 150, 5), (172, 146, 5), (130, 144, 4), (158, 128, 5),
                      (182, 156, 6)):
        P("ds_salt_pinnacles", x, y, h, solid="core")
    P("ds_kodo_ribcage", 128, 134, 5, solid="core")
    P("ds_kodo_skull_giant", 174, 134, 4, solid="core")


def register_baked(zone):
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_desolace_middle():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
