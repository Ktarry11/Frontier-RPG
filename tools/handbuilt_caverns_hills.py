"""
Hand-built The Unfinished Hills (200x180), level 60: the second map of the First Morning (docs/caverns_of_time_brief.md, 23 Dec 2026).

THE DRAWING. Whoever's making the world got about halfway across this map and went home for the day. In the west it's done:
real hills, a real river, grass. Then the river stops. It doesn't end in a lake or a fall, it stops at a cut edge, with the bed
marked out ahead of it in dry round stones. Past that the hills are blocks, squared off and stacked, with the chisel marks in
them, and past the blocks there aren't any hills, only thin gold lines on smooth pale clay showing where they'll go.

    The Finished Side .... the west: hills you'd call hills
    The End of the River . the middle (92,96)
    The Blocks ........... the middle and north: mountains with square corners
    The Clay ............. the east: flat, pale and drawn on
    The Makers' Yard ..... the north-east (176,30): a wall, a gate, and tools as long as a street
    The Plumb Line ....... the south-east (160,140): a weight on a line, hanging from nothing

HARD CONTRACTS (world/portal_manager.py)
  (4, 150) <-> The Unnamed Shore
  (150, 176) <-> The Stopped Sea (later)        (176, 14) <-> The Makers' Yard (later)
"""
from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/caverns/baked_hills"
NAME = "The Unfinished Hills"
W, H = 200, 180
DOORS = {(4, 150): ("The Unnamed Shore", (10, 150)), (150, 176): ("The Stopped Sea", (150, 171)), (176, 14): ("The Makers' Yard", (176, 19))}
#: a dungeon's front stands on its door (tools/handbuilt_caverns_deeps.py)
CAVES = {(176, 14): ('ent_dwarven_vault', 10, 9)}
START = (10, 150)
_M = "moonglade/ground/"
_CLAY = ("cold_lands/ground/cl_snow_wind.png", 0.74, 0.3, (1.06, 0.98, 0.86))
SHEET = K.sheet(
    forest_floor=(_M + "mg_grass.png", 1.2, 1.05, (1.06, 1.04, 0.86)), forest_grass=(_M + "mg_grass_long.png", 1.2, 1.05, (1.06, 1.04, 0.86)),
    fern_floor=(_M + "mg_clover.png", 1.2, 1.05, (1.04, 1.04, 0.88)), root_earth=(_M + "mg_moss.png", 1.2, 1.0, (1.06, 1.04, 0.88)),
    needle_mulch=(_M + "mg_grass.png", 1.1, 1.0, (1.06, 1.04, 0.86)), bluebell=(_M + "mg_wildflowers.png", 1.2, 1.1, (1.06, 1.0, 1.0)),
    road_centre=(_M + "mg_pebbles.png", 1.2, 0.8, (1.06, 1.0, 0.92)), road_edge=(_M + "mg_garden_loam.png", 1.3, 0.8, (1.08, 1.0, 0.9)),
    lake_shallow=(_M + "mg_shallows_stone.png", 1.0, 1.0, (0.96, 1.05, 1.0)), lake_deep=(_M + "mg_lake_mid.png", 0.86, 0.9, (0.9, 1.06, 1.0)),
    stream_bed=_M + "mg_river_stones.png", beach=(_M + "mg_pebbles.png", 1.2, 0.8, (1.0, 1.0, 1.0)), wet_sand=(_M + "mg_pebbles.png", 1.0, 0.8, (1.0, 1.0, 1.0)),
    rocky_ground=("caverns/ground/cv_g1_33.png", 1.08, 1.0, (0.99, 1.00, 1.01)),
    cliff_a=("caverns/ground/cv_g1_32.png", 1.07, 1.0, (1.02, 1.02, 0.95)), cliff_b=("caverns/ground/cv_g1_32.png", 0.98, 1.0, (1.02, 1.02, 0.95)),
    satyr_earth=("caverns/ground/cv_g1_33.png", 0.85, 1.0, (0.97, 0.99, 1.04)))
