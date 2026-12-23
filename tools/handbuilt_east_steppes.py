"""
Hand-built Burning Steppes: the East Steppes (200x170), levels 51-54 (claude/badlands_gorge_steppes_brief.md).
Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

THERE'S A HORSE CUT IN THE GRASS, and it's a hundred and thirty paces long. The graft is a real steppe, Mongolian and Kazakh, and the real
one has pictures like this on it, too big for anyone standing on them to see. The Nine Banners' grandmothers cut this one down to the white
clay, every family scrapes a length of it clean each spring, and the dragons haven't managed to burn it off yet. Walk it and you'll think
it's a road. Look at your map and it's running.

    The Cauldron Road ..... west (24,64): in from the Searing Gorge's Cauldron                       51-52
    The First Camp ........ east middle (154,86): the Nine Banners' first camp, by the horse's haunch 51-52
    The Grass Sea ......... everywhere else: the open steppe and the braided river                   51-53
    The Kopjes ............ south-west (30,130): granite outcrops in the grass                       52-53
    The Smoke Line ........ south-east (164,126): where the grass is burning, a heel's length off it 52-53
    Dreadmaul Rock ........ north-east (170,32): the ogres' rock, and their den under it (168,20)    52-54
    The Altar of Storms ... north (100,26): the ogres' standing stones, on their own hill            53-54
    The Ridge Road ........ south (110,146): up onto the ridge to Flame Crest                        53-54

HARD CONTRACTS (world/portal_manager.py): (2,64) the Cauldron, (110,168) Flame Crest, (168,20) the Dreadmaul Den.
The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/burning_steppes/baked_east"
NAME = "The East Steppes"
W, H = 200, 170
AS = "assets/tiles/aspen/props/"              # boulders, tussocks, willows, charred snags, the tauren camp kit
SN = "assets/tiles/southern_needles/props/"   # cairns, bones, stone piles
CE = "assets/tiles/cave_entrances/"
MU = "assets/tiles/mulgore/props/"            # the burnt felt tent
FE = "assets/tiles/feralas/props/"            # the ogre camp kit
DW = "assets/tiles/deadwind/props/"

PORTALS = {(2, 64): "The Cauldron", (110, 168): "Flame Crest", (168, 20): "The Dreadmaul Den"}
ARRIVALS = [(5, 64), (110, 165), (168, 23)]
START = (8, 64)

LUSH = 0.0
PAVED_PATCHES = [(100, 26, 6, 4)]
BURNED_PATCHES = [(168, 128, 14, 8), (186, 112, 6, 8)]
CORRUPT_PATCHES = [(164, 126, 34, 20), (92, 130, 14, 9), (190, 110, 10, 18), (142, 146, 14, 8)]
BLUEBELL_PATCHES = [(40, 96, 14, 8), (130, 58, 10, 6), (84, 52, 10, 6)]
BELTS = []
WOODS = []

ROADS = {
    # in from the Cauldron, over the river, under the horse's chin and between its legs, up the ridge to Flame Crest
    "cauldron": ([(1, 64), (24, 65), (44, 74), (60, 88), (78, 104), (96, 116), (108, 128), (110, 146), (110, 169)], 3.2),
    # north from the river to the Altar of Storms
    "altar":    ([(44, 74), (56, 58), (72, 40), (88, 32), (100, 30)], 2.6),
    # east along the horse's belly to the first camp, and north to Dreadmaul Rock
    "east":     ([(96, 116), (116, 106), (132, 98), (152, 88), (172, 78), (178, 58), (170, 40), (168, 24)], 2.8),
}
S = Shapes(W, H, seed=51)
#: the horse, nose to the west, at a full gallop. Long single strokes and nothing drawn that didn't need to be
HORSE = S.many([
    S.stroke([(190, 50), (180, 48), (170, 56), (158, 64), (144, 70), (128, 72), (110, 70), (96, 63), (85, 53), (76, 45)], (1.6, 4, 5, 6, 9.5, 10, 9, 8, 7, 6), rough=0.35, seed=1),
    S.stroke([(77, 45), (69, 48), (61, 53), (54, 60)], (6.4, 6, 4.4, 2.6), rough=0.3, seed=2),                       # the head
    S.stroke([(76, 46), (79, 37)], (3.4, 1.2), rough=0.2, seed=3), S.stroke([(72, 46), (73, 38)], (3, 1.2), rough=0.2, seed=4),
    S.stroke([(104, 71), (92, 80), (78, 84), (64, 80), (56, 72)], (8, 5.4, 4, 3.2, 2), rough=0.3, seed=5),            # forelegs, out in front
    S.stroke([(108, 72), (100, 86), (88, 95), (74, 97)], (8, 5, 3.8, 2), rough=0.3, seed=6),
    S.stroke([(146, 70), (148, 84), (140, 97), (146, 109), (158, 114)], (9, 6, 4.4, 3.4, 2), rough=0.3, seed=7),      # hind legs, just left the ground
    S.stroke([(152, 68), (164, 78), (166, 92), (177, 103), (189, 104)], (8.4, 5.6, 4.2, 3.4, 2), rough=0.3, seed=8),
    S.stroke([(92, 58), (100, 52), (108, 53)], (3.2, 2, 1), rough=0.2, seed=9), S.stroke([(86, 52), (93, 44), (101, 44)], (3.2, 2, 1), rough=0.2, seed=10),
    S.stroke([(100, 64), (108, 60), (116, 62)], (3, 2, 1), rough=0.2, seed=11)]) - S.ell(68.5, 50, 1.3, 1.1)          # the mane, and one eye
#: the braided river down the west side, splitting round gravel bars
RIVERS = [([(34, -4), (38, 22), (30, 46), (30, 70), (22, 96), (26, 122), (14, 146), (12, 176)], 3.0, 0.7),
          ([(36, 30), (46, 48), (42, 70), (34, 88), (24, 100)], 2.2, 0.0), ([(28, 60), (18, 74), (20, 90)], 1.8, 0.0),
          ([(24, 116), (36, 134), (30, 152), (14, 160)], 2.0, 0.0)]
FORDS = [(30, 67, 6.0), (42, 73, 5.0), (26, 120, 5.0), (24, 98, 5.0)]
LAKES = {"salt": [(62, 142, 12, 6, 0.2, 0.4), (182, 146, 7, 4, 0.0, 1.0), (134, 40, 9, 4, 0.3, 2.0)]}
DEEP_SHRINK = {"salt": 2.2}
KOPJES = S.many([S.ell(x, y, r, r * 0.8, a, 1.3, seed=20 + i) for i, (x, y, r, a) in enumerate(
    [(48, 118, 6, 0), (20, 134, 5, 20), (44, 150, 6, 0), (54, 128, 3.4, 0), (8, 108, 5, 0), (38, 160, 4, 0), (70, 160, 5, 0)])])
RIM = S.outside(S.poly([(-20, 48), (6, 44), (3, 20), (14, 6), (36, -10), (60, 6), (86, 4), (112, 6), (130, 10), (146, 5), (172, 4), (194, 10), (190, 34), (198, 56),
                        (194, 84), (199, 110), (196, 134), (199, 166), (180, 169), (160, 158), (138, 162), (124, 154), (122, 190), (98, 190), (97, 156),
                        (84, 166), (60, 168), (40, 190), (-20, 190)], rough=2.2, seed=30))
MOUND = S.ell(100, 27, 18, 12, 0, 1.0, seed=31)
ROCK = S.many([S.ell(184, 24, 10, 12, 0, 1.6, seed=32), S.ell(156, 14, 7, 7, 0, 1.4, seed=33), S.ell(188, 48, 6, 8, 0, 1.4, seed=34)])
CLEARINGS = [(154, 86, 12, 8), (100, 26, 12, 8), (168, 32, 12, 9)]
HIDDEN_DOOR = (192, 164)
GAPS = [("ell", 2, 64, 6, 6), ("ell", 110, 168, 6, 6), ("ell", 168, 24, 6, 6), ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5)]
#: the fire, and what it's left behind it
BURNT = S.poly([(150, 118), (166, 112), (184, 116), (210, 108), (210, 160), (186, 156), (170, 146), (156, 144), (144, 134)], 3.0, seed=35)
FIRE = S.stroke([(210, 106), (184, 115), (166, 111), (150, 117), (143, 133), (156, 145), (170, 147)], (2.4, 2.2, 2.4, 2.2, 2.4, 2.0, 1), rough=1.0, seed=36)
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, clearings=CLEARINGS, gaps=GAPS, fords=FORDS, rock=RIM + KOPJES + ROCK)
dress_module(globals(), SPEC, sunk=[(HORSE, 0.9), (MOUND, -1.8)],
             ground=[("clay", ("southern_needles/materials/sn_salt_crust.png", 1.16, 0.25), HORSE, 2.2, 0.35),
                     ("verge", ("aspen/materials/asp_grass_seed.png", 0.92), HORSE.grow(1.5), 0.9, 1.0),
                     ("burnt", "aspen/materials/asp_char_ground.png", BURNT, 1.25, 2.4),
                     ("mound", ("aspen/materials/asp_turf_grazed.png", 1.0), MOUND, 0.9, 2.0)],
             glows=[(FIRE, (255, 130, 40), 5.0, 0.62)])


def plaza_field(P, wp):
    """The altar's paving."""
    return P.blob(100, 26, 6, 4, 0.6, wp)


