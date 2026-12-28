"""
Hand-built: the mythic wings of Thunvald's sea road and farm road (docs/mythic_design.md, 28 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE CROW'S NEST (176x190), The Upturned Keel. She's hanging upside down, so the crow's nest's at the bottom. You climb down the mast to it, and there's sky on both sides of you.
    The Masthead    The Main Yard, right across (1 The Lookout, Who's Still Shouting)    The Port Yardarm    The Starboard Yardarm    The Crow's Nest (2 What He Was Shouting About)
THE RIGHT-HAND POCKET (172x170), The Hollow Reeve. He was a thorough man, the mason. He carved the pocket, and then he thought about what'd be in it.
    The Flap    The Lint (1 The Lint, Three Hundred Years of It)    The Loose Change    The Corner With the Crumbs    The Bottom of the Pocket (2 The Letter He Was Meant to Carry)
THE TENTH PART (200x176), The Tithe Barn. One in ten of everything. There are ten bays, and there are nine things in nine of them, and then there's the tenth.
    The Weigh-In    The Aisle (1 The Tithe-Man, One in Ten)    nine bays    The Tenth Bay (2 Everybody's Tenth)
THE OLD PAIR (180x184), The Ninth Mill. The first two stones that were ever cut there. They were too big to move, so they built the mill on top, and nobody's thought to stop them.
    The Mason's Step    The Bed Stone (1 The Dresser, Who Can't Get It Flat)    The Bran Room    The Sharpening Bench    The Runner Stone (2 The Old Pair, Still Grinding)
"""
import numpy as np

from tools.cave_kit import contours, heaps, lobes, petals, poly, rect, room
from tools.handbuilt_home_kvernfoss_deeps import _box, _cog, _furrows
from tools.handbuilt_home_vidmark_deeps import _bars

