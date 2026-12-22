"""
Hand-built Understory (170x150), levels 53-55: the cavern under the Un'Goro Crater (docs/ungoro_brief.md). A valley
under a stone roof, lit by the Titans' lamps, where they raised things they never let out.

    The Old Stair ........ north-west (14,18): up to the Terror Run's old way down
    The Lamp Garden ...... north (62,40): the brightest of it, ferns under glass suns; Lampside Camp is in it (52,34)
    The Nursery .......... north-east (124,34): rows of glass cradles, every one empty
    The Hall of Sorting .. the Nursery's far end (152,18): the dungeon's door
    The Blind Water ...... the middle (82,78): a lake nobody's found the bottom of
    The Moss Fields ...... west (30,82): the mossbacks' grazing
    The Pale Wood ........ south-west (44,122): white mushrooms as tall as trees, and what hunts in them
    The Long Gallery ..... east (138,72): Titan paving and the drones that keep it
    The Broken Wall ...... south-east (126,116): where the hive came through; its tunnel (154,128) goes up to the Scar

HARD CONTRACTS (world/portal_manager.py)
  (10, 14)   <-> The Terror Run          (8,42)
  (154, 130) <-> Fire Plume Ridge        (130,150)
  (152, 16)  <-> The Hall of Sorting     (when it's built)
"""
import sys

import numpy as np

from tools import ashenvale_engine as E
from tools import ungoro_kit as K

BAKED_DIR = "assets/tiles/ungoro/baked_understory"
NAME = "The Understory"
W, H = 170, 150
DOORS = {(10, 14): ("The Terror Run", (13, 18)), (154, 130): ("Fire Plume Ridge", (150, 126)),
         (152, 16): ("The Hall of Sorting", (149, 20))}
BUILT = {"The Terror Run", "Fire Plume Ridge", "The Hall of Sorting"}
PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest in BUILT}
ARRIVALS = [a for _xy, (dest, a) in DOORS.items() if dest in BUILT]
START = (13, 18)

ROADS = {
    "stair":   ([(10, 14), (18, 24), (32, 34), (50, 40), (64, 44)], 3.0),
    "nursery": ([(64, 44), (84, 40), (104, 36), (124, 34), (140, 26), (152, 17)], 3.0),
    "gallery": ([(124, 34), (134, 50), (138, 72), (134, 94), (126, 114)], 3.0),
    "hive":    ([(126, 114), (140, 122), (154, 129)], 2.4),
    "moss":    ([(50, 40), (38, 56), (30, 80), (34, 102), (44, 120)], 2.4),
    "wood":    ([(44, 120), (64, 122), (86, 116), (106, 114), (126, 114)], 2.4),
}
RIVERS, FORDS = [], []
LAKES = {"blind": [(84, 78, 27, 17, 0.1, 0.8)], "pool": [(74, 30, 5, 3, 0, 0.4), (22, 92, 5, 4, 0, 1.6), (60, 134, 6, 4, 0, 2.2)]}
DEEP_SHRINK = {"blind": 4.0, "pool": 1.8}
#: the open cavern, as ellipses: everything outside them is the rock it's cut from
CHAMBERS = [(16, 22, 13, 12), (62, 40, 32, 20), (124, 32, 26, 18), (150, 18, 11, 9), (84, 78, 38, 27), (30, 82, 22, 24),
            (44, 122, 30, 18), (138, 72, 18, 24), (126, 114, 28, 20), (150, 126, 12, 10), (92, 116, 20, 10)]
#: rock left standing in the middle of the open
PILLARS = [(46, 92, 4, 4), (112, 56, 5, 5), (112, 98, 4, 5), (70, 104, 5, 3), (146, 96, 4, 4), (98, 26, 3, 4), (22, 66, 3, 3),
           (30, 124, 3, 4)]
