"""
Hand-built: Isbrodd's dungeon and its two caves (docs/isbrodd_brief.md, 27 Dec 2026).

THE LAST HUT (208x216), level 60 .......... it's bigger on the inside, since most of it's dug into the hill. There's a book in the end room
    The Porch  1 the rope   The Boot Room  2 the stove   The Bunks  3 the last guest   The Back Wall  4 the avalanche   The Room With the Book  5 the Warden
    The Balcony (heroic only): the View
THE ICE CHIMNEY (124x116), level 60 ....... you shout up it, and it's already answered
THE NEST UNDER THE LEDGE (128x108), level 60 .. mind the egg

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_isbrodd_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, poly, rect, room
from tools.deep_layouts import relay

HUT, CHIMNEY, NEST = "The Last Hut", "The Ice Chimney", "The Nest Under the Ledge"
FLOORS = (HUT, CHIMNEY, NEST)
ABOVE = "Isbrodd"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {HUT: (208, 216), CHIMNEY: (124, 116), NEST: (128, 108)}
DOOR = {HUT: (104, 215), CHIMNEY: (62, 115), NEST: (64, 107)}
START = {HUT: (104, 207), CHIMNEY: (62, 107), NEST: (64, 99)}
OUTSIDE = {HUT: (126, 80), CHIMNEY: (56, 110), NEST: (190, 104)}
DESC = {
    HUT: "There's a mat, and there's a row of pegs, and there's a notice. It says, 'WELCOME. WIPE YOUR FEET. THERE IS NOTHING TO SEE FROM HERE. THE BALCONY IS SHUT.' It's a good deal bigger than it looked. It goes back, and back, into the hill. There's a rope tied to the last peg, and it goes away down the passage, and it's moving, as if there were somebody on the end of it who'd thought of something.",
    CHIMNEY: "It's blue. It's blue all the way up, and it's as thin as a street, and there's a scrap of sky at the top that you could cover with your thumb. You say 'Hello?' and it says 'Hello?' and then you think about it. It's quite sure that it said it first.",
    NEST: "It's made out of trees. They're whole ones, and they've been woven. There's a wagon wheel in it, and there's somebody's tent, and a lot of good clean straw. There's an egg. You'd taken it for the wall. It's warm, and there's a small sort of a tapping coming from the inside, and it stops when you do.",
}
TH, FE = "thunvald/th_", "feralas/ground/fe_"
_WOOD = [("sc_barrel_rack", 4), ("th_tarred_logs", 4), ("sc_crates_small", 4)]
_SNOW = [("sn_cairn", 4), ("mg_shore_boulders", 4), ("cs_salvaged_blocks", 3)]
_NEST = [("fe_nurse_log", 4), ("fe_dead_snag", 6), ("th_tarred_logs", 4)]


def _slab(x0, y0, x1, y1):
    return lambda x, y: np.minimum(np.minimum(x - x0, x1 - x), np.minimum(y - y0, y1 - y))


def _many(*fs):
    return lambda x, y: np.max([f(x, y) for f in fs], axis=0)


def _rope(pts, w=.5):
    p = np.array(pts, float)

    def f(x, y):
        best = np.full(np.shape(x), 99.0)
        for (ax, ay), (bx, by) in zip(p[:-1], p[1:]):
            L2 = (bx - ax) ** 2 + (by - ay) ** 2
            t = np.clip(((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / L2, 0, 1)
            sag = np.sin(t * np.pi) * .9
            best = np.minimum(best, np.hypot(x - ax - t * (bx - ax), y - ay - t * (by - ay) - sag))
        return w - best
    return f


def _weave(cx, cy, r0, r1, n, flat=.82):
    """Trees, laid round and round."""
    def f(x, y):
        d, a = np.hypot(x - cx, (y - cy) / flat), np.arctan2((y - cy) / flat, x - cx)
        k = np.abs(np.mod(d + 1.1 * np.sin(a * n), 2.6) - 1.3)
        return np.minimum(.55 - np.abs(k - .8), np.minimum(d - r0, r1 - d))
    return f


PLANS = {}
PLANS[HUT] = dict(
    seed=16351,
    rooms={"The Porch": room(rect(82, 184, 126, 208, 4), "board", edge=_WOOD), "The Boot Room": room(rect(14, 138, 60, 176, 4), "board", edge=_WOOD), "The Bunks": room(rect(146, 138, 194, 176, 4), "board", edge=_WOOD), "The Dining Room": room(rect(74, 104, 134, 150, 4), "board", edge=_WOOD), "The Back Wall": room(lobes((34, 84, 24, 19)), "snow", edge=_SNOW), "The Balcony": room(poly((160, 70), (190, 66), (200, 82), (192, 100), (164, 102), (154, 88)), "ledge", edge=_SNOW), "The Room With the Book": room(rect(66, 24, 142, 66, 4), "board", edge=_WOOD)},
    links=[([(104, 204), (104, 215)], 13, "board"), ([(88, 190), (56, 168)], 11, "board"), ([(120, 190), (150, 168)], 11, "board"), ([(104, 188), (104, 146)], 11, "board"), ([(54, 146), (78, 134)], 11, "board"), ([(150, 146), (130, 134)], 11, "board"), ([(78, 114), (52, 94)], 11, "snow"), ([(130, 114), (164, 94)], 11, "ledge"), ([(104, 108), (104, 60)], 14, "board"), ([(42, 70), (70, 52)], 10, "snow")],
    pools=[(22, 90, 5, 4, 0)], water=(TH + "glacier_ice", .9, TH + "glacier_ice", .7),
    floors={"board": (TH + "tarred_planks", 1.15), "snow": (TH + "packed_snow", .92), "ledge": (TH + "scree", 1.10), "rug": (TH + "red_clay", .86), "rug2": (TH + "gold_grass", .70), "bunk": (TH + "log_wall", 1.3), "straw": (TH + "stubble", 1.0), "rope": (TH + "gold_grass", 1.35), "ash": (TH + "ember_ash", 1.0), "sky": (TH + "open_sky", 1.15), "wallb": (TH + "log_wall", .8), "track": (TH + "packed_snow", 1.2)}, walls={"wall": (TH + "scree", .56)},
    floor_shapes={"rug": ("rug", _slab(90, 40, 118, 60)), "rugi": ("rug2", lambda x, y: np.minimum(_slab(91.4, 41.4, 116.6, 58.6)(x, y), .7 - np.minimum(np.minimum(x - 91.4, 116.6 - x), np.minimum(y - 41.4, 58.6 - y)))), "bunks": ("bunk", _many(*[_slab(150 + 8 * k, 142, 155 + 8 * k, 151) for k in range(5)], *[_slab(150 + 8 * k, 163, 155 + 8 * k, 172) for k in range(5)])), "straws": ("straw", _many(*[_slab(150.8 + 8 * k, 142.8, 154.2 + 8 * k, 150.2) for k in range(5)], *[_slab(150.8 + 8 * k, 163.8, 154.2 + 8 * k, 171.2) for k in range(5)])),
                  "hearth": ("ash", _slab(28, 150, 46, 160)), "mat": ("rug2", _slab(94, 198, 114, 206)), "burst": ("wallb", _slab(52, 74, 54, 96)), "rope": ("rope", _rope([(116, 204), (108, 194), (100, 184), (104, 168), (98, 150), (110, 132), (100, 112), (106, 92), (102, 74), (106, 58)])), **contours("av", [(30, 84, 16, 13)], [("track", 1.0), ("snow", .84), ("track", .60), ("snow", .46)], .16, 6), **heaps("dr", [("snow", 60, 104, 7), ("snow", 72, 60, 6)], 91), "sky": ("sky", _slab(184, 72, 197, 98))},
    glows=[("board", (255, 196, 120), 4.0, .06)],
    bosses=[(104, 192, "The Rope With Something on the Other End"), (37, 164, "The Stove That Won't Be Lit"), (170, 157, "The Guest Who Never Checked Out"), (34, 90, "The Avalanche, Held Up for Now"), (104, 50, "Warden Ulfar, Who Says There's Nothing to See"), (174, 88, "The View")], final="Warden Ulfar, Who Says There's Nothing to See",
    dressing=[("sc_long_table", 90, 126, 5, "core"), ("sc_long_table", 116, 126, 5, "core"), ("sc_long_table", 90, 140, 5, "core"), ("sc_hearth", 37, 148, 8, "core"), ("th_shield_rack", 20, 146, 5, "core"), ("sc_street_lamp", 96, 152, 6, "core"), ("sc_street_lamp", 112, 152, 6, "core"), ("sc_royal_bench", 104, 34, 7, "core"), ("sc_loom", 130, 36, 5, "core"), ("sc_brazier", 78, 34, 6, "core"), ("sc_brazier", 128, 58, 6, "core"), ("sn_rope_coil", 88, 192, 3, "core"), ("sn_rope_coil", 120, 200, 3, "core")], bits=[], chests=[(20, 170), (188, 156), (164, 76)],
)
PLANS[CHIMNEY] = dict(
    seed=16352,
    rooms={"The Foot of It": room(lobes((62, 96, 18, 11)), "ice", edge=_SNOW), "The Left Shelf": room(lobes((28, 64, 15, 14)), "ice", edge=_SNOW), "The Right Shelf": room(lobes((96, 68, 15, 14)), "ice", edge=_SNOW), "Where It Comes Back": room(lobes((62, 32, 27, 20)), "blue", edge=_SNOW)},
    links=[([(62, 102), (62, 115)], 12, "ice"), ([(52, 90), (38, 74)], 11, "ice"), ([(72, 90), (86, 78)], 11, "ice"), ([(34, 52), (44, 42)], 11, "blue"), ([(90, 56), (80, 42)], 11, "blue")],
    pools=[(62, 24, 7, 4, 0)], water=(TH + "glacier_ice", 1.2, TH + "glacier_ice", 1.0), floors={"ice": (TH + "glacier_ice", .82), "blue": (TH + "glacier_ice", 1.0), "ring": (TH + "packed_snow", 1.2), "snow": (TH + "packed_snow", .98)}, walls={"wall": (TH + "glacier_ice", .46)},
    floor_shapes={"rings": ("ring", lambda x, y: np.max([.45 - np.abs(np.hypot(x - 62, (y - 32) / .8) - r) for r in (6, 10.5, 15, 19.5)], axis=0)), **heaps("dr", [("snow", 70, 100, 7), ("snow", 24, 70, 6), ("snow", 102, 72, 6)], 92)},
    glows=[("blue", (120, 210, 255), 4.0, .10)], bosses=[(62, 40, "The Echo That Said It First")], final="The Echo That Said It First", fixed_spawns=False, dressing=[("sn_rope_coil", 54, 100, 3, "core")], bits=[], chests=[(20, 60), (104, 60)],
)
PLANS[NEST] = dict(
    seed=16353,
    rooms={"Under the Ledge": room(lobes((64, 88, 17, 11)), "rock", edge=_SNOW), "The Larder End": room(lobes((26, 58, 15, 14)), "twig", edge=_NEST), "The Fidgety End": room(lobes((102, 58, 15, 14)), "twig", edge=_NEST), "The Middle of the Nest": room(lobes((64, 32, 30, 20)), "twig", edge=_NEST)},
    links=[([(64, 94), (64, 107)], 12, "rock"), ([(54, 82), (36, 68)], 11, "twig"), ([(74, 82), (92, 68)], 11, "twig"), ([(32, 46), (42, 40)], 11, "twig"), ([(96, 46), (86, 40)], 11, "twig")],
    pools=[], water=(TH + "glacier_ice", 1.0, TH + "glacier_ice", .8), floors={"rock": (TH + "scree", .92), "twig": (TH + "stubble", .88), "log": (TH + "tarred_planks", 1.3), "down": (TH + "packed_snow", 1.1), "straw": (TH + "stubble", 1.22), "egg": (TH + "marble_sand", 1.45), "eggs": (TH + "marble_sand", 1.12)}, walls={"wall": (TH + "tarred_planks", .52)},
    floor_shapes={"weave": ("log", _weave(64, 32, 15, 28, 5)), "down": ("down", lambda x, y: 14 - np.hypot(x - 64, (y - 30) / .8)), "w2": ("log", _weave(26, 58, 7, 14, 4)), "w3": ("log", _weave(102, 58, 7, 14, 4)), "egg": ("egg", lambda x, y: 7 - np.hypot(x - 64, (y - 24) / .72)), "eggs": ("eggs", lambda x, y: np.minimum(7 - np.hypot(x - 64, (y - 24) / .72), np.hypot(x - 62, (y - 22.6) / .72) - 5.4))},
    glows=[("twig", (255, 224, 170), 4.0, .08)], bosses=[(64, 40, "The Hen Who Sat on a Hill")], final="The Hen Who Sat on a Hill", fixed_spawns=False, dressing=[("sn_hide_tent", 24, 52, 6, "core")], bits=[], chests=[(18, 64), (110, 64)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
VK, GU, SM, RO = "View-Keeper in Slippers", "Guest Who Signed In Twice", "Smoke From No Fire", "Rope That's Been Let Go"
TRASH = {HUT: [(92, 202, (VK, RO, VK)), (118, 194, (RO, RO, VK)), (72, 180, (VK, VK, RO)), (136, 180, (VK, GU, VK)), (22, 170, (SM, SM, VK)), (52, 168, (VK, SM, VK)), (20, 146, (SM, SM, SM)), (54, 144, (SM, VK, SM)), (152, 158, (GU, GU, VK)), (188, 168, (GU, VK, GU)), (188, 146, (GU, GU, GU)), (104, 166, (RO, VK, RO)), (84, 134, (VK, VK, GU)), (124, 134, (GU, VK, GU, VK)), (104, 114, (VK, GU, VK)), (62, 104, (RO, SM, RO)), (24, 76, (SM, RO, SM)), (46, 78, (RO, SM, RO)), (148, 104, (VK, VK, VK)), (166, 78, (VK, GU, VK)), (104, 84, (VK, RO, VK, VK)), (58, 60, (SM, VK, SM)), (76, 44, (VK, GU, VK)), (132, 46, (VK, GU, VK))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {HUT: dict(shade={"layer": "shade_cave_vignette", "strength": .14}, weather=[{"layer": "atm_golden_motes", "strength": .12, "floor": .05, "tile": 15, "speed": (1, -1)}]), CHIMNEY: dict(shade={"layer": "shade_cave_vignette", "strength": .12}), NEST: dict(shade={"layer": "shade_cave_vignette", "strength": .10})}
_SLUG = {HUT: "lasthut", CHIMNEY: "icechimney", NEST: "ledgenest"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="isbrodd_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("isbrodd_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
