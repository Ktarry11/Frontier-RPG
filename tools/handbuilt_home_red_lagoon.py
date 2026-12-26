"""
Hand-built The Red Lagoon (232x212), level 35-37, in the sky off the west of Caelora (docs/old_light_brief.md, 26 Dec 2026).

THE PLACE. The high desert that sits above the salt, back in Bolivia: Laguna Colorada, the geysers that only go off at sunrise, the stone tree, and the dishes on the hill. The lake's red, and it's nothing to do with blood. It's what grows
in it. It's the only thing up here that anybody eats, and the ones who eat it have turned the same color.

    THE DRAWING. A bird asleep on one leg: the lagoon's the body, in the middle, and the white shore's its wing, and the land goes in under it at the bottom on one long narrow leg, down to the March.

    The Stair ............ the north-east (204,20): down from the Salt Mirror      The Dishes ........... the north (120,34)
    The Red Lagoon ....... the middle (104,104)      The Borax Shore ...... the east side of the water (152,108)
    Morning Ground ....... the west (36,84): the geysers      The Stone Tree ....... the south-east (176,144)
    The Bofedal .......... the south-west (56,152): the wet meadow, where the herd is      The Leg ............. the south (108,192): out to the Veyrward March

HARD CONTRACTS (world/homebrew_zones.py)
  (204, 8) <-> The Salt Mirror   (108, 204) <-> The Veyrward March   (26, 66) <-> The Morning Sun
"""
from tools import old_light_kit as D
from tools.old_light_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/old_light/baked_lagoon"
NAME, REGION = "The Red Lagoon", D.REGION
W, H = 232, 212
SALT, SUN = "The Salt Mirror", "The Morning Sun"
DOORS = {(204, 8): (SALT, (204, 17)), (108, 204): ("The Veyrward March", (108, 196)), (26, 66): (SUN, (26, 74))}
CAVES = {(204, 8): ("ent_gate_sandstone", 7, 7), (108, 204): ("ent_gate_rope_bridge", 7, 7), (26, 66): ("ent_gate_sandstone", 8, 8)}
START = (204, 17)
SHEET = D.puna()
S = Shapes(W, H, 919)
BODY = S.poly([(12, 60), (22, 38), (48, 26), (76, 14), (112, 8), (150, 14), (188, 6), (216, 12), (222, 34), (206, 58), (214, 88), (208, 122), (198, 150), (170, 168), (134, 168), (122, 180), (94, 180), (84, 170), (52, 176), (26, 160), (18, 128), (8, 96)], 2.8, True, seed=1)
LEG = S.stroke([(110, 170), (104, 186), (108, 206)], [16, 11, 8], 1.0, seed=2)
LAND = BODY + LEG + S.rect(196, 2, 212, 20, 0.4, 3)
AIR = S.rect(-20, -20, W + 20, H + 20) - LAND
LAKE = S.poly([(62, 96), (70, 74), (92, 62), (120, 62), (142, 74), (148, 94), (142, 118), (124, 132), (98, 136), (78, 126), (64, 114)], 3.0, True, seed=4)
#: borax islands: white, and low, and covered in birds
ISLETS = S.many([S.ell(94, 92, 9, 5, 0.3, 1.2, 5), S.ell(120, 108, 7, 4, -0.2, 1.2, 6), S.ell(108, 80, 5, 3, 0, 0.8, 7)])
SPITS = S.many([S.stroke([(146, 84), (132, 88), (120, 84), (108, 80), (96, 90)], [3.4, 2.8, 2.4, 2.4, 2.4], 0.5, seed=8), S.stroke([(80, 126), (92, 118), (106, 114), (120, 108)], [3.4, 2.8, 2.4, 2.4], 0.5, seed=9)])
POOLS = S.many([S.ell(48, 150, 9, 4, 0.2, 1.4, 10), S.ell(66, 158, 6, 3, 0, 1.0, 11), S.ell(40, 162, 5, 3, 0, 0.8, 12)])
WATER = (LAKE - ISLETS - SPITS) + POOLS
SHORE = LAKE.grow(8) - LAKE + ISLETS + SPITS
STEAM = S.many([S.ell(36, 86, 17, 14, 0, 2.4, 13), S.ell(28, 108, 9, 8, 0, 1.6, 14)])
MEADOW = S.ell(54, 154, 24, 14, 0.1, 2.4, 15)
PAD = S.ell(120, 32, 23, 11, 0, 1.0, 16)
ROCK = S.many([S.ell(178, 60, 9, 6, 0.4, 1.6, 17), S.ell(166, 38, 6, 4, 0, 1.0, 18), S.ell(74, 40, 8, 5, -0.3, 1.4, 19), S.ell(192, 106, 6, 8, 0, 1.4, 20), S.ell(150, 152, 7, 4, 0.2, 1.0, 21), S.ell(26, 62, 9, 5, 0, 1.0, 22), S.ell(24, 138, 5, 6, 0, 1.0, 23)]) - S.rect(21, 63, 31, 78, 0.3, 24)
ROADS = {"down": ([(204, 14), (198, 36), (190, 78), (176, 104), (174, 134), (150, 164), (118, 176), (106, 190), (108, 206)], 2.4), "dishes": ([(198, 34), (168, 24), (142, 32), (120, 36), (92, 42), (60, 54), (40, 74)], 2.2), "west": ([(38, 80), (44, 108), (44, 132), (72, 152), (98, 162), (114, 174)], 2.0)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=AIR, water=WATER, water_deep=3.2,
                clear=PAD.grow(3) + SHORE, rock=ROCK)