CLEARINGS, CORRUPT_PATCHES, BURNED_PATCHES = [(62, 40, 14, 8), (30, 82, 10, 9)], [(126, 116, 26, 18)], []
BLUEBELL_PATCHES = [(62, 40, 18, 11), (44, 122, 20, 12)]
PAVED_PATCHES = [(150, 19, 8, 6), (16, 20, 7, 5)]
LUSH = 0.6
LIFT = (1.05, 1.20)
GAPS = [("ell", 11, 16, 5, 5), ("ell", 152, 18, 7, 6), ("ell", 152, 128, 6, 5)]


class _Spec(E.Spec):
    def cliff_raw(self, gx, gy):
        gx, gy = np.asarray(gx, float), np.asarray(gy, float)
        open_ = np.full(gx.shape, -99.0)
        for (cx, cy, rx, ry) in CHAMBERS:
            d = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
            open_ = np.maximum(open_, (1 - d) * min(rx, ry))
        wob = 1.3 * np.sin(gx * 0.27 + 0.6 * np.sin(gy * 0.19)) * np.cos(gy * 0.23 + 1.1) + 0.5 * np.sin(gx * 0.7 + gy * 0.5)
        rock = -(open_ + wob)
        for (cx, cy, rx, ry) in PILLARS:
            d = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
            rock = np.maximum(rock, (1 - d) * min(rx, ry) + 0.4 * wob)
        return rock


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, gaps=GAPS, fords=FORDS, rim={},
             rock_rim={}, thicket=None)
NPC_POSITIONS = {
    "ugu_lamp_keeper": (54, 32),        # Lampside Camp: a dwarf who's mapping the lamps
    "ugu_cradle_reader": (46, 36),      # a palaeontologist who found the empty cradles
}
CAVES = {(10, 14): ("ent_runed_waygate", 8, 8), (152, 16): ("ent_dwarven_vault", 9, 8)}
SUBZONES = [
    ("The Lamp Garden", 32, 20, 60, 40, None),
    ("The Old Stair", 0, 6, 30, 28, None),
    ("The Nursery", 98, 12, 50, 38, None),
    ("The Hall Door", 140, 6, 24, 22, None),
    ("The Blind Water", 46, 56, 74, 48, None),
    ("The Moss Fields", 6, 58, 40, 46, None),
    ("The Pale Wood", 12, 104, 66, 40, None),
    ("The Long Gallery", 120, 50, 40, 44, None),
    ("The Broken Wall", 98, 94, 68, 48, None),
    ("Lampside Camp", 42, 26, 20, 14, None),
]
NO_TREES = [(16, 22, 10, 9), (150, 20, 10, 8), (52, 34, 9, 6), (124, 32, 24, 15), (138, 72, 16, 22), (126, 116, 26, 18),
            (152, 126, 8, 7)]
UD = "assets/tiles/underdark/props/"
TREES = {
    "big":   [(UD + "ud_shroom_canopy.png", 9), (UD + "ud_shroom_cluster_blue.png", 7), (K.FE + "fe_giant_mushrooms.png", 7)],
    "mid":   [(K.STV + "stv_tree_fern.png", 6), (K.FE + "fe_tree_fern.png", 6), (UD + "ud_fungal_shelf.png", 5)],
    "small": [(K.STV + "stv_elephant_ear.png", 4), (UD + "ud_shroom_small.png", 3)],
    "woods": [(UD + "ud_shroom_canopy.png", 9)],
}
CLUTTER = [(0.014, 16, "stv_fern_clump", 2, K.STV), (0.022, 10, "ud_lichen_boulder", 3, UD), (0.030, 12, "ud_shroom_small", 2, UD),
           (0.036, 8, "ud_stalagmites", 4, UD), (0.041, 8, "stv_boulder_mossy", 3, K.STV)]
CHEST_SPOTS = [(24, 14), (84, 28), (110, 20), (146, 44), (150, 84), (108, 78), (56, 70), (14, 82), (22, 134), (70, 130),
               (112, 128), (144, 134)]
