"""
Hand-built The Quiet Azeroth (210x180), level 60: Durotar and the Barrens on an ordinary afternoon in the world where none
of us ever arrived (docs/caverns_of_time_brief.md, 23 Dec 2026).

THE OUTLINES. It's home. The river's in the right place, the grass is gold and somebody's cooking boar at Razor Hill, and
nobody there has ever heard of you. One old farseer can tell that something's missing. He couldn't say what, so he's gone out
on the plain with a cart of white stones and drawn it, life size: a tower, a great round island, a flight of steps, a street
with doors. From the ground they're only lines of stones that somebody's laid out with great care. From above they're ours.

    The Third Door ....... south, on the river's bank (104,170)
    The Southfury ........ down the middle, north to south, with two bridges
    Razor Hill ........... the east (160,66)
    Orgrimmar's Gate ..... the north-east (158,8): shut. Behind it, two hundred years on, is Old Orgrimmar
    The Valley ........... the south-east (168,136): where every one of them started
    The Crossroads ....... the west (42,60)
    The Outlines ......... the south-west plain (56,122)
    The Still Water ...... the north-west oasis (28,24)

HARD CONTRACTS (world/portal_manager.py)
  (104, 174) <-> The Long Lodge
  (158, 6)   <-> Old Orgrimmar (later)
"""
import sys

from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module, thin

BAKED_DIR = "assets/tiles/caverns/baked_quiet"
NAME = "The Quiet Azeroth"
W, H = 210, 180

DOORS = {(104, 174): ("The Long Lodge", (104, 169)), (158, 6): ("The Grown-Over City", (158, 11))}
PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items()}
ARRIVALS = [a for _d, a in DOORS.values()]
LATER_PORTALS = {}
START = (104, 169)
_B = "barrens/grass/"
SHEET = K.sheet(
    forest_floor=(_B + "savanna_dry_grass.png", 1.08, 1.05, (1.10, 1.0, 0.80)), forest_grass=(_B + "tall_dry_grass.png", 1.06, 0.72, (1.0, 1.05, 0.94)),
    fern_floor=(_B + "dry_grass_dense.png", 1.08, 0.72, (1.0, 1.05, 0.94)), root_earth=("aspen/materials/asp_grass_dry.png", 1.05, 1.0, (1.06, 1.0, 0.86)),
    needle_mulch=(_B + "savanna_dry_grass.png", 1.0, 1.0, (1.10, 1.0, 0.80)), bluebell=("aspen/materials/asp_wildflower.png", 1.05, 1.0, (1.04, 1.0, 0.86)),
    lake_shallow=("moonglade/ground/mg_shallows_sand.png", 1.05, 0.9, (1, 1, 1)), lake_deep=("moonglade/ground/mg_lake_mid.png", 0.82, 0.72, (1, 1, 1)),
    road_centre="aspen/materials/asp_dirt_path.png", road_edge="aspen/materials/asp_dry_dirt.png",
    rocky_ground=("shimmering_flats/materials/tan_rubble_sandstone.png", 0.9, 0.9, (1.08, 0.9, 0.8)),
    stream_bed="shimmering_flats/materials/tan_wadi_gravel.png", lake_mud="shimmering_flats/materials/tan_wadi_gravel.png",
    beach="shimmering_flats/materials/tan_sand_gold.png", wet_sand="shimmering_flats/materials/tan_sand_gold.png",
    moon_rim="shimmering_flats/materials/tan_wadi_gravel.png", satyr_earth="aspen/materials/asp_dry_dirt.png",
    cliff_a=("southern_needles/materials/sn_layered_stone.png", 0.95, 1.0, (1.1, 0.86, 0.76)), cliff_b=("southern_needles/materials/sn_layered_stone.png", 0.88, 1.0, (1.1, 0.86, 0.76)),
    canopy=(_B + "overgrown_brush.png", 0.9, 0.8, (1.0, 1.0, 1.0)))

