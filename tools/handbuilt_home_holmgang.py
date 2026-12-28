"""
Hand-built: Holmgang (272x252), level 60 (docs/holmgang_brief.md, 27 Dec 2026). The second of the five countries behind Stenhald's North Door.

THE PLACE. It's a lake, with sixty islands in it, and there's a ring on every one. If two giants can't agree then they row out to one, and one of them comes back, and that's the end of it. It's the clearest water in the world. In the middle you can see right down to the floor, and the floor's glass, and you can see right down through that.

    The Near Shore .... in from Regndal (254,150)         Skjoldby .......... the town, on the biggest island, with a shield on every wall (156,152)
    The Hazel Ring .... where they do the ones that matter (90,112)      The Oath Stone .... you put your hand on it first (42,62)
    Second Thoughts ... a very small island with a bench on it (182,100)  The Seconds' Camp . whoever's come to hold your coat (226,42)
    The Clear Water ... the middle of it, and there isn't a bottom (136,82)     The Pairs ......... the little ones, for sheep and fences (96,200)
    The Reed Isles .... (44,186)      Nobody's Island ... the only one that hasn't got a ring (222,214)

HARD CONTRACTS (world/homebrew_zones.py)
  (264, 150) <-> Regndal   (136, 78) <-> the Losers' Hall   (42, 44) <-> What Was Sworn   (244, 26) <-> the Shield Cellar
"""
import math

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_holmgang"
NAME, REGION = "Holmgang", "Thunvald"
W, H = 272, 252
HALL, SWORN, CELLAR = "The Losers' Hall", "What Was Sworn", "The Shield Cellar"
DOORS = {(264, 150): ("Regndal", (256, 150)), (136, 78): (HALL, (136, 86)), (42, 44): (SWORN, (42, 52)), (244, 26): (CELLAR, (244, 34))}
CAVES = {(264, 150): ("ent_gate_standing_stones", 9, 8), (136, 78): ("ent_door_wellstone", 8, 7), (42, 44): ("ent_exit_stone_stairs", 9, 8), (244, 26): ("ent_door_kharad_vault", 9, 8)}
START = (252, 150)
SHEET = D.lake()
S = Shapes(W, H, 8801)
# ---- the shore, all the way round, with bays in it
SHORE = S.many([S.poly([(290, -20), (246, -20), (250, 40), (240, 74), (248, 110), (242, 134), (240, 168), (250, 196), (244, 226), (290, 270)], 3.0, 4, seed=1), S.poly([(-20, -20), (290, -20), (290, 18), (236, 22), (190, 14), (140, 18), (92, 12), (50, 18), (-20, 14)], 3.0, 4, seed=2),
                S.poly([(-20, -20), (16, -20), (18, 40), (10, 90), (16, 140), (10, 190), (16, 270), (-20, 270)], 3.0, 4, seed=3), S.poly([(-20, 270), (-20, 236), (60, 232), (110, 238), (160, 232), (210, 238), (290, 232), (290, 270)], 3.0, 4, seed=4), S.ell(226, 40, 32, 24, 0, 2.4, 5)])
