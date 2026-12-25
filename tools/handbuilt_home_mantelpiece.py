"""
Hand-built The Mantelpiece (224x196), level 8-11 (docs/snow_globe_brief.md, Christmas Day 2026).

THE DRAWING. It's a fireplace, from the front. There's the shelf along the top, with a clock on it and a candle at each end, and two pillars down to the hearth, and there's a fire in the middle.
There's a rug in front of it. There's a cat on the rug.

    The Shelf ............ the top (112,52), and the camp's by the clock, at Quarter To        The Clock ........ (112,26)      The West Candle .. (26,30)       The East Candle ... (198,30)
    The West Pillar ...... (36,110)          The East Pillar ...... (188,110)          The Hearth ........ the bottom (112,158)            The Rug ........... the south (112,184)

HARD CONTRACTS (world/homebrew_zones.py)
  (64, 34) <-> The Snow Globe   (112, 176) <-> The Great Cat's Den   (190, 142) <-> The Cracker
"""
from tools import snowglobe_kit as D
from tools.snowglobe_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/snow_globe/baked_mantel"
NAME, REGION = "The Mantelpiece", D.REGION
W, H = 224, 196
GLOBE, CAT, CRACKER = "The Snow Globe", "The Great Cat's Den", "The Cracker"
DOORS = {(64, 34): (GLOBE, (64, 42)), (112, 176): (CAT, (112, 183)), (190, 142): (CRACKER, (190, 149))}
CAVES = {(64, 34): ("ent_gate_ae_crystal_pylons", 8, 8), (112, 176): ("ent_exit_tower_door", 7, 7), (190, 142): ("ent_door_stairs_down", 7, 7)}
START = (64, 42)
SHEET = D.shelf()
S = Shapes(W, H, 1013)
SHELF = S.rect(6, 40, 218, 64, 0.5, 1)
LEDGE = S.rect(16, 62, 208, 72, 0.4, 2)
PILLARS = S.rect(22, 70, 54, 150, 0.4, 3) + S.rect(170, 70, 202, 150, 0.4, 4)
HEARTH = S.rect(8, 146, 216, 172, 0.6, 5)
RUG = S.ell(112, 180, 62, 14, 0, 1.0, 6)
CLOCK = S.ell(112, 26, 17, 15, 0, 0.4, 7) + S.poly([(94, 14), (112, 2), (130, 14)], 0.2, 4, seed=8) + S.rect(90, 32, 134, 42, 0.3, 9)
FACE = S.ell(112, 26, 11, 10, 0, 0.2, 10)
HANDS = S.stroke([(112, 26), (103, 26)], [1.0, 0.8], 0.1, seed=11) + S.stroke([(112, 26), (110.4, 20)], [1.0, 0.8], 0.1, seed=12)
CANDLES = S.rect(20, 16, 32, 42, 0.3, 13) + S.rect(192, 16, 204, 42, 0.3, 14)
FLAMES = S.poly([(26, 3), (30, 9), (29, 15), (23, 15), (22, 9)], 0.2, 4, seed=15) + S.poly([(198, 3), (202, 9), (201, 15), (195, 15), (194, 9)], 0.2, 4, seed=16)
PAD = S.ell(64, 38, 11, 8, 0, 0.5, 17)
LAND = SHELF + LEDGE + PILLARS + HEARTH + RUG + CLOCK + CANDLES + FLAMES + PAD
FIRE = S.poly([(66, 146), (72, 118), (80, 128), (88, 100), (98, 120), (110, 86), (122, 116), (134, 98), (142, 126), (152, 114), (158, 146)], 1.0, 5, seed=18)
GRATE = S.rect(54, 72, 170, 146, 0.3, 19)
DARK = S.rect(-20, -20, W + 20, H + 20) - LAND
YARD = S.ell(112, 54, 14, 6, 0, 0.8, 20)
ROADS = {"along": ([(14, 56), (60, 54), (112, 54), (164, 54), (210, 56)], 1.8), "west": ([(38, 56), (38, 110), (40, 158)], 1.8), "east": ([(186, 56), (186, 110), (186, 158)], 1.8), "hearth": ([(40, 159), (112, 160), (186, 159)], 1.8), "rug": ([(112, 160), (112, 182)], 1.7), "globe": ([(64, 42), (64, 54)], 1.6)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=DARK, water=None, clear=YARD.grow(3), wood=None, rock=None)
CLEARINGS = [(64, 42, 7, 5), (112, 183, 8, 5), (190, 149, 7, 5), (112, 54, 16, 8)]
BLUEBELL_PATCHES = []
TRODDEN = []
LIFT, TINT = (1.02, 1.06), (1.0, 1.0, 1.0)
NPC_POSITIONS = {}
SUBZONES = [("Quarter To", 92, 42, 40, 24, None), ("The Clock", 90, 0, 44, 42, None), ("The West Pillar", 16, 72, 44, 74, None), ("The East Pillar", 164, 72, 44, 74, None), ("The Hearth", 4, 144, 212, 26, None), ("The Rug", 46, 170, 132, 26, None), ("The Shelf", 0, 0, 224, 74, None)]
NO_TREES = [(112, 98, 224, 196)]
CHEST_SPOTS = [(26, 28), (198, 28), (112, 18), (30, 140), (194, 96), (20, 160), (204, 164), (160, 178)]


