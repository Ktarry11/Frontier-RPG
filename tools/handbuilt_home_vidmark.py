"""
Hand-built: Vidmark (284x236), level 60 (docs/vidmark_brief.md, 27 Dec 2026). The second country of Thunvald.

THE PLACE. Grass, and it's gold, and it goes all the way to the edge of what you can see. There are four statues standing in it. You can see their boots. They go up from there, and there's a cloud round the knee of one of them, and you'll not see any more than that. But the sun's low here, and it's always low, and so there are the shadows. They lie across
the whole country, forty miles of somebody's grandfather with his hand on his belt, and it's cool in there, and the grass is green. That's where everybody lives. They pick up the town twice a day and move it along.

    Langskygge ....... the town, on wheels, in the Reeve's shadow (120,52)       The Reeve ........ his boots (52,84)
    The Mother ....... her boots, and what she's carrying (206,62)               The Drummer ...... his boots (62,190)
    The Short One .... somebody stopped at the knees (196,188)                   The Bright Side .. the camp of the people without a shadow (148,136)
    The Fallen Arm ... and a village in the palm of it (30,136)                  The Wallow ....... (250,126)
    The Listening Well (118,206)                                                 The Counting Stones (112,108)

HARD CONTRACTS (world/homebrew_zones.py)
  (6, 112) <-> Skarhavn, by the pass   (52, 86) <-> the Hollow Reeve, up his boot   (206, 64) <-> Under Her Apron   (196, 190) <-> the Short One's Quarry
"""
import math

import numpy as np

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import PAD, R, Shape, Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_vidmark"
NAME, REGION = "Vidmark", "Thunvald"
W, H = 284, 236
REEVE, APRON, SHORT = "The Hollow Reeve", "Under Her Apron", "The Short One's Quarry"
DOORS = {(6, 112): ("Skarhavn", (44, 32)), (52, 86): (REEVE, (52, 94)), (206, 64): (APRON, (206, 72)), (196, 190): (SHORT, (196, 198))}
CAVES = {(52, 86): ("ent_exit_tower_door", 8, 9), (206, 64): ("ent_exit_tower_door", 8, 9), (196, 190): ("ent_collapsed_mine", 9, 8)}
START = (16, 112)
SHEET = D.steppe()
S = Shapes(W, H, 6101)
#: the sun's always there, low in the southwest, so every shadow lies the same way
LEAN = math.radians(-17)


def _shadow(x0, y0, parts, long=1.0):
    """Somebody's shadow, from the boots up. parts are in the statue's own height (0 at the ground, 1 at the crown) and across it: ("bar", from, to, across, how wide at each end) or ("disc", at, across, long, wide)."""
    reach, wide = 118 * long, 30

    def f():
        y, x = np.mgrid[0:S.h, 0:S.w].astype(np.float32)
        x, y = x / R - PAD - x0, y / R - PAD - y0
        u = (x * math.cos(LEAN) + y * math.sin(LEAN)) / reach
        v = (-x * math.sin(LEAN) + y * math.cos(LEAN)) / wide
        m = np.zeros(x.shape, bool)
        for p in parts:
            if p[0] == "bar":
                _b, a, b, at0, at1, w0, w1 = p
                t = np.clip((u - a) / (b - a), 0, 1)
                m |= (u >= a) & (u <= b) & (np.abs(v - (at0 + (at1 - at0) * t)) < (w0 + (w1 - w0) * t))
            else:
                _d, at, across, ln, wd = p
                m |= ((u - at) / ln) ** 2 + ((v - across) / wd) ** 2 < 1
        return m
    return Shape(S, f)


