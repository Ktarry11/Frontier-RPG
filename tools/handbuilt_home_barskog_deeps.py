"""
Hand-built: Barskog's dungeon and its two caves (docs/barskog_brief.md, 27 Dec 2026).

THE NIGHT HALL (196x178), level 60 ....... a gate between two trees, and a long hall with a fire down the middle, and there's a place laid for you
    The Tracks in the Snow   1 The First Hound   2 The Man Who Blows the Horn, on the porch   3 Three Who Came In Together, at the table   4 The Stag They've Never Caught, on the dancing floor   5 The Green Huntsman, in the high seat   Past the Last Lamp (heroic only)
INSIDE THE GRANDMOTHER (124x130), 60 ..... nine hundred rings, and one of them's black
THE WINTER DEN (120x116), 60 ............. everybody who sleeps till spring, in the one bed

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_barskog_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, petals, poly, rect, room
from tools.deep_layouts import relay

HALL, INSIDE, DEN = "The Night Hall", "Inside the Grandmother", "The Winter Den"
FLOORS = (HALL, INSIDE, DEN)
ABOVE = "Barskog"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {HALL: (196, 178), INSIDE: (124, 130), DEN: (120, 116)}
DOOR = {HALL: (28, 177), INSIDE: (62, 129), DEN: (60, 115)}
START = {HALL: (28, 169), INSIDE: (62, 121), DEN: (60, 107)}
OUTSIDE = {HALL: (238, 36), INSIDE: (124, 101), DEN: (24, 136)}
DESC = {
    HALL: "You go through the gate, and you ought to come out on the other side of it. You don't. It's the same wood, and it's the same snow, but there are tracks in it. There are hundreds, and they've all been going round and round. There's a glow ahead, and somebody's laughing. You can smell bread. It's the first time all day that you've been warm.",
    INSIDE: "It smells of the inside of a cupboard. There's a floor of rings, and they go off in front of you like the ripples when you've dropped a stone in a pond. You walk over somebody's wedding. You walk over a dry summer. A long way off, in the middle, there's something turning the pages.",
    DEN: "It's warm, and it's dark, and it's breathing. There's one big slow breath, and there's a lot of little ones that don't quite keep up with it. Something drips off the roof, and it goes down the back of your neck. You put your foot down very carefully. It's on somebody's tail.",
}
TH = "thunvald/th_"
_bare = dict(edge=[], bits=[])
_WOOD = [("ps_snow_pines", 10), ("mg_silver_birch", 11), ("vot_fallen_log", 6)]
_BENCH = [("th_shield_rack", 7), ("th_barrel_and_mug", 7), ("th_tarred_logs", 5)]
_BARK = [("vot_fallen_log", 6)]
_SOFT = [("vot_fallen_log", 6), ("asp_ferns", 3)]


def _box(cx, cy, a, b, turn=0.0, n=12):
    def f(x, y):
        u, v = x - cx, y - cy
        u, v = u * np.cos(turn) + v * np.sin(turn), -u * np.sin(turn) + v * np.cos(turn)
        p = ((np.abs(u) / a) ** n + (np.abs(v) / b) ** n) ** (1 / n)
        return (1 - p) * min(a, b) * .6
    return f


def _line(pts, w):
    """Somebody's tracks."""
    def f(x, y):
        best = np.full(np.shape(x), 1e9)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            t = np.clip(((x - x0) * (x1 - x0) + (y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
            best = np.minimum(best, np.hypot(x - x0 - t * (x1 - x0), y - y0 - t * (y1 - y0)))
        return w + .25 * np.sin(x * 1.7) + .25 * np.sin(y * 1.9) - best
    return f


_RING = [(28 + 13 * np.cos(t), 138 + 8.5 * np.sin(t)) for t in np.linspace(0, 6.28, 20)]
PLANS = {}
PLANS[HALL] = dict(
    seed=6401,
    rooms={"The Tracks in the Snow": room(lobes((28, 160, 18, 10), (28, 138, 20, 14)), "snow", edge=_WOOD), "The Porch": room(rect(16, 88, 46, 110, 4), "plank", edge=_BENCH), "Long Table Feast": room(poly((20, 56), (44, 46), (84, 42), (124, 46), (148, 56), (148, 66), (124, 78), (84, 82), (44, 78), (20, 68)), "plank", edge=_BENCH), "The Dancing Floor": room(lobes((88, 118, 26, 18)), "plank", edge=_BENCH),
           "The High Seat": room(poly((144, 100), (168, 94), (186, 106), (188, 130), (172, 144), (148, 140), (136, 122)), "slab", edge=_BENCH), "The Cloakroom": room(rect(74, 12, 102, 28, 3), "plank", edge=_BENCH), "Past the Last Lamp": room(lobes((172, 30, 17, 13)), "dark", **_bare)},
    links=[([(28, 166), (28, 176)], 11, "snow"), ([(28, 130), (30, 104)], 12, "snow"), ([(30, 92), (32, 66)], 12, "plank"), ([(88, 74), (88, 106)], 13, "plank"), ([(108, 118), (142, 120)], 13, "plank"), ([(88, 50), (88, 24)], 9, "plank"), ([(146, 60), (160, 48), (170, 36)], 9, "dark")],
    pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7),
    floors={"snow": (TH + "packed_snow", .98), "plank": (TH + "tarred_planks", 1.26), "slab": (TH + "studded_slabs", 1.0), "dark": (TH + "basalt", .42), "track": (TH + "packed_snow", .70), "ember": (TH + "ember_ash", 1.25), "stone": (TH + "river_stones", 1.0), "rug": (TH + "red_clay", .92), "holly": (TH + "root_moss", 1.12), "leaf": (TH + "birch_leaves", 1.15), "ice": (TH + "glacier_ice", 1.0), "cloth": (TH + "marble_sand", 1.02)}, walls={"wall": (TH + "log_wall", .74)},
    floor_shapes={"track1": ("track", _line(_RING, 1.1)), "track2": ("track", _line([(28, 176), (24, 164), (31, 154), (27, 146)], 1.0)), "track3": ("track", _line([(34, 170), (38, 158), (33, 148)], .8)), "track4": ("track", _line([(28, 130), (30, 118), (29, 106)], 1.4)),
                  "hearth": ("stone", _box(86, 62, 50, 3.6)), "fire": ("ember", _box(86, 62, 48.6, 2.3)), "clothn": ("cloth", _box(86, 53.4, 44, 1.5)), "cloths": ("cloth", _box(86, 71, 44, 1.5)),
                  **petals("dance", 88, 118, 18, 12, [("leaf", 1.0), ("plank", .86), ("ice", .66), ("plank", .52), ("leaf", .30)], 14, .07), **petals("seat", 162, 120, 17, 14, [("holly", 1.0), ("slab", .78), ("rug", .56), ("holly", .26)], 7, .16), "mat": ("rug", _box(30, 99, 8, 4.6))},
    glows=[("dark", (90, 110, 190), 6.0, .10), ("plank", (255, 170, 84), 5.0, .08)],
    bosses=[(28, 138, "The First Hound"), (30, 99, "The Man Who Blows the Horn"), (88, 74, "Three Who Came In Together"), (88, 118, "The Stag They've Never Caught"), (162, 120, "The Green Huntsman"), (172, 30, "What Puts the Lamps Out")], final="The Green Huntsman",
    dressing=[("ip_lantern_post", 16, 168, 6, "core"), ("ip_lantern_post", 40, 168, 6, "core"), ("th_feast_table", 48, 54, 7, "core"), ("th_feast_table", 70, 51, 7, "core"), ("th_feast_table", 106, 51, 7, "core"), ("th_feast_table", 128, 54, 7, "core"), ("th_fire_pit", 62, 63, 6, "core"), ("th_fire_pit", 110, 63, 6, "core"), ("th_gong", 20, 92, 7, "core"), ("th_war_banner", 148, 104, 8, "core"), ("th_war_banner", 178, 104, 8, "core"), ("th_root_tree", 176, 112, 14, "core"), ("ip_lantern_post", 152, 58, 6, "core")], bits=[], chests=[(78, 18), (98, 18), (182, 134)],
)
_RINGS = [("pale", 1.44), ("wood", 1.36), ("pale", 1.26), ("wood", 1.19), ("pale", 1.08), ("wood", 1.03), ("pale", .93), ("wood", .85), ("pale", .76), ("char", .72), ("gold", .63), ("wood", .54), ("gold", .50), ("wood", .37), ("gold", .33), ("wood", .19), ("gold", .14)]
PLANS[INSIDE] = dict(
    seed=6402,
    rooms={"The Bark": room(rect(48, 104, 76, 124, 5), "bark", edge=_BARK), "The Rings": room(lobes((62, 56, 48, 40)), "wood", edge=_BARK)},
    links=[([(62, 116), (62, 128)], 11, "bark"), ([(62, 110), (62, 88)], 12, "bark")], pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7),
    floors={"bark": ("worldtree/ground/wt_root_bark", 1.0), "wood": ("worldtree/ground/wt_carved_bark", 1.02), "pale": ("worldtree/ground/wt_carved_bark", 1.34), "gold": ("worldtree/ground/wt_carved_bark", 1.62), "char": (TH + "ember_ash", .42)}, walls={"wall": ("worldtree/ground/wt_root_bark", .50)},
    floor_shapes={**contours("ring", [(62, 56, 31, 25)], _RINGS, .035, 12), "split": ("char", _line([(64, 54), (76, 44), (92, 34), (104, 26)], .5))},
    glows=[("wood", (255, 196, 110), 4.0, .07)], bosses=[(62, 54, "The Worm Who's Read Every Ring")], final="The Worm Who's Read Every Ring", fixed_spawns=False, dressing=[("ip_lantern_post", 52, 108, 6, "core")], bits=[], chests=[(24, 56), (100, 60)],
)
PLANS[DEN] = dict(
    seed=6403,
    rooms={"The Broom": room(lobes((60, 100, 14, 9)), "earth", edge=_SOFT), "Where She Lies": room(lobes((60, 66, 24, 17), (46, 72, 13, 10), (74, 72, 13, 10)), "moss", edge=_SOFT), "The Bats": room(lobes((22, 46, 11, 10)), "earth", edge=_SOFT), "The Hedgehogs": room(lobes((44, 24, 12, 11)), "leaf", edge=_SOFT), "The Dormice": room(lobes((76, 24, 12, 11)), "leaf", edge=_SOFT), "The Fox, Who's No Trouble": room(lobes((98, 46, 11, 10)), "earth", edge=_SOFT)},
    links=[([(60, 104), (60, 114)], 11, "earth"), ([(60, 96), (60, 78)], 11, "earth"), ([(26, 50), (42, 62)], 9, "earth"), ([(46, 30), (54, 54)], 9, "earth"), ([(74, 30), (66, 54)], 9, "earth"), ([(94, 50), (78, 62)], 9, "earth")], pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7),
    floors={"earth": (TH + "plowed", 1.02), "moss": (TH + "root_moss", .96), "leaf": (TH + "birch_leaves", 1.0), "ice": (TH + "glacier_ice", .95), "bed": (TH + "stubble", 1.05), "deep": (TH + "pine_needles", 1.0)}, walls={"wall": (TH + "frost_soil", .58)},
    floor_shapes={**contours("bed", [(60, 67, 15, 10)], [("bed", 1.30), ("deep", 1.02), ("leaf", .66), ("bed", .34)], .09, 5), **heaps("drip", [("ice", 60, 98, 4), ("ice", 24, 44, 3.4), ("ice", 97, 48, 3)], 3), **{f"nest{i}": ("bed", _box(x, y, 6.5, 5, n=2)) for i, (x, y) in enumerate(((44, 23), (76, 23), (22, 46), (98, 46)))}},
    glows=[("moss", (255, 190, 120), 4.0, .06)], bosses=[(60, 64, "The She-Bear Who Was Nearly Asleep")], final="The She-Bear Who Was Nearly Asleep", fixed_spawns=False, dressing=[("ip_lantern_post", 50, 102, 5, "core")], bits=[], chests=[(40, 20), (80, 20)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
HO, GU, RI, SI = "Hound of the Hunt", "Guest at the Long Table", "Rider Come In From the Dark", "Singer Who's Lost the Words"
TRASH = {HALL: [(28, 158, (HO, HO, HO)), (42, 142, (HO, HO, RI)), (14, 134, (RI, HO, RI)), (30, 120, (HO, RI, HO, RI)), (22, 94, (GU, RI, GU)), (40, 104, (GU, GU, SI)), (32, 78, (GU, RI, GU, SI)), (42, 56, (GU, GU, GU, SI)), (66, 74, (GU, SI, GU)), (112, 74, (GU, GU, SI, GU)), (136, 60, (GU, SI, RI, GU)), (88, 94, (SI, GU, SI)), (70, 122, (SI, RI, SI, RI)), (106, 108, (SI, SI, GU, RI)), (124, 120, (RI, HO, RI, HO)), (150, 110, (RI, RI, HO, SI)), (150, 132, (GU, RI, SI, HO)), (88, 34, (GU, GU, GU))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {HALL: dict(shade={"layer": "shade_cave_vignette", "strength": .16}, particles={"sprites": ["p_snow_soft", "p_snow_soft"], "count": 14, "size": .36, "fall": 34, "wind": 2, "sway": 10, "spin": 8}), INSIDE: dict(shade={"layer": "shade_cave_vignette", "strength": .12}, weather=[{"layer": "atm_golden_motes", "strength": .16, "floor": .06, "tile": 15, "speed": (0, -1)}]), DEN: dict(shade={"layer": "shade_cave_vignette", "strength": .18})}
_SLUG = {HALL: "hall", INSIDE: "rings", DEN: "den"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="barskog_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("barskog_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
