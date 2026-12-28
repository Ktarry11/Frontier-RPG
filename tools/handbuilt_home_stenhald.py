"""
Hand-built: Stenhald (264x284), level 60 (docs/stenhald_brief.md, 27 Dec 2026). The Kharad's capital, where Thunvald's three roads meet.

THE PLACE. It's one room. You come up the last of the road in the snow, between stacks of firewood that have got their own weather on the far side, and there's a door, and it's open, because it's always open. Inside there's a hall so long that the other end's blue. There's a fire down the middle of it a mile from end to end, and nobody living's ever seen it out. There's a whole city along the benches. People have built houses in here, with roofs on, because it rains: the warm goes up, and it makes a cloud, and about teatime it comes down again.

    The Long Fire ....... down the middle, and three bridges over it (132,150)     The High Seat ..... seven steps up, with a rug in front of it (132,62)
    The Seaward Bench ... the west side, for whoever comes by the sea road (72,184)     The Barley Bench .. the east side, for the farm road (192,184)
    The Elder Bench ..... by the south door, for the old road (132,216)     The Weapon Wall ... (74,100)     The Small Table ... it's a table, and the people your size live under it (190,100)
    Outside: the Sledge Yard (132,262)   the Woodpile (22,90)   the Roof-Slide (24,210)   the Midden (242,206)   the Ash Heap (240,60)

HARD CONTRACTS (world/homebrew_zones.py)
  (132, 276) <-> Haugland   (8, 152) <-> Vidmark   (255, 152) <-> Kvernfoss   (92, 58) <-> the Long Feast   (241, 34) <-> the Chimney Stair   (206, 118) <-> Under the Boards
"""
import math

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_stenhald"
NAME, REGION = "Stenhald", "Thunvald"
W, H = 264, 284
FEAST, CHIMNEY, BOARDS = "The Long Feast", "The Chimney Stair", "Under the Boards"
DOORS = {(132, 276): ("Haugland", (132, 268)), (8, 152): ("Vidmark", (16, 152)), (255, 152): ("Kvernfoss", (247, 152)), (92, 58): (FEAST, (92, 66)), (241, 34): (CHIMNEY, (241, 42)), (206, 118): (BOARDS, (206, 126))}
CAVES = {(132, 276): ("ent_gate_standing_stones", 9, 8), (8, 152): ("ent_gate_standing_stones", 9, 8), (255, 152): ("ent_gate_standing_stones", 9, 8), (92, 58): ("ent_exit_tower_door", 9, 9), (241, 34): ("ent_door_ae_stair_down", 8, 7), (206, 118): ("ent_exit_ship_hatch", 7, 6)}
START = (132, 264)
SHEET = D.hearth()
S = Shapes(W, H, 7701)
_and = lambda a, b: a - (a - b)      # noqa: E731
# ---- the hall. Its long sides bow out, the way that a ship's do
_side = lambda x0, bow, grow=0: [(x0 + bow * math.sin(math.pi * (y - 30 + 0) / 212), y) for y in range(30 - grow, 243 + grow, 12)]      # noqa: E731
_hall = [(x, y) for x, y in _side(70, -28)] + [(x, y) for x, y in reversed(_side(194, 28))]
HALL = S.poly(_hall, .5, 3, seed=1)
_GATES = S.rect(122, 226, 142, 252, .2, 2) + S.rect(28, 144, 56, 161, .2, 3) + S.rect(208, 144, 236, 161, .2, 4)
_OUT = HALL.grow(7)
WALL = _OUT - HALL - _GATES
GATES = _GATES - HALL
# ---- the trees that hold the roof up: five to a side, and each one was the biggest in its wood
_POSTS = [(x, y) for y in (74, 108, 142, 176, 210) for x in (100, 164)]
POSTS = S.many([S.ell(x, y, 5.6, 4.4, 0, .2, 20 + i) for i, (x, y) in enumerate(_POSTS)])
_rings = lambda k: S.many([S.ell(x, y, 5.6 * k, 4.4 * k, 0, .1, 40 + i) for i, (x, y) in enumerate(_POSTS)])      # noqa: E731
# ---- the fire, and three ways over it
_FIRE = S.stroke([(132, 86), (132, 206)], [4.6, 4.6], .5, seed=60)
BRIDGES = S.rect(122, 116, 142, 122, .1, 61) + S.rect(122, 148, 142, 156, .1, 62) + S.rect(122, 182, 142, 188, .1, 63)
FIRE = _FIRE - BRIDGES
KERB = _FIRE.grow(2.6) - FIRE
HOT = _FIRE.grow(7)
# ---- the High Seat: seven steps, and the window in front of it. There's a rug
_dais = [S.ell(132, 58, 32 - 3.4 * k, 20 - 2.0 * k, 0, .2, 70 + k) for k in range(6)]
DAIS = _dais[0]
STEPS = S.many([_dais[k] - _dais[k].grow(-1.0) for k in range(6)])
WINDOW = S.ell(132, 63, 14.5, 9.4, 0, .1, 78)
RUG = S.poly([(119, 54), (143, 52), (145, 68), (121, 70)], .4, 3, seed=79)
LIGHT = WINDOW - RUG
GLASS = WINDOW.grow(1.2) - WINDOW - RUG
RUGEDGE = RUG - RUG.grow(-1.3)
# ---- the benches: they're twelve feet high, and they run the whole of the length of it
_wb, _eb = S.poly([(x + 1, y) for x, y in _side(70, -28)[3:16]] + [(80, 214), (70, 190), (66, 150), (72, 110), (84, 74)], .8, 4, seed=80), S.poly([(x - 1, y) for x, y in _side(194, 28)[3:16]] + [(184, 214), (194, 190), (198, 150), (192, 110), (180, 74)], .8, 4, seed=81)
BENCH = (_wb + _eb) - S.rect(40, 143, 72, 162, .2, 82) - S.rect(192, 143, 226, 162, .2, 83)
NOSE = BENCH - BENCH.grow(-1.2)
SEAWARD, BARLEY = _and(_wb, S.rect(30, 162, 92, 222, .4, 84)), _and(_eb, S.rect(172, 162, 236, 222, .4, 85))
ARMS, SMALL = _and(_wb, S.rect(30, 60, 92, 143, .4, 86)), _and(_eb, S.rect(172, 60, 236, 143, .4, 87))
ELDER = S.ell(110, 216, 14, 9, 0, .8, 88) + S.ell(156, 216, 14, 9, 0, .8, 89)
RUSHES = S.many([S.ell(x, y, a, b, 0, 1.6, 90 + i) for i, (x, y, a, b) in enumerate(((112, 100, 10, 12), (152, 130, 9, 14), (112, 164, 9, 14), (152, 196, 9, 12), (152, 94, 8, 10), (112, 134, 8, 9)))])
PUDDLES = S.many([S.ell(x, y, a, b, 0, .8, 100 + i) for i, (x, y, a, b) in enumerate(((114, 128, 4, 2.4), (150, 164, 4.4, 2.6), (116, 192, 3.6, 2.2), (148, 112, 3.4, 2)))])
# ---- what comes down through the smoke-holes, and what the rafters do to it
SHAFTS = S.many([S.poly([(x, y), (x + 17, y - 4), (x + 25, y + 13), (x + 8, y + 17)], .4, 3, seed=110 + i) for i, (x, y) in enumerate(((100, 90), (146, 124), (98, 156), (142, 190), (70, 128), (182, 176), (66, 186), (178, 84)))])
RAFTERS = S.many([S.stroke([(28, 48 + k * 17), (236, 38 + k * 17)], [1.5, 1.5], .2, seed=130 + k) for k in range(12)])
RAFTERS = _and(RAFTERS, HALL)
# ---- outside: the firewood. It's stacked in rows, and there are streets in it
_STACKS = [(16, 60, 8, 15), (32, 78, 7, 17), (14, 98, 7, 14), (32, 116, 6, 11), (12, 126, 6, 9), (30, 44, 9, 9), (12, 34, 7, 8), (20, 176, 6, 9), (228, 86, 6, 14), (250, 104, 6, 14), (230, 122, 6, 9), (252, 72, 6, 9), (100, 262, 10, 5), (166, 262, 10, 5), (72, 268, 9, 5), (196, 268, 9, 5)]
STACKS = S.many([S.rect(x - a, y - b, x + a, y + b, .3, 150 + i) for i, (x, y, a, b) in enumerate(_STACKS)])
STACKSNOW = S.many([S.ell(x + ((i % 3) - 1) * a * .3, y - b * .35, a * .72, b * .5, 0, 1.4, 190 + i) for i, (x, y, a, b) in enumerate(_STACKS)])
SLIDE = S.poly([(10, 188), (34, 184), (44, 204), (46, 232), (30, 246), (12, 240), (7, 214)], 2.0, 6, seed=170)
MIDDEN = S.poly([(228, 182), (250, 180), (257, 206), (250, 234), (230, 240), (224, 214)], 2.0, 6, seed=171)
_heap = lambda k: S.many([S.ell(x, y, a * k, b * k, 0, .8, 172 + i) for i, (x, y, a, b) in enumerate(((236, 196, 7, 5), (248, 214, 6, 5), (236, 228, 6, 4)))])      # noqa: E731
ASH = S.poly([(212, 14), (252, 12), (258, 40), (252, 62), (230, 66), (212, 46)], 2.0, 6, seed=175)
EMBERS = S.many([S.ell(x, y, a, b, 0, 1.0, 176 + i) for i, (x, y, a, b) in enumerate(((226, 26, 5, 3), (250, 50, 4, 3), (222, 48, 5, 3), (236, 56, 4, 2.4)))])
YARD = S.poly([(84, 250), (180, 250), (190, 266), (170, 280), (94, 280), (74, 266)], 1.6, 5, seed=178)
RIM = (S.poly([(-20, -20), (290, -20), (290, 6), (200, 9), (130, 13), (60, 9), (-20, 6)], 1.6, 6, seed=180) + S.poly([(-20, 0), (4, 14), (3, 80), (3, 140), (-3, 146), (-3, 158), (3, 164), (4, 230), (3, 290), (-20, 290)], 1.4, 6, seed=181) + S.poly([(290, 0), (260, 14), (261, 80), (261, 140), (268, 146), (268, 158), (261, 164), (260, 230), (261, 290), (290, 290)], 1.4, 6, seed=182)
       + S.poly([(-20, 300), (-20, 278), (60, 277), (118, 281), (126, 290), (138, 290), (146, 281), (200, 277), (290, 278), (290, 300)], 1.2, 6, seed=183))
