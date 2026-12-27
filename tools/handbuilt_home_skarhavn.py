"""
Hand-built: Skarhavn (264x232), level 60 (docs/skarhavn_brief.md, 27 Dec 2026). The way into Thunvald.

THE PLACE. A fjord, with cliffs down both sides of it and black pebbles along the bottom. It smells of tar and fish. Everything's too big for you: the boats are as long as streets, and there's a bridge that's somebody's oar. It's an ordinary cold hard-working harbor, and you've been there most of the
morning before you walk down to the end of the pier to see how far out the sea goes. It goes out about two hundred yards. Then it goes down.

    Skarhavn ......... the town, round the head of the fjord (130,58)       The Drying Racks ... a mile of fish, hung up (52,128)
    Keelshade ........ where the small people live, in the lee of a ship    The Catch Yard ..... what's come up on the lines (206,74)
                       that somebody's put up for the winter (64,74)        The Black Strand's The Shingle here (72,176)
    The Oar .......... it's the bridge (130,120)                            The Quiet Fleet .... boats made of stones, with people in them (206,152)
    The High Grass ... above the cliffs (208,28)                            The Pier's End ..... (130,206)

HARD CONTRACTS (world/homebrew_zones.py)
  (40, 19) <-> Vidmark, by the pass (cut by world/homebrew_zones.install_doors)   (136, 213) <-> Aurelion, by the skiff    (232, 112) <-> the Upturned Keel   (24, 156) <-> the Salting Cellar   (170, 26) <-> the Bell Pool
"""
import numpy as np

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shape, Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_skarhavn"
NAME, REGION = "Skarhavn", "Thunvald"
W, H = 264, 232
KEEL, CELLAR, BELL = "The Upturned Keel", "The Salting Cellar", "The Bell Pool"
DOORS = {(136, 213): ("Aurelion", (131, 208)), (232, 112): (KEEL, (226, 120)), (24, 156): (CELLAR, (32, 162)), (170, 26): (BELL, (170, 34))}
CAVES = {(232, 112): ("ent_exit_wreck_hull", 11, 9), (24, 156): ("ent_exit_mine_adit", 8, 8), (170, 26): ("ent_jungle_waterfall_cave", 9, 8)}
START = (130, 78)
SHEET = D.fjord()
S = Shapes(W, H, 6001)
# ---- the water: a harbor, a long throat, two arms, and then the sea, and then there isn't any
HARBOR = S.poly([(98, 80), (112, 73), (132, 71), (152, 74), (164, 82), (160, 94), (146, 102), (118, 102), (102, 94)], 1.6, 5, seed=1)
THROAT = S.stroke([(131, 98), (127, 112), (133, 126), (128, 142), (131, 160)], [15, 8.5, 7.5, 10, 20], 1.4, seed=2)
WEST_ARM = S.stroke([(122, 142), (100, 138), (84, 146), (64, 148)], [6, 5, 4.2, 2.2], 1.2, seed=3)
EAST_ARM = S.stroke([(140, 118), (160, 122), (180, 112), (204, 112), (222, 122)], [5, 4.6, 5.4, 5, 5.6], 1.2, seed=4)
OPEN_SEA = S.poly([(30, 206), (52, 196), (78, 194), (96, 184), (104, 166), (118, 156), (146, 156), (160, 168), (176, 182), (202, 186), (228, 190), (250, 184), (300, 184), (300, 260), (-20, 260), (-20, 206)], 2.6, 6, seed=5)
SEA = HARBOR + THROAT + WEST_ARM + EAST_ARM + OPEN_SEA
LIP = S.poly([(-20, 224), (14, 220), (40, 214), (66, 217), (92, 211), (116, 214), (144, 210), (170, 215), (196, 210), (222, 215), (246, 209), (300, 214), (300, 280), (-20, 280)], 2.2, 5, seed=6)
#: the last few yards of it, where it has gone white
RACE = S.many([S.stroke([(x, 176 + (i * 13) % 23), (x + 1.4 - i % 3, 192 + (i * 7) % 9), (x + (i * 5) % 4 - 1, 214)], [.05, .22 + (i % 4) * .12, .5 + (i % 3) * .35], .3, seed=100 + i) for i, x in enumerate(np.arange(12, 262, 3.7))]) & OPEN_SEA
CLOUDS = S.many([S.ell(x, y, a, b, 0, 1.6, 120 + i) for i, (x, y, a, b) in enumerate(((22, 230, 16, 4), (64, 226, 11, 3), (100, 231, 15, 4), (160, 227, 14, 3.4), (196, 231, 17, 4), (236, 226, 12, 3.4)))]) & LIP
SHELVES = S.many([S.ell(152, 192, 5, 3.4, 0, .8, 7), S.ell(96, 200, 6, 3.6, 0, .8, 8), S.ell(186, 200, 5, 3, 0, .8, 9)])
#: what's left standing in it, and it's going one day
STACKS = S.many([S.ell(x, y, a, b, 0, .8, 60 + i) for i, (x, y, a, b) in enumerate(((112, 176, 3, 2.4), (164, 196, 3.4, 2.6), (72, 206, 3, 2.2), (212, 200, 4, 3), (236, 204, 3, 2.4), (150, 170, 2.2, 1.8), (178, 72, 3, 2.4), (92, 90, 3, 3)))])
# ---- the giants' woodwork
PIER = S.poly([(125.5, 150), (134.5, 150), (134.5, 208), (143, 208), (143, 215), (117, 215), (117, 208), (125.5, 208)], .1, 4, seed=10)
OAR = S.poly([(94, 111), (148, 121), (148, 126.4), (94, 116.4)], .05, 4, seed=11) + S.ell(93, 113.6, 3.6, 4.2, 10, .1, 13) + S.poly([(143, 119.4), (152, 115), (170, 117.4), (178, 124), (177, 131), (166, 134.6), (150, 131.6), (142, 126.6)], .1, 4, seed=12)
#: somebody's painted it, a long time ago
BANDS = S.many([S.poly([(x, 114.6 + (x - 150) * .16), (x + 2.4, 115 + (x - 150) * .16), (x + 1.6, 134), (x - .8, 133.6)], .05, 4, seed=90 + i) for i, x in enumerate((153, 160, 167))]) & OAR
QUAYS = S.poly([(96, 66), (164, 66), (164, 71.5), (96, 71.5)], .1, 4, seed=13) + S.many([S.rect(105, 70, 109.5, 86, .1, 14), S.rect(127, 70, 132, 90, .1, 15), S.rect(150, 70, 154.5, 86, .1, 16)])
EAST_BRIDGE = S.rect(190, 104, 196, 120, .1, 17)
WEST_BRIDGE = S.rect(84, 137, 90, 153, .1, 18)
WOODWORK = PIER + OAR + QUAYS + EAST_BRIDGE + WEST_BRIDGE
WET = SEA - LIP - WOODWORK - SHELVES - STACKS
# ---- the land
TOWN = S.poly([(92, 40), (112, 34), (150, 34), (170, 42), (174, 62), (166, 68), (94, 68), (86, 58)], 1.4, 6, seed=20)
KEELS = S.ell(64, 74, 20, 13, -8, 1.2, 21)
YARD = S.poly([(184, 62), (204, 56), (226, 62), (232, 80), (220, 92), (194, 92), (182, 80)], 1.2, 5, seed=22)
RACKS = S.poly([(28, 112), (52, 106), (78, 112), (84, 130), (62, 140), (36, 142), (22, 130)], 1.4, 5, seed=23)
SHINGLE = S.poly([(20, 186), (30, 166), (52, 156), (82, 156), (104, 160), (106, 172), (96, 186), (76, 196), (50, 200), (30, 208)], 1.8, 6, seed=24)
TIDELINES = S.many([S.stroke([(24, 196 - i * 6), (50, 186 - i * 6.6), (78, 181 - i * 6.4), (100, 172 - i * 5)], [.5, .9, .8, .4], .35, seed=25 + i) for i in range(4)])
FLEET = S.poly([(176, 142), (196, 134), (226, 136), (242, 150), (238, 170), (214, 178), (188, 174), (174, 160)], 1.6, 6, seed=30)


