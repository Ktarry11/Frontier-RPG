"""
Hand-built White Expanse (180x150), levels 1-6: the first map of the Aetherian start route, Caelora's quiet northern
frontier (claude/white_expanse_brief.md, docs/worldtree_brief.md "The run to Aurelion").

Kyle, 28 Nov 2026: "Sure zone by zone", "secrets ... we should be able to look at a map and be like 'there's probably
a secret there' like, end of a cove or an outcrop into the water", and "do not slap in the terrible waterfall sprites on
the edges of everything please". No falls prop anywhere: where the Spillgate's stream reaches the cove it runs off in
the ground art.

THE SHAPE: a main island of pale gold grass and white-stone terraces with four smaller islands round it on wide stone
bridges, plenty of coast over the cloud, and the great gold-inlaid bridge running south off the map to the Shattered
Reaches. Lumen Reach, the town, is its own map behind its gate on the main island's north side; the wellstone's
cistern is under it, its old overflow arch (the Spillgate) beside the gate, and the stream that comes out of it waters
the fields all the way to Lowwater Cove. The stream is low, and getting lower: that's the zone's story in the ground.

    The Finding Terraces .. the north-east spur: old white terraces at the island's edge, where the houses find the
                            Earthborn. You wake here (START)
    The Reach Gate ........ Lumen Reach's gate on the main island (the town is its own map)
    The Spillgate ......... the wellstone's overflow arch under the town, and the way down into the cistern
    The Brightfurrow ...... the farms down the stream, west of the gate
    Lowwater Cove ......... where the stream leaves the island, on the west coast
    The Fallen Arches ..... the old monuments in the middle of the island, cracking and coming down
    Sunfold Isle .......... north-west, over a bridge: the shrine, the old stones, the stags
    The Stillworks ........ east, over a bridge: an old crystal works whose constructs have woken wrong
    The Glasswater Terraces south-west, over a bridge: terraces where the crystal in the earth is waking, and the
                            Shardlight Grotto under them
    The Mistrim ........... south-east, over a bridge: the ragged edge where things climb up out of the cloud
    The Southspan ......... the great bridge south to the Shattered Reaches, and its gatehouse

A SKY MAP: the baker cuts the drop out and hangs the islands' rock under them (tools/bake_ashenvale.sky_cut); the renderer
paints the cloud sea below.

HARD CONTRACTS (world/portal_manager.py)
  portals  Lumen Reach (86,41); the Wellstone Cistern (104,44); the Shardlight Grotto (14,116)
           the Shattered Reaches (98,168), down the Southspan (built 28 Nov 2026)
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_white_expanse"
NAME = "The White Expanse"
TOWN = "Lumen Reach"            # the town (Kyle, 28 Nov 2026: "We can call it Lumen Reach")
CISTERN = "The Wellstone Cistern"
GROTTO = "The Shardlight Grotto"
W, H = 196, 170
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"         # Kyle's CS2 to CS7 (docs/caelora_start_art_prompts.md)
BLD = "assets/buildings/"

PORTALS = {(94, 49): TOWN, (112, 52): CISTERN, (22, 124): GROTTO, (98, 168): "The Shattered Reaches"}
ARRIVALS = [(94, 52), (112, 55), (22, 127), (98, 165)]
LATER_PORTALS = {}
START = (138, 38)       # the Finding Terraces: cold stone at the island's edge, where you wake

# ---------------------------------------------------------------- the islands
#: the main island, its north-east spur (the Finding Terraces) and its west cove (Lowwater Cove) in the outline
MAIN = [(64, 50), (78, 43), (94, 44), (108, 40), (120, 38), (130, 33), (140, 28), (149, 31), (149, 42), (141, 50),
        (141, 62), (137, 72), (141, 86), (133, 100), (118, 108), (104, 112), (92, 114), (80, 110), (70, 104),
        (64, 96), (60, 90), (74, 85), (75, 80), (60, 74), (60, 64)]
#: the four smaller islands, each over its own bridge
SUNFOLD = [(14, 22), (28, 15), (43, 16), (49, 25), (46, 37), (34, 43), (20, 40), (13, 31)]
STILLWORKS = [(159, 60), (172, 56), (183, 66), (183, 86), (174, 96), (161, 94), (155, 80), (155, 68)]
GLASSWATER = [(16, 112), (32, 104), (47, 108), (51, 121), (44, 135), (28, 139), (16, 130)]
MISTRIM = [(142, 116), (159, 110), (174, 118), (176, 134), (164, 146), (147, 144), (138, 132)]
#: the lobes a curious eye goes to: a spur off Sunfold's far point, a tail off the Stillworks, a skerry off Glasswater
#: on a natural stone neck, the far rocks off the Mistrim, and the spur beyond the Finding Terraces
LOBES = [
    ([(12, 14), (18, 12), (22, 18), (18, 24), (12, 22)], 0.6),
    ([(178, 96), (184, 102), (180, 108), (174, 104)], 0.6),
    ([(34, 144), (44, 145), (45, 152), (36, 154), (31, 149)], 0.6),
    ([(170, 146), (178, 148), (180, 154), (172, 155), (166, 151)], 0.6),
    ([(154, 18), (162, 16), (166, 22), (160, 26), (154, 24)], 0.6),
]

#: the wide stone bridges, the natural necks to the lobes, and the Southspan
BRIDGES = [
    ([(66, 52), (44, 35)], 2.6),                # the main island to Sunfold Isle
    ([(136, 75), (159, 76)], 2.6),              # to the Stillworks
    ([(68, 100), (46, 116)], 2.6),               # to the Glasswater Terraces
    ([(126, 103), (146, 120)], 2.6),             # to the Mistrim
    ([(98, 110), (98, 169)], 3.2),              # the Southspan, the great bridge south (off the map)
]
NECKS = [
    ([(20, 28), (17, 20)], 1.6),                 # Sunfold's far point out to its spur
    ([(174, 94), (179, 102)], 1.5),              # the Stillworks' tail
    ([(36, 136), (38, 146)], 1.4),              # Glasswater to its skerry, a stone neck
    ([(166, 144), (172, 150)], 1.4),            # the Mistrim to its far rocks
    ([(148, 30), (157, 22)], 1.6),              # the Finding Terraces out to the spur beyond
]

def _grow(pts, f):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return [(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in pts]


#: Kyle, 28 Nov 2026: "having playable land mass is still important. So a delicate mix between 'we are in the sky' and
#: also 'actual places to play'". Every island is grown about its own centre, so the gaps close to short bridges and
#: most of the map is ground; the lobes grow with the island they hang off, so they stay out past its rim.
_SAT = {"sun": SUNFOLD, "still": STILLWORKS, "glass": GLASSWATER, "mist": MISTRIM}
_CENTRE = {k: (sum(p[0] for p in v) / len(v), sum(p[1] for p in v) / len(v)) for k, v in _SAT.items()}
_F = {"sun": 1.26, "still": 1.2, "glass": 1.3, "mist": 1.22}
MAIN = _grow(MAIN, 1.13)
SUNFOLD, STILLWORKS, GLASSWATER, MISTRIM = (_grow(_SAT[k], _F[k]) for k in ("sun", "still", "glass", "mist"))


def _about(pt, key):
    cx, cy = _CENTRE[key]
    f = _F[key]
    return (cx + (pt[0] - cx) * f, cy + (pt[1] - cy) * f)


_LOBE_OF = ["sun", "still", "glass", "mist", None]
LOBES = [([_about(q, k) for q in pts] if k else pts, amp) for (pts, amp), k in zip(LOBES, _LOBE_OF)]
NECKS = [([_about(q, k) for q in pts] if k else pts, hw) for (pts, hw), k in zip(NECKS, _LOBE_OF)]


#: the Spillgate's stream: from the overflow arch under the town, down through the Brightfurrow to Lowwater Cove
STREAM = [(110, 56), (108, 58), (104, 62), (96, 68), (88, 71), (82, 75), (77, 80), (70, 82), (62, 82), (54, 82)]


def _wob(gx, gy, amp=1.0):
    return amp * (1.6 * _puff(gx, gy, 1.7) + 0.6 * np.sin(0.53 * gx + 0.37 * gy) + 0.4 * np.sin(0.81 * gy - 0.4 * gx))


def _warp(gx, gy, amp):
    return (gx + amp * _fbm(gx, gy, 0.7) + 0.55 * amp * _puff(gx, gy, 0.9),
            gy + amp * _fbm(gx, gy, 2.3) + 0.55 * amp * _puff(gx, gy, 3.3))


def _rock_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 3.0)
    c = np.minimum.reduce([_poly(wx, wy, P) for P in (MAIN, SUNFOLD, STILLWORKS, GLASSWATER, MISTRIM)]) + _wob(gx, gy)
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


# ---------------------------------------------------------------- cached, smoothed fields (as the Celestial Expanse)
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
    """Negative on the islands. Blurred on the cached grid so every rim is a smooth curve to walk along (Kyle, 20 Nov
    2026: "dont make them too hard to travel on with tiny paths and snag points")."""
    def fn(GX, GY):
        from scipy.ndimage import gaussian_filter
        return gaussian_filter(np.asarray(_rock_raw(GX, GY), np.float32), 1.6 * _GRID_R, mode="nearest")
    return _sample(_cached("rock", fn), gx, gy)


def _sea_exact(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum(rock_field(gx, gy), bridge_mask(gx, gy) + 0.1 * _fbm(gx, gy, 1.0))
    edge = np.maximum.reduce([2.0 - gx, gx - (W - 3.0), 2.0 - gy, gy - (H - 0.5)])
    return np.maximum(land, edge * 3.0)


def sea(gx, gy):
    """The drop: everything that isn't island or bridge. Extent > 0 is a fall into the sky."""
    return _sample(_cached("sea", _sea_exact), gx, gy)


