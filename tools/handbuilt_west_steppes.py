"""
Hand-built Burning Steppes: the West Steppes (200x170), levels 54-57 (claude/badlands_gorge_steppes_brief.md).
Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

THE FIRE'S HALFWAY ACROSS. A line of burning grass runs right through the map from corner to corner. On one side it's gold and there are
tents and horses. On the other side it's black, and what the fire's uncovered is the herders' dead: nine great round barrows, ringed with
ditches and with long curved arms of stone laid out in front of them, the way they're laid on the real steppe. Three of the nine are open.

    The Ridge Road ........ north-east (150,14): down from Flame Crest's south gate                      54-55
    The Banners' Camp ..... north-west (52,40): the Nine Banners' main camp, Aigerim's tents             54-55
    The Golden Edge ....... the north: the grass that hasn't burned yet                                  54-55
    The Burn Line ......... corner to corner through (122,79), with gaps where it's burned itself out     55-56
    The Kurgan Field ...... west (30,112): the oldest barrows, still in the gold, and the one you can get
                            into (22,124)                                                                55-57
    The Black Grass ....... south (100,146): burned to the root                                          56-57
    The Blackrock Warcamp . south-east (164,124): the Blackrock orcs' camp below the mountain            56-57

HARD CONTRACTS (world/portal_manager.py): (150,2) Flame Crest, (198,60) the Scorch, (22,124) the Kurgan, (100,164) the Black Ordu.
The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/burning_steppes/baked_west"
NAME = "The West Steppes"
W, H = 200, 170
AS = "assets/tiles/aspen/props/"              # boulders, tussocks, willows, charred snags, the tauren camp kit
SN = "assets/tiles/southern_needles/props/"   # cairns, bones, stone piles
CE = "assets/tiles/cave_entrances/"
MU = "assets/tiles/mulgore/props/"            # the burnt felt tent
FE = "assets/tiles/feralas/props/"            # the ogre camp kit
DW = "assets/tiles/deadwind/props/"
BLD = "assets/buildings/"
MUL = "assets/tiles/mulgore/props/"

PORTALS = {(150, 2): "Flame Crest", (198, 60): "The Scorch", (22, 124): "The Kurgan", (100, 164): "The Black Ordu"}
ARRIVALS = [(150, 5), (195, 60), (25, 124), (100, 160)]
START = (150, 8)

LUSH = 0.0
PAVED_PATCHES = [(164, 120, 8, 5)]
BURNED_PATCHES = [(140, 76, 10, 6), (112, 96, 12, 6), (84, 120, 10, 6), (56, 136, 8, 5), (166, 60, 8, 5)]
CORRUPT_PATCHES = [(160, 120, 30, 24), (110, 140, 30, 20), (150, 84, 20, 14), (60, 150, 18, 12)]
BLUEBELL_PATCHES = [(30, 30, 10, 6), (110, 26, 12, 6)]
BELTS = []
WOODS = []

ROADS = {
    # down from Flame Crest, west along the golden edge to the Banners' camp
    "ridge":    ([(150, 1), (148, 16), (134, 28), (104, 36), (76, 41), (56, 40)], 3.2),
    # south-east across the burn line to the warcamp, and east to the Scorch
    "warpath":  ([(134, 28), (140, 50), (152, 64), (176, 62), (199, 60)], 3.0),
    "warcamp":  ([(152, 64), (158, 90), (165, 116)], 2.6),
    # south-west from the camp to the kurgans
    "kurgan":   ([(56, 40), (46, 64), (40, 88), (32, 108), (27, 120)], 2.6),
    # across the black grass, the old herding track
    "track":    ([(40, 88), (62, 112), (84, 130), (104, 140), (132, 142)], 2.4),
    # down off the track into the burned hollow, to the Tenth Banner's ordu (9 Dec 2026)
    "ordu":     ([(104, 140), (99, 152), (100, 162)], 2.2),
}
S = Shapes(W, H, seed=54)
LINE = [(214, 22), (192, 30), (172, 28), (156, 40), (142, 52), (128, 72), (112, 80), (96, 88), (82, 100), (70, 106), (58, 122), (46, 138), (28, 146), (-14, 160)]
BLACK = S.poly([(230, 10), *LINE, (-24, 200), (230, 200)], rough=2.4, seed=1)
FIRE = (S.stroke(LINE, (3, 3, 3, 3, 3.4, 3.4, 3, 3, 3.4, 3, 3, 3, 3, 3), rough=1.8, seed=2) - S.many([
    S.ell(140, 52, 7, 5), S.ell(122, 78, 7, 5), S.ell(60, 116, 7, 6), S.ell(88, 94, 5, 4), S.ell(180, 30, 6, 5), S.ell(38, 142, 6, 5)]))
#: the nine: (x, y, how big, which way its arms point, open)
KURGANS = [(18, 98, 6.5, 0, False), (40, 116, 6.0, 0, False), (46, 100, 5.0, 0, False), (20, 124, 0, 0, True), (76, 124, 8, 0, False), (100, 124, 7, 0, True),
           (122, 96, 6.5, 0, True), (132, 124, 7.5, 0, False), (68, 148, 7, 0, False)]
MOUNDS = [S.ell(x, y, r, r * 0.86, 0, 0.5, seed=10 + i) for i, (x, y, r, _a, _o) in enumerate(KURGANS) if r]
CAPS = S.many([S.ell(x, y - 0.5, r * 0.58, r * 0.46, 0, 0.4, seed=30 + i) for i, (x, y, r, _a, o) in enumerate(KURGANS) if r and not o])
PITS = S.many([S.ell(x, y, r * 0.50, r * 0.40, 0, 0.4, seed=40 + i) for i, (x, y, r, _a, o) in enumerate(KURGANS) if r and o])
DITCHES = S.many([S.ring(x, y, r + 2.2, 1.7, 0.2, seed=50 + i, squash=0.88) for i, (x, y, r, _a, _o) in enumerate(KURGANS) if r])
ARMS = S.many([S.stroke([(x - 2 * s, y + s * 0), (x + r + 9, y + s * (r + 3)), (x + r + 19, y + s * (r * 0.7 + 1))], (1.6, 1.5, 1.8), rough=0.2, seed=60 + i)
               for i, (x, y, r, s) in enumerate([(76, 124, 8, 1), (76, 124, 8, -1), (132, 124, 7.5, 1), (132, 124, 7.5, -1), (68, 148, 7, 1), (68, 148, 7, -1),
                                                 (122, 96, 6.5, 1), (122, 96, 6.5, -1), (18, 98, 6.5, 1), (100, 124, 7, -1)])])
RIVERS = [([(-4, 26), (18, 22), (34, 12), (58, 14), (80, 20), (98, 14), (112, -6)], 3.0, 0.7)]
FORDS = [(58, 15, 5.0), (90, 18, 5.0)]
LAKES = {"salt": [(148, 104, 7, 4, 0.1, 0.4), (40, 160, 8, 4, 0.3, 1.4)]}
DEEP_SHRINK = {"salt": 2.0}
RIM = S.outside(S.poly([(-20, -20), (112, -20), (124, 6), (138, 8), (139, -20), (162, -20), (164, 10), (182, 12), (196, 22), (192, 44), (220, 50), (220, 72), (192, 76),
                        (196, 100), (190, 126), (196, 146), (180, 156), (156, 160), (136, 154), (118, 160), (112, 176), (88, 176), (84, 162), (66, 166), (46, 172),
                        (20, 166), (8, 150), (12, 134), (4, 116), (8, 96), (3, 72), (9, 52), (-20, 44)], rough=2.4, seed=70))
CRAGS = S.many([S.ell(184, 142, 9, 7, 0, 1.4, seed=71), S.ell(186, 92, 6, 9, 0, 1.4, seed=72), S.ell(148, 142, 6, 5, 0, 1.2, seed=73), S.ell(86, 58, 6, 4, 10, 1.2, seed=74),
                S.ell(20, 62, 7, 6, 0, 1.4, seed=75), S.ell(112, 54, 5, 4, 0, 1.1, seed=76), S.ell(172, 44, 5, 4, 0, 1.0, seed=77)])
CLEARINGS = [(52, 38, 14, 10), (30, 112, 14, 11), (164, 124, 14, 10)]
HIDDEN_DOOR = (8, 8)
GAPS = [("ell", 150, 2, 6, 6), ("ell", 198, 60, 6, 6), ("ell", 24, 124, 5, 4), ("ell", 100, 162, 6, 6), ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5)]
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, clearings=CLEARINGS, gaps=GAPS, fords=FORDS, rock=RIM + CRAGS + CAPS, chasm=PITS)
dress_module(globals(), SPEC, sunk=[(m, -1.5) for m in MOUNDS] + [(DITCHES, 1.0)], chasm_d=3.0, dark=0.9, deep_col=(10, 8, 8), rock_h=1.6,
             ground=[("burnt", ("aspen/materials/asp_char_ground.png", 0.92), BLACK, 1.5, 2.0),
                     ("ashy", "aspen/materials/asp_ash_patch.png", S.ell(108, 132, 48, 26, 0, 6, seed=80) & BLACK, 0.8, 9.0),
                     ("turf", ("aspen/materials/asp_turf_grazed.png", 0.92), S.many(MOUNDS), 1.5, 1.0),
                     ("ditch", ("aspen/materials/asp_dry_dirt.png", 0.70), DITCHES, 1.7, 0.5),
                     ("arm", ("aspen/materials/asp_granite.png", 1.18), ARMS - S.many(MOUNDS), 2.0, 0.4)],
             glows=[(FIRE, (255, 130, 40), 5.5, 0.66), (PITS.grow(-0.4), (90, 190, 220), 3.0, 0.16)])


def plaza_field(P, wp):
    """The warcamp's trodden ground."""
    return P.blob(164, 120, 8, 5, 0.6, wp)


