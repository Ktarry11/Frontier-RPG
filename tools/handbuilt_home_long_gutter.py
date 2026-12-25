"""
Hand-built The Long Gutter (208x236), level 39-41 (docs/tallows_brief.md, 25 Dec 2026).

THE PLACE. All the wax that ever ran off the Tallows went this way. It's cut one long winding channel down through the rock, north to south, as wide as a river and quite dry, and the road goes along the
bottom of it. There's a second great candle in the bend, and it's out. North-west of it is the Dipping House. At the south end there's a black gap in the wall, with a wind coming out of it.

    The Counting Gate .. where the King's people stop you (162,64)       The Dipping Yard ... in front of the Dipping House (66,58)
    The Unlit Rows ..... where the Gone-Outs stand (112,92)              The Snuffed Flame .. the dead candle (150,142)
    The Bend ........... where the Gutter turns (112,146)                The Draft .......... the gap in the wall (48,206)

HARD CONTRACTS (world/homebrew_zones.py)
  (200, 60) <-> the Tallows   (62, 44) <-> the Dipping House   (40, 222) <-> what's on the other side
"""
from tools import tallows_kit as D
from tools.tallows_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/tallows/baked_gutter"
NAME, REGION = "The Long Gutter", D.REGION
W, H = 208, 236
TALLOWS, HOUSE, BEYOND = "The Tallows", "The Dipping House", "The White Fold"
DOORS = {(200, 60): (TALLOWS, (192, 60)), (62, 44): (HOUSE, (62, 51)), (40, 222): (BEYOND, (42, 214))}
CAVES = {(200, 60): ("ent_gate_standing_stones", 7, 6), (62, 44): ("ent_town_lastlight_gate", 9, 8), (40, 222): ("ent_sea_sinkhole" if False else "ent_gate_wall_breach", 8, 7)}
START = (192, 60)
SHEET = D.waxland(forest_floor=(D.GR + "kw_wax_cream.png", 0.66, 0.6, (1.0, 0.93, 0.84)), forest_grass=(D.GR + "kw_wax_soot.png", 0.86, 0.6, (1.0, 0.97, 0.92)), fern_floor=(D.GR + "kw_wax_soot.png", 0.8, 0.6, (1.0, 0.97, 0.92)), needle_mulch=(D.GR + "kw_wax_cream.png", 0.58, 0.6, (1.0, 0.92, 0.82)), rocky_ground=(D.GR + "kw_wax_cracked.png", 0.62, 0.6, (1.0, 0.95, 0.88)))
S = Shapes(W, H, 1502)
# the channel, bank to bank: the walkable country is what the wax cut
CHANNEL = S.stroke([(206, 60), (184, 62), (160, 66), (138, 78), (116, 92), (108, 112), (118, 132), (128, 150), (116, 168), (94, 176), (76, 188), (58, 200), (44, 218)], [13, 17, 21, 21, 24, 21, 24, 24, 19, 17, 18, 17, 12], 3.0, seed=1)
SIDES = S.stroke([(118, 86), (96, 74), (78, 62), (60, 54)], [16, 15, 20, 18], 2.6, seed=2) + S.stroke([(128, 148), (150, 142), (172, 140)], [18, 20, 14], 2.4, seed=3) + S.stroke([(94, 178), (100, 200), (122, 210), (146, 204)], [12, 13, 14, 12], 2.4, seed=4) + S.stroke([(160, 62), (164, 40), (150, 26)], [13, 12, 11], 2.2, seed=5) + S.stroke([(172, 140), (178, 162), (170, 182)], [11, 11, 12], 2.2, seed=6) + S.stroke([(108, 112), (84, 118), (62, 118), (44, 128)], [12, 12, 13, 12], 2.4, seed=7)
OPEN = CHANNEL + SIDES
POOLS = S.many([S.ell(146, 206, 8, 5, 0, 1.2, 8), S.ell(46, 128, 7, 5, 0, 1.2, 9)])
ROWS = S.ell(112, 94, 19, 13, -20, 1.6, 10)
YARD = S.poly([(48, 48), (66, 44), (84, 52), (86, 66), (68, 74), (50, 66)], 1.6, 6, seed=11)
COLD = S.ell(152, 142, 15, 10, 0, 1.6, 12)
GATEHOUSE = S.ell(162, 66, 11, 7, 0, 1.2, 13)
RUN = S.stroke([(206, 60), (160, 67), (138, 78), (116, 92), (108, 112), (118, 132), (127, 150), (116, 168), (94, 176), (76, 188), (58, 200), (42, 220)], [3, 4, 4.6, 5, 4.4, 5, 5, 4.4, 4, 4.4, 4, 3], 1.4, seed=14)
SPURS = S.many([S.ell(94, 86, 5, 3, 20, 1.2, 15), S.ell(136, 164, 5, 4, 0, 1.2, 16), S.ell(178, 76, 5, 3, 0, 1.2, 17), S.ell(74, 122, 5, 3, 0, 1.2, 18)])
FIELD = S.rect(-20, -20, W + 20, H + 20, 0.0, 19)
ROADS = {"main": ([(206, 60), (184, 61), (160, 67), (138, 78), (117, 92), (109, 112), (118, 132), (126, 150), (115, 168), (94, 177), (76, 188), (58, 201), (40, 226)], 2.2), "house": ([(117, 90), (96, 75), (78, 63), (62, 50)], 1.8), "cold": ([(126, 148), (150, 143)], 1.3), "south": ([(94, 178), (101, 199), (124, 209)], 1.2), "west": ([(109, 112), (84, 118), (62, 118)], 1.2)}
WOODS = S.many([S.ell(150, 34, 8, 6, 0, 2.0, 30), S.ell(170, 176, 7, 8, 0, 2.0, 31), S.ell(56, 112, 6, 4, 0, 1.6, 32), S.ell(110, 204, 6, 5, 0, 1.6, 33), S.ell(96, 126, 5, 5, 0, 1.6, 34), S.ell(178, 50, 6, 3.4, 0, 1.4, 35), S.ell(140, 122, 6, 4, 0, 1.4, 36), S.ell(84, 200, 5, 4, 0, 1.4, 37)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 200, 60, 9, 8), ("ell", 40, 222, 9, 9)], fords=[], thicket=None, chasm=None, water=POOLS, water_deep=2.2,
                wood=WOODS, clear=YARD.grow(1) + ROWS.grow(1) + COLD + GATEHOUSE.grow(1), rock=(FIELD - OPEN) + SPURS - S.rect(56, 38, 68, 52, 0.3, 20))
