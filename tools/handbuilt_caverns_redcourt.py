"""
Hand-built The Red Court (210x200), level 60: where all three of the ways down meet (docs/caverns_of_time_brief.md, 23 Dec 2026).

THE ROSE. This one's hers. It was a city that wished to win a war, and it won it, and then the bill came. She had it done over afterwards.
Seen from above it's a rose: the walls are petals, each one folded over the edge of the next, and they're hedge, and they're in
flower, and nobody's ever caught them growing. All of the streets lead in. There's a narrow channel cut in the middle of every street with something dark
and red running down it, very slowly, and it all goes to the basin at the heart. It's extremely clean. Every window's lit, and there's
nobody at any of them.

    The Heart ............ (106,88): the basin, and the dais on the north side of it, where he waits
    The Inner Petals ..... three round the heart: the Ministers' Walk
    The Middle Petals .... four: the Guests' Gardens (west), the Long Gallery (east), the Kneeling Court (south)
    The Outer Petals ..... five: the Laundry (south-west), the Orchard of Names (north-west), the Empty Quarter (north-east)
    Three Gates .......... the west (4,104), the south (106,194) and the east (204,96)

HARD CONTRACTS (world/portal_manager.py)
  (4, 104) <-> The Long Burning (4,96)        (106, 194) <-> Under the Drag (168,14)        (204, 96) <-> The Stopped Sea (194,72)
"""
import math

from tools import caverns_kit as K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/caverns/baked_redcourt"
NAME = "The Red Court"
W, H = 210, 200
DOORS = {(4, 104): ("The Long Burning", (10, 104)), (106, 194): ("Under the Drag", (106, 188)), (204, 96): ("The Stopped Sea", (198, 96))}
START = (106, 188)
_D, _S, _A = "dire_maul/ground/", "sky/ground/", "azshara/ground/az_"
WINE = (1.16, 0.82, 0.84)
SHEET = K.sheet(
    forest_floor=("caverns/ground/cv_g2_32.png", 1.70, 1.0, (1.13, 0.95, 0.90)), forest_grass=("caverns/ground/cv_g2_32.png", 1.70, 1.0, (1.13, 0.95, 0.90)), fern_floor=("caverns/ground/cv_g2_32.png", 1.65, 1.0, (1.13, 0.95, 0.90)), root_earth=(_D + "dm_marble_w.png", 0.24, 0.7, WINE), needle_mulch=("caverns/ground/cv_g2_32.png", 1.70, 1.0, (1.13, 0.95, 0.90)),
    bluebell=(_A + "crimson_brush.png", 0.8, 0.9, (1.1, 0.7, 0.75)), road_centre=("caverns/ground/cv_g2_31.png", 1.60, 1.0, (0.81, 1.27, 1.20)), road_edge=(_S + "ab_parade_flags.png", 0.40, 0.3, (1.14, 0.88, 0.88)), plaza_stone=("caverns/ground/cv_g2_31.png", 1.60, 1.0, (0.81, 1.27, 1.20)),
    rocky_ground=(_A + "crimson_brush.png", 1.0, 1.0, (1.1, 0.5, 0.56)), cliff_a=(_D + "dm_hedge.png", 0.62, 0.3, (1.5, 0.5, 0.56)), cliff_b=(_D + "dm_hedge.png", 0.56, 0.3, (1.5, 0.5, 0.56)),
    lake_shallow=("gallery_zero/ground/gz_black_water.png", 1.5, 0.3, (1.9, 0.30, 0.36)), lake_deep=("gallery_zero/ground/gz_black_water.png", 1.2, 0.3, (1.9, 0.26, 0.32)), stream_bed=(_D + "dm_marble_w.png", 0.3, 0.6, WINE),
    beach=(_S + "ab_gold_black_marble.png", 0.8, 0.8, (1.05, 0.95, 0.9)), wet_sand=(_S + "ab_gold_black_marble.png", 0.8, 0.8, (1.05, 0.95, 0.9)), satyr_earth=(_D + "dm_marble_w.png", 0.24, 0.6, WINE))