CLEARINGS = [(204, 17, 9, 7), (108, 196, 8, 6), (26, 75, 9, 6), (120, 34, 24, 12), (176, 142, 10, 7)]
BLUEBELL_PATCHES = [(180, 160, 8, 4), (90, 22, 8, 4), (208, 48, 6, 6)]
TRODDEN = [(120, 36, 16, 6)]
LIFT, TINT = (1.02, 1.06), (1.0, 1.0, 1.0)
NPC_POSITIONS = {"oll_astronomer": (128, 40), "oll_tech": (108, 40), "oll_herder": (70, 146), "oll_baths": (46, 98)}
SUBZONES = [("The Stair", 184, 2, 38, 44, None), ("The Dishes", 86, 8, 66, 42, None), ("The Water's Edge", 56, 54, 92, 90, None), ("The Borax Shore", 148, 66, 36, 60, None), ("Morning Ground", 8, 50, 50, 74, None), ("The Stone Tree", 156, 126, 52, 44, None), ("The Bofedal", 18, 126, 64, 52, None), ("The Leg", 84, 160, 52, 50, None)]
NO_TREES = [(204, 17, 12, 9), (108, 198, 12, 10), (26, 76, 12, 8), (120, 34, 28, 15), (176, 142, 12, 9)]
CHEST_SPOTS = [(216, 24), (70, 28), (94, 92), (156, 92), (18, 104), (198, 148), (30, 166), (100, 176), (166, 60)]


