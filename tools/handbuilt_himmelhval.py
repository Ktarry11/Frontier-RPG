"""
Hand-built HIMMELHVAL, the first T2 raid (docs/himmelhval_raid.md, docs/place_standard.md).

Four maps, and you only ever go down. What you'd tell a friend about each:

  THE NIGHT WATCH     there's a whaling ship moored to her, half a mile up, with its harpoons still in her back. You fight your way along the deck of it.
  THE CUTTING FLOOR   under the ship they've dug a pit as big as a town square, in steps, and they've laid boards over the red.
  THE RED HALLS       you're inside. The halls are as round as wells, they've got a pulse, and one of them's flooded.
  THE HEART           there's a door that she grew herself, and a lock that the giants put on it afterward, and then there's the heart.

HARD CONTRACTS (world/portal_manager.py, data/raids/raids.json "doors")
  Hjarteslag, beside the seal in the Red Cut (188, 146) <-> the Night Watch's gangway (44, 121), arrive (44, 115)
  the Night Watch's hoist (166, 121) <-> the Cutting Floor (90, 0), arrive (90, 6) or back at (166, 115)
  the Cutting Floor's bottom (90, 189) <-> the Red Halls (100, 0), arrive (100, 6) or back at (90, 183)
  the Red Halls' end (100, 203) <-> the Heart (95, 0), arrive (95, 6) or back at (100, 197)
THE BUILDING is tools/cave_kit.py.
"""
import math

import numpy as np

from tools.cave_kit import CaveKit, contours, lobes, poly, rect, room

SHIP, FLOOR = "Himmelhval", "Himmelhval: The Cutting Floor"
HALLS, HEART = "Himmelhval: The Red Halls", "Himmelhval: The Heart"
FLOORS = (SHIP, FLOOR, HALLS, HEART)
REGION = "Hjarteslag"
HV, TH, G, FG = "assets/tiles/thunvald/baked_hval_", "thunvald/th_", "mulgore/ground/", "fallen_bluff/ground/"
CORAL = "sea/ground/ab_glow_coral_rock"
P = "core"
DESC = {
    SHIP: "It's a ship, and there isn't any water. She's moored by a dozen lines as thick as trees, and every one of them ends in a harpoon, and every harpoon's in the white hill down below. The night watch is still at work.",
    FLOOR: "They've cut it in steps, like a quarry. There are boards laid from side to side, and everything's running down to the middle. It's warm. You can hear somebody shouting for more barrels.",
    HALLS: "It's round, and it's red, and it's as high as a church. The floor lifts under your boots, and it holds, and it goes down again. You wait for it to stop doing that.",
    HEART: "It isn't red in here. It's all pearl, and it's quiet, and there's gold light coming under the door at the end. There's a sound, too. You've been hearing it for so long that you'd stopped noticing.",
}


def _round(bx, by, rx, ry, things, gaps=()):
    """What's stood round a boss, in a loose ring, with a way left through it at each of the gaps (degrees, clockwise from the top). It leaves the top clear for the landmark."""
    out, n = [], len(things)
    free = [a for a in range(32, 330, 4) if all(abs((a - g + 180) % 360 - 180) > 24 for g in gaps)]
    for i, (name, h) in enumerate(things):
        a = math.radians(free[int((i + .5) * len(free) / n)])
        k = 1 + .10 * ((i * 7) % 3 - 1)
        out.append((name, int(round(bx + rx * k * math.sin(a))), int(round(by - ry * k * math.cos(a))), h, P))
    return out


def _limb(*pts):
    """A round hall that bends: (x, y, half width) down its length."""
    left, right = [], []
    for i, (x, y, w) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1
        left.append((x - dy / d * w, y + dx / d * w))
        right.append((x + dy / d * w, y - dx / d * w))
    return poly(*(left + right[::-1]))


def _oval(cx, cy, a, b, thick=0.0):
    def f(x, y):
        k = (1 - np.sqrt(((x - cx) / a) ** 2 + ((y - cy) / b) ** 2)) * min(a, b)
        return np.minimum(k, thick - k) if thick else k
    return f


def _many(*fs):
    return lambda x, y: np.max([f(x, y) for f in fs], axis=0)


def _line(x0, y0, x1, y1, w):
    dx, dy = x1 - x0, y1 - y0
    d2 = dx * dx + dy * dy

    def f(x, y):
        t = np.clip(((x - x0) * dx + (y - y0) * dy) / d2, 0, 1)
        return w - np.hypot(x - x0 - t * dx, y - y0 - t * dy)
    return f


def _teeth(cx, cy, r0, r1, n, turn=0.0):
    """A ring of teeth, all pointing in."""
    def f(x, y):
        a = np.arctan2((y - cy) * 1.35, x - cx) + turn
        r = np.hypot(x - cx, (y - cy) * 1.35)
        k = (r - r0) / (r1 - r0)
        w = np.abs(((a * n / (2 * np.pi)) % 1) - .5) * 2                  # 0 at the middle of a tooth
        return np.where((k > 0) & (k < 1), (k * .8 - w) * 2.2, -1.0)
    return f


