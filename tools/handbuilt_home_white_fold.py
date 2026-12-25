"""
Hand-built The White Fold (220x204), level 40-42 (docs/hush_brief.md, 25 Dec 2026).

THE PLACE. Sheep country, in the pitch dark, and it's all white. A river the color of milk comes down the middle of it in two big bends. Dry stone walls divide the hill pastures in the west, and a wood of
hanging threads lies along the east side. There's one long rope that goes from the crack where you come in, by way of the town, to the last post in the west, with a bell on every post.

    The Draft Side ..... Ailsa's hill, where you come in (188,36)        Coldbyre ........... the town (124,116)
    The Combings ....... the thread wood (180,104)                       The Nine Folds ..... walled pasture on the hill (52,62)
    The Milk ........... the river's lower bend (84,150)                 The Last Post ...... the end of the rope (28,144)
    Moonmilk Bank ...... the cave (180,160)

HARD CONTRACTS (world/homebrew_zones.py)
  (206, 24) <-> the Long Gutter   (8, 152) <-> the Far Bells   (182, 158) <-> the Moonmilk
"""
from tools import hush_kit as D
from tools.hush_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/tallows/baked_white_fold"
NAME, REGION = "The White Fold", D.REGION
W, H = 220, 204
GUTTER, BELLS, MILK = "The Long Gutter", "The Far Bells", "The Moonmilk"
DOORS = {(206, 24): (GUTTER, (198, 30)), (8, 152): (BELLS, (16, 152)), (182, 158): (MILK, (182, 165))}
CAVES = {(206, 24): ("ent_gate_wall_breach", 8, 7), (8, 152): ("ent_gate_standing_stones", 7, 6), (182, 158): ("ent_salt_sinkhole", 8, 7)}
START = (198, 30)
SHEET = D.pale()
S = Shapes(W, H, 1601)
RIVER = S.stroke([(74, -10), (78, 14), (92, 32), (104, 50), (100, 70), (84, 84), (76, 100), (82, 118), (92, 134), (92, 150), (78, 164), (66, 180), (64, 214)], [4.0, 3.8, 4.0, 4.6, 4.4, 4.0, 4.2, 4.6, 5.0, 5.2, 4.4, 4.2, 4.6], 1.2, seed=1)
TARN = S.ell(168, 178, 9, 5, 10, 1.2, 2)
BRIDGES = S.rect(94, 58, 114, 66, 0.2, 3) + S.rect(80, 138, 104, 146, 0.2, 4)
WET = (RIVER + TARN) - BRIDGES
TOWNSITE = S.poly([(106, 102), (124, 96), (146, 102), (152, 118), (144, 132), (122, 136), (108, 128), (102, 114)], 1.6, 6, seed=5)
SQUARE = S.ell(125, 118, 9, 6, 0, 1.0, 6)
HILL = S.ell(188, 38, 13, 9, 0, 1.6, 7)
RIM = S.poly([(-20, -20), (240, -20), (240, 14), (214, 14), (202, 12), (186, 14), (168, 8), (150, 14), (132, 8), (114, 16), (100, 12), (88, 6), (72, 6), (60, 14), (40, 16), (24, 28), (16, 46), (18, 70), (12, 90), (16, 110), (12, 134), (-20, 138)], 3.0, 5, seed=8)
RIM = RIM + S.poly([(-20, 166), (14, 168), (26, 180), (44, 186), (60, 192), (74, 190), (92, 192), (112, 186), (134, 192), (154, 188), (178, 194), (200, 184), (206, 166), (204, 146), (210, 126), (204, 104), (210, 84), (206, 62), (212, 44), (216, 36), (240, 36), (240, 224), (-20, 224)], 3.0, 5, seed=9)
RIDGE = S.stroke([(150, 20), (148, 36), (154, 52), (150, 66)], [5, 5.4, 5, 3], 1.4, seed=10) + S.stroke([(120, 152), (136, 158), (152, 154), (164, 146)], [4, 5, 5, 3.4], 1.4, seed=11) + S.stroke([(28, 100), (44, 104), (58, 100)], [4, 4.6, 3.4], 1.3, seed=12)
SPURS = S.many([S.ell(126, 40, 8, 5, 10, 1.6, 13), S.ell(114, 176, 7, 4, 0, 1.4, 14), S.ell(40, 126, 6, 4, 0, 1.4, 15), S.ell(170, 84, 6, 4, 0, 1.4, 16), S.ell(66, 34, 5, 4, 0, 1.4, 17)])
CUTS = S.rect(175, 154, 189, 170, 0.3, 18)
ROADS = {"rope": ([(210, 22), (196, 32), (184, 50), (168, 70), (150, 92), (138, 108), (124, 118), (110, 128), (92, 142), (70, 146), (50, 142), (30, 146), (4, 152)], 2.0), "folds": ([(124, 112), (118, 84), (104, 62), (82, 58), (54, 62)], 1.6), "comb": ([(148, 118), (166, 108), (184, 104)], 1.3), "bank": ([(142, 130), (158, 138), (172, 152), (182, 164)], 1.5)}
WOODS = S.many([S.ell(180, 98, 12, 9, 0, 2.2, 30), S.ell(190, 118, 8, 9, 0, 2.2, 31), S.ell(168, 116, 6, 5, 0, 1.8, 32), S.ell(132, 74, 8, 6, 0, 2.0, 33), S.ell(48, 168, 8, 5, 0, 1.8, 34), S.ell(34, 40, 6, 6, 0, 1.8, 35), S.ell(128, 172, 8, 4, 0, 1.8, 36), S.ell(192, 66, 6, 7, 0, 1.8, 37), S.ell(28, 118, 6, 5, 0, 1.6, 38), S.ell(170, 28, 6, 5, 0, 1.6, 39)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 206, 24, 9, 8), ("ell", 8, 152, 9, 8)], fords=[], thicket=None, chasm=None, water=WET, water_deep=2.4,
                wood=WOODS, clear=TOWNSITE.grow(2) + HILL.grow(1) + BRIDGES.grow(2), rock=(RIM + RIDGE + SPURS) - CUTS)
