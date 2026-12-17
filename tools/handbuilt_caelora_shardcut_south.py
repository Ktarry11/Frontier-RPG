"""
Hand-built South Shardcut (200x150), levels 13-17: the short arm of the quarry gorge, out of Low Hoist and on to the
Lenswold (docs/shardcut_brief.md).

Kyle, 29 Nov 2026: "Crystal quarries", "Mining camp", the Gnawers, bandits and elementals, "Deep gorge", "kind of like
an L shape", "you enter from the top and it leads to Lenswold from the bottom with the town in the middle", "cut this
zone in half through a town hub", and "there should be some difference between north an south, a hue shift, gemstone
difference". The north is sapphire; the south is AMETHYST AND ROSE QUARTZ, its ground, its cliffs and its chasm.

The gorge comes out of Low Hoist on the west, runs east along the short arm and turns south for the mouth. Ledges step
down both walls to the chasm's edge (RIDGES, cut by every path down), two bridges cross it, and down the Brightvein the
seam is richest and the Gnawers have broken in.

    The South Rim ......... the west, out of Low Hoist: the abandoned workings, the bandits' lookouts (13-14)
    The Splitstone Camp ... the north rim: the bandit crews' own camp in the old cutting sheds (14-15)
    The Brightvein ........ the east: the seam's richest walls, the Gnawers' burrows; the Seam Heart's mouth (15-16)
    Hoistfall ............. the bottom: the gorge's mouth and the bridge on to the Lenswold (16-17)

HARD CONTRACTS (world/portal_manager.py)
  portals  Low Hoist (1,40), back into town; the Lenswold (152,148), over Hoistfall's bridge; the Seam Heart (186,96);
           the Lapidary (110,56), the crews' blast hole in the gorge's north wall under the Splitstone Camp (17 Dec 2026)
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_shardcut_south"
NAME = "The South Shardcut"
W, H = 200, 150
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
GEM = "assets/tiles/caelora/gems/"
_DIRS = (CSP, GEM, SKP, BLD)

PORTALS = {(1, 40): "Low Hoist", (152, 148): "The Lenswold", (186, 96): "The Seam Heart",
           (110, 56): "The Lapidary"}
ARRIVALS = [(5, 40), (152, 144), (183, 96), (110, 52)]
LATER_PORTALS = {}
START = (5, 40)

# ---------------------------------------------------------------- the island and the gorge
#: the island: the short arm running east from Low Hoist, then bending south for the mouth
ISLAND = [(4, 14), (40, 8), (90, 10), (140, 14), (178, 26), (196, 56), (194, 100), (182, 132), (166, 146), (138, 146),
          (122, 128), (104, 116), (70, 114), (36, 108), (8, 96), (2, 60)]
#: the gorge: a chasm open to the sky, east along the arm and round the bend
SPINE = [(24, 60), (60, 58), (100, 64), (136, 72), (160, 94), (156, 124)]
GORGE_HW = 8.0
ISLETS_POLY = []
LOBES = [
    ([(60, 0), (70, 1), (72, 8), (64, 11), (58, 7)], 0.4),
    ([(190, 112), (197, 108), (199, 118), (193, 122)], 0.4),
    ([(110, 120), (118, 118), (122, 126), (114, 130), (108, 126)], 0.4),
    ([(12, 106), (20, 104), (24, 112), (16, 116), (10, 112)], 0.4),
]
NECKS = [
    ([(64, 14), (64, 6)], 1.3),
    ([(186, 112), (194, 114)], 1.3),
    ([(112, 114), (114, 122)], 1.3),
    ([(20, 98), (17, 108)], 1.3),
]
#: the bridges: out to the Lenswold at the bottom, and two across the gorge
BRIDGES = [
    ([(0, 40), (7, 40)], 2.4),          # in from Low Hoist's east gate: the gate stood alone over the drop without it
    ([(152, 140), (152, 150)], 2.8),
    ([(80, 46), (80, 72)], 2.0),
    ([(144, 102), (172, 96)], 2.0),
]
MESAS = []
LINKS = []


def _reach_in(spans, by=4.0):
    out = []
    for pts, hw in spans:
        (ax, ay), (bx, by_) = pts[0], pts[-1]
        dx, dy = bx - ax, by_ - ay
        n = max(1e-6, (dx * dx + dy * dy) ** 0.5)
        ux, uy = dx / n, dy / n
        a = (ax, ay) if ax <= 0 or ay <= 0 else (ax - ux * by, ay - uy * by)
        b = (bx, by_) if bx >= W - 1 or by_ >= H - 1 else (bx + ux * by, by_ + uy * by)
        out.append(([a] + list(pts[1:-1]) + [b], hw))
    return out


BRIDGES = _reach_in(BRIDGES)


def _wob(gx, gy, amp=1.0):
    """Quarried rock: blocky, with a long-wave wobble."""
    return amp * (1.4 * _puff(gx, gy, 2.3) + 0.5 * np.sin(0.37 * gx + 0.31 * gy) + 0.4 * np.sin(0.69 * gy - 0.33 * gx))


def _warp(gx, gy, amp):
    return (gx + amp * _fbm(gx, gy, 1.7) + 0.5 * amp * _puff(gx, gy, 2.5),
            gy + amp * _fbm(gx, gy, 3.1) + 0.5 * amp * _puff(gx, gy, 4.3))


def _rock_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 2.0)
    c = _poly(wx, wy, ISLAND) + _wob(gx, gy)
    c = np.maximum(c, -(_seg_dist(gx, gy, SPINE) - GORGE_HW - 0.7 * _wob(gx, gy, 0.8)))
    for P in ISLETS_POLY:
        c = np.minimum(c, _poly(wx, wy, P) + _wob(gx, gy, 0.6))
    for pts, amp in LOBES:
        c = np.minimum(c, _poly(gx, gy, pts) + _wob(gx, gy, amp))
    for pts, hw in NECKS:
        c = np.minimum(c, _seg_dist(gx, gy, pts) - hw)
    return c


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


def _sea_exact(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum(rock_field(gx, gy), bridge_mask(gx, gy) + 0.1 * _fbm(gx, gy, 1.0))
    edge = np.maximum.reduce([-0.5 - gx, gx - (W - 0.5), -0.5 - gy, gy - (H - 0.5)])
    return np.maximum(land, edge * 3.0)


def sea(gx, gy):
    return _sample(_cached("sea", _sea_exact), gx, gy)


#: Kyle, 29 Nov 2026: "For the chasm we can do the gilded canopy trick but with crystals" (tools/make_gemstone_backdrop.py):
#: the gorge's crystal floor far below, two looser layers of spires rising toward you, violet haze between
SKY = {"side_drop": 4.0, "side_dark": 0.86, "side_col": (18, 6, 28), "lip_light": 30.0, "layers": [
    {"name": "gem_s_far", "tiles": 9, "parallax": 0.22, "drift": 0.0, "mist": 0.18},
    {"name": "gem_s_mid", "tiles": 13, "parallax": 0.42, "drift": 0.0, "mist": 0.08},
    {"name": "gem_s_near", "tiles": 19, "parallax": 0.62, "drift": 0.0},
], "sun": 0.14, "underside": 4.0}


def plaza_field(P, wp):
    """The bridges (the "plaza" layer), over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


