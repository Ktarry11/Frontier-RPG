"""
Hand-built: Arrebol (212x178), level 22-24 (docs/arrebol_brief.md, 27 Dec 2026).

THE PLACE. The light doesn't go, here, when the sun does. It comes down, as fine as flour, and it settles, and in the morning there's one more stripe on the hills. They've been doing it since there were evenings. You can walk up through a wet spring, and a hot summer with no rain in it, and a week of storms. The hills lie in long folds, and every stripe goes
right round every one of them.

    Ocaso .............. the town, in the bowl in the middle (104,94)     The Long Year ..... a ridge that's been dug clean, with a year showing (52,120)
    The Sieves ......... flats, where they sift it (150,138)              The Blue Week ..... seven teal stripes, one after another (38,40)
    The Undated ........ hills that nobody's read (104,30)                The Early Dark .... it's night there by the middle of the afternoon (170,48)
    Cutter's Row ....... the quarry company's camp (150,84)               The Doorstep ...... where the road comes in, and the ground stops (104,164)

HARD CONTRACTS (world/homebrew_zones.py)
  (104, 176) <-> The Crownlands   (182, 34) <-> the Long Evening   (20, 60) <-> the Wedding Cut   (192, 120) <-> the Dark Shift
"""
import math

import numpy as np

from tools import arrebol_kit as D
from tools.arrebol_kit import K
from tools.zone_shapes import PAD, R, Shape, Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/arrebol/baked"
NAME, REGION = "Arrebol", D.REGION
W, H = 212, 178
QUARRY, CUT, SHIFT = "The Long Evening", "The Wedding Cut", "The Dark Shift"
HOST = ("The Crownlands", (184, 98))
DOORS = {(104, 176): ("The Crownlands", (104, 166)), (182, 34): (QUARRY, (180, 44)), (20, 60): (CUT, (26, 66)), (192, 120): (SHIFT, (188, 128))}
CAVES = {(104, 176): ("ent_ar_way", 9, 8), (182, 34): ("ent_ar_quarry", 10, 9), (20, 60): ("ent_ar_cut", 7, 7), (192, 120): ("ent_ar_shift", 7, 7)}
START = (104, 166)
SHEET = D.dusty()
S = Shapes(W, H, 2211)
#: the hills: middle, how long, how wide, which way they lie, how high
HILLS = [(38, 40, 34, 17, -24, 1.0), (104, 28, 46, 15, 8, .95), (52, 120, 40, 15, 34, 1.05), (160, 66, 26, 13, -30, .8), (150, 156, 40, 12, -8, .75), (28, 88, 18, 11, 60, .6), (190, 86, 16, 22, 12, .8), (66, 72, 18, 10, -40, .55), (124, 122, 16, 8, 24, .5), (84, 146, 18, 9, -20, .55), (186, 152, 14, 14, 0, .6), (18, 148, 16, 20, 20, .7)]


def _height():
    """How high the land is at every point, before it's cut into stripes."""
    y, x = np.mgrid[0:S.h, 0:S.w].astype(np.float32)
    x, y = x / R - PAD, y / R - PAD
    f = .10 + .0009 * (y - x * .5) + .05 * S.noise(3) + .035 * np.sin(x / 13 + y / 21) + .03 * np.sin(y / 11 - x / 31)
    for cx, cy, a, b, rot, high in HILLS:
        t = math.radians(rot)
        u, v = ((x - cx) * math.cos(t) + (y - cy) * math.sin(t)) / a, (-(x - cx) * math.sin(t) + (y - cy) * math.cos(t)) / b
        f = f + high * np.exp(-(u * u + v * v) * 1.35)
    bowl = np.exp(-(((x - 104) / 27) ** 2 + ((y - 94) / 17) ** 2) ** 1.6)
    return f * (1 - .82 * bowl)


_F = {}


def _f():
    if "f" not in _F:
        _F["f"] = _height()
    return _F["f"]


