"""
Hand-built: the Round Road (232x212), level 22-25, prestige 1 (docs/round_road_brief.md, 26 Dec 2026).

THE PLACE. A pilgrim road that goes in a circle, with a mountain in the middle of it and the sea on one side. You come in at the bottom, at Number One, and you turn left. Everybody turns left.

    Number One ......... the first temple and its village, in the south (116,170)     The Red Valley ..... maples, and the hut on the pass, in the north (120,30)
    The Cedar Mile ..... the old avenue, south-west (56,150)                           The Cape ........... the sea, the whirl and the cave with a hole in it, in the east (200,78)
    The Tea Hills ...... clipped rows on three round hills, in the west (30,104)       The Hot Water ...... pools, and what's in them (190,130)
    The Vine Bridge .... over the gorge, north-west (64,46)                            Eighty-Seven ....... the last but one, and everybody's tents, south-east (176,164)
    The Steps .......... up the mountain from Eighty-Seven's back gate, to the Eighty-Eighth (124,92)

HARD CONTRACTS (world/homebrew_zones.py)
  (116, 206) <-> Ashenvale East   (120, 86) <-> the Eighty-Eighth   (212, 92) <-> the Whirl   (150, 18) <-> the Kitchen on the Pass
"""
from tools import round_kit as D
from tools.round_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/round_road/baked"
NAME, REGION = "The Round Road", D.REGION
W, H = 232, 212
LAST, WHIRL, KITCHEN = "The Eighty-Eighth", "The Whirl", "The Kitchen on the Pass"
DOORS = {(116, 206): ("Ashenvale East", (116, 198)), (120, 86): (LAST, (124, 93)), (212, 92): (WHIRL, (205, 94)), (150, 18): (KITCHEN, (150, 26))}
CAVES = {(116, 206): ("ent_rr_red_gate", 8, 8), (120, 86): ("ent_rr_gatehouse", 10, 9), (212, 92): ("fe_small_falls", 7, 7), (150, 18): ("ent_rr_farmhouse", 9, 8)}
START = (116, 198)
SHEET = D.mountain()
S = Shapes(W, H, 1501)
LOOP = [(116, 176), (100, 168), (80, 162), (58, 152), (42, 136), (32, 116), (32, 94), (40, 74), (52, 58), (66, 46), (84, 36), (106, 32), (130, 32), (152, 36), (172, 46), (188, 60), (196, 78), (196, 98), (192, 118), (190, 138), (182, 156), (166, 166), (142, 172), (116, 176)]
STEPS = [(176, 156), (164, 148), (152, 146), (146, 138), (150, 128), (160, 120), (162, 108), (154, 98), (142, 100), (134, 106), (126, 102), (122, 92)]
SEA = S.poly([(206, -20), (212, 30), (208, 52), (214, 70), (210, 84), (216, 100), (212, 118), (218, 140), (214, 166), (222, 190), (216, 232), (262, 232), (262, -20)], 2.4, 6, seed=2)
GORGE = S.stroke([(98, 74), (84, 60), (72, 50), (60, 40), (42, 30), (22, 24), (-14, 18)], [3.0, 4.0, 4.6, 5.0, 5.0, 5.4, 6.0], 1.2, seed=3)
POOLS = S.many([S.ell(202, 130, 3.4, 2.6, 0, 0.8, 4), S.ell(206, 138, 2.8, 2.2, 0, 0.8, 5), S.ell(178, 126, 3.0, 2.4, 0, 0.8, 6), S.ell(172, 134, 2.6, 2.0, 0, 0.8, 7)])
POND = S.ell(192, 170, 5, 3.4, 0, 1.0, 8)
BRIDGE = S.stroke([(56, 56), (76, 38)], [3.2, 3.2], 0.1, seed=9)
WET = (SEA + GORGE + POOLS + POND) - BRIDGE
TOWN = S.ell(116, 172, 24, 15, 0, 1.6, 10)
GARDEN = S.ell(178, 168, 20, 12, 0, 1.6, 11)
RED = S.poly([(94, 22), (108, 15), (122, 20), (136, 14), (152, 20), (164, 24), (178, 38), (172, 50), (158, 46), (146, 51), (132, 45), (118, 49), (106, 42), (98, 44), (90, 34)], 4.0, 5, seed=12) + S.many([S.ell(78, 26, 6, 4, 20, 2.0, 44), S.ell(186, 50, 6, 4, 0, 2.0, 45), S.ell(170, 64, 5, 7, 0, 2.0, 46), S.ell(120, 80, 6, 4, 0, 1.6, 47), S.ell(140, 178, 5, 4, 0, 1.6, 48), S.ell(154, 112, 3, 3, 0, 1.0, 49)])
MOSS = S.many([S.ell(118, 26, 7, 4, 0, 2.2, 50), S.ell(150, 34, 6, 4, 30, 2.2, 51), S.ell(134, 38, 7, 3, 0, 2.0, 52), S.ell(66, 154, 10, 6, 20, 2.4, 53), S.ell(48, 138, 6, 9, 0, 2.2, 54), S.ell(30, 130, 6, 5, 0, 2.0, 55), S.ell(82, 170, 7, 4, 0, 2.0, 56), S.ell(196, 132, 12, 9, 0, 2.6, 57), S.ell(110, 96, 6, 6, 0, 2.0, 58), S.ell(132, 84, 5, 5, 0, 2.0, 59), S.ell(100, 184, 7, 5, 0, 2.0, 60), S.ell(192, 100, 6, 10, 0, 2.4, 61)])
SAND = S.ell(120, 94, 8, 5, 0, 1.0, 62)
OLDROAD = S.stroke([(42, 136), (32, 116), (32, 94), (40, 74), (54, 57)], [2.2, 1.6, 2.0, 1.6, 2.4], 0.9, seed=63) + S.stroke([(78, 38), (106, 32), (130, 32), (152, 36), (172, 46), (188, 60), (196, 78)], [2.4, 1.6, 2.2, 1.6, 2.2, 1.6, 2.0], 0.9, seed=64) + S.stroke([(196, 78), (196, 98), (192, 118), (190, 138), (182, 156)], [2.0, 1.6, 2.2, 1.6, 2.4], 0.9, seed=65)
GOLD = S.many([S.ell(150, 40, 10, 6, 10, 2.0, 13), S.ell(104, 28, 9, 5, 0, 2.0, 14)])
HILLS = S.many([S.ell(18, 88, 9, 7, 0, 1.4, 15), S.ell(20, 108, 10, 7, 0, 1.4, 16), S.ell(48, 104, 8, 9, 0, 1.4, 17)])
AVENUE = S.stroke([(100, 168), (80, 162), (58, 152), (42, 136)], [5.0, 5.0, 5.0, 5.0], 0.5, seed=18)
STAIR = S.stroke(STEPS, [3.8, 3.4, 3.4, 3.8, 3.4, 4.2, 3.6, 3.4, 3.6, 3.6, 4.4, 5.0], 0.4, seed=19)
SUMMIT = S.poly([(106, 78), (120, 74), (134, 78), (138, 90), (134, 102), (120, 106), (106, 100), (102, 88)], 1.6, 5, seed=41)            # the garden in the cloud, in front of the last gate
LEDGE = S.ell(160, 114, 7, 8, 10, 1.4, 42) + S.ell(146, 136, 6, 5, 0, 1.2, 43)                                                       # two places to sit down on the way up
MOUNT = S.poly([(70, 92), (78, 74), (94, 78), (104, 62), (124, 56), (146, 60), (164, 72), (172, 90), (172, 112), (164, 126), (150, 134), (130, 138), (104, 140), (84, 130), (72, 112)], 3.4, 5, seed=20)
RIM = S.poly([(-20, 126), (10, 130), (22, 150), (34, 172), (56, 182), (80, 190), (100, 200), (106, 232), (-20, 232)], 3.0, 5, seed=21) + S.poly([(126, 232), (128, 200), (148, 194), (170, 190), (196, 188), (216, 192), (216, 232)], 3.0, 5, seed=22) + S.poly([(-20, 40), (14, 44), (22, 62), (10, 78), (-20, 80)], 2.6, 5, seed=23) + S.poly([(30, -20), (40, 10), (66, 20), (80, 16), (92, 6), (140, 4), (170, 10), (196, 26), (208, 24), (208, -20)], 2.8, 5, seed=24)
SPURS = S.many([S.ell(60, 84, 5, 7, 20, 1.4, 25), S.ell(56, 124, 7, 5, -20, 1.4, 26), S.ell(182, 92, 5, 8, 0, 1.4, 27), S.ell(150, 152, 8, 4, 10, 1.4, 28), S.ell(92, 150, 6, 4, 0, 1.2, 29)])
ROADS = {"main": (LOOP, 2.4), "in": ([(116, 210), (116, 176)], 2.4), "stair": (STEPS, 1.6), "whirl": ([(196, 92), (206, 94)], 1.4), "hut": ([(146, 35), (150, 24)], 1.4), "cape": ([(192, 66), (202, 60)], 1.3)}
WOODS = S.many([S.ell(66, 170, 9, 5, 10, 2.0, 30), S.ell(68, 142, 8, 4, 20, 1.8, 31), S.ell(30, 150, 5, 5, 0, 1.6, 32), S.ell(86, 178, 6, 4, 0, 1.6, 33), S.ell(44, 122, 4, 4, 0, 1.4, 34), S.ell(18, 60, 5, 4, 0, 1.6, 35), S.ell(154, 182, 8, 4, 0, 1.8, 36), S.ell(176, 112, 6, 5, 0, 1.8, 37), S.ell(48, 40, 6, 4, 0, 1.6, 38), S.ell(186, 34, 7, 4, 20, 1.8, 39)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 116, 204, 9, 9)], fords=[], thicket=None, chasm=None, water=WET, water_deep=2.4,
                wood=WOODS, clear=TOWN.grow(1) + GARDEN.grow(1) + AVENUE.grow(1) + STAIR.grow(1) + SUMMIT + LEDGE + HILLS + BRIDGE.grow(2), rock=((MOUNT + SPURS + RIM) - STAIR.grow(1) - SUMMIT - LEDGE) - S.rect(142, 12, 158, 34, 0.4, 40))