ROADS = {
    "door": ([(104, 176), (104, 160), (112, 146), (124, 138), (150, 134), (168, 136)], 2.6),
    "south_road": ([(168, 132), (164, 112), (160, 92), (160, 66)], 3.2),
    "gate": ([(160, 66), (166, 46), (162, 26), (158, 5)], 3.2),
    "gold": ([(160, 66), (134, 64), (108, 60), (82, 62), (42, 60)], 3.4),
    "far": ([(42, 60), (24, 64), (2, 60)], 3.0),
    "north": ([(42, 60), (40, 44), (30, 30)], 2.4),
    "plain": ([(42, 60), (46, 82), (52, 98)], 2.4),
    "ford": ([(112, 146), (96, 138), (78, 130), (60, 134)], 2.2),
    "coast": ([(160, 92), (180, 96), (194, 104)], 2.0),
    "ridge": ([(162, 26), (182, 30), (192, 44)], 2.0),
}
RIVERS = [([(96, -4), (100, 20), (110, 40), (108, 60), (100, 84), (104, 108), (98, 128), (88, 148), (82, 184)], 6.0, 3.6)]
FORDS = [(108, 60, 6), (97, 138, 6)]
S = Shapes(W, H, 141)
SEA = S.poly([(214, -6), (200, -6), (204, 20), (198, 40), (203, 62), (197, 84), (201, 104), (194, 124), (199, 148), (190, 168), (194, 186), (214, 186)], 1.6, smooth=True, seed=1)
#: Durotar's red walls: long arms of rock with canyons between them, and the ring round the Valley
RED_ROCK = S.many([
    S.stroke([(126, -4), (130, 14), (124, 32), (132, 46)], [9, 7, 6, 2.4], 1.4, seed=2), S.stroke([(140, 2), (148, 14), (146, 30)], [7, 5, 2.6], 1.2, seed=3),
    S.stroke([(172, -2), (176, 14), (172, 22)], [8, 5, 2.4], 1.2, seed=4), S.stroke([(184, 52), (176, 58), (180, 76), (172, 84)], [2.6, 5, 5, 2.4], 1.2, seed=5),
    S.stroke([(126, 82), (138, 80), (146, 88), (144, 104), (134, 112)], [2.6, 5.4, 6, 5, 2.4], 1.4, seed=6),
    S.stroke([(148, 118), (142, 130), (144, 150), (156, 160), (176, 160), (188, 150), (186, 132), (176, 122)], [3, 5, 6, 6.6, 6.6, 5.6, 5, 2.8], 1.6, seed=7),
    S.stroke([(118, 118), (124, 126), (118, 134)], [2, 3.4, 2], 0.8, seed=8), S.stroke([(116, 160), (128, 158), (134, 170), (130, 184)], [3, 5, 7, 9], 1.4, seed=9)])
GOLD_ROCK = S.many([S.stroke([(-4, 8), (10, 10), (14, 22)], [8, 5, 2.4], 1.2, seed=10), S.stroke([(60, -4), (66, 12), (78, 20), (76, 34)], [8, 6, 5, 2.2], 1.4, seed=11),
                    S.stroke([(-4, 92), (12, 96), (20, 108), (12, 124), (-4, 134)], [6, 5, 4.4, 5, 7], 1.4, seed=12), S.ell(74, 84, 5, 3.6, 20, 1.0, 13),
                    S.stroke([(18, 184), (24, 166), (40, 160), (52, 168), (54, 184)], [9, 6, 4, 5, 8], 1.4, seed=14), S.ell(2, 112, 16, 20, 0, 1.2, 18), S.ell(36, 176, 21, 17, 0, 1.2, 19), S.ell(16, 42, 4, 3, 0, 0.9, 15), S.ell(88, 100, 3.4, 4.6, 0, 0.9, 16)])