WOODLOT = S.many([S.ell(x, y, a, b, 0, 1.6, 200 + i) for i, (x, y, a, b) in enumerate(((56, 20, 16, 6), (110, 20, 14, 4), (180, 20, 16, 6), (16, 260, 10, 8), (44, 266, 12, 6), (222, 264, 12, 7), (250, 262, 8, 8), (14, 20, 7, 5)))])
ROADS = {"south": ([(132, 276), (132, 262), (132, 250)], 3.4), "west": ([(8, 152), (20, 152), (32, 152)], 3.2), "east": ([(255, 152), (244, 152), (232, 152)], 3.2), "yardw": ([(132, 262), (100, 270), (60, 258), (52, 246), (26, 250), (20, 220), (22, 190), (28, 166), (28, 152)], 2.2), "woodp": ([(28, 152), (22, 140), (22, 110), (22, 84), (24, 62), (22, 44), (40, 26)], 2.0), "yarde": ([(132, 262), (164, 270), (204, 258), (212, 246), (238, 250), (244, 222), (240, 186), (240, 166), (240, 152)], 2.2), "ashr": ([(240, 152), (241, 136), (240, 110), (240, 84), (241, 60), (241, 42)], 2.0), "back": ([(40, 26), (90, 22), (140, 22), (190, 24), (222, 36), (241, 42)], 1.8)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=FIRE + LIGHT, wood=WOODLOT, clear=_OUT + YARD + SLIDE + MIDDEN + ASH, rock=RIM + WALL + POSTS + STACKS)
CLEARINGS = [(132, 264, 14, 7), (92, 66, 8, 5), (241, 43, 9, 5), (206, 127, 8, 4), (18, 152, 9, 6), (246, 152, 9, 6), (132, 80, 14, 4)]
BLUEBELL_PATCHES = []
TRODDEN = [(132, 264, 22, 9), (22, 152, 9, 7), (242, 152, 9, 7)]
LIFT, TINT = (1.12, 1.04), (1.07, 1.0, .90)
NPC_POSITIONS = {"stn_innkeeper": (80, 186), "stn_shop": (190, 192), "stn_smith": (68, 124), "stn_steward": (118, 84), "stn_queen": (143, 58), "stn_fire": (120, 160), "stn_auction": (180, 146), "stn_armsman": (74, 92), "stn_mapper": (184, 118), "stn_banker": (182, 112), "stn_seer": (104, 218)}
SUBZONES = [("The Sledge Yard", 72, 248, 118, 34, None), ("The Long Fire", 100, 90, 66, 122, None), ("The High Seat", 98, 34, 70, 54, None), ("The Seaward Bench", 38, 162, 60, 56, None), ("The Barley Bench", 168, 162, 60, 56, None), ("The Elder Bench", 86, 206, 92, 40, None), ("The Weapon Wall", 38, 62, 60, 100, None), ("The Small Table", 168, 62, 60, 100, None),
            ("The Woodpile", 4, 26, 34, 124, None), ("The Roof-Slide", 4, 164, 44, 84, None), ("The Midden", 222, 164, 40, 84, None), ("The Ash Heap", 206, 10, 56, 140, None)]
