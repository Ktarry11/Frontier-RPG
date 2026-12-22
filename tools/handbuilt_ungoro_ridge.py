"""
Hand-built Fire Plume Ridge (200x170), levels 52-54: the middle and south of the Un'Goro Crater (docs/ungoro_brief.md).
The volcano, the ash round it, and the Slithering Scar where the hive comes up.

    The Basin road ....... north edge (104,3)
    The Terror Run road .. north edge (50,3)
    Fire Plume Ridge ..... the volcano, middle (100,66); its mouth on the south face (100,90) is the Plume's Throat
    The Fire Runs ........ two lava streams off its sides, with black crust to cross on
    The Cinder Fields .... the east (150-190, 84-130)
    The Third Pylon ...... (180,56): the one that's gone out
    The Glass Pipes ...... the east rim (191,102): a lava tube
    The Slithering Scar .. the south (90-150, 130-160): the hive's ground, its hole (130,150) broken into the Understory
    The Silithus Pass .... the west edge (3,128): out to the Salt Road (dug through 22 Dec 2026)

HARD CONTRACTS (world/portal_manager.py)
  (104, 3)   <-> The Lakkari Basin
  (50, 3)    <-> The Terror Run
  (100, 90)  <-> The Plume's Throat
  (191, 102) <-> The Glass Pipes
  (130, 150) <-> The Understory
  (3, 128)   <-> The Salt Road
"""
import sys

import numpy as np

from tools import ashenvale_engine as E
from tools import ungoro_kit as K

BAKED_DIR = "assets/tiles/ungoro/baked_ridge"
NAME = "Fire Plume Ridge"
W, H = 200, 170

DOORS = {(104, 3): ("The Lakkari Basin", (104, 7)), (50, 3): ("The Terror Run", (50, 7)),
         (100, 90): ("The Plume's Throat", (100, 95)), (191, 102): ("The Glass Pipes", (187, 104)),
         (130, 150): ("The Understory", (126, 146)), (3, 128): ("The Salt Road", (7, 128))}
BUILT = {"The Lakkari Basin", "The Terror Run", "The Plume's Throat", "The Glass Pipes", "The Understory", "The Salt Road"}
PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest in BUILT}
ARRIVALS = [a for _xy, (dest, a) in DOORS.items() if dest in BUILT]
LATER_PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest not in BUILT}
START = (104, 7)

ROADS = {
    # down from the Basin and round the volcano's east side
    "east": ([(104, 3), (110, 20), (132, 34), (150, 50), (164, 72), (166, 96), (150, 116), (128, 124), (104, 118)], 3.0),
    # down from the Terror Run and round its west side
    "west": ([(50, 3), (46, 24), (38, 46), (32, 72), (36, 100), (56, 118), (80, 124), (104, 118)], 3.0),
    "top": ([(110, 20), (84, 28), (62, 26), (46, 24)], 2.4),
    # up to the volcano's mouth
    "throat": ([(104, 118), (102, 106), (100, 94)], 2.8),
    "scar": ([(104, 118), (112, 134), (126, 147)], 2.4),
    "pass": ([(36, 100), (20, 116), (4, 128)], 2.6),
    "pylon": ([(164, 72), (178, 62)], 2.2),
    "pipes": ([(166, 96), (178, 104), (188, 104)], 2.0),
}
#: the lava: two streams off the volcano's flanks, and pools in the Cinder Fields. Black crust carries the roads over
RIVERS = [
    ([(74, 70), (62, 82), (56, 98), (62, 112), (66, 130), (60, 146)], 2.8, 1.5),
    ([(126, 70), (138, 82), (140, 98), (146, 112), (144, 128)], 2.6, 1.4),
]
FORDS = [(61, 119, 6), (146, 118, 6)]
LAVA = [(176, 88, 6, 4, 0, 0.6), (160, 134, 6, 5, 0, 1.4), (184, 118, 5, 4, 0, 2.2), (60, 148, 6, 4, 0, 0.2)]
LAKES = {"lava": LAVA, "tarn": [(76, 14, 6, 3, 0, 0.7), (16, 60, 5, 5, 0, 1.6)]}
DEEP_SHRINK = {"lava": 1.6, "tarn": 1.8}
MOON_POOLS = [(74, 70, 9), (62, 82, 10), (56, 98, 11), (62, 112, 11), (66, 130, 11), (60, 146, 13),
              (126, 70, 9), (138, 82, 10), (140, 98, 11), (146, 112, 11), (144, 128, 9)] \
    + [(cx, cy, max(rx, ry) + 4) for (cx, cy, rx, ry, _r, _p) in LAVA]
