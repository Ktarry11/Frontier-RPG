"""
Hand-built Hinterlands East (232x228), level 49-51 (docs/hinterlands_brief.md, 25 Dec 2026).

THE PLACE. The forest goes on until it stops. There's a cliff all the way down the east side of the map with the sea under it, and one cut down through it to a troll village on the beach. In the south there's
the stair: Jintha'Alor, a whole mountainside of terraces going up out of the trees. There's one more step on the top of it every morning.

    Seradane ........... the ring of old trees in the north (96,36)     Skulk Rock ......... the split rock (138,92)
    The Altar of Zul ... the old altar in the west (44,120)            The Overlook ....... the top of the cliffs (160,60)
    Jintha'Alor ........ the foot of the stair (104,168)               Revantusk ......... the village on the beach (204,132)
    The Long Beach ..... the strand, north and south of it (206,60)

HARD CONTRACTS (world/homebrew_zones.py)
  (8, 112) <-> Hinterlands West   (208, 218) <-> Arathi East   (28, 176) <-> Jintha'Alor   (104, 176) <-> the Stair Under the Stair   (138, 86) <-> Skulk Rock
"""
from tools import hinter_kit as D
from tools.hinter_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/hinterlands/baked_east"
NAME, REGION = "Hinterlands East", D.REGION
W, H = 232, 228
WEST, STAIR, ROCK, UNDER = "Hinterlands West", "Jintha'Alor", "Skulk Rock", "The Stair Under the Stair"
DOORS = {(8, 112): (WEST, (16, 112)), (208, 218): ("Arathi East", (208, 210)), (28, 176): (STAIR, (28, 183)), (138, 86): (ROCK, (138, 93)), (104, 176): (UNDER, (104, 183))}
CAVES = {(8, 112): ("ent_gate_standing_stones", 7, 6), (208, 218): ("ent_gate_rope_bridge", 7, 6), (28, 176): ("ent_troll_skull_cave", 9, 8), (104, 176): ("ent_exit_troll_temple", 9, 8), (138, 86): ("ent_root_cave", 8, 7)}
START = (16, 112)
SHEET = D.highland()
S = Shapes(W, H, 1451)
_SHORE = [(214, -20), (210, 14), (218, 34), (212, 56), (220, 78), (214, 98), (222, 116), (220, 138), (226, 154), (218, 176), (222, 198), (220, 250)]
LAND = S.poly(_SHORE + [(-20, 250), (-20, -20)], 2.8, 5, seed=1)
SEA = S.rect(-20, -20, W + 20, H + 20) - LAND
RIVER = S.stroke([(-10, 78), (14, 82), (36, 78), (58, 84), (78, 96), (98, 104), (122, 116), (144, 124), (160, 122)], [4.0, 3.8, 3.4, 3.2, 3.4, 3.2, 3.4, 3.2, 3.6], 1.0, seed=2)
FALLPOOL = S.ell(194, 116, 8, 6, 0, 1.2, 3) + S.stroke([(196, 118), (206, 112), (222, 112)], [2.8, 2.6, 4.0], 0.8, seed=4)
MERE = S.ell(96, 36, 9, 6, 0, 1.4, 5)
BRIDGES = S.rect(64, 82, 73, 102, 0.2, 6) + S.rect(203, 104, 212, 120, 0.2, 7)
JETTY = S.rect(216, 128, 229, 133, 0.1, 8)
WET = SEA + (RIVER + FALLPOOL + MERE) - BRIDGES - JETTY
BEACH = S.poly([(190, -20), (240, -20), (240, 250), (192, 250), (190, 200), (186, 170), (188, 140), (184, 104), (190, 70), (186, 30)], 2.0, 6, seed=9)
CLIFF = S.poly([(172, -20), (190, -20), (186, 12), (190, 34), (184, 56), (190, 74), (184, 96), (188, 108), (186, 118), (176, 126), (168, 120), (172, 104), (166, 88), (174, 70), (166, 50), (174, 30), (168, 10)], 2.2, 5, seed=10) + S.poly([(172, 142), (184, 138), (190, 150), (184, 170), (190, 190), (186, 210), (194, 250), (168, 250), (172, 222), (166, 200), (174, 182), (166, 162)], 2.2, 5, seed=11)
TREERING = S.ell(96, 36, 22, 15, 0, 1.6, 12)
VILLAGE = S.ell(204, 138, 13, 16, 0, 1.4, 13)
ALTAR = S.ell(44, 122, 13, 9, 0, 1.4, 14)
FOOT = S.ell(104, 184, 24, 9, 0, 1.4, 15) + S.rect(98, 176, 111, 186, 0.4, 16)
MOUNT = S.poly([(-20, 160), (14, 158), (30, 150), (52, 158), (66, 154), (76, 162), (78, 176), (74, 190), (82, 200), (70, 212), (60, 250), (-20, 250)], 3.0, 5, seed=17) + S.poly([(-20, -20), (166, -20), (150, 6), (128, 10), (108, 6), (84, 10), (62, 4), (44, 14), (22, 10), (10, 28), (12, 52), (4, 66), (-20, 68)], 3.0, 5, seed=18)
#: the bottom flights of the stair, that you can climb outside: three landings, back and forth up the mountain, to the gate
CLIMB = S.stroke([(92, 192), (78, 204), (60, 208)], [9.0, 8.0, 8.0], 0.4, seed=50) + S.stroke([(60, 208), (46, 204), (52, 190), (62, 182)], [8.0, 7.0, 7.0, 7.0], 0.4, seed=51) + S.stroke([(62, 182), (50, 174), (38, 178), (28, 184)], [7.0, 6.5, 7.0, 9.0], 0.4, seed=52)
STAIRROCK = S.poly([(78, 176), (76, 164), (84, 158), (94, 152), (114, 152), (126, 158), (134, 166), (132, 178), (128, 176), (118, 172), (104, 172), (90, 172), (82, 176)], 1.2, 6, seed=19)
SPURS = S.many([S.ell(138, 78, 13, 8, 0, 2.0, 20), S.ell(24, 98, 8, 4, 0, 1.6, 21), S.ell(68, 60, 9, 5, 20, 1.6, 22), S.ell(136, 46, 7, 10, 0, 1.8, 23), S.ell(84, 128, 9, 5, 0, 1.6, 24), S.ell(150, 150, 9, 6, -20, 1.8, 25), S.ell(40, 40, 8, 6, 0, 1.6, 26), S.ell(148, 196, 8, 6, 0, 1.6, 27)])
ROADS = {"main": ([(4, 112), (22, 112), (44, 108), (60, 104), (69, 100), (69, 82), (88, 76), (108, 74), (118, 92), (112, 100)], 2.2), "south": ([(60, 104), (72, 116), (100, 128), (116, 138), (112, 146), (138, 142), (156, 136), (172, 134), (188, 130), (202, 134)], 2.1),
         "stair": ([(138, 142), (142, 160), (140, 182), (122, 188), (104, 188), (92, 192)], 1.8), "north": ([(88, 76), (92, 60), (96, 50)], 1.5), "altar": ([(44, 108), (44, 120)], 1.4), "rock": ([(118, 92), (128, 98), (138, 96)], 1.4), "overlook": ([(108, 74), (126, 64), (152, 62), (160, 58)], 1.4),
         "beachn": ([(204, 130), (207, 112), (203, 90), (204, 60), (202, 30)], 1.5), "beachs": ([(204, 146), (204, 170), (206, 196), (208, 224)], 1.5)}
