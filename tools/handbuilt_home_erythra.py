"""
Hand-built: Erythra (214x180), level 27-30, prestige 5 (docs/erythra_brief.md, 27 Dec 2026).

THE PLACE. It snows, and the snow's red, and it's warm. It comes down in a slow beat, and every beat of it leaves a ridge, so the drifts lie in rings round the one place where it falls the hardest. There's a pine wood under all of it. You can see the tops of the trees. Where a drift's caved
in there's a hollow, and you can go down, and it's still a wood down there, with the light coming red through the roof. Along the top, where the red doesn't get to, it's winter.

    Emberley ........... the town, in the biggest hollow (106,138)      The Treetops ...... only the tops are showing (62,92)
    The Thickfall ...... the middle of the rings (112,64)               Old Harrow ........ a village, up to its chimneys (178,54)
    The Sunk Wood ...... a hollow with nobody in it (38,54)             The White Edge .... where it stops, and it's cold (110,16)
    The Link ........... an iron ring, as big as a street (42,142)      The Takings ........... where they've dug it out, down to the white (176,128)

HARD CONTRACTS (world/homebrew_zones.py)
  (106, 176) <-> The Undelivered   (176, 112) <-> the Warmworks   (186, 38) <-> the Long Flue   (26, 30) <-> the Cold Cellar
"""
import math

from tools import erythra_kit as D
from tools.erythra_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/erythra/baked"
NAME, REGION = "Erythra", D.REGION
W, H = 214, 180
WORKS, FLUE, CELLAR = "The Warmworks", "The Long Flue", "The Cold Cellar"
HOST = ("The Undelivered", (0, 0))
DOORS = {(106, 176): ("The Undelivered", (106, 167)), (176, 112): (WORKS, (176, 121)), (186, 38): (FLUE, (186, 46)), (26, 30): (CELLAR, (31, 37))}
CAVES = {(106, 176): ("ent_ey_way", 8, 8), (176, 112): ("ent_ey_works", 10, 9), (186, 38): ("ent_ey_flue", 7, 7), (26, 30): ("ent_ey_cellar", 7, 6)}
START = (106, 167)
SHEET = D.red()
S = Shapes(W, H, 2703)
EYE = (112, 64)


