"""
Hand-built Lenswold (200x220), levels 15-20: the fourth map of the Aetherian start route, the old heart of Aetherian
learning (docs/lenswold_brief.md).

Kyle, 28 Nov 2026: "A sealed academy reopens", "Academy on terraces", all four enemies, "Long terraced slope", and the
Athenaeum as a nine-boss dungeon on two layers with both caves kept. One great island climbs south from where the
Canopy's Long Branch lands, terrace by terrace in white marble, the Meridian Athenaeum crowning the top; research
platforms float off the east edge on light bridges.

    The Landing Terrace .. north: the lowest, widest step, where the Long Branch lands; Lowstair's gate (15-16)
    The Orrery Gardens ... the middle terraces: geometric gardens and great hanging instruments, the constructs still
                           tending them (16-17)
    The Specimen Steps ... west: the lab terraces and the Specimen Vaults' door, the escaped experiments (16-18)
    The Drift Platforms .. east: three research platforms off the slope's edge on light bridges, the Gnawers climbing
                           their undersides (17-19)
    The Warden Line ...... the upper terraces: the Ascendancy cordon round the Athenaeum (18-19)
    The Meridian Athenaeum top: the shut academy waking up, its door (the dungeon, 18-23), and the Undercroft (19-20)
    The Crown Stair ...... south-east off the top: the way to the Crownlands

The terraces are long marble walls across the slope (RIDGES); every road climbs them by a stair cut through the wall
(roads open the rock), so the slope plays as a climb, not a maze. One broken flight on the Gardens' east side means
going round.

HARD CONTRACTS (world/portal_manager.py)
  portals  the Gilded Canopy (100,2), up the Long Branch; Lowstair (66,27), through its gatehouse; the Specimen
           Vaults (22,118); the Undercroft (58,188)
           the Meridian Athenaeum (100,200), the dungeon; the Coffer Ring (198,123), off Drift B
  later    the Crownlands (130,218)
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_lenswold"
NAME = "The Lenswold"
CANOPY = "The Gilded Canopy"
W, H = 200, 220
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(100, 2): CANOPY, (66, 27): "Lowstair", (22, 118): "The Specimen Vaults", (58, 188): "The Undercroft",
           (100, 200): "The Meridian Athenaeum", (198, 123): "The Coffer Ring", (1, 32): "The South Shardcut",
           (130, 218): "The Crownlands"}
ARRIVALS = [(100, 5), (70, 28), (22, 121), (61, 188), (100, 197), (193, 122), (5, 32), (130, 214)]
LATER_PORTALS = {}
START = (100, 5)

# ---------------------------------------------------------------- the slope and the platforms
#: one great island, wider at the foot than the crown, its west side stepping out into the Specimen Steps
SLOPE = [(56, 8), (100, 4), (140, 8), (152, 22), (154, 52), (149, 82), (151, 112), (147, 142), (145, 170), (136, 198),
         (116, 212), (84, 212), (62, 200), (50, 172), (40, 150), (34, 128), (36, 96), (42, 60), (46, 26)]
SPECIMEN = [(8, 92), (32, 84), (46, 96), (46, 138), (30, 150), (12, 146), (4, 120)]
DRIFT_A = [(172, 66), (189, 63), (196, 78), (188, 90), (172, 87)]
DRIFT_B = [(176, 102), (193, 99), (197, 116), (187, 127), (173, 120)]
DRIFT_C = [(170, 138), (187, 134), (193, 149), (183, 160), (168, 154)]
ISLANDS = (SLOPE, SPECIMEN, DRIFT_A, DRIFT_B, DRIFT_C)

#: the lobes, each with a cache: the Landing's north-east balcony, the Specimen Steps' broken lab, Drift B's far
#: instrument ledge, and the Athenaeum's south-west belvedere
LOBES = [
    ([(150, 4), (160, 3), (163, 11), (155, 14), (149, 10)], 0.5),
    ([(2, 154), (10, 151), (13, 159), (6, 164), (1, 160)], 0.5),
    ([(195, 106), (199, 104), (199, 114), (196, 116)], 0.4),
    ([(48, 206), (56, 203), (59, 211), (52, 215), (46, 212)], 0.5),
]
NECKS = [
    ([(134, 12), (154, 9)], 1.6),
    ([(16, 146), (7, 157)], 1.5),
    ([(64, 198), (53, 209)], 1.6),
]
#: light bridges out to the platforms, and the two ends: the Long Branch in from the Canopy, the Crown Stair out
BRIDGES = [
    ([(100, 0), (100, 9)], 3.0),                # the Long Branch's end, from the Gilded Canopy
    ([(148, 78), (174, 77)], 2.4),              # the Gardens to Drift A
    ([(150, 112), (175, 111)], 2.4),            # the middle terraces to Drift B
    ([(145, 147), (170, 146)], 2.4),            # the Warden Line to Drift C
    ([(182, 89), (184, 102)], 2.0),             # Drift A to Drift B
    ([(181, 126), (179, 137)], 2.0),            # Drift B to Drift C
    ([(130, 206), (130, 220)], 2.8),            # the Crown Stair, south-east off the top
    ([(189, 122), (199, 123)], 2.2),            # the long light bridge off Drift B to the Coffer Ring
    ([(48, 32), (0, 32)], 2.4),                 # the Hoist Bridge, west off the Landing Terrace to the Shardcut
]
#: the terrace walls: white marble steps across the whole slope, the lowest at the Landing, the highest under the crown
RIDGES = [
    ([(30, 44), (70, 41), (120, 43), (160, 42)], 2.3),
    ([(2, 88), (60, 85), (120, 87), (156, 86)], 2.3),
    ([(2, 130), (70, 127), (120, 129), (152, 128)], 2.3),
    ([(40, 170), (100, 166), (148, 169)], 2.4),
]
MESAS = [(140, 64, 4, 2, 0.1)]                  # the broken flight: the Gardens' east stair, fallen in
LINKS = []


def _grow(pts, f):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return [(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in pts]


SLOPE = _grow(SLOPE, 0.97)
ISLANDS = (SLOPE, SPECIMEN, DRIFT_A, DRIFT_B, DRIFT_C)


def _reach_in(spans, by=4.0):
    out = []
    for pts, hw in spans:
        (ax, ay), (bx, by_) = pts[0], pts[-1]
        dx, dy = bx - ax, by_ - ay
        n = max(1e-6, (dx * dx + dy * dy) ** 0.5)
        ux, uy = dx / n, dy / n
        a = (ax, ay) if ay <= 0 or ay >= H - 1 else (ax - ux * by, ay - uy * by)
        b = (bx, by_) if by_ <= 0 or by_ >= H else (bx + ux * by, by_ + uy * by)
        out.append(([a] + list(pts[1:-1]) + [b], hw))
    return out


BRIDGES = _reach_in(BRIDGES)


def _wob(gx, gy, amp=1.0):
    """Built land: cut marble edges, so less wobble than the Canopy."""
    return amp * (1.0 * _puff(gx, gy, 2.3) + 0.4 * np.sin(0.41 * gx + 0.29 * gy) + 0.3 * np.sin(0.73 * gy - 0.31 * gx))


def _warp(gx, gy, amp):
    return (gx + amp * _fbm(gx, gy, 1.3) + 0.5 * amp * _puff(gx, gy, 2.1),
            gy + amp * _fbm(gx, gy, 3.7) + 0.5 * amp * _puff(gx, gy, 4.9))


def _rock_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 1.6)
    c = np.minimum.reduce([_poly(wx, wy, P) for P in ISLANDS]) + _wob(gx, gy)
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
    edge = np.maximum.reduce([1.0 - gx, gx - (W - 2.0), -0.5 - gy, gy - (H - 0.5)])
    return np.maximum(land, edge * 3.0)


def sea(gx, gy):
    return _sample(_cached("sea", _sea_exact), gx, gy)


#: a clear, high, cool afternoon over the cloud: the academy's air, silver light and thin wisps
SKY = {"far": "sky_far_day", "parallax": 0.35, "drift": 3.0, "wisps": 0.35, "sun": 0.38, "far_tiles": 10,
       "underside": 5.0}


def plaza_field(P, wp):
    """The light bridges (the "plaza" layer), over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