def _ship(cx, cy, a, b, turn, seed):
    """A boat set out in stones: two bows that meet at a point at each end."""
    t = np.radians(turn)

    def f():
        y, x = np.mgrid[0:S.h, 0:S.w].astype(np.float32)
        from tools.zone_shapes import PAD, R
        x, y = x / R - PAD - cx, y / R - PAD - cy
        u, v = x * np.cos(t) + y * np.sin(t), -x * np.sin(t) + y * np.cos(t)
        return b * (1 - (u / a) ** 2) - np.abs(v) > 0
    return Shape(S, f)


HULLS = S.many([_ship(x, y, a, a * .30, t, i) for i, (x, y, a, t) in enumerate(((192, 150, 9, 12), (212, 145, 10, 8), (230, 153, 8, 18), (200, 164, 10, 4), (222, 167, 9, 12)))])
HULLS_IN = S.many([_ship(x, y, a - 1.5, (a - 1.5) * .26, t, i) for i, (x, y, a, t) in enumerate(((192, 150, 9, 12), (212, 145, 10, 8), (230, 153, 8, 18), (200, 164, 10, 4), (222, 167, 9, 12)))])
HIGH = S.poly([(182, 14), (206, 10), (240, 14), (246, 34), (234, 48), (204, 46), (184, 38)], 2.0, 6, seed=36)
PASTURE = S.poly([(20, 16), (50, 10), (80, 16), (82, 36), (62, 48), (30, 46), (18, 34)], 2.0, 6, seed=37)
# ---- the walls of it: they come straight down, and there's a road wherever one's been cut
RIM = (S.poly([(-20, -20), (290, -20), (290, 4), (230, 7), (176, 3), (140, 9), (100, 4), (60, 7), (-20, 5)], 2.6, 6, seed=40) + S.poly([(-20, 0), (8, 14), (6, 60), (12, 100), (7, 150), (13, 190), (8, 214), (-20, 240)], 2.6, 6, seed=41) + S.poly([(290, 0), (254, 16), (250, 60), (246, 100), (250, 140), (252, 182), (290, 186)], 2.6, 6, seed=42))
CLIFFS = S.many([S.stroke([(20, 54), (44, 54), (70, 52), (84, 44), (90, 28), (98, 20), (118, 24), (146, 24), (162, 20)], [3, 3.6, 3.4, 3.4, 4, 5, 4.4, 4.8, 3], 1.2, seed=43), S.stroke([(180, 48), (196, 52), (220, 52), (246, 52)], [2.6, 3.4, 3.4, 3], 1.1, seed=44), S.stroke([(178, 96), (188, 100)], [3, 2.4], 1.0, seed=45),
                 S.stroke([(200, 100), (220, 103), (246, 98)], [2.4, 4.0, 4.4], 1.0, seed=46), S.stroke([(94, 104), (92, 116), (96, 128)], [3.6, 4.4, 3.0], 1.0, seed=47), S.stroke([(20, 100), (40, 100), (60, 98), (82, 100)], [3, 2.6, 2.8, 3.4], 1.0, seed=48), S.stroke([(150, 142), (164, 140), (170, 146), (172, 164)], [3, 4, 3.6, 3], 1.0, seed=49),
                 S.stroke([(14, 152), (26, 150), (36, 152)], [4, 3.6, 2.2], .8, seed=50), S.stroke([(162, 24), (170, 21), (180, 24)], [3.4, 3.2, 3], .8, seed=51)])
