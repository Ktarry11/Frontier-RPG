"""
Hand-built: Regndal's dungeon and its two caves (docs/regndal_brief.md, 27 Dec 2026).

THE RAIN-WIVES' HALL (204x220), level 60 ... they used to ask for the rain in here. The roof's off, and the trees have come in, and the water's up to the second step
    The Threshold  1 The croc in the doorway   The Font  2 The orchid   The Stalls  3 The frogs   The Rain Stair  4 The serpent, and it's going up
    The Listening Room  5 Ragnfrid, by the hole in the floor   What Was Handed In (heroic only)
WHERE IT TURNS ROUND (132x120), level 60 ... the rain comes down one side of it and goes up the other, and in the middle it can't decide
INSIDE OLD DRIP (128x148), level 60 ........ four hundred rings to the middle, and somebody in there throws things

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_regndal_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, lobes, petals, poly, rect, room
from tools.deep_layouts import relay

HALL, TURNS, TREE = "The Rain-Wives' Hall", "Where It Turns Round", "Inside Old Drip"
FLOORS = (HALL, TURNS, TREE)
ABOVE = "Regndal"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {HALL: (204, 220), TURNS: (132, 120), TREE: (128, 148)}
DOOR = {HALL: (102, 219), TURNS: (66, 119), TREE: (64, 147)}
START = {HALL: (102, 211), TURNS: (66, 111), TREE: (64, 139)}
OUTSIDE = {HALL: (226, 32), TURNS: (152, 16), TREE: (206, 190)}
DESC = {
    HALL: "It was the grandest thing that they'd ever built, and they built it with a hole in the roof, on purpose. The rain-wives would stand in here with their bowls out, and they'd ask, and it'd come. Then somebody asked for too much. It's green now. There's water on the steps, and there's a tree halfway in at the window, and you can hear about four hundred frogs who've all just stopped.",
    TURNS: "It's a hole behind a waterfall. You go in, and the rain's still falling in there, a good thick curtain of it. There's another one across on the far side, and you look at it for a while, and it's going the other way. In the middle there's a place where it isn't doing either. It's all just hanging there. There's a drop by your nose, and you can see yourself in it, upside down.",
    TREE: "You go in between two roots, and you're in a room as big as a church, and it's all the one tree. It smells like the inside of a pencil box. You can hear it drinking. There are rings on the floor, and there are hundreds of them, and somebody's written the names of kings against a few. Something about the size of a shoe goes past your ear.",
}
TH, WT, FE = "thunvald/th_", "worldtree/ground/wt_", "feralas/ground/fe_"
_GREEN = [("stv_fern_clump", 3), ("stv_elephant_ear", 4), ("asp_ferns", 3)]
_ROOTY = [("stv_root_tangle", 5), ("stv_fern_clump", 3), ("stv_mushroom_ring", 3)]
_STONE = [("cs_salvaged_blocks", 5), ("stv_fern_clump", 3), ("stv_log_mossy", 4)]


def _disc(cx, cy, r, hole=0.0, flat=.84):
    def f(x, y):
        d = np.sqrt((x - cx) ** 2 + ((y - cy) / flat) ** 2)
        return np.minimum(r - d, d - hole) if hole else r - d
    return f


def _bars(cx, y0, half, n, gap, wide=.62, bow=0.0):
    """Steps, one behind another."""
    def f(x, y):
        v = y - y0 - bow * ((x - cx) / half) ** 2
        k = np.abs(np.mod(v + gap * .5, gap) - gap * .5)
        return np.minimum(wide - k, np.minimum(half - np.abs(x - cx), np.minimum(v + wide, n * gap - v)))
    return f


def _spiral(cx, cy, r, turns=2.2, wide=.7, flat=.84):
    """The Kharad's own mark: the wave that turns in on itself."""
    def f(x, y):
        u, v = x - cx, (y - cy) / flat
        d, a = np.sqrt(u * u + v * v), np.arctan2(v, u)
        step = r / turns
        k = np.mod(d - step * a / (2 * np.pi), step)
        return np.minimum(wide - np.minimum(k, step - k), np.minimum(r - d, d - .6))
    return f


