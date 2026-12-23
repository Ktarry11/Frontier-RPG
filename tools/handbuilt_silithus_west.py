"""
Hand-built The Hivelands (200x170), levels 58-60: the last of Silithus's outside maps (docs/silithus_brief.md).
The hive's own country. It's stopped building for itself and started building what it's seen people build.

THE DRAWING (redrawn 23 Dec 2026). It's drawn us. There's a person scraped into the sand, a hundred and thirty paces from the
top of the head to the feet, so it's either meant for somebody a long way up or it's got no idea what size we are. It's
given them a round head, two legs and six arms. You can see the first two goes at it off to the side. The hive counted
the arms on everybody who came past the Last Camp for a month and it's never worked out which of us was wrong.

    The Salt Road ........ the east edge (197,96)
    The dune road ........ the south edge (142,167)
    The Last Camp ........ (176,92): as far as the Hold's people go
    The Copied Street .... (128,58): the hive has built a town, and it's nearly right
    The Crystal Rows ..... the north (60-100, 18-44)
    The Practice Wall .... (92,104): where it writes
    The Throat ........... (48,66): the way down
    The Shut Gate ........ the south-west (30,140): sealed, and it stays that way

HARD CONTRACTS (world/portal_manager.py)
  (197, 96)  <-> The Salt Road       its west end (3,96)
  (142, 167) <-> The Drowned Dunes   its west road (3,84)
  (48, 66)   <-> the hive's throat
"""
import sys

import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module, thin
from tools import silithus_kit as K

BAKED_DIR = "assets/tiles/silithus/baked_west"
NAME = "The Hivelands"
W, H = 200, 170

DOORS = {(197, 96): ("The Salt Road", (193, 96)), (142, 167): ("The Drowned Dunes", (142, 163)),
         (48, 66): ("The Hive's Throat", (48, 71))}
BUILT = {"The Salt Road", "The Drowned Dunes", "The Hive's Throat"}
PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest in BUILT}
ARRIVALS = [a for _xy, (dest, a) in DOORS.items() if dest in BUILT]
LATER_PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest not in BUILT}
START = (193, 96)

ROADS = {
    "salt": ([(197, 96), (178, 96), (160, 90), (144, 78), (130, 66)], 3.2),
    "south": ([(142, 167), (144, 148), (152, 126), (154, 106), (160, 90)], 2.8),
    # THE COPIED STREET, laid dead straight, which nobody's road is
    "street": ([(144, 62), (112, 62)], 3.4),
    "throat": ([(112, 62), (92, 58), (70, 62), (50, 70)], 2.8),
    "rows": ([(92, 58), (90, 40), (72, 30), (56, 36), (50, 52), (50, 70)], 2.2),
    "wall": ([(154, 106), (128, 112), (104, 108), (84, 112), (66, 124), (46, 136), (32, 142)], 2.6),
    "back": ([(50, 70), (46, 92), (56, 110), (66, 124)], 2.2),
    "cut": ([(112, 62), (108, 84), (104, 108)], 2.0),
}
RIVERS = []
FORDS = []
#: resin, standing in the low places. These are the ground engine's "moon pools"
RESIN = [(28, 100, 6, 4, 0, 0.5), (74, 84, 6, 4, 0, 1.3), (128, 132, 7, 4, 0, 2.1), (112, 26, 5, 4, 0, 0.2),
         (92, 144, 6, 4, 0, 1.7)]
LAKES = {"resin": RESIN}
DEEP_SHRINK = {"resin": 1.6}
MOON_POOLS = [(cx, cy, max(rx, ry) + 4) for (cx, cy, rx, ry, _r, _p) in RESIN]
NO_FOAM = MOON_POOLS
MESAS = [
    (48, 58, 13, 7, 0),                                                      # the rock over the Throat
    (178, 66, 13, 10, 0), (182, 128, 11, 14, 0), (166, 28, 16, 10, 0), (134, 26, 9, 7, 0),
    (20, 44, 9, 12, 0), (30, 16, 12, 7, 0), (140, 104, 6, 5, 0), (30, 78, 7, 5, 0),
     (166, 152, 10, 7, 0), (20, 118, 8, 6, 0), (70, 148, 9, 7, 0), (118, 158, 9, 5, 0),
]
RIDGES = [([(14, 146), (18, 158), (34, 160), (48, 154)], 3.4), ([(78, 18), (90, 20), (98, 28)], 2.2), ([(62, 44), (66, 50), (78, 50)], 2.0)]
WOODS = []
BELTS = []
CLEARINGS = [(192, 96, 8, 6), (176, 94, 11, 7), (142, 163, 7, 7), (128, 62, 22, 12), (74, 34, 20, 12), (94, 106, 14, 9),
             (48, 73, 9, 6), (32, 142, 13, 9)]
