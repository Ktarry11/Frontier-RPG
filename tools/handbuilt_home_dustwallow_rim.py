"""
Hand-built Where Theramore Was (232x212), level 39-42, the coast of Dustwallow Marsh (docs/dustwallow_brief.md, 24 Dec 2026).

THE DRAWING. There was a city on an island here, with eight-pointed walls. There's an eight-pointed hole now, with sheer sides, and at the bottom of it you can see the marks of all the
cellars. Round the edge there's still a strip of the island left, with half a street on it, and the front of a bakery. The people who were out fishing that morning live on their boats.

    The Causeway's End ...... the west (30,100)            The Hole ............ the middle (128,106): the Foundations, down the south stair
    Evenwatch ............... the north (118,30): the boats, tied together     The Rim ............. all round it
    The Dreadmurk ........... the west shore, north (30,48)       Tidefury Flats ...... the south (108,186)       Gull Rock ........... the east (206,150): the light

HARD CONTRACTS (world/homebrew_zones.py)
  (4, 99) <-> The Drowned Road   (128, 150) <-> The Foundations   (64, 206) <-> The Wyrmbog
"""
import math

from tools import dustwallow_kit as D
from tools.dustwallow_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/dustwallow/baked_rim"
NAME, REGION = "Where Theramore Was", D.REGION
W, H = 232, 212
ROAD, CELLARS, WYRM = "The Drowned Road", "The Foundations", "The Wyrmbog"
DOORS = {(4, 99): (ROAD, (11, 100)), (128, 150): (CELLARS, (128, 157)), (64, 206): (WYRM, (64, 195))}
CAVES = {(4, 99): ("ent_gate_wall_breach", 9, 8), (128, 150): ("ent_door_stairs_down", 9, 8), (64, 206): ("ent_side_charred_a", 7, 8)}
START = (11, 100)
FE = D.FE
SHEET = D.marsh(lake_shallow=(FE + "fe_sea_shallow.png", 0.9, 0.6, (0.92, 0.98, 0.98)), lake_deep=(FE + "fe_sea_deep.png", 1.0, 0.75, (0.94, 1.0, 1.02)), stream_bed=FE + "fe_sea_shallow.png", beach=(FE + "fe_shingle.png", 0.95, 0.7, (1.0, 1.0, 0.98)),
                wet_sand=(FE + "fe_shingle.png", 0.72, 0.7, (0.94, 1.0, 1.0)), fern_floor=(D.PL + "pl_cobble_weeds.png", 1.06, 0.7, (1.0, 1.0, 0.94)), cliff_a=(D.DW + "dw_rock_wall.png", 1.2, 0.5, (1.0, 1.0, 0.98)), cliff_b=(D.DW + "dw_rock_wall.png", 1.1, 0.5, (1.0, 1.0, 0.98)))
S = Shapes(W, H, 721)
CX, CY = 128, 106


def _star(outer, inner, turn=0.0):
    return [(CX + math.sin(math.pi * k / 8 + turn) * (outer if k % 2 == 0 else inner) * 1.08, CY - math.cos(math.pi * k / 8 + turn) * (outer if k % 2 == 0 else inner)) for k in range(16)]


HOLE_ALL = S.poly(_star(46, 33), 0.25, seed=2)
#: the stair somebody's cut down the south point, and a landing to stand on
STAIR = S.poly([(121, 160), (121, 146), (135, 146), (135, 160)], 0.2, seed=3)
HOLE = HOLE_ALL - STAIR
RIM = S.many([S.ell(CX, CY, 63, 58, 0, 3.4, 4), S.ell(86, 66, 14, 10, 0, 2.4, 5), S.ell(178, 72, 12, 12, 0, 2.4, 6), S.ell(166, 154, 15, 9, 0, 2.4, 7)])
SHORE = S.many([S.poly([(-10, -10), (56, -10), (48, 24), (40, 46), (46, 70), (38, 96), (44, 122), (36, 150), (50, 176), (84, 184), (92, 222), (-10, 222)], 3.0, seed=8), S.ell(108, 190, 26, 10, 0, 2.6, 9), S.ell(150, 194, 14, 8, 0, 2.2, 10)])
GULL = S.many([S.ell(208, 150, 15, 13, 0, 2.6, 11), S.ell(204, 96, 5, 4, 0, 1.2, 12), S.ell(210, 48, 9, 7, 0, 1.8, 13)])
CAUSEWAY = S.many([S.stroke([(-6, 99), (44, 100), (74, 102)], 3.4, 0.2, smooth=False, seed=14)])
#: Evenwatch: rafts and decks, tied up in the lee of the north shore
DECKS = S.many([S.rect(92, 20, 118, 32, 0.3, 15), S.rect(122, 14, 150, 27, 0.3, 16), S.rect(114, 34, 144, 44, 0.3, 17), S.rect(152, 26, 166, 40, 0.3, 18), S.stroke([(106, 30), (118, 38)], 2.6, 0.1, seed=19), S.stroke([(134, 24), (130, 38)], 2.6, 0.1, seed=20),
                S.stroke([(148, 22), (158, 30)], 2.6, 0.1, seed=21), S.stroke([(130, 42), (130, 56)], 2.8, 0.1, seed=22), S.stroke([(94, 26), (70, 28), (44, 32)], 2.6, 0.1, seed=23)])
