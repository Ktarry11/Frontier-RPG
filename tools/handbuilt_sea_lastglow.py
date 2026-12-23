"""
Hand-built Lastglow (100x80): the Oaren's vigil, the Darklight Abyss's town, level 60 (claude/underwater_zone_brief.md,
the finishing list's step 3).

Kyle, 10 Dec 2026: "we need actual towns going down a bit" and "underwater towns are mostly all Oaren people. Some
surface dwellers are allowed down there but very few". The Abyss is no place the Oaren live by choice. Lastglow is
their vigil at the edge of the Glow Plains, a ring of old pale-stone ruins round a watch-light, where wardens and
mourners keep watch over the trench and the sealed door at the bottom of it, as they have for longer than anyone
remembers why. The Keeper of the Sealed Door lives here. It's the last Oaren light before the dark, and the name's the
Deepcallers' for it.

BUILT LIKE A SKY MAP (world/underwater_effects, the abyss's look): the ring stands in the dark.

    the Shelf Stair (50,1) <-> The Glow Plains (90,12): arrive (50,6) coming in
    the Watchfire: the vigil's light in the middle of the ring
    the Wardens' Hall: west, the vigil's wardens
    the Mourners' Steps: east, where the Oaren come to grieve those the deep took
    the Old Stones: south, ruins older than the vigil
    the Trench Window: the south lip, where the trench can be seen far below
    the Guest Stones: north-east, the two surface folk the Oaren let keep watch with them

HARD CONTRACTS (world/portal_manager.py)
  portal   (50,1) <-> The Glow Plains: arrive (50,6) here, (90,16) there
  NPC ids  lg_* (tools/build_sea_lastglow_people.py) and the townsfolk (tools/townsfolk/lastglow.py)

THE FISH (redrawn 23 Dec 2026). What you'd tell a friend: you come down to the last light before the dark, and it's the light on the front of an anglerfish. The town's on its back. It
hasn't moved in living memory, and nobody shouts here, and the children learn to walk before they learn to run.
"""
import math

import numpy as np

from tools.zone_shapes import Shapes, dress_module
from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_lastglow"
NAME = "Lastglow"
W, H = 100, 80
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 and KP1

PORTALS = {(50, 1): "The Glow Plains"}
ARRIVALS = [(50, 6)]
LATER_PORTALS = {}
START = (50, 6)

#: the vigil's ring of old stone, standing in the dark
TABLE = [(6, 30), (16, 10), (36, 4), (64, 4), (86, 12), (96, 32), (92, 56), (76, 72), (50, 78), (24, 72), (8, 54)]
#: the sinkhole in the middle of the ring, round which the Watchfire burns, and a crack in the Old Stones
HOLES = [(50, 42, 5, 4), (30, 62, 3, 2)]
#: the Shelf Stair, up from the plains
SHELF = ([(50, 0), (50, 8)], 3.4)

SKY = UW.sky("abyss")


def land_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = _poly(gx, gy, TABLE) + 0.9 * _wob(gx, gy)
    out = np.minimum(out, _seg_dist(gx, gy, SHELF[0]) - SHELF[1])
    for (cx, cy, rx, ry) in HOLES:
        r = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
        out = np.maximum(out, (1.0 - r) * ry + 0.4 * _wob(gx * 2, gy * 2))
    return out


S = Shapes(W, H, 584)
_mouth = S.poly([(-6, 34.5), (17, 39.6), (-6, 42.5)], 0.2, seed=2)
LAND = S.poly([(3, 33), (8, 22), (22, 12), (40, 8), (44, -4), (56, -4), (59, 6), (70, 3), (91, 3), (91, 15), (86, 23), (98, 18), (99, 30), (93, 41), (99, 56), (90, 60), (84, 65), (80, 77), (66, 75), (54, 82), (42, 75), (28, 79), (20, 68), (8, 60),
               (3, 46)], 0.7, smooth=True, seed=1) - _mouth
TEETH = S.many([S.poly([(x - 1.3, y0), (x + 1.3, y0), (x, y0 + q * 4.2)], 0.1, seed=3) for x, y0, q in ((4, 32.0, -1), (8, 32.8, -1), (12, 34.4, -1), (5, 44.6, 1), (9, 43.8, 1), (13, 42.4, 1))])
EYE = S.ring(30, 26, 4.6, 1.8, 0.2, seed=5) + S.ell(30, 26, 1.8, 1.8, 0, 0.1, seed=6)
RAYS = S.many([S.stroke([(x, 12), (x + 5, 24), (x + 4, 33)], [1.5, 1.0, 0.4], 0.15, seed=7 + i) for i, x in enumerate((64, 72, 80))] + [S.stroke([(86, 40), (94, y)], [1.4, 0.7], 0.15, seed=11 + i) for i, y in enumerate((27, 34, 47, 53))])


