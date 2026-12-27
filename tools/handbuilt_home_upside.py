"""
Hand-built: the Upside-Down Forest (228x208), level 31-34, prestige 1 (docs/upside_down_brief.md, 26 Dec 2026).

THE PLACE. The trees go down. You're walking about among their roots, on bark and leaf mould, and there are four great round wells with treetops at the bottom of them. Big roots lie across the wells, and those are the bridges.

    Taproot ............ the town, in hollow trunks, in the south (112,168)      The Old Well ....... the middle, pink a long way down (112,98)
    The Green Well ..... west (44,102)                                          The Gold Well ...... north-east (180,46)
    The Red Well ....... east (184,112)                                         The Hanging Water .. pools in the air, north-west (38,36)
    The Nettery ........ north, where they catch the clouds (110,30)             The Slip ........... south-west, a well with nothing in it (42,166)
    The Low Wood ....... south-east, small trees the ordinary way up (182,172)

HARD CONTRACTS (world/homebrew_zones.py)
  (112, 203) <-> Eastern Hillsbrad   (112, 94) <-> the Crown   (212, 78) <-> the Larder   (14, 62) <-> Under the Pond
"""
from tools import upside_kit as D
from tools.upside_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/upside/baked"
NAME, REGION = "The Upside-Down Forest", D.REGION
W, H = 228, 208
CROWN, LARDER, POND = "The Crown", "The Larder", "Under the Pond"
HOST = ("Eastern Hillsbrad", (0, 0))
DOORS = {(112, 203): ("Eastern Hillsbrad", (112, 195)), (112, 94): (CROWN, (112, 101)), (212, 78): (LARDER, (205, 80)), (14, 62): (POND, (21, 64))}
CAVES = {(112, 203): ("ent_ud_arch", 10, 9), (112, 94): ("ent_ud_well", 9, 9), (212, 78): ("ent_ud_larder", 7, 7), (14, 62): ("ent_ud_pond", 8, 7)}
START = (112, 195)
SHEET = D.wood()
S = Shapes(W, H, 1801)
OLD, GREEN, GOLD, RED, SLIP = S.ell(112, 98, 27, 19, 0, 1.8, 2), S.ell(44, 102, 23, 17, 8, 2.0, 3), S.ell(180, 46, 22, 16, -8, 2.0, 4), S.ell(184, 112, 20, 16, 6, 2.0, 5), S.ell(40, 166, 20, 14, 0, 2.0, 6)
WELLS = OLD + GREEN + GOLD + RED + SLIP
#: roots big enough to walk along, over the wells, and the stump in the middle of the old one
WAYS = S.many([S.stroke(p, w, 0.5, seed=20 + i) for i, (p, w) in enumerate((
    ([(112, 122), (110, 110), (113, 100)], [4.2, 3.4, 4.4]), ([(84, 90), (96, 93), (110, 96)], [4.0, 3.0, 4.0]), ([(140, 104), (128, 98), (114, 97)], [4.0, 3.0, 4.0]), ([(20, 92), (34, 99), (50, 104), (68, 110)], [4.2, 3.2, 3.2, 4.4]), ([(46, 84), (44, 100)], [3.8, 3.0]),
    ([(158, 54), (172, 48), (188, 44), (204, 36)], [4.2, 3.2, 3.2, 4.2]), ([(162, 118), (176, 112), (192, 112), (206, 104)], [4.2, 3.2, 3.2, 4.2]), ([(186, 128), (184, 112)], [3.8, 3.0]), ([(20, 172), (32, 168), (42, 166)], [4.0, 2.8, 1.6]))) ] + [S.ell(112, 97, 9, 6, 0, 1.0, 40)])
TOWN = S.ell(112, 168, 25, 15, 0, 1.6, 41)
SQUARE = S.ell(112, 168, 12, 7, 0, 1.0, 42)
WATERS = S.ell(38, 36, 26, 19, 0, 2.2, 43)
NETTERY = S.ell(110, 30, 26, 14, 0, 2.0, 44)
LOW = S.ell(182, 172, 28, 20, 0, 2.4, 45)
#: roots lying about on the ground: long ones, going nowhere in particular
SPRAWL = S.many([S.stroke(p, w, 0.6, seed=60 + i) for i, (p, w) in enumerate((
    ([(70, 14), (76, 32), (70, 52), (78, 70)], [1.2, 2.6, 2.2, 0.8]), ([(150, 20), (142, 40), (148, 62), (142, 80)], [1.0, 2.4, 2.4, 0.8]), ([(74, 120), (82, 136), (76, 152), (82, 174)], [0.8, 2.6, 2.4, 1.0]), ([(148, 126), (142, 142), (150, 160), (146, 182)], [0.8, 2.4, 2.6, 1.0]),
    ([(12, 128), (30, 136), (52, 134), (66, 142)], [1.0, 2.4, 2.4, 0.8]), ([(162, 80), (180, 76), (198, 84)], [0.8, 2.4, 1.0]), ([(18, 74), (34, 70), (56, 74)], [0.8, 2.2, 0.8]), ([(66, 190), (84, 186), (98, 192)], [0.8, 2.2, 0.8]), ([(130, 190), (150, 194), (170, 200)], [0.8, 2.2, 0.8])))])
