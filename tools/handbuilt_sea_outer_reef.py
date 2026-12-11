"""
Hand-built The Outer Reef (160x120): the second of the Shallows' two maps, level 60 (claude/underwater_zone_brief.md).

Out through the lagoon's mouth, the reef proper: the back reef where the wrecks lie, then the spurs, five long fingers
of living coral running east with the blue cut deep between them, and at their ends the Drop-off, the first wall,
falling away to the Kelp Forest. Still the Shallows (no leviathan), but the reef's sharks, eels and the first of the
Brine Court's scouts are out here.

BUILT LIKE A SKY MAP (world/underwater_effects, the Shallows' look): the grooves between the spurs and everything past the
Drop-off are cut out of the ground, and the reef far below shows through.

ORIENTATION FOLLOWS THE OVERWORLD: east out of the lagoon, so you come in on the west edge and the reef runs on east to
the wall.

    the Lagoon Mouth (1,60) <-> The Pearl Lagoon (138,56): arrive (6,60) coming in
    the Back Reef: the coral flats inside the spurs, and the Brass Graveyard, the old wrecks, south
    the Spurs: five fingers of reef, joined by two saddles
    the Drop-off: the end of the middle spur, the wall down to the Kelp Forest (LATER_PORTALS: the Long Drop opens
                  with the Kelp Forest and the pearl's first deepening)

HARD CONTRACTS (world/portal_manager.py)
  portal   (1,60) <-> The Pearl Lagoon: arrive (6,60) here, (134,56) there
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_outer_reef"
NAME = "The Outer Reef"
W, H = 160, 120
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
CP = "assets/tiles/coastal_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 (claude/underwater_art_prompts.md, 9 Dec 2026)

PORTALS = {(1, 60): "The Pearl Lagoon", (130, 62): "The Sunlit Canopy", (24, 100): "The Drowned Fleet"}
ARRIVALS = [(6, 60), (124, 62), (24, 97)]
#: the Long Drop off the middle spur's end is a portal now (above): down the wall to the Kelp Forest, gated by the
#: pearl's second breath (world/zone_gates.PORTAL_NEEDS_QUEST)
LATER_PORTALS = {}
START = (6, 60)

#: the back reef: the coral flats inside the spurs
BACK_REEF = [(0, 52), (6, 22), (14, 8), (40, 6), (60, 10), (62, 30), (58, 50), (60, 72), (62, 96), (56, 112),
             (30, 114), (10, 108), (2, 86), (0, 68)]
#: the spurs: (points, half-width), five fingers running east to the wall
SPURS = [
    ([(50, 18), (78, 14), (104, 20), (118, 16)], 5.0),
    ([(54, 40), (82, 42), (106, 36), (122, 40)], 5.5),
    ([(54, 62), (86, 60), (112, 64), (130, 62)], 6.0),          # the middle spur, out to the Drop-off
    ([(54, 84), (80, 88), (104, 82), (120, 86)], 5.5),
    ([(50, 104), (76, 106), (98, 102), (112, 106)], 5.0),
]
#: the two saddles across the grooves, so the spurs aren't all dead ends
SADDLES = [([(88, 16), (90, 40), (92, 62)], 3.2), ([(98, 62), (96, 84), (94, 104)], 3.2)]

SKY = UW.sky("shallows")


def land_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = _poly(gx, gy, BACK_REEF) + 0.8 * _wob(gx, gy)
    for pts, hw in SPURS + SADDLES:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw + 0.6 * _wob(gx * 1.3, gy * 1.3))
    return out


def sea(gx, gy):
    """The drop: the grooves between the spurs and everything past the wall. Extent > 0 is a fall into the deep."""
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
CLEARINGS = [(80, 60, 90, 70)]
CORRUPT_PATCHES = [(20, 40, 6, 5), (46, 92, 5, 4)]
#: living coral on the spurs (painted as coral stone), and rubble round the wrecks
BURNED_PATCHES = [(84, 18, 18, 4), (88, 40, 18, 4), (96, 62, 22, 5), (90, 86, 18, 4), (82, 104, 16, 4),
                  (28, 94, 10, 7)]
#: seagrass meadows on the back reef
LAWN_PATCHES = [(30, 30, 12, 8), (24, 62, 8, 10), (46, 14, 6, 4)]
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
GAPS = [("ell", 6, 60, 5, 4)]

ROADS = {
    "in":     ([(2, 60), (30, 60), (54, 62)], 2.6),
    "middle": ([(54, 62), (86, 60), (112, 64), (126, 62)], 2.4),
    "wrecks": ([(30, 60), (28, 80), (30, 96)], 2.2),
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
    ("The Outer Reef", 0, 0, W, H, None),
    ("The Back Reef", 0, 0, 58, 76, None),
    ("The Brass Graveyard", 6, 76, 50, 40, None),
    ("The Spurs", 58, 0, 66, 120, None),
    ("The Drop-off", 116, 48, 30, 28, None),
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
                             "The reef past Pearlwatch's lagoon: the old wrecks on the back reef, five long spurs of "
                             "living coral with the blue between them, and the Drop-off, where the first wall falls "
                             "away to the kelp.",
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

    # ---- the Brass Graveyard: the old wrecks the goblins salvage, older than anybody's charts
    P(SP, "stv_wreck_hull", 22, 94, 7)
    P(AZ, "az_wreck_prow", 40, 104, 6)
    P(SP, "stv_wreck_bow", 14, 82, 5)
    P(SP, "stv_broken_mast", 38, 86, 4)
    P(SP, "stv_chain_heap", 30, 106, 2, solid=False)
    P(SP, "stv_strongbox", 18, 104, 2)
    # ---- the Back Reef: coral heads and seagrass
    for (x, y, n, d, h) in [(20, 24, "az_coral_cluster", AZ, 5), (40, 18, "stv_brain_coral", SP, 4),
                            (14, 44, "sea_table_coral", SEA, 5), (44, 46, "sea_tube_sponges", SEA, 4),
                            (34, 34, "sea_kelp_clump", SEA, 5), (48, 74, "az_coral_cluster", AZ, 4),
                            (16, 66, "sea_sea_fan", SEA, 4), (50, 30, "stv_brain_coral", SP, 3)]:
        P(d, n, x, y, h)
    # ---- the Spurs: sea fans at the tips, coral all along them
    for (x, y, n, d, h) in [(66, 16, "sea_tube_sponges", SEA, 4), (100, 18, "az_coral_cluster", AZ, 4),
                            (116, 15, "sea_sea_fan", SEA, 4), (70, 40, "az_coral_cluster", AZ, 4),
                            (100, 38, "stv_brain_coral", SP, 4), (120, 39, "sea_sea_fan", SEA, 4),
                            (72, 62, "stv_brain_coral", SP, 3), (104, 66, "az_coral_cluster", AZ, 4),
                            (68, 86, "sea_table_coral", SEA, 4), (110, 84, "sea_sea_fan", SEA, 4),
                            (64, 104, "az_coral_cluster", AZ, 4), (104, 104, "sea_sea_fan", SEA, 4),
                            (88, 104, "sea_tube_sponges", SEA, 3), (80, 42, "az_coral_arch", AZ, 6)]:
        P(d, n, x, y, h)
    for (x, y) in [(60, 20), (86, 38), (110, 62), (92, 88), (70, 108), (32, 50)]:
        P(SEA, "sea_sea_stars", x, y, 2, solid=False)
    # barnacled rock round the wrecks, anemones and table coral out on the spurs
    for (x, y) in [(10, 92), (34, 112), (46, 90)]:
        P(SEA, "sea_barnacle_rock", x, y, 3)
    for (x, y, n, h) in [(76, 16, "sea_anemone_bed", 3), (92, 42, "sea_table_coral", 4), (96, 60, "sea_anemone_bed", 3),
                         (84, 86, "sea_table_coral", 4), (94, 106, "sea_anemone_bed", 3), (114, 40, "sea_tube_sponges", 3)]:
        P(SEA, n, x, y, h)
    # ---- the Drop-off: the last coral before the wall
    P(SEA, "sea_sea_fan", 126, 58, 5)
    P(AZ, "az_coral_cluster", 124, 68, 4)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_outer_reef():
    L = build_layout()
    register_baked(L.zone)
    UW.apply(L.zone, "shallows")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
