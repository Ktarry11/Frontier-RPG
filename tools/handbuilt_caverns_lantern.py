"""
Hand-built The Lantern Provinces (210x180), level 60: the first map of the Night Before (docs/caverns_of_time_brief.md, 23 Dec 2026).

THE MOON THEY DUG. It's the evening before the Sundering, and nobody knows. The empire's rich and the harvest's in, so tonight
there's a festival. The whole province is a garden, and in the middle of it the old queens had a lake dug in the shape of a
crescent moon, a quarter of a mile from tip to tip, with straight canals running out from it like light. There's a lantern on
every bridge, and a paper boat for everybody who's ever going to be born. Past the last canal the fields are ordinary fields,
and the people in them are making plans for next year.

    The Moonlit Door ..... the west bank (6,96)
    The Moon ............. the middle: the lake, and the Isle in its arms (104,92)
    The Festival Green ... in the crescent's arms: tables, music, games
    The Long Canals ...... out from it, five of them, all straight
    The Terraces ......... the north: orchards, in steps
    The Night Farms ...... the south: furrows, hay and a mill
    The Glasshouses ...... the south-east (172,140)
    The Moon Road ........ the east edge (206,70): on to the capital

HARD CONTRACTS (world/portal_manager.py)
  (4, 96)   <-> The Long Lodge        (206, 70) <-> The Moon Road
"""
import math

from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/caverns/baked_lantern"
NAME = "The Lantern Provinces"
W, H = 210, 180
DOORS = {(4, 96): ("The Long Lodge", (10, 96)), (206, 70): ("The Moon Road", (201, 70)), (13, 40): ("Lanternwake", (18, 40))}
START = (10, 96)
_M, _D = "moonglade/ground/", "dire_maul/ground/"
NIGHT = (0.90, 0.94, 1.14)
SHEET = K.sheet(
    forest_floor=("caverns/ground/cv_g2_01.png", 0.80, 1.0, (1.02, 0.99, 0.99)), forest_grass=(_M + "mg_silver_meadow.png", 1.05, 0.9, (0.94, 0.96, 1.1)), fern_floor=(_M + "mg_grass.png", 0.98, 0.62, NIGHT),
    root_earth=(_M + "mg_grass_long.png", 0.98, 0.62, NIGHT), needle_mulch=("caverns/ground/cv_g2_01.png", 0.75, 1.0, (1.02, 0.99, 1.00)), bluebell=(_M + "mg_petal_carpet.png", 1.05, 0.95, (1.0, 0.96, 1.06)),
    road_centre=("caverns/ground/cv_g2_02.png", 0.94, 1.0, (0.99, 0.99, 1.02)), road_edge=(_D + "dm_soil_w.png", 1.0, 0.7, NIGHT), elven_paving=("caverns/ground/cv_g2_03.png", 0.90, 1.0, (1.00, 0.98, 1.01)),
    mossy_cobble=(_M + "mg_moon_flags.png", 1.1, 0.7, (0.96, 0.97, 1.08)), plaza_stone=("caverns/ground/cv_g2_03.png", 0.90, 1.0, (1.00, 0.98, 1.01)),
    lake_shallow=("caverns/ground/cv_g2_05.png", 1.61, 1.0, (1.02, 1.03, 0.97)), lake_deep=(_M + "mg_lake_mid.png", 0.66, 0.85, (0.9, 0.94, 1.14)), moon_water=(_M + "mg_lake_mid.png", 0.7, 0.85, (0.9, 0.94, 1.14)),
    stream_bed=_M + "mg_shallows_stone.png", beach=("caverns/ground/cv_g2_03.png", 0.87, 1.0, (1.00, 0.98, 1.02)), wet_sand=(_D + "dm_marble_w.png", 0.8, 0.6, (0.96, 0.97, 1.08)),
    rocky_ground=(_M + "mg_pale_stone.png", 1.0, 0.7, NIGHT), cliff_a=("caverns/ground/cv_g2_12.png", 1.17, 1.0, (1.07, 0.97, 0.97)), cliff_b=("caverns/ground/cv_g2_12.png", 1.07, 1.0, (1.07, 0.97, 0.97)),
    satyr_earth=(_D + "dm_soil_w.png", 1.0, 0.7, NIGHT))