NO_FOAM = MOON_POOLS

VOLCANO = (100, 66, 28, 22)
MESAS = [
    (100, 66, 28, 21, 0), (100, 52, 20, 12, 0),                      # the volcano
    (186, 28, 12, 12, 0), (188, 78, 7, 8, 0), (190, 140, 9, 14, 0),
    (20, 36, 8, 8, 0), (18, 92, 7, 8, 0), (30, 150, 14, 9, 0), (84, 150, 9, 6, 0),
]
RIDGES = [([(160, 26), (170, 38), (172, 50)], 2.6), ([(96, 134), (92, 146), (98, 158)], 2.6),
          ([(150, 138), (156, 148), (150, 160)], 2.6)]
WOODS = [
    (128, 16, 9, 7, 0, 0.5), (26, 18, 9, 8, 0, 1.3), (62, 44, 9, 8, 0, 2.0), (16, 76, 6, 6, 0, 0.9),
    (142, 24, 7, 6, 0, 1.8), (52, 62, 7, 8, 0, 0.2), (74, 40, 6, 5, 0, 2.5), (40, 130, 8, 7, 0, 1.0),
]
BELTS = [([(0, 160), (30, 163), (70, 162)], 5.0)]
CLEARINGS = [(104, 8, 8, 6), (50, 8, 8, 6), (100, 98, 10, 7), (180, 60, 9, 7), (186, 104, 7, 6), (124, 146, 14, 10),
             (8, 126, 8, 6)]
#: the hive's dug ground at the Scar, and resin through it
CORRUPT_PATCHES = [(122, 146, 28, 16)]
#: ash and scoria: the volcano's skirts and the Cinder Fields
BURNED_PATCHES = [(100, 78, 44, 36), (168, 110, 30, 34), (60, 120, 18, 30), (144, 100, 18, 26)]
BLUEBELL_PATCHES = [(84, 24, 8, 5)]
PAVED_PATCHES = [(180, 60, 6, 4)]
LUSH = 0.8
LIFT = (1.05, 1.14)
GAPS = [("ell", 104, 5, 7, 7), ("ell", 50, 5, 7, 7), ("ell", 100, 95, 7, 6), ("ell", 188, 103, 6, 5),
        ("ell", 124, 146, 13, 9), ("ell", 5, 128, 7, 6), ("ell", 180, 60, 8, 6)]
SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, mesas=MESAS, ridges=RIDGES,
              woods=WOODS, belts=BELTS, clearings=CLEARINGS, rim={"north": 4, "west": 4},
              rock_rim={"east": 7, "south": 7}, gaps=GAPS, fords=FORDS, thicket=None)

NPC_POSITIONS = {
    "ugf_ash_scout": (112, 26),          # the last safe place on the Basin road
    "ugf_hive_reader": (104, 126),       # a Cenarion druid above the Scar
}
CAVES = {(100, 90): ("ent_volcanic_fissure", 10, 9)}      # the tube's mouth and the hive's hole are props (dress)
SUBZONES = [
    ("The Plume", 68, 40, 64, 58, None),
    ("The Fire Runs", 48, 78, 26, 76, None),
    ("The Cinder Fields", 134, 80, 62, 60, None),
    ("The Third Pylon", 168, 46, 26, 26, None),
    ("The Slithering Scar", 94, 128, 60, 36, None),
    ("The Silithus Pass", 0, 108, 30, 34, None),
]
NO_TREES = [(104, 8, 7, 6), (50, 8, 7, 6), (180, 60, 9, 7), (8, 127, 7, 6), (100, 78, 42, 34), (168, 110, 30, 34),
            (60, 122, 18, 30), (144, 100, 18, 26), (122, 146, 28, 18)]
