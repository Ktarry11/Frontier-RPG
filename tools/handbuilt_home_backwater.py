"""
Hand-built The Backwater (232x216), level 18-21, in the hills behind Silverpine and Hillsbrad (docs/backwater_brief.md, 24 Dec 2026).

THE DRAWING. It's a green valley with a river tied in a knot. It comes in at the bottom off the sea, and it goes all the way round the town, and all the way round the orchards on the other
side, and out at the top. That's the wrong way. It used to go down. A year ago last Tuesday it turned round, and it's been running up the hill ever since.

    Low Harbor ........... the south (128,196): a harbor with no water in it, and the ships sat down in the mud where they were
    Millward ............. inside the first bend (62,142): the town, with a mill that goes backwards
    The Wrong Bank ....... the north-west (40,72): off the road from Silverpine, and nobody who lives here is where they used to be
    Cider Neck ........... inside the second bend (176,98): the orchards
    The Salt Meadow ...... the east (204,176): the sea got in here, and nothing likes it
    The Up-Falls ......... the north (116,24): where it goes up

HARD CONTRACTS (world/homebrew_zones.py)
  (4, 78) <-> Silverpine South   (158, 10) <-> The Headwaters   (34, 194) <-> The Old Mouth
"""
from tools import backwater_kit as D
from tools.backwater_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/backwater/baked_valley"
NAME, REGION = "The Backwater", D.REGION
W, H = 232, 216
UP, MOUTH = "The Headwaters", "The Old Mouth"
DOORS = {(4, 78): ("Silverpine South", (11, 79)), (158, 10): (UP, (158, 17)), (34, 194): (MOUTH, (34, 201))}
CAVES = {(4, 78): ("ent_gate_tollgate", 8, 8), (158, 10): ("ent_gate_pass_cairns", 8, 8), (34, 194): ("ent_sea_cave", 10, 9)}
START = (11, 79)
SHEET = D.valley()
S = Shapes(W, H, 811)
RIVER = [(120, 224), (124, 204), (120, 184), (98, 164), (70, 178), (38, 174), (18, 146), (32, 116), (66, 106), (98, 122), (118, 134), (138, 124), (168, 138), (200, 130), (216, 98), (200, 68), (168, 60), (136, 78), (118, 66), (112, 42), (116, 14), (118, -8)]
WATER_LINE = S.stroke(RIVER, 7.6, 1.3, seed=1)
FALLS = S.ell(115, 26, 13, 9, 0, 1.6, 2)
#: where people have got planks across it
CROSSINGS = {"wrongway": [(44, 98), (50, 122)], "neck": [(100, 176), (88, 158)], "orchard": [(150, 118), (158, 142)], "top": [(150, 80), (158, 54)], "falls": [(100, 52), (128, 50)], "harbour": [(106, 190), (138, 190)]}
BOARDS = S.many([S.stroke(p, 2.5, 0.15, smooth=False, seed=20 + i) for i, p in enumerate(CROSSINGS.values())])
#: the harbor's empty: mud, and the sea standing off a good way out
SEA = S.rect(-20, 209, W + 20, H + 30, 2.0, 5)
MUD = S.ell(128, 200, 52, 12, 0, 2.6, 6) + S.rect(0, 203, 232, 212, 2.0, 7)
WET = (WATER_LINE + FALLS + SEA) - BOARDS
SALT = S.many([S.ell(204, 178, 20, 13, 0, 3.0, 8), S.ell(176, 188, 13, 8, 0, 2.4, 9)])
YARD = S.ell(62, 142, 15, 9, 0, 1.2, 10)
CRAG = S.many([S.stroke([(-6, 58), (16, 44), (34, 30), (70, 20), (98, 12)], 8, 2.6, seed=11), S.stroke([(132, 12), (140, 6)], 7, 1.6, seed=12), S.stroke([(176, 6), (202, 26), (228, 44), (238, 80)], 9, 2.8, seed=13), S.stroke([(236, 120), (228, 150), (238, 180)], 7, 2.4, seed=14),
               S.ell(72, 66, 9, 5, 15, 1.8, 15), S.ell(168, 164, 9, 5, -10, 1.8, 16), S.ell(2, 116, 9, 16, 0, 2.2, 17), S.stroke([(4, 184), (22, 187), (34, 185), (48, 189)], 5, 1.6, seed=18)])
