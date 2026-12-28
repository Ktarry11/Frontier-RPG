"""
Hand-built: Glodmark's dungeon and its two caves (docs/glodmark_brief.md, 27 Dec 2026).

THE LINKWORKS (212x220), level 60 ......... one link takes nine years, and there are three shifts, and it's never been quiet
    The Clocking-On  1 the bellows   The Rolling Floor  2 the hammer   The Long Shift  3 Groa   The Casting Pit  4 the crack   The Gantry  5 the Master
    The Taproot (heroic only): the fire that they took out of the mountain
INSIDE THE CHIMNEY (124x120), level 60 .... somebody's got to sweep it
THE CIDER VAULT (132x108), level 60 ....... six hundred barrels, and you're not to knock

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_glodmark_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, poly, rect, room
from tools.deep_layouts import relay

WORKS, FLUE, VAULT = "The Linkworks", "Inside the Chimney", "The Cider Vault"
FLOORS = (WORKS, FLUE, VAULT)
ABOVE = "Glodmark"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {WORKS: (212, 220), FLUE: (124, 120), VAULT: (132, 108)}
DOOR = {WORKS: (106, 219), FLUE: (62, 119), VAULT: (24, 107)}
START = {WORKS: (106, 211), FLUE: (62, 111), VAULT: (24, 99)}
OUTSIDE = {WORKS: (238, 24), FLUE: (120, 70), VAULT: (20, 238)}
DESC = {
    WORKS: "It's the noise that you get first, and then the heat, and then you see how big it is. There's a link lying in the middle of the floor, and it's red, and there are people walking about on it with brooms. There's a board on the wall. It says how many days it's been since anybody stopped. You count the noughts. There's a hook with a coat on it, and there's a number under it, and there's another coat.",
    FLUE: "It goes up. You can't see the top, there's only a sort of a red blink, a long way over your head, as if it had something in its eye. It's all soft. You put your hand on the wall, and it goes in up to the wrist, and it's warm. Somebody's left a brush in here. It's forty feet long, and it's been chewed.",
    VAULT: "It smells of October. They're in rows, on their sides, and they go back a very long way, and every one of them's got a year on it and somebody's initials. It's cool in here, and it's quiet, except that they tick. They all do it. Every now and then there's one that goes 'ftt.' There's a notice. It says, 'PLEASE DO NOT KNOCK.'",
}
TH, FE = "thunvald/th_", "feralas/ground/fe_"
_WORKS = [("th_shield_rack", 6), ("cv_burn_coal_cart", 4), ("dh_anvil", 3), ("sc_crates_small", 4)]
_COLD = [("sc_barrel_rack", 4), ("th_barrel_and_mug", 5), ("sc_barrel_rack", 5)]
_SOOTY = [("ab_vent_rock", 3), ("ab_slag_heap", 4), ("th_basalt", 5)]


def _oval(cx, cy, a, b, hole=0.0):
    """A link, lying down: hole is how thick its iron is."""
    def f(x, y):
        d = np.sqrt(((x - cx) / a) ** 2 + ((y - cy) / b) ** 2)
        k = (1 - d) * min(a, b)
        return np.minimum(k, hole - k) if hole else k
    return f


def _slab(x0, y0, x1, y1):
    return lambda x, y: np.minimum(np.minimum(x - x0, x1 - x), np.minimum(y - y0, y1 - y))


def _rails(x0, x1, y0, y1, xs, half=.45):
    return lambda x, y: np.minimum(half - np.min([np.abs(x - k) for k in xs], axis=0), np.minimum(np.minimum(x - x0, x1 - x), np.minimum(y - y0, y1 - y)))


def _many(*fs):
    return lambda x, y: np.max([f(x, y) for f in fs], axis=0)


_CRACK = lambda x, y: np.minimum(.7 - np.abs(x - 34 - 1.6 * np.sin(y * 1.1) - (y - 84) * .3), 7 - np.abs(y - 84))      # noqa: E731
PLANS = {}
PLANS[WORKS] = dict(
    seed=14351,
    rooms={"The Clocking-On": room(rect(80, 186, 132, 212, 5), "plate", edge=_WORKS), "The Rolling Floor": room(rect(146, 144, 198, 184, 5), "plate", edge=_WORKS), "The Long Shift": room(rect(12, 140, 62, 184, 5), "plate", edge=_WORKS), "The Middle of the Floor": room(poly((78, 104), (134, 104), (144, 128), (134, 156), (78, 156), (68, 128)), "slab", edge=_WORKS), "The Casting Pit": room(lobes((34, 84, 25, 21)), "slag", edge=_SOOTY), "The Taproot": room(lobes((180, 88, 21, 20)), "slag", edge=_SOOTY), "The Gantry": room(poly((62, 22), (150, 22), (156, 46), (138, 68), (74, 68), (56, 46)), "slab", edge=_WORKS)},
    links=[([(106, 206), (106, 219)], 14, "plate"), ([(90, 192), (56, 172)], 11, "plate"), ([(122, 192), (152, 172)], 11, "plate"), ([(106, 190), (106, 150)], 12, "plate"), ([(56, 150), (76, 138)], 11, "plate"), ([(150, 152), (138, 138)], 11, "plate"), ([(76, 116), (54, 96)], 11, "slag"), ([(136, 116), (162, 98)], 11, "slag"), ([(106, 108), (106, 62)], 14, "slab"), ([(42, 66), (66, 52)], 10, "slag")],
    pools=[(106, 130, 13, 7.6, 0), (20, 92, 5, 4, 0), (188, 76, 6, 5, 0), (172, 100, 5, 4, 0)], water=(TH + "lava_crust", 1.5, TH + "lava_crust", 1.9), solid_pools=True,
    floors={"plate": (TH + "iron_plates", .92), "slab": (TH + "studded_slabs", .92), "slag": (TH + "basalt", 1.02), "link": (TH + "iron_plates", 1.45), "hot": (TH + "lava_crust", 1.35), "rail": (TH + "iron_plates", 1.70), "mat": (TH + "tarred_planks", 1.10), "ash": (TH + "ember_ash", 1.0), "gold": (TH + "studded_slabs", 1.45)}, walls={"wall": (TH + "basalt", .62)},
    floor_shapes={"biglink": ("link", _oval(106, 130, 24, 17, 5.2)), "lanes": ("rail", _rails(148, 196, 147, 181, (156, 164, 172, 180, 188))), "roller": ("link", _many(_slab(150, 158, 194, 160.4), _slab(150, 168, 194, 170.4))), "bench1": ("mat", _many(*[_slab(18, 146 + 9 * k, 56, 149 + 9 * k) for k in range(4)])), "mat": ("mat", _slab(94, 198, 118, 206)), "crack": ("hot", _CRACK), "clink": ("link", _oval(34, 84, 18, 13, 4.6)),
                  "gant": ("gold", _many(_slab(68, 43, 144, 47), _slab(104, 26, 108, 66))), "runl": ("hot", _many(_slab(84, 112, 85.4, 150), _slab(127, 112, 128.4, 150))), **heaps("ash", [("ash", 60, 178, 7), ("ash", 128, 60, 8), ("ash", 74, 60, 7), ("ash", 166, 74, 7), ("ash", 90, 104, 7)], 61), **contours("tap", [(180, 88, 14, 13)], [("hot", 1.0), ("slag", .84), ("hot", .55), ("slag", .42)], .12, 7)},
    glows=[("slag", (255, 120, 40), 4.0, .10), ("plate", (255, 170, 90), 4.0, .04)],
    bosses=[(106, 194, "The Bellows That Never Breathed Out"), (172, 162, "The Hammer, With Nobody on the End of It"), (38, 160, "Groa, on Her Third Shift"), (34, 92, "What's in the Crack"), (106, 52, "Brynjulf, Master of the Works"), (180, 96, "The Fire They Took From the Mountain")], final="Brynjulf, Master of the Works",
    dressing=[("ab_crucible", 88, 192, 6, "core"), ("ab_crucible", 124, 208, 6, "core"), ("ip_smelter", 154, 150, 7, "core"), ("ip_smelter", 190, 150, 7, "core"), ("ip_forge", 20, 144, 6, "core"), ("sc_brazier", 80, 30, 6, "core"), ("sc_brazier", 132, 30, 6, "core"), ("th_war_banner", 94, 28, 8, "core"), ("th_war_banner", 118, 28, 8, "core"), ("sn_pulley_hoist", 70, 40, 9, "core"), ("sn_pulley_hoist", 142, 40, 9, "core"), ("th_chain_link", 48, 74, 5, "core"), ("sc_street_lamp", 92, 152, 6, "core"), ("sc_street_lamp", 120, 152, 6, "core")], bits=[], chests=[(20, 178), (192, 178), (194, 98)],
)
PLANS[FLUE] = dict(
    seed=14352,
    rooms={"The Grate": room(lobes((62, 98, 20, 12)), "soot", edge=_SOOTY), "The Left Bend": room(lobes((26, 64, 15, 14)), "soot", edge=_SOOTY), "The Right Bend": room(lobes((98, 66, 15, 14)), "soot", edge=_SOOTY), "Where You Can See the Top": room(lobes((62, 32, 27, 20)), "clink", edge=_SOOTY)},
    links=[([(62, 104), (62, 119)], 12, "soot"), ([(50, 92), (34, 74)], 11, "soot"), ([(74, 92), (90, 76)], 11, "soot"), ([(32, 52), (44, 40)], 11, "clink"), ([(92, 54), (80, 40)], 11, "clink")],
    pools=[(62, 26, 8, 5, 0), (18, 60, 4, 3, 0)], water=(TH + "lava_crust", 1.4, TH + "lava_crust", 1.8), solid_pools=True, floors={"soot": (TH + "ember_ash", .80), "clink": (TH + "basalt", 1.10), "soft": (TH + "ember_ash", 1.08), "glow": (TH + "lava_crust", 1.05)}, walls={"wall": (TH + "basalt", .50)},
    floor_shapes={**heaps("drift", [("soft", 72, 100, 8), ("soft", 26, 70, 7), ("soft", 100, 72, 7), ("soft", 46, 28, 6), ("soft", 80, 36, 6)], 71), **contours("ring", [(62, 30, 20, 13)], [("glow", 1.0), ("clink", .90), ("glow", .62), ("clink", .54)], .10, 8)},
    glows=[("clink", (255, 120, 40), 4.0, .10)], bosses=[(62, 42, "The Smoke That Won't Go Up")], final="The Smoke That Won't Go Up", fixed_spawns=False, dressing=[("sn_scaffold", 76, 92, 8, "core"), ("sn_scaffold", 106, 58, 7, "core")], bits=[], chests=[(18, 72), (108, 74)],
)
PLANS[VAULT] = dict(
    seed=14353,
    rooms={"This Year's": room(rect(8, 74, 44, 102, 4), "flag", edge=_COLD), "Last Year's": room(rect(10, 30, 46, 60, 4), "flag", edge=_COLD), "The Good Ones": room(rect(56, 52, 92, 84, 4), "flag", edge=_COLD), "The Six-Hundredth Row": room(lobes((102, 34, 21, 18), (92, 26, 10, 9)), "earth", edge=_COLD)},
    links=[([(24, 96), (24, 107)], 12, "flag"), ([(26, 80), (26, 54)], 11, "flag"), ([(38, 86), (62, 74)], 11, "flag"), ([(40, 44), (62, 58)], 11, "flag"), ([(82, 58), (94, 44)], 11, "earth")],
    pools=[(110, 28, 7, 4, 0)], water=(TH + "gold_grass", 1.1, TH + "gold_grass", 1.3), floors={"flag": (TH + "block_wall", .80), "earth": (FE + "loam_roots", .86), "rack": (TH + "tarred_planks", 1.25), "spill": (TH + "gold_grass", .96)}, walls={"wall": (FE + "loam_roots", .50)},
    floor_shapes={"r1": ("rack", _many(*[_slab(12, 78 + 6 * k, 18, 80.4 + 6 * k) for k in range(4)], *[_slab(32, 78 + 6 * k, 40, 80.4 + 6 * k) for k in range(4)])), "r2": ("rack", _many(*[_slab(14, 34 + 6 * k, 21, 36.4 + 6 * k) for k in range(4)], *[_slab(34, 34 + 6 * k, 42, 36.4 + 6 * k) for k in range(2)])), "r3": ("rack", _many(*[_slab(60, 57 + 6 * k, 88, 58.6 + 6 * k) for k in range(4)])), "rays": ("rack", lambda x, y: np.minimum(.6 - np.abs(np.sin(np.arctan2(y - 34, x - 102) * 7)) * np.hypot(x - 102, y - 34) * .14, np.minimum(np.hypot(x - 102, y - 34) - 9, 18 - np.hypot(x - 102, y - 34)))), **heaps("sp", [("spill", 104, 36, 6), ("spill", 74, 70, 5)], 72)},
    glows=[("earth", (255, 210, 120), 4.0, .07)], bosses=[(100, 40, "The Barrel From the Good Year")], final="The Barrel From the Good Year", fixed_spawns=False, dressing=[("sc_street_lamp", 30, 98, 5, "core"), ("sc_long_table", 74, 78, 5, "core")], bits=[], chests=[(84, 80), (14, 56)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
SM, HA, RI, GO = "Third-Shift Smith", "Third-Shift Hauler", "Rivet, Still Hot", "Chain-Walker"
TRASH = {WORKS: [(94, 202, (SM, HA, SM)), (118, 202, (SM, SM, HA)), (72, 182, (RI, RI, SM)), (140, 182, (GO, SM, HA)), (22, 172, (SM, HA, SM, HA)), (52, 172, (SM, RI, SM)), (24, 152, (HA, HA, SM)), (156, 176, (GO, HA, HA)), (188, 174, (RI, RI, RI, RI)), (188, 154, (GO, SM, SM)), (106, 170, (SM, GO, SM)), (82, 144, (HA, SM, HA)), (130, 144, (RI, SM, RI)), (84, 112, (SM, GO, HA)), (128, 112, (RI, RI, RI, SM)), (62, 104, (HA, RI, HA)), (18, 78, (RI, RI, GO)), (50, 82, (SM, HA, HA)), (150, 106, (RI, GO, RI)), (168, 80, (RI, RI, RI, RI)), (106, 86, (GO, SM, SM, GO)), (56, 60, (HA, SM, HA)), (78, 54, (GO, SM, HA)), (134, 54, (GO, HA, SM))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {WORKS: dict(shade={"layer": "shade_cave_vignette", "strength": .14}, weather=[{"layer": "atm_golden_motes", "strength": .24, "floor": .10, "tile": 15, "speed": (2, -8)}]), FLUE: dict(shade={"layer": "shade_cave_vignette", "strength": .18}), VAULT: dict(shade={"layer": "shade_cave_vignette", "strength": .16})}
_SLUG = {WORKS: "linkworks", FLUE: "chimneyflue", VAULT: "cidervault"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="glodmark_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("glodmark_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