ROADS = {
    "in": ([(2, 150), (20, 148), (36, 138), (48, 122)], 2.4),
    "river": ([(48, 122), (62, 110), (80, 104), (96, 108)], 2.4),
    "up": ([(48, 122), (40, 98), (46, 74), (62, 56), (86, 46)], 2.2),
    "blocks": ([(96, 108), (112, 92), (112, 68), (126, 50), (150, 42), (170, 38)], 2.4),
    "yard": ([(170, 38), (176, 28), (176, 12)], 3.0),
    "clay": ([(96, 108), (116, 120), (140, 126), (158, 138)], 2.2),
    "south": ([(158, 138), (156, 156), (150, 178)], 2.4),
    "ring": ([(158, 138), (178, 116), (182, 84), (172, 58), (170, 38)], 2.0),
    "bridge": ([(86, 46), (106, 50), (126, 50)], 2.0),
    "low": ([(36, 138), (58, 146), (84, 142), (116, 120)], 2.0),
}
S = Shapes(W, H, 161)
#: the finished hills, round and folded
HILLS = S.many([S.stroke([(-4, 116), (14, 112), (26, 120), (24, 132)], [8, 7, 5, 2.4], 1.6, seed=1), S.stroke([(18, 84), (24, 66), (20, 48), (28, 32)], [3, 7, 8, 3], 1.8, seed=2),
                S.stroke([(56, 88), (66, 78), (80, 76)], [2.6, 5.4, 2.4], 1.4, seed=3), S.stroke([(40, 18), (52, 28), (54, 42)], [8, 6, 2.6], 1.4, seed=4),
                S.stroke([(40, 172), (54, 162), (72, 164)], [7, 5, 3], 1.4, seed=5), S.ell(66, 130, 5.4, 4, 14, 1.2, 6), S.ell(8, 24, 14, 14, 0, 2, 7)])
#: the blocks: the same hills before anybody rounded them off
BLOCKS = S.many([S.poly(p, 0) for p in (
    [(96, 60), (106, 60), (106, 80), (100, 80), (100, 72), (96, 72)], [(120, 60), (142, 60), (142, 66), (132, 66), (132, 84), (120, 84)], [(144, 72), (164, 72), (164, 82), (152, 82), (152, 96), (144, 96)],
    [(98, 20), (118, 20), (118, 28), (110, 28), (110, 42), (98, 42)], [(126, 14), (146, 14), (146, 34), (138, 34), (138, 24), (126, 24)], [(120, 94), (134, 94), (134, 104), (126, 104), (126, 112), (120, 112)],
    [(70, 16), (88, 16), (88, 36), (80, 36), (80, 26), (70, 26)], [(152, 14), (162, 14), (162, 32), (152, 32)], [(86, 84), (96, 84), (96, 94), (86, 94)])])
YARD = S.rect(150, -4, 206, 8) + S.rect(186, 8, 206, 40) + S.rect(160, 8, 166, 24)
RIVER = S.stroke([(66, -6), (62, 14), (70, 34), (84, 58), (78, 76), (74, 92), (82, 98), (92, 96)], [4.6, 4.4, 4.2, 4.2, 4.4, 4.4, 4.4, 4.4], 0.8, seed=8) - S.poly([(92.5, 80), (120, 80), (120, 116), (92.5, 116)], 0)
BED = S.stroke([(90, 96), (104, 98), (118, 116), (130, 136), (128, 158), (134, 186)], [4.0, 4.0, 3.8, 3.6, 3.2, 2.8], 0.5, seed=9) - S.poly([(60, 60), (92.4, 60), (92.4, 130), (60, 130)], 0)
#: how much of it's been done: grass to here, cut stone to there, clay the rest
CUT = S.poly([(92, -6), (96, 30), (90, 60), (98, 84), (94, 108), (104, 130), (98, 156), (104, 186), (206, 186), (206, -6)], 3.0, smooth=True, seed=10)
CLAY = S.poly([(146, 100), (120, 114), (108, 132), (112, 156), (106, 186), (206, 186), (206, 44), (184, 46), (168, 62), (170, 86)], 2.0, smooth=True, seed=11)


def _line(pts, w=0.55, smooth=True):
    return S.stroke(pts, w, 0, smooth)


#: the plan: rings where a hill will go, a grid, a road, and one long arc measured off from the plumb line
LINES = S.many([S.ring(176, 104, r, 0.6, 0, 30 + int(r), 0.78) for r in (4, 8, 12.5, 17)] + [S.ring(134, 146, r, 0.6, 0, 60 + int(r), 0.7) for r in (4, 7.5, 11)]
               + [_line([(150 + 6 * i, 118), (150 + 6 * i, 172)], 0.42, False) for i in range(8)] + [_line([(146, 124 + 8 * i), (196, 124 + 8 * i)], 0.42, False) for i in range(6)]
               + [_line([(110, 178), (120, 150), (142, 130), (170, 128), (196, 140)]), _line([(170, 60), (188, 70), (194, 92), (190, 118)]), _line([(160, 140), (196, 60)], 0.42, False)])
MARKS = S.many([_line([(100 + 5.4 * i, 44 + (i % 3) * 3), (100 + 5.4 * i, 58 + (i % 4) * 5)], 0.3, False) for i in range(11)])

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={},
                rock_rim={"north": 4, "west": 5, "south": 4}, gaps=[("ell", 3, 150, 9, 8), ("ell", 150, 177, 9, 8), ("ell", 176, 16, 9, 18)], fords=[], thicket=None,
                rock=HILLS + BLOCKS + YARD, water=RIVER - S.stroke([(56, 54), (92, 47)], 4.4, 0, False), water_deep=2.2)
