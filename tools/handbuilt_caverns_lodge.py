"""
Hand-built The Long Lodge (150x130), level 60: the hub of the Unwound Hours and the home of the Long Hunt
(docs/caverns_of_time_brief.md, 23 Dec 2026).

THE HALL AND THE SAND. A hunting hall as long as a street, with no roof on it, because there's nothing in here to keep out.
There are four hearths down the middle and none of them burns wood. Gold sand wells up out of them, runs across the floor
between the posts, and goes up the walls of the cavern into the dark. Nobody's camp looks like anybody else's: every
hunter's set up the way they did at home, and home's a different ten thousand years for each of them. The three doors stand
at the far end, and what's behind each has leaked out onto the floor in front of it.

    The Stair ............ south (75,126): up to Tanaris
    The Long Hall ........ the middle (75,34)-(75,98)
    The First Fire ....... west (32,56): the oldest hunters there are, skins and bone
    The Silver Camp ...... south-west (32,92): night elves from before the Sundering
    The Late Camp ........ east (118,56): people who haven't been born yet
    The Quiet Troll's .... south-east (118,92): he won't say when he's from
    The First Door ....... north-west (20,20): the First Morning
    The Third Door ....... north (75,8): the Quiet Azeroth
    The Second Door ...... north-east (130,20): the Night Before

HARD CONTRACTS (world/portal_manager.py)
  (75, 126) <-> The Abyssal Sands
  (16, 18)  <-> The Unnamed Shore      (134, 18) <-> The Lantern Provinces      (75, 5) <-> The Quiet Azeroth
  (118, 42) <-> The Three Nights, shut until its country is (world/zone_gates.py)
"""
import sys

from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module, thin

BAKED_DIR = "assets/tiles/caverns/baked_lodge"
NAME = "The Long Lodge"
W, H = 150, 130

DOORS = {(75, 126): ("The Abyssal Sands", (75, 121)), (16, 18): ("The Unnamed Shore", (21, 21)),
         (134, 18): ("The Lantern Provinces", (129, 21)), (75, 5): ("The Quiet Azeroth", (75, 10)), (118, 42): ("The Three Nights", (118, 47))}
PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items()}
ARRIVALS = [a for _d, a in DOORS.values()]
START = (75, 121)
_G = "gallery_zero/ground/"
SHEET = K.sheet(
    forest_floor=("caverns/ground/cv_g1_04.png", 0.57, 1.0, (1.08, 0.99, 0.92)), forest_grass=("shimmering_flats/materials/tan_sand_gold.png", 0.78, 0.7, (1.0, 0.96, 0.9)),
    fern_floor=(_G + "gz_dust_stone.png", 1.06, 0.8, (1.16, 1.0, 0.82)), root_earth=("shimmering_flats/materials/tan_wadi_gravel.png", 0.72, 0.6, (1.04, 0.98, 0.92)),
    needle_mulch=(_G + "gz_dust_stone.png", 0.92, 0.8, (1.16, 1.0, 0.82)), bluebell=("shimmering_flats/materials/tan_sand_gold.png", 0.8, 0.7, (1.0, 0.96, 0.9)),
    road_centre=("caverns/ground/cv_g1_03.png", 0.84, 1.0, (0.97, 0.99, 1.07)), road_edge=(_G + "gz_dust_stone.png", 1.05, 0.8, (1.16, 1.0, 0.82)),
    elven_paving=("caverns/ground/cv_g1_06.png", 1.36, 1.0, (1.01, 1.02, 0.95)), mossy_cobble=("caverns/ground/cv_g1_06.png", 1.36, 1.0, (1.01, 1.02, 0.95)),
    plaza_stone="shimmering_flats/materials/tan_paving_carved.png", rocky_ground=("shimmering_flats/materials/tan_wadi_gravel.png", 0.7, 0.6, (1.04, 0.98, 0.92)),
    satyr_earth=("shimmering_flats/materials/tan_sand_pebble.png", 0.82, 0.6, (1.04, 0.98, 0.92)),
    cliff_a=("deadwind/ground/dw_rock_wall.png", 1.25, 1.0, (1.12, 1.0, 0.86)), cliff_b=("deadwind/ground/dw_rock_wall.png", 1.1, 1.0, (1.12, 1.0, 0.86)),
    canopy=("deadwind/ground/dw_cave_floor.png", 0.3))