CORRUPT_PATCHES = [(48, 76, 32, 26), (74, 34, 30, 20), (94, 106, 26, 16), (36, 134, 26, 22), (112, 124, 22, 16)]
BURNED_PATCHES = []
BLUEBELL_PATCHES = [(180, 96, 12, 8)]
PAVED_PATCHES = [(128, 62, 18, 5), (32, 144, 11, 7)]
LUSH = 0.15
LIFT = (1.06, 0.90)          # duller than the road: nothing out here has been weathered by anybody but the hive
GAPS = [("ell", 195, 96, 7, 6), ("ell", 142, 165, 7, 7), ("ell", 128, 62, 20, 10), ("ell", 74, 34, 17, 9),
        ("ell", 94, 106, 12, 7), ("ell", 48, 71, 7, 5), ("ell", 32, 142, 11, 7)]
S = Shapes(W, H, 107)


def _person(x, y, k, arms, seed, lean=0.0):
    """A person, the way the hive sees one: (x, y) is the middle of the head, k the size, arms the heights the arms come off at."""
    at = lambda u, v: (x + (u + lean * v) * k, y + v * k)                                     # noqa: E731
    out = [S.ring(x, y, 12 * k, 3.0 * k ** 0.5, 0.5, seed=seed), S.stroke([at(0, 13), at(1, 40), at(0, 76)], 3.2 * k ** 0.5, 0.5, seed=seed + 1)]
    for sd in (-1, 1):
        hip, foot = at(0, 75), at(sd * 27, 118)
        out += [S.stroke([hip, at(sd * 16, 94), foot], 3.0 * k ** 0.5, 0.5, seed=seed + 2), S.stroke([foot, at(sd * 37, 119)], 2.8 * k ** 0.5, 0.4, smooth=False, seed=seed + 3)]
        for i, (v, reach, up) in enumerate(arms):
            hand = at(sd * reach, v + up)
            out.append(S.stroke([at(0, v), at(sd * reach * 0.5, v + up * 0.2 - 3), hand], 2.8 * k ** 0.5, 0.5, seed=seed + 4 + i))
            for f in (-1, 0, 1):
                out.append(S.stroke([hand, (hand[0] + sd * (6 - abs(f)) * k, hand[1] + (f * 5 + up * 0.12) * k)], 1.9 * k ** 0.5, 0.3, smooth=False, seed=seed + 5))
    return out


PERSON = S.many(_person(104, 30, 1.0, [(22, 44, -14), (36, 52, 4), (50, 42, 22)], 2))
FIRST_GOES = S.many(_person(28, 92, 0.30, [(20, 60, 0)], 4, 0.10) + _person(172, 118, 0.33, [(18, 30, -10), (34, 14, 8)], 6, -0.06) + [S.stroke([(18, 88), (40, 126)], 1.7, 0.3, smooth=False, seed=9), S.stroke([(162, 114), (186, 154)], 1.8, 0.3, smooth=False, seed=8)])
DRAWN = PERSON + FIRST_GOES

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, mesas=MESAS, ridges=RIDGES,
              woods=WOODS, belts=BELTS, clearings=CLEARINGS, rim={},
              rock_rim={"north": 6, "east": 5, "south": 6, "west": 6}, gaps=GAPS, fords=FORDS, thicket=None)

NPC_POSITIONS = {
    "siw_camp_captain": (178, 92),
    "siw_camp_scholar": (172, 98),       # the blood elf with the notebooks
    "siw_unjoined_guard": (184, 100),
}
CAVES = {(48, 66): ("ent_redrock_crack", 9, 8)}
SUBZONES = [
    ("The Last Camp", 164, 84, 34, 24, None),
    ("The Copied Street", 106, 48, 46, 26, None),
    ("The Crystal Rows", 52, 18, 48, 32, None),
    ("The Practice Wall", 78, 94, 36, 26, None),
    ("The Throat", 32, 54, 34, 30, None),
    ("The Shut Gate", 14, 126, 40, 34, None),
]
NO_TREES = [(192, 96, 8, 6), (176, 94, 11, 7), (142, 163, 6, 6), (128, 62, 22, 12), (74, 34, 20, 12), (94, 106, 14, 9),
            (48, 73, 9, 6), (32, 142, 13, 9)]
CHEST_SPOTS = [(150, 46), (114, 44), (100, 18), (44, 32), (28, 64), (36, 108), (76, 134), (110, 120), (134, 146),
               (166, 134), (168, 110), (116, 98)]

