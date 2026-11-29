"""
Hand-built Shardcut (160x260), levels 9-17: the quarry gorge, the start route's parallel road from the Shattered
Reaches to the Lenswold (docs/shardcut_brief.md).

Kyle, 29 Nov 2026: "Crystal quarries", "Mining camp", the Gnawers, bandits and elementals, "Deep gorge", and then "a lot
longer since it covers a wider range and kind of like an L shape", "you enter from the top and it leads to Lenswold from
the bottom with the town in the middle". One long island bent into an L, split end to end by the gorge the quarries cut:
down the long arm from the top, round the corner where Low Hoist hangs on its ledge, and out along the short arm to the
bottom. Levels climb top to bottom.

    The North Rim ........ the top: the bridge in from the Reaches, the lift heads, wind and scrub (9-11)
    The Cutting Ledges ... down the long arm: the worked ledges between the walls, the quarry faces, the crews (10-12)
    The Gorge Floor ...... the bottom of the long arm: rubble and the haul road; the Old Workings' door (11-13)
    Low Hoist ............ the corner of the L: the quarry camp on its broad ledge, the hub (12)
    The South Rim ........ the short arm's high outer side: the abandoned workings, the bandits' lookouts (13-15)
    The Brightvein ....... the short arm's gorge, where the seam's richest and the Gnawers broke in; the Seam Heart (14-16)
    Hoistfall ............ the bottom: the gorge's mouth and the bridge on to the Lenswold (16-17)

THE GORGE is three steps down: the rims at the top, the ledges a wall below, the floor a wall below that. Each wall is a
long cliff (RIDGES) on both sides of the gorge, and every road down cuts a stair through it, so the gorge plays as a
climb down and along, not a maze. Down the middle of the Brightvein the floor itself has split into a chasm, crossed by
two bridges; and the long arm's middle bridge across the gorge has collapsed, so that way means going round.

HARD CONTRACTS (world/portal_manager.py)
  portals  the Shattered Reaches (55,1), up the bridge at the top; the Lenswold (131,258), over Hoistfall's bridge;
           the Old Workings (40,112); the Seam Heart (150,206)
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_shardcut"
NAME = "The Shardcut"
REACHES = "The Shattered Reaches"
LENSWOLD = "The Lenswold"
W, H = 160, 260
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(55, 1): REACHES, (131, 258): LENSWOLD, (40, 112): "The Old Workings", (150, 206): "The Seam Heart"}
ARRIVALS = [(55, 5), (131, 254), (43, 112), (147, 206)]
LATER_PORTALS = {}
START = (55, 5)

# ---------------------------------------------------------------- the gorge's line
#: the centre of the gorge: down the long arm, round the corner, along the short arm and out at the bottom
SPINE = [(55, 10), (54, 50), (57, 90), (55, 130), (62, 158), (80, 176), (106, 188), (126, 198), (134, 214),
         (132, 240)]
#: the island round it: the long arm's walls run 34 tiles out from the spine, the short arm's 30
ISLAND = [(20, 8), (46, 4), (66, 4), (90, 10), (92, 50), (94, 96), (98, 136), (122, 152), (152, 160), (158, 196),
          (158, 238), (148, 252), (118, 254), (106, 232), (90, 222), (60, 212), (32, 196), (20, 170), (14, 130),
          (18, 90), (14, 50)]
#: lobes off the island's outer edge, each with a cache, and their necks
LOBES = [
    ([(94, 26), (102, 22), (106, 30), (100, 36), (94, 34)], 0.5),
    ([(2, 108), (8, 102), (14, 108), (10, 116), (3, 116)], 0.5),
    ([(150, 158), (156, 152), (159, 160), (154, 166)], 0.4),
    ([(80, 222), (88, 220), (92, 228), (86, 234), (80, 230)], 0.4),
]
NECKS = [
    ([(88, 30), (96, 29)], 1.4),
    ([(18, 110), (9, 109)], 1.4),
    ([(146, 162), (153, 160)], 1.3),
    ([(96, 222), (88, 226)], 1.4),
]
#: the chasm down the Brightvein's floor
CHASM = ([(112, 192), (128, 200), (134, 214), (134, 226)], 2.6)
#: the bridges: in from the Reaches at the top, out to the Lenswold at the bottom, and two over the Brightvein's chasm
BRIDGES = [
    ([(55, 0), (55, 9)], 2.8),
    ([(131, 250), (131, 260)], 2.8),
    ([(118, 190), (124, 202)], 1.8),
    ([(128, 220), (140, 218)], 1.8),
]
MESAS = []
LINKS = []


def _offset(pts, d):
    """The spine pushed sideways by d (positive to the right of the way down)."""
    out = []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        a = pts[max(0, i - 1)]
        b = pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = max(1e-6, (dx * dx + dy * dy) ** 0.5)
        out.append((x - dy / L * d, y + dx / L * d))
    return out


#: the walls: the floor's walls 8 out from the spine, the ledges' walls 17 out; each one a cliff on both sides, from the
#: top of the long arm to the mouth (the first and last points stop short so the ends are open slopes)
_IN = 8.0
_OUT = 17.0
RIDGES = [
    (_offset(SPINE[1:-1], _IN), 1.8), (_offset(SPINE[1:-1], -_IN), 1.8),
    (_offset(SPINE[:-1], _OUT), 2.0), (_offset(SPINE[:-1], -_OUT), 2.0),
]


def _reach_in(spans, by=4.0):
    out = []
    for pts, hw in spans:
        (ax, ay), (bx, by_) = pts[0], pts[-1]
        dx, dy = bx - ax, by_ - ay
        n = max(1e-6, (dx * dx + dy * dy) ** 0.5)
        ux, uy = dx / n, dy / n
        a = (ax, ay) if ay <= 0 or ax <= 0 else (ax - ux * by, ay - uy * by)
        b = (bx, by_) if by_ >= H - 1 or bx >= W - 1 else (bx + ux * by, by_ + uy * by)
        out.append(([a] + list(pts[1:-1]) + [b], hw))
    return out


BRIDGES = _reach_in(BRIDGES)


def _wob(gx, gy, amp=1.0):
    """Quarried rock: blocky, with a long-wave wobble."""
    return amp * (1.6 * _puff(gx, gy, 2.1) + 0.6 * np.sin(0.33 * gx + 0.27 * gy) + 0.4 * np.sin(0.71 * gy - 0.37 * gx))


def _warp(gx, gy, amp):
    return (gx + amp * _fbm(gx, gy, 1.1) + 0.5 * amp * _puff(gx, gy, 2.9),
            gy + amp * _fbm(gx, gy, 3.3) + 0.5 * amp * _puff(gx, gy, 4.1))


def _rock_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 2.0)
    c = _poly(wx, wy, ISLAND) + _wob(gx, gy)
    pts, hw = CHASM
    c = np.maximum(c, -(_seg_dist(gx, gy, pts) - hw - 0.5 * _wob(gx, gy, 0.7)))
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
    edge = np.maximum.reduce([0.5 - gx, gx - (W - 1.5), -0.5 - gy, gy - (H - 0.5)])
    return np.maximum(land, edge * 3.0)


def sea(gx, gy):
    return _sample(_cached("sea", _sea_exact), gx, gy)


#: a dusty, bright high sky: quarry dust hanging in the air, the sun high and hard
SKY = {"far": "sky_far_day", "parallax": 0.35, "drift": 2.5, "wisps": 0.25, "sun": 0.45, "far_tiles": 10,
       "underside": 5.0}


def plaza_field(P, wp):
    """The bridges (the "plaza" layer), over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