def _edges(pts, w):
    """A line all the way round a shape."""
    return _many(*[_line(*a, *b, w) for a, b in zip(pts, pts[1:] + pts[:1])])


def _sinew(x0, y0, x1, y1, w, bend=3.0, waves=1.5):
    """A cord in the floor. It's thick where it starts and it wanders."""
    dx, dy = x1 - x0, y1 - y0
    d = math.hypot(dx, dy)

    def f(x, y):
        t = ((x - x0) * dx + (y - y0) * dy) / d / d
        off = ((x - x0) * -dy + (y - y0) * dx) / d - bend * np.sin(t * np.pi * 2 * waves)
        return np.where((t > 0) & (t < 1), w * (1 - .8 * t) - np.abs(off), -1.0)
    return f


def _rings(cx, cy, a, b, step, n, thick=.7):
    return _many(*[_oval(cx, cy, a - step * i, b - step * i * b / a, thick) for i in range(n)])


# ------------------------------------------------------------------------------------------------- the Night Watch
#: the hull, bow to the west
CY = 60
_HULL = [(x, CY + (y - 72) * .66) for x, y in ((8, 72), (20, 58), (38, 46), (62, 39), (96, 36), (134, 36), (166, 39), (190, 45), (194, 72), (190, 99), (166, 105), (134, 108), (96, 108), (62, 105), (38, 98), (20, 86))]
_in = lambda k, up=1.0: [(100 + (x - 100) * k, CY + (y - CY) * k * up) for x, y in _HULL]
#: the harpoons' lines: where each leaves the rail, and where it goes
_LINES = [(24, 71, 2, 104), (66, 81, 58, 121), (90, 83, 88, 121), (118, 83, 122, 121), (144, 83, 150, 121), (186, 76, 205, 108), (30, 48, 8, 14), (70, 39, 56, 0), (110, 37, 112, 0), (150, 37, 166, 0), (186, 45, 205, 18)]
P_SHIP = dict(
    region=REGION, slug="hval_ship", baked=HV + "ship", seed=2901, size=(206, 122), door=(44, 121), start=(44, 115), more_doors=[(166, 121)], desc=DESC[SHIP],
    rooms={
        "_under_a_sky": room(rect(0, 0, 205, 121), "sky", "wall", []),
        # her back, a long way down, and where the harpoons went in
        "_under_c_shade": room(poly((-4, 102), (40, 93), (100, 89), (160, 93), (210, 104), (210, 126), (-4, 126)), "hideshade", "wall", []),
        "_under_d_back": room(poly((-4, 109), (40, 99), (100, 95), (160, 99), (210, 110), (210, 126), (-4, 126)), "hide", "wall", []),
        "_under_e_hull": room(poly(*_in(1.04, 1.06)), "hull", "wall", []),
        "The Gangway": room(rect(38, 100, 50, 118), "planks", "wall"),
        "The Night Watch": room(poly(*_HULL), "deck", "wall"),
        "_waist": room(poly((50, 45), (134, 42), (134, 78), (50, 75)), "boards", "wall", []),
        "_fore": room(poly((15, 60), (27, 51), (42, 46), (42, 74), (27, 69)), "boards", "wall", []),
        "_quarter": room(poly((142, 43), (184, 46), (187, 60), (184, 74), (142, 77)), "boards", "wall", []),
        "_hatch1": room(rect(68, 56, 78, 64), "hold", "wall", []), "_hatch2": room(rect(108, 56, 118, 64), "hold", "wall", []),
        "The Hoist": room(rect(159, 98, 173, 118), "planks", "wall"),
    },
    links=[([(44, 115), (44, 121)], 9, "planks"), ([(44, 106), (46, 74)], 9, "planks"), ([(166, 76), (166, 106)], 11, "planks"), ([(166, 110), (166, 121)], 9, "planks")],
    floors={"sky": (TH + "dusk_sky", 1.0), "cloud": (TH + "dusk_cloud", 1.0), "hideshade": (TH + "marble_sand", .42), "hide": (TH + "marble_sand", .74), "hull": (TH + "tarred_planks", .34), "deck": ("round_road/ground/rr_floorboards", .92),
            "boards": ("sky/ground/sk_deck_pale", .82), "hold": (TH + "basalt", .16), "planks": ("sky/ground/sk_deck_planks", .62), "rope": (TH + "rutted_path", .92), "scar": (TH + "red_clay", .92), "yard": ("sky/ground/sk_deck_planks", .74)},
    walls={"wall": (TH + "tarred_planks", .40)}, solid_floors=("sky", "hideshade", "hide", "hull", "hold"),
    floor_shapes={**contours("sky", [(34, 18, 34, 9), (150, 10, 46, 8), (4, 74, 12, 16), (200, 92, 14, 9)], [("cloud", 1.0)], .22, 4, jag=.2), **{f"line{i}": ("rope", _line(*q, .75)) for i, q in enumerate(_LINES)},
                  "wounds": ("scar", _many(*[_oval(x1 + (x0 - x1) * .18, y1 + (y0 - y1) * .18, 3.0, 2.0) for x0, y0, x1, y1 in _LINES[1:5]])),
                  "rail": ("yard", _many(_edges(_HULL, .8), _line(46, 44, 46, 76, .6), _line(138, 38, 138, 82, .6), _edges([(67, 55), (79, 55), (79, 65), (67, 65)], .5), _edges([(107, 55), (119, 55), (119, 65), (107, 65)], .5))),
                  "round": ("yard", _rings(162, 61, 14, 10.4, 5, 2, .7))},
    glows=[("boards", (255, 180, 90), 5.0, .06)], bosses=[(162, 61, "Hrafnir Ironhook")], final="Hrafnir Ironhook", chests=[(17, 60)],
    packs=[(60, [(50, 70, "Ironhook Harpooner"), (54, 67, "Loose Hook"), (54, 73, "Loose Hook"), (58, 70, "Carrion Gull")]),
           (60, [(30, 60, "Ironhook Winchman"), (27, 57, "Ironhook Harpooner"), (27, 63, "Ironhook Harpooner")]),
           (60, [(62, 50, "Loose Hook"), (66, 48, "Loose Hook"), (66, 53, "Loose Hook"), (58, 52, "Loose Hook")]),
           (60, [(94, 62, "Ironhook Winchman"), (91, 58, "Carrion Gull"), (91, 66, "Carrion Gull"), (98, 62, "Ironhook Harpooner")]),
           (60, [(124, 72, "Ironhook Harpooner"), (120, 74, "Ironhook Harpooner"), (128, 74, "Loose Hook"), (124, 69, "Carrion Gull")]),
           (60, [(127, 49, "Ironhook Winchman"), (123, 47, "Loose Hook"), (131, 47, "Loose Hook"), (127, 53, "Ironhook Harpooner")])],
    edge=[("bs_cargo_net", 4), ("bs_rope_coil", 3), ("bs_barrel_cluster", 4), ("bs_crate_stack", 4), ("bs_sail_bundle", 3)], bits=[],
    dressing=[("hv_mainmast", 162, 56, 17, P), ("hv_mainmast", 93, 55, 17, P), ("hv_mainmast", 35, 54, 14, P),
              *_round(162, 62, 12.5, 8.6, [("bs_lamp_post", 7), ("bs_barrel_cluster", 4), ("sot_hook_rack", 5), ("bs_rope_coil", 3), ("na_cable_winch", 4), ("bs_crate_stack", 4), ("bs_sail_bundle", 3), ("bs_lamp_post", 7)], (180, 270)),
              ("th_winch_house", 60, 45, 7, P), ("th_winch_house", 112, 42, 7, P), ("na_cable_winch", 74, 77, 5, P), ("na_cable_winch", 104, 79, 5, P), ("na_cable_winch", 136, 78, 5, P),
              ("hv_harpoon_gun", 62, 78, 5, P), ("hv_harpoon_gun", 88, 80, 5, P), ("hv_harpoon_gun", 120, 80, 5, P), ("hv_harpoon_gun", 182, 73, 5, P), ("hv_harpoon_gun", 82, 43, 5, P), ("hv_harpoon_gun", 132, 42, 5, P), ("sot_hook_rack", 100, 44, 5, P),
              ("bs_lamp_post", 50, 56, 7, P), ("bs_lamp_post", 82, 70, 7, P), ("bs_lamp_post", 104, 54, 7, P), ("bs_lamp_post", 122, 62, 7, P), ("bs_ships_bell", 188, 62, 5, P), ("th_great_anchor", 24, 54, 7, P), ("th_great_anchor", 25, 70, 7, P),
              ("bs_cargo_net", 72, 70, 4, P), ("bs_powder_barrels", 84, 56, 4, P), ("bs_crate_stack", 103, 68, 4, P), ("bs_rope_coil", 111, 52, 3, P), ("bs_sail_bundle", 66, 62, 3, P), ("bs_barrel_cluster", 121, 58, 4, P),
              ("th_red_jars", 114, 70, 4, P), ("th_red_jars", 78, 50, 4, P), ("sn_pulley_hoist", 157, 101, 8, False), ("sn_pulley_hoist", 176, 101, 8, False), ("cs_chain_anchor", 36, 104, 6, False), ("cs_chain_anchor", 53, 104, 6, False)])