NO_TREES = [(132, 136, 112, 118), (132, 266, 66, 18), (26, 214, 26, 34), (240, 210, 24, 34), (234, 40, 30, 32), (22, 90, 20, 66), (240, 100, 20, 40), (20, 152, 22, 12), (244, 152, 22, 12)]
CHEST_SPOTS = [(8, 78), (24, 30), (38, 98), (12, 236), (42, 214), (254, 192), (228, 236), (254, 28), (216, 62), (240, 98), (62, 250), (204, 250)]
NPCS = {"wood": (24, 140), "slide": (24, 246), "midden": (240, 180), "ash": (232, 62), "yard": (144, 262)}
SPOTS = {"window": [132, 74], "fire_s": [118, 196], "fire_n": [118, 100], "sea": [66, 178], "barley": [200, 178], "elder": [154, 218], "arms": [70, 104], "small": [190, 110], "steps": [118, 78], "wood": [22, 96], "slide": [28, 214], "midden": [242, 206], "ash": [236, 44], "west": [40, 152], "east": [224, 152], "north": [132, 24], "yard": [132, 256], "bridge": [132, 152]}


def dress(L):
    # Kyle, 27 Dec 2026: "since the capital should look like a capital". His four sheets (tools/slice_stenhald_sheets.py), and the biggest ones go in first
    # ---- the posts: whole streets of people live up them
    for k, (x, y) in enumerate(_POSTS):
        D.on_top(L, "sc_pillar_houses" if k in (1, 2, 5, 6, 9) else "sc_carved_post", x, y + 4, 23 if k in (1, 2, 5, 6, 9) else 16)
    # ---- the High Seat, and nobody sitting in it
    D.on_top(L, "sc_high_seat", 132, 53, 21)
    K.put(L, [("sc_queen_statue", 104, 64, 11), ("sc_ax_statue", 160, 64, 11), ("th_gong", 166, 72, 7), ("sc_brazier", 112, 74, 7), ("sc_brazier", 153, 74, 7), ("sc_royal_bench", 108, 82, 5), ("sc_crossed_banners", 98, 54, 8), ("sc_crossed_banners", 166, 54, 8)], nudge=4)
    # ---- the great doorway: you walk in under it
    D.on_top(L, "sc_great_doorway", 132, 250, 25)
    # ---- the big ones
    K.put(L, [("sc_treasury", 71, 71, 19), ("sc_armory", 60, 98, 19), ("sc_queens_house", 183, 77, 22), ("sc_auction_house", 190, 141, 19), ("sc_skalds_hall", 191, 231, 18), ("sc_mead_hall", 74, 231, 17), ("sc_fire_tower", 152, 229, 21), ("sc_table_town", 196, 103, 15)], road_ok=True, nudge=5)
    # ---- the Weapon Wall's streets
    K.put(L, [("sc_goldsmith", 58, 120, 14), ("sc_townhouse", 82, 98, 16), ("sc_jarls_house", 80, 121, 16), ("sc_law_house", 56, 139, 13), ("sc_terrace", 78, 141, 13), ("sc_arms_stall", 88, 106, 6), ("sc_street_lamp", 72, 104, 7), ("sc_street_lamp", 92, 128, 7), ("sc_ax_statue", 74, 82, 8), ("sc_log_cradle", 92, 142, 4)], road_ok=True, nudge=6)
    # ---- the Seaward Bench
    K.put(L, [("sc_terrace", 58, 178, 14), ("sc_inn", 80, 182, 17), ("sc_bath_house", 62, 199, 14), ("sc_townhouse", 82, 206, 16), ("sc_healers", 62, 216, 14), ("sc_fish_stall", 90, 190, 6), ("th_longship", 92, 218, 9), ("sc_barrel_rack", 90, 232, 6), ("sc_street_lamp", 70, 186, 7), ("sc_street_lamp", 72, 208, 7), ("th_fish_rack", 92, 200, 5), ("sc_bear_fountain", 88, 170, 7)], road_ok=True, nudge=6)
    # ---- the Barley Bench
    K.put(L, [("sc_bakery", 206, 180, 14), ("sc_inn", 184, 182, 17), ("sc_weavers", 204, 199, 14), ("sc_townhouse", 183, 206, 16), ("sc_terrace", 206, 216, 13), ("sc_cheese_stall", 174, 190, 6), ("sc_loom", 194, 204, 6), ("th_barley_sheaf", 196, 184, 6), ("sc_street_lamp", 195, 190, 7), ("sc_street_lamp", 194, 210, 7), ("sc_soup_cauldron", 176, 170, 7), ("sc_fur_stall", 172, 222, 6)], road_ok=True, nudge=6)
    # ---- the Small Table: there's a cloth on it that comes down to the floor, and there's a town under the cloth
    K.put(L, [("sc_small_houses", 214, 112, 13), ("sc_small_bank", 182, 108, 8), ("sc_lift", 176, 100, 12), ("sc_townhouse", 212, 141, 15), ("sc_box_houses", 190, 120, 5), ("sc_box_houses", 176, 122, 5), ("sc_fruit_stall_small", 198, 111, 3), ("sc_crates_small", 184, 114, 3), ("sc_garden_bowl", 200, 118, 3), ("sc_shield_bench", 184, 124, 3), ("sc_rope_bridge", 196, 122, 3), ("sc_street_lamp", 172, 112, 7), ("dh_stall_cloth", 190, 112, 3)], road_ok=True, nudge=6)
    # ---- down both sides of the fire, and that's where everybody has their dinner
    K.put(L, [("sc_long_table", x, y, 6) for y in (96, 114, 134, 166, 184, 202) for x in (113, 151)] + [("sc_brazier", x, y, 6) for y in (105, 144, 160, 193) for x in (119, 145)] + [("sc_hearth", 112, 222, 5), ("sc_candle_tree", 120, 214, 6), ("sc_candle_tree", 144, 214, 6), ("sc_jewel_stall", 162, 124, 6), ("sc_scales", 172, 146, 6), ("sc_silver_chest", 176, 144, 3), ("sc_barrel_rack", 106, 92, 6), ("sc_royal_bench", 108, 212, 5), ("sc_red_carpet", 150, 84, 4), ("sc_log_cradle", 110, 156, 4), ("sc_log_cradle", 154, 154, 4)], road_ok=True, nudge=5)
    # ---- outside each door, and either side of it
    K.put(L, [("sc_ram_stable", 92, 272, 14), ("sc_freight_sledge", 110, 264, 6), ("sc_freight_sledge", 168, 262, 6), ("sc_freight_sledge", 182, 270, 6), ("sc_soup_cauldron", 120, 266, 6), ("sc_log_cradle", 154, 272, 4), ("sc_street_lamp", 116, 256, 8), ("sc_street_lamp", 150, 256, 8), ("sc_street_lamp", 30, 142, 8), ("sc_street_lamp", 30, 166, 8), ("sc_street_lamp", 234, 142, 8), ("sc_street_lamp", 234, 166, 8), ("sc_ax_statue", 40, 142, 10), ("sc_queen_statue", 224, 142, 10)], road_ok=True, nudge=5)
    # ---- out the back: what gets thrown away, and what gets shoveled out
    K.put(L, [("na_broken_tent", 234, 206, 6), ("th_barrel_and_mug", 246, 200, 6), ("th_giant_cart", 232, 220, 8), ("th_feast_table", 250, 226, 7), ("th_giant_cart", 224, 40, 8), ("th_basalt", 248, 30, 6), ("th_basalt", 218, 30, 5), ("th_shield_rack", 246, 190, 5), ("ashx_ice_stalagmites", 20, 200, 6), ("ps_ice_boulder_frozen", 36, 224, 6), ("ps_snow_boulder", 16, 228, 5)], nudge=6)


