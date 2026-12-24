"""
Hand-built The Stopped Sea (200x180), level 60: what's under the First Morning (docs/caverns_of_time_brief.md, 23 Dec 2026).

THE LAST DAY. This is the other end of the same shore. The sun got as far as the edge of the sea and it hasn't finished going down,
and nothing since then has moved. You can walk on the water, because it's forgotten how to let you in. The waves are standing where
they stood, taller than houses, with the light coming through them. There's a road of gold from the beach to the sun, and
everybody who comes here ends up walking along it, because there's nowhere else that you'd go.

One thing still moves. There's a wind left. It goes round and round the south of the sea, looking for somebody, and it's worn a track.

    The Last Beach ....... the west: five prints as big as lakes come down out of the grass and into the sea, and stop
    The Sun Road ......... from the beach (20,86) to the sun (190,70)
    The Standing Waves ... the north: nine of them, and you walk between
    The Great One ........ north-east (150,34): the biggest wave there ever was, curled right over, with a way through
    The Ship ............. (92,42): halfway up a wave, with its sails full
    The Round ............ the south (100,140): where the last wind goes
    The Light ............ south-east (170,146): a lighthouse with its lamp lit
    The Sun .............. the east edge

HARD CONTRACTS (world/portal_manager.py)
  (4, 90) <-> The Unfinished Hills (150,176)
  (194, 72) <-> The Red Court (later)        (176, 140) <-> The Hour That Stuck (later)
"""
from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/caverns/baked_stopped"
NAME = "The Stopped Sea"
W, H = 200, 180
DOORS = {(4, 90): ("The Unfinished Hills", (10, 90)), (194, 72): ("The Red Court", (188, 72)), (176, 146): ("The Hour That Stuck", (176, 151))}
#: a dungeon's front stands on its door (tools/handbuilt_caverns_deeps.py)
CAVES = {(176, 146): ('sk_lighthouse', 13, 15)}
START = (10, 90)
_A, _S, _M = "azshara/ground/az_", "sky/ground/", "moonglade/ground/"
DUSK = (1.12, 0.97, 0.90)
SEA_ = ("azshara/ground/az_sea_deep.png", 1.45, 0.85, (1.06, 0.92, 1.12))
SHEET = K.sheet(
    forest_floor=("caverns/ground/cv_g1_13.png", 1.08, 1.0, (0.64, 1.02, 1.18)), forest_grass=("caverns/ground/cv_g1_13.png", 1.18, 1.0, (0.70, 1.02, 1.15)), fern_floor=("caverns/ground/cv_g1_13.png", 1.00, 1.0, (0.62, 1.01, 1.19)), root_earth=("caverns/ground/cv_g1_13.png", 1.08, 1.0, (0.64, 1.02, 1.18)), needle_mulch=("caverns/ground/cv_g1_13.png", 1.11, 1.0, (0.69, 1.02, 1.16)),
    bluebell=(_A + "sea_shallow.png", 0.95, 0.7, DUSK), road_centre=(_A + "sea_deep.png", 1.85, 0.8, (1.06, 0.95, 1.08)), road_edge=(_A + "sea_deep.png", 1.6, 0.85, (1.06, 0.92, 1.12)), plaza_stone=(_A + "wet_sand.png", 1.0, 0.8, DUSK),
    rocky_ground=(_A + "sea_shallow.png", 0.8, 0.9, (0.9, 1.0, 1.04)), cliff_a=("caverns/ground/cv_g1_16.png", 1.69, 1.0, (1.05, 1.03, 0.95)), cliff_b=("caverns/ground/cv_g1_16.png", 1.57, 1.0, (1.05, 1.03, 0.95)),
    lake_shallow=(_A + "sea_deep.png", 0.8, 0.9, (0.9, 0.86, 1.2)), lake_deep=("gallery_zero/ground/gz_black_water.png", 0.9, 0.9, (0.9, 0.9, 1.1)), beach=(_A + "storm_surf.png", 1.4, 0.3, (1.1, 1.0, 0.98)), wet_sand=(_A + "sea_shallow.png", 0.95, 0.75, DUSK),
    lake_mud=(_A + "sea_shallow.png", 0.9, 0.75, DUSK), moon_rim=(_A + "storm_surf.png", 1.3, 0.3, (1.1, 1.0, 0.98)), stream_bed=(_A + "sea_shallow.png", 0.9, 0.75, DUSK),
    satyr_earth=(_A + "shell_beach.png", 1.02, 0.9, DUSK))