PIERS = S.many([S.stroke([(184, 132), (196, 144)], 2.8, 0.2, seed=24), S.stroke([(116, 160), (110, 184)], 3.0, 0.3, seed=25), S.stroke([(130, 192), (140, 193)], 2.6, 0.2, seed=26), S.stroke([(188, 66), (204, 52)], 2.8, 0.2, seed=27)])
DRY = RIM + SHORE + GULL + CAUSEWAY + DECKS + PIERS
WET = S.rect(-20, -20, 260, 240) - DRY
#: a street and a half of it, still paved, that stops where the hole starts
STREETS = S.many([S.stroke([(70, 102), (84, 105)], 3.2, 0.2, smooth=False, seed=30), S.stroke([(130, 54), (128, 62)], 3.0, 0.2, smooth=False, seed=31), S.ell(CX, CY, 56, 51, 0, 0.8, 32) - S.ell(CX, CY, 50, 45.5, 0, 0.8, 33), S.rect(119, 150, 137, 164, 0.4, 34)]) - HOLE_ALL.grow(1.2)
ROADS = {"south": ([(16, 104), (24, 140), (40, 172), (62, 196), (64, 204)], 2.0), "north": ([(18, 96), (28, 66), (36, 34)], 1.8)}
WOODS = S.many([S.ell(14, 30, 12, 16, 0, 3, 80), S.ell(12, 70, 10, 10, 0, 3, 81), S.ell(10, 136, 10, 18, 0, 3, 82), S.ell(22, 186, 14, 14, 0, 3, 83), S.ell(178, 70, 6, 6, 0, 1.6, 84), S.ell(82, 64, 7, 5, 0, 1.6, 85)])
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"west": 3}, gaps=[("ell", 4, 99, 9, 8), ("ell", 64, 206, 9, 8)], fords=[], thicket=None,
                chasm=HOLE, water=WET, water_deep=3.4, wood=WOODS, clear=CAUSEWAY.grow(2) + DECKS.grow(2) + STREETS.grow(1))
CLEARINGS = [(11, 100, 10, 8), (128, 156, 8, 6), (64, 198, 9, 8), (130, 38, 14, 8)]
TRODDEN = [(130, 38, 12, 6)]
LIFT, TINT = (1.18, 1.32), (1.0, 1.0, 0.99)
NPC_POSITIONS = {"dwm_innkeeper2": (134, 22), "dwm_shop2": (106, 27), "dwm_lamplighter": (158, 36), "dwm_harbor": (124, 40), "dwm_baker": (90, 84), "dwm_mapmaker": (160, 142), "dwm_list": (138, 40), "dwm_diver": (110, 23), "dwm_stair": (124, 160), "dwm_fisher": (112, 188), "dwm_light": (206, 154), "dwm_bell": (146, 18)}
SUBZONES = [("Evenwatch", 90, 10, 80, 38, None), ("The Dreadmurk", 0, 8, 54, 78, None), ("The Causeway's End", 0, 86, 62, 34, None), ("The Rim", 64, 48, 130, 118, None), ("Tidefury Flats", 40, 168, 128, 42, None), ("Gull Rock", 194, 134, 32, 32, None)]
NO_TREES = [(11, 100, 14, 10), (128, 156, 14, 10), (64, 200, 13, 11), (128, 30, 46, 20), (208, 150, 12, 10)]
CHEST_SPOTS = [(24, 48), (30, 128), (84, 64), (180, 74), (168, 156), (212, 46), (152, 194), (212, 156), (44, 184)]


