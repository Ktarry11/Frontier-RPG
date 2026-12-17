"""
Hand-built Crownlands (200x260), levels 18-24: the last map of the Aetherian start route, the heartlands round Aurelion
(docs/crownlands_brief.md).

Kyle, 29 Nov 2026: "Houses vs Ascendancy", "A great estate", "Ascendancy forces, Garden beasts, Woken guardians",
"A great processional", and the north gate into Aurelion with airships on to the Horde. One long island carries the Sun
Road south from the Crown Stair to Aurelion's north gate; the estates, gardens, monuments and the garrison hang off it
on their own islands, each a different shape, each on its own bridge.

    The Crown Stair Foot .. north: where the stair from the Lenswold lands, the sun temple on its island (18-19)
    The Hanging Gardens ... west: the gardens of houses that fled the levies, gone wild; the Folly Grottoes (19-20)
    The Sun Road .......... the avenue itself: the Ascendancy's checkpoints and levy patrols (20-22)
    Ardenhall's Gate ...... east: House Ardenne's island and the gate to its estate (the town is its own map)
    The Founders' Isles ... east: a loop of monument islets, the houses' founders and the guardians under them (21-22)
    The Valcrest Bastide .. south-west: a house's estate turned garrison; the Levy Vaults under it (22-23)
    The Gate Approach ..... south: the last plaza before the gate; the Sunward Causeway in from the east (23-24)

HARD CONTRACTS (world/portal_manager.py)
  portals  the Lenswold (100,2), up the Crown Stair; Ardenhall (194,114); the Folly Grottoes (20,86); the Levy Vaults
           (28,214); Aurelion (100,258), through the north gate; the Coffer Ring (198,232), along the Sunward Causeway;
           the Founders' Deep (184,196), the Ascendancy's dig on the middle founder's islet (17 Dec 2026)
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_crownlands"
NAME = "The Crownlands"
W, H = 200, 260
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(100, 2): "The Lenswold", (194, 114): "Ardenhall", (20, 86): "The Folly Grottoes",
           (28, 214): "The Levy Vaults", (100, 258): "Aurelion", (198, 232): "The Coffer Ring",
           (184, 196): "The Founders' Deep"}
ARRIVALS = [(100, 5), (189, 114), (22, 90), (30, 210), (100, 253), (193, 232), (184, 192)]
LATER_PORTALS = {}
START = (100, 5)

# ---------------------------------------------------------------- the avenue and the islands off it
#: the Sun Road's island: one long band curving gently south, wider at the three plazas
AVENUE = [(84, 8), (78, 30), (82, 60), (76, 90), (80, 120), (74, 150), (78, 180), (74, 210), (78, 236), (84, 256),
          (116, 256), (122, 236), (126, 210), (122, 180), (126, 150), (120, 120), (124, 90), (118, 60), (122, 30),
          (116, 8)]
PLAZAS = [
    [(80, 12), (100, 8), (120, 12), (126, 28), (116, 40), (84, 40), (74, 28)],                    # the Crown Stair's foot
    [(72, 106), (100, 100), (128, 106), (132, 120), (128, 132), (100, 138), (72, 132), (68, 120)],   # the Middle Plaza
    [(68, 224), (100, 218), (132, 224), (136, 240), (120, 256), (80, 256), (64, 240)],           # the Gate Approach
]
#: the sun temple, a round crown of an island north-east
TEMPLE = [(152, 20), (168, 12), (186, 18), (194, 34), (186, 50), (166, 54), (152, 44), (148, 30)]
#: the Hanging Gardens: a broad terraced island west, its edges stepped like a garden
GARDENS = [(8, 54), (20, 44), (36, 40), (46, 50), (48, 72), (44, 92), (48, 114), (36, 128), (18, 126), (4, 108),
           (2, 88), (6, 68)]
#: House Ardenne's island: compact and kept, a gate at the far end
ARDEN = [(160, 98), (176, 92), (192, 96), (197, 112), (192, 130), (174, 136), (160, 128), (156, 112)]
#: the Founders' Isles: three monument islets in a loop off the avenue's east side
FOUNDER_A = [(154, 152), (166, 148), (176, 156), (174, 170), (160, 174), (150, 164)]
FOUNDER_B = [(178, 182), (190, 176), (197, 188), (193, 200), (180, 202), (172, 192)]
FOUNDER_C = [(150, 200), (162, 196), (170, 208), (164, 220), (150, 220), (144, 210)]
#: the Valcrest Bastide: a squared, walled estate island south-west
VALCREST = [(8, 162), (26, 154), (44, 156), (50, 172), (50, 200), (42, 222), (26, 228), (10, 222), (4, 200), (4, 180)]
ISLANDS = (AVENUE, *PLAZAS, TEMPLE, GARDENS, ARDEN, FOUNDER_A, FOUNDER_B, FOUNDER_C, VALCREST)

#: the lobes, each with a cache: the gardens' north belvedere, the temple's bell-ledge, the far founder's plinth, the
#: Bastide's old south lawn
LOBES = [
    ([(28, 22), (38, 18), (44, 26), (38, 32), (28, 30)], 0.5),
    ([(188, 4), (197, 4), (198, 12), (192, 15), (187, 10)], 0.4),
    ([(193, 206), (199, 205), (199, 215), (194, 217)], 0.4),
    ([(4, 240), (14, 238), (16, 246), (8, 251), (2, 246)], 0.5),
]
NECKS = [
    ([(34, 42), (36, 30)], 1.5),
    ([(182, 22), (191, 10)], 1.4),
    ([(190, 198), (196, 209)], 1.3),
    ([(18, 224), (9, 242)], 2.2),
]
#: the bridges off the avenue, each to its island, and the three ends: the Crown Stair, the gate span, the Causeway
BRIDGES = [
    ([(100, 0), (100, 10)], 2.8),               # the Crown Stair's foot, from the Lenswold
    ([(120, 34), (154, 34)], 2.6),              # the Sun Road to the temple
    ([(80, 64), (46, 64)], 2.6),                # the Sun Road to the Hanging Gardens, north
    ([(70, 108), (46, 108)], 2.4),              # the Middle Plaza to the Hanging Gardens, south
    ([(130, 114), (160, 114)], 3.0),            # the Middle Plaza to Ardenhall's island
    ([(124, 160), (152, 160)], 2.4),            # the Sun Road to the first founder
    ([(172, 168), (182, 182)], 2.0),            # the first founder to the second
    ([(178, 198), (166, 204)], 2.0),            # the second founder to the third
    ([(146, 210), (124, 210)], 2.2),            # the third founder back to the avenue
    ([(76, 190), (48, 190)], 2.8),              # the Sun Road to the Valcrest Bastide
    ([(100, 250), (100, 260)], 4.0),            # the gate span, into Aurelion
    ([(132, 232), (199, 232)], 2.6),            # the Sunward Causeway, in from the Coffer Ring
]
RIDGES = []
MESAS = []
LINKS = []


def _grow(pts, f):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return [(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in pts]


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


#: a warm, golden late afternoon over the heartlands, the light Aurelion's towers catch from the north: honey and
#: amber where the Lenswold is silver and cool
SKY = {"far": "sky_far_gold", "parallax": 0.35, "drift": 3.0, "wisps": 0.30, "sun": 0.42, "far_tiles": 10,
       "underside": 5.0, "side_drop": 3.0, "side_dark": 0.7, "side_col": (40, 30, 20), "lip_light": 26.0}


def plaza_field(P, wp):
    """The bridges (the "plaza" layer), over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