S = Shapes(W, H, 211)
ROADS = {
    "sun": ([(38, 83), (56, 80), (96, 76), (140, 73), (176, 72), (196, 72)], 4.2),
    "waves": ([(40, 82), (44, 62), (58, 44), (62, 24), (86, 18), (112, 26), (122, 44), (138, 52), (152, 50)], 2.6), "through": ([(152, 50), (150, 36), (158, 18), (176, 16)], 2.6), "back": ([(176, 16), (184, 36), (178, 56), (176, 72)], 2.4),
    "ship": ([(62, 60), (78, 58), (92, 56)], 2.2), "down": ([(60, 80), (62, 104), (70, 118)], 2.4), "light": ([(140, 73), (148, 96), (160, 118), (166, 138)], 2.4), "cross": ([(136, 128), (152, 134), (166, 138)], 2.2),
}
SHORE = S.poly([(-6, -6), (30, -6), (26, 14), (34, 34), (24, 56), (30, 74), (26, 96), (36, 118), (26, 140), (34, 160), (28, 186), (-6, 186)], 1.8, smooth=True, seed=1)
WET = SHORE.grow(5)
GRASS = S.poly([(-6, -6), (16, -6), (12, 18), (18, 38), (10, 60), (12, 78), (8, 100), (16, 124), (8, 146), (14, 170), (10, 186), (-6, 186)], 1.4, smooth=True, seed=2)
#: the same feet as the first morning's, coming the other way at the end of everything
PRINTS = S.many([S.ell(14, 26, 9, 6, 70, 0.6, 3), S.ell(24, 50, 9, 6, 110, 0.6, 4), S.ell(20, 116, 9, 6, 76, 0.6, 5), S.ell(28, 146, 9, 6, 100, 0.6, 6)])
#: the waves: long combs, all leaning the same way, thick in the middle and thin at the ends
_W = [([(44, 34), (52, 26), (56, 12), (54, 2)], 6.4), ([(70, 38), (80, 34), (90, 36), (100, 46)], 7.6), ([(72, 8), (88, 6), (102, 10)], 5.4), ([(102, 58), (112, 56), (120, 60)], 4.0), ([(108, 38), (112, 26), (108, 14)], 6.6),
      ([(38, 48), (46, 50), (52, 56)], 3.6), ([(126, 30), (132, 18), (128, 4)], 6.0)]
#: the white on each one, all along the edge it's about to fall over
def _crest(pts, w, dy=0.42, seed=1):
    return S.stroke([(x + w * dy * 0.55, y + w * dy) for x, y in pts], [w * .12] + [w * .34] * (len(pts) - 2) + [w * .12], 0.9, seed=seed)


WAVES = S.many([S.stroke(p, [w * .22] + [w] * (len(p) - 2) + [w * .25], 1.0, seed=10 + i) for i, (p, w) in enumerate(_W)])
#: the Great One, curled right over: a wall with a hole in the middle that you go through
GREAT = (S.stroke([(124, 58), (134, 44), (146, 34), (160, 30), (172, 34), (178, 46), (172, 54)], [2, 8, 13, 14, 11, 6, 2], 1.2, seed=20) - S.stroke([(152, 52), (150, 36), (158, 16)], 4.4, 0.6, seed=21)
         + S.stroke([(140, 14), (150, 8), (168, 6)], [2, 6, 2], 0.8, seed=22))
_SW = [([(84, 104), (96, 98), (110, 102)], 4), ([(176, 98), (184, 104), (186, 116)], 5), ([(48, 166), (62, 172), (80, 168)], 4.6), ([(120, 166), (138, 172), (152, 164)], 5)]
SWELL = S.many([S.stroke([(84, 104), (96, 98), (110, 102)], [1.4, 4, 1.4], 0.8, seed=23), S.stroke([(176, 98), (184, 104), (186, 116)], [1.6, 5, 1.6], 0.8, seed=24), S.stroke([(48, 166), (62, 172), (80, 168)], [1.6, 4.6, 1.6], 0.8, seed=25),
                S.stroke([(120, 166), (138, 172), (152, 164)], [1.6, 5, 1.6], 0.8, seed=26)])
