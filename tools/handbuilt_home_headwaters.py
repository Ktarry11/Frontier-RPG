"""
Hand-built The Headwaters (224x208), level 20-24, up the hill from the Backwater (docs/backwater_brief.md, 24 Dec 2026).

THE DRAWING. It's a tree, and it's made of water. The river comes in at the foot of the map for a trunk, and it splits, and it splits again, and at the end of every branch there's a round
pool where a spring used to come out. They're all going in now. Between the branches there's hill, and pine, and a lot of things that belong at the bottom.

    The Fork ............. the south (112,150): Cup's Rest, the last camp        The Gap ............. the east (208,150): out to Hillsbrad
    Cold Spring .......... the west (30,112)      Lamb's Spring ....... the north-west (56,44)      Old Pump Hill ....... the north-west corner (28,70): the pump house
    Tarn's Head .......... the top (112,34): the big spring, and the way in under it
    Bridie's Spring ...... the north-east (172,46)   The Ship ........... the east (186,100): a ship

HARD CONTRACTS (world/homebrew_zones.py)
  (84, 203) <-> The Backwater   (220, 150) <-> Western Hillsbrad   (112, 12) <-> The First Spring   (22, 60) <-> The Millward Waterworks
"""
from tools import backwater_kit as D
from tools.backwater_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/backwater/baked_head"
NAME, REGION = "The Headwaters", D.REGION
W, H = 224, 208
VALLEY, CUP, PUMP = "The Backwater", "The First Spring", "The Millward Waterworks"
DOORS = {(84, 203): (VALLEY, (84, 196)), (220, 150): ("Western Hillsbrad", (213, 151)), (112, 12): (CUP, (112, 19)), (22, 60): (PUMP, (22, 67))}
CAVES = {(84, 203): ("ent_gate_pass_cairns", 8, 8), (220, 150): ("ent_gate_logs", 8, 8), (112, 12): ("ent_jungle_waterfall_cave", 11, 10), (22, 60): ("ent_collapsed_mine", 9, 8)}
START = (84, 196)
SHEET = D.valley(forest_floor=(D.MG + "mg_grass_long.png", 1.0, 0.8, (1.04, 1.0, 0.92)), forest_grass=(D.FE + "fe_highland_meadow.png", 0.96, 0.8, (1.0, 1.0, 0.98)), fern_floor=(D.FE + "fe_moss_stones.png", 1.0, 0.8, (1.0, 1.0, 0.98)), root_earth=(D.MG + "mg_grass_long.png", 0.86, 0.75, (1.02, 1.0, 0.94)))
S = Shapes(W, H, 823)
#: the tree: (points, widths)
TRUNK = [(114, 218), (110, 190), (114, 166), (110, 144)]
LIMBS = [([(110, 146), (84, 128), (58, 120), (30, 112)], 6.4), ([(110, 146), (108, 112), (114, 84), (112, 40)], 7.0), ([(110, 146), (138, 128), (164, 118), (190, 112)], 6.4), ([(82, 127), (72, 100), (68, 76), (58, 48)], 5.4), ([(140, 127), (152, 98), (160, 74), (172, 48)], 5.4),
         ([(108, 112), (92, 92), (92, 74)], 4.6), ([(114, 84), (130, 66), (134, 48)], 4.6)]
POOLS = {"cold": (28, 112, 13, 9), "lamb": (57, 44, 13, 9), "marl": (112, 34, 18, 11), "bridie": (173, 44, 13, 9), "ship": (192, 110, 15, 10), "low1": (92, 70, 8, 6), "low2": (135, 45, 8, 6)}
PONDS = S.many([S.ell(*v, 0, 1.4, 40 + i) for i, v in enumerate(POOLS.values())])
WATER = S.stroke(TRUNK, 8.6, 1.2, seed=1) + S.many([S.stroke(p, w, 1.1, seed=2 + i) for i, (p, w) in enumerate(LIMBS)]) + PONDS
CROSSINGS = {"fork_w": [(88, 144), (94, 120)], "fork_e": [(136, 142), (128, 118)], "west": [(56, 134), (52, 108)], "east": [(166, 132), (162, 104)], "lamb": [(58, 86), (82, 84)], "bridie": [(146, 84), (170, 82)], "mid": [(100, 98), (124, 98)], "trunk": [(98, 180), (126, 180)], "mid2": [(100, 62), (124, 62)]}
BOARDS = S.many([S.stroke(p, 2.5, 0.15, smooth=False, seed=20 + i) for i, p in enumerate(CROSSINGS.values())])
WET = WATER - BOARDS
CRAG = S.many([S.stroke([(84, 14), (70, 22), (36, 20), (10, 34)], 9, 2.6, seed=60), S.stroke([(140, 14), (156, 20), (190, 18), (218, 40)], 9, 2.6, seed=61), S.stroke([(-4, 150), (14, 146), (30, 156)], 7, 2.0, seed=62), S.stroke([(-4, 196), (24, 190), (54, 200)], 8, 2.4, seed=63),
               S.stroke([(150, 200), (180, 188), (228, 186)], 8, 2.4, seed=64), S.ell(30, 88, 9, 5, 20, 1.8, 65), S.ell(204, 78, 9, 7, -20, 2.0, 66), S.ell(148, 158, 8, 5, 10, 1.6, 67), S.ell(66, 158, 8, 5, 10, 1.6, 68), S.ell(112, 6, 30, 9, 0, 1.8, 69), S.ell(16, 52, 15, 6, 0, 1.6, 70)])