ISLETS = []
#: the old reflecting pools: the Gardens' long basin, the Landing's round fountain pool, a lab cistern on the Steps, the
#: Athenaeum's court pool
LAKES = {"pools": [(118, 64, 7, 3, 0.0, 0.4), (86, 20, 4, 3, 0.0, 1.0), (26, 104, 3, 2, 0.3, 1.7),
                   (78, 186, 4, 2, 0.0, 2.2)]}
DEEP_SHRINK = {"pools": 6.0}
RIVERS = []
FORDS = []
WOODS = []
BELTS = []
CLEARINGS = [
    (100, 10, 8, 5),            # the Long Branch's landing
    (70, 28, 9, 6),             # Lowstair's gate
    (100, 64, 14, 9),           # the Orrery Gardens' great orrery
    (26, 116, 8, 7),            # the Specimen Vaults' door
    (184, 112, 7, 6),           # Drift B's instrument deck
    (112, 148, 14, 8),          # the Warden Line's checkpoint
    (100, 192, 18, 10),         # the Athenaeum's forecourt
    (60, 186, 6, 5),            # the Undercroft's mouth
]
#: flower beds in the geometric gardens, Gnawer slime on the platforms' undersides coming up over the edge, the lab
#: rubble on the Steps, marble paving round the academies and the cordon
BLUEBELL_PATCHES = [(100, 62, 10, 6), (70, 104, 8, 5), (132, 104, 8, 5), (60, 56, 6, 4)]
CORRUPT_PATCHES = [(186, 150, 7, 5), (190, 80, 5, 4), (150, 160, 5, 3)]
BURNED_PATCHES = [(28, 132, 9, 6), (20, 100, 5, 4)]
PAVED_PATCHES = [(100, 192, 14, 7), (112, 148, 10, 5), (70, 28, 6, 4), (100, 10, 5, 3), (100, 64, 6, 4)]
LUSH = 0.35
GRADE = None
DROP = None