# ------------------------------------------------------------------------------------------------- the Cutting Floor
_PIT = [(90, 14), (124, 16), (152, 26), (168, 48), (172, 84), (166, 122), (150, 152), (124, 170), (90, 176), (56, 170), (30, 152), (14, 122), (8, 84), (12, 48), (28, 26), (56, 16)]
_step = lambda k, dy=0: [(90 + (x - 90) * k, 96 + dy + (y - 96) * k) for x, y in _PIT]
P_FLOOR = dict(
    region=REGION, slug="hval_floor", baked=HV + "floor", seed=2911, size=(182, 190), door=(90, 0), start=(90, 6), more_doors=[(90, 189)], desc=DESC[FLOOR],
    rooms={
        "_under_a_hide": room(rect(0, 0, 181, 189), "hide", "wall", []),
        "_under_b_rim": room(poly(*_step(1.04)), "iron", "wall", []),
        "_under_c1": room(poly(*_step(1.0)), "clay1", "wall", []), "_under_c2": room(poly(*_step(.80, 2)), "clay2", "wall", []), "_under_c3": room(poly(*_step(.60, 4)), "clay3", "wall", []),
        # where it's too deep to stand: a red pool each side of the boards
        "_under_d1": room(lobes((40, 104, 13, 26), (50, 80, 10, 10), (48, 126, 10, 9)), "red", "wall", []), "_under_d2": room(lobes((141, 100, 12, 24), (131, 82, 9, 9), (130, 126, 12, 9)), "red", "wall", []),
        "The Head of the Ramp": room(poly((66, 0), (114, 0), (118, 16), (106, 24), (74, 24), (62, 16)), "planks", "wall"),

        "The Barrel Deck": room(poly((62, 74), (118, 74), (124, 100), (118, 128), (62, 128), (56, 100)), "planks", "wall"),
        "_deck2": room(poly((70, 82), (110, 82), (114, 100), (110, 120), (70, 120), (66, 100)), "boards", "wall", []),
        "The Bottom of the Cut": room(lobes((90, 164, 22, 12)), "deep", "wall"),
    },
    links=[([(90, 6), (90, 0)], 9, "planks"), ([(90, 18), (90, 80)], 11, "boards"), ([(70, 20), (36, 42), (20, 84)], 9, "boards"), ([(110, 20), (144, 42), (160, 84)], 9, "boards"), ([(20, 98), (66, 101)], 9, "boards"), ([(160, 98), (114, 101)], 9, "boards"), ([(90, 122), (90, 160)], 11, "boards"),
           ([(90, 164), (90, 189)], 9, "deep")],
    floors={"hide": (TH + "marble_sand", .58), "iron": (TH + "iron_plates", .74), "clay1": (TH + "marble_sand", .82), "clay2": (TH + "red_clay", .80), "clay3": (G + "na_pit_membrane", .74), "red": (G + "na_blood_shallow", .92), "deep": (FG + "mu_thread_mesh", .66),
            "planks": ("round_road/ground/rr_floorboards", .92), "boards": ("sky/ground/sk_deck_planks", .66), "lip": (TH + "iron_plates", .84), "stain": (G + "na_blood_deep", 1.0), "nail": (TH + "iron_plates", .62)},
    walls={"wall": (TH + "marble_sand", .40)}, solid_floors=("hide", "iron", "red"),
    floor_shapes={"lip1": ("nail", _edges(_step(.80, 2), 1.0)), "lip2": ("lip", _edges(_step(.60, 4), 1.1)), "ring": ("nail", _many(_rings(90, 101, 21, 16, 7, 2, .9), _edges([(62, 74), (118, 74), (124, 100), (118, 128), (62, 128), (56, 100)], .7))), "run": ("stain", _many(_sinew(76, 109, 58, 122, 2.0, 1.6, .7), _sinew(104, 91, 121, 79, 1.8, 1.4, .7), _oval(82, 112, 5, 3), _oval(101, 91, 4, 2.6)))},
    glows=[("red", (255, 60, 50), 4.0, .20), ("deep", (255, 70, 60), 4.0, .14)], bosses=[(90, 102, "Harvestmaster Ulfgrim")], final="Harvestmaster Ulfgrim", chests=[(20, 140), (161, 140)],
    packs=[(60, [(90, 46, "Deck Foreman"), (86, 42, "Deck Flenser"), (94, 42, "Deck Flenser"), (90, 38, "Barrel Runner")]),
           (60, [(44, 38, "Deck Chainguard"), (40, 34, "Deck Flenser"), (48, 34, "Deck Flenser"), (44, 43, "Barrel Runner")]),
           (60, [(136, 38, "Deck Foreman"), (132, 34, "Barrel Runner"), (140, 34, "Barrel Runner"), (136, 43, "Deck Chainguard")]),
           (60, [(24, 116, "Deck Flenser"), (20, 112, "Deck Flenser"), (24, 121, "Deck Chainguard"), (20, 120, "Barrel Runner")]),
           (60, [(158, 116, "Deck Chainguard"), (162, 112, "Deck Foreman"), (158, 121, "Deck Flenser"), (162, 120, "Deck Flenser")]),
           (60, [(90, 148, "Deck Foreman"), (86, 145, "Deck Chainguard"), (94, 145, "Deck Chainguard"), (90, 152, "Deck Flenser")])],
    edge=[("th_flensing_rack", 5), ("th_red_jars", 5), ("sn_scaffold", 7), ("bs_barrel_cluster", 4), ("cs_chain_pile", 4)], bits=[],
    dressing=[("hv_barrel_winch", 90, 97, 13, P), ("na_cable_winch", 66, 82, 5, P), ("na_cable_winch", 114, 82, 5, P),
              *_round(90, 103, 12.5, 8.4, [("bs_powder_barrels", 4), ("th_flensing_rack", 5), ("sc_brazier", 5), ("bs_barrel_cluster", 4), ("bs_barrel_cluster", 4), ("sc_brazier", 5), ("th_red_jars", 5), ("bs_powder_barrels", 4)], (180, 90, 270)), ("bs_barrel_cluster", 64, 113, 4, P), ("bs_powder_barrels", 116, 113, 5, P),
              ("th_red_jars", 80, 52, 5, P), ("bs_barrel_cluster", 100, 60, 4, P), ("bs_powder_barrels", 80, 66, 4, P), ("sc_brazier", 100, 40, 5, P), ("sc_brazier", 80, 34, 5, P), ("th_flensing_rack", 34, 88, 6, P), ("th_red_jars", 147, 88, 5, P), ("bs_barrel_cluster", 24, 100, 4, P), ("bs_barrel_cluster", 157, 104, 4, P),
              ("cs_chain_pile", 60, 60, 4, P), ("cs_chain_pile", 120, 60, 4, P), ("sn_scaffold", 58, 146, 7, P), ("sn_scaffold", 122, 146, 7, P), ("th_red_jars", 100, 138, 5, P), ("bs_barrel_cluster", 80, 134, 4, P), ("th_red_jars", 70, 126, 5, P), ("th_red_jars", 111, 126, 5, P),
              ("sc_brazier", 74, 80, 5, P), ("sc_brazier", 106, 80, 5, P), ("sc_brazier", 78, 125, 5, P), ("sc_brazier", 103, 125, 5, P), ("th_flensing_rack", 76, 14, 6, P), ("th_flensing_rack", 104, 14, 6, P), ("sn_pulley_hoist", 40, 58, 9, P), ("sn_pulley_hoist", 141, 58, 9, P), ("sn_pulley_hoist", 38, 142, 9, P), ("sn_pulley_hoist", 143, 142, 9, P),
              ("cs_chain_anchor", 72, 170, 7, P), ("cs_chain_anchor", 109, 170, 7, P), ("ab_glow_anemones", 74, 160, 4, P), ("ab_tube_worms", 106, 158, 5, P)])

