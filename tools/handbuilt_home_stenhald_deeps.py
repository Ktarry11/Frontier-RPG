"""
Hand-built: Stenhald's dungeon and its two caves (docs/stenhald_brief.md, 27 Dec 2026).

THE LONG FEAST (212x180), level 60 ....... it's behind the little door in the corner. They sat down eight hundred and twelve years ago, and he hasn't carved yet, so it isn't over
    The Little Door   The Spit: 1 Thora, Who Turns the Spit   The Dish: 2 The Boar, Third Helping   The Corner Table: 3 Ketil and Kol, Who Haven't Let Go   The Verse: 4 The Skald With One More Verse   The Top of the Table: 5 King Eystein, Who Said He'd Carve   The Next Morning (heroic only)
THE CHIMNEY STAIR (124x140), 60 .......... two landings and then the rafters
UNDER THE BOARDS (140x116), 60 ........... there's a gap between the boards, and it's a road

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_stenhald_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, petals, poly, rect, room
from tools.deep_layouts import relay

FEAST, CHIMNEY, BOARDS = "The Long Feast", "The Chimney Stair", "Under the Boards"
FLOORS = (FEAST, CHIMNEY, BOARDS)
ABOVE = "Stenhald"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {FEAST: (212, 180), CHIMNEY: (124, 140), BOARDS: (140, 116)}
DOOR = {FEAST: (106, 179), CHIMNEY: (62, 139), BOARDS: (70, 115)}
START = {FEAST: (106, 171), CHIMNEY: (62, 131), BOARDS: (70, 107)}
OUTSIDE = {FEAST: (92, 58), CHIMNEY: (241, 34), BOARDS: (206, 118)}
DESC = {
    FEAST: "You open the door, and it's the noise that you notice. There's forks, and there's laughing, and somebody's singing. It smells wonderful. You go in, and it's a room about as long as a street, and it's all table. There are hundreds of them, shoulder to shoulder, with their napkins in. Nobody looks round. They're all looking up at the far end, and they've got their plates held out.",
    CHIMNEY: "It's a stair, and it goes up inside the wall. It's warm, and it's perfectly black, and you're black to the elbow before you've gone ten steps. You can hear the fire, a long way down, breathing. You can hear something up above you, breathing back.",
    BOARDS: "It's dark, and it's dry, and it goes on for as far as there's a hall. There are beams on both sides of you like the hulls of ships. There's light coming down through the cracks, in long thin lines, with dust in it. Somebody walks across the ceiling. It takes them four seconds to put down each foot.",
}
TH = "thunvald/th_"
_TABLE = [("th_barrel_and_mug", 6), ("th_shield_rack", 6), ("th_feast_table", 7)]
_KITCHEN = [("th_barrel_and_mug", 6), ("th_tarred_logs", 5), ("th_fire_pit", 6)]
_SOOT = [("th_tarred_logs", 5), ("th_basalt", 5)]
_LOST = [("th_barrel_and_mug", 5), ("sn_rope_coil", 4)]
_bare = dict(edge=[], bits=[])


def _box(cx, cy, a, b, turn=0.0, n=12):
    def f(x, y):
        u, v = x - cx, y - cy
        u, v = u * np.cos(turn) + v * np.sin(turn), -u * np.sin(turn) + v * np.cos(turn)
        p = ((np.abs(u) / a) ** n + (np.abs(v) / b) ** n) ** (1 / n)
        return (1 - p) * min(a, b) * .6
    return f


def _line(pts, w):
    def f(x, y):
        best = np.full(np.shape(x), 1e9)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            t = np.clip(((x - x0) * (x1 - x0) + (y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
            best = np.minimum(best, np.hypot(x - x0 - t * (x1 - x0), y - y0 - t * (y1 - y0)))
        return w - best
    return f


def _any(fs):
    return lambda x, y: np.maximum.reduce([f(x, y) for f in fs])


def _plate(k, x, y, r):
    """A plate, and what's on it."""
    return contours(f"plate{k}", [(x, y, r, r * .72)], [("china", 1.0), ("rim", .80), ("china", .66)], .01, k)


