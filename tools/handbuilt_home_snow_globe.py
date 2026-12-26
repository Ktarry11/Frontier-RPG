"""
Hand-built The Glass Vale (208x216), level 6-9 (docs/snow_globe_brief.md, Christmas Day 2026).

THE PLACE. An old giant built it, in his own hall. It's a valley, with real snow in it, and he laid a dome of rune-glass over the top, and he hung the whole thing in a cradle so that he could tip it once a year and
let it snow. There's a wall of ice all the way round, where the glass comes down to the ground, and there's a stair cut in the stone at the south for somebody very much bigger than you.

    Little Flurry ........ the middle (104,94): the town        The Top of the Glass . the north (104,34)       The Pond ............ the south-west (62,128)
    The Pines ............ the north-west (56,64)               The Hill ............. the north-east (152,62)  The Deep Drifts ..... the south-east (148,128)
    The Giant's Stair .... the south (104,196): the way out into the hall

HARD CONTRACTS (world/homebrew_zones.py)
  (22, 94) <-> Durotar   (186, 94) <-> Western Tirisfal   (104, 204) <-> The Giant's Hall   (152, 48) <-> The Walnut
"""
from tools import snowglobe_kit as D
from tools.snowglobe_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/snow_globe/baked_globe"
NAME, REGION = "The Glass Vale", D.REGION
W, H = 208, 216
SHELF, NUT = "The Giant's Hall", "The Walnut Shell"
DOORS = {(22, 94): ("Durotar", (30, 95)), (186, 94): ("Western Tirisfal", (178, 95)), (104, 204): (SHELF, (104, 196)), (152, 48): (NUT, (152, 55))}
CAVES = {(22, 94): ("ent_gate_snow_logs", 7, 7), (186, 94): ("ent_gate_snow_logs", 7, 7), (104, 204): ("ent_door_stairs_down", 7, 7), (152, 48): ("ent_hollow_tree", 8, 8)}
START = (30, 95)
SHEET = D.snow()
S = Shapes(W, H, 1009)
CX, CY = 104, 94
VALE = S.poly([(8, 88), (14, 70), (30, 62), (26, 44), (40, 30), (62, 34), (78, 20), (96, 24), (100, 8), (116, 6), (122, 22), (142, 12), (166, 20), (174, 40), (196, 48), (200, 72), (190, 86), (200, 98), (198, 122), (182, 134), (190, 156), (178, 184), (158, 192), (146, 172), (128, 164), (84, 166), (66, 176), (56, 196), (32, 190), (20, 166), (28, 146), (14, 130), (18, 108), (8, 102)], 2.2, True, seed=3)
SNOW = VALE.grow(-5)
RIM = VALE - SNOW
STAIR = S.poly([(90, 162), (120, 162), (122, 176), (136, 180), (142, 194), (134, 212), (74, 212), (66, 196), (72, 181), (88, 176)], 0.8, 4, seed=4)
PLATE = S.rect(78, 185, 130, 194, 0.4, 4)
LAND = VALE + STAIR
DARK = S.rect(-20, -20, W + 20, H + 20) - LAND
YARD = S.ell(CX, CY, 17, 11, 0, 1.4, 5)
CRAGS = S.many([S.ell(152, 44, 11, 5, 0, 1.2, 7) - S.rect(147, 45, 157, 58, 0.3, 8), S.ell(74, 46, 8, 4, 0.3, 1.2, 9), S.ell(176, 88 + 26, 5, 8, 0, 1.2, 10), S.ell(40, 108, 5, 6, 0, 1.2, 11), S.ell(122, 148, 9, 4, 0, 1.2, 12)])

