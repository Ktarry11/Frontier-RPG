"""
Hand-built: Holmgang's dungeon and its two caves (docs/holmgang_brief.md, 27 Dec 2026).

THE LOSERS' HALL (208x216), level 60 ...... it's on the floor of the lake, and the floor's glass. If you lose, you leave the islands. Nobody ever said that you'd got to go far
    The Cloakroom  1 Brynja   The Drift  2 every sword that was ever dropped   Long Table Feast  3 Ivar and Ingvar   The Practice Ring  4 the First Duelist
    The Window  5 Hrolf, who's never lost   Where It's Coming In (heroic only)
WHAT WAS SWORN (124x112), level 60 ........ under the Oath Stone, and it's all still in there
THE SHIELD CELLAR (132x104), level 60 ..... they bring the broken ones here, and one of them's got up

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_holmgang_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, poly, rect, room
from tools.deep_layouts import relay

HALL, SWORN, CELLAR = "The Losers' Hall", "What Was Sworn", "The Shield Cellar"
FLOORS = (HALL, SWORN, CELLAR)
ABOVE = "Holmgang"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {HALL: (208, 216), SWORN: (124, 112), CELLAR: (132, 104)}
DOOR = {HALL: (104, 215), SWORN: (62, 111), CELLAR: (24, 103)}
START = {HALL: (104, 207), SWORN: (62, 103), CELLAR: (24, 95)}
OUTSIDE = {HALL: (136, 78), SWORN: (42, 44), CELLAR: (244, 26)}
DESC = {
    HALL: "It's a very long ladder. There's water on every side of you, and it's standing up like a wall, and there's a fish looking out of it. Then you're on the bottom, and you look down. You take hold of the ladder again. It's glass. It's as thick as a house, and there's nothing on the other side of it but sky. Somebody's put a mat down. There's a row of pegs, and a light on, and there's a smell of onions.",
    SWORN: "It's under the stone. Everybody who's ever had a quarrel has put their hand on top of it and said something. It's got to go somewhere. It's dark, and it's dry, and there's a sort of muttering, and if you stand by the wall you can pick one out. \"I'll never speak to him again.\" \"It was *mine*.\" \"If I'm lying, then may I drop down dead.\"",
    CELLAR: "They don't throw a shield away. It's stood in front of somebody. So when they're split they get brought up here to the back of the camp, and they're put on a shelf, and there are thousands. It's very neat. There's a gap on the bottom row, and there are some marks on the floor, going away from it. There are a good many feet.",
}
TH, FE = "thunvald/th_", "feralas/ground/fe_"
_KIT = [("th_shield_rack", 6), ("sc_shield_bench", 4), ("dh_barrels", 4)]
_ROCK = [("cs_salvaged_blocks", 5), ("ent_side_standing_stones_a", 5), ("asp_ferns", 3)]
_WEED = [("ps_reed_clump", 4), ("cs_salvaged_blocks", 4), ("asp_ferns", 3)]


def _disc(cx, cy, r, hole=0.0, flat=.84):
    def f(x, y):
        d = np.sqrt((x - cx) ** 2 + ((y - cy) / flat) ** 2)
        return np.minimum(r - d, d - hole) if hole else r - d
    return f


def _panes(cx, cy, rx, ry, step=9.0, lead=.42, seed=0.0):
    """Lead lines, the way a big window's put together: it's only the lines that this draws."""
    def f(x, y):
        u, v = x - cx, y - cy
        a, b = u + v * .55, u - v * .55
        k = np.minimum(np.abs(np.mod(a + step * .5 + seed, step) - step * .5), np.abs(np.mod(b + step * .5, step) - step * .5))
        return np.minimum(lead - k, 1 - np.sqrt((u / rx) ** 2 + (v / ry) ** 2)) if rx else lead - k
    return f


def _sky(rows):
    """Where it's been wiped clean, and you can see down."""
    def f(x, y):
        out = np.full(np.shape(x), -9.0)
        for i, (cx, cy, rx, ry) in enumerate(rows):
            u, v = (x - cx) / rx, (y - cy) / ry
            a = np.arctan2(v, u)
            out = np.maximum(out, (1 + .10 * np.sin(a * 3 + i) + .06 * np.sin(a * 7 + 2 * i) - np.sqrt(u * u + v * v)) * min(rx, ry))
        return out
    return f


