"""
Hand-built Lakkari Basin (200x170), levels 48-50: the first of the Un'Goro Crater's three outside maps
(docs/ungoro_brief.md). The north and east of the crater, and the crater as it always was: jungle, tar and marsh.

THE BLACK LAKE (redrawn 23 Dec 2026). There were six tar pits. They've met. It's a lake now, half a mile across and black as a
hat, with the jungle standing up to its ankles in the edge of it, and it's still warm. The way over is on the backs of the
things that didn't make it: somebody's laid planks from rib to rib. You can hear it all night. It sounds like someone
very large thinking about it.

    The Slope ............ north-east (186,14): down off the Abyssal Sands
    The Refuge's gate .... north (96,12): Marshal's Refuge, its own map, in under the rim
    The Crater Road ...... from the Slope past the Refuge and south to Fire Plume Ridge (96,167)
    The Lakkari Tar Pits . the east (134-180, 62-116): black pools with bones round them
    The Dripping Seep .... the east rim (188,82): a tar cave
    King Mosh's nest ..... the south-east (176,136)
    The First Pylon ...... the north-west (48,36): the Titans' pylon, lit again
    The Bloodpetal Hollow  between the road and the pylon (76,62)
    The Marshlands ....... the south-west (16-82, 112-156)
    The west road ........ (3,92): on to the Terror Run

HARD CONTRACTS (world/portal_manager.py)
  (186, 14) <-> The Abyssal Sands      its south-west gate (46,157)
  (96, 12)  <-> Marshal's Refuge
  (3, 92)   <-> The Terror Run
  (96, 167) <-> Fire Plume Ridge
  (188, 82) <-> The Dripping Seep
"""
import sys

import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module, thin
from tools import ungoro_kit as K

BAKED_DIR = "assets/tiles/ungoro/baked_basin"
NAME = "The Lakkari Basin"
W, H = 200, 170

DOORS = {(186, 14): ("The Abyssal Sands", (184, 19)), (96, 12): ("Marshal's Refuge", (96, 17)),
         (3, 92): ("The Terror Run", (7, 92)), (96, 167): ("Fire Plume Ridge", (96, 163)),
         (188, 82): ("The Dripping Seep", (185, 85))}
#: the doors whose maps exist; the rest are carved but shut (qa_portals fails a door that leads nowhere)
BUILT = {"The Abyssal Sands", "Marshal's Refuge", "The Terror Run", "Fire Plume Ridge", "The Dripping Seep"}
PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest in BUILT}
ARRIVALS = [a for _xy, (dest, a) in DOORS.items() if dest in BUILT]
LATER_PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest not in BUILT}
START = (184, 19)

ROADS = {
    # down the Slope and west along the top of the crater to the Refuge's gate
    "slope": ([(186, 14), (180, 28), (168, 40), (150, 48), (130, 48), (112, 42), (100, 32), (96, 16)], 3.2),
    # THE CRATER ROAD: south through the middle to Fire Plume Ridge
    "crater": ([(130, 48), (124, 68), (116, 90), (104, 110), (98, 130), (94, 148), (96, 166)], 3.2),
    # west to the Terror Run
    "west": ([(116, 90), (94, 90), (70, 88), (44, 94), (20, 92), (4, 92)], 3.0),
    # round the tar pits, and back to the crater road
    "tar": ([(150, 48), (158, 66), (160, 90), (156, 110), (142, 126), (120, 132), (98, 130)], 2.4),
    # up to the pylon through the Hollow
    "pylon": ([(70, 88), (74, 66), (62, 50), (48, 40)], 2.2),
    # the loop through the marsh
    "marsh": ([(98, 130), (76, 136), (54, 132), (34, 120), (26, 106), (20, 92)], 2.2),
    # animal trails: to the seep, and to the nest
    "seep": ([(160, 90), (172, 86), (185, 85)], 2.0),
    "nest": ([(142, 126), (158, 134), (174, 138)], 2.0),
}
RIVERS = [  # one slow river off the north rim, round the Hollow and down into the marsh
    ([(20, 14), (28, 34), (30, 56), (44, 74), (50, 94), (44, 112), (46, 126)], 3.0, 1.2),
]
FORDS = [(46, 93, 6)]