ISLETS = []
#: the sump pools on the gorge floor, the camp's cistern, a flooded quarry face on the South Rim
LAKES = {"pools": [(56, 100, 3, 2, 0.0, 0.5), (66, 162, 4, 2, 0.3, 1.2), (128, 168, 5, 3, 0.2, 2.0)]}
DEEP_SHRINK = {"pools": 5.0}
RIVERS = []
FORDS = []
WOODS = []
BELTS = []
CLEARINGS = [
    (55, 8, 7, 5),              # the top of the bridge from the Reaches
    (60, 160, 14, 9),           # Low Hoist's ledge
    (42, 112, 6, 5),            # the Old Workings' door
    (146, 206, 6, 5),           # the Seam Heart's mouth
    (131, 248, 7, 5),           # Hoistfall's bridgehead
    (78, 40, 8, 6),             # the North Rim's lift heads
]
#: chewed crystal where the Gnawers broke into the seam, crystal-dust spoil heaps on the ledges, the bandits' burned camps
#: on the floor, paving round the camp and the lift heads
BLUEBELL_PATCHES = [(30, 30, 8, 5), (84, 70, 6, 4)]
CORRUPT_PATCHES = [(130, 206, 7, 5), (112, 214, 6, 4), (146, 230, 5, 4)]
BURNED_PATCHES = [(56, 120, 5, 4), (60, 80, 4, 3), (120, 236, 5, 3)]
PAVED_PATCHES = [(60, 160, 12, 7), (78, 40, 6, 4), (55, 8, 4, 3), (131, 248, 4, 3)]
LUSH = 0.15
GRADE = None
DROP = None

