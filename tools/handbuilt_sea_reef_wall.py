"""
Hand-built The Reef Wall (160x130): the first of the Deep Coral's three maps, level 60 (claude/underwater_zone_brief.md).

Over the Brink, the great reef wall: a cliff of living coral falling away into the blue, and the only way down is the
ledges. Four of them switchback down the face, joined by ramps of coral rubble and one swim-through, with open water
between every ledge where the ghost shark cruises. The light's going blue now and the coral starts glowing on its own.
At the top is the Wall-Bell, the Deepcallers' second bell; at the foot the wall meets the sand, and the Deep Coral goes
on from there: east to the coral gardens the Oaren tend, south to the Brine Court's ground.

BUILT LIKE A SKY MAP (world/underwater_effects, the coral's look): everything between the ledges is cut out of the
ground, and the deep shows through.

ORIENTATION FOLLOWS THE OVERWORLD: down from the Holdfasts' Brink, so you come in at the top and climb down the wall.

    the Lip (80,1) <-> The Holdfasts' Brink (100,110): arrive (80,6) coming down
    the Wall-Bell: the Deepcallers' waystation on the Lip, west
    the Fan Ledges, the Shark's Run: the second and third ledges, open blue between them
    the Swim-Through: a tunnel of coral from the third ledge down to the foot
    the Foot of the Wall: the sand at the bottom, east to the Coral Gardens and south to the Brine Marches

HARD CONTRACTS (world/portal_manager.py)
  portal   (80,1) <-> The Holdfasts: arrive (80,6) here, (100,104) there
  portal   (158,108) <-> The Coral Gardens: arrive (152,108) here, (6,60) there
  portal   (60,128) <-> The Brine Marches: arrive (60,122) here, (60,6) there
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_reef_wall"
NAME = "The Reef Wall"
W, H = 160, 130
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 and KP1

PORTALS = {(80, 1): "The Holdfasts", (158, 108): "The Coral Gardens", (60, 128): "The Brine Marches"}
ARRIVALS = [(80, 6), (152, 108), (60, 122)]
LATER_PORTALS = {}
START = (80, 6)

#: the four ledges down the wall: (points, half-width)
LEDGES = [
    ([(18, 14), (50, 10), (90, 14), (128, 10), (150, 16)], 6.5),       # the Lip
    ([(12, 44), (46, 40), (84, 46), (120, 40), (144, 44)], 7.0),       # the Fan Ledges
    ([(16, 76), (56, 72), (96, 78), (132, 72), (150, 76)], 7.5),       # the Shark's Run
    ([(6, 108), (40, 104), (80, 110), (120, 104), (159, 108)], 10.0),  # the Foot of the Wall
]
#: the ramps of coral rubble between them, switchbacking, and the Swim-Through
RAMPS = [
    ([(146, 18), (140, 30), (138, 40)], 3.2),
    ([(16, 48), (13, 60), (20, 72)], 3.2),
    ([(146, 80), (141, 92), (144, 100)], 3.2),
    ([(70, 80), (66, 92), (62, 100)], 2.8),                            # the Swim-Through
    ([(80, 0), (80, 12)], 3.4),                                        # down off the Brink
    ([(60, 112), (60, 129)], 3.6),                                     # south onto the Court's ground
]
#: pockets where a ledge widens out: the Wall-Bell's, and coral gardens on the face
POCKETS = [(30, 16, 11, 8), (104, 42, 8, 6), (40, 74, 8, 6), (116, 76, 7, 5)]

SKY = UW.sky("coral")


def land_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.broadcast(gx, gy).shape, 99.0)
    for pts, hw in LEDGES + RAMPS:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw + 0.7 * _wob(gx * 1.2, gy * 1.2))
    for (cx, cy, rx, ry) in POCKETS:
        out = np.minimum(out, (np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2) - 1.0) * min(rx, ry)
                         + 0.6 * _wob(gx, gy))
    return out


def sea(gx, gy):
    """The drop: the open blue between the ledges. Extent > 0 is a fall down the wall."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    edge = np.maximum.reduce([-1.0 - gx, gx - (W - 1.0), -1.0 - gy, gy - (H - 1.0)])
    return np.maximum(land_field(gx, gy), edge * 3.0)


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
#: coral heads on the foot, too big to swim over
MESAS = [(28, 112, 4, 3, 0), (100, 112, 5, 3, 10), (136, 106, 3, 3, 0)]
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(80, 64, 90, 70)]
#: sand drifts at the wall's foot
CORRUPT_PATCHES = [(50, 112, 14, 5), (110, 106, 10, 4)]
#: living coral crusting the ledges (painted as coral stone)
BURNED_PATCHES = [(60, 12, 20, 4), (120, 12, 12, 3), (70, 44, 22, 4), (40, 74, 14, 4), (104, 76, 20, 4),
                  (24, 104, 12, 5)]