ISLETS = []
#: a violet pool on the rim, a flooded cutting shed's sump, a pool at the mouth
LAKES = {"pools": [(40, 28, 4, 2, 0.0, 0.5), (110, 30, 3, 2, 0.3, 1.1), (136, 132, 3, 2, 0.0, 1.9)]}
DEEP_SHRINK = {"pools": 5.0}
RIVERS = []
FORDS = []
WOODS = []
BELTS = []
CLEARINGS = [
    (6, 40, 7, 5),              # in from Low Hoist
    (110, 26, 14, 8),           # the Splitstone Camp
    (182, 96, 6, 5),            # the Seam Heart's mouth
    (152, 140, 7, 5),           # Hoistfall's bridgehead
]
#: violet crystal patches on the rims, the Gnawers' chewings down the Brightvein, the bandits' burned sheds, paving at
#: the bridgeheads
BLUEBELL_PATCHES = [(30, 84, 7, 5), (60, 26, 6, 4), (176, 50, 6, 4)]
CORRUPT_PATCHES = [(176, 84, 7, 5), (170, 112, 6, 4), (186, 72, 5, 4)]
BURNED_PATCHES = [(102, 22, 6, 4), (124, 34, 5, 3)]
PAVED_PATCHES = [(6, 40, 4, 3), (152, 140, 4, 3)]
LUSH = 0.15
GRADE = None
DROP = None

