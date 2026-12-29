"""
Hand-built: Hjarteslag (320x268), level 60 (docs/hjarteslag_brief.md, 28 Dec 2026). The second of the last three countries.

THE PLACE. You come out on a rock with a fortress on it, and there are chains going off it with links as big as a barn. At the other end of them there's a white country, and it's beautiful. There's pale grass, and there are reefs that glow in the dusk, and three round golden ponds in a row. The ground goes up and down a bit, very slowly. (Look at the map of it.)

    Ankerfast ......... the fortress town, on its own rock (154,232)      The Great Links ... you walk on them (118,190) and (206,190)
    The Pale Downs .... (190,134)                                         The Lantern Reef .. (152,86)
    The Gold Meres .... three of them, in a row (52,112)                  The Breathing Hill  something blows, now and then (104,112)
    The Rib Road ...... (214,150)                                         The Quiet Camp .... (112,146)
    The Red Cut ....... it's where they work (174,140)                    The Sleeping Fin .. (66,196)
    The Drumfield ..... (270,60)

HARD CONTRACTS (world/homebrew_zones.py)
  (154, 260) <-> Sotviken   (272, 28) <-> the Drumhold   (124, 60) <-> Behind the Gills   (232, 157) <-> the First Hook
  (188, 146) <-> Himmelhval, the raid (world/portal_manager.py)
"""
import math

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_hjarteslag"
NAME, REGION = "Hjarteslag", "Thunvald"
W, H = 320, 268
DRUM, GILLS, HOOK = "The Drumhold", "Behind the Gills", "The First Hook"
DOORS = {(154, 260): ("Sotviken", (154, 252)), (272, 28): (DRUM, (272, 38)), (124, 60): (GILLS, (124, 69)), (232, 157): (HOOK, (232, 163)), (188, 146): ("Himmelhval", (188, 152))}
CAVES = {(154, 260): ("ent_gate_standing_stones", 9, 8), (272, 28): ("ent_th_drum_gate", 15, 12), (124, 60): ("ent_exit_root_hollow", 9, 8), (232, 157): ("ent_exit_mine_adit", 9, 8), (188, 146): ("ent_hv_ladder", 7, 10)}
START = (154, 248)
_PEARL, _SEA = (.98, 1.0, 1.08), (.80, 1.04, 1.10)
SHEET = K.sheet(forest_floor=g("silver_grass", 1.14, .55, (.92, 1.04, 1.10)), forest_grass=g("silver_grass", 1.22, .55, (.94, 1.04, 1.10)), fern_floor=g("silver_grass", 1.04, .6, _SEA), root_earth=g("marble_sand", .92, .4, _PEARL), needle_mulch=g("silver_grass", 1.0, .5, _SEA), bluebell=("sea/ground/ab_glow_coral_rock.png", 1.10, 1.0), road_centre=g("marble_sand", 1.06, .3, _PEARL), road_edge=g("marble_sand", .92, .3, _PEARL),
                lake_shallow=g("cloud_floor", 1.0, .8), lake_deep=g("open_sky", .9, .8), stream_bed=g("marble_sand", .8), lake_mud=g("marble_sand", .8), beach=g("marble_sand", 1.0, .4), wet_sand=g("marble_sand", .86, .4),
                rocky_ground=g("silver_grass", 1.08, .5, (.94, 1.02, 1.10)), canopy=("sea/ground/ab_glow_coral_rock.png", .66, .9), cliff_a=g("basalt", 1.16, .5, (.92, .98, 1.10)), cliff_b=g("marble_sand", .62, .4, _PEARL))