# ---- the islands. (x, y, how wide, how deep)
TOWN = S.poly([(128, 140), (140, 130), (166, 130), (186, 138), (192, 152), (184, 168), (160, 174), (136, 170), (124, 156)], 2.0, 5, seed=6)
HAZEL = S.ell(90, 112, 23, 18, 0, 1.0, 7)
OATH = S.ell(42, 60, 19, 17, 0, 2.2, 8)
THINK = S.ell(182, 100, 6.6, 5, 0, .5, 9)
NOBODY = S.ell(222, 212, 17, 12, 0, 2.4, 10)
MID = S.ell(136, 84, 8, 6.4, 0, .4, 11)
_SMALL = [(66, 88, 7), (120, 124, 6), (206, 74, 6.5), (152, 116, 5.5), (76, 146, 7), (98, 176, 7.5), (120, 198, 8), (84, 206, 7.5), (104, 222, 7), (146, 214, 7), (60, 170, 7), (170, 196, 7.5), (196, 188, 7), (218, 128, 6.5), (196, 118, 5.5), (86, 48, 7), (110, 32, 6.5), (160, 36, 6.5), (212, 164, 6), (66, 28, 5.5), (184, 60, 6), (234, 92, 6), (112, 152, 6)]
_REED = [(38, 184, 10, 7), (30, 204, 8, 5), (52, 200, 8, 6), (34, 166, 7, 5), (56, 218, 7, 5)]
SMALL = S.many([S.ell(x, y, r, r * .80, 0, .5, 20 + i) for i, (x, y, r) in enumerate(_SMALL)])
REEDS = S.many([S.ell(x, y, a, b, 0, 1.4, 50 + i) for i, (x, y, a, b) in enumerate(_REED)])
ISLES = S.many([TOWN, HAZEL, OATH, THINK, NOBODY, MID, SMALL, REEDS])
# ---- how you get about: they don't row unless they're going to fight
_WAYS = [[(256, 150), (212, 152), (188, 152)], [(128, 150), (112, 152), (96, 148), (76, 146)], [(130, 142), (120, 124), (106, 116)], [(74, 102), (66, 88), (56, 74)], [(150, 132), (152, 116), (136, 90)], [(170, 132), (178, 116), (182, 102)], [(184, 98), (196, 86), (206, 74), (216, 58)], [(206, 74), (184, 60), (160, 36), (158, 16)],
         [(48, 46), (66, 28), (86, 48), (110, 32), (112, 14)], [(76, 146), (60, 170), (46, 180)], [(76, 128), (76, 146)], [(38, 186), (52, 200), (56, 218), (60, 236)], [(34, 166), (38, 184), (30, 204)], [(152, 172), (146, 194), (120, 198), (98, 176), (92, 160), (88, 128)], [(120, 198), (84, 206), (104, 222), (110, 238)], [(120, 198), (146, 214), (150, 236)],
         [(168, 170), (170, 196), (196, 188), (212, 204)], [(170, 196), (146, 214)], [(228, 220), (232, 236)], [(212, 152), (212, 164), (196, 188)], [(212, 152), (218, 128), (234, 118), (246, 110)], [(218, 128), (196, 118), (182, 104)], [(234, 92), (240, 80)], [(18, 160), (34, 166)], [(24, 62), (10, 62)], [(196, 118), (206, 104), (234, 92)]]