GAPS = [("ell", 5, 40, 4, 3), ("ell", 152, 144, 4, 3), ("ell", 186, 96, 3, 2)]


def _offset(pts, d):
    out = []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        a = pts[max(0, i - 1)]
        b = pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = max(1e-6, (dx * dx + dy * dy) ** 0.5)
        out.append((x - dy / L * d, y + dx / L * d))
    return out


#: the ledge steps: a cliff 19 out from the gorge's middle on each side, from the arm's start round to the mouth
#: no ledge cliffs (Kyle, 29 Nov 2026): the stepped walls read as ghost strips across the ground, not cliffs. The
#: gorge and its bridges carry the map; the old ledge lines keep a scatter of spoil and cut stone instead
RIDGES = []
LEDGE_PROPS = [('cs_spoil_pile', 40, 44, 3), ('cs_cut_block_stack', 84, 44, 3), ('cs_gnawed_crystal_boulder', 120, 54, 4), ('cs_spoil_pile', 44, 78, 3), ('cs_cut_block_stack', 94, 78, 3), ('cs_gnawed_crystal_boulder', 138, 110, 4)]

#: the paths: round both rims from Low Hoist, down each wall by paths that cut the ledge cliffs, over the two bridges,
#: and down to Hoistfall
ROADS = {
    "in":          ([(5, 40), (14, 40)], 2.4),
    "north_rim":   ([(14, 40), (22, 26), (62, 22), (106, 28), (151, 40), (178, 60), (190, 82), (188, 96)], 2.2),
    "south_rim":   ([(14, 40), (10, 62), (26, 94), (58, 92), (94, 97), (121, 102), (130, 116), (140, 132),
                     (152, 140)], 2.2),
    "north_ledge": ([(30, 48), (61, 46), (102, 52), (141, 61), (168, 88)], 2.0),
    "south_ledge": ([(30, 72), (59, 70), (98, 76), (131, 83), (146, 100), (144, 122)], 2.0),
    "west_end":    ([(14, 40), (22, 50), (30, 48)], 1.8),
    "west_end_s":  ([(10, 62), (22, 70), (30, 72)], 1.8),
    "cross_80":    ([(80, 24), (80, 94)], 2.0),
    "down_n":      ([(106, 28), (110, 42), (116, 54)], 1.8),
    "down_s":      ([(58, 92), (56, 82), (56, 72)], 1.8),
    "cross_bend":  ([(140, 104), (176, 92)], 2.0),
    "down_e":      ([(178, 60), (170, 74), (168, 88)], 1.8),
    "mouth":       ([(144, 122), (150, 132), (152, 144)], 2.2),
    "mouth_e":     ([(168, 88), (170, 110), (164, 126), (154, 136)], 2.0),
    "camp":        ([(106, 28), (110, 26)], 2.0),
}