ROADS = {"town": ([(94, 56), (112, 54), (131, 56), (150, 54), (170, 58)], 3.0), "north": ([(131, 56), (131, 42)], 2.4), "keels": ([(94, 56), (82, 64), (66, 72), (44, 76)], 2.2), "racks": ([(66, 74), (74, 88), (86, 96), (88, 104), (80, 112), (62, 120), (44, 126)], 2.2), "shingle": ([(80, 114), (87, 128), (87, 154), (72, 166), (50, 174), (34, 168), (32, 160)], 2.0),
         "oar_w": ([(80, 112), (90, 113), (98, 114)], 2.0), "oar_e": ([(172, 126), (180, 131), (184, 138), (194, 146), (212, 156), (230, 160)], 2.0), "pier": ([(130, 146), (130, 160)], 2.0), "yard": ([(170, 58), (182, 66), (200, 74), (222, 78)], 2.4), "east": ([(192, 78), (192, 92), (193, 104), (193, 122), (184, 132)], 2.0), "keel": ([(193, 122), (208, 128), (220, 126), (228, 120)], 1.8),
         "west_up": ([(44, 76), (30, 68), (24, 56), (28, 42), (44, 30)], 2.0), "pass": ([(44, 30), (40, 20)], 2.0), "east_up": ([(222, 78), (238, 72), (240, 58), (234, 44), (214, 32), (194, 30), (176, 34)], 2.0), "bell": ([(150, 46), (166, 40), (172, 34)], 1.6)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 40, 24, 6, 6), ("ell", 172, 34, 7, 5)], fords=[], thicket=None, chasm=LIP - PIER, water=WET, water_deep=3.4,
                wood=S.many([S.ell(22, 84, 7, 9, 0, 2, 70), S.ell(104, 12, 10, 5, 0, 2, 71), S.ell(152, 12, 9, 5, 0, 2, 72), S.ell(240, 128, 6, 8, 0, 2, 73), S.ell(84, 78, 5, 7, 0, 1.6, 74), S.ell(178, 88, 5, 6, 0, 1.6, 75), S.ell(20, 14, 8, 6, 0, 2, 76)]) - SHINGLE - FLEET,
                clear=TOWN.grow(2) + KEELS.grow(1) + YARD.grow(1) + RACKS + WOODWORK.grow(3) + SHINGLE + FLEET, rock=(RIM + CLIFFS + STACKS) - WOODWORK.grow(1.5))
