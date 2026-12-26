"""
Hand-built The Salt Mirror (236x204), level 33-35, in the sky off the west of Caelora (docs/old_light_brief.md, 26 Dec 2026).

THE PLACE. The Salar de Uyuni came down here in one piece: a white floor as flat as a table with an inch of water on it, and a hill in the middle covered in cactus a thousand years old. By rights it ought to hold the sky that's over it.
It doesn't. You look down, and it's night, and those are the stars that you used to have.

    THE DRAWING. A great white plate with a bite out of the east side. The mirror lies on it in one long bent sheet, and Fish Island swims in the middle of the sheet with its nose to the north-west.

    Saltholm ............. the south-east (176,140): the town, all of it built out of salt        The Rim Road ........ the far south-east (212,176): the bridge to the Stonefallen
    The Cones ............ the east (170,84): the salt workings         The Polygons ....... the north-east (164,38)
    Fish Island .......... the middle (104,92)          The Standing Water .. all round it: the mirror
    The Hard Pan ......... the north-west (48,48): where they're cutting      The Long White ...... the south-west (54,150): out to the Red Lagoon

HARD CONTRACTS (world/homebrew_zones.py)
  (222, 180) <-> The Stonefallen   (12, 180) <-> The Red Lagoon   (46, 30) <-> The Cut   (110, 86) <-> The Old Shore
"""
from tools import old_light_kit as D
from tools.old_light_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/old_light/baked_mirror"
NAME, REGION = "The Salt Mirror", D.REGION
W, H = 236, 204
LAGOON, CUT, SHORE = "The Red Lagoon", "The Cut", "The Old Shore"
DOORS = {(222, 180): ("The Stonefallen", (214, 180)), (12, 180): (LAGOON, (20, 178)), (46, 30): (CUT, (46, 38)), (110, 86): (SHORE, (110, 93))}
CAVES = {(222, 180): ("ent_gate_rope_bridge", 7, 7), (12, 180): ("ent_gate_rope_bridge", 7, 7), (46, 30): ("ent_sinkhole_stairs", 9, 7), (110, 86): ("ent_sinkhole_stairs", 7, 6)}
START = (214, 180)
SHEET = D.salt()
S = Shapes(W, H, 911)
PLATE = S.poly([(10, 92), (16, 54), (34, 24), (66, 10), (108, 14), (146, 8), (182, 18), (200, 40), (190, 58), (172, 66), (178, 76), (204, 84), (220, 108), (216, 134), (226, 156), (222, 176), (196, 190), (160, 186), (126, 194), (88, 188), (54, 194), (26, 184), (12, 160), (18, 126)], 2.6, True, seed=1)
LAND = PLATE + S.rect(6, 173, 30, 187, 0.4, 2) + S.rect(204, 173, 230, 187, 0.4, 3)
AIR = S.rect(-20, -20, W + 20, H + 20) - LAND
#: the mirror: one sheet of standing water, bent round Fish Island, an inch deep and as hard as a floor
SHEET_OF_WATER = S.poly([(62, 112), (58, 84), (72, 62), (98, 48), (126, 50), (142, 66), (146, 92), (138, 118), (150, 136), (142, 158), (118, 168), (98, 158), (90, 140), (72, 132)], 3.0, True, seed=4)
SMALL = S.many([S.ell(34, 128, 12, 7, 0.3, 1.6, 5), S.ell(196, 118, 9, 6, 0, 1.4, 6), S.ell(150, 32, 13, 6, -0.2, 1.6, 7), S.ell(60, 168, 10, 5, 0, 1.2, 8), S.ell(26, 74, 7, 9, 0.2, 1.2, 9)])
#: Fish Island: nose to the north-west, a tail with a fork in it, and the hill along its back
FISH = S.many([S.ell(104, 92, 24, 13, 0.42, 1.2, 10), S.poly([(120, 98), (138, 100), (132, 108), (134, 118), (118, 108)], 0.8, seed=11)])
WATER = (SHEET_OF_WATER - FISH) + SMALL
CONES = [(152 + 11 * i + (4 if j % 2 else 0), 76 + 9 * j) for j in range(4) for i in range(5) if (i, j) not in ((4, 0), (0, 3), (3, 2))]
YARD = S.ell(176, 140, 21, 13, 0, 1.2, 12)
ROCK = S.many([S.ell(94, 86, 9, 4, 0.42, 1.0, 13), S.ell(110, 82, 7, 3, 0, 0.8, 14), S.ell(62, 28, 6, 3, 0, 0.8, 15)]) - S.rect(105, 83, 116, 98, 0.3, 16)
ROADS = {"in": ([(224, 180), (204, 172), (186, 156), (176, 142)], 2.6), "cones": ([(178, 132), (182, 112), (176, 92), (168, 66), (158, 48)], 2.2), "west": ([(168, 148), (152, 172), (118, 180), (84, 176), (50, 172), (14, 180)], 2.4), "north": ([(158, 48), (128, 32), (92, 30), (62, 40), (46, 44)], 2.2), "island": ([(152, 128), (134, 112), (120, 104)], 1.6), "back": ([(46, 46), (38, 70), (40, 100), (52, 130), (54, 168)], 2.0)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=AIR, clear=YARD.grow(4), rock=ROCK)
CLEARINGS = [(214, 180, 9, 7), (20, 178, 9, 7), (46, 39, 10, 7), (110, 94, 7, 5), (176, 140, 25, 16)]
BLUEBELL_PATCHES = []
TRODDEN = [(176, 140, 16, 9)]
LIFT, TINT = (1.02, 1.06), (1.0, 1.0, 1.01)
NPC_POSITIONS = {"oll_innkeeper": (166, 134), "oll_shop": (190, 134), "oll_smith": (194, 146), "oll_salter": (178, 126), "oll_mokra": (152, 146), "oll_warden": (164, 146), "oll_june": (156, 134), "oll_purser": (180, 148), "oll_cook": (172, 146), "oll_photo": (186, 142), "oll_herbs": (168, 154)}
SUBZONES = [("Saltholm", 152, 124, 48, 34, None), ("The Rim Road", 194, 152, 36, 38, None), ("The Cones", 146, 66, 58, 46, None), ("The Polygons", 130, 8, 74, 50, None), ("Fish Island", 78, 74, 62, 46, None), ("The Standing Water", 56, 46, 94, 124, None), ("The Hard Pan", 12, 10, 76, 72, None), ("The Long White", 8, 120, 86, 74, None)]
NO_TREES = [(214, 180, 12, 9), (20, 178, 12, 9), (46, 38, 12, 9), (104, 108, 50, 64), (176, 140, 28, 18)]
CHEST_SPOTS = [(92, 102), (130, 110), (196, 98), (186, 30), (72, 20), (24, 100), (34, 160), (110, 184), (210, 150)]