_LEGS = [("bar", -.02, .42, -.17, -.15, .13, .16), ("bar", -.02, .42, .17, .15, .13, .16)]
_BODY = [*_LEGS, ("bar", .38, .72, 0, 0, .30, .40), ("disc", .70, 0, .07, .42), ("bar", .72, .80, 0, 0, .13, .11), ("disc", .88, 0, .085, .165)]
REEVE_S = _shadow(58, 78, [*_BODY, ("bar", .0, 1.0, .58, .52, .035, .035), ("bar", .52, .60, .30, .56, .07, .07), ("disc", 1.0, .52, .03, .09), ("bar", .44, .70, -.38, -.40, .08, .10)])            # with his staff
MOTHER_S = _shadow(210, 58, [("bar", -.02, .46, 0, 0, .46, .32), ("bar", .40, .72, 0, 0, .28, .36), ("disc", .70, 0, .07, .38), ("bar", .72, .80, 0, 0, .11, .10), ("disc", .88, 0, .08, .15), ("disc", .60, .42, .07, .20), ("bar", .50, .60, .30, .46, .08, .08)], .62)      # and there's a child on her hip
DRUMMER_S = _shadow(68, 184, [*_BODY, ("disc", .54, .50, .085, .34), ("bar", .66, .98, -.36, -.62, .07, .05), ("disc", .99, -.64, .02, .09)], 1.06)                                                      # his arm's up
SHORT_S = _shadow(202, 182, [("bar", -.02, .34, -.17, -.17, .13, .15), ("bar", -.02, .27, .17, .17, .13, .15)], .9)                                                                               # and that's all that there is of him
SHADOWS = REEVE_S + MOTHER_S + DRUMMER_S + SHORT_S
# ---- the plinths: blocks as big as streets, and you walk round them
PLINTHS = S.many([S.rect(30, 58, 66, 80, 1.0, 1), S.rect(188, 40, 224, 58, 1.0, 2), S.rect(40, 164, 78, 186, 1.0, 3), S.rect(178, 164, 212, 184, 1.0, 4)])
STEPS = S.many([S.rect(24, 78, 72, 92, .8, 5), S.rect(182, 56, 230, 72, .8, 6), S.rect(34, 184, 84, 198, .8, 7), S.rect(172, 182, 218, 200, .8, 8)])
# ---- the wind, combing it
WIND = S.many([S.stroke([(-10, 14 + i * 17), (50, 6 + i * 17 + (i % 3) * 5), (120, 16 + i * 17), (190, 4 + i * 17 + (i % 2) * 7), (300, 12 + i * 17)], [.6, 2.2 + (i % 3), 1.2, 2.8 - (i % 2), .6], 1.4, seed=20 + i) for i in range(14)])
CAMP = S.ell(148, 136, 25, 15, 0, 1.6, 40)
TOWN = S.ell(122, 52, 34, 13, -14, 1.4, 41)
ARM = S.poly([(12, 124), (30, 118), (48, 124), (54, 138), (44, 152), (24, 154), (10, 144)], 1.4, 5, seed=42)
STONES = S.many([S.ell(112 + 13 * math.cos(a), 108 + 8 * math.sin(a), 1.7, 1.3, 0, .2, 50 + i) for i, a in enumerate(np.linspace(0, 2 * math.pi, 12, endpoint=False))])
RING = S.ell(112, 108, 17, 11, 0, .6, 43)
WALLOW = S.poly([(234, 118), (246, 112), (262, 116), (268, 128), (256, 138), (240, 136), (232, 128)], 1.4, 5, seed=44) + S.many([S.ell(226, 142, 4, 2.6, 0, .8, 45), S.ell(262, 146, 5, 3, 0, .8, 46)])
MUD = WALLOW.grow(4.5)
WELL = S.ell(118, 206, 4.6, 3.4, 0, .2, 47)
WELL_RIM = S.ell(118, 206, 8, 6, 0, .2, 48)
RUTS = S.many([S.stroke([(20, 40), (60, 30), (120, 34), (180, 22), (270, 26)], [1.0] * 5, .3, seed=60), S.stroke([(20, 44), (60, 34), (120, 38), (180, 26), (270, 30)], [1.0] * 5, .3, seed=61), S.stroke([(86, 226), (140, 214), (196, 220), (262, 206)], [1.0] * 4, .3, seed=62), S.stroke([(86, 230), (140, 218), (196, 224), (262, 210)], [1.0] * 4, .3, seed=63)])
RIM = (S.poly([(-20, -20), (310, -20), (310, 4), (240, 7), (160, 3), (80, 7), (-20, 4)], 2.2, 6, seed=80) + S.poly([(-20, 0), (5, 14), (4, 60), (7, 104), (2, 106), (2, 118), (7, 120), (4, 170), (6, 220), (-20, 250)], 2.0, 6, seed=81) + S.poly([(310, 0), (278, 14), (280, 70), (276, 130), (280, 190), (276, 226), (310, 250)], 2.2, 6, seed=82) + S.poly([(-20, 260), (-20, 230), (60, 232), (150, 229), (230, 233), (310, 229), (310, 260)], 2.0, 6, seed=83))
ROCKS = S.many([S.ell(x, y, a, b, 0, 1.0, 90 + i) for i, (x, y, a, b) in enumerate(((92, 134, 5, 3.4), (170, 96, 6, 4), (240, 92, 5, 3.6), (24, 28, 6, 4), (150, 176, 5, 4), (236, 212, 6, 4), (18, 206, 5, 4), (262, 48, 5, 4), (98, 156, 4, 3)))])
ROADS = {"in": ([(2, 112), (20, 112), (44, 106), (76, 100), (98, 104)], 2.4), "town": ([(98, 104), (104, 86), (108, 68), (118, 56)], 2.2), "reeve": ([(76, 100), (60, 96), (52, 94)], 2.0), "camp": ([(126, 110), (138, 122), (146, 132)], 2.2), "arm": ([(20, 112), (26, 122), (30, 134)], 1.8), "wallow": ([(168, 134), (196, 126), (222, 126)], 2.0), "well": ([(140, 146), (128, 166), (120, 186), (118, 196)], 2.0),
         "drummer": ([(118, 196), (96, 204), (70, 204), (58, 198)], 2.0), "short": ([(118, 196), (150, 200), (180, 204), (196, 200)], 2.0), "mother": ([(150, 44), (172, 60), (190, 74), (206, 74)], 2.0), "east": ([(222, 126), (226, 100), (214, 82)], 1.8), "back": ([(196, 200), (228, 186), (240, 160), (238, 144)], 1.8)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 6, 112, 8, 6)], fords=[], thicket=None, chasm=WELL, water=WALLOW, water_deep=2.6, wood=None, clear=TOWN + CAMP + ARM + RING + STEPS + WELL_RIM.grow(2), rock=RIM + ROCKS + PLINTHS)