#: the east bank's red, the west bank's gold
RED_LAND = S.poly([(100, -6), (112, 20), (118, 40), (116, 60), (108, 84), (112, 108), (106, 128), (98, 148), (92, 186), (216, 186), (216, -6)], 4.0, smooth=True, seed=17)
#: what he's drawn. A tower and its steps, a street with doors, and an island as wide as a field
OUTLINES = S.many([
    S.ring(46, 118, 15, 0.7, 0.10, 20, 0.82), S.ring(46, 118, 9.6, 0.5, 0.10, 21, 0.82), S.ring(46, 118, 4.0, 0.5, 0.05, 22, 0.82),
    *[S.stroke([(46 + 4.2 * c, 118 + 3.4 * s), (46 + 14.6 * c, 118 + 12 * s)], 0.45, 0, False, 23 + i) for i, (c, s) in enumerate(((1, 0), (.5, .87), (-.5, .87), (-1, 0), (-.5, -.87), (.5, -.87)))],
    *[S.poly(p, 0) - S.poly([((x - cx) * .84 + cx, (y - cy) * .84 + cy) for x, y in p], 0) for p, cx, cy in (
        ([(68, 104), (76, 104), (76, 112), (68, 112)], 72, 108), ([(79, 104), (87, 104), (87, 112), (79, 112)], 83, 108), ([(68, 118), (76, 118), (76, 126), (68, 126)], 72, 122))],
    S.stroke([(30, 140), (36, 146), (44, 149), (54, 149), (62, 145), (66, 139)], 0.6, 0, True, 40), S.stroke([(30, 140), (40, 137), (54, 136), (66, 139)], 0.6, 0, True, 41),
    S.stroke([(48, 136), (48, 126)], 0.5, 0, False, 42), *[S.stroke([(26 - i * 2.4, 112 + i * 1.6), (30 - i * 2.4, 117 + i * 1.6)], 0.4, 0, False, 43 + i) for i in range(5)]])
TROD = S.ell(48, 126, 30, 27, 0, 3.0, 60)

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes={"oasis": [(28, 24, 8, 5, 0, 0.8)]}, deep_shrink={"oasis": 1.6}, mesas=[], ridges=[], woods=[], belts=[],
                clearings=[], rim={}, rock_rim={"north": 5, "west": 4, "south": 5},
                gaps=[("ell", 158, 6, 8, 8), ("ell", 104, 174, 8, 9), ("ell", 160, 66, 18, 13), ("ell", 42, 60, 18, 13), ("ell", 168, 136, 13, 11), ("ell", 3, 60, 7, 6)],
                fords=FORDS, thicket=None, rock=RED_ROCK + GOLD_ROCK, water=SEA, water_deep=5.0)
LAKES = {"oasis": [(28, 24, 8, 5, 0, 0.8)]}
DEEP_SHRINK = {"oasis": 1.6}
MESAS = RIDGES = WOODS = BELTS = MOON_POOLS = BURNED_PATCHES = CORRUPT_PATCHES = []
BLUEBELL_PATCHES = [(34, 26, 16, 10), (60, 74, 12, 7), (186, 112, 9, 8)]
PAVED_PATCHES = []
CLEARINGS = [(160, 66, 18, 13), (42, 60, 18, 13), (168, 136, 14, 11), (158, 10, 9, 7), (104, 168, 9, 7), (48, 126, 30, 27)]
NO_FOAM = []
LUSH, LIFT, TINT = 0.5, (1.04, 1.15), (1.05, 1.0, 0.92)

