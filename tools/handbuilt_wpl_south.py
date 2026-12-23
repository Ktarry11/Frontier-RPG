"""
Hand-built South Western Plaguelands (180x160), level 51-54. docs/plaguelands_design.md, redrawn 22 Dec 2026 (docs/zone_rebuild.md).

THE QUILT WITH HOLES BURNED IN IT. This was Lordaeron's best farmland, hedged into squares, and from above it still is: wheat, clover,
pumpkins, plough. Each of the Scourge's cauldrons has killed everything exactly as far as it reaches, so there's a perfect circle of dead
ground round every one of them, straight through hedge and field alike.

    West gate .......... (3,84): the Bulwark's east gate (its own town map, tools/handbuilt_bulwark.py)
    Bulwark Gate ....... the wall's outer works on this side (12,84): the gate, the palisade, the sewer track
    Felstone Field ..... a farm and its cauldron in the north-west (38,40), in the first circle
    Dalson's Tears ..... a farm, a barn and a cauldron, north of the crossroads (90,36), in the second
    The Writhing Haunt . a haunted homestead and its cauldron in the east (146,62), over the creek, in the third
    Andorhal ........... the ruined city in the south-west (56,116), its street plan still there: Scourge and Forsaken fight through it
    Sorrow Hill ........ graves on the old road (100,128), and Uther's Tomb (114,142). The Order of the Pale Flame's keep stood here
                         until they moved into the Bulwark (Kyle, 16 Nov 2026: "Remove Sorrow Hill and Move these people into the
                         Bulwark"); the dead came back up the hill.
    Darrowmere Lake .... the south-east (150,128); Caer Darrow is the island, reached by a causeway
    North gate ......... (96,3): on into North WPL

LATER PORTALS (their ground is already cut): the Alterac foothills road (40,157), the Undercity sewer door (6,102).
The spots roads, quests and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import math

import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/plaguelands/baked_wpl_south"
EK = "assets/tiles/eastern_kingdoms/props/"
UF = "assets/tiles/undead_farmland/props/"
HF = "assets/tiles/haunted_forest/props/"
CI = "assets/tiles/cursed_isle/props/"
PL = "assets/tiles/plaguelands/props/"
PL = "assets/tiles/plaguelands/props/"          # Kyle's Plaguelands sheet 3, when it lands
W, H = 180, 160
NAME = "Western Plaguelands South"

PORTALS = {(3, 84): "The Bulwark", (96, 3): "Western Plaguelands North", (150, 53): "The Writhing Deep",
           (156, 128): "Scholomance"}
ARRIVALS = [(7, 84), (96, 7), (150, 51), (156, 131)]
#: Doors whose ground is cut and which go live when the map behind them exists (qa_portals fails a door that leads
#: nowhere): (tile) -> (target map, its arrival tile)
LATER_PORTALS = {
    (40, 157): ("The Alterac Foothills", None),
    (6, 102): ("Undercity", None),                 # the sewer door, opened by the Bulwark's quest chain
}
START = (12, 84)

S = Shapes(W, H, seed=51)
ROADS = {
    # the King's Road: the west gate, the crossroads, the north gate
    "kings":      ([(2, 84), (12, 84), (30, 84), (52, 82), (72, 79), (84, 72), (93, 60), (96, 44), (98, 28), (96, 14), (96, 2)], 3.4),
    # south from the crossroads to Sorrow Hill, then east to the lake
    "sorrow":     ([(72, 79), (82, 92), (92, 108), (98, 122), (106, 128), (120, 129), (132, 128)], 3.0),
    # the causeway to Caer Darrow
    "causeway":   ([(132, 128), (146, 128)], 2.2),
    # south-west into Andorhal and on toward the Alterac foothills
    "andorhal":   ([(56, 81), (55, 94), (56, 106), (55, 122), (50, 138), (42, 150), (40, 158)], 3.0),
    # north-west to Felstone Field
    "felstone":   ([(30, 84), (32, 70), (36, 56), (38, 44)], 2.6),
    # east over the creek to the Writhing Haunt
    "haunt":      ([(84, 72), (100, 70), (116, 68), (130, 64), (144, 62)], 2.6),
    # the Bulwark's south track to the sewer door
    "sewer":      ([(14, 86), (10, 94), (6, 102)], 2.0),
    # the farm lane to Dalson's Tears
    "dalson":     ([(96, 44), (90, 40), (86, 38)], 2.2),
}
#: the three dead circles: exactly round, because that's how far a cauldron reaches
DEAD = {"felstone": (38, 45, 17), "dalson": (87, 38, 15.5), "haunt": (148, 63, 16)}
CIRCLES = S.many([S.ell(x, y, r, r) for (x, y, r) in DEAD.values()])
RIVERS = [([(124, -4), (122, 18), (129, 40), (131, 64), (136, 88), (142, 106), (146, 116)], 3.0, 1.2)]
FORDS = [(131, 64, 6)]
LAKE = S.poly([(134, 118), (138, 108), (150, 104), (164, 98), (178, 100), (192, 96), (192, 176), (150, 176), (140, 160), (136, 150), (130, 140)], 2.0, seed=2)
ISLET = S.ell(157, 128, 11, 8.5, 0, 1.2, seed=3)
CAUSEWAY = S.stroke([(128, 128), (150, 128)], 4.6, rough=0.3, smooth=False, seed=4)
#: the hedges. Every field's a square off the road, each a bit off true, the way they were laid out four hundred years ago
_ROWS = [(12, 18), (17, 37), (21, 58), (15, 74)]
HEDGES = [
    [(16, 24), (28, 20), (60, 19), (84, 16)], [(60, 19), (62, 36), (60, 58), (58, 74)], [(20, 60), (36, 62), (60, 58)], [(60, 58), (78, 60), (86, 62)],
    [(62, 36), (74, 38)], [(16, 24), (18, 44), (20, 60), (18, 74)], [(108, 14), (110, 34), (108, 52), (110, 64)], [(110, 34), (122, 34)],
    [(108, 52), (124, 50)], [(100, 76), (102, 92), (100, 106)], [(102, 92), (118, 90), (134, 94)], [(118, 90), (120, 106), (118, 120)],
    [(140, 40), (152, 42), (168, 40)], [(152, 42), (150, 24), (152, 14)], [(134, 24), (150, 24), (168, 26)], [(140, 80), (156, 82), (170, 80)],
    [(156, 82), (158, 96)], [(20, 92), (30, 94), (34, 104)], [(74, 96), (80, 108), (84, 118)], [(12, 116), (24, 114), (32, 120)], [(24, 114), (26, 132), (30, 146)],
    [(70, 146), (84, 148), (100, 150)], [(116, 76), (118, 90)], [(40, 19), (41, 28)]]
GATES = S.many([S.ell(x, y, 3.8, 3.8) for (x, y) in [
    (44, 19), (61, 28), (61, 50), (48, 60), (70, 59), (68, 37), (18, 34), (19, 66), (109, 24), (109, 44), (116, 34), (116, 51), (101, 84), (110, 91),
    (126, 92), (119, 98), (119, 114), (146, 41), (160, 41), (151, 33), (142, 24), (160, 25), (148, 81), (164, 81), (157, 90), (26, 93), (77, 102),
    (18, 115), (25, 122), (27, 140), (78, 147), (92, 149), (117, 84), (30, 20), (72, 18), (82, 113), (59, 67)]])
HEDGE = S.many([S.stroke(h, 2.7, rough=0.5, smooth=False, seed=10 + i) for i, h in enumerate(HEDGES)]) - GATES - CIRCLES.grow(0.5)
LAND = S.poly([(-20, 72), (6, 70), (10, 48), (8, 26), (18, 12), (44, 10), (66, 12), (86, 10), (88, -10), (104, -10), (106, 8), (130, 6), (156, 8), (172, 18),
               (170, 44), (176, 64), (172, 90), (200, 96), (200, 180), (130, 180), (122, 156), (104, 156), (84, 154), (66, 156), (52, 148), (50, 180), (30, 180),
               (28, 150), (14, 146), (12, 128), (4, 110), (-20, 106)], rough=2.0, seed=40)
CLEARINGS = [(12, 84, 8, 6), (22, 84, 13, 10), (38, 42, 13, 10), (88, 36, 14, 10), (146, 62, 13, 10), (56, 116, 20, 16), (102, 130, 15, 12),
             (114, 144, 7, 5), (72, 80, 9, 7), (96, 8, 9, 6), (40, 152, 8, 6)]
GAPS = [("ell", 3, 84, 7, 6), ("ell", 96, 3, 8, 6), ("ell", 40, 157, 7, 5), ("ell", 6, 102, 5, 4), ("ell", 22, 84, 9, 7), ("ell", 114, 144, 6, 4)]
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=RIVERS, clearings=CLEARINGS, gaps=GAPS, fords=FORDS, rock=S.outside(LAND),
                water=LAKE - ISLET - CAUSEWAY, water_deep=3.0, wood=HEDGE)
#: Andorhal: its walls are down but the streets are still there, a crossroads inside a ring
CITY = S.ell(56, 116, 23, 18, 0, 1.2, seed=41)
STREETS = S.many([S.ring(56, 116, 13, 3.6, 0.4, seed=42, squash=0.8), S.stroke([(34, 116), (78, 116)], 3.6, 0.4, seed=44), S.stroke([(56, 98), (55, 135)], 4, 0.4, seed=45)])
HILL = S.ell(100, 130, 18, 12, 0, 1.0, seed=46)


def _field(x0, y0, x1, y1, k):
    return S.rect(x0, y0, x1, y1, 0.8, seed=50 + k)


WHEAT = S.many([_field(18, 21, 60, 60, 0), _field(110, 34, 126, 52, 1), _field(102, 91, 119, 122, 2), _field(134, 8, 151, 24, 3), _field(26, 114, 34, 146, 4)])
PLOUGH = S.many([_field(61, 38, 86, 60, 5), _field(110, 8, 124, 34, 6), _field(140, 82, 157, 100, 7), _field(20, 60, 59, 79, 8), _field(70, 146, 100, 156, 9)])
CLOVER = S.many([_field(61, 14, 108, 38, 10), _field(119, 92, 140, 118, 11), _field(152, 24, 172, 41, 12), _field(12, 92, 34, 114, 13), _field(101, 76, 117, 91, 14)])
STUBBLE = S.many([_field(152, 8, 172, 25, 15), _field(134, 25, 152, 80, 16), _field(157, 82, 174, 100, 17), _field(74, 92, 101, 118, 18), _field(12, 115, 26, 146, 19)])
RINGS = [S.ring(x, y, r - 0.8, 1.6) for (x, y, r) in DEAD.values()]
HEARTS = [S.ell(x, y, 3, 2.4) for (x, y, r) in DEAD.values()]
dress_module(globals(), SPEC, sunk=[(HILL, -1.8), (CIRCLES, 0.7)], dark=0.5,
             ground=[("wheat", ("plaguelands/ground/pl_wheat_stubble.png", 1.18, 1.15), WHEAT, 0.98, 1.2),
                     ("plough", ("hillsbrad/materials/hb_field.png", 0.95), PLOUGH, 0.98, 1.2),
                     ("clover", ("moonglade/ground/mg_clover.png", 0.62, 0.62), CLOVER, 0.98, 1.2),
                     ("stubble", ("tirisfal/materials/tf_farm_field.png", 1.0), STUBBLE, 0.98, 1.2),
                     ("city", "plaguelands/ground/pl_ash_soil.png", CITY, 1.2, 3.0),
                     ("street", "plaguelands/ground/pl_andorhal_paving.png", STREETS, 1.6, 0.8),
                     ("dead", "plaguelands/ground/pl_scourge_cracked.png", CIRCLES, 1.7, 0.5)],
             floor=[("hedge", ("dire_maul/ground/dm_hedge.png", 0.74, 0.85), HEDGE)],
             glows=[(h, (150, 235, 60), 13.0, 0.26) for h in HEARTS] + [(r, (120, 210, 50), 1.6, 0.13) for r in RINGS])

NPC_POSITIONS = {}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("Felstone Field", 22, 28, 34, 28, None),
    ("Dalson's Tears", 72, 22, 34, 28, None),
    ("The Writhing Haunt", 130, 46, 34, 32, None),
    ("Andorhal", 32, 96, 50, 42, None),
    ("Darrowmere Lake", 128, 106, 52, 46, None),
    ("Caer Darrow", 145, 120, 22, 16, None),
    ("Sorrow Hill", 84, 114, 36, 30, None),
    ("Uther's Tomb", 106, 136, 18, 14, None),
    ("Bulwark Gate", 4, 76, 16, 16, None),
]


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


#: the cave mouths (tools/handbuilt_plaguelands_caves.py MOUTHS): portal tile -> (sprite, w, h)
CAVES = {(150, 53): ("ent_spider_lair", 8, 6)}

#: dead trees only: the plague killed everything that had leaves
TREES = {   # Kyle's dead oaks lead; his purple blight pines only show up inside the woods
    "big": [(PL + "pl_dead_oak.png", 9), (EK + "ek_dead_oak.png", 9), (HF + "dead_pine_cluster.png", 8)],
    "mid": [(PL + "pl_dead_oak.png", 8), (UF + "dead_tree_bare.png", 7), (EK + "ek_dead_oak.png", 8)],
    "small": [(UF + "dead_tree_bare.png", 6), (PL + "pl_dead_oak.png", 6)],
    "woods": [(PL + "pl_dead_oak.png", 9), (HF + "dead_pine_cluster.png", 9), (PL + "pl_blight_pine.png", 9)],
}

#: painting-only patches for the baker (cx, cy, rx, ry). The baker's names are Ashenvale's: "bluebell" paints the dead
#: crop rows here, "corrupt" the blight round each cauldron, "burned" Andorhal's ash.
BLUEBELL_PATCHES = []
CORRUPT_PATCHES = [(38, 46, 5, 4), (88, 38, 5, 4), (148, 64, 5, 4)]
BURNED_PATCHES = [(66, 122, 6, 4)]
PAVED_PATCHES = [(14, 84, 5, 4), (114, 144, 5, 3), (158, 126, 5, 4)]
GRADE = (1.10, 1.16)        # (saturation, value): Kyle's ground sheet is lit already; a touch of lift


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Lordaeron's old farmland, plague-killed and still fought over. The Forsaken's Bulwark "
                             "holds the west road, the Scarlet Crusade pushes down from the north, and the "
                             "Scourge's cauldrons keep the fields sick.",
                             "Eastern Kingdoms - Lordaeron", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    for (px, py) in LATER_PORTALS:              # their ground stays open so the doors can go in without a rebake
        L.z.collision_layer[py][px] = None
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, NPC_POSITIONS.values())
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    ys, xs = np.mgrid[0:H, 0:W]                                           # trees stand in the hedges, not out in the crops
    L.free_mask &= (HEDGE(xs + 0.5, ys + 0.5) > -3.5) & (CIRCLES(xs + 0.5, ys + 0.5) < -2)
    E.scatter_trees(L, TREES, seed=6101, spacing=7.6, scale=1.0)       # less is more: a dead land, thinly treed
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


def sprinkle(L):
    """A little ground clutter: graves and thorn, never much."""
    import random
    rnd = random.Random(6103)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"thorn": 0, "grave": 0, "rock": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["thorn"] < 40 and r < 0.020:
            n["thorn"] += bool(L.prop("ek_thorn_bush", x, y, 3, path_dir=EK, solid=False, nudge=0))
        elif n["grave"] < 14 and r < 0.024:
            n["grave"] += bool(L.prop("gravestone_cluster", x, y, 3, path_dir=UF, solid=False, nudge=0))
        elif n["rock"] < 18 and r < 0.030:
            n["rock"] += bool(L.prop("rock_outcrop_small", x, y, 4, path_dir=E.AP, solid=False, nudge=0))
    L.clutter = n


CHEST_SPOTS = [
    (30, 30), (52, 36), (104, 26), (78, 46), (158, 52), (138, 74), (36, 112), (68, 124), (48, 132),
    (122, 136), (90, 140), (160, 128), (14, 120), (118, 82),
]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


def dress(L):
    P = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=EK, **kw)
    Q = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=PL, **kw)      # Kyle's Plaguelands props
    U = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=UF, **kw)
    B = L.bld
    BQ = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=PL, fraction=0.5, **kw)   # prop-sheet buildings

    # ---- Bulwark Gate: the wall's outer works. The town is behind the gate (tools/handbuilt_bulwark.py)
    B("pl_bulwark_gate", 9, 82, 8)
    B("pl_bulwark_palisade", 10, 72, 8)
    P("ek_forsaken_banner", 18, 80, 5)
    P("ek_forsaken_banner", 18, 88, 5)
    Q("pl_bone_barricade", 26, 78, 3, solid=False)
    Q("pl_corpse_sacks", 22, 90, 3)
    P("ek_gibbet", 30, 90, 5)
    P("ek_signpost", 40, 86, 4)

    # ---- Felstone Field: a farm and its cauldron --------------------------------------------------------------------
    BQ("pl_barn_plagued", 30, 38, 7)
    BQ("pl_farmhouse_burned", 44, 36, 7)
    Q("pl_cauldron_platform", 38, 46, 6)
    Q("pl_runoff_pool", 46, 48, 3, solid=False)
    U("scarecrow", 50, 46, 4)
    Q("pl_wheat_stook", 32, 46, 4)
    Q("pl_pumpkin_rot", 24, 42, 4, solid=False)
    Q("pl_fence_broken", 26, 50, 3, solid=False)
    Q("pl_fence_broken", 52, 40, 3, solid=False)

    # ---- Dalson's Tears: the farm whose family is still here, after a fashion ---------------------------------------
    BQ("pl_barn_plagued", 80, 30, 8)
    BQ("pl_farmhouse_burned", 94, 30, 7, nudge=5)
    Q("pl_windmill_broken", 72, 30, 9)
    Q("pl_cauldron_live", 88, 38, 4)
    P("ek_farm_well", 98, 40, 4)
    U("scarecrow", 82, 42, 4)
    Q("pl_wheat_stook", 76, 38, 4)
    Q("pl_meat_wagon", 102, 36, 4)

    # ---- the Writhing Haunt: a homestead nobody left -----------------------------------------------------------------
    BQ("pl_farmhouse_burned", 140, 56, 7)
    Q("pl_cauldron_live", 148, 64, 4)
    Q("pl_ghoul_pit", 152, 58, 3, solid=False)
    P("ek_cross_crows", 138, 66, 4)
    U("gravestone_cluster", 156, 66, 3, solid=False)
    Q("pl_corpse_sacks", 132, 62, 3, nudge=4)

    # ---- Andorhal: the ruined city ------------------------------------------------------------------------------------
    for (x, y) in [(44, 106), (70, 122), (58, 132)]:
        BQ("pl_farmhouse_burned", x, y, 7)
    BQ("pl_ruin_wall", 66, 106, 6)
    BQ("pl_ruin_wall", 42, 124, 6)
    B("ek_ruined_gatehouse", 56, 100, 9, road_ok=True)
    Q("pl_clock_stump", 56, 116, 7)                  # what's left of Andorhal's clock tower
    Q("pl_ruin_arch", 48, 114, 5)
    Q("pl_stall_burned", 64, 116, 5)
    Q("pl_meat_wagon", 50, 122, 4)
    Q("pl_scourge_banner", 62, 126, 5)
    Q("pl_skull_pile", 46, 130, 3, solid=False)
    P("ek_forsaken_banner", 46, 98, 5)          # the Forsaken's line through the north of the city
    P("ek_forsaken_banner", 66, 98, 5)

    # ---- the crossroads ------------------------------------------------------------------------------------------------
    P("ek_signpost", 76, 82, 4)
    P("ek_gibbet", 66, 76, 5)

    # ---- Sorrow Hill: graves on the old road, and Uther's Tomb. The Order's keep came down when they moved into
    # the Bulwark; what's left is the hill as it was, and the dead who've come back up it
    BQ("pl_ruin_wall", 98, 122, 6)                  # the keep's footing, all that's left of it
    Q("pl_ruin_arch", 106, 124, 5)
    for (x, y) in [(88, 126), (94, 132), (104, 134), (90, 138), (110, 128), (84, 134)]:
        U("gravestone_cluster", x, y, 3, solid=False)
    P("ek_open_grave", 98, 130, 2, solid=False)
    P("ek_open_grave", 108, 132, 2, solid=False)
    P("ek_grave_hand", 92, 128, 2, solid=False)
    P("ek_cemetery_gate", 102, 140, 4, solid=False)
    Q("pl_knight_statue", 114, 142, 6)              # Uther's Tomb
    P("ek_cemetery_fence", 106, 146, 3, solid=False)
    P("ek_cemetery_fence", 122, 146, 3, solid=False)

    # ---- Darrowmere Lake and Caer Darrow ----------------------------------------------------------------------------------
    B("scholo_entrance", 156, 126, 9, nudge=1)           # Caer Darrow and the way down into Scholomance
    Q("pl_dead_oak", 128, 118, 7)
    Q("pl_dead_oak", 124, 140, 7)

    # ---- the north gate -----------------------------------------------------------------------------------------------
    P("ek_signpost", 100, 12, 4)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_wpl_south():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/wpl_south_shape.png"
    if len(sys.argv) > 2 and sys.argv[2] == "build":
        L = build_layout()
        seen, walk, _ = E.reachable_report(L, START)
        print(f"placed={L.placed} trees={L.trees} landmarks={len(L.z.landmarks)} sealed={L.sealed} "
              f"clutter={L.clutter} walkable={walk} reachable={seen} skipped={len(L.skipped)}")
        for sk in L.skipped:
            if sk[0] not in ("ek_thorn_bush", "gravestone_cluster", "rock_outcrop_small") and "dead" not in str(sk[0]):
                print("  skipped", sk)
        SPEC.shape_preview(out, 4, portals=list(PORTALS) + list(LATER_PORTALS), npc=list(NPC_POSITIONS.values()),
                           layout=L)
    else:
        shape_preview(out)
    print("wrote", out)