_T = D._T
HJA_TREES = {"big": [_T("wt_glow_tree", 9), _T("ab_glow_fan", 8)], "mid": [_T("dc_pillar_coral", 6), _T("ab_glow_fan", 6), _T("sea_table_coral", 5)], "small": [_T("asp_grass_tussock", 2), _T("ab_glow_anemones", 3), _T("glow_coral_cluster", 3)], "woods": [_T("ab_glow_fan", 9), _T("wt_glow_tree", 10), _T("ab_glass_sponge", 7), _T("sea_table_coral", 7)]}
HJA_CLUTTER = [(0.012, 18, "asp_grass_tussock", 2, K.where("asp_grass_tussock")), (0.002, 27, "glow_coral_cluster", 2, K.where("glow_coral_cluster"))]
S = Shapes(W, H, 18101)
ALL = S.poly([(-20, -20), (340, -20), (340, 288), (-20, 288)], .1, 4, seed=1)
# ---- the white country
_top = [(34, 112), (40, 88), (58, 70), (86, 60), (120, 58), (156, 64), (192, 78), (224, 98), (250, 124), (268, 150)]
_bot = [(262, 166), (240, 166), (212, 170), (180, 172), (146, 170), (112, 166), (78, 156), (50, 138)]
BODY = S.poly(_top + _bot, 1.4, 5, seed=2)
TAIL = S.many([S.poly([(256, 146), (272, 148), (290, 166), (304, 156), (314, 164), (308, 186), (292, 194), (296, 214), (284, 222), (272, 208), (272, 188), (258, 170)], 1.6, 5, seed=3)])
FIN_S = S.poly([(82, 150), (112, 160), (106, 184), (88, 208), (62, 228), (40, 232), (34, 222), (48, 204), (62, 180)], 1.6, 5, seed=4)
FIN_N = S.poly([(112, 66), (146, 70), (146, 48), (134, 28), (112, 12), (90, 8), (84, 18), (98, 36)], 1.6, 5, seed=5)
BEAST = S.many([BODY, TAIL, FIN_S, FIN_N])
HIDE = BEAST - BEAST.grow(-3.4)
# ---- the rocks: one's got the town on it, and one's got the Drum
TOWNROCK = S.poly([(96, 226), (116, 212), (152, 208), (190, 211), (216, 224), (218, 244), (196, 258), (168, 264), (140, 264), (112, 256), (98, 242)], 2.2, 5, seed=10)
DRUMROCK = S.poly([(238, 46), (250, 26), (276, 16), (302, 26), (312, 48), (304, 74), (282, 86), (254, 82), (240, 66)], 2.2, 5, seed=11)
COURT = S.many([S.ell(154, 232, 21, 12, 0, .3, 12), S.poly([(108, 226), (204, 226), (208, 239), (106, 239)], .3, 7, seed=13)])
COURTRING = S.ell(154, 232, 17, 9.4, 0, .2, 14) - S.ell(154, 232, 15.4, 8.2, 0, .2, 14)
WALL = S.stroke([(100, 238), (106, 220), (124, 214), (152, 211)], 1.8, .2, seed=15) + S.stroke([(158, 211), (188, 214), (208, 222), (213, 240)], 1.8, .2, seed=16)
# ---- the Great Links: there are three chains, and you can walk down the middle of them
_CH = {"w": [(116, 214), (112, 196), (108, 178), (108, 162)], "e": [(196, 214), (204, 198), (210, 182), (212, 166)], "n": [(252, 78), (240, 92), (228, 106), (218, 118)], "t": [(216, 232), (244, 226), (266, 216), (280, 206)]}
CHAINS = S.many([S.stroke(p, 3.6, .1, seed=20 + i) for i, p in enumerate(_CH.values())])


def _along(p, step):
    out, carry = [], 0.0
    for (x0, y0), (x1, y1) in zip(p, p[1:]):
        d = math.hypot(x1 - x0, y1 - y0)
        t = carry
        while t < d:
            out.append((x0 + (x1 - x0) * t / d, y0 + (y1 - y0) * t / d, math.degrees(math.atan2(y1 - y0, x1 - x0))))
            t += step
        carry = t - d
    return out


