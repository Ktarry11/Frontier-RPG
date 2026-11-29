"""
Hand-built Shattered Reaches (200x180), levels 6-11: the second map of the Aetherian start route, the fractured frontier
where whole pieces of Caelora have broken away (docs/shattered_reaches_brief.md).

Kyle, 28 Nov 2026: "The Breaking", "Refugee camp", "One cave + 5-player dungeon", "Island chain", and "For island chain we
have small teleporters". The thread is in the ground: every island is ragged at its rim, bridges end in nothing, great
chains hold the last of the land together, and in the south the Tether holds Veyl, the island that tore loose and hangs
below it by its chains. The Hanging Deep (10-12, five bosses) is down those chains.

    The Spanfall ........ north: where the White Expanse's Southspan lands, a rescue post on the landing (6-7)
    The Holdfast ........ Anchorhold's island: the camp's gate (the camp is its own map) and Fort Tamsin's outworks (6-7)
    The Fallen Quarter .. east: Lowmere, the settlement half gone over the edge, stripped by salvagers (7-8)
    The Stormreach ...... far east, over a storm current: scorched stone, storm rods, storm beasts (8-9)
    The Pylon Fields .... the middle: cracked crystal pylons, constructs gone wrong, the Severed Vein under them (8-10)
    The Boneshelf ....... west, over a failing skip-stone: the watchtower where Matthias lives, the bones of the fall (9-10)
    The Chainwalk ....... south-west: great chains walked like bridges; the Lowfold's hidden way in at its far end (9-11)
    The Tether .......... south: the anchor-head over the drop where Veyl hangs, and the way down into the Hanging Deep
    The Longspan ........ the bridge south to the Gilded Canopy

LINKS (world/links.py): a storm current from the Fallen Quarter to the Stormreach, a failing skip-stone from the Pylon
Fields to the Boneshelf, and an old skip-stone from the Tether home to the Holdfast so the walk back from the dungeon
isn't a chore. No waterfall sprites anywhere (Kyle, 28 Nov 2026).

HARD CONTRACTS (world/portal_manager.py)
  portals  the White Expanse (100,2), down the Southspan; Anchorhold (62,52); the Severed Vein (122,110);
           the Hanging Deep (134,162)
  later    the Gilded Canopy (116,178), down the Longspan
  hidden   the Lowfold (22,167), behind the toppled tower at the Chainwalk's far end (tools/handbuilt_skull_zones.EXTRA_DOORS)
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_shattered_reaches"
NAME = "The Shattered Reaches"
EXPANSE = "The White Expanse"
TOWN = "Anchorhold"
VEIN = "The Severed Vein"
DEEP = "The Hanging Deep"
W, H = 200, 180
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"

PORTALS = {(100, 2): EXPANSE, (62, 52): TOWN, (122, 110): VEIN, (134, 162): DEEP, (116, 178): "The Gilded Canopy",
           (1, 144): "The North Shardcut"}
ARRIVALS = [(100, 5), (62, 55), (122, 113), (134, 159), (116, 175), (5, 144)]
LATER_PORTALS = {}
START = (100, 5)
#: the Lowfold's way in: behind the toppled watchtower at the end of the Chainwalk, where the chains stop
LOWFOLD_DOOR = (22, 167)

# ---------------------------------------------------------------- the islands
SPANFALL = [(82, 16), (96, 11), (112, 12), (124, 20), (126, 32), (116, 42), (98, 44), (84, 38), (78, 27)]
HOLDFAST = [(46, 46), (64, 40), (84, 46), (92, 58), (88, 72), (76, 82), (58, 82), (44, 72), (40, 58)]
QUARTER = [(122, 42), (140, 36), (158, 40), (168, 52), (166, 68), (152, 78), (134, 76), (122, 66), (116, 54)]
STORMREACH = [(166, 92), (182, 86), (194, 94), (195, 110), (188, 124), (172, 124), (162, 112)]
PYLONS = [(88, 88), (106, 82), (128, 86), (140, 98), (136, 116), (120, 124), (100, 124), (86, 114), (82, 100)]
BONESHELF = [(12, 90), (28, 84), (44, 90), (48, 106), (40, 120), (22, 122), (10, 112)]
CHAINWALK = [(36, 136), (54, 130), (70, 138), (72, 152), (60, 164), (42, 162), (32, 150)]
TETHER = [(98, 138), (116, 132), (136, 138), (146, 152), (138, 168), (116, 172), (100, 166), (94, 152)]

#: the lobes a curious eye goes to: a spur off the Spanfall, the broken edge of Lowmere, the Stormreach's far tip, a
#: spur off the Boneshelf, the rocks below the Tether's anchor-head, and the Chainwalk's far end (the Lowfold's door)
LOBES = [
    ([(128, 10), (136, 8), (140, 14), (134, 20), (128, 18)], 0.6),
    ([(170, 40), (178, 38), (182, 46), (176, 52), (170, 50)], 0.6),
    ([(192, 124), (197, 128), (196, 136), (190, 136), (187, 130)], 0.6),
    ([(4, 96), (10, 94), (12, 102), (6, 106), (3, 102)], 0.5),
    ([(148, 168), (156, 168), (158, 175), (150, 177), (146, 173)], 0.6),
    ([(16, 162), (26, 160), (30, 168), (24, 174), (16, 172)], 0.7),
]

#: the bridges: cracked marble spans between the near islands, great chains walked like bridges to the Chainwalk, the
#: Southspan's end coming in from the White Expanse, and the Longspan out south
BRIDGES = [
    ([(100, 0), (100, 14)], 3.2),               # the Southspan's end, from the White Expanse
    ([(86, 40), (78, 48)], 2.6),                # the Spanfall to the Holdfast
    ([(120, 34), (128, 42)], 2.6),              # the Spanfall to the Fallen Quarter
    ([(84, 76), (94, 88)], 2.6),                # the Holdfast to the Pylon Fields
    ([(130, 76), (126, 88)], 2.4),              # the Fallen Quarter to the Pylon Fields (cracked)
    ([(116, 122), (116, 134)], 2.6),            # the Pylon Fields to the Tether
    ([(94, 120), (68, 140)], 1.9),              # a great chain, the Pylon Fields to the Chainwalk
    ([(70, 150), (96, 150)], 1.9),              # a great chain, the Chainwalk to the Tether
    ([(116, 170), (116, 180)], 3.0),            # the Longspan, south to the Gilded Canopy
    ([(34, 144), (0, 144)], 2.2),               # the Cutters' Span, west off the Chainwalk to the Shardcut
]
NECKS = [
    ([(120, 24), (131, 14)], 1.4),              # the Spanfall out to its spur
    ([(154, 56), (174, 46)], 1.5),              # Lowmere's broken edge
    ([(186, 116), (191, 129)], 1.4),            # the Stormreach's far tip
    ([(16, 100), (7, 100)], 1.4),               # the Boneshelf's spur
    ([(136, 162), (151, 171)], 1.5),            # below the anchor-head
    ([(42, 156), (24, 167)], 1.6),              # the Chainwalk's far end, where the chains stop
]

#: the small teleporters (Kyle: "For island chain we have small teleporters"). (kind, pad, pad); you land two south
LINKS = [
    ("wind", (152, 66), (176, 96)),             # the storm current: the Fallen Quarter out to the Stormreach
    ("skipstone", (88, 104), (40, 102)),        # a failing skip-stone: the Pylon Fields to the Boneshelf
    ("skipstone", (104, 146), (70, 72)),        # an old skip-stone: the Tether home to the Holdfast
]


def _grow(pts, f):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return [(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in pts]


#: playable land first (Kyle, 28 Nov 2026), each island grown about its own centre so the gaps stay chasms, not slivers
SPANFALL, HOLDFAST, QUARTER, PYLONS, TETHER = (_grow(p, 0.9) for p in (SPANFALL, HOLDFAST, QUARTER, PYLONS, TETHER))
STORMREACH, BONESHELF, CHAINWALK = (_grow(p, 0.92) for p in (STORMREACH, BONESHELF, CHAINWALK))


def _reach_in(spans, by=4.0):
    """Every bridge runs a few tiles into the land at both ends, so a shrunk island never leaves one a tile short. A
    span that runs off the map edge isn't lengthened there."""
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
ISLANDS = (SPANFALL, HOLDFAST, QUARTER, STORMREACH, PYLONS, BONESHELF, CHAINWALK, TETHER)