ISLETS = []
#: the crystal waterways: the avenue's long reflecting canals either side of the Middle Plaza, the temple's sun pool,
#: the gardens' fountain basin, the Bastide's moat pond
LAKES = {"pools": [(88, 58, 2, 12, 0.0, 0.4), (112, 58, 2, 12, 0.0, 1.0), (88, 82, 2, 10, 0.0, 1.3),
                   (112, 82, 2, 10, 0.0, 1.6), (88, 162, 2, 12, 0.0, 1.9), (112, 162, 2, 12, 0.0, 2.2),
                   (88, 188, 2, 10, 0.0, 2.4), (112, 188, 2, 10, 0.0, 2.5), (100, 120, 7, 5, 0.0, 2.7),
                   (170, 36, 6, 4, 0.0, 2.8), (28, 100, 6, 4, 0.2, 3.1), (36, 176, 4, 3, 0.0, 3.5)]}
DEEP_SHRINK = {"pools": 6.0}
RIVERS = []
FORDS = []
WOODS = []
BELTS = []
CLEARINGS = [
    (100, 14, 12, 7),           # the Crown Stair's foot
    (170, 34, 10, 8),           # the sun temple's court
    (100, 120, 18, 10),         # the Middle Plaza
    (180, 114, 10, 8),          # Ardenhall's gate court
    (22, 90, 6, 5),             # the Folly Grottoes' mouth
    (28, 196, 14, 12),          # the Bastide's yard
    (100, 236, 22, 10),         # the Gate Approach
    (162, 162, 6, 5), (186, 188, 5, 4), (156, 210, 5, 4),     # the founders' plinths
]
#: flower beds in the gardens and along the avenue, gold-leaf litter under the gold trees ("corrupt"), the Bastide's
#: trampled yard ("burned"), and paving at the plazas, the temple, the gate court and the Bastide
BLUEBELL_PATCHES = [(28, 70, 10, 7), (24, 112, 8, 5), (88, 40, 6, 3), (112, 40, 6, 3), (164, 44, 6, 4)]
CORRUPT_PATCHES = [(36, 52, 6, 4), (14, 96, 5, 4)]
BURNED_PATCHES = [(28, 196, 12, 9)]
PAVED_PATCHES = [(100, 120, 16, 9), (100, 236, 20, 9), (170, 34, 8, 6), (180, 114, 8, 6), (100, 14, 9, 5),
                 (28, 196, 10, 8)]