_LK = [q for p in _CH.values() for q in _along(p, 11.0)]
LINKS = S.many([S.ell(x, y, 6.8, 5.0, a, .1, 40 + i) for i, (x, y, a) in enumerate(_LK)])
LINKHOLE = S.many([S.ell(x, y, 3.9, 2.2, a, .1, 40 + i) for i, (x, y, a) in enumerate(_LK)])
# ---- what's on her
SCUTES = S.many([S.ell(x, y, a, b, r, .6, 80 + i) for i, (x, y, a, b, r) in enumerate(((122, 112, 9, 5, 2), (142, 113, 9, 5.4, 4), (162, 116, 9, 5.6, 8), (181, 121, 8.6, 5.4, 14), (199, 128, 8.2, 5.0, 20), (216, 136, 7.8, 4.6, 26), (231, 145, 7, 4.2, 30), (245, 154, 6, 3.6, 32)))])
SCUTETOP = SCUTES.grow(-1.6)
FOLDS = S.many([S.stroke([(66 + 7 * i, 142 + 1.6 * i), (84 + 7 * i, 148 + 1.2 * i), (104 + 7 * i, 152 + .8 * i), (128 + 7 * i, 158 + .4 * i)], .5, .4, seed=90 + i) for i in range(3)] + [S.stroke([(70 + 9 * i, 72 - .6 * i), (92 + 9 * i, 68 + .2 * i), (116 + 9 * i, 68 + .8 * i)], .5, .4, seed=95 + i) for i in range(2)])
FINRAYS = S.many([S.stroke([(96 - 3 * i, 162 + 2 * i), (84 - 6 * i, 186 + 4 * i), (66 - 6 * i, 212 + 3 * i)], .7, .3, seed=100 + i) for i in range(3)] + [S.stroke([(122 + 6 * i, 62 + i), (118 + 5 * i, 42 + 2 * i), (102 + 6 * i, 22 + 4 * i)], .7, .3, seed=104 + i) for i in range(3)])
MERES = S.many([S.ell(55, 92, 6.4, 5.2, -30, .3, 110), S.ell(47, 107, 6.8, 5.6, -10, .3, 111), S.ell(49, 123, 6.2, 5.2, 16, .3, 112)])
MERELID = S.many([S.ell(55, 92, 9.4, 7.8, -30, .3, 110), S.ell(47, 107, 9.8, 8.2, -10, .3, 111), S.ell(49, 123, 9.2, 7.8, 16, .3, 112)]) - MERES
PUPIL = S.many([S.ell(55, 92, 1.5, 4.4, -30, .1, 113), S.ell(47, 107, 1.6, 4.8, -10, .1, 114), S.ell(49, 123, 1.5, 4.4, 16, .1, 115)])
BLOW = S.many([S.ell(98, 111, 3.4, 2.0, -24, .2, 116), S.ell(98, 117, 3.4, 2.0, 24, .2, 117)])
BLOWRIM = S.ell(99, 114, 11, 8.6, 0, .6, 118)
REEF = S.poly([(120, 74), (150, 70), (184, 82), (206, 98), (196, 108), (166, 104), (136, 100), (120, 92)], 2.4, 5, seed=120)
REEFPATCH = S.many([S.ell(x, y, a, b, r, 1.6, 121 + i) for i, (x, y, a, b, r) in enumerate(((132, 82, 8, 5, 0), (156, 80, 9, 5, 10), (180, 92, 9, 5, 20), (152, 95, 8, 4, 0), (106, 34, 9, 6, 40), (122, 48, 7, 5, 40), (62, 204, 8, 5, -40), (84, 184, 7, 5, -40)))])
CAMP = S.ell(116, 146, 17, 10, 4, .8, 130)
CAMPRING = S.ell(116, 146, 12, 6.8, 4, .4, 131) - S.ell(116, 146, 10.8, 5.9, 4, .4, 131)
# ---- the Red Cut: it goes in in steps, and there's iron round the edge of it
CUT = S.poly([(152, 140), (174, 132), (200, 140), (208, 152), (190, 164), (162, 162), (148, 152)], 1.0, 5, seed=140)
CUT2, CUT3 = CUT.grow(-3.4), CUT.grow(-7.0)
CUTRIM = CUT.grow(1.4) - CUT
SEAL = S.ell(178, 149, 5.4, 3.8, 0, .1, 141)
OLDCUTS = S.many([S.stroke(p, .8, .5, seed=142 + i) for i, p in enumerate(([(206, 108), (218, 112), (228, 122)], [(210, 114), (222, 120), (230, 130)], [(70, 78), (80, 84), (92, 86)], [(236, 158), (248, 162)], [(134, 126), (146, 130)]))])
# ---- the Drumfield
DRUMHEAD = S.ell(272, 58, 24, 17, 0, .3, 150)
DRUMRINGS = S.many([S.ell(272, 58, r, r * .71, 0, .2, 151) - S.ell(272, 58, r - 1.0, (r - 1.0) * .71, 0, .2, 151) for r in (22.4, 15.6, 8.8)])
DRUMBOLT = S.many([S.stroke([(272, 58), (272 + 13 * math.cos(a), 58 + 9 * math.sin(a)), (272 + 21 * math.cos(a + .16), 58 + 15 * math.sin(a + .16))], .5, .6, seed=160 + i) for i, a in enumerate((.3, 1.5, 2.6, 3.7, 4.9, 5.8))])
LAND = S.many([BEAST, TOWNROCK, DRUMROCK, CHAINS, LINKS])
GONE = ALL - LAND
WISPS = S.many([S.stroke([(x, y), (x + 14, y - 3), (x + 30, y + 1)], 1.6, .8, seed=170 + i) for i, (x, y) in enumerate(((10, 40), (30, 24), (170, 30), (196, 48), (220, 70), (286, 110), (10, 170), (16, 250), (130, 194), (150, 184), (170, 196), (236, 196), (240, 250), (290, 240), (6, 70), (60, 254)))])
ROADS = {"in": ([(154, 260), (154, 246), (154, 236)], 2.4), "court": ([(110, 232), (200, 232)], 2.2), "w": ([(122, 230), (116, 216), (112, 196), (108, 178), (108, 162), (110, 152)], 2.2), "e": ([(188, 230), (196, 214), (204, 198), (210, 182), (212, 166), (208, 158)], 2.2), "camp": ([(110, 152), (116, 146), (134, 136), (146, 126)], 1.8), "hill": ([(116, 146), (112, 130), (108, 118)], 1.7), "meres": ([(104, 116), (84, 112), (66, 108)], 1.8), "mere_n": ([(66, 108), (68, 96)], 1.5), "mere_s": ([(66, 108), (64, 120)], 1.5),
         "gill": ([(108, 116), (118, 96), (124, 82), (124, 69)], 1.7), "reef": ([(120, 92), (146, 88), (172, 94), (196, 104), (212, 114)], 1.7), "finn": ([(124, 70), (126, 54), (112, 32), (98, 20)], 1.6), "fins": ([(104, 156), (92, 176), (74, 200), (52, 220)], 1.7), "rib": ([(146, 126), (170, 128), (192, 134), (212, 146), (226, 148), (246, 158), (252, 160), (272, 172)], 1.9), "cut": ([(208, 158), (198, 152), (178, 154)], 1.8), "cut_w": ([(146, 126), (150, 140), (162, 148), (178, 154)], 1.7), "hook": ([(208, 158), (220, 163), (232, 163)], 1.8), "drum": ([(212, 114), (218, 118), (228, 106), (240, 92), (252, 78), (262, 66)], 2.2), "drum2": ([(262, 66), (272, 58), (272, 38)], 2.2), "drum3": ([(272, 58), (298, 52)], 1.8), "tail": ([(272, 172), (284, 188), (282, 206), (266, 216), (244, 226), (216, 232), (200, 232)], 2.0), "tail2": ([(284, 188), (300, 174)], 1.6)}
