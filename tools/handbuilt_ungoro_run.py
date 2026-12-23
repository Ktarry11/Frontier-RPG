"""
Hand-built Terror Run (200x170), levels 50-52: the west of the Un'Goro Crater (docs/ungoro_brief.md). The jungle gives
way to a piece of Montana from sixty-six million years ago: a flat river plain with herds on it.

THE NURSERY (redrawn 23 Dec 2026). The whole plain's nests. They're bowls of mud as wide as a house, they're all the same,
and there's one body length between each and the next, because that's how close you can get to your neighbour before she
stands on you. There are fifty of them. They came through with somebody sitting on every one of them. From the crags it looks
like the ground's been struck with a hammer, over and over, by someone being very careful.

    The Basin road ....... east edge (197,92)
    The Golakka Springs .. the north-east (120-168, 26-70): hot pools on white stone
    Hell Creek ........... the plain in the west and south (12-126, 78-160), its river running south through it
    The Seam ............. where the two kinds of ground meet, all the way round the plain
    Cutbank Camp ......... (108,112): the scientists' camp, on the plain's edge
    The Duchess's Ground . the south-west of the plain (44,132)
    The Second Pylon ..... (26,104): on the plain's far side, and busy
    The Rookery .......... the north-west crags (60,34)
    The Old Way Down ..... the west rim (8,42): into the Understory
    The Steaming Hollow .. the north rim (120,10): a cave behind the springs
    The south road ....... (150,167): on to Fire Plume Ridge

HARD CONTRACTS (world/portal_manager.py)
  (197, 92)  <-> The Lakkari Basin
  (150, 167) <-> Fire Plume Ridge
  (8, 42)    <-> The Understory
  (120, 10)  <-> The Steaming Hollow
"""
import sys

import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module, thin
from tools import ungoro_kit as K

BAKED_DIR = "assets/tiles/ungoro/baked_run"
NAME = "The Terror Run"
W, H = 200, 170

DOORS = {(197, 92): ("The Lakkari Basin", (193, 92)), (150, 167): ("Fire Plume Ridge", (150, 163)),
         (8, 42): ("The Understory", (12, 45)), (120, 10): ("The Steaming Hollow", (120, 14))}
BUILT = {"The Lakkari Basin", "Fire Plume Ridge", "The Understory", "The Steaming Hollow"}
PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest in BUILT}
ARRIVALS = [a for _xy, (dest, a) in DOORS.items() if dest in BUILT]
LATER_PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest not in BUILT}
START = (193, 92)

ROADS = {
    # in from the Basin, along the plain's north side, and up to the old way down
    "run": ([(198, 92), (180, 90), (160, 84), (140, 86), (118, 92), (98, 94), (74, 90), (50, 78), (30, 62), (12, 45)], 3.0),
    # south to the Ridge
    "south": ([(118, 92), (126, 112), (140, 132), (150, 150), (150, 166)], 3.0),
    # up to the hot springs and the cave behind them
    "springs": ([(160, 84), (158, 66), (150, 48), (136, 36), (124, 24), (120, 13)], 2.4),
    # the game trail round the plain, worn by something large
    "trail": ([(74, 90), (56, 106), (44, 126), (58, 146), (86, 146), (110, 138), (128, 116)], 2.6),
    "pylon": ([(56, 106), (40, 104), (28, 106)], 2.2),
    "rookery": ([(50, 78), (58, 60), (62, 44)], 2.0),
}
RIVERS = [  # Hell Creek: a slow brown river across the plain
    ([(108, 40), (96, 58), (90, 78), (84, 104), (92, 126), (88, 148), (80, 169)], 3.4, 1.5),
]
FORDS = [(88, 92, 6), (88, 146, 6)]

POOLS = [(142, 60, 8, 5, 0.2, 0.5), (166, 46, 6, 5, 0, 1.4), (134, 48, 4, 3, 0, 2.2), (170, 66, 5, 4, 0, 0.8),
         (150, 30, 6, 4, 0, 1.9)]
LAKES = {"springs": POOLS, "oxbow": [(68, 120, 6, 3, 0.5, 0.4), (112, 152, 6, 4, 0, 1.3)]}
DEEP_SHRINK = {"springs": 2.0, "oxbow": 2.0}
MOON_POOLS = [(cx, cy, max(rx, ry) + 4) for (cx, cy, rx, ry, _r, _p) in POOLS]