def dress(L):
    # ---- the Dishes: they moved a telescope with a town under it, and the town didn't come
    K.put(L, [("ae_observatory", 120, 24, 13), ("cs_branch_observatory", 98, 26, 10), ("cs_branch_observatory", 142, 24, 10), ("ev_home_dome_hut", 134, 34, 7)], road_ok=True, nudge=5)
    K.put(L, [("cs_lens_telescope", 112, 34, 4), ("ip_desk", 126, 36, 3), ("ip_crates", 104, 36, 3), ("ip_barrel_stack", 140, 40, 3), ("gs_lantern_post", 116, 40, 5), ("cs_lens_telescope", 150, 30, 4)], nudge=5)
    # ---- the Stone Tree: the wind's cut it off at the ankle
    K.put(L, [("sn_layered_stack", 176, 136, 9), ("sn_split_stone", 166, 144, 6), ("sn_layered_stack", 188, 148, 5), ("sn_rock_arch", 198, 132, 8), ("sn_split_stone", 160, 134, 5), ("sn_cairn", 180, 150, 3)], nudge=5)
    # ---- Morning Ground
    K.put(L, [("st_steam_vents", 30, 84, 5), ("st_steam_vents", 44, 80, 5), ("st_steam_vents", 38, 92, 5), ("st_steam_vents", 26, 104, 5), ("sk_mist_fountain", 34, 100, 4), ("sk_mist_fountain", 24, 90, 4), ("sk_mist_fountain", 48, 90, 4)], nudge=5)
    K.put(L, [("ip_barrel_stack", 50, 100, 3), ("ip_bench", 42, 102, 3), ("campfire_ring", 52, 94, 2)], nudge=4)
    # ---- the Bofedal
    K.put(L, [("tb_first_tent", 76, 142, 6), ("tau_drying_rack", 66, 142, 4), ("campfire_ring", 72, 152, 3), ("sn_water_trough", 60, 146, 3), ("tau_hitching_post", 80, 150, 3), ("sn_cairn", 36, 146, 3)], nudge=5)
    # ---- what grows, where it's out of the wind
    K.put(L, [(("sn_layered_stack", 5), ("sn_boulder_red", 3), ("sn_thornbush", 3), ("sn_desert_sage", 2))[i % 4][:1] + (x, y, (5, 3, 3, 2)[i % 4]) for i, (x, y) in enumerate(((192, 138), (196, 142), (188, 141), (200, 80), (204, 76), (152, 47), (156, 50), (148, 50), (56, 74), (53, 78), (120, 153), (124, 156), (116, 155), (180, 30), (90, 50), (40, 38), (160, 160), (30, 122), (212, 100), (170, 78)))], nudge=4)
    # ---- along the way
    K.put(L, [("sn_cairn", 194, 60, 4), ("sn_cairn", 182, 92, 3), ("ip_bench", 154, 104, 3), ("cs_lens_telescope", 160, 112, 4), ("sn_rib_bones", 210, 66, 4), ("sn_kodo_skull", 64, 60, 3), ("ek_signpost", 196, 30, 4), ("ek_signpost", 116, 184, 4), ("sn_cairn", 100, 192, 3)], nudge=5)


dress_module(globals(), SPEC, rock_h=1.8, chasm_d=5.0, dark=0.0,
             floor=[("sky", ("slack_tide/far_sky.png", 1.1, 0.9, (1.02, 0.98, 1.02)), AIR)],
             ground=[("shore", (D.tex(D.SF, "sf_salt_white"), 1.02, 0.7, (1.0, 0.99, 0.97)), SHORE, 9.0, 1.8, True), ("steam", (D.tex(D.SF, "sf_alkali_yellow"), 1.0, 0.8, (1.0, 1.0, 1.0)), STEAM, 7.0, 2.4), ("meadow", (D.tex(D.AS, "asp_turf_grazed"), 1.06, 0.95, (0.98, 1.04, 0.9)), MEADOW - POOLS, 8.0, 2.4),
                     ("pad", (D.tex(D.SN, "sn_stone_terrace"), 1.04, 0.6, (1.0, 1.0, 1.0)), PAD, 7.0, 1.2, True)],
             glows=[(S.many([S.ell(116, 40, 1, 1)]), (255, 200, 120), 6.0, 0.22)])
K.install(globals(), SPEC, "The ground's red, and the grass is yellow, and there isn't a tree. You come over the rise and there's a lake down there, and it's the color of a brick, and it's got a white rim round it like the salt on a glass. It's covered in something pink. You take one more step, and all of it lifts its head.", 9191, D.SCRUB, D.PUNA_CLUTTER, spacing=9, grove_keep=0.5)
