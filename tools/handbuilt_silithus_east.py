"""
Hand-built The Salt Road (200x170), levels 55-57: the first of Silithus's three outside maps (docs/silithus_brief.md).
Down out of Un'Goro's pass and into the desert, along the road the caravans have worn since they came through.

THE WHITE (redrawn 23 Dec 2026). There was a sea here. It came through with the piece of desert, it was gone by the end of
the week, and it left everything it had in it. The whole middle of the country's a plate of salt, white to the edges and
split into six-sided pieces, and the rocks stand up out of it like islands, because that's what they were. In the heat you
can't see where the salt stops and the sky starts. The caravans go across it at night, by the lamps.

    Un'Goro's Pass ....... the east edge (197,52)
    The Salt Road ........ west from the pass, past the wells and the Hold, and out at the far side (3,96)
    First Well ........... (156,62): the caravan's first water
    Cenarion Hold's gate . north (92,14): the Hold, its own map, up on its rock
    The White Pans ....... the middle south (84-130, 104-138): salt, cut and stacked
    The Listening Posts .. the south-east (150-186, 104-146): the hive's furthest mounds, and it knows you're there
    The Broken Column .... the north-west (34,40): something older than the hive
    The Dry Wash ......... an old river, north to south through the west (46,20) to (62,150)
    The dune road ........ south (120,167): to the dune sea

HARD CONTRACTS (world/portal_manager.py)
  (197, 52)  <-> Fire Plume Ridge     its west pass (3,128)
  (92, 14)   <-> Cenarion Hold
  (120, 167) <-> the dune sea
  (3, 96)    <-> the hive country
"""
import math
import sys

import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module, thin
from tools import silithus_kit as K

BAKED_DIR = "assets/tiles/silithus/baked_east"
NAME = "The Salt Road"
W, H = 200, 170

DOORS = {(197, 52): ("Fire Plume Ridge", (193, 52)), (92, 14): ("Cenarion Hold", (92, 19)),
         (120, 167): ("The Drowned Dunes", (120, 163)), (3, 96): ("The Hivelands", (7, 96))}
#: the doors whose maps exist; the rest are carved but shut (qa_portals fails a door that leads nowhere)
BUILT = {"Cenarion Hold", "Fire Plume Ridge", "The Drowned Dunes", "The Hivelands"}
PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest in BUILT}
ARRIVALS = [a for _xy, (dest, a) in DOORS.items() if dest in BUILT]
LATER_PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest not in BUILT}
START = (193, 52)

ROADS = {
    # THE SALT ROAD: the pass, First Well, under the Hold, over the wash and away west
    "salt": ([(197, 52), (180, 54), (166, 62), (146, 66), (126, 58), (106, 56), (88, 64), (70, 78), (48, 88),
              (24, 94), (4, 96)], 3.4),
    "hold": ([(100, 56), (94, 42), (90, 30), (92, 18)], 3.0),
    # south past the pans to the dunes
    "dunes": ([(126, 58), (132, 78), (136, 98), (130, 122), (122, 144), (120, 166)], 3.0),
    "pans": ([(130, 122), (110, 124), (90, 120), (76, 104), (70, 78)], 2.4),
    "posts": ([(136, 98), (150, 106), (166, 116), (172, 130)], 2.2),
    "well_loop": ([(166, 62), (174, 80), (168, 96), (166, 116)], 2.0),
    "column": ([(94, 42), (74, 40), (54, 36), (36, 44)], 2.2),
    "wash": ([(36, 44), (30, 62), (34, 78), (48, 88)], 2.0),
    "south_west": ([(76, 104), (62, 124), (40, 134), (24, 122), (24, 94)], 2.0),
}
RIVERS = []
FORDS = []
LAKES = {"well": [(156, 58, 4, 2.6, 0, 0.7)]}         # the one bit of open water in the zone
DEEP_SHRINK = {"well": 1.4}
MOON_POOLS = []
NO_FOAM = [(156, 58, 9)]

