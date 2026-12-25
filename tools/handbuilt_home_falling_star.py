"""
Hand-built The Falling Star (224x212), level 22-25 (docs/wishing_well_brief.md, 25 Dec 2026).

THE DRAWING. It's a shooting star. There's a star at the one end, with five points on it, and there are three long tails streaming off up to the north-east, with the night in between them. It's what
they do with the wishes that they can't grant. Somebody had to put them somewhere.

    The Near Point ....... the south (62,186)        The Star ............ (72,140), and the camp's in the middle of it, at Last Resort
    The High Tail ........ the north strip (130,46)     The Middle Tail ..... (150,84)     The Low Tail ......... the south strip (160,120)     The Far End ........ the north-east (196,36): the way back to the penny

HARD CONTRACTS (world/homebrew_zones.py)
  (204, 20) <-> The Penny   (36, 184) <-> Ashenvale East   (72, 96) <-> The Unanswered   (204, 104) <-> The Birthday
"""
import math

from tools import wishingwell_kit as D
from tools.wishingwell_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/wishing_well/baked_star"
NAME, REGION = "The Falling Star", D.REGION
W, H = 224, 212
PENNY, DANDY, CAKE = "The Penny", "The Unanswered", "The Birthday"
DOORS = {(204, 20): (PENNY, (203, 28)), (36, 184): ("Ashenvale East", (43, 180)), (72, 96): (DANDY, (72, 104)), (204, 104): (CAKE, (202, 112))}
CAVES = {(204, 20): ("ent_gate_crystal_arch", 7, 7), (36, 184): ("ent_exit_wellstone", 7, 7), (72, 96): ("ent_gate_ae_crystal_pylons", 8, 8), (204, 104): ("ent_door_wellstone", 7, 7)}
START = (43, 180)
SHEET = D.star()
S = Shapes(W, H, 971)
CX, CY = 74, 140


def _pt(i, r, turn=-90):
    a = math.radians(turn + 36 * i)
    return (CX + r * math.cos(a), CY + r * math.sin(a))


STARF = S.poly([_pt(i, 62 if i % 2 == 0 else 32) for i in range(10)], 0.8, 8, seed=1)
HEART = S.poly([_pt(i, 40 if i % 2 == 0 else 20) for i in range(10)], 0.6, 8, seed=2)
HIGH = S.stroke([(82, 112), (104, 78), (134, 50), (168, 32), (204, 28)], [14, 11, 9, 8, 10], 1.2, seed=3)
MID = S.stroke([(100, 124), (130, 96), (164, 72), (196, 56), (212, 50)], [13, 9, 8, 7, 5], 1.2, seed=4)
LOW = S.stroke([(110, 140), (142, 126), (176, 114), (208, 108)], [13, 9, 8, 8], 1.2, seed=5)
CROSS = S.stroke([(203, 28), (204, 54)], [6, 6], 0.8, seed=6) + S.stroke([(158, 78), (164, 116)], [5, 5], 0.8, seed=7)
FEET = S.rect(193, 12, 215, 36, 0.8, 15) + S.rect(193, 96, 215, 120, 0.8, 16) + S.ell(38, 184, 10, 9, 0, 0.8, 8) + S.rect(24, 178, 44, 194, 0.4, 9)
LAND = STARF + HIGH + MID + LOW + CROSS + FEET
NIGHT = S.rect(-20, -20, W + 20, H + 20) - LAND
YARD = S.ell(76, 144, 12, 8, 0, 1.0, 10)
STREAK = S.stroke([(90, 104), (136, 52), (204, 28)], [2.2, 1.6, 1.2], 0.6, seed=11) + S.stroke([(104, 122), (164, 72), (210, 51)], [2.0, 1.5, 1.0], 0.6, seed=12) + S.stroke([(114, 139), (176, 114), (206, 109)], [2.0, 1.5, 1.2], 0.6, seed=13)
ROADS = {"up": ([(42, 181), (58, 164), (76, 146), (72, 122), (72, 104)], 2.0), "high": ([(76, 144), (92, 106), (116, 68), (156, 38), (203, 28)], 1.8), "low": ([(78, 146), (110, 140), (150, 124), (202, 112)], 1.8), "mid": ([(203, 30), (204, 52), (164, 72), (160, 96), (163, 118)], 1.6)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=NIGHT, water=None, clear=YARD.grow(3),
                wood=S.many([S.ell(46, 128, 5, 4, 0, 1.0, 20), S.ell(104, 164, 5, 4, 0, 1.0, 21), S.ell(134, 124, 4, 3, 0, 1.0, 22)]), rock=S.ell(72, 90, 4, 3, 0, 0.6, 14))
