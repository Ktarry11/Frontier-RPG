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
"""
import numpy as np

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


def sea(gx, gy):
    """The drop: the blue round the table and down its holes. Extent > 0 is a fall into the deep."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    edge = np.maximum.reduce([-1.0 - gx, gx - (W - 1.0), 2.0 - gy, gy - (H - 2.0)])
    return np.maximum(land_field(gx, gy), edge * 3.0)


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