MESAS = [
    (92, 6, 26, 7, 0), (66, 18, 14, 9, 0), (118, 20, 13, 10, 0),              # the Hold's rock, either side of its road
    (150, 30, 16, 9, 0), (180, 34, 10, 7, 0), (186, 76, 9, 9, 0),             # the pass's shoulders
                   # the middle
    (18, 24, 11, 9, 0), (14, 70, 7, 9, 0), (50, 62, 8, 6, 0),                 # the west
    (14, 150, 12, 9, 0), (58, 150, 13, 8, 0),
    (98, 152, 11, 8, 0), (150, 152, 12, 7, 0), (190, 122, 7, 10, 0),
]
RIDGES = [([(132, 32), (134, 44), (144, 50)], 2.4), ([(84, 142), (74, 134), (76, 120)], 2.2),
          ([(148, 130), (152, 140), (164, 146)], 2.4), ([(22, 106), (12, 112)], 2.2)]
WOODS = [(170, 22, 6, 4, 0, 0.4), (36, 154, 6, 5, 0, 1.2), (176, 156, 9, 6, 0, 2.1)]
BELTS = []
CLEARINGS = [(192, 52, 8, 6), (156, 62, 13, 9), (92, 22, 7, 7), (34, 42, 13, 10), (106, 116, 20, 13), (170, 126, 15, 13),
             (120, 160, 8, 7), (8, 96, 8, 6)]
CORRUPT_PATCHES = [(170, 126, 20, 17)]                 # ground the hive has been through
BURNED_PATCHES = []
BLUEBELL_PATCHES = [(156, 62, 15, 10), (70, 50, 12, 7), (30, 128, 12, 8)]     # where the scrub's greener
PAVED_PATCHES = [(34, 42, 9, 7), (92, 24, 5, 6)]
LUSH = 0.45
LIFT = (1.12, 1.26)
GAPS = [("ell", 195, 52, 7, 6), ("ell", 92, 17, 5, 7), ("ell", 120, 165, 7, 7), ("ell", 5, 96, 8, 6),
        ("ell", 156, 62, 11, 8), ("ell", 34, 42, 11, 8), ("ell", 106, 116, 18, 11), ("ell", 170, 126, 13, 11)]
S = Shapes(W, H, 108)
WHITE = S.poly([(34, 74), (58, 66), (76, 58), (100, 64), (122, 70), (142, 74), (160, 88), (158, 104), (150, 122), (142, 138), (118, 150), (92, 146), (72, 152), (50, 138), (36, 126), (28, 106), (24, 88)], 3.4, smooth=True, seed=1)
#: the joints in it: every plate six-sided, near enough
JOINTS = S.cracked(S.scatter(18, 52, 170, 160, 7.6, seed=2, jitter=0.20), 0.75, 0.5, seed=3) & WHITE.grow(-1.4)
SHORE = WHITE.grow(3.2)
#: the islands
ISLES = S.many([S.poly([(x + r * c * k, y + r * 0.72 * s * k) for k, (c, s) in zip((1.1, .9, 1.05, .86, 1.0, .92, 1.08), ((math.cos(t * 0.898), math.sin(t * 0.898)) for t in range(7)))], 0.9, seed=4 + i)
                for i, (x, y, r) in enumerate(((112, 84, 9), (92, 96, 5), (56, 106, 8), (148, 92, 6), (84, 136, 5.5), (44, 92, 0.1), (112, 136, 4.5), (128, 104, 3.4), (66, 124, 3.6), (52, 124, 3.0), (146, 116, 3.2)))])

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, mesas=MESAS, ridges=RIDGES,
              woods=WOODS, belts=BELTS, clearings=CLEARINGS, rim={},
              rock_rim={"north": 6, "east": 6, "south": 6, "west": 5}, gaps=GAPS, fords=FORDS, thicket=None, rock=ISLES)

