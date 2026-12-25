"""
Hand-built The Long Shadow (226x150), level 25-28, in Kalimdor between the Barrens and Desolace (docs/long_shadow_brief.md, 25 Dec 2026).

THE DRAWING. It's a dry red basin with a shadow on it. It's the shadow of a man lying on his back, with his hat on and his arm up, and a herdsman's crook in his hand, and he's two hundred
tiles long. There isn't a man. Nobody's ever found anything that casts it. It's been there for as long as anybody can say, and it's cool in there, and it's where all of the grass is.

    Brim ................. the crown of his hat (182,75), in the east: the town          The Hatband ........ in under his chin (150,75)
    The Buttons .......... his chest (112,75): four round ponds in a row                 The Long Arm ....... the north: his arm, and the crook in his hand
    The Glare ............ the whole of the south, where there's no shade at all         The Pockets ........ his other hand, in the south-west corner of the shade
    The Knees ............ the west (54,75)                                              The Heel ........... the far west, where his boots are, and the way down

HARD CONTRACTS (world/homebrew_zones.py)
  (218, 74) <-> Central Barrens   (6, 74) <-> The Old Herd   (128, 12) <-> The Dropped Crook
"""
from tools import longshadow_kit as D
from tools.longshadow_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/long_shadow/baked_man"
NAME, REGION = "The Long Shadow", D.REGION
W, H = 226, 150
HERD, CROOK = "The Old Herd", "The Dropped Crook"
DOORS = {(218, 74): ("Central Barrens", (210, 75)), (6, 74): (HERD, (13, 75)), (128, 12): (CROOK, (128, 19))}
CAVES = {(6, 74): ("ent_gate_kodo_tusks", 7, 7), (218, 74): ("ent_town_tauren_totems", 7, 7), (128, 12): ("ent_savanna_cave", 8, 7)}
START = (210, 75)
SHEET = D.dry()
S = Shapes(W, H, 861)


def _m(pts):                                    # he was drawn with his head on the left, and he's the other way round
    return [(W - x, y) for (x, y) in pts]