#: the tar: (cx, cy, rx, ry, rot, phase). These are the "moon pools" of the ground engine, painted as tar
TAR = [(144, 76, 7, 5, 0.2, 0.4), (172, 72, 6, 4, 0, 1.2), (146, 98, 6, 6, 0, 2.0), (172, 102, 7, 5, 0.3, 0.9),
       (138, 112, 5, 3, 0, 1.6), (176, 118, 4, 3, 0, 0.2)]
LAKES = {
    "marsh": [(46, 132, 10, 6, 0.2, 0.7), (68, 146, 9, 5, 0, 1.5), (26, 142, 7, 6, 0, 2.3), (72, 120, 6, 4, 0, 0.3)],
    "tarn": [(128, 24, 5, 3, 0, 1.1)],
}
DEEP_SHRINK = {"marsh": 3.0, "tarn": 1.8}
MOON_POOLS = [(156, 92, 38)]

MESAS = [
    (60, 16, 16, 9, 0), (140, 14, 14, 7, 0),                      # buttresses off the north rim
    (188, 52, 9, 12, 0), (194, 116, 5, 10, 0),                    # and the east rim, either side of the seep
    (118, 148, 8, 6, 0), (88, 64, 6, 4, 0),     # outcrops in the jungle
    (18, 60, 9, 8, 0), (150, 150, 9, 6, 0),
]
RIDGES = [([(166, 24), (156, 34), (142, 36)], 2.6), ([(176, 148), (186, 134), (190, 124)], 2.6)]
WOODS = [
    (110, 68, 7, 9, 0, 0.6), (92, 108, 7, 8, 0, 1.4), (60, 74, 7, 5, 0, 0.2), (78, 30, 9, 8, 0, 2.2),
    (20, 118, 7, 6, 0, 0.9), (60, 106, 8, 5, 0, 1.8),
    (112, 158, 9, 5, 0, 0.5), (76, 156, 10, 5, 0, 1.1), (18, 36, 7, 9, 0, 2.0), (182, 156, 10, 7, 0, 0.7),
]
BELTS = [([(0, 160), (40, 162), (84, 161)], 5.0), ([(110, 162), (150, 163), (200, 160)], 5.0)]
CLEARINGS = [(96, 18, 10, 6), (184, 20, 9, 7), (48, 40, 11, 8), (174, 138, 10, 7), (76, 62, 8, 7), (96, 160, 9, 7),
             (8, 92, 8, 6)]
CORRUPT_PATCHES = []
BURNED_PATCHES = []
BLUEBELL_PATCHES = [(76, 62, 10, 7), (124, 40, 9, 5), (60, 92, 8, 5)]      # the Hollow's flowers, and two more
PAVED_PATCHES = [(48, 40, 6, 4)]                                           # the Titans' stone under the pylon
LUSH = 1.0
LIFT = (1.06, 1.16)          # Stranglethorn's ground is dark at source
NO_FOAM = MOON_POOLS
GAPS = [("ell", 186, 16, 7, 7), ("ell", 96, 14, 7, 6), ("ell", 5, 92, 8, 6), ("ell", 96, 165, 7, 7),
        ("ell", 186, 84, 6, 5), ("ell", 48, 40, 9, 7), ("ell", 174, 138, 8, 6)]