ROADS = {
    "stair": ([(75, 128), (75, 112), (75, 100)], 3.4),
    "hall": ([(75, 100), (75, 66), (75, 32)], 3.0),
    "third": ([(75, 32), (75, 18), (75, 4)], 3.0),
    "first": ([(70, 32), (50, 28), (32, 26), (16, 18)], 2.6),
    "second": ([(80, 32), (100, 28), (118, 26), (134, 18)], 2.6),
    "west": ([(75, 60), (54, 58), (34, 56)], 2.4), "west_south": ([(75, 88), (54, 92), (34, 92)], 2.4),
    "east": ([(75, 60), (96, 58), (116, 56)], 2.4), "east_south": ([(75, 88), (96, 92), (116, 92)], 2.4),
    "west_ring": ([(34, 56), (28, 74), (34, 92)], 1.8), "east_ring": ([(116, 56), (122, 74), (116, 92)], 1.8),
    "market": ([(75, 112), (54, 112), (40, 104), (34, 92)], 2.0), "market_east": ([(75, 112), (96, 112), (110, 104), (116, 92)], 2.0),
}
S = Shapes(W, H, 131)
#: the cavern: round the hall, out to each camp, and up three throats to the doors
CAVE = S.many([S.ell(75, 66, 30, 44, 0, 2.4, 1), S.ell(33, 57, 24, 17, -8, 2.4, 2), S.ell(33, 92, 24, 16, 8, 2.4, 3),
               S.ell(117, 57, 24, 17, 8, 2.4, 4), S.ell(117, 92, 24, 16, -8, 2.4, 5), S.ell(75, 112, 36, 13, 0, 2.2, 6),
               S.stroke([(74, 34), (50, 28), (30, 25), (16, 17)], [12, 9, 10, 12], 1.6, seed=7),
               S.stroke([(76, 34), (100, 28), (120, 25), (134, 17)], [12, 9, 10, 12], 1.6, seed=8),
               S.stroke([(75, 30), (75, 16), (75, 4)], [12, 9, 10], 1.4, seed=9), S.stroke([(75, 108), (75, 129)], [12, 9], 1.2, seed=10)])
ROCK = S.outside(CAVE)
HALL = S.poly([(63, 36), (75, 30), (87, 36), (88, 60), (89, 84), (86, 98), (75, 102), (64, 98), (61, 84), (62, 60)], 0.3)
#: the sand: out of each hearth, between the posts, over the floor and up the wall, coming apart into threads as it climbs
SAND = S.many([K.braid(S, p, [0.5, 0.35, 0.25, 0.25, 0.3, 0.4], 4, [0.8, 1.2, 1.7, 2.4, 3.8, 6.4], seed=20 + i) for i, p in enumerate((
    [(75, 44), (60, 46), (50, 42), (46, 34), (44, 14), (48, -3)], [(75, 44), (92, 45), (104, 41), (110, 33), (106, 14), (104, -3)],
    [(75, 60), (58, 66), (44, 70), (24, 74), (8, 72), (-3, 76)], [(75, 60), (94, 67), (108, 71), (126, 74), (142, 72), (153, 77)],
    [(75, 76), (60, 78), (50, 82), (48, 100), (30, 112), (22, 133)], [(75, 76), (92, 79), (101, 84), (102, 101), (122, 112), (130, 133)],
    [(75, 90), (68, 96), (62, 104), (56, 112), (50, 122), (46, 133)], [(75, 90), (82, 97), (90, 105), (96, 114), (101, 122), (106, 133)]))])
HEARTHS = S.many([S.ell(75, y, 3.2, 2.6) for y in (44, 60, 76, 90)])
#: what's come through each door
MOSS = S.stroke([(12, 14), (22, 20), (36, 25), (44, 27)], [13, 11, 7, 3], 3.0, seed=30)
RED = S.stroke([(75, 2), (75, 12), (75, 24)], [13, 11, 4], 2.6, seed=31)
DUSK = S.stroke([(138, 14), (128, 20), (114, 25), (106, 27)], [13, 11, 7, 3], 3.0, seed=32)
FURS = S.ell(33, 55, 11, 7, 0, 1.6, 33)
LAWN = S.ell(33, 92, 12, 8, 0, 1.8, 34)
IRON = S.rect(108, 48, 128, 62, 0.4, 35)
MUD = S.ell(118, 92, 12, 8, 0, 1.8, 36)

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={},
                rock_rim={}, gaps=[("ell", 75, 125, 5, 6), ("ell", 16, 18, 6, 5), ("ell", 134, 18, 6, 5), ("ell", 75, 6, 5, 6)], fords=[],
                thicket=None, rock=ROCK)
MESAS = RIDGES = WOODS = BELTS = RIVERS = FORDS = MOON_POOLS = BURNED_PATCHES = CORRUPT_PATCHES = BLUEBELL_PATCHES = PAVED_PATCHES = []
LAKES, CLEARINGS, DEEP_SHRINK, NO_FOAM = {}, [(75, 66, 26, 40)], {}, []
LUSH, LIFT, TINT = 0.3, (1.06, 1.02), (1.03, 0.98, 0.92)

