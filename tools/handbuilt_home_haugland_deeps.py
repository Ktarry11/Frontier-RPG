"""
Hand-built: Haugland's dungeon and its two caves (docs/haugland_brief.md, 27 Dec 2026).

THE LONG BARROW (204x172), level 60 ...... a passage, and rooms off it to either side, the way that they were always built, and there's a king at the end of it who's been getting the vote out
    The Passage   1 The Doorkeeper, Who Wants Your Name   The Double Bed: 2 Two Kings in the One Bed   The Counting Room: 3 The Show of Hands   The Grave Goods: 4 The Worm on the Grave Goods   The End of the Passage: 5 King Skuli, Who's Got the Votes   The Back Room (heroic only)
THE HANGING GRAVES (128x128), 60 ......... the oldest, on their ropes, and there's nothing under them
THE CROWNED SETT (124x120), 60 ........... they dug in from the side

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_haugland_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, petals, poly, rect, room
from tools.deep_layouts import relay

BARROW, GRAVES, SETT = "The Long Barrow", "The Hanging Graves", "The Crowned Sett"
FLOORS = (BARROW, GRAVES, SETT)
ABOVE = "Haugland"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {BARROW: (204, 172), GRAVES: (128, 128), SETT: (124, 120)}
DOOR = {BARROW: (102, 171), GRAVES: (64, 127), SETT: (62, 119)}
START = {BARROW: (102, 163), GRAVES: (64, 119), SETT: (62, 111)}
OUTSIDE = {BARROW: (208, 88), GRAVES: (248, 192), SETT: (24, 34)}
DESC = {
    BARROW: "It's dry, and it's cold, and it's a good deal wider than you'd thought. The walls are made of stones that nobody could have lifted. There's a carpet down. It's new. There are lamps all along it, and there's a hand painted over each of them, palm out, with a number under it. Somebody at the other end's giving a speech.",
    GRAVES: "The stairs go round, and they go round, and it gets lighter. That isn't right. You come out on a ledge. It's all ropes. They come down out of the roof in the half-dark, and there's something long on the end of each one, and it's swinging, only a little. Under that there's nothing. It's bright blue, and it's got a cloud in it.",
    SETT: "It smells of fern and of wet dog. The tunnel's been dug by somebody who knew their business. It's as round as a pipe. There's a plate in the wall with half of a face on it, and there's a gold cup being used to keep a door open.",
}
TH = "thunvald/th_"
_STONES = [("th_runestone", 7), ("th_worn_statue", 7), ("th_shield_rack", 6)]
_BEDS = [("ashx_frost_sarcophagus", 7), ("uc_coffin_stack", 6), ("th_shield_rack", 6)]
_GOLD = [("th_barrel_and_mug", 6), ("th_shield_rack", 6), ("th_giant_cart", 7)]
_BOX = [("uc_coffin_stack", 6), ("sn_rope_coil", 4)]
_FERN = [("asp_ferns", 3), ("vot_fallen_log", 6)]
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


def _hand(cx, cy, s):
    """A hand, palm out, painted on the floor."""
    return [_box(cx, cy + 1.6 * s, 2.5 * s, 2.3 * s, n=3), *[_line([(cx + a * s, cy), (cx + b * s, cy - h * s)], .62 * s) for a, b, h in ((-1.7, -2.6, 3.4), (-.6, -.9, 4.6), (.6, .9, 4.6), (1.7, 2.5, 3.6))], _line([(cx + 2.0 * s, cy + 1.8 * s), (cx + 4.0 * s, cy - .1 * s)], .66 * s)]


def _any(fs):
    return lambda x, y: np.maximum.reduce([f(x, y) for f in fs])


PLANS = {}
PLANS[BARROW] = dict(
    seed=6701,
    rooms={"The Passage": room(rect(88, 124, 116, 168, 4), "flag", edge=_STONES), "The Doorkeeper's Lodge": room(lobes((102, 112, 22, 15)), "flag", edge=_STONES), "The Double Bed": room(poly((20, 98), (30, 88), (58, 88), (68, 98), (68, 122), (56, 134), (30, 134), (20, 122)), "slab", edge=_BEDS), "The Counting Room": room(lobes((160, 112, 26, 19)), "slab", edge=_STONES),
           "The Grave Goods": room(lobes((150, 56, 26, 16), (170, 48, 15, 12)), "earth", edge=_GOLD), "The End of the Passage": room(poly((66, 24), (78, 12), (106, 10), (122, 24), (124, 52), (112, 66), (78, 66), (64, 50)), "slab", edge=_STONES), "The Back Room": room(lobes((28, 40, 17, 14)), "dark", **_bare)},
    links=[([(102, 160), (102, 170)], 12, "flag"), ([(102, 128), (102, 116)], 13, "flag"), ([(86, 112), (60, 112)], 11, "flag"), ([(118, 112), (142, 112)], 11, "flag"), ([(160, 98), (156, 66)], 11, "earth"), ([(130, 54), (116, 46)], 11, "flag"), ([(70, 40), (40, 40)], 9, "dark")],
    pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7),
    floors={"flag": ("moonglade/ground/mg_barrow_flags", 1.10), "slab": (TH + "block_wall", 1.10), "earth": (TH + "plowed", .95), "dark": (TH + "basalt", .46), "rug": (TH + "red_clay", .96), "chalk": ("colorless/ground/cc_chalk", .92), "gold": (TH + "gold_grass", 1.34), "kerb": (TH + "studded_slabs", 1.14), "wool": (TH + "marble_sand", .90), "blue": (TH + "glacier_ice", .92)}, walls={"wall": (TH + "block_wall", .56)},
    floor_shapes={"carpet": ("rug", _line([(102, 172), (102, 100)], 2.4)), **{f"hand{i}": ("chalk", _any(_hand(x, y, s))) for i, (x, y, s) in enumerate(((94, 158, .9), (110, 150, .9), (94, 142, .9), (110, 134, .9), (150, 104, 1.1), (170, 104, 1.1), (147, 120, 1.0), (160, 122, 1.2), (173, 120, 1.0), (160, 104, 1.0)))},
                  **contours("lodge", [(102, 112, 14, 9)], [("kerb", 1.12), ("flag", 1.0), ("kerb", .5)], .02, 3), "bed": ("wool", _box(44, 111, 17, 11)), "bedline": ("rug", _line([(44, 99), (44, 123)], .7)), "pillow1": ("chalk", _box(36, 103, 5, 2.6)), "pillow2": ("chalk", _box(52, 103, 5, 2.6)),
                  **heaps("hoard", [("gold", 150, 58, 11), ("gold", 164, 48, 8), ("gold", 138, 52, 6), ("gold", 172, 54, 5), ("gold", 152, 46, 5)], 9), **petals("dais", 94, 38, 17, 15, [("kerb", 1.0), ("slab", .86), ("rug", .66), ("kerb", .34)], 8, .05)},
    glows=[("earth", (255, 206, 96), 5.0, .12), ("dark", (120, 210, 190), 6.0, .10), ("flag", (255, 190, 110), 5.0, .05)],
    bosses=[(102, 112, "The Doorkeeper, Who Wants Your Name"), (44, 112, "Two Kings in the One Bed"), (160, 112, "The Show of Hands"), (154, 54, "The Worm on the Grave Goods"), (94, 38, "King Skuli, Who's Got the Votes"), (28, 40, "The Teller, Who's Still Counting")], final="King Skuli, Who's Got the Votes",
    dressing=[("th_crystal_torch", 90, 164, 6, "core"), ("th_crystal_torch", 114, 164, 6, "core"), ("th_crystal_torch", 90, 146, 6, "core"), ("th_crystal_torch", 114, 146, 6, "core"), ("th_war_banner", 84, 104, 8, "core"), ("th_war_banner", 120, 104, 8, "core"), ("th_ancestor", 74, 26, 11, "core"), ("th_ancestor", 114, 26, 11, "core"), ("th_war_banner", 94, 20, 9, "core"), ("th_gong", 146, 128, 6, "core"), ("th_barrel_and_mug", 136, 62, 6, "core")], bits=[], chests=[(60, 128), (176, 42), (182, 112)],
)
_HUNG = [(40, 40), (58, 34), (76, 38), (90, 48), (34, 58), (92, 66), (52, 52), (74, 56), (48, 72), (80, 74)]
PLANS[GRAVES] = dict(
    seed=6702,
    rooms={"The Foot of the Stairs": room(rect(50, 100, 78, 122, 4), "flag", edge=_BOX), "The Long Drop": room(lobes((64, 54, 44, 34)), "ledge", edge=_BOX)},
    links=[([(64, 114), (64, 126)], 11, "flag"), ([(64, 108), (64, 84)], 12, "flag")], pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7),
    floors={"flag": ("moonglade/ground/mg_barrow_flags", 1.10), "ledge": (TH + "studded_slabs", .92), "sky": (TH + "open_sky", 1.12), "net": ("caelora/ground/cs_rope_net", .86), "box": (TH + "tarred_planks", 1.30), "rope": (TH + "stubble", 1.24)}, walls={"wall": (TH + "scree", .56)},
    floor_shapes={**contours("drop", [(64, 54, 33, 23)], [("sky", 1.10)], .05, 5), "walk1": ("net", _line([(64, 84), (64, 26)], 3.4)), "walk2": ("net", _line([(24, 56), (104, 56)], 3.2)), "mid": ("net", _box(64, 55, 13, 9.5, n=4)),
                  **{f"rope{i}": ("rope", _line([(x, y - 9), (x, y)], .34)) for i, (x, y) in enumerate(_HUNG)}, **{f"box{i}": ("box", _box(x, y, 1.9, 4.0, .12 * ((i % 3) - 1), 6)) for i, (x, y) in enumerate(_HUNG)}},
    glows=[("ledge", (190, 220, 255), 5.0, .10)], bosses=[(64, 54, "What's Been at the Ropes")], final="What's Been at the Ropes", fixed_spawns=False, dressing=[("th_crystal_torch", 54, 104, 6, "core"), ("th_crystal_torch", 74, 104, 6, "core")], bits=[], chests=[(26, 40), (102, 40)],
)
PLANS[SETT] = dict(
    seed=6703,
    rooms={"The Front Door": room(lobes((62, 104, 14, 9)), "earth", edge=_FERN), "The Hall": room(lobes((62, 78, 17, 11)), "earth", edge=_FERN), "The Nursery": room(lobes((26, 82, 13, 10)), "fern", edge=_FERN), "The Larder": room(lobes((98, 82, 13, 10)), "earth", edge=_FERN), "Somebody's Grave": room(rect(36, 18, 88, 50, 3), "flag", edge=_GOLD)},
    links=[([(62, 106), (62, 118)], 11, "earth"), ([(62, 100), (62, 84)], 11, "earth"), ([(50, 80), (34, 82)], 9, "earth"), ([(74, 80), (90, 82)], 9, "earth"), ([(62, 70), (62, 44)], 12, "earth")], pools=[], water=(TH + "foam_sand", 1.0, TH + "pebble_beach", .7),
    floors={"earth": (TH + "plowed", 1.04), "fern": (TH + "clover", .88), "flag": ("moonglade/ground/mg_barrow_flags", 1.08), "gold": (TH + "gold_grass", 1.34), "bed": (TH + "stubble", 1.10), "chalk": ("colorless/ground/cc_chalk", .86)}, walls={"wall": (TH + "plowed", .52)},
    floor_shapes={**contours("bed", [(62, 34, 13, 8)], [("bed", 1.30), ("fern", .98), ("bed", .60)], .09, 5), **heaps("spill", [("earth", 62, 47, 6), ("gold", 42, 24, 4), ("gold", 82, 26, 4.6), ("gold", 80, 42, 3)], 4), "nest": ("bed", _box(26, 82, 8, 6, n=2))},
    glows=[("flag", (255, 206, 96), 4.0, .10)], bosses=[(62, 33, "The Badger With the Crown On")], final="The Badger With the Crown On", fixed_spawns=False, dressing=[("ashx_frost_sarcophagus", 50, 24, 7, "core"), ("th_ancestor", 76, 24, 10, "core")], bits=[], chests=[(22, 78), (102, 78)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
HV, OG, LH, DH = "Hired Vote", "Guard Who Wasn't Relieved", "Loose Hand", "Harper Who Went In With Him"
TRASH = {BARROW: [(102, 154, (HV, HV, HV)), (96, 142, (OG, HV, OG)), (108, 132, (HV, DH, HV, HV)), (84, 116, (OG, OG, LH)), (120, 108, (LH, LH, LH, OG)), (74, 112, (OG, DH, OG)), (30, 100, (DH, OG, DH)), (58, 126, (HV, DH, HV, OG)), (134, 112, (LH, HV, LH)), (174, 98, (LH, LH, HV, LH)), (150, 124, (LH, HV, LH, HV)), (158, 86, (OG, LH, OG, LH)), (170, 58, (HV, OG, HV)), (134, 58, (OG, DH, OG, HV)), (112, 34, (OG, HV, DH, OG)), (76, 52, (HV, HV, DH, OG)), (82, 28, (OG, DH, HV, OG)), (52, 40, (DH, DH, DH))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {BARROW: dict(shade={"layer": "shade_cave_vignette", "strength": .20}, weather=[{"layer": "atm_golden_motes", "strength": .12, "floor": .05, "tile": 15, "speed": (1, -1)}]), GRAVES: dict(shade={"layer": "shade_cave_vignette", "strength": .12}, weather=[{"layer": "shade_cloud_shadows", "strength": .14, "floor": .05, "tile": 36, "speed": (3, 0)}]), SETT: dict(shade={"layer": "shade_cave_vignette", "strength": .18})}
_SLUG = {BARROW: "barrow", GRAVES: "graves", SETT: "sett"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="haugland_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("haugland_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
