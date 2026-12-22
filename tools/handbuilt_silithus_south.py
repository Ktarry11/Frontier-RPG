"""
Hand-built The Drowned Dunes (200x170), levels 56-58: the second of Silithus's outside maps (docs/silithus_brief.md).
The piece of the Sahara that came through, still moving. The sand's a different colour here, and so are the stars.

    The dune road ........ the north edge (120,3), down off the Salt Road
    The Caravan .......... (138,44): the Tuareg camp, and the best tea in Kalimdor
    The Long Dunes ....... the east (150-190, 70-140): crest after crest, and a worm under them
    The Buried Town ...... the south-west (58,122): rooftops and one leaning tower. The way in is through a roof
    The Quiet Mounds ..... the north-west (40,44): the hive that left
    The Glass Field ...... (112,112): where the piece landed, and the sand melted
    Second Well .......... (96,64)
    The west road ........ (3,84): to the hives

HARD CONTRACTS (world/portal_manager.py)
  (120, 3)  <-> The Salt Road      its south road (120,167)
  (58, 122) <-> Tin Tamat
  (3, 84)   <-> The Hivelands      its south road (142,167)
"""
import sys

import numpy as np

from tools import ashenvale_engine as E
from tools import silithus_kit as K

BAKED_DIR = "assets/tiles/silithus/baked_south"
NAME = "The Drowned Dunes"
W, H = 200, 170

DOORS = {(120, 3): ("The Salt Road", (120, 7)), (3, 84): ("The Hivelands", (7, 84)),
         (58, 122): ("Tin Tamat", (58, 127))}
BUILT = {"The Salt Road", "The Hivelands", "Tin Tamat"}
PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest in BUILT}
ARRIVALS = [a for _xy, (dest, a) in DOORS.items() if dest in BUILT]
LATER_PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest not in BUILT}
START = (120, 7)

ROADS = {
    "camp": ([(120, 3), (122, 18), (130, 32), (134, 46)], 3.0),
    # the caravan's own road, down through the wells to the town it used to trade with
    "town": ([(134, 46), (116, 56), (98, 68), (86, 86), (74, 106), (62, 124), (58, 128)], 2.8),
    "west": ([(98, 68), (74, 68), (48, 76), (24, 84), (4, 84)], 2.8),
    "mounds": ([(74, 68), (62, 54), (44, 48)], 2.2),
    "dunes": ([(134, 46), (156, 58), (170, 80), (172, 106), (160, 128), (138, 140), (112, 142), (84, 138), (62, 130)], 2.2),
    "glass": ([(86, 86), (102, 98), (118, 108), (142, 110), (172, 106)], 2.0),
}
RIVERS = []
FORDS = []
LAKES = {"well": [(94, 60, 3.4, 2.2, 0, 1.1)]}
DEEP_SHRINK = {"well": 1.2}
MOON_POOLS = []
NO_FOAM = [(94, 60, 8)]
#: sandstone, worn low, coming up through the dunes
MESAS = [
    (92, 24, 13, 9, 0), (158, 22, 15, 9, 0), (18, 20, 9, 9, 0), (70, 14, 8, 6, 0),
    (184, 60, 8, 9, 0), (152, 84, 8, 6, 0), (186, 134, 7, 11, 0), (118, 82, 7, 5, 0),
    (24, 112, 10, 9, 0), (54, 96, 7, 5, 0), (96, 122, 7, 5, 0), (142, 126, 7, 5, 0),
    (30, 148, 11, 8, 0), (122, 158, 14, 6, 0), (168, 152, 10, 7, 0),
]
#: the dunes' crests, too steep to climb on the lee side
RIDGES = [([(148, 70), (160, 74), (164, 86)], 1.9), ([(176, 86), (184, 96), (182, 110)], 1.9),
          ([(148, 98), (158, 98), (164, 104)], 1.6), ([(146, 118), (154, 114), (164, 116)], 1.6),
          ([(70, 84), (62, 88), (52, 86)], 1.8), ([(104, 38), (112, 44), (114, 50)], 1.8),
          ([(28, 62), (36, 66), (46, 64)], 1.7)]
WOODS = []
BELTS = []
CLEARINGS = [(120, 8, 7, 6), (138, 46, 16, 11), (40, 44, 17, 13), (60, 124, 19, 14), (112, 108, 14, 9), (95, 62, 10, 7),
             (8, 84, 8, 6)]
CORRUPT_PATCHES = [(40, 44, 14, 10)]
BURNED_PATCHES = []
BLUEBELL_PATCHES = [(95, 62, 11, 7), (138, 46, 9, 6)]
PAVED_PATCHES = [(60, 126, 15, 10)]                    # the tops of the town's streets
LUSH = 0.2
LIFT = (1.12, 1.26)
GAPS = [("ell", 120, 5, 7, 7), ("ell", 138, 46, 14, 9), ("ell", 40, 44, 15, 11), ("ell", 60, 124, 16, 12),
        ("ell", 112, 108, 11, 7), ("ell", 5, 84, 8, 6)]
SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, mesas=MESAS, ridges=RIDGES,
              woods=WOODS, belts=BELTS, clearings=CLEARINGS, rim={},
              rock_rim={"north": 6, "east": 5, "south": 6, "west": 5}, gaps=GAPS, fords=FORDS, thicket=None)