CHEST_SPOTS = [(160, 20), (70, 20), (24, 60), (46, 84), (84, 108), (128, 104), (182, 48), (174, 124), (112, 154),
               (142, 146), (22, 132), (76, 136)]


def satyr_field(P, wp):
    return P.blob(100, 97, 5, 3, 0.6, wp)


_G = K.T
EXTRA_MATERIALS = {
    "ug_ash":     ("ug_ash", (_G + "stonetalon/materials/st_ash_plain.png", 0.5, None, None)),
    "ug_lava":    ("ug_lava", (_G + "caves/seamless/rf_lava_floor_a.png", 0.5, None, None)),
    "ug_lip":     ("ug_lip", (_G + "stonetalon/materials/st_scoria.png", 0.5, None, None)),
    "ug_cone":    ("ug_cone", (_G + "stonetalon/materials/st_ash_dunes.png", 0.5, None, None)),
    "ug_scoria":  ("ug_scoria", (_G + "stonetalon/materials/st_scoria.png", 0.5, None, None)),
    "ug_basalt":  ("ug_basalt", (_G + "stonetalon/materials/st_basalt.png", 0.5, None, None)),
    "ug_steam":   ("ug_steam", (_G + "stonetalon/materials/st_steaming_ground.png", 0.5, None, None)),
    "ug_sulphur": ("ug_sulphur", (_G + "stonetalon/materials/st_sulphur.png", 0.5, None, None)),
    "ug_resin":   ("ug_resin", (_G + "feralas/ground/fe_resin_crust.png", 0.5, None, None)),
    "ug_vines":   ("ug_vine_ground", (_G + "stranglethorn/materials/stv_vine_ground.png", 0.5, None, None)),
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    k = smoothstep(-0.4, -2.0, road_dist(P.gx, P.gy))
    ash = np.maximum.reduce([K.ell(P, *b) for b in BURNED_PATCHES])
    scar = K.ell(P, *CORRUPT_PATCHES[0])
    lava = np.maximum.reduce([K.ell(P, cx, cy, r - 3, r - 3, 0.5, 1.0) for (cx, cy, r) in MOON_POOLS])
    n = lambda s, key: P.noise(s, key, octaves=3)                                    # noqa: E731
    off = smoothstep(-0.2, -1.2, road_dist(P.gx, P.gy))
    wob = 0.10 * (n(6, "ug_cr") - 0.5)
    crater = np.hypot((P.gx - 100) / 11.0, (P.gy - 62) / 7.0) + 4 * wob          # the hole in the top, full of lava
    cone = np.hypot((P.gx - 100) / 22.0, (P.gy - 64) / 16.0) + 3 * wob
    return {
        "ug_ash":     (3.0 * ash * off * (0.7 + 0.3 * smoothstep(0.25, 0.5, n(8, "ug_as"))) - 0.45).astype(np.float32),
        "ug_lava":    (40.0 * (1 - smoothstep(0.80, 0.90, crater)) - 1.0).astype(np.float32),
        "ug_lip":     (30.0 * (1 - smoothstep(1.15, 1.35, crater)) - 1.0).astype(np.float32),
        "ug_cone":    (20.0 * (1 - smoothstep(0.80, 1.00, cone)) - 1.0).astype(np.float32),
        "ug_scoria":  (3.2 * ash * np.maximum(lava, smoothstep(0.60, 0.74, n(12, "ug_sc"))) * k - 0.45).astype(np.float32),
        "ug_basalt":  (3.2 * ash * smoothstep(0.60, 0.74, n(9, "ug_bs")) * k - 0.45).astype(np.float32),
        "ug_steam":   (3.4 * ash * smoothstep(0.66, 0.80, n(7, "ug_st")) * k - 0.45).astype(np.float32),
        "ug_sulphur": (3.5 * ash * smoothstep(0.72, 0.82, n(6, "ug_su")) * k - 0.45).astype(np.float32),
        "ug_resin":   (2.4 * scar * smoothstep(0.56, 0.70, n(6, "ug_rs")) * k - 0.45).astype(np.float32),
        "ug_vines":   (2.0 * smoothstep(0.60, 0.74, n(16, "ug_v3")) * k * (1 - ash) ** 3 * (1 - scar) - 0.45).astype(np.float32),
    }


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


ASH_CLUTTER = K.CLUTTER


def dress(L):
    P = K.props(L)
    # ---- the volcano: the ground paints its crater (extra_scores); fumaroles on its skirts
    for (n, x, y, h) in (("st_fumarole", 72, 92, 4), ("st_fumarole", 126, 98, 4), ("st_steam_vents", 84, 102, 4),
                         ("st_steam_vents", 118, 108, 4), ("st_fumarole", 158, 104, 4), ("st_steam_vents", 178, 98, 4),
                         ("st_cinder_cone", 172, 122, 7), ("st_cinder_cone", 74, 106, 6), ("st_fumarole", 48, 108, 4),
                         ("st_obsidian_boulder", 90, 98, 3), ("st_obsidian_boulder", 112, 98, 3), ("st_obsidian_boulder", 154, 90, 4),
                         ("st_obsidian_boulder", 184, 128, 4), ("st_obsidian_boulder", 134, 112, 3), ("st_obsidian_boulder", 70, 120, 3),
                         ("st_pumice_pile", 160, 114, 3), ("st_pumice_pile", 90, 114, 3), ("st_pumice_pile", 128, 90, 3)):
        P["st"](n, x, y, h, solid="core", nudge=6)
    for (x, y) in ((48, 90), (156, 126), (170, 106), (76, 114), (130, 82)):
        P["fe"]("fe_dead_snag", x, y, 6, solid="core", nudge=6)
    P["st"]("st_lava_tube_mouth", 191, 102, 7, solid=False, road_ok=True, nudge=0)      # the Glass Pipes
    # ---- the Third Pylon, dark, its crystals cracked off
    P["sk"]("vy_rune_pillar", 180, 54, 9, solid="core", nudge=4)
    P["sk"]("vy_rune_pillar_broken", 188, 64, 5, solid="core", nudge=6)
    P["az"]("az_survey_stakes", 172, 60, 4, solid="core", nudge=6)
    # ---- the Slithering Scar: mounds, resin and eggs round the hole
    for (n, x, y, h) in (("fe_hive_mound", 110, 142, 5), ("fe_hive_mound", 142, 142, 5), ("fe_egg_cluster", 118, 152, 3),
                         ("fe_egg_cluster", 138, 156, 3), ("fe_resin_spire", 104, 150, 5), ("fe_resin_spire", 146, 154, 5),
                         ("fe_dig_mound", 120, 136, 3), ("fe_dig_mound", 134, 136, 3), ("fe_dark_sand_drift", 112, 158, 3),
                         ("fe_resin_tree", 102, 140, 6), ("fe_trench_edge", 126, 158, 3)):
        P["fe"](n, x, y, h, solid="core", nudge=6)
    P["fe"]("fe_hive_mound", 130, 150, 8, solid=False, road_ok=True, nudge=0)           # the hole into the Understory
    # ---- the pass to Silithus, dug out at last
    P["fe"]("fe_dig_mound", 14, 122, 3, solid="core", nudge=6)
    P["sn"]("sn_cairn", 10, 134, 3, solid="core", nudge=6)


def build_layout():
    return K.build(sys.modules[__name__],
                   "The volcano in the middle of the crater has never properly gone out. Everything south of it hums, "
                   "and that's not the volcano.", seed=8241)


def generate_ungoro_ridge():
    return K.generate(sys.modules[__name__])


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(DOORS), npc=list(NPC_POSITIONS.values()))


def LIGHT(rgb, gx, gy):
    """The lava lights itself: the red that's already there is pushed up, in the crater and along the runs."""
    from tools.bake_ashenvale import smoothstep
    hot = 1 - smoothstep(0.85, 1.05, np.hypot((gx - 100) / 11.0, (gy - 62) / 7.0))
    for (cx, cy, r) in MOON_POOLS:
        hot = np.maximum(hot, 1 - smoothstep(r - 1.5, r, np.hypot(gx - cx, gy - cy)))
    red = np.clip((rgb[..., 0] - 1.25 * rgb[..., 2] - 14) / 40.0, 0, 1) * hot * (rgb[..., 1] < rgb[..., 0] * 0.52)
    k = red[..., None]
    return rgb * (1 + 1.1 * k) + np.array([36, 16, 0], np.float32) * k