CX, CY = 106, 90
S = Shapes(W, H, 291)


def _pt(a, r, sq=0.92):
    return (CX + r * math.cos(math.radians(a)), CY + r * sq * math.sin(math.radians(a)))


def _petal(a0, a1, r0, r1, w, seed):
    """One petal: a wall that starts close in and opens out as it goes round, thick in the middle, and folds back on itself at the end."""
    n = 9
    pts = [_pt(a0 + (a1 - a0) * i / (n - 1), r0 + (r1 - r0) * (i / (n - 1)) ** 1.5 + 5 * math.sin(math.pi * i / (n - 1))) for i in range(n)]
    ws = [w * (0.35 + 0.9 * math.sin(math.pi * (i + 0.6) / n)) for i in range(n)]
    return S.stroke(pts, ws, 0.7, seed=seed)


#: angles: 0 is east, 90 is south. Every one overlaps the start of the next, with a way through between them
PETALS = S.many([_petal(-150, -48, 24, 31, 6, 1), _petal(-22, 72, 25, 32, 6, 2), _petal(104, 186, 24, 31, 6, 3),
                 _petal(-118, -28, 46, 56, 8, 4), _petal(6, 76, 47, 57, 8, 5), _petal(102, 162, 46, 57, 8, 6), _petal(192, 250, 46, 56, 8, 7),
                 _petal(-88, -40, 72, 84, 10, 8), _petal(-16, 26, 76, 90, 10, 9), _petal(50, 82, 78, 90, 10, 10), _petal(108, 146, 76, 92, 10, 11), _petal(178 + 4, 222, 74, 88, 10, 12)])
HEART = S.ell(106, 92, 11, 8.4, 0, 0.2, 13)
DAIS = S.ell(106, 72, 9, 6, 0, 0.2, 14)
RILLS = S.many([S.stroke(p, 1.15, 0, True, 20 + i) for i, p in enumerate((
    [(8, 104), (40, 108), (58, 98), (74, 92), (96, 92)], [(106, 190), (103, 160), (98, 142), (102, 122), (106, 100)], [(200, 96), (172, 100), (150, 92), (134, 84), (116, 90)],
    [(62, 22), (72, 44), (76, 62), (88, 74), (98, 86)], [(172, 34), (156, 52), (140, 60), (126, 72), (114, 86)]))])
ROADS = {
    "west": ([(2, 104), (28, 110), (52, 104), (66, 96), (84, 98), (92, 100)], 4.0), "south": ([(106, 198), (107, 168), (92, 150), (94, 132), (108, 118), (108, 104)], 4.0), "east": ([(208, 96), (178, 104), (156, 98), (142, 88), (124, 92)], 4.0),
    "nw": ([(66, 96), (58, 74), (66, 54), (62, 34), (74, 20)], 3.0), "ne": ([(156, 98), (164, 74), (152, 48), (168, 30)], 3.0), "sw": ([(52, 104), (46, 130), (60, 154), (92, 150)], 3.0), "se": ([(92, 150), (128, 156), (154, 142), (164, 120), (156, 98)], 3.0),
    "heart": ([(92, 100), (88, 84), (96, 74), (106, 78), (118, 76), (124, 92), (116, 104), (92, 100)], 3.0), "north": ([(66, 54), (92, 40), (120, 36), (152, 48)], 3.0),
}
ROADSH = S.many([S.stroke(p, w * 2, 0) for p, w in ROADS.values()])
#: roses growing over the tops of the walls, thick in the middle and black at the edge
BLOOM = PETALS.grow(-1.6)
#: gold let into the floor, a thin line along the foot of every petal
INLAY = PETALS.grow(3.4) - PETALS.grow(2.9)
BRIDGE = S.many([S.ell(x, y, 3.2, 3.2) for x, y in ((66, 96), (92, 100), (124, 92), (142, 88), (102, 122), (94, 132), (98, 142), (107, 168), (66, 54), (152, 48), (88, 80), (118, 78), (62, 34), (28, 110), (178, 104), (156, 98), (52, 104))])
ROSES = S.many([S.ell(*_pt(a, r), 7, 5, a, 2.0, 40 + i) for i, (a, r) in enumerate(((-134, 80), (-60, 66), (34, 70), (92, 68), (150, 70), (176, 66), (-6, 66), (128, 92)))])
GILT = HEART.grow(2.6) - HEART + (DAIS.grow(1.2) - DAIS)
CARPET = S.stroke([(106, 74), (106, 84)], 4, 0, False)

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 5, "south": 5, "east": 5, "west": 5},
                gaps=[("ell", 4, 104, 9, 8), ("ell", 106, 194, 8, 9), ("ell", 204, 96, 9, 8)], fords=[], thicket=None, rock=PETALS - ROADSH, water=HEART, water_deep=2.0)
