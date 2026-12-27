"""
Hand-built: the Bone Country (240x212), level 47-50, prestige 5 (docs/bone_country_brief.md, 26 Dec 2026).

THE PLACE. It's one skeleton. It's lying on its side with its mouth open, and it's so big that nobody who lives on it has ever seen the shape; you can only tell from the map. You walk in between the teeth, and the town's in the skull. A river goes down the
inside of the spine. There's a wood between each pair of ribs. There's a hand lying open in the south, and a leg that was broken, and a tail.

    Brow ............... the town, inside the skull (62,48)         The Basin ......... the hip, with a salt lake in it (198,112)
    The Teeth .......... the way in (36,90)                         The Long Thigh .... the leg, and the Break in it (178,150)
    The Canal .......... the spine, and the river in it (140,40)    The Open Hand ..... five fingers (118,176)
    The Ribwoods ....... six woods between seven ribs (136,86)      The Tail .......... down the east side (224,160)
    The Meal ........... the pale flats, south-west (40,156)

HARD CONTRACTS (world/homebrew_zones.py)
  (4, 90) <-> The Abyssal Sands   (171, 146) <-> the Long Bone   (80, 44) <-> the Ear   (134, 154) <-> the Knuckle
"""
import math

from tools import bone_kit as D
from tools.bone_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/bone_country/baked"
NAME, REGION = "The Bone Country", D.REGION
W, H = 240, 212
MARROW, EAR, KNUCKLE = "The Long Bone", "The Ear", "The Knuckle"
HOST = ("The Abyssal Sands", (0, 0))
DOORS = {(4, 90): ("The Abyssal Sands", (13, 90)), (170, 146): (MARROW, (162, 147)), (80, 44): (EAR, (73, 47)), (134, 154): (KNUCKLE, (130, 161))}
CAVES = {(4, 90): ("ent_bn_tusks", 10, 9), (170, 146): ("ent_bn_break", 9, 9), (80, 44): ("ent_bn_ear", 7, 7), (134, 154): ("ent_bn_knuckle", 7, 7)}
START = (13, 90)
SHEET = D.country()
S = Shapes(W, H, 1901)


def _bone(a, b, r, seed, knob=1.45):
    """A long bone: thinner in the middle, and a knuckle at each end."""
    (x0, y0), (x1, y1) = a, b
    n = 6
    pts = [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n + 1)]
    return S.stroke(pts, [r * (knob if i in (0, n) else (1.05 if i in (1, n - 1) else .82)) for i in range(n + 1)], 0.35, seed=seed)


# ---- the skull, looking west with its mouth open
CRANIUM = S.poly([(38, 42), (46, 30), (60, 24), (76, 26), (87, 36), (90, 50), (86, 62), (76, 71), (58, 74), (44, 70), (36, 58)], 0.8, 3, seed=2)
BRAINPAN = S.ell(63, 49, 21.5, 18.5, 0, 0.6, 3)
SNOUT = S.poly([(40, 52), (30, 60), (16, 66), (9, 74), (11, 80), (30, 80), (50, 77), (56, 72)], 0.7, 3, seed=4)
NOSTRIL, EYE = S.ell(20, 73, 3.2, 2.0, -10, 0.2, 5), S.ell(38, 60, 4.6, 3.8, 0, 0.3, 6)
JAW = S.stroke([(90, 74), (84, 88), (70, 100), (46, 104), (22, 102), (10, 100)], [3.4, 4.4, 4.2, 3.6, 3.2, 2.2], 0.6, seed=7)
TEETH = S.many([S.poly([(x - 1.9, 79), (x + 1.9, 79), (x + 0.5, 84.8), (x - 0.5, 84.8)], 0.2, seed=10 + i) for i, x in enumerate((15, 21, 27, 33, 39, 45, 51))] + [S.poly([(x - 1.9, 101), (x + 1.9, 101), (x + 0.5, 95.4), (x - 0.5, 95.4)], 0.2, seed=20 + i) for i, x in enumerate((18, 24, 30, 36, 42, 48, 54))])
GATE = S.stroke([(66, 86), (64, 74), (63, 62)], [5.0, 4.0, 4.0], 0.3, seed=30)
NECKGATE = S.stroke([(80, 56), (94, 58)], [3.6, 3.6], 0.3, seed=31)
SKULL = ((CRANIUM - BRAINPAN) + SNOUT - EYE - NOSTRIL) - GATE - NECKGATE
# ---- the spine: two rows of blocks with a river between them
SPINE = [(100, 52), (111, 46.5), (123, 43), (135, 41.5), (147, 42), (159, 44.5), (171, 49), (182, 56), (192, 65), (200, 76), (205, 88)]
TAIL = [(218, 112), (225, 122), (229, 133), (230, 144), (229, 155), (225, 166), (218, 176), (209, 185), (198, 192), (186, 197), (174, 200)]


