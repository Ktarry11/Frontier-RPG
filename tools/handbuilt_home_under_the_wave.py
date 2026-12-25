"""
Hand-built Under the Wave (220x196), level 34-37, on the coast off Northern Stranglethorn (docs/standing_sea_brief.md, 25 Dec 2026).

THE DRAWING. It's a fiddle. There's an island with a waist to it, and a long pier for a neck, and four jetties for the pegs. The top half of it's in the shade, because there's a wave over it. It's
as high as a hill, and it's got its top curled over, and it stopped sixty years ago, just before it landed. There's a village underneath. They're called Friday.

    The Button ........... the south (110,176): the way in       The Low Bout ........ the south (110,140), with a pond on either side like the holes in a fiddle
    Friday ............... the waist (110,106): the town         The High Bout ....... the north (110,78), in the shade
    The Neck ............. the pier (110,46)                     The Pegs ............ the four jetties (110,20), and the way up onto the wave

HARD CONTRACTS (world/homebrew_zones.py)
  (110, 188) <-> Northern Stranglethorn   (110, 6) <-> The Standing Sea   (72, 146) <-> The Big Drum
"""
from tools import standingsea_kit as D
from tools.standingsea_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/standing_sea/baked_fiddle"
NAME, REGION = "Under the Wave", D.REGION
W, H = 220, 196
SEA, DRUM = "The Standing Sea", "The Big Drum"
DOORS = {(110, 188): ("Northern Stranglethorn", (110, 180)), (110, 6): (SEA, (110, 13)), (72, 146): (DRUM, (72, 153))}
CAVES = {(110, 188): ("ent_gate_tollgate", 7, 7), (110, 6): ("ent_gate_rope_bridge", 7, 7), (72, 146): ("ent_sea_cave", 8, 7)}
START = (110, 180)
SHEET = D.shore()
S = Shapes(W, H, 941)
_R = [(8, 62), (22, 60), (36, 66), (42, 78), (38, 92), (27, 100), (25, 106), (27, 113), (42, 118), (53, 132), (54, 148), (44, 162), (26, 170), (10, 172)]
BODY = S.poly([(110 + x, y) for x, y in _R] + [(110 - x, y) for x, y in reversed(_R)], 1.6, 8, seed=1)
NECK = S.rect(102, 14, 118, 66, 0.3, 2)
PEGS = S.many([S.rect(84, 20, 104, 28, 0.3, 3), S.rect(116, 26, 138, 34, 0.3, 4), S.rect(82, 36, 104, 44, 0.3, 5), S.rect(116, 42, 136, 50, 0.3, 6)])
SCROLL = S.rect(101, -8, 119, 18, 0.3, 7)
PIN = S.rect(101, 166, 119, 206, 0.6, 8)
LAND = BODY + NECK + PEGS + SCROLL + PIN
WET = S.rect(-20, -20, W + 20, H + 20) - LAND
HOLES = S.stroke([(80, 122), (84, 128), (82, 138), (86, 146)], [1.8, 2.6, 2.6, 1.8], 0.2, seed=9) + S.stroke([(140, 122), (136, 128), (138, 138), (134, 146)], [1.8, 2.6, 2.6, 1.8], 0.2, seed=10)
YARD = S.ell(110, 105, 17, 9, 0, 1.0, 11)
SHADOW = S.poly([(-20, -20), (240, -20), (240, 84), (200, 92), (160, 86), (128, 94), (92, 88), (58, 95), (20, 86), (-20, 92)], 2.0, 8, seed=12)
ROADS = {"board": ([(110, 184), (110, 160), (110, 132), (110, 106), (110, 80), (110, 62)], 2.4), "east": ([(110, 150), (130, 152), (150, 142)], 1.8), "drum": ([(110, 156), (90, 158), (72, 153)], 1.8)}
WOODS = S.many([S.ell(150, 128, 5, 4, 0, 1.2, 20), S.ell(94, 74, 6, 4, 0, 1.2, 21), S.ell(134, 74, 6, 4, 0, 1.2, 22), S.ell(128, 162, 6, 3, 0, 1.0, 23), S.ell(66, 130, 4, 5, 0, 1.0, 24)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 110, 188, 9, 10), ("ell", 110, 6, 9, 9)], fords=[], thicket=None, chasm=None, water=WET + HOLES, water_deep=2.2, wood=WOODS, clear=YARD.grow(3) + NECK.grow(1) + PEGS.grow(1),
                rock=S.ell(72, 141, 9, 4, 0, 1.0, 25) - S.rect(67, 142, 77, 156, 0.3, 26))