def satyr_field(P, wp):
    """Grazed ground round the Banners' camp, and the kurgans' bare earth."""
    return np.maximum(P.blob(52, 42, 14, 9, 0.6, wp), P.blob(30, 116, 10, 7, 0.6, wp))


#: the people out in the west: the Nine Banners' leader and their quartermaster are at their main camp

NPC_POSITIONS = {
    "ws_aigerim": (48, 36),            # Aigerim, who leads the Nine Banners
    "ws_banners_quartermaster": (60, 44),   # the Nine Banners' quartermaster
    "ws_banners_shaman": (40, 46),     # a herders' shaman by the cairn
    "ws_burn_rider": (126, 70),        # a rider watching the burn line
    "ws_kurgan_keeper": (44, 110),     # an old woman who tends the kurgans
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(22, 124): ("ent_burial_barrow", 8, 6), (100, 164): ("ent_black_ordu", 8, 7)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Golden Edge", 0, 0, 200, 170, "The West Steppes"),
    ("The Ridge Road", 126, 0, 74, 34, None),
    ("The Banners' Camp", 26, 22, 52, 34, None),
    ("The Burn Line", 84, 56, 80, 50, None),
    ("The Kurgan Field", 0, 90, 60, 54, None),
    ("The Black Grass", 60, 112, 84, 58, None),
    ("The Blackrock Warcamp", 144, 90, 56, 80, None),
]

