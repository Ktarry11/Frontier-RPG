"""
Hand-built The Sunlit Canopy (150x120): the first of the Kelp Forest's three maps, level 60
(claude/underwater_zone_brief.md).

Down the Long Drop off the Outer Reef and you come to rest on the top of the kelp: great mats of fronds and gas
bladders floating in green-gold light, with the forest's blue-green depth falling away between them. The mats are
joined by twisted strands you can walk along. The halls are below, through the Way Down.

BUILT LIKE A SKY MAP (world/underwater_effects, the Kelp Forest's look): between the mats the drop is cut out of the
ground and Kyle's kelp backdrop shows through.

ORIENTATION FOLLOWS THE OVERWORLD: the Long Drop comes down the reef's east wall, so you land on the west edge, and the
forest goes on down to the south-east.

    the Long Drop (1,60) <-> The Outer Reef (130,62): arrive (6,60) coming down
    the Landing: where the wall meets the canopy, and the strand up to Bellmoor (12,44), the Kelp's town, that the
                 Air-Bell grew into
    the Bladder Fields: the biggest mat, north, all gas bladders and sunlight
    the Sunshafts: south, where the light comes down in pools between the fronds
    the Tangle: east, the oldest and most knotted kelp
    the Way Down (118,116) <-> The Kelp Halls: into the forest

HARD CONTRACTS (world/portal_manager.py)
  portal   (1,60)    <-> The Outer Reef: arrive (6,60) here, (124,62) there
  portal   (12,44)   <-> Bellmoor: arrive (14,48) here, (55,76) there
  portal   (118,116) <-> The Kelp Halls (LATER_PORTALS until the halls are built)
"""

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_sunlit_canopy"
NAME = "The Sunlit Canopy"
W, H = 150, 120
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
CP = "assets/tiles/coastal_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 (claude/underwater_art_prompts.md, 9 Dec 2026)

PORTALS = {(1, 60): "The Outer Reef", (118, 116): "The Kelp Halls", (12, 44): "Bellmoor", (69, 29): "The Bladder Grotto"}
ARRIVALS = [(6, 60), (118, 110), (14, 48), (69, 26)]
LATER_PORTALS = {}
START = (6, 60)

#: the canopy's mats: (polygon), each a floating raft of kelp
MATS = [
    [(2, 48), (14, 40), (30, 42), (36, 56), (32, 74), (16, 80), (2, 72)],                         # the Landing
    [(40, 22), (58, 8), (84, 10), (100, 24), (96, 44), (74, 52), (50, 48), (38, 36)],              # the Bladder Fields
    [(44, 70), (60, 62), (86, 64), (100, 78), (94, 100), (70, 108), (50, 98), (42, 84)],           # the Sunshafts
    [(106, 26), (126, 18), (146, 28), (146, 58), (132, 70), (112, 64), (104, 46)],                 # the Tangle
    [(104, 86), (122, 78), (142, 88), (140, 110), (124, 118), (106, 110)],                         # the Way Down
]
#: the strands between them: (points, half-width)
STRANDS = [([(30, 50), (42, 40)], 3.0), ([(30, 68), (48, 76)], 3.0), ([(94, 32), (110, 38)], 2.8),
           ([(96, 92), (108, 96)], 2.8), ([(70, 50), (70, 64)], 2.6), ([(124, 66), (122, 82)], 2.6)]

SKY = UW.sky("kelp")


def land_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.shape(gx), 99.0)
    for pts in MATS:
        out = np.minimum(out, _poly(gx, gy, pts) + 0.9 * _wob(gx, gy))
    for pts, hw in STRANDS:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw + 0.5 * _wob(gx * 1.4, gy * 1.4))
    return out