CLEARINGS = [(43, 180, 7, 6), (203, 28, 7, 6), (72, 104, 8, 6), (202, 112, 7, 5), (76, 144, 14, 10)]
BLUEBELL_PATCHES = [(60, 144, 5, 4), (100, 128, 4, 3)]
TRODDEN = [(76, 144, 11, 7)]
LIFT, TINT = (1.02, 1.06), (1.0, 1.0, 1.0)
NPC_POSITIONS = {}
SUBZONES = [("Last Resort", 60, 132, 32, 24, None), ("The Near Point", 20, 164, 50, 44, None), ("The Far End", 184, 12, 40, 50, None), ("The High Tail", 84, 20, 100, 76, None), ("The Low Tail", 118, 98, 106, 40, None), ("The Middle Tail", 112, 60, 72, 40, None), ("The Star", 14, 76, 104, 130, None)]
NO_TREES = [(43, 180, 10, 10), (203, 28, 14, 12), (72, 102, 11, 11), (202, 110, 11, 10), (76, 144, 18, 12)]
CHEST_SPOTS = [(24, 122), (124, 122), (106, 184), (140, 46), (176, 66), (150, 124), (204, 44), (44, 172)]


def dress(L):
    # ---- Last Resort
    K.put(L, [("fe_small_cabin", 68, 139, 7), ("cs_bandit_tarp_tent", 85, 141, 6)], road_ok=True, nudge=5)
    K.put(L, [("tau_cook_fire", 77, 148, 4), ("ip_drawers", 70, 148, 3), ("ip_drawers", 66, 147, 3), ("gs_lantern_post", 82, 149, 5), ("ip_bench", 84, 146, 3), ("coin_chest", 90, 146, 3)], nudge=4)
    # ---- what they couldn't do anything with
    K.put(L, [("cs_star_ring", 40, 122, 5), ("cs_star_bench", 108, 122, 4), ("cs_wellstone_bright", 74, 170, 5), ("sk_rune_circle_gold", 74, 118, 6), ("ab_storm_pillar", 122, 62, 5), ("cs_wellstone_dim", 146, 42, 4), ("ek_signpost", 194, 34, 4), ("cs_star_bench", 178, 66, 4), ("coin_chest", 140, 130, 3), ("cs_field_wellstone", 180, 118, 4), ("cs_wellstone_cracked", 106, 180, 4), ("cs_star_ring", 170, 34, 5), ("coin_chest", 32, 128, 3)], nudge=5)


dress_module(globals(), SPEC, rock_h=1.8, chasm_d=4.5, dark=0.0,
             floor=[("night", (D.SK + "ae_star_floor.png", 0.72, 0.9, (0.9, 0.96, 1.1)), NIGHT)],
             ground=[("heart", (D.SK + "sk_cloud_gold.png", 1.08, 0.9, (1.08, 1.0, 0.82)), HEART, 8.0, 3.0), ("streak", (D.CS + "cs_gold_sand.png", 1.2, 0.4, (1.06, 1.0, 0.86)), STREAK, 3.0, 1.5), ("yard", (D.SK + "sk_gold_sandstone.png", 1.02, 0.7, (1.0, 1.0, 1.0)), YARD, 9.0, 1.0, True)],
             glows=[(LAND, (255, 220, 130), 5.0, 0.20), (HEART, (255, 246, 210), 8.0, 0.22), (S.many([S.ell(77, 148, 1, 1), S.ell(82, 148, 1, 1)]), (255, 200, 120), 7.5, 0.3)])
K.install(globals(), SPEC, "There's no sky down here, but there are stars, and you're standing on one of them. It's warm through your boots. It's going somewhere, and it's going there extremely slowly. There are things written on it, all over, in a great many different hands, and every one of them begins with 'I wish'.", 9717, D.TREES, D.DUST, spacing=12.0, grove_keep=0.4)