LAND = S.poly([(10, 40), (30, 20), (62, 12), (96, 18), (120, 10), (150, 14), (184, 12), (208, 28), (220, 58), (221, 92), (206, 122), (176, 138), (140, 134), (104, 141), (66, 136), (32, 128), (12, 104), (5, 74)], 3.4, 9, seed=1) + S.rect(204, 66, 226, 84, 0.4, 2) + S.rect(0, 66, 18, 84, 0.4, 3) + S.rect(119, 8, 137, 26, 0.4, 4)
MESAS_ = S.many([S.ell(86, 126, 9, 5, 0, 1.6, 5), S.ell(172, 122, 10, 5, 0, 1.6, 6), S.ell(32, 40, 8, 6, 0, 1.6, 7), S.ell(196, 36, 7, 5, 0, 1.4, 8), S.ell(134, 124, 6, 4, 0, 1.2, 9)])
ROCK = S.rect(-20, -20, W + 20, H + 20) - LAND + MESAS_
HAT = S.poly(_m([(30, 62), (34, 57), (56, 55), (56, 42), (62, 40), (66, 46), (66, 104), (62, 110), (56, 108), (56, 95), (34, 93), (30, 88), (33, 75)]), 0.8, seed=10)
HEAD = S.ell(W - 73, 75, 13, 14, 0, 0.4, 11)
BODY = S.poly(_m([(82, 69), (91, 67), (94, 52), (103, 47), (146, 54), (152, 75), (146, 96), (103, 103), (94, 98), (91, 83), (82, 81)]), 0.8, seed=12)
ARM = S.stroke(_m([(94, 54), (104, 38), (118, 30), (134, 31)]), 5.5, 0.4, seed=13) + S.ell(W - 134, 31, 6, 6, 0, 0.5, 14)
STAFF = S.stroke(_m([(188, 40), (134, 31), (92, 23), (82, 24), (78, 30), (82, 36), (88, 34)]), 1.9, 0.2, seed=15)
OTHER = S.stroke(_m([(94, 96), (106, 112), (126, 116), (142, 106)]), 5.2, 0.4, seed=16) + S.ell(W - 142, 105, 6, 5, 0, 0.4, 17)
LEGS = S.stroke(_m([(144, 64), (176, 60), (206, 58)]), 7.0, 0.4, smooth=False, seed=18) + S.stroke(_m([(144, 86), (174, 90), (206, 92)]), 7.0, 0.4, smooth=False, seed=19)
BOOTS = S.poly(_m([(200, 50), (212, 40), (218, 46), (214, 66), (200, 66)]), 0.5, seed=20) + S.poly(_m([(200, 84), (214, 84), (218, 104), (212, 110), (200, 100)]), 0.5, seed=21)
SHADE = HAT + HEAD + BODY + ARM + STAFF + OTHER + LEGS + BOOTS
BUTTONS = S.many([S.ell(W - x, 75, 4.2, 4.2, 0, 0.3, 30 + i) for i, x in enumerate((94, 108, 122, 136))])
YARD = S.ell(181, 75, 12, 11, 0, 1.0, 35)
ROADS = {"across": ([(214, 75), (182, 75), (160, 78), (136, 88), (104, 88), (82, 76), (44, 75), (10, 75)], 2.4), "arm": ([(136, 88), (134, 60), (116, 38), (128, 20)], 1.8), "glare": ([(160, 78), (156, 100), (120, 108), (84, 112), (58, 102), (44, 78)], 1.8)}
WOODS = S.many([S.ell(142, 60, 6, 5, 0, 1.4, 40), S.ell(100, 62, 6, 5, 0, 1.4, 41), S.ell(92, 104, 5, 4, 0, 1.2, 42), S.ell(56, 60, 6, 4, 0, 1.2, 43), S.ell(110, 100, 5, 3, 0, 1.0, 44)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=None, water=BUTTONS, water_deep=1.4, wood=WOODS, clear=YARD.grow(3), rock=ROCK)
CLEARINGS = [(210, 75, 8, 7), (14, 75, 8, 7), (128, 20, 8, 6), (181, 75, 15, 14)]
BLUEBELL_PATCHES = [(154, 118, 7, 4), (60, 24, 6, 4), (40, 116, 7, 4)]
TRODDEN = [(181, 75, 12, 9)]
LIFT, TINT = (1.05, 1.1), (1.02, 1.0, 0.96)
NPC_POSITIONS = {"lsh_innkeeper": (178, 66), "lsh_shop": (190, 70), "lsh_smith": (190, 82), "lsh_hatter": (174, 72), "lsh_shadeseller": (184, 77), "lsh_keeper": (172, 80), "lsh_cook": (180, 84), "lsh_tanner": (186, 63), "lsh_painter": (194, 76), "lsh_doctor": (176, 88), "lsh_noon": (182, 71)}
SUBZONES = [("Brim", 158, 40, 40, 72, None), ("The Hatband", 134, 60, 28, 32, None), ("The Buttons", 78, 48, 58, 56, None), ("The Long Arm", 36, 10, 116, 38, None), ("The Pockets", 70, 98, 62, 26, None), ("The Glare", 40, 118, 150, 24, None), ("The Knees", 22, 50, 56, 52, None), ("The Heel", 2, 36, 24, 78, None)]
NO_TREES = [(210, 75, 11, 9), (14, 75, 10, 9), (128, 20, 11, 9), (181, 75, 18, 17)]
CHEST_SPOTS = [(170, 28), (206, 104), (150, 128), (106, 130), (50, 122), (20, 110), (24, 54), (76, 22), (90, 74), (200, 50)]


def dress(L):
    # ---- Brim: everybody who's got any sense lives in the shade of his hat
    K.put(L, [("tau_hide_tent_small", 172, 66, 6), ("sn_hide_tent", 186, 68, 7), ("sn_hide_tent", 192, 88, 7), ("tau_hide_tent_small", 173, 86, 6)], road_ok=True, nudge=5)
    K.put(L, [("ds_watch_post", 197, 66, 7), ("sn_water_trough", 178, 78, 3), ("sn_cook_fire", 183, 87, 4), ("ds_jars_baskets", 193, 73, 3), ("sn_clay_vessel", 175, 75, 2), ("sn_drying_rack", 189, 63, 4), ("tau_totem_carved", 184, 72, 6), ("sn_streamers", 180, 63, 4), ("tau_hitching_post", 196, 80, 3), ("sn_hide_frame", 191, 65, 4), ("ds_gelkis_drum", 179, 90, 3)], nudge=5)
    # ---- the edge of it, that they mark every morning, to see if he's moved
    K.put(L, [("sn_anchor_post", 158, 44, 4), ("sn_anchor_post", 158, 106, 4), ("sn_anchor_post", 199, 60, 4), ("sn_anchor_post", 146, 50, 4), ("sn_anchor_post", 144, 104, 4), ("sn_anchor_post", 78, 50, 4), ("sn_cairn", 66, 42, 4), ("sn_cairn", 142, 36, 4)], nudge=4)
    # ---- the Buttons
    K.put(L, [("fe_reeds", 126, 70, 3), ("fe_reeds", 98, 80, 3), ("ds_desert_spring", 110, 66, 4), ("fe_tree_fern", 112, 82, 6), ("asp_wildflowers", 122, 84, 3), ("asp_willow_thicket", 88, 72, 4), ("sn_hide_banner", 134, 72, 4)], nudge=5)
    # ---- his arm, his other hand
    K.put(L, [("sn_lookout_platform", 92, 26, 7), ("sn_rock_arch", 154, 26, 8), ("sn_rock_spire", 60, 32, 7), ("sn_layered_stack", 176, 34, 6), ("ds_kodo_spine", 108, 44, 4), ("ds_spirit_cairn", 84, 108, 4), ("sn_cook_fire", 90, 112, 3), ("ds_unclaimed_tent", 78, 104, 6)], nudge=5)
    # ---- the Glare
    K.put(L, [("ds_kodo_ribcage", 118, 126, 6), ("ds_kodo_skull_giant", 60, 126, 6), ("sn_rib_bones", 156, 126, 4), ("sn_split_stone", 100, 134, 6), ("sn_toppled_column", 70, 130, 5), ("sn_rock_spire", 188, 114, 7), ("ds_dead_mesquite", 142, 118, 5), ("ds_dead_mesquite", 46, 110, 5), ("sn_kodo_skull", 128, 134, 3)], nudge=5)
    # ---- the Knees and the Heel
    K.put(L, [("ds_horn_ring", 58, 86, 5), ("sn_cairn", 40, 64, 4), ("ds_gelkis_stones", 28, 86, 5), ("sn_layered_stack", 24, 60, 6), ("tau_totem_carved", 16, 66, 6), ("tau_totem_carved", 16, 84, 6)], nudge=5)


dress_module(globals(), SPEC, rock_h=3.0, dark=0.0,
             ground=[("glare", (D.SN + "sn_cracked_clay.png", 1.18, 0.6, (1.08, 1.02, 0.88)), (LAND & S.poly([(-10, 118), (30, 108), (64, 114), (100, 122), (140, 118), (176, 108), (236, 100), (236, 170), (-10, 170)], 5.0, 9, seed=50)) - SHADE.grow(4), 6.0, 5.0), ("cool", D.COOL, SHADE.grow(-0.5), 8.0, 2.6), ("wet", D.SPRING, BUTTONS.grow(4.5) & SHADE, 9.0, 2.0),
                     ("yard", (D.SN + "sn_camp_dirt.png", 1.12, 0.75, (1.04, 1.0, 0.92)), YARD, 9.0, 1.4, True)],
             shades=[(SHADE, (0.60, 0.62, 0.80), 0.5)],
             glows=[(S.many([S.ell(183, 87, 1, 1), S.ell(90, 112, 1, 1)]), (255, 190, 110), 7.0, 0.34)])
K.install(globals(), SPEC, "It's hot, and then it isn't. You've walked over a line. It's as sharp as if it'd been cut with scissors, and it's cool on this side of it, and there's grass. You look up to see what's making it. There's just the sky.", 8617, D.TREES, D.CLUTTER, spacing=8.0, grove_keep=0.45)