def sea(gx, gy):
    """The drop: the green deep between the mats. Extent > 0 is a fall into the forest."""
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
CLEARINGS = [(75, 60, 90, 70)]
#: kelp knots where the fronds have grown into a mat too thick to see through
CORRUPT_PATCHES = [(124, 40, 10, 8), (64, 22, 8, 5), (16, 60, 5, 6), (84, 82, 7, 5), (52, 40, 5, 4), (130, 104, 6, 4)]
#: the sunshafts: pools of sunlit sand-gold light on the mats
BURNED_PATCHES = []
LAWN_PATCHES = [(70, 84, 10, 7), (84, 30, 7, 5), (130, 96, 6, 5), (56, 92, 6, 4)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
#: the patches replace the floor under them (the bake's suppress switches)
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.6
GRADE = None
#: green-gold light through the canopy
TINT = (0.94, 1.02, 0.94)
DROP = None
GAPS = [("ell", 6, 60, 5, 4)]

ROADS = {
    "in":      ([(2, 60), (20, 60), (30, 50), (42, 40), (66, 30), (94, 32), (110, 38), (126, 44)], 2.4),
    "south":   ([(20, 62), (30, 68), (48, 76), (70, 84), (96, 92), (108, 96), (118, 110)], 2.4),
    "between": ([(70, 40), (70, 64)], 2.0),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the Air-Bell's people moved up to Bellmoor, the Kelp's town (10 Dec 2026); the Landing keeps the strand up to it
NPC_POSITIONS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("The Sunlit Canopy", 0, 0, W, H, None),
    ("The Air-Bell", 4, 46, 24, 24, None),
    ("The Landing", 0, 38, 38, 44, None),
    ("The Bladder Fields", 36, 4, 66, 50, None),
    ("The Sunshafts", 40, 58, 62, 52, None),
    ("The Tangle", 102, 14, 48, 58, None),
    ("The Way Down", 100, 74, 50, 46, None),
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
                             "The top of the kelp forest: great floating mats of fronds and gas bladders in "
                             "green-gold light, joined by twisted strands, with the forest's depth between them.",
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

    # the Bladder Grotto (tools/handbuilt_sea_caves.py): a split in the stems between two swollen bladders
    P(SEA, "kf_gas_bladders", 65, 30, 4, solid=False)
    P(SEA, "kf_gas_bladders", 73, 30, 4, solid=False)

    # ---- the Air-Bell (Kyle's KP1): the goblins' diving bell anchored to the kelp, its pump, the divers' platform
    P(SEA, "kf_air_bell", 14, 50, 7)
    P(SEA, "kf_air_pump", 6, 62, 4)
    P(SEA, "kf_supply_platform", 22, 68, 4)
    P(SEA, "kf_mooring_post", 6, 52, 4)
    P(SEA, "kf_mooring_post", 24, 56, 4)
    P(SEA, "pw_float_lantern", 10, 66, 4, solid=False)
    P(SEA, "kf_gas_bladders", 4, 70, 3)
    # kelp crowns standing up out of every mat, thickest in the Tangle, with sunlit gaps in the Sunshafts
    for (x, y, h) in [(24, 44, 5), (14, 76, 6), (46, 30, 6), (54, 16, 7), (78, 14, 6), (92, 22, 6),
                      (88, 42, 5), (58, 44, 5), (52, 74, 6), (90, 72, 6), (84, 100, 6), (60, 102, 5),
                      (112, 30, 7), (122, 24, 6), (138, 34, 7), (140, 52, 6), (116, 56, 6), (128, 60, 5),
                      (112, 92, 6), (136, 98, 6), (126, 112, 5)]:
        P(SEA, "kf_kelp_stalk" if (x + y) % 3 else "sea_kelp_clump", x, y, h + 1)
    # the Bladder Fields: the kelp's gas bladders in clusters across the mats
    for (x, y) in [(64, 36), (80, 26), (98, 34), (76, 46), (50, 22), (88, 12)]:
        P(SEA, "kf_gas_bladders", x, y, 3)
    # the Tangle murlocs' huts, woven out of cut stalks, and the stalks they cut
    for (x, y) in [(118, 40), (130, 34), (124, 50)]:
        P(SEA, "kf_murloc_hut", x, y, 5)
    for (x, y) in [(110, 44), (134, 46)]:
        P(SEA, "kf_fallen_stalk", x, y, 3)
    # the life on the mats
    for (x, y, n, h) in [(28, 56, "sea_anemone_bed", 3), (66, 74, "sea_sea_stars", 2), (80, 94, "sea_anemone_bed", 3),
                         (108, 48, "sea_barnacle_rock", 3), (132, 84, "sea_sea_stars", 2), (44, 90, "kf_abalone", 3),
                         (70, 92, "kf_urchin_barren", 3)]:
        P(SEA, n, x, y, h)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_sunlit_canopy():
    L = build_layout()
    register_baked(L.zone)
    UW.apply(L.zone, "kelp")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
