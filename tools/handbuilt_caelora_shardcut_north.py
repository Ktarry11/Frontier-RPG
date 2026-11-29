"""
Hand-built North Shardcut (150x200), levels 9-13: the long arm of the quarry gorge, the start route's parallel road from
the Shattered Reaches (docs/shardcut_brief.md).

Kyle, 29 Nov 2026: "Crystal quarries", "Mining camp", the Gnawers, bandits and elementals, "Deep gorge", "kind of like
an L shape", and then "cut this zone in half through a town hub ... lower level in the north and higher level in the
south". The L is three maps: this, the long arm; Low Hoist, the town at the corner; and the South Shardcut, the short
arm out to the Lenswold.

One tall island split down the middle by the gorge, a chasm open to the sky below. Ledges step down both walls to its
edge (each wall's step a long cliff, RIDGES, that every path down cuts a stair through), two bridges cross it, and the
middle bridge has fallen, so that crossing means going round. In at the top on the bridge from the Reaches, out at the
bottom to Low Hoist.

    The North Rim ........ the top: the bridgehead from the Reaches and the Cutters' Post, the lift heads (9-10)
    The Cutting Ledges ... the east wall: the worked ledges, the quarry faces, the cutting crews (10-11)
    The Spoil Heaps ...... the west wall: waste rock and the elementals the cutting woke (11-12)
    The Haul Road ........ the bottom: the old haul road down to Low Hoist, the Splitstone crews preying on the carts;
                           the Old Workings' door (12-13)

HARD CONTRACTS (world/portal_manager.py)
  portals  the Shattered Reaches (75,1), up the bridge at the top; Low Hoist (75,198), down the haul road at the
           bottom; the Old Workings (26,160)
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_shardcut_north"
NAME = "The North Shardcut"
W, H = 150, 200
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
GEM = "assets/tiles/caelora/gems/"
_DIRS = (CSP, GEM, SKP, BLD)

PORTALS = {(75, 1): "The Shattered Reaches", (75, 198): "Low Hoist", (26, 160): "The Old Workings"}
ARRIVALS = [(75, 5), (75, 194), (29, 160)]
LATER_PORTALS = {}
START = (75, 5)

# ---------------------------------------------------------------- the island and the gorge
#: the island: wider at the top where the rim is, the long arm narrowing toward the corner at the bottom
ISLAND = [(34, 6), (60, 3), (92, 3), (118, 8), (130, 30), (128, 70), (132, 110), (126, 150), (118, 186), (98, 198),
          (54, 198), (32, 186), (22, 150), (18, 110), (22, 70), (20, 30)]
#: the gorge: a chasm open to the sky down the middle, from below the rim to above the haul road
SPINE = [(76, 26), (72, 60), (78, 100), (74, 140), (76, 170)]
GORGE_HW = 8.0
#: islets of spoil fallen into the gorge and caught; and the lobes off the outer edge, each with a cache
ISLETS_POLY = []
LOBES = [
    ([(128, 46), (138, 42), (142, 50), (136, 56), (128, 54)], 0.5),
    ([(6, 92), (12, 86), (18, 92), (14, 100), (7, 100)], 0.5),
    ([(132, 128), (140, 124), (145, 132), (138, 138)], 0.4),
    ([(36, 192), (44, 190), (47, 197), (40, 199), (34, 197)], 0.4),
]
NECKS = [
    ([(122, 48), (132, 49)], 1.4),
    ([(22, 93), (12, 93)], 1.4),
    ([(126, 130), (134, 131)], 1.3),
    ([(46, 186), (41, 192)], 1.3),
]
#: the bridges: in from the Reaches at the top, and two across the gorge (the middle one fell)
BRIDGES = [
    ([(75, 0), (75, 9)], 2.8),
    ([(64, 44), (88, 44)], 2.0),
    ([(64, 132), (88, 132)], 2.0),
]
#: the ledge steps: a cliff 14 tiles out from the gorge's middle on each side, a wall below the rim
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
SKY = {"side_drop": 4.0, "side_dark": 0.86, "side_col": (6, 10, 30), "lip_light": 30.0, "layers": [
    {"name": "gem_n_far", "tiles": 9, "parallax": 0.22, "drift": 0.0, "mist": 0.18},
    {"name": "gem_n_mid", "tiles": 13, "parallax": 0.42, "drift": 0.0, "mist": 0.08},
    {"name": "gem_n_near", "tiles": 19, "parallax": 0.62, "drift": 0.0},
], "sun": 0.14, "underside": 4.0}


def plaza_field(P, wp):
    """The bridges (the "plaza" layer), over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


