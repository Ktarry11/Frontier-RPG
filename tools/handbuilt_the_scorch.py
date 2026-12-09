"""
Hand-built Burning Steppes: the Scorch (200x170), levels 58-60 (claude/badlands_gorge_steppes_brief.md).

Kyle, 8 Dec 2026: the Steppes need "at least one portion being more of a 58-60". This is it: the ground under Blackrock
Mountain, burned so often it melted and set into black glass. The steppe ends here. The Blackrock orcs hold their
stronghold at the mountain's foot, the black dragonflight hunts the open glass, and their clutch is in a cave under
the north-east rise. Elite-heavy.

    The Scorched Road ..... west (24,140): in from the West Steppes                                       58
    The Glass Plain ....... everywhere else: black glass, lava seams, old fires                           58-59
    The Bone Field ........ south (100,140): the bones of what the dragons brought down                   58-59
    The Hunting Ground .... east (164,100): where the black dragons hunt                                 59-60
    Blackrock Stronghold .. north (90,34): the Blackrock orcs' fortress at the mountain's foot           59-60
    The Ember Clutch ...... north-east (168,30): the brood's rise, and their eggs in the cave
                            under it (this map's cave) at (176,18)                                       59-60

HARD CONTRACTS (world/portal_manager.py)
  (2, 145)    <-> The West Steppes    the road under the mountain (198,60)
  (176, 18)   <-> The Ember Clutch    the cave
"""
import numpy as np

from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/burning_steppes/baked_scorch"
NAME = "The Scorch"
W, H = 200, 170
AS = "assets/tiles/aspen/props/"              # boulders, tussocks, willows, charred snags, the tauren camp kit
SN = "assets/tiles/southern_needles/props/"   # cairns, bones, stone piles
CE = "assets/tiles/cave_entrances/"
MU = "assets/tiles/mulgore/props/"            # the burnt felt tent
FE = "assets/tiles/feralas/props/"            # the ogre camp kit
DW = "assets/tiles/deadwind/props/"
BLD = "assets/buildings/"
ST = "assets/tiles/stonetalon/props/"
SR = "assets/tiles/skull_rock/props/"
SG = "assets/tiles/searing_gorge/props/"

PORTALS = {(2, 145): "The West Steppes", (176, 18): "The Ember Clutch"}
ARRIVALS = [(5, 145), (176, 21)]
START = (8, 145)

# ------------------------------------------------------------------ the plan
ROADS = {
    # in from the west, the old road across the glass toward the stronghold
    "road":     ([(1, 145), (30, 138), (60, 120), (80, 96), (90, 70), (90, 46)], 3.0),
    # east across the hunting ground to the brood's rise
    "hunt":     ([(80, 96), (120, 98), (150, 92), (168, 70), (174, 40), (176, 22)], 2.6),
    # south to the bone field
    "bones":    ([(60, 120), (84, 134), (110, 142)], 2.4),
}

#: lava seams across the glass, crossed where the crust has set
RIVERS = [([(40, 1), (52, 30), (46, 60), (30, 86), (20, 110), (8, 130)], 2.2, 0.8),
          ([(199, 120), (176, 124), (150, 130), (136, 150), (130, 169)], 2.2, 0.8)]
FORDS = [(36, 80, 4.0), (150, 130, 4.0)]
LAKES = {"lava": [(120, 64, 7, 5, 0.2, 0.4), (60, 156, 6, 4, 0.3, 1.4), (182, 150, 5, 4, 0.0, 2.0)]}
DEEP_SHRINK = {"lava": 2.4}

#: the mountain's foot along the north, and glass ridges standing out of the plain
MESAS = [
    (24, 20, 14, 12, 0), (60, 12, 16, 9, 0), (130, 14, 18, 10, 0), (190, 50, 8, 14, 0), (150, 150, 8, 6, 0),
    (100, 110, 6, 5, 20), (40, 104, 6, 5, 0), (134, 112, 5, 4, 0), (70, 70, 5, 4, 0), (186, 100, 6, 8, 0),
]
RIDGES = [
    ([(110, 40), (124, 46), (140, 40)], 3.0),
    ([(64, 40), (72, 52), (66, 62)], 2.6),
]
WOODS = []
BELTS = []
CLEARINGS = [(90, 38, 16, 10), (168, 34, 10, 7), (108, 142, 14, 8)]
BLUEBELL_PATCHES = []
CORRUPT_PATCHES = [(100, 90, 90, 70)]
BURNED_PATCHES = [(150, 100, 30, 20), (60, 130, 24, 16), (110, 60, 20, 12)]
PAVED_PATCHES = [(90, 38, 10, 6)]
LUSH = 0.0
BURN_SUPPRESS = 0.95
DARK_SUPPRESS = 0.9

HIDDEN_DOOR = None
GAPS = [
    ("ell", 2, 145, 6, 5), ("ell", 176, 20, 5, 4),
    ("ell", 90, 38, 14, 9), ("ell", 168, 34, 8, 6), ("ell", 108, 142, 12, 7),
]

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 8, "east": 5, "south": 5, "west": 5}, gaps=GAPS, fords=FORDS,
              thicket=None)


def burned_field(P, wp):
    """The whole plain is burned: nothing grows through it."""
    return np.full_like(P.gx, 0.85, dtype=np.float32)


