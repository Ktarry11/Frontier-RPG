"""
Hand-built Darkshore South (192x236), level 15-18 (docs/darkshore_brief.md, 25 Dec 2026).

THE PLACE. The same coast, going down to Ashenvale. The sea's bitten a deep bay out of the top of it and thrown up a long spit across the mouth. In behind the bay there's a drowned elven town on three
terraces, with the fog coming up through the paving, and that's Ameth'Aran. Below it the woods close in, and the bears have the run of them.

    The Causeway ....... the north (106,24)           Ameth'Aran ......... the terraces (126,70)
    The Drowned Quay ... the head of the bay (84,96)  Wildbend River ..... across the middle (120,120)
    The Long Spit ...... the west (40,162)            The Grove .......... the camp under the old trees (118,152)
    Blackwood Hollow ... the south-east (154,190)     Twilight Shore ..... the south-west (72,208)

HARD CONTRACTS (world/homebrew_zones.py)
  (104, 10) <-> Auberdine, by its south gate   (128, 54) <-> the Lamplit House   (166, 178) <-> Blackwood Den   (112, 228) <-> Ashenvale West
"""
from tools import darkshore_kit as D
from tools.darkshore_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/darkshore/baked_south"
NAME, REGION = "Darkshore South", D.REGION
W, H = 192, 236
NORTH, HOUSE, DEN = "Auberdine", "The Lamplit House", "Blackwood Den"
DOORS = {(104, 10): (NORTH, (104, 18)), (128, 54): (HOUSE, (128, 61)), (166, 178): (DEN, (166, 185)), (112, 228): ("Ashenvale West", (112, 220))}
CAVES = {(104, 10): ("ent_town_nightelf_bridge", 7, 6), (128, 54): ("ent_elven_ruin_arch", 9, 8), (166, 178): ("ent_root_cave", 8, 7), (112, 228): ("ent_moonlit_arch", 7, 6)}
START = (104, 18)
SHEET = D.coast()
S = Shapes(W, H, 1303)
_COAST = [(58, -16), (54, 8), (44, 22), (36, 38), (40, 54), (52, 64), (64, 72), (74, 84), (80, 98), (74, 112), (62, 120), (54, 130), (42, 142), (30, 152), (20, 158), (24, 168), (40, 168), (56, 170), (66, 180), (66, 194), (56, 206), (52, 220), (56, 256)]
LAND = S.poly(_COAST + [(220, 256), (220, -16)], 3.2, 5, seed=1) + S.many([S.stroke([(48, 118), (34, 112), (24, 100), (20, 88)], [3.4, 3.0, 2.6, 1.6], 0.8, seed=2), S.ell(28, 200, 6, 4, 0, 1.4, 3), S.ell(56, 92, 5, 4, 0, 1.2, 4)])
SEA = S.rect(-20, -20, W + 20, H + 20) - LAND
RIVER = S.stroke([(172, 112), (154, 122), (138, 118), (122, 124), (106, 118), (90, 110), (74, 108)], [3.0, 3.4, 3.0, 3.6, 3.2, 3.6, 5.0], 0.9, seed=5)
MERE = S.ell(92, 148, 9, 6, 10, 1.2, 6)
CANAL = S.stroke([(108, 60), (108, 86), (120, 92), (142, 90)], [1.8, 1.8, 2.0, 1.4], 0.4, seed=7)
BRIDGE = S.rect(107, 110, 117, 132, 0.2, 8)
STEP = S.rect(112, 84, 122, 98, 0.2, 9)
WET = SEA + ((RIVER + MERE + CANAL) - BRIDGE - STEP)
TERRACE = S.poly([(104, 50), (152, 48), (158, 66), (150, 88), (128, 94), (104, 88), (98, 68)], 1.2, 5, seed=10)
INNER = S.poly([(114, 56), (144, 54), (148, 68), (140, 80), (118, 80)], 0.8, 4, seed=11)
STRAND = S.poly([(48, 116), (60, 122), (56, 134), (44, 146), (30, 156), (40, 170), (60, 172), (70, 182), (70, 196), (58, 208), (50, 200), (44, 176), (18, 172), (14, 154)], 1.6, 6, seed=12) + S.ell(84, 98, 10, 9, 0, 1.4, 13)
MOUNT = S.poly([(220, -16), (150, -16), (158, 8), (168, 24), (160, 38), (170, 52), (172, 76), (164, 94), (176, 108), (180, 128), (170, 144), (176, 160), (182, 178), (174, 200), (180, 218), (172, 256), (220, 256)], 3.4, 5, seed=14)
SPURS = S.many([S.ell(82, 40, 8, 5, 0, 1.6, 15), S.ell(136, 28, 9, 6, 0, 1.6, 16), S.ell(150, 142, 8, 5, 0, 1.6, 17), S.ell(90, 178, 8, 6, 0, 1.6, 18), S.ell(136, 208, 9, 5, 0, 1.6, 19), S.ell(66, 44, 6, 4, 0, 1.4, 20)])
ROADS = {"main": ([(104, 6), (104, 26), (96, 46), (92, 70), (100, 92), (112, 106), (112, 134), (118, 152), (116, 176), (110, 200), (112, 230)], 2.2), "ruin": ([(100, 92), (117, 90), (126, 78), (128, 62)], 1.8), "quay": ([(100, 92), (88, 96)], 1.5),
         "spit": ([(118, 152), (100, 158), (76, 156), (56, 158), (36, 162)], 1.4), "den": ([(116, 176), (134, 182), (150, 188), (166, 187)], 1.5), "shore": ([(110, 200), (92, 204), (72, 208)], 1.3)}
