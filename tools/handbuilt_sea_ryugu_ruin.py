"""
Hand-built Ryugu's Ruin (110x90): the Coral's skull zone. The dragon palace under the sea from the Japanese story, come through the Integration in ruins. Old Taro, a fisherman from Tango who says his grandfather's grandfather told the story true, keeps a lantern in the outer gate.

SPOILERS. A hidden map (world/hidden_zones.py, kind "skull"; Kyle, 14 Nov 2026: "I don't want to see as I want these
to be secrets"). Nothing here says how to find it: the door is placed by tools/build_sea_secrets.py.

BUILT LIKE A SKY MAP (world/underwater_effects, the coral's look), one table over the deep. Its way out is its one
portal at (55, 87); arriving puts you two tiles north of it. Content: tools/build_hidden_content.py.

THE TURTLE (redrawn 23 Dec 2026). What you'd tell a friend: the palace is on a turtle's back, and you go in over its tail. It's the turtle from the story, the one that brought the fisherman, and it's
been waiting here for somebody to take home.
"""
import math

import numpy as np

from tools.zone_shapes import Shapes, dress_module
from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_ryugu_ruin"
NAME = "Ryugu's Ruin"
W, H = 110, 90
SEA = "assets/tiles/sea/props/"

#: the one way out (its destination is the secret door's, world/portal_manager reads data/world/secrets.json)
EXIT = (55, 87)
PORTALS = {EXIT: "secret"}
ARRIVALS = [(EXIT[0], EXIT[1] - 2)]
LATER_PORTALS = {}
START = ARRIVALS[0]

TABLE = [(8, 36), (20, 10), (50, 4), (84, 8), (104, 30), (100, 64), (76, 86), (36, 86), (12, 70)]
HOLES = [(55, 30, 6, 4), (28, 62, 4, 3), (86, 60, 4, 3)]
STAIR = ([(EXIT[0], H - 1), (EXIT[0], H - 12)], 3.2)

SKY = UW.sky('coral')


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
SHELL = S.ell(55, 46, 33, 28, 0, 0.5, seed=1)
LAND = S.many([SHELL, S.stroke([(55, 24), (55, 10)], [16, 19], 0.6, seed=2), S.stroke([(34, 30), (20, 20), (7, 9)], [19, 17, 9], 0.7, seed=3), S.stroke([(76, 30), (90, 20), (103, 9)], [19, 17, 9], 0.7, seed=4),
               S.stroke([(36, 64), (24, 76), (13, 84)], [16, 14, 8], 0.7, seed=5), S.stroke([(74, 64), (86, 76), (97, 84)], [16, 14, 8], 0.7, seed=6), S.stroke([(55, 70), (55, 95)], [18, 10], 0.6, seed=7), S.ell(46, 75, 8, 6, 0, 0.4, seed=8)])
_hex = [(47, 33), (63, 33), (70, 46), (63, 59), (47, 59), (40, 46)]
SEAMS = S.many([S.stroke([_hex[k], _hex[(k + 1) % 6]], 1.2, 0.12, smooth=False, seed=3 + k) for k in range(6)] +
               [S.stroke([_hex[k], (55 + (_hex[k][0] - 55) * 2.4, 46 + (_hex[k][1] - 46) * 2.4)], 1.2, 0.12, smooth=False, seed=3 + k) for k in range(6)]) & SHELL.grow(-0.5)
RIM = SHELL - SHELL.grow(-1.8)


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
BURNED_PATCHES = [(22, 30, 6, 4), (90, 34, 6, 4), (30, 80, 6, 4)]
LAWN_PATCHES = [(55, 52, 12, 8)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.05
GRADE = None
TINT = (0.94, 0.96, 1.02)
DROP = None
GAPS = [("ell", EXIT[0], EXIT[1] - 2, 5, 3)]

ROADS = {'in': ([(55, 87), (55, 72)], 2.2), 'court': ([(55, 72), (55, 44)], 2.4), 'wings': ([(22, 50), (88, 50)], 2.0)}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the one person here (tools/build_hidden_content.py writes the record)
NPC_POSITIONS = {'hz_ryugu_taro': (44, 76)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [(NAME, 0, 0, W, H, None)] + [('The Outer Gate', 36, 66, 40, 24, None), ('The Court of Red Coral', 34, 36, 42, 30, None), ('The Turtle Halls', 8, 20, 30, 44, None), ("The Isonade's Moat", 76, 16, 32, 44, None), ("The Dragon's Seat", 36, 4, 40, 26, None)]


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
dress_module(globals(), SPEC, sunk=[(SHELL, -0.9), (SEAMS, 0.6)], ground=[("seam", ("azshara/ground/az_wet_marble.png", 0.62, 0.8), SEAMS, 3.6, 0.2, True), ("rim", ("azshara/ground/az_wet_marble.png", 1.0, 0.7), RIM, 3.0, 0.4, True)])


def build_layout():
    AL = E.make_layout_class(SPEC, NAME, 'The drowned palace of the old story, Ryugu-jo, its halls of red coral fallen in, guarded by the Isonade and haunted by the Umibozu.', "Eastern Kingdoms - The Eastern Sea", {}, ARRIVALS,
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

    P(SEA, 'dc_causeway_pillar', 46, 62, 6)
    P(SEA, 'dc_causeway_pillar', 64, 62, 6)
    P(SEA, 'dc_causeway_pillar', 46, 46, 6)
    P(SEA, 'dc_causeway_pillar', 64, 46, 6)
    P(SEA, 'dc_coral_overhang', 18, 30, 6)
    P(SEA, 'dc_pillar_coral', 92, 26, 6)
    P(SEA, 'dc_oaren_lantern_shrine', 55, 14, 6)
    P(SEA, 'dc_anemone_garden', 24, 64, 4)
    P(SEA, 'dc_trained_fan', 86, 70, 5)
    P(SEA, 'pw_float_lantern', 40, 78, 3)
    P(SEA, 'dc_staghorn_thicket', 88, 22, 5)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_ryugu_ruin():
    L = build_layout()
    register_baked(L.zone)
    UW.apply(L.zone, 'coral')
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=[EXIT])