def _arc(r, a0, a1, w, seed, squash=.74, rough=.9):
    """A piece of one of the rings that the snow lies in."""
    n = max(6, int(abs(a1 - a0) / 9))
    pts = [(EYE[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), EYE[1] + r * squash * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    return S.stroke(pts, [w * (.35 if i in (0, n) else 1) for i in range(n + 1)], rough, seed=seed)


# ---- the hollows: the wood that's underneath
TOWN = S.poly([(78, 130), (88, 122), (106, 119), (126, 122), (136, 132), (134, 146), (122, 154), (104, 157), (86, 153), (77, 143)], 1.6, 5, seed=1)
SUNK = S.poly([(16, 46), (26, 36), (44, 34), (58, 42), (62, 56), (54, 70), (38, 75), (22, 70), (14, 58)], 2.0, 5, seed=2)
HARROW = S.poly([(158, 44), (170, 36), (188, 36), (198, 46), (198, 62), (186, 72), (168, 71), (157, 60)], 1.6, 5, seed=3)
CUT = S.poly([(152, 112), (166, 104), (188, 104), (202, 114), (202, 136), (190, 150), (168, 152), (152, 140)], .6, 5, seed=4)
STEPS = [S.poly([(177 + (x - 177) * k, 128 + (y - 128) * k) for x, y in ((152, 112), (166, 104), (188, 104), (202, 114), (202, 136), (190, 150), (168, 152), (152, 140))], .4, 5, seed=5 + i) for i, k in enumerate((.78, .54, .3))]
HOLLOWS = TOWN + SUNK + HARROW
# ---- the rings
CRESTS = S.many([_arc(24, 200, 320, 1.5, 20), _arc(24, 20, 130, 1.5, 21), _arc(40, 160, 238, 2.1, 22), _arc(40, 300, 395, 2.1, 23), _arc(40, 62, 118, 2.0, 24), _arc(57, 186, 222, 2.3, 25), _arc(57, 128, 158, 2.2, 26), _arc(57, 330, 352, 2.0, 27), _arc(74, 140, 164, 2.2, 28), _arc(74, 24, 42, 2.2, 29), _arc(91, 132, 146, 2.0, 30)]) - HOLLOWS.grow(4) - CUT.grow(4)
BANDS = S.many([_arc(r, 0, 360, 4.4, 40 + i, rough=1.4) for i, r in enumerate((32, 49, 66, 83, 100))])
LOW = S.many([_arc(r, 0, 360, 2.6, 50 + i, rough=1.4) for i, r in enumerate((24, 40, 57, 74, 91))])
FALL = S.ell(*EYE, 15, 11, 0, 1.4, 60)
# ---- the top, where it's only winter
EDGE = S.poly([(-20, -20), (240, -20), (240, 20), (206, 24), (186, 20), (164, 25), (142, 19), (118, 24), (92, 18), (70, 25), (46, 21), (36, 30), (18, 27), (-20, 34)], 3.0, 5, seed=61)
BARE = S.many([S.ell(20, 94, 11, 7, 10, 1.8, 62), S.ell(148, 168, 14, 6, 0, 1.8, 63), S.ell(204, 88, 9, 10, 0, 1.6, 64)])
# ---- the Link: iron, and most of one end's gone under
RING = S.ell(42, 142, 21, 13.5, -14, .3, 70) - S.ell(42, 142, 14.4, 7.4, -14, .3, 71)
LINK = RING - S.poly([(48, 150), (70, 134), (74, 158), (50, 164)], 1.2, 5, seed=72) - S.stroke([(34, 160), (36, 146)], [3.4, 3.4], .2, seed=73)
SCARS = S.many([S.stroke([(24, 130), (46, 126)], [.5, .5], .1, seed=74), S.stroke([(22, 142), (25, 152)], [.5, .5], .1, seed=75)])
HEAP = S.ell(62, 148, 9, 8, 0, 1.6, 76)
ROADS = {"in": ([(106, 180), (106, 166), (106, 154), (106, 138)], 2.2), "fall": ([(106, 124), (106, 106), (112, 94), (112, 74)], 2.0), "wood": ([(106, 106), (82, 98), (62, 88), (54, 72), (40, 56)], 1.8), "harrow": ([(112, 94), (140, 90), (152, 74), (164, 58), (178, 54)], 1.8), "cut": ([(132, 140), (144, 136), (156, 128), (172, 124)], 1.9),
         "link": ([(82, 142), (72, 136), (64, 126), (44, 122), (36, 130), (36, 146), (42, 142)], 1.7), "edge": ([(112, 58), (110, 40), (106, 26), (80, 22), (52, 26), (31, 38)], 1.7), "works": ([(172, 124), (176, 120)], 2.0), "flue": ([(180, 54), (186, 46)], 1.7), "east": ([(178, 60), (188, 80), (186, 100)], 1.6), "west": ([(62, 88), (40, 100), (34, 118)], 1.6)}
RIM = (S.poly([(-20, -20), (240, -20), (240, 5), (196, 8), (150, 4), (108, 8), (64, 4), (30, 8), (-20, 5)], 2.4, 5, seed=80) + S.poly([(-20, 0), (6, 16), (4, 52), (8, 88), (3, 126), (7, 160), (-20, 200)], 2.4, 5, seed=81) + S.poly([(240, 0), (208, 16), (211, 56), (206, 98), (211, 140), (207, 168), (240, 200)], 2.2, 5, seed=82)
       + S.poly([(-20, 200), (-20, 164), (20, 169), (58, 172), (94, 170), (98, 200)], 2.0, 5, seed=83) + S.poly([(116, 200), (118, 170), (150, 176), (190, 170), (240, 166), (240, 200)], 2.0, 5, seed=84))
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 106, 174, 8, 8)], fords=[], thicket=None, chasm=None, bridges=None, water=None, wood=None, clear=TOWN + CUT + FALL, rock=RIM + CRESTS + LINK)
CLEARINGS = [(106, 167, 7, 6), (176, 121, 7, 6), (186, 46, 5, 4), (31, 37, 6, 5), (106, 138, 24, 14), (112, 64, 12, 9), (42, 142, 12, 6)]
BLUEBELL_PATCHES = [(140, 104, 7, 5), (88, 72, 6, 5)]
TRODDEN = []
LIFT, TINT = (1.0, 1.0), (1.0, 1.0, 1.0)
NPC_POSITIONS = {"ery_innkeeper": (92, 134), "ery_shop": (120, 132), "ery_smith": (124, 142), "ery_mayor": (108, 134), "ery_bell": (100, 128), "ery_troll": (90, 146), "ery_orc": (114, 148), "ery_undead": (100, 146), "ery_tauren": (86, 138), "ery_runner": (112, 140), "ery_widow": (96, 140)}
SUBZONES = [("Emberley", 78, 120, 58, 38, None), ("The Thickfall", 92, 48, 40, 32, None), ("The Sunk Wood", 14, 34, 48, 42, None), ("The Link", 18, 124, 52, 36, None), ("The Treetops", 44, 78, 44, 32, None), ("Old Harrow", 156, 36, 42, 36, None), ("The White Edge", 36, 6, 150, 20, None), ("The Takings", 152, 104, 50, 48, None)]
NO_TREES = [(106, 138, 30, 20), (112, 64, 17, 13), (177, 128, 27, 25), (42, 142, 22, 14), (106, 168, 8, 9), (178, 54, 18, 15)]
CHEST_SPOTS = [(14, 112), (200, 26), (148, 160), (72, 160), (74, 56), (142, 40), (22, 160), (204, 76)]
NPCS = {"fall": (120, 72), "wood": (48, 60), "link": (30, 124), "harrow": (170, 60), "edge": (112, 28)}
SPOTS = {"square": [106, 140], "eye": [112, 64], "sunk": [36, 52], "sunk_b": [28, 62], "link": [42, 142], "link_b": [32, 139], "harrow_a": [172, 48], "harrow_b": [190, 56], "harrow_c": [176, 66], "edge_a": [80, 21], "edge_b": [146, 24], "cut": [176, 130], "tops": [62, 92], "bare": [20, 94]}