WOODS = S.many([S.ell(26, 134, 8, 7, 0, 2.2, 30), S.ell(56, 140, 7, 5, 0, 2.0, 31), S.ell(98, 116, 7, 3, 0, 1.6, 32), S.ell(156, 104, 8, 7, 0, 2.2, 33), S.ell(112, 58, 7, 6, 0, 2.0, 34), S.ell(152, 26, 9, 9, 0, 2.2, 35), S.ell(36, 62, 9, 6, 0, 2.0, 36), S.ell(152, 172, 8, 7, 0, 2.2, 37), S.ell(120, 206, 12, 7, 0, 2.2, 38), S.ell(94, 208, 7, 6, 0, 2.0, 39), S.ell(152, 214, 8, 6, 0, 2.0, 40), S.ell(124, 124, 6, 3, 0, 1.4, 41)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 8, 112, 9, 8), ("ell", 208, 218, 9, 8)], fords=[], thicket=None, chasm=None, water=WET, water_deep=2.6,
                wood=WOODS - BEACH, clear=VILLAGE.grow(2) + TREERING.grow(1) + ALTAR.grow(1) + FOOT.grow(2) + CLIMB.grow(1) + BRIDGES.grow(2), rock=(MOUNT + CLIFF + SPURS + STAIRROCK) - S.rect(133, 82, 144, 100, 0.3, 42) - CLIMB - S.rect(23, 173, 34, 190, 0.3, 43) - S.rect(99, 172, 110, 186, 0.3, 44))
