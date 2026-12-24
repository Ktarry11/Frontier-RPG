"""
Hand-built Under the Drag (180x150), level 60: the city beneath Old Orgrimmar (docs/caverns_of_time_brief.md, 23 Dec 2026).

THE SLIT. When the top got too big for the ones who were left, they moved downstairs. It's a city in the rock, and it's all built round
one thing: there's a long crack in the roof, and the sun comes down through it and lies along the floor in a stripe. They grow
everything they eat in that stripe. It moves a hand's width every day, and they move the gardens after it, and everybody knows to the
inch where it'll be on their birthday.

    The Slit ............. a long bright gorge from the south-west (30,112) to the north-east (150,34), with the gardens down it
    Lamp Street .......... north of it: the houses, cut into the wall
    The Moot ............. where Lamp Street's widest (74,40): they vote on everything
    The Warm End ......... the west (20,52): Ragefire never went out, so that's where the babies and the bread go
    The Mushroom Rooms ... the south-east (132,112): five round rooms off one passage
    The Long Stair ....... the south (84,126): down to the floors that are older than this one
    The Last Door ........ the north-east (168,20): nobody built it

HARD CONTRACTS (world/portal_manager.py)
  (10, 126) <-> The Grown-Over City (34,184)
  (168, 14) <-> The Red Court (later)          (86, 134) <-> The Old Drag (later)
"""
from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/caverns/baked_under"
NAME = "Under the Drag"
W, H = 180, 150
DOORS = {(10, 126): ("The Grown-Over City", (15, 122)), (168, 14): ("The Red Court", (166, 20)), (86, 134): ("The Old Drag", (86, 128))}
START = (15, 122)
_F, _O, _P, _C = "feralas/ground/", "orgrimmar_city/materials/", "plaguelands/ground/", "caelora/ground/"
WARM = (1.12, 0.96, 0.82)
SHEET = K.sheet(
    forest_floor=(_O + "vot_hardpan.png", 0.74, 0.55, WARM), forest_grass=(_O + "vot_gravel.png", 0.74, 0.55, WARM), fern_floor=(_O + "vot_hardpan.png", 0.68, 0.55, WARM), root_earth=(_O + "vot_gravel.png", 0.66, 0.5, WARM), needle_mulch=(_O + "vot_hardpan.png", 0.7, 0.55, WARM),
    bluebell=("frontier_town/ground/ft_glow_lichen_stone.png", 1.0, 0.9, (0.9, 1.0, 1.05)), road_centre=(_P + "pl_mossy_flag.png", 1.3, 0.4, WARM), road_edge=(_P + "pl_mossy_flag.png", 1.05, 0.4, WARM), plaza_stone=(_P + "pl_mossy_flag.png", 1.3, 0.4, WARM),
    rocky_ground=(_O + "vot_rock_dark.png", 0.7, 0.6, WARM), cliff_a=(_O + "vot_cliff_a.png", 0.66, 0.6, (1.05, 0.92, 0.82)), cliff_b=(_O + "vot_cliff_b.png", 0.62, 0.6, (1.05, 0.92, 0.82)),
    lake_shallow=("moonglade/ground/mg_shallows_stone.png", 0.9, 0.7, (1.0, 1.0, 0.95)), lake_deep=("moonglade/ground/mg_lake_mid.png", 0.55, 0.7, (0.9, 1.0, 1.0)), stream_bed=(_O + "vot_gravel.png", 0.7, 0.5, WARM), beach=(_O + "vot_gravel.png", 0.8, 0.5, WARM),
    wet_sand=(_O + "vot_gravel.png", 0.7, 0.5, WARM), satyr_earth=(_O + "vot_hardpan.png", 0.6, 0.5, WARM))