WOODS = S.many([S.ell(124, 16, 10, 6, 0, 2.2, 21), S.ell(76, 20, 9, 8, 0, 2.2, 22), S.ell(76, 60, 6, 6, 0, 1.8, 23), S.ell(146, 108, 10, 5, 0, 2.0, 24), S.ell(136, 164, 9, 7, 0, 2.2, 25), S.ell(152, 164, 7, 6, 0, 2.0, 26), S.ell(134, 194, 9, 5, 0, 2.0, 27), S.ell(84, 134, 8, 5, 0, 2.0, 28), S.ell(92, 190, 7, 5, 0, 2.0, 29), S.ell(88, 220, 12, 6, 0, 2.2, 30), S.ell(140, 222, 12, 6, 0, 2.2, 31), S.ell(134, 136, 7, 5, 0, 1.8, 32)])
CAMP = S.ell(118, 152, 14, 9, 0, 1.4, 33)
HOLLOW = S.ell(154, 189, 14, 8, 0, 1.6, 34)
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 104, 10, 9, 9), ("ell", 112, 228, 9, 9)], fords=[], thicket=None, chasm=None, water=WET, water_deep=2.8,
                wood=WOODS - STRAND, clear=TERRACE.grow(2) + CAMP.grow(2) + HOLLOW.grow(1) + BRIDGE.grow(2) + STEP.grow(1), rock=(MOUNT + SPURS + S.ell(128, 49, 12, 5, 0, 1.0, 35) + S.ell(166, 173, 10, 5, 0, 1.0, 36)) - S.rect(122, 50, 134, 64, 0.3, 37) - S.rect(161, 174, 171, 188, 0.3, 38))
CLEARINGS = [(104, 18, 8, 7), (112, 220, 9, 8), (128, 61, 9, 6), (166, 186, 8, 5), (118, 152, 13, 8), (152, 189, 12, 6)]
BLUEBELL_PATCHES = [(130, 150, 6, 4), (106, 164, 5, 3), (90, 32, 5, 4)]
TRODDEN = [(118, 152, 11, 6), (154, 189, 11, 5)]
LIFT, TINT = (1.02, 1.06), (0.98, 1.0, 1.04)
NPC_POSITIONS = {}
SUBZONES = [("The Causeway", 80, 0, 50, 46, None), ("Ameth'Aran", 98, 46, 62, 50, None), ("The Drowned Quay", 66, 82, 30, 32, None), ("Wildbend River", 98, 98, 76, 38, None), ("The Grove", 98, 138, 40, 30, None), ("The Long Spit", 14, 132, 56, 44, None), ("Blackwood Hollow", 134, 170, 44, 34, None), ("Twilight Shore", 50, 178, 46, 46, None)]
NO_TREES = [(104, 18, 12, 14), (112, 222, 12, 12), (128, 70, 32, 26), (166, 186, 10, 9), (118, 152, 17, 11), (152, 189, 17, 10), (112, 121, 9, 13), (40, 160, 26, 14)]
CHEST_SPOTS = [(24, 160), (22, 92), (146, 60), (106, 76), (160, 130), (90, 162), (64, 200), (144, 178), (74, 30)]