def _along(pts, i):
    a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
    d = math.hypot(b[0] - a[0], b[1] - a[1])
    return (b[0] - a[0]) / d, (b[1] - a[1]) / d


def _vertebrae():
    out = []
    for i, (x, y) in enumerate(SPINE):
        tx, ty = _along(SPINE, i)
        nx, ny = ty, -tx                                        # up, off its back
        turn = math.degrees(math.atan2(ty, tx))
        for side in (1, -1):
            out.append(S.ell(x + nx * 6.2 * side, y + ny * 6.2 * side, 4.0, 2.6, turn, 0.4, 40 + i * 3 + side))
        out.append(S.stroke([(x + nx * 7, y + ny * 7), (x + nx * 15 - tx * 3, y + ny * 15 - ty * 3)], [1.7, 0.7], 0.3, seed=80 + i))
    for i, (x, y) in enumerate(TAIL):
        tx, ty = _along(TAIL, i)
        r = 3.4 - i * .22
        out.append(S.ell(x, y, r * 1.15, r, math.degrees(math.atan2(ty, tx)), 0.3, 100 + i))
        if i < 7:
            out.append(S.stroke([(x + ty * r, y - tx * r), (x + ty * (r + 4.5 - i * .4) - tx * 2, y - tx * (r + 4.5 - i * .4) - ty * 2)], [1.1, 0.5], 0.2, seed=120 + i))
    return S.many(out)


VERTEBRAE = _vertebrae()
FORDS = S.many([S.ell(117, 45, 3.6, 5, 0, 0.3, 130), S.ell(153, 43, 3.6, 5, 0, 0.3, 131), S.ell(187, 60, 4.4, 5, 0, 0.3, 132)])
RIVER = S.stroke([(94, 58), *SPINE, (204, 98), (200, 106)], [1.6, *[2.5] * 11, 2.6, 3.0], 0.5, seed=133)
# ---- the ribs
_RIBS = [(104, 60, 60, -3), (117, 55, 68, -4), (130, 52, 74, -5), (143, 52, 76, -6), (156, 54, 74, -8), (169, 58, 66, -10), (181, 68, 32, -4)]
RIBS = S.many([S.stroke([(x, y), (x + 7, y + n * .28), (x + 8, y + n * .55), (x + 3, y + n * .8), (x + back - 4, y + n)], [2.4, 2.3, 2.1, 1.7, 0.8], 0.4, seed=140 + i) for i, (x, y, n, back) in enumerate(_RIBS)])
BROKEN = S.many([S.ell(125, 86, 4, 5, 0, 0.4, 150), S.ell(164, 84, 4, 5, 0, 0.4, 151), S.ell(151, 112, 5, 4, 0, 0.4, 152)])
# ---- the arm, and the hand
BLADE = S.poly([(92, 74), (100, 84), (98, 100), (90, 98), (86, 84)], 0.5, 3, seed=160)
ARM = S.many([_bone((88, 104), (76, 134), 3.0, 161), _bone((74, 142), (90, 166), 2.2, 162), _bone((82, 139), (97, 161), 2.0, 163)])
PALM = (110, 177)
CARPALS = S.many([S.ell(x, y, 2.2, 1.9, 0, 0.3, 170 + i) for i, (x, y) in enumerate(((97, 170), (100, 175), (102, 166), (98, 181), (103, 186)))])