STEP = .056
WIDE = (1.3, .6, .9, .5, 1.2, .8, .5, .7, 1.0, .6, 1.1, .6, .8, .7)
_edges = np.cumsum((0,) + WIDE * 4) * STEP - .06


def _stripes(color):
    def make():
        f, m = _f(), np.zeros((S.h, S.w), bool)
        for i in range(len(_edges) - 1):
            if D.ORDER[i % len(D.ORDER)] == color:
                m |= (f >= _edges[i]) & (f < _edges[i + 1])
        return m
    return Shape(S, make)


STRIPES = {c: _stripes(c) for c in ("violet", "carmine", "tangerine", "gold", "cream", "rose", "teal")}
STEEP = {i: Shape(S, (lambda i=i: _f() >= _edges[i])) for i in range(3, 24, 3)}
# ---- the Blue Week: seven of them, one after another, and there's a thin line of cream between each
WEEK = S.many([S.stroke([(13, 27 + i * 4.6), (24, 19 + i * 4.6), (38, 16 + i * 4.6), (54, 21 + i * 4.6), (66, 31 + i * 4.6)], 1.5, .25, seed=20 + i) for i in range(7)])
WEEK_UNDER = S.stroke([(18, 38), (38, 31), (62, 41)], 18, 1.0, seed=29)
# ---- the Long Year: three hundred and sixty-five of them, and they've been swept
YEAR_AT = S.poly([(22, 104), (40, 96), (66, 108), (86, 128), (76, 142), (52, 136), (30, 122)], .8, 5, seed=30)
YEAR = {c: S.many([S.stroke([(16, 104 + i * 1.7), (34, 101 + i * 1.7), (52, 108 + i * 1.7), (70, 119 + i * 1.7), (90, 134 + i * 1.7)], .78, .06, seed=31 + i) for i in range(-10, 22) if D.ORDER[(i * 3) % 14] == c]) & YEAR_AT for c in ("violet", "carmine", "tangerine", "gold", "rose", "teal")}
TOWN = S.ell(104, 94, 27, 16, 0, 1.0, 40)
SIEVES = S.poly([(120, 128), (142, 122), (166, 126), (178, 138), (166, 150), (140, 152), (122, 144)], 1.2, 5, seed=41)
PANS = S.many([S.ell(134, 134, 5, 3.4, 0, .3, 42), S.ell(147, 131, 5, 3.4, 0, .3, 43), S.ell(160, 134, 5, 3.4, 0, .3, 44), S.ell(140, 143, 5, 3.4, 0, .3, 45), S.ell(154, 143, 5, 3.4, 0, .3, 46), S.ell(167, 141, 4, 3, 0, .3, 47)])
ROW = S.poly([(134, 76), (156, 70), (170, 80), (166, 96), (146, 100), (132, 90)], 1.0, 5, seed=48)
DARK = S.poly([(142, 26), (164, 14), (198, 12), (214, 24), (214, 58), (196, 72), (172, 70), (150, 56)], 3.0, 5, seed=49)
PITCH = S.ell(182, 42, 15, 12, 0, 2.0, 59)
SILL = S.ell(104, 166, 18, 9, 0, 1.4, 50)
# ---- what you can't walk up: the thin tops of the folds, and the rim
CRESTS = S.many([S.stroke([(12, 52), (26, 46), (40, 38), (58, 28)], [.6, 1.6, 1.8, .6], .6, seed=60), S.stroke([(68, 22), (88, 24), (108, 27), (134, 32)], [.6, 1.9, 1.9, .6], .7, seed=61), S.stroke([(30, 104), (46, 114), (60, 124), (78, 134)], [.5, 1.3, 1.3, .5], .5, seed=62), S.stroke([(146, 74), (160, 66), (176, 56)], [.6, 1.5, .6], .5, seed=63), S.stroke([(122, 160), (146, 158), (172, 154)], [.6, 1.5, .6], .6, seed=64),
                 S.stroke([(190, 72), (192, 88), (188, 104)], [.6, 1.5, .6], .6, seed=65), S.stroke([(58, 80), (68, 72), (76, 62)], [.5, 1.2, .5], .5, seed=66), S.stroke([(24, 80), (30, 94)], [.5, 1.1], .5, seed=67)])
