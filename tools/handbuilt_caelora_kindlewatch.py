"""
Hand-built Kindlewatch (128x128): the Stonefallen's town, the thaw camp round the furnace (project doc
claude/caelora_24_48_brief.md).

Kyle, 15 Dec 2026: "A thaw camp", then "make the camp like frostpunk style". So Kindlewatch is a crater of ice with a
fire in the middle. The Kharad lit their old forge-core again when the titan's breath came down, and everyone still
alive on the islands came and built round it, the closest to the heat first. The camp is laid out in rings round the
furnace with streets running out of it like spokes: the warm inner ring holds what the camp can't lose (the
infirmary, the cookhouse, the workshop, the steward's hall, the inn, the furnace crew), houses packed tight on the
middle ring, tents and lean-tos on the outer ring half in the cold, and the ice wall all round it. The wall is
thickest on the north-west, where the Breath comes from, and it's swallowed part of the outer ring already. Steam
pipes run out along the spokes; coal and crystal sit in heaps by the fuel yard. The ground tells you the temperature:
forge plate at the furnace, soot round it, thawed mud on the inner ring, slush on the middle, snow on the outer,
ice at the wall.

    the gate (127,64) <- the Stonefallen (160,112), Kindlewatch Isle
    The Furnace ........... the centre: the Kharad forge-core, the furnace crew, the steam pipes
    The Inner Ring ........ the infirmary, the cookhouse, the workshop, the steward's hall, the Last Coal (the inn), the
                            crew's bunkhouse
    The Middle Ring ....... the houses, packed tight
    The Outer Ring ........ tents and lean-tos, the braziers where the heat runs out, the fuel yard by the gate
    The Ice Wall .......... all round, thickest on the north-west, where the outer ring's been lost

HARD CONTRACTS (world/portal_manager.py)
  portals  the Stonefallen (127,64)
  NPC ids  kw_*: written by tools/build_stonefallen_people.py from NPC_POSITIONS
"""
import math
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_kindlewatch"
NAME = "Kindlewatch"
W, H = 128, 128
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(127, 64): "The Stonefallen"}
ARRIVALS = [(121, 64)]
LATER_PORTALS = {}
START = (121, 64)

C = (64.0, 64.0)
#: the island the camp sits on, and the rings (radii from the furnace)
ISLAND_R = 63.0
FURNACE_R = 10.0          # the forge plate
R1, R2, R3 = 17.0, 30.0, 42.0
WALL_R = 51.0             # where the ice wall starts, before the Breath's bulge
#: the Breath's side: the wall bulges in from the north-west, swallowing the outer ring there
BULGE_ANG = math.radians(-135.0)
BULGE_W = math.radians(42.0)
BULGE_IN = 11.0
#: the six spokes (degrees, screen space: 0 east, 90 south); the gate is east
SPOKES = [0, 60, 120, 180, 240, 300]


def _wob(gx, gy, amp=1.0):
    return amp * (1.0 * _puff(gx, gy, 2.7) + 0.4 * np.sin(0.47 * gx + 0.21 * gy) + 0.4 * np.sin(0.59 * gy - 0.33 * gx))


def _polar(gx, gy):
    dx = np.asarray(gx, float) - C[0]
    dy = np.asarray(gy, float) - C[1]
    return np.hypot(dx, dy), np.arctan2(dy, dx)


def _bulge(ang):
    d = np.angle(np.exp(1j * (ang - BULGE_ANG)))
    return BULGE_IN * np.clip(1.0 - (d / BULGE_W) ** 2, 0.0, 1.0)


def wall_r(ang):
    """The ice wall's inner edge at this angle."""
    return WALL_R - _bulge(ang)


def _pt(r, deg):
    a = math.radians(deg)
    return (C[0] + r * math.cos(a), C[1] + r * math.sin(a))