GAPS = [("ell", 100, 9, 4, 3), ("ell", 66, 28, 4, 3), ("ell", 22, 118, 3, 2), ("ell", 58, 188, 3, 2),
        ("ell", 100, 198, 5, 3), ("ell", 196, 123, 3, 2), ("ell", 130, 212, 3, 3)]

ROADS = {
    "climb":     ([(100, 5), (100, 20), (104, 40), (100, 60), (96, 84), (100, 106), (104, 126), (102, 148),
                   (100, 166), (100, 186), (100, 197)], 3.0),
    "lowstair":  ([(100, 22), (84, 24), (68, 28)], 2.2),
    "gardens":   ([(100, 62), (124, 70), (146, 77), (174, 77)], 2.2),
    "specimen":  ([(96, 90), (72, 100), (46, 110), (26, 116)], 2.2),
    "drift":     ([(102, 110), (130, 112), (176, 111), (186, 112)], 2.2),
    "platforms": ([(182, 84), (184, 100)], 1.8),
    "platforms2": ([(181, 124), (179, 138), (178, 146)], 1.8),
    "warden":    ([(102, 148), (128, 150), (146, 147), (176, 146)], 2.2),
    "undercroft": ([(100, 180), (78, 184), (60, 188)], 2.0),
    "crown":     ([(104, 186), (124, 192), (130, 204), (130, 216)], 2.4),
    "west_walk": ([(96, 66), (70, 60), (54, 52)], 1.8),
}


