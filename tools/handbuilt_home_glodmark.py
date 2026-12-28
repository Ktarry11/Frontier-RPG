"""
Hand-built: Glodmark (280x264), level 60 (docs/glodmark_brief.md, 27 Dec 2026). The first of the four far countries.

THE PLACE. Two mountains with fire in them, and the river that comes out of them's fire as well, and the giants have been hammering things here since before there was anybody to ask them to stop. The town's built on an anvil. Somebody put it down. Behind the mountains, where the ash has lain for long enough, there's an orchard, and it's the greenest place in Thunvald.

    The Clinker Road .. in from Stenmel, all black gravel, and it crunches (30,138)      The Two Chimneys .. (92,56) and (170,48)
    Smidjeby .......... the town. It's on an anvil (132,176)                             The Red River ..... it goes right through the middle
    The Ash Orchard ... you'd never think it (46,212)                                    The Warm Steps .... where they go when their backs hurt (38,72)
    The Black Glass ... (226,112)                                                        The Linkyard ...... they lay them out here to cool (232,46)
    The Tip ........... what's left over (176,222)                                       The Long Pour ..... it's how you get rid of the rest of it (250,218)

HARD CONTRACTS (world/homebrew_zones.py)
  (8, 138) <-> Stenmel   (238, 24) <-> the Linkworks   (120, 70) <-> Inside the Chimney   (20, 238) <-> the Cider Vault
"""
import math

import numpy as np

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_glodmark"
NAME, REGION = "Glodmark", "Thunvald"
W, H = 280, 264
WORKS, FLUE, VAULT = "The Linkworks", "Inside the Chimney", "The Cider Vault"
DOORS = {(8, 138): ("Stenmel", (16, 138)), (238, 24): (WORKS, (238, 32)), (120, 70): (FLUE, (120, 78)), (20, 238): (VAULT, (28, 242))}
CAVES = {(8, 138): ("ent_gate_standing_stones", 9, 8), (238, 24): ("ent_th_forge_gate", 15, 12), (120, 70): ("ent_exit_mine_adit", 9, 8), (20, 238): ("ent_exit_root_hollow", 9, 8)}
START = (22, 138)
_FE = "feralas/ground/fe_"
SHEET = K.sheet(forest_floor=g("ember_ash", 1.10, .55, (1.0, .97, .96)), forest_grass=g("basalt", 1.44, .7, (1.02, .98, .96)), fern_floor=g("ember_ash", 1.26, .5), root_earth=g("basalt", 1.24, .8), needle_mulch=g("ember_ash", .98, .6), bluebell=g("ember_ash", 1.32, .5), road_centre=g("pebble_beach", 1.62, .45, (1.06, .98, .92)), road_edge=g("basalt", 1.16, .8),
                lake_shallow=(_FE + "sea_shallow.png", 1.18, .8), lake_deep=(_FE + "sea_shallow.png", .98, .95), stream_bed=g("river_stones", .9), lake_mud=g("basalt", 1.1), beach=g("basalt", 1.3, .7), wet_sand=g("basalt", 1.0, .8),
                rocky_ground=g("basalt", 1.30, .8), canopy=g("ember_ash", .62, .7), cliff_a=g("basalt", 1.12, .9, (1.06, .96, .92)), cliff_b=g("lava_crust", .72, .7))