ROADS = {"in": ([(112, 207), (112, 180)], 2.6), "north": ([(112, 156), (112, 122)], 2.4), "west": ([(90, 166), (72, 160), (60, 150)], 2.2), "up": ([(66, 146), (70, 126), (72, 112)], 2.0), "over": ([(18, 90), (16, 74), (22, 58), (32, 46)], 2.0), "round": ([(82, 88), (84, 66), (98, 46), (108, 38)], 2.2),
         "gold": ([(130, 32), (146, 42), (158, 54)], 2.0), "larder": ([(204, 38), (212, 54), (206, 76)], 1.8), "red": ([(140, 106), (152, 112), (162, 118)], 2.2), "low": ([(186, 130), (184, 146), (180, 162)], 2.0), "back": ([(160, 172), (136, 170)], 2.2), "slip": ([(68, 158), (62, 170), (24, 184), (18, 174)], 1.7), "waters": ([(62, 34), (84, 32)], 1.8)}
WOODS = S.many([S.ell(78, 48, 6, 8, 0, 1.8, 80), S.ell(144, 66, 8, 7, 0, 1.8, 81), S.ell(76, 74, 6, 6, 0, 1.6, 82), S.ell(152, 92, 6, 8, 0, 1.6, 83), S.ell(92, 136, 10, 8, 0, 1.8, 84), S.ell(134, 138, 10, 8, 0, 1.8, 85), S.ell(20, 144, 8, 8, 0, 1.8, 86), S.ell(214, 128, 6, 10, 0, 1.8, 87), S.ell(60, 62, 8, 6, 0, 1.6, 88),
                S.ell(74, 182, 9, 6, 0, 1.6, 89), S.ell(212, 20, 8, 8, 0, 1.6, 90), S.ell(150, 14, 9, 5, 0, 1.6, 91), S.ell(212, 100, 6, 7, 0, 1.6, 92), S.ell(148, 184, 7, 7, 0, 1.6, 93)])
RIM = (S.poly([(-20, -20), (248, -20), (248, 8), (210, 6), (170, 9), (130, 5), (90, 8), (50, 5), (16, 9), (-20, 12)], 3.0, 5, seed=94) + S.poly([(-20, 0), (8, 14), (5, 50), (9, 90), (5, 130), (9, 170), (4, 230), (-20, 230)], 3.0, 5, seed=95) + S.poly([(248, 0), (221, 14), (224, 60), (219, 100), (224, 150), (219, 190), (226, 230), (248, 230)], 3.0, 5, seed=96)
       + S.poly([(-20, 230), (-20, 200), (40, 198), (80, 202), (101, 198), (103, 230)], 2.6, 5, seed=97) + S.poly([(121, 230), (123, 198), (150, 203), (200, 199), (248, 202), (248, 230)], 2.6, 5, seed=98))
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 112, 200, 9, 9), ("ell", 212, 80, 7, 6), ("ell", 16, 64, 7, 6)], fords=[], thicket=None, chasm=WELLS, bridges=WAYS, water=None,
                wood=WOODS, clear=TOWN.grow(1) + WELLS.grow(2) + WATERS + NETTERY + LOW, rock=RIM)