CRAG = CRAG + S.many([S.poly([(-10, -10), (88, -10), (86, 14), (64, 22), (34, 20), (10, 34), (-10, 40)], 1.6, seed=81), S.poly([(234, -10), (138, -10), (140, 14), (160, 20), (190, 18), (218, 40), (234, 44)], 1.6, seed=82), S.poly([(234, 220), (150, 220), (150, 202), (180, 190), (234, 186)], 1.6, seed=83), S.poly([(-10, 220), (56, 220), (54, 202), (24, 192), (-10, 196)], 1.6, seed=84)]) - S.many([S.rect(104, 10, 120, 24, 0.4, 71), S.rect(17, 57, 28, 72, 0.4, 72)])
YARD = S.ell(112, 160, 1, 1, 0, 0.1, 73)
CAMP = S.many([S.ell(136, 162, 13, 8, 0, 2.0, 74)])
HEATHER = S.many([S.ell(44, 74, 11, 9, 0, 2.6, 75), S.ell(136, 88, 9, 10, 0, 2.4, 76), S.ell(196, 140, 14, 7, 0, 2.6, 77), S.ell(48, 176, 17, 9, 0, 2.6, 78), S.ell(90, 40, 8, 8, 0, 2.0, 79), S.ell(184, 74, 9, 9, 0, 2.2, 80)])
ROADS = {"up": ([(84, 206), (86, 192), (98, 180), (126, 180), (134, 164), (136, 142)], 2.4), "hills": ([(134, 164), (166, 158), (194, 152), (226, 150)], 2.4), "marl": ([(128, 118), (126, 98), (124, 62), (128, 28), (114, 22)], 2.2), "pump": ([(98, 180), (90, 160), (88, 144)], 2.0),
         "pump2": ([(94, 120), (86, 104), (82, 84)], 2.0), "pump3": ([(58, 86), (40, 78), (22, 68)], 2.0), "ship": ([(162, 104), (170, 82), (188, 90)], 2.0), "west": ([(88, 144), (56, 134), (52, 108), (58, 86)], 1.8), "east": ([(136, 142), (166, 132), (162, 104)], 1.8)}
WOODS = S.many([S.ell(34, 34, 11, 6, 0, 2.2, 90), S.ell(26, 132, 12, 6, 0, 2.2, 93), S.ell(198, 58, 9, 6, 0, 2.0, 94), S.ell(40, 172, 13, 7, 0, 2.2, 95), S.ell(172, 172, 15, 6, 0, 2.2, 96), S.ell(196, 132, 9, 4, 0, 1.6, 97), S.ell(78, 58, 5, 9, 0, 1.6, 98), S.ell(150, 58, 6, 9, 0, 1.6, 99), S.ell(102, 128, 4, 5, 0, 1.0, 100), S.ell(70, 186, 7, 6, 0, 1.6, 101)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 4, "west": 4, "east": 4, "south": 3}, gaps=[("ell", 84, 204, 9, 8), ("ell", 220, 150, 9, 8), ("ell", 112, 14, 7, 7), ("ell", 22, 61, 7, 6), ("ell", 113, 206, 9, 8)], fords=[], thicket=None,
                rock=CRAG, water=WET, water_deep=1.7, wood=WOODS, clear=BOARDS.grow(3) + CAMP.grow(2))
CLEARINGS = [(84, 196, 10, 8), (213, 151, 9, 8), (112, 20, 9, 6), (22, 68, 8, 6), (136, 162, 14, 9), (188, 94, 10, 8)]
BLUEBELL_PATCHES = [(44, 74, 9, 7), (196, 142, 11, 5), (50, 178, 12, 6), (136, 88, 6, 8)]
TRODDEN = [(136, 162, 9, 5)]
LIFT, TINT = (1.08, 1.2), (1.0, 1.0, 0.99)
NPC_POSITIONS = {"bkw_keeper": (132, 160), "bkw_scout": (142, 164), "bkw_smuggler": (126, 168), "bkw_shepherd": (50, 92), "bkw_captain": (182, 92), "bkw_engineer": (32, 72), "bkw_hillsroad": (204, 146), "bkw_bridie": (160, 50), "bkw_quack": (146, 158)}
SUBZONES = [("The Fork", 84, 134, 76, 52, None), ("Cold Spring", 6, 96, 60, 46, None), ("Lamb's Spring", 38, 26, 46, 66, None), ("Old Pump Hill", 4, 48, 34, 44, None), ("Tarn's Head", 84, 8, 58, 74, None), ("Bridie's Spring", 142, 28, 54, 56, None), ("The Ship", 168, 84, 48, 42, None), ("The Gap", 184, 126, 40, 48, None), ("Sheepfold", 8, 154, 70, 42, None)]
NO_TREES = [(84, 196, 13, 10), (213, 151, 13, 10), (112, 20, 13, 9), (22, 66, 11, 9), (136, 162, 16, 10), (188, 94, 14, 10)]
CHEST_SPOTS = [(20, 128), (40, 36), (76, 44), (206, 66), (212, 118), (150, 178), (34, 176), (142, 102), (196, 40)]


