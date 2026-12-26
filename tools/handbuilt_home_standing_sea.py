"""
Hand-built The Standing Sea (228x200), level 36-39 (docs/standing_sea_brief.md, 25 Dec 2026).

THE PLACE. It's the back of the wave. It's a hill made of water, and it stopped, so you can walk on it. You go up the long green slope from the pier, and round by the east, and there's a crest along the top of it with the foam still
standing up, and then it drops away. There are ships in it, and there are fish, and there's a whale who was halfway through a jump.

    The Long Swell ....... along the bottom (100,172): the way up from the pier      The Back of It ...... the east (200,110): the way to Arathi
    The Shoulder ......... the north-east (180,46)       The Curl ............ the crest (120,28)          The Fingers ........ the broken end of it, in the west (64,56)
    The Hollow ........... the middle (110,100), where you can see right down        Dry Dock ............. the camp, on a ship that's stuck in it (60,166)

HARD CONTRACTS (world/homebrew_zones.py)
  (10, 168) <-> Under the Wave   (220, 160) <-> Arathi East   (150, 26) <-> The Big One   (200, 74) <-> The Breathing Cave
"""
from tools import standingsea_kit as D
from tools.standingsea_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/standing_sea/baked_wave"
NAME, REGION = "The Standing Sea", D.REGION
W, H = 228, 200
UNDER, BIG, BOX = "Under the Wave", "The Big One", "The Breathing Cave"
DOORS = {(10, 168): (UNDER, (17, 169)), (220, 160): ("Arathi East", (212, 161)), (150, 26): (BIG, (150, 34)), (200, 74): (BOX, (200, 81))}
CAVES = {(10, 168): ("ent_gate_rope_bridge", 7, 7), (220, 160): ("ent_gate_rope_bridge", 7, 7), (150, 26): ("ent_jungle_waterfall_cave", 9, 8), (200, 74): ("ent_sea_cave", 8, 7)}
START = (17, 169)
SHEET = D.water()
S = Shapes(W, H, 953)
WAVE = S.poly([(2, 158), (16, 138), (12, 112), (26, 92), (22, 68), (38, 48), (60, 32), (84, 18), (112, 10), (150, 12), (182, 28), (206, 52), (216, 84), (214, 116), (222, 146), (222, 176), (196, 188), (150, 184), (110, 192), (60, 188), (20, 190), (4, 182)], 3.0, True, seed=1)
TEARS = S.stroke([(52, 76), (74, 90), (96, 92), (118, 82), (140, 74)], [2.0, 6.0, 8.0, 6.0, 2.0], 1.8, seed=11) + S.stroke([(44, 124), (70, 128), (92, 122)], [1.6, 4.0, 1.6], 1.4, seed=12) + S.stroke([(130, 118), (150, 112), (164, 98)], [1.8, 5.0, 1.8], 1.4, seed=13)
LAND = WAVE + S.rect(0, 159, 20, 179, 0.4, 2) + S.rect(208, 151, 236, 171, 0.4, 3)
AIR = S.rect(-20, -20, W + 20, H + 20) - LAND + TEARS
FOAM = S.stroke([(24, 84), (36, 56), (62, 38), (92, 24), (122, 17), (152, 19), (182, 36), (202, 60)], [4, 7, 8, 9, 9, 8, 6, 3], 2.2, seed=4)
DEEP = S.stroke([(30, 172), (100, 170), (160, 158), (194, 124), (192, 84), (166, 46), (130, 32)], [4, 5, 5, 6, 5, 4, 3], 1.6, seed=5)
YARD = S.ell(60, 167, 12, 7, 0, 1.0, 6)
ROADS = {"up": ([(16, 169), (60, 168), (110, 172), (158, 166), (186, 142), (200, 112), (194, 84), (176, 56), (150, 38), (118, 30), (84, 40), (62, 62)], 2.2), "out": ([(168, 162), (196, 162), (214, 161)], 1.9), "west": ([(60, 166), (40, 146), (34, 112), (44, 80), (62, 62)], 1.7), "mid": ([(110, 172), (112, 148), (110, 118), (124, 104), (150, 90), (186, 92)], 1.6)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=AIR, water=None, clear=YARD.grow(3),
                rock=S.many([S.ell(150, 22, 10, 4, 0, 1.0, 7), S.ell(200, 69, 9, 4, 0, 1.0, 8)]) - S.many([S.rect(145, 23, 155, 36, 0.3, 9), S.rect(195, 70, 205, 84, 0.3, 10)]))
