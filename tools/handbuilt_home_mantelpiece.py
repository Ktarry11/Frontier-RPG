"""
Hand-built The Giant's Hall (224x196), level 8-11 (docs/snow_globe_brief.md; made a place on Christmas Day 2026).

THE PLACE. It's the longhouse that old Torm lives in, and he's a Kharad, so it's as long as a street and the posts are as big as towers. There's a fire down the middle of the floor. There's a clock at the north end that he made himself, on a
dais, with a stair up to it, and there's a candle on each side of it, on its own round step. His chair's in the south, on the furs, and he's asleep in it.

    The Long Shelf ....... the north end (112,52), and the camp's by the clock, at Quarter To        The Clock ........ (112,26)      The West Candle (26,30)       The East Candle (198,30)
    The West Aisle ....... (36,110)          The East Aisle ....... (188,110)          The Hearth ........ the south floor (112,158)            The Furs .......... the south (112,184)

HARD CONTRACTS (world/homebrew_zones.py)
  (64, 34) <-> The Glass Vale   (112, 176) <-> The Great Cat's Den   (190, 142) <-> The Midwinter Chest
"""
from tools import snowglobe_kit as D
from tools.snowglobe_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/snow_globe/baked_mantel"
NAME, REGION = "The Giant's Hall", D.REGION
W, H = 224, 196
GLOBE, CAT, CRACKER = "The Glass Vale", "The Great Cat's Den", "The Midwinter Chest"
DOORS = {(64, 34): (GLOBE, (64, 42)), (112, 176): (CAT, (112, 183)), (190, 142): (CRACKER, (190, 149))}
CAVES = {(64, 34): ("ent_gate_ae_crystal_pylons", 8, 8), (112, 176): ("ent_exit_tower_door", 7, 7), (190, 142): ("ent_door_stairs_down", 7, 7)}
START = (64, 42)
SHEET = D.shelf()
S = Shapes(W, H, 1013)
HALL = S.poly([(12, 40), (24, 30), (78, 30), (84, 38), (140, 38), (146, 30), (200, 30), (212, 40), (214, 150), (206, 172), (182, 180), (172, 192), (52, 192), (42, 180), (18, 172), (10, 150)], 0.6, 4, seed=1)
DAIS = S.poly([(90, 12), (100, 4), (124, 4), (134, 12), (136, 42), (88, 42)], 0.4, 4, seed=2)
LAMPS = S.ell(26, 28, 13, 12, 0, 0.5, 3) + S.ell(198, 28, 13, 12, 0, 0.5, 4)
LAND = HALL + DAIS + LAMPS
FIRE = S.poly([(92, 82), (112, 76), (132, 82), (136, 106), (130, 134), (112, 140), (94, 134), (88, 106)], 1.4, True, seed=5)
CURB = FIRE.grow(4) - FIRE
POSTS = S.many([S.ell(x, y, 5.5, 4.6, 0, 0.6, 30 + i) for i, (x, y) in enumerate([(62, 78), (62, 104), (62, 130), (162, 78), (162, 104), (162, 130)])])
DARK = S.rect(-20, -20, W + 20, H + 20) - LAND
FURS = S.ell(112, 182, 46, 9, 0, 2.0, 6)
RUNNER = S.rect(20, 50, 204, 60, 0.3, 7)
FLOORW = S.rect(70, 66, 154, 150, 0.5, 8)
PAD = S.ell(64, 39, 11, 7, 0, 0.8, 9)
DISC = S.ell(112, 22, 13, 9, 0, 0.3, 10)
YARD = S.ell(112, 54, 14, 6, 0, 0.8, 20)
ROADS = {"along": ([(20, 55), (60, 54), (112, 54), (164, 54), (204, 55)], 1.8), "west": ([(40, 56), (36, 82), (42, 110), (38, 136), (44, 158)], 1.7), "east": ([(184, 56), (188, 84), (182, 110), (188, 134), (184, 160)], 1.7),
         "hearth": ([(44, 159), (80, 156), (112, 160), (146, 156), (184, 159)], 1.8), "furs": ([(112, 160), (112, 182)], 1.7), "vale": ([(64, 42), (64, 54)], 1.6), "clock": ([(112, 54), (112, 32)], 1.8), "chest": ([(186, 156), (190, 149)], 1.4)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=DARK + FIRE, water=None, clear=YARD.grow(3), wood=None, rock=POSTS)
