"""
Hand-built Rodhaven (120x110): the Stormbelt's town (project doc claude/caelora_24_48_brief.md).

Kyle, 15 Dec 2026: "Endless thunderstorm": the islands inside a storm that never stops, the Ascendancy's press-gangs in
the crystal mines. Rodhaven is the miners' town, the one place in the storm a person can sleep. Every roof has a
lightning rod, every rod has a copper cable running down into the rock, and the rain has nowhere to go but through
town, so the town was built round it: two canals carry the storm's rain in from the north, meet in the middle and pour
off the island's south edge in a white fall you can hear from anywhere in town. The lamps are lit all day, because the
day never gets brighter than dusk.

Bracewell is a slope, Lanternhang a wheel, Kindlewatch rings round a fire. Rodhaven is a CANAL TOWN: a Y of water
through the middle, streets on both banks, footbridges across.

    the gate (2,22) <- the Stormbelt (174,104), the Breakwater
    The Gate Quay ......... north-west: in off the Breakwater, the warden's post
    The Rodyard ........... north, between the canals: the great grounding rod, the rodmaster's hall
    The West Bank ......... the inn (the Dry Bed), the cookhouse, homes
    The East Bank ......... the market, the smithy, the trainer
    The Spillway .......... south: where the canals pour off the edge, the watermill, the skiff landing

HARD CONTRACTS (world/portal_manager.py)
  portals  the Stormbelt (2,22)
  NPC ids  rh_*: written by tools/build_stormbelt_people.py from NPC_POSITIONS
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_rodhaven"
NAME = "Rodhaven"
W, H = 120, 110
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (BLD, CSP, SKP)

PORTALS = {(2, 22): "The Stormbelt"}
ARRIVALS = [(7, 22)]
LATER_PORTALS = {}
START = (7, 22)

ISLE_C = (60.0, 54.0)
ISLE_R = (55.0, 49.0)


def _wob(gx, gy, amp=1.0):
    return amp * (1.2 * _puff(gx, gy, 2.7) + 0.5 * np.sin(0.47 * gx + 0.21 * gy) + 0.4 * np.sin(0.59 * gy - 0.33 * gx))


def land_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    c = (np.hypot((gx - ISLE_C[0]) / ISLE_R[0], (gy - ISLE_C[1]) / ISLE_R[1]) - 1.0) * min(ISLE_R)
    c = c + 1.4 * _wob(gx, gy)
    return np.minimum(c, _seg_dist(gx, gy, [(-4, 22), (14, 22)]) - 4.0)   # the gate's spit


def sea(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = land_raw(gx, gy)
    edge = np.maximum.reduce([-0.5 - gx, gx - (W - 0.5), -0.5 - gy, gy - (H - 1.0)])
    return np.maximum(land, edge * 3.0)


#: the storm's sky over the town
SKY = {"far": "sky_far_storm", "parallax": 0.30, "drift": 9.0, "wisps": 0.9, "sun": 0.05, "far_tiles": 10,
       "underside": 6.0, "side_drop": 3.4, "side_dark": 0.74, "side_col": (60, 66, 80), "lip_light": 12.0}

# ---------------------------------------------------------------- the canals
WEST_CANAL = [(28, 10), (36, 26), (48, 42), (58, 54)]
EAST_CANAL = [(94, 8), (86, 24), (72, 42), (60, 54)]
TRUNK = [(59, 54), (61, 70), (60, 86), (61, 101), (60, 109)]
RIVERS = [(WEST_CANAL, 2.4, 0.9), (EAST_CANAL, 2.4, 0.9), (TRUNK, 2.8, 1.1)]
#: the footbridges: crossings where the streets go over
FORDS = [(40, 32, 3), (80, 32, 3), (60, 62, 3), (61, 80, 3), (60, 94, 3)]
LAKES = {}
DEEP_SHRINK = {}

_T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tiles")


def _tile(rel, rec=None):
    return (os.path.join(_T, rel + ".png"), 0.5, rec, None)


EXTRA_MATERIALS = {
    "rh_cobble": ("rh_cobble", _tile("caelora/ground/cs_wet_stone")),          # the banks' streets
    "rh_slate":  ("rh_slate", _tile("caelora/ground/cs_blue_slate")),          # the Rodyard's floor
    "rh_quay":   ("rh_quay", _tile("cold_lands/ground/cl_causeway_stones")),   # the canal edges
}


def _canal_dist(gx, gy):
    return np.minimum.reduce([_seg_dist(gx, gy, WEST_CANAL), _seg_dist(gx, gy, EAST_CANAL),
                              _seg_dist(gx, gy, TRUNK)])


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P.gx, P.gy
    rd = road_dist(gx, gy)
    on_road = smoothstep(-0.6, 0.6, rd)
    land = 1.0 - smoothstep(-1.5, 0.5, land_raw(gx, gy))
    cd = _canal_dist(gx, gy)
    quay = (1.0 - smoothstep(3.0, 5.0, cd)) * smoothstep(2.2, 3.2, cd)
    yard = 1.0 - smoothstep(8.0, 13.0, np.hypot(gx - 60, gy - 24) + 1.5 * _fbm(gx, gy, 3.3))
    return {
        "rh_cobble": (3.6 * on_road * land - 0.4).astype(np.float32),
        "rh_quay": (3.8 * quay * land - 0.4).astype(np.float32),
        "rh_slate": (3.4 * yard * (1 - on_road) * land - 0.6).astype(np.float32),
    }


ISLETS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(8, 22, 6, 4), (60, 24, 8, 6)]
CORRUPT_PATCHES = []
BURNED_PATCHES = []
BLUEBELL_PATCHES = []
PAVED_PATCHES = []
LUSH = 0.0
DARK_SUPPRESS = 0.6
GRADE = (0.82, 0.96)
DROP = None
GAPS = [("ell", 4, 22, 4, 3)]

ROADS = {
    "gate":     ([(2, 22), (14, 22), (24, 26), (34, 34)], 2.4),
    "west_n":   ([(34, 34), (40, 32), (46, 30), (54, 26), (60, 22)], 2.0),     # over the west canal to the Rodyard
    "east_n":   ([(60, 22), (66, 26), (74, 30), (80, 32), (88, 36)], 2.0),     # over the east canal
    "west_bank": ([(34, 34), (40, 46), (48, 58), (52, 72), (52, 88), (54, 98)], 2.0),
    "east_bank": ([(88, 36), (80, 48), (72, 58), (68, 72), (68, 88), (66, 98)], 2.0),
    "cross_1":  ([(52, 62), (60, 62), (68, 62)], 1.8),
    "cross_2":  ([(52, 80), (61, 80), (68, 80)], 1.8),
    "spill":    ([(54, 98), (60, 94), (66, 98)], 1.8),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Rodhaven's people (tools/build_stormbelt_people.py writes their records)
NPC_POSITIONS = {
    # the Gate Quay
    "rh_gatewarden":     (16, 26),    # keeps the gate, and the count of who comes in wet
    # the Rodyard
    "rh_rodmaster":      (54, 30),    # keeps the great rod, speaks for the town
    "rh_runaway":        (70, 30),    # got out of the press yards and won't go back
    "mailbox_rh":        (62, 34),
    # the West Bank
    "rh_innkeeper":      (40, 54),    # the Dry Bed
    "pt_rodhaven_cook":  (44, 76),    # cooking and fishing, the canals' eels
    "rh_widow":          (46, 92),    # a miner's widow
    # the East Bank
    "rh_provisioner":    (78, 52),
    "rh_smith":          (78, 66),    # sells the miners' tools and what blades there are
    "rh_trainer":        (76, 84),
    "pt_rodhaven_herbs": (84, 40),    # herbalism and alchemy, what grows in the wet
    # the Spillway
    "rh_skiffwright":    (70, 100),   # the skiffs, launched off the spillway's edge (the flight point)
    "rh_earthborn":      (50, 100),   # an Earthborn engineer who keeps the rods earthed
}
RECRUIT_SPOTS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [("Rodhaven", 0, 0, W, H, None),
            ("The Gate Quay", 0, 10, 30, 26, None),
            ("The Rodyard", 40, 8, 40, 28, None),
            ("The West Bank", 22, 36, 34, 56, None),
            ("The East Bank", 66, 36, 34, 56, None),
            ("The Spillway", 36, 88, 48, 22, None)]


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
                             "The miners' town in the storm: two canals carrying the rain through the middle of town "
                             "and off the island's edge, streets on both banks, a lightning rod on every roof and the "
                             "lamps lit all day.",
                             "Caelora - The Stormbelt", PORTALS, ARRIVALS, NPC_POSITIONS)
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


#: the homes along both banks, every one with its lamps lit: (x, y, kind, height)
HOMES = [
    (30, 46, "tb_home_stone_1_night", 8), (34, 62, "tb_home_stone_3_night", 8), (40, 72, "tb_home_timber_1_night", 8),
    (36, 86, "tb_home_stone_2_night", 8), (24, 74, "tb_home_timber_3_night", 7),
    (90, 50, "tb_home_stone_4_night", 8), (90, 76, "tb_home_stone_1_night", 8), (84, 92, "tb_home_timber_4_night", 8),
    (96, 64, "tb_home_timber_3_night", 7),
]


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    # ---- the Gate Quay: the warden's post, a rod over the gate
    P("tb_gatehouse_night", 22, 40, 9)
    P("cs_storm_rod", 12, 30, 6)
    # ---- the Rodyard: the great grounding rod, the rodmaster's hall, rods all round it
    P("kh_thunder_tower", 60, 20, 16, nudge=1)
    P("tb_town_hall_night", 44, 22, 11)
    P("tb_workshop_night", 76, 22, 9)
    for (x, y) in [(50, 32), (70, 32), (52, 14), (68, 14)]:
        P("cs_storm_rod", x, y, 6, solid=False)
    # ---- the West Bank: the Dry Bed, the cookhouse, homes
    P("ek_village_inn_night", 30, 56, 11)                # the Dry Bed
    P("tb_cookhouse_night", 38, 80, 9)
    # ---- the East Bank: the market, the smithy, the trainer's yard
    P("ek_smithy_forge_night", 84, 70, 10)
    P("tb_sparring_ring_night", 84, 84, 6)
    P("cs_general_store", 86, 54, 9)
    P("tb_herb_garden_night", 92, 40, 5)
    for (x, y, n, h) in HOMES:
        P(n, x, y, h)
    # ---- the Spillway: the watermill on the trunk, the skiff landing, the falls
    P("tb_watermill_night", 46, 102, 9)
    P("cs_sky_roost", 76, 102, 9)
    P("mg_rain_barrel", 66, 92, 3)
    # rods on the banks, all along the canals
    for (x, y) in [(46, 40), (74, 40), (54, 66), (66, 66), (54, 86), (66, 86)]:
        P("cs_storm_rod", x, y, 5, solid=False)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


SCREEN_SHADE = {"layer": "shade_storm_gloom", "strength": 0.24}
SCREEN_PARTICLES = {"sprites": ["p_raindrop", "p_rain_splash"], "count": 11, "size": 0.38, "fall": 28, "wind": 8,
                    "sway": 2, "spin": 0}


def generate_rodhaven():
    L = build_layout()
    register_baked(L.zone)
    L.zone.shade = dict(SCREEN_SHADE)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
