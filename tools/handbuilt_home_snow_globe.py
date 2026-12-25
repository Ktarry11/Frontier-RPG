"""
Hand-built The Snow Globe (208x216), level 6-9 (docs/snow_globe_brief.md, Christmas Day 2026).

THE DRAWING. It's a snow globe. There's the glass, all the way round, and there's the wooden stand that it's on, with a brass plate. The lanes in the snow make a snowflake, and the village is in
the middle of it. Every so often somebody picks it up and shakes it.

    Little Flurry ........ the middle (104,94): the town        The Top of the Glass . the north (104,34)       The Pond ............ the south-west (62,128)
    The Pines ............ the north-west (56,64)               The Hill ............. the north-east (152,62)  The Deep Drifts ..... the south-east (148,128)
    The Stand ............ the south (104,196): the way out onto the shelf

HARD CONTRACTS (world/homebrew_zones.py)
  (22, 94) <-> Durotar   (186, 94) <-> Western Tirisfal   (104, 204) <-> The Mantelpiece   (152, 48) <-> The Walnut
"""
import math

from tools import snowglobe_kit as D
from tools.snowglobe_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/snow_globe/baked_globe"
NAME, REGION = "The Snow Globe", D.REGION
W, H = 208, 216
SHELF, NUT = "The Mantelpiece", "The Walnut"
DOORS = {(22, 94): ("Durotar", (30, 95)), (186, 94): ("Western Tirisfal", (178, 95)), (104, 204): (SHELF, (104, 196)), (152, 48): (NUT, (152, 55))}
CAVES = {(22, 94): ("ent_gate_snow_logs", 7, 7), (186, 94): ("ent_gate_snow_logs", 7, 7), (104, 204): ("ent_door_stairs_down", 7, 7), (152, 48): ("ent_hollow_tree", 8, 8)}
START = (30, 95)
SHEET = D.snow()
S = Shapes(W, H, 1009)
CX, CY = 104, 94
GLOBE = S.ell(CX, CY, 92, 88, 0, 0.4, 1)
SNOW = S.ell(CX, CY, 84, 80, 0, 0.4, 2)
RIM = GLOBE - SNOW
STAND = S.poly([(58, 168), (150, 168), (160, 192), (166, 210), (42, 210), (48, 192)], 0.5, 4, seed=3)
PLATE = S.rect(84, 186, 124, 194, 0.4, 4)
LAND = GLOBE + STAND
DARK = S.rect(-20, -20, W + 20, H + 20) - LAND
YARD = S.ell(CX, CY, 15, 10, 0, 1.0, 5)


def _p(deg, r):
    return (round(CX + r * math.cos(math.radians(deg))), round(CY + 0.95 * r * math.sin(math.radians(deg))))


ROADS = {f"arm{d}": ([(CX, CY), _p(d, 66)], 1.7) for d in (30, 90, 150, 210, 270, 330)}
for _d in (30, 90, 150, 210, 270, 330):
    for _r, _l in ((30, 15), (48, 11)):
        for _s in (-1, 1):
            _x, _y = _p(_d, _r)
            ROADS[f"barb{_d}_{_r}_{_s}"] = ([(_x, _y), (round(_x + _l * math.cos(math.radians(_d + 58 * _s))), round(_y + 0.95 * _l * math.sin(math.radians(_d + 58 * _s))))], 1.2)