def dress(L):
    K.put(L, [("cs_bandit_tarp_tent", 104, 50, 5), ("ip_drawers", 120, 50, 3), ("ip_candelabra", 112, 50, 4), ("ip_barrel_stack", 126, 58, 3), ("ip_bench", 104, 60, 3)], road_ok=True, nudge=5)
    K.put(L, [("ps_snow_pines", 158, 46, 7), ("ps_snow_pines", 82, 46, 6), ("ip_drawers", 140, 48, 3), ("ip_crates", 176, 50, 3), ("ip_crates", 180, 47, 3), ("ip_chair", 46, 48, 3), ("fe_woodpile", 74, 156, 4), ("fe_woodpile", 148, 156, 4), ("ip_candelabra", 58, 152, 5), ("ip_candelabra", 166, 152, 5), ("sn_rope_coil", 80, 180, 3), ("ip_barrel_stack", 28, 154, 3), ("ip_crates", 200, 156, 3)], nudge=5)


dress_module(globals(), SPEC, rock_h=1.8, chasm_d=4.0, dark=0.0,
             floor=[("room", ("deadwind/ground/dw_black_rock.png", 0.42, 0.7, (1.2, 0.94, 0.84)), DARK), ("grate", ("underforge/ground/uf_foundry_brick.png", 0.5, 0.8, (1.1, 0.96, 0.9)), GRATE - PILLARS), ("fire", ("durotar_caves/materials/rf_lava_floor_a_dim170.png", 1.0, 0.9, (1.0, 1.0, 1.0)), FIRE)],
             ground=[("stone", ("plaguelands/ground/pl_mossy_flag.png", 1.35, 0.5, (1.1, 1.0, 0.94)), PILLARS + LEDGE, 8.0, 0.3, True), ("hearth", ("cold_lands/ground/cl_stone_frost.png", 0.9, 0.5, (1.06, 0.98, 0.92)), HEARTH, 8.0, 0.4, True), ("rug", ("plaguelands/ground/pl_cathedral_runner.png", 0.95, 0.8, (1.0, 1.0, 1.0)), RUG, 6.0, 0.8, True),
                     ("clock", D.WOOD, CLOCK - FACE, 7.0, 0.2, True), ("face", ("cold_lands/ground/cl_snow_wind.png", 1.0, 0.5, (1.02, 1.0, 0.94)), FACE - HANDS, 6.0, 0.2, True), ("hands", ("deadwind/ground/dw_black_rock.png", 0.7, 0.7, (1.0, 1.0, 1.0)), HANDS, 4.0, 0.1, True), ("wax", ("cold_lands/ground/cl_snow_wind.png", 1.0, 0.6, (1.04, 1.0, 0.92)), CANDLES, 5.0, 0.2, True), ("flame", (D.SK + "ae_gold_floor.png", 1.3, 0.9, (1.16, 1.0, 0.6)), FLAMES, 4.0, 0.3, True), ("snow", ("cold_lands/ground/cl_snow_wind.png", 1.0, 0.8, (1.0, 1.0, 1.02)), PAD, 5.0, 1.0, True)],
             glows=[(FIRE, (255, 140, 50), 16.0, 0.6), (FLAMES, (255, 210, 120), 9.0, 0.6), (PAD, (190, 226, 255), 4.0, 0.2)])
K.install(globals(), SPEC, "It's a shelf. It's as wide as a high road, and it's been dusted, but not lately. There's a clock on it as big as a church, and it says a quarter to twelve. There's a fire, a long way down, and there's something in front of it that's purring. You can feel it in the wood.", 10117, D.TREES, [], spacing=80.0, grove_keep=0.0)
