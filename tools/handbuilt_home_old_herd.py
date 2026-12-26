"""
Hand-built The Old Herd (232x152), level 28-31, in Kalimdor between the Barrens and Desolace (docs/long_shadow_brief.md, 25 Dec 2026).

THE PLACE. It's red canyon country with a table standing in the middle of it. Two long canyons come in from the corners, and there are box canyons going off either side, and there's a draw running down to a pair of springs. There's a herd in
it. You can see every one of them, lying on the ground, and grazing. They're shadows. There aren't any cattle.

    The East Canyon ...... (200,36): the way in from the Long Shadow            The West Canyon ..... (30,36): the road to Desolace
    The Table ............ the middle (116,52): the red table, with his cave under it               The Draw ........... (116,88)
    Spur ................. the camp between the springs (116,122)               The West Box, The East Box ... two box canyons, off to the sides

HARD CONTRACTS (world/homebrew_zones.py)
  (222, 22) <-> The Long Shadow   (10, 22) <-> Desolace North   (116, 40) <-> The Drover's Rest   (44, 88) <-> The Bell Cave
"""
import math

from tools import longshadow_kit as D
from tools.longshadow_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/long_shadow/baked_skull"
NAME, REGION = "The Old Herd", D.REGION
W, H = 232, 152
SHADOW, BOOT, BELL = "The Long Shadow", "The Drover's Rest", "The Bell Cave"
DOORS = {(222, 22): (SHADOW, (215, 23)), (10, 22): ("Desolace North", (17, 23)), (116, 40): (BOOT, (116, 48)), (44, 88): (BELL, (44, 95))}
CAVES = {(222, 22): ("ent_gate_sandstone", 7, 7), (10, 22): ("ent_gate_kodo_tusks", 7, 7), (116, 40): ("ent_redrock_crack", 8, 8), (44, 88): ("ent_savanna_cave", 8, 7)}
START = (215, 23)
SHEET = D.dry()
S = Shapes(W, H, 877)


def _both(f):
    return f(lambda x: x) + f(lambda x: W - x)


SKULL = S.poly([(76, 38), (94, 30), (118, 34), (140, 28), (158, 40), (166, 58), (156, 74), (162, 92), (150, 104), (156, 122), (146, 138), (120, 146), (98, 142), (84, 146), (72, 130), (82, 114), (74, 98), (84, 84), (68, 70), (66, 52)], 2.8, True, seed=1)
HORNS = S.stroke([(88, 48), (70, 58), (50, 46), (34, 48), (22, 34), (12, 23)], [15, 15, 11, 13, 9, 7], 2.4, seed=2) + S.stroke([(144, 48), (162, 44), (180, 52), (198, 42), (208, 32), (220, 23)], [15, 13, 14, 12, 10, 7], 2.4, seed=3)
EARS = S.stroke([(84, 72), (66, 78), (56, 90), (40, 96), (30, 110)], [9, 10, 13, 12, 6], 2.2, seed=4) + S.stroke([(148, 72), (166, 80), (180, 88), (194, 100), (208, 96)], [9, 12, 12, 13, 6], 2.2, seed=14)
LAND = SKULL + HORNS + EARS + S.rect(0, 14, 20, 31, 0.4, 5) + S.rect(212, 14, 232, 31, 0.4, 6) + S.rect(36, 84, 52, 100, 0.4, 7)
EYES = S.many([S.ell(94, 66, 6, 4, 0.3, 1.2, 8), S.ell(146, 84, 5, 6, 0, 1.2, 15), S.ell(98, 106, 5, 4, 0, 1.0, 16), S.ell(176, 66, 5, 3, 0, 1.0, 17)])
#: the table
BOOTROCK = S.poly([(98, 20), (112, 12), (130, 17), (138, 29), (130, 43), (104, 43), (92, 34)], 1.6, seed=9)
ROCK = S.rect(-20, -20, W + 20, H + 20) - LAND + EYES + BOOTROCK - S.rect(111, 40, 122, 52, 0.3, 10)
NOSTRILS = S.ell(98, 130, 8, 5, 0.3, 1.2, 11) + S.ell(136, 132, 6, 4, -0.3, 1.0, 18) + S.stroke([(118, 70), (126, 86), (124, 104), (134, 118), (136, 130)], [0.8, 1.0, 1.0, 1.2, 1.4], 0.4, seed=19)
YARD = S.ell(116, 121, 11, 8, 0, 1.0, 12)


