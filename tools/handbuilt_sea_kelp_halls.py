"""
Hand-built The Kelp Halls (160x120): the second of the Kelp Forest's three maps, level 60 (claude/underwater_zone_brief.md).

Under the canopy the forest closes in: walls of giant kelp too thick to swim through, with halls between them where
the stalks part, cathedral-high and green-dark, the light coming down in threads. A few chasms open in the hall floors
onto the dark below. This is the eel-serpent's ground: it coils through the halls, silent, and nobody hears it coming
(the leviathan, with the Kelp Forest's creatures).

ORIENTATION FOLLOWS THE OVERWORLD: the Way Down from the canopy's south-east comes in at the top, and the forest goes on
down to the south.

    the Gate of Stalks (24,1) <-> The Sunlit Canopy's Way Down (118,116): arrive (24,6) coming in
    the Cathedral: the great hall in the middle, a chasm in its floor
    the Bladder Grotto, west; the Long Hall, east
    the Serpent's Coil, south-east: a ring of halls round a chasm, where the eel-serpent sleeps
    the Hollow, south, and the way down to the forest floor (70,118)

HARD CONTRACTS (world/portal_manager.py)
  portal   (24,1)   <-> The Sunlit Canopy: arrive (24,6) here, (118,110) there
  portal   (70,118) <-> The Holdfasts: arrive (70,112) here, (40,6) there
"""


import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_kelp_halls"
NAME = "The Kelp Halls"
W, H = 160, 120
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
CP = "assets/tiles/coastal_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 (claude/underwater_art_prompts.md, 9 Dec 2026)

PORTALS = {(24, 1): "The Sunlit Canopy", (70, 118): "The Holdfasts"}
ARRIVALS = [(24, 6), (70, 112)]
LATER_PORTALS = {}
START = (24, 6)

#: the chasms in the hall floors: (cx, cy, rx, ry), the dark below showing through
CHASMS = [(84, 62, 6, 4), (124, 100, 5, 4), (40, 74, 3, 3)]

SKY = UW.sky("kelp")