NPC_POSITIONS = {
    "sie_pass_watcher": (184, 50),       # counts who comes over from the crater
    "sie_well_keeper": (150, 66),        # First Well
    "sie_well_trader": (162, 66),
    "sie_pan_boss": (112, 122),          # runs the salt cutting
    "sie_post_druid": (150, 100),        # writes down what the mounds say
}
CAVES = {(92, 14): ("ent_town_nightelf_bridge", 9, 9)}
SUBZONES = [
    ("Un'Goro's Pass", 172, 38, 28, 26, None),
    ("First Well", 140, 50, 30, 26, None),
    ("The White Pans", 82, 100, 46, 34, None),
    ("The Listening Posts", 148, 98, 44, 48, None),
    ("The Broken Column", 18, 26, 34, 30, None),
    ("The Foot of the Hold", 74, 10, 38, 34, None),
    ("The Dry Wash", 14, 100, 56, 44, None),
]
NO_TREES = [(192, 52, 8, 6), (156, 62, 12, 9), (92, 22, 7, 8), (34, 42, 11, 9), (106, 116, 20, 13), (170, 126, 16, 13),
            (120, 161, 7, 6), (8, 96, 7, 5)]
CHEST_SPOTS = [(172, 44), (140, 76), (178, 98), (160, 138), (112, 104), (88, 132), (66, 96), (28, 56), (60, 30),
               (24, 138), (112, 40), (134, 150)]

_SF = K.T + "shimmering_flats/materials/"
EXTRA_MATERIALS = {
    "si_salt":   ("si_salt_plates", (_SF + "sf_salt_plates.png", 0.5, None, None)),
    "si_ripple": ("si_dune_ripple", (_SF + "tan_dune_ripple.png", 0.5, None, None)),
    "si_wadi":   ("si_wadi_gravel", (_SF + "tan_wadi_gravel.png", 0.5, None, None)),
}
#: the old river bed, painted only: you can walk along it
WASH = [(46, 22), (52, 46), (62, 70), (66, 92), (60, 116), (44, 130), (36, 146)]