WOOD = S.many([S.ell(x, y, a, b, r, 1.4, 180 + i) for i, (x, y, a, b, r) in enumerate(((140, 76, 7, 4, 0), (166, 84, 8, 4, 16), (190, 100, 6, 3, 24), (136, 94, 5, 3, 0), (118, 42, 5, 5, 40), (96, 28, 5, 4, 40), (70, 186, 5, 6, -40), (80, 204, 6, 4, -40), (84, 92, 6, 4, 0), (76, 130, 6, 4, 10), (234, 126, 7, 4, 30), (246, 142, 5, 3, 30), (296, 180, 5, 4, 0), (86, 74, 6, 3, -14)))])
KNOBS = S.many([S.ell(x, y, a, b, 0, 1.2, 200 + i) for i, (x, y, a, b) in enumerate(((258, 30, 7, 5), (288, 28, 7, 5), (306, 62, 4, 6), (246, 60, 4, 6), (108, 250, 6, 5), (206, 250, 6, 5), (138, 258, 6, 4), (170, 258, 6, 4)))])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=S.many([GONE, MERES, BLOW]), water=None, water_deep=2.6, wood=WOOD, clear=S.many([COURT, CAMP, CUT, DRUMHEAD, CHAINS, MERELID, BLOWRIM]), rock=S.many([KNOBS, WALL]))
CLEARINGS = [(154, 246, 10, 6), (272, 40, 10, 5), (124, 70, 8, 4), (232, 163, 7, 3), (154, 232, 20, 10)]
BLUEBELL_PATCHES = [(152, 86, 34, 14), (108, 32, 18, 20), (72, 200, 20, 20)]
TRODDEN = [(154, 246, 8, 5)]
LIFT, TINT = (1.12, 1.06), (.98, 1.0, 1.05)
NPC_POSITIONS = {"hja_innkeeper": (134, 226), "hja_shop": (176, 226), "hja_smith": (178, 238), "hja_captain": (152, 228), "hja_striker": (130, 238), "hja_child": (162, 239), "hja_orc": (146, 241)}
SUBZONES = [("Ankerfast", 94, 206, 126, 60, None), ("The Sleeping Fin", 30, 158, 70, 78, None), ("The Great Links", 100, 172, 122, 34, None), ("The Quiet Camp", 98, 134, 36, 24, None), ("The Gold Meres", 32, 82, 44, 52, None), ("The Breathing Hill", 78, 100, 40, 32, None), ("The Lantern Reef", 80, 6, 130, 96, None), ("The Red Cut", 146, 130, 64, 38, None), ("The Rib Road", 208, 118, 108, 106, None), ("The Pale Downs", 118, 104, 92, 28, None), ("The Drumfield", 234, 14, 82, 78, None)]
NO_TREES = [(154, 234, 60, 26), (272, 54, 38, 34), (116, 146, 18, 11), (50, 107, 22, 28), (99, 114, 13, 10), (178, 149, 32, 18), (112, 190, 9, 28), (206, 190, 9, 28), (234, 100, 24, 26), (248, 222, 36, 16)]
CHEST_SPOTS = [(90, 14), (42, 226), (304, 164), (290, 212), (300, 40), (246, 130), (76, 70), (206, 254)]
NPCS = {"mender": (118, 141), "listener": (72, 104), "reefer": (150, 90), "cutter": (194, 148), "drummer": (282, 64), "links": (112, 200), "fin": (58, 214), "rib": (224, 148)}
SPOTS = {"mere": [58, 107], "mere_n": [66, 92], "camp": [116, 148], "blow": [106, 122], "fin": [48, 224], "finn": [94, 16], "reef": [172, 94], "cut": [178, 154], "seal": [178, 155], "drum": [272, 62], "links": [108, 180], "links_e": [206, 192], "tail": [302, 172], "rib": [240, 156], "court": [154, 236], "king": [274, 168], "back": [146, 122]}