S = Shapes(W, H, 281)
st = S.stroke
LINE = [(20, 118), (38, 106), (58, 92), (80, 80), (104, 66), (126, 50), (146, 36), (158, 28)]
SLIT = st(LINE, [8, 16, 21, 24, 23, 21, 16, 8], 1.6, seed=1)
SUNBEAM = st(LINE[1:-1], [6, 9, 10, 10, 9, 6], 0.7, seed=2)
ROOMS = S.many([
    st([(24, 100), (28, 78), (44, 62), (64, 50), (88, 40), (112, 30), (130, 24)], [7, 9, 12, 14, 14, 11, 8], 1.6, seed=3),                       # Lamp Street
    S.ell(74, 40, 18, 13, -20, 1.6, 4), S.ell(22, 52, 16, 13, 20, 1.8, 5), st([(28, 78), (22, 64)], 9, 1.2, seed=6),                          # the Moot; the Warm End
    st([(36, 100), (30, 90)], 9, 1, seed=7), st([(64, 82), (56, 66), (54, 56)], 8, 1, seed=8), st([(100, 62), (96, 48), (94, 40)], 8, 1, seed=9), st([(134, 40), (128, 28)], 8, 1, seed=10),
    st([(66, 96), (74, 110), (84, 122), (87, 134)], [9, 11, 13, 10], 1.4, seed=11),                                                            # the Long Stair
    st([(104, 72), (112, 88), (122, 102), (140, 112), (158, 112)], [9, 10, 10, 10, 8], 1.4, seed=12),                                           # the Mushroom passage
    S.ell(108, 106, 10, 8, 10, 1.4, 13), S.ell(130, 88, 11, 8, -20, 1.4, 14), S.ell(132, 126, 12, 9, 12, 1.4, 15), S.ell(156, 98, 11, 9, 0, 1.4, 16), S.ell(162, 122, 11, 10, 30, 1.4, 17), st([(112, 102), (118, 100)], 6, .6, seed=18),
    st([(130, 122), (134, 110)], 7, .6, seed=19), st([(160, 114), (162, 118)], 7, .6, seed=20), st([(154, 104), (152, 112)], 7, .6, seed=21), st([(128, 92), (120, 98)], 7, .6, seed=22),
    st([(152, 32), (162, 24), (168, 14)], [10, 12, 9], 1.2, seed=23), st([(8, 128), (18, 120)], [8, 10], 1.0, seed=24), S.ell(120, 12, 13, 7, -8, 1.2, 25), st([(118, 28), (118, 16)], 7, .8, seed=26), S.ell(46, 34, 9, 7, 0, 1.2, 27), st([(52, 52), (47, 38)], 7, .8, seed=28)])
#: houses cut in the wall: a row of little rooms along the north side of Lamp Street, all of different sizes
HOMES = S.many([st([(x, y), (x + dx, y + dy)], [5.6, w], 0.8, seed=30 + i) for i, (x, y, dx, dy, w) in enumerate(((60, 46, -4, -13, 9), (98, 32, -3, -13, 10), (110, 27, 24, 8, 8), (36, 66, -14, -1, 8), (84, 46, 6, 10, 7)))])
LAND = SLIT + ROOMS + HOMES
ROCK = S.outside(LAND)
BROOK = st([(152, 30), (140, 44), (122, 58), (100, 74), (80, 88), (58, 100), (42, 114)], [1.2, 2, 2.4, 2.6, 2.6, 2.4, 1.4], 0.8, seed=40)
CISTERN = S.ell(124, 50, 0.1, 0.1) + S.ell(46, 32, 4.6, 3, 0, 0.6, 41)
LAVA = S.ell(10, 46, 5, 8, 0, 1.2, 42) + st([(12, 52), (18, 60)], [3, 1.4], 0.8, seed=43)
BEDS = S.many([S.poly([(x - 5, y + 1.6), (x + 3, y - 4), (x + 6, y - 1), (x - 2, y + 4.6)], 0.2, seed=50 + i) for i, (x, y) in enumerate(((44, 100), (56, 90), (70, 82), (84, 74), (98, 66), (110, 58), (122, 49), (134, 41)))])
ROADS = {
    "in": ([(10, 126), (18, 120), (32, 114), (52, 102), (66, 94)], 2.4), "slit": ([(66, 94), (90, 82), (112, 70), (134, 52), (154, 34), (168, 16)], 2.4), "lamp": ([(26, 102), (28, 80), (44, 64), (66, 52), (90, 42), (112, 32), (128, 26), (134, 40)], 2.6),
    "c1": ([(64, 82), (56, 66)], 2.0), "c2": ([(100, 64), (95, 46)], 2.0), "stair": ([(66, 94), (76, 112), (86, 126)], 2.4), "mush": ([(104, 72), (112, 88), (122, 102), (140, 112), (158, 112)], 2.0), "warm": ([(28, 80), (22, 60)], 2.0),
}
GLOWCAPS = S.many([S.ell(x, y, 5, 4) for x, y in ((108, 106), (130, 88), (132, 126), (156, 98), (162, 122))])
LAMPS = S.many([S.ell(x, y, 0.8, 0.8) for x, y in ((40, 60), (54, 48), (68, 34), (82, 36), (96, 44), (108, 28), (124, 26), (32, 84), (58, 34), (96, 20), (76, 108), (86, 122), (16, 118), (166, 24), (22, 66), (136, 32))])

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 10, 126, 4, 4), ("ell", 168, 14, 4, 4), ("ell", 86, 134, 4, 4)], fords=[], thicket=None,
                rock=ROCK, water=BROOK + CISTERN, water_deep=6.0)