CLEARINGS = [(10, 150, 10, 8), (176, 32, 12, 10), (160, 140, 14, 11), (96, 104, 12, 8)]
BLUEBELL_PATCHES = [(38, 108, 9, 6), (60, 150, 10, 6)]
TRODDEN = [(176, 34, 11, 7)]
LIFT, TINT = (1.04, 1.30), (1.03, 1.01, 0.96)
NPC_POSITIONS = {"cvh_mason": (100, 114), "cvh_hunter": (170, 32), "cvh_shepherd": (34, 112), "cvh_measurer": (154, 134), "cvh_lost_maker": (112, 74)}
SUBZONES = [
    ("The Finished Side", 6, 84, 50, 70, None), ("The High Folds", 8, 10, 60, 72, None), ("The End of the River", 72, 82, 36, 36, None), ("The Blocks", 94, 12, 66, 70, None),
    ("The Clay", 108, 98, 88, 34, None), ("The Yard Wall", 160, 8, 36, 42, None), ("The Plumb Line", 142, 132, 54, 44, None), ("The Dry Bed", 104, 132, 36, 46, None),
]
NO_TREES = [(10, 150, 9, 7), (176, 32, 12, 12), (160, 140, 40, 40), (180, 90, 24, 44), (130, 60, 36, 50), (134, 150, 34, 34), (112, 100, 16, 30)]
CHEST_SPOTS = [(16, 100), (60, 66), (30, 168), (88, 156), (114, 32), (140, 90), (190, 120), (186, 160), (148, 54), (120, 168)]
TREES = {"big": [(K.CV + "cv_giant_fern.png", 9), (K.FE + "fe_bigleaf_maple.png", 12), (K.ASH + "ash_giant_ash_tree.png", 13)],
         "mid": [(K.FE + "fe_tree_fern.png", 8), (K.MG + "mg_sapling.png", 6), (K.FE + "fe_flower_shrub.png", 4)],
         "small": [(K.FE + "fe_bigleaf_bush.png", 4), (K.FE + "fe_swordferns.png", 3)], "woods": [(K.FE + "fe_bigleaf_maple.png", 12)]}
CLUTTER = [(0.010, 26, "fe_swordferns", 3, K.FE), (0.018, 18, "fe_highland_flowers", 3, K.FE), (0.026, 20, "sk_boulder", 3, K.SK), (0.031, 12, "fe_moss_boulder", 4, K.FE)]


def dress(L):
    # ---- the End of the River: a level, a stack of stone, and a stool somebody means to come back to
    K.put(L, [("sk_dais", 100, 90, 4), ("cv_river_coil", 104, 106, 5), ("cv_plumb_frame", 88, 108, 7), ("cv_clay_shelf", 110, 112, 5)])
    # ---- the Blocks: columns lying about in the order they'll be wanted
    K.put(L, [("cv_spare_peak", 116, 52, 9), ("cv_great_hammer", 136, 74, 5), ("cv_spare_boulders", 112, 86, 5), ("sk_rock_pillar", 150, 50, 7), ("sk_rock_pillar", 158, 52, 7),
              ("sk_rock_pillar", 166, 52, 7), ("cv_half_bear", 92, 54, 9), ("sk_crystal_gold", 128, 92, 4)])
    # ---- the Yard's gate, and what's leaning on the wall beside it
    K.put(L, [("cv_great_chisel", 168, 30, 10), ("sk_giant_head", 184, 50, 9), ("sk_ancient_arch", 176, 24, 12), ("sk_engine_pylon", 164, 40, 6), ("ab_crane", 156, 38, 8)])
    # ---- the Plumb Line, and one tree they'd tried out to see how it looked
    K.put(L, [("sk_sky_chain", 160, 136, 11), ("sk_dais", 160, 139, 5), ("ash_giant_ash_tree", 184, 148, 12), ("cv_clay_animals", 172, 160, 4), ("sk_rune_plate", 150, 150, 3)])


dress_module(globals(), SPEC, rock_h=3.0, sunk=[(BED, 1.6)],
             ground=[("cut", ("caverns/ground/cv_g1_31.png", 0.89, 1.0, (1.00, 1.00, 1.00)), CUT, 3.0, 3.0, True),
                     ("clay", _CLAY, CLAY, 5.0, 4.0, True), ("bed", ("caverns/ground/cv_g1_36.png", 0.78, 1.0, (0.99, 1.02, 0.99)), BED, 7.0, 0.8, True),
                     ("line", ("shimmering_flats/materials/tan_sand_gold.png", 0.86, 1.15), LINES, 9.0, 0.1, True)],
             glows=[(LINES, (255, 214, 120), 1.2, 0.22)])
K.install(globals(), SPEC, "Half the hills are done. The river stops at a cut edge, and past it there's nothing but clay with gold lines drawn on it.", 9311,
          TREES, CLUTTER, spacing=7.0, grove_keep=0.6)