WALLS = S.many([S.stroke([(168, 26), (180, 24), (196, 30)], [.8, 2.6, 1.6], .5, seed=68), S.stroke([(12, 58), (20, 54), (28, 58)], [1.0, 2.4, .8], .5, seed=69), S.stroke([(184, 116), (194, 113), (204, 118)], [.8, 2.4, 1.4], .5, seed=70)])
RIM = (S.poly([(-20, -20), (232, -20), (232, 5), (190, 7), (150, 4), (110, 9), (64, 5), (28, 9), (-20, 6)], 2.4, 5, seed=80) + S.poly([(-20, 0), (7, 14), (4, 50), (9, 90), (4, 128), (8, 160), (-20, 200)], 2.4, 5, seed=81) + S.poly([(232, 0), (206, 16), (209, 56), (204, 98), (209, 138), (205, 166), (232, 200)], 2.2, 5, seed=82)
       + S.poly([(-20, 200), (-20, 166), (22, 169), (58, 171), (92, 169), (96, 200)], 2.0, 5, seed=83) + S.poly([(113, 200), (116, 169), (150, 172), (188, 168), (232, 166), (232, 200)], 2.0, 5, seed=84))
ROADS = {"in": ([(104, 180), (104, 166), (102, 150), (106, 134), (104, 112), (104, 96)], 2.2), "row": ([(118, 92), (134, 90), (150, 86)], 2.0), "quarry": ([(150, 86), (158, 78), (152, 62), (162, 52), (174, 48), (180, 44)], 2.0), "sieves": ([(106, 134), (124, 134), (146, 137), (170, 136), (186, 130)], 1.8), "year": ([(90, 100), (78, 108), (66, 114), (48, 104), (38, 110)], 1.8), "blue": ([(88, 90), (72, 88), (56, 70), (44, 60), (28, 64)], 1.8), "blue_b": ([(44, 60), (38, 50), (30, 32)], 1.5),
         "undated": ([(104, 80), (102, 60), (92, 44), (76, 38)], 1.7), "undated_b": ([(102, 60), (122, 50), (134, 42)], 1.6), "west": ([(66, 114), (62, 132), (44, 146), (30, 150)], 1.6), "east": ([(170, 88), (184, 104), (180, 118), (186, 130)], 1.6)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 104, 174, 8, 8)], fords=[], thicket=None, chasm=None, bridges=None, water=None, wood=None, clear=TOWN + ROW + SIEVES + SILL, rock=RIM + CRESTS + WALLS)