#: the plain itself, two overlapping ovals: (cx, cy, rx, ry)
PLAIN = [(66, 122, 56, 40), (104, 126, 30, 32)]

MESAS = [
    (44, 28, 12, 8, 0), (76, 26, 10, 8, 0), (60, 18, 16, 8, 0),       # the Rookery's crags
    (180, 34, 10, 12, 0), (120, 62, 7, 5, 0), (184, 126, 10, 14, 0),
    (22, 82, 7, 6, 0), (170, 142, 8, 7, 0),
]
RIDGES = [([(104, 20), (98, 32), (100, 44)], 2.4), ([(170, 104), (164, 116), (170, 128)], 2.4)]
WOODS = [
    (182, 72, 8, 7, 0, 0.6), (140, 104, 6, 6, 0, 1.4), (156, 118, 7, 7, 0, 0.3), (78, 62, 8, 7, 0, 2.1),
    (30, 46, 7, 6, 0, 0.9), (118, 78, 6, 5, 0, 1.7), (176, 158, 12, 7, 0, 0.5), (132, 152, 7, 6, 0, 1.2),
    (188, 108, 7, 6, 0, 2.6), (106, 70, 6, 6, 0, 0.1),
]
BELTS = [([(158, 162), (180, 163), (200, 160)], 5.0)]
CLEARINGS = [(192, 92, 8, 6), (150, 160, 8, 7), (12, 45, 8, 6), (120, 16, 8, 6), (108, 112, 9, 7), (26, 106, 9, 7),
             (62, 42, 9, 6), (44, 132, 12, 9), (66, 122, 40, 28), (100, 128, 22, 22)]
CORRUPT_PATCHES = []
BURNED_PATCHES = []
BLUEBELL_PATCHES = [(52, 120, 9, 6), (98, 134, 8, 6), (74, 138, 8, 5)]
PAVED_PATCHES = [(26, 106, 6, 4)]
LUSH = 0.9
LIFT = (1.06, 1.16)
GAPS = [("ell", 195, 92, 7, 6), ("ell", 150, 165, 7, 7), ("ell", 11, 44, 6, 5), ("ell", 120, 13, 6, 5),
        ("ell", 26, 106, 8, 6), ("ell", 62, 42, 8, 6), ("ell", 66, 122, 38, 28), ("ell", 80, 166, 6, 6)]
S = Shapes(W, H, 111)
_CLEAR_ = S.many([S.stroke(p, w + 1.0) for p, w in ROADS.values()] + [S.stroke(RIVERS[0][0], 9.5)] + [S.ell(x, y, rx, ry, seed=2) for (x, y, rx, ry) in ((108, 112, 10, 8), (26, 106, 11, 9), (68, 120, 9, 6), (112, 152, 9, 7), (150, 160, 10, 8), (54, 116, 4, 3), (76, 142, 4, 3))])
_GROUND = S.poly([(12, 92), (40, 84), (68, 96), (104, 98), (126, 104), (140, 122), (138, 146), (134, 166), (60, 168), (18, 164), (8, 130)], 2.0, seed=3)
#: one body length apart
SITES = [(x, y) for x, y in S.scatter(12, 86, 136, 166, 9.4, seed=4, jitter=0.10) if _GROUND(np.array([x]), np.array([y]))[0] > 1.0 and _CLEAR_(np.array([x]), np.array([y]))[0] < -3.4]
NESTS = S.many([S.ell(x, y, 3.7, 3.1, 0, 0.35, seed=5 + i % 9) for i, (x, y) in enumerate(SITES)])
BOWLS = S.many([S.ell(x, y, 2.1, 1.7, 0, 0.25, seed=6 + i % 9) for i, (x, y) in enumerate(SITES)])

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, mesas=MESAS, ridges=RIDGES,
              woods=WOODS, belts=BELTS, clearings=CLEARINGS, rim={"east": 4},
              rock_rim={"north": 8, "west": 7, "south": 5}, gaps=GAPS, fords=FORDS, thicket=(0.76, 10.0, 0.6), clear=NESTS.grow(2.0))

