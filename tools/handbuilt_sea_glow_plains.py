"""
Hand-built The Glow Plains (170x130): the first of the Darklight Abyss's two maps, level 60, elite-heavy
(claude/underwater_zone_brief.md).

Down off the end of the Lightless Shelf, past where any sun reaches, onto the floor of the deep. It's dark here the way
nowhere else is, and everything that lives here makes its own light: fields of glowing coral and anemones, motes
drifting, and the vents, black chimneys breathing hot water and smoke in a field to the east. A rift runs through the
plain from west to east with two crossings over it, and below the rift there's nothing at all. The Deepcallers' third
bell, the Last Bell, hangs off the shelf's foot where you come down. The angler hunts the plains, and its lure looks
like the Oaren's lights.

BUILT LIKE A SKY MAP (world/underwater_effects, the abyss's look): the rift, the sinkholes and the dark round the plain
are cut out of the ground.

ORIENTATION FOLLOWS THE OVERWORLD: down off the Coral Gardens' Lightless Shelf, so you come in at the top.

    the Shelf's Foot (60,1) <-> The Coral Gardens' Lightless Shelf (146,88): arrive (60,6) coming down
    the Last Bell: the Deepcallers' third bell, at the foot of the shelf
    the Glowfields: glowing coral and anemones, west and middle
    the Vent Fields: the black smokers, east
    the Rift and its two crossings, the Sinkholes
    the Trench Mouth: the south edge, and the way down into the Lantern Trench (110,128)

HARD CONTRACTS (world/portal_manager.py)
  portal   (60,1) <-> The Coral Gardens: arrive (60,6) here, (140,86) there
  portal   (110,128) <-> The Lantern Trench: arrive (110,122) here, (70,6) there
  portal   (90,12) <-> Lastglow, the Oaren's vigil: arrive (90,16) here, (50,6) there
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_glow_plains"
NAME = "The Glow Plains"
W, H = 170, 130
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 and KP1

PORTALS = {(60, 1): "The Coral Gardens", (110, 128): "The Lantern Trench", (90, 12): "Lastglow", (158, 22): "The Black Chimneys"}
ARRIVALS = [(60, 6), (110, 122), (90, 16), (158, 19)]
LATER_PORTALS = {}
START = (60, 6)

#: the plain, standing in the dark
PLAIN = [(30, 0), (96, 0), (132, 8), (162, 20), (168, 52), (160, 80), (166, 104), (146, 122), (116, 128),
         (100, 128), (70, 120), (40, 124), (12, 108), (4, 80), (14, 58), (2, 32), (12, 10)]
#: the rift across the plain, west to east, and its two crossings: (centre, half-width)
RIFT = ([(-4, 66), (30, 62), (64, 70), (100, 62), (136, 70), (174, 64)], 6.0)
CROSSINGS = [((44, 66), 3.6), ((122, 66), 3.4)]
#: the sinkholes, where the floor's fallen through
SINKS = [(30, 36, 5, 4), (142, 40, 4, 5), (74, 84, 5, 4), (150, 100, 4, 4)]

SKY = UW.sky("abyss")


def land_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = _poly(gx, gy, PLAIN) + 0.9 * _wob(gx, gy)
    pts, hw = RIFT
    out = np.maximum(out, hw - _seg_dist(gx, gy, pts) + 0.8 * _wob(gx * 1.3, gy * 1.3))
    for (cx, cy), hw in CROSSINGS:
        bridge = np.maximum(np.abs(gx - cx) - hw, np.abs(gy - cy) - 10.0)
        out = np.minimum(out, np.maximum(bridge, _poly(gx, gy, PLAIN)))
    for (cx, cy, rx, ry) in SINKS:
        r = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
        out = np.maximum(out, (1.0 - r) * ry + 0.4 * _wob(gx * 2, gy * 2))
    # the way down into the trench, at the south edge
    out = np.minimum(out, np.maximum(np.abs(gx - 110) - 3.5, 118.0 - gy))
    return out


def sea(gx, gy):
    """The drop: the rift, the sinkholes and the dark round the plain. Extent > 0 is a fall into nothing."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    edge = np.maximum.reduce([-1.0 - gx, gx - (W - 1.0), 2.0 - gy, gy - (H - 2.0)])
    return np.maximum(land_field(gx, gy), edge * 3.0)


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
#: the vent chimneys, black smokers too hot to swim through, and the plain's great dark boulders
MESAS = [(124, 30, 3, 3, 0), (138, 24, 4, 3, 0), (132, 44, 3, 4, 0), (150, 54, 3, 3, 0), (112, 46, 2, 2, 0),
         (26, 88, 5, 4, 0), (90, 92, 4, 3, 10)]
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(85, 65, 90, 70)]
#: the vent fields' ash and the plain's dark silt
CORRUPT_PATCHES = [(132, 36, 18, 14), (100, 108, 14, 8)]
#: living glow (painted as living coral) through the Glowfields
BURNED_PATCHES = [(40, 30, 16, 8), (70, 40, 12, 6), (30, 94, 14, 6), (76, 96, 12, 6)]
#: the glow meadows: the brightest ground in the Abyss
LAWN_PATCHES = [(54, 32, 10, 6), (46, 96, 10, 6), (84, 30, 6, 4)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.1
GRADE = None
#: near-black, blue, the glows doing the work
TINT = (0.96, 0.98, 1.03)
DROP = None
GAPS = [("ell", 60, 6, 5, 4)]

ROADS = {
    "in":     ([(60, 2), (56, 20), (44, 40), (44, 58), (44, 76), (40, 92), (60, 104), (90, 110), (110, 116),
                (110, 127)], 2.4),
    "vents":  ([(56, 20), (96, 22), (124, 38), (122, 58), (122, 76), (130, 92)], 2.2),
    "south":  ([(130, 92), (110, 110)], 2.2),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

NPC_POSITIONS = {
    "db_bellmother": (62, 12), "db_ama_hana": (70, 15), "db_surgeon_ines": (56, 13), "db_bone_seer": (66, 16),
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("The Glow Plains", 0, 0, W, H, None),
    ("The Last Bell", 50, 0, 22, 16, None),
    ("The Glowfields", 0, 16, 104, 44, None),
    ("The Vent Fields", 104, 10, 66, 50, None),
    ("The Rift", 0, 56, W, 18, None),
    ("The Sinkholes", 0, 74, W, 36, None),
    ("The Trench Mouth", 84, 110, 60, 20, None),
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
                             "The floor of the deep, lit only by what lives there: glowfields, the vents' black "
                             "smokers, a rift with two crossings, and the trench's mouth at the south.",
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

    # the Black Chimneys' door (tools/handbuilt_sea_dungeons.py): smokers either side of the way under the vents
    P(SEA, "ab_black_smoker", 154, 21, 7, solid=False)
    P(SEA, "ab_black_smoker", 162, 21, 7, solid=False)

    # ---- the Last Bell: the Deepcallers' third bell, at the foot of the shelf (Kyle's KP1)
    P(SEA, "kf_air_bell", 66, 8, 7)
    P(SEA, "kf_air_pump", 72, 12, 4)
    P(SEA, "kf_mooring_post", 54, 8, 4)
    P(SEA, "pw_float_lantern", 62, 14, 4, solid=False)
    # ---- the Glowfields (Kyle's AP1): sea pens, glowing anemones, lace fans, glass sponges, clams with their pearls lit
    for (x, y, n, h) in [(30, 26, "ab_glow_anemones", 4), (50, 26, "ab_sea_pen", 5), (72, 34, "ab_glow_fan", 5),
                         (84, 44, "ab_deep_clam", 3), (24, 46, "ab_glass_sponge", 5), (60, 46, "ab_glow_anemones", 4),
                         (88, 24, "ab_sea_pen", 5), (36, 52, "ab_deep_clam", 3), (16, 30, "ab_glass_sponge", 5),
                         (96, 38, "ab_glow_fan", 4)]:
        P(SEA, n, x, y, h)
    # ---- the Vent Fields: black smokers and vent clusters, an ore vent, tube worms and hot rock round them
    for (x, y, n, h) in [(118, 24, "ab_black_smoker", 6), (146, 30, "ab_vent_cluster", 6), (140, 48, "ab_tube_worms", 4),
                         (156, 40, "ab_black_smoker", 6), (116, 52, "ab_ore_vent", 5), (128, 18, "ab_vent_rock", 4),
                         (150, 18, "ab_tube_worms", 4)]:
        P(SEA, n, x, y, h)
    # ---- the Sinkholes and the south: glow round the holes, the Trench Mouth marked by vent rock and bones
    for (x, y, n, h) in [(20, 80, "ab_glow_anemones", 4), (52, 86, "ab_deep_clam", 3), (72, 108, "ab_sea_pen", 5),
                         (96, 98, "ab_glow_anemones", 4), (140, 84, "ab_glass_sponge", 5), (156, 112, "ab_vent_rock", 4),
                         (100, 120, "ab_bones_helmet", 4), (120, 120, "ab_vent_rock", 4), (34, 110, "ab_glow_fan", 4)]:
        P(SEA, n, x, y, h)

def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_glow_plains():
    L = build_layout()
    register_baked(L.zone)
    from tools.leviathan_lairs import dress
    dress(L.zone)                                       # the leviathan's lair
    UW.apply(L.zone, "abyss")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