# ------------------------------------------------------------------------------------------------- the Red Halls
_VEIN = [((100, 0, 9), (100, 12, 9), (98, 26, 12), (100, 42, 20)), ((92, 46, 12), (66, 56, 11), (46, 72, 11), (38, 92, 14)), ((108, 46, 12), (134, 56, 11), (154, 72, 11), (162, 92, 14)),
         ((38, 112, 13), (46, 136, 11), (68, 154, 11), (94, 164, 14)), ((162, 112, 13), (154, 136, 11), (132, 154, 11), (106, 164, 14))]
#: and the ones that you can see and can't walk down
_THIN = [((78, 30, 5), (56, 26, 4), (36, 34, 3), (18, 30, 1)), ((122, 30, 5), (146, 24, 4), (166, 32, 3), (186, 26, 1)), ((20, 96, 6), (8, 110, 4), (6, 132, 1)), ((180, 96, 6), (192, 112, 4), (194, 134, 1)), ((44, 150, 5), (28, 164, 4), (22, 184, 1)), ((156, 150, 5), (172, 166, 4), (176, 186, 1)),
         ((100, 66, 6), (96, 84, 5), (100, 104, 5), (97, 122, 4), (100, 140, 1)), ((98, 88, 4), (82, 98, 3), (72, 112, 1)), ((100, 96, 4), (118, 104, 3), (128, 118, 1))]