_T = D._T
GLOD_TREES = {"big": [_T("asp_snag_charred", 11), _T("th_basalt", 7)], "mid": [_T("asp_snag_charred", 8), _T("st_obsidian_boulder", 5)], "small": [_T("sn_dead_shrub", 2), _T("asp_grass_tussock", 2)], "woods": [_T("asp_snag_charred", 12), _T("asp_snag_charred", 9), _T("th_basalt", 8), _T("st_obsidian_boulder", 6)]}
GLOD_CLUTTER = [(0.006, 18, "sn_dead_shrub", 2, K.where("sn_dead_shrub")), (0.004, 27, "st_pumice_pile", 2, K.where("st_pumice_pile"))]
S = Shapes(W, H, 14101)
# ---- the Two Chimneys: they're mountains, and you go up them in rings
_c1 = [S.ell(92, 54, a, b, -4, 2.2 if k < 3 else .8, 1 + k) for k, (a, b) in enumerate(((42, 33), (33, 26), (24, 19), (15, 12), (9.4, 7.4)))]
_c2 = [S.ell(172, 46, a, b, 6, 2.0 if k < 3 else .8, 8 + k) for k, (a, b) in enumerate(((36, 29), (28, 22), (20, 16), (12.4, 10), (7.8, 6.2)))]
CONES = S.many([_c1[0], _c2[0]])
CRATERS = S.many([_c1[4], _c2[4]])
_spurs = lambda cx, cy, r0, r1, n, s, ph: S.many([S.stroke([(cx + math.cos(t) * r0, cy + math.sin(t) * r0 * .8), (cx + math.cos(t + .07) * (r0 + r1) / 2, cy + math.sin(t + .07) * (r0 + r1) / 2 * .8), (cx + math.cos(t - .03) * r1, cy + math.sin(t - .03) * r1 * .8)], .8, .5, seed=s + k) for k, t in enumerate([ph + k * 2 * math.pi / n for k in range(n)])])      # noqa: E731
GULLIES = _spurs(92, 54, 15, 40, 17, 20, .1) + _spurs(172, 46, 12.6, 34, 15, 40, .25)
# ---- the Red River. It comes out of the both of them, and it goes to the edge
_red = lambda p, w, s: S.stroke(p, w, .8, seed=s)      # noqa: E731
RIVER = S.many([_red([(96, 58), (112, 82), (126, 98), (142, 112)], 3.0, 60), _red([(168, 50), (164, 74), (156, 94), (142, 112)], 2.8, 61), _red([(142, 112), (164, 132), (186, 150), (200, 176), (216, 196), (236, 212), (256, 222)], 4.4, 62)])
RIVERMID = S.many([_red([(96, 58), (112, 82), (126, 98), (142, 112)], 1.3, 63), _red([(168, 50), (164, 74), (156, 94), (142, 112)], 1.2, 64), _red([(142, 112), (164, 132), (186, 150), (200, 176), (216, 196), (236, 212), (256, 222)], 2.2, 65)])
# ---- the Long Pour: there's a stone lip, and then there isn't anything
GONE = S.poly([(292, 172), (274, 184), (266, 200), (258, 214), (256, 226), (246, 236), (240, 250), (232, 276), (296, 280)], 2.2, 5, seed=70)
APRON = S.poly([(222, 196), (244, 190), (264, 180), (272, 188), (262, 206), (252, 222), (244, 236), (232, 244), (222, 230), (232, 216)], 1.6, 5, seed=71)
# ---- the town's on an anvil. The horn points at the road
ANVIL = S.poly([(76, 163), (92, 156), (104, 152), (168, 152), (170, 166), (156, 170), (150, 178), (152, 190), (164, 196), (166, 206), (100, 206), (102, 196), (114, 190), (116, 178), (110, 171), (96, 170)], .5, 8, seed=75)
ANVILTOP = S.poly([(82, 163), (95, 158), (105, 155), (165, 155), (166.6, 163.6), (153, 167.6), (112, 167.6), (97, 167.4)], .3, 8, seed=76)
ANVILEDGE = ANVIL - S.poly([(80, 163), (93, 157.4), (104.6, 153.6), (166.6, 153.6), (168.4, 165), (154.6, 168.8), (148.4, 178), (150.4, 191), (162.4, 197.2), (164.4, 204.4), (101.6, 204.4), (103.6, 197.2), (115.6, 191), (117.6, 178), (111, 169.6), (96.6, 168.8)], .4, 8, seed=77)
HARDY = S.poly([(154, 157), (160, 157), (160, 162), (154, 162)], .1, 9, seed=78)
YARD = S.ell(132, 180, 50, 36, 0, 2.6, 79)
# ---- the Ash Orchard: the oldest ash there is, and it's gone green
ORCHARD = S.poly([(14, 186), (44, 178), (78, 188), (88, 210), (80, 236), (52, 250), (20, 244), (10, 216)], 3.0, 5, seed=80)
FALLOW = S.many([S.stroke([(18 + 2 * k, 192 + 9.4 * k), (48, 189 + 9.4 * k), (80 - 1.4 * k, 194 + 9.4 * k)], 1.1, .4, seed=81 + k) for k in range(6)])
_ROWS = [(24 + 10 * i + (5 if k % 2 else 0), round(192 + 9.4 * k)) for k in range(6) for i in range(6) if ((24 + 10 * i - 48) / 35) ** 2 + ((192 + 9.4 * k - 214) / 27) ** 2 < 1]
# ---- the Warm Steps: blue water, in basins, and each one runs over into the next
_st = [(24, 56, 10, 6), (40, 62, 11, 6.4), (28, 72, 10, 6), (46, 78, 12, 7), (30, 88, 11, 6.4), (48, 96, 10, 6)]
STEPS = S.many([S.ell(x, y, a, b, 0, .8, 90 + i) for i, (x, y, a, b) in enumerate(_st)])
STEPRIM = S.many([S.ell(x, y, a + 1.6, b + 1.5, 0, .8, 90 + i) for i, (x, y, a, b) in enumerate(_st)]) - STEPS
SINTER = S.poly([(12, 50), (34, 46), (58, 54), (64, 78), (62, 102), (42, 108), (18, 100), (10, 76)], 2.2, 5, seed=99)
# ---- the Black Glass: it cooled all at once, and it cracked like a plate
GLASS = S.poly([(206, 92), (236, 86), (262, 96), (266, 120), (246, 138), (216, 136), (200, 116)], 1.2, 7, seed=100)
_hub = (232, 112)
CRACKS = S.many([S.stroke([_hub, (_hub[0] + math.cos(t) * 14 + math.sin(t) * 2.5, _hub[1] + math.sin(t) * 10), (_hub[0] + math.cos(t + .10) * 40, _hub[1] + math.sin(t + .10) * 30)], .42, .1, seed=101 + k) for k, t in enumerate((.2, .85, 1.6, 2.3, 2.95, 3.7, 4.4, 5.05, 5.7))] + [S.ell(232, 112, r, r * .76, 0, .8, 115 + i) - S.ell(232, 112, r - .8, (r - .8) * .76, 0, .8, 115 + i) for i, r in enumerate((9, 17, 26))])
CRACKS = CRACKS - (CRACKS - GLASS)
# ---- the Linkyard: each one's as long as a street. They lay them out to cool, and there's one of them that's got a crack in it
_link = lambda cx, cy, a, b, r, s: S.ell(cx, cy, a, b, r, .25, s) - S.ell(cx, cy, a - 4.2, b - 4.0, r, .25, s + 1)      # noqa: E731
LINKS = S.many([_link(222, 62, 15, 8.6, -14, 120), _link(246, 55, 15, 8.6, -14, 122), _link(262, 72, 8.6, 12, 0, 124)])
LINKDARK = S.many([S.ell(222, 62, 13.2, 6.8, -14, .25, 132) - S.ell(222, 62, 12, 5.8, -14, .25, 133), S.ell(246, 55, 13.2, 6.8, -14, .25, 134) - S.ell(246, 55, 12, 5.8, -14, .25, 135)])
CRACK = S.stroke([(255, 74), (260, 78), (257, 81), (262, 86)], .5, .2, seed=136)
LINKYARD = S.poly([(204, 30), (228, 22), (256, 26), (272, 44), (270, 84), (250, 86), (214, 78), (202, 56)], 2.0, 5, seed=137)
# ---- the Tip: it's a different color for every year
TIP = S.many([S.ell(170, 226, 21, 12, -8, 1.6, 140), S.ell(200, 240, 18, 10, 6, 1.6, 141), S.ell(136, 238, 17, 9, 4, 1.6, 142)])
TIPBANDS = S.many([S.ell(170, 226, 21 - d, 12 - d * .6, -8, 1.6, 140) - S.ell(170, 226, 19.4 - d, 11 - d * .6, -8, 1.6, 140) for d in (3, 8, 13)] + [S.ell(200, 240, 18 - d, 10 - d * .56, 6, 1.6, 141) - S.ell(200, 240, 16.4 - d, 9 - d * .56, 6, 1.6, 141) for d in (3, 8, 13)] + [S.ell(136, 238, 17 - d, 9 - d * .54, 4, 1.6, 142) - S.ell(136, 238, 15.4 - d, 8 - d * .54, 4, 1.6, 142) for d in (3, 8, 12)])
ROADS = {"in": ([(8, 138), (24, 138), (48, 142), (66, 152), (78, 162)], 2.6), "town": ([(82, 163), (110, 161), (140, 161), (166, 160)], 2.0), "waist": ([(133, 163), (133, 180), (133, 204)], 2.2), "steps": ([(48, 142), (56, 124), (56, 106)], 1.9), "steps2": ([(56, 106), (62, 88), (62, 66)], 1.7), "orchard": ([(66, 152), (62, 168), (54, 184), (50, 214)], 1.9), "vault": ([(50, 214), (38, 236), (28, 242)], 1.7), "chim": ([(110, 156), (108, 132), (112, 108), (108, 92), (120, 78)], 1.9), "chim_w": ([(108, 92), (84, 94), (62, 88)], 1.7),
         "over": ([(166, 160), (182, 132), (192, 118), (210, 112)], 2.0), "glass": ([(210, 112), (232, 112), (256, 108)], 1.8), "links": ([(210, 112), (204, 92), (212, 80), (232, 74), (238, 48), (238, 30)], 2.0), "tip": ([(133, 204), (148, 216), (176, 212), (204, 216), (226, 222)], 1.9), "pour": ([(226, 222), (240, 226)], 2.2), "south": ([(133, 204), (112, 222), (86, 226), (50, 214)], 1.8), "saddle": ([(120, 78), (132, 62), (134, 40), (132, 22)], 1.8), "east": ([(256, 108), (258, 140), (246, 164), (240, 186)], 1.8), "eastw": ([(240, 186), (228, 188)], 1.6)}
