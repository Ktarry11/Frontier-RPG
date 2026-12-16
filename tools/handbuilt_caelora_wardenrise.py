"""
Hand-built Wardenrise (130x96): the Veyrward March's town, the fortress built into the wall (project doc
claude/caelora_24_48_brief.md).

Kyle, 15 Dec 2026: "A fortress on the wall". Wardenrise isn't behind the wall, it IS the wall at its middle: the
rampart runs straight through the town from north to south, and the only way through it for miles is the Gate Road,
which crosses the town from the east gate to the west gate under the great gatehouse. East of the rampart is the Inner
Ward, the side that faces home: the keep, the barracks, the field hospital, the inn, the yards. West of it is the Outer
Ward, the side that faces Vyr'kesh: the muster ground, the armoury, the ballista works, and the west gate, which opens
onto the Trenches and is shut at dusk.

Bracewell is a slope, Lanternhang a wheel, Kindlewatch rings, Rodhaven canals. Wardenrise is SPLIT DOWN THE MIDDLE.

    the east gate (129,48) <- the March (154,100), from the Supply Yards
    the west gate (0,48)   <- the March (124,100), from the Trenches
    The Inner Ward ........ east: the keep, the barracks, the field hospital, the inn, the stores
    The Rampart ........... the middle: the wall itself, the great gatehouse, the bombard towers on it
    The Outer Ward ........ west: the muster ground, the armoury, the ballista works, the west gate

HARD CONTRACTS (world/portal_manager.py)
  portals  the March (129,48), the east gate; the March (0,48), the west gate
  NPC ids  wr_*: written by tools/build_veyrward_march_people.py from NPC_POSITIONS
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_wardenrise"
NAME = "Wardenrise"
W, H = 130, 96
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (BLD, CSP, SKP)

PORTALS = {(129, 48): "The Veyrward March", (0, 48): "The Veyrward March"}
ARRIVALS = [(124, 48), (5, 48)]
LATER_PORTALS = {}
START = (124, 48)

#: the town's footprint: a long box, its corners knocked off, the ground wobbling only a little at the edge
BOX = (4.0, 6.0, 126.0, 90.0)
#: the rampart, the wall itself, down the middle of town
RAMPART_X = 64.0
RAMPART_HALF = 4.0


def _wob(gx, gy, amp=1.0):
    return amp * (1.0 * _puff(gx, gy, 2.7) + 0.4 * np.sin(0.47 * gx + 0.21 * gy) + 0.3 * np.sin(0.59 * gy - 0.33 * gx))


def land_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    x0, y0, x1, y1 = BOX
    dx = np.maximum(x0 - gx, gx - x1)
    dy = np.maximum(y0 - gy, gy - y1)
    box = np.maximum(dx, dy)
    corner = (np.abs(gx - (x0 + x1) / 2) + np.abs(gy - (y0 + y1) / 2)) - 98.0     # the corners knocked off
    c = np.maximum(box, corner) + 0.9 * _wob(gx, gy)
    # the two gates' approaches run out to the map's edges
    c = np.minimum(c, _seg_dist(gx, gy, [(-4, 48), (10, 48)]) - 4.0)
    c = np.minimum(c, _seg_dist(gx, gy, [(120, 48), (134, 48)]) - 4.0)
    return c


def sea(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = land_raw(gx, gy)
    edge = np.maximum.reduce([-0.5 - gx, gx - (W - 0.5), -0.5 - gy, gy - (H - 1.0)])
    return np.maximum(land, edge * 3.0)


#: the March's dusk
SKY = {"far": "sky_far_dusk", "parallax": 0.30, "drift": 4.0, "wisps": 0.5, "sun": 0.30, "far_tiles": 10,
       "underside": 6.0, "side_drop": 3.4, "side_dark": 0.66, "side_col": (120, 110, 104), "lip_light": 22.0}

RIVERS = []
FORDS = []
LAKES = {}
DEEP_SHRINK = {}

_T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tiles")


def _tile(rel, rec=None):
    return (os.path.join(_T, rel + ".png"), 0.5, rec, None)


EXTRA_MATERIALS = {
    "wr_cobble":  ("wr_cobble", _tile("plaguelands/ground/pl_cobble_road")),                  # the Inner Ward's streets
    "wr_rampart": ("wr_rampart", _tile("caelora/ground/cs_terrace_paving", rec=(34, 0.10, 0.74))),   # the wall
    "wr_muster":  ("wr_muster", _tile("sky/ground/vy_parade_ground_clean", rec=(36, 0.30, 0.98))),  # the muster ground
    "wr_mud":     ("wr_mud", _tile("deadwind/ground/dw_camp_mud", rec=(32, 0.24, 1.28))),                          # the Outer Ward's yards
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P.gx, P.gy
    rd = road_dist(gx, gy)
    on_road = smoothstep(-0.6, 0.6, rd)
    land = 1.0 - smoothstep(-1.5, 0.5, land_raw(gx, gy))
    wall = 1.0 - smoothstep(RAMPART_HALF - 0.5, RAMPART_HALF + 1.0, np.abs(gx - RAMPART_X) + 0.4 * _fbm(gx, gy, 3.1))
    inner = smoothstep(RAMPART_X + 2, RAMPART_X + 6, gx)
    outer = 1.0 - smoothstep(RAMPART_X - 6, RAMPART_X - 2, gx)
    muster = 1.0 - smoothstep(9.0, 14.0, np.hypot((gx - 36) / 1.3, gy - 48) + 3.0 * _fbm(gx, gy, 2.3))
    n = P.noise(6.0, "wr_mix", octaves=2)
    return {
        "wr_rampart": (4.4 * wall * land - 0.4).astype(np.float32),
        "wr_cobble": (3.6 * inner * on_road * land * (1 - wall) - 0.4).astype(np.float32),
        "wr_muster": (3.6 * outer * muster * land * (1 - wall) - 0.5).astype(np.float32),
        "wr_mud": (3.0 * outer * (1 - muster) * smoothstep(0.55, 0.7, n) * land * (1 - wall) - 1.1).astype(np.float32),
    }


ISLETS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(122, 48, 5, 4), (8, 48, 5, 4), (36, 48, 10, 8)]
CORRUPT_PATCHES = []
BURNED_PATCHES = [(22, 30, 3, 2)]
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
LUSH = 0.0
DARK_SUPPRESS = 0.6
GRADE = (0.90, 1.00)
DROP = None
GAPS = [("ell", 126, 48, 4, 3), ("ell", 3, 48, 4, 3)]

ROADS = {
    "gate_road": ([(0, 48), (20, 48), (40, 48), (64, 48), (90, 48), (110, 48), (129, 48)], 2.6),
    "inner_n":   ([(90, 48), (94, 34), (100, 26), (106, 22)], 2.0),          # up to the keep
    "inner_s":   ([(90, 48), (92, 62), (96, 74), (100, 82)], 2.0),          # down to the hospital and the stores
    "inner_e":   ([(110, 48), (112, 30)], 1.6),
    "outer_n":   ([(40, 48), (34, 34), (26, 22)], 1.8),                     # the armoury
    "outer_s":   ([(40, 48), (34, 62), (26, 74)], 1.8),                     # the ballista works
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Wardenrise's people (tools/build_veyrward_march_people.py writes their records)
NPC_POSITIONS = {
    # the Inner Ward
    "wr_gatewarden_e":    (120, 44),   # keeps the east gate
    "wr_commander":       (100, 24),   # the Warden-Commander, at the keep's door
    "wr_adjutant":        (108, 26),   # the commander's adjutant, who does the paperwork nobody else will
    "mailbox_wr":         (94, 44),
    "wr_innkeeper":       (110, 66),   # the inn
    "pt_wardenrise_cook": (104, 74),   # cooking and fishing
    "pt_wardenrise_herbs": (88, 80),   # herbalism and alchemy, the field hospital's garden
    "wr_surgeon":         (92, 70),    # the field hospital's surgeon
    "wr_provisioner":     (78, 56),
    "wr_smith":           (78, 40),
    "wr_skymaster":       (120, 30),   # the skiffs and the flight point
    "wr_earthborn":       (98, 60),    # an Earthborn soldier who signed up
    # the Rampart
    "wr_wallwarden":      (70, 40),    # keeps the wall and the gatehouse
    # the Outer Ward
    "wr_trainer":         (40, 40),    # the muster ground's drillmaster (the class trainer)
    "wr_ballista_master": (30, 66),    # the ballista works
    "wr_armourer":        (30, 30),    # the armoury
    "wr_gatewarden_w":    (14, 44),    # keeps the west gate, and shuts it at dusk
    "wr_veyr_prisoner":   (48, 70),    # a Veyr prisoner in the stockade
}
RECRUIT_SPOTS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [("Wardenrise", 0, 0, W, H, None),
            ("The Inner Ward", 70, 0, 60, H, None),
            ("The Outer Ward", 0, 0, 58, H, None),
            ("The Rampart", 58, 0, 12, H, None)]


def drop_mask(L=None):
    ys, xs = np.mgrid[0:H, 0:W]
    return sea(xs + 0.5, ys + 0.5) > 0


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def raise_the_wall(L):
    """The rampart blocks: everything on it is wall, apart from the gatehouse's passage on the Gate Road."""
    z = L.z
    for y in range(H):
        if abs(y - 48) <= 3:
            continue
        for x in range(int(RAMPART_X - RAMPART_HALF + 1), int(RAMPART_X + RAMPART_HALF)):
            if z.is_walkable(x, y):
                z.set_tile(x, y, "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The fortress at the middle of the March's wall: the rampart runs straight through "
                             "town, the Gate Road crosses it under the great gatehouse, home to the east and "
                             "Vyr'kesh to the west.",
                             "Caelora - The Veyrward March", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    raise_the_wall(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.seal_unreachable(L, START)
    E.register_subzones(L, SUBZONES)
    L.z.is_town = True
    return L


_PROP_INDEX = {}


def _dir(name):
    for d in _DIRS:
        if os.path.exists(f"{d}{name}.png"):
            return d
    if not _PROP_INDEX:
        import glob
        for path in glob.glob("assets/tiles/*/props/*.png"):
            _PROP_INDEX.setdefault(os.path.basename(path)[:-4], os.path.dirname(path) + "/")
    if name in _PROP_INDEX:
        return _PROP_INDEX[name]
    raise FileNotFoundError(name)


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    # ---- the Rampart: the great gatehouse over the Gate Road, the wall's towers up and down its length
    #      (drawn over the rampart, which blocks by itself: raise_the_wall)
    def D(n, x, y, h):
        L.deco(n, x, y, h, path_dir=_dir(n))
    for y in (8, 23, 37, 59, 73, 88):
        D("ae_fortress_wall", 64, y, 9)
    for y in (16, 30, 66, 80):
        D("ae_bombard_tower", 64, y, 12)
    D("ae_fortress_gate", 64, 52, 14)          # its doorway over the Gate Road
    # ---- the Inner Ward: the keep, the barracks, the field hospital, the inn, the stores, the skiff landing
    P("ae_fortress_keep", 106, 18, 15)
    P("ae_barracks", 82, 22, 11)
    P("ae_barracks", 116, 72, 11)
    P("lh_field_hospital", 82, 74, 10)
    P("cs_halcyon_inn", 112, 60, 12)
    P("tb_cookhouse", 100, 76, 9)
    P("cs_general_store", 80, 62, 9)
    P("ae_forge", 80, 34, 10)
    P("cs_sky_roost", 120, 22, 9)
    P("ae_guard_post", 120, 42, 7)
    P("ae_banner", 90, 42, 6)
    P("ae_banner", 90, 54, 6)
    P("tb_herb_garden", 92, 86, 5)
    P("ae_crystal_crates", 106, 40, 3)
    # ---- the Outer Ward: the muster ground, the armoury, the ballista works, the stockade, the west gate
    P("fm_armoury", 24, 18, 10)
    P("orc_siege_workshop", 22, 78, 11)
    P("kh_siege_platform", 40, 76, 6)
    P("kh_siege_platform", 46, 22, 6)
    P("ae_trainers_hall", 44, 32, 10)
    P("ae_soldier_tent", 16, 30, 5)
    P("ae_soldier_tent", 16, 64, 5)
    P("fw_stake_barricade", 50, 74, 4)
    P("ff_barricade", 54, 66, 3)
    P("ae_guard_post", 10, 40, 7)
    P("ae_sigil_banner", 36, 60, 6)
    P("ae_wall_tower", 6, 22, 10)
    P("ae_wall_tower", 6, 74, 10)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


SCREEN_LIGHT = {"layer": "light_dusk", "strength": 0.14, "breathe": 0.05}
SCREEN_PARTICLES = {"sprites": ["p_ash", "p_smoke_grey"], "count": 5, "size": 0.4, "fall": 4, "wind": 14,
                    "sway": 6, "spin": 10}


def generate_wardenrise():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