GAPS = [("ell", 55, 5, 4, 3), ("ell", 131, 254, 4, 3), ("ell", 40, 112, 3, 2), ("ell", 150, 206, 3, 2)]

#: the roads: down the long arm on the rims and the ledges and the floor, switchbacks between them cutting stairs through
#: the walls, round the corner through Low Hoist, and along the short arm to Hoistfall
ROADS = {
    "north_rim":  ([(55, 5), (56, 16), (70, 28), (78, 40), (80, 60), (82, 84)], 2.4),
    "west_rim":   ([(56, 16), (36, 30), (30, 60), (28, 96), (34, 130)], 2.0),
    "ledge_e":    ([(80, 60), (68, 66), (66, 90), (68, 120), (72, 146)], 2.0),
    "ledge_w":    ([(30, 60), (42, 66), (42, 96), (40, 130)], 2.0),
    "floor":      ([(66, 90), (56, 100), (55, 130), (60, 152), (62, 160)], 2.4),
    "workings":   ([(55, 112), (42, 112)], 1.8),
    "camp_w":     ([(40, 130), (50, 152), (60, 160)], 2.0),
    "camp_e":     ([(72, 146), (64, 158)], 2.0),
    "south_rim":  ([(62, 160), (80, 172), (100, 168), (124, 166), (144, 178), (150, 196), (150, 206)], 2.2),
    "brightvein": ([(80, 172), (100, 186), (118, 192), (126, 204), (134, 218), (132, 236), (131, 250)], 2.2),
    "outer":      ([(70, 190), (96, 206), (118, 222), (128, 238)], 2.0),
}


class _Spec(E.Spec):
    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Low Hoist's people stand on its ledge; a few more down the gorge (a later people builder writes them)
NPC_POSITIONS = {
    "sc_quarrymaster":   (60, 156),
    "sc_innkeeper":      (54, 162),
    "sc_liftmaster":     (66, 154),
    "sc_trainer":        (56, 158),
    "sc_assayer":        (64, 164),
    "sc_mender":         (52, 156),
    "sc_foreman":        (68, 162),
    "sc_provisioner":    (58, 166),
    "sc_trader":         (62, 167),
    "mailbox_sc":        (58, 152),
    "sc_rim_guide":      (60, 14),     # a lift-head guide meeting arrivals off the Reaches bridge
    "sc_ledge_cutter":   (42, 80),     # a cutter still working the west ledge
    "sc_floor_scout":    (56, 124),    # a scout watching the Splitstone crews on the floor
    "sc_seam_warden":    (138, 196),   # the last warden at the Brightvein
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
    ("The North Rim", 0, 0, 100, 50, None),
    ("The Cutting Ledges", 0, 50, 100, 60, None),
    ("The Gorge Floor", 40, 90, 32, 54, None),
    ("Low Hoist", 44, 146, 32, 26, None),
    ("The South Rim", 96, 150, 64, 38, None),
    ("The Brightvein", 72, 172, 88, 60, None),
    ("Hoistfall", 108, 232, 52, 28, None),
]