CLEARINGS = [(17, 169, 7, 6), (212, 161, 7, 6), (150, 34, 8, 6), (200, 81, 8, 6), (60, 167, 14, 9)]
BLUEBELL_PATCHES = [(100, 180, 7, 3), (206, 130, 5, 4), (128, 158, 5, 3)]
TRODDEN = []
LIFT, TINT = (1.03, 1.08), (0.98, 1.0, 1.02)
NPC_POSITIONS = {}
SUBZONES = [("The Long Swell", 76, 146, 90, 46, None), ("Dry Dock", 38, 152, 40, 36, None), ("The Back of It", 166, 88, 62, 100, None), ("The Shoulder", 150, 30, 64, 56, None), ("The Curl", 84, 6, 66, 48, None), ("The Fingers", 16, 32, 68, 58, None), ("The Hollow", 16, 90, 150, 56, None)]
NO_TREES = [(110, 100, 220, 200)]
CHEST_SPOTS = [(110, 180), (206, 116), (178, 40), (100, 22), (56, 60), (30, 178), (150, 174), (212, 146)]


def dress(L):
    # ---- Dry Dock: a ship that was in the wrong place, and she's quite level
    K.put(L, [("stv_boat_wreck", 54, 162, 7), ("bd_boat_shed", 68, 164, 7)], road_ok=True, nudge=5)
    K.put(L, [("ip_barrel_stack", 50, 172, 3), ("tau_cook_fire", 62, 172, 4), ("ip_crates", 72, 172, 3), ("gs_lantern_post", 58, 175, 5), ("sn_rope_coil", 48, 166, 3), ("stv_fish_net", 74, 168, 3)], nudge=4)
    # ---- what's in it
    K.put(L, [("dh_wrecked_skiff", 112, 164, 5), ("stv_buoy", 90, 162, 3), ("stv_rowboat", 140, 172, 4), ("stv_boat_wreck", 196, 136, 6), ("stv_buoy", 178, 152, 3), ("stv_anchor", 208, 120, 4), ("dh_rowboat", 184, 100, 4), ("fe_clam_basin", 206, 100, 4), ("fe_coral_totem", 180, 66, 5), ("fe_coral_brazier", 160, 44, 4), ("fe_coral_brazier", 140, 44, 4),
              ("ae_skiff_small", 124, 22, 5), ("stv_buoy", 96, 36, 3), ("cv_whale", 146, 134, 14), ("cv_wave_small", 40, 52, 7), ("cv_wave_small", 70, 34, 8), ("cv_wave_small", 172, 28, 7), ("cv_wave_small", 98, 18, 7), ("cv_wave_small", 28, 78, 6), ("cv_splash", 122, 14, 6), ("cv_splash", 54, 38, 5), ("stv_boat_wreck", 92, 142, 7), ("dh_wrecked_skiff", 28, 130, 5), ("dw_bone_heap", 76, 30, 3), ("cv_boat_on_swell", 58, 58, 5), ("stv_ships_bell", 62, 46, 4), ("fe_bone_pile", 100, 24, 3), ("sn_driftwood_salt", 122, 178, 3), ("sn_driftwood_salt", 188, 172, 3)], nudge=5)


dress_module(globals(), SPEC, rock_h=1.8, chasm_d=5.0, dark=0.0,
             floor=[("sky", ("slack_tide/far_sky.png", 1.25, 0.6, (1.12, 1.0, 0.92)), AIR)],
             ground=[("foam", (D.FE + "fe_falls_foam.png", 1.4, 0.3, (1.0, 1.0, 1.04)), FOAM, 6.0, 3.0), ("deep", (D.FE + "fe_sea_deep.png", 1.35, 0.9, (0.96, 1.0, 1.04)), DEEP, 4.0, 5.0), ("yard", D.PLANKS, YARD, 10.0, 0.6, True)],
             glows=[(LAND, (140, 230, 255), 3.0, 0.05), (S.many([S.ell(62, 172, 1, 1), S.ell(58, 176, 1, 1)]), (255, 200, 120), 7.5, 0.4)])
K.install(globals(), SPEC, "It gives, a very little, when you put your foot on it. You can see right down. There's a shoal of fish under you, and they're all turning to the left, and they've been turning to the left for sixty years. There's a man in a hat, and he's got one arm up.", 9517, D.TREES, [], spacing=60.0, grove_keep=0.0)
