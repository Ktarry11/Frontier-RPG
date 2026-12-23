"""
Hand-built The Bakunawa's Cradle (110x90): the Kelp's skull zone. The Philippine moon-eating serpent's cradle: a ring of giant kelp round a moon-pool of light, with the Siyokoy, the merfolk of the old stories, guarding it. Lolo Teodoro, a fisherman from Samar who grew up on the stories, has followed the moonlight here.

SPOILERS. A hidden map (world/hidden_zones.py, kind "skull"; Kyle, 14 Nov 2026: "I don't want to see as I want these
to be secrets"). Nothing here says how to find it: the door is placed by tools/build_sea_secrets.py.

BUILT LIKE A SKY MAP (world/underwater_effects, the kelp's look), one table over the deep. Its way out is its one
portal at (55, 87); arriving puts you two tiles north of it. Content: tools/build_hidden_content.py.

THE BITE (redrawn 23 Dec 2026). What you'd tell a friend: the clearing's a crescent moon, and the piece that's missing has got tooth marks round the edge. The story says it ate six of the
seven moons. Nobody tells you what it did with them.
"""
import math

import numpy as np

from tools.zone_shapes import Shapes, dress_module
from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_bakunawa_cradle"
NAME = "The Bakunawa's Cradle"
W, H = 110, 90
SEA = "assets/tiles/sea/props/"

#: the one way out (its destination is the secret door's, world/portal_manager reads data/world/secrets.json)
EXIT = (55, 87)
PORTALS = {EXIT: "secret"}
ARRIVALS = [(EXIT[0], EXIT[1] - 2)]
LATER_PORTALS = {}
START = ARRIVALS[0]

TABLE = [(10, 30), (24, 8), (54, 4), (86, 10), (102, 32), (100, 62), (80, 84), (48, 86), (18, 74), (6, 52)]
HOLES = [(30, 58, 4, 3), (84, 28, 3, 3)]
STAIR = ([(EXIT[0], H - 1), (EXIT[0], H - 12)], 3.2)

SKY = UW.sky('kelp')


def land_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = _poly(gx, gy, TABLE) + 0.9 * _wob(gx, gy)
    out = np.minimum(out, _seg_dist(gx, gy, STAIR[0]) - STAIR[1])
    for (cx, cy, rx, ry) in HOLES:
        r = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
        out = np.maximum(out, (1.0 - r) * ry + 0.4 * _wob(gx * 2, gy * 2))
    return out


S = Shapes(W, H, 633)
_bite = S.many([S.ell(68 + 30 * math.cos(math.radians(a)), 35 + 27 * math.sin(math.radians(a)), 7.5, 7.0, 0, 0.3, seed=4 + i % 5) for i, a in enumerate(range(60, 270, 19))]) + S.ell(72, 32, 32, 28, 0, 0.4, seed=2)
LAND = (S.ell(53, 45, 50, 42, 0, 0.8, seed=1) - _bite) + S.stroke([(55, 92), (55, 80)], [10, 13], 0.6, seed=3)
SHINE = LAND.grow(-1) & S.ell(68, 38, 44, 40, 0, 1.0, seed=7)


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
CORRUPT_PATCHES = [(14, 48, 8, 6), (92, 46, 8, 6), (60, 14, 8, 5)]
BURNED_PATCHES = [(84, 64, 7, 5), (22, 30, 6, 4)]
LAWN_PATCHES = [(55, 46, 12, 10)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.05
GRADE = None
TINT = (0.95, 0.98, 1.0)
DROP = None
GAPS = [("ell", EXIT[0], EXIT[1] - 2, 5, 3)]

ROADS = {'in': ([(55, 87), (55, 70)], 2.2), 'ring': ([(55, 70), (34, 58), (36, 30), (55, 22), (76, 30), (78, 58), (55, 70)], 2.0)}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the one person here (tools/build_hidden_content.py writes the record)
NPC_POSITIONS = {'hz_cradle_teodoro': (22, 72)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [(NAME, 0, 0, W, H, None)] + [('The Moon-Pool', 40, 32, 30, 30, None), ('The Siyokoy Village', 8, 14, 36, 40, None), ('The Coiled Halls', 70, 10, 36, 40, None), ('The Drowned Shrine', 66, 52, 40, 34, None), ('The Kelp Gate', 30, 62, 50, 28, None)]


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
dress_module(globals(), SPEC, sunk=[], ground=[("shine", ("sky/ground/wt_glow_water.png", 0.8, 0.6), LAND - LAND.grow(-1.8), 1.8, 1.6)], glows=[(SHINE, (170, 225, 255), 8.0, 0.14)])


def build_layout():
    AL = E.make_layout_class(SPEC, NAME, 'A round hole in the kelp forest where the moonlight comes straight down, and where the Bakunawa sleeps coiled under it, waiting for the moon.', "Eastern Kingdoms - The Eastern Sea", {}, ARRIVALS,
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

    P(SEA, 'kf_kelp_stalk', 14, 24, 8)
    P(SEA, 'kf_kelp_stalk', 20, 20, 8)
    P(SEA, 'kf_kelp_stalk', 12, 64, 8)
    P(SEA, 'kf_kelp_stalk', 84, 76, 8)
    P(SEA, 'kf_murloc_hut', 20, 24, 5)
    P(SEA, 'kf_murloc_hut', 30, 40, 5)
    P(SEA, 'kf_naga_shrine', 84, 70, 6)
    P(SEA, 'kf_holdfast', 16, 58, 6)
    P(SEA, 'kf_gas_bladders', 60, 82, 4)
    P(SEA, 'kf_fallen_stalk', 40, 76, 4)
    P(SEA, 'sea_glow_clam', 24, 42, 3)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_bakunawa_cradle():
    L = build_layout()
    register_baked(L.zone)
    UW.apply(L.zone, 'kelp')
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=[EXIT])