CLEARINGS = [(16, 112, 9, 7), (208, 210, 9, 8), (104, 184, 16, 7), (28, 183, 8, 5), (138, 93, 7, 4), (96, 36, 18, 11), (44, 122, 11, 7), (204, 138, 11, 13)]
BLUEBELL_PATCHES = [(82, 50, 7, 4), (110, 48, 7, 4), (52, 94, 6, 3), (140, 112, 6, 3)]
TRODDEN = [(204, 138, 9, 11), (104, 184, 14, 6)]
LIFT, TINT = (1.1, 1.1), (1.0, 1.02, 0.97)
NPC_POSITIONS = {"hin_innkeeper": (200, 126), "hin_shop": (210, 126), "hin_smith": (197, 134), "hin_granny": (214, 144), "hin_elder": (204, 138), "hin_mason": (211, 136), "hin_herbs": (196, 142), "hin_cook": (208, 148), "hin_hide": (198, 150), "hin_boat": (222, 131), "hin_drum": (206, 131), "hin_guard": (190, 131), "hin_rescue": (202, 145), "hin_soup": (215, 149)}
SUBZONES = [("Revantusk", 188, 122, 42, 34, None), ("Seradane", 72, 18, 50, 36, None), ("Skulk Rock", 122, 68, 34, 34, None), ("The Altar of Zul", 28, 110, 34, 26, None), ("Under the Landings", 14, 160, 124, 60, None), ("The Overlook", 142, 36, 30, 42, None), ("The Long Beach", 188, 0, 44, 122, None), ("The Low Strand", 190, 156, 42, 72, None)]
NO_TREES = [(16, 112, 11, 9), (208, 212, 12, 14), (104, 182, 27, 14), (52, 192, 44, 24), (206, 60, 16, 70), (206, 190, 16, 40), (138, 92, 9, 10), (96, 36, 14, 9), (44, 122, 14, 10), (204, 138, 16, 20), (68, 92, 8, 13), (180, 131, 14, 7), (207, 112, 8, 11)]
CHEST_SPOTS = [(24, 34), (156, 12), (206, 14), (20, 144), (132, 216), (160, 84), (206, 182), (66, 72), (90, 200)]


