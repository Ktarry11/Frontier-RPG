"""
Hand-built Coffer Ring (190x190), levels 18-22: the island off the Lenswold's Drift Platforms, and the second road to
the capital (docs/coffer_ring_brief.md).

Kyle, 28 Nov 2026: "Ascendancy depot", "Lighthouse post", all four enemies, "Ring / atoll". An atoll of white rock round
the Cloudwell, a lagoon of open sky; the light bridge from the Lenswold lands on the north-west, Farbeacon's lighthouse
stands on the north point, and the levels climb round the ring both ways to the Tithe Yards in the south. The ring is
wider in the south, storm-cut thin in the east, broken once at the Wrack Gap (crossed by a long bridge), and the
Sunward Causeway runs off the south-east toward the capital.

    The Lightbridge Landing .. north-west, where the bridge from the Lenswold lands (18)
    Farbeacon ................ the north point: the lighthouse post, the hub, a low wall round it (18)
    The Wrack Shore .......... east: storm-torn rock and nests, the sky beasts; the Wrack Gap (18-19)
    The Gnawed Rim ........... west: the rim chewed through, the Gnawers; the Underhang's mouth (19-20)
    The Tithe Yards .......... south: the Ascendancy depot, cranes, docks and crate stacks (19-21)
    The Bonded Stores ........ south-west: the store-houses, the loose artifacts; the Bonded Vaults' door (20-22)
    The Sunward Causeway ..... south-east off the Yards: the road to the capital (a later portal)

HARD CONTRACTS (world/portal_manager.py)
  portals  the Lenswold (1,46), back along the light bridge to Drift B; the Underhang (16,112); the Bonded Vaults
           (48,160)
  later    the capital (184,186), at the Causeway's end
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_coffer_ring"
NAME = "The Coffer Ring"
LENSWOLD = "The Lenswold"
W, H = 190, 190
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(1, 46): LENSWOLD, (16, 112): "The Underhang", (48, 160): "The Bonded Vaults",
           (184, 186): "The Crownlands"}
ARRIVALS = [(5, 46), (19, 112), (50, 157), (180, 183)]
LATER_PORTALS = {}
START = (5, 46)

# ---------------------------------------------------------------- the ring
#: the outer shore, clockwise from the north point; wider in the south where the Yards sit
OUTER = [(95, 5), (118, 8), (132, 16), (150, 14), (170, 30), (172, 50), (182, 72), (180, 96), (184, 118), (170, 140),
         (162, 160), (140, 174), (112, 184), (88, 180), (64, 184), (40, 170), (22, 152), (12, 128), (18, 108), (6, 86),
         (10, 60), (24, 40), (34, 20), (62, 12)]
#: the Cloudwell, pushed north so the south of the ring is the broadest, with the Yards' pier jutting in from the south
#: and a bight bitten out of the west rim
INNER = [(96, 34), (116, 40), (132, 38), (146, 56), (150, 76), (158, 96), (146, 112), (136, 128), (116, 128),
         (108, 112), (100, 112), (94, 130), (72, 134), (54, 124), (40, 104), (46, 86), (40, 70), (52, 52), (70, 40)]
#: islets out in the Cloudwell, the rock the ring broke off; nobody walks them
ISLETS_POLY = [
    [(84, 66), (96, 62), (102, 70), (94, 78), (84, 76)],
    [(124, 84), (134, 80), (140, 88), (132, 96), (122, 92)],
    [(72, 108), (78, 104), (82, 110), (76, 114)],
]
#: the Wrack Gap: the storm cut the east of the ring right through
GAP_CUT = ([(150, 92), (186, 88)], 3.2)
#: the lobes off the outer shore, each with a cache, and their necks
LOBES = [
    ([(150, 6), (160, 3), (166, 10), (160, 16), (151, 13)], 0.5),
    ([(182, 128), (188, 124), (189, 134), (184, 138)], 0.4),
    ([(2, 140), (8, 136), (12, 146), (5, 150), (1, 146)], 0.5),
    ([(116, 184), (124, 181), (128, 187), (121, 189), (114, 188)], 0.4),
]
NECKS = [
    ([(146, 18), (156, 9)], 1.5),
    ([(174, 128), (184, 130)], 1.4),
    ([(18, 140), (6, 143)], 1.5),
    ([(116, 178), (121, 185)], 1.4),
]
#: the Sunward Causeway: a narrow spit off the south-east, to the map's corner
CAUSEWAY = ([(146, 160), (164, 172), (178, 182), (186, 187)], 3.2)
#: the light bridge in from the Lenswold, and the long bridge over the Wrack Gap
BRIDGES = [
    ([(0, 46), (14, 46)], 2.8),
    ([(166, 78), (166, 102)], 2.2),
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
    """Rough rock: more wobble than the Lenswold's cut marble."""
    return amp * (1.4 * _puff(gx, gy, 2.3) + 0.5 * np.sin(0.37 * gx + 0.31 * gy) + 0.4 * np.sin(0.69 * gy - 0.33 * gx))