NEST, POCKET = "The Upturned Keel: The Crow's Nest", "The Hollow Reeve: The Right-Hand Pocket"
TENTH, PAIR = "The Tithe Barn: The Tenth Part", "The Ninth Mill: The Old Pair"
FLOORS = (NEST, POCKET, TENTH, PAIR)
OUTSIDE = {
    "The Upturned Keel": ("The Upturned Keel", (169, 52), (169, 57)),
    "The Hollow Reeve": ("The Hollow Reeve", (97, 137), (97, 142)),
    "The Tithe Barn": ("The Tithe Barn", (134, 150), (134, 155)),
    "The Ninth Mill": ("The Ninth Mill", (145, 146), (145, 151)),
}
SLUG = {NEST: "crowsnest", POCKET: "reevepocket", TENTH: "tenthpart", PAIR: "oldpair"}
SIZE = {NEST: (176, 190), POCKET: (172, 170), TENTH: (200, 176), PAIR: (180, 184)}
DOOR = {NEST: (88, 3), POCKET: (86, 3), TENTH: (30, 175), PAIR: (90, 183)}
START = {NEST: (88, 11), POCKET: (86, 11), TENTH: (30, 167), PAIR: (90, 175)}
DESC = {
    NEST: "You come out of a hatch, and there's nothing on either side of you. You're standing on the mast. It's as wide as a road, and it goes straight down, and a long way off at the bottom there's a basket the size of a village green. There's a sail hanging up past your head. Somebody down there's got his hands round his mouth, and he's shouting, and the wind takes it off before it gets to you.",
    POCKET: "It's gray, and it's soft, and that can't be right, because you're inside a statue. You put your hand on the wall. It's stone, and somebody's cut every thread. It goes down in folds, and there's fluff in the folds, and there's a coin leaning on the side that you could've put a roof on. Right at the bottom there's something flat, and square, and it's got a seal on it.",
    TENTH: "It's very tidy. There's an aisle, and there are bays on both sides of it, and each has got a number painted over it in white. There's a tenth of the barley. There's a tenth of the snow, and it hasn't melted. There's a tenth of somebody's washing. You count them as you go along, and you get to nine, and then you can hear the tenth one breathing.",
    PAIR: "The floor's going round. It's so slow that you'd not have known, but the wall's moved. There are grooves in it, as deep as ditches, running in to the middle, and there's a sound coming up through your boots like a great many people saying 'yes.' You can taste flour, and then you can taste stone.",
}
TH = "thunvald/th_"
_bare = dict(edge=[], bits=[])
_SHIP = [("stv_barrel_stack", 5), ("vot_crate_stack", 5), ("th_tarred_logs", 5)]
_STORE = [("th_barrel_and_mug", 7), ("vot_crate_stack", 5), ("dh_barrels", 4)]
_MILL = [("th_barrel_and_mug", 7), ("sk_giant_gear", 8), ("vot_crate_stack", 5)]
_LINT = [("th_barley_sheaf", 7), ("vot_crate_stack", 4)]
_BAYS = {n: (20 + 27 * ((n - 1) // 2), 54 if n % 2 else 112) for n in range(1, 10)}          # the odd ones along the top, the even ones along the bottom


def _threads(x0, x1, step, sag, wide=.55):
    """The weave of a cloth that's hanging: lines that dip in the middle."""
    def f(x, y):
        u = (x - x0) / (x1 - x0) * 2 - 1
        return wide - np.abs(((y - sag * (1 - u * u)) % step) - step / 2)
    return f


def _within(f, g):
    return lambda x, y: np.minimum(f(x, y), g(x, y))


def build(ring, grid, each):
    P = {}
    # ============================================================================================ THE CROW'S NEST
    P[NEST] = dict(
        seed=2401, cfg=dict(ao=.22, depth=.20, deep_dark=.92, lip=4),          # there's nothing round it but daylight
        rooms={"The Masthead": room(poly((74, 12), (102, 12), (106, 24), (98, 34), (78, 34), (70, 24)), "deck", edge=_SHIP), "The Main Yard": room(rect(66, 72, 110, 92, 4), "deck", edge=[("th_chain_bollard", 5), ("th_tarred_logs", 5)]),
               "The Port Yardarm": room(poly((10, 74), (34, 72), (40, 80), (36, 92), (14, 92), (8, 84)), "spar", edge=_SHIP), "The Starboard Yardarm": room(poly((140, 72), (164, 74), (168, 84), (162, 92), (140, 92), (134, 80)), "spar", edge=_SHIP),
               "The Crow's Nest": room(lobes((88, 146, 38, 28)), "basket", edge=[("th_chain_bollard", 6), ("th_shield_rack", 7), ("stv_barrel_stack", 5)])},
        links=[([(88, 18), (88, 2)], 12, "deck"), ([(88, 28), (88, 78)], 13, "mast"), ([(72, 82), (30, 82)], 11, "spar"), ([(104, 82), (146, 82)], 11, "spar"), ([(88, 88), (88, 126)], 13, "mast")],
        pools=[], water=(TH + "open_sky", 1.0, TH + "open_sky", .9),
        floors={"deck": (TH + "tarred_planks", 1.12), "mast": (TH + "log_wall", 1.20), "spar": (TH + "log_wall", 1.02), "basket": (TH + "carved_sand", .84), "weave": (TH + "cracked_clay", 1.02), "band": (TH + "iron_plates", 1.15), "sky": (TH + "open_sky", 1.12), "cloud": (TH + "cloud_floor", 1.05), "rope": (TH + "gold_grass", 1.1)}, walls={"wall": (TH + "cloud_floor", 1.14)},
        floor_shapes={**{f"band{i}": ("band", _box(88, 44 + i * 13, 7.5, .9)) for i in range(3)}, **{f"band{i}": ("band", _box(88, 98 + (i - 3) * 13, 7.5, .9)) for i in range(3, 6)}, **{f"yard{i}": ("band", _box(x, 82, .9, 6.5)) for i, x in enumerate((50, 62, 114, 126))},
                      **contours("nest", [(88, 146, 38, 28)], [("weave", .93), ("basket", .86), ("weave", .74), ("basket", .67), ("rope", .56), ("basket", .52)], .02, 3), **petals("rose", 88, 146, 16, 11.5, [("band", 1.0), ("weave", .84), ("band", .52), ("rope", .40)], 8, .16, .2),
                      "crease": ("rope", _within(lambda x, y: .5 - np.abs(y - 82), _box(88, 82, 17, 6)))},
        glows=[("mast", (150, 200, 255), 5.0, .10), ("basket", (255, 226, 180), 4.0, .06)],
        dressing=[*each(6, ("th_crystal_torch", 78, 22), ("th_crystal_torch", 98, 22), ("th_crystal_torch", 72, 78), ("th_crystal_torch", 104, 78), ("stv_ships_bell", 60, 138), ("th_crystal_torch", 116, 134), ("th_crystal_torch", 64, 158), ("th_crystal_torch", 112, 160)), *each(9, ("th_great_anchor", 22, 80)), *each(8, ("th_war_banner", 156, 80))],
        chests=[(30, 88), (146, 88), (114, 150)], bosses=[(88, 82, "The Lookout, Who's Still Shouting"), (88, 146, "What He Was Shouting About")], final="What He Was Shouting About", bits=[],
        effects=dict(particles={"sprites": ["p_mote"], "count": 22, "size": 0.2, "fall": -5, "wind": 16, "sway": 8, "spin": 0}),
    )
    # ============================================================================================ THE RIGHT-HAND POCKET
    _bag = lobes((86, 122, 46, 32))
    P[POCKET] = dict(
        seed=2402,
        rooms={"The Flap": room(poly((58, 12), (114, 12), (122, 22), (110, 34), (62, 34), (50, 22)), "cloth", edge=_LINT), "The Lint": room(lobes((86, 66, 24, 14)), "lint", edge=[("th_barley_sheaf", 6)]), "The Loose Change": room(poly((14, 60), (38, 52), (46, 68), (42, 88), (20, 92), (8, 76)), "cloth", edge=_LINT),
               "The Corner With the Crumbs": room(poly((130, 54), (152, 58), (164, 74), (156, 92), (134, 90), (126, 70)), "cloth", edge=_LINT), "The Bottom of the Pocket": room(_bag, "deep", edge=_LINT)},
        links=[([(86, 20), (86, 2)], 12, "cloth"), ([(86, 28), (86, 58)], 13, "cloth"), ([(68, 68), (38, 72)], 11, "cloth"), ([(104, 68), (134, 72)], 11, "cloth"), ([(86, 74), (86, 100)], 13, "deep")],
        pools=[], water=(TH + "marble_sand", .8, TH + "marble_sand", .7),
        floors={"cloth": (TH + "scree", .88), "deep": (TH + "scree", .72), "thread": (TH + "marble_sand", .84), "lint": (TH + "cloud_floor", .66), "fluff": (TH + "cloud_floor", .82), "coin": (TH + "cracked_clay", 1.30), "rim": (TH + "gold_grass", 1.25), "crumb": (TH + "carved_sand", 1.05), "paper": (TH + "marble_sand", 1.12), "ink": (TH + "basalt", .9), "wax": (TH + "red_clay", 1.12)}, walls={"wall": (TH + "block_wall", .50)},
        floor_shapes={"weave_a": ("thread", _within(_threads(50, 122, 5.2, 5), _box(86, 23, 38, 12))), "weave_b": ("thread", _within(_threads(8, 48, 5.2, 4), _box(28, 72, 21, 21))), "weave_c": ("thread", _within(_threads(126, 164, 5.2, 4), _box(145, 73, 20, 20))), "weave_d": ("thread", _within(_threads(38, 134, 6.4, 11), _box(86, 122, 48, 33))),
                      **heaps("fluff", [("fluff", 74, 64, 8), ("fluff", 98, 70, 9), ("fluff", 88, 58, 6), ("fluff", 60, 142, 6), ("fluff", 118, 138, 7)], 5),
                      "coin_r": ("rim", _cog(26, 72, 12, 26, .6)), "coin": ("coin", _cog(26, 72, 10.4, 1, 0)), "coin_i": ("rim", _cog(26, 72, 5.2, 5, 1.6)), **heaps("crumbs", [("crumb", 146, 70, 8), ("crumb", 138, 82, 5), ("crumb", 153, 82, 4), ("crumb", 142, 62, 3.5)], 9),
                      "letter_e": ("ink", _box(86, 124, 28.8, 16.8)), "letter": ("paper", _box(86, 124, 28, 16)), "fold_a": ("thread", _within(lambda x, y: .5 - np.abs((y - 108) - np.abs(x - 86) * -.55 - 15.4), _box(86, 124, 27.6, 15.6))), "fold_b": ("thread", _within(lambda x, y: .5 - np.abs((140 - y) - np.abs(x - 86) * -.42 - 11.8), _box(86, 124, 27.6, 15.6))),
                      **petals("seal", 86, 123, 7.6, 5.6, [("wax", 1.0), ("ink", .56), ("wax", .48)], 9, .07)},
        glows=[("deep", (255, 240, 210), 6.0, .10), ("lint", (220, 226, 255), 4.0, .08)],
        dressing=[*each(6, ("th_crystal_torch", 62, 20), ("th_crystal_torch", 110, 20), ("th_crystal_torch", 52, 112), ("th_crystal_torch", 120, 112), ("th_crystal_torch", 60, 146), ("th_crystal_torch", 112, 146)), *each(8, ("th_runestone", 38, 64), ("th_barrel_and_mug", 154, 66))],
        chests=[(18, 84), (150, 86), (86, 149)], bosses=[(86, 68, "The Lint, Three Hundred Years of It"), (86, 122, "The Letter He Was Meant to Carry")], final="The Letter He Was Meant to Carry", bits=[],
    )
    # ============================================================================================ THE TENTH PART
    _of = {1: ("grain", "grain"), 2: ("snow", "snow"), 3: ("red", "red"), 4: ("wool", "wool"), 5: ("sea", "sea"), 6: ("leaf", "leaf"), 7: ("night", "night"), 8: ("quilt", "quilt"), 9: ("ash", "ash")}
    P[TENTH] = dict(
        seed=2403,
        rooms={"The Weigh-In": room(rect(14, 138, 50, 172, 4), "board", edge=_STORE), "The Aisle": room(rect(14, 80, 146, 100, 3), "board", edge=[]), **{f"Number {n}": room(rect(x - 10, y - 9, x + 10, y + 9, 2), _of[n][0], edge=[]) for n, (x, y) in _BAYS.items()},
               "The Tenth Bay": room(rect(154, 52, 194, 126, 6), "board", edge=_STORE)},
        links=[([(30, 160), (30, 174)], 12, "board"), ([(34, 146), (34, 134), (33, 96)], 6, "board"), *[([(x, y + (6 if y < 80 else -6)), (x, 90)], 8, "board") for n, (x, y) in _BAYS.items()], ([(138, 90), (164, 90)], 13, "board")],
        pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7),
        floors={"board": (TH + "tarred_planks", 1.30), "dark": (TH + "tarred_planks", .72), "grain": (TH + "gold_grass", 1.15), "snow": (TH + "packed_snow", 1.02), "red": (TH + "red_clay", 1.05), "wool": (TH + "cloud_floor", 1.0), "sea": (TH + "glacier_ice", 1.05), "leaf": (TH + "clover", 1.05), "night": (TH + "basalt", .82), "quilt": ("caelora/ground/cs_patchwork_rugs", 1.0), "ash": (TH + "ember_ash", 1.0), "chalk": (TH + "marble_sand", 1.2)}, walls={"wall": (TH + "log_wall", .80)},
        floor_shapes={**{f"line{n}": ("chalk", _box(x, 80.6 if y < 80 else 99.4, 4.6, .45)) for n, (x, y) in _BAYS.items()}, "run_a": ("dark", _box(80, 85.6, 64, .4)), "run_b": ("dark", _box(80, 94.4, 64, .4)),
                      **{f"tally{i}": ("chalk", _box(20 + i * 4.4, 152, .42, 4.4)) for i in range(4)}, "tally_x": ("chalk", _box(26.6, 152, 9.4, .42, -.42)),
                      **petals("all", 174, 89, 17, 24, [(k, f) for k, f in zip(("grain", "snow", "red", "wool", "sea", "leaf", "night", "quilt", "ash"), (1.0, .90, .80, .70, .60, .50, .40, .30, .19))], 10, .10, .1)},
        glows=[("snow", (200, 224, 255), 4.0, .10), ("grain", (255, 214, 120), 4.0, .10), ("red", (255, 110, 80), 3.0, .10), ("sea", (140, 200, 255), 4.0, .10)],
        dressing=[*each(6, ("th_crystal_torch", 20, 146), ("th_crystal_torch", 44, 146), ("th_crystal_torch", 160, 60), ("th_crystal_torch", 188, 60), ("th_crystal_torch", 160, 120), ("th_crystal_torch", 188, 120)), *each(8, ("th_barley_sheaf", 20, 50), ("th_red_jars", 47, 50), ("th_longship", 74, 50), ("th_stone_ring", 101, 50), ("th_fire_pit", 128, 50), ("th_wind_pine", 20, 116), ("th_beehive", 74, 116)), *each(6, ("cs_washing_line", 101, 116))],
        chests=[(44, 166), (47, 58), (128, 58)], bosses=[(134, 90, "The Tithe-Man, One in Ten"), (174, 88, "Everybody's Tenth")], final="Everybody's Tenth", bits=[],
    )
    # ============================================================================================ THE OLD PAIR
    P[PAIR] = dict(
        seed=2404,
        rooms={"The Mason's Step": room(poly((74, 156), (106, 156), (112, 166), (104, 178), (76, 178), (68, 166)), "slab", edge=_MILL), "The Bed Stone": room(lobes((90, 116, 34, 25)), "stone", edge=[]), "The Bran Room": room(poly((8, 104), (30, 100), (38, 114), (34, 132), (14, 134), (4, 118)), "bran", edge=_MILL),
               "The Sharpening Bench": room(poly((150, 100), (172, 104), (176, 118), (166, 134), (146, 132), (142, 114)), "slab", edge=_MILL), "The Runner Stone": room(lobes((90, 44, 40, 30)), "stone", edge=[])},
        links=[([(90, 168), (90, 182)], 12, "slab"), ([(90, 160), (90, 136)], 13, "slab"), ([(60, 116), (30, 118)], 11, "bran"), ([(120, 116), (150, 118)], 11, "slab"), ([(90, 94), (90, 68)], 13, "neck")],
        pools=[], water=(TH + "falling_water", .8, TH + "river_stones", .7),
        floors={"slab": (TH + "block_wall", 1.0), "stone": (TH + "scree", 1.18), "groove": (TH + "basalt", 1.0), "rim": (TH + "iron_plates", 1.12), "bran": (TH + "cracked_clay", 1.12), "flour": (TH + "marble_sand", 1.20), "neck": (TH + "log_wall", 1.28), "red": (TH + "red_clay", 1.10), "gold": (TH + "gold_grass", 1.2)}, walls={"wall": (TH + "basalt", .66)},
        floor_shapes={"rim_a": ("rim", lambda x, y: np.minimum(_cog(90, 116, 33.4, 1, 0, 0, .735)(x, y), -_cog(90, 116, 30.6, 1, 0, 0, .735)(x, y))), "cut_a": ("groove", _furrows(90, 116, 29, 10, .735)), "eye_a": ("neck", _cog(90, 116, 7.6, 1, 0, 0, .735)), "eye_ai": ("rim", _cog(90, 116, 4.4, 8, 1.0, 0, .735)),
                      "rim_b": ("rim", lambda x, y: np.minimum(_cog(90, 44, 39.4, 1, 0, 0, .75)(x, y), -_cog(90, 44, 36.2, 1, 0, 0, .75)(x, y))), "cut_b": ("groove", _furrows(90, 44, 34.6, 12, .75)), "eye_b": ("red", _cog(90, 44, 10, 1, 0, 0, .75)), "eye_bi": ("flour", _cog(90, 44, 7.4, 12, 1.4, 0, .75)),
                      **heaps("spill", [("flour", 116, 60, 7), ("flour", 62, 28, 6), ("flour", 112, 132, 6), ("bran", 66, 100, 5), ("gold", 18, 112, 7), ("gold", 26, 124, 5)], 13), "axle": ("rim", _box(90, 81, .7, 13))},
        glows=[("stone", (255, 238, 206), 5.0, .07), ("bran", (255, 210, 130), 4.0, .08)],
        dressing=[*each(6, ("th_crystal_torch", 76, 164), ("th_crystal_torch", 104, 164), ("th_crystal_torch", 72, 80), ("th_crystal_torch", 108, 80)), *each(8, ("th_red_jars", 28, 108), ("th_giant_cart", 164, 112)), *each(7, ("cv_great_chisel", 154, 126))],
        chests=[(14, 126), (166, 124), (122, 34)], bosses=[(90, 100, "The Dresser, Who Can't Get It Flat"), (90, 44, "The Old Pair, Still Grinding")], final="The Old Pair, Still Grinding", bits=[],
    )
    return P


T0A, T0B, T0C = "Topsail Hand", "Sail That's Full of Wind", "Gull the Right Way Up"
T1A, T1B, T1C = "Coin That's Got Legs", "Moth in the Lining", "Crumb From His Last Dinner"
T2A, T2B, T2C = "Every Tenth Man", "Tenth Sheep", "Tenth of the Weather"
T3A, T3B, T3C = "Mill-Pick", "Grit That Got in the Bread", "Crab in the Works"
TRASH = {
    NEST: [(88, 26, (T0A, T0C, T0A)), (88, 52, (T0C, T0A, T0B, T0C)), (30, 82, (T0B, T0A, T0B)), (146, 82, (T0A, T0C, T0A, T0B)), (88, 108, (T0B, T0B, T0C, T0A)), (62, 146, (T0A, T0A, T0B, T0C))],
    POCKET: [(86, 24, (T1B, T1A, T1B)), (86, 46, (T1C, T1B, T1C, T1A)), (32, 78, (T1A, T1A, T1B, T1A)), (144, 76, (T1C, T1C, T1C, T1B)), (62, 120, (T1B, T1A, T1C, T1B)), (112, 124, (T1A, T1C, T1B, T1A))],
    TENTH: [(32, 154, (T2A, T2B, T2A)), (34, 90, (T2B, T2A, T2B, T2B)), (61, 90, (T2A, T2A, T2C)), (88, 90, (T2C, T2B, T2A, T2C)), (74, 56, (T2C, T2C, T2C)), (110, 88, (T2A, T2B, T2A, T2C))],
    PAIR: [(90, 164, (T3C, T3A, T3C)), (90, 142, (T3A, T3B, T3A, T3B)), (22, 118, (T3B, T3C, T3B, T3B)), (160, 118, (T3A, T3A, T3C, T3A)), (90, 80, (T3B, T3A, T3C, T3B)), (62, 46, (T3C, T3B, T3C, T3A)), (116, 48, (T3A, T3B, T3B))],
}
SHADES = {NEST: 0.05, POCKET: 0.22, TENTH: 0.14, PAIR: 0.20}