CLEARINGS = [(74, 40, 14, 9), (22, 54, 11, 8), (16, 121, 6, 5)]
LIFT, TINT = (0.94, 1.12), (1.06, 0.97, 0.88)
CAVES = {(10, 126): ("ent_exit_stone_stairs", 6, 6), (86, 134): ("ent_door_stairs_down", 6, 5)}      # the second is the Old Drag (tools/handbuilt_caverns_deeps.py)
NPC_POSITIONS = {"cvu_mayor": (74, 38), "cvu_baker": (24, 52), "cvu_gardener": (88, 78), "cvu_lamplighter": (96, 42), "cvu_seamstress": (58, 50), "cvu_mushroomer": (130, 90), "cvu_stairkeeper": (84, 120), "cvu_doorwatcher": (164, 26), "cvu_oldest": (50, 54)}
SUBZONES = [
    ("The Way Down", 0, 104, 36, 40, None), ("The Slit", 36, 28, 118, 84, None), ("Lamp Street", 30, 14, 108, 54, None), ("The Moot", 58, 26, 34, 26, None), ("The Warm End", 2, 36, 36, 32, None), ("The Mushroom Rooms", 98, 78, 80, 62, None),
    ("The Long Stair", 66, 104, 34, 38, None), ("The Last Door", 150, 4, 28, 32, None),
]
NO_TREES = [(90, 75, 90, 75)]
CHEST_SPOTS = [(120, 11), (46, 36), (170, 126), (110, 108), (134, 130), (12, 58), (160, 94), (98, 22), (146, 40), (24, 112)]
TREES = {"big": [], "mid": [], "small": [], "woods": []}
CLUTTER = [(0.012, 12, "br_tumbleweed_bones", 2, K.BR)]


def dress(L):
    K.put(L, [
        # ---- Lamp Street and the Moot
        ("orc_market_stalls", 66, 44, 6), ("orc_town_well", 78, 42, 4), ("orc_totem_court", 74, 33, 7), ("stv_barrel_stack_orc", 56, 52, 3), ("moj_totem_pair", 88, 38, 5), ("orc_trading_post", 98, 22, 7), ("orc_house_small", 56, 34, 6), ("orc_crafter_house", 124, 34, 7),
        ("gs_lantern_post", 44, 60, 5), ("gs_lantern_post", 62, 46, 5), ("gs_lantern_post", 86, 34, 5), ("gs_lantern_post", 106, 34, 5), ("gs_lantern_post", 122, 24, 5), ("gs_lantern_post", 32, 84, 5), ("gs_lantern_post", 74, 106, 5), ("gs_lantern_post", 160, 28, 5),
        # ---- the Warm End
        ("orc_smokehouse", 28, 46, 7), ("orc_war_forge", 20, 46, 7), ("stv_cookfire_orc", 26, 58, 3),
        # ---- the Slit: what they grow, and what they grow it round
        ("sk_fruit_tree", 76, 90, 6), ("sk_fruit_tree", 118, 60, 6), ("mg_garden_beds", 62, 88, 4), ("mg_garden_beds", 92, 72, 4), ("mg_garden_beds", 128, 46, 4), ("cs_windmill", 106, 76, 9), ("mg_garden_beds", 46, 106, 4), ("ps_golden_tree", 90, 88, 8),
        # ---- the Mushroom Rooms and the Long Stair
        ("orc_storehouse", 82, 114, 7), ("orc_guard_post", 92, 126, 5)], nudge=5)
    K.put(L, [("sk_fruit_tree", 58, 98, 6)], nudge=5)
    from pathlib import Path
    caps = [n for n in ("ps_giant_mushroom", "ug_glow_mushroom", "fe_glow_mushroom", "tm_mushrooms", "fw_fel_mushrooms", "wt_glow_tree") if _has(n)]
    for i, (x, y) in enumerate(((108, 104), (104, 108), (128, 86), (134, 90), (130, 128), (136, 124), (156, 96), (160, 100), (162, 124), (166, 120), (158, 126), (126, 130))):
        if caps:
            K.put(L, [(caps[i % min(2, len(caps))], x, y, 5)], nudge=4)


def _has(n):
    try:
        K.where(n)
        return True
    except KeyError:
        return False


dress_module(globals(), SPEC, rock_h=5.0, sunk=[(SLIT, 1.4)],
             ground=[("lit", (_F + "fe_moss.png", 1.05, 0.7, (1.1, 1.02, 0.8)), SLIT.grow(-1.5), 3.4, 3.0), ("beam", ("dire_maul/ground/dm_lawn.png", 1.32, 0.95, (1.16, 1.06, 0.78)), SUNBEAM, 7.0, 2.0), ("beds", ("silverpine/materials/sp_farm_field.png", 1.05, 0.8, WARM), BEDS, 14.0, 0.25),
                     ("caps", ("frontier_town/ground/ft_glow_lichen_stone.png", 0.95, 0.9, (0.9, 1.0, 1.05)), GLOWCAPS.grow(3), 5.0, 3.0), ("lava", ("underforge/ground/uf_molten_crust.png", 1.3, 1.0), LAVA, 24.0, 0.6, True)],
             glows=[(SUNBEAM, (255, 226, 150), 7.0, 0.62), (LAMPS, (255, 190, 100), 8.0, 0.55), (GLOWCAPS, (110, 220, 255), 6.0, 0.34), (LAVA, (255, 130, 50), 11.0, 0.55), (S.ell(168, 14, 2, 2), (255, 40, 50), 14.0, 0.45)])
K.install(globals(), SPEC, "A city in the rock, all built round one stripe of daylight. They grow everything they eat in it.", 9371, TREES, CLUTTER, spacing=9, grove_keep=0.0)