ROADS["west"], ROADS["east"], ROADS["south"] = ([(28, 95), _p(150, 66)], 1.5), ([(180, 95), _p(30, 66)], 1.5), ([_p(90, 66), (104, 178), (104, 198)], 1.9)
POND = S.ell(62, 118, 9, 6, 0, 1.0, 6)
WOODS = S.many([S.ell(56, 60, 9, 7, 0, 1.4, 20), S.ell(82, 34, 7, 4, 0, 1.2, 21), S.ell(130, 34, 6, 4, 0, 1.2, 22), S.ell(168, 74, 5, 6, 0, 1.2, 23), S.ell(166, 120, 5, 6, 0, 1.2, 24), S.ell(74, 154, 7, 4, 0, 1.2, 25), S.ell(134, 154, 7, 4, 0, 1.2, 26), S.ell(38, 72, 4, 5, 0, 1.0, 27)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=DARK, water=POND, water_deep=2.0, wood=WOODS, clear=YARD.grow(3) + RIM.grow(1) + STAND,
                rock=S.ell(152, 44, 10, 5, 0, 1.0, 7) - S.rect(147, 45, 157, 58, 0.3, 8))
CLEARINGS = [(30, 95, 7, 6), (178, 95, 7, 6), (104, 196, 10, 7), (152, 55, 8, 6), (CX, CY, 18, 12)]
BLUEBELL_PATCHES = []
TRODDEN = [(CX, CY, 12, 7)]
LIFT, TINT = (1.02, 1.06), (0.98, 1.0, 1.03)
NPC_POSITIONS = {"sgl_innkeeper": (97, 88), "sgl_shop": (113, 89), "sgl_smith": (118, 96), "sgl_mayor": (104, 91), "sgl_baker": (92, 95), "sgl_broom": (108, 100), "sgl_toys": (98, 101), "sgl_post": (115, 102), "sgl_glass": (102, 105), "sgl_choir": (109, 84)}
SUBZONES = [("Little Flurry", 84, 80, 42, 32, None), ("The Stand", 40, 172, 128, 42, None), ("The Pines", 28, 36, 48, 46, None), ("The Hill", 132, 34, 46, 42, None), ("The Pond", 30, 104, 52, 50, None), ("The Deep Drifts", 126, 108, 54, 50, None), ("The Top of the Glass", 78, 4, 52, 54, None)]
NO_TREES = [(30, 95, 11, 9), (178, 95, 11, 9), (104, 192, 60, 22), (152, 54, 10, 10), (CX, CY, 24, 16)]
CHEST_SPOTS = [(48, 96), (160, 96), (66, 192), (142, 192), (104, 16), (62, 134), (150, 140), (120, 62)]


def dress(L):
    # ---- Little Flurry
    K.put(L, [("fe_cabin", 95, 85, 8), ("fe_small_cabin", 114, 86, 7), ("cs_patched_cottage", 88, 98, 8), ("fe_small_cabin", 121, 101, 7), ("ps_snow_pines", 104, 98, 9)], road_ok=True, nudge=5)
    K.put(L, [("gs_lantern_post", 99, 95, 5), ("gs_lantern_post", 110, 95, 5), ("tau_cook_fire", 106, 103, 4), ("ip_bench", 101, 100, 3), ("ip_barrel_stack", 118, 91, 3), ("cs_log_sledge", 92, 104, 3), ("goods_table", 113, 93, 3), ("sn_streamers", 104, 86, 5)], nudge=4)
    # ---- round about
    K.put(L, [("fe_woodpile", 52, 78, 3), ("cs_log_sledge", 146, 68, 3), ("ps_ice_hole", 62, 118, 3), ("stv_rowboat", 74, 124, 4), ("ps_snow_boulder", 140, 124, 3), ("ps_snow_boulder", 160, 132, 3), ("fe_small_cabin", 158, 70, 6), ("ek_signpost", 104, 158, 4), ("ps_snow_boulder", 122, 24, 3), ("ek_signpost", 104, 44, 4), ("fe_small_cabin", 48, 126, 6), ("gs_lantern_post", 104, 68, 5), ("gs_lantern_post", 104, 122, 5)], nudge=5)


dress_module(globals(), SPEC, rock_h=2.0, chasm_d=4.0, dark=0.0,
             floor=[("dark", ("deadwind/ground/dw_black_rock.png", 0.5, 0.8, (1.1, 0.96, 0.9)), DARK)],
             ground=[("glass", D.GLASS, RIM, 5.0, 0.6, True), ("plate", (D.SK + "ae_gold_floor.png", 1.05, 0.8, (1.1, 1.0, 0.76)), PLATE, 6.0, 0.2, True), ("stand", D.WOOD, STAND - GLOBE - PLATE, 9.0, 0.3, True)],
             glows=[(RIM, (190, 226, 255), 4.0, 0.22), (S.many([S.ell(x, y, 1, 1) for x, y in ((99, 94), (110, 94), (106, 103), (104, 67), (104, 121))]), (255, 200, 120), 8.0, 0.45)])
K.install(globals(), SPEC, "It's a proper Christmas card of a place. There's smoke going up, and there's a tree with lights on it, and it's snowing, very gently, straight down. Then you notice that it's snowing straight up, over there. A long way overhead, there's the reflection of a window.", 10017, D.TREES, [], spacing=70.0, grove_keep=0.0)