def dress(L):
    # ---- Ameth'Aran: three terraces, and it's in the paving
    K.put(L, [("ash_elven_ruin_wall", 110, 58, 6), ("ash_elven_ruin_wall", 148, 62, 6), ("az_toppled_column", 140, 70, 5), ("az_ruin_wall", 104, 74, 5), ("broken_column", 118, 66, 4), ("broken_column", 138, 58, 4), ("ash_ivy_pillar", 116, 76, 5), ("ash_ivy_pillar", 136, 78, 5), ("ash_elune_statue", 127, 72, 6), ("ash_overgrown_steps", 146, 82, 5),
              ("az_moon_arch", 152, 74, 6), ("ash_elf_statue_head", 110, 82, 4), ("ps_elven_lamp_post", 120, 60, 5), ("ps_elven_lamp_post", 136, 64, 5)], nudge=5)
    # ---- the Drowned Quay
    K.put(L, [("fm_pier", 78, 100, 5), ("ash_canoe_jetty", 84, 106, 5), ("dh_wrecked_skiff", 88, 90, 4), ("az_toppled_column", 92, 98, 4), ("ps_elven_lamp_post", 94, 90, 5)], nudge=5)
    # ---- the Grove
    K.put(L, [("ash_giant_ash_tree", 128, 146, 12), ("ash_sentinel_tent", 108, 146, 6), ("ash_druid_altar", 120, 146, 5), ("ash_herb_rack", 110, 156, 3), ("tau_cook_fire", 116, 154, 4), ("ash_moon_lantern", 126, 157, 4), ("ash_travel_trunks", 104, 152, 3), ("ash_moon_well", 132, 156, 5)], road_ok=True, nudge=5)
    # ---- the river, the spit and the shore
    K.put(L, [("ash_moon_lantern", 120, 108, 4), ("ek_signpost", 104, 134, 3), ("pl_giant_ribs_c", 36, 158, 8), ("sn_driftwood_salt", 50, 150, 3), ("stv_anchor", 28, 164, 4), ("ab_ship_ribs", 62, 188, 7), ("stv_barrel_stack", 68, 200, 3), ("stv_boat_wreck", 30, 100, 4)], nudge=5)
    # ---- Blackwood Hollow
    K.put(L, [("ash_furbolg_lodge", 144, 183, 8), ("ash_furbolg_lodge", 160, 198, 8), ("ash_furbolg_bonfire", 153, 190, 5), ("ash_log_pile", 146, 194, 3), ("skull_tusk_cluster", 160, 186, 3)], road_ok=True, nudge=5)


dress_module(globals(), SPEC, rock_h=3.2, dark=0.0,
             ground=[("strand", (D.FE + "fe_shingle.png", 0.95, 0.75, (0.96, 0.98, 1.03)), STRAND, 2.0, 2.4, True), ("terrace", D.FLAGS, TERRACE, 3.0, 1.6, True), ("inner", D.MOON, INNER, 5.0, 1.0, True), ("camp", (D.MG + "mg_moss.png", 0.82, 0.7, (0.96, 0.98, 1.04)), CAMP, 4.0, 2.2, True), ("hollow", (D.MG + "mg_root_earth.png", 0.9, 0.8, (1.02, 0.97, 0.98)), HOLLOW, 4.0, 2.2, True), ("bridge", D.PLANKS, BRIDGE, 11.0, 0.3, True), ("step", D.MOON, STEP, 11.0, 0.3, True)],
             glows=[(S.many([S.ell(x, y, 1, 1) for x, y in ((120, 61), (136, 65), (94, 91), (126, 158), (120, 109))]), (190, 210, 255), 7.0, 0.34), (S.many([S.ell(116, 155, 1, 1), S.ell(153, 191, 1, 1)]), (255, 180, 110), 7.0, 0.36)])
K.install(globals(), SPEC, "It's thicker down here. It comes up between the roots, and it lies along the road at about the height of your knees. There's a lamp on ahead, and it's been lit, and there's nobody by it. You could swear that somebody's just said good evening.", 13031, D.TREES, D.CLUTTER, spacing=5.0, grove_keep=0.8)