def dress(L):
    # ---- Emberley: a street under the snow, and every chimney goes up through the roof of it
    K.put(L, [("ey_cabin", 88, 128, 9), ("ey_cabin", 124, 128, 9), ("ey_cabin", 84, 148, 8), ("ey_cabin", 128, 148, 8), ("ey_small_cabin", 106, 126, 8), ("ey_small_cabin", 118, 152, 7), ("ey_small_cabin", 94, 152, 7), ("cs_camp_kettle", 104, 142, 4), ("cs_washing_line", 98, 134, 5), ("cs_washing_line", 116, 136, 5), ("ey_pine_tall", 80, 138, 10), ("ey_pine_tall", 132, 138, 10), ("cs_salvaged_blocks", 126, 134, 4), ("ey_pine_tall", 98, 122, 9), ("ey_pine_tall", 114, 122, 9), ("ey_pine_trio", 82, 142, 8), ("ey_pine_trio", 130, 143, 8), ("ey_pine_tall", 110, 156, 9)], road_ok=True, nudge=5)
    K.put(L, [("ey_chimney", 88, 117, 6), ("ey_chimney_stone", 106, 114, 6), ("ey_chimney", 124, 117, 6), ("ey_chimney_stone", 73, 146, 6), ("ey_chimney", 139, 146, 6), ("ey_chimney", 96, 161, 5), ("ey_chimney_stone", 118, 160, 5)], nudge=4)
    # ---- the Sunk Wood
    K.put(L, [("ey_pine_tall", 24, 46, 12), ("ey_pine_tall", 50, 42, 12), ("ey_pine_trio", 22, 64, 11), ("ey_pine_tall", 54, 64, 12), ("ey_dead", 34, 44, 8), ("ey_pine_trio", 40, 70, 10), ("ey_drift", 46, 52, 8), ("ey_drift", 28, 56, 8), ("ey_pine_tall", 32, 38, 11), ("ey_pine_tall", 42, 40, 11), ("ey_pine_trio", 18, 54, 10), ("ey_pine_tall", 60, 52, 11), ("ey_pine_tall", 30, 70, 11), ("ey_pine_tall", 48, 72, 11), ("ey_pine_trio", 40, 62, 9), ("ey_pine_tall", 46, 46, 10), ("ey_dead", 22, 58, 8), ("ey_pine_trio", 56, 58, 9)], nudge=6)
    # ---- Old Harrow
    K.put(L, [("ey_small_cabin", 166, 48, 8), ("ey_small_cabin", 184, 64, 8), ("ey_small_cabin", 192, 52, 8), ("ey_chimney", 172, 42, 6), ("ey_chimney_stone", 162, 58, 6), ("ey_chimney", 194, 64, 6), ("ey_chimney_stone", 182, 44, 6), ("cs_washing_line", 176, 56, 5), ("ey_pine_tall", 162, 48, 10), ("ey_pine_tall", 178, 40, 10), ("ey_pine_trio", 194, 46, 9), ("ey_pine_tall", 172, 68, 10), ("ey_pine_tall", 192, 68, 10), ("ey_pine_trio", 160, 64, 9), ("ey_dead", 170, 58, 7)], nudge=5)
    # ---- the Link and what's come with it
    K.put(L, [("ey_chain", 62, 142, 6), ("ey_chain", 56, 156, 5), ("ey_boulder", 24, 156, 5), ("ey_pine_bent", 66, 154, 8)], nudge=5)
    # ---- the Takings
    K.put(L, [("na_scaffold_tower", 160, 116, 9), ("na_scaffold_tower", 194, 142, 8), ("ud_dig_scaffold", 192, 116, 8), ("cs_lift_pulley", 164, 142, 6), ("cs_salvaged_blocks", 186, 126, 5), ("cs_salvaged_blocks", 166, 132, 5), ("cs_cutters_rack", 180, 140, 4)], nudge=5)
    # ---- the Treetops, the edge, and the ground between
    K.put(L, [("ey_tips", 54, 86, 7), ("ey_tips", 70, 96, 7), ("ey_tip", 60, 100, 5), ("ey_tips", 78, 86, 7), ("ey_tip", 50, 98, 5), ("ps_snow_pines", 66, 14, 8), ("ps_snow_pines", 96, 13, 8), ("ps_snow_pines", 134, 13, 8), ("ps_snow_boulder", 122, 18, 4), ("ps_snow_boulder", 162, 16, 4), ("ps_snow_pines", 176, 14, 8), ("ey_pine_bent", 146, 84, 8), ("ey_dead", 200, 90, 8), ("ey_dead", 16, 92, 8), ("ey_boulder", 88, 66, 5), ("ey_boulder", 136, 58, 5)], nudge=6)