CX, CY = 104, 92
S = Shapes(W, H, 171)
MOON = S.ell(CX, CY, 44, 40, 0, 0.3, 1) - S.ell(CX + 13, CY - 2, 34, 32, 0, 0.3, 2)
ISLE = S.ell(74, 98, 5.4, 4.6, 0, 0.5, 3)


def _ray(a, r0, r1, w):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return S.stroke([(CX + r0 * c, CY + r0 * 0.92 * s), (CX + r1 * c, CY + r1 * 0.92 * s)], w, 0, False)


RAYS = S.many([_ray(200, 42, 112, 3.4), _ray(236, 42, 116, 3.4), _ray(118, 42, 112, 3.4), _ray(152, 42, 124, 3.4), _ray(268, 40, 104, 3.2)])
ARC = S.ring(CX, CY, 66, 3.2, 0, 5, 0.94) & S.poly([(0, 0), (112, 0), (CX, CY), (90, 180), (0, 180)], 0)
WATER = (MOON - ISLE) + RAYS + ARC
#: the bridges: where the roads go over
BRIDGES = S.many([S.stroke(p, 4.0, 0, False) for p in ([(16, 96), (46, 96)], [(46, 60), (60, 44)], [(60, 24), (76, 24)], [(38, 128), (52, 140)], [(92, 20), (116, 20)],
                                                        [(66, 98), (90, 98)], [(54, 98), (72, 98)], [(44, 150), (76, 150)], [(20, 60), (40, 60)], [(96, 148), (70, 142)], [(14, 118), (30, 124)])])
ROADS = {
    "in": ([(2, 96), (20, 96), (46, 96), (62, 98), (76, 98), (92, 96), (112, 92)], 2.8),
    "ringn": ([(46, 96), (46, 74), (54, 52), (72, 36), (96, 28), (124, 32), (148, 46), (156, 70)], 2.4),
    "rings": ([(46, 96), (48, 118), (62, 138), (86, 150), (118, 150), (144, 136), (156, 112), (156, 70)], 2.4),
    "east": ([(112, 92), (136, 86), (156, 70), (180, 68), (208, 70)], 3.0),
    "terrace": ([(96, 28), (96, 12)], 2.0), "orchard": ([(148, 46), (166, 32), (178, 18)], 2.0), "glass": ([(144, 136), (160, 142), (176, 140)], 2.0),
    "farm": ([(86, 150), (84, 168)], 2.0), "farm2": ([(84, 164), (110, 168), (136, 162), (144, 136)], 1.8), "west": ([(46, 74), (26, 62), (22, 44), (13, 40)], 1.8),
}
#: clipped hedge, in the shapes a gardener likes
HEDGE = S.many([S.poly([(16, 10), (52, 10), (52, 12.4), (18.4, 12.4), (18.4, 34), (16, 34)], 0), S.poly([(24, 18), (44, 18), (44, 20.4), (26.4, 20.4), (26.4, 32), (24, 32)], 0),
                S.ring(190, 30, 9, 2.2, 0, 8) - S.rect(178, 28, 202, 32), S.ring(18, 142, 10, 2.2, 0, 9) - S.rect(16, 126, 20, 160),
                S.poly([(126, 10), (160, 10), (160, 12.4), (126, 12.4)], 0), S.poly([(130, 18), (156, 18), (156, 20.4), (130, 20.4)], 0), S.poly([(134, 26), (152, 26), (152, 28.4), (134, 28.4)], 0),
                S.poly([(186, 92), (188.4, 92), (188.4, 124), (186, 124)], 0), S.poly([(172, 100), (174.4, 100), (174.4, 124), (172, 124)], 0), S.poly([(160, 88), (184, 88), (184, 90.4), (160, 90.4)], 0)])