def plaza_field(P, wp):
    """The stronghold's yard."""
    return P.blob(90, 38, 10, 6, 0.6, wp)


def satyr_field(P, wp):
    """Ash round the bone field and the brood's rise."""
    return np.maximum(P.blob(108, 142, 12, 7, 0.6, wp), P.blob(168, 34, 9, 6, 0.6, wp))


#: the people out on the Scorch
NPC_POSITIONS = {
    "sc_road_rider": (22, 136),        # a Nine Banners rider at the edge of the glass
    "sc_horde_scout": (120, 124),      # a Flame Crest scout watching the stronghold
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(176, 18): ("ent_volcanic_fissure", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Glass Plain", 0, 0, 200, 170, "The Scorch"),
    ("The Scorched Road", 0, 120, 44, 50, None),
    ("The Bone Field", 70, 124, 70, 46, None),
    ("The Hunting Ground", 136, 64, 64, 70, None),
    ("Blackrock Stronghold", 60, 14, 64, 44, None),
    ("The Ember Clutch", 148, 10, 52, 46, None),
]

TREES = {   # nothing lives here: obsidian, charred snags, cinder cones
    "big":   [(ST + "st_cinder_cone.png", 6), (AS + "asp_snag_charred.png", 5)],
    "mid":   [(ST + "st_obsidian_boulder.png", 3), (AS + "asp_snag_charred.png", 4)],
    "small": [(ST + "st_pumice_pile.png", 2), (AS + "asp_stump_burned.png", 2)],
    "woods": [(ST + "st_cinder_cone.png", 6)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The steppe ends here. The ground's been burned so many times it melted and set like "
                             "black glass, and the mountain over it is smoking.",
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
    E.scatter_trees(L, TREES, seed=7721, spacing=15.0, grove_keep=0.15)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


NO_TREES = [(90, 38, 18, 12), (168, 34, 12, 8), (108, 142, 14, 9), (8, 145, 8, 6)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Ground clutter: bones, charred stumps, ash."""
    import random
    rnd = random.Random(7723)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"bones": 0, "stump": 0, "ash": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["bones"] < 12 and r < 0.012:
            n["bones"] += bool(L.prop("sn_rib_bones", x, y, 3, path_dir=SN, solid=False, nudge=0))
        elif n["stump"] < 10 and r < 0.022:
            n["stump"] += bool(L.prop("asp_stump_burned", x, y, 2, path_dir=AS, solid=False, nudge=0))
        elif n["ash"] < 8 and r < 0.030:
            n["ash"] += bool(L.prop("dw_ember_ash", x, y, 2, path_dir=DW, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (20, 60), (110, 40), (186, 80), (184, 130), (150, 160), (90, 160), (30, 160), (60, 90), (130, 80),
    (160, 116), (100, 100), (40, 128),
]


def chests(L):
    z = L.z
    for (x, y) in CHEST_SPOTS:
        best = min(((dx * dx + dy * dy, x + dx, y + dy) for dx in range(-6, 7) for dy in range(-6, 7)
                    if z.is_walkable(x + dx, y + dy) and z.collision_layer[y + dy][x + dx] is None),
                   default=None)
        if best:
            L.chest(best[1], best[2])


def dress(L):
    S = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=SN, **kw)       # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)      # noqa: E731
    D = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DW, **kw)       # noqa: E731
    K = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=SR, **kw)       # noqa: E731
    T = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=ST, **kw)       # noqa: E731

    # ---- Blackrock Stronghold: the gate into the mountain (Kyle's Blackrock Gate, from this side), the war tents,
    # the fighting pit, palisades and banners
    L.prop("sg_blackrock_gate", 90, 28, 12, path_dir=SG, solid="core")
    B("command_war_tent", 72, 40, 9, solid="core")
    B("command_war_tent", 108, 42, 9, solid="core")
    B("orc_fighting_pit", 90, 46, 7, solid="core")
    B("bd_palisade_section", 64, 50, 7, solid="core")
    B("bd_palisade_section", 116, 52, 7, solid="core")
    L.prop("war_banner", 82, 34, 5, path_dir="assets/tiles/orgrimmar/props/", solid="core")
    L.prop("war_banner", 98, 34, 5, path_dir="assets/tiles/orgrimmar/props/", solid="core")
    # ---- the bone field: the great bones of what the dragons brought down
    D("dw_many_ribs", 104, 140, 7, solid="core")
    D("dw_horse_skeleton", 118, 146, 4, solid="core")
    D("dw_bone_heap", 96, 150, 4, solid="core")
    S("sn_kodo_skull", 86, 138, 3, solid="core")
    # ---- the brood's rise: lava spikes, a nest of bones by the cave
    K("lava_spikes", 160, 30, 4, solid="core")
    K("lava_spikes", 182, 36, 4, solid="core")
    D("dw_bone_nest", 170, 40, 4, solid="core")
    # ---- the hunting ground: cinder cones, a fume vent
    T("st_cinder_cone", 150, 100, 6, solid="core")
    T("st_fumarole", 172, 90, 5, solid="core")
    D("dw_fume_vent", 156, 118, 4, solid="core")
    # ---- the road in: a cairn at the edge of the glass
    S("sn_cairn", 16, 140, 3, solid="core")


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_the_scorch():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
