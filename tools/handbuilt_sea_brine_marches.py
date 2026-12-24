"""
Hand-built The Brine Marches (160x120): the last of the Deep Coral's three maps, level 60 (claude/underwater_zone_brief.md).

South from the foot of the reef wall, the Brine Court's own ground. Two trenches cut the reef plain east to west, and
the naga have bridged them with causeways of black coral and put a guard on every one. The north is their picket line;
in the middle are the spawning pens and the barracks; and down the Crowned Way at the south, set into a cliff of coral
older than anything else in the sea, is the door of the Coral Throne, where Queen Sythara holds court.

BUILT LIKE A SKY MAP (world/underwater_effects, the coral's look): the trenches and the blue round the plain are cut out
of the ground.

ORIENTATION FOLLOWS THE OVERWORLD: south from the wall's foot, so you come in at the top and go down toward the throne.

    the Pickets (60,1) <-> The Reef Wall's foot (60,128): arrive (60,6) coming down
    the First Trench and the Second Trench, with their causeways
    the Spawning Pens, west; the Barracks of the Crowned Eel, east
    the Crowned Way: the avenue south to the throne
    the Throne Door: the Coral Throne's gate (LATER_PORTALS: the heroic dungeon, built after all the zones)

HARD CONTRACTS (world/portal_manager.py)
  portal   (60,1) <-> The Reef Wall: arrive (60,6) here, (60,122) there
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob
from world import underwater_effects as UW

BAKED_DIR = "assets/tiles/sea/baked_brine_marches"
NAME = "The Brine Marches"
W, H = 160, 120
SP = "assets/tiles/stranglethorn/props/"
AZ = "assets/tiles/azshara/props/"
DP = "assets/tiles/dungeon_props/"
SEA = "assets/tiles/sea/props/"        # Kyle's PP1 and KP1

PORTALS = {(60, 1): "The Reef Wall", (80, 116): "The Coral Throne"}
ARRIVALS = [(60, 6), (80, 112)]
#: the Coral Throne, the Brine Court's stronghold: a heroic dungeon (built after all the sea's zones)
LATER_PORTALS = {}
START = (60, 6)

#: the reef plain the Court holds, standing in the blue
PLAIN = [(30, 0), (90, 0), (118, 6), (146, 8), (156, 30), (150, 56), (158, 80), (140, 100), (110, 108), (96, 118),
         (64, 118), (50, 106), (20, 102), (4, 80), (12, 56), (2, 30), (12, 10)]
#: the two trenches across the plain: (points, half-width)
TRENCHES = [([(-4, 40), (30, 36), (70, 42), (110, 36), (164, 40)], 5.0),
            ([(-4, 76), (40, 80), (84, 74), (124, 80), (164, 76)], 5.5)]
#: the causeways over them: (centre, half-width), and the Crowned Way's own bridge
CAUSEWAYS = [((36, 38), 3.2), ((100, 38), 3.2), ((80, 77), 4.0), ((134, 79), 3.0)]
#: the Throne Door's cliff: coral older than anything in the sea, the door set into it
THRONE_CLIFF = [(56, 112), (66, 108), (94, 108), (104, 112), (104, 120), (56, 120)]

SKY = UW.sky("coral")


def land_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = _poly(gx, gy, PLAIN) + 0.9 * _wob(gx, gy)
    for pts, hw in TRENCHES:
        out = np.maximum(out, hw - _seg_dist(gx, gy, pts) + 0.7 * _wob(gx * 1.4, gy * 1.4))
    for (cx, cy), hw in CAUSEWAYS:
        bridge = np.maximum(np.abs(gx - cx) - hw, np.abs(gy - cy) - 8.0)
        out = np.minimum(out, np.maximum(bridge, _poly(gx, gy, PLAIN)))
    # the door's way in, through the cliff
    out = np.minimum(out, np.maximum(np.abs(gx - 80) - 3.0, gy - 117.0))
    return out


def sea(gx, gy):
    """The drop: the trenches and the blue round the plain. Extent > 0 is a fall into the deep."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    edge = np.maximum.reduce([-1.0 - gx, gx - (W - 1.0), 2.0 - gy, gy - (H - 2.0)])
    return np.maximum(land_field(gx, gy), edge * 3.0)


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
#: black coral heads the Court built round, and the Throne Door's cliff either side of the door
MESAS = [(30, 20, 4, 3, 0), (124, 22, 5, 3, 10), (26, 60, 5, 4, 0), (140, 60, 4, 4, 0), (66, 110, 7, 4, 0),
         (94, 110, 7, 4, 0)]
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(80, 60, 80, 60)]
#: pale sand on the parade grounds
CORRUPT_PATCHES = [(120, 58, 12, 8), (80, 96, 10, 6)]
#: black and red coral crusting the plain (painted as coral stone)
BURNED_PATCHES = [(28, 58, 14, 8), (60, 20, 12, 5), (132, 20, 10, 5), (40, 96, 12, 5), (130, 92, 10, 5)]
LAWN_PATCHES = [(80, 100, 6, 4)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
BURN_SUPPRESS = 0.9
DARK_SUPPRESS = 0.9
LUSH = 0.1
GRADE = None
#: the coldest of the coral: deep blue, going violet toward the throne
TINT = (0.9, 0.93, 1.0)
DROP = None
GAPS = [("ell", 60, 6, 5, 4)]

ROADS = {
    "in":      ([(60, 2), (56, 20), (36, 30), (36, 46), (30, 58)], 2.4),
    "pickets": ([(56, 20), (100, 24), (100, 46), (120, 58)], 2.2),
    "crowned": ([(36, 46), (60, 56), (80, 62), (80, 92), (80, 115)], 2.6),
    "barracks": ([(80, 62), (120, 58), (134, 70), (134, 88), (120, 96)], 2.2),
    "pens":    ([(30, 58), (24, 70)], 2.0),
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
    ("The Brine Marches", 0, 0, W, H, None),
    ("The Pickets", 20, 0, 120, 32, None),
    ("The Spawning Pens", 0, 44, 60, 30, None),
    ("The Barracks of the Crowned Eel", 100, 44, 60, 30, None),
    ("The Crowned Way", 60, 44, 40, 60, None),
    ("The Throne Door", 50, 96, 60, 24, None),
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
                             "The Brine Court's own ground: a reef plain cut by two trenches and bridged by guarded "
                             "causeways, the pens and the barracks, and the Coral Throne's door at the south.",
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

    # ---- the Pickets (Kyle's CP1): guard posts along the line, and a barracks at each end
    for (x, y) in [(44, 18), (84, 22), (116, 26)]:
        P(SEA, "dc_guard_post", x, y, 5)
    P(SEA, "dc_naga_barracks", 28, 26, 7)
    P(SEA, "dc_naga_barracks", 112, 14, 7)
    # a causeway pillar at the head of every causeway
    for (cx, cy), _hw in CAUSEWAYS:
        P(SEA, "dc_causeway_pillar", cx - 6, cy - 10, 5)
    # ---- the Spawning Pens: the pens, and the shrine that watches them
    for (x, y) in [(14, 56), (24, 66), (40, 64)]:
        P(SEA, "dc_spawning_pen", x, y, 5)
    P(SEA, "kf_naga_shrine", 40, 52, 6)
    # ---- the Barracks of the Crowned Eel: halls round a parade ground, weapon racks, the queen's statue
    for (x, y) in [(110, 48), (132, 46), (148, 62)]:
        P(SEA, "dc_naga_barracks", x, y, 7)
    for (x, y) in [(112, 66), (128, 68)]:
        P(SEA, "dc_weapon_rack", x, y, 4)
    P(SEA, "dc_sythara_statue", 120, 61, 6)
    # ---- the Crowned Way: ancient columns down the avenue to the throne, older than the Court
    for y in (68, 82, 96):
        P(SEA, "kf_ancient_column", 72, y, 7)
        P(SEA, "kf_ancient_column", 88, y, 7)
    # ---- the Throne Door: the great gate in the cliff, guard posts and the Court's banners before it
    L.door(SEA + "dc_throne_door.png", 80, 116, 8)
    P(SEA, "dc_guard_post", 70, 104, 5)
    P(SEA, "dc_guard_post", 90, 104, 5)
    P(SEA, "kf_court_banner", 74, 100, 5)
    P(SEA, "kf_court_banner", 86, 100, 5)
    # the plain's coral, black and bleached, and the deep's glow clams
    for (x, y, n, h) in [(50, 30, "dc_black_coral_tree", 6), (140, 32, "dc_staghorn_thicket", 5),
                         (20, 90, "dc_bleached_cluster", 4), (46, 96, "sea_glow_clam", 3),
                         (128, 96, "dc_black_coral_tree", 6), (148, 84, "dc_bleached_cluster", 4),
                         (96, 56, "sea_glow_clam", 3), (60, 92, "dc_anemone_garden", 4)]:
        P(SEA, n, x, y, h)

def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_sea_brine_marches():
    L = build_layout()
    register_baked(L.zone)
    from tools.leviathan_lairs import dress
    dress(L.zone)                                       # the leviathan's lair
    UW.apply(L.zone, "coral")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS))