class _Spec(E.Spec):
    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the people out on the slope (a later people builder writes their records); most live in Lowstair
NPC_POSITIONS = {
    "lz_landing_porter":  (106, 14),   # a Lowstair porter meeting arrivals off the Long Branch
    "lz_gardener":        (92, 70),    # the Gardens' last human gardener, working round the constructs
    "lz_specimen_keeper": (40, 112),   # a lab keeper on the Steps, counting what got out
    "lz_platform_reader": (182, 108),  # a reader on Drift B, watching the undersides
    "lz_warden_deserter": (138, 136),  # a warden who's had doubts
    "lz_isaura":          (90, 180),   # Reader Isaura Ambry, at the foot of the Athenaeum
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
    ("The Landing Terrace", 30, 0, 140, 43, None),
    ("The Orrery Gardens", 36, 43, 128, 86, None),
    ("The Specimen Steps", 0, 84, 58, 82, None),
    ("The Drift Platforms", 164, 58, 36, 106, None),
    ("The Warden Line", 40, 129, 126, 40, None),
    ("The Meridian Athenaeum", 40, 169, 126, 51, None),
]

#: few trees here: the Lenswold is gardens. Silver trees in the Gardens, blossom by the lecture walks, young trees in
#: planted rows on the Landing, sick ones round the Specimen Steps where the experiments have been at them
TREE_KINDS = {
    "The Landing Terrace": [("sk_blossom_tree", 7), ("sk_silver_tree", 8)],
    "The Orrery Gardens": [("sk_silver_tree", 8), ("sk_silver_tree", 8), ("sk_blossom_tree", 7)],
    "The Specimen Steps": [("cs_sick_tree", 6), ("sk_silver_tree", 8)],
    "The Drift Platforms": [("sk_silver_tree", 7)],
    "The Warden Line": [("sk_silver_tree", 8)],
    "The Meridian Athenaeum": [("sk_silver_tree", 8)],
    None: [("sk_silver_tree", 8)],
}


def _grid():
    ys, xs = np.mgrid[0:H, 0:W]
    return xs + 0.5, ys + 0.5


def drop_mask(L=None):
    return sea(*_grid()) > 0


def on_a_bridge(pad=1.5):
    return bridge_mask(*_grid()) < pad


#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear of trees, with its cover in front
HIDDEN_DOOR = (57, 174)


def in_a_camp():
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (cx, cy, rx, ry) in [(HIDDEN_DOOR[0], HIDDEN_DOOR[1] - 1, 4, 4), (100, 9, 6, 5), (68, 28, 8, 5), (100, 64, 12, 7), (24, 117, 6, 5), (112, 148, 13, 7),
                             (100, 193, 17, 9), (60, 187, 5, 4), (130, 212, 4, 4), (184, 112, 6, 5)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The old heart of Aetherian learning: a great island climbing in white-marble terraces "
                             "to the Meridian Athenaeum, shut four hundred years and waking up again.",
                             "Caelora - The Lenswold", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.place_links(L, LINKS)
    E.seal_unreachable(L, START)
    dress(L)
    terrace_columns(L)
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


def place_trees(L, seed=7401):
    """Small planted groves of one kind (Kyle's groves rule), fewer and tidier than the Canopy's: three to six trees,
    trunks apart, open lawn between. The Lenswold is a garden, not a forest."""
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
        if not L.free_mask[cy, cx] or any(math.hypot(cx - px, cy - py) < 23 for px, py in centres):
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
    """Planters, crystal lanterns, cube hedges and fallen column drums on the lawns; nothing on the paths."""
    import random
    rnd = random.Random(7403)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("cs_marble_planter", 0.010, 18, 2), ("cs_cube_hedge", 0.016, 18, 2), ("cs_crystal_lantern", 0.022, 14, 3),
             ("sk_fallen_column", 0.026, 10, 2), ("cs_floating_books", 0.029, 8, 2)]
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