def land_field(gx, gy):
    """The floor is the whole map; the chasms are cut out of it."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.shape(gx), -9.0)
    for (cx, cy, rx, ry) in CHASMS:
        r = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
        out = np.maximum(out, (1.0 - r + 0.08 * np.sin(np.arctan2(gy - cy, gx - cx) * 5)) * ry)
    return out


def sea(gx, gy):
    """The drop: the chasms in the hall floors. Extent > 0 is a fall into the dark."""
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
#: the forest itself: kelp too thick to swim through fills the map, and the halls are carved out of it
WOODS = [(80, 60, 110, 90, 0, 0.0)]
BELTS = []
#: the halls (cx, cy, rx, ry)
CLEARINGS = [(24, 16, 15, 13),        # the Gate of Stalks
             (82, 58, 30, 20),        # the Cathedral
             (30, 72, 17, 14),        # the Bladder Grotto
             (132, 40, 16, 26),       # the Long Hall
             (124, 98, 22, 15),       # the Serpent's Coil
             (70, 104, 19, 12)]       # the Hollow
CORRUPT_PATCHES = [(82, 50, 8, 4), (132, 30, 5, 6)]
BURNED_PATCHES = []
#: threads of light where the canopy opens above
LAWN_PATCHES = [(78, 54, 5, 4), (128, 44, 4, 5), (66, 102, 4, 3)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.5
GRADE = None
#: darker than the canopy: green-dark under the stalks
TINT = (0.80, 0.92, 0.86)
DROP = None
GAPS = [("ell", 24, 6, 5, 4)]

ROADS = {
    "gate":      ([(24, 2), (26, 20), (44, 40), (62, 52), (82, 58)], 2.6),
    "east":      ([(82, 58), (110, 48), (130, 40)], 2.4),
    "long":      ([(132, 24), (132, 40), (134, 64), (126, 88)], 2.4),
    "west":      ([(82, 58), (56, 68), (30, 72)], 2.4),
    "south":     ([(30, 72), (46, 92), (70, 104), (70, 117)], 2.4),
    "coil":      ([(70, 104), (100, 104), (112, 96), (124, 88), (138, 96), (132, 110), (116, 108), (112, 96)], 2.2),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0),
              woods_corridor=3.0)

NPC_POSITIONS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("The Kelp Halls", 0, 0, W, H, None),
    ("The Gate of Stalks", 8, 0, 34, 30, None),
    ("The Cathedral", 58, 40, 48, 34, None),
    ("The Bladder Grotto", 14, 58, 32, 28, None),
    ("The Long Hall", 118, 14, 30, 52, None),
    ("The Serpent's Coil", 100, 82, 50, 34, None),
    ("The Hollow", 52, 92, 36, 28, None),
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
                             "Under the canopy: halls between walls of giant kelp, cathedral-high and green-dark, "
                             "chasms in their floors, and the eel-serpent's coil.",
                             "Eastern Kingdoms - The Eastern Sea", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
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

    # stalks rising round every hall's edge, the walls' front rank
    import math
    for (cx, cy, rx, ry) in CLEARINGS:
        n = max(6, int((rx + ry) / 3))
        for i in range(n):
            t = 2 * math.pi * (i + 0.5) / n
            x, y = int(cx + math.cos(t) * (rx - 2)), int(cy + math.sin(t) * (ry - 2))
            P(SEA, ("kf_kelp_stalk", "sea_kelp_clump", "kf_kelp_stalk")[i % 3], x, y, 8 if i % 2 else 7, nudge=1)
    kelp_walls(L)
    # lone stands of kelp out in the big halls, so a hall's floor isn't bare
    import random
    rnd = random.Random(311)
    for (cx, cy, rx, ry) in CLEARINGS:
        for _ in range(int(rx * ry / 55)):
            x, y = int(cx + rnd.uniform(-0.6, 0.6) * rx), int(cy + rnd.uniform(-0.6, 0.6) * ry)
            if float(road_dist(np.array([x + 0.5]), np.array([y + 0.5]))[0]) > 3.5:
                P(SEA, "kf_kelp_stalk" if rnd.random() < 0.6 else "sea_kelp_clump", x, y, rnd.choice((7, 8, 9)), nudge=1)
    # the halls' floors
    for (x, y, n, h) in [(74, 50, "sea_anemone_bed", 3), (94, 66, "sea_barnacle_rock", 3), (30, 66, "sea_glow_clam", 3),
                         (36, 78, "kf_gas_bladders", 3), (134, 52, "sea_anemone_bed", 3), (66, 108, "sea_barnacle_rock", 3),
                         (84, 58, "kf_fallen_stalk", 3), (60, 100, "kf_abalone", 3), (140, 34, "kf_fallen_stalk", 3)]:
        P(SEA, n, x, y, h)
    # the Serpent's Coil: where Grandmother lays her young
    for (x, y) in [(116, 96), (132, 104), (124, 90)]:
        P(SEA, "kf_coilspawn_nest", x, y, 3)


def kelp_walls(L, spacing=2.6, seed=917):
    """THE WALLS (Kyle: "dont make it all...uniform. and boring"). The painted kelp beyond the halls is ground; on its
    own it reads as more floor. So every wall tile near a hall carries a tall stalk, drawn but not solid (the wall's
    own collision does the blocking), a ragged front rank of giant kelp round every hall, the farther stalks shorter
    as they go back into the dark."""
    import random
    from tools.handbuilt_central_barrens import _aspect
    rnd = random.Random(seed)
    z = L.z
    walk = np.array([[z.is_walkable(x, y) for x in range(W)] for y in range(H)])
    from scipy import ndimage
    dist = ndimage.distance_transform_edt(~walk)          # tiles from the nearest walkable tile
    looks = [(SEA + "kf_kelp_stalk.png", 1.0), (SEA + "kf_kelp_stalk.png", 1.0), (SEA + "sea_kelp_clump.png", 1.0)]
    y = 0.5
    n = 0
    while y < H:
        x = 0.5
        while x < W:
            ix, iy = int(x + rnd.uniform(-1.0, 1.0)), int(y + rnd.uniform(-1.0, 1.0))
            if 0 <= ix < W and 0 <= iy < H and not walk[iy, ix] and 1.6 < dist[iy, ix] < 6.5 \
                    and z.get_interaction(ix, iy) is None and sea(np.array([ix + 0.5]), np.array([iy + 0.5]))[0] < 0:
                path, _k = looks[rnd.randrange(len(looks))]
                h = int(round(9 - dist[iy, ix] * 0.6 + rnd.uniform(-1, 1)))
                w = max(1, round(h * _aspect(path)))
                z.add_landmark(path, ix - w // 2, iy - h + 1, w, h, solid=False)
                n += 1
            x += spacing
        y += spacing
    L.kelp_walls = n


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_kelp_halls():
    L = build_layout()
    register_baked(L.zone)
    from tools.leviathan_lairs import dress
    dress(L.zone)                                       # the leviathan's lair
    UW.apply(L.zone, "kelp")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