CLEARINGS = [(130, 78, 7, 5), (226, 120, 7, 5), (32, 162, 7, 5), (170, 34, 7, 5), (131, 54, 34, 14), (64, 76, 17, 10), (206, 76, 20, 13)]
BLUEBELL_PATCHES = [(210, 28, 14, 9), (50, 30, 14, 9), (100, 60, 5, 4)]
TRODDEN = [(131, 56, 26, 8), (206, 78, 14, 8)]
LIFT, TINT = (1.14, 1.10), (1.0, 1.0, 1.02)
NPC_POSITIONS = {"skv_innkeeper": (118, 58), "skv_shop": (146, 58), "skv_smith": (160, 56), "skv_jarl": (131, 50), "skv_skald": (122, 64), "skv_shipwright": (114, 68), "skv_harbor": (138, 68), "skv_seer": (131, 86), "skv_dagna": (62, 80), "skv_goblin": (72, 78), "skv_human": (56, 76), "skv_troll": (68, 84)}
SUBZONES = [("Skarhavn", 86, 30, 90, 74, None), ("Keelshade", 40, 56, 46, 36, None), ("The Catch Yard", 176, 54, 58, 42, None), ("The Oar", 98, 104, 78, 36, None), ("The Drying Racks", 18, 102, 70, 44, None), ("The Shingle", 14, 150, 94, 58, None), ("The Quiet Fleet", 172, 130, 74, 50, None), ("The Pier's End", 108, 178, 48, 42, None), ("The High Grass", 178, 8, 70, 42, None), ("The Low Fell", 14, 8, 72, 42, None)]
NO_TREES = [(136, 124, 48, 16), (131, 54, 46, 24), (64, 74, 22, 16), (206, 76, 28, 20), (52, 126, 32, 20), (64, 178, 46, 26), (208, 156, 36, 24), (130, 190, 20, 40), (226, 118, 14, 12)]
CHEST_SPOTS = [(26, 24), (232, 24), (30, 134), (100, 164), (238, 156), (22, 90), (152, 192), (214, 88)]
NPCS = {"racks": (56, 124), "shingle": (68, 168), "fleet": (184, 146), "pier": (124, 211), "high": (212, 36), "yard": (200, 72)}
SPOTS = {"square": [131, 62], "pier": [138, 211], "oar": [128, 122], "oar_blade": [160, 124], "keels": [58, 84], "racks_a": [44, 118], "racks_b": [70, 118], "strand_a": [46, 180], "strand_b": [80, 176], "fleet_a": [212, 145], "fleet_b": [200, 164], "fleet_c": [230, 154], "yard_a": [214, 84], "yard_b": [196, 66], "high_a": [220, 24], "low_a": [48, 26], "quay": [129, 86]}