CRAG = CRAG + S.poly([(-10, 56), (18, 40), (40, 26), (74, 16), (98, 8), (98, -10), (-10, -10)], 2.0, seed=24) + S.poly([(178, -10), (204, 22), (230, 42), (244, 76), (244, -10)], 2.0, seed=25) - S.many([S.rect(-2, 72, 18, 86, 0.6, 19), S.ell(158, 16, 11, 12, 0, 0.8, 21), S.rect(28, 188, 40, 206, 0.4, 22)])
ORCHARD = S.many([S.ell(178, 98, 21, 15, 0, 2.0, 23)])
ROADS = {"silverpine": ([(-2, 79), (22, 80), (38, 90), (46, 100)], 2.6), "town": ([(50, 122), (56, 134), (66, 143), (84, 152), (90, 160)], 2.4), "south": ([(100, 176), (104, 188), (138, 192), (164, 180), (160, 146)], 2.4),
         "orchard": ([(150, 118), (160, 104), (176, 98), (162, 88), (150, 80)], 2.2), "north": ([(158, 54), (150, 40), (156, 28), (158, 14)], 2.4), "bank": ([(38, 84), (66, 82), (92, 72), (98, 56)], 2.0), "bank2": ([(122, 52), (142, 48), (152, 44)], 2.0), "mouth": ([(106, 192), (84, 200), (56, 200), (34, 202)], 2.0)}
WOODS = S.many([S.ell(24, 62, 12, 6, 0, 2.4, 30), S.ell(84, 92, 13, 6, 0, 2.4, 31), S.ell(52, 44, 15, 8, 0, 2.6, 32), S.ell(92, 32, 9, 8, 0, 2.0, 33), S.ell(136, 98, 9, 8, 0, 2.0, 34), S.ell(148, 166, 9, 11, 0, 2.4, 35), S.ell(196, 154, 12, 7, 0, 2.2, 36), S.ell(192, 44, 10, 8, 0, 2.2, 37), S.ell(80, 190, 11, 4, 0, 1.6, 38), S.ell(34, 158, 7, 7, 0, 1.6, 39), S.ell(136, 150, 7, 8, 0, 1.8, 40)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 3, "west": 3, "east": 4}, gaps=[("ell", 4, 78, 9, 8), ("ell", 116, 2, 8, 8), ("ell", 158, 11, 8, 7), ("ell", 34, 195, 8, 7)], fords=[], thicket=None,
                rock=CRAG, water=WET, water_deep=1.7, wood=WOODS, clear=BOARDS.grow(3) + YARD.grow(4) + MUD.grow(1))
CLEARINGS = [(11, 79, 10, 8), (158, 18, 9, 8), (34, 202, 9, 7), (62, 142, 20, 13), (128, 198, 26, 8), (176, 98, 12, 9)]
BLUEBELL_PATCHES = [(26, 98, 8, 6), (112, 92, 9, 7), (184, 80, 8, 5), (76, 78, 8, 4), (134, 60, 8, 5)]
TRODDEN = [(62, 142, 12, 7), (128, 196, 10, 5)]
LIFT, TINT = (1.08, 1.2), (1.02, 1.0, 0.95)
NPC_POSITIONS = {"bkw_innkeeper": (56, 134), "bkw_shop": (72, 138), "bkw_smith": (50, 144), "bkw_miller": (78, 148), "bkw_ferry": (92, 154), "bkw_mayor": (62, 140), "bkw_cook": (54, 150), "bkw_herbs": (44, 136), "bkw_teacher": (68, 150), "bkw_fisher": (40, 152), "bkw_old": (64, 132),
                 "bkw_road": (22, 84), "bkw_bank": (58, 86), "bkw_harbor": (140, 196), "bkw_cider": (176, 94), "bkw_salt": (188, 172), "bkw_falls": (134, 46)}
SUBZONES = [("Millward", 26, 118, 76, 48, None), ("The Wrong Bank", 8, 60, 92, 42, None), ("The Up-Falls", 84, 14, 62, 50, None), ("Cider Neck", 128, 74, 76, 50, None), ("The Salt Meadow", 156, 144, 72, 52, None), ("Low Harbor", 86, 184, 84, 28, None), ("The Dry Strand", 8, 188, 76, 24, None), ("The Head of the Road", 140, 8, 60, 46, None)]
NO_TREES = [(11, 79, 13, 10), (158, 16, 11, 12), (34, 200, 11, 9), (62, 142, 24, 15), (128, 198, 30, 9)]
CHEST_SPOTS = [(26, 52), (92, 84), (214, 160), (222, 120), (188, 34), (70, 196), (108, 106), (40, 160), (208, 190)]