FIELDS = [S.poly(p, 0.4, seed=20 + i) for i, p in enumerate(([(92, 156), (116, 156), (112, 172), (92, 172)], [(120, 154), (138, 144), (142, 158), (118, 168)], [(30, 158), (62, 158), (74, 172), (30, 172)],
                                                              [(8, 104), (32, 104), (32, 116), (8, 116)]))]
FURROWS = S.many(FIELDS)
GREEN = S.ell(118, 92, 24, 21, 0, 1.0, 30)
PETALS = S.many([S.ell(x, y, rx, ry, 0, 3, 40 + i) for i, (x, y, rx, ry) in enumerate(((180, 24, 18, 11), (144, 22, 15, 10), (60, 74, 9, 6), (176, 112, 11, 11)))])

LAMPS = ((44, 92), (62, 94), (70, 92), (90, 93), (44, 64), (60, 40), (92, 24), (118, 24), (46, 120), (60, 142), (80, 146), (98, 153), (152, 74), (164, 66), (184, 64), (196, 74), (24, 92), (30, 100), (136, 82), (146, 132))
LIT = S.many([S.ell(x, y - 2, 0.6, 0.6) for (x, y) in LAMPS])

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 4, "south": 4, "east": 4, "west": 4},
                gaps=[("ell", 4, 96, 9, 8), ("ell", 206, 70, 9, 8)], fords=[], thicket=None, rock=HEDGE, water=WATER - BRIDGES, water_deep=1.5)
CLEARINGS = [(10, 96, 8, 7), (118, 92, 26, 22), (200, 70, 9, 8), (176, 140, 12, 9)]
PAVED_PATCHES = [(112, 92, 8, 6), (74, 98, 6, 5)]
TRODDEN = [(118, 92, 18, 14)]
LIFT, TINT = (1.04, 1.42), (0.95, 0.96, 1.08)
NPC_POSITIONS = {
    "cvn_door_hunter": (14, 91), "cvn_hostess": (118, 88), "cvn_boatman": (54, 100), "cvn_baker": (126, 96), "cvn_astronomer": (92, 14), "cvn_farmer": (90, 164),
    "cvn_glazier": (168, 138), "cvn_captain": (192, 66), "cvn_grandmother": (110, 100), "cvn_steward": (160, 30),
}
CAVES = {(13, 40): ("ent_town_highelf_gate", 9, 8), (4, 96): ("ent_moonlit_arch", 10, 9)}
SUBZONES = [
    ("The Moonlit Door", 0, 84, 24, 26, None), ("The Festival Green", 92, 68, 52, 48, None), ("The Moon", 58, 50, 60, 86, None), ("The Terraces", 60, 2, 100, 42, None),
    ("The Night Farms", 28, 142, 118, 36, None), ("The Glasshouses", 152, 126, 50, 40, None), ("The West Gardens", 4, 4, 54, 76, None), ("The Outer Gate", 170, 50, 38, 40, None),
    ("The Rose Walk", 156, 86, 48, 40, None),
]
NO_TREES = [(10, 96, 8, 7), (118, 92, 26, 22), (201, 70, 8, 7), (104, 164, 14, 9), (130, 156, 13, 11), (52, 166, 24, 8), (20, 110, 13, 7), (174, 140, 16, 11)]
CHEST_SPOTS = [(34, 26), (76, 16), (120, 40), (166, 46), (196, 100), (180, 156), (112, 140), (40, 134), (14, 152), (60, 118)]
TREES = {"big": [(K.MG + "mg_violet_tree.png", 11), (K.MG + "mg_blossom_tree.png", 11), (K.SK + "sk_silver_tree.png", 11)],
         "mid": [(K.MG + "mg_blossom_tree.png", 9), (K.MG + "mg_silver_birch.png", 9), (K.MG + "mg_violet_tree.png", 8)],
         "small": [(K.DM + "dm_planter_w.png", 4), (K.MG + "mg_flower_hedge.png", 3), (K.MG + "mg_moon_lilies.png", 3)], "woods": [(K.MG + "mg_violet_tree.png", 11)]}