def dress(L):
    # ---- Ankerfast: it's iron, and it's stone, and there's lightning in the walls
    K.put(L, [("kh_lightning_core", 154, 224, 12), ("kh_lantern", 142, 246, 8), ("kh_lantern", 166, 246, 8), ("kh_lantern", 118, 238, 8), ("kh_lantern", 194, 238, 8), ("th_gate", 154, 254, 11), ("th_brewhouse", 126, 222, 10), ("th_market", 184, 222, 9), ("th_smithy", 188, 238, 9), ("th_temple", 110, 236, 11), ("th_watchtower", 104, 228, 12), ("th_watchtower", 210, 230, 12), ("th_war_banner", 144, 222, 8), ("th_war_banner", 164, 222, 8), ("th_chain_bollard", 114, 221, 5), ("th_chain_bollard", 200, 221, 5), ("cs_storm_rod", 138, 216, 8), ("cs_storm_rod", 170, 216, 8), ("th_chain_link", 128, 250, 6), ("th_chain_link", 184, 252, 6), ("sc_shield_bench", 140, 236, 4), ("th_feast_table", 168, 234, 5), ("uf_chained_stormstone", 200, 246, 7), ("kh_obelisk", 116, 248, 9)], road_ok=True, nudge=4)
    # ---- the Drumfield: a ring of storm rods, and a gong as big as a house
    K.put(L, [("cs_storm_rod", int(272 + 29 * math.cos(a)), int(60 + 21 * math.sin(a)), 10) for a in (0.2, .9, 1.7, 2.5, 3.1, 3.8, 5.6)] + [("vy_lightning_battery", 254, 46, 9), ("vy_lightning_battery", 291, 46, 9), ("th_gong", 254, 72, 10), ("sk_engine_pylon", 298, 68, 11), ("th_war_banner", 262, 40, 8), ("th_war_banner", 282, 40, 8), ("th_chain_bollard", 250, 80, 5)], nudge=4)
    # ---- the Lantern Reef, and the two fins
    K.put(L, [("ab_glow_fan", 134, 82, 9), ("dc_pillar_coral", 158, 78, 8), ("ab_glow_anemones", 146, 82, 5), ("ab_glass_sponge", 178, 90, 8), ("sea_table_coral", 186, 98, 6), ("glow_coral_cluster", 150, 98, 6), ("wt_glow_tree", 168, 86, 11), ("sea_glow_clam", 160, 99, 5), ("ab_glow_fan", 108, 28, 9), ("wt_glow_tree", 122, 50, 11), ("dc_pillar_coral", 130, 38, 7), ("sea_glow_clam", 98, 24, 5), ("ab_glow_anemones", 88, 18, 5), ("wt_glow_tree", 78, 188, 11), ("ab_glow_fan", 62, 200, 8), ("sea_table_coral", 90, 196, 6), ("ab_glass_sponge", 48, 212, 7), ("glow_coral_cluster", 70, 220, 5)], nudge=4)
    # ---- the Quiet Camp: they're not giants, and it's all canvas and herbs
    K.put(L, [("wt_glow_spring", 124, 140, 6), ("nor_sledge_tent", 106, 142, 6), ("cs_crystal_lantern", 128, 148, 6), ("cs_crystal_lantern", 104, 150, 6), ("sc_soup_cauldron", 113, 149, 4), ("sc_garden_bowl", 110, 138, 4), ("ab_glow_anemones", 132, 142, 4), ("cs_washing_line", 100, 144, 5)], road_ok=True, nudge=4)
    # ---- the Red Cut
    K.put(L, [("sn_scaffold", 150, 148, 9), ("sn_scaffold", 206, 146, 9), ("sn_pulley_hoist", 164, 136, 10), ("sn_pulley_hoist", 192, 137, 10), ("th_flensing_rack", 156, 158, 5), ("th_flensing_rack", 200, 160, 5), ("th_red_jars", 166, 162, 4), ("th_red_jars", 190, 164, 4), ("th_red_jars", 204, 154, 4), ("th_winch_house", 214, 152, 9), ("sc_brazier", 170, 150, 5), ("sc_brazier", 187, 150, 5)], road_ok=True, nudge=4)
    # ---- the chains' ends, where they go in
    K.put(L, [("cs_chain_anchor", 102, 160, 9), ("cs_chain_anchor", 219, 160, 9), ("cs_chain_anchor", 224, 116, 9), ("cs_chain_anchor", 276, 210, 8), ("th_chain_link", 100, 172, 6), ("na_chain_heap", 206, 168, 4)], road_ok=True, shore_ok=True, nudge=4)
    # ---- by the meres, and along her back
    K.put(L, [("sea_glow_clam", 68, 86, 4), ("sea_glow_clam", 64, 130, 4), ("sc_shield_bench", 70, 112, 4), ("ab_glow_anemones", 40, 96, 4), ("pt_spine", 140, 104, 8), ("pt_spine", 186, 112, 8), ("pt_spine", 222, 130, 7), ("pt_spine", 250, 146, 6), ("th_runestone", 278, 164, 7), ("cs_crystal_lantern", 90, 108, 6), ("cs_crystal_lantern", 80, 118, 6)], nudge=4)