REEF = S.many([S.ell(170, 148, 17, 11, 0, 1.6, 27), S.ell(184, 160, 9, 7, 0, 1.4, 28)])
COMBS = WAVES + GREAT + SWELL
#: where each wave got its water: the hollow in front of it, right down to the dark
TROUGH = S.many([S.ell(86, 48, 9, 4.2, 14, 1.0, 30), S.ell(126, 66, 6, 3, -10, 0.8, 31), S.ell(48, 18, 3.6, 8, 8, 0.8, 32), S.ell(140, 22, 5, 8, 20, 0.8, 33), S.ell(166, 46, 8, 4.4, 10, 0.8, 34), S.ell(98, 108, 8, 3, 0, 0.8, 35)]) - S.stroke([(152, 52), (150, 36), (158, 16)], 6, 0)
#: the last wind's track: big, loose, and open in three places
ROUND = (S.ring(100, 140, 34, 4.4, 2.0, 40, 0.70) + S.ring(102, 141, 15, 2.2, 1.6, 41, 0.74)) - S.many([S.rect(60, 128, 72, 138), S.rect(128, 124, 142, 136)])
SUN = S.ell(210, 72, 34, 40, 0, 0.4, 42)
GOLD = S.poly([(22, 84), (60, 76), (110, 69), (150, 62), (206, 46), (206, 98), (150, 84), (110, 82), (60, 86), (22, 90)], 1.4, smooth=True, seed=43)
CREST = S.many([_crest(p, w, seed=50 + i) for i, (p, w) in enumerate(_W + _SW)] + [S.stroke([(130, 62), (142, 52), (153, 46)], [0.8, 3.0, 2.0], 0.9, seed=70), S.stroke([(163, 44), (172, 50), (173, 57)], [2.0, 3.0, 0.8], 0.9, seed=71),
               S.stroke([(144, 17), (152, 12), (166, 9)], [0.6, 1.8, 0.6], 0.8, seed=72)])
FOAM = COMBS.grow(1.4) - COMBS
STREAK = S.many([S.stroke([(x, y), (x + 9, y - 1.6), (x + 19, y - 1)], [0.2, 0.7, 0.2], 0.5, seed=80 + i) for i, (x, y) in enumerate(((44, 100), (120, 104), (150, 90), (112, 66), (70, 70), (160, 108), (42, 146), (128, 118), (172, 124), (66, 90)))])

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 4, "south": 4, "west": 4, "east": 3},
                gaps=[("ell", 4, 90, 9, 9), ("ell", 194, 72, 9, 12), ("ell", 176, 140, 8, 6)], fords=[], thicket=None, rock=COMBS, water=TROUGH, water_deep=1.6)
CLEARINGS = [(12, 90, 10, 9), (100, 140, 12, 8), (170, 142, 10, 6), (184, 72, 9, 9)]
LIFT, TINT = (1.02, 1.22), (1.08, 0.97, 0.95)
NPC_POSITIONS = {"cvt_door_hunter": (15, 84), "cvt_beachcomber": (24, 108), "cvt_captain": (92, 57), "cvt_timekeeper": (164, 134), "cvt_painter": (120, 80), "cvt_listener": (100, 140), "cvt_wife": (184, 66)}
SUBZONES = [
    ("The Last Beach", 0, 0, 34, 180, None), ("The Sun Road", 34, 66, 122, 24, None), ("The Standing Waves", 36, 0, 86, 64, None), ("The Great One", 122, 0, 62, 60, None), ("The Round", 58, 104, 84, 70, None),
    ("The Light", 146, 124, 50, 50, None), ("The Sun", 172, 50, 28, 46, None),
]
NO_TREES = [(100, 90, 100, 90)]
CHEST_SPOTS = [(12, 14), (20, 164), (66, 12), (100, 30), (172, 24), (150, 112), (112, 160), (60, 150), (188, 130), (84, 92)]
TREES = {"big": [], "mid": [], "small": [], "woods": []}
CLUTTER = [(0.010, 14, "stv_shells", 2, K.STV)]