PLANS = {}
PLANS[HALL] = dict(
    seed=8851,
    rooms={"The Foot of the Ladder": room(rect(88, 194, 120, 210, 3), "glass", edge=_KIT), "The Cloakroom": room(poly((78, 156), (130, 156), (136, 168), (128, 182), (80, 182), (72, 168)), "glass", edge=_KIT), "The Kitchen": room(poly((18, 138), (54, 134), (62, 148), (56, 166), (20, 168), (12, 152)), "plank", edge=[("dh_barrels", 5), ("sc_crates_small", 4), ("sc_barrel_rack", 4)]), "The Drift": room(lobes((170, 148, 25, 20)), "glass", edge=_WEED), "Long Table Feast": room(poly((70, 94), (138, 94), (146, 110), (138, 128), (70, 128), (62, 110)), "glass", edge=_KIT),
           "The Practice Ring": room(lobes((36, 80, 25, 21)), "sand", edge=_KIT), "Where It's Coming In": room(poly((158, 64), (190, 60), (198, 76), (190, 98), (162, 100), (152, 82)), "wet", edge=_WEED), "The Window": room(lobes((104, 38, 37, 26)), "glass", edge=_ROCK)},
    links=[([(104, 206), (104, 215)], 12, "glass"), ([(104, 196), (104, 180)], 13, "glass"), ([(80, 164), (56, 154)], 11, "plank"), ([(130, 164), (150, 156)], 11, "glass"), ([(38, 138), (38, 98)], 11, "sand"), ([(164, 132), (136, 114)], 11, "glass"), ([(56, 88), (72, 104)], 11, "sand"), ([(104, 98), (104, 62)], 14, "glass"), ([(136, 104), (160, 88)], 10, "wet"), ([(50, 66), (76, 48)], 10, "sand")],
    pools=[(188, 78, 7, 9, 0)], water=(FE + "sea_shallow", 1.1, FE + "sea_mid", 1.1),
    floors={"glass": (TH + "glacier_ice", .92), "sky": (TH + "open_sky", 1.06), "lead": (TH + "basalt", .70), "plank": (TH + "tarred_planks", 1.55), "sand": (TH + "marble_sand", 1.02), "wet": (TH + "pebble_beach", 1.0), "line": (TH + "tarred_planks", 1.2), "steel": (TH + "iron_plates", 1.5), "water": (FE + "sea_shallow", 1.2)}, walls={"wall": (FE + "sea_mid", .62)},
    floor_shapes={"v1": ("sky", _sky([(104, 170, 17, 8), (170, 148, 17, 13), (92, 112, 14, 9), (120, 110, 14, 9), (104, 202, 9, 5)])), "v2": ("sky", _sky([(104, 38, 27, 18)])), "pane1": ("lead", lambda x, y: np.where((x < 64) | ((x > 146) & (y < 104)) | ((x < 74) & (y > 60) & (y < 104) & (x - 58 < (104 - y))) | ((x < 70) & (y > 134)), -1.0, _panes(104, 170, 0, 0)(x, y))), "ring": ("line", _disc(36, 80, 17, 16)), "ring2": ("line", _disc(36, 80, 9.6, 8.8)),
                  "rim": ("steel", _disc(104, 38, 29.6, 28.2)), "rim2": ("steel", _disc(104, 38, 16.2, 15.2)), "eye": ("sky", _disc(104, 38, 15.2)), **heaps("drift", [("steel", 160, 140, 8), ("steel", 182, 152, 9), ("steel", 166, 160, 7)], 31), "coming": ("water", lambda x, y: np.minimum(2.6 + 1.1 * np.sin(x * .3) - np.abs(y - 82 - 5 * np.sin(x * .12)), np.minimum(x - 146, 194 - x)))},
    glows=[("glass", (190, 230, 255), 5.0, .14)],
    bosses=[(104, 170, "Brynja, Who Was Winning"), (170, 148, "Every Sword That Was Ever Dropped"), (104, 112, "Ivar and Ingvar, Who've Forgotten What It Was"), (36, 82, "The First Duelist"), (104, 44, "Hrolf, Who's Never Lost"), (174, 82, "The Lake, Coming Back In")], final="Hrolf, Who's Never Lost",
    dressing=[("sc_long_table", 88, 118, 6, "core"), ("sc_long_table", 118, 118, 6, "core"), ("sc_hearth", 34, 142, 7, "core"), ("sc_soup_cauldron", 46, 156, 5, "core"), ("sc_loom", 22, 158, 5, "core"), ("sc_street_lamp", 84, 162, 6, "core"), ("sc_street_lamp", 124, 162, 6, "core"), ("sc_brazier", 74, 100, 5, "core"), ("sc_brazier", 134, 100, 5, "core"), ("sc_brazier", 80, 56, 6, "core"), ("sc_brazier", 128, 56, 6, "core"),
              ("sk_giant_sword", 156, 142, 8, "core"), ("sk_giant_sword", 184, 146, 9, "core"), ("sk_giant_sword", 176, 162, 7, "core"), ("sk_giant_sword", 162, 162, 7, "core"), ("th_worn_statue", 72, 34, 10, "core"), ("th_worn_statue", 136, 34, 10, "core")], bits=[], chests=[(18, 146), (192, 94), (18, 92)],
)
PLANS[SWORN] = dict(
    seed=8852,
    rooms={"Under the Stone": room(lobes((62, 92, 17, 11)), "rock", edge=_ROCK), "The Small Promises": room(lobes((28, 58, 15, 14)), "rock", edge=_ROCK), "The Big Ones": room(lobes((96, 58, 15, 14)), "rock", edge=_ROCK), "What Was Meant": room(lobes((62, 28, 28, 17)), "dark", edge=_ROCK)},
    links=[([(62, 98), (62, 111)], 12, "rock"), ([(50, 86), (32, 68)], 10, "rock"), ([(74, 86), (92, 68)], 10, "rock"), ([(32, 48), (46, 36)], 10, "rock"), ([(92, 48), (78, 36)], 10, "rock")],
    pools=[], water=(FE + "sea_mid", 1.0, TH + "river_stones", .8), floors={"rock": (TH + "scree", 1.10), "dark": (TH + "basalt", 1.35), "vein": (TH + "veined_stone", 1.25), "carve": (TH + "block_wall", 1.35)}, walls={"wall": (TH + "basalt", .70)},
    floor_shapes={**{f"line{i}": ("carve", (lambda k: lambda x, y: np.minimum(.42 - np.abs(y - (84 + k * 3.4) - .5 * np.sin(x * .8 + k)), 11 - k - np.abs(x - 62)))(i)) for i in range(5)}, **contours("meant", [(62, 28, 21, 12)], [("vein", 1.0), ("dark", .82), ("vein", .54), ("dark", .36)], .10, 9), **contours("small", [(28, 58, 9, 8)], [("carve", 1.0), ("rock", .74)], .05, 3), **contours("big", [(96, 58, 9, 8)], [("carve", 1.0), ("rock", .74)], .05, 4)},
    glows=[("dark", (150, 200, 255), 4.0, .10)], bosses=[(62, 30, "The Oath That Nobody Kept")], final="The Oath That Nobody Kept", fixed_spawns=False, dressing=[("th_runestone", 44, 90, 6, "core"), ("th_runestone", 80, 90, 6, "core"), ("sc_brazier", 62, 84, 4, "core")], bits=[], chests=[(20, 52), (104, 52)],
)
PLANS[CELLAR] = dict(
    seed=8853,
    rooms={"The Front Shelves": room(rect(8, 66, 46, 96, 4), "plank", edge=_KIT), "The Long Shelves": room(rect(20, 18, 58, 48, 4), "plank", edge=_KIT), "The Mending Bench": room(rect(76, 60, 118, 90, 4), "stone", edge=_KIT), "The Bottom Row": room(poly((78, 14), (118, 12), (124, 28), (116, 44), (80, 44), (72, 30)), "stone", edge=_KIT)},
    links=[([(24, 90), (24, 103)], 12, "plank"), ([(32, 68), (36, 46)], 11, "plank"), ([(44, 80), (80, 76)], 11, "stone"), ([(56, 32), (78, 30)], 11, "stone"), ([(98, 62), (98, 42)], 11, "stone")],
    pools=[], water=(FE + "sea_mid", 1.0, TH + "river_stones", .8), floors={"plank": (TH + "tarred_planks", 1.42), "stone": (TH + "block_wall", .92), "shelf": (TH + "log_wall", 1.15), "steel": (TH + "studded_slabs", 1.1)}, walls={"wall": (TH + "log_wall", .60)},
    floor_shapes={**{f"s{i}": ("shelf", (lambda k: lambda x, y: np.minimum(.8 - np.abs(y - (24 + k * 6)), 15 - np.abs(x - 39)))(i)) for i in range(4)}, **{f"f{i}": ("shelf", (lambda k: lambda x, y: np.minimum(.8 - np.abs(y - (72 + k * 6)), 15 - np.abs(x - 27)))(i)) for i in range(4)}, "big": ("steel", _disc(98, 29, 14)), "bigr": ("shelf", _disc(98, 29, 15.4, 14)), "boss": ("shelf", _disc(98, 29, 4.4))},
    glows=[("stone", (255, 200, 130), 4.0, .08)], bosses=[(98, 30, "The Shield That Got Up and Left")], final="The Shield That Got Up and Left", fixed_spawns=False, dressing=[("sc_loom", 108, 68, 5, "core"), ("sc_hearth", 86, 68, 6, "core"), ("sc_street_lamp", 14, 72, 5, "core"), ("sc_street_lamp", 52, 24, 5, "core")], bits=[], chests=[(114, 84), (24, 24)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
LO, OS, SW, CR = "Loser With a Grudge", "Second Who Stayed", "Sword Without Anybody", "Lakebed Crab"
TRASH = {HALL: [(94, 202, (CR, CR, SW)), (114, 198, (CR, SW, CR)), (104, 186, (LO, CR, LO)), (84, 172, (LO, LO, OS)), (124, 172, (LO, OS, LO)), (66, 158, (LO, CR, LO)), (28, 150, (CR, CR, CR)), (48, 144, (LO, LO, CR)), (146, 158, (SW, SW, SW)), (160, 136, (SW, CR, SW)), (184, 138, (SW, SW, CR, SW)), (152, 124, (SW, LO, SW)), (38, 118, (OS, LO, OS)), (24, 92, (LO, OS, LO)), (52, 72, (OS, OS, LO)),
                (80, 104, (LO, LO, OS, LO)), (128, 104, (LO, OS, LO, OS)), (104, 82, (OS, SW, OS)), (66, 54, (OS, LO, OS)), (150, 94, (CR, CR, SW, CR)), (170, 70, (CR, CR, CR, CR)), (84, 40, (OS, SW, OS)), (126, 40, (OS, SW, OS))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {HALL: dict(shade={"layer": "shade_cave_vignette", "strength": .08}, weather=[{"layer": "atm_golden_motes", "strength": .12, "floor": .06, "tile": 15, "speed": (0, 2)}]), SWORN: dict(shade={"layer": "shade_cave_vignette", "strength": .18}), CELLAR: dict(shade={"layer": "shade_cave_vignette", "strength": .16}, weather=[{"layer": "atm_golden_motes", "strength": .16, "floor": .08, "tile": 14, "speed": (1, 1)}])}
_SLUG = {HALL: "losers", SWORN: "sworn", CELLAR: "shields"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="holmgang_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("holmgang_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
