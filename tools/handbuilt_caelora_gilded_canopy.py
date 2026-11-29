"""
Hand-built Gilded Canopy (210x180), levels 10-16: the third map of the Aetherian start route, the sacred golden forests
(docs/gilded_canopy_brief.md).

Kyle, 28 Nov 2026: "The trees are actually growing faster since the world tree touched the continent. Rampant growth",
"A hanging village", "Two caves", "Big islands, branch bridges". The forest is too big for itself: trees crowd every
island, colossal trunks stand where groves were, the old walkways are crashed and swallowed, and the colossal trees'
own branches have grown out across the gaps until they're the bridges between the islands.

    The Branchfall ...... north: where the Shattered Reaches' Longspan lands, on a bough thrown across the gap (10-11)
    The Sunmother ....... the hub island: Loftwood's tree (the village is its own map, up the lift), its temple (10-11)
    The Gold Wilds ...... east: overgrown beasts in a forest that's doubled in a year (11-13)
    The Strangled Sanctuary  west: a marble sanctuary the growth is swallowing, the Glimmerpools under it (12-14)
    The Felling Camp .... south-east: the Ascendancy's harvest crew, stumps, stacked gold-wood, a cargo skiff (13-15)
    The Rootward ........ south-west: where the roots break the surface and the Gnawers come up behind them; the
                          Rootmother's Hollow under the fastest-growing tree (14-16)
    The Long Branch ..... south: the bough out to the Lenswold

LINKS (world/links.py): fewer than the Reaches, because the branches are the bridges; one skip-stone where a branch grew
too far to cross, the Rootward to the Felling Camp. No waterfall sprites anywhere (Kyle, 28 Nov 2026).

HARD CONTRACTS (world/portal_manager.py)
  portals  the Shattered Reaches (108,2), up the Longspan; Loftwood (98,58), the lift at the Sunmother's foot;
           the Glimmerpools (22,96); the Rootmother's Hollow (60,150)
           the Lenswold (110,178), down the Long Branch
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_gilded_canopy"
NAME = "The Gilded Canopy"
REACHES = "The Shattered Reaches"
TOWN = "Loftwood"
POOLS = "The Glimmerpools"
HOLLOW = "The Rootmother's Hollow"
W, H = 210, 180
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
ASH = "assets/tiles/ashenvale/props/"
FER = "assets/tiles/feralas/props/"

PORTALS = {(108, 2): REACHES, (98, 58): TOWN, (22, 96): POOLS, (60, 150): HOLLOW, (110, 178): "The Lenswold"}
ARRIVALS = [(108, 5), (98, 61), (22, 99), (60, 153), (110, 175)]
LATER_PORTALS = {}
START = (108, 5)

# ---------------------------------------------------------------- the islands
BRANCHFALL = [(88, 12), (110, 7), (130, 12), (134, 26), (122, 36), (100, 38), (86, 30)]
SUNMOTHER = [(68, 46), (98, 40), (126, 46), (138, 62), (132, 84), (110, 94), (84, 92), (64, 80), (58, 60)]
WILDS = [(148, 40), (178, 33), (203, 47), (205, 80), (192, 100), (163, 99), (147, 82), (141, 58)]
SANCTUARY = [(7, 52), (34, 43), (53, 54), (55, 84), (45, 106), (20, 110), (5, 90)]
FELLING = [(130, 112), (160, 105), (188, 115), (192, 140), (173, 160), (144, 157), (127, 138)]
ROOTWARD = [(28, 124), (60, 115), (91, 121), (97, 146), (81, 167), (49, 171), (26, 152)]

#: the lobes: a spur off the Gold Wilds' far side, the Sanctuary's broken terrace, the Felling Camp's stump-point, and the
#: Rootward's root-knuckle where the roots go over the edge
LOBES = [
    ([(196, 22), (204, 20), (207, 28), (200, 34), (194, 30)], 0.6),
    ([(2, 40), (9, 37), (12, 44), (6, 48), (2, 46)], 0.5),
    ([(196, 150), (204, 152), (205, 160), (197, 162), (192, 157)], 0.6),
    ([(10, 160), (18, 158), (21, 166), (14, 172), (8, 168)], 0.6),
]
#: the branch bridges: the colossal trees' own boughs grown across the gaps, wide enough to walk two abreast
BRIDGES = [
    ([(108, 0), (108, 12)], 3.0),               # the Longspan's end, from the Shattered Reaches
    ([(102, 36), (98, 46)], 2.8),               # the Branchfall to the Sunmother
    ([(134, 62), (146, 62)], 2.8),              # the Sunmother to the Gold Wilds
    ([(62, 66), (50, 66)], 2.8),                # the Sunmother to the Sanctuary
    ([(124, 88), (138, 112)], 2.6),             # the Sunmother to the Felling Camp
    ([(36, 104), (44, 122)], 2.6),              # the Sanctuary to the Rootward
    ([(172, 99), (168, 108)], 2.6),             # the Gold Wilds to the Felling Camp
    ([(110, 94), (110, 180)], 3.0),             # the Long Branch, south to the Lenswold
]
NECKS = [
    ([(180, 48), (200, 28)], 1.5),
    ([(22, 58), (6, 43)], 1.5),
    ([(176, 136), (199, 156)], 1.5),
    ([(34, 152), (15, 165)], 1.5),
]
LINKS = [
    ("skipstone", (90, 140), (132, 128)),       # a skip-stone where the branch grew too far: the Rootward to the Felling Camp
]


def _grow(pts, f):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return [(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in pts]


#: big islands with real forest floor (Kyle, 28 Nov 2026: "Big islands, branch bridges"), grown about their own centres
BRANCHFALL = _grow(BRANCHFALL, 0.92)
SUNMOTHER, WILDS, SANCTUARY, FELLING, ROOTWARD = (_grow(p, 0.93) for p in (SUNMOTHER, WILDS, SANCTUARY, FELLING,
                                                                            ROOTWARD))
ISLANDS = (BRANCHFALL, SUNMOTHER, WILDS, SANCTUARY, FELLING, ROOTWARD)


def _reach_in(spans, by=4.0):
    """Every bough runs a few tiles into the land at both ends; one off the map edge isn't lengthened there."""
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
    """Softer rims than the Reaches': this land is whole, just overgrown."""
    return amp * (1.5 * _puff(gx, gy, 2.1) + 0.6 * np.sin(0.47 * gx + 0.33 * gy) + 0.4 * np.sin(0.79 * gy - 0.37 * gx))