NPC_POSITIONS = {
    "sis_caravan_leader": (136, 40),
    "sis_salt_trader": (146, 46),
    "sis_smith": (128, 44),
    "sis_tea_man": (138, 50),
    "sis_guide": (150, 40),
    "sis_unjoined_speaker": (42, 48),
    "sis_unjoined_keeper": (34, 44),
    "sis_schoolteacher": (68, 132),      # got out of the town, and goes back to its edge every day
}
CAVES = {}
SUBZONES = [
    ("The Caravan", 120, 32, 38, 28, None),
    ("The Quiet Mounds", 20, 28, 42, 34, None),
    ("The Buried Town's Roofs", 38, 106, 44, 38, None),
    ("The Glass Field", 96, 96, 34, 26, None),
    ("The Long Dunes", 144, 62, 50, 90, None),
    ("Second Well", 82, 52, 28, 22, None),
]
NO_TREES = [(120, 8, 6, 6), (138, 46, 16, 11), (40, 44, 17, 13), (60, 124, 18, 14), (112, 108, 15, 10), (8, 84, 7, 5)]
CHEST_SPOTS = [(178, 72), (180, 124), (150, 140), (104, 130), (44, 134), (30, 96), (24, 40), (76, 40), (108, 24),
               (172, 42), (132, 96), (82, 150)]

_SF = K.T + "shimmering_flats/materials/"
EXTRA_MATERIALS = {
    "si_ripple": ("si_dune_ripple", (_SF + "tan_dune_ripple.png", 0.5, None, None)),
    "si_glass":  ("si_salt_glazed", (_SF + "sf_salt_glazed.png", 0.5, None, None)),
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    k = smoothstep(-0.4, -2.0, road_dist(P.gx, P.gy))
    n = lambda s, key: P.noise(s, key, octaves=3)                                   # noqa: E731
    glass = 1.0 - smoothstep(0.55, 1.05, np.hypot((P.gx - 112) / 14, (P.gy - 108) / 9)
                             + 0.9 * (P.noise(7, "si_g0", octaves=3) - 0.5))
    clear = (1 - K.ell(P, 40, 44, 15, 11)) * (1 - K.ell(P, 138, 46, 12, 8)) * (1 - glass)
    return {
        "si_ripple": (1.9 * smoothstep(0.36, 0.56, n(16, "si_r")) * k * clear - 0.45).astype(np.float32),
        "si_glass":  (2.1 * glass * smoothstep(0.30, 0.52, n(5, "si_g")) - 0.45).astype(np.float32),
    }


def satyr_field(P, wp):
    """Trodden ground: the camp."""
    return P.blob(138, 46, 11, 7, 0.6, wp)


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


def dress(L):
    P = K.props(L)
    # ---- the Caravan
    for (n, x, y, h) in (("si_tent_large", 130, 38, 7), ("si_tent_large", 144, 36, 7), ("si_tent_market", 147, 45, 6),
                         ("si_tent_small", 126, 52, 5), ("si_tent_small", 152, 52, 5), ("si_tea_fire", 138, 47, 2),
                         ("si_rug_cushions", 134, 49, 2), ("si_water_skins", 132, 55, 4), ("si_camel_saddle", 142, 54, 3),
                         ("si_camel_resting", 122, 44, 4), ("si_camel_resting", 124, 36, 4), ("si_salt_stack", 154, 44, 3),
                         ("si_salt_sledge", 146, 57, 3)):
        P["si"](n, x, y, h, solid="core", nudge=6)
    # ---- Second Well
    P["si"]("si_desert_well", 101, 62, 4, solid="core", nudge=6)
    for (x, y) in ((87, 56), (100, 55), (89, 68)):
        P["si"]("si_date_palm", x, y, 7, solid="core", nudge=6)
    # ---- the Quiet Mounds: white where the hive's are black, with the doors swept and nothing dead outside
    for (x, y, h) in ((32, 38, 6), (48, 38, 6), (28, 50, 5), (51, 54, 5), (40, 33, 5)):
        P["si"]("si_unjoined_mound", x, y, h, solid="core", nudge=6)
    P["si"]("si_water_skins", 37, 53, 4, solid="core", nudge=6)
    P["sn"]("sn_stone_pile", 46, 56, 2, solid="core", nudge=6)
    # ---- the Buried Town's roofs, and the one tower that still shows
    for (n, x, y, h) in (("si_buried_tower", 70, 112, 9), ("si_buried_roof", 46, 114, 6), ("si_buried_roof", 74, 126, 6),
                         ("si_buried_roof", 44, 132, 6), ("si_buried_roof", 60, 140, 6), ("si_buried_roof", 78, 140, 5),
                         ("si_buried_roof", 52, 106, 5), ("si_buried_roof", 36, 122, 6), ("si_buried_roof", 82, 116, 5),
                         ("si_buried_tower", 38, 142, 7), ("si_buried_roof", 66, 148, 6), ("si_buried_roof", 30, 134, 5)):
        P["si"](n, x, y, h, solid="core", nudge=6)
    P["sf"]("sf_tunnel_mouth", 58, 120, 7, solid=False, road_ok=True, nudge=0)      # the hole in the roof
    P["sf"]("tan_dead_palm", 52, 142, 7, solid="core", nudge=6)
    # ---- the Long Dunes: what the worm's left
    P["sn"]("sn_rib_bones", 178, 98, 5, solid="core", nudge=6)
    P["sf"]("tan_skeleton", 158, 108, 4, solid="core", nudge=6)
    P["sf"]("tan_skeleton", 150, 132, 4, solid="core", nudge=6)
    P["sf"]("sf_crate_stack", 168, 116, 3, solid="core", nudge=6)


def build_layout():
    return K.build(sys.modules[__name__],
                   "Somebody else's desert, dropped on top of this one and still settling. The caravan knows every dune by "
                   "name, and has to learn them all again each week.", seed=8302)


def generate_silithus_south():
    return K.generate(sys.modules[__name__])


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(DOORS), npc=list(NPC_POSITIONS.values()))