BRIDGES = S.many([S.stroke([(176, 144), (186, 126)], 3.3, .1, seed=150), S.stroke([(202, 214), (214, 217)], 3.3, .1, seed=151), S.stroke([(106, 94), (128, 82)], 3.3, .1, seed=152), S.stroke([(232, 190), (222, 214)], 3.3, .1, seed=153)])
RIM = S.many([S.stroke([(-10, 3), (80, 5), (170, 3), (292, 5)], 6.0, 2.4, seed=160), S.stroke([(2, -10), (4, 60), (2, 124)], 5.0, 2.0, seed=161), S.stroke([(2, 152), (4, 210), (2, 274)], 5.0, 2.0, seed=162), S.stroke([(278, -10), (276, 80), (278, 164)], 5.0, 2.0, seed=163), S.stroke([(-10, 261), (90, 259), (226, 262)], 5.0, 2.0, seed=164)])
KNOBS = S.many([S.ell(x, y, a, b, r, 1.6, 170 + i) for i, (x, y, a, b, r) in enumerate(((224, 14, 9, 6, 0), (252, 14, 9, 6, 0), (80, 118, 9, 5, 0), (30, 118, 8, 5, 0), (190, 84, 7, 5, 0), (146, 134, 8, 4, 0), (212, 150, 7, 5, 0), (266, 152, 6, 6, 0), (100, 236, 8, 5, 0), (20, 170, 9, 5, 0), (92, 142, 7, 4, 0), (190, 196, 7, 4, 0), (10, 250, 6, 6, 0), (30, 254, 8, 4, 0)))])
LAVA = (RIVER - BRIDGES) + CRATERS
WOOD = S.many([S.ell(x, y, a, b, 0, 2.0, 190 + i) for i, (x, y, a, b) in enumerate(((22, 24, 12, 8), (136, 14, 8, 4), (80, 128, 7, 4), (196, 78, 6, 5), (160, 144, 6, 4), (218, 160, 8, 6), (258, 126, 6, 5), (120, 224, 7, 4), (160, 250, 14, 4), (92, 186, 6, 5), (184, 180, 7, 5), (14, 160, 5, 5), (90, 100, 7, 4), (250, 150, 6, 5)))])
VEIN = S.many([S.stroke(p, .55, .5, seed=210 + i) for i, p in enumerate(([(142, 112), (150, 124), (146, 140)], [(186, 150), (200, 146), (214, 156)], [(126, 98), (138, 92), (146, 80)], [(112, 82), (100, 96), (92, 108)], [(200, 176), (186, 180), (174, 176)], [(216, 196), (208, 206), (194, 208)]))])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=LAVA + GONE, water=STEPS, water_deep=2.4, wood=WOOD, clear=S.many([YARD, ANVIL, ORCHARD, SINTER, GLASS, LINKYARD, TIP, APRON, CONES, RIVER.grow(1.4)]), rock=S.many([RIM, KNOBS]) - BRIDGES.grow(1))
CLEARINGS = [(22, 138, 10, 6), (238, 34, 10, 5), (120, 79, 8, 4), (28, 242, 7, 4), (133, 162, 20, 6), (133, 198, 16, 6)]
BLUEBELL_PATCHES = [(150, 200, 14, 8), (90, 110, 12, 6)]
TRODDEN = [(22, 138, 8, 5)]
LIFT, TINT = (1.16, 1.10), (1.04, .98, .95)
NPC_POSITIONS = {"glo_innkeeper": (114, 163), "glo_shop": (150, 163), "glo_smith": (126, 200), "glo_master": (134, 159), "glo_apprentice": (142, 201), "glo_dwarf": (120, 159), "glo_troll": (146, 159)}
SUBZONES = [("The Clinker Road", 8, 112, 64, 46, None), ("Smidjeby", 74, 146, 100, 66, None), ("The Two Chimneys", 64, 16, 142, 78, None), ("The Warm Steps", 8, 44, 56, 66, None), ("The Ash Orchard", 8, 176, 82, 76, None), ("The Linkyard", 202, 14, 72, 74, None), ("The Black Glass", 198, 88, 72, 54, None), ("The Long Pour", 216, 176, 58, 72, None), ("The Tip", 116, 210, 100, 42, None), ("The Red River", 92, 90, 108, 56, None)]
NO_TREES = [(132, 180, 50, 34), (48, 214, 42, 38), (36, 76, 30, 32), (232, 112, 36, 28), (238, 54, 38, 34), (246, 214, 26, 32), (170, 230, 50, 20), (92, 54, 40, 32), (172, 46, 36, 28), (22, 138, 14, 10)]
CHEST_SPOTS = [(20, 40), (134, 20), (262, 40), (262, 134), (184, 250), (70, 118), (84, 244), (214, 170)]
NPCS = {"pour": (238, 222), "steps": (58, 92), "orchard": (54, 200), "links": (236, 82), "glass": (218, 104), "tip": (156, 214), "ridge": (134, 46)}
SPOTS = {"pour": [244, 226], "lip": [246, 220], "winch": [232, 232], "town": [133, 162], "steps": [60, 80], "steps_b": [56, 104], "orchard": [46, 218], "orchard_b": [68, 214], "links": [236, 70], "crack": [254, 88], "glass": [232, 112], "glass_b": [250, 104], "tip": [180, 214], "ridge": [134, 38], "bridge": [184, 132], "horn": [84, 163], "chim": [112, 104]}