NPC_POSITIONS = {
    "cvq_door_hunter": (109, 165),
    "cvq_grunt": (152, 62), "cvq_innkeeper": (168, 60), "cvq_smith": (154, 74), "cvq_cook": (166, 74),            # Razor Hill
    "cvq_gate_guard": (152, 14),
    "cvq_thork": (48, 54), "cvq_drover": (34, 66), "cvq_sergra": (38, 52),                                       # the Crossroads
    "cvq_trainer": (168, 130), "cvq_young": (174, 138),                                                         # the Valley
    "cvq_farseer": (56, 128),                                                                                   # the Outlines
    "cvq_fisher": (36, 32),
}
CAVES = {}
SUBZONES = [
    ("The Third Door", 92, 154, 26, 26, None), ("Razor Hill", 140, 52, 40, 30, None), ("Orgrimmar's Gate", 136, 2, 42, 34, None),
    ("The Valley", 146, 118, 42, 38, None), ("The Crossroads", 24, 46, 38, 30, None), ("The Outlines", 16, 98, 74, 56, None),
    ("The Still Water", 8, 8, 46, 34, None), ("The Southfury", 90, 0, 26, 150, None), ("The Quiet Coast", 178, 84, 30, 44, None),
    ("Thunder Ridge", 112, 74, 40, 42, None),
]
NO_TREES = [(160, 66, 17, 12), (42, 60, 17, 12), (168, 136, 12, 10), (158, 10, 9, 8), (104, 168, 8, 7), (48, 126, 32, 29)]
CHEST_SPOTS = [(14, 30), (64, 46), (22, 82), (84, 118), (124, 24), (188, 66), (132, 98), (182, 118), (124, 148), (70, 160)]
TREES = {"big": [(K.BR + "acacia_tree.png", 9), (K.BR + "br_umbrella_acacia.png", 9), (K.BR + "br_baobab.png", 10)],
         "mid": [(K.BR + "br_umbrella_acacia.png", 7), (K.BR + "br_thorn_scrub.png", 4), (K.BR + "barrens_cactus.png", 4)],
         "small": [(K.BR + "br_golden_grass_tuft.png", 3), (K.BR + "br_agave_spike.png", 3)],
         "woods": [(K.BR + "acacia_tree.png", 10)]}
CLUTTER = [(0.012, 60, "br_golden_grass_tuft", 3, K.BR), (0.020, 24, "br_thorn_scrub", 3, K.BR), (0.026, 16, "br_sandstone_boulders", 3, K.BR),
           (0.030, 10, "barrens_cactus", 4, K.BR), (0.033, 8, "br_termite_mound", 4, K.BR), (0.035, 5, "br_agave_spike", 3, K.BR)]


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


def satyr_field(P, wp):
    import numpy as np
    return np.maximum.reduce([P.blob(160, 66, 16, 10, 0.7, wp), P.blob(42, 60, 15, 10, 0.7, wp), P.blob(168, 136, 10, 8, 0.7, wp), P.blob(158, 12, 8, 6, 0.7, wp)])