ISLETS = []
#: sump pools on the haul road, the post's cistern, a flooded quarry face on the ledges
LAKES = {"pools": [(66, 178, 4, 2, 0.0, 0.5), (100, 20, 3, 2, 0.0, 1.1), (104, 90, 4, 3, 0.3, 1.9)]}
DEEP_SHRINK = {"pools": 5.0}
RIVERS = []
FORDS = []
WOODS = []
BELTS = []
CLEARINGS = [
    (75, 8, 7, 5),              # the top of the bridge from the Reaches
    (102, 22, 10, 7),           # the Cutters' Post
    (30, 160, 7, 6),            # the Old Workings' door
    (75, 190, 9, 6),            # the haul road's end, down to Low Hoist
]
#: crystal dust on the ledges, the Gnawers' first chewings on the haul road, the bandits' burned camps, paving round the
#: post and the bridgeheads
BLUEBELL_PATCHES = [(104, 70, 7, 5), (40, 40, 6, 4)]
CORRUPT_PATCHES = [(96, 176, 6, 4), (52, 182, 5, 3)]
BURNED_PATCHES = [(40, 140, 6, 4), (106, 160, 5, 4)]
PAVED_PATCHES = [(102, 22, 8, 5), (75, 8, 4, 3), (75, 190, 6, 4)]
LUSH = 0.15
GRADE = None
DROP = None

GAPS = [("ell", 75, 5, 4, 3), ("ell", 75, 194, 4, 3), ("ell", 26, 160, 3, 2)]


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


#: the ledge steps: a cliff 19 out from the gorge's middle on each side, from the rim's edge down to the haul road
#: no ledge cliffs (Kyle, 29 Nov 2026): the stepped walls read as ghost strips across the ground, not cliffs. The
#: gorge and its bridges carry the map; the old ledge lines keep a scatter of spoil and cut stone instead
RIDGES = []
LEDGE_PROPS = [('cs_spoil_pile', 56, 46, 3), ('cs_cut_block_stack', 57, 72, 3), ('cs_gnawed_crystal_boulder', 56, 150, 4), ('cs_spoil_pile', 94, 70, 3), ('cs_cut_block_stack', 95, 126, 3), ('cs_gnawed_crystal_boulder', 92, 156, 4)]

#: the paths: round both rims from the bridgehead, down each wall by switchbacks that cut the ledge cliffs, over the two
#: bridges, and down the haul road to Low Hoist
ROADS = {
    "bridgehead": ([(75, 5), (75, 14), (90, 20), (102, 22)], 2.4),
    "west_rim":   ([(75, 14), (52, 20), (42, 30), (38, 61), (44, 101), (40, 139), (40, 160)], 2.2),
    "east_rim":   ([(102, 22), (110, 30), (106, 59), (112, 99), (108, 141), (110, 162)], 2.2),
    "east_down":  ([(106, 59), (94, 66), (86, 74)], 1.8),
    "east_ledge": ([(86, 46), (84, 60), (90, 100), (86, 140), (88, 160)], 2.0),
    "east_up":    ([(90, 120), (100, 124), (110, 120)], 1.8),
    "west_down":  ([(38, 61), (50, 70), (62, 74)], 1.8),
    "west_ledge": ([(64, 46), (60, 60), (66, 100), (62, 140), (64, 160)], 2.0),
    "west_up":    ([(66, 116), (56, 120), (42, 120)], 1.8),
    "bridge_n":   ([(42, 44), (110, 44)], 2.0),
    "bridge_s":   ([(62, 132), (88, 132)], 2.0),
    "workings":   ([(40, 160), (28, 160)], 1.8),
    "haul":       ([(40, 160), (58, 176), (75, 182), (92, 176), (110, 162)], 2.6),
    "ledges_end": ([(64, 160), (68, 178)], 1.8),
    "ledges_end2": ([(88, 160), (84, 178)], 1.8),
    "down":       ([(75, 182), (75, 194)], 2.4),
}


class _Spec(E.Spec):
    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the Cutters' Post's few people, and a handful down the gorge (a later people builder writes them)