def dress(L):
    # ---- Revantusk: it's been there for longer than anybody's kept count, and it's mostly made of boats
    K.put(L, [("stv_troll_hut", 200, 120, 8), ("stv_troll_hut", 212, 121, 7), ("stv_troll_hut", 196, 154, 7), ("stv_troll_platform", 206, 156, 6), ("stv_troll_cookfire", 204, 142, 3), ("stv_fish_rack", 212, 152, 3), ("stv_outrigger", 218, 124, 5), ("stv_outrigger", 218, 142, 5), ("stv_troll_drums" if False else "stv_troll_hand_drums", 209, 132, 3), ("stv_troll_baskets", 193, 138, 3),
              ("stv_troll_totem", 192, 126, 5), ("stv_troll_totem", 192, 135, 5), ("stv_fish_net", 214, 155, 3), ("stv_troll_brazier", 199, 130, 3), ("stv_palm_young", 196, 146, 5)], road_ok=True, nudge=5)
    # ---- the foot of the stair, and what you can see of it
    K.put(L, [("stv_troll_column", 94, 182, 6), ("stv_troll_column", 114, 182, 6), ("stv_troll_skull_pile", 90, 188, 3), ("stv_troll_brazier", 98, 186, 3), ("stv_troll_brazier", 111, 186, 3), ("stv_troll_war_drum", 118, 188, 4), ("stv_troll_ziggurat_block", 84, 184, 4), ("stv_troll_ziggurat_block", 126, 184, 4), ("stv_stone_pile", 82, 196, 3), ("stv_troll_steps", 72, 208, 6), ("stv_troll_brazier", 66, 212, 3), ("stv_troll_steps", 54, 200, 6), ("stv_troll_brazier", 46, 208, 3), ("stv_troll_steps", 56, 180, 6), ("stv_stone_pile", 66, 184, 3), ("stv_troll_brazier", 38, 182, 3), ("stv_troll_brazier", 20, 186, 3), ("stv_palm_young", 200, 36, 5), ("stv_palm_young", 210, 72, 5), ("stv_palm_young", 200, 176, 5)], road_ok=True, nudge=5)
    # ---- the Altar of Zul
    K.put(L, [("stv_troll_altar", 44, 116, 7), ("stv_troll_idol_head", 34, 120, 5), ("stv_troll_obelisk", 54, 118, 5), ("stv_troll_column_fallen", 38, 128, 5), ("stv_troll_skull_fence", 50, 128, 4)], nudge=5)
    # ---- Seradane: somebody's asleep, and it isn't here that they're doing it
    K.put(L, [("fe_giant_tree", 80, 30, 12), ("fe_giant_tree", 114, 32, 12), ("fe_vine_giant", 96, 22, 11), ("fe_dream_sapling", 86, 44, 5), ("fe_dream_flowers", 106, 42, 3), ("fe_dream_flowers", 90, 28, 3), ("ash_moon_rune_stone", 104, 46, 4)], nudge=5)
    # ---- Skulk Rock, the Overlook, the beaches
    K.put(L, [("fe_moss_boulder", 128, 94, 4), ("fe_bone_pile", 146, 96, 3), ("fe_granite_outcrop", 154, 52, 6), ("fe_hippogryph_nest", 162, 62, 5), ("sn_cairn", 158, 46, 4), ("stv_boat_wreck", 206, 44, 6), ("stv_turtle_shell", 200, 74, 4), ("stv_bleached_log", 208, 92, 4), ("stv_wreck_hull", 206, 188, 8), ("stv_anchor", 212, 172, 3), ("stv_driftwood", 202, 204, 4), ("fe_sea_stack", 224, 50, 5), ("fe_small_falls", 184, 112, 7)], nudge=5)


dress_module(globals(), SPEC, rock_h=3.8, dark=0.0,
             ground=[("beach", (D.FE + "fe_beach_sand.png", 1.0, 0.75, (1.0, 0.99, 0.96)), BEACH, 2.0, 2.4, True), ("ring", (D.FE + "fe_dream_grass.png", 1.0, 0.75, (0.98, 1.02, 1.0)), TREERING, 3.0, 2.2, True), ("village", (D.STV + "stv_camp.png", 1.0, 0.75, (1.02, 1.0, 0.96)), VILLAGE, 5.0, 1.8, True), ("altar", D.STEPS, ALTAR, 4.0, 1.6, True),
                     ("foot", D.STEPS, FOOT, 6.0, 1.2, True), ("climb", D.PLAZA, CLIMB, 7.0, 0.8, True), ("bridge", D.PLANKS, BRIDGES + JETTY, 11.0, 0.3, True)],
             glows=[(S.many([S.ell(x, y, 1, 1) for x, y in ((204, 143), (98, 187), (111, 187), (199, 131))]), (255, 180, 100), 5.0, 0.32), (S.ell(96, 36, 4, 3), (150, 255, 190), 8.0, 0.2)])
K.install(globals(), SPEC, "The trees stop at a cliff, and there's the sea, a long way down. There are drums on the beach. The other way, over the top of the forest, there's a stair going up the side of a mountain. It goes on up into the cloud. You count the steps for a while, and then you see that somebody's still putting them on.", 14511, D.TREES, D.CLUTTER, spacing=5.4, grove_keep=0.8)
