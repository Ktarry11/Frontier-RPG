"""
Hand-built The Lantern Trench (140x150): the last of the Darklight Abyss's two maps, and the bottom of the sea, level 60,
elite-heavy (claude/underwater_zone_brief.md).

South off the Glow Plains, the floor splits open into a trench, and the only way down is the ledges cut into its wall,
narrower and steeper than the reef wall's. The glow thins as you go down until there's almost nothing but the motes,
and the whisper that's followed you from the Shallows' wrecks gets louder with every ledge. At the bottom, on a floor
of old pale stone, is a door: the Oaren's sealed city, the Drowned Lantern, shut from the inside a very long time ago.
The trench ghost lives here, long and pale, and it doesn't make a sound.

BUILT LIKE A SKY MAP (world/underwater_effects, the abyss's look): everything between the ledges falls away into the
trench.

ORIENTATION FOLLOWS THE OVERWORLD: down from the Glow Plains' Trench Mouth, so you come in at the top.

    the Trench Lip (70,1) <-> The Glow Plains' Trench Mouth (110,128): arrive (70,6) coming down
    the Descent: the first ledges, switchbacking down the wall
    the Ghost's Hollow: a pocket in the wall, west, where the trench ghost rests
    the Whispering Ledges: the last and narrowest
    the Lantern Floor: the old stone at the bottom and the door (LATER_PORTALS: the heroic Drowned Lantern)

HARD CONTRACTS (world/portal_manager.py)
  portal   (70,1) <-> The Glow Plains: arrive (70,6) here, (110,122) there
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_lantern_trench"
NAME = "The Lantern Trench"
W, H = 140, 150
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 and KP1

PORTALS = {(70, 1): "The Glow Plains", (70, 148): "The Drowned Lantern", (87, 105): "The Whale Fall", (97, 131): "Longfall"}
ARRIVALS = [(70, 6), (70, 145), (87, 102), (90, 134)]
#: the Drowned Lantern, the Oaren's sealed city: a heroic dungeon (built after all the sea's zones)
LATER_PORTALS = {}
START = (70, 6)

#: the ledges down the trench's wall: (points, half-width), narrowing as they go down
LEDGES = [
    ([(16, 14), (44, 10), (80, 14), (112, 10), (128, 16)], 6.0),        # the Trench Lip
    ([(12, 44), (40, 48), (76, 42), (106, 48), (124, 44)], 5.2),        # the Descent
    ([(18, 76), (50, 72), (86, 78), (116, 72)], 4.6),                   # the Descent, lower
    ([(14, 106), (46, 110), (80, 104), (122, 110)], 4.0),               # the Whispering Ledges
]
#: the Lantern Floor at the bottom, and the old stone round the door
FLOOR = (70, 134, 34, 12)
#: the ramps down between the ledges, switchbacking
RAMPS = [
    ([(124, 20), (128, 32), (122, 42)], 3.0),
    ([(14, 48), (10, 62), (20, 72)], 3.0),
    ([(114, 76), (120, 92), (118, 106)], 2.8),
    ([(18, 110), (26, 122), (40, 130)], 2.8),
    ([(70, 0), (70, 12)], 3.4),                                         # down off the plains
    ([(70, 140), (70, 149)], 3.6),                                      # to the door
]
#: the Ghost's Hollow, a pocket in the wall off the Descent, and smaller ledge-pockets
POCKETS = [(28, 56, 9, 8), (100, 84, 6, 5), (60, 19, 6, 4)]

SKY = UW.sky("abyss")


def land_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.broadcast(gx, gy).shape, 99.0)
    for pts, hw in LEDGES + RAMPS:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw + 0.7 * _wob(gx * 1.2, gy * 1.2))
    cx, cy, rx, ry = FLOOR
    out = np.minimum(out, (np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2) - 1.0) * min(rx, ry)
                     + 0.8 * _wob(gx, gy))
    for (cx, cy, rx, ry) in POCKETS:
        out = np.minimum(out, (np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2) - 1.0) * min(rx, ry)
                         + 0.6 * _wob(gx, gy))
    return out


def sea(gx, gy):
    """The drop: the trench between the ledges. Extent > 0 is a fall to the bottom of the sea."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    edge = np.maximum.reduce([-1.0 - gx, gx - (W - 1.0), -1.0 - gy, gy - (H - 1.0)])
    return np.maximum(land_field(gx, gy), edge * 3.0)


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
#: boulders on the Lantern Floor, fallen from the walls
MESAS = [(48, 132, 3, 3, 0), (94, 136, 3, 3, 0)]
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(70, 75, 60, 70)]
#: dark silt drifted on the ledges
CORRUPT_PATCHES = [(40, 46, 10, 3), (90, 106, 10, 3)]
#: the last of the glow, on the upper ledges
BURNED_PATCHES = [(60, 12, 14, 3), (100, 44, 10, 3)]
#: the old pale stone of the Lantern Floor
LAWN_PATCHES = []
BLUEBELL_PATCHES = [(70, 136, 22, 8)]
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.05
GRADE = None
#: the darkest place in the sea
TINT = (0.9, 0.93, 1.0)
DROP = None
GAPS = [("ell", 70, 6, 5, 4)]

