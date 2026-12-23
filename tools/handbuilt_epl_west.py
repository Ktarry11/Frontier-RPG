"""
Hand-built West Eastern Plaguelands (170x150), level 55-58. docs/plaguelands_design.md, redrawn 22 Dec 2026 (docs/zone_rebuild.md).

THE LAND HAS VEINS. The plague was poured into the Fungal Vale until the ground there gave way, and it's been running out through the
rock ever since: four great cracks with the stuff glowing at the bottom, out to Plaguewood, Terrordale, the Marris Stead and the east.
Everything here stands on a piece of land between two of them, and the roads go over on the few places the rock held.

    West gate .......... (3,80): over the Thondroril from North WPL
    Stratholme ......... the city's wall runs along the whole top of the map, still burning behind it; the Main Gate (40,5), the
                         service gate (88,5)
    The Fungal Vale .... the heart (110,38): a sunken bowl you can walk down into, a pool of plague at the back of it
    Plaguewood ......... the dead, web-hung forest in the north-west (42,46), and the vein that feeds it
    Corin's Crossing ... between two veins in the middle (100,82), where the plague carts meet
    Terrordale ......... the ruined vale by the river (26,104), at the end of its vein
    The Marris Stead ... a burned farmhouse in the south (64,124), and its crypt (66,122)
    East gate .......... (167,80): on to East EPL and Light's Hope

The spots roads, quests and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/plaguelands/baked_epl_west"
EK = "assets/tiles/eastern_kingdoms/props/"
UF = "assets/tiles/undead_farmland/props/"
HF = "assets/tiles/haunted_forest/props/"
CI = "assets/tiles/cursed_isle/props/"
PL = "assets/tiles/plaguelands/props/"
FR = "assets/tiles/dungeon_props/"
W, H = 170, 150
NAME = "Eastern Plaguelands West"

PORTALS = {(3, 80): "Western Plaguelands North", (167, 80): "Eastern Plaguelands East", (66, 122): "The Marris Crypt",
           (40, 5): "Stratholme",                                   # the Main Gate: the living side
           (88, 5): "Stratholme: Service Entrance"}                 # the service gate: the dead side
ARRIVALS = [(7, 80), (163, 80), (66, 120), (40, 8), (88, 8)]
LATER_PORTALS = {}
START = (12, 80)

S = Shapes(W, H, seed=55)
#: the four veins, each from the heart outwards, thick to thin
VEINS = {
    "plaguewood": S.stroke([(112, 30), (96, 34), (82, 44), (68, 42), (56, 52), (42, 60), (28, 57), (17, 64)], (8, 8, 6.5, 6, 5.5, 5, 4, 1.5), rough=0.9, seed=1),
    "terrordale": S.stroke([(104, 32), (98, 48), (88, 60), (74, 66), (62, 80), (52, 94), (44, 107), (32, 116), (18, 118)],
                           (6, 7, 6.5, 6, 6, 5.5, 5, 3.5, 1.5), rough=0.9, seed=2),
    "marris": S.stroke([(122, 32), (122, 50), (128, 68), (124, 84), (112, 100), (100, 108), (92, 122), (78, 134), (64, 138)],
                       (6, 7, 6.5, 6, 6, 5.5, 5, 3.5, 1.5), rough=0.9, seed=3),
    "east": S.stroke([(118, 28), (136, 36), (147, 48), (149, 64), (146, 80), (152, 96), (145, 112), (147, 130)], (8, 7, 6, 6, 5.5, 5, 4, 1.5), rough=0.9, seed=4),
}
#: thin ones off the thick ones, the way veins go
TWIGS = [([(70, 43), (64, 34), (67, 25), (63, 20)], (4.5, 3.4, 2.4, 1)), ([(46, 58), (40, 68), (30, 73), (24, 80)], (4, 3, 2.2, 1)),
         ([(55, 90), (43, 95), (36, 93)], (4, 3, 1)), ([(110, 102), (120, 112), (117, 124), (121, 134)], (4.5, 3.6, 2.6, 1)),
         ([(151, 94), (160, 102), (161, 114)], (4, 3, 1)), ([(144, 44), (154, 38), (158, 28)], (4.5, 3, 1)),
         ([(102, 107), (88, 105), (78, 111)], (4, 3, 1)), ([(74, 66), (72, 74), (78, 79)], (3.4, 2.4, 1)), ([(128, 66), (137, 72), (138, 90)], (3.6, 2.6, 1)),
         ([(86, 45), (82, 56), (84, 62)], (3.6, 2.4, 1)), ([(100, 32), (98, 20), (108, 14)], (3.6, 2.6, 1)), ([(136, 36), (134, 22), (142, 16)], (4, 3, 1)),
         ([(46, 104), (54, 114), (52, 122)], (3.6, 2.6, 1)), ([(94, 120), (104, 126), (106, 134)], (3.6, 2.6, 1))]
POOL = S.ell(116, 27, 14, 6.5, -6, rough=1.6, seed=5)                  # the heart itself, at the back of the bowl
ALL_VEINS = S.many([*VEINS.values(), *[S.stroke(p, w, rough=0.6, seed=7 + i) for i, (p, w) in enumerate(TWIGS)], POOL,
                    S.ell(91, 45, 7, 7)])                                 # the ground between the first two went as well
BOWL = S.ell(111, 38, 25, 17, 0, rough=1.6, seed=6)                    # the ground that gave way
#: where the rock held, or somebody's laid a crossing: every road's, and a few more so nobody walks a long way round
CROSSINGS = S.many([S.stroke(q, 5.6, rough=0.5, smooth=False, seed=40 + i) for i, q in enumerate([
    [(50, 88), (62, 85), (74, 81)], [(116, 81), (134, 80)], [(138, 80), (156, 80)], [(46, 50), (52, 66)], [(108, 98), (116, 106)],
    [(24, 50), (30, 68)], [(144, 104), (158, 108)], [(37, 104), (52, 110)], [(75, 34), (76, 54)], [(94, 56), (106, 52)], [(84, 122), (96, 132)],
    [(97, 24), (93, 24)], [(90, 25), (100, 27), (106, 46)], [(116, 56), (134, 58)], [(66, 100), (92, 112)], [(142, 58), (156, 60)]])])
#: the lie of the land: an outline with bays in it, pulled in wherever a vein comes out to the edge
LAND = S.poly([(-20, 66), (10, 60), (14, 34), (22, 20), (24, 9), (35, 9), (35, 2), (45, 2), (45, 9), (83, 9), (83, 2), (93, 2), (93, 9),
               (128, 9), (150, 11), (160, 22), (163, 44), (158, 62), (190, 72), (190, 90), (164, 94), (164, 116), (152, 134), (132, 142), (112, 132),
               (100, 138), (82, 146), (58, 144), (44, 134), (30, 126), (14, 122), (10, 98), (-20, 94)], rough=2.2, smooth=False, seed=8)

ROADS = {
    # the old road east from the river to Corin's Crossing and on toward Light's Hope
    "east":       ([(2, 80), (14, 80), (30, 86), (46, 90), (58, 85), (70, 82), (84, 82), (100, 82), (118, 81), (132, 80), (150, 80), (168, 80)], 3.4),
    # north from the Crossing down into the bowl and up the other side, then under the city wall to both gates
    "strat":      ([(100, 82), (106, 66), (110, 52), (104, 40), (94, 26), (89, 14), (88, 4)], 3.0),
    "wall":       ([(92, 20), (76, 18), (60, 18), (46, 14), (41, 8), (40, 4)], 3.0),
    # down through Plaguewood, over its vein, to the old road
    "wood":       ([(48, 16), (42, 30), (44, 44), (49, 56), (52, 68), (48, 80), (46, 90)], 2.6),
    "terrordale": ([(30, 86), (28, 96), (26, 104)], 2.6),
    "marris":     ([(84, 82), (74, 98), (68, 112), (64, 124)], 2.6),
    "south":      ([(100, 82), (106, 96), (117, 107), (128, 116)], 2.4),
}

RIVERS = [   # the Thondroril's east bank: just the river's edge along the west side
    ([(4, 40), (6, 60), (10, 80), (7, 100), (6, 118)], 3.0, 1.2),
]
FORDS = [(10, 80, 7)]
LAKES, DEEP_SHRINK, MESAS, RIDGES, BELTS = {}, {}, [], [], []
#: Plaguewood is the densest dead forest anywhere: the woods here are mostly in the north-west
WOOD = S.many([S.poly([(16, 32), (34, 24), (38, 38), (32, 50), (18, 52)], 2.0, seed=9), S.poly([(52, 26), (62, 22), (60, 38), (50, 42)], 2.0, seed=10),
               S.poly([(56, 58), (66, 52), (72, 60), (60, 72), (56, 68)], 1.6, seed=11), S.poly([(128, 128), (142, 122), (140, 136), (126, 140)], 2.0, seed=12)])
CLEARINGS = [
    (12, 80, 8, 6),             # the west gate
    (26, 104, 13, 10),          # Terrordale
    (64, 124, 11, 8),           # the Marris Stead
    (42, 44, 9, 7),             # a clearing deep in Plaguewood
    (40, 10, 10, 7),            # Stratholme's gates
    (110, 38, 13, 10),          # the Fungal Vale
    (100, 82, 12, 9),           # Corin's Crossing
    (160, 80, 8, 6),            # the east gate
]
GAPS = [
    ("ell", 3, 80, 7, 6), ("ell", 40, 5, 9, 6), ("ell", 88, 5, 7, 6), ("ell", 167, 80, 7, 6),
    ("ell", 26, 104, 11, 8), ("ell", 64, 124, 9, 7), ("ell", 42, 44, 7, 6), ("ell", 110, 40, 11, 8),
    ("ell", 100, 82, 10, 8),
]

SLIME = ALL_VEINS.grow(-0.7) - CROSSINGS.grow(0.4)
VALE_DUST = S.ell(26, 105, 19, 15, 10, rough=3, seed=60)               # Terrordale
STEAD = S.ell(65, 124, 18, 13, 0, rough=3, seed=61)                    # the Marris Stead
CARTS = S.ell(100, 82, 17, 12, 0, rough=3, seed=62)                    # Corin's Crossing
DEADWOOD = S.poly([(16, 26), (60, 20), (68, 40), (62, 68), (36, 72), (14, 62)], rough=3, seed=63)      # Plaguewood
EAST = S.poly([(152, 20), (170, 20), (170, 136), (150, 140), (156, 100), (150, 70), (154, 48)], rough=3, seed=64)
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=RIVERS, clearings=CLEARINGS, gaps=GAPS, fords=FORDS,
                rock=S.outside(LAND), chasm=ALL_VEINS, bridges=CROSSINGS, wood=WOOD)
dress_module(globals(), SPEC, sunk=[(BOWL, 2.6)], dark=0.74, deep_col=(8, 14, 8),
              ground=[("ash", "plaguelands/ground/pl_scourge_cracked.png", ALL_VEINS.grow(1.4), 1.0, 1.8),
                     ("spore", "plaguelands/ground/pl_green_puddles.png", BOWL.grow(-1.0), 1.0, 4.0),
                     ("dust", "plaguelands/ground/pl_grey_shore.png", VALE_DUST, 0.95, 5.0),
                     ("burnt", "plaguelands/ground/pl_scorched_stone.png", STEAD.grow(-6), 0.95, 5.0),
                     ("stubble", "plaguelands/ground/pl_wheat_stubble.png", STEAD, 0.85, 5.0),
                     ("cobble", "plaguelands/ground/pl_cobble_weeds.png", CARTS, 0.85, 6.0),
                     ("violet", "plaguelands/ground/pl_grass_violet.png", EAST, 0.85, 8.0),
                     ("litter", "plaguelands/ground/pl_plaguewood_floor.png", DEADWOOD, 0.75, 8.0)],
             floor=[("plague", "tirisfal/materials/tf_plague_slime.png", SLIME)],
             glows=[(SLIME, (150, 235, 60), 5.0, 0.34)])

NPC_POSITIONS = {}

SUBZONES = [
    ("Terrordale", 8, 90, 36, 28, None),
    ("The Marris Stead", 50, 112, 28, 22, None),
    ("Plaguewood", 14, 26, 56, 40, None),
    ("Stratholme Gates", 26, 2, 30, 18, None),
    ("The Fungal Vale", 94, 24, 32, 28, None),
    ("Corin's Crossing", 86, 70, 30, 26, None),
]


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


#: the cave mouths (tools/handbuilt_plaguelands_caves.py MOUTHS): portal tile -> (sprite, w, h)
CAVES = {(66, 122): ("ent_crypt_mausoleum", 8, 6)}

TREES = {   # Kyle's dead oaks in the open; the Plaguewood's purple-crowned dead fill the woods
    "big": [(PL + "pl_dead_oak.png", 9), (CI + "cursed_dead_tree_cluster.png", 9), (PL + "pl_plaguewood_tree.png", 9)],
    "mid": [(PL + "pl_dead_oak.png", 8), (UF + "dead_tree_bare.png", 7), (HF + "dead_pine_cluster.png", 7)],
    "small": [(UF + "dead_tree_bare.png", 6), (PL + "pl_dead_oak.png", 6)],
    "woods": [(PL + "pl_plaguewood_tree.png", 9), (PL + "pl_blight_pine.png", 9), (CI + "cursed_dead_tree_cluster.png", 9)],
}

BLUEBELL_PATCHES = [(64, 124, 9, 6), (100, 82, 8, 6)]
CORRUPT_PATCHES = [(110, 38, 12, 9), (42, 44, 14, 12), (40, 10, 9, 6), (26, 104, 9, 7)]
BURNED_PATCHES = [(64, 124, 6, 4), (100, 82, 6, 5)]
PAVED_PATCHES = [(40, 8, 7, 4)]
GRADE = (1.10, 1.24)


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Where the plague went worst: Plaguewood's webs, Terrordale's dust, the carts still meeting "
                             "at Corin's Crossing, and Stratholme's gates at the top of the road.",
                             "Eastern Kingdoms - Lordaeron", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    for (px, py) in LATER_PORTALS:
        L.z.collision_layer[py][px] = None
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, NPC_POSITIONS.values())
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.free_mask[:16] = False                                              # nothing grows on the city's wall
    E.scatter_trees(L, TREES, seed=6301, spacing=7.0, scale=1.0)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


def sprinkle(L):
    import random
    rnd = random.Random(6303)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"web": 0, "thorn": 0, "rock": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["web"] < 16 and r < 0.012 and x < 75 and y < 70:
            n["web"] += bool(L.prop("ek_web_boulder", x, y, 3, path_dir=EK, solid=False, nudge=0))
        elif n["thorn"] < 30 and r < 0.026:
            n["thorn"] += bool(L.prop("ek_thorn_bush", x, y, 3, path_dir=EK, solid=False, nudge=0))
        elif n["rock"] < 16 and r < 0.034:
            n["rock"] += bool(L.prop("rock_outcrop_small", x, y, 4, path_dir=E.AP, solid=False, nudge=0))
    L.clutter = n


CHEST_SPOTS = [(22, 112), (44, 100), (60, 136), (30, 36), (64, 40), (120, 28), (126, 46), (88, 96), (120, 96),
               (148, 120), (150, 44), (80, 64)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


def dress(L):
    P = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=EK, **kw)
    Q = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=PL, **kw)      # Kyle's Plaguelands props
    BQ = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=PL, fraction=0.5, **kw)
    B = L.bld

    # ---- Terrordale: the ruined vale
    BQ("pl_farmhouse_burned", 18, 98, 7)
    BQ("pl_ruin_wall", 32, 100, 6)
    BQ("pl_farmhouse_burned", 24, 112, 7)
    Q("pl_ruin_arch", 28, 106, 5)
    Q("pl_skull_pile", 36, 110, 3, solid=False)
    Q("pl_bone_barricade", 14, 106, 4)

    # ---- the Marris Stead
    BQ("pl_farmhouse_burned", 62, 120, 8)
    BQ("pl_barn_plagued", 74, 116, 7)
    Q("pl_fence_broken", 54, 126, 3, solid=False)
    P("ek_farm_well", 70, 126, 4)
    P("ek_scarecrow", 58, 130, 4)
    Q("pl_pumpkin_rot", 66, 132, 4, solid=False)

    # ---- Plaguewood: webs, the dead, and a Scourge spire
    P("ek_egg_sacs", 38, 42, 3)
    P("ek_egg_sacs", 48, 50, 3)
    P("ek_web_boulder", 44, 46, 3)
    B("scourge_spire", 30, 40, 10, nudge=8)
    Q("pl_necro_obelisk", 54, 38, 6)
    Q("pl_plague_mushrooms", 24, 52, 4, nudge=8)

    # ---- Stratholme's gates (the city is its own map)
    P("ek_gibbet", 28, 14, 5)
    Q("pl_meat_wagon", 52, 16, 4)
    Q("pl_scourge_banner", 32, 18, 5)
    Q("pl_scourge_banner", 48, 18, 5)

    # the city's wall, all the way along, with the Main Gate and (smaller, on the dead side) the service gate in it
    for i, x in enumerate(range(5, 172, 9)):
        L.deco("pl_city_wall_broken" if i in (3, 8, 13, 16) else "pl_city_wall", x, 9, 9, path_dir=PL)
    L.deco("strat_gates", 40, 9, 10, path_dir="assets/buildings/")
    L.deco("strat_gates", 88, 9, 9, path_dir="assets/buildings/")

    # ---- the Fungal Vale: the biggest caps grow nearest the pool
    Q("pl_plague_mushrooms", 106, 36, 4)
    Q("pl_plague_mushrooms", 116, 40, 4)
    Q("pl_plague_mushrooms", 130, 46, 5)
    Q("pl_plague_mushrooms", 101, 38, 5)
    Q("pl_plague_mushrooms", 119, 48, 3)
    P("ek_toadstools", 110, 42, 3)
    G = lambda x, y, h: L.prop("fr_fel_mushrooms", x, y, h, path_dir=FR)
    for (x, y, h) in ((102, 28, 9), (127, 40, 8), (131, 29, 6), (113, 48, 6), (106, 44, 5)):
        G(x, y, h)

    # ---- Corin's Crossing: where the plague carts meet, and the Scourge's ziggurat
    BQ("pl_farmhouse_burned", 92, 76, 7)
    B("scourge_ziggurat", 110, 74, 9)
    BQ("pl_ruin_wall", 94, 90, 6)
    Q("pl_meat_wagon", 100, 86, 4)
    Q("pl_cauldron_live", 106, 88, 4)
    Q("pl_ghoul_pit", 112, 92, 3, solid=False)
    Q("pl_butcher_block", 88, 86, 3)
    P("ek_signpost", 104, 80, 4)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_epl_west():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/epl_west_shape.png"
    L = build_layout()
    seen, walk, _ = E.reachable_report(L, START)
    print(f"placed={L.placed} trees={L.trees} sealed={L.sealed} walkable={walk} reachable={seen} skipped={len(L.skipped)}")
    for sk in L.skipped:
        if sk[0] not in ("ek_thorn_bush", "rock_outcrop_small", "ek_web_boulder"):
            print("  skipped", sk)
    SPEC.shape_preview(out, 4, portals=list(PORTALS) + list(LATER_PORTALS), npc=list(NPC_POSITIONS.values()), layout=L)
    print("wrote", out)
