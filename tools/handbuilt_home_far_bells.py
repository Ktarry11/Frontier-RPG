"""
Hand-built The Far Bells (224x212), level 42-44 (docs/hush_brief.md, 25 Dec 2026).

THE PLACE. Past the last bell. The grass goes on, but nobody's cut it. All of the middle of it is the Black, a lake that hasn't got a bottom, and the country lies around it like a horseshoe, with the open end to
the south-east. There's a bare hill to the north, and a meadow of bones as big as houses, and on the far side of it all there's a bronze door in the rock.

    The Far Post ....... where you come in (200,96)                      The Hill With No Bell  (146,42)
    The Lamp Gate ...... the bronze door, and the glass house (58,46)    The Blackshore ..... the inside of the horseshoe (112,108)
    The Bone Meadow .... (66,168)                                        The Thirty ......... thirty standing stones (154,178)

HARD CONTRACTS (world/homebrew_zones.py)
  (216, 96) <-> the White Fold   (40, 40) <-> the Last Lamp
"""
from tools import hush_kit as D
from tools.hush_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/tallows/baked_far_bells"
NAME, REGION = "The Far Bells", D.REGION
W, H = 224, 212
FOLD, LAMP = "The White Fold", "The Last Lamp"
DOORS = {(216, 96): (FOLD, (208, 96)), (40, 40): (LAMP, (40, 48))}
CAVES = {(216, 96): ("ent_gate_standing_stones", 7, 6), (40, 40): ("ent_iron_crypt_gate", 10, 9)}
START = (208, 96)
SHEET = D.pale(forest_floor=(D.GR + "kw_white_long.png", 0.8, 0.5, (0.9, 0.97, 1.1)), lake_shallow=(D.GR + "kw_black_water.png", 1.5, 0.8, (1.0, 1.0, 1.1)), lake_deep=(D.GR + "kw_black_water.png", 0.7, 0.8, (1.0, 1.0, 1.1)), beach=(D.GR + "kw_blue_rock.png", 1.15, 0.6, (1.0, 1.0, 1.05)), wet_sand=(D.GR + "kw_blue_rock.png", 0.95, 0.6, (1.0, 1.0, 1.05)), lake_mud=(D.GR + "kw_blue_rock.png", 1.0, 0.6, (1.0, 1.0, 1.05)))
S = Shapes(W, H, 1602)
BLACK = S.poly([(84, 84), (104, 74), (128, 78), (146, 90), (152, 106), (166, 118), (184, 126), (206, 134), (240, 138), (240, 160), (206, 156), (182, 150), (160, 146), (140, 148), (116, 144), (94, 136), (80, 122), (74, 102)], 3.0, 7, seed=1)
ISLES = S.ell(112, 108, 6, 4, 0, 1.0, 2) + S.ell(136, 122, 4, 3, 0, 0.8, 3)
WET = BLACK - ISLES
FORE = S.poly([(28, 38), (54, 34), (76, 44), (78, 60), (60, 70), (38, 66)], 1.6, 6, seed=4)
HILL = S.ell(148, 46, 17, 12, 0, 1.8, 5)
BONES = S.ell(66, 170, 21, 13, 10, 1.8, 6)
STONES = S.ell(154, 178, 15, 10, 0, 1.6, 7)
RIM = S.poly([(-20, -20), (244, -20), (244, 80), (222, 84), (214, 72), (204, 58), (192, 44), (180, 28), (164, 20), (146, 24), (128, 16), (112, 24), (96, 14), (78, 22), (60, 20), (52, 34), (28, 32), (18, 50), (22, 72), (12, 92), (18, 116), (10, 140), (16, 162), (22, 182), (40, 196), (64, 194), (84, 200), (106, 192), (130, 200), (154, 196), (178, 200), (196, 188), (204, 172), (222, 168), (244, 168), (244, 232), (-20, 232)], 3.0, 5, seed=8)
RIDGE = S.stroke([(112, 40), (110, 52), (116, 62)], [5, 5, 3.4], 1.4, seed=9) + S.stroke([(36, 90), (48, 96), (58, 92)], [4.4, 5, 3.4], 1.4, seed=10) + S.stroke([(110, 162), (114, 174), (108, 184)], [4, 5, 4], 1.4, seed=11) + S.stroke([(176, 62), (184, 74), (182, 84)], [4, 4.6, 3], 1.3, seed=12)
SPURS = S.many([S.ell(90, 56, 5, 4, 0, 1.4, 13), S.ell(42, 142, 6, 4, 0, 1.4, 14), S.ell(186, 178, 5, 4, 0, 1.4, 15), S.ell(170, 98, 4, 3, 0, 1.2, 16)])
CUTS = S.rect(33, 32, 47, 50, 0.3, 17)
ROADS = {"main": ([(220, 96), (204, 95), (188, 92), (170, 80), (160, 66), (140, 64), (118, 68), (98, 66), (80, 58), (62, 56), (40, 46)], 1.9), "west": ([(62, 60), (60, 84), (56, 108), (52, 130), (58, 150), (68, 166)], 1.5), "south": ([(70, 170), (92, 164), (104, 152), (124, 158), (140, 168), (154, 178)], 1.4), "hill": ([(156, 64), (150, 50)], 1.2)}
WOODS = S.many([S.ell(84, 38, 8, 5, 0, 1.8, 30), S.ell(192, 66, 5, 6, 0, 1.6, 31), S.ell(30, 108, 6, 8, 0, 1.8, 32), S.ell(38, 160, 6, 8, 0, 1.8, 33), S.ell(94, 180, 6, 7, 0, 1.8, 34), S.ell(130, 182, 7, 6, 0, 1.8, 35), S.ell(182, 164, 8, 5, 0, 1.8, 36), S.ell(126, 34, 6, 5, 0, 1.8, 37), S.ell(66, 118, 5, 7, 0, 1.6, 38), S.ell(178, 46, 5, 6, 0, 1.6, 39)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 216, 96, 9, 8)], fords=[], thicket=None, chasm=None, water=WET, water_deep=2.6,
                wood=WOODS, clear=FORE.grow(1) + HILL.grow(1) + BONES.grow(1) + STONES.grow(1), rock=(RIM + RIDGE + SPURS) - CUTS)
