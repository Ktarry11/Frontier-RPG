"""
Hand-built Lanternwake (132x118), level 60: a town in the middle of its festival, the night before the world breaks (docs/caverns_of_time_brief.md, 24 Dec 2026).

THE PAPER LANTERN. Look at the lake from the hill and it's a lantern: a fat round one, with a cap at the top and a tassel at the bottom. The town did that on
purpose, three hundred years ago, for a bet. The boardwalks are the ribs of it, curving across from one side to the other, and the houses stand along them on
the bank. Where the candle would be there's an island, and the inn's on it, and it's never been dark.

    The Festival Gate .... east (128,60): out to the Lantern Provinces
    The Candle ........... the middle (66,60): the inn, on its island
    The Ribs ............. three boardwalks across the water
    The Cap .............. north (66,14): the hall
    The Tassel ........... south (66,108): where the lanterns are let go
    The Paper Street ..... west (16,60): where they're made

HARD CONTRACTS (world/portal_manager.py): (128, 60) <-> The Lantern Provinces
"""
from tools import caverns_kit as K
from tools.handbuilt_caverns_lantern import CLUTTER, SHEET, TREES  # noqa: F401
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/caverns/baked_lanternwake"
NAME = "Lanternwake"
W, H = 132, 118
DOORS = {(128, 60): ("The Lantern Provinces", (123, 60))}
START = (123, 60)
S = Shapes(W, H, 181)
BODY = S.ell(66, 60, 38, 33, 0, 0.6, 1)
CAP = S.rect(56, 22, 76, 30, 0.3, 2)
TASSEL = S.many([S.stroke([(66, 90), (66, 100)], 1.8, 0.2, seed=3), S.stroke([(66, 98), (61, 112)], 1.0, 0.2, seed=4), S.stroke([(66, 98), (66, 113)], 1.0, 0.2, seed=5), S.stroke([(66, 98), (71, 112)], 1.0, 0.2, seed=6)])
CANDLE = S.ell(66, 60, 12, 10, 0, 0.6, 7)
#: the ribs: each bows away from the middle, the way that a round thing's lines do
RIBS = S.many([S.stroke([(28, 48), (44, 40), (66, 37.5), (88, 40), (104, 48)], 2.4, 0, smooth=True, seed=8), S.stroke([(24, 60), (66, 60), (108, 60)], 2.6, 0, seed=9), S.stroke([(28, 72), (44, 80), (66, 82.5), (88, 80), (104, 72)], 2.4, 0, smooth=True, seed=10),
               S.stroke([(66, 26), (66, 60)], 2.2, 0, seed=11), S.stroke([(66, 60), (66, 96)], 2.2, 0, seed=12)])
WATER = (BODY + CAP + TASSEL) - (CANDLE + RIBS)
QUAY = (BODY + CAP).grow(4.6) - (BODY + CAP)
ROCK = S.many([S.stroke([(-4, 6), (14, 8), (26, 2)], [9, 7, 7], 1.2, seed=20), S.stroke([(136, 100), (120, 104), (108, 116)], [9, 7, 8], 1.2, seed=21)])
ROADS = {"in": ([(130, 60), (116, 60), (106, 60)], 2.6), "round_n": ([(108, 60), (102, 38), (84, 22), (66, 16), (48, 22), (30, 38), (24, 60)], 2.4), "round_s": ([(108, 60), (102, 82), (84, 97), (76, 101)], 2.4),
         "round_w": ([(24, 60), (30, 82), (48, 97), (56, 101)], 2.4), "paper": ([(24, 60), (12, 60)], 2.2), "hall": ([(66, 16), (66, 8)], 2.2), "quay": ([(56, 101), (50, 108)], 1.8), "quay2": ([(76, 101), (82, 108)], 1.8)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 2, "south": 2, "east": 3, "west": 3},
                gaps=[("ell", 128, 60, 8, 7)], fords=[], thicket=None, rock=ROCK, water=WATER, water_deep=4.0)
CLEARINGS = [(66, 60, 46, 42), (120, 60, 10, 7)]
BLUEBELL_PATCHES = [(112, 28, 10, 7), (18, 92, 9, 7)]
TRODDEN = [(66, 16, 14, 4)]
LIFT, TINT = (1.02, 1.10), (0.94, 0.97, 1.10)
NPC_POSITIONS = {"cln_innkeeper": (66, 62), "cln_paper": (14, 56), "cln_cakes": (98, 34), "cln_silk": (34, 34), "cln_boat": (52, 106), "cln_wick": (66, 40), "cln_fiddler": (70, 56), "cln_mayor": (62, 14), "cln_bride": (88, 80), "cln_groom": (40, 80),
                 "cln_old": (108, 74), "cln_hunter": (118, 56), "cln_guard": (112, 64)}