S = Shapes(W, H, 110)
_ROADS_ = S.many([S.stroke(p, w + 3.0) for p, w in ROADS.values()])
_LAKE = S.poly([(130, 72), (138, 64), (150, 60), (166, 62), (178, 70), (180, 84), (178, 98), (182, 112), (176, 122), (164, 124), (150, 122), (136, 118), (128, 108), (134, 96), (130, 84)], 3.0, smooth=True, seed=1)
_ARMS = S.many([S.stroke([(132, 76), (122, 78), (116, 74)], [5, 3, 1.4], 0.8, seed=2), S.stroke([(130, 108), (120, 112), (112, 120)], [6, 4, 1.6], 0.8, seed=3), S.stroke([(166, 122), (166, 130), (158, 138)], [6, 4, 1.6], 0.8, seed=4), S.stroke([(168, 62), (172, 54), (170, 46)], [6, 4, 1.4], 0.8, seed=5)])
#: hard ground out in the middle of it, where the bones stop
ISLES = S.many([S.ell(152, 82, 5, 3.6, 10, 0.9, seed=6), S.ell(168, 108, 5, 4, 0, 0.9, seed=7), S.ell(142, 104, 4, 3, 0, 0.8, seed=8), S.ell(170, 74, 4, 3, 0, 0.8, seed=9)])
_WALKS = [[(159, 78), (152, 82), (140, 88), (126, 90)], [(160, 98), (170, 108), (184, 112)]]
WALKS = S.many([S.stroke(p, 4.8, 1.0, seed=6 + i) for i, p in enumerate(_WALKS)])
TARRED = (_LAKE + _ARMS) - ISLES - WALKS - _ROADS_ - S.ell(186, 84, 8, 6)
SHORE = (_LAKE + _ARMS).grow(2.8)

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, mesas=MESAS, ridges=RIDGES,
              woods=WOODS, belts=BELTS, clearings=CLEARINGS, rim={"west": 4, "south": 4},
              rock_rim={"north": 8, "east": 8}, gaps=GAPS, fords=FORDS, thicket=(0.74, 10.0, 1.7), water=TARRED, water_deep=0.9, clear=SHORE.grow(1.5))

NPC_POSITIONS = {
    "ugb_slope_warden": (178, 26),       # counts people down off the Sands
    "ugb_pylon_watcher": (54, 44),       # a gnome taking the first pylon's readings
    "ugb_tar_puller": (156, 58),         # a goblin crew boss at the top of the tar
}
CAVES = {(188, 82): ("ent_root_cave", 8, 6), (96, 12): ("ent_gate_bamboo", 8, 8)}
SUBZONES = [
    ("The Slope", 164, 6, 34, 36, None),
    ("The Lakkari Tar Pits", 132, 60, 54, 60, None),
    ("The Refuge's Gate", 80, 6, 36, 28, None),
    ("The First Pylon", 32, 26, 34, 28, None),
    ("The Bloodpetal Hollow", 62, 52, 30, 24, None),
    ("The Marshlands", 12, 108, 76, 50, None),
    ("The Great Nest", 158, 122, 40, 34, None),
]
NO_TREES = [(96, 18, 9, 7), (184, 20, 8, 7), (48, 40, 10, 8), (174, 138, 10, 7), (76, 62, 8, 6), (8, 92, 6, 5),
            (96, 161, 7, 6), (185, 86, 6, 5)] + [(cx, cy, rx + 4, ry + 4) for (cx, cy, rx, ry, _r, _p) in TAR]
CHEST_SPOTS = [(150, 30), (170, 58), (182, 96), (152, 88), (164, 146), (122, 140), (60, 142), (16, 130), (30, 78),
               (60, 34), (110, 56), (84, 120)]


def _tar(P):
    return np.maximum.reduce([K.ell(P, cx, cy, rx + 5, ry + 5, 0.55, 1.0) for (cx, cy, rx, ry, _r, _p) in TAR])


def satyr_field(P, wp):
    """Trodden ground: the great nest."""
    return P.blob(174, 138, 7, 5, 0.6, wp)


