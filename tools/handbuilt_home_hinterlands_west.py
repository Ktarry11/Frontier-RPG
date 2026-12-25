"""
Hand-built Hinterlands West (228x200), level 48-50 (docs/hinterlands_brief.md, 25 Dec 2026).

THE PLACE. High forest, on granite. A river comes off the peaks in the north-west and runs the whole length of the glen, over two falls, and out to the east. The dwarves' mountain stands over the top of it
with its gates shut. There's a lodge that the elves left, and a hollow in the south that's gone quiet, with a lake at the bottom of it.

    Aerie Peak ......... the shut gate under the mountain (52,48)        Plaguemist Ravine .. the cleft in the north (116,28)
    Quel'Danil Lodge ... the elves' lodge (178,46)                       The Bothy .......... the hut by the west road (44,148)
    The Creeping Ruin .. old stones in the middle (112,92)               Shadra'Alor ........ the hollow in the south (124,160)
    Valorwind Lake ..... the long water (72,96)

HARD CONTRACTS (world/homebrew_zones.py)
  (8, 160) <-> Eastern Hillsbrad   (92, 10) <-> Western Plaguelands South   (218, 112) <-> Hinterlands East   (138, 146) <-> the Weaver's Cut
"""
from tools import hinter_kit as D
from tools.hinter_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/hinterlands/baked_west"
NAME, REGION = "Hinterlands West", D.REGION
W, H = 228, 200
EAST, CUT = "Hinterlands East", "The Weaver's Cut"
DOORS = {(8, 160): ("Eastern Hillsbrad", (16, 160)), (92, 10): ("Western Plaguelands South", (92, 18)), (218, 112): (EAST, (210, 112)), (138, 146): (CUT, (138, 153))}
CAVES = {(8, 160): ("ent_gate_logs", 7, 6), (92, 10): ("ent_gate_pass_cairns", 7, 6), (218, 112): ("ent_gate_standing_stones", 7, 6), (138, 146): ("ent_spider_lair", 8, 7)}
START = (16, 160)
SHEET = D.highland()
S = Shapes(W, H, 1401)
RIVER = S.stroke([(38, 60), (46, 72), (58, 82), (72, 90)], [2.6, 3.0, 3.2, 4.0], 0.9, seed=2) + S.stroke([(86, 104), (100, 114), (120, 116), (140, 110), (158, 98), (176, 90), (196, 88), (214, 80), (240, 74)], [3.6, 3.4, 3.2, 3.4, 3.0, 3.4, 3.6, 4.0, 4.4], 1.0, seed=3)
LAKE = S.poly([(62, 84), (78, 82), (92, 92), (96, 104), (84, 110), (70, 104), (60, 96)], 2.0, 6, seed=4)
HOLLOW = S.ell(122, 168, 13, 8, -10, 1.6, 5)
BRIDGES = S.rect(146, 96, 155, 116, 0.2, 6) + S.rect(48, 70, 58, 92, 0.2, 7)
WET = (RIVER + LAKE + HOLLOW) - BRIDGES
LODGE = S.ell(178, 46, 17, 11, 0, 1.6, 8)
STONES = S.ell(112, 90, 12, 8, 0, 1.6, 9)
YARD = S.ell(44, 146, 12, 8, 0, 1.2, 10)
GATE = S.ell(54, 50, 13, 7, 0, 1.2, 11)
MOUNT = S.poly([(-20, -20), (80, -20), (82, 6), (74, 22), (76, 36), (66, 40), (44, 40), (36, 50), (24, 66), (14, 84), (10, 104), (14, 128), (6, 142), (-20, 146)], 3.2, 5, seed=12) + S.poly([(102, -20), (250, -20), (250, 64), (224, 62), (214, 40), (204, 22), (186, 20), (164, 18), (146, 24), (138, 12), (128, 6), (104, 4)], 3.2, 5, seed=13)
MOUNT = MOUNT + S.poly([(-20, 176), (8, 172), (28, 180), (56, 176), (82, 186), (92, 176), (100, 184), (124, 190), (146, 184), (158, 170), (176, 164), (196, 152), (206, 134), (222, 124), (250, 122), (250, 220), (-20, 220)], 3.2, 5, seed=14)
SPURS = S.many([S.ell(118, 48, 9, 13, 14, 1.8, 15), S.ell(100, 42, 5, 11, -10, 1.6, 16), S.ell(140, 70, 9, 5, 0, 1.6, 17), S.ell(92, 142, 9, 6, 20, 1.8, 18), S.ell(188, 128, 9, 5, -20, 1.6, 19), S.ell(28, 112, 7, 5, 0, 1.6, 20), S.ell(204, 60, 6, 4, 0, 1.4, 21), S.ell(168, 74, 6, 4, 10, 1.4, 22)])
RIM = S.poly([(100, 158), (108, 148), (126, 142), (144, 146), (150, 160), (146, 172), (152, 176), (160, 158), (152, 138), (128, 132), (104, 138), (92, 154)], 1.6, 6, seed=23)
ROADS = {"main": ([(4, 160), (24, 158), (40, 154), (58, 140), (74, 126), (96, 126), (118, 128), (136, 124), (150, 116), (152, 96), (166, 104), (190, 110), (224, 112)], 2.3), "north": ([(152, 100), (150, 86), (130, 82), (112, 78), (92, 66), (88, 50), (90, 30), (92, 6)], 1.9),
         "peak": ([(58, 140), (52, 122), (46, 104), (53, 92), (53, 70), (54, 54)], 1.7), "lodge": ([(151, 86), (156, 62), (170, 50)], 1.6), "ruin": ([(112, 78), (112, 90)], 1.3), "ravine": ([(90, 34), (104, 26), (120, 24)], 1.3), "hollow": ([(118, 128), (122, 144), (128, 154)], 1.4)}