def _wob(gx, gy, amp=1.0):
    """Rims more ragged than the Expanse's: this is broken land."""
    return amp * (2.0 * _puff(gx, gy, 1.9) + 0.8 * np.sin(0.61 * gx + 0.41 * gy) + 0.6 * np.sin(0.93 * gy - 0.47 * gx))


def _warp(gx, gy, amp):
    return (gx + amp * _fbm(gx, gy, 0.9) + 0.55 * amp * _puff(gx, gy, 1.3),
            gy + amp * _fbm(gx, gy, 2.7) + 0.55 * amp * _puff(gx, gy, 3.9))


def _rock_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 3.2)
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
    """Negative on the islands, blurred so every rim is a curve you can walk along."""
    def fn(GX, GY):
        from scipy.ndimage import gaussian_filter
        return gaussian_filter(np.asarray(_rock_raw(GX, GY), np.float32), 1.5 * _GRID_R, mode="nearest")
    return _sample(_cached("rock", fn), gx, gy)


def _sea_exact(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum(rock_field(gx, gy), bridge_mask(gx, gy) + 0.1 * _fbm(gx, gy, 1.0))
    edge = np.maximum.reduce([2.0 - gx, gx - (W - 3.0), -0.5 - gy, gy - (H - 0.5)])
    return np.maximum(land, edge * 3.0)


def sea(gx, gy):
    """The drop: everything that isn't island or bridge."""
    return _sample(_cached("sea", _sea_exact), gx, gy)


#: an unsettled sky: more cloud racing past below, the sun weaker behind it, storm-grey far off
SKY = {"far": "sky_far_day", "parallax": 0.4, "drift": 7.0, "wisps": 0.75, "sun": 0.22, "far_tiles": 10,
       "underside": 6.0}


def plaza_field(P, wp):
    """The bridges (the "plaza" layer), over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


ISLETS = []
#: rain pools on the Stormreach, the Fallen Quarter's cracked cistern, a still pool by Matthias's tower
LAKES = {"pools": [(180, 106, 4, 3, 0.3, 0.4), (142, 58, 3, 2, 0.0, 1.0), (24, 108, 3, 2, 0.6, 1.7)]}
DEEP_SHRINK = {"pools": 6.0}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [
    (100, 8, 8, 5),             # the Spanfall's landing
    (62, 58, 10, 6),            # before Anchorhold's gate
    (140, 58, 12, 9),           # Lowmere
    (178, 104, 10, 9),          # the Stormreach
    (112, 102, 12, 9),          # the Pylon Fields
    (28, 104, 9, 8),            # the Boneshelf
    (52, 148, 9, 7),            # the Chainwalk
    (120, 152, 12, 9),          # the Tether
]
#: crystal grit round the pylons, scorch on the Stormreach, rubble in Lowmere and at Fort Tamsin's outworks
BLUEBELL_PATCHES = [(104, 26, 6, 4), (66, 70, 6, 4)]
CORRUPT_PATCHES = [(112, 104, 13, 10)]
BURNED_PATCHES = [(140, 58, 10, 8), (178, 104, 9, 8), (72, 50, 6, 4)]
PAVED_PATCHES = [(100, 8, 5, 3), (62, 58, 6, 3), (120, 152, 6, 4), (52, 148, 4, 3)]
LUSH = 0.25
GRADE = None
DROP = None

GAPS = [("ell", 100, 8, 5, 3), ("ell", 62, 56, 6, 3), ("ell", 122, 112, 3, 2), ("ell", 134, 158, 4, 3)]

#: the paths: down from the Southspan to the camp, then out to every island, and on to the Tether and the Longspan
ROADS = {
    "landing":  ([(100, 5), (100, 16), (96, 30), (88, 38), (78, 48), (66, 54), (62, 56)], 2.6),
    "quarter":  ([(100, 22), (112, 30), (128, 42), (138, 54), (146, 62)], 2.2),
    "pylons":   ([(66, 58), (74, 68), (86, 80), (96, 90), (110, 100), (118, 110)], 2.4),
    "crack":    ([(138, 62), (130, 76), (124, 92), (116, 102)], 2.0),
    "tether":   ([(112, 104), (116, 120), (116, 134), (118, 146), (126, 156), (132, 160)], 2.4),
    "longspan": ([(118, 146), (116, 160), (116, 176)], 2.4),
    "chains":   ([(98, 114), (82, 128), (66, 140), (54, 148), (40, 156), (30, 162)], 1.8),
    "tie":      ([(66, 146), (84, 150), (100, 150), (116, 150)], 1.8),
    "boneshelf": ([(40, 104), (30, 106), (22, 110)], 1.8),
    "storm":    ([(176, 98), (178, 106), (184, 114)], 1.8),
}


class _Spec(E.Spec):
    """Groves only on the rock."""

    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the people out on the Reaches (tools/build_shattered_reaches_people.py writes their records); most of the zone's
#: people live in Anchorhold, on the camp's own map
NPC_POSITIONS = {
    "sr_rescue_post":  (106, 22),   # Rescuer Brann Holloway, at the Spanfall's rescue post
    "sr_spotter":      (96, 18),    # townsfolk: a spotter watching the landing
    "sr_quarter_crew": (132, 54),   # Salvage-Chief Petra Lunn, of the camp's own salvage crew, in Lowmere
    "sr_pylon_wright": (104, 96),   # Pylon-Wright Eamon Sall, among the cracked pylons
    "sr_stormwatch":   (182, 112),  # Stormwatcher Inez Harrow, out on the Stormreach
    "sr_tether_keeper": (124, 146), # Anchor-Keeper Rhoswen Dale, at the Tether's anchor-head
}
#: Matthias's watchtower on the Boneshelf; Hugo is in Anchorhold, on the camp's map
RECRUIT_SPOTS = {"matthias_kruger": (30, 98)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Spanfall", 74, 0, 64, 46, None),
    ("The Holdfast", 34, 36, 62, 50, None),
    ("The Fallen Quarter", 112, 30, 76, 52, None),
    ("The Stormreach", 156, 82, 44, 58, None),
    ("The Pylon Fields", 78, 78, 66, 50, None),
    ("The Boneshelf", 0, 80, 52, 46, None),
    ("The Chainwalk", 10, 126, 70, 52, None),
    ("The Tether", 88, 128, 74, 46, None),
    ("The Longspan", 108, 170, 16, 10, None),
]

TREE_KINDS = {
    "The Spanfall": [("sk_silver_tree", 7), ("sk_sky_birch", 6)],
    "The Holdfast": [("sk_silver_tree", 7), ("cs_wind_pine", 5), ("sk_sky_birch", 6)],
    "The Fallen Quarter": [("sk_fruit_tree", 6), ("sk_ruin_tree", 6), ("cs_scorched_tree", 5)],
    "The Stormreach": [("cs_scorched_tree", 5), ("sk_wind_tree", 6), ("cs_wind_pine", 5)],
    "The Pylon Fields": [("sk_silver_tree", 7), ("sk_wind_tree", 6)],
    "The Boneshelf": [("sk_ruin_tree", 6), ("cs_wind_pine", 5)],
    "The Chainwalk": [("cs_wind_pine", 5), ("sk_wind_tree", 6)],
    "The Tether": [("sk_silver_tree", 7), ("cs_wind_pine", 5)],
    None: [("sk_silver_tree", 7), ("cs_wind_pine", 5)],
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
    for (cx, cy, rx, ry) in [(100, 8, 7, 5), (62, 56, 10, 6), (140, 58, 8, 6), (178, 104, 7, 6), (112, 104, 8, 7),
                             (28, 102, 7, 6), (52, 148, 6, 5), (122, 152, 9, 7), (122, 112, 4, 3), (134, 160, 5, 4),
                             (LOWFOLD_DOOR[0], LOWFOLD_DOOR[1] - 1, 4, 4)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The fractured frontier where whole pieces of Caelora have broken away: jagged islands "
                             "over deep cloud, cracked bridges and great chains, and the refugee camp at Anchorhold.",
                             "Caelora - The Shattered Reaches", PORTALS, ARRIVALS, NPC_POSITIONS)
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
    for _k, a, b in LINKS:                      # keep the pads and their landings clear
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
    dress_links(L.z, [lk for lk in LINKS if lk[0] == "wind"], ribbons={"wind": "lk_storm_wind"})
    dress_links(L.z, [LINKS[1]], pads={"skipstone": "lk_skipstone_failing"})
    dress_links(L.z, [LINKS[2]], pads={"skipstone": "lk_skipstone_overgrown"})


def _subzone_at(x, y):
    hit = None
    for (key, sx, sy, sw, sh, _d) in SUBZONES:
        if sx <= x < sx + sw and sy <= y < sy + sh:
            hit = key
    return hit


def place_trees(L, want=34, seed=7201):
    """Lone trees standing apart, fewer than on the Expanse: the Reaches are wind-scoured. The islands are small, so a
    grid misses most of the room; instead every spot whose whole disc is free is a candidate, taken in a shuffled order,
    and each tree claims its disc so no two crowns touch (Kyle, 28 Nov 2026: "Ensure props are not overlapping")."""
    import random
    from scipy import ndimage
    rnd = random.Random(seed)
    r = 3
    ok = ndimage.binary_erosion(L.free_mask, np.ones((2 * r + 1, 2 * r + 1), bool))
    cands = list(zip(*np.nonzero(ok)))
    rnd.shuffle(cands)
    placed = 0
    for jy, jx in cands:
        if placed >= want:
            break
        jx, jy = int(jx), int(jy)
        box = L.free_mask[max(0, jy - r):jy + r + 1, max(0, jx - r):jx + r + 1]
        if box.size == 0 or not box.all():
            continue
        kinds = TREE_KINDS.get(_subzone_at(jx, jy)) or TREE_KINDS[None]
        name, h = rnd.choice(kinds)
        where = CSP if name.startswith("cs_") else SKP
        if L.prop(name, jx, jy, h, path_dir=where, solid="core", nudge=0):
            placed += 1
            L.free_mask[max(0, jy - r - 2):jy + r + 3, max(0, jx - r - 2):jx + r + 3] = False
    L.trees_placed = placed


def sprinkle(L):
    """Broken stone, storm boulders and a few tufts; nothing on the paths, the bridges or the links."""
    import random
    rnd = random.Random(7203)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    kinds = [("sk_wind_tuft", 0.010, 20, SKP, 2), ("sk_boulder", 0.016, 14, SKP, 3),
             ("cs_storm_boulder", 0.020, 12, CSP, 3), ("sk_rubble_flowers", 0.026, 10, SKP, 2)]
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


CHEST_SPOTS = [(112, 30), (48, 62), (154, 50), (130, 66), (184, 116), (178, 116), (96, 112), (126, 100), (18, 96),
               (32, 112), (46, 140), (54, 154), (106, 160), (132, 150)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each secret (tools/build_shattered_reaches_secrets.py reads these): a lone tree or a ruin
#: at the end of each lobe, the place a curious eye goes
COVERS = [("cs_wind_pine", 134, 14, 6), ("cs_cottage_ruin", 176, 46, 5), ("cs_scorched_tree", 192, 131, 5),
          ("sk_ruin_tree", 6, 100, 6), ("cs_wind_pine", 152, 173, 6)]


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

    # ---- the Chainwalk's far end, first so nothing crowds it: the toppled watchtower the Lowfold's way in is behind
    C("cs_toppled_tower", LOWFOLD_DOOR[0], LOWFOLD_DOOR[1] + 2, 6, nudge=0)
    # ---- the Spanfall: the Southspan's broken railings, the rescue post on the landing, the snapped second span
    B("cs_rescue_post", 112, 20, 7)
    C("cs_bridge_snap", 88, 22, 4)
    C("cs_fallen_railing", 94, 18, 3)
    C("cs_lamp_sign", 104, 14, 4)
    C("cs_broken_signal", 118, 30, 5)
    C("cs_heaved_slab", 84, 30, 3)
    # ---- the Holdfast: Fort Tamsin's broken outworks before the camp's gate, the garrison's torn standard
    B("cs_open_watchtower", 48, 52, 8)
    B("cs_open_watchtower", 80, 52, 8)
    C("cs_torn_standard", 56, 60, 4)
    C("cs_torn_standard", 70, 60, 4)
    C("cs_armour_pile", 46, 66, 3)
    C("cs_collapsed_leanto", 74, 74, 3)
    C("cs_chain_anchor", 86, 66, 4)
    C("cs_signpost", 72, 64, 4)
    # ---- the Fallen Quarter: Lowmere, half gone over the edge, salvagers' carts among the ruins
    B("cs_patched_cottage", 128, 48, 7)
    C("cs_cottage_ruin", 148, 48, 5)
    C("cs_cottage_ruin", 154, 62, 5)
    C("cs_cottage_ruin", 136, 70, 5)
    B("cs_salvage_workshop", 146, 66, 7)
    C("cs_overturned_cart", 140, 52, 3)
    C("cs_salvage_pile", 150, 56, 3)
    C("cs_salvaged_blocks", 132, 62, 3)
    C("cs_empty_basin", 142, 60, 3)
    C("cs_name_memorial", 126, 58, 4)
    # ---- the Stormreach: storm rods on the scorched stone, a split boulder, a cold brazier the stormwatch keeps
    C("cs_storm_rod", 172, 100, 5)
    C("cs_storm_rod", 186, 108, 5)
    C("cs_storm_rod", 176, 118, 5)
    S("sk_lightning_breach", 182, 96, 5)
    S("sk_rune_circle_storm", 178, 108, 3, solid=False)
    C("cs_split_outcrop", 168, 110, 4)
    S("sk_cold_brazier", 188, 102, 3)
    # ---- the Pylon Fields: cracked pylons, the cracked pylon station, constructs gone wrong, the Vein's mouth
    B("cs_cracked_pylon_station", 112, 92, 8)
    C("cs_tilted_pylon", 96, 98, 6)
    C("cs_tilted_pylon", 130, 104, 6)
    S("sk_engine_pylon", 100, 116, 6)
    S("sk_dormant_golem", 128, 92, 5)
    C("cs_buried_engine", 92, 110, 4)
    C("cs_crystal_dark", 118, 116, 4)
    C("cs_crystal_burst", 126, 112, 4)
    S("sk_giant_gear", 108, 120, 4)
    # ---- the Boneshelf: Matthias's watchtower, the bones of the fall, a memorial the scholars cut
    B("cs_open_watchtower", 30, 94, 8)
    S("sk_toppled_statue", 18, 110, 4)
    C("cs_heaved_slab", 40, 112, 3)
    C("cs_name_memorial", 22, 100, 4)
    S("sk_broken_column", 36, 92, 4)
    # ---- the Chainwalk: the great chains' anchors, the chains themselves heaped where they bit into the rock
    C("cs_chain_anchor", 44, 140, 4)
    C("cs_chain_anchor", 64, 144, 4)
    C("cs_chain_pile", 54, 156, 3)
    C("cs_chain_pile", 40, 150, 3)
    S("sk_sky_chain", 60, 136, 5)
    C("cs_floating_chunk", 34, 142, 4)
    # ---- the Tether: the anchor-head over the drop, its chains going down to Veyl, the keepers' camp
    C("cs_chain_anchor", 136, 156, 5)
    C("cs_chain_anchor", 144, 150, 5)
    S("sk_sky_chain", 130, 164, 6)
    C("cs_patched_shelter", 112, 142, 4)
    C("cs_camp_kettle", 118, 144, 2)
    C("cs_lamp_sign", 128, 150, 4)
    C("cs_crystal_lantern", 106, 158, 4)
    # ---- the Longspan: lamps down the bridge south
    C("cs_crystal_lantern", 120, 174, 4, solid=False)
    C("cs_crystal_lantern", 112, 174, 4, solid=False)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: an unsettled sky: grey light and wind-blown grit and torn leaves (the parallax cloud races faster below)
SCREEN_LIGHT = {"layer": "light_storm_dim", "strength": 0.22, "breathe": 0.18}
SCREEN_PARTICLES = {"sprites": ["p_leaf_grey", "p_dust_mote", "p_seed_dandelion"], "count": 10, "size": 0.5,
                    "fall": 12, "wind": 40, "sway": 22, "spin": 60}


def generate_shattered_reaches():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