CHEST_SPOTS = [(140, 26), (52, 34), (138, 100), (62, 74), (16, 96), (40, 142), (192, 72), (176, 156), (60, 150),
               (140, 160), (154, 9), (6, 157), (197, 110), (52, 210)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each lobe's cache (a later secrets builder): a statue, a broken bench, a lens, a ruin
COVERS = [("cs_scholar_statue", 157, 8, 5), ("ab_broken_construct", 7, 155, 4), ("cs_broken_lens", 197, 108, 3),
          ("sk_half_arch", 53, 207, 5)]


def dress(L):
    L.prop("cs_magister_lens_statue", HIDDEN_DOOR[0], HIDDEN_DOOR[1] + 2, 6, path_dir=CSP, solid="core", nudge=0)
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    for (n, x, y, h) in COVERS:
        P(n, x, y, h, nudge=0)
    # ---- the Landing Terrace: where the Long Branch lands, the porters' lamps, Lowstair's gate west, the round pool
    P("ae_lamp_post", 94, 8, 4, solid=False)
    P("ae_lamp_post", 106, 8, 4, solid=False)
    P("cs_avenue_gatehouse", 70, 22, 8)               # Lowstair's gate onto the slope (the town is its own map)
    P("cs_tiered_fountain", 86, 18, 4)
    P("ae_bench", 92, 24, 2, solid=False)
    P("ae_kiosk_scrolls", 118, 22, 5)
    P("ae_garden_pavilion", 130, 30, 6)
    P("cs_avenue_column_lamp", 110, 34, 4, solid=False)
    P("cs_avenue_column_lamp", 92, 34, 4, solid=False)
    P("ae_supply_crates", 112, 14, 3)
    # ---- the Orrery Gardens: the great orrery at the centre, geometric beds, giant hanging instruments, the reflecting
    # basin, the constructs' cradles, the broken flight on the east (the mesa)
    P("cs_orrery", 100, 58, 7, nudge=0)
    P("ae_astrolabe", 84, 52, 5)
    P("ae_great_telescope", 132, 54, 9)
    P("cs_crystal_sundial", 76, 70, 3)
    P("cs_hedge_maze", 66, 66, 4)
    P("ae_construct_cradle", 120, 76, 4)
    P("ae_construct_cradle", 80, 78, 4)
    P("ab_broken_construct", 140, 70, 3)
    P("ae_great_conservatory", 56, 62, 10)
    P("cs_hedge_maze", 124, 92, 4)
    P("ae_pool_pavilion", 70, 116, 6)
    P("cs_tiered_fountain", 136, 120, 4)
    P("ae_garden_pavilion", 60, 160, 6)
    P("cs_star_fountain", 140, 176, 4)
    P("cs_star_fountain", 100, 96, 4)
    P("cs_pergola_bench", 82, 98, 3)
    P("ae_light_fountain", 128, 100, 4)
    P("cs_lens_telescope", 64, 104, 4)
    P("ae_lens_bench", 138, 108, 3)
    P("sk_broken_column", 140, 70, 4)
    P("sk_fallen_column", 144, 60, 3)
    P("ae_magister_statue", 112, 120, 6)
    # ---- the Specimen Steps: the lab terraces, specimen cases broken open, the Vaults' door, cages
    P("ae_laboratory", 34, 98, 9)
    P("cs_research_hall", 16, 128, 9)
    P("cs_specimen_case", 40, 120, 3)
    P("cs_specimen_case", 30, 108, 3)
    P("cs_lab_bench", 22, 110, 3)
    P("ab_cage", 14, 112, 3)
    P("di_cage", 44, 132, 3)
    P("cs_vault_door_white", 22, 115, 4, nudge=0, road_ok=True)
    P("cs_crystal_birdcage", 36, 140, 3)
    P("ff_fallen_lantern", 26, 136, 2, solid=False)
    # ---- the Drift Platforms: a research deck on each, the light-bridge pylons, the Gnawers coming over the edge
    P("ae_observatory", 184, 70, 9)
    P("cs_quiet_lens_hall", 186, 116, 9)
    P("ab_lectern", 178, 108, 3)
    P("sk_float_crystal", 190, 104, 4)
    P("tl_research_tent", 180, 148, 6)
    P("lk_lightbridge_pylon", 147, 74, 4)
    P("lk_lightbridge_pylon", 148, 108, 4)
    P("lk_lightbridge_pylon", 143, 143, 4)
    P("cs_gnawer_burrow", 190, 152, 3, solid=False)
    P("cs_gnawer_burrow", 170, 156, 3, solid=False)
    P("cs_gnawer_burrow", 192, 84, 3, solid=False)
    P("cs_gnawed_root", 186, 156, 4)
    # ---- the Warden Line: the Ascendancy cordon, a checkpoint gate on the climb, tents, crated loot from the
    # Athenaeum's outbuildings, the sigil banners
    P("bd_gate_barricade", 94, 140, 4)
    P("bd_gate_barricade", 112, 140, 4)
    P("ae_soldier_tent", 124, 152, 6)
    P("ae_soldier_tent", 136, 156, 6)
    P("ae_sigil_banner", 96, 150, 5)
    P("ae_sigil_banner", 120, 144, 5)
    P("ae_crystal_crates", 130, 144, 4)
    P("ae_hover_cart", 146, 154, 4)
    P("tl_vault_crate", 116, 158, 3)
    P("ab_knight_statue", 76, 148, 6)
    P("ff_barricade", 62, 152, 3)
    P("ae_wall_tower", 140, 136, 9)
    # ---- the Meridian Athenaeum: the shut academy across the top of the slope, its door (the dungeon), the spiral
    # library and the archive either side, the court pool, the Undercroft's mouth in the south-west terrace
    P("ae_academy", 100, 196, 22, nudge=0, road_ok=True)
    P("ae_spiral_library", 72, 198, 15)
    P("ae_archive", 128, 186, 12)
    P("ae_winged_column", 88, 184, 6)
    P("ae_winged_column", 112, 184, 6)
    P("ae_guard_statue", 92, 176, 5)
    P("ae_guard_statue", 108, 176, 5)
    P("cs_scholar_statue", 66, 180, 5)
    P("sk_dome_fragment", 140, 186, 4)
    P("cs_chained_gate", 58, 184, 4, nudge=0, road_ok=True)
    # ---- the Crown Stair: lanterns down the last bridge
    P("sk_lantern_pillar", 126, 208, 4, solid=False)
    P("sk_lantern_pillar", 134, 208, 4, solid=False)


def terrace_columns(L):
    """A marble column every ten tiles along the top of each terrace wall, so the steps read as built terraces;
    none where a road climbs through the wall."""
    import numpy as np
    for pts, _hw in RIDGES:
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        for x in range(int(min(xs)) + 6, int(max(xs)) - 4, 10):
            y = int(round(np.interp(x, xs, ys))) - 3
            if not (2 <= x < W - 2 and 2 <= y < H - 2):
                continue
            if road_dist(np.array([x + 0.5]), np.array([y + 0.5]))[0] > -5:
                continue
            if sea(np.array([x + 0.5]), np.array([y + 0.5]))[0] > -2:
                continue
            L.prop("ae_avenue_column", x, y, 5, path_dir=_dir("ae_avenue_column"), solid="core", nudge=0)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: cool silver light, and motes off the crystal lamps drifting up
SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.20, "breathe": 0.10}
SCREEN_PARTICLES = {"sprites": ["p_wisp_light"], "count": 7, "size": 0.45, "fall": -4, "wind": 8, "sway": 14,
                    "spin": 0}


def generate_lenswold():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
