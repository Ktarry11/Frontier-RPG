"""
Hand-built The Pearl Lagoon (140x110): the first of the Shallows' two maps, level 60 (claude/underwater_zone_brief.md).

The floor of the lagoon under Pearlwatch: pale sand in the sun, seagrass meadows, coral heads and the giant clam beds
the divers have worked since the reef came through. No leviathan: this is the safe start. You come down the anchor line
from the Diving Platform, and the lagoon's mouth on the east opens onto the Outer Reef.

BUILT LIKE A SKY MAP (Kyle, 9 Dec 2026: "lets look how gilded canopy is done, i want that style of depth"). The lagoon
floor is a shelf over the blue: past its edge, and down the blue holes in it, the drop is cut out of the ground and the
reef far below shows through in three layers (world/underwater_effects, the Shallows' look; Kyle's backdrop art).

ORIENTATION FOLLOWS THE OVERWORLD. The Diving Platform is in the middle of Pearlwatch's lagoon, so the anchor line comes
down in the middle of this map; the lagoon's mouth is on the east, as it is above.

    the Anchor Line (70,52) <-> Pearlwatch's Diving Platform (70,52): arrive (70,56) coming down
    the Clam Beds, south-west: the giant clams and the divers' baskets
    the Seagrass Meadows, north: turtles graze here
    the Blue Holes: three sinkholes in the floor, the reef far below
    the Bommie Field, east: coral heads like haystacks
    the Lagoon Mouth (138,56) <-> The Outer Reef (2,60): arrive (134,56) coming back

HARD CONTRACTS (world/portal_manager.py)
  portal   (70,52)  <-> Pearlwatch (70,52): arrive (70,56) here, (66,52) up there
  portal   (138,56) <-> The Outer Reef: arrive (134,56) here, (6,60) there
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_pearl_lagoon"
NAME = "The Pearl Lagoon"
W, H = 140, 110
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
CP = "assets/tiles/coastal_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 (claude/underwater_art_prompts.md, 9 Dec 2026)

PORTALS = {(70, 52): "Pearlwatch", (138, 56): "The Outer Reef", (104, 33): "The Humming Hole"}
ARRIVALS = [(70, 56), (134, 56), (104, 30)]
LATER_PORTALS = {}
START = (70, 56)

#: the lagoon floor: a shelf of sand and coral with the blue all round it, reaching out east through the mouth
FLOOR = [(8, 16), (24, 6), (60, 9), (96, 6), (124, 12), (132, 30), (133, 48), (139, 50), (139, 62), (132, 65),
         (130, 84), (116, 100), (84, 104), (48, 102), (18, 96), (6, 74), (4, 44)]
#: the blue holes (cx, cy, rx, ry): sinkholes in the floor with the reef far below
HOLES = [(94, 30, 8, 6), (52, 84, 6, 5), (110, 82, 7, 5), (28, 30, 5, 4)]

SKY = UW.sky("shallows")


def sea(gx, gy):
    """The drop: past the shelf's edge and down the blue holes. Extent > 0 is a fall into the deep."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = _poly(gx, gy, FLOOR) + 0.8 * _wob(gx, gy)
    holes = np.full(np.shape(gx), -99.0)
    for (cx, cy, rx, ry) in HOLES:
        r = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
        holes = np.maximum(holes, (1.0 - r + 0.06 * np.sin(np.arctan2(gy - cy, gx - cx) * 5)) * ry)
    edge = np.maximum.reduce([-1.0 - gx, gx - (W - 1.0), 2.0 - gy, gy - (H - 2.0)])
    return np.maximum.reduce([land, holes, edge * 3.0])


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(70, 55, 80, 70)]
#: kelp tufts in the meadows and against the shelf's north edge
CORRUPT_PATCHES = [(48, 16, 7, 4), (110, 14, 6, 3), (14, 40, 4, 6)]
#: coral rubble round the gardens and the holes' lips (Kyle: "dont make it all...uniform. and boring")
BURNED_PATCHES = [(112, 66, 12, 9), (96, 38, 9, 5), (24, 26, 6, 5), (80, 92, 8, 5), (54, 90, 7, 4), (110, 88, 7, 5)]
#: the seagrass meadows, north, a strip along the clam beds, and tongues of it reaching into the sand: whole lawns
def _lobes(cx, cy, rx, ry, n=4, seed=0):
    """A meadow as overlapping lobes, so its edge looks grown and not stamped."""
    import random
    r = random.Random(seed * 97 + cx * 7 + cy)
    out = [(cx, cy, rx * 0.7, ry * 0.7)]
    for _ in range(n):
        out.append((cx + r.uniform(-rx, rx) * 0.7, cy + r.uniform(-ry, ry) * 0.7, rx * r.uniform(0.35, 0.6),
                    ry * r.uniform(0.35, 0.6)))
    return out