CLEARINGS = [(110, 180, 8, 8), (110, 13, 8, 7), (72, 153, 8, 6), (110, 105, 20, 12)]
BLUEBELL_PATCHES = [(140, 156, 6, 4), (84, 164, 5, 3)]
TRODDEN = [(110, 105, 15, 7)]
LIFT, TINT = (1.03, 1.08), (1.0, 1.0, 1.0)
NPC_POSITIONS = {"stw_innkeeper": (104, 98), "stw_shop": (118, 99), "stw_smith": (124, 107), "stw_fiddle": (108, 104), "stw_squeeze": (97, 104), "stw_tikk": (114, 111), "stw_mayor": (101, 110), "stw_cook": (120, 113), "stw_window": (94, 110), "stw_clock": (113, 95), "stw_priest": (106, 114)}
SUBZONES = [("Friday", 82, 92, 56, 28, None), ("The Button", 90, 164, 40, 32, None), ("The Low Bout", 54, 118, 112, 48, None), ("The High Bout", 66, 58, 88, 36, None), ("The Neck", 96, 48, 28, 14, None), ("The Pegs", 78, 0, 64, 50, None)]
NO_TREES = [(110, 180, 11, 12), (110, 13, 30, 20), (110, 45, 30, 20), (72, 152, 10, 9), (110, 105, 22, 13)]
CHEST_SPOTS = [(150, 150), (62, 140), (88, 24), (134, 46), (142, 82), (78, 80), (96, 166), (132, 130)]


def dress(L):
    # ---- Friday: they've got their backs to it
    K.put(L, [("bd_dock_house", 98, 96, 9), ("bd_boat_shed", 122, 97, 7), ("cs_patched_cottage", 128, 113, 8), ("bd_boat_shed", 94, 116, 7)], road_ok=True, nudge=5)
    K.put(L, [("cv_rain_drum", 111, 100, 3), ("ip_bench", 104, 107, 3), ("ip_chair", 116, 104, 2), ("ip_chair", 119, 104, 2), ("gs_lantern_post", 101, 101, 5), ("gs_lantern_post", 121, 103, 5), ("sn_streamers", 110, 97, 5), ("tau_cook_fire", 117, 115, 4), ("goods_table", 124, 104, 3), ("ip_barrel_stack", 90, 106, 3), ("stv_fish_net", 131, 105, 3), ("dm_harp", 107, 101, 4)], nudge=4)
    # ---- the Low Bout
    K.put(L, [("stv_boat_wreck", 144, 134, 5), ("stv_rowboat", 156, 146, 4), ("pw_drying_net", 126, 146, 4), ("stv_anchor", 96, 144, 4), ("ek_signpost", 114, 168, 4), ("stv_ships_bell", 104, 128, 4), ("dh_wrecked_skiff", 62, 146, 5), ("fe_tide_pool", 118, 128, 3)], nudge=5)
    # ---- the High Bout: nobody's lived up here since it stopped
    K.put(L, [("fe_small_cabin", 88, 72, 7), ("fe_cabin", 132, 80, 8), ("dh_rowboat", 78, 84, 4), ("sn_plank_stack", 122, 72, 3), ("stv_buoy", 146, 88, 3), ("ip_bench", 100, 80, 3)], road_ok=True, nudge=5)
    # ---- the Neck and the Pegs
    K.put(L, [("stv_dock_winch", 88, 23, 4), ("ae_skiff_small", 132, 29, 5), ("stv_barrel_stack", 86, 40, 3), ("sn_rope_coil", 130, 45, 3), ("gs_lantern_post", 104, 56, 5), ("gs_lantern_post", 116, 38, 5), ("gs_lantern_post", 104, 20, 5), ("cs_lens_telescope", 92, 24, 4)], nudge=4)


dress_module(globals(), SPEC, rock_h=2.0, dark=0.0,
             ground=[("yard", (D.PL + "pl_pebble_beach.png", 1.2, 0.6, (1.02, 1.0, 0.96)), YARD, 9.0, 1.2, True), ("planks", D.PLANKS, NECK + PEGS + SCROLL, 11.0, 0.3, True)],
             shades=[(SHADOW, (0.62, 0.80, 0.86), 2.5)],
             glows=[(S.many([S.ell(x, y, 1, 1) for x, y in ((101, 102), (121, 104), (117, 115), (104, 57), (116, 39), (104, 21), (110, 99))]), (255, 200, 120), 7.5, 0.4)])
K.install(globals(), SPEC, "It's a nice little village. There's washing out, and there's a cat. It's only that it's gone a bit dark. You look up. It's green, and it's as high as a hill, and you can see fish in it. It's leaning over. It isn't moving at all.", 9417, D.TREES, D.CLUTTER, spacing=10.0, grove_keep=0.5)