TREES = {   # a steppe: granite boulders, tussocks, a willow by the water, charred snags where it burned
    "big":   [(AS + "asp_boulder_lichen.png", 5), (AS + "asp_willow_thicket.png", 4)],
    "mid":   [(AS + "asp_boulder.png", 3), (AS + "asp_boulder_split.png", 3)],
    "small": [(AS + "asp_grass_tussock.png", 2), (AS + "asp_dead_scrub.png", 2)],
    "woods": [(AS + "asp_boulder_lichen.png", 5)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Gold in the north, black in the south, and a line of fire walking between them. The "
                             "mountain stands over all of it, smoking.",
                             "Eastern Kingdoms - The Burning Steppes", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    burn(L)
    E.build_free_mask(L, NPC_POSITIONS.values())
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    open_ground(L)
    E.scatter_trees(L, TREES, seed=7711, spacing=13.0, grove_keep=0.15)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


NO_TREES = [(100, 158, 10, 8), (52, 40, 16, 11), (164, 120, 16, 11), (30, 116, 12, 9), (150, 8, 8, 6), (194, 60, 8, 6)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Ground clutter: tussocks, wildflowers, the odd skull, stone piles; charred stumps in the burn."""
    import random
    rnd = random.Random(7713)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"tussock": 0, "flowers": 0, "skull": 0, "pile": 0, "stump": 0}
    burn = []
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        burnt = bool(BLACK(np.array([x + 0.5]), np.array([y + 0.5]))[0] > 2)
        if burnt:
            if n["stump"] < 10 and r < 0.05:
                n["stump"] += bool(L.prop("asp_stump_burned", x, y, 2, path_dir=AS, solid=False, nudge=0))
            continue
        if n["tussock"] < 18 and r < 0.014:
            n["tussock"] += bool(L.prop("asp_grass_tussock", x, y, 2, path_dir=AS, solid=False, nudge=0))
        elif n["flowers"] < 8 and r < 0.020:
            n["flowers"] += bool(L.prop("asp_wildflowers", x, y, 2, path_dir=AS, solid=False, nudge=0))
        elif n["skull"] < 5 and r < 0.024:
            n["skull"] += bool(L.prop("asp_elk_skull", x, y, 2, path_dir=AS, solid=False, nudge=0))
        elif n["pile"] < 8 and r < 0.030:
            n["pile"] += bool(L.prop("sn_stone_pile", x, y, 2, path_dir=SN, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (20, 60), (86, 30), (176, 20), (190, 90), (176, 156), (140, 150), (90, 160), (16, 160), (100, 80),
    (64, 96), (130, 120), (36, 140),
]


def chests(L):
    z = L.z
    for (x, y) in CHEST_SPOTS:
        best = min(((dx * dx + dy * dy, x + dx, y + dy) for dx in range(-6, 7) for dy in range(-6, 7)
                    if z.is_walkable(x + dx, y + dy) and z.collision_layer[y + dy][x + dx] is None),
                   default=None)
        if best:
            L.chest(best[1], best[2])


NB = "assets/tiles/burning_steppes/props/"          # the Nine Banners' camp kit (Kyle's SB2, 9 Dec 2026)

def dress(L):
    A = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=AS, **kw)       # noqa: E731
    S = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=SN, **kw)       # noqa: E731
    M = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=MU, **kw)       # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)      # noqa: E731
    D = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DW, **kw)       # noqa: E731

    A("asp_boulder_lichen", HIDDEN_DOOR[0] + 3, HIDDEN_DOOR[1] + 4, 5, solid="core", nudge=0)
    # ---- the Nine Banners' main camp (Kyle's SB2): the gers, the nine standards, Aigerim's eagle perch, the
    # horse corral, the felt rack, a cart and the ovoo
    N = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=NB, **kw)       # noqa: E731
    N("nb_ger_large", 44, 28, 8, solid="core")
    N("nb_ger_small", 62, 32, 5, solid="core")
    N("nb_ger_small", 32, 40, 5, solid="core")
    N("nb_nine_banners", 56, 22, 7, solid="core")
    N("nb_eagle_perch", 52, 34, 4, solid="core")
    A("tau_cook_fire", 52, 44, 2, solid="core")
    N("nb_felt_rack", 66, 48, 4, solid="core")
    N("nb_corral", 72, 40, 5, solid="core")
    N("nb_cart", 26, 52, 4, solid="core")
    N("nb_ovoo", 38, 52, 5, solid="core")
    # ---- the kurgans: burial mounds and their stone guardians
    L.prop("mu_rr_standing_stone", 33, 104, 5, path_dir=MUL, solid="core")
    L.prop("mu_rr_standing_stone", 26, 108, 5, path_dir=MUL, solid="core")
    L.prop("mu_rr_standing_stone", 40, 122, 4, path_dir=MUL, solid="core")
    D("dw_graves", 14, 116, 4, solid="core")
    # ---- the burn line: charred snags, ash
    A("asp_snag_charred", 140, 70, 6, solid="core")
    A("asp_snag_charred", 112, 92, 6, solid="core")
    A("asp_snag_charred", 86, 116, 5, solid="core")
    D("dw_ember_ash", 150, 82, 3, solid=False)
    # ---- the Blackrock warcamp: the war tent, the fighting pit, a palisade, banners
    B("command_war_tent", 170, 114, 9, solid="core")
    B("orc_fighting_pit", 154, 128, 8, solid="core")
    B("bd_palisade_section", 176, 128, 7, solid="core")
    L.prop("war_banner", 160, 112, 5, path_dir="assets/tiles/orgrimmar/props/", solid="core")
    D("dw_bone_heap", 180, 108, 3, solid="core")
    # ---- the road under the mountain: a cairn
    S("sn_cairn", 186, 58, 3, solid="core")


def burn(L):
    """The flames, along the fire's own line, wherever it hasn't burned itself out."""
    from tools.terrain_painter import Painter
    pts, k = Painter.spline(LINE), 0
    for i in range(0, len(pts), 11):
        x, y = float(pts[i][0]), float(pts[i][1])
        if 3 < x < W - 3 and 6 < y < H - 2 and FIRE(np.array([x]), np.array([y]))[0] > 0.2 and SPEC.road_dist(np.array([x]), np.array([y]))[0] < -2.5:
            L.deco("bs_grass_fire_" + "abc"[k % 3], int(x), int(y) + 1, 3 + k % 2, path_dir="assets/tiles/burning_steppes/props/")
            k += 1


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_west_steppes():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