CLEARINGS = [(198, 30, 9, 7), (16, 152, 9, 7), (182, 166, 7, 5), (125, 118, 19, 13), (188, 38, 10, 7), (52, 62, 20, 12)]
BLUEBELL_PATCHES = [(166, 60, 7, 4), (110, 148, 6, 4), (54, 82, 8, 4), (146, 172, 7, 4), (40, 150, 6, 3)]
TRODDEN = [(125, 118, 14, 8), (188, 38, 8, 5)]
LIFT, TINT = (0.42, 1.75), (1.0, 1.0, 1.0)
IS_TOWN = False
NPC_POSITIONS = {"hsh_innkeeper": (118, 112), "hsh_shop": (133, 114), "hsh_smith": (142, 119), "hsh_hide": (113, 121), "hsh_cook": (138, 126), "hsh_herbs": (128, 128), "hsh_elder": (124, 111), "hsh_ringer": (129, 109), "hsh_rory": (124, 121), "hsh_tuner": (131, 120), "hsh_painter": (141, 109), "hsh_counter": (109, 114)}
SUBZONES = [("Coldbyre", 98, 92, 58, 46, None), ("The Draft Side", 168, 14, 44, 40, None), ("The Combings", 158, 82, 48, 46, None), ("The Nine Folds", 22, 40, 54, 48, None), ("The Milk", 60, 116, 44, 66, None), ("The Last Post", 6, 126, 44, 40, None), ("Moonmilk Bank", 148, 142, 52, 44, None)]
NO_TREES = [(198, 28, 12, 10), (16, 152, 12, 10), (182, 164, 10, 9), (126, 116, 28, 21), (188, 38, 15, 11), (50, 62, 24, 17), (104, 62, 13, 6), (92, 142, 14, 6)]
CHEST_SPOTS = [(136, 24), (30, 82), (70, 174), (196, 134), (150, 178), (110, 40), (62, 116), (200, 86)]


