"""
Hand-built: Stenmel's dungeon and its two caves (docs/stenmel_brief.md, 27 Dec 2026).

BEHIND THE FACE (212x224), level 60 ....... it's the inside of a king's head, and if you drew a plan of it then it'd look back at you
    The Mouth  1 the hand on the doorstep   The Left Cheek  2 the wheel   The Right Cheek  3 the foreman   The Left Eye  4 the king's own opinion
    The Gallery  5 the First of Her, across the whole of his forehead   The Right Eye (heroic only)  the Chain-Master, as he'd like to be remembered
UNDER THE DUNE (128x112), level 60 ........ the wind's been making something of its own
THE REJECT PILE (136x104), level 60 ....... it's where the bad blocks go, and one of them was never bad

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_stenmel_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, heaps, lobes, petals, poly, room
from tools.deep_layouts import relay

FACE, DUNE, REJECT = "Behind the Face", "Under the Dune", "The Reject Pile"
FLOORS = (FACE, DUNE, REJECT)
ABOVE = "Stenmel"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {FACE: (212, 224), DUNE: (128, 112), REJECT: (136, 104)}
DOOR = {FACE: (106, 223), DUNE: (64, 111), REJECT: (22, 103)}
START = {FACE: (106, 215), DUNE: (64, 103), REJECT: (22, 95)}
OUTSIDE = {FACE: (222, 84), DUNE: (30, 236), REJECT: (246, 134)}
DESC = {
    FACE: "You climb in over his bottom lip. There's a stair cut in his tongue. It's cool, and it's dim, and there's white dust on everything, as thick as a blanket. There are two round lights a long way up, and that's the backs of his eyes. You can hear a wheel going round. There are shelves all the way up both of the walls. They've got faces on them. They've been put there very carefully, each with a bit of cloth under it, and they've all got their eyes shut.",
    DUNE: "It's hollow. The wind's got in underneath, and it's been going round and round in here for a couple of hundred years, and it's carved the whole place as smooth as the inside of a shell. There's a hum. There's something standing in the middle, and it's nearly somebody. You can see that it's got the shoulders right.",
    REJECT: "If there's a crack in it, then it goes in here. If it's got a bit of rust in it, or a bubble, or if it's only a funny shape, then it goes in here. There's a chalk cross on every one of them. You go in between them, and they're as big as houses, and you've got a feeling that they were talking.",
}
TH, FE = "thunvald/th_", "feralas/ground/fe_"
_SHELF = [("th_worn_statue", 7), ("sc_crates_small", 4), ("th_stone_hand", 5)]
_CHIPS = [("cs_salvaged_blocks", 5), ("th_stone_hand", 4), ("cs_salvaged_blocks", 4)]


def _disc(cx, cy, r, hole=0.0, flat=.84):
    def f(x, y):
        d = np.sqrt((x - cx) ** 2 + ((y - cy) / flat) ** 2)
        return np.minimum(r - d, d - hole) if hole else r - d
    return f


def _bars(cx, y0, half, n, gap, wide=.62, bow=0.0):
    def f(x, y):
        v = y - y0 - bow * ((x - cx) / half) ** 2
        k = np.abs(np.mod(v + gap * .5, gap) - gap * .5)
        return np.minimum(wide - k, np.minimum(half - np.abs(x - cx), np.minimum(v + wide, n * gap - v)))
    return f


def _swirl(cx, cy, r, arms=5, wide=1.0, turn=1.6, flat=.84):
    """What the wind does when it's shut in."""
    def f(x, y):
        u, v = x - cx, (y - cy) / flat
        d, a = np.sqrt(u * u + v * v), np.arctan2(v, u)
        k = np.abs(np.sin((a * arms + d * turn * arms / 8) / 2)) * np.maximum(d, 1) * 2 / arms
        return np.where(d < r, wide * (1 - d / r * .4) - k, -1.0)
    return f


