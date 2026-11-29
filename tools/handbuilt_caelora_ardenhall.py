"""
Hand-built Ardenhall (140x100): the Crownlands' town, the seat of House Ardenne (docs/crownlands_brief.md).

Kyle, 29 Nov 2026: "A great estate": a noble house's estate opened as a waystation, run by a house that's quietly
sheltering people. You come in from the Crownlands' island on the west, through the estate gate.

Lumen Reach is round, Anchorhold is square, Loftwood hangs in a tree, Lowstair is a stair, Low Hoist is an L round a pit.
Ardenhall is an estate laid out the way a great house lays itself out: a round forecourt inside the gate, a long
parterre of gardens down the middle to the manor, the manor's terrace and belvedere at the far east end over the drop,
and two wings of the grounds either side turned over to other uses. The north lawn is the refugees' meadow now,
pavilions and patched tents in rows; the south lawn is the old orchard, still worked.

    the gate (1,50) <- the Crownlands (194,114)
    The Forecourt ......... west: the gate, the guard, the guesthouse (the inn), the stalls
    The Refugees' Meadow .. north: the pavilions and tents, the mender, the people from the broken north
    The Parterre .......... the middle: the gardens, the fountain, the house's trainer
    The Old Orchard ....... south: the orchard, the gardeners, the herb and cloth trainers
    The Manor Terrace ..... east: the manor, the Matriarch, the archive, the skiff dock (the flight point)

HARD CONTRACTS (world/portal_manager.py)
  portals  the Crownlands (1,50)
  NPC ids  ad_*: written by tools/build_crownlands_people.py from NPC_POSITIONS
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _wob as _wob_lens

BAKED_DIR = "assets/tiles/sky/baked_ardenhall"
NAME = "Ardenhall"
W, H = 140, 100
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(1, 50): "The Crownlands"}
ARRIVALS = [(5, 50)]
LATER_PORTALS = {}
START = (5, 50)

#: the estate's island: a round forecourt at the gate, the north and south lawns bulging out either side of the
#: parterre, the manor terrace squared off at the east end over the drop
LAND = [(2, 40), (12, 32), (26, 32), (36, 20), (56, 10), (88, 10), (102, 22), (112, 24), (134, 26), (138, 40),
        (138, 60), (134, 74), (112, 76), (102, 78), (88, 90), (56, 90), (36, 80), (26, 68), (12, 68), (2, 60)]

#: the same warm gold sky as the Crownlands outside the gate
SKY = {"far": "sky_far_gold", "parallax": 0.35, "drift": 3.0, "wisps": 0.30, "sun": 0.40, "far_tiles": 10,
       "underside": 5.0, "side_drop": 3.0, "side_dark": 0.7, "side_col": (40, 30, 20), "lip_light": 26.0}


def _wob(gx, gy):
    return 0.45 * _wob_lens(gx, gy)


def sea(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = _poly(gx, gy, LAND) + _wob(gx, gy)
    edge = np.maximum.reduce([1.0 - gx, gx - (W - 0.5), -0.5 - gy, gy - (H - 1.0)])
    return np.maximum(land, edge * 3.0)


def plaza_field(P, wp):
    return np.zeros(np.shape(P.gx))


ISLETS = []
#: the parterre's long canal and the forecourt's round pool
LAKES = {"pools": [(70, 50, 12, 2, 0.0, 0.5), (22, 50, 4, 3, 0.0, 1.2)]}
DEEP_SHRINK = {"pools": 6.0}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(16, 50, 12, 10), (70, 50, 22, 9), (120, 50, 14, 12), (68, 24, 18, 8), (70, 78, 16, 7)]
CORRUPT_PATCHES = []
#: the meadow trodden bare round the tents
BURNED_PATCHES = [(68, 22, 14, 6)]
#: flower beds down the parterre
BLUEBELL_PATCHES = [(58, 42, 6, 3), (82, 42, 6, 3), (58, 58, 6, 3), (82, 58, 6, 3)]
PAVED_PATCHES = [(16, 50, 10, 9), (120, 50, 12, 10), (70, 50, 18, 4)]
LUSH = 0.3
GRADE = None
DROP = None
GAPS = [("ell", 4, 50, 4, 3)]

ROADS = {
    "drive":    ([(1, 50), (16, 50), (40, 46), (100, 46), (120, 50)], 2.6),
    "drive_s":  ([(40, 54), (100, 54), (120, 50)], 2.2),
    "fore":     ([(16, 50), (40, 54)], 2.2),
    "meadow":   ([(50, 46), (56, 28), (70, 20), (86, 28), (90, 46)], 2.0),
    "orchard":  ([(50, 54), (56, 72), (70, 82), (86, 72), (90, 54)], 2.0),
    "dock":     ([(120, 50), (132, 56)], 1.8),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Ardenhall's people (tools/build_crownlands_people.py writes their records)
NPC_POSITIONS = {
    "ad_envoy": (72, 46),  # the Horde envoy (29 Nov 2026)
    # the Forecourt
    "ad_gate_captain":   (12, 44),    # the house guard's captain, at the gate
    "ad_assessor":       (12, 58),    # the Ascendancy's assessor, stationed at the gate to count what comes in
    "ad_innkeeper":      (28, 40),    # the guesthouse: the inn
    "mailbox_ad":        (30, 58),
    "ad_provisioner":    (34, 64),
    "ad_trader":         (40, 62),
    # the Refugees' Meadow
    "ad_refugee_elder":  (64, 20),    # who speaks for the people from the broken north
    "ad_mender":         (80, 22),    # the Earthborn mender in the meadow
    # the Parterre
    "ad_trainer":        (48, 40),    # the house's master-at-arms
    "ad_steward":        (96, 40),    # the house steward, who keeps the levy accounts
    # the Old Orchard
    "ad_gardener":       (62, 78),    # the head gardener
    "pt_arden_herbs":    (76, 80),    # herbalism and alchemy, the still-room
    "pt_arden_cloth":    (88, 70),    # tailoring, leatherworking and skinning
    # the Manor Terrace
    "ad_matriarch":      (118, 44),   # Matriarch Corisande Ardenne, on the manor steps
    "ad_archivist":      (110, 60),   # the house archivist, who keeps the seals' history
    "ad_skiffmaster":    (130, 60),   # the skiff dock: the flight point
}
RECRUIT_SPOTS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("Ardenhall", 0, 0, W, H, None),
    ("The Forecourt", 0, 0, 44, H, None),
    ("The Refugees' Meadow", 44, 0, 60, 40, None),
    ("The Parterre", 44, 40, 60, 20, None),
    ("The Old Orchard", 44, 60, 60, 40, None),
    ("The Manor Terrace", 104, 0, 36, H, None),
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
                             "The seat of House Ardenne: a great estate off the Sun Road, its forecourt, gardens and "
                             "manor terrace kept as they always were, its lawns given over to the people the house "
                             "has taken in.",
                             "Caelora - The Crownlands", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.seal_unreachable(L, START)
    E.register_subzones(L, SUBZONES)
    L.z.is_town = True
    return L


def _dir(name):
    for d in _DIRS:
        if os.path.exists(f"{d}{name}.png"):
            return d
    raise FileNotFoundError(name)


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 1)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    # ---- the Forecourt: the gate lamps, the guesthouse, the stalls, the round pool
    P("ae_lamp_post", 8, 44, 4, solid=False)
    P("ae_lamp_post", 8, 56, 4, solid=False)
    P("ae_guesthouse", 26, 36, 8)
    P("cs_inn_signpost", 32, 42, 3, solid=False)
    P("cs_general_store", 36, 68, 7)
    P("ae_kiosk_scrolls", 22, 64, 4)
    P("ae_bench", 18, 42, 2, solid=False)
    # ---- the Refugees' Meadow: pavilions and patched tents in rows, a longhouse, washing lines, the mender's tent
    P("ae_refugee_pavilion", 56, 20, 6)
    P("ae_refugee_pavilion", 74, 14, 6)
    P("cs_refugee_longhouse", 88, 20, 7)
    P("ff_patched_tent", 60, 32, 4)
    P("ff_patched_tent", 70, 32, 4)
    P("ff_patched_tent", 84, 34, 4)
    P("cs_washing_line", 66, 26, 3, solid=False)
    P("cs_camp_kettle", 78, 28, 2, solid=False)
    P("ae_supply_crates", 94, 30, 3)
    # ---- the Parterre: the canal down the middle, flower beds, the fountain, the trainer's pavilion, statues
    P("cs_star_fountain", 52, 50, 4)
    P("ae_garden_pavilion", 46, 34, 6)
    P("sk_gold_tree", 58, 38, 7)
    P("sk_gold_tree", 84, 38, 7)
    P("sk_gold_tree", 58, 64, 7)
    P("sk_gold_tree", 84, 64, 7)
    P("ae_guard_statue", 92, 50, 5)
    # ---- the Old Orchard: the gold orchard, the still-room, the gardeners' house
    P("ae_gold_orchard", 60, 82, 6)
    P("ae_gold_orchard", 80, 86, 6)
    P("cs_herbalist_house", 74, 76, 7)
    P("cs_patched_cottage", 92, 76, 6)
    P("sk_fruit_tree", 52, 72, 6)
    P("sk_fruit_tree", 96, 66, 6)
    # ---- the Manor Terrace: the manor, the archive, the belvedere, the skiff dock
    P("cs_noble_manor", 122, 40, 14, nudge=0)
    P("ae_archive", 112, 66, 9)
    P("ae_winged_column", 108, 41, 6)
    P("ae_winged_column", 108, 59, 6)
    P("ae_skiff_dock", 134, 66, 6)
    P("ae_banner", 104, 36, 5)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: warm light, a few petals off the orchard
SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.18, "breathe": 0.10}
SCREEN_PARTICLES = {"sprites": ["p_petal_gold"], "count": 5, "size": 0.45, "fall": 6, "wind": 8, "sway": 12,
                    "spin": 30}


def generate_ardenhall():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