NPC_POSITIONS = {
    "sn_post_foreman":   (100, 26),    # the post's foreman, meeting arrivals off the Reaches bridge
    "sn_lift_keeper":    (108, 20),
    "sn_post_cook":      (96, 20),
    "sn_ledge_cutter":   (90, 82),     # a cutter still working the east ledge
    "sn_spoil_warden":   (48, 96),     # a warden watching the spoil heaps
    "sn_haul_driver":    (66, 184),    # a carter on the haul road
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
    ("The North Rim", 0, 0, 150, 40, None),
    ("The Cutters' Post", 92, 14, 22, 16, None),
    ("The Cutting Ledges", 75, 40, 75, 110, None),
    ("The Spoil Heaps", 0, 40, 75, 110, None),
    ("The Haul Road", 0, 150, 150, 50, None),
]

#: crystal trees on the rims and ledges, silver ones round the post and down the haul road: a gemstone map
TREE_KINDS = {
    "The North Rim": [("cs_crystal_tree_blue", 7), ("cs_aquamarine_sapling", 5)],
    "The Cutters' Post": [("cs_aquamarine_sapling", 5)],
    "The Cutting Ledges": [("cs_sapphire_tree", 6)],
    "The Spoil Heaps": [("cs_sapphire_tree", 6)],
    "The Haul Road": [("cs_crystal_tree_blue", 7)],
    None: [("cs_crystal_tree_blue", 7)],
}


def _grid():
    ys, xs = np.mgrid[0:H, 0:W]
    return xs + 0.5, ys + 0.5


def drop_mask(L=None):
    return sea(*_grid()) > 0


def on_a_bridge(pad=1.5):
    return bridge_mask(*_grid()) < pad


def in_a_camp():
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (cx, cy, rx, ry) in [(75, 8, 6, 5), (102, 22, 11, 8), (29, 160, 5, 4), (75, 190, 7, 6)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The long arm of the quarry gorge: an island split down the middle by the cut, the "
                             "crystal seam every anchor in Caelora came from running down its walls.",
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


def place_trees(L, seed=7911):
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
    rnd = random.Random(7913)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("cs_gem_cyan_bed", 0.012, 14, 2), ("cs_gem_sapphire_spires", 0.018, 10, 3),
             ("cs_gem_aquamarine_fan", 0.024, 10, 3), ("cs_spoil_pile", 0.032, 12, 2),
             ("cs_gnawed_crystal_boulder", 0.035, 4, 3), ("sk_boulder", 0.042, 12, 2)]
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


CHEST_SPOTS = [(116, 16), (30, 34), (120, 84), (28, 120), (104, 116), (54, 108), (112, 172), (44, 184)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each lobe's cache (a later secrets builder)
COVERS = [("cs_crystal_winch", 137, 47, 4), ("cs_toppled_tower", 10, 94, 5), ("cs_crystal_burst", 140, 131, 4),
          ("cs_collapsed_leanto", 40, 196, 3)]


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)
    for (n, x, y, h) in LEDGE_PROPS:                    # what's left on the old ledge lines
        P(n, x, y, h)

    for (n, x, y, h) in COVERS:
        P(n, x, y, h, nudge=0)
    # ---- the North Rim: the bridgehead, the lift heads over the gorge, the Cutters' Post
    P("cs_waymarker", 82, 12, 3, solid=False)
    P("cs_lift_tower", 64, 32, 5)
    P("cs_lift_tower", 90, 34, 5)
    P("cs_stilt_bunkhouse", 108, 30, 5)
    P("cs_salvage_workshop", 94, 16, 7)
    P("cs_camp_kettle", 102, 24, 2, solid=False)
    P("cs_crystal_winch", 40, 30, 4)
    # ---- the Cutting Ledges: quarry faces, saw rigs, cut blocks, a cutters' shelter
    P("cs_crystal_saw_frame", 96, 52, 5)
    P("cs_crystal_saw_frame", 100, 108, 5)
    P("cs_cut_block_stack", 98, 90, 3)
    P("cs_measuring_post", 92, 92, 3)
    P("cs_gem_blue_burst", 98, 146, 3)
    # ---- the Spoil Heaps: waste rock, a broken lift, the elementals' ground
    P("cs_heaved_slab", 50, 84, 4)
    P("cs_salvage_pile", 50, 110, 3)
    P("cs_bridge_snap", 70, 98, 4)
    P("cs_split_outcrop", 50, 126, 4)
    # ---- the Haul Road: overturned carts, the bandits' camps, the Old Workings' door
    P("cs_overturned_cart", 50, 170, 3)
    P("cs_crystal_haul_cart", 96, 172, 3)
    P("cs_bandit_tarp_tent", 104, 162, 3)
    P("sk_lantern_pillar", 71, 186, 4, solid=False)
    P("sk_lantern_pillar", 79, 186, 4, solid=False)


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


def generate_shardcut_north():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