def _cow(cx, cy, s, face, seed):
    """A shadow of an ox, lying on the ground: s is how big, face is which way it's looking (1 or -1)."""
    def p(x, y):
        return (cx + face * x * s, cy + y * s)
    body = S.poly([p(-5, -2.2), p(-2, -2.9), p(2, -2.6), p(4.4, -3.0), p(5.2, -1.0), p(4, 1.4), p(-4, 1.6), p(-5.4, 0.2)], 0.15, seed=seed)
    head = S.poly([p(4.6, -2.6), p(6.6, -2.8), p(8.6, -0.8), p(7.8, 0.3), p(5.4, -0.4)], 0.1, seed=seed + 1)
    horns = S.stroke([p(6.2, -2.4), p(6.0, -3.8), p(7.4, -4.6)], 0.32 * s, 0.05, seed=seed + 2)
    legs = S.many([S.stroke([p(x, 1.0), p(x + d, 4.2)], 0.42 * s, 0.05, smooth=False, seed=seed + 3 + i) for i, (x, d) in enumerate(((-4, -0.5), (-2.8, 0.4), (2.6, -0.3), (3.7, 0.6)))])
    return body + head + horns + legs


HERD = [(196, 40, 1.5, -1), (178, 52, 1.3, 1), (158, 47, 1.6, -1), (36, 42, 1.5, 1), (54, 54, 1.4, -1), (74, 50, 1.2, 1), (110, 78, 1.7, -1), (128, 88, 1.4, 1), (108, 98, 1.3, 1), (186, 92, 1.6, -1), (168, 80, 1.3, 1), (62, 86, 1.4, 1), (136, 70, 1.1, -1)]
SHADE = S.many([_cow(x, y, s, f, 100 + 12 * i) for i, (x, y, s, f) in enumerate(HERD)]) + S.poly([(92, 45), (126, 45), (138, 58), (128, 62), (108, 58), (94, 52)], 0.6, seed=90)
ROADS = {"horns": ([(12, 23), (26, 38), (44, 49), (68, 53), (92, 51), (116, 55), (140, 51), (164, 53), (188, 49), (206, 38), (220, 23)], 2.3), "nose": ([(116, 50), (116, 74), (117, 96), (116, 122)], 2.3), "ear": ([(116, 74), (92, 74), (68, 80), (46, 95)], 1.8), "ear2": ([(116, 74), (140, 74), (164, 80), (186, 95)], 1.8)}
WOODS = S.many([S.ell(148, 62, 5, 4, 0, 1.2, 40), S.ell(98, 88, 4, 4, 0, 1.0, 41), S.ell(134, 108, 4, 4, 0, 1.0, 42), S.ell(60, 62, 5, 3, 0, 1.0, 43)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=None, water=NOSTRILS, water_deep=1.8, wood=WOODS, clear=YARD.grow(3), rock=ROCK)
CLEARINGS = [(215, 23, 7, 6), (17, 23, 7, 6), (116, 49, 8, 6), (44, 95, 8, 6), (116, 121, 13, 10)]
BLUEBELL_PATCHES = [(178, 98, 6, 4), (54, 100, 5, 3)]
TRODDEN = [(116, 121, 10, 7), (116, 58, 8, 5)]
LIFT, TINT = (1.05, 1.1), (1.02, 1.0, 0.96)
NPC_POSITIONS = {}
SUBZONES = [("The East Canyon", 164, 12, 68, 56, None), ("The West Canyon", 0, 12, 68, 56, None), ("The Table", 80, 10, 72, 56, None), ("The East Box", 154, 68, 60, 44, None), ("The West Box", 22, 68, 56, 44, None), ("The Draw", 84, 66, 64, 42, None), ("Spur", 84, 108, 64, 38, None)]
NO_TREES = [(215, 23, 10, 9), (17, 23, 10, 9), (116, 49, 11, 9), (44, 95, 11, 9), (116, 121, 15, 12)]
CHEST_SPOTS = [(204, 32), (194, 104), (26, 46), (68, 90), (146, 44), (96, 100), (132, 134), (178, 74), (84, 60)]


def dress(L):
    # ---- the Table: what he left there
    K.put(L, [("sn_anchor_post", 98, 48, 4), ("sn_anchor_post", 134, 48, 4), ("sn_cairn", 126, 60, 4), ("sn_rope_coil", 104, 50, 3), ("sn_rope_coil", 129, 53, 3), ("ds_kodo_skull_giant", 142, 60, 6)], nudge=4)
    K.put(L, [("sn_rock_arch", 100, 82, 11), ("sn_rock_spire", 146, 112, 9), ("sn_rock_spire", 78, 122, 8), ("sn_layered_stack", 154, 94, 7), ("sn_rock_arch", 40, 62, 9)], nudge=5)
    # ---- Spur: whoever's still looking after them
    K.put(L, [("sn_hide_tent", 104, 116, 7), ("tau_hide_tent_small", 128, 114, 6), ("ds_unclaimed_tent", 126, 131, 6)], road_ok=True, nudge=5)
    K.put(L, [("tau_cook_fire", 118, 126, 4), ("tau_hitching_post", 108, 124, 3), ("ds_water_trough", 122, 118, 4), ("ds_jars_baskets", 110, 114, 3), ("tau_drying_rack", 130, 122, 4), ("ds_horn_ring", 116, 134, 5), ("sn_windsock", 124, 110, 5), ("fe_reeds", 96, 126, 3), ("fe_reeds", 136, 126, 3), ("tau_timber_stack", 112, 133, 3)], nudge=5)
    # ---- the canyons
    K.put(L, [("sn_rock_arch", 196, 30, 8), ("sn_layered_stack", 180, 42, 6), ("ds_gelkis_totem", 172, 60, 6), ("ds_burial_marker", 206, 48, 5), ("sn_rib_bones", 160, 60, 4), ("ds_kodo_ribcage", 48, 40, 6), ("sn_split_stone", 30, 52, 6), ("ds_spirit_cairn", 72, 60, 4), ("ds_watch_post", 22, 34, 7), ("sn_rock_spire", 62, 44, 6)], nudge=5)
    # ---- the box canyons
    K.put(L, [("ds_magram_stakes", 176, 100, 4), ("ds_magram_stakes", 190, 106, 4), ("tau_hitching_post", 184, 102, 3), ("sn_cook_fire", 192, 96, 3), ("ds_unclaimed_tent", 196, 90, 6), ("ds_unclaimed_tent", 178, 88, 6), ("sn_toppled_column", 58, 104, 5), ("sn_boulder_red", 36, 104, 5), ("ds_kodo_spine", 68, 74, 4)], nudge=5)
    # ---- the Draw
    K.put(L, [("ds_gelkis_stones", 128, 78, 5), ("sn_boulder_red", 100, 78, 4), ("sn_kodo_skull", 122, 104, 3), ("ds_dead_mesquite", 134, 92, 5), ("sn_layered_stack", 96, 108, 6)], nudge=5)


dress_module(globals(), SPEC, rock_h=3.2, dark=0.0,
             ground=[("cool", D.COOL, SHADE.grow(0.2), 8.0, 1.2), ("wet", D.SPRING, NOSTRILS.grow(3.5), 8.0, 2.0), ("yard", (D.SN + "sn_camp_dirt.png", 1.12, 0.75, (1.04, 1.0, 0.92)), YARD, 9.0, 1.4, True)],
             shades=[(SHADE, (0.56, 0.58, 0.78), 0.35)],
             glows=[(S.many([S.ell(118, 126, 1, 1), S.ell(192, 96, 1, 1)]), (255, 190, 110), 7.0, 0.3)])
K.install(globals(), SPEC, "You can hear them. There's the tearing noise that they make when they're eating, and there's a bell, a long way back. There's the shadow of a cow going over your boots. It stops, and it has a look at you, and it goes round. There isn't a cow.", 8717, D.TREES, D.CLUTTER, spacing=8.5, grove_keep=0.4)