WOODS = S.many([S.ell(68, 62, 9, 7, 0, 2.2, 30), S.ell(28, 134, 7, 6, 0, 2.0, 31), S.ell(74, 156, 11, 8, 0, 2.4, 32), S.ell(124, 104, 8, 4, 0, 1.8, 33), S.ell(180, 142, 9, 6, 0, 2.0, 34), S.ell(178, 72, 7, 6, 0, 2.0, 35), S.ell(204, 98, 7, 5, 0, 2.0, 36), S.ell(132, 34, 7, 7, 0, 2.0, 37), S.ell(82, 34, 3, 6, 0, 1.4, 38), S.ell(168, 122, 8, 5, 0, 2.0, 39), S.ell(94, 80, 6, 4, 0, 1.6, 40), S.ell(32, 92, 6, 7, 0, 2.0, 41)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 8, 160, 9, 8), ("ell", 92, 10, 9, 9), ("ell", 218, 112, 9, 8)], fords=[], thicket=None, chasm=None, water=WET, water_deep=2.4,
                wood=WOODS, clear=YARD.grow(2) + LODGE.grow(1) + STONES.grow(1) + GATE.grow(1) + BRIDGES.grow(2), rock=(MOUNT + SPURS + RIM) - S.rect(132, 143, 144, 160, 0.3, 42) - S.rect(116, 128, 128, 150, 0.8, 43))
CLEARINGS = [(16, 160, 9, 7), (92, 18, 8, 8), (210, 112, 9, 7), (138, 153, 7, 4), (44, 146, 11, 7), (54, 50, 11, 6), (178, 46, 14, 8)]
BLUEBELL_PATCHES = [(100, 104, 6, 3), (166, 90, 6, 4), (66, 118, 7, 4), (196, 104, 5, 3)]
TRODDEN = [(44, 146, 8, 5), (54, 50, 8, 4)]
LIFT, TINT = (1.1, 1.1), (1.0, 1.02, 0.97)
NPC_POSITIONS = {}
SUBZONES = [("The Bothy", 24, 132, 44, 28, None), ("Aerie Peak", 32, 38, 46, 34, None), ("Plaguemist Ravine", 84, 4, 58, 46, None), ("Quel'Danil Lodge", 152, 26, 56, 40, None), ("Valorwind Lake", 40, 76, 62, 38, None), ("The Creeping Ruin", 98, 74, 42, 34, None), ("Shadra'Alor", 96, 134, 62, 48, None)]
NO_TREES = [(16, 160, 11, 9), (92, 14, 11, 12), (212, 112, 12, 10), (138, 152, 9, 9), (44, 146, 15, 10), (54, 50, 15, 9), (178, 46, 19, 12), (112, 90, 13, 9), (150, 106, 8, 13), (53, 81, 8, 13)]
CHEST_SPOTS = [(196, 34), (128, 14), (28, 100), (64, 168), (104, 178), (206, 72), (150, 178), (170, 150)]