CLEARINGS = [(106, 90, 22, 18), (106, 186, 8, 7), (10, 104, 7, 7), (198, 96, 7, 7)]
LIFT, TINT = (1.02, 1.12), (1.03, 0.97, 0.98)
NPC_POSITIONS = {"cvr_door_hunter": (112, 184), "cvr_laundress": (56, 146), "cvr_clerk": (158, 104), "cvr_gardener": (70, 40), "cvr_minister": (78, 100), "cvr_window": (164, 40), "cvr_guest": (44, 84)}
SUBZONES = [
    ("The South Gate", 86, 168, 42, 32, None), ("The West Gate", 0, 90, 28, 32, None), ("The East Gate", 180, 80, 30, 32, None), ("The Heart", 88, 64, 38, 44, None), ("The Ministers' Walk", 70, 52, 72, 72, None),
    ("The Guests' Gardens", 28, 56, 42, 72, None), ("The Long Gallery", 142, 56, 38, 80, None), ("The Kneeling Court", 70, 124, 72, 44, None), ("The Laundry", 14, 128, 56, 66, None), ("The Orchard of Names", 6, 6, 74, 50, None), ("The Empty Quarter", 128, 6, 76, 50, None),
]
NO_TREES = [(105, 100, 105, 100)]
CHEST_SPOTS = [(20, 30), (92, 14), (190, 24), (190, 150), (150, 178), (60, 182), (16, 150), (36, 66), (176, 70), (130, 130)]
TREES = {"big": [], "mid": [], "small": [], "woods": []}
CLUTTER = []


