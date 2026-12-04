"""
Hand-built Lowstair (130x90): the Lenswold's town, 15-20 (Kyle's town rule: one town per open map, on its own map, as
the hub; docs/lenswold_brief.md). Kyle, 28 Nov 2026: "Academy on terraces", a working college stepped down a hillside,
lecture halls, a refectory for the inn, an observatory on top; and from Anchorhold, "Try to have variety. With town
layout".

Lumen Reach is round, Anchorhold is square, Loftwood is hung in a tree. Lowstair is a STAIR: four long terraces side by
side, each a step higher than the last, climbing west from the gate to the observatory, with a grand flight of marble
steps up through every terrace wall. The Lower College has taught at the foot of the slope for four hundred years, in
the Meridian Athenaeum's shadow, and it's still teaching.

ORIENTATION FOLLOWS THE OVERWORLD. Lowstair's gatehouse stands on the west side of the Lenswold's Landing Terrace, so you
walk in west, through the gate at the town's EAST edge, and climb west.

    the gate (127,45), east <- the Landing Terrace's gatehouse on the Lenswold (66,27)
    the Gate Court ........ east, the lowest step: the porters' lodge, the notice boards, the mail
    the Refectory Terrace . the second step: the refectory (the inn), the stalls, the vault
    the Quad .............. the third step: the lecture halls and the trainers, the Provost's hall
    the Observatory Terrace the top step, west: the college observatory, the skiff dock (the flight point), the
                            infirmary, the reading room

HARD CONTRACTS (world/portal_manager.py)
  portal   (127,45) <-> The Lenswold (66,27): arrive (124,45) coming in, (70,28) going out
  NPC ids  ls_*: written by tools/build_lenswold_people.py from NPC_POSITIONS
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _wob as _wob_lens

BAKED_DIR = "assets/tiles/sky/baked_lowstair"
NAME = "Lowstair"
W, H = 130, 90
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(127, 45): "The Lenswold"}
ARRIVALS = [(124, 45)]
LATER_PORTALS = {}
START = (124, 45)

#: the college's ground: one long block of the hillside, its corners cut
LAND = [(6, 6), (120, 5), (129, 14), (129, 76), (120, 85), (8, 86), (2, 76), (2, 14)]

#: the terrace walls, north to south across the town, each with its grand stair where the avenue climbs through
RIDGES = [
    ([(97, 2), (97, 88)], 1.6),
    ([(65, 2), (65, 88)], 1.6),
    ([(33, 2), (33, 88)], 1.6),
]

#: a high, clear evening over the cloud, like the Lenswold's
SKY = {"far": "sky_far_day", "parallax": 0.35, "drift": 3.0, "wisps": 0.35, "sun": 0.38, "far_tiles": 10,
       "underside": 5.0}


def _wob(gx, gy):
    return 0.35 * _wob_lens(gx, gy)


def sea(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = _poly(gx, gy, LAND) + _wob(gx, gy)
    edge = np.maximum.reduce([1.0 - gx, gx - (W + 1.0), 1.0 - gy, gy - (H - 1.0)])
    return np.maximum(land, edge * 3.0)


def plaza_field(P, wp):
    return np.zeros(np.shape(P.gx))


ISLETS = []
#: the Quad's long pool, inside the north walk
LAKES = {"pools": [(49, 30, 4, 2, 0.0, 0.5)]}
DEEP_SHRINK = {"pools": 6.0}
RIVERS = []
FORDS = []
MESAS = []
WOODS = []
BELTS = []
CLEARINGS = [(112, 45, 12, 10), (80, 45, 10, 10), (49, 45, 12, 6), (17, 45, 10, 10)]
CORRUPT_PATCHES = []
BURNED_PATCHES = []
#: the Quad's lawns and the observatory's garden beds
BLUEBELL_PATCHES = [(49, 24, 8, 5), (49, 68, 8, 5), (16, 70, 6, 4)]
#: marble paving through every court; lawn only in the Quad's squares
PAVED_PATCHES = [(112, 45, 13, 30), (80, 45, 12, 30), (49, 45, 6, 8), (17, 45, 11, 28)]
LUSH = 0.0
GRADE = None
DROP = None
GAPS = [("ell", 124, 45, 4, 3)]

ROADS = {
    "avenue":   ([(127, 45), (100, 45), (66, 45), (34, 45), (10, 45)], 3.0),
    "gate_n":   ([(112, 45), (112, 18)], 2.0),
    "gate_s":   ([(112, 45), (112, 72)], 2.0),
    "refect_n": ([(80, 45), (80, 20)], 2.0),
    "refect_s": ([(80, 45), (80, 70)], 2.0),
    "quad_n":   ([(49, 45), (40, 30), (49, 18), (58, 30), (49, 45)], 1.8),
    "quad_s":   ([(49, 45), (40, 60), (49, 72), (58, 60), (49, 45)], 1.8),
    "obs_n":    ([(17, 45), (17, 18)], 2.0),
    "obs_s":    ([(17, 45), (17, 70)], 2.0),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Lowstair's people (tools/build_lenswold_people.py writes their records)
NPC_POSITIONS = {
    "ls_envoy": (87, 43),  # the Horde envoy (29 Nov 2026)
    # the Gate Court
    "ls_porter":          (118, 40),   # Head Porter, the gate's lodge
    "mailbox_ls_porter":  (106, 52),
    # the Refectory Terrace
    "ls_innkeeper":       (76, 22),    # the refectory: the inn
    "pt_low_hearth":      (86, 24),    # cooking and fishing, in the refectory's kitchen
    "ls_provisioner":     (74, 62),    # food and drink
    "ls_trader":          (86, 62),    # goods
    "ls_banker":          (90, 72),    # the vault
    # the Quad
    "ls_provost":         (49, 14),    # Provost Ilane Verrow, at the Provost's hall
    "ls_dean":            (40, 26),    # a dean who wants the Athenaeum left shut
    "ct_lowstair":        (58, 64),    # the class trainer, the lecture hall
    "pt_low_forge":       (40, 64),    # mining and blacksmithing, the artificers' hall
    "pt_low_cloth":       (44, 74),    # tailoring, leatherworking and skinning
    "pt_low_herbs":       (56, 26),    # herbalism and alchemy, the physic garden
    # the Observatory Terrace
    "ls_skiffmaster":     (10, 26),    # the flight point, the skiff dock off the observatory
    "ls_stablemaster":    (9, 30),     # riding and mounts (Kyle, 3 Dec 2026)
    "ls_astronomer":      (24, 22),    # the college astronomer
    "ls_physician":       (12, 64),    # the college physician, the infirmary
    "ls_librarian":       (24, 70),    # the reading room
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
    ("Lowstair", 0, 0, W, H, None),
    ("The Gate Court", 98, 0, 32, H, None),
    ("The Refectory Terrace", 66, 0, 31, H, None),
    ("The Quad", 34, 0, 31, H, None),
    ("The Observatory Terrace", 0, 0, 33, H, None),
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
                             "The Lower College at the foot of the Lenswold, four terraces of white marble climbing "
                             "from the gate to the observatory, still teaching in the Athenaeum's shadow.",
                             "Caelora - The Lenswold", PORTALS, ARRIVALS, NPC_POSITIONS)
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

    # ---- the grand stairs up through each terrace wall, on the avenue
    for x in (97, 65, 33):
        P("ae_grand_stair", x - 2, 45, 5, solid=False, nudge=0, road_ok=True)
    # ---- the Gate Court: the gatehouse in from the slope, the porters' lodge, notice boards, lamps, the fountain
    P("cs_avenue_gatehouse", 124, 36, 7)
    P("cs_keepers_lodge", 118, 30, 7)
    P("cs_note_board", 106, 38, 3)
    P("cs_chalkboard", 106, 56, 3)
    P("cs_tiered_fountain", 112, 60, 4)
    P("ae_lamp_post", 102, 40, 4, solid=False)
    P("ae_lamp_post", 102, 50, 4, solid=False)
    P("ae_bench", 118, 62, 2, solid=False)
    P("ae_supply_crates", 124, 58, 3)
    P("cs_terrace_townhouse", 108, 14, 8)
    P("cs_balcony_townhouse", 116, 76, 8)
    # ---- the Refectory Terrace: the refectory (the inn) north, the market court south, the vault
    P("cs_halcyon_inn", 80, 14, 11)
    P("cs_inn_signpost", 74, 30, 4)
    P("cs_tea_kiosk", 88, 32, 4)
    P("cs_fruit_stall", 72, 56, 3)
    P("cs_crystal_stall", 84, 56, 3)
    P("cs_silk_stall", 76, 66, 3)
    P("cs_town_vault", 90, 78, 6)
    P("ae_kiosk_scrolls", 70, 76, 4)
    # ---- the Quad: the Provost's hall at the top, the lecture hall and the artificers' hall below, the long pool,
    # the physic garden, the old masters' statues
    P("ae_magister_hall", 49, 8, 11)
    P("cs_college_wing", 40, 34, 8)
    P("cs_research_hall", 60, 34, 8)
    P("cs_trainers_hall", 56, 76, 9)
    P("ae_laboratory", 40, 78, 8)
    P("cs_scholar_statue", 44, 45, 4, nudge=0)
    P("cs_scholar_statue", 54, 45, 4, nudge=0)
    P("cs_herb_stall", 60, 22, 3)
    P("cs_marble_planter", 42, 20, 2, solid=False)
    P("ae_lens_bench", 38, 56, 3)
    P("cs_orrery", 49, 60, 5)
    # ---- the Observatory Terrace: the college observatory at the top, the skiff dock beside it, the infirmary, the
    # reading room with its floating books
    P("cs_stargazer_tower", 18, 14, 12)
    P("ae_great_telescope", 26, 30, 7)
    P("ae_astrolabe", 8, 36, 4)
    P("cs_herbalist_house", 10, 74, 7)
    P("ae_archive", 24, 78, 8)
    P("cs_floating_books", 28, 60, 3, solid=False)
    P("ab_lectern", 22, 64, 3)
    P("sk_lantern_pillar", 6, 22, 4, solid=False)
    P("ae_light_fountain", 17, 54, 4)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.2, "breathe": 0.10}
SCREEN_PARTICLES = {"sprites": ["p_wisp_light"], "count": 5, "size": 0.4, "fall": -4, "wind": 6, "sway": 12,
                    "spin": 0}


def generate_lowstair():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