def _finger(angle, lengths, r, seed, bend=0.0):
    x, y, out, tips = PALM[0], PALM[1], [], []
    a = math.radians(angle)
    x, y = x + 9 * math.cos(a), y + 9 * math.sin(a)
    for i, n in enumerate(lengths):
        x1, y1 = x + n * math.cos(a), y + n * math.sin(a)
        out.append(_bone((x, y), (x1, y1), r * (1 - .14 * i), seed + i, 1.3))
        tips.append((x1, y1))
        x, y = x1 + (r * 2 + 1.6) * math.cos(a), y1 + (r * 2 + 1.6) * math.sin(a)
        a += math.radians(bend)
    return out


FINGERS = S.many(_finger(-82, (6, 4), 1.9, 180, 10) + _finger(-38, (9, 7, 5), 1.9, 184, 8) + _finger(-10, (10, 8, 5), 2.0, 188, 6) + _finger(16, (9, 7, 5), 1.9, 192, -4) + _finger(46, (7, 5, 3), 1.7, 196, -10))
# ---- the hip and the leg
HIP = S.many([S.stroke([(198 + 22 * math.cos(math.radians(t)), 112 + 16 * math.sin(math.radians(t))) for t in range(a, b + 1, 12)], [w] * len(range(a, b + 1, 12)), 0.5, seed=200 + i) for i, (a, b, w) in enumerate(((-64, 44, 3.0), (118, 206, 3.2)))])
THIGH = _bone((186, 132), (164, 168), 3.8, 204, 1.6)
CALLUS = S.ell(175, 150, 7.0, 6.0, -58, 0.8, 205)
SHIN = S.many([_bone((172, 176), (204, 172), 2.6, 206), _bone((210, 172), (212, 180), 1.0, 208)])
BREAK = S.ell(166, 147, 6, 5, 0, 0.3, 209)
MOUTHPLATE = S.ell(134, 154, 5, 4, 0, 0.3, 210)
WOODS_FLOOR = S.poly([(100, 60), (118, 54), (142, 51), (168, 57), (188, 72), (186, 104), (170, 122), (140, 130), (112, 124), (96, 100)], 3.0, 5, seed=211)
WOODS = S.many([S.stroke([(x + 13, y + 14), (x + 14.5, y + n * .5), (x + 10, y + n * .74)], [2.6, 3.0, 1.8], 1.2, seed=220 + i) for i, (x, y, n, back) in enumerate(_RIBS[:-1])]) - S.many([S.ell(125, 86, 7, 6, 0, 1, 230), S.ell(164, 84, 7, 6, 0, 1, 231)])
GOLDWOOD = S.poly([(142, 56), (168, 60), (170, 100), (148, 118), (142, 90)], 2.4, 5, seed=232)
BASIN = S.ell(198, 112, 17, 11.5, 0, 1.0, 240)
LAKE = S.ell(198, 112, 9.5, 5.6, 0, 1.0, 241)
EYEPOOL = S.ell(38, 60, 3.6, 2.9, 0, 0.4, 242)
MEALPITS = S.many([S.ell(28, 134, 10, 7, 0, 1.6, 250), S.ell(52, 168, 12, 8, 0, 1.6, 251), S.ell(24, 182, 9, 7, 0, 1.6, 252)])
PALMGROUND = S.ell(111, 177, 12, 11, 0, 1.4, 253)
DUNES = S.many([S.stroke(p, w, 0.8, seed=260 + i) for i, (p, w) in enumerate((([(10, 120), (30, 116), (56, 120)], [0.6, 2.4, 0.5]), ([(8, 152), (28, 150), (52, 148), (70, 152)], [0.5, 2.6, 2.4, 0.5]), ([(36, 194), (60, 190), (84, 194)], [0.5, 2.4, 0.5]), ([(140, 146), (152, 142), (158, 136)], [0.5, 1.8, 0.5]), ([(104, 146), (118, 142), (126, 144)], [0.4, 1.8, 0.4]),
                                                                                                    ([(200, 146), (212, 142)], [0.5, 1.8]), ([(150, 190), (164, 188), (176, 186)], [0.5, 2.0, 0.5]), ([(120, 18), (140, 15), (164, 18)], [0.5, 2.2, 0.5]), ([(204, 40), (218, 52), (224, 68)], [0.5, 2.4, 0.5]), ([(12, 24), (24, 32), (28, 46)], [0.5, 2.2, 0.5]))) ])