CLEARINGS = [(116, 198, 8, 7), (124, 94, 6, 5), (205, 94, 6, 5), (150, 26, 7, 6), (116, 172, 22, 13), (178, 168, 18, 10)]
BLUEBELL_PATCHES = [(70, 156, 8, 4), (50, 142, 6, 5), (126, 52, 6, 3)]
TRODDEN = [(116, 174, 14, 6), (178, 168, 12, 6)]
LIFT, TINT = (1.2, 1.2), (1.0, 1.01, 0.97)
NPC_POSITIONS = {
    "rnd_stamps": (112, 168), "rnd_innkeeper": (100, 171), "rnd_shop": (128, 170), "rnd_smith": (136, 171), "rnd_bus": (110, 178), "rnd_orc": (120, 184), "rnd_edmund": (128, 182), "rnd_linnea": (118, 176), "rnd_cook": (102, 176), "rnd_herd": (94, 180), "rnd_weaver": (138, 184), "rnd_kondo": (106, 180),
}
SUBZONES = [("Number One", 88, 154, 58, 44, None), ("The Cedar Mile", 26, 128, 62, 54, None), ("The Tea Hills", 6, 72, 56, 56, None), ("The Vine Bridge", 20, 22, 66, 50, None), ("The Red Valley", 86, 10, 92, 48, None), ("The Cape", 178, 44, 44, 66, None), ("The Hot Water", 166, 110, 52, 38, None), ("Eighty-Seven", 154, 148, 60, 42, None), ("The Steps", 112, 80, 54, 62, None)]
NO_TREES = [(116, 172, 27, 17), (178, 168, 22, 13), (116, 200, 9, 12), (120, 92, 18, 15), (160, 114, 8, 9), (146, 136, 7, 6), (206, 94, 9, 7), (150, 24, 10, 10), (66, 47, 14, 13), (20, 88, 12, 9), (20, 108, 13, 9), (48, 104, 10, 11), (198, 132, 13, 10), (174, 130, 8, 9), (202, 60, 8, 7)]
CHEST_SPOTS = [(28, 140), (12, 98), (92, 50), (168, 28), (204, 72), (180, 118), (206, 176), (66, 66)]
#: where people who aren't in the village stand, and the places that quests send you to (tools/round_road_data.py, tools/round_road_quests.py)
NPCS = {"tea": (38, 104), "bridge": (52, 60), "gate": (174, 162), "cape": (200, 62)}
SPOTS = {"bridge_end": [50, 62], "steps_foot": [168, 150], "cave_mouth": [204, 62], "turn_cedar": [70, 158], "turn_bridge": [44, 68], "turn_red": [126, 34], "thanks_lantern": [44, 138], "thanks_wall": [104, 172], "thanks_gate": [114, 194]}