NPC_POSITIONS = {
    # ---- the Long Hall
    "cvl_keeper": (75, 38), "cvl_oryon": (75, 33), "cvl_innkeeper": (84, 98), "cvl_cook": (92, 106),
    "cvl_banker": (60, 104), "cvl_general": (42, 111), "cvl_smith": (104, 108), "ct_long_lodge": (82, 68), "cvl_flightmaster": (86, 115),
    # ---- the First Fire, the Silver Camp
    "cvl_flint": (30, 52), "pt_cvl_hide": (40, 60), "pt_cvl_herbs": (24, 62), "cvl_silver": (30, 88), "pt_cvl_cloth": (42, 96),
    # ---- the Late Camp, the Quiet Troll's
    "cvl_late": (118, 52), "pt_cvl_works": (110, 62), "cvl_troll": (120, 88), "pt_cvl_wood": (108, 97),
    # ---- the doors
    "cvl_door_first": (28, 22), "cvl_door_second": (122, 22), "cvl_door_third": (78, 17), "cvl_reader": (66, 116),
}
CAVES = {(16, 18): ("ent_cv_crack_gold", 9, 11), (134, 18): ("ent_cv_crack_violet", 9, 11), (75, 5): ("ent_cv_crack_red", 9, 10), (118, 42): ("ent_tn_three_cracks", 8, 9)}
SUBZONES = [
    ("The Stair", 52, 104, 46, 26, None), ("The Long Hall", 58, 30, 34, 74, None), ("The First Fire", 8, 40, 48, 32, None),
    ("The Silver Camp", 8, 74, 48, 34, None), ("The Late Camp", 94, 40, 48, 32, None), ("The Quiet Troll's", 94, 74, 48, 34, None),
    ("The First Door", 6, 8, 40, 26, None), ("The Second Door", 104, 8, 42, 26, None), ("The Third Door", 62, 2, 28, 26, None),
]
NO_TREES = [(75, 66, 90, 90)]
CHEST_SPOTS = []


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


def satyr_field(P, wp):
    return P.blob(75, 112, 26, 7, 0.6, wp)


def dress(L):
    # ---- the hall: posts down each side, tables between them, and what's been brought back on the walls
    posts = [(x, y) for y in range(38, 100, 9) for x in (61, 89)]
    K.put(L, [("ash_orc_trophy_pole" if i % 3 == 0 else "stv_trophy_pole", x, y, 6) for i, (x, y) in enumerate(posts)], nudge=2)
    K.put(L, [("cv_firepit", 75, y, 5) for y in (44, 60, 76, 90)], nudge=1, road_ok=True)
    K.put(L, [("cv_feast_table", 67, 68, 5), ("cv_feast_table", 84, 56, 5), ("ab_banquet_table", 66, 84, 4), ("cv_feast_table", 84, 84, 5),
              ("mu_kodo_ribcage", 58, 74, 6), ("mu_kodo_ribcage", 93, 50, 6), ("cv_beast_skull", 57, 44, 6), ("fe_elk_skull", 94, 78, 4),
              ("cv_antler_chair", 82, 34, 5), ("cv_weapon_rack", 92, 64, 5), ("cv_sand_fountain", 66, 53, 5), ("cv_sand_fountain", 84, 72, 5), ("cv_hide_map", 66, 38, 5)], nudge=4)
    # ---- the First Fire: skins and bone
    K.put(L, [("br_tauren_tipi", 22, 50, 8), ("br_tauren_tipi", 34, 45, 8), ("mu_split_tent", 44, 50, 6), ("stv_cookfire_orc", 32, 57, 4),
              ("stv_hide_rack", 18, 60, 5), ("mu_qb_hide_rack", 44, 64, 5), ("stv_bone_arch", 50, 58, 7), ("mu_bone_heap_tree", 14, 54, 6),
              ("wt_stone_cairn", 26, 67, 4)])
    # ---- the Silver Camp: a proper camp, with lamps
    K.put(L, [("ash_sentinel_tent", 24, 86, 7), ("ash_sentinel_tent", 40, 86, 7), ("fw_sentinel_tent", 20, 97, 7, "b"), ("mg_moonwell", 32, 98, 6, "b"),
              ("ash_moon_lantern", 28, 93, 4), ("ash_moon_lantern", 38, 91, 4), ("ash_archery_butts", 46, 102, 4), ("ash_sentinel_weapon_rack", 14, 92, 4)])
    # ---- the Late Camp: neat, green and copper, and nobody can say what any of it's for
    K.put(L, [("ab_workbench", 112, 50, 5), ("wt_engine_housing", 126, 50, 5), ("ab_test_core", 104, 56, 4), ("ae_sun_dial", 118, 60, 4, "b"),
              ("fe_small_cabin", 128, 60, 8), ("fe_garden_bed", 134, 56, 4), ("fe_garden_bed", 108, 46, 4), ("wt_bronze_wing", 100, 64, 5)])
    # ---- the Quiet Troll's: a hut, a drum and a lot of charms
    K.put(L, [("stv_troll_hut", 124, 84, 9), ("stv_troll_war_drum", 114, 94, 5), ("stv_troll_fetish_rack", 130, 94, 5), ("stv_troll_cookfire", 118, 98, 4),
              ("stv_troll_charms", 108, 88, 4), ("stv_troll_skull_pile", 134, 86, 4), ("stv_troll_totem", 104, 82, 6)])
    # ---- the foot of the Stair: the inn, the trade and the board
    K.put(L, [("cv_long_lodge", 90, 100, 12), ("bank_tauren", 56, 101, 9, "b"), ("mg_market_stall", 40, 108, 6, "b"), ("gg_forge", 111, 108, 7, "b"),
              ("cv_stable", 88, 120, 9), ("sk_giant_stair", 81, 127, 8), ("cb_board_field", 66, 108, 4, "b"), ("cv_bunkhouse", 102, 100, 9), ("cv_saddle_pile", 96, 118, 4),
              ("stv_crate_stack", 62, 117, 4), ("cv_hourglass", 68, 121, 5)])
    # ---- the doors
    K.put(L, [("mg_glow_mushroom_ring", 34, 28, 4), ("fe_tree_fern", 14, 26, 7), ("fe_tree_fern", 28, 12, 6), ("fe_bigleaf_bush", 38, 20, 4)])
    K.put(L, [("br_termite_mound", 84, 10, 4), ("barrens_cactus", 66, 22, 4, "br")])
    K.put(L, [("dm_lamp_w", 124, 28, 5), ("mg_violet_tree", 134, 25, 8), ("mg_violet_tree", 122, 12, 7), ("dm_planter_w", 114, 30, 4)])
    K.flat(L, [("stv_troll_baskets", 124, 98, 3), ("mg_star_flowers", 130, 27, 3), ("mg_star_flowers", 118, 18, 3), ("sk_clover_patch", 22, 27, 3),
               ("fe_swordferns", 40, 29, 3), ("br_golden_grass_tuft", 83, 21, 3), ("br_golden_grass_tuft", 69, 16, 3)])