WAYS = S.many([S.stroke(p, 1.75, .25, seed=70 + i) for i, p in enumerate(_WAYS)])
GLASSWAY = S.many([S.stroke([(136, 84), (112, 80), (92, 70), (86, 50)], 1.75, .15, seed=110), S.stroke([(136, 84), (160, 74), (184, 60)], 1.75, .15, seed=111)])
LAND = S.many([SHORE, ISLES])
PLANKS = (S.many([WAYS, GLASSWAY]) - LAND.grow(-1.0))
# ---- the Clear Water: that isn't the color of it, it's what's underneath
CLEAR = (S.poly([(106, 66), (128, 54), (156, 54), (176, 70), (178, 88), (162, 102), (134, 106), (110, 98), (100, 82)], 2.2, 5, seed=120) - LAND.grow(2.2)) - PLANKS.grow(.4)
CLEAREDGE = CLEAR.grow(2.6)
WATER = ((S.rect(-10, -10, W + 10, H + 10, 0, 121) - LAND) - PLANKS) - CLEAR
# ---- a ring on every one of them: trodden sand, and hazel rods round it
_rings = [(x, y, r) for x, y, r in _SMALL]
RINGS = S.many([S.ell(x, y, r * .66, r * .53, 0, .2, 130 + i) for i, (x, y, r) in enumerate(_rings)])
LINES = S.many([S.ell(x, y, r * .76, r * .61, 0, .12, 160 + i) - S.ell(x, y, r * .66, r * .53, 0, .12, 160 + i) for i, (x, y, r) in enumerate(_rings)])
BIGRING = S.ell(90, 112, 15.5, 11.8, 0, .2, 190)
BIGLINES = S.many([S.ell(90, 112, 17.2, 13.2, 0, .15, 191) - S.ell(90, 112, 15.6, 11.9, 0, .15, 191), S.ell(90, 112, 10.4, 7.9, 0, .15, 192) - S.ell(90, 112, 9.6, 7.2, 0, .15, 192), S.ell(90, 112, 2.6, 2.0, 0, .1, 193)])
SQUARE = S.ell(156, 153, 12, 7.6, 0, .5, 194)
BOSS = S.many([S.ell(156, 153, 9.6, 6.1, 0, .1, 195) - S.ell(156, 153, 8.8, 5.5, 0, .1, 195), S.ell(156, 153, 3, 1.9, 0, .1, 196)] + [S.stroke([(156 + 3 * math.cos(a), 153 + 1.9 * math.sin(a)), (156 + 9 * math.cos(a), 153 + 5.6 * math.sin(a))], .42, .05, seed=197) for a in [k * math.pi / 4 for k in range(8)]])
CAMP = S.ell(224, 44, 24, 15, 0, 2.0, 198)
MEADS = S.many([S.ell(x, y, a, b, r, 2.4, 200 + i) for i, (x, y, a, b, r) in enumerate(((260, 190, 7, 14, 0), (222, 212, 13, 8, 0), (258, 120, 7, 10, 0), (30, 242, 20, 5, 0), (180, 244, 20, 5, 0), (8, 110, 5, 16, 0), (120, 8, 18, 5, 0), (36, 66, 10, 7, 0), (172, 162, 9, 5, 0), (260, 60, 6, 12, 0), (240, 244, 14, 4, 0)))])
ROCKS = S.many([S.ell(x, y, a, b, r, 1.6, 220 + i) for i, (x, y, a, b, r) in enumerate(((30, 48, 8, 5, 0), (54, 50, 6, 4, 0), (28, 72, 5, 4, 0), (232, 24, 6, 4, 0), (256, 26, 7, 4, 0), (266, 84, 5, 8, 0), (8, 34, 6, 9, 0), (4, 214, 5, 9, 0), (76, 246, 9, 4, 0), (206, 8, 9, 4, 0), (268, 218, 5, 9, 0), (30, 6, 10, 4, 0)))])
RIM = S.many([S.stroke([(-10, 1), (90, 3), (190, 1), (282, 3)], 4.2, 1.6, seed=240), S.stroke([(1, -10), (2, 120), (1, 262)], 4.0, 1.6, seed=241), S.stroke([(271, -10), (269, 70), (270, 140)], 4.0, 1.6, seed=242), S.stroke([(270, 160), (270, 262)], 4.0, 1.6, seed=243), S.stroke([(-10, 251), (140, 249), (282, 251)], 4.2, 1.6, seed=244)])
WOOD = S.many([S.ell(x, y, a, b, 0, 2.0, 250 + i) for i, (x, y, a, b) in enumerate(((260, 100, 6, 7), (262, 172, 5, 6), (256, 212, 8, 6), (258, 14, 8, 5), (262, 44, 6, 7), (176, 6, 12, 4), (142, 8, 9, 5), (84, 6, 10, 4), (56, 8, 8, 4), (8, 72, 5, 9), (8, 132, 5, 8), (8, 176, 5, 9), (12, 238, 8, 6), (50, 244, 9, 4), (128, 244, 10, 4), (206, 246, 12, 4), (232, 214, 6, 5), (214, 206, 5, 4), (250, 242, 9, 5), (204, 30, 6, 5), (246, 56, 6, 5), (132, 164, 4, 3)))])
ROADS = {"in": ([(264, 150), (254, 150), (246, 150)], 2.2), "town": ([(188, 152), (170, 153), (142, 153), (128, 150)], 2.4), "n": ([(156, 146), (150, 132)], 2.0), "s": ([(156, 160), (152, 172)], 2.0), "camp": ([(216, 58), (222, 46), (236, 40), (244, 34)], 2.0), "camp2": ([(222, 46), (208, 24), (180, 12), (158, 14), (112, 12)], 1.8), "east": ([(246, 110), (254, 124), (254, 150), (256, 176), (252, 204), (244, 232), (232, 238)], 2.0), "north": ([(240, 80), (252, 70), (252, 50), (236, 40)], 1.8), "west": ([(112, 12), (84, 14), (40, 12), (12, 20), (10, 62), (12, 110), (14, 160), (12, 200), (20, 238), (60, 240), (110, 242), (150, 240), (196, 242), (232, 238)], 1.8), "oath": ([(56, 74), (48, 64), (42, 54)], 2.0)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=CLEAR, water=WATER, water_deep=5.0, wood=(WOOD - PLANKS.grow(2)) - ROCKS, clear=S.many([ISLES - NOBODY, CAMP, PLANKS.grow(1)]), rock=(S.many([RIM, ROCKS]) - PLANKS.grow(1)))
CLEARINGS = [(252, 150, 9, 7), (42, 53, 8, 5), (244, 35, 9, 5), (136, 87, 6, 3), (90, 112, 18, 13), (156, 153, 13, 8)]
BLUEBELL_PATCHES = [(222, 212, 14, 8), (256, 188, 10, 18)]
TRODDEN = [(224, 44, 18, 10), (252, 150, 7, 6)]
LIFT, TINT = (1.22, 1.08), (1.0, 1.01, 1.02)
NPC_POSITIONS = {"hlm_innkeeper": (146, 147), "hlm_shop": (170, 148), "hlm_smith": (176, 158), "hlm_caller": (156, 157), "hlm_daughter": (140, 160), "hlm_orc": (157, 167), "hlm_human": (144, 157)}
SUBZONES = [("The Near Shore", 236, 100, 34, 130, None), ("Skjoldby", 122, 128, 74, 48, None), ("The Hazel Ring", 64, 92, 52, 42, None), ("The Oath Stone", 20, 40, 46, 42, None), ("Second Thoughts", 172, 90, 20, 20, None), ("The Seconds' Camp", 194, 16, 66, 60, None), ("The Clear Water", 100, 54, 80, 52, None), ("The Pairs", 76, 168, 128, 62, None), ("The Reed Isles", 20, 156, 48, 70, None), ("Nobody's Island", 202, 198, 40, 30, None)]
NO_TREES = [(156, 152, 38, 26), (90, 112, 26, 20), (42, 60, 20, 18), (136, 84, 10, 8), (182, 100, 8, 7), (224, 44, 26, 18), (252, 150, 12, 10)] + [(x, y, r + 1, r) for x, y, r in _SMALL]
CHEST_SPOTS = [(262, 236), (230, 206), (30, 206), (262, 70), (8, 92), (66, 30), (56, 220), (196, 118)]
NPCS = {"ring": (104, 114), "oath": (50, 66), "think": (182, 98), "camp": (218, 44), "pairs": (118, 196), "reeds": (40, 186), "nobody": (218, 212)}
SPOTS = {"ring": [90, 114], "ring_b": [80, 118], "oath": [42, 62], "think": [180, 102], "camp": [230, 48], "camp_b": [208, 40], "look": [134, 87], "look_b": [112, 80], "look_c": [160, 74], "pair_a": [98, 177], "pair_b": [146, 215], "pair_c": [170, 197], "reeds": [36, 186], "reeds_b": [52, 202], "nobody": [224, 214], "town": [156, 154], "shore": [252, 164], "shore_b": [256, 110], "north": [112, 12], "south": [110, 242]}