_G = K.T
EXTRA_MATERIALS = {
    "ug_tarmud":  ("ug_tar_mud", (_G + "ungoro/ground/ug_tar_mud.png", 0.5, None, None)),
    "ug_vines":   ("ug_vine_ground", (_G + "stranglethorn/materials/stv_vine_ground.png", 0.5, None, None)),
    "ug_marsh":   ("ug_marsh_grass", (_G + "feralas/ground/fe_marsh_grass.png", 0.5, None, None)),
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    k = smoothstep(-0.4, -2.2, road_dist(P.gx, P.gy))
    marsh = np.maximum.reduce([K.ell(P, 46, 132, 32, 22), K.ell(P, 70, 140, 20, 16)])
    n = lambda s, key: P.noise(s, key, octaves=3)                                   # noqa: E731
    return {
        "ug_tarmud": (1.9 * _tar(P) * (0.75 + 0.25 * smoothstep(0.3, 0.6, n(4, "ug_t"))) - 0.45).astype(np.float32),
        "ug_vines":  (2.0 * smoothstep(0.60, 0.74, n(16, "ug_v")) * k * (1 - marsh) - 0.45).astype(np.float32),
        "ug_marsh":  (1.75 * marsh * smoothstep(0.32, 0.55, n(8, "ug_m")) * k - 0.45).astype(np.float32),
    }


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


def dress(L):
    P = K.props(L)
    # ---- the Slope: the Sands' last survey stakes at the top of the way down
    P["az"]("az_survey_stakes", 176, 20, 4, solid="core")
    P["b"]("dw_canvas_tent", 168, 32, 5, solid="core", nudge=6)
    P["az"]("az_relic_crate", 176, 36, 2, solid="core")
    # ---- the Refuge's gate
    P["st"]("st_scout_camp", 108, 22, 5, solid="core", nudge=6)
    P["stv"]("stv_stakes", 86, 24, 3, solid="core")
    P["stv"]("stv_stakes", 106, 30, 3, solid="core")
    # ---- the first pylon, and the people who came to look at it
    K.pylon(P, 48, 34)
    P["az"]("az_dig_scaffold", 60, 40, 5, solid="core", nudge=6)
    P["az"]("az_dig_cart", 56, 48, 3, solid="core", nudge=6)
    # ---- the tar pits: what walked in and didn't walk out
    P["sn"]("sn_rib_bones", 154, 80, 4, solid="core", nudge=6)
    P["dp"]("den_leg_bones", 166, 80, 3, solid="core", nudge=6)
    P["ds"]("ds_kodo_ribcage", 163, 101, 5, solid="core", nudge=6)
    P["stv"]("stv_bone_arch", 166, 112, 5, solid="core", nudge=6)
    P["stv"]("stv_tree_dead_giant", 136, 92, 8, solid="core", nudge=6)
    P["stv"]("stv_tree_dead_giant", 180, 78, 8, solid="core", nudge=6)
    P["ds"]("ds_kodo_spine", 146, 116, 4, solid="core", nudge=6)
    P["fe"]("fe_dead_snag", 164, 66, 6, solid="core", nudge=6)
    # ---- the great nest
    P["stv"]("stv_raptor_nest", 174, 138, 4, solid="core")
    P["stv"]("stv_raptor_nest", 182, 142, 3, solid="core")
    P["stv"]("stv_bone_arch", 164, 134, 6, solid="core", nudge=6)
    P["dp"]("den_leg_bones", 170, 144, 3, solid="core", nudge=6)
    # ---- the Bloodpetal Hollow
    for (n, x, y, h) in (("stv_ginger_flower", 70, 58, 3), ("stv_hibiscus", 82, 58, 3), ("stv_bromeliad", 78, 70, 2),
                         ("stv_ginger_flower", 84, 68, 3)):
        P["stv"](n, x, y, h, solid=False, nudge=6)
    P["stv"]("stv_liana_arch", 70, 72, 6, solid=False, road_ok=True)
    # ---- the marsh
    for (x, y) in ((56, 124), (34, 134), (60, 138), (80, 142), (38, 148)):
        P["stv"]("stv_mangrove", x, y, 7, solid="core", nudge=6)
    P["fe"]("fe_reeds", 52, 140, 3, solid=False, nudge=5)
    P["fe"]("fe_reeds", 74, 126, 3, solid=False, nudge=5)
    P["stv"]("stv_lily_pads", 46, 132, 3, solid=False, nudge=5)


dress_module(globals(), SPEC, sunk=[(TARRED, 1.4)], rock_h=2.6,
             ground=[("ooze", ("deadwind/ground/dw_ooze_mud.png", 0.85, 0.7), SHORE, 1.5, 1.6), ("bones", ("mulgore/ground/mu_bone_earth.png", 1.05, 0.7), (WALKS + ISLES + _ROADS_) & SHORE, 2.0, 0.6)],
             floor=[("tarblack", ("deadwind/ground/dw_black_pond.png", 0.66, 0.4), TARRED.grow(-0.2))])


def build_layout():
    return K.build(sys.modules[__name__],
                   "Jungle and black tar at the bottom of a hole too round to be an accident. Something big has been "
                   "using the road.", seed=8201)


def generate_ungoro_basin():
    return K.generate(sys.modules[__name__])


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(DOORS), npc=list(NPC_POSITIONS.values()))