PLANS = {}
PLANS[HALL] = dict(
    seed=7751,
    rooms={"The Wet Porch": room(rect(84, 194, 120, 214, 3), "slab", edge=_GREEN), "The Threshold": room(poly((74, 156), (130, 156), (136, 168), (130, 182), (74, 182), (68, 168)), "slab", edge=_STONE), "The Font": room(lobes((36, 142, 25, 20)), "moss", edge=_GREEN), "The Stalls": room(poly((146, 124), (184, 124), (194, 140), (184, 162), (150, 164), (140, 144)), "slab", edge=_GREEN),
           "The Rain Stair": room(poly((84, 84), (120, 84), (124, 132), (118, 138), (86, 138), (80, 132)), "stone", edge=_STONE), "The Listening Room": room(lobes((102, 40, 35, 25)), "slab", edge=_STONE), "What Was Handed In": room(poly((152, 52), (184, 48), (194, 64), (188, 88), (160, 90), (148, 74)), "plank", edge=[("vot_crate_stack", 6), ("dh_barrels", 5), ("sc_crates_small", 4)]), "The Bowl Room": room(poly((16, 62), (50, 58), (58, 74), (50, 92), (20, 94), (10, 78)), "stone", edge=_GREEN)},
    links=[([(102, 210), (102, 219)], 12, "slab"), ([(102, 196), (102, 180)], 13, "slab"), ([(76, 166), (56, 152)], 11, "moss"), ([(128, 166), (150, 152)], 11, "slab"), ([(58, 136), (84, 126)], 11, "moss"), ([(146, 138), (118, 122)], 11, "slab"), ([(102, 88), (102, 62)], 13, "slab"), ([(38, 126), (36, 90)], 10, "moss"), ([(50, 74), (74, 52)], 10, "stone"), ([(120, 100), (156, 80)], 10, "plank")],
    pools=[(172, 146, 11, 6, 0), (26, 78, 9, 5, 0), (76, 28, 9, 5, 0), (128, 28, 9, 5, 0)], water=(FE + "reed_water", 1.16, FE + "river_deep", .95),
    floors={"slab": (FE + "marble_moss", .90), "moss": (TH + "root_moss", .96), "stone": (TH + "river_stones", .88), "plank": (TH + "tarred_planks", 1.36), "step": (TH + "block_wall", 1.12), "carve": (FE + "moss_stones", .62), "font": (TH + "block_wall", .92), "wet": (FE + "reed_water", 1.16), "petal": (TH + "clover", 1.20), "bark": (WT + "root_bark", .92), "sky": (TH + "open_sky", 1.12), "rug": (FE + "leaf_litter", 1.0), "fall": (TH + "falling_water", 1.0)}, walls={"wall": (FE + "moss_stones", .56)},
    floor_shapes={"mark": ("carve", _spiral(102, 169, 11, 2.4, .62)), **{f"join{i}": ("carve", _bars(102, 160 + i * 6, 25, 1, 3, .22)) for i in range(4)}, "font1": ("font", _disc(36, 142, 14.5, 12.4)), "font2": ("wet", _disc(36, 142, 12.6)), **petals("orchid", 36, 142, 8.5, 7, [("petal", 1.0), ("moss", .42)], 6, .30),
                  **{f"stall{i}": ("step", _disc(166, 128, 34 - i * 5.2, 33 - i * 5.2)) for i in range(5)}, "stair": ("step", _bars(102, 88, 15, 11, 4.2, .85, 1.6)), "runl": ("fall", lambda x, y: np.minimum(1.5 - np.abs(x - 84.5), np.minimum(y - 84, 134 - y))), "runr": ("fall", lambda x, y: np.minimum(1.5 - np.abs(x - 119.5), np.minimum(y - 84, 134 - y))),
                  "ring1": ("step", _disc(102, 38, 27, 25.6)), "ring2": ("step", _disc(102, 38, 20, 18.8)), "ring3": ("carve", _disc(102, 38, 14.6, 13.8)), "lip": ("step", _disc(102, 36, 9.4, 7.8)), "hole": ("sky", _disc(102, 36, 7.8)), **contours("bowls", [(34, 76, 12, 9)], [("step", 1.0), ("stone", .80), ("step", .5), ("stone", .32)], .03, 5), "rootw": ("bark", lambda x, y: 1.7 - np.abs(y - 118 - 7 * np.sin(x * .09) - (x - 40) * .12) - np.maximum(0, x - 74) * .5)},
    glows=[("slab", (160, 226, 200), 4.0, .06)],
    bosses=[(102, 168, "The Croc Who Lies Across the Door"), (36, 144, "The Orchid in the Font"), (166, 142, "The Frog Who Sings Bass"), (102, 104, "The Serpent on the Rain Stair"), (102, 48, "Ragnfrid, Who's Still Waiting"), (172, 70, "Everything Anybody Threw Away")], final="Ragnfrid, Who's Still Waiting",
    dressing=[("sc_carved_post", x, y, 11, "core") for x, y in ((80, 160), (124, 160), (80, 180), (124, 180), (72, 32), (132, 32), (76, 54), (128, 54))] + [("th_stone_face", 20, 130, 9, "core"), ("th_worn_statue", 158, 162, 9, "core"), ("sc_brazier", 88, 206, 5, "core"), ("sc_brazier", 116, 206, 5, "core"), ("sc_brazier", 92, 62, 5, "core"), ("sc_brazier", 112, 62, 5, "core"), ("th_root_tree", 62, 136, 12, "core"), ("stv_tree_strangler", 184, 128, 12, "core"), ("th_giant_cart", 160, 60, 8, "core"), ("sc_silver_chest", 182, 58, 5, "core"), ("sc_barrel_rack", 186, 76, 5, "core"), ("sc_loom", 158, 84, 5, "core"), ("sc_garden_bowl", 34, 74, 6, "core")], bits=[], chests=[(14, 84), (190, 158), (188, 84)],
)
PLANS[TURNS] = dict(
    seed=7752,
    rooms={"The Way In": room(lobes((66, 100, 16, 11)), "stone", edge=_GREEN), "Coming Down": room(lobes((30, 66, 18, 17), (26, 82, 10, 8)), "stone", edge=_GREEN), "Going Up": room(lobes((102, 66, 18, 17), (106, 82, 10, 8)), "stone", edge=_GREEN), "The Middle of It": room(lobes((66, 36, 29, 22)), "wet", edge=_GREEN)},
    links=[([(66, 106), (66, 119)], 12, "stone"), ([(54, 96), (34, 80)], 10, "stone"), ([(78, 96), (98, 80)], 10, "stone"), ([(36, 54), (48, 42)], 10, "stone"), ([(96, 54), (84, 42)], 10, "stone")],
    pools=[(22, 62, 8, 6, 0), (110, 62, 8, 6, 0)], water=(TH + "falling_water", .92, TH + "river_stones", .8), floors={"stone": (FE + "moss_stones", .92), "wet": (FE + "moss_stones", .74), "pale": (TH + "river_stones", 1.18), "sky": (TH + "open_sky", 1.06), "sea": ("feralas/ground/fe_sea_mid", 1.4)}, walls={"wall": (TH + "scree", .52)},
    floor_shapes={"r1": ("pale", _disc(66, 37, 22, 20.6)), "r2": ("pale", _disc(66, 37, 17, 15.8)), "r3": ("sea", _disc(66, 37, 12.4)), "r4": ("sky", _disc(66, 37, 8.6)), "down": ("pale", _spiral(32, 68, 11, 2.0, .6)), "up": ("pale", lambda x, y: _spiral(32, 68, 11, 2.0, .6)(134 - x, y))},
    glows=[("wet", (170, 230, 240), 6.0, .16)], bosses=[(66, 46, "The Drop That Can't Decide")], final="The Drop That Can't Decide", fixed_spawns=False, dressing=[("stv_lamp_cluster", 78, 106, 4, "core"), ("stv_cargo_net", 54, 106, 4, "core")], bits=[], chests=[(20, 84), (114, 84)],
)
PLANS[TREE] = dict(
    seed=7753,
    rooms={"Between the Roots": room(lobes((64, 128, 17, 11)), "root", edge=_ROOTY), "The Rings": room(lobes((62, 84, 31, 24)), "wood", edge=_ROOTY), "The Sap Room": room(lobes((106, 66, 13, 14)), "sap", edge=_ROOTY), "The Knot": room(lobes((22, 50, 13, 13)), "root", edge=_ROOTY), "Where It Keeps Them": room(lobes((66, 28, 28, 17)), "leaf", edge=_ROOTY)},
    links=[([(64, 136), (64, 147)], 12, "root"), ([(64, 120), (62, 104)], 12, "root"), ([(88, 78), (100, 70)], 10, "sap"), ([(38, 72), (26, 58)], 10, "root"), ([(104, 54), (88, 36)], 10, "leaf"), ([(28, 40), (44, 32)], 10, "leaf")],
    pools=[(108, 64, 6, 5, 0)], water=(WT + "sap_pool", 1.1, WT + "root_mat", .8), floors={"root": (WT + "root_mat", .96), "wood": (WT + "heartwood_floor", .92), "sap": (WT + "sap_seep", .98), "leaf": (WT + "nest_litter", 1.0), "ring": (WT + "root_bark", 1.10), "core": (WT + "sap_seep", 1.16), "nest": (WT + "leaf_mat", 1.05)}, walls={"wall": (WT + "trunk_wall", .72)},
    floor_shapes={**{f"y{i}": ("ring", _disc(60 + i * .35, 85, 27.5 - i * 3.0, 27.0 - i * 3.0 - .35 * (i % 3), .80)) for i in range(8)}, "heart": ("core", _disc(63, 85, 2.6, 0, .8)), "crack": ("ring", lambda x, y: np.minimum(.9 - np.abs(y - 85 - .22 * (x - 62) - .8 * np.sin(x * .7)) - np.abs(x - 63) * .02, 26 - np.abs(x - 62))), **petals("nest", 66, 26, 15, 9.5, [("nest", 1.0), ("leaf", .72), ("nest", .44)], 9, .10)},
    glows=[("sap", (255, 190, 90), 5.0, .16)], bosses=[(66, 32, "The Ape Who Throws It Back")], final="The Ape Who Throws It Back", fixed_spawns=False, dressing=[("fe_giant_mushrooms", 46, 124, 6, "core"), ("fe_giant_mushrooms", 14, 44, 5, "core"), ("sc_crates_small", 48, 22, 4, "core"), ("th_shield_rack", 86, 24, 5, "core"), ("th_barrel_and_mug", 82, 38, 4, "core")], bits=[], chests=[(16, 58), (114, 74)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
FR, DR, RO, SI = "Choir Frog", "Drip That Got In", "Root Through the Wall", "Hall-Sister"
TRASH = {HALL: [(92, 202, (DR, DR, FR)), (112, 198, (FR, FR, DR)), (102, 188, (DR, SI, DR)), (62, 158, (RO, RO, DR)), (22, 134, (RO, DR, RO)), (46, 128, (RO, RO, FR)), (138, 160, (FR, FR, SI)), (152, 134, (FR, FR, FR, FR)), (180, 154, (FR, SI, FR)), (72, 130, (RO, DR, RO)), (132, 130, (FR, DR, SI)), (36, 108, (RO, RO, RO)), (24, 88, (DR, DR, DR, SI)), (46, 66, (SI, SI, DR)),
                (62, 62, (SI, DR, SI)), (92, 128, (DR, DR, SI)), (112, 116, (SI, RO, SI)), (92, 92, (DR, SI, DR)), (136, 90, (RO, FR, RO)), (156, 72, (DR, RO, DR, RO)), (102, 72, (SI, SI, DR, SI)), (76, 44, (SI, DR, DR)), (128, 44, (SI, RO, SI))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {HALL: dict(shade={"layer": "shade_cave_vignette", "strength": .10}, weather=[{"layer": "wx_rain_light", "strength": .22, "floor": .10, "tile": 14, "speed": (-10, 200)}]), TURNS: dict(shade={"layer": "shade_cave_vignette", "strength": .14}, weather=[{"layer": "atm_waterfall_mist", "strength": .20, "floor": .10, "tile": 16, "speed": (0, -3)}]), TREE: dict(shade={"layer": "shade_cave_vignette", "strength": .16}, weather=[{"layer": "atm_golden_motes", "strength": .26, "floor": .12, "tile": 13, "speed": (1, -1)}])}
_SLUG = {HALL: "rainhall", TURNS: "turns", TREE: "olddrip"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="regndal_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("regndal_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