def sea(gx, gy):
    """The drop: the blue round the table and down its holes. Extent > 0 is a fall into the deep."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    edge = np.maximum.reduce([-1.0 - gx, gx - (W - 1.0), 2.0 - gy, gy - (H - 2.0)])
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
CLEARINGS = [(50, 40, 60, 50)]
CORRUPT_PATCHES = []
#: the last of the glow, at the ring's edges
BURNED_PATCHES = [(16, 24, 5, 3), (86, 28, 4, 3), (70, 66, 5, 3)]
#: the old pale paving: the Watchfire's ring and the districts' squares
LAWN_PATCHES = [(50, 42, 14, 11), (20, 40, 8, 7), (80, 40, 8, 7), (50, 66, 9, 5), (74, 18, 7, 5)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.05
GRADE = None
TINT = (0.95, 0.97, 1.02)
DROP = None
GAPS = [("ell", 50, 6, 5, 4)]

ROADS = {
    "in":     ([(50, 1), (50, 28)], 2.4),
    "ring":   ([(50, 28), (36, 32), (32, 46), (40, 56), (60, 56), (68, 46), (64, 32), (50, 28)], 2.2),
    "west":   ([(34, 40), (18, 40)], 2.0),
    "east":   ([(66, 40), (82, 40)], 2.0),
    "south":  ([(50, 56), (50, 72)], 2.0),
    "ne":     ([(62, 30), (74, 18)], 2.0),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the vigil's Oaren (tools/build_sea_lastglow_people.py); the townsfolk are placed by tools/build_townsfolk.py
NPC_POSITIONS = {
    "lg_guest_keeper": (76, 16),    # Keeper of the Guest Stones (the inn)
    "lg_door_keeper": (44, 36), "lg_vigil_warden": (20, 36), "lg_deep_hunter": (24, 46), "lg_ward_keeper": (58, 50),
    "lg_mourner": (80, 36), "lg_scout": (54, 66),
}

#: the current-keeper who sends you down the sea's currents to the other towns (tools/build_sea_currents.py writes the
#: record and the node; Kyle, 10 Dec 2026: "maybe a way to move between them")
KEEPERS = {"cur_lastglow": (58, 10)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("Lastglow", 0, 0, W, H, None),
    ("The Watchfire", 36, 28, 28, 28, None),
    ("The Wardens' Hall", 6, 28, 28, 26, None),
    ("The Mourners' Steps", 66, 28, 30, 26, None),
    ("The Old Stones", 14, 56, 30, 22, None),
    ("The Trench Window", 44, 60, 40, 20, None),
    ("The Guest Stones", 62, 6, 30, 22, None),
    ("The Shelf Stair", 40, 0, 20, 28, None),
]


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
dress_module(globals(), SPEC, sunk=[(EYE, -0.6), (RAYS, -0.8)], ground=[("tooth", ("azshara/ground/az_wet_marble.png", 1.15, 0.5), TEETH, 4.0, 0.2), ("ray", ("azshara/ground/az_wet_marble.png", 0.72, 0.7), RAYS, 2.6, 0.4), ("eye", ("sky/ground/wt_glow_water.png", 1.1), EYE, 4.0, 0.3)], glows=[(EYE, (120, 230, 255), 7.0, 0.35)])


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The Oaren's vigil at the edge of the Glow Plains: a ring of old pale stone round a "
                             "watch-light, kept by wardens and mourners over the trench below.",
                             "Eastern Kingdoms - The Eastern Sea", PORTALS, ARRIVALS, {**NPC_POSITIONS, **KEEPERS})
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.seal_unreachable(L, START)
    E.register_subzones(L, SUBZONES)
    # a town, like Pearlwatch above it: you wake here after a wipe, the inn's doors are a town's, nothing is gathered
    L.z.is_town = True
    return L


def dress(L):
    def P(d, n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=d, **kw)

    # ---- the Watchfire: the vigil's light, a stone ring round the sinkhole, the last bright light-posts (Kyle's AP1/CP1)
    P(SEA, "ab_oaren_shrine", 50, 36, 6)
    for (x, y) in [(40, 34), (60, 34), (40, 52), (60, 52)]:
        P(SEA, "dc_oaren_lightpost", x, y, 6)
    # ---- the Wardens' Hall: racks and the hall's posts
    P(SEA, "dc_weapon_rack", 14, 34, 4)
    P(SEA, "dc_weapon_rack", 26, 34, 4)
    P(SEA, "ab_dark_lightpost", 12, 48, 5)
    # ---- the Mourners' Steps: the dark posts and the dead veils, where the Oaren grieve
    for (x, y) in [(76, 32), (88, 34), (84, 48)]:
        P(SEA, "ab_dark_lightpost", x, y, 5)
    P(SEA, "ab_dead_veil", 78, 46, 4, solid=False)
    P(SEA, "ab_oaren_ring", 80, 40, 4, solid=False)
    # ---- the Old Stones: ruins older than the vigil
    P(SEA, "ab_fallen_lightpost", 22, 64, 4)
    P(SEA, "ab_oaren_ring", 34, 70, 4, solid=False)
    P(SEA, "ab_bones_helmet", 18, 58, 4)
    # ---- the Trench Window: the lip over the trench, glowing things clinging to it
    for (x, y, n, h) in [(62, 70, "ab_glow_anemones", 4), (40, 72, "ab_sea_pen", 5), (70, 62, "ab_glass_sponge", 5)]:
        P(SEA, n, x, y, h)
    # ---- the Guest Stones: the surface folk's lamp and crates
    P(SEA, "kf_supply_platform", 80, 16, 4)
    P(SEA, "pw_float_lantern", 70, 12, 4, solid=False)
    # the ring's edges: glowing things in the dark
    for (x, y, n, h) in [(12, 22, "ab_glow_fan", 4), (88, 22, "ab_sea_pen", 5), (30, 8, "ab_glow_anemones", 4),
                         (92, 46, "ab_glass_sponge", 5), (10, 40, "ab_deep_clam", 3)]:
        P(SEA, n, x, y, h)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_lastglow():
    L = build_layout()
    register_baked(L.zone)
    UW.apply(L.zone, "abyss")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
