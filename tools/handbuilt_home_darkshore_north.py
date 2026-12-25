"""
Hand-built Darkshore North (184x230), level 13-16 (docs/darkshore_brief.md, 25 Dec 2026).

THE PLACE. A long cold coast that runs north and south, with the sea on the west of it and mountains down the east. It isn't a picture of anything. There's a headland, a beach where great beasts have
come ashore to die for as long as anybody's counted, a river that falls off the mountain and cuts the coast in two, and a point with a lighthouse on it that's been dark for three years. You can't see
from one of them to the next, because of the fog.

    Mist's Edge ........ the north (100,22)            Bashal'Aran ........ the ruin under the mountain (132,40)
    The Long Strand .... the beach of bones (58,66)    Cliffspring River .. from the falls (150,66) to the sea (58,82)
    Keeper's Point ..... the headland (42,108)         The Mistwood ....... the middle (120,130)
    Drowned Bay ........ the south of the coast (64,186)

HARD CONTRACTS (world/homebrew_zones.py)
  (106, 222) <-> Auberdine, by its north gate   (146, 56) <-> Cliffspring Falls
"""
from tools import darkshore_kit as D
from tools.darkshore_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/darkshore/baked_north"
NAME, REGION = "Darkshore North", D.REGION
W, H = 184, 230
TOWN, FALLS = "Auberdine", "Cliffspring Falls"
DOORS = {(106, 222): (TOWN, (106, 214)), (146, 56): (FALLS, (146, 63))}
CAVES = {(106, 222): ("ent_town_nightelf_bridge", 7, 6), (146, 56): ("ent_jungle_waterfall_cave", 8, 7)}
START = (106, 214)
SHEET = D.coast()
S = Shapes(W, H, 1301)
_COAST = [(72, -16), (66, 6), (54, 18), (44, 28), (41, 40), (50, 50), (60, 60), (62, 74), (54, 86), (40, 92), (28, 98), (22, 108), (30, 118), (44, 120), (56, 124), (62, 134), (60, 150), (52, 164), (46, 176), (52, 190), (62, 198), (60, 212), (54, 250)]
LAND = S.poly(_COAST + [(210, 250), (210, -16)], 3.2, 5, seed=1) + S.many([S.ell(26, 60, 5, 4, 0, 1.4, 2), S.ell(18, 74, 3, 3, 0, 1.0, 3), S.ell(30, 188, 6, 4, 0, 1.4, 4)])
SEA = S.rect(-20, -20, W + 20, H + 20) - LAND
RIVER = S.stroke([(150, 66), (138, 72), (122, 76), (108, 84), (92, 86), (76, 82), (56, 84)], [4.6, 3.2, 3.0, 3.6, 3.2, 3.6, 5.0], 0.9, seed=5)
POOL = S.ell(148, 68, 9, 6, 0, 1.0, 6)
TARN = S.ell(132, 182, 11, 7, 12, 1.2, 7)
BRIDGE = S.rect(91, 74, 100, 96, 0.2, 8)
WET = SEA + ((RIVER + POOL + TARN) - BRIDGE)
STRAND = S.poly([(52, 42), (62, 50), (72, 60), (74, 74), (66, 80), (50, 82), (40, 60)], 1.6, 6, seed=9) + S.poly([(40, 160), (62, 166), (72, 184), (74, 204), (58, 214), (40, 190)], 1.6, 6, seed=10)
RUIN = S.ell(132, 38, 17, 11, 0, 1.6, 11)
MOUNT = S.poly([(210, -16), (156, -16), (160, 10), (150, 24), (158, 40), (150, 50), (158, 62), (164, 80), (154, 96), (160, 116), (168, 134), (158, 152), (166, 172), (158, 192), (164, 210), (158, 250), (210, 250)], 3.4, 5, seed=12)
SPURS = S.many([S.ell(108, 58, 9, 5, 20, 1.6, 13), S.ell(136, 110, 8, 6, 0, 1.6, 14), S.ell(84, 108, 6, 4, 0, 1.4, 15), S.ell(120, 156, 9, 5, -20, 1.6, 16), S.ell(88, 186, 7, 5, 0, 1.6, 17), S.ell(90, 14, 7, 5, 0, 1.4, 18)])
ROADS = {"main": ([(106, 226), (104, 204), (98, 182), (100, 160), (94, 146), (98, 122), (96, 98), (95, 72), (90, 56), (98, 40), (104, 24)], 2.2), "cove": ([(94, 146), (80, 147), (66, 146)], 1.3), "point": ([(97, 118), (76, 114), (58, 108), (38, 108)], 1.5),
         "falls": ([(96, 98), (116, 96), (132, 86), (138, 80)], 1.4), "ruin": ([(98, 40), (114, 40), (130, 40)], 1.4), "strand": ([(90, 56), (74, 58), (62, 64)], 1.3), "bay": ([(98, 182), (82, 176), (66, 186)], 1.3), "path": ([(132, 40), (140, 50), (146, 62)], 1.3)}