CLEARINGS = [(208, 96, 9, 7), (54, 54, 17, 10), (148, 48, 13, 9), (66, 170, 16, 9), (154, 178, 12, 8)]
BLUEBELL_PATCHES = [(166, 74, 6, 4), (48, 120, 5, 4), (126, 166, 5, 3)]
TRODDEN = [(54, 54, 10, 6)]
LIFT, TINT = (0.5, 1.45), (0.98, 1.0, 1.02)
IS_TOWN = False
NPC_POSITIONS = {}
SUBZONES = [("The Far Post", 184, 74, 38, 40, None), ("The Hill With No Bell", 118, 26, 60, 36, None), ("The Lamp Gate", 24, 30, 60, 44, None), ("The Blackshore", 70, 72, 100, 82, None), ("The Bone Meadow", 34, 150, 62, 42, None), ("The Thirty", 126, 160, 62, 38, None)]
NO_TREES = [(208, 96, 12, 10), (54, 50, 28, 20), (148, 46, 20, 14), (66, 170, 23, 14), (154, 178, 17, 11)]
CHEST_SPOTS = [(70, 28), (194, 54), (24, 130), (96, 188), (196, 176), (30, 80), (174, 188), (116, 30)]


def dress(L):
    K.put(L, [("kw_lamp_house", 66, 46, 14), ("kw_lamp_pile", 50, 56, 4), ("kw_lamp_statue", 30, 48, 7), ("kw_lamp_statue", 52, 42, 7), ("kw_dead_lamp", 58, 60, 6), ("kw_dead_lamp", 34, 58, 6), ("kw_stone_rail", 46, 62, 3), ("kw_finger_door", 78, 56, 5)], road_ok=True, nudge=4)
    K.put(L, [("kw_watch_post", 194, 84, 11), ("kw_touch_stone", 202, 90, 5), ("kw_knot_rope", 196, 98, 3), ("kw_stone_rail", 186, 96, 3)], road_ok=True, nudge=5)
    K.put(L, [("kw_knot_rope", 142, 44, 3), ("kw_white_boulder", 156, 40, 4), ("kw_white_boulder", 138, 52, 4), ("kw_touch_stone", 148, 40, 5)], nudge=4)
    K.put(L, [("kw_great_bones", 58, 164, 8), ("kw_great_bones", 74, 168, 9), ("kw_great_bones", 64, 178, 7), ("kw_great_bones", 84, 178, 6), ("kw_great_bones", 50, 174, 6)], nudge=5)
    K.put(L, [("kw_touch_stone", 154 + dx, 178 + dy, 4) for dx, dy in ((-12, -4), (-8, -7), (-3, -8), (3, -8), (8, -7), (12, -4), (13, 1), (11, 5), (6, 8), (-6, 8), (-11, 5), (-13, 1))], nudge=2)
    K.put(L, [("kw_glow_stalks", 86, 76, 4), ("kw_glow_stalks", 136, 152, 4), ("kw_glow_stalks", 162, 104, 4), ("kw_moss_ledge", 100, 146, 5), ("kw_white_stalagmite", 60, 104, 7), ("kw_white_stalagmite", 120, 70, 6), ("kw_white_mushring", 48, 136, 3), ("kw_white_boulder", 176, 160, 4), ("kw_white_mushring", 172, 72, 3)], nudge=6)


dress_module(globals(), SPEC, rock_h=4.0, dark=0.0,
             ground=[("fore", D.FLAGS, FORE, 4.0, 1.8, True), ("hill", D.CHALK, HILL, 2.8, 2.6, True), ("bones", D.ROOTS, BONES, 2.8, 2.6, True), ("stones", D.CHALK, STONES, 2.8, 2.4, True)],
             glows=[(S.many([S.ell(x, y, 1, 1) for x, y in ((86, 74), (136, 150), (162, 102), (66, 44))]), (140, 190, 255), 9.0, 0.28)])
K.install(globals(), SPEC, "There aren't any bells. You'd got used to them. The grass is as high as your chest, and it's all been combed the one way, toward the middle, where there's a lake. You'd call it black, but it's more that there's nothing there. Something out on it has got a light. It's small, and it's cold, and it isn't moving, and then you notice that it's nearer.", 16021, D.TREES, D.CLUTTER, spacing=5.6, grove_keep=0.75)