def dress(L):
    K.put(L, [("cv_court_throne", 106, 68, 8), ("na_candle_ring", 106, 80, 4)], nudge=2, road_ok=True)
    # ---- people who were asked to kneel, and did, down both sides of the street that comes up from the south
    K.put(L, [("cv_red_kneeler", x, y, 6) for x, y in ((84, 140), (100, 158), (116, 164), (84, 158), (118, 126), (86, 122))] + [("ek_angel_statue", x, y, 7) for x, y in ((92, 60), (120, 60), (126, 104), (84, 106))], nudge=5)
    K.put(L, [("ud_statue_armless", 40, 96, 6), ("cv_court_bust", 44, 74, 5), ("ud_statue_armless", 56, 78, 6), ("cv_court_bust", 176, 84, 5), ("ud_statue_armless", 172, 112, 6), ("pl_knight_statue", 160, 128, 6)], nudge=5)
    # ---- roses, and candles that somebody keeps lit
    K.put(L, [("dh_crimson_shrub", *[round(v) for v in _pt(a, r)], 4) for a, r in ((-134, 80), (-128, 86), (-60, 66), (-54, 62), (34, 70), (40, 66), (92, 68), (150, 70), (156, 66), (176, 66), (-6, 66), (128, 92), (-100, 66), (-20, 104), (62, 104), (166, 96))], nudge=5)
    K.put(L, [("dm_candelabrum", x, y, 4) for x, y in ((96, 78), (116, 78), (98, 102), (116, 104), (30, 104), (30, 116), (100, 180), (114, 178))], nudge=4)
    # ---- the pavilions, the lit house and the washing
    K.put(L, [("cv_court_dome", 40, 58, 13), ("cv_court_table", 52, 120, 7), ("cv_court_dome", 166, 62, 13), ("cv_court_carriage", 140, 144, 7), ("cv_court_palace", 170, 26, 18), ("cv_court_townhouse", 26, 160, 14), ("cv_court_townhouse", 38, 164, 13), ("cv_court_fountain", 150, 118, 8), ("pw_drying_net", 44, 150, 5), ("pw_drying_net", 58, 154, 5),
              ("cv_court_cage", 190, 44, 6), ("cv_court_table", 150, 24, 6), ("cv_court_gates", 106, 26, 9), ("cv_court_window", 95, 24, 8), ("cv_court_window", 118, 24, 8)], nudge=6)
    K.put(L, [("cv_red_sapling", x, y, 7) for x, y in ((22, 40), (34, 30), (46, 22), (58, 14), (30, 50), (48, 40), (40, 12), (18, 22))], nudge=5)
    # ---- what she's collected, set out down the Long Gallery and through the guests' gardens as if somebody might use it
    K.put(L, [("cv_court_harp", 60, 46, 5), ("cv_court_mirror", 158, 54, 6), ("cv_court_desk", 180, 92, 4), ("cv_court_screen", 182, 108, 5), ("cv_court_decanter", 30, 98, 6), ("cv_court_vials", 30, 118, 4),
              ("cv_court_obelisk", 92, 176, 8), ("cv_court_obelisk", 122, 176, 8), ("cv_court_banner", 90, 24, 6), ("cv_court_banner", 124, 24, 6), ("cv_court_roses", 28, 36, 5), ("cv_court_roses", 52, 30, 5), ("cv_court_roses", 160, 78, 5), ("cv_court_roses", 48, 104, 5)], nudge=6)


dress_module(globals(), SPEC, rock_h=4.0,
             ground=[("roses", (_A + "crimson_brush.png", 0.9, 1.0, (1.15, 0.6, 0.66)), ROSES, 4.0, 2.4), ("gilt", (_S + "ab_gold_black_marble.png", 1.0, 0.9, (1.05, 0.95, 0.9)), GILT, 16.0, 0.2, True), ("dais", ("caverns/ground/cv_g2_34.png", 1.23, 1.0, (0.91, 1.12, 1.04)), DAIS, 16.0, 0.2, True),
                     ("carpet", ("caverns/ground/cv_g2_33.png", 1.70, 1.0, (0.92, 1.54, 1.05)), CARPET, 20.0, 0.15, True), ("kerb", (_S + "ab_gold_black_marble.png", 0.72, 0.7, (1.0, 0.92, 0.88)), RILLS.grow(0.7) - BRIDGE, 14.0, 0.15, True),
                     ("inlay", (_S + "ab_gold_black_marble.png", 1.7, 0.9, (1.1, 0.92, 0.7)), INLAY - ROADSH, 12.0, 0.15, True), ("rill", ("gallery_zero/ground/gz_black_water.png", 1.7, 0.3, (2.0, 0.28, 0.34)), RILLS - BRIDGE, 24.0, 0.15, True)],
             floor=[("bloom", (_A + "crimson_brush.png", 0.82, 1.0, (1.12, 0.46, 0.54)), BLOOM)],
             glows=[(HEART, (255, 50, 70), 10.0, 0.30), (RILLS, (255, 40, 60), 2.0, 0.22), (PETALS, (255, 90, 110), 1.0, 0.06)])
K.install(globals(), SPEC, "It's very clean, and it's very quiet, and every window's lit. All of the streets run downhill to the same place.", 9381, TREES, CLUTTER, spacing=10, grove_keep=0.0)