def dress(L):
    # ---- Saltholm: it's all salt, down to the beds
    K.put(L, [("ol_home_salt_4", 164, 128, 10), ("ol_home_salt_2", 190, 128, 9), ("ol_home_salt_1", 200, 142, 8), ("ol_home_salt_3", 154, 140, 9), ("ol_home_salt_1", 162, 158, 8), ("ol_home_salt_2", 186, 160, 9)], road_ok=True, nudge=5)
    K.put(L, [("si_salt_stack", 178, 122, 4), ("si_salt_sledge", 184, 124, 4), ("si_salt_stack", 206, 148, 4), ("goods_table", 188, 138, 3), ("dw_salt_barrel", 194, 138, 3), ("campfire_ring", 174, 150, 3), ("ip_bench", 168, 140, 3), ("ip_bench", 150, 150, 3), ("gs_lantern_post", 168, 146, 5), ("gs_lantern_post", 184, 146, 5), ("tau_drying_rack", 176, 158, 4), ("ek_signpost", 202, 168, 4)], nudge=5)
    # ---- the Cones: raked up in heaps to dry, and never twice in the same row
    K.put(L, [("ds_salt_pinnacles", x, y, 4 if (x + y) % 3 else 3) for x, y in CONES], nudge=3)
    K.put(L, [("si_salt_sledge", 158, 108, 4), ("si_salt_stack", 200, 88, 4), ("si_salt_stack", 196, 104, 4), ("cs_wheelbarrow", 170, 72, 3), ("sn_drying_rack", 188, 110, 4)], nudge=5)
    # ---- the Polygons, and the way round to the Hard Pan
    K.put(L, [("cs_lens_telescope", 142, 38, 4), ("sn_cairn", 176, 26, 3), ("sn_cairn", 116, 26, 3), ("ds_salt_pinnacles", 188, 44, 5), ("ds_salt_pinnacles", 104, 20, 4), ("ek_signpost", 84, 34, 4)], nudge=5)
    # ---- where they're cutting
    K.put(L, [("dw_canvas_tent", 30, 42, 6), ("dw_canvas_tent", 66, 48, 6), ("dw_canvas_tent", 30, 58, 6), ("si_salt_stack", 56, 32, 4), ("si_salt_stack", 36, 34, 4), ("si_salt_sledge", 58, 40, 4), ("ip_crates", 38, 50, 3), ("ip_barrel_stack", 60, 54, 3), ("campfire_ring", 44, 58, 3), ("sn_pulley_hoist", 38, 26, 6), ("gs_lantern_post", 52, 46, 5), ("sn_plank_stack", 72, 40, 3)], nudge=5)
    # ---- Fish Island, and the Long White
    K.put(L, [("sn_saguaro", x, y, h) for x, y, h in ((86, 88, 7), (91, 94, 8), (97, 98, 7), (88, 96, 6), (102, 96, 8), (96, 104, 6), (108, 100, 7), (114, 98, 8), (118, 102, 6), (104, 104, 7), (122, 106, 7), (128, 104, 6), (98, 80, 6), (118, 90, 7), (124, 96, 6), (84, 82, 5))], nudge=3)
    K.put(L, [("barrens_cactus", x, y, 4) for x, y in ((93, 100), (106, 106), (112, 104), (100, 90), (126, 110), (116, 94))] + [("sn_barrel_cactus", x, y, 2) for x, y in ((90, 91), (101, 101), (110, 96), (121, 99), (130, 109))], nudge=3)
    K.put(L, [("sn_cairn", 86, 82, 4), ("ip_bench", 124, 98, 3), ("dw_canvas_tent", 118, 112, 5), ("campfire_ring", 126, 112, 2)], nudge=4)
    K.put(L, [("sn_cairn", 40, 150, 4), ("sn_cairn", 74, 180, 3), ("sn_cairn", 100, 182, 3), ("ip_bench", 46, 126, 3), ("sn_rib_bones", 26, 146, 4), ("ds_salt_pinnacles", 84, 162, 4), ("ds_salt_pinnacles", 22, 112, 4), ("ek_signpost", 32, 172, 4)], nudge=5)