CLEARINGS = [(112, 195, 8, 7), (205, 80, 6, 5), (21, 64, 6, 5), (112, 168, 23, 13), (110, 30, 22, 11), (38, 36, 20, 14)]
BLUEBELL_PATCHES = [(90, 118, 7, 5), (136, 118, 7, 5), (66, 88, 5, 5), (160, 66, 6, 4)]
TRODDEN = []
LIFT, TINT = (1.12, 1.12), (1.02, 1.0, 0.97)
NPC_POSITIONS = {"upd_innkeeper": (100, 166), "upd_shop": (124, 164), "upd_smith": (130, 172), "upd_mayor": (112, 160), "upd_gardener": (92, 174), "upd_troll": (104, 178), "upd_orc": (134, 164), "upd_undead": (120, 180), "upd_tauren": (88, 164), "upd_postie": (112, 174), "upd_nurse": (128, 180)}
SUBZONES = [("Taproot", 84, 152, 58, 44, None), ("The Old Well", 82, 76, 62, 46, None), ("The Green Well", 16, 82, 58, 42, None), ("The Gold Well", 154, 26, 56, 42, None), ("The Red Well", 160, 92, 52, 40, None), ("The Hanging Water", 8, 14, 62, 46, None), ("The Nettery", 80, 12, 62, 38, None), ("The Slip", 14, 148, 54, 40, None), ("The Low Wood", 152, 146, 64, 50, None)]
NO_TREES = [(112, 168, 28, 17), (112, 98, 31, 23), (44, 102, 27, 21), (180, 46, 26, 20), (184, 112, 24, 20), (40, 166, 24, 18), (38, 36, 28, 21), (110, 30, 28, 16), (182, 172, 30, 22), (112, 198, 9, 12), (205, 80, 8, 7), (21, 64, 8, 7)]
CHEST_SPOTS = [(16, 24), (64, 16), (214, 22), (214, 140), (16, 190), (72, 96), (150, 74), (96, 190)]
NPCS = {"green": (72, 104), "waters": (56, 42), "low": (164, 164), "slip": (62, 158), "gold": (156, 60)}
SPOTS = {"slip_edge": [60, 166], "root_a": [66, 114], "root_b": [160, 122], "root_c": [156, 48], "net_pole": [110, 34], "old_edge": [112, 124], "pool_mid": [38, 38], "low_mid": [182, 172], "square": [112, 172], "house_a": [96, 162], "house_b": [132, 168], "gold_way": [206, 38], "winch": [118, 36]}


def dress(L):
    # ---- Taproot: people live in the trunks
    K.put(L, [("fe_giant_tree_hollow", 98, 158, 13), ("cs_hollow_trunk", 128, 158, 11), ("st_redwood_hollow", 88, 170, 12), ("cs_pod_house", 138, 170, 7), ("cs_pod_house", 106, 184, 6), ("wt_treehouse_small", 134, 182, 8), ("cs_lift_tower", 118, 158, 8), ("cs_hanging_garden", 108, 162, 5), ("cs_leaf_chimes", 122, 172, 4), ("cs_rope_ladder", 94, 178, 6),
              ("cs_fruit_stall", 126, 168, 5), ("cs_mismatched_chairs", 102, 172, 4), ("cs_herb_drying_rack", 96, 182, 5), ("cs_branch_lantern", 106, 192, 5), ("cs_branch_lantern", 118, 192, 5), ("ud_pool_small", 114, 166, 4), ("wt_seed_pod", 84, 178, 4), ("cs_cider_barrel", 132, 176, 3)], road_ok=True, nudge=5)
    # ---- the Hanging Water
    K.put(L, [("ud_pool", 26, 28, 5), ("ud_pool", 46, 34, 6), ("ud_pool", 30, 44, 5), ("ud_pool_small", 38, 24, 4), ("ud_pool_small", 52, 26, 4), ("ud_pool_small", 20, 38, 4), ("ud_pool_small", 44, 48, 4), ("ud_pool_gold", 60, 40, 5), ("cs_root_arch", 36, 18, 8), ("wt_root_arch", 16, 48, 7), ("wt_moss_curtain", 54, 18, 6)], nudge=5)
    # ---- the Nettery: poles, winches, barrels, and a cloud or two on a rope
    K.put(L, [("cs_lift_tower", 98, 24, 9), ("cs_lift_tower", 122, 24, 9), ("cs_lift_pulley", 110, 22, 6), ("pw_drying_net", 104, 32, 6), ("pw_drying_net", 118, 32, 6), ("cs_cider_barrel", 92, 34, 3), ("cs_cider_barrel", 94, 38, 3), ("cs_sap_barrel_cart", 128, 34, 5), ("cs_patched_shelter", 88, 26, 6), ("cs_bandit_tarp_tent", 132, 26, 6), ("cs_camp_kettle", 110, 38, 3), ("ud_pool_small", 100, 38, 4)], nudge=5)
    # ---- the Low Wood: the ordinary way up, and not proud of it
    K.put(L, [("mg_sapling", 170, 162, 5), ("mg_sapling", 178, 158, 6), ("mg_silver_birch", 190, 160, 7), ("mg_sapling", 200, 166, 5), ("mg_blossom_tree", 176, 172, 6), ("mg_silver_birch", 164, 176, 7), ("mg_sapling", 188, 178, 5), ("mg_blossom_tree", 198, 180, 6), ("mg_sapling", 172, 186, 6), ("mg_silver_birch", 184, 188, 7), ("mg_sapling", 204, 174, 5), ("fe_dream_sapling", 182, 168, 5),
              ("cs_measuring_post", 168, 168, 4), ("cs_field_wellstone", 192, 170, 4), ("ud_tree_green", 158, 156, 12), ("ud_tree_gold", 208, 158, 12), ("ud_tree_red", 210, 188, 12), ("ud_tree_old", 158, 190, 11)], nudge=5)
    # ---- the wells, and what stands round them
    K.put(L, [("ud_tree_blossom", 84, 104, 13), ("ud_tree_blossom", 142, 92, 13), ("ud_tree_blossom", 100, 76, 12), ("ud_tree_blossom", 126, 76, 12), ("ud_tree_blossom", 92, 118, 12), ("ud_tree_blossom", 134, 118, 12), ("cs_root_heart", 118, 76, 6),
              ("ud_tree_green", 24, 84, 13), ("ud_tree_green", 64, 88, 12), ("ud_tree_green", 30, 122, 12), ("ud_tree_green", 60, 122, 12), ("fe_vine_giant", 14, 104, 11), ("ud_tree_gold", 164, 30, 13), ("ud_tree_gold", 196, 28, 12), ("ud_tree_gold", 164, 64, 12), ("ud_tree_gold", 198, 60, 12),
              ("ud_tree_red", 168, 98, 12), ("ud_tree_red", 200, 96, 12), ("ud_tree_red", 170, 128, 12), ("ud_tree_red", 204, 124, 12), ("st_sequoia_rootplate", 62, 176, 8), ("cs_root_wall", 22, 154, 7), ("wt_root_knuckle", 58, 154, 6), ("cs_signpost", 66, 162, 4), ("cs_rope_rail_lantern", 58, 184, 4)], nudge=5)
    # ---- in between
    K.put(L, [("cs_root_arch", 112, 142, 9), ("wt_root_arch", 72, 134, 8), ("wt_root_arch", 154, 130, 8), ("cs_root_bridge", 78, 62, 8), ("cs_root_bridge", 146, 54, 8), ("wt_root_knuckle", 146, 110, 6), ("cs_root_knot", 78, 104, 5), ("wt_shelf_fungus", 88, 142, 4), ("ud_pool", 94, 60, 5), ("ud_pool_small", 132, 58, 4), ("ud_pool_small", 206, 146, 4), ("cs_root_cocoon", 126, 130, 6),
              ("wt_side_branch", 74, 78, 5), ("cs_bird_nest", 164, 80, 4), ("wt_seed_pod", 26, 134, 4), ("cs_signpost", 108, 150, 4), ("cs_root_heart", 214, 116, 6)], nudge=5)