def dress(L):
    # ---- Skarhavn: they build for people twice your height, and then they build it a bit bigger than that
    K.put(L, [("th_ship_hall", 131, 47, 22), ("th_longhouse", 106, 50, 14), ("th_brewhouse", 113, 44, 15), ("th_smithy", 163, 51, 14), ("th_market", 149, 51, 12), ("th_cottage", 95, 50, 12), ("th_watchtower", 172, 50, 16), ("th_watchtower", 88, 66, 15), ("th_boathouse", 101, 66, 13)], road_ok=True, nudge=6)
    K.put(L, [("th_war_banner", 124, 53, 7), ("th_war_banner", 138, 53, 7), ("th_crystal_torch", 119, 66, 6), ("th_crystal_torch", 143, 66, 6), ("th_crystal_torch", 96, 62, 6), ("th_crystal_torch", 166, 64, 6), ("th_fire_pit", 131, 60, 7), ("th_feast_table", 122, 60, 7), ("th_barrel_and_mug", 112, 56, 7), ("th_gong", 143, 60, 8), ("th_shield_rack", 156, 58, 6), ("th_giant_cart", 153, 62, 7),
              ("th_chain_bollard", 107, 72, 6), ("th_chain_bollard", 152, 72, 6), ("th_great_anchor", 160, 66, 9), ("th_ancestor", 100, 40, 15), ("th_ancestor", 162, 38, 15)], road_ok=True, nudge=6)
    # ---- Keelshade: a street, and a longship put up on blocks along the whole length of it
    K.put(L, [("th_longship", 62, 71, 24), ("th_tarred_logs", 46, 70, 7), ("th_tarred_logs", 80, 72, 6)], road_ok=True, nudge=8)
    K.put(L, [("dh_inn_table", 70, 81, 3), ("cs_washing_line", 58, 79, 5), ("dh_rowboat", 50, 80, 4), ("stv_dock_signboard", 72, 76, 4), ("kw_bell_post", 64, 86, 5), ("cs_camp_kettle", 62, 83, 3)], road_ok=True, nudge=5)
    # ---- the Catch Yard: everything that's ever come up on a hook
    K.put(L, [("pt_ship_orc", 208, 66, 13), ("gob_wrecked_harvester", 218, 74, 8), ("dw_wagon_wreck", 196, 84, 5), ("stv_ships_bell", 210, 80, 5), ("sf_signboard", 216, 86, 4), ("shipwreck_hull", 226, 84, 9), ("ash_orc_skiff", 202, 88, 6), ("gob_cannon", 190, 74, 4), ("stv_buoy", 220, 66, 4), ("murloc_hut_net", 194, 66, 6), ("th_giant_cart", 186, 70, 9), ("sun_silenced_bell", 206, 84, 5), ("th_winch_house", 224, 62, 14)], nudge=6)
    # ---- the Drying Racks
    K.put(L, [("th_fish_rack", x, y, 8) for x, y in ((32, 118), (44, 114), (56, 112), (68, 116), (30, 128), (42, 130), (54, 132), (68, 130), (76, 124), (40, 138))] + [("th_stilt_house", 60, 109, 13), ("th_fire_pit", 48, 124, 6), ("th_barrel_and_mug", 66, 124, 5)], nudge=7)
    # ---- the Shingle
    K.put(L, [("th_longship", 44, 172, 17), ("shipwreck_hull", 86, 170, 10), ("ab_ship_ribs", 60, 188, 9), ("stv_wreck_bow", 30, 182, 8), ("th_great_anchor", 74, 160, 10), ("th_boathouse", 56, 158, 14), ("th_fish_rack", 92, 164, 7), ("sw_nets", 66, 172, 4), ("pl_giant_ribs_a", 40, 190, 8), ("stv_fish_net", 78, 184, 3)], nudge=6)
    # ---- the Quiet Fleet
    K.put(L, [("th_runestone", 182, 148, 8), ("th_runestone", 203, 142, 9), ("th_runestone", 222, 148, 8), ("th_runestone", 189, 162, 8), ("th_runestone", 212, 164, 9), ("th_ancestor", 206, 134, 16), ("th_barrow", 236, 142, 13), ("th_stone_face", 178, 170, 8), ("th_crystal_torch", 200, 154, 6), ("th_crystal_torch", 220, 158, 6)], nudge=6)
    # ---- the pier, and the end of it
    K.put(L, [("th_winch_house", 121, 210, 12), ("th_chain_bollard", 140, 214, 6), ("th_crystal_torch", 126, 186, 6), ("th_crystal_torch", 134, 170, 6), ("th_crystal_torch", 126, 156, 6), ("th_fish_rack", 141, 209, 6)], road_ok=True, nudge=4)
    # ---- up top
    K.put(L, [("th_wind_pine", 196, 20, 11), ("th_stable", 226, 22, 13), ("th_stone_hand", 206, 18, 12), ("th_runestone", 238, 38, 8), ("th_stone_ring", 34, 38, 12), ("th_stone_legs", 58, 20, 17), ("th_runestone", 72, 34, 8), ("th_beehive", 78, 24, 5), ("th_wind_pine", 26, 40, 10), ("th_orchid_boulder", 66, 42, 6)], nudge=6)
    # ---- the Oar
    K.put(L, [("th_chain_bollard", 98, 122, 6), ("th_runestone", 174, 132, 7), ("th_crystal_torch", 100, 110, 6)], road_ok=True, nudge=5)