def _warp(gx, gy, amp):
    return (gx + amp * _fbm(gx, gy, 1.1) + 0.55 * amp * _puff(gx, gy, 1.9),
            gy + amp * _fbm(gx, gy, 3.1) + 0.55 * amp * _puff(gx, gy, 4.3))


def _rock_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 3.0)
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
        return gaussian_filter(np.asarray(_rock_raw(GX, GY), np.float32), 1.6 * _GRID_R, mode="nearest")
    return _sample(_cached("rock", fn), gx, gy)


def _sea_exact(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum(rock_field(gx, gy), bridge_mask(gx, gy) + 0.1 * _fbm(gx, gy, 1.0))
    edge = np.maximum.reduce([1.0 - gx, gx - (W - 2.0), -0.5 - gy, gy - (H - 0.5)])
    return np.maximum(land, edge * 3.0)


def sea(gx, gy):
    return _sample(_cached("sea", _sea_exact), gx, gy)


#: a warm gold afternoon, the light coming down through the leaves, a little haze
#: Kyle, 28 Nov 2026: over golden forests, not cloud, "So it looks like layers of trees" (tools/make_canopy_backdrop.py):
#: the forest floor's canopy far below, two looser layers of crowns above it, mist between, each at its own speed
SKY = {"layers": [
    {"name": "canopy_far", "tiles": 9, "parallax": 0.22, "drift": 0.0, "mist": 0.30},
    {"name": "canopy_mid", "tiles": 13, "parallax": 0.42, "drift": 0.0, "mist": 0.18},
    {"name": "canopy_near", "tiles": 19, "parallax": 0.62, "drift": 0.0},
], "sun": 0.5, "underside": 4.0}


def plaza_field(P, wp):
    """The branch bridges (the "plaza" layer), over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


ISLETS = []
#: the turquoise pools under the canopy: the Sanctuary's sacred pool, two in the Wilds, one in the Rootward
LAKES = {"pools": [(30, 72, 5, 3, 0.2, 0.5), (170, 56, 4, 3, 0.0, 1.1), (186, 82, 3, 2, 0.4, 1.6),
                   (74, 132, 4, 3, 0.1, 2.0)]}
DEEP_SHRINK = {"pools": 5.0}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [
    (108, 10, 7, 5),            # the Longspan's landing
    (98, 62, 12, 7),            # the Sunmother's foot, the lift
    (172, 66, 10, 8),           # the Gold Wilds' meadow
    (30, 74, 10, 8),            # the Sanctuary
    (160, 132, 13, 10),         # the Felling Camp
    (62, 146, 10, 8),           # the Rootward
]
#: gold flowers in the meadows, moss and gold ferns under the trees, the camp's churned ground, the Rootward's roots
BLUEBELL_PATCHES = [(172, 66, 8, 5), (110, 24, 6, 3), (80, 74, 6, 4)]
CORRUPT_PATCHES = [(62, 146, 14, 10)]
BURNED_PATCHES = [(160, 132, 12, 9)]
PAVED_PATCHES = [(98, 62, 6, 3), (30, 74, 6, 4), (108, 10, 4, 2)]
LUSH = 0.65
GRADE = None
DROP = None

GAPS = [("ell", 108, 10, 4, 3), ("ell", 98, 62, 6, 3), ("ell", 22, 98, 3, 2), ("ell", 60, 152, 4, 3)]

ROADS = {
    "landing":   ([(108, 5), (108, 16), (104, 30), (100, 44), (98, 56)], 2.6),
    "wilds":     ([(104, 64), (120, 62), (146, 62), (162, 64), (172, 66)], 2.2),
    "sanctuary": ([(92, 64), (74, 66), (50, 66), (36, 70), (30, 74)], 2.2),
    "felling":   ([(104, 72), (116, 82), (138, 112), (152, 126), (160, 132)], 2.2),
    "rootward":  ([(30, 80), (32, 96), (40, 112), (50, 130), (62, 146)], 2.0),
    "pools":     ([(30, 82), (24, 92)], 1.8),
    "southward": ([(104, 74), (108, 88), (110, 100), (110, 176)], 2.4),
    "camp_tie":  ([(166, 100), (164, 116), (160, 128)], 2.0),
}


class _Spec(E.Spec):
    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the people out in the forest (tools/build_gilded_canopy_people.py writes their records); most live in Loftwood
NPC_POSITIONS = {
    "gc_branch_pruner":  (114, 18),   # Pruner Wren Talley, cutting the Longspan's bough back
    "gc_wilds_hunter":   (164, 62),   # Huntress Kesta Varr, of the keepers, in the Gold Wilds
    "gc_bloomwarden":    (36, 70),    # Bloomwarden Aster Lune, tending the swallowed sanctuary
    "gc_defector":       (148, 120),  # Joren Reyne, a feller who walked out of the Felling Camp
    "gc_root_watcher":   (72, 140),   # Rootwatcher Bryn Calloway, watching the roots break the surface
}
#: Ines in the Sanctuary and Andres at the Felling Camp's edge (Nadim is in Loftwood); placed after the route's zones
RECRUIT_SPOTS = {"ines": (26, 66), "andres_villalobos": (140, 126)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [
    ("The Branchfall", 80, 0, 60, 42, None),
    ("The Sunmother", 54, 38, 88, 60, None),
    ("The Gold Wilds", 138, 18, 72, 86, None),
    ("The Strangled Sanctuary", 0, 34, 60, 80, None),
    ("The Felling Camp", 120, 100, 90, 66, None),
    ("The Rootward", 0, 112, 104, 68, None),
    ("The Long Branch", 104, 96, 14, 84, None),
]

#: the forest, by where it stands: colossal gold trees on the Sunmother and in the Wilds, sick and strangled ones round
#: the sanctuary, stumps and young growth at the camp, root-heavy ones in the Rootward
TREE_KINDS = {
    "The Branchfall": [("cs_great_tree", 9), ("sk_gold_tree", 8), ("cs_young_tree", 6)],
    "The Sunmother": [("cs_great_tree", 10), ("sk_gold_tree", 8), ("sk_weeping_gold", 8), ("cs_young_tree", 6)],
    "The Gold Wilds": [("cs_great_tree", 10), ("sk_gold_tree", 8), ("sk_weeping_gold", 8), ("cs_young_tree", 6)],
    "The Strangled Sanctuary": [("cs_great_tree", 9), ("sk_weeping_gold", 8), ("cs_hollow_trunk", 6)],
    "The Felling Camp": [("cs_young_tree", 6), ("sk_gold_tree", 8)],
    "The Rootward": [("cs_great_tree", 9), ("cs_hollow_trunk", 6), ("sk_ruin_tree", 6)],
    None: [("sk_gold_tree", 8), ("cs_young_tree", 6)],
}


def _grid():
    ys, xs = np.mgrid[0:H, 0:W]
    return xs + 0.5, ys + 0.5


def drop_mask(L=None):
    return sea(*_grid()) > 0


def on_a_bridge(pad=1.5):
    return bridge_mask(*_grid()) < pad


#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear of trees, with its cover in front
HIDDEN_DOOR = (54, 165)


def in_a_camp():
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (cx, cy, rx, ry) in [(HIDDEN_DOOR[0], HIDDEN_DOOR[1] - 1, 4, 4), (108, 9, 6, 5), (98, 62, 10, 6), (172, 66, 8, 6), (30, 74, 8, 6), (160, 132, 12, 9),
                             (62, 148, 8, 6), (22, 98, 4, 3)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The sacred golden forests, growing faster than they ever have since the World Tree "
                             "touched Caelora: colossal trees, branches grown across the gaps, and Loftwood hung high "
                             "in the oldest of them.",
                             "Caelora - The Gilded Canopy", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.place_links(L, LINKS)
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, list(NPC_POSITIONS.values()) + list(RECRUIT_SPOTS.values()) + CHEST_SPOTS)
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.free_mask[drop_mask(L)] = False
    L.free_mask[on_a_bridge()] = False
    L.free_mask[in_a_camp()] = False
    for _k, a, b in LINKS:
        for (x, y) in (a, b):
            L.free_mask[max(0, y - 3):y + 5, max(0, x - 3):x + 4] = False
    place_trees(L)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    link_pads(L)
    return L


def link_pads(L):
    from tools.link_art import dress_links
    dress_links(L.z, LINKS, pads={"skipstone": "lk_skipstone_overgrown"})


def _subzone_at(x, y):
    hit = None
    for (key, sx, sy, sw, sh, _d) in SUBZONES:
        if sx <= x < sx + sw and sy <= y < sy + sh:
            hit = key
    return hit


def place_trees(L, seed=7301):
    """Groves, not lone trees: Kyle, 28 Nov 2026, "You can have large clumps of trees". Each grove is five to nine trees
    of ONE kind round a centre, their crowns meeting into one canopy (what he didn't want on the Expanse was two kinds
    overlapping, crystal through gold), trunks at least two tiles apart so the grove reads as trees and not a smear,
    and open forest floor between groves. A few lone giants stand in the gaps."""
    import math
    import random
    from scipy import ndimage
    rnd = random.Random(seed)
    # never on a lobe's neck: a grove there walls the lobe off and the sealer closes it, cache and all
    yy, xx = np.mgrid[0:H, 0:W]
    for pts, hw in NECKS:
        L.free_mask[_seg_dist(xx + 0.5, yy + 0.5, pts) < hw + 3.5] = False
    ok = ndimage.binary_erosion(L.free_mask, np.ones((5, 5), bool))
    cands = list(zip(*np.nonzero(ok)))
    rnd.shuffle(cands)
    centres, placed = [], 0
    for cy, cx in cands:
        cx, cy = int(cx), int(cy)
        if not L.free_mask[cy, cx] or any(math.hypot(cx - px, cy - py) < 12 for px, py in centres):
            continue
        kinds = TREE_KINDS.get(_subzone_at(cx, cy)) or TREE_KINDS[None]
        name, h = kinds[rnd.randrange(len(kinds))]
        where = CSP if name.startswith("cs_") else SKP
        trunks = []
        for _ in range(40):
            if len(trunks) >= rnd.randint(5, 9):
                break
            ang, rr = rnd.uniform(0, 6.283), rnd.uniform(0.0, 5.0)
            tx, ty = int(round(cx + rr * math.cos(ang))), int(round(cy + 0.75 * rr * math.sin(ang)))
            if not (2 <= tx < W - 2 and 2 <= ty < H - 2) or not L.free_mask[ty, tx]:
                continue
            if any(math.hypot(tx - ax, ty - ay) < 2.4 for ax, ay in trunks):
                continue
            if L.prop(name, tx, ty, h + rnd.choice((-1, 0, 0, 1)), path_dir=where, solid="core", nudge=0):
                trunks.append((tx, ty))
        if len(trunks) >= 3:
            centres.append((cx, cy))
            placed += len(trunks)
            yy, xx = np.ogrid[0:H, 0:W]
            L.free_mask[(xx - cx) ** 2 + ((yy - cy) / 0.8) ** 2 <= 7.5 ** 2] = False
    L.trees_placed = placed
    L.groves = len(centres)


def sprinkle(L):
    """Gold ferns, glowing mushrooms and mote-bushes under the trees; nothing on the paths, the boughs or the link."""
    import random
    rnd = random.Random(7303)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("cs_gold_fern", 0.012, 30, CSP, 2), ("cs_glow_mushrooms", 0.018, 16, CSP, 2),
             ("cs_mote_bush", 0.024, 14, CSP, 2), ("sk_sun_lilies", 0.028, 12, SKP, 2)]
    n = {k[0]: 0 for k in kinds}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        for name, upto, cap, where, h in kinds:
            if r < upto:
                if n[name] < cap and L.prop(name, x, y, h, path_dir=where, solid=False, nudge=0):
                    n[name] += 1
                    L.free_mask[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = False
                break
    L.clutter = tuple(n.values())


CHEST_SPOTS = [(122, 22), (78, 52), (128, 74), (190, 46), (195, 87), (156, 86), (14, 62), (44, 96), (180, 124),
               (150, 150), (40, 136), (83, 159)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each secret (tools/build_gilded_canopy_secrets.py): one tree or ruin at the end of each lobe
COVERS = [("cs_hollow_trunk", 200, 27, 6), ("cs_broken_shrine", 6, 42, 5), ("cs_rot_stump", 199, 157, 4),
          ("cs_hollow_trunk", 14, 166, 6)]


def dress(L):
    L.prop("cs_hollow_trunk", HIDDEN_DOOR[0], HIDDEN_DOOR[1] + 2, 6, path_dir=CSP, solid="core", nudge=0)
    for (n, x, y, h) in COVERS:
        L.prop(n, x, y, h, path_dir=CSP if n.startswith("cs_") else SKP, solid="core", nudge=0)

    def B(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=BLD, **kw)

    def S(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 3)
        return L.prop(n, x, y, h, path_dir=SKP, **kw)

    def C(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=CSP, **kw)

    def X(n, where, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=where, **kw)

    # ---- the colossal trunks: the Sunmother itself (Loftwood is up it), and the giants that crowd the other islands
    C("cs_colossal_trunk", 98, 54, 16, nudge=0, road_ok=True)
    C("cs_colossal_trunk", 178, 48, 13)
    C("cs_colossal_trunk", 22, 60, 12)
    C("cs_colossal_trunk", 52, 160, 13)          # the fastest-growing tree, over the Rootmother's Hollow
    # ---- the Branchfall: the bough the Longspan lands on, the Pruners' cuts, a lantern
    C("cs_fallen_branch", 120, 26, 4)
    C("cs_branch_lantern", 104, 14, 4)
    C("cs_rope_ladder", 92, 22, 4)
    C("cs_spirit_post", 116, 12, 4)
    # ---- the Sunmother: the lift at the trunk's foot, the tree temple, the keepers' lodge, walkways in the low boughs
    C("cs_lift_basket", 103, 59, 4, nudge=1)
    B("cs_tree_temple", 82, 70, 10)
    B("cs_keepers_lodge", 118, 76, 8)
    C("cs_walk_platform", 72, 54, 4)
    C("cs_hanging_garden", 120, 52, 4)
    C("cs_spirit_post", 88, 84, 4)
    C("cs_offering_bowl", 76, 78, 2)
    C("cs_crashed_walkway", 126, 66, 4)
    # ---- the Gold Wilds: an observatory platform the growth has swallowed, a pool rim, beasts' ground
    B("cs_branch_observatory", 188, 64, 9)
    C("cs_pool_rim", 170, 60, 3, solid=False)
    C("cs_hanging_planter", 192, 58, 3, solid=False)
    C("cs_crashed_walkway", 160, 46, 4)
    C("cs_pod_house", 196, 72, 5)
    C("cs_fallen_branch", 180, 92, 4)
    # ---- the Strangled Sanctuary: the white-marble sanctuary with the growth through it, the sacred pool, the grotto
    B("cs_trunk_sanctuary", 34, 58, 10)
    C("cs_broken_shrine", 20, 80, 5)
    C("cs_black_vine", 42, 64, 4)
    C("cs_black_vine", 14, 70, 4)
    C("cs_sanctuary_bench", 36, 82, 2)
    C("cs_stone_ring", 26, 88, 3, solid=False)
    C("cs_tree_shrine", 46, 90, 4)
    C("cs_root_knot", 18, 94, 4)
    # ---- the Felling Camp: the Ascendancy's harvest crew (Kyle's CS15, 28 Nov 2026): the crystal saw rig, chained
    # gold logs, sap barrels on carts, the felled giants' stumps with the cut showing, the sledges, the winch, the
    # crew's banners, the cargo skiff that hauls it to the capital
    B("ek_sawmill_shed", 152, 124, 8)
    C("cs_crystal_saw_rig", 162, 128, 6)
    C("cs_gold_log_stack", 170, 122, 4)
    C("cs_gold_log_stack", 174, 138, 4)
    B("ae_airship_cargo", 184, 130, 9)
    C("cs_felling_banner", 148, 132, 5)
    C("cs_felling_banner", 168, 114, 5)
    C("cs_sap_barrel_cart", 158, 140, 4)
    C("cs_crystal_winch", 140, 140, 4)
    C("cs_log_sledge", 152, 148, 3)
    C("cs_tarp_crates", 178, 148, 4)
    for (x, y) in [(136, 120), (144, 112), (180, 112), (188, 142), (164, 154), (130, 140)]:
        C("cs_felled_stump", x, y, 4)
    # ---- the Rootward: roots breaking the surface, root crystal, the Hollow's mouth under the fastest tree
    C("cs_root_bridge", 46, 136, 4)
    C("cs_root_knot", 80, 150, 4)
    C("cs_root_crystal", 70, 156, 4)
    C("cs_root_crystal", 40, 146, 4)
    C("cs_withered_ferns", 84, 132, 2, solid=False)
    C("cs_rot_stump", 32, 134, 3)
    C("cs_gnawed_root", 60, 136, 4)              # where the chewing's come up through the roots
    C("cs_gnawer_burrow", 74, 144, 3, solid=False)
    C("cs_gnawer_burrow", 36, 154, 3, solid=False)
    # ---- the Long Branch: lanterns hung along the bough south
    C("cs_branch_lantern", 114, 120, 4, solid=False)
    C("cs_branch_lantern", 106, 150, 4, solid=False)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: gold light coming down through the leaves, and gold leaves and petals drifting down
SCREEN_LIGHT = {"layer": "light_golden_canopy", "strength": 0.32, "breathe": 0.14}
SCREEN_PARTICLES = {"sprites": ["p_petal_gold", "p_leaf_elven", "p_wisp_light"], "count": 11, "size": 0.5,
                    "fall": 9, "wind": 14, "sway": 20, "spin": 40}


def generate_gilded_canopy():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