_SF = K.T + "shimmering_flats/materials/"
EXTRA_MATERIALS = {
    "si_hivefloor": ("si_hive_floor", (_SF + "sf_hive_floor.png", 0.5, None, None)),
    "si_chitin":    ("si_chitin_plate", (_SF + "sf_chitin_plate.png", 0.5, None, None)),
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    k = smoothstep(-0.2, -1.6, road_dist(P.gx, P.gy))
    n = lambda s, key: P.noise(s, key, octaves=3)                                   # noqa: E731
    hive = np.maximum.reduce([K.ell(P, cx, cy, rx, ry, 0.55, 1.05) for (cx, cy, rx, ry) in CORRUPT_PATCHES])
    core = np.maximum(K.ell(P, 48, 78, 16, 11), K.ell(P, 94, 104, 12, 7))
    return {
        "si_hivefloor": (1.9 * hive * smoothstep(0.22, 0.50, n(9, "si_h")) * k - 0.45).astype(np.float32),
        "si_chitin":    (2.0 * core * smoothstep(0.44, 0.60, n(5, "si_c")) * k - 0.45).astype(np.float32),
    }


def satyr_field(P, wp):
    """Trodden ground: the Last Camp."""
    return P.blob(176, 94, 9, 6, 0.6, wp)


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


def dress(L):
    P = K.props(L)
    # ---- the Last Camp
    P["b"]("fw_sentinel_tent", 172, 88, 6, solid="core", nudge=6)
    P["b"]("fm_field_tent", 184, 88, 5, solid="core", nudge=6)
    P["b"]("tl_sandbags", 164, 98, 3, solid="core", nudge=6)
    P["sn"]("sn_cook_fire", 178, 101, 2, solid="core", nudge=5)
    P["sn"]("sn_lookout_platform", 166, 82, 7, solid="core", nudge=6)
    # ---- the Copied Street: houses in two exact rows, every one the same house, and all their doors shut
    for x in (112, 122, 132, 142):
        P["si"]("si_mud_house", x, 54, 6, solid="core", nudge=0)
        P["si"]("si_mud_house", x - 10, 73, 6, solid="core", nudge=0)
    P["si"]("si_desert_well", 127, 66, 4, solid="core", nudge=6)
    K.hive(P, (("si_hive_crystal", 104, 50, 5), ("si_hive_crystal", 104, 72, 5), ("sf_resin_growth", 148, 50, 3)))
    # ---- the Crystal Rows
    for i, (x, y) in enumerate(((60, 26), (70, 24), (80, 26), (64, 40), (76, 40), (86, 34))):
        P["si"]("si_hive_crystal_large" if i % 2 else "si_hive_crystal", x, y, 9 if i % 2 else 5, solid="core", nudge=4)
    # ---- the Practice Wall
    K.hive(P, (("si_word_wall", 84, 99, 8), ("si_word_wall", 93, 97, 9), ("si_word_wall", 102, 99, 8),
               ("sf_carapace_heap", 86, 116, 3), ("fe_egg_cluster", 112, 116, 3)))
    # ---- the Throat
    K.hive(P, (("si_hive_chimney", 36, 74, 9), ("si_hive_chimney", 61, 76, 9), ("sf_chitin_spire", 40, 82, 7),
               ("sf_chitin_spire", 56, 84, 7), ("sf_egg_cluster", 34, 86, 3), ("fe_egg_cluster", 62, 88, 3)))
    # ---- the Shut Gate
    P["sf"]("tan_obelisk", 21, 140, 9, solid="core", nudge=4)
    P["sf"]("tan_obelisk", 43, 140, 9, solid="core", nudge=4)
    P["si"]("si_shut_gate", 32, 138, 13, solid="core", nudge=4)
    K.hive(P, (("si_hive_crystal", 26, 150, 6), ("si_hive_crystal", 40, 150, 6)))


dress_module(globals(), SPEC, sunk=[(DRAWN, 1.0), (DRAWN.grow(1.6), -0.4)],
             ground=[("spoil", ("feralas/ground/fe_beach_sand.png", 1.02, 0.9), DRAWN.grow(1.8), 1.7, 0.7), ("scraped", ("deadwind/ground/dw_cracked_earth.png", 0.62), DRAWN, 4.0, 0.3)])


def build_layout():
    return K.build(sys.modules[__name__],
                   "It's very tidy out here. The hive has started keeping its ground the way it thinks we'd like it.", seed=8303)


def generate_silithus_west():
    return K.generate(sys.modules[__name__])


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(DOORS), npc=list(NPC_POSITIONS.values()))