CLEARINGS = [(16, 112, 6, 5), (52, 94, 14, 5), (206, 74, 14, 5), (196, 200, 14, 5), (122, 52, 28, 9), (148, 136, 20, 10)]
BLUEBELL_PATCHES = []
TRODDEN = [(122, 52, 24, 7), (148, 136, 18, 9)]
LIFT, TINT = (1.24, 1.16), (1.06, 1.0, .90)
NPC_POSITIONS = {"vdm_innkeeper": (110, 58), "vdm_shop": (134, 50), "vdm_smith": (144, 46), "vdm_wheel": (122, 54), "vdm_shade": (100, 62), "vdm_skald": (128, 58), "vdm_orc": (116, 62), "vdm_tauren": (138, 54), "vdm_undead": (106, 66)}
SUBZONES = [("Langskygge", 88, 38, 68, 30, None), ("The Reeve", 22, 54, 54, 46, None), ("The Mother", 180, 36, 54, 42, None), ("The Drummer", 32, 158, 56, 50, None), ("The Short One", 168, 158, 54, 50, None), ("The Bright Side", 122, 118, 52, 36, None), ("The Fallen Arm", 8, 114, 48, 42, None), ("The Wallow", 220, 106, 54, 46, None), ("The Listening Well", 100, 194, 36, 26, None), ("The Counting Stones", 94, 96, 36, 24, None)]
NO_TREES = [(122, 52, 40, 18), (148, 136, 30, 20), (30, 138, 26, 20), (112, 108, 20, 14), (118, 206, 14, 11), (48, 80, 30, 26), (206, 60, 30, 24), (60, 186, 30, 26), (196, 186, 28, 24)]
CHEST_SPOTS = [(20, 60), (244, 30), (14, 180), (150, 222), (262, 180), (176, 110), (84, 24), (92, 178)]
NPCS = {"camp": (146, 130), "arm": (32, 134), "wallow": (228, 126), "well": (126, 208), "stones": (112, 112), "short": (190, 204), "mother": (214, 76)}
SPOTS = {"town": [122, 58], "camp": [148, 138], "camp_b": [160, 132], "arm": [28, 144], "well": [118, 213], "stones": [112, 108], "stones_b": [104, 106], "reeve": [40, 96], "mother": [198, 76], "drummer": [66, 202], "short": [204, 204], "wallow": [230, 134], "shade_a": [90, 72], "shade_b": [164, 36], "shade_c": [110, 176], "sun": [170, 116]}


