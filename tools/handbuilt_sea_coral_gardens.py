"""
Hand-built The Coral Gardens (150x120): the second of the Deep Coral's three maps, level 60 (claude/underwater_zone_brief.md).

East along the foot of the reef wall, a broad reef table where the coral grows in rows. Somebody planted it: the beds
run straight, the fans are pruned, the brain coral is set out in rings, and the light here comes from the coral itself,
blue and violet and gold. The Oaren tend it, old and slow and wary, speaking in light. Their grove is in the middle,
where the glow's strongest. At the east edge the table ends at the Lightless Shelf, where coral grows that's never seen
the sun, and below it is the Darklight Abyss.

BUILT LIKE A SKY MAP (world/underwater_effects, the coral's look): the table stands in the blue, and the deep shows round
its edges and down its blue holes.

ORIENTATION FOLLOWS THE OVERWORLD: east from the foot of the wall, so you come in on the west edge.

    the Garden Gate (1,60) <-> The Reef Wall's foot (158,108): arrive (6,60) coming in
    the Tended Beds: the rows of planted coral, north and south of the way in
    the Lantern Grove: the Oaren's glowing grove in the middle of the table
    the Spawning Terraces: steps of coral to the south-east, where the reef spawns
    the Lightless Shelf: the east edge, over the Abyss (LATER_PORTALS: down to the Darklight Abyss)

HARD CONTRACTS (world/portal_manager.py)
  portal   (1,60) <-> The Reef Wall: arrive (6,60) here, (152,108) there
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_coral_gardens"
NAME = "The Coral Gardens"
W, H = 150, 120
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 and KP1

PORTALS = {(1, 60): "The Reef Wall"}
ARRIVALS = [(6, 60)]
#: down off the Lightless Shelf to the Darklight Abyss, with the Abyss and the pearl's fourth breath
LATER_PORTALS = {(146, 88): "The Glow Plains"}
START = (6, 60)

#: the reef table: the gardens' ground, standing in the blue
TABLE = [(0, 50), (6, 30), (20, 22), (24, 8), (52, 4), (70, 12), (84, 6), (112, 6), (128, 16), (124, 32),
         (138, 40), (136, 60), (122, 70), (128, 80), (130, 96), (118, 112), (96, 108), (80, 116), (52, 114),
         (40, 104), (18, 106), (4, 90), (10, 74), (0, 66)]
#: the blue holes in the table, where the deep shows through
HOLES = [(60, 42, 5, 4), (96, 106, 5, 3), (116, 62, 4, 4), (24, 86, 4, 3)]
#: the Lightless Shelf: a tongue of the table out over the Abyss at the east edge, where the way down is
SHELF = ([(122, 84), (134, 86), (148, 88)], 4.5)

SKY = UW.sky("coral")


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
#: the great coral heads the gardens are planted round, too big to swim over
MESAS = [(34, 36, 5, 4, 0), (88, 30, 6, 4, 15), (40, 86, 5, 4, -10), (110, 66, 4, 5, 0), (70, 100, 4, 3, 0)]
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(75, 60, 80, 60)]
#: pale sand between the beds
CORRUPT_PATCHES = [(20, 60, 12, 6), (76, 60, 10, 8), (126, 70, 8, 6)]
#: the tended beds (living coral, painted as coral stone), in rows
BURNED_PATCHES = [(40, 20, 22, 3), (44, 28, 18, 2), (74, 16, 16, 3), (42, 96, 20, 3), (60, 104, 18, 3),
                  (104, 88, 14, 3), (116, 100, 12, 3), (100, 24, 12, 3)]
#: the Lantern Grove's lit sand, and the Spawning Terraces' pale steps
LAWN_PATCHES = [(78, 58, 12, 9), (112, 100, 8, 5), (130, 84, 6, 4)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.15
GRADE = None
#: the blue, warmed a little by the gardens' own light
TINT = (0.82, 0.88, 1.04)
DROP = None
GAPS = [("ell", 6, 60, 5, 4)]

ROADS = {
    "in":     ([(2, 60), (30, 60), (60, 58), (78, 58)], 2.6),
    "north":  ([(30, 60), (40, 40), (66, 24), (100, 20), (128, 30)], 2.2),
    "south":  ([(60, 58), (56, 84), (80, 96), (112, 94), (130, 84), (146, 88)], 2.2),
    "east":   ([(78, 58), (106, 52), (128, 30)], 2.2),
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
    ("The Coral Gardens", 0, 0, W, H, None),
    ("The Garden Gate", 0, 46, 22, 28, None),
    ("The Tended Beds", 20, 4, 110, 40, None),
    ("The Lantern Grove", 62, 44, 32, 30, None),
    ("The Spawning Terraces", 88, 76, 44, 42, None),
    ("The Lightless Shelf", 126, 70, 24, 30, None),
]


def drop_mask(L=None):
    ys, xs = np.mgrid[0:H, 0:W]
    return sea(xs + 0.5, ys + 0.5) > 0


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "A broad reef table where the coral grows in planted rows, lit from within, tended by "
                             "the Oaren; their grove in the middle, and the Lightless Shelf over the Abyss.",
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

    # ---- the Tended Beds: coral in rows, planted, the fans pruned and the brain coral set in rings
    for row_y, x0, x1, kinds in [(18, 28, 60, ("sea_sea_fan", "sea_table_coral")), (26, 32, 58, ("sea_tube_sponges", "sea_anemone_bed")),
                                 (14, 66, 86, ("sea_table_coral", "sea_sea_fan")), (94, 26, 58, ("sea_sea_fan", "sea_tube_sponges")),
                                 (102, 46, 74, ("sea_table_coral", "sea_anemone_bed")), (22, 92, 110, ("sea_sea_fan", "sea_table_coral"))]:
        for i, x in enumerate(range(x0, x1 + 1, 7)):
            P(SEA, kinds[i % 2], x, row_y, 4 if kinds[i % 2] != "sea_anemone_bed" else 3, nudge=1)
    for (cx, cy) in [(34, 36), (88, 30), (40, 86)]:
        for (dx, dy) in ((-7, 0), (7, 0), (0, -6), (0, 6)):
            P(SP, "stv_brain_coral", cx + dx, cy + dy, 3, nudge=1)
    # ---- the Lantern Grove: where the glow's strongest, the Oaren's own
    for (x, y) in [(70, 52), (86, 52), (68, 66), (88, 66), (78, 48)]:
        P(SEA, "sea_glow_clam", x, y, 3)
    P(AZ, "az_coral_arch", 78, 70, 6, solid=False)
    for (x, y) in [(64, 58), (92, 60)]:
        P(SEA, "sea_sea_fan", x, y, 6)
    # ---- the Spawning Terraces: steps of coral, and the reef's spawn drifting up off them
    for (x, y, n, h) in [(104, 84, "sea_table_coral", 4), (120, 92, "sea_table_coral", 4), (100, 104, "az_coral_cluster", 4),
                         (124, 106, "sea_sea_fan", 5), (110, 110, "sea_glow_clam", 3), (92, 86, "sea_anemone_bed", 3)]:
        P(SEA if n.startswith("sea_") else AZ, n, x, y, h)
    # ---- the Lightless Shelf: the coral that's never seen the sun
    for (x, y, n, h) in [(134, 78, "sea_glow_clam", 3), (138, 92, "sea_barnacle_rock", 3), (128, 90, "sea_tube_sponges", 4)]:
        P(SEA, n, x, y, h)
    # the gate's coral and the odd abalone
    for (x, y, n, h) in [(12, 50, "az_coral_cluster", 4), (14, 72, "sea_sea_fan", 5), (24, 54, "kf_abalone", 3),
                         (120, 22, "kf_abalone", 3), (56, 72, "sea_barnacle_rock", 3)]:
        P(SEA if not n.startswith("az_") else AZ, n, x, y, h)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_coral_gardens():
    L = build_layout()
    register_baked(L.zone)
    UW.apply(L.zone, "coral")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