def satyr_field(P, wp):
    """Grazed ground round the camp and the ogres' rock."""
    return np.maximum(P.blob(154, 88, 12, 8, 0.6, wp), P.blob(168, 40, 9, 6, 0.6, wp))


#: the people out in the east (Flame Crest gives most of the quests; tools/build_burning_steppes_people.py)

NPC_POSITIONS = {
    "es_camp_elder": (156, 90),        # the Nine Banners' first camp
    "es_road_scout": (30, 70),         # a Flame Crest scout on the Cauldron road
    "es_storm_watcher": (96, 48),      # a herder watching the altar from the grass
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(168, 20): ("ent_ogre_mound", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Grass Sea", 0, 0, 200, 170, "The East Steppes"),
    ("The Cauldron Road", 0, 44, 48, 40, None),
    ("The Kopjes", 0, 100, 64, 70, None),
    ("The First Camp", 136, 70, 40, 30, None),
    ("The Smoke Line", 136, 104, 64, 44, None),
    ("Dreadmaul Rock", 146, 6, 54, 50, None),
    ("The Altar of Storms", 78, 8, 46, 32, None),
    ("The Ridge Road", 86, 128, 50, 42, None),
]

TREES = {   # a steppe: granite boulders, tussocks, a willow by the water, charred snags where it burned
    "big":   [(AS + "asp_boulder_lichen.png", 5), (AS + "asp_willow_thicket.png", 4)],
    "mid":   [(AS + "asp_boulder.png", 3), (AS + "asp_boulder_split.png", 3)],
    "small": [(AS + "asp_grass_tussock.png", 2), (AS + "asp_dead_scrub.png", 2)],
    "woods": [(AS + "asp_boulder_lichen.png", 5)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Golden grass to the edge of the world, a river that can't decide on one bed, and a sky "
                             "too big for it. To the south-east, the grass is on fire.",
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
    E.scatter_trees(L, TREES, seed=7701, spacing=13.0, grove_keep=0.15)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


NO_TREES = [(100, 26, 12, 8), (154, 86, 14, 10), (168, 38, 12, 8), (8, 64, 8, 6), (110, 160, 8, 8)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Ground clutter: tussocks, wildflowers, the odd skull, stone piles; charred stumps in the burn."""
    import random
    rnd = random.Random(7703)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"tussock": 0, "flowers": 0, "skull": 0, "pile": 0, "stump": 0}
    burn = [(164, 126, 34, 20), (92, 130, 14, 9), (190, 110, 10, 18), (142, 146, 14, 8)]
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        burnt = any(abs(x - bx) < bw and abs(y - by) < bh for bx, by, bw, bh in burn)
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
    (20, 40), (60, 36), (130, 20), (190, 70), (184, 120), (150, 160), (60, 120), (24, 160), (90, 70),
    (130, 100), (120, 150), (40, 84),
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
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)       # noqa: E731
    M = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=MU, **kw)       # noqa: E731
    F = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=FE, **kw)       # noqa: E731

    A("asp_boulder_lichen", HIDDEN_DOOR[0] - 3, HIDDEN_DOOR[1] - 2, 5, solid="core", nudge=0)
    # ---- the way in from the Cauldron: a cairn on the road
    S("sn_cairn", 20, 60, 3, solid="core")
    # ---- the Nine Banners' first camp: two gers (Kyle's SB2), the fire, the felt rack, a cart, the ovoo on the rise
    N = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=NB, **kw)       # noqa: E731
    N("nb_ger_large", 148, 80, 7, solid="core")
    N("nb_ger_small", 162, 80, 5, solid="core")
    N("nb_felt_rack", 146, 92, 4, solid="core")           # its own fire under the pot
    N("nb_cart", 166, 92, 4, solid="core")
    N("nb_ovoo", 140, 72, 4, solid="core")
    # ---- the Altar of Storms: the ogres' standing stones
    S("sn_split_stone", 92, 22, 5, solid="core")
    S("sn_split_stone", 108, 22, 5, solid="core")
    S("sn_split_stone", 94, 32, 4, solid="core")
    S("sn_split_stone", 106, 32, 4, solid="core")
    F("fe_ogre_skull_totem", 100, 20, 5, solid="core")
    # ---- Dreadmaul Rock: the ogre camp above their den
    F("fe_ogre_hut", 178, 34, 8, solid="core")
    F("fe_ogre_tent", 158, 34, 6, solid="core")
    F("fe_ogre_skull_totem", 172, 46, 4, solid="core")
    # ---- the smoke line: charred snags in the burn
    A("asp_snag_charred", 160, 122, 6, solid="core")
    A("asp_snag_charred", 176, 130, 6, solid="core")
    A("asp_snag_charred", 168, 116, 5, solid="core")
    # ---- the ridge road up: a Horde marker
    S("sn_cairn", 104, 140, 3, solid="core")


def burn(L):
    """The flames, along the fire's own line, wherever it hasn't burned itself out."""
    from tools.terrain_painter import Painter
    pts, k = Painter.spline([(196, 110), (184, 115), (166, 111), (150, 117), (143, 133), (156, 145), (168, 147)]), 0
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


def generate_east_steppes():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