def dress(L):
    K.put(L, [("stv_wreck_bow", 26, 24, 7), ("cv_rowboat", 28, 128, 4), ("stv_anchor", 18, 134, 4), ("cv_washing", 14, 104, 5), ("cv_beach_hut", 9, 78, 7), ("cv_amber_fire", 16, 80, 4), ("cv_picnic", 22, 86, 3), ("cv_kite", 20, 96, 6), ("cv_signpost", 30, 92, 4), ("cv_stopped_clock", 20, 60, 5), ("cv_driftwood", 14, 60, 4), ("cv_wind_tree", 20, 114, 9), ("cv_beach_hut", 10, 92, 7)])
    # ---- the ship, halfway up its wave, and what was floating round it
    K.put(L, [("shipwreck_full", 86, 38, 13)], solid="core", road_ok=True)
    K.put(L, [("stv_buoy", 70, 66, 4), ("stv_buoy", 128, 92, 4), ("stv_cargo_net", 100, 60, 3), ("pw_lepa_boat", 134, 80, 5), ("cv_boat_on_swell", 80, 92, 6), ("cv_boat_on_swell", 146, 60, 6), ("gob_houseboat", 60, 132, 8), ("cv_whale", 120, 72, 11), ("cv_wave_great", 62, 84, 10), ("cv_wave_great", 150, 104, 10), ("cv_wave_small", 96, 76, 6), ("cv_wave_small", 140, 122, 6), ("cv_splash", 112, 104, 5), ("cv_splash", 72, 112, 5)], nudge=5)
    # ---- the Round: what the wind's picked up and carried about
    K.put(L, [("stv_ships_bell", 100, 134, 4), ("cv_gulls", 118, 144, 6), ("stv_broken_mast", 84, 146, 7)], nudge=4)
    # ---- the Light
    K.put(L, [("cv_tide_rocks", 160, 148, 5), ("az_wreck_prow", 186, 156, 7)], nudge=3)
    K.flat(L, [("stv_shells", 22, 64, 2), ("stv_shells", 26, 90, 2), ("stv_fish_bones", 20, 150, 2), ("stv_turtle_shell", 24, 38, 3), ("stv_shells", 168, 152, 2)])


dress_module(globals(), SPEC, rock_h=4.4, sunk=[(PRINTS, 1.8), (TROUGH, 2.0)],
             ground=[("shelf", ("caverns/ground/cv_g1_14.png", 1.05, 1.0, (0.99, 1.02, 0.99)), SHORE.grow(13), 2.4, 7.0), ("wetsand", ("caverns/ground/cv_g1_17.png", 0.71, 1.0, (1.01, 1.00, 0.99)), WET, 5.0, 2.0), ("sand", (_A + "shell_beach.png", 1.06, 0.9, DUSK), SHORE, 7.0, 1.4),
                     ("grass", ("caverns/ground/cv_g1_22.png", 1.53, 1.0, (1.18, 0.91, 0.81)), GRASS, 6.0, 2.0), ("print", (_A + "wet_sand.png", 0.84, 0.8, DUSK), PRINTS, 9.0, 0.8),
                     ("reef", ("caverns/ground/cv_g1_19.png", 1.17, 1.0, (1.10, 0.99, 0.91)), REEF, 9.0, 1.0),
                     ("gold", (_A + "sea_shallow.png", 1.25, 0.12, (1.5, 1.06, 0.52)), GOLD, 5.0, 5.0, True), ("sun", (_S + "sk_cloud_gold.png", 1.06, 0.9, (1.16, 0.92, 0.6)), SUN, 26.0, 7.0, True),
                     ("foam", ("caverns/ground/cv_g1_15.png", 1.20, 1.0, (1.08, 0.97, 0.96)), FOAM, 6.0, 2.0, True), ("round", (_A + "sea_shallow.png", 1.05, 0.7, (1.06, 0.96, 1.0)), ROUND, 5.0, 2.6, True), ("streak", (_A + "storm_surf.png", 1.7, 0.2, (1.1, 0.98, 0.95)), STREAK, 7.0, 0.8, True)],
             floor=[("crest", ("caverns/ground/cv_g1_15.png", 1.41, 1.0, (1.08, 0.97, 0.96)), CREST)],
             glows=[(SUN, (255, 190, 90), 26.0, 0.24), (GOLD, (255, 196, 110), 8.0, 0.22), (COMBS, (120, 240, 220), 1.5, 0.22), (S.ell(212, 72, 16, 22), (255, 236, 190), 14.0, 0.45)])
K.install(globals(), SPEC, "The sun's stopped at the edge of the sea, and so has everything else. You can walk out on the water, between the waves.", 9341, TREES, CLUTTER, spacing=9, grove_keep=0.0)