NPC_POSITIONS = {
    "ugr_camp_lead": (110, 114),         # Cutbank Camp: runs it
    "ugr_herd_watcher": (102, 112),      # counts the herds
    "ugr_camp_guard": (116, 112),        # a tauren who keeps the camp in one piece
    "ugr_springs_healer": (156, 74),     # a troll who swears by the springs
}
CAVES = {(8, 42): ("ent_runed_waygate", 8, 8), (120, 10): ("ent_jungle_waterfall_cave", 9, 9)}
SUBZONES = [
    ("Hell Creek", 10, 78, 118, 84, None),
    ("The Golakka Springs", 122, 22, 58, 52, None),
    ("The Rookery", 34, 10, 58, 46, None),
    ("The Duchess's Ground", 28, 116, 36, 34, None),
    ("Cutbank Camp", 98, 102, 22, 20, None),
    ("The Second Pylon", 14, 94, 26, 24, None),
    ("The Old Way Down", 2, 32, 24, 24, None),
]
NO_TREES = [(192, 92, 7, 6), (150, 161, 7, 6), (12, 45, 7, 6), (120, 16, 7, 6), (108, 112, 8, 6), (26, 106, 9, 7),
            (62, 42, 9, 6), (66, 122, 50, 34), (104, 126, 24, 26)] \
    + [(cx, cy, rx + 4, ry + 4) for (cx, cy, rx, ry, _r, _p) in POOLS]
CHEST_SPOTS = [(170, 80), (176, 54), (130, 22), (106, 52), (40, 58), (36, 92), (24, 138), (60, 154), (120, 128),
               (162, 130), (72, 106), (142, 76)]


def _plain(P):
    return np.maximum.reduce([K.ell(P, cx, cy, rx, ry, 0.88, 1.0) for (cx, cy, rx, ry) in PLAIN])


def satyr_field(P, wp):
    """Trodden ground: the camp, and where the Duchess sleeps."""
    return np.maximum(P.blob(108, 112, 6, 4, 0.6, wp), P.blob(44, 132, 7, 5, 0.6, wp))