#: pines on the rims, scrubby crystal-dust trees on the ledges, dead ones round the bandits' camps
TREE_KINDS = {
    "The North Rim": [("cs_wind_pine", 7), ("sk_wind_tree", 7)],
    "The Cutting Ledges": [("cs_wind_pine", 7)],
    "The Gorge Floor": [("cs_scorched_tree", 6)],
    "Low Hoist": [("cs_wind_pine", 7)],
    "The South Rim": [("cs_wind_pine", 7), ("cs_scorched_tree", 6)],
    "The Brightvein": [("cs_sick_tree", 6)],
    "Hoistfall": [("sk_silver_tree", 7)],
    None: [("cs_wind_pine", 7)],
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
    for (cx, cy, rx, ry) in [(55, 8, 6, 5), (60, 160, 14, 10), (42, 112, 5, 4), (146, 206, 5, 4), (131, 249, 5, 4),
                             (78, 40, 7, 5)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "An island split end to end by the gorge the quarries cut, the crystal seam that every "
                             "anchor in Caelora was cut from running down its walls.",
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


def place_trees(L, seed=7901):
    """A few small groves of one kind on the rims; the ledges and the floor are working stone, almost bare."""
    import math
    import random
    from scipy import ndimage
    rnd = random.Random(seed)
    yy, xx = np.mgrid[0:H, 0:W]
    for pts, hw in NECKS:
        L.free_mask[_seg_dist(xx + 0.5, yy + 0.5, pts) < hw + 3.5] = False
    ok = ndimage.binary_erosion(L.free_mask, np.ones((5, 5), bool))
    cands = list(zip(*np.nonzero(ok)))
    rnd.shuffle(cands)
    centres, placed = [], 0
    for cy, cx in cands:
        cx, cy = int(cx), int(cy)
        if not L.free_mask[cy, cx] or any(math.hypot(cx - px, cy - py) < 30 for px, py in centres):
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
    L.trees_placed = placed
    L.groves = len(centres)


def sprinkle(L):
    """Cut crystal, split rock, spoil and quarry blocks on the working ground; nothing on the paths."""
    import random
    rnd = random.Random(7903)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("sk_crystal_blue", 0.012, 18, 2), ("cs_split_outcrop", 0.020, 12, 3), ("cs_salvaged_blocks", 0.028, 14, 2),
             ("sk_boulder", 0.038, 16, 2), ("cs_heaved_slab", 0.044, 10, 2)]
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


CHEST_SPOTS = [(24, 40), (86, 36), (22, 84), (86, 104), (48, 140), (110, 160), (150, 176), (100, 210), (140, 240),
               (70, 200)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each lobe's cache (a later secrets builder)
COVERS = [("cs_crystal_winch", 101, 29, 4), ("cs_toppled_tower", 7, 111, 5), ("cs_crystal_burst", 155, 159, 4),
          ("cs_collapsed_leanto", 86, 229, 3)]


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    for (n, x, y, h) in COVERS:
        P(n, x, y, h, nudge=0)
    # ---- the North Rim: the bridgehead from the Reaches, the lift heads over the gorge, the cutters' winches
    P("cs_waymarker", 62, 12, 3, solid=False)
    P("cs_lift_pulley", 72, 36, 5)
    P("cs_lift_pulley", 86, 44, 5)
    P("cs_crystal_winch", 34, 40, 4)
    P("cs_measuring_post", 46, 24, 3)
    # ---- the Cutting Ledges: quarry faces, cut blocks, saw rigs and the cutters' shelters
    P("cs_crystal_saw_rig", 70, 76, 5)
    P("cs_crystal_saw_rig", 40, 100, 5)
    P("cs_salvaged_blocks", 46, 72, 3)
    P("cs_patched_shelter", 70, 104, 4)
    P("cs_crystal_dark", 44, 88, 3)
    # ---- the Gorge Floor: spoil, the haul road's carts, the bandits' camps, the Old Workings' door
    P("cs_overturned_cart", 58, 94, 3)
    P("cs_supply_cart", 52, 124, 3)
    P("cs_collapsed_leanto", 60, 132, 3)
    P("cs_salvage_pile", 50, 106, 3)
    P("cs_chained_gate", 41, 109, 4, nudge=0, road_ok=True)
    # ---- Low Hoist: the camp on its ledge at the corner, bunkhouses, the great lift, the assay office
    P("cs_refugee_longhouse", 50, 152, 8)
    P("cs_salvage_workshop", 70, 152, 8)
    P("cs_patched_cottage", 52, 168, 6)
    P("ae_chain_hoist", 72, 166, 7)
    P("cs_lift_basket", 66, 170, 4)
    P("cs_camp_kettle", 60, 162, 2, solid=False)
    P("cs_inn_signpost", 56, 160, 3, solid=False)
    P("cs_tarp_crates", 64, 158, 3)
    # ---- the South Rim: the abandoned workings, the bandits' lookouts
    P("cs_open_watchtower", 112, 160, 8)
    P("cs_cottage_ruin", 140, 170, 5)
    P("cs_torn_standard", 124, 172, 4)
    P("cs_salvage_pile", 148, 186, 3)
    # ---- the Brightvein: the seam's richest walls, the Gnawers' burrows, the Seam Heart's mouth
    P("sk_crystal_spire", 110, 202, 6)
    P("sk_crystal_spire", 140, 226, 6)
    P("cs_gnawer_burrow", 120, 210, 3, solid=False)
    P("cs_gnawer_burrow", 104, 196, 3, solid=False)
    P("cs_gnawed_root", 144, 214, 4)
    P("cs_crystal_burst", 128, 230, 4)
    # ---- Hoistfall: the bridgehead on to the Lenswold
    P("sk_lantern_pillar", 127, 246, 4, solid=False)
    P("sk_lantern_pillar", 135, 246, 4, solid=False)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: crystal dust hanging in the light
SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.22, "breathe": 0.08}
SCREEN_PARTICLES = {"sprites": ["p_mote_arcane"], "count": 6, "size": 0.4, "fall": -2, "wind": 6, "sway": 8,
                    "spin": 0}


def generate_shardcut():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
