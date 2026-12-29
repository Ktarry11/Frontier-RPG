"""
Hand-built: Kongsfall's dungeon and its two caves (docs/kongsfall_brief.md, 28 Dec 2026).

THE LONG AUDIENCE, level 60 .......... it's a palace, and the ground floor's the shape of a key
    The Bow  1 Ostiar   The Petition Room  2 every petition   The Strings  3 the regent   The Doors (they're shut)   and up the back stair, the Cloakroom  4 Nimbara   The Sunset  5 Audric   The Skylight (heroic only)
UNDER THE GOLD, level 60 ............. it's soft in here, and something's been digging
THE CAVE WITH NO ROCK IN IT, level 60  there's only the sky, and somewhere to put your feet

THE BUILDING is tools/cave_kit.py, and the shapes of the floors are in tools/deep_layouts.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_kongsfall_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, lobes, rect, room
from tools.deep_layouts import relay

AUD, GOLD, SKY = "The Long Audience", "Under the Gold", "The Cave With No Rock in It"
FLOORS = (AUD, GOLD, SKY)
ABOVE = "Kongsfall"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {AUD: (360, 220), GOLD: (150, 140), SKY: (170, 150)}
DOOR = {AUD: (60, 219), GOLD: (75, 139), SKY: (30, 149)}
START = {AUD: (60, 211), GOLD: (75, 131), SKY: (30, 141)}
OUTSIDE = {AUD: (160, 17), GOLD: (22, 208), SKY: (300, 78)}
DESC = {
    AUD: "It's so quiet that you can hear your own coat. The floor's black, and it's been polished until there are stars in it, and there's a gold carpet that goes off into the dark. There are chairs down both sides, thousands of them, and there's a hat on one. Somebody very tall is standing at a desk, with his back to you, and he's writing. He holds up one finger. You wait. You notice, after a while, that you've taken your own hat off.",
    GOLD: "The gold's only a finger thick, and it's hollow behind. You climb in over the edge of a hole that something's chewed. It's warm, and it's bright without there being a lamp, and the walls have gone soft and run down like honey. There are scratches in it. They're all about as wide as your chest, and they go in threes.",
    SKY: "You put your foot through the doorway, and there isn't anything there, and then there is. It's a flat bit of light, about as big as a cart, and it rings. There's another one, farther out. There aren't any walls. There's no roof on it, and there isn't a floor, and you're fairly sure that you came in at a cave. A small bright thing swims up, and it has a look at you, and it swims off again.",
}
TH = "thunvald/th_"
NIGHT, GOLDS, MARB = "moonglade/ground/mg_night_sky", "sky/ground/sk_gold_sandstone", "sky/ground/ae_marble_bronze"
_HALL = [("ae_gold_pillar", 9), ("ae_candelabra", 5), ("ae_bench", 3)]
_PAPER = [("cs_scroll_crate", 4), ("cs_floating_books", 5), ("ae_bench", 3)]
_COATS = [("ae_candelabra", 5), ("ae_banner", 6)]
_LODE = [("ae_gold_orchard", 5), ("ae_rubble", 3)]
_STARS = [("ae_star_globe", 5)]


def _box(x0, y0, x1, y1):
    return lambda x, y: np.minimum(np.minimum(x - x0, x1 - x), np.minimum(y - y0, y1 - y))


def _ring(cx, cy, r, w, k=.86):
    return lambda x, y: w - np.abs(np.hypot(x - cx, (y - cy) / k) - r)


def _rays(cx, cy, r0, r1, n, w=.7):
    def f(x, y):
        a, r = np.arctan2((y - cy) / .86, x - cx), np.hypot(x - cx, (y - cy) / .86)
        return np.minimum(w - np.abs(np.sin(a * n / 2)) * r * 2 / n, np.minimum(r - r0, r1 - r))
    return f


PLANS = {}
PLANS[AUD] = dict(
    seed=18451,
    rooms={"The Bow": room(lobes((60, 180, 40, 30)), "night", edge=_HALL), "The Petition Room": room(rect(110, 150, 158, 200, 3), "paper", edge=_PAPER), "The Strings": room(rect(180, 150, 224, 196, 3), "night", edge=_HALL), "The Doors": room(lobes((280, 176, 28, 20)), "marble", edge=_HALL),
           "The Cloakroom": room(lobes((60, 80, 27, 22)), "marble", edge=_COATS), "The Sunset": room(lobes((150, 76, 28, 22)), "sunset", edge=[("ae_candelabra", 5)]), "The Skylight": room(lobes((250, 76, 26, 21)), "sky", edge=[])},
    links=[([(60, 200), (60, 219)], 13, "night"), ([(96, 178), (114, 176)], 12, "night"), ([(154, 176), (184, 174)], 12, "night"), ([(220, 174), (256, 176)], 12, "night"), ([(60, 154), (60, 98)], 12, "night"), ([(84, 80), (126, 78)], 12, "marble"), ([(176, 76), (228, 76)], 11, "sky")],
    pools=[], water=(NIGHT, .5, NIGHT, .4),
    floors={"night": (NIGHT, 1.0), "gold": (GOLDS, 1.40), "carpet": (TH + "red_clay", .78), "marble": (MARB, .94), "paper": (TH + "marble_sand", 1.10), "ink": (TH + "basalt", .74), "sunset": (TH + "red_clay", 1.12), "sunb": (TH + "gold_grass", 1.44), "sky": ("frontier_town/interiors/floor_starfield", 1.1), "snow": (TH + "packed_snow", 1.02), "storm": ("underforge/ground/uf_storm_void", 1.0), "rain": (TH + "river_stones", .84), "fog": (TH + "cloud_floor", 1.0), "star": (TH + "marble_sand", 1.5)}, walls={"wall": (TH + "basalt", .50)},
    floor_shapes={"b1": ("gold", _ring(60, 180, 30, 1.3)), "b2": ("gold", _ring(60, 180, 14, .9)), "b3": ("gold", _rays(60, 180, 15, 29, 16, .5)), "pp": ("ink", lambda x, y: np.minimum(.35 - np.abs(((y - 154) % 5) - 2.5), _box(115, 155, 153, 195)(x, y))), "st": ("gold", lambda x, y: np.minimum(.4 - np.abs(((x - 184) % 8) - 4), _box(184, 154, 220, 192)(x, y))),
                  "d1": ("gold", _ring(280, 176, 18, 1.2)), "d2": ("star", _ring(280, 176, 9, .8)), "c1": ("gold", _ring(60, 80, 18, 1.0)), "c2": ("gold", _rays(60, 80, 2, 17, 10, .5)), "s1": ("sunb", _rays(150, 76, 7, 22, 18, .9)), "s2": ("sunb", _ring(150, 76, 4, 3.4)), "k1": ("star", _ring(250, 76, 17, .5)), "k2": ("star", _rays(250, 76, 3, 16, 7, .35))},
    glows=[("night", (120, 130, 255), 4.0, .07), ("marble", (255, 226, 160), 5.0, .08), ("sunset", (255, 170, 90), 6.0, .18), ("sky", (130, 150, 255), 5.0, .14), ("paper", (255, 236, 200), 4.0, .06)],
    bosses=[(60, 172, "Ostiar of the Hundred Keys"), (134, 172, "Every Petition Ever Sent"), (202, 170, "The Regent on Her Strings"), (60, 76, "Nimbara, Keeper of the Coats"), (150, 72, "Prince Audric, Next in Line"), (250, 72, "Astravane, Who Came to the Light")], final="Prince Audric, Next in Line",
    dressing=[("ae_golden_throne", 202, 158, 9, "core"), ("ae_great_ring_gate", 280, 164, 13, "core"), ("ae_winged_guardian", 262, 176, 9, "core"), ("ae_winged_guardian", 298, 176, 9, "core"), ("ae_council_table", 60, 194, 5, "core"), ("ae_archive", 120, 160, 9, "core"), ("ae_archive", 148, 160, 9, "core")], bits=[], chests=[(116, 192), (218, 190), (36, 86)],
)
PLANS[GOLD] = dict(
    seed=18452,
    rooms={"The First Coin": room(lobes((75, 112, 22, 15)), "gold", edge=_LODE), "The Second Coin": room(lobes((32, 70, 20, 16)), "gold", edge=_LODE), "The Third Coin": room(lobes((118, 70, 20, 16)), "gold", edge=_LODE), "The Purse": room(lobes((75, 30, 34, 19)), "honey", edge=_LODE)},
    links=[([(75, 120), (75, 139)], 12, "gold"), ([(60, 104), (42, 82)], 11, "gold"), ([(90, 104), (108, 82)], 11, "gold"), ([(38, 58), (56, 42)], 11, "honey"), ([(112, 58), (94, 42)], 11, "honey")],
    pools=[(75, 22, 9, 4.6, 0)], water=(TH + "gold_grass", 1.5, TH + "gold_grass", 1.8), solid_pools=True, floors={"gold": (GOLDS, 1.0), "honey": ("sky/ground/sk_gold_moss", 1.0), "coin": (GOLDS, 1.42), "claw": (TH + "red_clay", .62)}, walls={"wall": ("sky/ground/sk_gold_cliff", .52)},
    floor_shapes={**{f"o{i}": ("coin", _ring(x, y, r, 1.0, .74)) for i, (x, y, r) in enumerate(((75, 112, 17), (75, 112, 8), (32, 70, 15), (32, 70, 7), (118, 70, 15), (118, 70, 7)))}, **{f"c{i}": ("claw", (lambda a, b: lambda x, y: np.minimum(.32 - np.abs((x - a) - (y - b) * .5), 4 - np.abs(y - b)))(a, b)) for i, (a, b) in enumerate(((60, 34), (62, 34), (64, 34), (90, 36), (92, 36), (94, 36)))}},
    glows=[("gold", (255, 214, 120), 5.0, .10), ("honey", (255, 206, 110), 5.0, .14)], bosses=[(75, 38, "Hollowshell, Who Wears a Crown")], final="Hollowshell, Who Wears a Crown", fixed_spawns=False, dressing=[("ae_gold_orchard", 50, 24, 7, "core"), ("ae_gold_orchard", 100, 24, 7, "core")], bits=[], chests=[(22, 74), (128, 74)],
)
PLANS[SKY] = dict(
    seed=18453, cfg=dict(ao=.10, depth=.5, deep_dark=.2),
    rooms={"The First Star": room(lobes((30, 122, 14, 10)), "light", edge=[]), "The Second Star": room(lobes((62, 84, 11, 9)), "light", edge=[]), "The Third Star": room(lobes((34, 44, 12, 9)), "light", edge=[]), "The Fourth Star": room(lobes((104, 104, 13, 10)), "light", edge=[]), "The Bright One": room(lobes((128, 42, 28, 20)), "light", edge=_STARS)},
    links=[([(30, 130), (30, 149)], 10, "light"), ([(34, 116), (62, 84)], 7, "beam"), ([(62, 84), (34, 44)], 7, "beam"), ([(62, 84), (104, 104)], 7, "beam"), ([(104, 104), (124, 56)], 7, "beam"), ([(34, 44), (104, 38)], 7, "beam")],
    pools=[], water=(NIGHT, .5, NIGHT, .4), floors={"light": (TH + "glacier_ice", 1.16), "beam": (TH + "cloud_floor", 1.10), "star": (TH + "marble_sand", 1.6), "deep": ("frontier_town/interiors/floor_starfield", 1.4)}, walls={"wall": (NIGHT, .86)},
    floor_shapes={"n1": ("deep", _ring(128, 42, 15, 7.0)), "n2": ("star", _rays(128, 42, 0, 21, 8, .8)), **{f"t{i}": ("star", _rays(x, y, 0, 7, 5, .5)) for i, (x, y) in enumerate(((30, 122), (62, 84), (34, 44), (104, 104)))}},
    glows=[("light", (150, 200, 255), 6.0, .24), ("beam", (190, 210, 255), 5.0, .20)], bosses=[(128, 46, "Noctiluca, the Night That Swims")], final="Noctiluca, the Night That Swims", fixed_spawns=False, dressing=[], bits=[], chests=[(28, 40), (108, 110)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
UN, HA, PE, CA, HU = "Under-Usher", "Gilded Halberd", "Loose Petition", "Candle on the Stairs", "Hung-Up Hailstorm"
TRASH = {AUD: [(60, 200, (UN, UN, HA)), (32, 180, (HA, HA, CA)), (88, 180, (HA, UN, CA)), (60, 158, (UN, HA, UN, CA)), (104, 177, (PE, PE, PE)), (122, 190, (PE, PE, UN)), (168, 175, (HA, HA, UN)), (190, 188, (HA, CA, CA)), (238, 175, (HA, UN, HA, CA)), (268, 186, (HA, HA, HA)), (60, 130, (CA, CA, UN)), (60, 110, (HU, UN, HU)), (40, 90, (HU, HU, CA)), (80, 92, (HU, UN, UN)), (106, 79, (HU, HU, HU)), (166, 88, (HA, HU, UN))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {AUD: dict(shade={"layer": "shade_cave_vignette", "strength": .14}, weather=[{"layer": "atm_golden_motes", "strength": .16, "floor": .06, "tile": 15, "speed": (0, -6)}]), GOLD: dict(shade={"layer": "shade_cave_vignette", "strength": .10}, weather=[{"layer": "atm_golden_motes", "strength": .20, "floor": .06, "tile": 13, "speed": (0, -8)}]), SKY: dict(shade={"layer": "shade_cave_vignette", "strength": .06})}
_SLUG = {AUD: "longaudience", GOLD: "underthegold", SKY: "norock"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="kongsfall_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("kongsfall_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