def dress(L):
    # ---- the causeway's end, and what was coming in that morning
    K.put(L, [("dw_wagon_wreck", 40, 106, 4), ("ip_crates", 48, 95, 3), ("ek_signpost", 26, 94, 4), ("ps_bog_lantern_post", 34, 95, 5), ("ps_bog_lantern_post", 58, 97, 5)], nudge=4)
    # ---- what's left of the city: a street and a half, and a baker's that's all front
    K.put(L, [("ek_townhouse", 80, 86, 9), ("ek_townhouse", 172, 92, 9), ("ek_burnt_cottage", 176, 122, 8), ("ek_granary", 80, 128, 8), ("ek_barracks_hall", 152, 62, 10)], road_ok=True, nudge=6)
    K.put(L, [("gs_lantern_post", 94, 70, 5), ("gs_lantern_post", 164, 76, 5), ("gs_lantern_post", 88, 144, 5), ("gs_lantern_post", 170, 140, 5), ("goods_table", 88, 92, 3), ("ip_bench", 104, 58, 3), ("ip_bench", 150, 162, 3), ("ek_farm_cart", 182, 108, 4), ("stv_dock_cannon", 180, 82, 3), ("stv_dock_cannon", 74, 116, 3),
              ("ek_cemetery_fence", 98, 158, 3), ("ek_cemetery_fence", 104, 160, 3), ("ip_trunk", 142, 158, 3), ("sn_rope_coil", 138, 154, 3), ("stv_dock_winch", 119, 157, 4)], nudge=5)
    # ---- Evenwatch: every boat that was out
    K.put(L, [("gob_houseboat", 134, 16, 9), ("ek_boathouse", 100, 22, 8), ("bd_boat_shed", 158, 30, 7)], road_ok=True, nudge=4)
    K.put(L, [("pw_float_lantern", 118, 24, 5), ("pw_float_lantern", 148, 40, 5), ("pw_float_lantern", 116, 46, 5), ("stv_dock_lantern", 143, 38, 5), ("wt_rope_hooks", 114, 30, 4), ("stv_barrel_stack", 126, 25, 3), ("ip_crates", 164, 36, 3), ("campfire_ring", 128, 42, 3), ("ip_bench", 122, 44, 3), ("goods_table", 110, 30, 3)], nudge=3)
    K.put(L, [("fm_small_boat", 84, 34, 7), ("stv_rowboat", 122, 52, 4), ("pw_salvage_boat", 176, 24, 9), ("stv_rowboat", 172, 44, 4), ("fm_small_boat", 100, 42, 7), ("stv_buoy", 184, 38, 3), ("stv_buoy", 74, 44, 3)], solid=False, nudge=4)
    # ---- the Dreadmurk
    K.put(L, [("stv_wreck_hull", 40, 54, 7), ("stv_wreck_bow", 36, 74, 6), ("ps_bog_oak_stump", 24, 58, 4), ("stv_boat_wreck", 44, 40, 5), ("dw_bone_heap", 18, 50, 3)], nudge=5)
    # ---- Tidefury Flats
    K.put(L, [("stv_wreck_hull", 98, 194, 7), ("stv_anchor", 118, 192, 4), ("stv_broken_mast", 148, 190, 6), ("stv_barrel_stack", 80, 188, 3), ("wt_rope_hooks", 114, 194, 4)], nudge=5)
    # ---- Gull Rock: the light's still lit, because somebody rows out to it
    K.put(L, [("gob_lighthouse", 210, 146, 14)], road_ok=True, nudge=4)
    K.put(L, [("stv_rowboat", 198, 158, 4), ("ip_barrel_stack", 214, 156, 3), ("ip_crates", 202, 144, 3)], nudge=4)


dress_module(globals(), SPEC, rock_h=2.4, chasm_d=9.0, dark=0.46, deep_col=(14, 18, 22),
             floor=[("bed", (D.DW + "dw_broken_cobble.png", 0.74, 0.5, (1.0, 1.0, 1.0)), HOLE)],
             ground=[("flags", D.FLAGS, CAUSEWAY + STREETS, 11.0, 0.5, True), ("boards", D.PLANKS, DECKS + PIERS, 11.0, 0.3, True)],
             glows=[(S.many([S.ell(128, 42, 1, 1), S.ell(158, 36, 1, 1), S.ell(210, 148, 2, 2)]), (255, 196, 110), 7.0, 0.32)])
K.install(globals(), SPEC, "You come up to the end of the road, and you look for the city. There's a hole. It's got eight corners, and the sides go straight down, and the sea's all round the outside of it and hasn't come in. A long way off, somebody's ringing a bell for supper.", 7103,
          {**D.TREES, "small": [(K.where("bog_reeds_cluster") + "bog_reeds_cluster.png", 3)]}, [(0.012, 18, "bog_reeds_cluster", 3, K.where("bog_reeds_cluster"))], spacing=9.0, grove_keep=0.35)