PLANS = {}
PLANS[FACE] = dict(
    seed=9951,
    rooms={"The Mouth": room(poly((74, 178), (138, 178), (150, 190), (136, 206), (76, 206), (62, 190)), "tongue", edge=_CHIPS), "The Left Cheek": room(lobes((40, 146, 25, 21)), "chip", edge=_CHIPS), "The Right Cheek": room(lobes((172, 146, 25, 21)), "plaster", edge=_CHIPS), "The Bridge of the Nose": room(poly((96, 104), (116, 104), (126, 150), (120, 160), (92, 160), (86, 150)), "stone", edge=_CHIPS),
           "The Left Eye": room(lobes((52, 90, 27, 16)), "eye", edge=_CHIPS), "The Right Eye": room(lobes((160, 90, 27, 16)), "eye", edge=_CHIPS), "The Gallery": room(lobes((106, 40, 52, 25), (106, 30, 40, 20)), "stone", edge=_SHELF)},
    links=[([(106, 204), (106, 223)], 13, "tongue"), ([(72, 186), (50, 164)], 11, "chip"), ([(140, 186), (162, 164)], 11, "plaster"), ([(106, 180), (106, 156)], 12, "stone"), ([(62, 142), (88, 142)], 11, "chip"), ([(124, 142), (150, 142)], 11, "plaster"), ([(98, 112), (74, 96)], 11, "stone"), ([(114, 112), (138, 96)], 10, "stone"), ([(56, 78), (70, 56)], 11, "stone"), ([(106, 108), (106, 62)], 11, "stone")],
    pools=[], water=(FE + "sea_shallow", 1.1, TH + "marble_sand", .9),
    floors={"tongue": (TH + "marble_sand", .84), "chip": (TH + "scree", 1.22), "plaster": ("tallows/ground/kw_chalk_gravel", 1.16), "stone": (TH + "block_wall", 1.22), "eye": (TH + "marble_sand", 1.12), "step": (TH + "block_wall", 1.46), "iris": (TH + "veined_stone", 1.32), "dark": (TH + "basalt", 1.10), "sky": (TH + "open_sky", 1.12), "wheel": (TH + "studded_slabs", 1.26), "line": (TH + "basalt", 1.45), "cloth": (TH + "marble_sand", 1.2)}, walls={"wall": (TH + "block_wall", .84)},
    floor_shapes={"tstairs": ("step", _bars(106, 182, 24, 5, 4.6, .8, 2.2)), "track": ("wheel", _disc(40, 146, 18, 11.5)), "hub": ("dark", _disc(40, 146, 3.4)), **heaps("bags", [("cloth", 184, 136, 8), ("cloth", 160, 158, 7), ("cloth", 184, 156, 6)], 41), **{f"nose{i}": ("line", _bars(106, 112 + i * 9, 13 + i, 1, 3, .5)) for i in range(5)},
                  **{f"{n}w": ("iris", _disc(cx, 90, 14, 0, .84)) for n, cx in (("l", 52), ("r", 160))}, **{f"{n}i": ("dark", _disc(cx, 90, 9, 7.6)) for n, cx in (("l", 52), ("r", 160))}, **{f"{n}p": ("sky", _disc(cx, 90, 5.4)) for n, cx in (("l", 52), ("r", 160))}, **{f"brow{i}": ("line", _bars(106, 22 + i * 8, 44 - i * 3, 1, 3, .55, -5)) for i in range(4)}, "dais": ("step", _disc(106, 40, 12, 10.6)), "dais2": ("iris", _disc(106, 40, 7))},
    glows=[("eye", (200, 226, 250), 6.0, .14)],
    bosses=[(106, 190, "The Hand on the Doorstep"), (40, 148, "The Wheel That Nobody's Stopped"), (172, 148, "The Foreman, Set in Plaster"), (52, 92, "The King's Own Opinion"), (106, 44, "The First of Her"), (160, 92, "The Chain-Master, As He'd Like to Be Remembered")], final="The First of Her",
    dressing=[("sc_brazier", 78, 184, 6, "core"), ("sc_brazier", 134, 184, 6, "core"), ("sn_scaffold", 156, 138, 9, "core"), ("sc_crates_small", 188, 146, 5, "core"), ("sn_scaffold", 24, 138, 9, "core"), ("th_worn_statue", 70, 34, 11, "core"), ("th_ancestor", 84, 28, 11, "core"), ("th_worn_statue", 128, 28, 11, "core"), ("th_ancestor", 142, 34, 11, "core"), ("th_stone_face", 62, 48, 8, "core"), ("th_stone_face", 150, 48, 8, "core"), ("sc_street_lamp", 92, 56, 6, "core"), ("sc_street_lamp", 120, 56, 6, "core")], bits=[], chests=[(24, 156), (190, 134), (32, 84)],
)
PLANS[DUNE] = dict(
    seed=9952,
    rooms={"The Way Down": room(lobes((64, 94, 16, 11)), "sand", edge=_CHIPS), "The Outside Turn": room(lobes((102, 66, 15, 15)), "sand", edge=_CHIPS), "The Far Turn": room(lobes((26, 62, 15, 15)), "sand", edge=_CHIPS), "The Middle of the Wind": room(lobes((64, 34, 30, 21)), "smooth", edge=_CHIPS)},
    links=[([(64, 100), (64, 111)], 12, "sand"), ([(76, 90), (98, 76)], 11, "sand"), ([(52, 90), (32, 74)], 11, "sand"), ([(98, 54), (84, 42)], 11, "sand"), ([(32, 50), (44, 42)], 11, "sand")],
    pools=[], water=(FE + "sea_shallow", 1.1, TH + "marble_sand", .9), floors={"sand": (TH + "marble_sand", .86), "smooth": (TH + "marble_sand", 1.06), "swirl": (TH + "block_wall", 1.42), "vein": (TH + "veined_stone", 1.2)}, walls={"wall": (TH + "marble_sand", .52)},
    floor_shapes={"wind": ("swirl", _swirl(64, 35, 22, 6, .9)), "eye": ("vein", _disc(64, 35, 4.6)), "w2": ("swirl", _swirl(102, 66, 11, 4, .7)), "w3": ("swirl", _swirl(26, 62, 11, 4, .7))},
    glows=[("smooth", (255, 244, 220), 5.0, .10)], bosses=[(64, 40, "What the Wind Was Making")], final="What the Wind Was Making", fixed_spawns=False, dressing=[("th_stone_hand", 52, 92, 5, "core"), ("th_worn_statue", 78, 90, 7, "core")], bits=[], chests=[(110, 72), (18, 66)],
)
PLANS[REJECT] = dict(
    seed=9953,
    rooms={"The Tipping Floor": room(poly((8, 70), (38, 66), (46, 78), (40, 94), (10, 96)), "scree", edge=_CHIPS), "Between the Blocks": room(poly((46, 34), (76, 30), (86, 44), (80, 62), (50, 62), (40, 48)), "scree", edge=_CHIPS), "The Cracked Ones": room(lobes((110, 74, 17, 15)), "scree", edge=_CHIPS), "The Perfect Block": room(lobes((110, 28, 19, 16)), "clean", edge=_CHIPS)},
    links=[([(22, 90), (22, 103)], 12, "scree"), ([(36, 72), (52, 58)], 11, "scree"), ([(78, 58), (100, 70)], 11, "scree"), ([(80, 38), (98, 30)], 11, "scree"), ([(112, 62), (112, 42)], 11, "clean")],
    pools=[], water=(FE + "sea_shallow", 1.1, TH + "marble_sand", .9), floors={"scree": (TH + "scree", 1.20), "clean": (TH + "block_wall", 1.30), "cross": (TH + "marble_sand", 1.4), "block": (TH + "veined_stone", 1.2)}, walls={"wall": (TH + "scree", .66)},
    floor_shapes={**{f"x{i}{j}": ("cross", (lambda cx, cy, s: lambda x, y: np.minimum(.55 - np.abs((x - cx) + s * (y - cy)) * .7, 3.4 - np.abs(x - cx)))(cx, cy, s)) for i, (cx, cy) in enumerate(((60, 42), (68, 52), (24, 80), (104, 78), (116, 70))) for j, s in enumerate((1, -1))}, **petals("bed", 110, 28, 13, 10, [("block", 1.0), ("clean", .72)], 4, .02)},
    glows=[("clean", (240, 244, 255), 4.0, .10)], bosses=[(110, 32, "The Block That Didn't Want to Be Anybody")], final="The Block That Didn't Want to Be Anybody", fixed_spawns=False, dressing=[("cs_salvaged_blocks", 30, 74, 8, "core"), ("cs_salvaged_blocks", 74, 38, 9, "core"), ("sc_lift", 14, 78, 10, "core")], bits=[], chests=[(120, 82), (48, 42)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
PC, KT, LM, UN = "Plaster Cast", "Passing Thought of the King's", "Mason Who Never Came Out", "One of the Four Hundred"
TRASH = {FACE: [(92, 198, (LM, LM, PC)), (120, 198, (PC, LM, PC)), (84, 180, (PC, PC, LM)), (60, 170, (LM, LM, PC)), (28, 154, (LM, PC, LM)), (52, 136, (LM, LM, LM)), (152, 172, (PC, PC, LM)), (184, 152, (PC, PC, PC)), (160, 136, (PC, LM, PC)), (106, 166, (KT, PC, KT)), (98, 134, (KT, KT, LM)), (116, 124, (KT, PC, KT)), (84, 102, (KT, KT, KT)), (36, 90, (KT, KT, PC, KT)), (62, 80, (KT, UN, KT)),
                (130, 100, (KT, PC, KT)), (176, 92, (KT, KT, KT, KT)), (106, 78, (UN, KT, UN)), (66, 60, (UN, UN, KT)), (76, 42, (UN, UN, UN)), (136, 42, (UN, UN, UN)), (106, 64, (UN, KT, UN, UN))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {FACE: dict(shade={"layer": "shade_cave_vignette", "strength": .10}, weather=[{"layer": "atm_golden_motes", "strength": .24, "floor": .12, "tile": 13, "speed": (1, 2)}]), DUNE: dict(shade={"layer": "shade_cave_vignette", "strength": .12}, weather=[{"layer": "atm_golden_motes", "strength": .34, "floor": .16, "tile": 12, "speed": (26, 4)}]), REJECT: dict(shade={"layer": "shade_cave_vignette", "strength": .14})}
_SLUG = {FACE: "face", DUNE: "underdune", REJECT: "reject"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="stenmel_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("stenmel_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