def _wash(P):
    d = np.full(P.gx.shape, 99.0, np.float32)
    for (ax, ay), (bx, by) in zip(WASH, WASH[1:]):
        t = np.clip(((P.gx - ax) * (bx - ax) + (P.gy - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
        d = np.minimum(d, np.hypot(P.gx - ax - t * (bx - ax), P.gy - ay - t * (by - ay)))
    return d


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    k = smoothstep(-0.4, -2.2, road_dist(P.gx, P.gy))
    n = lambda s, key: P.noise(s, key, octaves=3)                                   # noqa: E731
    pans = np.maximum(K.ell(P, 106, 116, 22, 14), K.ell(P, 88, 126, 12, 9))
    wash = 1.0 - smoothstep(1.2, 6.4, _wash(P) + 7.0 * (n(6, "si_w") - 0.5))
    return {
        "si_salt":   (2.1 * pans * smoothstep(0.24, 0.5, n(6, "si_s")) - 0.45).astype(np.float32),
        "si_ripple": (1.8 * smoothstep(0.52, 0.68, n(18, "si_r")) * k * (1 - pans) * (1 - wash) - 0.45).astype(np.float32),
        "si_wadi":   (1.5 * wash * (0.55 + 0.45 * smoothstep(0.35, 0.6, n(3, "si_w2"))) * k - 0.45).astype(np.float32),
    }


def satyr_field(P, wp):
    """Trodden ground: round First Well."""
    return P.blob(156, 62, 9, 6, 0.6, wp)


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


def dress(L):
    P = K.props(L)
    # ---- the pass: the rocks that blocked it, dragged to either side
    P["sn"]("sn_boulder_red", 186, 44, 4, solid="core", nudge=6)
    P["sn"]("sn_boulder_red", 184, 60, 4, solid="core", nudge=6)
    P["sn"]("sn_cairn", 178, 48, 3, solid="core", nudge=6)
    # ---- First Well: palms, a stall, water skins, and a place to tie the animals
    P["si"]("si_desert_well", 163, 57, 4, solid="core", nudge=6)
    P["si"]("si_tent_market", 146, 58, 6, solid="core", nudge=6)
    P["si"]("si_tent_small", 141, 73, 5, solid="core", nudge=6)
    P["si"]("si_water_skins", 151, 62, 4, solid="core", nudge=6)
    P["si"]("si_tea_fire", 148, 74, 2, solid="core", nudge=6)
    P["si"]("si_camel_resting", 168, 70, 4, solid="core", nudge=6)
    P["sn"]("sn_water_trough", 156, 66, 2, solid="core", nudge=6)
    for (x, y) in ((150, 54), (161, 52), (171, 64), (158, 72)):
        P["si"]("si_date_palm", x, y, 7, solid="core", nudge=6)
    # ---- the Hold's road: old night elf stones, still standing
    P["st"]("st_scout_camp", 104, 34, 5, solid="core", nudge=6)
    # ---- the Broken Column
    for (n, x, y, h) in (("tan_obelisk", 34, 38, 8), ("tan_ruin_block", 24, 44, 6), ("tan_ruin_block", 44, 46, 5)):
        P["sf"](n, x, y, h, solid="core", nudge=6)
    P["sn"]("sn_toppled_column", 38, 50, 4, solid="core", nudge=6)
    # ---- the White Pans: a winch and a hand crane for the slabs, and an awning to stand under
    for (n, x, y, h) in (("sf_hand_winch", 100, 112, 3), ("sf_pit_awning", 116, 110, 5), ("sf_condenser", 94, 124, 4)):
        P["sf"](n, x, y, h, solid="core", nudge=6)
    for (n, x, y, h) in (("si_salt_stack", 120, 118, 3), ("si_salt_stack", 106, 108, 3), ("si_salt_stack", 92, 114, 3),
                         ("si_salt_sledge", 114, 126, 3), ("si_salt_sledge", 124, 112, 3), ("si_camel_resting", 100, 128, 4)):
        P["si"](n, x, y, h, solid="core", nudge=6)
    # ---- the Listening Posts
    K.hive(P, (("si_hive_chimney", 164, 120, 8), ("si_hive_chimney", 180, 116, 7), ("si_hive_chimney", 176, 138, 8),
               ("sf_chitin_spire", 160, 132, 6), ("sf_chitin_spire", 184, 130, 6), ("fe_egg_cluster", 170, 134, 3),
               ("si_hive_crystal", 168, 112, 4), ("si_hive_crystal", 182, 140, 4), ("sf_carapace_heap", 156, 124, 3)))
    P["sf"]("tan_skeleton", 154, 112, 4, solid="core", nudge=6)
    # ---- the Dry Wash
    P["sn"]("sn_rock_arch", 58, 100, 7, solid="core", nudge=6)
    P["sn"]("sn_rib_bones", 48, 126, 4, solid="core", nudge=6)
    P["sn"]("sn_driftwood_salt", 40, 140, 3, solid="core", nudge=6)


dress_module(globals(), SPEC, sunk=[(WHITE, 1.2)], rock_h=2.6,
             ground=[("strand", ("feralas/ground/fe_beach_sand.png", 1.10, 0.7), SHORE, 1.3, 2.4), ("salt", ("cold_lands/ground/cl_snow_wind.png", 1.16, 0.25, (1.03, 1.0, 0.95)), WHITE, 2.4, 1.0), ("joint", ("cold_lands/ground/cl_snow_trampled.png", 0.80, 0.3, (1.04, 0.98, 0.90)), JOINTS, 4.4, 0.2)],
             glows=[(WHITE, (255, 250, 238), 3.0, 0.08)])


def build_layout():
    return K.build(sys.modules[__name__],
                   "Hot, pale and quiet, with one good road through it. The people who made the road don't stop on it "
                   "after dark.", seed=8301)


def generate_silithus_east():
    return K.generate(sys.modules[__name__])


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(DOORS), npc=list(NPC_POSITIONS.values()))