LUSH = 0.4
GRADE = None
DROP = None

GAPS = [("ell", 100, 9, 4, 3), ("ell", 192, 114, 3, 3), ("ell", 20, 86, 3, 2), ("ell", 28, 214, 3, 2),
        ("ell", 100, 254, 5, 3), ("ell", 196, 232, 3, 2)]

ROADS = {
    "sun_road":  ([(100, 5), (100, 22), (100, 50), (100, 104), (92, 112), (92, 128), (100, 136), (100, 210),
                   (100, 236), (100, 253)], 3.0),
    "plaza_e":   ([(100, 104), (108, 112), (108, 128), (100, 136)], 2.6),
    "temple":    ([(102, 34), (120, 34), (168, 34)], 2.2),
    "gardens_n": ([(98, 64), (46, 64), (36, 68), (24, 80), (21, 88)], 2.2),
    "gardens_s": ([(98, 110), (60, 108), (36, 110)], 2.0),
    "arden":     ([(100, 116), (130, 114), (176, 114), (189, 114)], 2.6),
    "founders":  ([(100, 160), (152, 160), (164, 164), (178, 180), (184, 188), (178, 198), (164, 206),
                   (146, 210), (100, 210)], 2.0),
    "valcrest":  ([(100, 190), (48, 190), (36, 194), (30, 204), (29, 210)], 2.4),
    "causeway":  ([(102, 232), (140, 232), (193, 232)], 2.6),
}


class _Spec(E.Spec):
    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the people out on the road (tools/build_crownlands_people.py writes their records); most live in Ardenhall
NPC_POSITIONS = {
    "cl_stair_footman":   (108, 16),   # an Ardenne footman meeting arrivals off the Crown Stair
    "cl_temple_priest":   (174, 28),   # the sun temple's last priest
    "cl_gardener":        (30, 76),    # a gardener of a house that fled, still working
    "cl_road_pilgrim":    (92, 128),   # a refugee from the north waiting at the Middle Plaza
    "cl_gatewarden":      (178, 108),  # Ardenhall's gatewarden, on the island
    "cl_monument_keeper": (164, 168),  # the keeper of the founders' monuments
    "cl_valcrest_maid":   (82, 184),   # a Valcrest servant who slips out at the bridge
    "cl_gate_clerk":      (110, 242),  # the north gate's old clerk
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
    ("The Crown Stair Foot", 60, 0, 140, 56, None),
    ("The Hanging Gardens", 0, 16, 60, 130, None),
    ("The Sun Road", 60, 56, 86, 166, None),
    ("Ardenhall's Gate", 146, 86, 54, 58, None),
    ("The Founders' Isles", 140, 146, 60, 80, None),
    ("The Valcrest Bastide", 0, 146, 60, 114, None),
    ("The Gate Approach", 56, 222, 144, 38, None),
]

#: the processional stays open: the Sun Road and the Gate Approach get pillars and canals, no groves
OPEN_GROUND = {"The Sun Road", "The Gate Approach"}
#: gold trees round the stair and the temple, blossom in the gardens gone wild, silver ones on the founders,
#: fruit trees in Ardenne's orchard, and the Bastide's lawns cut back to almost nothing
TREE_KINDS = {
    "The Crown Stair Foot": [("sk_gold_tree", 8), ("cs_great_tree", 12)],
    "The Hanging Gardens": [("sk_weeping_gold", 7), ("sk_fruit_tree", 6), ("cs_great_tree", 12)],
    "The Sun Road": [("sk_gold_tree", 8)],
    "Ardenhall's Gate": [("sk_fruit_tree", 6)],
    "The Founders' Isles": [("cs_great_tree", 12)],
    "The Valcrest Bastide": [("sk_weeping_gold", 7)],
    "The Gate Approach": [("sk_gold_tree", 8)],
    None: [("sk_gold_tree", 8)],
}