_G = K.T
EXTRA_MATERIALS = {
    "ug_prairie": ("ug_prairie", (_G + "feralas/ground/fe_lush_grass.png", 0.5, None, None)),
    "ug_meadow":  ("ug_meadow", (_G + "feralas/ground/fe_highland_meadow.png", 0.5, None, None)),
    "ug_sedge":   ("ug_sedge", (_G + "feralas/ground/fe_marsh_grass.png", 0.5, None, None)),
    "ug_silt":    ("ug_silt", (_G + "stranglethorn/materials/stv_mud.png", 0.5, None, None)),
    "ug_trav":    ("ug_trav", (_G + "caelora/ground/cs_travertine.png", 0.5, None, None)),
    "ug_vines":   ("ug_vine_ground", (_G + "stranglethorn/materials/stv_vine_ground.png", 0.5, None, None)),
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    k = smoothstep(-0.4, -2.0, road_dist(P.gx, P.gy))
    pl = _plain(P)
    seam = (4.0 * pl * (1 - pl)).clip(0, 1)                    # the ring where one world's ground stops
    n = lambda s, key: P.noise(s, key, octaves=3)                                    # noqa: E731
    pools = np.maximum.reduce([K.ell(P, cx, cy, rx + 4.5, ry + 4.5, 0.6, 1.0) for (cx, cy, rx, ry, _r, _p) in POOLS])
    return {
        "ug_prairie": (2.6 * pl * k - 0.45).astype(np.float32),
        "ug_meadow":  (3.4 * pl * smoothstep(0.50, 0.66, n(13, "ug_mw")) * k - 0.45).astype(np.float32),
        "ug_sedge":   (3.4 * pl * smoothstep(0.54, 0.68, n(10, "ug_sg")) * k - 0.45).astype(np.float32),
        "ug_silt":    (3.2 * seam * smoothstep(0.30, 0.55, n(5, "ug_sl")) * k - 0.45).astype(np.float32),
        "ug_trav":    (2.0 * pools * (0.7 + 0.3 * smoothstep(0.3, 0.6, n(4, "ug_tv"))) - 0.45).astype(np.float32),
        "ug_vines":   (2.0 * smoothstep(0.60, 0.74, n(16, "ug_v2")) * k * (1 - pl) * (1 - pools) - 0.45).astype(np.float32),
    }


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


def dress(L):
    for i, (x, y) in enumerate(SITES):                       # most of them have still got something in
        if i % 5 not in (1, 3):
            L.prop("br_raptor_nest", int(x), int(y) + 1, 3, path_dir="assets/tiles/barrens/props/", solid=False, nudge=0)

    P = K.props(L)
    # ---- the Second Pylon, which has been busy: cleared stone and swept bones
    K.pylon(P, 26, 100)
    P["dp"]("den_leg_bones", 36, 112, 3, solid="core", nudge=5)
    # ---- Cutbank Camp: the scientists, their dig and their crates
    P["b"]("dw_canvas_tent", 104, 108, 5, solid="core", nudge=6)
    P["b"]("generic_tent_b", 114, 108, 5, solid="core", nudge=6)
    P["az"]("az_dig_scaffold", 116, 118, 5, solid="core", nudge=6)
    P["az"]("az_relic_crate", 102, 116, 2, solid="core", nudge=5)
    P["az"]("az_survey_stakes", 98, 108, 4, solid="core", nudge=5)
    # ---- the plain: magnolias and big-leaf trees by the river, standing alone, and what the herds left
    for (n, x, y, h) in (("fe_bigleaf_maple", 76, 108, 8), ("fe_bigleaf_maple", 100, 150, 8), ("fe_bigleaf_maple", 48, 96, 7),
                         ("fe_bigleaf_maple", 104, 130, 8), ("fe_bigleaf_maple", 72, 152, 7), ("fe_bigleaf_maple", 32, 122, 7)):
        P["fe"](n, x, y, h, solid="core", nudge=6)
    for (x, y) in ((62, 112), (82, 134), (96, 118), (54, 150), (36, 146), (112, 126), (66, 98)):
        P["fe"]("fe_flower_shrub", x, y, 3, solid=False, nudge=6)
    for (x, y) in ((78, 120), (94, 138), (78, 96), (84, 158)):
        P["fe"]("fe_reeds", x, y, 3, solid=False, nudge=6)
    P["ds"]("ds_kodo_ribcage", 60, 128, 5, solid="core", nudge=6)
    P["ds"]("ds_kodo_spine", 50, 142, 4, solid="core", nudge=6)
    P["sn"]("sn_rib_bones", 38, 132, 4, solid="core", nudge=6)
    P["stv"]("stv_raptor_nest", 40, 126, 4, solid="core", nudge=6)
    P["fe"]("fe_dead_snag", 28, 128, 6, solid="core", nudge=6)
    # ---- the hot springs
    P["st"]("st_steam_vents", 152, 62, 4, solid="core", nudge=6)
    P["st"]("st_steam_vents", 142, 40, 4, solid="core", nudge=6)
    P["st"]("st_steam_vents", 160, 36, 4, solid="core", nudge=6)
    P["st"]("st_fumarole", 176, 58, 4, solid="core", nudge=6)
    # ---- the Rookery: nests up on the crags' feet
    P["fe"]("fe_hippogryph_nest", 58, 36, 5, solid="core", nudge=6)
    P["fe"]("fe_hippogryph_nest", 70, 40, 5, solid="core", nudge=6)
    P["st"]("st_harpy_nest", 52, 46, 4, solid="core", nudge=6)
    P["stv"]("stv_bone_arch", 66, 50, 5, solid="core", nudge=6)
    # ---- the old way down, and Titan stone either side of it
    P["sk"]("vy_rune_pillar", 18, 38, 6, solid="core", nudge=5)
    P["sk"]("vy_rune_pillar_broken", 16, 52, 5, solid="core", nudge=5)


dress_module(globals(), SPEC, sunk=[(NESTS, -1.3), (BOWLS, 1.9)], rock_h=2.6,
             ground=[("trampled", ("mulgore/ground/mu_camp_earth.png", 0.95, 0.75), NESTS.grow(2.6), 1.0, 2.0), ("mud", ("feralas/ground/fe_river_mud.png", 1.20, 0.9), NESTS, 2.6, 0.5), ("bed", ("feralas/ground/fe_leaf_litter.png", 0.92), BOWLS, 4.0, 0.3)])


def build_layout():
    return K.build(sys.modules[__name__],
                   "The jungle stops in a line, and past it there's grass, and a river, and herds. Somebody's put up a "
                   "sign that says Montana, and nobody's laughing at it.", seed=8221)


def generate_ungoro_run():
    return K.generate(sys.modules[__name__])


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(DOORS), npc=list(NPC_POSITIONS.values()))