dress_module(globals(), SPEC, rock_h=3.4,
             sunk=[(HEARTHS, 0.8), (HALL, -0.5)],
             ground=[("boards", ("caverns/ground/cv_g1_01.png", 0.92, 1.0, (1.07, 0.98, 0.90)), HALL, 6.0, 0.5, True),
                     ("furs", ("caverns/ground/cv_g1_05.png", 0.94, 1.0, (1.09, 0.98, 0.88)), FURS, 3.0, 2.0),
                     ("lawn", ("moonglade/ground/mg_silver_meadow.png", 1.0), LAWN, 3.0, 2.0),
                     ("iron", ("underforge/ground/uf_engine_plates.png", 1.0), IRON, 3.0, 0.4),
                     ("mud", ("stranglethorn/materials/stv_jungle_b.png", 0.95), MUD, 3.0, 2.0),
                     ("moss", ("caverns/ground/cv_g1_25.png", 1.05, 1.0, (0.84, 1.05, 1.40)), MOSS, 3.4, 3.4, True),
                     ("red", ("durotar/06_sun_bleached_red_clay.png", 1.1), RED, 3.4, 3.0, True),
                     ("dusk", ("moonglade/ground/mg_silver_meadow.png", 0.9, 1.0, (0.92, 0.92, 1.16)), DUSK, 3.4, 3.2, True)],
             floor=[("sand", ("caverns/ground/cv_g1_07.png", 1.07, 1.0, (1.05, 1.03, 0.78)), SAND + HEARTHS)],
             glows=[(SAND, (255, 176, 64), 2.6, 0.26), (HEARTHS, (255, 210, 120), 5.0, 0.42), (MOSS, (190, 255, 150), 3.0, 0.10), (RED, (255, 226, 190), 4.0, 0.16),
                    (DUSK, (160, 170, 255), 3.0, 0.14)])


def build_layout():
    return K.build(sys.modules[__name__],
                   "A hunting hall as long as a street, with no roof on it. The sand comes up out of the hearths and goes away up "
                   "the walls into the dark.", seed=9101, trees={"big": [], "mid": [], "small": [], "woods": []}, clutter=[])


def generate_caverns_lodge():
    z = K.generate(sys.modules[__name__])
    z.is_town = True
    return z


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(DOORS), npc=list(NPC_POSITIONS.values()))