CLUTTER = [(0.010, 22, "mg_star_flowers", 3, K.MG), (0.018, 22, "mg_moon_lilies", 3, K.MG), (0.026, 18, "mg_lupins", 3, K.MG), (0.031, 10, "mg_nightbloom", 3, K.MG)]


def dress(L):
    # ---- the Festival Green
    K.put(L, [("dm_banquet_w", 108, 84, 4), ("dm_banquet_w", 118, 80, 4), ("dm_banquet_w", 128, 86, 4), ("dm_banquet_w", 104, 98, 4), ("dm_harp", 120, 100, 5), ("dm_fountain_w", 114, 91, 6),
              ("mg_market_stall", 134, 96, 6), ("mg_market_stall", 130, 104, 6), ("ash_market_stall", 112, 106, 5), ("cv_pavilion", 126, 76, 10), ("cv_pavilion", 100, 76, 10)], nudge=4)
    # ---- a lamp at both ends of every bridge
    K.put(L, [("ash_moon_lantern", x, y, 4) for (x, y) in LAMPS], nudge=3)
    # ---- the Isle, the Terraces and an old man with a ring of silver
    K.put(L, [("ash_elune_statue", 74, 94, 7), ("dm_orrery", 100, 12, 7), ("ae_sun_dial", 86, 10, 4), ("cv_elf_mansion", 76, 32, 12), ("cv_elf_farmhouse", 110, 14, 9), ("cv_elf_mansion", 170, 26, 12),
              ("sk_blossom_tree", 142, 16, 8), ("sk_blossom_tree", 150, 24, 8), ("sk_blossom_tree", 138, 24, 8), ("sk_blossom_tree", 156, 16, 8)])
    # ---- the Night Farms
    K.put(L, [("cv_elf_farmhouse", 78, 160, 10), ("ash_hay_pile", 72, 166, 4), ("ash_hay_pile", 90, 158, 4), ("cs_windmill", 146, 164, 12), ("cv_elf_farmhouse", 20, 164, 9), ("mg_garden_beds", 22, 120, 5)])
    # ---- the Glasshouses, the Rose Walk, the Outer Gate
    K.put(L, [("dm_glasshouse_w", 172, 134, 10), ("dm_glasshouse_w", 184, 146, 10), ("dm_glasshouse_w", 166, 152, 9), ("dm_bench_w", 180, 104, 3), ("dm_column_w", 178, 94, 6), ("dm_column_w", 166, 94, 6),
              ("mg_elven_pillar", 198, 62, 7), ("mg_elven_pillar", 198, 78, 7), ("ash_sentinel_tent", 188, 78, 7), ("ash_sentinel_banner", 190, 60, 5)])
    K.put(L, [("wt_rowboat", 84, 124, 4), ("wt_rowboat", 68, 80, 4), ("wt_rowboat", 98, 56, 4), ("ash_canoe_jetty", 72, 106, 4)], solid=False, shore_ok=True)


dress_module(globals(), SPEC, rock_h=1.6,
             ground=[("coping", ("caverns/ground/cv_g2_03.png", 0.96, 1.0, (1.00, 0.98, 1.02)), WATER.grow(1.1), 6.0, 0.2),
                     ("green", ("caverns/ground/cv_g2_01.png", 0.98, 1.0, (0.98, 1.09, 0.88)), GREEN, 3.0, 2.0), ("furrow", ("caverns/ground/cv_g2_04.png", 0.85, 1.0, (0.97, 0.96, 1.09)), FURROWS, 5.0, 0.3),
                     ("petal", ("caverns/ground/cv_g2_06.png", 0.89, 1.0, (0.95, 0.88, 1.23)), PETALS, 2.6, 6.0)],
             glows=[(MOON, (170, 200, 255), 5.0, 0.16), (GREEN, (255, 200, 120), 9.0, 0.12), (LIT, (255, 208, 130), 7.0, 0.34)])
K.install(globals(), SPEC, "A garden the size of a country, with a lake in it dug like a crescent moon. There's a festival tonight, and everybody's making plans.", 9321,
          TREES, CLUTTER, spacing=7.4, grove_keep=0.5)