_LAVA = g("lava_crust", 1.22, 1.35, (1.14, .96, .74))
dress_module(globals(), SPEC, rock_h=5.0, chasm_d=2.0, dark=0.0, deep_col=(255, 150, 60), sunk=[(_dais[0], -.6), (_dais[2], -.6), (_dais[4], -.6), (BENCH, -1.0)],
             ground=[("hall", g("block_wall", 1.08, .85, (1.05, 1.0, .92)), _OUT, 6.4, .3, False), ("gates", g("studded_slabs", 1.06), GATES, 7.4, .3, False), ("rushes", g("stubble", .98, .9), RUSHES, 7.2, 1.6, False), ("hot", g("ember_ash", 1.02), HOT, 7.4, 1.6, False), ("kerb", g("studded_slabs", 1.10, .9, (1.08, .98, .86)), KERB, 8.8, .2, False), ("bridges", g("studded_slabs", 1.24), BRIDGES, 9.8, .2, False), ("puddles", ("feralas/ground/fe_sea_mid.png", 1.0, .5), PUDDLES, 7.8, .5, False),
                     ("bench", g("tarred_planks", 1.42, .85, (1.06, 1.0, .90)), BENCH, 7.8, .3, False), ("nose", g("log_wall", 1.10), NOSE, 9.4, .2, False), ("sea", g("pebble_beach", 1.10), SEAWARD.grow(-3), 8.2, 1.2, False), ("barley", g("stubble", 1.12), BARLEY.grow(-3), 8.2, 1.2, False), ("arms", g("iron_plates", 1.06, .7), ARMS.grow(-4), 8.2, .6, False), ("small", ("caelora/ground/cs_rope_net.png", 1.0, .8), SMALL.grow(-4), 8.2, .6, False), ("elder", g("pine_needles", 1.0), ELDER, 8.2, 1.2, False),
                     ("dais", g("studded_slabs", 1.06, .8), DAIS, 8.2, .2, False), ("steps", g("basalt", .62, .5), STEPS, 9.6, .2, False), ("glass", g("iron_plates", 1.3), GLASS, 10.0, .2, False), ("rug", g("red_clay", .98, 1.1, (1.06, .82, .82)), RUG, 10.6, .2, False), ("rugedge", g("gold_grass", 1.18), RUGEDGE, 12.0, .1, False),
                     ("yard", g("rutted_path", 1.0, .7), YARD, 4.2, 2.6, False), ("slide", ("frontier_town/ground/ft_snow_powder.png", 1.10, .35), SLIDE, 4.6, 2.0, False), ("ash", g("ember_ash", .96, .7), ASH, 4.4, 2.6, False), ("embers", g("lava_crust", 1.20), EMBERS, 4.8, 1.2, False), ("midden", g("peat_bog", 1.10), MIDDEN, 4.2, 3.0, False), ("heap1", g("cracked_clay", .96), _heap(1.0), 5.0, 1.0, False), ("heap2", g("river_stones", 1.08), _heap(.6), 6.0, .8, False)],
             floor=[("rim", g("packed_snow", 1.02, .5), RIM), ("wall", ("frontier_town/ground/ft_snow_powder.png", 1.0, .4), WALL), ("stack", g("log_wall", 1.06), STACKS), ("stacksnow", ("frontier_town/ground/ft_snow_powder.png", 1.02, .4), STACKSNOW), ("post", g("root_moss", .62, .5), POSTS), ("post1", g("stubble", 1.24, .8), _rings(.86)), ("post2", g("tarred_planks", 1.10), _rings(.66)), ("post3", g("stubble", 1.30, .8), _rings(.50)), ("post4", g("tarred_planks", 1.0), _rings(.28)), ("post5", g("stubble", 1.34, .8), _rings(.16)), ("down", _LAVA, FIRE), ("window", g("open_sky", 1.20), LIGHT)],
             shades=[(RAFTERS, (.66, .62, .70), .62)], glows=[(_FIRE, (255, 132, 44), 16.0, .40), (LIGHT, (170, 214, 255), 7.0, .60), (SHAFTS, (255, 236, 196), 1.2, .22), (EMBERS, (255, 130, 50), 4.0, .35), (S.many([S.ell(x, y, 2, 1.6) for x, y in ((62, 178), (60, 198), (78, 212), (202, 178), (206, 198), (188, 212), (64, 124), (62, 142), (192, 108), (204, 144))]), (255, 184, 92), 6.0, .34)])
D.K.install(globals(), SPEC, "There's no gate. There's a door, and it's open, and there's snow blown in over the step. You go in. You're looking for the city. There's a fire, and you can't see the other end of it. There's a street on either side of that, and there are houses, and somebody's got their washing out. It's very warm. You feel a drop of rain on your hand. You look up, and there's a cloud, and there are rafters over it.", 77011, D.HEARTH_TREES, [], spacing=17, grove_keep=.3)
