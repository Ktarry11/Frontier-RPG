"""
Hand-built The Taniwha's Deep (110x90): the Abyss's skull zone. In Maori tradition a taniwha guards deep water, and the Ponaturi are sea-folk who can't bear the light. Whaea Moana, a kaitiaki from Rangi's own iwi, has come down to speak to the guardian, not to fight it. The frontier zone's door is in here.

SPOILERS. A hidden map (world/hidden_zones.py, kind "skull"; Kyle, 14 Nov 2026: "I don't want to see as I want these
to be secrets"). Nothing here says how to find it: the door is placed by tools/build_sea_secrets.py.

BUILT LIKE A SKY MAP (world/underwater_effects, the abyss's look), one table over the deep. Its way out is its one
portal at (55, 87); arriving puts you two tiles north of it. Content: tools/build_hidden_content.py.

THE HOOK (redrawn 23 Dec 2026). What you'd tell a friend: it's a fish hook, ninety paces of it, lying where it was dropped. It's the one that pulled an island up out of the sea, and what guards
it is what it was baited with.
"""
import math

import numpy as np

from tools.zone_shapes import Shapes, dress_module
from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_taniwha_deep"
NAME = "The Taniwha's Deep"
W, H = 110, 90
SEA = "assets/tiles/sea/props/"

#: the one way out (its destination is the secret door's, world/portal_manager reads data/world/secrets.json)
EXIT = (55, 87)
PORTALS = {EXIT: "secret"}
ARRIVALS = [(EXIT[0], EXIT[1] - 2)]
LATER_PORTALS = {}
START = ARRIVALS[0]

TABLE = [(10, 26), (30, 6), (64, 6), (94, 14), (104, 42), (96, 72), (70, 86), (36, 84), (12, 66)]
HOLES = [(58, 48, 6, 5), (26, 40, 4, 3), (84, 34, 4, 3), (70, 72, 3, 3)]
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


S = Shapes(W, H, 612)
LAND = S.many([S.ell(82, 14, 17, 10.5, 0, 0.7, seed=1), S.stroke([(82, 14), (85, 36), (82, 58), (68, 76), (48, 80), (29, 71), (21, 54), (23, 36)], [19, 18, 20, 22, 21, 18, 15, 5], 0.8, seed=2),
               S.poly([(24, 30), (15, 46), (30, 48), (42, 53), (33, 40)], 0.5, smooth=False, seed=3), S.stroke([(26, 68), (12, 67), (-4, 66)], [13, 9, 8], 0.5, seed=4), S.stroke([(55, 95), (55, 78)], [10, 13], 0.5, seed=5)])
LASHING = S.many([S.stroke([(72, y), (97, y - 2)], 1.1, 0.1, smooth=False, seed=3 + i) for i, y in enumerate((21, 24, 27, 30))]) & LAND.grow(-0.5)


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
BURNED_PATCHES = [(20, 24, 8, 5), (90, 46, 6, 4)]
LAWN_PATCHES = [(30, 70, 8, 6)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.05
GRADE = None
TINT = (0.9, 0.93, 1.0)
DROP = None
GAPS = [("ell", EXIT[0], EXIT[1] - 2, 5, 3)]

ROADS = {'in': ([(55, 87), (55, 72)], 2.2), 'wind': ([(55, 72), (34, 62), (28, 22), (56, 16), (86, 24), (88, 58), (70, 62)], 2.0)}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the one person here (tools/build_hidden_content.py writes the record)
NPC_POSITIONS = {'hz_taniwha_moana': (30, 70)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [(NAME, 0, 0, W, H, None)] + [("The Guardian's Shelf", 40, 30, 40, 32, None), ('The Ponaturi Houses', 8, 8, 40, 40, None), ('The Dark Gardens', 66, 8, 40, 36, None), ('The Long Fall', 70, 52, 36, 34, None), ("The Kaitiaki's Stone", 20, 58, 40, 30, None)]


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
dress_module(globals(), SPEC, sunk=[(LASHING, -0.6)], ground=[("lash", ("azshara/ground/az_wet_marble.png", 0.95, 0.6), LASHING, 3.8, 0.2, True)])


def build_layout():
    AL = E.make_layout_class(SPEC, NAME, 'A deep shelf where the taniwha guards the way down, and the Ponaturi come out of their dark houses at night.', "Eastern Kingdoms - The Eastern Sea", {}, ARRIVALS,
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

    P(SEA, 'ab_glow_anemones', 20, 70, 4)
    P(SEA, 'ab_dark_lightpost', 78, 20, 5)
    P(SEA, 'ab_dark_lightpost', 90, 46, 5)
    P(SEA, 'ab_bones_helmet', 40, 84, 4)
    P(SEA, 'ab_glass_sponge', 80, 18, 5)
    P(SEA, 'ab_sea_pen', 94, 28, 5)
    P(SEA, 'ab_tube_worms', 84, 64, 4)
    P(SEA, 'ab_glow_fan', 84, 38, 4)
    P(SEA, 'ab_whispering_crack', 76, 78, 4)
    P(SEA, 'ab_deep_clam', 66, 78, 3)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_taniwha_deep():
    L = build_layout()
    register_baked(L.zone)
    UW.apply(L.zone, 'abyss')
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=[EXIT])