def _warp(gx, gy, amp):
    return (gx + amp * _fbm(gx, gy, 1.7) + 0.5 * amp * _puff(gx, gy, 2.5),
            gy + amp * _fbm(gx, gy, 3.1) + 0.5 * amp * _puff(gx, gy, 4.3))


def _rock_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 2.2)
    ring = np.maximum(_poly(wx, wy, OUTER), -_poly(wx, wy, INNER)) + _wob(gx, gy)
    pts, hw = GAP_CUT
    ring = np.maximum(ring, -(_seg_dist(gx, gy, pts) - hw - 0.6 * _wob(gx, gy, 0.8)))
    c = ring
    for P in ISLETS_POLY:
        c = np.minimum(c, _poly(wx, wy, P) + _wob(gx, gy, 0.6))
    for pts, amp in LOBES:
        c = np.minimum(c, _poly(gx, gy, pts) + _wob(gx, gy, amp))
    for pts, hw in NECKS:
        c = np.minimum(c, _seg_dist(gx, gy, pts) - hw)
    pts, hw = CAUSEWAY
    c = np.minimum(c, _seg_dist(gx, gy, pts) - hw - 0.4 * _wob(gx, gy, 0.6))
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


#: a windier sky than the Lenswold's: lower cloud, more wisps blowing through, the sun lower
SKY = {"far": "sky_far_day", "parallax": 0.35, "drift": 5.0, "wisps": 0.55, "sun": 0.30, "far_tiles": 10,
       "underside": 5.0}