def dress(L):
    # ---- the Bothy: one small stone hut, and everybody who's ever been lost
    K.put(L, [("fe_small_cabin", 40, 142, 7), ("tau_cook_fire", 50, 148, 3), ("fe_woodpile", 34, 146, 3), ("ip_bench", 52, 143, 3), ("sn_cairn", 58, 146, 4), ("ek_signpost", 34, 154, 3), ("ash_travel_trunks", 46, 152, 3)], road_ok=True, nudge=5)
    # ---- Aerie Peak: the gate's been shut since the gryphons came down
    K.put(L, [("ent_gate_stone_pillars" if False else "fe_ogre_gate", 54, 44, 9), ("fe_hippogryph_nest", 42, 52, 5), ("fe_hippogryph_nest", 66, 50, 5), ("sn_cairn", 48, 56, 4), ("ip_barrel_stack", 60, 54, 3), ("sn_windsock", 68, 56, 4)], road_ok=True, nudge=5)
    # ---- Quel'Danil Lodge
    K.put(L, [("fe_highborne_arch", 178, 38, 7), ("fe_ivy_column", 168, 42, 5), ("fe_ivy_column", 188, 42, 5), ("fe_fallen_column", 186, 52, 5), ("fe_ruin_window", 166, 50, 5), ("ps_elven_lamp_post", 176, 52, 5), ("ps_ranger_lodge", 192, 48, 7), ("dh_wardstone_broken", 172, 56, 4)], nudge=5)
    # ---- the Creeping Ruin
    K.put(L, [("fe_statue_head", 106, 86, 5), ("fe_fallen_column", 118, 92, 5), ("fe_broken_stair", 112, 84, 5), ("fe_ivy_column", 102, 94, 5), ("fe_moss_boulder", 122, 86, 4)], nudge=5)
    # ---- Plaguemist Ravine, and the water
    K.put(L, [("fe_bone_pile", 116, 24, 3), ("fe_dead_snag", 122, 20, 6), ("fe_giant_mushrooms", 110, 18, 4), ("fe_small_falls", 40, 58, 6), ("fe_river_boulders", 68, 86, 4), ("fe_river_boulders", 132, 112, 4), ("fe_fallen_giant", 80, 120, 7), ("fe_nurse_log", 184, 100, 5)], nudge=5)
    # ---- Shadra'Alor: there's web on everything
    K.put(L, [("stv_troll_altar", 112, 156, 6), ("stv_troll_column", 104, 160, 5), ("stv_troll_column_fallen", 116, 150, 5), ("fe_egg_cluster", 134, 172, 3), ("fe_egg_cluster", 142, 164, 3), ("fe_egg_cluster", 108, 170, 3), ("stv_moss_curtain", 128, 156, 5)], nudge=5)


dress_module(globals(), SPEC, rock_h=3.6, dark=0.0,
             ground=[("lodge", D.RUIN, LODGE, 3.0, 2.0, True), ("stones", D.RUIN, STONES, 2.4, 2.0, True), ("yard", (D.FE + "fe_camp_earth.png", 1.0, 0.75, (1.0, 0.99, 0.96)), YARD, 5.0, 1.8, True), ("gate", (D.FE + "fe_granite.png", 1.02, 0.75, (1.0, 1.0, 0.98)), GATE, 4.0, 1.8, True), ("bridge", D.PLANKS, BRIDGES, 11.0, 0.3, True)],
             glows=[(S.many([S.ell(x, y, 1, 1) for x, y in ((50, 148), (176, 53))]), (255, 190, 110), 5.0, 0.3)])
K.install(globals(), SPEC, "It smells of cedar and cold water. You can hear a river before you can see it. There's a mountain over the trees with a gate in it, and the gate's shut, and there are gryphons sitting on the grass in front of it like hens. Nobody's flying.", 14011, D.TREES, D.CLUTTER, spacing=5.4, grove_keep=0.8)
