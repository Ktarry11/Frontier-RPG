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
    the Lightless Shelf: the east edge, over the Abyss, and the way down into it (146,88), gated on the fourth breath

HARD CONTRACTS (world/portal_manager.py)
  portal   (1,60) <-> The Reef Wall: arrive (6,60) here, (152,108) there
  portal   (146,88) <-> The Glow Plains: arrive (140,86) here, (60,6) there
  portal   (84,46) <-> Tidelight, the Oaren's city: arrive (84,50) here, (60,82) there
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

PORTALS = {(1, 60): "The Reef Wall", (146, 88): "The Glow Plains", (84, 46): "Tidelight", (127, 97): "The Pale Meander"}
ARRIVALS = [(6, 60), (140, 86), (84, 50), (127, 94)]
LATER_PORTALS = {}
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
TINT = (0.97, 0.98, 1.02)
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

#: the Oaren of the Lantern Grove (tools/build_sea_oaren_people.py)
NPC_POSITIONS = {
    "oa_grove_leader": (78, 58), "oa_light_speaker": (73, 61), "oa_garden_tender": (70, 56),
    "oa_lantern_keeper": (85, 56), "oa_grove_warden": (82, 64), "oa_grove_elder": (75, 66),
}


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
    # the open blue, for fishing: you cast off a ledge into it (world/gathering_manager.is_water)
    z.sea_drop = {(int(x), int(y)) for y, x in zip(*np.nonzero(drop_mask(L)))}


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

    # the Pale Meander (tools/handbuilt_sea_caves.py): a groove into a brain coral, bleached at the lip
    P(SEA, "dc_bleached_cluster", 123, 97, 3, solid=False)
    P(SEA, "dc_brain_coral_ring", 131, 98, 4, solid=False)

    # ---- the Tended Beds (Kyle's CP1): shell-edged beds and fans trained flat on shell frames, in rows
    for row_y, x0, x1 in [(18, 28, 60), (26, 32, 58), (14, 66, 86), (94, 26, 58), (102, 46, 74), (22, 92, 110)]:
        for i, x in enumerate(range(x0, x1 + 1, 8)):
            P(SEA, ("dc_shell_bed", "dc_trained_fan")[i % 2], x, row_y, 4, nudge=1)
    # brain coral set out in rings round the great heads
    for (cx, cy) in [(34, 36), (88, 30), (40, 86)]:
        for (dx, dy) in ((-8, 0), (8, 0)):
            P(SEA, "dc_brain_coral_ring", cx + dx, cy + dy, 4, nudge=1)
    # ---- the Lantern Grove: the Oaren's light-posts in a ring round their lantern-shrine
    P(SEA, "dc_oaren_lantern_shrine", 78, 52, 6)
    for (x, y) in [(66, 52), (90, 52), (66, 66), (90, 66), (78, 70)]:
        P(SEA, "dc_oaren_lightpost", x, y, 5)
    for (x, y) in [(70, 60), (86, 60)]:
        P(SEA, "sea_glow_clam", x, y, 3)
    # ---- the Spawning Terraces: pillar coral, staghorn and anemone gardens on the steps, a giant clam
    for (x, y, n, h) in [(104, 84, "dc_pillar_coral", 5), (120, 92, "dc_staghorn_thicket", 5), (100, 104, "dc_anemone_garden", 4),
                         (124, 106, "dc_barrel_sponge", 4), (110, 110, "dc_giant_clam", 3), (92, 86, "dc_anemone_garden", 4)]:
        P(SEA, n, x, y, h)
    # ---- the Lightless Shelf: bleached coral, the pale things' ground
    for (x, y, n, h) in [(134, 78, "dc_bleached_cluster", 4), (138, 92, "dc_bleached_cluster", 4), (128, 90, "dc_black_coral_tree", 5)]:
        P(SEA, n, x, y, h)
    # the gate's coral and the odd abalone
    for (x, y, n, h) in [(12, 50, "dc_staghorn_thicket", 5), (14, 72, "dc_pillar_coral", 5), (24, 54, "kf_abalone", 3),
                         (120, 22, "dc_giant_clam", 3), (56, 72, "sea_barnacle_rock", 3)]:
        P(SEA, n, x, y, h)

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
    from tools.leviathan_lairs import dress
    dress(L.zone)                                       # the leviathan's lair
    UW.apply(L.zone, "coral")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