P_HALLS = dict(
    region=REGION, slug="hval_halls", baked=HV + "halls", seed=2921, size=(202, 204), door=(100, 0), start=(100, 6), more_doors=[(100, 203)], desc=DESC[HALLS],
    rooms={
        **{f"_under_t{i}": room(_limb(*q), "thin", "wall", []) for i, q in enumerate(_THIN)},
        "The Way In": room(_limb(*_VEIN[0]), "flesh", "wall", []),
        "The Feeding Ground": room(lobes((100, 48, 29, 21)), "pale", "wall"),
        "The Iron Hall": room(poly((38, 72), (56, 80), (62, 98), (56, 118), (38, 126), (20, 118), (14, 98), (20, 80)), "iron", "wall"),
        "The Flood": room(_limb((166, 70, 16), (160, 88, 21), (160, 106, 21), (166, 126, 16)), "wet", "wall"),
        "Where It All Meets": room(lobes((100, 172, 27, 18)), "flesh", "wall"),
    },
    links=[([(100, 12), (100, 40)], 13, "flesh"), ([(84, 54), (64, 60), (48, 82)], 13, "flesh"), ([(116, 54), (136, 60), (152, 82)], 13, "flesh"), ([(42, 118), (54, 144), (82, 164)], 13, "flesh"), ([(158, 118), (146, 144), (118, 164)], 13, "flesh"), ([(100, 180), (100, 203)], 11, "flesh")],
    pools=[(158, 72, 6, 3.4, 0), (174, 104, 5, 4, 0), (150, 114, 6, 3.6, 0)], water=(G + "na_blood_shallow", 1.1, G + "na_blood_deep", .9),
    floors={"thin": (FG + "mu_crimson_coral", .34), "flesh": (FG + "mu_thread_mesh", .72), "pale": (G + "na_pit_membrane", .80), "iron": (TH + "iron_plates", .70), "wet": (G + "na_blood_shallow", .74), "fold": (FG + "mu_thread_mesh", 1.0), "tooth": (TH + "marble_sand", 1.02), "gum": (FG + "mu_crimson_coral", .52), "link": (TH + "iron_plates", 1.34),
            "tide": (G + "na_blood_shallow", 1.25), "scab": (FG + "mu_scab_crust", .70)},
    walls={"wall": (FG + "mu_crimson_coral", .34)}, solid_floors=("thin",),
    floor_shapes={"folds": ("fold", lambda x, y: np.where((np.hypot((x - 38) / 30, (y - 98) / 32) > 1) & (np.hypot((x - 162) / 28, (y - 98) / 38) > 1) & (np.hypot((x - 100) / 30, (y - 48) / 22) > 1),
                                                          .55 - np.abs(((np.hypot(x - 100, (y - 104) * 1.05) + 2.0 * np.sin(np.arctan2(y - 104, x - 100) * 22)) % 5.5) - 2.75) * .9, -1.0)),
                  "teeth1": ("tooth", _teeth(100, 48, 21, 27.4, 34)), "teeth2": ("tooth", _teeth(100, 48, 13, 18, 22, .1)), "gum1": ("gum", _oval(100, 48, 8, 6)),
                  "chain": ("link", _many(*[_oval(38, 78 + 10 * k, 3.0 if k % 2 else 5.4, 6.4, 1.5) for k in range(5)], _oval(38, 99, 20, 22, 1.4))),
                  "tide": ("tide", _many(*[lambda x, y, k=k: np.where((x > 138) & (x < 184) & (y > 62) & (y < 132), .7 - np.abs(x - 161 - 5 * np.sin((y + 17 * k) * .13) - 9 * (k - 1)), -1.0) for k in range(3)])),
                  "meet": ("scab", _rings(100, 172, 20, 13, 6, 2, .9))},
    glows=[("pool", (255, 60, 50), 5.0, .34), ("wet", (255, 70, 60), 4.0, .06), ("flesh", (255, 90, 70), 4.0, .08), ("pale", (255, 150, 140), 4.0, .08)],
    bosses=[(100, 46, "Sligra, the Lamprey Queen"), (38, 98, "Jarnkett, the Chain Colossus"), (162, 96, "Blodvarr, the Red Tide")], final="Blodvarr, the Red Tide", chests=[(118, 178), (22, 112)],
    packs=[(60, [(100, 18, "Wound Lamprey"), (96, 21, "Wound Lamprey"), (104, 21, "Wound Lamprey")]),
           (60, [(60, 64, "Broken Link"), (56, 60, "Broken Link"), (64, 68, "Broken Link"), (58, 69, "Wound Lamprey")]),
           (60, [(140, 64, "Red Droplet"), (136, 60, "Red Droplet"), (144, 60, "Red Droplet"), (140, 69, "Red Droplet")]),
           (60, [(50, 138, "Red Current"), (46, 134, "Broken Link"), (54, 134, "Wound Lamprey"), (52, 143, "Broken Link")]),
           (60, [(150, 138, "Red Current"), (146, 134, "Red Droplet"), (154, 134, "Red Droplet"), (150, 143, "Wound Lamprey")]),
           (60, [(100, 170, "Red Current"), (95, 167, "Wound Lamprey"), (105, 167, "Wound Lamprey"), (100, 176, "Red Droplet"), (104, 174, "Red Droplet")])],
    edge=[("na_pod_cluster", 4), ("ab_tube_worms", 5), ("na_closed_pod", 4), ("ab_glow_anemones", 4)], bits=[],
    dressing=[("hv_tooth_ring", 100, 43, 12, P), *_round(100, 49, 13, 8.6, [("na_pod_cluster", 4), ("ab_tube_worms", 5), ("na_closed_pod", 4), ("na_pod_cluster", 4), ("na_closed_pod", 4), ("ab_tube_worms", 5), ("na_pod_cluster", 4)], (118, 242)),
              ("na_closed_pod", 78, 48, 5, P), ("na_closed_pod", 122, 48, 5, P), ("ab_tube_worms", 92, 24, 5, P), ("ab_glow_anemones", 109, 28, 4, P), ("ab_tube_worms", 72, 62, 5, P), ("na_pod_cluster", 52, 62, 4, P), ("na_closed_pod", 127, 62, 4, P), ("ab_tube_worms", 146, 60, 5, P),
              ("ab_glow_anemones", 44, 136, 4, P), ("na_pod_cluster", 60, 140, 4, P), ("ab_tube_worms", 66, 158, 5, P), ("cs_chain_pile", 52, 128, 4, P), ("ab_glow_anemones", 157, 134, 4, P), ("na_closed_pod", 140, 140, 4, P), ("ab_tube_worms", 134, 158, 5, P),
              ("hv_wall_chain", 38, 92, 14, P), *_round(38, 99, 11.5, 8.6, [("th_chain_link", 5), ("cs_chain_pile", 4), ("ab_slag_heap", 4), ("th_chain_bollard", 5), ("ab_chain_coil", 3), ("cs_chain_pile", 4), ("th_chain_link", 5)], (180,)), ("th_chain_bollard", 26, 120, 6, P), ("th_chain_bollard", 50, 120, 6, P), ("ab_chain_coil", 48, 78, 4, P),
              ("hv_red_fall", 162, 90, 12, P), *_round(162, 97, 11.5, 8.4, [("ab_tube_worms", 5), ("na_closed_pod", 4), ("ab_glow_anemones", 4), ("ab_tube_worms", 5), ("na_pod_cluster", 4), ("ab_glow_anemones", 4)], (180,)), ("ab_tube_worms", 178, 116, 5, P), ("na_closed_pod", 146, 104, 4, P), ("ab_glow_anemones", 178, 92, 4, P), ("na_pod_cluster", 160, 130, 5, P),
              ("ab_glass_sponge", 78, 172, 7, P), ("ab_glass_sponge", 122, 172, 7, P), ("ab_glass_sponge", 90, 163, 6, P), ("ab_glass_sponge", 110, 163, 6, P), ("ab_glow_anemones", 92, 184, 4, P), ("ab_glow_anemones", 109, 184, 4, P), ("ab_sea_pen", 84, 182, 6, P), ("ab_sea_pen", 116, 184, 6, P)])