CLEARINGS = [(192, 60, 9, 7), (62, 54, 12, 7), (42, 214, 8, 7), (112, 94, 15, 10), (152, 144, 12, 7), (162, 67, 10, 6)]
BLUEBELL_PATCHES = [(128, 178, 5, 3), (74, 176, 5, 3)]
TRODDEN = [(112, 94, 12, 8), (66, 60, 12, 6)]
LIFT, TINT = (1.22, 1.2), (1.05, 0.98, 0.88)
IS_TOWN = False
NPC_POSITIONS = {}
SUBZONES = [("The Counting Gate", 142, 48, 46, 38, None), ("The Unlit Rows", 88, 76, 50, 38, None), ("The Dipping Yard", 40, 34, 52, 46, None), ("The Snuffed Flame", 134, 124, 52, 36, None), ("The Bend", 94, 118, 40, 58, None), ("The Draft", 24, 182, 62, 48, None)]
NO_TREES = [(192, 60, 12, 9), (62, 54, 18, 14), (42, 214, 11, 10), (112, 94, 20, 13), (152, 142, 16, 12), (162, 66, 13, 9)]
CHEST_SPOTS = [(148, 24), (172, 184), (46, 118), (150, 212), (90, 50), (184, 142), (112, 214), (182, 72)]


def dress(L):
    K.put(L, [("kw_tower", 172, 56, 12), ("kw_stub_fence", 152, 60, 3), ("kw_stub_fence", 158, 75, 3), ("kw_candle_cage", 166, 60, 5), ("kw_candle_crates", 176, 66, 3), ("kw_snuffer_stand", 154, 68, 3), ("kw_candle_lamp", 160, 60, 4)], road_ok=True, nudge=5)
    K.put(L, [("kw_stub_fence", 98, 84, 3), ("kw_stub_fence", 126, 102, 3), ("kw_stub_shelf", 104, 100, 4), ("kw_wax_mound", 122, 86, 4), ("kw_wax_boulder", 100, 94, 4)], nudge=5)
    K.put(L, [("kw_workshop", 76, 50, 11), ("kw_tallow_vat", 54, 60, 4), ("kw_tallow_vat", 70, 66, 4), ("kw_candle_rack", 80, 60, 4), ("kw_wax_cart", 52, 66, 4), ("kw_candle_mould", 60, 64, 3), ("kw_candle_crates", 74, 58, 3), ("kw_candle_lamp", 56, 52, 4), ("kw_candle_lamp", 70, 52, 4)], road_ok=True, nudge=5)
    K.put(L, [("kw_great_candle_dead", 152, 141, 18), ("kw_wax_mound", 140, 146, 4), ("kw_wax_boulder", 166, 146, 4), ("kw_wax_stumps", 144, 134, 3)], nudge=4)
    K.put(L, [("kw_draft_door", 54, 198, 7), ("kw_wax_boulder", 66, 190, 4), ("kw_wax_mound", 34, 206, 4), ("kw_wax_stumps", 58, 212, 3), ("kw_wax_arch", 124, 200, 7), ("kw_wax_falls", 44, 118, 8), ("kw_wax_falls", 146, 196, 8), ("kw_wax_arch", 164, 34, 7), ("kw_wick_reeds", 138, 208, 3)], nudge=6)


dress_module(globals(), SPEC, rock_h=4.4, dark=0.0,
             ground=[("run", (D.GR + "kw_wax_cream.png", 0.8, 0.75, (1.0, 0.96, 0.9)), RUN, 2.4, 2.2, True), ("yard", D.BRICK, YARD, 4.0, 1.8, True), ("rows", D.ASH, ROWS, 2.6, 2.6, True), ("cold", D.ASH, COLD, 2.6, 2.4, True), ("gate", D.PLANKS, GATEHOUSE, 3.0, 1.4, True)],
             glows=[(S.many([S.ell(x, y, 1, 1) for x, y in ((166, 60), (160, 58), (54, 58), (70, 64), (56, 50), (70, 50), (172, 54))]), (255, 176, 96), 8.0, 0.34), (S.many([S.ell(x, y, 1, 1) for x, y in ((44, 208), (52, 200))]), (150, 190, 230), 9.0, 0.24)])
K.install(globals(), SPEC, "It's a river, only there's no water in it. The banks are as smooth as the inside of a jug. Your candle won't stand up straight here. It keeps on leaning over toward the way you came, as if somebody's behind you, breathing in.", 15021, D.DEAD, D.CLUTTER, spacing=5.8, grove_keep=0.7)