class _Spec(E.Spec):
    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: a few people out along the short arm (the Shardcut's people builder writes them)
NPC_POSITIONS = {
    "ss_rim_scout":      (30, 32),     # a scout on the South Rim, watching the bandits' lookouts
    "ss_shed_keeper":    (96, 40),     # an old cutter whose sheds the Splitstone crews took
    "ss_seam_warden":    (180, 72),    # the last warden at the Brightvein
    "ss_bridge_keeper":  (146, 136),   # Hoistfall's bridge keeper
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
    ("The South Rim", 0, 0, 90, 150, None),
    ("The Splitstone Camp", 90, 0, 60, 50, None),
    ("The Brightvein", 130, 40, 70, 80, None),
    ("Hoistfall", 120, 112, 80, 38, None),
]

#: violet crystal trees on the rims, silver ones at the mouth, sick ones down the Brightvein where the Gnawers have been
TREE_KINDS = {
    "The South Rim": [("cs_crystal_tree_violet", 7), ("cs_rose_sapling", 5)],
    "The Splitstone Camp": [("cs_amethyst_tree", 6)],
    "The Brightvein": [("cs_amethyst_tree", 6)],
    "Hoistfall": [("cs_rose_sapling", 5), ("cs_crystal_tree_violet", 7)],
    None: [("cs_crystal_tree_violet", 7)],
}


def _grid():
    ys, xs = np.mgrid[0:H, 0:W]
    return xs + 0.5, ys + 0.5


def drop_mask(L=None):
    return sea(*_grid()) > 0


def on_a_bridge(pad=1.5):
    return bridge_mask(*_grid()) < pad


#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear of trees, with its cover in front
HIDDEN_DOOR = (9, 17)


def in_a_camp():
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (cx, cy, rx, ry) in [(HIDDEN_DOOR[0], HIDDEN_DOOR[1] - 1, 4, 4), (6, 40, 6, 5), (112, 28, 14, 9), (184, 96, 5, 4), (152, 140, 6, 5)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def _gate_lanes():
    """The road from each gate to where you arrive. The drop must never cut it: it took the two tiles before a gate
    at the map's edge, the gate was left alone in the void, and seal_unreachable walled it up (qa_portals)."""
    keep = set()
    for (px, py), (ax, ay) in zip(PORTALS, ARRIVALS):
        steps = max(abs(ax - px), abs(ay - py), 1)
        for i in range(steps + 1):
            cx, cy = round(px + (ax - px) * i / steps), round(py + (ay - py) * i / steps)
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    keep.add((cx + dx, cy + dy))
    return keep


def open_the_drop(L):
    z = L.z
    lanes = _gate_lanes()
    for y, x in zip(*np.nonzero(drop_mask(L))):
        if (int(x), int(y)) in lanes:
            continue
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The short arm of the quarry gorge, where the seam runs amethyst: the bandit crews' sheds, "
                             "the Brightvein's richest walls, and the mouth down to the Lenswold.",
                             "Caelora - The Shardcut", PORTALS, ARRIVALS, NPC_POSITIONS)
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


def _dir(name):
    for d in _DIRS:
        if os.path.exists(f"{d}{name}.png"):
            return d
    raise FileNotFoundError(name)


def place_trees(L, seed=7921):
    """A few small groves of one kind on the rims; the ledges and the haul road are working stone, almost bare."""
    import math
    import random
    from scipy import ndimage
    rnd = random.Random(seed)
    yy, xx = np.mgrid[0:H, 0:W]
    for d in L.zone.landmarks:                  # props don't overlap: no crown over a prop already placed
        ax, ay, w, h = d["anchor_x"], d["anchor_y"], d["width_tiles"], d["height_tiles"]
        L.free_mask[max(0, ay - 2):ay + h + 6, max(0, ax - 4):ax + w + 4] = False
    for pts, hw in NECKS:
        L.free_mask[_seg_dist(xx + 0.5, yy + 0.5, pts) < hw + 3.5] = False
    ok = ndimage.binary_erosion(L.free_mask, np.ones((5, 5), bool))
    cands = list(zip(*np.nonzero(ok)))
    rnd.shuffle(cands)
    centres, placed = [], 0
    for cy, cx in cands:
        cx, cy = int(cx), int(cy)
        if not L.free_mask[cy, cx] or any(math.hypot(cx - px, cy - py) < 32 for px, py in centres):
            continue
        kinds = TREE_KINDS.get(_subzone_at(cx, cy)) or TREE_KINDS[None]
        name, h = kinds[rnd.randrange(len(kinds))]
        trunks = []
        for _ in range(30):
            if len(trunks) >= rnd.randint(3, 5):
                break
            ang, rr = rnd.uniform(0, 6.283), rnd.uniform(0.0, 4.0)
            tx, ty = int(round(cx + rr * math.cos(ang))), int(round(cy + 0.75 * rr * math.sin(ang)))
            if not (2 <= tx < W - 2 and 2 <= ty < H - 2) or not L.free_mask[ty, tx]:
                continue
            if any(math.hypot(tx - ax, ty - ay) < 2.6 for ax, ay in trunks):
                continue
            if L.prop(name, tx, ty, h + rnd.choice((-1, 0, 0, 1)), path_dir=_dir(name), solid="core", nudge=0):
                trunks.append((tx, ty))
        if len(trunks) >= 3:
            centres.append((cx, cy))
            placed += len(trunks)
            yy, xx = np.ogrid[0:H, 0:W]
            L.free_mask[(xx - cx) ** 2 + ((yy - cy) / 0.8) ** 2 <= 7.0 ** 2] = False
    for d in L.zone.landmarks:                  # and nothing sprinkled later under a crown
        ax, ay, w, h = d["anchor_x"], d["anchor_y"], d["width_tiles"], d["height_tiles"]
        L.free_mask[max(0, ay - 1):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.trees_placed = placed
    L.groves = len(centres)


def sprinkle(L):
    """Cut crystal, split rock, quarry blocks and spoil on the working ground; nothing on the paths."""
    import random
    rnd = random.Random(7923)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("cs_gem_rose_bed", 0.012, 14, 2), ("cs_gem_amethyst_spires", 0.018, 10, 3),
             ("cs_gem_lilac_fan", 0.024, 10, 3), ("cs_spoil_pile", 0.032, 12, 2),
             ("cs_gnawed_crystal_boulder", 0.036, 6, 3), ("sk_boulder", 0.042, 12, 2)]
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


CHEST_SPOTS = [(40, 14), (130, 18), (186, 42), (42, 102), (110, 108), (176, 130), (70, 34), (96, 88)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each lobe's cache (a later secrets builder)
COVERS = [("cs_crystal_winch", 65, 4, 4), ("cs_toppled_tower", 195, 115, 5), ("cs_crystal_burst", 115, 126, 4),
          ("cs_collapsed_leanto", 17, 111, 3)]


def dress(L):
    L.prop("cs_split_outcrop", HIDDEN_DOOR[0], HIDDEN_DOOR[1] + 2, 6, path_dir=CSP, solid="core", nudge=0)
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)
    for (n, x, y, h) in LEDGE_PROPS:                    # what's left on the old ledge lines
        P(n, x, y, h)

    for (n, x, y, h) in COVERS:
        P(n, x, y, h, nudge=0)
    # ---- the South Rim: the abandoned workings, the bandits' lookouts
    P("cs_open_watchtower", 40, 100, 8)
    P("cs_cottage_ruin", 46, 30, 5)
    P("cs_crystal_saw_frame", 66, 36, 5)
    P("cs_torn_standard", 20, 86, 4)
    P("cs_salvage_pile", 74, 102, 3)
    # ---- the Splitstone Camp: the old cutting sheds, the crews' tents and their stolen crystal
    P("cs_salvage_workshop", 100, 18, 8)
    P("cs_stilt_bunkhouse", 122, 20, 5)
    P("cs_bandit_tarp_tent", 104, 36, 3)
    P("ae_crystal_crates", 118, 34, 3)
    P("cs_torn_standard", 128, 28, 4)
    P("cs_camp_kettle", 112, 30, 2, solid=False)
    # ---- the Brightvein: the richest walls, the Gnawers' burrows, the Seam Heart's mouth
    P("cs_gem_amethyst_pillar", 178, 50, 6)
    P("cs_gem_amethyst_pillar", 188, 66, 6)
    P("cs_gnawer_burrow", 176, 84, 3, solid=False)
    P("cs_gnawer_burrow", 172, 110, 3, solid=False)
    P("cs_gnawed_root", 186, 78, 4)
    P("cs_crystal_burst", 160, 66, 4)
    # ---- Hoistfall: the bridgehead on to the Lenswold
    P("sk_lantern_pillar", 148, 138, 4, solid=False)
    P("sk_lantern_pillar", 156, 138, 4, solid=False)
    P("cs_capital_milestone", 144, 130, 3)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: crystal dust hanging in the light
SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.12, "breathe": 0.08}
SCREEN_PARTICLES = {"sprites": ["p_mote_arcane"], "count": 6, "size": 0.4, "fall": -2, "wind": 6, "sway": 8,
                    "spin": 0}


def generate_shardcut_south():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