#: pale sand on the Lip and the foot
LAWN_PATCHES = [(30, 16, 8, 5), (88, 108, 14, 6), (140, 108, 10, 5)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.15
GRADE = None
#: the blue: the green's gone, and the light comes from the coral as much as from above
TINT = (0.94, 0.97, 1.02)
DROP = None
GAPS = [("ell", 80, 6, 5, 4)]

ROADS = {
    "lip":    ([(80, 2), (80, 12), (50, 12), (30, 16)], 2.4),
    "lip_e":  ([(80, 12), (128, 12), (146, 18), (140, 30), (138, 40)], 2.2),
    "fans":   ([(138, 42), (100, 42), (60, 42), (16, 46), (13, 60), (20, 72)], 2.2),
    "run":    ([(20, 74), (56, 74), (96, 76), (132, 74), (146, 80), (141, 92), (144, 100)], 2.2),
    "swim":   ([(70, 78), (66, 92), (62, 102)], 2.0),
    "foot":   ([(144, 104), (120, 106), (80, 108), (60, 108), (60, 126)], 2.4),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

NPC_POSITIONS = {
    "cw_bellkeeper": (30, 20), "cw_diver_malia": (38, 15), "cw_witch_doctor": (24, 14),
    "cw_light_reader": (34, 22), "cw_bell_rigger": (26, 22),
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("The Reef Wall", 0, 0, W, H, None),
    ("The Lip", 0, 0, W, 26, None),
    ("The Wall-Bell", 18, 6, 26, 18, None),
    ("The Fan Ledges", 0, 26, W, 30, None),
    ("The Shark's Run", 0, 56, W, 32, None),
    ("The Swim-Through", 58, 84, 18, 14, None),
    ("The Foot of the Wall", 0, 96, W, 34, None),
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
                             "The great reef wall: a cliff of living coral falling into the blue, four ledges "
                             "switchbacking down its face, and the Wall-Bell at the top.",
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

    # ---- the Wall-Bell: the Deepcallers' second bell, anchored to the Lip (Kyle's KP1)
    P(SEA, "kf_air_bell", 30, 12, 7)
    P(SEA, "kf_air_pump", 22, 18, 4)
    P(SEA, "kf_supply_platform", 40, 18, 4)
    P(SEA, "kf_mooring_post", 20, 10, 4)
    P(SEA, "pw_float_lantern", 36, 10, 4, solid=False)
    P(SEA, "pw_dive_buoy", 44, 12, 3, solid=False)
    # ---- the coral of the wall (Kyle's CP1): pillar coral, staghorn, barrel sponges and black coral reaching out into
    # the blue off every ledge, an overhang with fish under it on each, glowing anemones where the light's going
    for (x, y, n, h) in [(60, 9, "dc_staghorn_thicket", 5), (104, 12, "dc_pillar_coral", 5), (124, 8, "dc_barrel_sponge", 4),
                         (146, 14, "dc_coral_overhang", 5), (30, 42, "dc_staghorn_thicket", 5),
                         (66, 40, "dc_coral_overhang", 5), (104, 40, "dc_pillar_coral", 6), (124, 38, "dc_barrel_sponge", 4),
                         (36, 72, "dc_black_coral_tree", 6), (80, 76, "dc_anemone_garden", 4),
                         (116, 74, "dc_coral_overhang", 5), (148, 74, "dc_staghorn_thicket", 5),
                         (20, 106, "dc_pillar_coral", 5), (48, 104, "dc_black_coral_tree", 6),
                         (96, 104, "dc_barrel_sponge", 5), (128, 102, "dc_anemone_garden", 4),
                         (150, 110, "dc_staghorn_thicket", 5)]:
        P(SEA, n, x, y, h)
    # the Swim-Through's mouth
    P(AZ, "az_coral_arch", 70, 82, 6, solid=False)
    # the life on the ledges: giant clams and glow clams as the light goes, anemones, abalone on the foot
    for (x, y, n, h) in [(52, 14, "sea_glow_clam", 3), (96, 44, "dc_giant_clam", 3), (52, 76, "sea_glow_clam", 3),
                         (130, 76, "sea_anemone_bed", 3), (84, 42, "sea_anemone_bed", 3), (112, 14, "sea_barnacle_rock", 3),
                         (74, 110, "kf_abalone", 3), (112, 108, "dc_giant_clam", 3), (36, 110, "sea_glow_clam", 3),
                         (140, 44, "sea_barnacle_rock", 3)]:
        P(SEA, n, x, y, h)

def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_reef_wall():
    L = build_layout()
    register_baked(L.zone)
    from tools.leviathan_lairs import dress
    dress(L.zone)                                       # the leviathan's lair
    UW.apply(L.zone, "coral")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