ROADS = {"in": ([(0, 90), (30, 90), (62, 89), (65, 76), (63, 62)], 2.0), "throat": ([(66, 89), (76, 78), (104, 108), (110, 126)], 1.7), "under": ([(110, 126), (136, 136), (162, 134), (178, 126)], 2.0), "hip": ([(178, 126), (188, 120), (198, 120)], 1.6), "back": ([(84, 56), (94, 40), (118, 30), (146, 26), (176, 32), (200, 48), (214, 72), (218, 92)], 1.7),
         "ford_a": ([(118, 30), (117, 45), (119, 66), (124, 96), (118, 124)], 1.5), "ford_b": ([(152, 28), (153, 43), (158, 66), (158, 96), (148, 124)], 1.5), "break": ([(162, 134), (162, 147)], 1.7), "south": ([(60, 92), (62, 116), (54, 144), (72, 176), (96, 194), (110, 180)], 1.8), "hand": ([(110, 180), (120, 164), (126, 150), (142, 142), (162, 146)], 1.7), "meal": ([(54, 144), (34, 152), (26, 172)], 1.4),
         "tail": ([(194, 122), (206, 138), (216, 152), (208, 164), (188, 186), (168, 184), (150, 186), (140, 192)], 1.6)}
RIM = (S.poly([(-20, -20), (260, -20), (260, 8), (220, 6), (180, 9), (140, 5), (100, 8), (60, 5), (24, 9), (-20, 12)], 2.6, 5, seed=270) + S.poly([(-20, 0), (6, 12), (4, 40), (7, 70), (3, 82), (-20, 83)], 2.0, 5, seed=271) + S.poly([(-20, 98), (4, 99), (6, 130), (3, 164), (7, 200), (-20, 232)], 2.0, 5, seed=272)
       + S.poly([(260, 0), (235, 18), (237, 60), (234, 100), (238, 150), (235, 190), (238, 232), (260, 232)], 2.0, 5, seed=273) + S.poly([(-20, 232), (-20, 206), (50, 204), (110, 207), (170, 208), (220, 205), (260, 208), (260, 232)], 2.0, 5, seed=274))