def dress(L):
    # ---- hazel rods round every ring
    for x, y, r in _SMALL:
        K.put(L, [("sc_carved_post", round(x + math.cos(a) * r * .84), round(y + math.sin(a) * r * .68), 3) for a in (-2.4, -.75, .75, 2.4)], nudge=1, road_ok=True)
    K.put(L, [("sc_carved_post", round(90 + math.cos(a) * 19), round(112 + math.sin(a) * 14.6), 6) for a in [k * math.pi / 6 + .26 for k in range(12)]], nudge=2)
    K.put(L, [("sc_brazier", 78, 106, 5), ("sc_brazier", 102, 106, 5), ("sc_shield_bench", 90, 99, 5), ("th_shield_rack", 82, 100, 6), ("th_shield_rack", 98, 100, 6), ("th_gong", 106, 109, 6)], nudge=2)
    # ---- Skjoldby
    K.put(L, [("sc_mead_hall", 156, 143, 16), ("sc_armory", 136, 148, 11), ("sc_town_house", 178, 147, 11), ("th_smithy", 184, 160, 10), ("sc_box_houses", 168, 168, 8), ("sc_small_houses", 132, 163, 13), ("sc_townhouse", 146, 169, 11), ("sc_arms_stall", 172, 154, 6), ("sc_fish_stall", 140, 155, 6), ("sc_ax_statue", 156, 153, 9), ("th_shield_rack", 146, 146, 6), ("th_shield_rack", 166, 146, 6), ("sc_crossed_banners", 150, 146, 6), ("sc_crossed_banners", 163, 146, 6), ("sc_street_lamp", 144, 158, 6), ("sc_street_lamp", 168, 158, 6), ("sc_street_lamp", 188, 150, 6), ("sc_soup_cauldron", 162, 162, 5), ("sc_long_table", 152, 164, 5)], road_ok=True, nudge=5)
    # ---- the Seconds' Camp
    K.put(L, [("si_tent_large", 214, 38, 9), ("si_tent_large", 232, 36, 9), ("si_tent_small", 206, 48, 7), ("si_tent_small", 242, 48, 7), ("si_tent_small", 222, 32, 7), ("sc_long_table", 224, 50, 5), ("sc_long_table", 212, 52, 5), ("th_fire_pit", 220, 46, 6), ("th_shield_rack", 204, 40, 7), ("th_shield_rack", 238, 42, 7), ("th_shield_rack", 228, 56, 6), ("sc_barrel_rack", 236, 54, 5), ("th_war_banner", 210, 34, 8), ("th_war_banner", 240, 34, 8), ("sc_carved_post", 216, 60, 7), ("th_gong", 230, 44, 6)], nudge=5)
    # ---- the Oath Stone
    K.put(L, [("th_runestone", 42, 60, 16), ("sc_brazier", 34, 62, 6), ("sc_brazier", 50, 62, 6), ("ent_side_standing_stones_a", 30, 62, 6), ("ent_side_standing_stones_b", 56, 60, 6)], nudge=3)
    # ---- Second Thoughts: there's a bench, and there's a lamp, and there's a boat home
    K.put(L, [("sc_shield_bench", 182, 97, 4), ("sc_street_lamp", 186, 99, 5), ("fe_highland_flowers", 178, 98, 2)], nudge=2)
    # ---- in the middle
    K.put(L, [("sc_brazier", 131, 83, 4), ("sc_brazier", 141, 83, 4)], nudge=2)
    # ---- the longships that they row out in, pulled up, or tied up
    K.put(L, [("th_longship", x, y, h) for x, y, h in ((198, 158, 9), (118, 164, 9), (74, 126, 8), (244, 162, 10), (210, 60, 9), (112, 208, 8), (56, 88, 8), (192, 104, 5))] + [("stv_rowboat", x, y, 4) for x, y in ((190, 142), (126, 134), (108, 180), (180, 200), (92, 214), (44, 194), (62, 34), (220, 134))], shore_ok=True, nudge=5)
    # ---- things that got left where they fell
    K.put(L, [("sk_giant_sword", x, y, h) for x, y, h in ((68, 86, 6), (122, 196, 6), (148, 212, 6), (62, 168, 5), (204, 72, 6), (110, 150, 5), (234, 90, 6), (108, 30, 6))] + [("mu_spear_shield", x, y, 4) for x, y in ((96, 174), (86, 204), (172, 194), (78, 148), (216, 126), (160, 34))], nudge=3)
    # ---- the reeds, and Nobody's Island, which is only an island
    K.put(L, [("ps_reed_clump", x, y, 4) for x, y in ((30, 182), (46, 180), (34, 190), (26, 204), (36, 208), (48, 204), (58, 198), (30, 164), (40, 168), (52, 220), (62, 216), (44, 212), (24, 176))] + [("th_stilt_house", 34, 180, 9), ("th_fish_rack", 44, 190, 6)], shore_ok=True, nudge=4)
    K.put(L, [("mg_silver_birch", 222, 208, 12), ("fe_flower_shrub", 214, 216, 3), ("fe_flower_shrub", 230, 214, 3), ("vot_fallen_log", 220, 218, 3)], nudge=4)
    # ---- the Near Shore
    K.put(L, [("th_boathouse", 250, 138, 11), ("sc_carved_post", 246, 146, 7), ("sc_carved_post", 246, 156, 7), ("th_great_anchor", 248, 170, 7), ("sc_street_lamp", 252, 158, 6), ("th_shield_rack", 260, 158, 6)], nudge=5)