def _pie(k, x, y, r):
    return contours(f"pie{k}", [(x, y, r, r * .72)], [("crust", 1.0), ("crumb", .82), ("gravy", .46)], .05, 20 + k)


def _blobs(*rows):
    return _any([_box(x, y, a, b, n=2) for x, y, a, b in rows])


PLANS = {}
PLANS[FEAST] = dict(
    seed=7801,
    rooms={"The Little Door": room(rect(92, 154, 120, 176, 4), "flag", edge=_TABLE), "The Long Board": room(rect(82, 72, 130, 150, 5), "cloth", **_bare), "The Spit": room(lobes((38, 134, 26, 18)), "flag", edge=_KITCHEN), "The Dish": room(lobes((176, 132, 25, 18)), "cloth", **_bare), "The Corner Table": room(poly((14, 70), (24, 60), (54, 60), (62, 72), (60, 94), (48, 102), (22, 100), (14, 90)), "board", edge=_TABLE),
           "The Verse": room(lobes((172, 74, 24, 16)), "board", edge=_TABLE), "The Top of the Table": room(poly((74, 26), (86, 12), (126, 12), (138, 26), (138, 50), (126, 60), (86, 60), (74, 50)), "cloth", **_bare), "The Next Morning": room(lobes((30, 30, 18, 14)), "ash", **_bare)},
    links=[([(106, 168), (106, 178)], 12, "flag"), ([(106, 158), (106, 144)], 14, "flag"), ([(86, 134), (58, 134)], 11, "flag"), ([(126, 132), (156, 132)], 11, "cloth"), ([(86, 82), (56, 80)], 11, "board"), ([(126, 78), (152, 76)], 11, "board"), ([(106, 78), (106, 54)], 15, "cloth"), ([(78, 34), (44, 30)], 9, "ash")],
    pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7),
    floors={"flag": (TH + "block_wall", 1.10), "cloth": (TH + "marble_sand", 1.02), "board": (TH + "tarred_planks", 1.34), "ash": (TH + "ember_ash", .80), "hem": (TH + "red_clay", .90), "stitch": (TH + "gold_grass", 1.10), "china": (TH + "studded_slabs", 1.40), "rim": (TH + "glacier_ice", .86), "crust": (TH + "gold_grass", 1.04), "crumb": (TH + "stubble", 1.24), "gravy": (TH + "peat_bog", .96), "coal": (TH + "lava_crust", 1.10), "wine": (TH + "red_clay", .62)}, walls={"wall": (TH + "log_wall", .62)},
    floor_shapes={"hem1": ("hem", _any([_line([(87, 72), (87, 150)], 1.6), _line([(125, 72), (125, 150)], 1.6)])), "stitch1": ("stitch", _any([_line([(90, 72), (90, 150)], .4), _line([(122, 72), (122, 150)], .4)])), "hem2": ("hem", _any([_line([(78, 55), (134, 55)], 1.4), _line([(80, 20), (132, 20)], 1.4)])),
                  **_plate(1, 97, 140, 5.4), **_plate(2, 115, 126, 5.4), **_plate(3, 97, 110, 5.4), **_plate(4, 115, 94, 5.4), **_pie(5, 107, 112, 6.6), **_pie(6, 97, 86, 5), "spill": ("wine", _blobs((117, 142, 4, 2.4), (120, 139, 2.6, 1.8))), "spill2": ("wine", _blobs((92, 124, 3, 2), (94, 127, 2, 1.4))),
                  **contours("fire", [(38, 134, 13, 8)], [("rim", 1.22), ("coal", 1.0)], .06, 7), **contours("dish", [(176, 132, 18, 12)], [("china", 1.12), ("rim", 1.0), ("gravy", .84), ("crumb", .52)], .02, 8), "groove": ("stitch", _any([_line([(26, 81), (50, 81)], .8), _line([(38, 70), (38, 92)], .8)])), **contours("ring", [(172, 74, 15, 10)], [("hem", 1.06), ("board", .92), ("stitch", .50), ("board", .42)], .01, 9),
                  **contours("top", [(106, 36, 19, 13)], [("china", 1.08), ("rim", .96), ("china", .84)], .01, 10), **contours("bones", [(30, 30, 11, 8)], [("china", 1.0), ("ash", .82)], .06, 11)},
    glows=[("flag", (255, 170, 90), 6.0, .06), ("cloth", (255, 210, 150), 5.0, .04), ("ash", (150, 230, 200), 6.0, .10)],
    bosses=[(38, 128, "Thora, Who Turns the Spit"), (176, 130, "The Boar, Third Helping"), (38, 80, "Ketil and Kol, Who Haven't Let Go"), (172, 74, "The Skald With One More Verse"), (106, 34, "King Eystein, Who Said He'd Carve"), (30, 30, "The Boar, the Next Morning")], final="King Eystein, Who Said He'd Carve",
    dressing=[("th_crystal_torch", 95, 160, 6, "core"), ("th_crystal_torch", 117, 160, 6, "core"), ("th_barrel_and_mug", 90, 146, 7, "core"), ("th_barrel_and_mug", 122, 104, 7, "core"), ("th_barrel_and_mug", 90, 98, 7, "core"), ("th_barrel_and_mug", 122, 84, 7, "core"), ("th_war_banner", 26, 122, 9, "core"), ("th_war_banner", 50, 122, 9, "core"), ("th_war_banner", 158, 64, 9, "core"), ("th_war_banner", 186, 64, 9, "core"), ("th_gong", 190, 84, 6, "core"),
              ("kh_throne", 106, 22, 11, "core"), ("th_ancestor", 84, 24, 11, "core"), ("th_ancestor", 128, 24, 11, "core"), ("th_shield_rack", 22, 72, 6, "core"), ("th_shield_rack", 54, 72, 6, "core")], bits=[], chests=[(16, 140), (198, 138), (192, 68)],
)
_BEAM = lambda y: _line([(16, y), (108, y - 4)], 3.2)      # noqa: E731
PLANS[CHIMNEY] = dict(
    seed=7802,
    rooms={"The First Landing": room(lobes((62, 116, 17, 11)), "soot", edge=_SOOT), "The Second Landing": room(lobes((36, 86, 16, 11)), "soot", edge=_SOOT), "The Rafters": room(poly((14, 28), (28, 14), (98, 12), (110, 26), (110, 52), (96, 64), (28, 64), (14, 52)), "smoke", **_bare)},
    links=[([(62, 118), (62, 138)], 11, "brick"), ([(58, 112), (42, 90)], 9, "brick"), ([(38, 82), (52, 56)], 10, "brick")], pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7),
    floors={"soot": (TH + "ember_ash", .74), "brick": (TH + "block_wall", .76), "smoke": (TH + "cloud_floor", .44), "beam": (TH + "log_wall", 1.12), "nest": (TH + "stubble", .80), "glow": (TH + "lava_crust", .86)}, walls={"wall": (TH + "block_wall", .42)},
    floor_shapes={"beams": ("beam", _any([_BEAM(24), _BEAM(39), _BEAM(54)])), "cross": ("beam", _any([_line([(34, 12), (34, 64)], 2.6), _line([(62, 12), (62, 64)], 3.4), _line([(90, 12), (90, 64)], 2.6)])), "nest1": ("nest", _box(24, 38, 5, 3.6, n=2)), "nest2": ("nest", _box(100, 24, 5, 3.6, n=2)), **contours("grate", [(62, 116, 8, 5)], [("brick", 1.2), ("glow", .9)], .02, 4)},
    glows=[("smoke", (255, 170, 90), 6.0, .12), ("soot", (255, 150, 70), 5.0, .08)], bosses=[(62, 38, "What Lives on the Smoke")], final="What Lives on the Smoke", fixed_spawns=False, dressing=[("th_tarred_logs", 72, 112, 5, "core")], bits=[], chests=[(28, 86), (102, 50)],
)
_JOIST = [20, 44, 68, 92, 116]
PLANS[BOARDS] = dict(
    seed=7803,
    rooms={"Under the Hatch": room(rect(56, 92, 84, 112, 3), "dust", edge=_LOST), "The First Joist": room(rect(12, 72, 128, 88, 3), "dust", edge=_LOST), "The Second Joist": room(rect(12, 46, 128, 64, 3), "dust", edge=_LOST), "The Collection": room(lobes((70, 24, 34, 14)), "dust", **_bare)},
    links=[([(70, 100), (70, 114)], 11, "dust"), ([(70, 98), (70, 82)], 12, "dust"), ([(24, 80), (24, 56)], 10, "dust"), ([(114, 80), (114, 56)], 10, "dust"), ([(70, 58), (70, 32)], 12, "dust")], pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7),
    floors={"dust": (TH + "cracked_clay", .74), "crack": (TH + "gold_grass", 1.42), "wood": (TH + "tarred_planks", 1.0), "fluff": (TH + "cloud_floor", .66), "silver": (TH + "iron_plates", 1.36), "gold": (TH + "gold_grass", 1.16)}, walls={"wall": (TH + "log_wall", .50)},
    floor_shapes={"cracks": ("crack", _any([_line([(x, 0), (x + 3, 116)], .42) for x in _JOIST])), "fluff1": ("fluff", _any([_blobs((20, 82, 6, 3), (25, 84, 4, 2)), _blobs((104, 50, 7, 3), (110, 52, 4, 2)), _blobs((52, 60, 5, 2.4))])), **contours("hoard", [(70, 24, 17, 9)], [("fluff", 1.24), ("silver", 1.0), ("gold", .52), ("silver", .30)], .08, 6)},
    glows=[("dust", (255, 226, 170), 5.0, .06)], bosses=[(70, 24, "What Takes the Spoons")], final="What Takes the Spoons", fixed_spawns=False, dressing=[("th_barrel_and_mug", 46, 26, 7, "core"), ("th_barrel_and_mug", 94, 24, 6, "core"), ("th_shield_rack", 58, 98, 5, "core")], bits=[], chests=[(18, 50), (122, 78)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
GU, CB, FH, TC = "Guest Who's Had Enough", "Cup-Bearer", "Feast-Hound", "Candle at the Table"
TRASH = {FEAST: [(100, 146, (GU, CB, GU)), (114, 134, (FH, FH, FH)), (98, 124, (GU, GU, TC)), (114, 108, (CB, GU, CB, GU)), (98, 96, (TC, TC, GU)), (112, 84, (GU, CB, FH, FH)), (72, 134, (FH, CB, FH)), (52, 144, (CB, CB, GU, FH)), (26, 142, (FH, FH, TC)), (142, 132, (GU, FH, GU)), (160, 122, (FH, FH, FH, CB)), (190, 142, (GU, TC, GU, FH)), (72, 82, (GU, GU, CB)), (24, 92, (GU, FH, GU, CB)), (140, 76, (TC, GU, TC)), (160, 84, (CB, GU, TC, GU)), (106, 66, (GU, GU, CB, TC)), (84, 44, (GU, CB, TC, GU)), (128, 44, (CB, GU, GU, TC)), (54, 32, (FH, FH, FH))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {FEAST: dict(shade={"layer": "shade_cave_vignette", "strength": .14}, weather=[{"layer": "atm_golden_motes", "strength": .14, "floor": .05, "tile": 15, "speed": (1, -1)}]), CHIMNEY: dict(shade={"layer": "shade_cave_vignette", "strength": .26}, weather=[{"layer": "shade_cloud_shadows", "strength": .22, "floor": .08, "tile": 30, "speed": (1, -2)}]), BOARDS: dict(shade={"layer": "shade_cave_vignette", "strength": .22}, weather=[{"layer": "atm_golden_motes", "strength": .20, "floor": .08, "tile": 13, "speed": (0, 1)}])}
_SLUG = {FEAST: "feast", CHIMNEY: "chimney", BOARDS: "boards"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="stenhald_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("stenhald_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