CLEARINGS = [(104, 166, 8, 6), (180, 44, 8, 6), (26, 66, 6, 5), (188, 128, 6, 5), (104, 94, 24, 14), (150, 137, 24, 11)]
BLUEBELL_PATCHES = [(86, 58, 7, 5), (120, 108, 6, 4)]
TRODDEN = []
LIFT, TINT = (1.0, 1.0), (1.0, 1.0, 1.0)
NPC_POSITIONS = {"arr_innkeeper": (92, 90), "arr_shop": (118, 88), "arr_smith": (124, 98), "arr_reader": (104, 88), "arr_mayor": (108, 98), "arr_weaver": (88, 100), "arr_orc": (112, 104), "arr_undead": (98, 104), "arr_tauren": (84, 94), "arr_boy": (116, 95), "arr_widow": (96, 96)}
SUBZONES = [("Ocaso", 78, 78, 52, 34, None), ("The Blue Week", 12, 16, 54, 46, None), ("The Undated", 68, 10, 72, 50, None), ("The Early Dark", 144, 12, 62, 58, None), ("Cutter's Row", 132, 70, 40, 30, None), ("The Long Year", 20, 96, 68, 46, None), ("The Sieves", 118, 122, 62, 32, None), ("The Doorstep", 86, 156, 36, 20, None)]
NO_TREES = [(104, 94, 31, 20), (150, 85, 22, 17), (150, 137, 32, 17), (104, 167, 18, 11), (52, 120, 34, 22), (38, 40, 26, 20)]
CHEST_SPOTS = [(16, 34), (134, 20), (68, 152), (200, 44), (172, 100), (16, 120), (74, 56), (194, 160)]
NPCS = {"blue": (50, 62), "undated": (98, 52), "row": (144, 92), "year": (70, 110), "sieves": (128, 128), "dark": (160, 46)}
SPOTS = {"square": [104, 96], "blue_a": [30, 34], "blue_b": [40, 47], "blue_c": [52, 52], "year": [54, 116], "year_b": [40, 106], "undated_a": [82, 40], "undated_b": [122, 46], "pans": [147, 137], "row": [152, 88], "dark_a": [170, 54], "dark_b": [190, 50], "quarry": [180, 45], "sill": [96, 164], "west": [32, 150], "east": [184, 106]}


def dress(L):
    # ---- Ocaso: mud houses, and each of them's the color of the year that it was built in
    K.put(L, [("ar_house", 88, 84, 8), ("ar_house_gold", 104, 82, 8), ("ar_house_tall", 120, 83, 9), ("ar_house_gold", 82, 104, 8), ("ar_house", 126, 104, 8), ("ar_house_tall", 98, 110, 9), ("ar_house", 112, 111, 8), ("ar_tower", 76, 94, 11), ("ar_tower", 132, 92, 11), ("ar_jars", 94, 87, 3), ("ar_jars", 122, 94, 3), ("cs_washing_line", 92, 104, 5), ("cs_washing_line", 116, 100, 5), ("cs_camp_kettle", 103, 100, 4), ("tau_drying_rack", 82, 97, 5), ("si_rug_cushions", 109, 91, 4), ("cs_wind_pine", 78, 86, 8), ("cs_wind_pine", 128, 80, 8), ("cs_wind_pine", 90, 112, 8), ("sn_clay_vessel", 100, 91, 3)], road_ok=True, nudge=5)
    # ---- the Sieves
    K.put(L, [("sn_scaffold", 126, 126, 7), ("sn_scaffold", 172, 146, 7), ("cs_lift_pulley", 150, 126, 6), ("ar_jars", 138, 129, 3), ("ar_jars", 162, 139, 3), ("ar_jars", 146, 147, 3), ("si_tent_small", 176, 132, 6), ("cs_lift_basket", 128, 141, 5), ("vot_crate_stack", 158, 128, 4)], nudge=5)
    # ---- Cutter's Row
    K.put(L, [("si_tent_large", 142, 80, 8), ("si_tent_market", 160, 80, 8), ("wm_dig_scaffold", 164, 92, 7), ("cs_cutters_rack", 146, 94, 4), ("cs_lift_tower", 138, 90, 8), ("vot_crate_stack", 154, 95, 4), ("vot_crate_stack", 158, 92, 4), ("cs_salvaged_blocks", 150, 78, 4), ("cs_camp_kettle", 152, 90, 4)], nudge=5)
    # ---- the Long Year, and the Blue Week
    K.put(L, [("sn_scaffold", 32, 108, 7), ("sn_scaffold", 72, 132, 7), ("sn_cairn", 60, 114, 4), ("ar_hoodoo", 84, 120, 9), ("ar_hoodoo", 26, 126, 9), ("ar_spire", 12, 40, 11), ("ar_hoodoo", 62, 48, 9), ("ar_boulder", 24, 54, 5), ("ar_spire", 58, 22, 11), ("cs_wind_pine", 66, 58, 8)], nudge=5)
    # ---- the Undated: arches, and stacks of it, and nobody's written a word down
    K.put(L, [("ar_arch", 92, 38, 12), ("ar_arch", 130, 50, 11), ("ar_spire", 78, 48, 12), ("ar_spire", 116, 40, 13), ("ar_spire", 112, 56, 10), ("ar_hoodoo", 86, 52, 10), ("ar_hoodoo", 104, 42, 9), ("ar_hoodoo", 138, 40, 10), ("ar_rock", 70, 42, 7), ("ar_rock", 124, 58, 6), ("ar_spire", 134, 14, 11), ("ar_hoodoo", 84, 14, 9)], nudge=6)
    # ---- the Early Dark
    K.put(L, [("ar_spire_night", 158, 32, 12), ("ar_spire_night", 192, 60, 12), ("ar_rock_night", 170, 38, 6), ("ar_rock_night", 196, 44, 7), ("ar_rock_night", 158, 58, 6), ("ar_spire_night", 178, 62, 10), ("sn_dead_shrub", 166, 50, 4), ("sn_dead_shrub", 186, 54, 4), ("sn_dead_shrub", 152, 44, 4), ("gob_ore_cart", 172, 46, 4), ("gob_ore_cart", 188, 42, 4), ("wm_dig_scaffold", 170, 32, 7), ("cs_lift_tower", 194, 36, 8)], nudge=6)
    # ---- the Doorstep, and the ground between
    K.put(L, [("ar_arch", 90, 162, 10), ("ar_hoodoo", 118, 162, 9), ("sn_cairn", 98, 158, 4), ("ar_hoodoo", 30, 140, 10), ("ar_spire", 18, 156, 11), ("ar_rock", 40, 156, 6), ("ar_hoodoo", 196, 146, 10), ("ar_spire", 182, 160, 11), ("ar_hoodoo", 178, 100, 9), ("ar_boulder", 120, 116, 5), ("ar_hoodoo", 60, 90, 9), ("ar_rock", 46, 78, 6)], nudge=6)