LAWN_PATCHES = [b for i, m in enumerate([(60, 22, 20, 9), (104, 20, 14, 7), (22, 60, 9, 7), (86, 74, 8, 5),
                                         (40, 48, 6, 8), (126, 30, 5, 8)]) for b in _lobes(*m, n=5, seed=i)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
#: the patches replace the sand under them rather than speckling it (the bake's suppress switches)
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.2
GRADE = None
#: the seabed under water, not a beach: everything cooled toward aqua (Kyle: "try to really make it look underwater")
TINT = (0.93, 1.0, 1.02)
DROP = None
GAPS = [("ell", 70, 54, 6, 4)]

ROADS = {
    "mouth":   ([(70, 56), (100, 57), (138, 56)], 2.6),
    "clams":   ([(70, 56), (52, 64), (34, 76)], 2.2),
    "meadows": ([(70, 56), (66, 38), (60, 22)], 2.2),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

NPC_POSITIONS = {}

#: the current-keeper who sends you down the sea's currents to the other towns (tools/build_sea_currents.py writes the
#: record and the node; Kyle, 10 Dec 2026: "maybe a way to move between them")
KEEPERS = {"cur_anchor_line": (76, 50)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("The Pearl Lagoon", 0, 0, W, H, None),
    ("The Anchor Line", 60, 44, 22, 18, None),
    ("The Clam Beds", 10, 60, 44, 40, None),
    ("The Seagrass Meadows", 34, 8, 84, 24, None),
    ("The Blue Holes", 82, 22, 26, 18, None),
    ("The Bommie Field", 92, 62, 32, 34, None),
    ("The Lagoon Mouth", 116, 44, 24, 24, None),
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
                             "The floor of Pearlwatch's lagoon: pale sand in the sun, seagrass meadows, coral heads and "
                             "the giant clam beds, with the reef falling away into the blue all round.",
                             "Eastern Kingdoms - The Eastern Sea", PORTALS, ARRIVALS, {**NPC_POSITIONS, **KEEPERS})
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

    # the Humming Hole (tools/handbuilt_sea_caves.py): the crack in the blue hole's floor, two barnacled rocks either side
    P(SEA, "sea_barnacle_rock", 100, 33, 3, solid=False)
    P(SEA, "sea_barnacle_rock", 108, 33, 3, solid=False)

    # ---- the Anchor Line: the platform's anchor, its chain going up into the light
    P(SP, "stv_anchor", 74, 50, 3)
    # ---- the Clam Beds: the giant clams and the divers' marker stones
    for (x, y, n, d, h) in [(24, 70, "az_giant_clam", AZ, 4), (34, 66, "sea_glow_clam", SEA, 3),
                            (42, 78, "az_giant_clam", AZ, 4), (28, 84, "sea_glow_clam", SEA, 3),
                            (18, 78, "az_giant_clam", AZ, 3), (40, 90, "sea_glow_clam", SEA, 3),
                            (48, 70, "stv_clam", SP, 2), (30, 92, "stv_clam", SP, 2), (16, 66, "stv_shells", SP, 2)]:
        P(d, n, x, y, h)
    # ---- the Seagrass Meadows: kelp tufts and a few sea fans in the grass
    for (x, y, n, d, h) in [(48, 18, "sea_kelp_clump", SEA, 5), (72, 16, "sea_kelp_clump", SEA, 5),
                            (84, 24, "sea_sea_fan", SEA, 4), (110, 16, "sea_kelp_clump", SEA, 5),
                            (40, 28, "sea_sea_fan", SEA, 3)]:
        P(d, n, x, y, h)
    # ---- the Bommie Field and the coral heads all over the floor
    for (x, y, n, d, h) in [(104, 66, "az_coral_cluster", AZ, 5), (116, 72, "stv_brain_coral", SP, 4),
                            (100, 80, "sea_table_coral", SEA, 5), (122, 88, "sea_tube_sponges", SEA, 4),
                            (112, 92, "az_coral_cluster", AZ, 4), (96, 92, "stv_brain_coral", SP, 4),
                            (88, 66, "sea_tube_sponges", SEA, 4), (124, 40, "az_coral_cluster", AZ, 4),
                            (82, 44, "stv_brain_coral", SP, 3), (56, 44, "sea_tube_sponges", SEA, 3),
                            (16, 46, "sea_table_coral", SEA, 4), (20, 22, "az_coral_cluster", AZ, 4),
                            (76, 92, "az_coral_arch", AZ, 6), (62, 98, "stv_brain_coral", SP, 3)]:
        P(d, n, x, y, h)
    # coral gardens: clumps of four or five round a big head, with sand between the gardens
    for (cx, cy) in [(112, 66), (96, 38), (24, 26), (80, 92)]:
        for (dx, dy, n, d, h) in [(0, 0, "az_coral_cluster", AZ, 5), (-4, 2, "stv_brain_coral", SP, 3),
                                  (4, 3, "sea_sea_fan", SEA, 4), (-2, -3, "sea_tube_sponges", SEA, 3),
                                  (3, -2, "sea_anemone_bed", SEA, 3)]:
            P(d, n, cx + dx, cy + dy, h, nudge=1)
    for (x, y) in [(66, 70), (90, 50), (106, 46), (36, 40), (58, 92), (120, 60)]:
        P(SEA, "sea_sea_stars", x, y, 2, solid=False)
    for (x, y) in [(46, 58), (86, 86), (118, 50), (14, 30)]:
        P(SEA, "sea_barnacle_rock", x, y, 3)
    for (x, y) in [(30, 50), (100, 30), (70, 100)]:
        P(SEA, "sea_anemone_bed", x, y, 3)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_pearl_lagoon():
    L = build_layout()
    register_baked(L.zone)
    UW.apply(L.zone, "shallows")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS))