dress_module(globals(), SPEC, rock_h=1.4, chasm_d=5.0, dark=0.0,
             floor=[("sky", ("slack_tide/far_sky.png", 1.1, 0.9, (1.02, 0.98, 1.02)), AIR)],
             ground=[("edge", D.EDGE, WATER.grow(1.6), 8.0, 1.6, True), ("mirror", D.MIRROR, WATER, 9.0, 0.8, True), ("island", (D.tex(D.SN, "sn_dust_pebbles"), 0.98, 0.8, (1.0, 0.98, 0.94)), FISH, 10.0, 1.0, True), ("scrub", (D.tex(D.AS, "asp_grass_dry"), 1.0, 0.8, (1.0, 1.0, 0.92)), FISH.grow(-4), 6.0, 2.2),
                     ("yard", (D.tex(D.SF, "sf_salt_gravel"), 1.08, 0.6, (1.02, 1.0, 0.97)), YARD, 8.0, 1.4, True)],
             glows=[(S.many([S.ell(168, 146, 1, 1), S.ell(184, 146, 1, 1)]), (255, 200, 120), 6.0, 0.22)])
K.install(globals(), SPEC, "It's white, and it's flat, all the way out to the edge of the sky. There's an inch of water on it, and there isn't a breath of wind. You look down to see where you're putting your feet, and it's night down there, and it's full of stars, and you know them.", 9111, D.CACTUS, D.SALT_CLUTTER, spacing=9, grove_keep=0.45)