CAVES = {(128, 60): ("ent_moonlit_arch", 9, 8)}
SUBZONES = [("The Festival Gate", 108, 46, 24, 28, None), ("The Candle", 52, 48, 28, 24, None), ("The Ribs", 26, 26, 80, 68, None), ("The Cap", 40, 2, 52, 26, None), ("The Tassel", 40, 92, 52, 24, None), ("The Paper Street", 2, 44, 26, 34, None)]
NO_TREES = [(66, 60, 50, 46), (120, 60, 11, 8), (66, 10, 24, 10)]
CHEST_SPOTS = []


def dress(L):
    K.put(L, [("mg_elf_inn", 66, 56, 13)], nudge=2, road_ok=True)
    K.put(L, [("mg_circle_hall", 66, 9, 13), ("cv_canal_house", 110, 44, 11), ("cv_elf_farmhouse", 106, 30, 9), ("mg_elf_house", 88, 14, 9), ("mg_elf_cottage", 44, 14, 8), ("cv_canal_house", 24, 30, 11), ("cv_elf_farmhouse", 18, 46, 9), ("mg_longhouse", 12, 70, 9),
              ("mg_elf_cottage", 20, 84, 8), ("mg_elf_house", 34, 98, 9), ("cv_elf_farmhouse", 96, 98, 9), ("cv_canal_house", 112, 84, 11)], nudge=5)
    K.put(L, [("mg_market_stall", 100, 30, 6), ("ash_market_stall", 32, 30, 6), ("mg_market_stall", 10, 54, 6), ("dm_harp", 73, 58, 3), ("dm_banquet_w", 80, 18, 4), ("dm_banquet_w", 52, 18, 4), ("ash_canoe_jetty", 48, 103, 6), ("wt_rowboat", 84, 104, 4), ("cv_pavilion", 116, 72, 9)], nudge=5)
    lamps = [(108, 52), (108, 68), (100, 34), (92, 26), (78, 20), (54, 20), (40, 26), (32, 34), (24, 52), (24, 68), (32, 86), (42, 94), (90, 94), (100, 86), (60, 66), (72, 66), (60, 54), (56, 38), (76, 38), (56, 82), (76, 82), (44, 58), (88, 62)]
    K.put(L, [("ash_moon_lantern", x, y, 4) for x, y in lamps], nudge=2, road_ok=True)
    K.put(L, [("mg_lily_cluster", 48, 52, 3), ("mg_lily_cluster", 84, 69, 3), ("mg_lily_cluster", 46, 68, 3), ("mg_lily_cluster", 86, 53, 3)], solid=False, shore_ok=True)


dress_module(globals(), SPEC, rock_h=2.4,
             ground=[("quay", ("moonglade/ground/mg_pale_stone.png", 0.82, 0.8, (0.94, 0.96, 1.1)), QUAY, 3.4, 0.8, True), ("ribs", ("moonglade/ground/mg_boardwalk.png", 0.92, 0.85, (1.0, 0.96, 1.0)), RIBS, 9.0, 0.4, True),
                     ("candle", ("moonglade/ground/mg_petal_carpet.png", 0.9, 0.9, (1.0, 0.98, 1.06)), CANDLE, 9.0, 0.8, True)],
             glows=[(CANDLE, (255, 214, 140), 10.0, 0.36), (WATER, (170, 180, 255), 3.0, 0.12), (S.many([S.ell(x, y, 1, 1) for x, y in ((44, 48), (56, 48), (82, 46), (92, 54), (50, 68), (84, 74), (58, 76), (76, 72), (40, 66), (94, 66), (62, 106), (70, 108))]), (255, 200, 110), 3.4, 0.5)])
K.install(globals(), SPEC, "The whole lake's been dug in the shape of a paper lantern, and the inn's in the middle, where the candle goes. It's the last night of the festival.", 9371, TREES, CLUTTER, spacing=7.0, grove_keep=0.4)
_generate = generate                                    # noqa: F821  (install puts it here)


def generate():
    z = _generate()
    z.is_town = True
    return z