def dress(L):
    # ---- the Clinker Road: they've lined it with everything that didn't come out right
    K.put(L, [("th_chain_link", 30, 132, 4), ("th_shield_rack", 44, 134, 5), ("sc_carved_post", 26, 146, 7), ("sc_carved_post", 26, 130, 7), ("sc_street_lamp", 54, 140, 6), ("sc_street_lamp", 72, 150, 6), ("dh_anvil", 60, 154, 3)], nudge=3)
    # ---- Smidjeby: on the top there's where they eat, and round the foot there's where they work
    K.put(L, [("th_smithy", 108, 158, 9), ("sc_box_houses", 122, 155, 8), ("th_smithy", 146, 157, 9), ("sc_box_houses", 159, 157, 7), ("sc_long_table", 128, 164, 5), ("sc_long_table", 140, 164, 5), ("sc_brazier", 96, 164, 5), ("sc_brazier", 164, 163, 5), ("th_war_banner", 134, 156, 7)], road_ok=True, nudge=4)
    K.put(L, [("th_smithy", 110, 201, 9), ("ip_forge", 120, 196, 6), ("ab_crucible", 144, 196, 6), ("dh_anvil", 131, 198, 3), ("th_smithy", 158, 202, 9), ("th_shield_rack", 150, 200, 4), ("sc_armory", 116, 206, 7), ("sc_street_lamp", 124, 204, 6), ("sc_street_lamp", 140, 204, 6), ("ip_smelter", 152, 206, 7)], road_ok=True, nudge=4)
    K.put(L, [("th_stump_house", 90, 180, 10), ("sc_box_houses", 98, 188, 8), ("th_stilt_house", 172, 182, 10), ("sc_box_houses", 170, 194, 8), ("cs_washing_line", 92, 190, 5), ("sc_barrel_rack", 104, 182, 4), ("sc_barrel_rack", 162, 184, 4), ("sc_soup_cauldron", 100, 178, 4), ("th_giant_cart", 160, 176, 7), ("cv_burn_coal_cart", 104, 192, 4)], nudge=5)
    # ---- the Two Chimneys
    K.put(L, [("st_fumarole", x, y, 4) for x, y in ((70, 40), (112, 34), (76, 74), (150, 34), (192, 38), (188, 62), (152, 66), (118, 52))] + [("ab_vent_rock", x, y, 3) for x, y in ((64, 58), (98, 82), (148, 50), (200, 50))] + [("th_basalt", x, y, 6) for x, y in ((56, 40), (126, 28), (206, 32), (140, 60))], nudge=4)
    K.put(L, [("sc_street_lamp", 128, 70, 6), ("sc_street_lamp", 130, 34, 6), ("sc_shield_bench", 138, 42, 4), ("sn_lookout_platform", 142, 34, 8)], nudge=3)
    # ---- the Warm Steps
    K.put(L, [("sc_shield_bench", 60, 74, 4), ("sc_shield_bench", 58, 100, 4), ("cs_washing_line", 62, 84, 5), ("th_stump_house", 20, 104, 9), ("sc_street_lamp", 56, 70, 6), ("sc_street_lamp", 60, 106, 6), ("th_worn_statue", 14, 60, 8), ("sc_garden_bowl", 54, 88, 3)], shore_ok=True, nudge=4)
    # ---- the Ash Orchard: six rows, and every one of the trees has got a name
    K.put(L, [("glo_apple_tree", x, y, 7) for x, y in _ROWS], nudge=1)
    K.put(L, [("th_barrel_and_mug", 76, 200, 5), ("sc_crates_small", 72, 220, 4), ("sc_crates_small", 26, 222, 4), ("th_giant_cart", 74, 234, 7), ("th_beehive", 18, 208, 4), ("th_beehive", 22, 214, 4), ("th_stump_house", 74, 190, 9), ("sc_long_table", 60, 226, 5), ("sc_barrel_rack", 34, 246, 5)], nudge=4)
    # ---- the Linkyard
    K.put(L, [("sn_pulley_hoist", 208, 44, 9), ("sn_pulley_hoist", 268, 60, 9), ("sn_scaffold", 212, 72, 8), ("sn_scaffold", 248, 80, 8), ("th_war_banner", 228, 30, 8), ("th_war_banner", 250, 30, 8), ("sc_brazier", 232, 36, 5), ("sc_brazier", 245, 36, 5), ("th_chain_bollard", 206, 66, 4), ("th_chain_bollard", 240, 86, 4), ("cv_burn_coal_cart", 224, 44, 4), ("th_giant_cart", 254, 40, 8)], nudge=4)
    # ---- the Black Glass
    K.put(L, [("ashx_obsidian_spires", x, y, h) for x, y, h in ((214, 94, 9), (258, 100, 8), (248, 130, 9), (212, 130, 7), (226, 90, 6), (262, 118, 7))] + [("rf_obsidian_spikes", x, y, 4) for x, y in ((240, 96, ), (222, 124), (244, 118))], nudge=3)
    # ---- the Tip, and the Long Pour
    K.put(L, [("th_giant_cart", 152, 220, 8), ("cv_burn_coal_cart", 186, 222, 4), ("cv_burn_coal_cart", 144, 226, 4), ("ab_slag_heap", 162, 240, 6), ("ab_slag_heap", 186, 246, 6), ("ab_slag_heap", 122, 246, 5), ("sc_street_lamp", 164, 212, 6), ("sc_street_lamp", 194, 214, 6)], nudge=4)
    K.put(L, [("sn_pulley_hoist", 230, 228, 10), ("sc_brazier", 236, 216, 5), ("sc_brazier", 232, 240, 5), ("th_chain_bollard", 240, 234, 4), ("sc_shield_bench", 236, 228, 4), ("sc_box_houses", 224, 240, 7), ("sc_street_lamp", 228, 218, 6), ("th_great_anchor", 258, 190, 7)], shore_ok=True, nudge=3)