_GL = (.96, 1.02, 1.04)
dress_module(globals(), SPEC, rock_h=3.6, chasm_d=2.0, dark=0.0, deep_col=(150, 200, 235), sunk=[(PLANKS, -.7), (RINGS, .35), (BIGRING, .6)],
             ground=[("mead", g("clover", 1.14, 1.0, (1.06, 1.04, .90)), MEADS, 4.2, 3.0, False), ("camp", g("rutted_path", 1.16, .7), CAMP, 4.0, 3.0, False), ("isle", g("flower_turf", 1.16, .9, (.98, 1.04, .92)), SMALL, 3.6, 1.6, False), ("town", g("rutted_path", 1.18, .65), TOWN.grow(-3), 4.0, 2.4, False), ("ring", g("marble_sand", 1.10, .9, (1.04, .98, .86)), S.many([RINGS, BIGRING]), 6.0, .5, True), ("line", g("tarred_planks", 1.5), S.many([LINES, BIGLINES]), 7.0, .2, True),
                     ("square", g("studded_slabs", 1.14), SQUARE, 5.0, .6, True), ("boss", g("iron_plates", 1.35), BOSS, 7.0, .2, True), ("mid", g("block_wall", 1.24, .7), MID.grow(-.8), 6.0, .5, True), ("plank", g("tarred_planks", 1.9, .85, (1.05, 1.0, .92)), PLANKS, 9.0, .3, True)],
             floor=[("sky", g("open_sky", 1.12, .95, _GL), CLEAR)],
             shades=[(S.many([S.ell(x, y, a, b, r, 3.0, 320 + i) for i, (x, y, a, b, r) in enumerate(((40, 116, 18, 12, 20), (72, 58, 14, 6, 0), (128, 172, 14, 6, 10), (200, 134, 12, 6, 0), (172, 224, 16, 6, 0), (22, 130, 8, 16, 0), (212, 190, 10, 6, 0), (140, 40, 20, 7, -8), (66, 190, 10, 6, 0), (220, 108, 8, 6, 0), (186, 32, 9, 6, 0), (154, 92, 14, 6, 14), (116, 92, 10, 5, 0)))]), (.80, .90, .98), 7.0), (S.many([S.ell(x, y, a, b, r, 3.0, 340 + i) for i, (x, y, a, b, r) in enumerate(((48, 138, 14, 6, 0), (30, 96, 10, 6, 0), (190, 210, 9, 8, 0), (130, 230, 12, 4, 0), (124, 66, 16, 6, 0), (164, 66, 9, 6, 0), (96, 24, 8, 4, 0), (228, 172, 8, 8, 0)))]), (1.14, 1.08, 1.02), 6.0)], glows=[(CLEAR, (214, 240, 255), 5.0, .30), (S.many([S.ell(x, y, 2, 1.6) for x, y in ((156, 147), (136, 150), (178, 149), (132, 165), (168, 169), (220, 46))]), (255, 190, 100), 5.0, .3)])
D.K.install(globals(), SPEC, "It's quiet. After all that rain, it's so quiet that you can hear somebody cough on the other side. There's a lake, and it's as flat as a plate, and the sun's just coming up at the far end. It's full of little islands. Every one of them's got a ring of sticks on it, and a bit of trodden sand. You look down off the jetty. You can see every stone, and there's a sword down there, and there's another sword.", 88011, D.LAKE_TREES, D.LAKE_CLUTTER, spacing=10, grove_keep=.6)
