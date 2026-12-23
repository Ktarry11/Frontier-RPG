"""
Hand-built The Challenger Deep (100x84): the sea's frontier zone, behind the Taniwha's Deep. The Mariana Trench's floor, the Challenger Deep, with the Bloop (the 1997 ultra-low-frequency sound) as a living thing, the hadal fish and a light at the very bottom that the Lastglow scout has been counting. The old-god thread is hinted only: whatever is under the sound isn't met here. An Oaren hermit, the Last Listener, sits at the edge.

SPOILERS. A hidden map (world/hidden_zones.py, kind "frontier"; Kyle, 14 Nov 2026: "I don't want to see as I want these
to be secrets"). Nothing here says how to find it: the door is placed by tools/build_sea_secrets.py.

BUILT LIKE A SKY MAP (world/underwater_effects, the abyss's look), one table over the deep. Its way out is its one
portal at (50, 81); arriving puts you two tiles north of it. Content: tools/build_hidden_content.py.

THE KEYHOLE (redrawn 23 Dec 2026). What you'd tell a friend: the bottom of the world's the shape of a keyhole, and something on the other side's got its eye to it.
"""
import math

import numpy as np

from tools.zone_shapes import Shapes, dress_module
from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_challenger_deep"
NAME = 'The Challenger Deep'
W, H = 100, 84
SEA = "assets/tiles/sea/props/"

#: the one way out (its destination is the secret door's, world/portal_manager reads data/world/secrets.json)
EXIT = (50, 81)
PORTALS = {EXIT: "secret"}
ARRIVALS = [(EXIT[0], EXIT[1] - 2)]
LATER_PORTALS = {}
START = ARRIVALS[0]

TABLE = [(10, 24), (28, 6), (60, 4), (88, 14), (96, 44), (86, 72), (56, 82), (24, 78), (6, 54)]
HOLES = [(50, 40, 6, 5), (24, 52, 3, 3), (76, 30, 3, 3)]
STAIR = ([(EXIT[0], H - 1), (EXIT[0], H - 12)], 3.2)

SKY = UW.sky('abyss')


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
LAND = S.many([S.ell(50, 27, 33, 25, 0, 0.6, seed=1), S.poly([(40, 44), (60, 44), (66, 62), (78, 90), (22, 90), (34, 62)], 0.6, smooth=False, seed=2)])
WARD = S.ring(50, 27, 19, 1.5, 0.2, seed=3, squash=0.78) + S.ell(50, 27, 4.5, 3.8, 0, 0.2, seed=4)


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
BURNED_PATCHES = [(16, 30, 6, 4), (84, 38, 5, 4)]
LAWN_PATCHES = []
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.05
GRADE = None
TINT = (0.9, 0.93, 1.0)
DROP = None
GAPS = [("ell", EXIT[0], EXIT[1] - 2, 5, 3)]

ROADS = {'in': ([(50, 81), (50, 66)], 2.0), 'down': ([(50, 66), (28, 60), (22, 28), (50, 18), (78, 26), (80, 56), (60, 62)], 1.9)}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the one person here (tools/build_hidden_content.py writes the record)
NPC_POSITIONS = {'hz_challenger_listener': (40, 72)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [(NAME, 0, 0, W, H, None)] + [('The Listening Ledge', 30, 60, 40, 24, None), ('The Hadal Plain', 8, 14, 38, 40, None), ('The Snailfish Shoals', 60, 8, 38, 34, None), ("The Sound's Hollow", 34, 26, 34, 28, None), ('The Last Light', 62, 46, 34, 30, None)]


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
dress_module(globals(), SPEC, sunk=[(WARD, 0.7)], ground=[("ward", ("sky/ground/wt_glow_water.png", 0.7, 0.8), WARD, 3.2, 0.4, True)], glows=[(WARD, (90, 170, 255), 5.0, 0.28)])


def build_layout():
    AL = E.make_layout_class(SPEC, NAME, 'The bottom of everything. The deepest place the old world knew, come through with the rest, and something down here makes a sound the hydrophones once heard from four thousand miles away.', "Eastern Kingdoms - The Eastern Sea", {}, ARRIVALS,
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

    P(SEA, 'ab_dark_lightpost', 36, 70, 5)
    P(SEA, 'ab_glass_sponge', 24, 26, 5)
    P(SEA, 'ab_sea_pen', 30, 12, 5)
    P(SEA, 'ab_whispering_crack', 50, 30, 5)
    P(SEA, 'ab_vent_cluster', 82, 20, 5)
    P(SEA, 'ab_tube_worms', 66, 76, 4)
    P(SEA, 'ab_glow_anemones', 34, 70, 4)
    P(SEA, 'ab_fallen_lightpost', 62, 74, 4)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_challenger_deep():
    L = build_layout()
    register_baked(L.zone)
    UW.apply(L.zone, 'abyss')
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=[EXIT])