_G = K.T
EXTRA_MATERIALS = {
    "uu_glow":  ("uu_glow", (_G + "sky/ground/wt_glow_floor.png", 0.5, None, None)),
    "uu_dark":  ("uu_dark", (_G + "underdark/materials/ud_cavern_dark.png", 0.5, None, None)),
    "uu_pale":  ("uu_pale", (_G + "underdark/materials/ud_fungal_mat.png", 0.5, None, None)),
    "uu_flags": ("uu_flags", (_G + "sky/ground/sk_ancient_slabs.png", 0.5, None, None)),
    "uu_runes": ("uu_runes", (_G + "sky/ground/vy_rune_platform.png", 0.5, None, None)),
    "uu_resin": ("uu_resin", (_G + "feralas/ground/fe_resin_crust.png", 0.5, None, None)),
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    k = smoothstep(-0.4, -2.0, road_dist(P.gx, P.gy))
    n = lambda s, key: P.noise(s, key, octaves=3)                                    # noqa: E731
    lamp = np.maximum(K.ell(P, 62, 40, 32, 20), K.ell(P, 30, 82, 22, 24))
    pale = K.ell(P, 44, 122, 30, 18)
    titan = np.maximum(K.ell(P, 124, 32, 25, 17), K.ell(P, 138, 72, 16, 24))
    hive = K.ell(P, *CORRUPT_PATCHES[0])
    rest = (1 - np.maximum.reduce([lamp, pale, titan, hive])).clip(0, 1)
    return {
        "uu_glow":  (2.6 * lamp * smoothstep(0.46, 0.62, n(12, "uu_g")) * k - 0.45).astype(np.float32),
        "uu_dark":  (2.6 * np.maximum(rest, 0.6 * pale) * smoothstep(0.40, 0.58, n(11, "uu_d")) * k - 0.45).astype(np.float32),
        "uu_pale":  (3.0 * pale * smoothstep(0.42, 0.58, n(9, "uu_p")) * k - 0.45).astype(np.float32),
        "uu_flags": (3.2 * titan * smoothstep(0.30, 0.48, n(8, "uu_f")) - 0.45).astype(np.float32),
        "uu_runes": (3.8 * titan * smoothstep(0.62, 0.72, n(9, "uu_r")) - 0.45).astype(np.float32),
        "uu_resin": (2.6 * hive * smoothstep(0.54, 0.68, n(6, "uu_s")) * k - 0.45).astype(np.float32),
    }


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


def dress(L):
    P = K.props(L)
    U = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=UD, **kw)               # noqa: E731
    # ---- the Titans' lamps: lit in the garden and the gallery, dark past the hive
    for (x, y) in ((44, 26), (62, 28), (80, 34), (70, 50), (48, 50), (116, 24), (134, 24), (128, 42), (128, 60), (146, 66),
                   (128, 80), (144, 86)):
        P["sk"]("vy_rune_pillar_lit", x, y, 7, solid="core", nudge=6)
    for (x, y) in ((108, 108), (142, 108)):
        P["sk"]("vy_rune_pillar_broken", x, y, 5, solid="core", nudge=6)
    # ---- the Old Stair and the Hall's door
    P["sk"]("vy_rune_pillar", 22, 18, 6, solid="core", nudge=5)
    P["sk"]("vy_rune_pillar", 144, 20, 6, solid="core", nudge=5)
    P["sk"]("vy_rune_pillar", 159, 22, 6, solid="core", nudge=5)
    # ---- Lampside Camp
    P["b"]("generic_tent_b", 50, 30, 5, solid="core", nudge=6)
    U("ud_field_desk", 56, 36, 3, solid="core", nudge=6)
    U("ud_survey_tripod", 44, 32, 4, solid="core", nudge=6)
    # ---- the Nursery: the cradles in their rows, all of them empty, and the jars nobody emptied
    for x in (110, 118, 130, 138):
        for y in (28, 40):
            P["sk"]("sk_golem_core", x, y, 4, solid="core", nudge=4)
    U("ud_specimen_rack", 124, 24, 4, solid="core", nudge=5)
    U("ud_specimen_rack", 106, 34, 4, solid="core", nudge=5)
    U("ud_specimen_rack", 142, 34, 4, solid="core", nudge=5)
    # ---- the garden's glow: the World Tree's ferns and trees do well down here
    for (x, y) in ((40, 44), (56, 52), (74, 44), (86, 48), (24, 74), (38, 88), (20, 96)):
        P["sk"]("wt_glow_ferns", x, y, 4, solid="core", nudge=6)
    for (x, y) in ((68, 34), (36, 70), (16, 84), (90, 32)):
        P["sk"]("wt_glow_tree", x, y, 8, solid="core", nudge=6)
    P["sk"]("wt_glow_spring", 76, 54, 5, solid="core", nudge=6)
    # ---- the Long Gallery
    for (x, y) in ((130, 68), (146, 76), (132, 90)):
        U("ud_broken_column", x, y, 5, solid="core", nudge=5)
    U("ud_floating_stone", 144, 58, 5, solid="core", nudge=5)
    # ---- round the Blind Water
    for (x, y) in ((54, 70), (52, 88), (110, 70), (112, 88), (92, 56), (74, 100)):
        U("ud_glow_pool", x, y, 2, solid=False, nudge=6)
    U("ud_fungal_shelf", 60, 62, 5, solid="core", nudge=6)
    U("ud_fungal_shelf", 106, 94, 5, solid="core", nudge=6)
    # ---- the Pale Wood: bones under the caps
    for (n, x, y, h) in (("ud_shroom_canopy", 24, 124, 10), ("ud_shroom_canopy", 40, 134, 10), ("ud_shroom_canopy", 52, 128, 9),
                         ("ud_shroom_canopy", 60, 114, 9), ("ud_shroom_cluster_blue", 34, 118, 6), ("ud_shroom_canopy", 68, 126, 9),
                         ("ud_shroom_squat_ochre", 48, 112, 5), ("ud_shroom_canopy", 20, 112, 9), ("ud_shroom_canopy", 98, 116, 8)):
        U(n, x, y, h, solid="core", nudge=6)
    P["ds"]("ds_kodo_ribcage", 36, 126, 5, solid="core", nudge=6)
    P["dp"]("den_leg_bones", 56, 116, 3, solid="core", nudge=6)
    P["stv"]("stv_raptor_nest", 28, 116, 4, solid="core", nudge=6)
    # ---- the Broken Wall: resin, mounds and eggs, and the Titan wall lying where it fell
    U("ud_masonry_rubble", 112, 104, 4, solid="core", nudge=6)
    U("ud_masonry_rubble", 136, 104, 4, solid="core", nudge=6)
    U("ud_fallen_arch", 122, 100, 5, solid="core", nudge=6)
    for (n, x, y, h) in (("fe_hive_mound", 114, 122, 5), ("fe_hive_mound", 136, 128, 5), ("fe_egg_cluster", 124, 128, 3),
                         ("fe_egg_cluster", 144, 116, 3), ("fe_resin_spire", 106, 118, 5), ("fe_resin_spire", 130, 106, 5),
                         ("fe_dig_mound", 118, 112, 3)):
        P["fe"](n, x, y, h, solid="core", nudge=6)
    P["fe"]("fe_hive_mound", 154, 130, 7, solid=False, road_ok=True, nudge=0)          # the tunnel up to the Scar


def build_layout():
    return K.build(sys.modules[__name__],
                   "There's a valley down here, with a lake in it, and lamps, and rows of little stone beds. Whoever "
                   "made it kept it warm.", seed=8261, spacing=5.0, grove_keep=0.75, trees=TREES, clutter=CLUTTER)


def generate_ungoro_understory():
    z = K.generate(sys.modules[__name__])
    z.is_cave = False                    # an open map that happens to have a roof, like the Underdark
    return z


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(DOORS), npc=list(NPC_POSITIONS.values()))