def plaza_field(P, wp):
    """The bridges (the "plaza" layer), over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


ISLETS = []
#: Farbeacon's cistern, a storm pool on the Wrack Shore, the Yards' dock basin
LAKES = {"pools": [(102, 24, 3, 2, 0.0, 0.6), (168, 118, 4, 3, 0.4, 1.4), (100, 160, 6, 3, 0.0, 2.1)]}
DEEP_SHRINK = {"pools": 5.0}
RIVERS = []
FORDS = []
WOODS = []
BELTS = []
CLEARINGS = [
    (8, 46, 6, 5),              # the light bridge's landing
    (95, 22, 14, 9),            # Farbeacon's yard
    (160, 60, 8, 6),            # the Wrack Shore's nesting stacks
    (22, 110, 7, 6),            # the Underhang's mouth
    (100, 158, 20, 10),         # the Tithe Yards
    (52, 156, 9, 6),            # the Bonded Vaults' door
    (140, 160, 6, 5),           # the Causeway's foot
]
#: storm-flattened heather on the Wrack Shore, Gnawer slime on the west rim, burned crates in the Stores, paving in
#: the Yards and Farbeacon
BLUEBELL_PATCHES = [(150, 40, 8, 5), (176, 104, 5, 6)]
CORRUPT_PATCHES = [(28, 96, 8, 6), (26, 126, 6, 5), (20, 76, 5, 4)]
BURNED_PATCHES = [(66, 150, 8, 5), (40, 146, 5, 4)]
PAVED_PATCHES = [(100, 158, 18, 8), (95, 22, 10, 6), (52, 156, 7, 4), (8, 46, 4, 3), (140, 160, 5, 3)]
LUSH = 0.25
GRADE = None
DROP = None

GAPS = [("ell", 5, 46, 4, 3), ("ell", 16, 112, 3, 2), ("ell", 48, 160, 3, 2), ("ell", 182, 185, 3, 3),
        ("ell", 87, 11, 3, 3), ("ell", 112, 32, 3, 3)]

ROADS = {
    "landing":   ([(5, 46), (20, 44), (40, 30), (62, 22), (86, 18), (95, 22)], 2.4),
    "east":      ([(95, 22), (112, 26), (134, 30), (154, 48), (164, 70), (166, 78)], 2.2),
    "wrack":     ([(166, 102), (168, 120), (160, 142), (140, 158)], 2.2),
    "west":      ([(40, 30), (26, 56), (22, 86), (20, 110), (28, 132), (44, 150)], 2.2),
    "yards":     ([(44, 150), (60, 162), (80, 164), (100, 162), (122, 162), (140, 158)], 3.0),
    "vaults":    ([(60, 162), (50, 158)], 1.8),
    "pier":      ([(100, 162), (104, 142), (106, 124)], 2.2),
    "underhang": ([(22, 106), (17, 112)], 1.6),
    "causeway":  ([(140, 158), (156, 166), (170, 176), (182, 185)], 2.2),
}


class _Spec(E.Spec):
    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=[], woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Farbeacon's people stand inside its wall; a few more out round the ring (a later people builder writes them)
NPC_POSITIONS = {
    "cr_lampkeeper":     (96, 22),     # Lampkeeper Ivett Quayle, at the lighthouse door
    "cr_innkeeper":      (110, 35),
    "cr_skiffmaster":    (100, 31),
    "cr_trainer":        (88, 28),
    "cr_quartermaster":  (93, 33),
    "cr_signaller":      (118, 23),
    "cr_mender":         (84, 26),
    "cr_provisioner":    (90, 36),
    "mailbox_cr":        (100, 26),
    "cr_bridge_warden":  (12, 44),     # a Lenswold reader keeping the light bridge
    "cr_wrack_hunter":   (158, 54),    # a hunter in the nesting stacks
    "cr_rim_watcher":    (30, 100),    # a watcher on the Gnawed Rim
    "cr_docker":         (124, 152),   # a dock hand in the Yards who's had enough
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
    ("The Lightbridge Landing", 0, 26, 40, 34, None),
    ("Farbeacon", 72, 4, 46, 36, None),
    ("The Wrack Shore", 130, 18, 60, 140, None),
    ("The Gnawed Rim", 0, 60, 46, 84, None),
    ("The Bonded Stores", 0, 144, 76, 46, None),
    ("The Tithe Yards", 76, 140, 64, 50, None),
    ("The Sunward Causeway", 140, 156, 50, 34, None),
]

#: wind pines on the shore and the south, a few silver trees round the post and the landing, sick ones on the rim
TREE_KINDS = {
    "The Lightbridge Landing": [("sk_silver_tree", 7)],
    "Farbeacon": [("sk_silver_tree", 7)],
    "The Wrack Shore": [("cs_wind_pine", 7)],
    "The Gnawed Rim": [("cs_sick_tree", 6), ("cs_wind_pine", 7)],
    "The Bonded Stores": [("cs_wind_pine", 7)],
    "The Tithe Yards": [("cs_wind_pine", 7)],
    "The Sunward Causeway": [("sk_silver_tree", 7)],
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
    for (cx, cy, rx, ry) in [(8, 46, 6, 5), (95, 22, 20, 16), (160, 60, 6, 5), (20, 111, 5, 4), (100, 158, 22, 10),
                             (51, 158, 6, 5), (140, 160, 5, 4), (182, 185, 4, 4)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "An atoll of white rock round a lagoon of open sky, where the Ascendancy keeps what it "
                             "takes, and a lighthouse has guided every skiff in for thirty years.",
                             "Caelora - The Coffer Ring", PORTALS, ARRIVALS, NPC_POSITIONS)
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


def place_trees(L, seed=7801):
    """Small storm-bent groves of one kind, three to five trees apart; the Ring is bare rock and wind, not forest."""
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
    L.trees_placed = placed
    L.groves = len(centres)


def sprinkle(L):
    """Storm boulders, heather and wind tufts on the open rock; nothing on the paths."""
    import random
    rnd = random.Random(7803)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("cs_storm_boulder", 0.010, 18, 3), ("sk_heather_clump", 0.020, 22, 2), ("sk_wind_tuft", 0.032, 24, 2),
             ("sk_boulder", 0.038, 12, 2)]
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


CHEST_SPOTS = [(150, 30), (172, 70), (170, 134), (128, 168), (80, 166), (34, 152), (16, 72), (40, 40), (60, 140),
               (176, 110)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each lobe's cache (a later secrets builder)
COVERS = [("cs_edge_lookout", 158, 9, 6), ("cs_storm_rod", 186, 131, 4), ("sk_ruin_corner", 6, 144, 4),
          ("cs_broken_signal", 121, 186, 4)]


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    for (n, x, y, h) in COVERS:
        P(n, x, y, h, nudge=0)
    # ---- the Lightbridge Landing: the bridge's pylons, a reader's post
    P("ae_bridge_pylon", 17, 53, 5)
    P("cs_waymarker", 24, 40, 3, solid=False)
    P("ae_field_pavilion", 30, 52, 6)
    # ---- Farbeacon: the lighthouse on the point, the keepers' lodge, the inn, the watchtower, the skiff dock on the
    # inner shore, and a low wall at either side of the yard (the roads in from the landing and the shore are its gates)
    P("sk_lighthouse", 96, 16, 13, nudge=1)
    P("cs_keepers_lodge", 82, 22, 8)
    P("cs_halcyon_inn", 110, 32, 9)
    P("cs_open_watchtower", 118, 20, 9)
    P("ae_skiff_dock", 106, 36, 6)
    P("ae_storm_collector", 104, 14, 5)
    P("cs_farm_wall", 74, 26, 3)
    P("cs_farm_wall", 74, 33, 3)
    P("cs_farm_wall", 124, 30, 3)
    P("cs_farm_wall", 124, 37, 3)
    P("cs_camp_kettle", 92, 28, 2, solid=False)
    P("cs_rope_rail_lantern", 98, 32, 3, solid=False)
    P("cs_washing_line", 86, 34, 3, solid=False)
    # ---- the Wrack Shore: nest stacks, storm rods, wreckage of skiffs that missed the light
    P("sk_column_nest", 156, 58, 7)
    P("sk_column_nest", 166, 64, 7)
    P("cs_bird_nest", 150, 66, 3)
    P("cs_storm_rod", 170, 40, 5)
    P("ae_evac_skiff", 172, 112, 5)
    P("sk_rock_pillar", 160, 130, 7)
    P("cs_storm_boulder", 150, 122, 4)
    P("ae_bridge_pylon", 162, 76, 5)
    P("ae_bridge_pylon", 162, 104, 5)
    # ---- the Gnawed Rim: the rim chewed through, burrows, the Underhang's mouth
    P("cs_gnawer_burrow", 24, 90, 3, solid=False)
    P("cs_gnawer_burrow", 18, 70, 3, solid=False)
    P("cs_gnawer_burrow", 26, 130, 3, solid=False)
    P("cs_gnawed_root", 34, 82, 4)
    P("cs_split_outcrop", 30, 116, 5)
    P("cs_heaved_slab", 12, 98, 4)
    # ---- the Bonded Stores: the store-houses, specimen cases on the doorsteps, the Vaults' door
    P("cs_town_vault", 34, 162, 9)
    P("ae_vault", 66, 168, 10)
    P("cs_salvage_workshop", 22, 146, 8)
    P("cs_specimen_case", 44, 168, 3)
    P("cs_specimen_case", 60, 150, 3)
    P("cs_scroll_crate", 72, 156, 3)
    # ---- the Tithe Yards: the depot, cranes over the dock basin, crate stacks, barracks and the sunburst
    P("ae_barracks", 120, 172, 10)
    P("ae_lancer_hangar", 84, 174, 10)
    P("ae_chain_hoist", 92, 152, 7)
    P("ae_chain_hoist", 110, 150, 7)
    P("ae_grand_dock", 106, 118, 8)
    P("ae_supply_crates", 86, 158, 3)
    P("ae_crystal_crates", 116, 160, 3)
    P("ae_deck_cargo", 108, 166, 3)
    P("cs_tarp_crates", 94, 168, 3)
    P("ae_hover_cart", 128, 156, 4)
    P("ae_sigil_banner", 78, 156, 5)
    P("ae_sigil_banner", 132, 164, 5)
    P("ae_guard_post", 138, 152, 6)
    # ---- the Sunward Causeway: lanterns down the spit, a milestone to the capital
    P("sk_lantern_pillar", 158, 170, 4, solid=False)
    P("sk_lantern_pillar", 172, 180, 4, solid=False)
    P("cs_capital_milestone", 150, 162, 3)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: blown cloud and a lower sun; spray off the rim
SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.16, "breathe": 0.12}
SCREEN_PARTICLES = {"sprites": ["p_wisp_light"], "count": 6, "size": 0.45, "fall": -2, "wind": 22, "sway": 10,
                    "spin": 0}


def generate_coffer_ring():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