CLEARINGS = [(64, 42, 7, 5), (112, 183, 8, 5), (190, 149, 7, 5), (112, 54, 16, 8)]
BLUEBELL_PATCHES = []
TRODDEN = []
LIFT, TINT = (1.02, 1.06), (1.0, 1.0, 1.0)
NPC_POSITIONS = {}
SUBZONES = [("Quarter To", 92, 42, 40, 24, None), ("The Clock", 88, 0, 50, 42, None), ("The West Aisle", 8, 66, 62, 76, None), ("The East Aisle", 154, 66, 62, 76, None), ("The Hearth", 4, 142, 216, 28, None), ("The Furs", 46, 170, 132, 26, None), ("The Long Shelf", 0, 0, 224, 74, None)]
NO_TREES = [(112, 98, 224, 196)]
CHEST_SPOTS = [(26, 24), (198, 24), (112, 14), (20, 140), (204, 96), (20, 160), (204, 162), (160, 184)]


def dress(L):
    K.put(L, [("cs_bandit_tarp_tent", 104, 50, 5), ("ip_drawers", 120, 50, 3), ("ip_candelabra", 112, 50, 4), ("ip_barrel_stack", 126, 58, 3), ("ip_bench", 104, 60, 3)], road_ok=True, nudge=5)
    # ---- his things: they're his size, and you aren't
    K.put(L, [("cv_stopped_clock", 112, 16, 15), ("ip_candelabra", 26, 22, 15), ("ip_candelabra", 198, 22, 15), ("cv_antler_chair", 142, 178, 14), ("cv_antler_chair", 84, 178, 12), ("cv_feast_table", 30, 100, 12), ("cv_half_bear", 200, 72, 12), ("cv_beast_skull", 20, 76, 8), ("cv_weapon_rack", 200, 116, 10), ("cv_great_hammer", 28, 126, 8), ("cv_great_chisel", 206, 132, 8)], nudge=6)
    K.put(L, [("ps_snow_pines", 158, 46, 8), ("ps_snow_pines", 82, 46, 7), ("ip_drawers", 140, 48, 3), ("ip_crates", 176, 50, 3), ("ip_crates", 180, 47, 3), ("ip_chair", 46, 48, 3), ("fe_woodpile", 74, 150, 6), ("fe_woodpile", 150, 150, 6), ("ip_candelabra", 58, 152, 5), ("ip_candelabra", 166, 152, 5), ("sn_rope_coil", 80, 186, 3), ("ip_barrel_stack", 28, 154, 3), ("ip_crates", 200, 156, 3), ("ps_hide_rack", 52, 116, 6), ("ps_hide_rack", 172, 92, 6)], nudge=5)


dress_module(globals(), SPEC, rock_h=2.6, chasm_d=2.0, dark=0.0,
             floor=[("room", ("deadwind/ground/dw_black_rock.png", 0.42, 0.7, (1.2, 0.94, 0.84)), DARK), ("fire", ("durotar_caves/materials/rf_lava_floor_a_dim170.png", 1.0, 0.9, (1.0, 1.0, 1.0)), FIRE)],
             ground=[("runner", ("plaguelands/ground/pl_cathedral_runner.png", 0.95, 0.8, (0.9, 0.96, 1.1)), RUNNER, 6.0, 0.3, True), ("stone", ("plaguelands/ground/pl_mossy_flag.png", 1.2, 0.5, (1.1, 1.0, 0.94)), FLOORW - FIRE, 8.0, 0.4, True), ("curb", D.STAIR, CURB, 7.0, 0.3, True), ("dais", (D.SK + "ae_marble_bronze.png", 0.85, 0.6, (1.06, 1.0, 0.9)), DAIS + LAMPS, 7.0, 0.3, True),
                     ("disc", (D.SK + "ae_gold_floor.png", 1.0, 0.8, (1.1, 1.0, 0.8)), DISC, 6.0, 0.2, True), ("furs", ("caverns/ground/cv_g1_05.png", 1.05, 0.8, (1.0, 1.0, 1.0)), FURS, 6.0, 1.4, True), ("snow", ("cold_lands/ground/cl_snow_wind.png", 1.0, 0.8, (1.0, 1.0, 1.02)), PAD, 5.0, 1.2, True)],
             glows=[(FIRE, (255, 140, 50), 18.0, 0.62), (S.ell(26, 26, 3, 2) + S.ell(198, 26, 3, 2), (255, 200, 120), 14.0, 0.5), (DISC, (255, 214, 140), 7.0, 0.24), (PAD, (190, 226, 255), 4.0, 0.2)])
K.install(globals(), SPEC, "It's a hall, and it was built by somebody very big. The posts are whole trees, and it'd take you a minute to walk round one. There's a clock at the end of it as high as a church, and it says a quarter to twelve. There's a fire down the middle, and there's something on the far side of it that's purring. You can feel it in the boards.", 10117, D.TREES, [], spacing=80.0, grove_keep=0.0)