def dress(L):
    # ---- four pairs of boots. That's all of them that you'll ever see
    for (n, x, y, h) in (("th_stone_legs", 48, 74, 25), ("th_stone_legs", 206, 53, 22), ("th_stone_legs", 59, 182, 26), ("th_stone_legs", 195, 178, 19)):
        D.on_top(L, n, x, y, h)
    # ---- Langskygge: a town on wheels
    K.put(L, [("th_longhouse", 108, 53, 12), ("th_giant_cart", 98, 58, 9), ("th_brewhouse", 124, 47, 13), ("th_giant_cart", 116, 49, 8), ("th_market", 138, 45, 11), ("th_giant_cart", 150, 46, 9), ("th_cottage", 92, 62, 10), ("th_stable", 152, 40, 11), ("th_giant_cart", 132, 57, 8), ("th_fire_pit", 120, 61, 6), ("th_war_banner", 104, 60, 7), ("th_war_banner", 146, 50, 7), ("th_feast_table", 128, 63, 6), ("th_gong", 112, 64, 7), ("th_barrel_and_mug", 118, 55, 5)], road_ok=True, nudge=6)
    # ---- the Bright Side: canvas, and not enough of it
    K.put(L, [("si_tent_large", 140, 132, 9), ("si_tent_market", 156, 130, 9), ("si_tent_small", 134, 142, 7), ("si_tent_small", 162, 140, 7), ("cs_washing_line", 148, 145, 5), ("cs_camp_kettle", 150, 138, 4), ("th_giant_cart", 168, 134, 8), ("dh_barrels", 142, 142, 3), ("th_runestone", 130, 134, 5)], nudge=5)
    # ---- the Fallen Arm
    K.put(L, [("th_stone_hand", 30, 132, 19), ("th_cottage", 18, 144, 9), ("th_cottage", 42, 146, 9), ("th_fire_pit", 30, 148, 5), ("th_beehive", 46, 136, 5), ("th_beehive", 50, 141, 5), ("th_barley_sheaf", 22, 150, 5), ("th_barley_sheaf", 38, 152, 5)], nudge=6)
    # ---- the Counting Stones
    K.put(L, [("th_runestone", 112 + int(13 * math.cos(a)), 109 + int(8 * math.sin(a)), 7) for a in np.linspace(0, 2 * math.pi, 12, endpoint=False)], nudge=2)
    # ---- the Wallow, the Well, and what's been left lying in the grass
    K.put(L, [("th_barrel_and_mug", 234, 142, 5), ("th_wind_pine", 268, 140, 10), ("th_giant_cart", 224, 120, 8), ("th_stone_ring", 118, 207, 11), ("th_worn_statue", 98, 200, 9), ("th_stone_face", 242, 178, 12), ("th_worn_statue", 176, 44, 8), ("th_stone_face", 84, 218, 10), ("th_tarred_logs", 182, 206, 6), ("th_winch_house", 214, 200, 13), ("th_giant_cart", 176, 200, 9), ("th_beehive", 226, 78, 5), ("th_barley_sheaf", 192, 78, 5)], nudge=5)


dress_module(globals(), SPEC, rock_h=4.6, chasm_d=9.0, dark=0.0, deep_col=(150, 190, 235), sunk=[(STEPS, -.7), (MUD, .5)],
             ground=[("wind", g("silver_grass", 1.16, .8, (1.06, 1.02, .90)), WIND, 2.6, 2.2, False), ("ruts", g("rutted_path", 1.02), RUTS, 3.4, .5, False), ("mud", g("peat_bog", 1.0), MUD, 3.6, 2.0, False), ("shade", g("clover", 1.30, .95), SHADOWS, 4.0, .5, False), ("steps", g("block_wall", 1.10), STEPS, 6.0, .3, False), ("ring", g("cracked_clay", 1.0), RING, 4.2, 1.4, False),
                     ("camp", g("cracked_clay", 1.06), CAMP, 4.0, 3.0, False), ("rimw", g("studded_slabs", 1.0), WELL_RIM, 7.0, .3, False)],
             floor=[("hill", g("gold_grass", 1.12, 1.05, (1.04, 1.0, .9)), RIM), ("crag", g("scree", 1.16), ROCKS), ("top", g("block_wall", 1.36), PLINTHS), ("down", g("open_sky", 1.4), WELL)],
             shades=[(SHADOWS, (.66, .78, .90), .8)], glows=[(WELL, (170, 210, 255), 5.0, .4), (S.many([S.ell(120, 61, 2, 2), S.ell(150, 138, 2, 2), S.ell(30, 148, 2, 2)]), (255, 180, 100), 6.0, .20)])
D.K.install(globals(), SPEC, "It's grass. It's up to your chest, and it's gold, and the wind's going over it in long slow strokes, and there isn't anything else at all until the sky begins. And then you walk out of the sun, and it's cool, and the grass is green. You look down. You're standing in the shadow of somebody's thumb.", 61011, D.STEPPE_TREES, D.STEPPE_CLUTTER, spacing=13, grove_keep=.25)