BONES = SKULL + JAW + TEETH + VERTEBRAE + (RIBS - BROKEN) + BLADE + ARM + CARPALS + FINGERS + HIP + (THIGH + CALLUS) - BREAK + SHIN - MOUTHPLATE
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 4, 90, 9, 7), ("ell", 74, 47, 5, 4)], fords=[], thicket=None, chasm=None, water=(RIVER - FORDS) + LAKE + EYEPOOL, wood=WOODS, clear=BRAINPAN + PALMGROUND + BASIN + MEALPITS, rock=RIM + BONES)
CLEARINGS = [(13, 90, 8, 6), (162, 147, 6, 5), (73, 47, 5, 4), (130, 161, 6, 5), (63, 49, 19, 16), (111, 177, 10, 9)]
BLUEBELL_PATCHES = [(130, 150, 6, 4), (216, 60, 5, 6)]
TRODDEN = []
LIFT, TINT = (1.12, 1.12), (1.0, 1.0, 1.0)
NPC_POSITIONS = {"bnc_innkeeper": (54, 42), "bnc_shop": (72, 42), "bnc_smith": (74, 56), "bnc_mayor": (63, 46), "bnc_setter": (50, 52), "bnc_troll": (58, 58), "bnc_orc": (68, 60), "bnc_undead": (62, 36), "bnc_tauren": (70, 50), "bnc_carver": (56, 50), "bnc_goblin": (76, 50)}
SUBZONES = [("Brow", 34, 24, 58, 52, None), ("The Teeth", 6, 78, 66, 26, None), ("The Canal", 94, 24, 112, 30, None), ("The Ribwoods", 98, 54, 80, 74, None), ("The Basin", 178, 92, 44, 38, None), ("The Long Thigh", 150, 130, 44, 48, None), ("The Open Hand", 92, 146, 58, 56, None), ("The Tail", 196, 130, 42, 74, None), ("The Meal", 8, 108, 76, 96, None)]
NO_TREES = [(63, 49, 26, 22), (111, 177, 13, 12), (198, 112, 20, 14), (30, 90, 30, 6), (28, 134, 10, 7), (52, 168, 12, 8), (24, 182, 9, 7)]
CHEST_SPOTS = [(14, 40), (100, 16), (226, 40), (232, 190), (14, 198), (150, 72), (184, 90), (84, 122)]
NPCS = {"teeth": (44, 90), "ribs": (124, 122), "basin": (186, 118), "hand": (106, 172), "break": (156, 140)}
SPOTS = {"break": [160, 150], "palm": [112, 178], "thumb": [116, 158], "basin": [184, 112], "rib_a": [132, 100], "rib_b": [158, 74], "rib_c": [176, 96], "canal": [117, 40], "teeth": [30, 90], "tail_tip": [166, 194], "meal_a": [30, 134], "meal_b": [52, 166], "meal_c": [26, 180], "eye": [46, 52], "square": [64, 52]}


def dress(L):
    # ---- Brow: a town with one very big room
    K.put(L, [("ps_bone_hut", 50, 38, 8), ("cs_patched_shelter", 72, 36, 7), ("ps_bone_hut", 78, 60, 7), ("cs_refugee_longhouse", 60, 33, 9), ("ps_bone_hut", 47, 58, 7), ("cs_camp_kettle", 63, 52, 3), ("na_sorted_bones", 56, 46, 5), ("bn_altar", 66, 40, 6), ("cs_washing_line", 58, 62, 5), ("cs_cutters_rack", 74, 53, 4), ("cs_salvaged_blocks", 70, 63, 5), ("cv_bone_signpost", 60, 68, 4), ("cs_mismatched_chairs", 66, 56, 4), ("cs_fruit_stall", 70, 44, 5)], road_ok=True, nudge=5)
    # ---- the Teeth, and outside the skull
    K.put(L, [("cv_bone_signpost", 18, 86, 4), ("bn_spine", 14, 48, 8), ("dw_bone_nest", 26, 24, 5), ("dw_bone_nest", 26, 46, 5)], road_ok=True, nudge=4)
    # ---- the Canal and the high ground at his back
    K.put(L, [("cs_lift_pulley", 120, 36, 5), ("bn_crystals", 142, 34, 4), ("bn_crystals", 178, 42, 5), ("dw_bone_nest", 164, 30, 5), ("bn_ribs", 220, 30, 9), ("cs_salvaged_blocks", 108, 34, 4), ("bn_skull", 226, 84, 7), ("cs_rope_ladder", 136, 30, 4)], nudge=5)
    # ---- the Ribwoods
    K.put(L, [("bn_fungus", 114, 80, 5), ("bn_fungus", 142, 104, 5), ("mu_rib_geode", 130, 72, 5), ("bn_fungus", 176, 84, 5), ("ps_bone_hut", 128, 126, 7), ("cs_camp_kettle", 122, 128, 3), ("bn_tree_thread", 140, 122, 9), ("bn_heap", 164, 112, 5)], nudge=5)
    # ---- the Basin
    K.put(L, [("bn_salt", 188, 106, 5), ("bn_salt", 208, 106, 6), ("bn_salt", 206, 118, 5), ("bn_crystals", 190, 120, 4), ("cs_washing_line", 184, 122, 5), ("cs_salvaged_blocks", 180, 116, 4)], nudge=5)
    # ---- the Long Thigh, with a splint on it
    K.put(L, [("na_scaffold_tower", 184, 146, 9), ("na_scaffold_tower", 168, 160, 8), ("ud_dig_scaffold", 180, 158, 8), ("cs_lift_pulley", 156, 152, 5), ("na_sorted_bones", 154, 140, 5), ("bn_marrow_spout", 160, 156, 5), ("cs_patched_shelter", 152, 134, 6), ("bn_rack", 158, 164, 5)], nudge=5)
    # ---- the Open Hand
    K.put(L, [("ps_bone_hut", 106, 168, 7), ("ps_bone_hut", 116, 184, 7), ("cs_patched_shelter", 104, 182, 6), ("cs_camp_kettle", 111, 176, 3), ("cs_washing_line", 118, 172, 5), ("fe_garden_bed", 112, 188, 4)], nudge=5)
    # ---- the Tail and the Meal
    K.put(L, [("bn_ribs", 212, 158, 8), ("bn_skull", 200, 180, 7), ("dw_bone_nest", 220, 194, 5), ("bn_spine", 34, 160, 8), ("bn_rack", 28, 140, 5), ("cs_cutters_rack", 36, 132, 4), ("cs_salvaged_blocks", 24, 130, 5), ("ps_bone_hut", 60, 164, 7), ("bn_heap", 48, 172, 5), ("cs_lift_pulley", 56, 172, 5), ("bn_skull", 18, 176, 7), ("bn_arch", 40, 188, 8), ("bn_ribs", 66, 130, 7), ("bn_tusks", 82, 200, 7), ("cs_salvaged_blocks", 30, 184, 4)], nudge=5)