def sea(gx, gy):
    """The drop past the island's rim (the corners): the camp sits in a crater of ice on its own island."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    r, _a = _polar(gx, gy)
    land = r - ISLAND_R + 1.4 * _wob(gx, gy)
    gate = _seg_dist(gx, gy, [(100, 64), (130, 64)]) - 5.0
    return np.minimum(land, gate)


#: the furnace's sky: a hard white sky, the sun low
SKY = {"far": "sky_far_storm", "parallax": 0.30, "drift": 6.0, "wisps": 0.7, "sun": 0.18, "far_tiles": 10,
       "underside": 6.0, "side_drop": 3.4, "side_dark": 0.62, "side_col": (150, 176, 196), "lip_light": 26.0}

# ---------------------------------------------------------------- the ground: the temperature, ring by ring
_T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tiles")


def _tile(rel, rec=None):
    return (os.path.join(_T, rel + ".png"), 0.5, rec, None)


EXTRA_MATERIALS = {
    "kw_plate":  ("kw_plate", _tile("sky/ground/ae_forge_floor")),                 # the forge plate
    "kw_soot":   ("kw_soot", _tile("aspen/materials/asp_char_ground")),            # soot round the furnace
    "kw_mud":    ("kw_mud", _tile("cold_lands/ground/cl_mud_bank")),               # thawed, the inner ring
    "kw_slush":  ("kw_slush", _tile("cold_lands/ground/cl_snow_trampled")),        # the middle ring
    "kw_ice":    ("kw_ice", _tile("cold_lands/ground/cl_glacier_ice")),            # at the wall
    "kw_boards": ("kw_boards", _tile("worldtree/ground/wt_lashed_planks")),        # the outer ring's duckboards
    "kw_coal":   ("kw_coal", _tile("aspen/materials/asp_ash_patch")),              # the fuel yard
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P.gx, P.gy
    r, ang = _polar(gx, gy)
    r = r + 1.6 * _fbm(gx, gy, 2.3)
    rd = road_dist(gx, gy)
    on_road = smoothstep(-0.6, 0.6, rd)          # the painter's road distance is positive on the road
    off = 1.0 - on_road
    n = P.noise(5.0, "kw_mix", octaves=2)
    a = smoothstep(0.42, 0.62, n)
    wr = wall_r(ang)

    def band(lo, hi, soft=2.5):
        return smoothstep(lo - soft, lo + soft, r) * (1.0 - smoothstep(hi - soft, hi + soft, r))

    plate = 1.0 - smoothstep(FURNACE_R - 1.0, FURNACE_R + 1.0, r)
    soot = band(FURNACE_R, R1 - 1.0, 1.5)
    mud = band(R1 - 1.0, R2 - 2.0)
    slush = band(R2 - 2.0, R3 - 1.0)
    ice = smoothstep(wr - 6.0, wr - 1.0, r)
    yx, yy = _pt(47.0, 45)
    yard = 1.0 - smoothstep(4.0, 9.0, np.hypot(gx - yx, gy - yy) + 2.0 * _fbm(gx, gy, 4.1))
    outer_road = on_road * smoothstep(R2 + 2.0, R2 + 5.0, r)
    return {
        "kw_plate": (4.0 * plate - 0.5).astype(np.float32),
        "kw_soot": (3.6 * soot * (0.55 + 0.45 * a) - 0.6).astype(np.float32),
        "kw_mud": (3.4 * mud * off * (0.6 + 0.4 * a) - 0.6).astype(np.float32),
        "kw_slush": (3.2 * slush * off * (0.5 + 0.5 * (1 - a)) - 0.6).astype(np.float32),
        "kw_ice": (3.8 * ice * off - 0.6).astype(np.float32),
        "kw_boards": (3.8 * outer_road * (1 - ice) - 0.6).astype(np.float32),
        "kw_coal": (3.6 * yard * off * (0.5 + 0.5 * a) - 0.6).astype(np.float32),
    }


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(121, 64, 5, 4), (64, 64, 6, 6)]
CORRUPT_PATCHES = []
BURNED_PATCHES = []
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
LUSH = 0.0
DARK_SUPPRESS = 0.8
GRADE = (0.92, 1.02)
DROP = None
#: the gate's cut through the ice wall
GAPS = [("ell", 120, 64, 9, 5)]


def _ring(r, a0, a1, step=15):
    out, a = [], a0
    while a <= a1 + 0.01:
        out.append(_pt(r, a))
        a += step
    return [(round(x, 1), round(y, 1)) for x, y in out]


ROADS = {
    "gate":     ([(127, 64), (112, 64), _pt(R3, 0), _pt(R2, 0), _pt(R1, 0)], 2.6),
    "ring1":    (_ring(R1, 0, 360), 2.2),
    "ring2":    (_ring(R2, 0, 360), 2.0),
    # the outer ring, broken where the ice has taken it on the north-west
    "ring3":    (_ring(R3, -82, 172), 1.8),
    "spoke60":  ([_pt(R1, 60), _pt(R2, 60), _pt(R3, 60)], 2.0),
    "spoke120": ([_pt(R1, 120), _pt(R2, 120), _pt(R3, 120)], 2.0),
    "spoke180": ([_pt(R1, 180), _pt(R2, 180), _pt(R3, 180)], 2.0),
    "spoke240": ([_pt(R1, 240), _pt(R2, 240)], 2.0),          # ends at the middle ring: the ice has the rest
    "spoke300": ([_pt(R1, 300), _pt(R2, 300), _pt(R3, 300)], 2.0),
}


class _Spec(E.Spec):
    def cliff_raw(self, gx, gy):
        """The ice wall: solid past wall_r, all the way round, except the gate's cut (the gaps carve it)."""
        out = super().cliff_raw(gx, gy)
        gx = np.asarray(gx, float)
        gy = np.asarray(gy, float)
        r, ang = _polar(gx, gy)
        wall = r - wall_r(ang) + 1.2 * _wob(gx, gy)
        return np.maximum(out, np.minimum(wall, 9.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

def _npc(r, deg):
    x, y = _pt(r, deg)
    return (int(round(x)), int(round(y)))


#: Kindlewatch's people (tools/build_stonefallen_people.py writes their records)
NPC_POSITIONS = {
    # the Furnace
    "kw_furnace_warden":  (55, 72),        # the Kharad who keeps the forge-core lit
    "kw_stoker":          (78, 65),        # the furnace crew's foreman, an Earthborn
    "kw_kharad_elder":    _npc(12.5, 140), # an old Kharad who sits by the fire and knew Vorgrun when its fires were lit
    "mailbox_kw":         (74, 72),
    # the Inner Ring, each in front of their own door
    "kw_healer":          _npc(20.5, 42),  # the infirmary
    "pt_kindlewatch_cook": _npc(20.5, 102),  # the cookhouse: cooking and fishing
    "kw_tinker":          _npc(20.5, 138), # the workshop: keeps the pipes and the heaters going (repairs, the trader)
    "kw_steward":         _npc(20.5, 222), # the steward's hall: rations the fuel, keeps the camp's law
    "kw_innkeeper":       _npc(20.5, 258), # the Last Coal
    "kw_trainer":         _npc(20.5, 318), # the crew's bunkhouse
    # the Middle Ring
    "kw_provisioner":     _npc(36.5, 50),
    "pt_kindlewatch_herbs": _npc(36.5, 190),  # herbalism and alchemy, drying what's left of the herbs over the pipes
    "kw_skiffmaster":     (99, 58),        # the sled-skiffs, by the gate (the flight point)
    # the Outer Ring
    "kw_tentwarden":      _npc(45.0, 122), # speaks for the people in the cold
    "kw_coal_boss":       _npc(45.0, 37),  # runs the fuel yard
    "kw_icewatch":        (46, 30),        # on the ice wall's edge, measuring how far it's come
}
RECRUIT_SPOTS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [("Kindlewatch", 0, 0, W, H, None),
            ("The Furnace", 52, 52, 24, 24, None)]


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
                             "A camp in a crater of ice with a fire in the middle: the giants' old forge lit again, "
                             "streets running out from it like spokes, the houses packed close to the heat, and the "
                             "tents on the outer ring half in the cold.",
                             "Caelora - The Stonefallen", PORTALS, ARRIVALS, NPC_POSITIONS)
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


def _at(r, deg):
    x, y = _pt(r, deg)
    return int(round(x)), int(round(y))


#: the houses on the middle ring, packed between the spokes (angle, kind, height)
HOUSES = [
    (15, "tb_home_frost_1", 9), (35, "ev_home_log_cabin", 8), (80, "tb_cabin", 8), (100, "tb_home_frost_1", 9),
    (140, "ev_home_log_cabin", 8), (160, "tb_home_frost_2", 9), (200, "tb_cabin", 8), (220, "generic_shack_a", 7),
    (262, "tb_home_frost_1", 9), (282, "ev_home_log_cabin", 8), (322, "tb_cabin", 8), (342, "generic_shack_a", 7),
]
#: the tents and lean-tos on the outer ring (none where the ice has taken it)
TENTS = [
    (-70, "tb_first_tent", 6), (-50, "dw_canvas_tent", 6), (-25, "bb_lean_shack", 6), (22, "generic_tent_a", 6),
    (75, "tb_first_tent", 6), (95, "sw_shack_b", 6), (110, "dw_canvas_tent", 6), (135, "tb_first_tent", 6),
    (150, "bb_lean_shack", 6), (165, "generic_tent_a", 6),
]


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 1)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    # ---- the Furnace: the Kharad forge-core, steam pipes out toward the spokes, coal at its mouth, vents round it
    P("kh_forge", 64, 61, 21, nudge=0)
    for (x, y) in [(48, 57), (76, 66), (50, 67)]:
        P("di_steam_pipes", x, y, 6, nudge=1)
    P("kh_ore_pile", 72, 70, 4)
    # the heat pipes run out under the streets: steam where they vent, all the way to the middle ring
    for deg in SPOKES:
        x, y = _at(R1 + 6.5, deg + 9)
        P("st_steam_vents", x, y, 3, solid=False, nudge=2)
    # ---- the Inner Ring: what the camp can't lose
    for (deg, n, h) in [(30, "tb_hunting_lodge", 9), (90, "ev_home_boiler", 9), (150, "di_boiler_works", 9),
                        (210, "tb_home_frost_4", 10), (270, "tb_home_frost_3", 10), (330, "ev_home_cog_shack", 9)]:
        x, y = _at(24.0, deg)                    # the infirmary, the cookhouse, the workshop, the steward's hall,
        P(n, x, y, h, nudge=2)                   # the Last Coal and the crew's bunkhouse
    x, y = _at(21.0, 80)
    P("sn_cook_fire", x, y, 3, solid=False, nudge=2)
    x, y = _at(21.5, 18)
    P("na_barrel_brazier", x, y, 3, nudge=2)
    # ---- the Middle Ring: the houses, packed tight
    for (deg, n, h) in HOUSES:
        x, y = _at(36.5, deg)
        P(n, x, y, h, nudge=2)
    # ---- the Outer Ring: tents and lean-tos, braziers where the heat gives out
    for (deg, n, h) in TENTS:
        x, y = _at(47.0, deg)
        P(n, x, y, h, nudge=2)
    for deg in (-72, -32, 8, 68, 93, 138, 178):
        x, y = _at(44.5, deg)
        P("kh_brazier", x, y, 4, nudge=2)
    # the fuel yard past the outer street, south-east: coal and crystal in heaps, the sleds that haul it
    for (deg, r, n, h) in [(30, 47.5, "kh_ore_pile", 5), (43, 47.5, "kh_ore_pile", 5), (54, 46.5, "ae_crystal_crates", 3),
                           (62, 47.0, "kh_gravity_sled", 4), (36, 45.6, "cs_log_sledge", 3)]:
        x, y = _at(r, deg)
        P(n, x, y, h, nudge=2)
    # the gate: watchtowers either side of the cut, the skiffs' sled by the skiffmaster
    P("tb_watchtower", 110, 58, 9)
    P("tb_watchtower", 110, 71, 9)
    P("st_log_sled", 96, 61, 3, nudge=2)
    # ---- the Ice Wall: the ice taking the north-west, the outer ring's last tents frozen into it
    for (x, y, n, h) in [(30, 44, "ashx_ice_stalagmites", 5), (41, 32, "ud_ice_stalagmites", 4),
                         (24, 56, "ud_ice_stalagmites", 4), (48, 22, "ashx_ice_stalagmites", 5),
                         (34, 50, "mu_pm_torn_tent", 5), (44, 30, "ud_frozen_crate", 2),
                         (28, 66, "ps_snow_boulder", 3), (22, 74, "ps_snow_boulder", 3)]:
        P(n, x, y, h, nudge=2)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


SCREEN_LIGHT = {"layer": "light_ember_underglow", "strength": 0.16, "breathe": 0.10}
SCREEN_PARTICLES = {"sprites": ["p_snowflake", "p_snow_soft"], "count": 7, "size": 0.38, "fall": 9, "wind": 12,
                    "sway": 8, "spin": 20}


def generate_kindlewatch():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