#: the clear morning sky, the sun low and warm, a few wisps (the Expanse is bright and welcoming)
SKY = {"far": "sky_far_day", "parallax": 0.35, "drift": 4.0, "wisps": 0.45, "sun": 0.42, "far_tiles": 10,
       "underside": 5.0}


def plaza_field(P, wp):
    """The stone bridges (the "plaza" layer), over the gaps only: on the rock you walk on the island's own ground."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


ISLETS = []
#: the Brightfurrow's mill pond, Sunfold's shrine pool, a still pool on the Glasswater Terraces
LAKES = {"pools": [(82, 84, 4, 3, 0.3, 0.6), (30, 26, 4, 3, 0.0, 1.2), (34, 118, 4, 3, 0.4, 2.1)]}
DEEP_SHRINK = {"pools": 6.0}
#: the Spillgate's stream: shallow all the way (it's low, and getting lower)
RIVERS = [(STREAM, 1.8, -2.0)]
FORDS = []
MESAS = []
RIDGES = []
#: golden groves: Sunfold's stand round the shrine, a copse on the Fallen Arches' rise, a stand by the terraces,
#: orchard trees in the Brightfurrow, the Mistrim's wind-bent few
#: no woods massifs: the trees stand on their own, apart (place_trees)
WOODS = []
BELTS = []
CLEARINGS = [
    (140, 37, 7, 5),            # the Finding Terraces
    (94, 53, 9, 5),             # the Reach Gate
    (112, 55, 5, 4),            # before the Spillgate
    (82, 74, 11, 7),            # the Brightfurrow's farms
    (100, 94, 12, 9),            # the Fallen Arches
    (30, 30, 9, 7),             # Sunfold's shrine
    (168, 76, 10, 9),           # the Stillworks' yard
    (34, 122, 10, 8),           # the Glasswater Terraces
    (158, 128, 10, 8),          # the Mistrim
    (100, 114, 6, 3),            # the Southspan's gatehouse
]
#: sky-flowers on the meadows ("bluebell"), crystal grit on the Glasswater Terraces and round the Stillworks
#: ("corrupt", painted as crystal sand), old rubble at the Fallen Arches ("burned")
BLUEBELL_PATCHES = [(128, 48, 7, 4), (30, 36, 6, 4), (82, 56, 6, 3), (120, 80, 6, 4), (78, 98, 6, 4)]
CORRUPT_PATCHES = [(34, 122, 13, 10), (170, 76, 10, 8)]
BURNED_PATCHES = [(100, 94, 9, 6)]
#: white-stone terraces: the Finding Terraces, the Reach Gate's court, the Glasswater Terraces' steps
PAVED_PATCHES = [(140, 37, 6, 4), (94, 53, 6, 3), (34, 122, 5, 4), (100, 94, 4, 3)]
LUSH = 0.4
GRADE = None
DROP = None

GAPS = [("ell", 140, 37, 5, 3), ("ell", 94, 53, 6, 3), ("ell", 112, 55, 3, 2), ("ell", 22, 126, 3, 3)]

#: the paths: the terrace path down to the gate, then out from the gate to every island, and the road south
ROADS = {
    "terraces":   ([(139, 38), (130, 42), (118, 46), (104, 51), (94, 53)], 2.4),
    "spillgate":  ([(104, 51), (112, 55)], 2.0),
    "south":      ([(94, 53), (94, 64), (96, 80), (100, 94), (99, 104), (98, 114)], 2.6),
    "farms":      ([(94, 64), (86, 66), (78, 70), (72, 76), (68, 81)], 2.2),
    "sunfold":    ([(84, 66), (74, 60), (66, 52), (44, 35), (32, 30)], 2.2),
    "stillworks": ([(96, 74), (114, 74), (136, 75), (159, 76), (168, 76)], 2.2),
    "glasswater": ([(98, 98), (84, 100), (68, 100), (46, 116), (34, 122), (24, 126)], 2.2),
    "mistrim":    ([(100, 100), (114, 102), (126, 103), (146, 120), (158, 128)], 2.2),
}


class _Spec(E.Spec):
    """Groves only on the rock, never out over the drop or on a bridge."""

    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the people out on the Expanse (tools/build_white_expanse_people.py writes their records). Most of the zone's people
#: live in Lumen Reach, on the town's own map (tools/handbuilt_caelora_halcyon_reach.py).
NPC_POSITIONS = {
    # the Finding Terraces: the scholar and the cadet who find you
    "we_anselm":       (137, 40),    # Scholar Anselm Brightwater, of the House of Open Hands
    "we_joryn":        (142, 41),    # Cadet Joryn Ash
    # the Brightfurrow
    "we_bede":         (84, 70),     # Farmer Bede Hollin, at the head of his rows
    "we_farmhand":     (76, 78),     # townsfolk: his farmhand
    # the Fallen Arches
    "we_corin":        (105, 98),     # Mason Corin Dask, cataloguing the stones
    # the Southspan's gatehouse
    "we_bridgewarden": (102, 110),    # Bridgewarden Aldous Penn
}
#: where the zone's two recruits stand when Sheet 8's art lands: Marcelo's tent below the Fallen Arches. Pedro keeps
#: his dispensary in Lumen Reach.
RECRUIT_SPOTS = {"marcelo_ibanez": (94, 103)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Brightfurrow", 60, 58, 42, 32, None),
    ("Lowwater Cove", 52, 72, 18, 20, None),
    ("The Fallen Arches", 78, 84, 46, 24, None),
    ("The Reach Gate", 80, 42, 28, 16, None),
    ("The Spillgate", 106, 46, 14, 14, None),
    ("The Finding Terraces", 116, 16, 52, 34, None),
    ("Sunfold Isle", 8, 8, 48, 42, None),
    ("The Stillworks", 148, 52, 40, 60, None),
    ("The Glasswater Terraces", 8, 100, 50, 58, None),
    ("The Mistrim", 128, 108, 60, 50, None),
    ("The Southspan", 88, 108, 22, 50, None),
]

#: gold and blossom trees on the meadows, silver birch on the edges, wind trees out on the Mistrim
SKP_TREE = SKP
TREES = {
    "big":   [(SKP + "sk_gold_tree.png", 8), (SKP + "sk_silver_tree.png", 7)],
    "mid":   [(SKP + "sk_blossom_tree.png", 6), (SKP + "sk_fruit_tree.png", 6), (SKP + "sk_sky_birch.png", 6)],
    "small": [(SKP + "sk_wind_tuft.png", 3), (SKP + "sk_heather_clump.png", 3), (SKP + "sk_bellflowers.png", 2)],
    "woods": [(SKP + "sk_gold_tree.png", 8), (SKP + "sk_blossom_tree.png", 6)],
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
    for (cx, cy, rx, ry) in [(140, 38, 8, 5), (94, 53, 10, 6), (112, 55, 5, 4), (84, 72, 8, 5), (100, 96, 9, 7),
                             (30, 30, 6, 5), (168, 76, 8, 7), (100, 114, 6, 4), (22, 126, 4, 4)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Caelora's quiet northern frontier: pale gold meadows and white-stone terraces over the "
                             "cloud, small farms down a stream, old monuments, and the scholar houses' town, Halcyon "
                             "Reach, where the Earthborn are brought.",
                             "Caelora - The White Expanse", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, list(NPC_POSITIONS.values()) + list(RECRUIT_SPOTS.values()) + CHEST_SPOTS)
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


#: which tree grows where: (subzone rect test, [(sprite, height)])
TREE_KINDS = {
    "The Brightfurrow": [("sk_fruit_tree", 6), ("sk_blossom_tree", 6), ("sk_gold_tree", 7)],
    "Sunfold Isle": [("sk_gold_tree", 8), ("sk_silver_tree", 7)],
    "The Mistrim": [("cs_wind_pine", 5), ("sk_wind_tree", 6)],
    "The Glasswater Terraces": [("sk_silver_tree", 7), ("sk_sky_birch", 6)],
    "The Stillworks": [("sk_gold_tree", 7), ("sk_sky_birch", 6)],
    None: [("sk_gold_tree", 8), ("sk_gold_tree", 7), ("sk_blossom_tree", 6), ("sk_silver_tree", 7)],
}


def _subzone_at(x, y):
    hit = None
    for (key, sx, sy, sw, sh, _d) in SUBZONES:
        if sx <= x < sx + sw and sy <= y < sy + sh:
            hit = key                  # later registrations win, as in the game
    return hit


def place_trees(L, spacing=7.0, keep=0.9, seed=7101):
    """Lone trees standing apart (Kyle, 28 Nov 2026: "Ensure props are not overlapping. I see crystal trees and yellow
    ones overlapping"). A jittered grid, a share kept, and each tree claims a disc round its trunk wide enough for its
    canopy, so no two crowns touch and nothing else is placed under one. One kind per spot, chosen by where it stands."""
    import random
    rnd = random.Random(seed)
    placed = 0
    y = 4.0
    while y < H - 4:
        x = 4.0
        while x < W - 4:
            jx, jy = int(x + rnd.uniform(-3, 3)), int(y + rnd.uniform(-3, 3))
            x += spacing
            if not (0 < jx < W - 1 and 0 < jy < H - 1) or rnd.random() > keep:
                continue
            r = 3
            box = L.free_mask[max(0, jy - r):jy + r + 1, max(0, jx - r):jx + r + 1]
            if box.size == 0 or not box.all():
                continue
            kinds = TREE_KINDS.get(_subzone_at(jx, jy)) or TREE_KINDS[None]
            name, h = rnd.choice(kinds)
            where = CSP if name.startswith("cs_") else SKP
            if L.prop(name, jx, jy, h, path_dir=where, solid="core", nudge=0):
                placed += 1
                L.free_mask[max(0, jy - r - 1):jy + r + 2, max(0, jx - r - 1):jx + r + 2] = False
        y += spacing
    L.trees_placed = placed


def sprinkle(L):
    """Sky-lilies, clover and wind tufts on the meadows, a little; nothing on the paths or the bridges."""
    import random
    rnd = random.Random(7103)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("sk_sky_lilies", 0.007, 18), ("sk_clover_patch", 0.014, 22), ("sk_rubble_flowers", 0.018, 10),
             ("sk_boulder", 0.021, 10)]
    n = {k: 0 for k, _, _ in kinds}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        for name, upto, cap in kinds:
            if r < upto:
                if n[name] < cap and L.prop(name, x, y, 2 if name != "sk_boulder" else 3, path_dir=SKP, solid=False,
                                            nudge=0):
                    n[name] += 1
                    L.free_mask[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = False
                break
    L.clutter = tuple(n.values())


CHEST_SPOTS = [(124, 42), (60, 58), (118, 96), (24, 36), (40, 22), (176, 72), (166, 88), (22, 116), (44, 128),
               (150, 132), (168, 122), (88, 106), (132, 84)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: lone trees standing out on the far rocks (tools/build_white_expanse_secrets.py reads these)
COVERS = [("sk_gold_tree", 13, 17, 8), ("sk_silver_tree", 181, 110, 7), ("sk_gold_tree", 39, 159, 8),
          ("cs_wind_pine", 177, 158, 6), ("sk_blossom_tree", 159, 23, 6), ("sk_silver_tree", 22, 26, 7)]


def dress(L):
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

    # ---- the Finding Terraces: old white terraces at the edge, the lantern the houses keep lit for the found, an arch
    #      with nothing behind it but sky, and a railing along the drop where people wake
    S("sk_lantern_pillar", 134, 35, 5)
    S("sk_half_arch", 146, 33, 6)
    C("cs_edge_railing", 141, 31, 3)
    C("cs_monument_stone", 128, 40, 4)
    C("cs_crystal_lantern", 144, 45, 4)
    # ---- the Reach Gate: Lumen Reach's wall towers either side of the way in, lamps, the signpost at the crossroads
    B("ae_wall_tower", 82, 47, 7)
    B("ae_wall_tower", 106, 46, 7)
    C("cs_crystal_lantern", 88, 53, 4)
    C("cs_crystal_lantern", 100, 53, 4)
    C("cs_signpost", 99, 63, 4)
    # ---- the Spillgate: the overflow arch under the town, its channel running low, a field wellstone gone dim
    S("sk_broken_channel", 106, 60, 3, solid=False)
    C("cs_wellstone_dim", 118, 54, 4)
    # ---- the Brightfurrow: farms down the stream, the houses north of it, the orchard and the barn south of it
    B("cs_farmhouse", 106, 72, 8)
    B("cs_walled_farmhouse", 70, 60, 9)
    B("cs_granary", 81, 57, 7)
    B("cs_windmill", 58, 72, 9)
    B("cs_barn", 62, 98, 7)
    B("ae_gold_orchard", 70, 98, 6)
    B("ae_gold_orchard", 76, 100, 6)
    C("cs_field_wellstone", 96, 76, 4)
    C("cs_water_channel", 100, 79, 3)
    for (x, y) in [(74, 66), (78, 66), (70, 68), (84, 62)]:
        C("cs_sky_wheat", x, y, 3, solid=False, nudge=1)
    for (x, y) in [(78, 88), (82, 89), (74, 90)]:
        C("cs_sky_wheat", x, y, 3, solid=False, nudge=1)
    for (x, y) in [(88, 86), (92, 87), (86, 90)]:
        C("cs_sky_cabbage", x, y, 2, solid=False, nudge=1)
    C("cs_haystack", 66, 68, 3)
    C("cs_wheat_stook", 70, 72, 3)
    C("cs_hay_cart", 88, 62, 3)
    C("cs_scarecrow", 80, 92, 4)
    C("cs_fruit_baskets", 82, 98, 2)
    C("cs_shrine_hive", 66, 104, 3)
    C("cs_stone_trough", 96, 64, 2)
    C("cs_farm_gate", 64, 64, 3)
    C("cs_farm_wall", 60, 63, 3)
    # ---- Lowwater Cove: where the stream goes over, a fisher's lantern on the bank
    C("cs_crystal_lantern", 66, 89, 3)
    C("cs_pergola_bench", 58, 92, 3)
    # ---- the Fallen Arches: the old monuments in the middle of the island, cracking and coming down
    B("kh_monument_arch", 107, 87, 8)
    S("sk_ancient_arch", 110, 95, 7)
    C("cs_flower_arch", 92, 92, 5)
    C("cs_scholar_statue", 98, 101, 5)
    C("cs_monument_stone", 86, 98, 4)
    S("sk_broken_column", 90, 104, 4)
    S("sk_fallen_column", 104, 104, 4)
    S("sk_giant_head", 114, 100, 5)
    C("cs_salvaged_blocks", 100, 92, 3)
    C("cs_patched_shelter", 90, 108, 4)          # Marcelo's tent, below the arches
    # ---- Sunfold Isle: the old shrine by its pool, the ancestor pillar, the bell, the altar, the stones
    C("cs_open_shrine", 34, 20, 5)
    C("cs_wayside_altar", 22, 34, 4)
    S("sk_ancestor_pillar", 18, 30, 6)
    C("cs_monument_stone", 44, 28, 4)
    S("sk_temple_bell", 26, 40, 4)
    C("cs_pergola_bench", 38, 34, 3)
    # ---- the Stillworks: the old crystal works, its engine pylon and the constructs that went to sleep in it
    S("sk_engine_pylon", 168, 66, 7)
    B("ae_crystal_boiler", 176, 76, 7)
    B("ae_construct_cradle", 162, 82, 5)
    S("sk_dormant_golem", 176, 64, 5)
    S("sk_giant_gear", 160, 68, 4)
    C("cs_buried_engine", 170, 88, 4)
    C("cs_salvage_pile", 158, 76, 3)
    C("cs_storm_rod", 180, 84, 4)
    # ---- the Glasswater Terraces: crystal coming up through the old steps, the grotto mouth on the west side
    S("sk_crystal_spire", 40, 112, 6)
    C("cs_crystal_burst", 44, 126, 4)
    C("cs_crystal_dark", 26, 112, 4)
    S("sk_crystal_slab", 28, 118, 4)
    S("sk_crystal_boulder", 38, 132, 4)
    S("sk_small_arch", 32, 108, 5)
    C("cs_waymarker", 46, 118, 3)
    # ---- the Mistrim: the ragged edge, wind-bent pines, a scorched tree, a cold brazier, the lookout over the cloud
    C("cs_wind_pine", 150, 122, 5)
    C("cs_scorched_tree", 166, 136, 5)
    S("sk_rock_pillar", 164, 138, 5)
    S("sk_cold_brazier", 158, 134, 3)
    C("cs_split_outcrop", 144, 136, 4)
    B("cs_edge_lookout", 172, 124, 9)
    # ---- the Southspan: the gatehouse over the bridge's head, lamps down the span
    B("cs_bridge_gatehouse", 98, 116, 9, solid=False, road_ok=True, allow_overlap=True)
    C("cs_crystal_lantern", 102, 128, 4, solid=False)
    C("cs_crystal_lantern", 94, 128, 4, solid=False)
    C("cs_crystal_lantern", 102, 146, 4, solid=False)
    C("cs_crystal_lantern", 94, 146, 4, solid=False)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: Kyle, 28 Nov 2026: "We are including parallex overlay too? Slow moving clouds, sun, etc". The cloud sea below is the
#: renderer's parallax (SKY: drift, wisps and the sun's glow); over the top, the warm morning sun and petals and seed-fluff
#: drifting on the wind across the meadows.
SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.30, "breathe": 0.12}
SCREEN_PARTICLES = {"sprites": ["p_petal_gold", "p_petal_white", "p_seed_dandelion"], "count": 9, "size": 0.5,
                    "fall": 10, "wind": 22, "sway": 18, "spin": 40}


def generate_white_expanse():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