dress_module(globals(), SPEC, rock_h=4.2, dark=0.0, floor=[("bones", D.BONE, BONES.grow(0.8)), ("old", D.OLD, (JAW + ARM + HIP).grow(0.8)), ("teeth", D.NEW, TEETH.grow(0.6)), ("new", D.NEW, (CALLUS - BREAK).grow(0.8)), ("rim", D.LOW, RIM.grow(0.8))],
             ground=[("pan", D.OLD, BRAINPAN + GATE + NECKGATE, 4.0, 1.4, True), ("throat", D.OLD, S.poly([(10, 82), (56, 79), (74, 78), (78, 88), (66, 97), (40, 100), (10, 98)], 0.8, 3, seed=280), 3.0, 2.4, True), ("woods", D.RUST, WOODS_FLOOR, 3.0, 3.0, True), ("deep", D.RUST_DEEP, WOODS, 4.0, 2.4, False), ("goldwood", D.GOLD, GOLDWOOD, 4.0, 3.0, True),
                     ("salt", D.SALT, BASIN, 3.6, 2.2, True), ("canal", D.CANAL, RIVER.grow(1.6), 4.0, 1.4, False), ("moss", D.MOSS, RIVER.grow(3.4) - VERTEBRAE, 2.4, 1.6, False), ("pits", D.SPONGE, MEALPITS, 3.4, 2.0, True), ("dunes", D.DRIFT, DUNES, 3.0, 2.6, False), ("palm", D.FLAGS, PALMGROUND, 3.0, 2.0, True), ("break", D.SPONGE, BREAK, 4.0, 1.4, True)],
             glows=[(BONES, (255, 246, 220), 2.4, 0.08), (CALLUS, (255, 120, 110), 6.0, 0.24), (BREAK, (255, 90, 80), 5.0, 0.24), (LAKE, (120, 255, 230), 5.0, 0.18), (RIVER, (110, 240, 220), 3.0, 0.12), (BRAINPAN, (255, 214, 150), 4.0, 0.10)])
K.install(globals(), SPEC, "There are two white hills with a road going in between them, and there's a row of white stones along the bottom of the one, and along the top of the other. You're well inside before you count them. They're teeth.", 19011, D.TREES, D.CLUTTER, spacing=6.6, grove_keep=0.95)