def dress(L):
    # ---- Number One: the first gate, the first hall, and the inn
    K.put(L, [("rr_temple_hall", 116, 160, 11), ("rr_pagoda", 134, 162, 13), ("rr_inn", 98, 164, 10), ("rr_bell_shelter", 132, 176, 7), ("rr_water_basin", 124, 180, 4), ("rr_staff_rack", 106, 176, 3), ("rr_hat_stand", 92, 176, 4), ("rr_tea_stall", 100, 180, 4), ("rr_firewood", 90, 170, 3), ("rr_jizo_row", 124, 190, 3),
              ("rr_stone_lantern", 110, 186, 5), ("rr_stone_lantern", 122, 186, 5), ("rr_marker", 108, 194, 3), ("rr_maple_red", 140, 178, 8), ("rr_maple_gold", 88, 160, 8)], road_ok=True, nudge=5)
    # ---- the Cedar Mile: the avenue, with a lantern between every two trees on the inside
    K.put(L, [("rr_great_cedar", 90, 158, 12), ("rr_great_cedar", 72, 166, 13), ("rr_great_cedar", 74, 150, 12), ("rr_great_cedar", 54, 158, 13), ("rr_great_cedar", 56, 140, 12), ("rr_great_cedar", 36, 146, 13), ("rr_stone_lantern", 82, 156, 5), ("rr_lantern_broken", 64, 158, 4), ("rr_stone_lantern", 62, 146, 5), ("rr_stone_lantern", 46, 146, 7), ("rr_wayside_shrine", 80, 168, 4), ("rr_jizo_row", 48, 130, 3)], nudge=5)
    # ---- the Tea Hills
    rows = [(x + (j % 2), y) for xs, ys in (((13, 18, 23), (84, 87, 90, 93)), ((13, 18, 23, 27), (103, 106, 109, 112)), ((43, 48, 53), (97, 100, 103, 106, 109, 112))) for j, y in enumerate(ys) for x in xs]
    K.put(L, [(("rr_tea_row" if i % 4 else "rr_tea_bush"), x, y, 2) for i, (x, y) in enumerate(rows)] + [("rr_farmhouse", 40, 92, 9), ("rr_waterwheel", 56, 76, 6), ("rr_persimmon_rack", 46, 88, 4), ("rr_persimmon", 32, 82, 8), ("rr_wayside_shrine", 26, 124, 4)], nudge=5)
    # ---- the Vine Bridge
    K.put(L, [("rr_vine_bridge", 54, 58, 6), ("rr_vine_bridge", 78, 38, 6), ("rr_wayside_shrine", 46, 62, 4), ("fe_river_boulders", 40, 34, 4), ("fe_moss_boulder", 84, 50, 4)], road_ok=True, nudge=5)
    # ---- the Red Valley
    K.put(L, [("rr_maple_red", x, y, h) for x, y, h in ((98, 22, 9), (112, 20, 8), (124, 22, 9), (136, 42, 8), (118, 42, 9), (104, 42, 8), (164, 34, 9), (160, 46, 8), (138, 20, 8))] + [("rr_maple_gold", 146, 46, 8), ("rr_maple_gold", 130, 44, 7), ("rr_stone_lantern", 120, 28, 5), ("rr_red_gate", 172, 42, 8), ("rr_marker", 142, 38, 3)], road_ok=True, nudge=5)
    # ---- the Cape
    K.put(L, [("rr_wayside_shrine", 198, 56, 5), ("rr_jizo_row", 194, 72, 3), ("rr_red_gate", 202, 80, 7), ("rr_lantern_broken", 200, 106, 4), ("fe_moss_boulder", 206, 50, 5)], road_ok=True, nudge=5)
    # ---- the Hot Water
    K.put(L, [("rr_hot_spring", 196, 126, 5), ("rr_hot_spring", 200, 140, 5), ("rr_hot_spring", 180, 134, 5), ("rr_water_basin", 186, 128, 4), ("rr_stone_lantern", 176, 120, 5), ("rr_firewood", 196, 146, 3)], nudge=5)
    # ---- Eighty-Seven, and eleven hundred people's tents
    K.put(L, [("rr_temple_hall", 184, 158, 10), ("rr_gatehouse", 162, 164, 9), ("rr_bell_shelter", 194, 162, 7), ("rr_staff_heap", 172, 176, 6), ("rr_staff_rack", 180, 172, 3), ("rr_hat_stand", 186, 176, 4), ("rr_tea_stall", 164, 176, 4), ("rr_persimmon_rack", 196, 176, 4), ("rr_stone_lantern", 170, 158, 5), ("rr_maple_gold", 202, 168, 8)], road_ok=True, nudge=5)
    # ---- the Steps, which go up in three goes, and the garden at the top
    K.put(L, [("rr_steps", 166, 149, 4), ("rr_steps", 150, 130, 4), ("rr_steps", 158, 100, 4), ("rr_stone_lantern", 142, 134, 5), ("rr_tea_stall", 146, 134, 4), ("rr_jizo_row", 164, 108, 3), ("rr_stone_lantern", 166, 116, 5), ("rr_maple_red", 156, 110, 7), ("rr_lantern_broken", 148, 104, 4),
              ("rr_pagoda", 108, 88, 13), ("rr_bell_shelter", 132, 86, 7), ("rr_stone_lantern", 112, 98, 5), ("rr_stone_lantern", 130, 98, 5), ("rr_maple_red", 106, 100, 8), ("rr_maple_gold", 134, 94, 7), ("rr_wayside_shrine", 104, 92, 4)], road_ok=True, nudge=4)


