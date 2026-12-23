"""
Hand-built East Eastern Plaguelands (170x150), level 56-60. docs/plaguelands_design.md, redrawn 22 Dec 2026 (docs/zone_rebuild.md).

THE SCAR GOES ALL THE WAY THROUGH. The gash that used to be a hole in the middle of the map runs from the mountains to the sea now, and
there's a giant lying in it, on his back, ribs sticking up over the edges higher than a house. The Scourge has been digging him out for
years (that's what the Bone Mines are for). Everything west of him is lost. Everything east of him is Light's Hope's and Tyr's Hand's, and
there are three ways over.

THE PURE 60 RULE: this map runs to 60 but starts at 56, so it is NOT pure 60. Nothing post-game grows or drops here.

    West gate ............ (3,80): from West EPL
    Crown Guard Tower .... the old tower on the road (52,78), empty: its camp moved into Light's Hope (Kyle, 16 Nov 2026:
                           "Also fold Crown Guard Camp into Lights Hope")
    Darrowshire .......... the ghost village in the south-west (34,124), a pale mist lying on it that doesn't lift
    Blackwood Lake ....... (80,46), black water with drowned pines round it
    The Pestilent Scar ... north to south through (118,58), a giant's ribs over it
    The Bone Mines ....... their mouth is on the west lip (106,60), level with his chest
    Light's Hope Chapel .. the Argent Dawn's town, its own map (tools/handbuilt_lights_hope.py); its gate is at (128,72), at the
                           east end of the great bridge
    Tyr's Hand ........... the Scarlet fortress town, alone on its headland in the south-east (134,128)
    Quel'Lithien Lodge ... the elves' lodge in the north (92,16), in the last living pines
    Zul'Mashar ........... the troll ruins in the far north-east (148,22), on their own steps

The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/plaguelands/baked_epl_east"
EK = "assets/tiles/eastern_kingdoms/props/"
UF = "assets/tiles/undead_farmland/props/"
HF = "assets/tiles/haunted_forest/props/"
CI = "assets/tiles/cursed_isle/props/"
PL = "assets/tiles/plaguelands/props/"
W, H = 170, 150
NAME = "Eastern Plaguelands East"

PORTALS = {(3, 80): "Eastern Plaguelands West", (106, 60): "The Bone Mines", (128, 72): "Light's Hope Chapel"}
ARRIVALS = [(7, 80), (106, 58), (128, 75)]
LATER_PORTALS = {}
START = (12, 80)

S = Shapes(W, H, seed=56)
SCAR = S.stroke([(122, -10), (121, 12), (118, 30), (121, 46), (119, 62), (113, 76), (104, 92), (99, 108), (103, 126), (99, 146), (98, 160)],
                (10, 13, 16, 15, 17, 14, 13, 14, 13, 17, 26), rough=2.0, seed=1)
CRACKS = S.many([S.stroke(p, w, rough=0.8, seed=2 + i) for i, (p, w) in enumerate([
    ([(104, 92), (90, 98), (78, 96), (70, 102)], (8, 5, 3, 1)), ([(100, 110), (86, 116), (80, 126)], (7, 4, 1)),
    ([(118, 34), (104, 36), (98, 30)], (8, 4, 1)), ([(120, 46), (134, 50), (140, 58), (150, 58)], (8, 5, 3, 1)),
    ([(104, 116), (114, 110), (118, 100)], (7, 4, 1))])])
#: the great bridge below Light's Hope, the elves' way in the north, and a tree somebody dropped across in the south
BRIDGES = S.many([S.stroke([(94, 83), (124, 85)], 6.0, smooth=False), S.stroke([(104, 22), (136, 22)], 5.6, smooth=False),
                  S.stroke([(86, 122), (118, 120)], 5.6, smooth=False), S.stroke([(80, 92), (82, 106)], 5.6, smooth=False),
                  S.stroke([(98, 38), (110, 32)], 5.4, smooth=False)])
SEA = S.outside(S.poly([(-20, 66), (8, 56), (4, 34), (14, 18), (20, -10), (166, -10), (162, 8), (166, 26), (158, 40), (162, 54), (152, 70),
                        (156, 88), (146, 100), (152, 112), (160, 120), (158, 134), (146, 142), (128, 144), (114, 136), (112, 124), (106, 134),
                        (92, 138), (74, 134), (60, 142), (40, 144), (22, 138), (12, 124), (18, 108), (8, 96), (-20, 94)], rough=2.4, seed=11))
LAKE = S.poly([(68, 40), (76, 34), (88, 36), (92, 44), (84, 50), (74, 52), (66, 48)], rough=1.6, smooth=True, seed=12)
HILLS = S.many([S.poly([(20, -10), (84, -10), (78, 6), (66, 12), (56, 22), (40, 26), (30, 40), (18, 46), (-20, 44), (-20, -10)], 2.4, seed=13),
                S.poly([(100, -10), (190, -10), (190, 5), (166, 5), (140, 7), (128, 12), (112, 9)], 1.8, seed=14),
                S.ell(66, 108, 7, 6, 20, 1.6, seed=15), S.ell(146, 74, 6, 8, 0, 1.6, seed=16), S.ell(34, 96, 7, 5, 0, 1.6, seed=17)])

ROADS = {
    # the road east from the west gate, past Crown Guard, over the Scar to Light's Hope
    "east":       ([(2, 80), (20, 80), (40, 78), (52, 78), (72, 82), (96, 83), (120, 85), (130, 86)], 3.6),
    # south from Light's Hope down to Tyr's Hand on its headland
    "tyr":        ([(130, 86), (136, 98), (128, 110), (131, 118), (134, 126)], 3.0),
    # south-west from Crown Guard to Darrowshire, and along the coast to the fallen tree
    "darrowshire": ([(52, 78), (46, 96), (42, 112), (34, 124)], 2.6),
    "coast":      ([(42, 118), (58, 128), (74, 126), (88, 122), (114, 120), (128, 116)], 2.4),
    # north from Crown Guard past Blackwood Lake to Quel'Lithien, then over to Zul'Mashar
    "north":      ([(52, 78), (58, 62), (62, 44), (74, 28), (88, 22), (92, 16)], 2.6),
    "zulmashar":  ([(90, 22), (106, 22), (134, 22), (148, 22)], 2.6),
    "mines":      ([(86, 82), (94, 70), (104, 63)], 2.4),
    # the spur up to Light's Hope's gate
    "lights_hope": ([(128, 86), (128, 79), (128, 72)], 3.0),
}
CLEARINGS = [
    (12, 80, 8, 6), (52, 78, 12, 9), (34, 124, 13, 10), (128, 86, 14, 10), (134, 126, 16, 11), (92, 16, 11, 7), (148, 22, 12, 9), (104, 60, 7, 6),
]
GAPS = [
    ("ell", 3, 80, 7, 6), ("ell", 128, 74, 5, 5), ("ell", 52, 78, 10, 7), ("ell", 34, 124, 11, 8), ("ell", 128, 86, 12, 8),
    ("ell", 134, 126, 13, 9), ("ell", 92, 16, 9, 6), ("ell", 148, 22, 10, 7), ("ell", 104, 60, 6, 6),
]
PINES = S.many([S.poly([(76, 10), (84, 6), (86, 22), (76, 28), (68, 24)], 1.6, seed=20), S.poly([(98, 8), (108, 10), (106, 18), (99, 17)], 1.2, seed=21),
                S.poly([(92, 48), (100, 44), (100, 54), (94, 58)], 1.4, seed=22), S.poly([(60, 34), (66, 30), (66, 40), (61, 46)], 1.2, seed=23),
                S.poly([(16, 60), (30, 56), (34, 66), (22, 70)], 2, seed=24), S.poly([(140, 34), (152, 36), (150, 48), (142, 46)], 1.6, seed=25),
                S.poly([(56, 112), (62, 118), (58, 122), (52, 120)], 1.2, seed=26)])
SPEC = ZoneSpec(NAME, W, H, ROADS, clearings=CLEARINGS, gaps=GAPS, rock=HILLS, chasm=(SCAR - SEA) + CRACKS, bridges=BRIDGES,
                water=SEA + LAKE, water_deep=2.6, wood=PINES)
SHIRE = S.ell(34, 124, 19, 14, 0, 2.4, seed=30)
STEPS = [S.ell(148, 21, 17, 13, 0, 0.6, seed=31), S.ell(149, 19, 11, 8, 0, 0.6, seed=32)]
HEAD = S.poly([(112, 112), (152, 110), (164, 122), (160, 138), (128, 146), (110, 138)], 2, seed=33)
HOPE = S.ell(130, 84, 20, 13, 0, 3, seed=34)
ELVES = S.ell(91, 16, 18, 13, 0, 3, seed=35)
dress_module(globals(), SPEC, sunk=[(STEPS[0], -1.6), (STEPS[1], -1.6), (HEAD, -0.8)], chasm_d=7.0, dark=0.93, deep_col=(6, 5, 12),
             haze=(SHIRE.grow(-3), (150, 176, 205), 0.30),
             ground=[("ash", "plaguelands/ground/pl_scourge_cracked.png", (SCAR + CRACKS).grow(3.0), 1.0, 3.0),
                     ("ghost", "plaguelands/ground/pl_ash_soil.png", SHIRE, 0.95, 5.0),
                     ("steps", "plaguelands/ground/pl_mossy_flag.png", STEPS[0], 0.95, 1.6),
                     ("tyr", "plaguelands/ground/pl_hearthglen_cobble.png", S.ell(134, 127, 19, 11, 0, 2, seed=36), 0.95, 2.5),
                     ("hope", "plaguelands/ground/pl_wpl_grass.png", HOPE, 0.95, 6.0),
                     ("elf", "plaguelands/ground/pl_dead_clover.png", ELVES, 0.95, 6.0),
                     ("coast", "plaguelands/ground/pl_pebble_beach.png", SEA.grow(4.0) - HEAD, 0.85, 3.0)],
             glows=[(S.stroke([(121, 12), (118, 30), (121, 46), (119, 62), (113, 76), (104, 92), (99, 108), (103, 126)], 2.0, seed=40), (120, 70, 235), 7.0, 0.30),
                    (SHIRE.grow(-7), (120, 170, 255), 9.0, 0.16)])

NPC_POSITIONS = {
    # Light's Hope's people and Crown Guard's are in Light's Hope's own map now (tools/handbuilt_lights_hope.py)
    "epl_ds_pamela": (30, 127),
}

SUBZONES = [
    ("Crown Guard Tower", 44, 66, 18, 16, None),
    ("Darrowshire", 18, 110, 34, 28, None),
    ("Blackwood Lake", 72, 44, 26, 22, None),
    ("Light's Hope Gate", 120, 68, 16, 12, None),
    ("Tyr's Hand", 114, 112, 42, 28, None),
    ("Quel'Lithien Lodge", 78, 6, 28, 20, None),
    ("Zul'Mashar", 132, 8, 36, 28, None),
    ("The Pestilent Scar", 98, 50, 24, 22, None),
]


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


#: the cave mouths (tools/handbuilt_plaguelands_caves.py MOUTHS): portal tile -> (sprite, w, h)
CAVES = {(106, 60): ("ent_collapsed_mine", 8, 6)}

TREES = {   # Kyle's Plaguelands trees; Quel'Lithien's pines in the north woods
    "big": [(PL + "pl_dead_oak.png", 9), (PL + "pl_blight_pine.png", 9), (EK + "ek_pine_tall.png", 9)],
    "mid": [(PL + "pl_dead_oak.png", 8), (UF + "dead_tree_bare.png", 7), (PL + "pl_blight_pine.png", 8)],
    "small": [(UF + "dead_tree_bare.png", 6), (PL + "pl_blight_pine.png", 7)],
    "woods": [(PL + "pl_blight_pine.png", 9), (EK + "ek_pine_trio.png", 9), (PL + "pl_dead_oak.png", 9)],
}

BLUEBELL_PATCHES = [(34, 124, 10, 7)]
CORRUPT_PATCHES = []
BURNED_PATCHES = [(34, 124, 6, 4)]
PAVED_PATCHES = [(128, 86, 8, 6), (134, 126, 12, 8), (52, 78, 5, 4)]
GRADE = (1.08, 1.20)


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The Argent Dawn's chapel at Light's Hope, the Scarlet fortress of Tyr's Hand on the "
                             "coast, Darrowshire's ghosts, and the far north-east where the trolls and elves held out.",
                             "Eastern Kingdoms - Lordaeron", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, NPC_POSITIONS.values())
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    E.scatter_trees(L, TREES, seed=6401, spacing=7.6, scale=1.0)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


def sprinkle(L):
    import random
    rnd = random.Random(6403)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"thorn": 0, "rock": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["thorn"] < 30 and r < 0.020:
            n["thorn"] += bool(L.prop("ek_thorn_bush", x, y, 3, path_dir=EK, solid=False, nudge=0))
        elif n["rock"] < 18 and r < 0.030:
            n["rock"] += bool(L.prop("rock_outcrop_small", x, y, 4, path_dir=E.AP, solid=False, nudge=0))
    L.clutter = n


CHEST_SPOTS = [(26, 136), (48, 112), (70, 40), (100, 30), (150, 36), (150, 76), (110, 100), (160, 120),
               (90, 70), (24, 60)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


def dress(L):
    P = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=EK, **kw)
    Q = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=PL, **kw)      # Kyle's Plaguelands props
    BQ = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=PL, fraction=0.5, **kw)
    B = L.bld

    # ---- Crown Guard Tower: empty now, a landmark on the road
    B("crown_guard_tower", 52, 70, 10)
    P("ek_signpost", 58, 86, 4)
    P("ek_ruin_wall", 44, 76, 4)

    # ---- Light's Hope's gate, up the spur (the town is behind it: tools/handbuilt_lights_hope.py)
    B("ek_gatehouse", 128, 71, 9)
    P("ek_angel_statue", 136, 80, 6)
    P("ek_signpost", 122, 88, 4)

    # ---- Tyr's Hand: the Scarlet fortress town
    B("sc_courtyard_gate", 130, 116, 8, road_ok=True)
    B("tyr_town_hall", 136, 128, 8)
    B("tyr_abbey", 122, 126, 8)
    B("sc_town_house", 144, 124, 7)
    B("sc_bell_tower", 128, 136, 8)
    B("tyr_harbour_tower", 150, 134, 9)
    B("tyr_dock_warehouse", 142, 140, 6, shore_ok=True, nudge=5)
    B("sc_stable", 116, 136, 6)
    for (x, y) in [(120, 118), (146, 118)]:
        P("ek_scarlet_banner", x, y, 5)
    Q("sc_war_tent", 154, 124, 5)

    # ---- Darrowshire: the ghost village
    BQ("pl_farmhouse_burned", 26, 118, 7)
    BQ("pl_ruin_wall", 40, 118, 6)
    BQ("pl_barn_plagued", 30, 132, 7)
    Q("pl_darrowshire_doll", 34, 124, 3, solid=False)
    Q("pl_stall_burned", 42, 128, 4)
    P("ek_cemetery_fence", 44, 134, 3, solid=False)

    # ---- Quel'Lithien Lodge
    B("ek_cottage_medium", 92, 12, 7)
    Q("ql_lantern_post", 98, 18, 5)
    Q("ql_lantern_post", 86, 18, 5)
    P("ek_pine_trio", 82, 22, 8)

    # ---- Zul'Mashar: troll ruins
    BQ("zm_ruin_block", 142, 18, 6)
    BQ("zm_ruin_block", 154, 24, 6)
    P("ek_ruin_wall", 148, 30, 4)
    P("ek_cross_crows", 136, 26, 4)

    # ---- the giant in the Scar, head to the north: nobody walks in there, so he's only to be looked at
    for (n, x, y, h) in (("skull", 121, 17, 17), ("ribs_a", 119, 36, 9), ("ribs_a", 120, 43, 10), ("ribs_b", 121, 53, 14), ("ribs_c", 119, 62, 15),
                         ("ribs_c", 117, 70, 14), ("ribs_c", 111, 79, 13), ("hand", 101, 112, 16)):
        L.deco("pl_giant_" + n, x, y, h, path_dir=PL)

    # ---- the Pestilent Scar
    Q("pl_cauldron_dead", 98, 66, 4)
    Q("pl_ghoul_pit", 98, 56, 3, solid=False)
    Q("pl_necro_obelisk", 101, 52, 6)
    Q("pl_skull_pile", 110, 66, 3, solid=False)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_epl_east():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/epl_east_shape.png"
    L = build_layout()
    seen, walk, _ = E.reachable_report(L, START)
    print(f"placed={L.placed} trees={L.trees} sealed={L.sealed} walkable={walk} reachable={seen} skipped={len(L.skipped)}")
    for sk in L.skipped:
        if sk[0] not in ("ek_thorn_bush", "rock_outcrop_small"):
            print("  skipped", sk)
    SPEC.shape_preview(out, 4, portals=list(PORTALS) + list(LATER_PORTALS), npc=list(NPC_POSITIONS.values()), layout=L)
    print("wrote", out)