WOODS = S.many([S.ell(114, 128, 11, 7, 0, 2.4, 20), S.ell(142, 136, 8, 9, 0, 2.2, 21), S.ell(76, 130, 7, 5, 0, 2.0, 22), S.ell(82, 28, 8, 7, 0, 2.0, 23), S.ell(116, 14, 9, 5, 0, 2.0, 24), S.ell(134, 206, 12, 8, 0, 2.4, 25), S.ell(82, 206, 7, 9, 0, 2.0, 26), S.ell(118, 108, 7, 5, 0, 1.8, 27), S.ell(78, 164, 7, 6, 0, 2.0, 28), S.ell(144, 164, 8, 8, 0, 2.0, 29), S.ell(120, 60, 6, 4, 0, 1.6, 30)])
YARD = S.ell(38, 108, 9, 6, 0, 1.0, 31)
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 106, 222, 9, 9)], fords=[], thicket=None, chasm=None, water=WET, water_deep=2.8,
                wood=WOODS - STRAND, clear=YARD.grow(2) + RUIN.grow(1) + BRIDGE.grow(2), rock=(MOUNT + SPURS + S.ell(146, 51, 10, 5, 0, 1.0, 32)) - S.rect(141, 52, 151, 70, 0.3, 33))
CLEARINGS = [(72, 146, 7, 5), (106, 214, 9, 8), (146, 63, 7, 4), (38, 108, 9, 6), (132, 40, 14, 8)]
BLUEBELL_PATCHES = [(110, 146, 7, 4), (84, 44, 5, 4), (118, 194, 6, 4)]
TRODDEN = [(38, 108, 7, 4)]
LIFT, TINT = (1.02, 1.06), (0.98, 1.0, 1.04)
NPC_POSITIONS = {}
SUBZONES = [("Mist's Edge", 70, 0, 50, 36, None), ("Bashal'Aran", 114, 22, 42, 32, None), ("The Long Strand", 38, 42, 40, 40, None), ("Cliffspring River", 78, 58, 82, 40, None), ("Keeper's Point", 20, 92, 42, 30, None), ("The Mistwood", 100, 100, 62, 74, None), ("Drowned Bay", 40, 156, 44, 60, None)]
NO_TREES = [(70, 146, 8, 6), (106, 216, 11, 12), (146, 64, 10, 10), (38, 108, 14, 9), (132, 39, 18, 12), (58, 66, 16, 16), (95, 85, 9, 13)]
CHEST_SPOTS = [(48, 34), (120, 30), (70, 70), (30, 112), (150, 90), (140, 188), (66, 206), (112, 170), (28, 188)]


def dress(L):
    # ---- the Long Strand: they've always come here
    K.put(L, [("pl_giant_ribs_a", 56, 58, 8), ("pl_giant_ribs_b", 66, 70, 7), ("pl_giant_skull", 48, 66, 6), ("cv_whale", 60, 50, 6), ("stv_fish_bones", 70, 62, 3), ("sn_driftwood_salt", 54, 74, 3)], nudge=5)
    # ---- Keeper's Point
    K.put(L, [("gob_lighthouse" if "harbor_tower" not in K._WHERE else "harbor_tower", 32, 104, 11), ("mg_elf_cottage", 44, 103, 7), ("ip_barrel_stack", 40, 111, 3), ("ash_moon_lantern", 48, 110, 4), ("ek_signpost", 58, 111, 3)], road_ok=True, nudge=5)
    # ---- Bashal'Aran
    K.put(L, [("ash_elven_ruin_wall", 124, 34, 6), ("az_toppled_column", 136, 32, 5), ("broken_column", 128, 44, 4), ("ash_ivy_pillar", 142, 40, 5), ("ash_elf_statue_head", 120, 42, 4), ("ash_overgrown_steps", 134, 28, 5), ("ash_moonwater_pool", 134, 41, 5)], nudge=5)
    # ---- the river and the falls
    K.put(L, [("ash_waterfall_pool", 154, 64, 6), ("ash_moon_lantern", 102, 76, 4), ("ash_moon_lantern", 88, 96, 4), ("ek_signpost", 102, 100, 3), ("ash_log_pile", 128, 90, 3)], nudge=4)
    # ---- the Mistwood and the way north
    K.put(L, [("ash_sentinel_tent", 88, 34, 5), ("ash_sentinel_banner", 96, 28, 5), ("ash_moon_rune_stone", 126, 142, 4), ("ash_moon_sigil_stone", 112, 116, 4), ("ash_glow_mushroom_ring", 140, 120, 4), ("asp_elk_skull", 120, 170, 2), ("ash_felled_tree", 104, 134, 4)], nudge=5)
    # ---- Drowned Bay: boats that found the shore the hard way
    K.put(L, [("stv_boat_wreck", 58, 178, 6), ("dh_wrecked_skiff", 64, 200, 5), ("stv_rowboat", 68, 190, 4), ("pw_lobster_pots", 74, 182, 3), ("stv_anchor", 54, 194, 4), ("stv_fish_net", 72, 172, 3)], nudge=5)


dress_module(globals(), SPEC, rock_h=3.2, dark=0.0,
             ground=[("strand", (D.FE + "fe_shingle.png", 0.95, 0.75, (0.96, 0.98, 1.03)), STRAND, 2.0, 2.4, True), ("ruin", D.FLAGS, RUIN, 3.0, 2.0, True), ("yard", (D.MG + "mg_pebbles.png", 0.9, 0.7, (0.98, 0.98, 1.02)), YARD, 5.0, 1.6, True), ("bridge", D.PLANKS, BRIDGE, 11.0, 0.3, True)],
             glows=[(S.many([S.ell(x, y, 1, 1) for x, y in ((48, 111), (102, 77), (88, 97))]), (190, 210, 255), 7.0, 0.34), (S.ell(134, 41, 2, 2), (150, 190, 255), 6.0, 0.24)])
K.install(globals(), SPEC, "You can hear the sea, and you can't see it. The trees go up into the grey and they don't come down again. Somewhere off to the west there's a horn, and it's low, and it goes on for as long as a breath does. You count to four, and it does it again.", 13011, D.TREES, D.CLUTTER, spacing=5.0, grove_keep=0.8)