def dress(L):
    # ---- Coldbyre: a bell over every door
    K.put(L, [("kw_farmhouse", 117, 107, 11), ("kw_bell_tower", 130, 105, 14), ("kw_weaver", 109, 118, 10), ("kw_dairy", 141, 122, 10), ("kw_farmhouse", 121, 133, 10), ("kw_dairy", 134, 134, 9), ("kw_weaver", 147, 108, 10)], road_ok=True, nudge=4)
    K.put(L, [("kw_bell_post", 122, 115, 5), ("kw_loom", 113, 124, 4), ("kw_wool_heap", 105, 122, 3), ("kw_cheese_shelf", 136, 129, 3), ("kw_trough", 106, 111, 3), ("kw_great_bell", 145, 117, 5), ("kw_stone_rail", 120, 126, 3), ("kw_knot_rope", 130, 116, 3), ("kw_wind_harp", 134, 121, 4)], road_ok=True, nudge=5)
    # ---- the rope: a bell on every post
    K.put(L, [("kw_bell_post", 182, 47, 5), ("kw_knot_rope", 176, 58, 3), ("kw_bell_post", 164, 69, 5), ("kw_knot_rope", 157, 81, 3), ("kw_bell_post", 144, 94, 5), ("kw_bell_post", 88, 137, 5), ("kw_knot_rope", 64, 142, 3), ("kw_bell_post", 28, 141, 5), ("kw_bell_post", 58, 70, 5)], road_ok=True, nudge=4)
    # ---- Ailsa's hill, and the Nine Folds
    K.put(L, [("kw_fold_gate", 190, 34, 4), ("kw_white_wall", 182, 34, 3), ("kw_white_wall", 198, 40, 3), ("kw_trough", 194, 42, 3), ("kw_touch_stone", 200, 24, 5)], road_ok=True, nudge=5)
    K.put(L, [("kw_white_wall", 34, 56, 3), ("kw_white_wall", 44, 50, 3), ("kw_fold_gate", 54, 50, 4), ("kw_white_wall", 64, 52, 3), ("kw_white_wall", 38, 70, 3), ("kw_white_wall", 48, 74, 3), ("kw_fold_gate", 66, 66, 4), ("kw_white_wall", 28, 64, 3), ("kw_trough", 46, 62, 3), ("kw_wool_heap", 60, 60, 3), ("kw_white_wall", 56, 82, 3), ("kw_white_wall", 70, 78, 3)], nudge=5)
    # ---- the Milk, the Combings, the bank
    K.put(L, [("kw_moss_ledge", 104, 40, 5), ("kw_milk_pool", 70, 130, 4), ("kw_white_boulder", 98, 160, 4), ("kw_white_boulder", 70, 92, 4), ("kw_white_mushring", 60, 158, 3), ("kw_touch_stone", 180, 102, 5), ("kw_white_mushring", 172, 94, 3), ("kw_glow_stalks", 194, 110, 4), ("kw_finger_door", 182, 170, 5), ("kw_white_stalagmite", 170, 156, 6), ("kw_white_stalagmite", 194, 160, 7), ("kw_milk_pool", 160, 166, 4), ("kw_glow_stalks", 144, 162, 4), ("kw_touch_stone", 22, 150, 5), ("kw_moss_ledge", 158, 44, 5)], nudge=6)


dress_module(globals(), SPEC, rock_h=3.4, dark=0.0,
             ground=[("town", D.FLAGS, TOWNSITE, 4.0, 1.8, True), ("square", D.TILES, SQUARE, 3.0, 1.0, True), ("hill", D.CHALK, HILL, 3.6, 2.4, True), ("bridge", D.FLAGS, BRIDGES, 8.0, 0.4, True)],
             glows=[(S.many([S.ell(x, y, 1, 1) for x, y in ((194, 110), (144, 162), (180, 100), (168, 178), (92, 34), (78, 100), (90, 150))]), (150, 196, 255), 9.0, 0.26)])
K.install(globals(), SPEC, "It's pitch dark, and it's quiet, and there's grass. You can feel it on your shins. You hold your light up, and it's white. All of it's white, the grass, and the stones, and the trees, and there's a sheep looking straight at you, and it hasn't noticed. A long way off, somebody rings a bell, and somebody else rings one back.", 16011, D.TREES, D.CLUTTER, spacing=5.4, grove_keep=0.8)