def dress(L):
    # ---- Orgrimmar's Gate: shut, on an ordinary afternoon, because it's nearly time for tea
    K.put(L, [("orc_guard_post", 146, 18, 7), ("orc_great_totem", 172, 20, 8), ("orc_wall_tower", 140, 12, 11)], nudge=3)
    L.deco("orgrimmar_gate", 158, 11, 15, path_dir=K.where("orgrimmar_gate"))
    # ---- Razor Hill, the way it was
    K.put(L, [("orc_barracks_longhouse", 148, 60, 11), ("orc_inn", 170, 56, 11), ("orc_watch_tower", 160, 54, 11), ("gg_forge", 150, 74, 8),
              ("orc_general_store", 172, 72, 9), ("orc_town_well", 162, 70, 4), ("orc_house_small", 144, 70, 7), ("orc_house_small_b", 178, 64, 7),
              ("orc_smokehouse", 164, 78, 7), ("br_caravan_wagon", 154, 68, 4)], nudge=3)
    # ---- the Crossroads
    K.put(L, [("crossroads_inn", 50, 52, 11), ("crossroads_town_hall", 34, 50, 11), ("crossroads_stable", 32, 70, 9), ("br_crossroads_watchtower", 56, 66, 11),
              ("br_signpost", 44, 58, 5), ("br_caravan_wagon", 48, 70, 5), ("br_tauren_tipi", 24, 56, 8), ("orc_town_well", 40, 62, 4)], nudge=3)
    # ---- the Valley: a cave's mouth, a tent, and practice posts nobody's ever been late for
    K.put(L, [("command_war_tent", 172, 130, 8), ("orc_guard_post", 160, 132, 7), ("orc_house_small", 176, 144, 7), ("stv_training_dummy", 162, 142, 3),
              ("stv_training_dummy", 166, 144, 3), ("br_signpost", 160, 122, 5), ("stv_cookfire_orc", 170, 138, 3)], nudge=3)
    # ---- the Outlines: a cart of white stones, and his one chair
    K.put(L, [("br_caravan_wagon", 60, 126, 5), ("wt_stone_cairn", 46, 118, 4), ("wt_stone_cairn", 30, 140, 3), ("br_tauren_tipi", 62, 134, 7), ("stv_cookfire_orc", 58, 132, 3),
              ("br_sandstone_boulders", 90, 116, 4)], nudge=3)
    # ---- the Still Water, the bridges and the coast
    K.put(L, [("stv_palm_young", 18, 22, 8), ("stv_palm_young", 38, 20, 8), ("stv_palm_young", 24, 32, 7), ("stv_palm_young", 40, 30, 7), ("br_oasis_pool", 58, 38, 7)], nudge=3)
    K.put(L, [("br_kodo_tusk_gate", 118, 60, 8), ("br_kodo_tusk_gate", 96, 61, 8), ("ent_orc_palisade_gate", 138, 64, 9, "ce")], solid=False)
    K.put(L, [("stv_palm_young", 190, 100, 8), ("stv_palm_young", 186, 110, 8), ("stv_rowboat", 192, 108, 4), ("stv_driftwood", 190, 120, 3), ("br_sandstone_arch", 184, 34, 8),
              ("br_sandstone_spire", 132, 76, 9), ("br_sandstone_spire", 122, 92, 8), ("nb_fen_willow", 90, 24, 8), ("nb_fen_willow", 114, 104, 8)])
    K.put(L, [("br_sandstone_arch", 104, 178, 10)], solid=False)


dress_module(globals(), SPEC, rock_h=3.0,
             ground=[("red", ("aspen/materials/asp_red_dust.png", 1.10, 0.95, (1.08, 0.94, 0.88)), RED_LAND, 2.0, 9.0),
                     ("tuft", (_B + "sparse_grass.png", 1.12, 0.70, (1.02, 0.98, 0.98)), RED_LAND & S.many([S.ell(x, y, r, r * 0.7, 20 * i, 5, 70 + i) for i, (x, y, r) in enumerate(((128, 52, 15), (182, 24, 15), (132, 130, 15), (176, 100, 16), (150, 40, 10), (186, 130, 11)))]), 2.4, 7.0),
                     ("redder", ("desolace/ground/ds_badland_red.png", 1.06, 1.0, (1.04, 0.96, 0.92)), RED_LAND & S.many([S.ell(134, 20, 16, 14, 0, 4, 61), S.ell(150, 104, 18, 16, 0, 4, 62), S.ell(188, 60, 14, 22, 0, 4, 63), S.ell(120, 150, 16, 12, 0, 4, 64)]), 2.6, 6.0),
                     ("trod", (_B + "savanna_dry_grass.png", 1.0, 0.95, (1.0, 1.0, 0.96)), TROD, 2.6, 6.0),
                     ("beach", ("shimmering_flats/materials/tan_sand_gold.png", 1.06, 0.85), SEA.grow(4.0), 3.2, 3.0),
                     ("line", ("cold_lands/ground/cl_snow_wind.png", 1.02, 0.2, (1.03, 1.0, 0.94)), OUTLINES, 9.0, 0.15, True)],
             glows=[(TROD, (255, 240, 200), 6.0, 0.05)])


def build_layout():
    return K.build(sys.modules[__name__],
                   "It's home, on an ordinary afternoon. Everything's where it ought to be, and nobody here has ever heard of you.",
                   seed=9201, trees=TREES, clutter=CLUTTER, spacing=8.0, grove_keep=0.55)


def generate_caverns_quiet():
    return K.generate(sys.modules[__name__])


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(DOORS), npc=list(NPC_POSITIONS.values()))
