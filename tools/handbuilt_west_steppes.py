"""
Hand-built Burning Steppes: the West Steppes (200x170), levels 54-57 (claude/badlands_gorge_steppes_brief.md).

The burning half. The grass is still gold in the north-west, round the Nine Banners' main camp, and the burn line runs
across the map from north-east to south-west: everything south and east of it is black. Past the line, the Blackrock
orcs have their warcamp, and the steppe's old dead lie in the kurgans, the burial mounds that came through with the
grass, and something has woken them.

    The Ridge Road ........ north-east (150,14): down from Flame Crest's south gate                      54-55
    The Banners' Camp ..... north-west (52,40): the Nine Banners' main camp, Aigerim's tents             54-55
    The Golden Edge ....... the north: the grass that hasn't burned yet                                  54-55
    The Burn Line ......... the middle diagonal: fire moving through the grass                          55-56
    The Kurgan Field ...... west (30,112): the burial mounds and their stone guardians, and the
                            barrow under them (this map's cave) at (22,124)                             55-57
    The Black Grass ....... south (100,146): burned to the root                                          56-57
    The Blackrock Warcamp . south-east (164,124): the Blackrock orcs' camp below the mountain            56-57

HARD CONTRACTS (world/portal_manager.py)
  (150, 2)    <-> Flame Crest         its south gate
  (198, 60)   <-> The Scorch          the road under the mountain
  (22, 124)   <-> The Kurgan          the cave
"""
import numpy as np

from tools import ashenvale_engine as E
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

# ------------------------------------------------------------------ the plan
ROADS = {
    # down from Flame Crest, west along the golden edge to the Banners' camp
    "ridge":    ([(150, 1), (146, 18), (130, 30), (104, 38), (76, 40), (56, 40)], 3.2),
    # south-east across the burn line to the warcamp, and east to the Scorch
    "warpath":  ([(130, 30), (140, 52), (150, 64), (176, 62), (199, 60)], 3.0),
    "warcamp":  ([(150, 64), (156, 90), (164, 116)], 2.6),
    # south-west from the camp to the kurgans
    "kurgan":   ([(56, 40), (44, 66), (34, 92), (26, 118)], 2.6),
    # across the black grass, the old herding track
    "track":    ([(34, 92), (64, 116), (100, 140), (132, 140)], 2.4),
    # down off the track into the burned hollow, to the Tenth Banner's ordu (9 Dec 2026)
    "ordu":     ([(100, 140), (98, 152), (100, 162)], 2.2),
}

#: a slow river along the north, and a salt lake in the black grass
RIVERS = [([(1, 22), (24, 24), (40, 16), (70, 18), (96, 10), (118, 1)], 2.8, 0.6)]
FORDS = [(70, 18, 4.0)]
LAKES = {"salt": [(108, 112, 8, 5, 0.1, 0.4), (60, 150, 6, 4, 0.3, 1.4)]}
DEEP_SHRINK = {"salt": 2.2}

#: kopjes, and the warcamp's rock behind it
MESAS = [
    (20, 40, 7, 6, 0), (96, 64, 6, 5, 20), (180, 100, 10, 12, 0), (186, 146, 9, 10, 0), (130, 96, 6, 5, 0),
    (74, 124, 5, 4, 0), (12, 150, 6, 8, 0), (168, 30, 6, 5, 0), (120, 158, 8, 5, 0), (46, 102, 4, 4, 0),
]
RIDGES = [
    ([(150, 140), (172, 150), (190, 136)], 3.0),          # the warcamp's back wall
    ([(80, 86), (92, 96), (100, 92)], 2.4),
]
WOODS = []
BELTS = []
CLEARINGS = [(52, 40, 14, 9), (164, 120, 14, 9), (30, 116, 12, 8)]
#: wildflowers on the golden edge
BLUEBELL_PATCHES = [(30, 30, 10, 6), (110, 26, 12, 6)]
#: THE BURN: everything south-east of the line, in overlapping scars so the edge is ragged
CORRUPT_PATCHES = [(160, 120, 30, 24), (110, 140, 30, 20), (150, 84, 20, 14), (60, 150, 18, 12)]
#: the line itself, still burning
BURNED_PATCHES = [(140, 76, 10, 6), (112, 96, 12, 6), (84, 120, 10, 6), (56, 136, 8, 5), (166, 60, 8, 5)]
#: the warcamp's trodden ground
PAVED_PATCHES = [(164, 120, 8, 5)]
LUSH = 0.0

HIDDEN_DOOR = (8, 8)
GAPS = [
    ("ell", 150, 2, 6, 5), ("ell", 198, 60, 6, 5), ("ell", 22, 126, 5, 4),
    ("ell", 100, 162, 7, 5),
    ("ell", 52, 40, 12, 8), ("ell", 164, 120, 12, 8), ("ell", 30, 116, 10, 7),
    ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5),
]

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 5, "east": 5, "south": 5, "west": 5}, gaps=GAPS, fords=FORDS,
              thicket=None)


#: inside the burn nothing green shows through
BURN_SUPPRESS = 0.85
DARK_SUPPRESS = 0.6
BURN_LINE = 150.0      # x * 0.85 + y = BURN_LINE: the line from north-east to south-west


def burned_field(P, wp):
    """Everything south-east of the burn line is black, with a ragged edge where the fire is still walking."""
    d = P.gx * 0.85 + P.gy - BURN_LINE + 7.0 * np.sin(P.gx / 9.0) + 5.0 * np.cos(P.gy / 7.0)
    return np.clip((d + 4.0) / 14.0, 0.0, 1.0)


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
        burnt = x * 0.85 + y > BURN_LINE + 4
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
    L.prop("mu_rr_standing_stone", 36, 110, 5, path_dir=MUL, solid="core")
    L.prop("mu_rr_standing_stone", 24, 104, 5, path_dir=MUL, solid="core")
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
