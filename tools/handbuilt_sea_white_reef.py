"""
Hand-built The White Reef (110x90): the Shallows' skull zone. A whole reef table bleached bone-white, the old Great Barrier Reef's worst year come through the Integration and kept. Ruth Calloway, a reef scientist out of Townsville, camps on the one living bommie.

SPOILERS. A hidden map (world/hidden_zones.py, kind "skull"; Kyle, 14 Nov 2026: "I don't want to see as I want these
to be secrets"). Nothing here says how to find it: the door is placed by tools/build_sea_secrets.py.

BUILT LIKE A SKY MAP (world/underwater_effects, the shallows's look), one table over the deep. Its way out is its one
portal at (55, 87); arriving puts you two tiles north of it. Content: tools/build_hidden_content.py.

THE BRANCH (redrawn 23 Dec 2026). What you'd tell a friend: it's all one coral. A hundred paces from the root to the tips, white as a bone, and you walk up it like a squirrel.
"""
import math

import numpy as np

from tools.zone_shapes import Shapes, dress_module
from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_white_reef"
NAME = 'The White Reef'
W, H = 110, 90
SEA = "assets/tiles/sea/props/"

#: the one way out (its destination is the secret door's, world/portal_manager reads data/world/secrets.json)
EXIT = (55, 87)
PORTALS = {EXIT: "secret"}
ARRIVALS = [(EXIT[0], EXIT[1] - 2)]
LATER_PORTALS = {}
START = ARRIVALS[0]

TABLE = [(8, 40), (18, 14), (44, 6), (72, 8), (98, 18), (104, 44), (96, 70), (70, 84), (40, 84), (14, 72)]
HOLES = [(56, 44, 7, 6), (30, 30, 4, 3), (82, 58, 4, 3)]
STAIR = ([(EXIT[0], H - 1), (EXIT[0], H - 12)], 3.2)

SKY = UW.sky('shallows')


def land_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = _poly(gx, gy, TABLE) + 0.9 * _wob(gx, gy)
    out = np.minimum(out, _seg_dist(gx, gy, STAIR[0]) - STAIR[1])
    for (cx, cy, rx, ry) in HOLES:
        r = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
        out = np.maximum(out, (1.0 - r) * ry + 0.4 * _wob(gx * 2, gy * 2))
    return out


S = Shapes(W, H, 598)
LAND = S.many([S.stroke(p, w, 1.3, seed=1 + i) for i, (p, w) in enumerate([([(55, 95), (55, 80), (55, 64)], [12, 15, 19]), ([(55, 66), (32, 52), (17, 34), (12, 8)], [18, 16, 14, 9]), ([(32, 52), (37, 30), (36, 6)], [14, 12, 8]), ([(17, 36), (6, 44)], [11, 7]),
    ([(55, 66), (59, 44), (57, 24), (58, 6)], [18, 16, 13, 9]), ([(59, 44), (75, 28), (80, 8)], [14, 13, 9]), ([(55, 66), (80, 62), (96, 44), (103, 20)], [18, 18, 14, 9]), ([(80, 63), (103, 72)], [15, 9]), ([(94, 46), (90, 28)], [11, 7])])])
TIPS = S.many([S.ell(x, y, 5, 5, 0, 0.6, seed=3) for x, y in ((12, 9), (36, 8), (58, 8), (80, 10), (103, 21), (101, 71), (7, 43))]) & LAND


def sea(gx, gy):
    """The drop: the blue round the table and down its holes. Extent > 0 is a fall into the deep."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    edge = np.maximum.reduce([2.0 - gx, gx - (W - 3.0), 2.0 - gy, gy - (H - 1.0)])
    return np.maximum(-LAND(gx, gy), edge * 3.0)


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(W // 2, H // 2, 10, 8)]
CORRUPT_PATCHES = []
BURNED_PATCHES = [(30, 64, 9, 6), (60, 22, 10, 6), (90, 30, 6, 4)]
LAWN_PATCHES = [(86, 64, 8, 6), (20, 24, 7, 5)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.05
GRADE = None
TINT = (0.97, 0.99, 1.02)
DROP = None
GAPS = [("ell", EXIT[0], EXIT[1] - 2, 5, 3)]

ROADS = {'in': ([(55, 87), (55, 70)], 2.2), 'loop': ([(55, 70), (32, 60), (24, 42), (40, 22), (70, 20), (88, 38), (80, 62), (55, 70)], 2.0)}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the one person here (tools/build_hidden_content.py writes the record)
NPC_POSITIONS = {'hz_whitereef_calloway': (84, 66)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [(NAME, 0, 0, W, H, None)] + [('The White Flats', 8, 56, 44, 30, None), ('The Bone Garden', 14, 14, 36, 32, None), ("The Moha-Moha's Shallows", 60, 8, 44, 32, None), ("The Abaia's Pool", 42, 32, 28, 24, None), ('The Last Living Bommie', 70, 52, 34, 32, None)]


def drop_mask(L=None):
    ys, xs = np.mgrid[0:H, 0:W]
    return sea(xs + 0.5, ys + 0.5) > 0


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")
    # the open blue, for fishing: you cast off a ledge into it (world/gathering_manager.is_water)
    z.sea_drop = {(int(x), int(y)) for y, x in zip(*np.nonzero(drop_mask(L)))}


SPEC.rock = SPEC.chasm = None
dress_module(globals(), SPEC, sunk=[], ground=[("tip", ("azshara/ground/az_wet_marble.png", 1.25, 0.4), TIPS, 1.8, 2.5)])


def build_layout():
    AL = E.make_layout_class(SPEC, NAME, 'A reef that died white: the bleached table of a coral garden nobody tends, out past the Outer Reef where the Moha-Moha grazes the dead coral and the Abaia keeps its pool.', "Eastern Kingdoms - The Eastern Sea", {}, ARRIVALS,
                             NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, {}, ARRIVALS, CAVES)
    L.z.set_tile(EXIT[0], EXIT[1], "portal", "interaction")
    E.seal_unreachable(L, START)
    dress(L)
    E.seal_unreachable(L, START)
    E.register_subzones(L, SUBZONES)
    return L


def dress(L):
    def P(d, n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=d, **kw)

    P(SEA, 'sea_table_coral', 86, 62, 5)
    P(SEA, 'sea_anemone_bed', 90, 70, 3)
    P(SEA, 'pw_dive_buoy', 80, 70, 3)
    P(SEA, 'dc_bleached_cluster', 20, 32, 5)
    P(SEA, 'dc_bleached_cluster', 40, 62, 5)
    P(SEA, 'dc_bleached_cluster', 72, 18, 5)
    P(SEA, 'dc_brain_coral_ring', 30, 40, 4)
    P(SEA, 'dc_bleached_cluster', 96, 46, 5)
    P(SEA, 'sea_barnacle_rock', 14, 48, 3)
    P(SEA, 'pw_brass_heap', 62, 78, 3)
    P(SEA, 'dc_giant_clam', 57, 32, 4)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_white_reef():
    L = build_layout()
    register_baked(L.zone)
    UW.apply(L.zone, 'shallows')
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=[EXIT])