dress_module(globals(), SPEC, rock_h=4.4, chasm_d=9.0, dark=0.55, deep_col=(20, 14, 10),
             ground=[("sprawl", D.DAPPLED, SPRAWL, 3.6, 1.0, False), ("ways", D.DAPPLED, WAYS, 9.0, 0.7, True), ("lips", D.MOSSY, WELLS.grow(4), 2.0, 2.4, False), ("waters", D.MOSS, WATERS, 2.8, 3.0, False), ("nettery", D.BARK, NETTERY, 2.6, 2.6, False), ("low", D.SOFT, LOW, 3.0, 3.0, False), ("town", D.BARK, TOWN, 3.0, 2.2, True), ("square", D.DAPPLED, SQUARE, 5.0, 1.4, True)],
             floor=[("green_tops", D.GREEN, GREEN.grow(-1.4) - WAYS.grow(0.8)), ("gold_tops", D.GOLD, GOLD.grow(-1.4) - WAYS.grow(0.8)), ("red_tops", D.RED, RED.grow(-1.4) - WAYS.grow(0.8)), ("pink_tops", D.PINK, OLD.grow(-1.6) - WAYS.grow(0.8))],
             glows=[(GREEN.grow(-3), (150, 255, 130), 6.0, 0.16), (GOLD.grow(-3), (255, 220, 110), 6.0, 0.20), (RED.grow(-3), (255, 130, 90), 6.0, 0.16), (OLD.grow(-3), (255, 170, 220), 7.0, 0.22), (SQUARE, (255, 214, 150), 6.0, 0.14)])
K.install(globals(), SPEC, "You look for the leaves, and there aren't any. The trees are all bare, and they're enormous, and they're reaching up with every finger they've got and holding on to the clouds. Then you come to the edge of a hole, and you look down, and there's the top of a wood, a long way below your boots, and there are birds in it.", 18011, D.TREES, D.CLUTTER, spacing=6.4, grove_keep=0.7)