def dress(L):
    # ---- Millward: a street, and a mill
    K.put(L, [("ek_village_inn", 56, 128, 11), ("pl_windmill_broken", 80, 142, 12), ("ek_granary", 40, 130, 8), ("bd_carpenter_shop", 46, 138, 8), ("bd_grain_store", 74, 132, 8)], road_ok=True, nudge=6)
    K.put(L, [("ek_farm_well", 62, 146, 4), ("goods_table", 70, 142, 3), ("ip_grain_sacks", 74, 150, 3), ("ip_crates", 48, 148, 3), ("pw_drying_net", 38, 148, 4), ("stv_fish_net", 36, 154, 3), ("campfire_ring", 56, 152, 3), ("ip_bench", 52, 154, 3), ("ip_bench", 60, 154, 3), ("ip_cauldron", 56, 148, 3), ("sf_lamp_post", 66, 136, 5), ("sf_lamp_post", 48, 130, 5), ("ip_notice_board", 66, 146, 3), ("ip_barrel_stack", 44, 146, 3)], nudge=5)
    K.put(L, [("stv_rowboat", 86, 162, 4), ("dh_rowboat", 96, 160, 4), ("wt_rowboat", 30, 140, 4)], solid=False, nudge=5)
    # ---- the Wrong Bank: half a village that woke up on the other side of the ferry
    K.put(L, [("bd_boat_shed", 66, 74, 7), ("bd_boat_shed", 34, 70, 7)], road_ok=True, nudge=5)
    K.put(L, [("ek_signpost", 18, 74, 4), ("ek_farm_cart", 28, 90, 4), ("campfire_ring", 54, 90, 3), ("ip_trunk", 60, 92, 3), ("ip_bed_single", 66, 90, 3), ("ip_wardrobe", 72, 84, 4), ("goods_table", 48, 86, 3), ("stv_rowboat", 58, 98, 4)], nudge=5)
    # ---- Low Harbor: they're all still tied up
    K.put(L, [("stv_wreck_hull", 104, 202, 9), ("shipwreck_hull", 154, 202, 9), ("stv_wreck_bow", 176, 203, 7)], nudge=6)
    K.put(L, [("bb_harbourmaster_tower", 146, 192, 11)], road_ok=True, nudge=5)
    K.put(L, [("stv_anchor", 118, 202, 4), ("stv_anchor", 166, 198, 4), ("stv_ships_bell", 134, 199, 4), ("stv_cargo_net", 112, 196, 3), ("stv_dock_winch", 128, 194, 4), ("dw_bone_heap", 96, 204, 3), ("stv_buoy", 88, 203, 3), ("stv_buoy", 188, 204, 3), ("stv_buoy", 66, 205, 3), ("dh_wrecked_skiff", 52, 204, 5), ("stv_boat_wreck", 206, 205, 5)], nudge=5)
    # ---- Cider Neck
    K.put(L, [("bd_cart_shed", 184, 88, 7)], road_ok=True, nudge=5)
    K.put(L, [("sk_fruit_tree", x, y, 6) for x, y in ((160, 94), (168, 86), (170, 106), (180, 110), (188, 100), (196, 94), (194, 108), (190, 84), (160, 112), (204, 100))], nudge=4)
    K.put(L, [("cs_cider_barrel", 178, 92, 3), ("cs_cider_barrel", 182, 95, 3), ("nb_cart", 170, 98, 4), ("ip_barrel_stack", 188, 93, 3), ("cs_wheelbarrow", 174, 104, 3)], nudge=5)
    # ---- the Salt Meadow: what the sea did
    K.put(L, [("dw_dead_tree", 196, 168, 7), ("dw_dead_tree", 214, 176, 8), ("ek_dead_oak", 206, 188, 7), ("dead_tree_bare", 184, 184, 6), ("pl_farmhouse_burned", 206, 166, 8), ("cs_scarecrow", 200, 180, 4) if K.have("cs_scarecrow") else ("ek_farm_well", 200, 180, 4), ("ek_farm_cart", 190, 178, 4)], nudge=5)
    # ---- the Up-Falls: everything that's on its way
    K.put(L, [("stv_barrel_stack", 98, 44, 3), ("stv_buoy", 104, 36, 3), ("stv_boat_wreck", 130, 36, 5), ("stv_cargo_net", 128, 42, 3), ("ip_bench", 138, 44, 3), ("sf_lamp_post", 130, 52, 5), ("fe_moss_curtain_tree", 100, 22, 7)], nudge=5)
    K.put(L, [("ek_signpost", 152, 26, 4), ("asp_aspen_fallen", 176, 48, 4), ("gs_lantern_post", 164, 22, 5)], nudge=5)


dress_module(globals(), SPEC, rock_h=2.8,
             ground=[("mud", (D.FE + "fe_river_mud.png", 1.2, 0.7, (1.04, 1.0, 0.94)), MUD, 6.0, 2.4), ("salt", (D.PL + "pl_grey_shore.png", 1.25, 0.6, (1.04, 1.02, 0.98)), SALT, 6.0, 3.0), ("flags", D.FLAGS, YARD, 7.0, 1.6, True), ("orchard", (D.FE + "fe_dream_flowers.png", 1.0, 0.75, (1.04, 1.0, 0.94)), ORCHARD, 4.0, 3.0), ("boards", D.PLANKS, BOARDS, 11.0, 0.3, True)],
             glows=[(S.many([S.ell(66, 138, 1, 1), S.ell(56, 153, 1, 1), S.ell(54, 91, 1, 1), S.ell(48, 132, 1, 1)]), (255, 196, 110), 6.0, 0.26), (FALLS, (200, 235, 255), 4.0, 0.22)])
K.install(globals(), SPEC, "There's a river, and you stand and look at it for a while, because something isn't right. There's a branch in it. The branch goes by, and it goes round the bend, and it goes up the hill.", 8117, D.TREES, D.CLUTTER, spacing=8.0, grove_keep=0.5)