# ------------------------------------------------------------------------------------------------- the Heart
HX, HY = 95, 162
_CHAMBER = [(84, 124), (106, 122), (128, 126), (146, 134), (155, 148), (153, 164), (143, 178), (126, 189), (108, 197), (90, 199), (70, 195), (52, 186), (40, 172), (37, 156), (43, 141), (60, 130)]
_big = lambda k: [(HX + (x - HX) * k, HY + (y - HY) * k) for x, y in _CHAMBER]
P_HEART = dict(
    region=REGION, slug="hval_heart", baked=HV + "heart", seed=2931, size=(192, 206), door=(95, 0), start=(95, 6), desc=DESC[HEART],
    rooms={
        **{f"_under_v{i}": room(_limb(*q), "vein", "wall", []) for i, q in enumerate((((46, 140, 8), (24, 128, 6), (12, 104, 5), (14, 76, 2)), ((146, 140, 8), (168, 126, 6), (180, 102, 5), (178, 72, 2)), ((50, 176, 7), (28, 186, 5), (8, 182, 2)), ((142, 176, 7), (164, 188, 5), (184, 184, 2))))},
        "_under_w": room(poly(*_big(1.10)), "vein", "wall", []),
        "The Pearl Door": room(poly((95, 8), (118, 12), (132, 26), (132, 44), (118, 58), (95, 62), (72, 58), (58, 44), (58, 26), (72, 12)), "pearl", "wall"),
        
        "The Lock": room(poly((66, 74), (124, 74), (132, 82), (132, 104), (124, 112), (66, 112), (58, 104), (58, 82)), "iron", "wall"),
        "_lock2": room(rect(74, 82, 116, 104), "plate", "wall", []),
        "_hot": room(lobes(*[(x, y, 2.4, 1.9) for x in (63, 127) for y in (82, 93, 104)]), "hot", "wall", []),
        "The Heart of Her": room(poly(*_CHAMBER), "heart", "wall"),
        
    },
    links=[([(95, 6), (95, 0)], 9, "pearl"), ([(95, 54), (95, 78)], 11, "pearl"), ([(95, 108), (95, 132)], 13, "iron")],
    floors={"vein": (FG + "mu_crimson_coral", .30), "pearl": (TH + "marble_sand", .86), "moon": (TH + "veined_stone", 1.04), "iron": (TH + "iron_plates", .70), "plate": (TH + "studded_slabs", .80), "heart": (G + "na_pit_membrane", .86), "warm": (FG + "mu_thread_mesh", 1.0), "band": (TH + "iron_plates", 1.02), "gold": (TH + "gold_grass", 1.5), "ring": (TH + "marble_sand", 1.24),
            "hot": (TH + "lava_crust", 1.05), "fold": (FG + "mu_crimson_coral", .92)},
    walls={"wall": (FG + "mu_crimson_coral", .30)}, solid_floors=("vein",),
    floor_shapes={"moon": ("moon", _oval(95, 35, 25, 19)), "moons": ("ring", _many(_rings(95, 35, 22, 16.6, 6, 3, .8), _oval(95, 35, 3, 2.4))), 
                  "folds": ("fold", _many(*[_sinew(HX + 60 * math.cos(a), HY + 41 * math.sin(a), HX + 29 * math.cos(a + .2), HY + 21 * math.sin(a + .2), 2.0, 2.4, .8) for a in (.15, .6, 1.05, 1.5, 1.95, 2.4, 2.85, 3.35, 3.9, 5.5, 6.0)])),
                  "warm": ("warm", _oval(HX, HY, 26, 19)), "warm2": ("gold", _oval(HX, HY, 26, 19, .7)),
                  "outer": ("band", _many(_oval(HX, HY, 41, 30, 1.6), *[_line(HX + a * 26, HY + b * 19, HX + a * 41, HY + b * 30, 1.0) for a, b in ((.7071, .7071), (-.7071, .7071), (.7071, -.7071), (-.7071, -.7071))]))},
    glows=[("pearl", (170, 210, 255), 5.0, .08), ("heart", (255, 90, 70), 5.0, .14), ("hot", (255, 130, 50), 3.0, .50)],
    bosses=[(95, 36, "Perlind, the Pearl Warden"), (95, 95, "Vargrind, the Iron Warden"), (HX, HY + 2, "The Heart of Himmelhval")], final="The Heart of Himmelhval", chests=[(64, 100), (56, 170)],
    packs=[(60, [(95, 14, "Pearl Sentinel"), (91, 17, "Mother-of-Pearl Ray"), (99, 17, "Mother-of-Pearl Ray"), (95, 19, "Pearl Sentinel")]),
           (60, [(70, 34, "Pearl Sentinel"), (66, 31, "Mother-of-Pearl Ray"), (66, 38, "Pearl Sentinel")]),
           (60, [(95, 68, "Pearl Sentinel"), (91, 65, "Iron Crawler"), (99, 65, "Iron Crawler"), (95, 72, "Mother-of-Pearl Ray")]),
           (60, [(95, 117, "Drum-Sworn"), (91, 114, "Drum-Smith"), (99, 114, "Iron Crawler"), (95, 121, "Iron Crawler")]),
           (60, [(62, 142, "Drum-Sworn"), (58, 138, "Drum-Smith"), (66, 138, "Drum-Smith"), (58, 146, "Drum-Sworn")]),
           (60, [(130, 142, "Drum-Sworn"), (126, 138, "Iron Crawler"), (134, 138, "Iron Crawler"), (134, 146, "Drum-Smith")])],
    edge=[], bits=[],
    dressing=[("hv_pearl_gate", 95, 31, 12, P), *_round(95, 37, 12.5, 8.4, [("pt_clam", 5), ("ab_glass_sponge", 6), ("sea_glow_clam", 4), ("ab_sea_pen", 5), ("ab_sea_pen", 5), ("sea_glow_clam", 4), ("ab_glass_sponge", 6), ("pt_clam", 5)], (180,)), ("pt_clam", 70, 26, 6, P), ("pt_clam", 120, 26, 6, P), ("sea_glow_clam", 66, 48, 5, P), ("sea_glow_clam", 124, 48, 5, P), ("ab_glass_sponge", 78, 14, 6, P), ("ab_glass_sponge", 112, 14, 6, P), ("ab_sea_pen", 80, 58, 6, P), ("ab_sea_pen", 110, 58, 6, P),
              ("hv_iron_gate", 95, 90, 11, P), *_round(95, 96, 12.5, 8.2, [("ab_furnace", 7), ("ab_rivet_bin", 4), ("ab_slag_heap", 4), ("th_chain_bollard", 5), ("th_chain_bollard", 5), ("ab_slag_heap", 4), ("ab_rivet_bin", 4), ("ab_furnace", 7)], (180,)), ("ab_rivet_bin", 64, 110, 4, P), ("ab_rivet_bin", 126, 110, 4, P), ("th_chain_bollard", 74, 78, 5, P), ("th_chain_bollard", 116, 78, 5, P), ("ab_slag_heap", 78, 110, 4, P), ("ab_slag_heap", 113, 110, 4, P),
              ("cs_storm_rod", 66, 128, 9, P), ("cs_storm_rod", 124, 128, 9, P), ("cs_storm_rod", 50, 158, 9, P), ("cs_storm_rod", 143, 158, 9, P), ("cs_storm_rod", 74, 192, 9, P), ("cs_storm_rod", 118, 192, 9, P), ("cs_chain_anchor", 56, 148, 8, P), ("cs_chain_anchor", 138, 148, 8, P), ("cs_chain_anchor", 62, 182, 8, P), ("cs_chain_anchor", 130, 182, 8, P),
              ("hv_great_drum", 95, 155, 11, P), *_round(95, 163, 13.5, 9, [("cs_storm_rod", 9), ("ab_rivet_bin", 4), ("cs_chain_anchor", 6), ("ab_glow_anemones", 4), ("cs_storm_rod", 8), ("cs_storm_rod", 8), ("ab_glow_anemones", 4), ("cs_chain_anchor", 6), ("ab_rivet_bin", 4), ("cs_storm_rod", 9)]), ("ab_tube_worms", 60, 158, 5, P), ("ab_tube_worms", 134, 160, 5, P), ("na_pod_cluster", 70, 178, 4, P), ("na_pod_cluster", 122, 178, 4, P), ("ab_glow_anemones", 76, 132, 4, P), ("ab_glow_anemones", 114, 132, 4, P), ("ab_glow_anemones", 86, 196, 4, P), ("ab_glow_anemones", 106, 197, 4, P)])

PLANS = {SHIP: P_SHIP, FLOOR: P_FLOOR, HALLS: P_HALLS, HEART: P_HEART}
KIT = CaveKit("himmelhval", PLANS)
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
#: the packs as the sims fight them (tools/fit_raids.py)
PACKS = {n: [spots for _lvl, spots in p["packs"]] for n, p in PLANS.items()}
build, generate = KIT.build, KIT.generate


def build_floor(name):
    return KIT.build(name)


def generate_floor(name):
    return KIT.generate(name)