dress_module(globals(), SPEC, rock_h=4.2, dark=0.0,
             ground=[("town", D.TEMPLE, TOWN, 4.0, 1.8, True), ("garden", D.GRAVEL, GARDEN, 4.0, 1.8, True), ("red", D.RED, RED, 3.0, 2.6, True), ("moss", D.MOSS, MOSS, 3.0, 2.6, True), ("sand", D.GRAVEL, SAND, 4.0, 1.4, True), ("oldroad", D.PAVING, OLDROAD, 4.0, 1.2, True), ("gold", D.GOLD, GOLD, 3.0, 2.2, True), ("tea", D.TEA, HILLS, 3.0, 1.4, True), ("avenue", D.PAVING, AVENUE, 4.0, 1.6, True), ("stair", D.PAVING, STAIR, 5.0, 1.0, True), ("bridge", D.PLANKS, BRIDGE, 11.0, 0.3, True)],
             glows=[(S.many([S.ell(x, y, 1, 1) for x, y in ((98, 169), (110, 184), (122, 184), (46, 142), (62, 144), (82, 154), (170, 156), (146, 136), (160, 114), (112, 96), (130, 96), (120, 26))]), (255, 190, 110), 5.0, 0.3)])
K.install(globals(), SPEC, "There's a red gate, and there's mist, and it smells of cedar and somebody's lunch. A small bell goes by you on the road, on the back of somebody all in white. It's a very old road. It goes off to the left, and it comes back in from the right.", 15011, D.TREES, D.CLUTTER, spacing=5.6, grove_keep=0.8)