def _grid():
    ys, xs = np.mgrid[0:H, 0:W]
    return xs + 0.5, ys + 0.5


def drop_mask(L=None):
    return sea(*_grid()) > 0


def on_a_bridge(pad=1.5):
    return bridge_mask(*_grid()) < pad


#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear of trees, with its cover in front
HIDDEN_DOOR = (67, 238)


def in_a_camp():
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (cx, cy, rx, ry) in [(HIDDEN_DOOR[0], HIDDEN_DOOR[1] - 1, 4, 4), (100, 10, 7, 5), (170, 34, 9, 7), (100, 120, 16, 9), (182, 114, 10, 7), (22, 88, 5, 4),
                             (28, 198, 13, 11), (100, 238, 20, 9), (192, 232, 5, 4)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The heartlands round Aurelion: the Sun Road running south to the capital's north gate, the "
                             "houses' estates, gardens and monuments off it on their own islands, and the Ascendancy at "
                             "every bridge.",
                             "Caelora - The Crownlands", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.place_links(L, LINKS)
    E.seal_unreachable(L, START)
    dress(L)
    avenue_columns(L)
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


def place_trees(L, seed=7501):
    """Small planted groves of one kind (Kyle's groves rule): three to five trees, trunks apart, open lawn between,
    clear of every prop already placed. The Crownlands are kept land, not forest."""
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
        if not L.free_mask[cy, cx] or any(math.hypot(cx - px, cy - py) < 23 for px, py in centres):
            continue
        if _subzone_at(cx, cy) in OPEN_GROUND:
            continue                            # the avenue is lined with pillars, not filled with groves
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
    """Sun lilies, gold ferns, honey-coloured boulders and gold crystal in the grass: wild gold, not the Lenswold's clipped
    lawns; nothing on the paths."""
    import random
    rnd = random.Random(7503)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("sk_sun_lilies", 0.014, 22, 2), ("sk_gold_boulder", 0.020, 14, 2), ("cs_gold_fern", 0.028, 20, 2),
             ("sk_crystal_gold", 0.031, 8, 3)]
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


