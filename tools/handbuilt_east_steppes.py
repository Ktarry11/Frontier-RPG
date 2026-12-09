"""
Hand-built Burning Steppes: the East Steppes (200x170), levels 51-54 (claude/badlands_gorge_steppes_brief.md).

Kyle, 8 Dec 2026: the Burning Steppes are 51-60, "at least one portion being more of a 58-60", built after the Searing
Gorge from the art the game already has, towns as their own maps. The graft is A REAL STEPPE: Mongolian and Kazakh
grassland, golden grass to the horizon, braided rivers, salt lakes and granite outcrops under a huge sky. The twist is
THE SEA OF GRASS THAT'S ALWAYS BURNING: the steppe came through with its herders and their horses, the black
dragonflight keeps it alight, and the herders (the Nine Banners) live as riders the dragons can't pin down. The east
half is where the grass is still mostly gold; the burning starts at its south-east edge.

    The Cauldron Road ..... west (24,64): in from the Searing Gorge's Cauldron                       51-52
    The First Camp ........ east middle (154,86): the Nine Banners' first camp                        51-52
    The Grass Sea ......... everywhere else: the open steppe and the braided river                   51-53
    The Kopjes ............ south-west (30,130): granite outcrops in the grass                         52-53
    The Smoke Line ........ south-east (164,126): where the grass is burning                            52-53
    Dreadmaul Rock ........ north-east (170,32): the ogres' rock, and their den under it               52-54
                            (this map's cave) at (168,20)
    The Altar of Storms ... north (100,26): the ogres' standing stones                                 53-54
    The Ridge Road ........ south (110,146): up onto the ridge to Flame Crest                          53-54

HARD CONTRACTS (world/portal_manager.py)
  (2, 64)     <-> The Cauldron        its east end (198,150)
  (110, 168)  <-> Flame Crest         its north gate
  (168, 20)   <-> The Dreadmaul Den   the cave
"""
import numpy as np

from tools import ashenvale_engine as E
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

# ------------------------------------------------------------------ the plan
ROADS = {
    # in from the Cauldron, east across the river and the grass sea, then south up the ridge to Flame Crest
    "cauldron": ([(1, 64), (24, 66), (50, 72), (76, 82), (100, 92), (110, 110), (110, 132), (110, 169)], 3.2),
    # north from the grass sea to the Altar of Storms
    "altar":    ([(76, 82), (80, 62), (90, 42), (100, 30)], 2.6),
    # east to the Nine Banners' first camp, and north to Dreadmaul Rock
    "east":     ([(100, 92), (128, 88), (152, 86), (164, 66), (168, 44), (168, 24)], 2.8),
}

#: the braided river: one wide, shallow river running down the west side, splitting round gravel bars
RIVERS = [([(40, 1), (46, 24), (56, 48), (56, 72), (48, 96), (36, 122), (22, 146), (10, 169)], 3.0, 0.7),
          # the braids: channels that leave the main bed round gravel bars and come back to it
          ([(50, 34), (64, 52), (68, 78), (58, 100), (44, 108)], 2.2, 0.0),
          ([(40, 112), (26, 122), (20, 140), (18, 150)], 2.0, 0.0)]
FORDS = [(56, 72, 5.0), (68, 78, 4.0), (44, 104, 3.5)]
#: salt lakes in the grass, one by the camp
LAKES = {"salt": [(132, 132, 8, 5, 0.2, 0.4), (180, 146, 5, 3, 0.0, 1.0), (128, 66, 4, 3, 0.3, 2.0)]}
DEEP_SHRINK = {"salt": 2.2}

#: kopjes: granite outcrops standing out of the grass
MESAS = [
    (30, 30, 8, 6, 0), (124, 40, 7, 5, 20), (186, 98, 8, 10, 0), (150, 150, 9, 7, 0), (70, 140, 8, 6, 0),
    (192, 40, 5, 10, 0), (20, 120, 6, 5, 0), (40, 150, 7, 5, 30), (88, 110, 5, 4, 0), (140, 112, 4, 4, 0),
    (16, 18, 6, 5, 0), (64, 20, 5, 4, 0),
]
RIDGES = [
    # the long ridge Flame Crest stands on, with the road through it
    ([(60, 160), (90, 156), (104, 156)], 3.0),
    ([(116, 156), (140, 158), (170, 154), (190, 160)], 3.0),
    # Dreadmaul Rock's flank
    ([(150, 44), (160, 52), (176, 50)], 2.8),
]
WOODS = []
BELTS = []
CLEARINGS = [(100, 26, 10, 7), (154, 86, 12, 8), (168, 38, 10, 6)]
#: wildflowers in the grass
BLUEBELL_PATCHES = [(40, 96, 14, 8), (130, 58, 10, 6), (84, 52, 10, 6)]
#: the burn scars: where the grass is black
CORRUPT_PATCHES = [(164, 126, 34, 20), (92, 130, 14, 9), (190, 110, 10, 18), (142, 146, 14, 8)]
#: still smouldering
BURNED_PATCHES = [(168, 128, 14, 8), (186, 112, 6, 8)]
#: the altar's flagstones
PAVED_PATCHES = [(100, 26, 6, 4)]
LUSH = 0.0

HIDDEN_DOOR = (192, 164)
GAPS = [
    ("ell", 2, 64, 6, 5), ("ell", 110, 168, 6, 6), ("ell", 168, 22, 5, 4), ("ell", 110, 156, 6, 6),
    ("ell", 100, 26, 10, 7), ("ell", 154, 86, 12, 8), ("ell", 168, 38, 8, 6),
    ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5),
]

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 5, "east": 5, "south": 5, "west": 5}, gaps=GAPS, fords=FORDS,
              thicket=None)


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