dress_module(globals(), SPEC, rock_h=4.2, dark=0.0, sunk=[(SHINGLE, .5)],
             ground=[("town", g("studded_slabs", .92, .75), TOWN, 4.0, 1.6, True), ("high", g("silver_grass", 1.08), HIGH, 3.4, 2.2, False), ("past", g("flower_turf", 1.0, .9), PASTURE, 3.4, 2.2, False), ("keels", g("tarred_planks", 1.15, .8), KEELS, 3.6, 1.0, False), ("yard", g("scree", 1.0), YARD, 3.8, 1.8, True), ("racks", g("stubble", .82, .55), RACKS, 3.4, 1.8, False),
                     ("shingle", g("pebble_beach", 1.16), SHINGLE, 4.2, 1.6, True), ("tide", g("foam_sand", 1.06), TIDELINES, 4.6, .8, False), ("fleet", g("clover", .92, .8), FLEET, 3.6, 1.8, False), ("hulls", g("scree", 1.16, .7), HULLS, 4.6, .15, False), ("hulls_in", g("flower_turf", 1.02), HULLS_IN, 4.8, .2, False), ("wood", g("tarred_planks", 1.25, .9), WOODWORK - OAR, 14.0, .12, True), ("oar", g("tarred_planks", 1.9, 1.1, (1.12, .98, .80)), OAR, 14.2, .12, True), ("oar_b", g("tarred_planks", 1.5, 1.3, (.7, .92, 1.3)), BANDS, 14.6, .12, True)],
             floor=[("sky", g("open_sky", 1.35, 1.0), LIP - PIER), ("cloud", g("cloud_floor", 1.12), CLOUDS)], chasm_d=2.6, deep_col=(120, 170, 225),
             decals=[("../props/th_longship.png", 111, 74, 14, 11, .5), ("../props/th_longship.png", 134, 76, 14, 11, .5), ("../props/th_longship.png", 156, 172, 12, 9.4, .5)], glows=[(CLOUDS, (236, 243, 255), 2.4, .55), (RACE - LIP - PIER, (236, 246, 255), .9, .5), (LIP.grow(1.4) - LIP - PIER.grow(1), (240, 250, 255), 2.4, .8), (S.many([S.ell(x, y, 1, 1) for x, y in ((119, 66), (143, 66), (96, 62), (166, 64), (200, 154), (220, 158), (126, 186), (134, 170), (126, 156), (100, 110))]), (130, 190, 255), 6.0, .30), (S.ell(131, 60, 2, 2), (255, 180, 100), 7.0, .24)])
D.K.install(globals(), SPEC, "It smells of tar, and fish, and cold water. The door behind you's forty feet high, and there's a boot scraper next to it that you could sleep on. Somebody's shouting down on the quay, a long way over your head, and somebody else is laughing at them. It's just a harbor. It's only that they've made it for somebody else.", 60011, D.FJORD_TREES, D.FJORD_CLUTTER, spacing=7.5, grove_keep=.8)