dress_module(globals(), SPEC, rock_h=2.6, dark=0.9, sunk=[(HOLLOWS, 2.6), (CUT, 1.6), *((s, 1.6) for s in STEPS), (LOW, .5)],
             floor=[("crest", D.g("snow", 1.06), CRESTS.grow(.9)), ("iron", D.IRON, LINK.grow(.7)), ("scars", D.g("iron", 1.7), SCARS), ("rim", D.g("deep", .62), RIM.grow(.8))],
             ground=[("bands", D.SOFT, BANDS, 3.0, 2.2, False), ("low", D.DEEP, LOW, 3.0, 1.6, False), ("fall", D.g("soft", 1.05), FALL, 4.0, 3.0, True), ("edge", D.WHITE, EDGE, 5.0, 3.4, True), ("bare", D.FROST, BARE, 4.0, 2.4, True), ("hollow", D.PINE, HOLLOWS, 4.4, 1.6, False), ("mulch", D.MULCH, SUNK.grow(-5), 3.0, 3.0, False), ("ferns", D.FERN, HARROW.grow(-5), 2.6, 3.0, False),
                     ("cut", D.PACKED, CUT, 4.0, .8, True), ("cut_a", D.g("deep", .8), STEPS[0], 4.0, .6, True), ("cut_b", D.FROST, STEPS[1], 4.0, .6, True), ("cut_c", D.WHITE, STEPS[2], 4.0, .6, True), ("heap", D.g("soft", 1.0), HEAP, 3.0, 2.0, False)],
             glows=[(FALL, (255, 150, 130), 9.0, 0.22), (TOWN, (255, 170, 90), 5.0, 0.16), (SUNK, (255, 90, 80), 6.0, 0.10), (STEPS[2], (170, 210, 255), 6.0, 0.24)], shades=[(HOLLOWS, (.90, .80, .80), 2.0)])
K.install(globals(), SPEC, "It's snowing, and you put your hand out, and it's warm. It's red. It comes down very slowly, a great deal at once, and then for a moment there's none, and then it comes again. Somebody's dug the road out this morning, and it's already soft.", 27031, D.TREES, D.CLUTTER, spacing=7.5, grove_keep=0.6)