_LV = g("lava_crust", 1.26, 1.45, (1.18, .92, .66))
dress_module(globals(), SPEC, rock_h=4.0, chasm_d=2.4, dark=.0, deep_col=(120, 60, 40), sunk=[(_c1[0], -.6), (_c1[1], -.8), (_c1[2], -1.0), (_c1[3], -1.2), (_c2[0], -.6), (_c2[1], -.8), (_c2[2], -1.0), (_c2[3], -1.2), (ANVIL, -2.2), (HARDY, 1.2), (LINKS, -1.8), (TIP, -1.4), (BRIDGES, -1.0), (GULLIES, .4), (STEPRIM, -.4), (CRACK, .8)],
             ground=[("cone", g("basalt", 1.22, .8, (1.04, .97, .93)), CONES, 4.2, 3.0, False), ("cone2", g("basalt", 1.02, .8, (1.06, .94, .90)), _c1[1] + _c2[1], 4.6, 1.4, False), ("cone3", g("red_clay", .72, .7), _c1[2] + _c2[2], 5.0, 1.4, False), ("cone4", g("bog_iron", .92, .9), _c1[3] + _c2[3], 5.4, .8, False), ("gully", g("basalt", .78, .8), GULLIES, 5.6, .6, False),
                     ("yard", g("ember_ash", .92, .6), YARD, 4.2, 3.0, False), ("anvil", g("iron_plates", 1.10, .6, (1.0, 1.0, 1.04)), ANVIL, 7.0, .2, True), ("anvil2", g("iron_plates", 1.42, .5, (1.02, 1.0, 1.0)), ANVILTOP, 7.6, .3, True), ("edge", g("studded_slabs", 1.24, .6), ANVILEDGE, 8.0, .2, True), ("hardy", g("basalt", .50), HARDY, 8.6, .1, True),
                     ("orch", ("feralas/ground/fe_marsh_grass.png", 1.16, .85, (1.02, 1.0, .86)), ORCHARD, 4.4, 3.4, False), ("fallow", g("clover", 1.12, .9), FALLOW, 5.0, 1.0, False), ("sinter", g("marble_sand", 1.42, .4, (1.04, 1.0, .94)), SINTER, 4.2, 2.6, False), ("sinrim", g("marble_sand", 1.74, .3), STEPRIM, 5.8, .3, False),
                     ("glass", g("veined_stone", .50, .8, (.92, .96, 1.18)), GLASS, 4.8, .6, True), ("cracks", g("lava_crust", 1.10, 1.2), CRACKS, 6.0, .3, True), ("linky", g("rutted_path", .84, .5), LINKYARD, 4.2, 2.4, False), ("links", g("iron_plates", 1.30, .6, (1.02, 1.0, .98)), LINKS, 7.4, .2, True), ("linkd", g("iron_plates", .92, .6), LINKDARK, 7.8, .2, True), ("crack", g("lava_crust", 1.40, 1.3), CRACK, 8.4, .1, True),
                     ("tip", g("red_clay", .92, .6), TIP, 4.8, 1.8, False), ("tipb", g("cracked_clay", 1.10, .7, (1.08, .98, .84)), TIPBANDS, 5.2, .8, False), ("apron", g("block_wall", .96, .6, (1.02, .98, .96)), APRON, 5.0, .8, False), ("vein", g("lava_crust", .98, 1.1), VEIN, 5.8, .5, False), ("bridge", g("studded_slabs", 1.16, .7), BRIDGES, 9.0, .2, True)],
             floor=[("lava", _LV, LAVA), ("lavam", g("lava_crust", 1.90, 1.2, (1.24, 1.02, .66)), RIVERMID - BRIDGES), ("sky", g("open_sky", .74, .60, (.88, .88, 1.12)), GONE - RIVER)],
             shades=[], glows=[(LAVA, (255, 110, 34), 4.4, .22), (RIVERMID - BRIDGES, (255, 190, 80), 1.4, .16), (CRACKS, (255, 110, 40), 1.6, .30), (VEIN, (255, 110, 40), 2.0, .28), (CRACK, (255, 150, 60), 2.4, .5), (S.many([S.ell(x, y, 1.6, 1.2, 0, .1, 230 + i) for i, (x, y) in enumerate(((96, 163), (164, 162), (232, 35), (245, 35), (236, 215), (232, 239), (120, 195), (144, 195), (124, 203), (140, 203), (72, 149), (54, 139)))]), (255, 170, 80), 5.0, .40)])
D.K.install(globals(), SPEC, "It's warm. You'd forgotten what it was like. There are two mountains, and they're both on fire at the top, and nobody's paying any attention to it. The road's black, and it crunches. There's somebody hammering, and there's somebody else hammering, and it takes you a minute to hear that they're doing a tune. There's a river, down in the middle of it all, and it's a very cheerful color. Don't put your hand in it.", 141011, GLOD_TREES, GLOD_CLUTTER, spacing=13, grove_keep=.5)
