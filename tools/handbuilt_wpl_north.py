"""
Hand-built North Western Plaguelands (180x140), level 53-56. docs/plaguelands_design.md, redrawn 22 Dec 2026 (docs/zone_rebuild.md).

THREE LINES OF TRENCHES. The Scarlet Crusade has dug in on Hearthglen's hill and the Scourge has dug in facing it, and the two lines have
been looking at each other across the same dead field for so long that nobody mans the one in the middle any more. You come in at the
bottom behind the Scourge's line and walk up through all three to the hill.

    South gate ......... (96,137): back to South WPL
    The Pale Watch ..... the Order of the Pale Flame's walled town, its gate off the road at (80,112), behind the first line. The town is
                         its own map (tools/handbuilt_pale_watch.py; Kyle, 16 Nov 2026: "when a town is made it's always a seperate map")
    The first line ..... the Scourge's, bone and black mud, about y 98
    The middle line .... nobody's, half fallen in, about y 72
    Gahrron's Withering  the fourth cauldron (128,82), a farm between two lines
    The third line ..... the Crusade's, sandbags and banners, about y 50
    Northridge ......... the Scarlet lumber camp (40,60): the whole wood's been cut to hold the trenches up, and it's stumps now
    Hearthglen Fields .. the slope below the walls (100,34), cut into steps by the Crusade's earthworks
    Hearthglen ......... the gate at the top (100,6): the dungeon, its own map
    The Thondroril ..... the river down the east side; the ford (165,71), and the way to West EPL (176,70)

The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/plaguelands/baked_wpl_north"
EK = "assets/tiles/eastern_kingdoms/props/"
UF = "assets/tiles/undead_farmland/props/"
HF = "assets/tiles/haunted_forest/props/"
CI = "assets/tiles/cursed_isle/props/"
PL = "assets/tiles/plaguelands/props/"
W, H = 180, 140
NAME = "Western Plaguelands North"

PORTALS = {(96, 137): "Western Plaguelands South", (176, 70): "Eastern Plaguelands West", (146, 28): "The Weeping Cave",
           (80, 112): "The Pale Watch", (100, 6): "Hearthglen"}
ARRIVALS = [(96, 133), (172, 70), (146, 26), (83, 112), (100, 8)]
LATER_PORTALS = {}
START = (96, 128)

S = Shapes(W, H, seed=53)


def _zigzag(x0, x1, y, step, amp, lean=0.0):
    """The way a trench is really dug, so nobody can shoot along it."""
    out, k, x = [], 0, x0
    while x <= x1:
        out.append((x, y + (amp if k % 2 else -amp) + lean * (x - x0)))
        out.append((x + step * 0.62, y + (amp if k % 2 else -amp) + lean * (x - x0)))
        x, k = x + step, k + 1
    return out


FIRST = S.stroke(_zigzag(10, 152, 99, 13, 2.6, -0.03), 4.2, rough=0.5, smooth=False, seed=1)
MIDDLE = S.stroke(_zigzag(16, 116, 74, 12, 2.4, -0.02), 3.8, rough=1.0, smooth=False, seed=2)
THIRD = S.stroke(_zigzag(14, 154, 50, 13, 2.6, -0.02), 4.2, rough=0.4, smooth=False, seed=3)
SAPS = S.many([S.stroke(p, 3.0, rough=0.4, smooth=False, seed=4 + i) for i, p in enumerate([       # the little ones that join them up
    [(30, 97), (34, 91), (30, 86), (35, 80)], [(118, 94), (114, 89), (117, 84)], [(64, 48), (68, 54), (63, 60)], [(112, 51), (116, 57), (111, 62)],
    [(140, 47), (144, 41), (139, 36)], [(68, 96), (64, 90), (69, 85)]])])
#: planks over them, wherever a road goes and a few places besides
PLANKS = S.many([S.stroke(q, 5.6, smooth=False) for q in [
    [(92, 90), (91, 108)], [(94, 68), (92, 82)], [(100, 42), (98, 58)], [(56, 91), (57, 107)], [(130, 88), (131, 104)], [(22, 92), (22, 106)],
    [(50, 66), (52, 82)], [(66, 40), (76, 58)], [(128, 40), (128, 56)], [(36, 42), (32, 58)], [(24, 68), (24, 82)], [(150, 40), (152, 56)],
    [(148, 88), (156, 100)], [(74, 68), (76, 82)], [(112, 90), (108, 102)], [(108, 44), (110, 56)]]])
RIVER = S.stroke([(160, -12), (164, 14), (158, 36), (163, 56), (165, 72), (161, 92), (167, 112), (163, 128), (168, 154)],
                 (14, 13, 15, 13, 12, 14, 13, 15, 16), rough=1.6, seed=12)
LAND = S.poly([(8, 150), (6, 116), (10, 92), (5, 70), (10, 44), (18, 22), (34, 14), (52, 18), (66, 8), (88, 8), (92, -4), (108, -4), (112, 8),
               (134, 8), (150, 14), (158, -10), (200, -10), (200, 150)], rough=2.2, seed=13)
SHORE = S.poly([(172, -10), (178, 20), (172, 44), (174, 58), (200, 60), (200, 84), (172, 84), (176, 104), (171, 124), (180, 150), (200, 150), (200, -10)], 2, seed=14)
SOUTH = S.poly([(-10, 126), (40, 124), (66, 130), (84, 134), (86, 160), (-10, 160)], 2, seed=15) + S.poly([(108, 134), (130, 126), (152, 130), (156, 160), (106, 160)], 2, seed=16)
#: the Crusade's earthworks: two banks round the hill, with gaps where the road and the patrols go
BANK_A = S.ring(100, 4, 23, 2.6, 0.5, seed=17, squash=0.88)
BANK_B = S.ring(100, 4, 40, 2.8, 0.6, seed=18, squash=0.86)
BANKS = (BANK_A + BANK_B) - S.many([S.stroke([(100, 0), (100, 60)], 11, smooth=False), S.stroke([(100, 4), (70, 34)], 7, smooth=False),
                                    S.stroke([(100, 4), (132, 34)], 7, smooth=False), S.rect(40, -30, 160, 8)])

ROADS = {
    # the King's Road north to Hearthglen, over all three lines
    "kings":      ([(96, 138), (96, 124), (92, 110), (91, 98), (94, 84), (93, 74), (98, 60), (99, 50), (100, 36), (100, 20), (100, 5)], 3.4),
    # west to Northridge, along behind the middle line
    "northridge": ([(94, 64), (80, 62), (64, 64), (50, 61), (40, 60)], 2.8),
    # east to Gahrron's and on to the river crossing
    "gahrron":    ([(94, 84), (110, 80), (126, 82)], 2.6),
    # the spur to the Pale Watch's gate
    "pale_watch": ([(92, 112), (86, 112), (80, 112)], 2.8),
    "crossing":   ([(126, 82), (142, 78), (158, 72), (176, 70)], 2.8),
    "cave":       ([(100, 44), (122, 44), (138, 34), (146, 28)], 2.2),
}
FORDS = [(165, 71, 9)]
CLEARINGS = [(96, 132, 9, 6), (92, 112, 10, 7), (40, 60, 15, 12), (128, 82, 13, 10), (100, 34, 18, 12), (100, 10, 10, 7), (168, 70, 9, 7)]
GAPS = [("ell", 96, 137, 8, 6), ("ell", 100, 6, 9, 6), ("ell", 176, 70, 7, 6), ("ell", 92, 112, 8, 6), ("ell", 82, 112, 5, 4), ("ell", 146, 30, 5, 4)]
WOOD = S.many([S.poly([(12, 40), (22, 30), (34, 32), (30, 44), (16, 48)], 1.6, seed=20), S.poly([(44, 34), (58, 30), (56, 40), (46, 42)], 1.4, seed=21),
               S.poly([(30, 114), (46, 110), (52, 120), (36, 124)], 1.6, seed=22), S.poly([(132, 110), (148, 108), (150, 122), (134, 122)], 1.6, seed=23),
               S.poly([(142, 58), (152, 56), (150, 66), (143, 66)], 1.0, seed=24)])
SPEC = ZoneSpec(NAME, W, H, ROADS, clearings=CLEARINGS, gaps=GAPS, fords=FORDS, rock=S.outside(LAND) + SHORE + SOUTH + BANKS,
                chasm=FIRST + MIDDLE + THIRD + SAPS, bridges=PLANKS, water=RIVER, water_deep=1.8, wood=WOOD)
_rnd = np.random.default_rng(53)
#: shell holes, thickest between the lines
CRATERS = [S.ell(float(x), float(y), float(r), float(r) * 0.8, 0, 0.5, seed=30 + i) for i, (x, y, r) in enumerate(
    [(_rnd.uniform(16, 150), _rnd.choice([_rnd.uniform(56, 69), _rnd.uniform(79, 93), _rnd.uniform(79, 93)]), _rnd.uniform(1.4, 3.4)) for _ in range(46)])
    if abs(x - 96) > 5 and not (118 < x < 140 and 74 < y < 92) and not (90 < x < 102 and 60 < y < 70)]
HOLES = S.many(CRATERS)
NOMANS = S.poly([(8, 53), (158, 48), (158, 96), (8, 101)], 3, seed=80)
STUMPS = S.ell(38, 60, 26, 18, 0, 3, seed=81)
HILL = S.ell(100, 4, 44, 38, 0, 1, seed=82)
dress_module(globals(), SPEC, sunk=[(HILL, -1.2), (S.ell(100, 4, 25, 21, 0, 0.6, seed=83), -1.2), (HOLES, 1.6)], chasm_d=4.0, dark=0.96, deep_col=(9, 7, 6),
             ground=[("nomans", "plaguelands/ground/pl_corpse_pit.png", NOMANS, 0.98, 6.0),
                     ("hole", "plaguelands/ground/pl_blight_mud.png", HOLES, 1.3, 1.0),
                     ("spoil", "plaguelands/ground/pl_farm_earth.png", (FIRST + MIDDLE + THIRD + SAPS).grow(1.9), 1.3, 1.2),
                     ("chips", "plaguelands/ground/pl_plaguewood_floor.png", STUMPS, 0.98, 5.0),
                     ("green", "plaguelands/ground/pl_wpl_grass.png", HILL, 0.95, 4.0)],
             glows=[(S.ell(128, 84, 3, 2), (150, 235, 60), 10.0, 0.22)])

NPC_POSITIONS = {}            # the Pale Watch's people live in its own map now (tools/handbuilt_pale_watch.py)

SUBZONES = [
    ("Northridge Lumber Camp", 22, 44, 38, 32, None),
    ("Gahrron's Withering", 112, 68, 32, 28, None),
    ("Hearthglen Fields", 76, 18, 48, 30, None),
    ("The Thondroril", 152, 4, 28, 132, None),
    ("Pale Watch Gate", 78, 106, 18, 12, None),
]


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


#: the cave mouths (tools/handbuilt_plaguelands_caves.py MOUTHS): portal tile -> (sprite, w, h)
CAVES = {(146, 28): ("ent_wailing_maw", 8, 6)}

TREES = {   # Kyle's dead oaks lead; Northridge keeps its tall pines (it's a lumber camp); blight pines in the woods
    "big": [(PL + "pl_dead_oak.png", 9), (EK + "ek_pine_tall.png", 9), (EK + "ek_dead_oak.png", 9)],
    "mid": [(PL + "pl_dead_oak.png", 8), (UF + "dead_tree_bare.png", 7), (EK + "ek_pine_tall.png", 8)],
    "small": [(UF + "dead_tree_bare.png", 6), (PL + "pl_dead_oak.png", 6)],
    "woods": [(EK + "ek_pine_trio.png", 9), (PL + "pl_dead_oak.png", 9), (PL + "pl_blight_pine.png", 9)],
}

BLUEBELL_PATCHES = []          # cut timber and trampled fields
CORRUPT_PATCHES = [(128, 84, 7, 5)]                               # the cauldron's blight
BURNED_PATCHES = [(92, 44, 3, 2), (110, 44, 3, 2)]                # the pyres and the burned stumps
PAVED_PATCHES = [(100, 12, 7, 4), (92, 112, 5, 4)]
GRADE = (1.05, 1.14)        # (saturation, value): Kyle's ground sheet is lit already; a touch of lift


STP = "assets/tiles/stonetalon/props/"
ASP = "assets/tiles/aspen/props/"
SB = "assets/buildings/"


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The Scarlet Crusade's half of the Western Plaguelands, from Northridge's saws to "
                             "Hearthglen's walls, with the fourth cauldron burning at Gahrron's Withering.",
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
    ys, xs = np.mgrid[0:H, 0:W]                                           # Northridge has cut every tree it had
    L.free_mask &= STUMPS(xs + 0.5, ys + 0.5) < 0
    E.scatter_trees(L, TREES, seed=6201, spacing=7.6, scale=1.0)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


def sprinkle(L):
    import random
    rnd = random.Random(6203)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"thorn": 0, "rock": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["thorn"] < 34 and r < 0.020:
            n["thorn"] += bool(L.prop("ek_thorn_bush", x, y, 3, path_dir=EK, solid=False, nudge=0))
        elif n["rock"] < 18 and r < 0.030:
            n["rock"] += bool(L.prop("rock_outcrop_small", x, y, 4, path_dir=E.AP, solid=False, nudge=0))
    L.clutter = n


CHEST_SPOTS = [(30, 50), (52, 70), (118, 76), (140, 88), (84, 30), (116, 36), (70, 110), (122, 120), (26, 120),
               (150, 60)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


def dress(L):
    P = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=EK, **kw)
    Q = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=PL, **kw)      # Kyle's Plaguelands props
    BQ = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=PL, fraction=0.5, **kw)
    B = L.bld

    # ---- the Pale Watch's gate, off the King's Road (the town is behind it: tools/handbuilt_pale_watch.py)
    B("pf_gate", 80, 111, 8)
    Q("pf_banner", 86, 108, 5)
    Q("pf_banner", 86, 116, 5)
    P("ek_signpost", 100, 118, 4)

    # ---- Northridge Lumber Camp: the Crusade's saws
    B("ek_sawmill_shed", 36, 54, 7)
    B("sc_barracks", 50, 56, 7)
    Q("sc_war_tent", 30, 64, 5)
    Q("sc_supply_cart", 52, 66, 4)
    P("ek_scarlet_banner", 44, 52, 5)
    P("ek_scarlet_crates", 42, 66, 3)
    P("ek_farm_cart", 34, 68, 3)
    for (n, x, y, h) in (("st_logged_stump", 20, 58, 4), ("st_logged_stump", 26, 68, 3), ("asp_stump_burned", 46, 72, 3), ("st_logged_stump", 58, 66, 4),
                         ("st_logged_stump", 24, 54, 3), ("st_logged_stump", 58, 57, 3), ("asp_stump_burned", 18, 66, 3), ("st_logged_stump", 40, 70, 3),
                         ("st_log_deck", 28, 60, 4), ("st_log_deck", 48, 64, 4), ("st_log_sled", 56, 62, 4), ("st_logged_stump", 52, 72, 4)):
        L.prop(n, x, y, h, path_dir=(ASP if n.startswith("asp") else STP))

    # ---- Gahrron's Withering: the fourth cauldron
    BQ("pl_farmhouse_burned", 122, 76, 7)
    BQ("pl_barn_plagued", 138, 78, 7)
    Q("pl_cauldron_platform", 128, 86, 6)
    Q("pl_runoff_pool", 134, 88, 3, solid=False)
    Q("pl_corpse_sacks", 120, 88, 3)
    Q("pl_fence_broken", 116, 82, 3, solid=False)

    # ---- Hearthglen Fields: patrols and pyres below the walls
    for (x, y) in [(88, 32), (112, 32), (100, 42)]:
        Q("sc_war_tent", x, y, 5)
    for (x, y) in [(94, 24), (106, 24), (84, 40), (116, 40)]:
        P("ek_scarlet_banner", x, y, 5)
    Q("sc_pyre", 92, 44, 4)
    Q("sc_pyre", 110, 44, 4)
    B("mardenholde_tower", 124, 26, 9)           # a Scarlet watchtower on the eastern shoulder
    Q("sc_supply_cart", 120, 36, 4)

    # ---- Hearthglen's gate (the dungeon is its own map)
    B("hearthglen_gatehouse", 100, 14, 9, road_ok=True, nudge=0)

    # ---- what's stood along the lines: bone for the Scourge, sandbags for the Crusade, and nobody's in the middle
    for (x, y) in [(28, 105), (44, 104), (70, 104), (108, 103), (124, 102), (142, 101)]:
        Q("pl_bone_barricade", x, y, 4)
    for (x, y) in [(38, 106), (76, 106), (116, 105)]:
        Q("pl_scourge_banner", x, y, 5)
    Q("pl_meat_wagon", 60, 110, 4)
    Q("pl_corpse_sacks", 48, 110, 3)
    for (x, y) in [(24, 45), (46, 45), (58, 44), (84, 44), (118, 43), (134, 42), (148, 42)]:
        L.prop("mw_sandbag_wall", x, y, 3, path_dir=SB)
    for (x, y) in [(52, 46), (90, 46), (122, 40)]:
        P("ek_scarlet_banner", x, y, 5)
    for (x, y) in [(66, 86), (84, 68), (42, 82), (110, 68), (142, 90), (28, 88)]:
        Q("pl_dead_oak", x, y, 6)
    Q("pl_ruin_wall", 74, 90, 5)
    Q("pl_skull_pile", 104, 92, 3, solid=False)
    Q("pl_ghoul_pit", 46, 90, 3, solid=False)

    # ---- the crossing
    P("ek_signpost", 158, 66, 4)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_wpl_north():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/wpl_north_shape.png"
    L = build_layout()
    seen, walk, _ = E.reachable_report(L, START)
    print(f"placed={L.placed} trees={L.trees} sealed={L.sealed} walkable={walk} reachable={seen} skipped={len(L.skipped)}")
    for sk in L.skipped:
        if sk[0] not in ("ek_thorn_bush", "rock_outcrop_small"):
            print("  skipped", sk)
    SPEC.shape_preview(out, 4, portals=list(PORTALS) + list(LATER_PORTALS), npc=list(NPC_POSITIONS.values()), layout=L)
    print("wrote", out)
