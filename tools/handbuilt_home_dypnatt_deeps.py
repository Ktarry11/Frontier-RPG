"""
Hand-built: Dypnatt's dungeon and its two caves (docs/dypnatt_brief.md, 27 Dec 2026).

UNDER THE DROPPED STITCH (212x216), level 60 .... there's a hole in the big net, and there's another net under that, and nobody tied it
    The First Web  1 the anchor   The Pantry  2 the cow   The Unclaimed  3 the bell   The Soft Room  4 the cloud   The Needle Room  5 the Unpicker
    The Last Thread (heroic only): how far down it goes
THE KING'S SIDE OF THE LOFT (128x112), level 60 .. he fell out of bed, and he's not been able to get back in
INSIDE THE HOLLOW ROOT (128x108), level 60 ....... it's the right way up in here. Somebody'd like to argue about it

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_dypnatt_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, poly, rect, room
from tools.deep_layouts import relay

STITCH, LOFT, ROOT = "Under the Dropped Stitch", "The King's Side of the Loft", "Inside the Hollow Root"
FLOORS = (STITCH, LOFT, ROOT)
ABOVE = "Dypnatt"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {STITCH: (212, 216), LOFT: (128, 112), ROOT: (128, 108)}
DOOR = {STITCH: (106, 215), LOFT: (64, 111), ROOT: (24, 107)}
START = {STITCH: (106, 207), LOFT: (64, 103), ROOT: (24, 99)}
OUTSIDE = {STITCH: (236, 190), LOFT: (150, 28), ROOT: (20, 118)}
DESC = {
    STITCH: "You go down through the hole, on a line. There's another net. It's a good deal finer than theirs. You put your weight on it, and it gives, and it hums, and a long way off something else hums back. It's all been caught here, everything that went by them. There's a wardrobe. There's half of a bridge. They've all been wrapped up in white, very neatly, with the ends tucked in.",
    LOFT: "It's the other half of a burial mound. You're in the bottom of it. There are feet sticking down through the ceiling, in good boots, and there's a row of coffins on chains, and they swing about a bit. There's one that's got a very fine carved lid on it, and a gold pillow, and it's empty. It's been empty for some time. Somebody's drawn a chalk line down the middle of the floor.",
    ROOT: "It's a root, and it's as wide as a chapel, and there's nothing in the middle of it. It's dry, and it smells of pencils. There's a row of small brown somethings hung up along the ceiling, with their arms folded. One of them opens an eye. It looks at your boots, and it looks at your hat, and it says, 'You've got that on the wrong way round.'",
}
TH, FE = "thunvald/th_", "feralas/ground/fe_"
_LOST = [("sc_crates_small", 4), ("sc_barrel_rack", 4), ("dyp_coffin", 4)]
_GRAVE = [("dyp_coffin", 5), ("dyp_coffin", 4), ("ent_side_standing_stones_a", 4)]
_WOOD = [("fe_nurse_log", 4), ("fe_dead_snag", 6), ("asp_ferns", 2)]


def _web(cx, cy, r, n, step, flat=.82, w=.42, ph=.1):
    """A web: the spokes, and the thread that goes round, and it sags between them."""
    def f(x, y):
        dx, dy = x - cx, (y - cy) / flat
        d, a = np.hypot(dx, dy), np.arctan2(dy, dx) + ph
        k = np.mod(a * n / (2 * np.pi), 1.0) - .5
        spoke = w * .9 - np.abs(k) * 2 * np.pi / n * d
        sag = d * (1 + .10 * (1 - (2 * k) ** 2) * -1)
        ring = w - np.abs(np.mod(sag, step) - step / 2)
        return np.minimum(np.maximum(spoke, ring), r - d)
    return f


def _slab(x0, y0, x1, y1):
    return lambda x, y: np.minimum(np.minimum(x - x0, x1 - x), np.minimum(y - y0, y1 - y))


def _many(*fs):
    return lambda x, y: np.max([f(x, y) for f in fs], axis=0)


PLANS = {}
PLANS[STITCH] = dict(
    seed=17351,
    rooms={"The First Web": room(lobes((106, 190, 26, 16)), "web", edge=_LOST), "The Pantry": room(lobes((34, 156, 24, 19)), "web", edge=_LOST), "The Unclaimed": room(lobes((176, 154, 25, 19)), "web", edge=_LOST), "The Big Wrapped Thing": room(lobes((106, 122, 31, 22)), "web", edge=_LOST), "The Soft Room": room(lobes((34, 86, 24, 19)), "web", edge=_LOST), "The Last Thread": room(lobes((180, 88, 21, 18)), "far", edge=_LOST), "The Needle Room": room(lobes((106, 44, 43, 27)), "web", edge=_LOST)},
    links=[([(106, 200), (106, 215)], 13, "web"), ([(88, 184), (52, 168)], 11, "web"), ([(124, 184), (158, 166)], 11, "web"), ([(106, 178), (106, 138)], 11, "web"), ([(50, 146), (80, 130)], 11, "web"), ([(160, 144), (132, 130)], 11, "web"), ([(80, 112), (52, 96)], 11, "web"), ([(132, 112), (164, 96)], 11, "far"), ([(106, 104), (106, 66)], 14, "web"), ([(40, 72), (68, 56)], 10, "web")],
    pools=[(190, 78, 7, 5, 0), (26, 96, 5, 4, 0), (84, 30, 6, 4, 0), (130, 32, 6, 4, 0)], water=(TH + "open_sky", .7, TH + "open_sky", .6), solid_pools=True,
    floors={"web": (FE + "loam_roots", .56), "far": (TH + "open_sky", .36), "thread": (TH + "marble_sand", 1.35), "thread2": (TH + "marble_sand", .98), "soft": (TH + "packed_snow", 1.0), "silk": (TH + "marble_sand", 1.10), "gold": (TH + "gold_grass", 1.05)}, walls={"wall": (FE + "loam_roots", .30)},
    floor_shapes={"w1": ("thread", _web(106, 190, 25, 14, 3.4)), "w2": ("thread", _web(34, 156, 23, 13, 3.4, ph=.3)), "w3": ("thread", _web(176, 154, 24, 13, 3.4, ph=.5)), "w4": ("thread", _web(106, 122, 30, 16, 3.6, ph=.2)), "w5": ("thread2", _web(34, 86, 23, 12, 3.4, ph=.7)), "w6": ("thread2", _web(180, 88, 20, 11, 3.6, ph=.4)), "w7": ("thread", _web(106, 44, 41, 20, 3.8, ph=.1)), **heaps("so", [("soft", 26, 82, 8), ("soft", 42, 92, 8), ("soft", 34, 74, 7)], 95), "work": ("gold", lambda x, y: np.minimum(6.4 - np.hypot(x - 106, (y - 40) / .82), 9))},
    glows=[("web", (200, 214, 255), 4.0, .07), ("far", (120, 160, 255), 4.0, .10)],
    bosses=[(106, 186, "The Anchor That Let Go"), (36, 160, "The Cow Who Rather Liked It"), (174, 160, "The Bell That Hasn't Landed Yet"), (34, 90, "The Cloud They Caught by Mistake"), (106, 48, "The Unpicker"), (178, 96, "How Far Down It Goes")], final="The Unpicker",
    dressing=[("sc_loom", 92, 36, 6, "core"), ("sc_loom", 120, 36, 6, "core"), ("sc_supply_cart", 122, 116, 5, "core"), ("th_giant_cart", 92, 126, 7, "core"), ("th_worn_statue", 112, 110, 8, "core"), ("sc_street_lamp", 98, 172, 6, "core"), ("sc_street_lamp", 114, 88, 6, "core"), ("dh_barrels", 162, 142, 5, "core"), ("sc_box_houses", 188, 146, 7, "core")], bits=[], chests=[(20, 148), (192, 164), (168, 78)],
)
PLANS[LOFT] = dict(
    seed=17352,
    rooms={"The Foot of the Ladder": room(rect(48, 82, 80, 102, 3), "flag", edge=_GRAVE), "Her Side": room(rect(10, 46, 44, 74, 3), "flag", edge=_GRAVE), "The Servants' Row": room(rect(84, 46, 118, 74, 3), "flag", edge=_GRAVE), "His Side": room(poly((38, 18), (90, 18), (98, 34), (88, 50), (40, 50), (30, 34)), "flag", edge=_GRAVE)},
    links=[([(64, 98), (64, 111)], 12, "flag"), ([(54, 86), (36, 70)], 11, "flag"), ([(74, 86), (92, 70)], 11, "flag"), ([(28, 50), (40, 40)], 11, "flag"), ([(100, 50), (88, 40)], 11, "flag")],
    pools=[(64, 24, 8, 4, 0)], water=(TH + "open_sky", .8, TH + "open_sky", .7), solid_pools=True, floors={"flag": (TH + "block_wall", .72), "rug": (TH + "red_clay", .80), "chalk": (TH + "marble_sand", 1.6), "gold": (TH + "gold_grass", 1.0), "earth": (FE + "loam_roots", .8)}, walls={"wall": (FE + "loam_roots", .48)},
    floor_shapes={"rug": ("rug", _slab(52, 32, 76, 46)), "rugi": ("gold", lambda x, y: np.minimum(_slab(53, 33, 75, 45)(x, y), .6 - np.minimum(np.minimum(x - 53, 75 - x), np.minimum(y - 33, 45 - y)))), "chalk": ("chalk", _slab(26.6, 47, 27.4, 73)), **heaps("e", [("earth", 100, 66, 6), ("earth", 54, 96, 5)], 96)},
    glows=[("flag", (255, 220, 150), 4.0, .06)], bosses=[(64, 40, "The King Who Fell Out of Bed")], final="The King Who Fell Out of Bed", fixed_spawns=False, dressing=[("sc_royal_bench", 48, 28, 6, "core"), ("sc_brazier", 84, 28, 5, "core")], bits=[], chests=[(16, 68), (112, 68)],
)
PLANS[ROOT] = dict(
    seed=17353,
    rooms={"The Way In, or Out": room(lobes((24, 88, 14, 12)), "wood", edge=_WOOD), "The Left Fork": room(lobes((34, 48, 18, 16)), "wood", edge=_WOOD), "The Right Fork": room(lobes((92, 82, 18, 13)), "wood", edge=_WOOD), "The Top, or the Bottom": room(lobes((90, 32, 26, 19)), "wood", edge=_WOOD)},
    links=[([(24, 94), (24, 107)], 12, "wood"), ([(26, 78), (30, 62)], 11, "wood"), ([(36, 88), (76, 84)], 11, "wood"), ([(50, 42), (68, 36)], 11, "wood"), ([(92, 70), (90, 50)], 11, "wood")],
    pools=[], water=(TH + "open_sky", .8, TH + "open_sky", .7), floors={"wood": (TH + "root_moss", .74), "grain": (TH + "log_wall", 1.0), "pale": (TH + "tarred_planks", 1.5)}, walls={"wall": (TH + "log_wall", .60)},
    floor_shapes={**contours("rings", [(90, 32, 22, 15)], [("grain", 1.0), ("wood", .86), ("grain", .70), ("wood", .56), ("pale", .40), ("grain", .28)], .06, 5), **contours("rings2", [(34, 48, 14, 12)], [("grain", 1.0), ("wood", .80), ("grain", .56), ("wood", .36)], .06, 6)},
    glows=[("wood", (150, 220, 210), 4.0, .08)], bosses=[(90, 38, "The Bat Who Says That You're Upside Down")], final="The Bat Who Says That You're Upside Down", fixed_spawns=False, dressing=[("sc_street_lamp", 34, 96, 5, "core")], bits=[], chests=[(42, 40), (102, 88)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
TH_, KI, UN, DR = "Thread With an End to It", "One of the Unpicker's", "Thing That's Been Unclaimed", "Draft From Below"
TRASH = {STITCH: [(94, 200, (KI, TH_, KI)), (120, 198, (TH_, TH_, KI)), (70, 178, (UN, KI, UN)), (140, 176, (KI, UN, KI)), (22, 168, (UN, UN, KI)), (50, 164, (KI, UN, KI)), (24, 144, (UN, UN, UN)), (160, 164, (UN, KI, UN, UN)), (192, 158, (UN, UN, KI)), (180, 140, (KI, TH_, KI)), (106, 160, (KI, KI, TH_)), (84, 128, (KI, UN, KI)), (128, 130, (KI, KI, TH_, UN)), (106, 108, (TH_, KI, TH_)), (66, 104, (DR, TH_, DR)), (22, 78, (DR, DR, TH_)), (48, 78, (DR, TH_, DR)), (150, 104, (DR, DR, KI)), (168, 82, (DR, DR, DR, DR)), (106, 84, (KI, KI, TH_, KI)), (58, 62, (KI, DR, KI)), (78, 50, (KI, TH_, KI)), (134, 50, (KI, TH_, KI))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {STITCH: dict(shade={"layer": "shade_cave_vignette", "strength": .18}, weather=[{"layer": "atm_golden_motes", "strength": .08, "floor": .03, "tile": 15, "speed": (1, -4)}]), LOFT: dict(shade={"layer": "shade_cave_vignette", "strength": .18}), ROOT: dict(shade={"layer": "shade_cave_vignette", "strength": .16})}
_SLUG = {STITCH: "stitch", LOFT: "kingsloft", ROOT: "hollowroot"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="dypnatt_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("dypnatt_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