_GOLD = g("gold_grass", 1.5, 1.2, (1.20, 1.0, .52))
_RED = g("lava_crust", 1.14, 1.0, (1.24, .56, .50))
dress_module(globals(), SPEC, rock_h=4.6, chasm_d=3.4, dark=.0, deep_col=(120, 160, 214), sunk=[(BEAST.grow(-3), -1.4), (SCUTES, -2.6), (SCUTETOP, -3.4), (LINKS, -1.2), (CUT, 1.0), (CUT2, 2.0), (CUT3, 3.0), (MERELID, -2.2), (BLOWRIM, -2.4), (DRUMHEAD, -2.0), (COURT, -1.2)],
             ground=[("hide", g("marble_sand", 1.12, .35, _PEARL), HIDE, 4.6, 1.2, False), ("folds", g("marble_sand", .66, .4, _PEARL), FOLDS, 5.0, .3, False), ("rays", g("marble_sand", 1.30, .3, _PEARL), FINRAYS, 5.0, .4, False), ("scute", g("marble_sand", 1.0, .35, _PEARL), SCUTES, 5.4, .8, False), ("scutet", g("marble_sand", 1.28, .3, _PEARL), SCUTETOP, 5.8, .8, False),
                     ("reefp", ("sea/ground/ab_glow_coral_rock.png", 1.34, 1.0), REEFPATCH, 5.0, 1.8, False), ("rockt", g("basalt", 1.34, .5, (.94, .98, 1.08)), TOWNROCK, 4.0, 1.2, False), ("rockd", g("basalt", 1.16, .5, (.92, .96, 1.12)), DRUMROCK, 4.0, 1.2, False),
                     ("chain", g("iron_plates", .98, .5), CHAINS, 6.0, .2, True), ("link", g("iron_plates", 1.46, .5), LINKS, 6.6, .2, True), ("linkh", g("iron_plates", .56, .5), LINKHOLE, 7.0, .2, True),
                     ("court", g("studded_slabs", 1.18, .5), COURT, 5.4, .3, True), ("courtr", g("veined_stone", 1.44, 1.0, (.80, 1.0, 1.30)), COURTRING, 7.0, .2, True), ("camp", g("clover", 1.10, .8, (.90, 1.06, .96)), CAMP, 5.0, 1.0, False), ("campr", g("marble_sand", 1.40, .3), CAMPRING, 5.6, .3, True),
                     ("cutrim", g("iron_plates", 1.04, .5), CUTRIM, 6.6, .3, True), ("cut", g("red_clay", 1.02, .9, (1.16, .74, .74)), CUT, 5.4, .8, False), ("cut2", g("red_clay", .92, 1.0, (1.20, .60, .60)), CUT2, 5.8, .8, False), ("cut3", _RED, CUT3, 6.2, .8, False), ("seal", g("iron_plates", 1.50, .5), SEAL, 7.6, .2, True), ("olds", g("red_clay", .94, .8, (1.10, .80, .82)), OLDCUTS, 5.2, .4, False),
                     ("lid", g("marble_sand", 1.36, .3, (1.0, .99, 1.02)), MERELID, 6.0, .4, False), ("blowr", g("marble_sand", 1.24, .3, _PEARL), BLOWRIM, 5.4, .8, False),
                     ("dhead", g("studded_slabs", 1.40, .4, (1.04, 1.0, .92)), DRUMHEAD, 6.0, .3, True), ("dring", g("iron_plates", .72, .5), DRUMRINGS, 6.8, .2, True), ("dbolt", g("glacier_ice", 1.7, 1.2, (.66, .94, 1.34)), DRUMBOLT, 7.2, .2, True)],
             floor=[("sky", g("open_sky", .96, .9), GONE), ("wisp", g("cloud_floor", 1.16, .6), WISPS - LAND), ("gold", _GOLD, MERES), ("pupil", g("basalt", .30, .4), PUPIL), ("blow", g("cloud_floor", 1.3, .5), BLOW)],
             shades=[], glows=[(MERES, (255, 206, 96), 6.0, .40), (REEFPATCH, (90, 220, 255), 5.0, .20), (CUT3, (255, 80, 70), 4.0, .34), (DRUMBOLT, (110, 190, 255), 3.0, .36), (COURTRING, (110, 190, 255), 3.0, .30), (BLOW, (220, 240, 255), 5.0, .20)])
D.K.install(globals(), SPEC, "It's a fortress on a rock, with the sky on every side of it, and there are chains coming out of the walls. They're not for a drawbridge. Every link's as big as a barn, and there are people walking about on them with buckets of grease. They go off north, and they get smaller, and where they end there's a white country, all pale grass and colored lights. You don't think that you've ever seen anywhere so lovely. There's a sound under your feet, very low. It's gone before you can be sure of it.", 181011, HJA_TREES, HJA_CLUTTER, spacing=14, grove_keep=.55)