def dress(L):
    # ---- Cup's Rest: tents, and everybody that wants to know why
    K.put(L, [("fe_ogre_tent", 128, 154, 6), ("fe_ogre_tent", 146, 152, 6), ("fe_ogre_tent", 150, 166, 6)], road_ok=True, nudge=5)
    K.put(L, [("campfire_ring", 138, 160, 3), ("ip_bench", 132, 165, 3), ("ip_bench", 144, 160, 3), ("ip_crates", 122, 160, 3), ("goods_table", 140, 168, 3), ("ip_map_table", 134, 156, 3), ("gs_lantern_post", 126, 162, 5), ("gs_lantern_post", 152, 158, 5), ("stv_barrel_stack", 122, 166, 3)], nudge=5)
    # ---- the Ship: she's three miles from the sea, and six hundred feet up
    K.put(L, [("shipwreck_full", 194, 98, 13)], road_ok=True, nudge=6)
    K.put(L, [("stv_anchor", 180, 100, 4), ("stv_cargo_net", 176, 94, 3), ("stv_barrel_stack", 202, 96, 3), ("stv_ships_bell", 184, 88, 4), ("dw_bone_heap", 206, 88, 3), ("campfire_ring", 178, 88, 3)], nudge=5)
    # ---- what the springs have pulled up here
    K.put(L, [("stv_boat_wreck", 44, 112, 5), ("stv_buoy", 40, 104, 3), ("stv_buoy", 72, 50, 3), ("dh_wrecked_skiff", 42, 50, 5), ("stv_fish_net", 156, 40, 3), ("stv_buoy", 188, 50, 3), ("stv_barrel_stack", 96, 82, 3), ("cs_crab_pot", 140, 54, 3) if K.have("cs_crab_pot") else ("stv_cargo_net", 142, 54, 3)], nudge=5)
    # ---- Old Pump Hill
    K.put(L, [("gob_pipe_tangle", 34, 64, 4), ("cs_valve_wheel", 14, 70, 3), ("ip_ore_cart", 30, 82, 3), ("gob_pipe_tangle", 44, 82, 4), ("sf_wheel_stack", 14, 80, 3)], nudge=5)
    # ---- Tarn's Head: people used to come up here
    K.put(L, [("ent_gate_standing_stones", 94, 24, 5) if False else ("uf_warden_statue", 98, 22, 5), ("uf_warden_statue", 126, 22, 5), ("cv_court_fountain", 92, 52, 5), ("spirit_brazier", 104, 22, 4), ("spirit_brazier", 120, 22, 4), ("ek_angel_statue", 130, 34, 6), ("ip_vase", 96, 34, 2), ("gz_bronze_urn", 128, 42, 3), ("gz_bronze_urn", 94, 40, 3)], nudge=5)
    # ---- the Sheepfold and the Gap
    K.put(L, [("nb_corral", 56, 176, 5), ("nb_corral", 34, 182, 5), ("bd_cart_shed", 46, 164, 7), ("ek_farm_cart", 60, 184, 4), ("ek_signpost", 206, 156, 4), ("dw_wagon_wreck", 198, 158, 4), ("ek_signpost", 90, 190, 4)], nudge=5)


dress_module(globals(), SPEC, rock_h=2.8,
             ground=[("heather", (D.MG + "mg_petal_carpet.png", 1.0, 0.8, (1.02, 0.96, 1.04)), HEATHER, 4.0, 3.0), ("camp", (D.FE + "fe_camp_earth.png", 1.1, 0.8, (1.04, 1.0, 0.94)), CAMP, 5.0, 2.4), ("boards", D.PLANKS, BOARDS, 11.0, 0.3, True)],
             glows=[(S.many([S.ell(138, 160, 1, 1), S.ell(178, 88, 1, 1)]), (255, 190, 110), 6.0, 0.3), (S.ell(112, 34, 10, 6, 0, 0.5, 110), (180, 225, 255), 5.0, 0.26)])
K.install(globals(), SPEC, "You've come up the hill with the river, and it's never got in your way. It goes on ahead of you, up over the stones, and it's making the same noise that it always makes. There's a ship up there. There's a whole ship.", 8231, D.PINES, D.CLUTTER, spacing=8.0, grove_keep=0.5)