ROADS = {
    "west": ([(28, 95), (44, 92), (60, 98), (78, 96), (CX, CY)], 1.7), "east": ([(180, 95), (162, 98), (146, 92), (128, 96), (CX, CY)], 1.7),
    "north": ([(CX, CY), (102, 78), (108, 60), (102, 44), (106, 26), (106, 16)], 1.5), "south": ([(CX, CY), (106, 112), (100, 132), (106, 152), (104, 178), (104, 198)], 1.9),
    "hill": ([(128, 94), (136, 80), (146, 72), (152, 60), (152, 55)], 1.4), "pines": ([(78, 95), (68, 82), (56, 72), (48, 60)], 1.3), "pond": ([(100, 128), (86, 130), (72, 126), (62, 132), (50, 126)], 1.4),
    "drifts": ([(106, 114), (124, 118), (140, 126), (152, 136), (160, 128), (164, 100)], 1.4), "southwest": ([(50, 126), (40, 140), (38, 158), (46, 170)], 1.2), "southeast": ([(152, 136), (164, 150), (172, 164), (164, 176)], 1.2), "crates": ([(108, 60), (120, 62), (134, 60)], 1.2)}
POND = S.ell(62, 118, 13, 8, 0.2, 1.6, 6) + S.ell(74, 122, 6, 4, 0, 1.0, 16)
RILL = S.stroke([(150, 164), (146, 148), (136, 142), (132, 130)], [1.4, 1.2, 1.0, 0.6], 0.4, seed=17)
WOODS = S.many([S.ell(52, 54, 13, 9, 0.3, 1.8, 20), S.ell(36, 74, 6, 9, 0, 1.6, 28), S.ell(84, 32, 9, 5, 0, 1.4, 21), S.ell(130, 32, 9, 5, 0, 1.4, 22), S.ell(176, 66, 7, 9, 0, 1.4, 23), S.ell(170, 122, 7, 8, 0, 1.4, 24), S.ell(76, 154, 10, 5, 0, 1.4, 25), S.ell(150, 152, 8, 4, 0, 1.4, 26), S.ell(82, 68, 6, 5, 0, 1.2, 27), S.ell(126, 78, 5, 4, 0, 1.2, 29), S.ell(42, 138, 6, 5, 0, 1.2, 30), S.ell(40, 176, 9, 7, 0, 1.4, 31), S.ell(170, 176, 8, 6, 0, 1.4, 32), S.ell(152, 24, 8, 4, 0, 1.4, 33), S.ell(38, 40, 6, 4, 0, 1.2, 34)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=DARK, water=POND + RILL, water_deep=3.0, wood=WOODS, clear=YARD.grow(3) + STAIR, rock=CRAGS)
CLEARINGS = [(30, 95, 7, 6), (178, 95, 7, 6), (104, 196, 10, 7), (152, 55, 8, 6), (CX, CY, 18, 12)]
BLUEBELL_PATCHES = []
TRODDEN = [(CX, CY, 12, 7)]
LIFT, TINT = (1.02, 1.06), (0.98, 1.0, 1.03)
NPC_POSITIONS = {"sgl_innkeeper": (97, 88), "sgl_shop": (113, 89), "sgl_smith": (118, 96), "sgl_mayor": (104, 91), "sgl_baker": (92, 95), "sgl_broom": (108, 100), "sgl_toys": (98, 101), "sgl_post": (115, 102), "sgl_glass": (102, 105), "sgl_choir": (109, 84)}
SUBZONES = [("Little Flurry", 84, 80, 42, 32, None), ("The Giant's Stair", 40, 172, 128, 42, None), ("The Pines", 28, 36, 48, 46, None), ("The Hill", 132, 34, 46, 42, None), ("The Pond", 30, 104, 52, 50, None), ("The Deep Drifts", 126, 108, 54, 50, None), ("The Top of the Glass", 78, 4, 52, 54, None)]
NO_TREES = [(30, 95, 11, 9), (178, 95, 11, 9), (104, 192, 60, 22), (152, 54, 10, 10), (CX, CY, 24, 16)]
CHEST_SPOTS = [(48, 98), (160, 101), (44, 172), (166, 178), (110, 18), (62, 134), (150, 140), (120, 62)]


def dress(L):
    # ---- Little Flurry
    K.put(L, [("fe_cabin", 95, 85, 8), ("fe_small_cabin", 114, 86, 7), ("cs_patched_cottage", 88, 98, 8), ("fe_small_cabin", 121, 101, 7), ("ps_snow_pines", 104, 98, 9)], road_ok=True, nudge=5)
    K.put(L, [("gs_lantern_post", 99, 95, 5), ("gs_lantern_post", 110, 95, 5), ("tau_cook_fire", 106, 103, 4), ("ip_bench", 101, 100, 3), ("ip_barrel_stack", 118, 91, 3), ("cs_log_sledge", 92, 104, 3), ("goods_table", 113, 93, 3), ("sn_streamers", 104, 86, 5)], nudge=4)
    # ---- the old giant's things: the glass comes down in the north, and it's the first thing that you see from the town
    K.put(L, [("ps_glacier_seracs", 88, 16, 9), ("ps_glacier_seracs", 124, 16, 9), ("ps_frozen_waterfall", 106, 12, 11), ("ps_crystal_wardstone", 96, 30, 6), ("ps_crystal_wardstone", 118, 30, 6)], nudge=4)
    K.put(L, [("ps_glacier_seracs", 20, 84, 8), ("ps_glacier_seracs", 186, 82, 8), ("ps_glacier_seracs", 184, 118, 7), ("ps_glacier_seracs", 28, 122, 7), ("ps_glacier_seracs", 156, 156, 6), ("ps_glacier_seracs", 50, 150, 6), ("ps_crystal_wardstone", 88, 178, 7), ("ps_crystal_wardstone", 122, 178, 7), ("ps_stone_hearth", 78, 204, 5), ("ps_stone_hearth", 130, 204, 5), ("ps_glacier_seracs", 48, 188, 7), ("ps_glacier_seracs", 168, 188, 7), ("ps_frozen_waterfall", 188, 60, 8), ("ps_frozen_waterfall", 28, 60, 8)], nudge=5)
    # ---- round about
    K.put(L, [("fe_woodpile", 52, 78, 3), ("cs_log_sledge", 146, 68, 3), ("ps_ice_hole", 62, 118, 3), ("stv_rowboat", 76, 128, 4), ("ps_snow_boulder", 140, 124, 3), ("ps_snow_boulder", 160, 132, 3), ("fe_small_cabin", 158, 70, 6), ("ek_signpost", 104, 158, 4), ("ps_snow_boulder", 122, 24, 3), ("ek_signpost", 104, 44, 4), ("fe_small_cabin", 48, 130, 6), ("gs_lantern_post", 104, 68, 5), ("gs_lantern_post", 104, 122, 5), ("gs_lantern_post", 60, 94, 5), ("gs_lantern_post", 146, 96, 5)], nudge=5)


dress_module(globals(), SPEC, rock_h=2.0, chasm_d=4.0, dark=0.0,
             floor=[("dark", ("cold_lands/ground/cl_stone_frost.png", 0.42, 0.8, (0.86, 0.96, 1.16)), DARK)],
             ground=[("glass", D.GLASS, RIM, 5.0, 0.6, True), ("plate", (D.SK + "ae_marble_bronze.png", 0.95, 0.7, (1.06, 1.0, 0.86)), PLATE, 6.0, 0.2, True), ("stair", D.STAIR, STAIR - VALE - PLATE, 9.0, 0.3, True)],
             glows=[(RIM, (190, 226, 255), 4.0, 0.22), (S.many([S.ell(x, y, 1, 1) for x, y in ((99, 94), (110, 94), (106, 103), (104, 67), (104, 121))]), (255, 200, 120), 8.0, 0.45)])
K.install(globals(), SPEC, "There's a valley here, with a village in it, and there's smoke going up, and it's snowing, very gently, straight down. Then you notice that it's snowing straight up, over there. There's ice at the end of every path, as high as a cliff, and it's glass. A long way overhead there's a fire burning, and it's upside down, and it's the size of a town.", 10017, D.TREES, [], spacing=70.0, grove_keep=0.0)