CHEST_SPOTS = [(84, 26), (180, 46), (12, 60), (42, 118), (118, 72), (82, 150), (188, 100), (192, 192),
               (154, 214), (12, 170), (30, 222), (124, 244), (36, 24), (194, 8), (197, 210), (13, 241)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each lobe's cache (tools/build_crownlands_secrets.py): a toppled statue, a ruined gate, a
#: kneeling statue, a dry fountain
COVERS = [("sk_toppled_statue", 36, 26, 5), ("sk_temple_bell", 193, 10, 4), ("kh_kneeling_statue", 196, 211, 4),
          ("sk_dry_fountain", 9, 245, 4)]


def dress(L):
    L.prop("cs_hedge_maze", HIDDEN_DOOR[0], HIDDEN_DOOR[1] + 2, 5, path_dir=CSP, solid="core", nudge=0)
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    for (n, x, y, h) in COVERS:
        P(n, x, y, h, nudge=0)
    # ---- the Crown Stair Foot: lanterns at the stair, a fountain, the first checkpoint of the road
    P("sk_lantern_pillar", 96, 8, 4, solid=False)
    P("sk_lantern_pillar", 104, 8, 4, solid=False)
    P("ae_gold_orchard", 84, 22, 6)
    P("ae_garden_pavilion", 120, 24, 6)
    P("cs_avenue_column_lamp", 90, 34, 4, solid=False)
    P("cs_avenue_column_lamp", 110, 34, 4, solid=False)
    P("bd_gate_barricade", 92, 46, 4)
    P("bd_gate_barricade", 108, 46, 4)
    P("ae_sigil_banner", 116, 48, 5)
    # ---- the sun temple: the temple, its pool, the bell court
    P("cs_sun_temple", 170, 26, 14, nudge=0)
    P("sk_obelisk", 158, 40, 5)
    P("sk_obelisk", 182, 44, 5)
    P("ae_sun_dial", 164, 48, 3)
    # ---- the Hanging Gardens: the fled houses' manors, hanging gardens, follies, the grotto mouth
    P("cs_noble_manor", 24, 58, 12)
    P("cs_hanging_garden", 40, 82, 6)
    P("ae_great_conservatory", 18, 116, 10)
    P("cs_flower_arch", 40, 70, 4)
    P("sk_weeping_gold", 34, 94, 7)
    P("ae_pool_pavilion", 38, 118, 6)
    P("cs_estate_gate", 46, 64, 6, nudge=0, road_ok=True)
    P("sk_toppled_statue", 12, 78, 4)
    # ---- the Sun Road: avenue columns (avenue_columns below), the reflecting canals, checkpoints at the plazas, the
    # Middle Plaza's great fountain, levy carts
    P("ae_magister_statue", 82, 126, 6)
    P("ae_magister_statue", 118, 126, 6)
    P("bd_gate_barricade", 92, 142, 4)
    P("bd_gate_barricade", 108, 142, 4)
    P("ae_soldier_tent", 84, 148, 6)
    P("ae_crystal_crates", 116, 146, 3)
    P("ae_hover_cart", 86, 170, 4)
    P("ae_sigil_banner", 114, 176, 5)
    P("ae_wall_tower", 116, 198, 9)
    # ---- Ardenhall's island: the estate's gatehouse at the far end (the town is its own map), orchard
    P("cs_estate_gate", 192, 108, 8, nudge=0, road_ok=True)
    P("ae_lamp_post", 172, 108, 4, solid=False)
    P("ae_lamp_post", 172, 120, 4, solid=False)
    P("ae_refugee_pavilion", 170, 128, 5)
    P("ae_bench", 166, 104, 2, solid=False)
    # ---- the Founders' Isles: a founder on each islet, the arches between
    P("ae_guard_statue", 162, 154, 7, nudge=0)
    P("cs_guardian_statue", 191, 184, 7, nudge=0)
    P("ae_magister_statue", 158, 214, 7, nudge=0)
    P("kh_monument_arch", 156, 168, 5)
    P("sk_obelisk", 150, 216, 5)
    # ---- the Valcrest Bastide: the manor walled in, barracks, tents in the yard, the vaults' stair
    P("cs_noble_manor", 26, 172, 12)
    P("ae_barracks", 40, 210, 9)
    P("ae_soldier_tent", 14, 198, 6)
    P("ae_soldier_tent", 38, 180, 6)
    P("ae_sigil_banner", 44, 184, 5)
    P("ae_sigil_banner", 44, 198, 5)
    P("ae_wall_tower", 8, 186, 8)
    P("ae_crystal_crates", 20, 212, 3)
    # ---- the Gate Approach: the last plaza, the gate's columns, the Causeway's end
    P("ae_winged_column", 88, 246, 6)
    P("ae_winged_column", 112, 246, 6)
    P("ae_guard_statue", 82, 232, 5)
    P("ae_guard_statue", 122, 240, 5)
    P("bd_gate_barricade", 94, 228, 4)
    P("bd_gate_barricade", 106, 228, 4)
    P("ae_soldier_tent", 74, 240, 6)
    P("sk_lantern_pillar", 186, 228, 4, solid=False)
    P("sk_lantern_pillar", 186, 236, 4, solid=False)


def avenue_columns(L):
    """Gold pillars down both sides of the Sun Road, outside the canals, every twelve tiles, so the avenue reads as a processional;
    none at a bridge, a plaza or a crossing road."""
    xs = [p[0] for p in ROADS["sun_road"][0]]
    ys = [p[1] for p in ROADS["sun_road"][0]]
    for y in range(48, 226, 12):
        if 96 <= y <= 144:
            continue                       # the Middle Plaza
        cx = float(np.interp(y, ys, xs))
        for side in (-15, 15):
            x = int(round(cx + side))
            if road_dist(np.array([x + 0.5]), np.array([y + 0.5]), ["temple", "gardens_n", "gardens_s", "arden",
                                                                      "founders", "valcrest"])[0] > -4:
                continue
            if sea(np.array([x + 0.5]), np.array([y + 0.5]))[0] > -2:
                continue
            L.prop("ae_gold_pillar", x, y, 5, path_dir=_dir("ae_gold_pillar"), solid="core", nudge=0)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: warm gold light, and petals off the gardens drifting across the road
SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.18, "breathe": 0.10}
SCREEN_PARTICLES = {"sprites": ["p_petal_gold"], "count": 7, "size": 0.45, "fall": 6, "wind": 10, "sway": 14,
                    "spin": 30}


def generate_crownlands():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