dress_module(globals(), SPEC, rock_h=2.2, dark=0.92, sunk=[*((s, -.6) for s in STEEP.values()), (TOWN, .8), (PANS, .5)],
             floor=[("crest", D.g("tangerine", .82), CRESTS.grow(.9)), ("wall", D.g("carmine", .9), WALLS.grow(.9)), ("rim", D.g("carmine", .74), RIM.grow(.8))],
             ground=[*((c, D.g(c, .97), sh, 4.0, .5, False) for c, sh in STRIPES.items()), ("week_u", D.g("cream", 1.0), WEEK_UNDER, 4.0, 1.2, False), ("week", D.g("teal", .95), WEEK, 4.6, .35, False), ("year_u", D.g("cream", 1.02), YEAR_AT, 4.0, .6, False), *(("year_" + c, D.g(c, 1.0), sh, 9.0, .15, False) for c, sh in YEAR.items()),
                     ("town", D.TROD, TOWN, 4.0, 2.4, True), ("sieves", D.g("rose", .98), SIEVES, 4.0, 1.4, False), ("pans", D.g("gold", 1.06), PANS, 4.8, .4, True), ("row", D.g("trod", .9), ROW, 4.0, 1.6, True), ("dark", D.NIGHT, PITCH, 4.4, 6.0, True)],
             glows=[(TOWN, (255, 190, 110), 5.0, 0.12), (PANS, (255, 214, 120), 3.0, 0.22)], shades=[(DARK, (.42, .46, .72), 11.0), (PITCH, (.62, .66, .84), 7.0)])
K.install(globals(), SPEC, "The hills are striped. There's red, and gold, and a cold thin green, and there's a cream one no thicker than your finger, and they go all the way up and all the way round. You bend down and put your hand on one. It's still a little bit warm.", 22101, D.TREES, D.CLUTTER, spacing=8.5, grove_keep=0.45)