ROADS = {
    "lip":     ([(70, 2), (70, 12), (112, 12), (124, 20), (128, 32), (122, 42)], 2.2),
    "descent": ([(122, 44), (76, 44), (40, 46), (14, 48), (10, 62), (20, 72), (50, 74), (86, 76), (114, 76),
                 (120, 92), (118, 106)], 2.0),
    "whisper": ([(118, 108), (80, 106), (46, 108), (18, 110), (26, 122), (40, 130), (70, 134), (70, 147)], 2.0),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

NPC_POSITIONS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("The Lantern Trench", 0, 0, W, H, None),
    ("The Trench Lip", 0, 0, W, 26, None),
    ("The Descent", 0, 26, W, 58, None),
    ("The Ghost's Hollow", 20, 52, 20, 16, None),
    ("The Whispering Ledges", 0, 84, W, 34, None),
    ("The Lantern Floor", 30, 118, 80, 32, None),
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
                             "The bottom of the sea: a trench split in the floor of the deep, its narrow ledges going "
                             "down to the Oaren's sealed door on the Lantern Floor.",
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

    # the Whale Fall (tools/handbuilt_sea_caves.py): the whale's tail on the ledge, bones and tube worms round it
    P(SEA, "ab_bones_helmet", 83, 105, 2, solid=False)
    P(SEA, "ab_tube_worms", 91, 106, 3, solid=False)

    # ---- the Trench Lip: the last of the plains' glow (Kyle's AP1)
    for (x, y, n, h) in [(30, 10, "ab_glow_anemones", 4), (96, 10, "ab_sea_pen", 5), (118, 14, "ab_deep_clam", 3),
                         (48, 16, "ab_glass_sponge", 5)]:
        P(SEA, n, x, y, h)
    # ---- the Descent: the glow thinning, bones and an old wreck's figurehead, dead veils drifting
    for (x, y, n, h) in [(54, 44, "ab_bones_helmet", 4), (100, 46, "ab_figurehead", 5), (32, 74, "ab_glow_fan", 4),
                         (70, 76, "ab_bones_helmet", 4)]:
        P(SEA, n, x, y, h)
    for (x, y) in [(86, 40), (60, 70)]:
        P(SEA, "ab_dead_veil", x, y, 4, solid=False)
    # ---- the Ghost's Hollow: dead veils and bones where it rests
    P(SEA, "ab_dead_veil", 26, 56, 5, solid=False)
    P(SEA, "ab_bones_helmet", 34, 60, 4)
    # ---- the Whispering Ledges: whispering cracks in the rock, the green light coming up out of them
    for (x, y) in [(60, 108), (98, 108), (30, 104)]:
        P(SEA, "ab_whispering_crack", x, y, 4)
    # ---- the Lantern Floor: the Oaren's sealed door, their light-posts dark or fallen, a stone ring, the last shrine
    L.door(SEA + "ab_lantern_door.png", 70, 148, 7)
    for (x, y) in [(52, 128), (88, 128), (56, 140)]:
        P(SEA, "ab_dark_lightpost", x, y, 5)
    P(SEA, "ab_fallen_lightpost", 84, 140, 4)
    P(SEA, "ab_oaren_ring", 70, 128, 4, solid=False)
    P(SEA, "ab_oaren_shrine", 44, 136, 5)
    P(SEA, "ab_bones_helmet", 98, 136, 4)

def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_lantern_trench():
    L = build_layout()
    register_baked(L.zone)
    from tools.leviathan_lairs import dress
    dress(L.zone)                                       # the leviathan's lair
    UW.apply(L.zone, "abyss")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
