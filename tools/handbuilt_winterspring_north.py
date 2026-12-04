"""
Hand-built Winterspring North (200x180), levels 58-60: Frostsaber Rock, the High Glacier, the Braided Flats, the
trapline camp and the two doors of the Winterfall Deeps (docs/winterspring_brief.md).

Kyle, 4 Dec 2026: North sits above Everlook and has no door to town. It has two ways in: one from the eastern side of
Winterspring West, one from the western side of Winterspring East, so a player can go West, North, East, South and
round again without passing through Everlook. "Have the northern cave have 2 entrances to one large cave system": the
Winterfall Deeps open near each of the two ways in, so the cave doubles as a shortcut under the snow.

The Earth that came through is the Yukon at its biggest, land only: a glacial river running wide over a mile of
gravel, a glacier coming down off black peaks, and permafrost slumping where the ground's thawed.

    The two ways in ........ the south edge: from West (30,177), from East (170,177)
    The Deeps' doors ....... (44,148) by the West way, (156,148) by the East way: one cave, two doors
    The Trapline ........... west (56,100): a transplant trapper's camp; Wade Lindgren camps here
    Frostsaber Rock ........ north-west (44,40): a great rock in the snow, the frostsabers' ground
    The High Glacier ....... north and north-east (134,28): seracs, black peaks, the river's source
    The Braided Flats ...... the middle (100,96): the river running wide across the gravel
    The Slumps ............. east (166,90): where the frozen ground has thawed and fallen in

THE ART is the same kit as West and East (docs/winterspring_art_audit.md): WINTERSPRING_SHEET for the ground, the Long
Winter's snow and ice set, the aspen conifers and creek props, Felwood's corruption at the Deeps' doors.

HARD CONTRACTS (world/portal_manager.py)
  portals  Winterspring West (30,177) <-> West's north way (176,2); Winterspring East (170,177) <-> East's north way
           (26,2); the Winterfall Deeps (44,148) and (156,148) <-> the cave's two doors when it goes in
"""
import numpy as np

from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/winterspring/baked_north"
NAME = "Winterspring North"
W, H = 200, 180
PS = "assets/tiles/plaguelands_secrets/props/"
AS = "assets/tiles/aspen/props/"
FW = "assets/tiles/felwood/props/"
MG = "assets/tiles/moonglade/props/"
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"

DEEPS = "The Winterfall Deeps"
PORTALS = {(30, 177): "Winterspring West", (170, 177): "Winterspring East",
           (44, 148): DEEPS, (156, 148): DEEPS}
ARRIVALS = [(30, 174), (170, 174), (44, 151), (156, 151)]
START = (30, 170)

# ------------------------------------------------------------------ the plan
ROADS = {
    "west_in":   ([(30, 178), (30, 164), (36, 150), (48, 136)], 3.0),
    "east_in":   ([(170, 178), (170, 164), (164, 150), (152, 136)], 3.0),
    # the crossing between the two ways in: the ring's top
    "cross":     ([(48, 136), (70, 128), (100, 124), (130, 128), (152, 136)], 3.2),
    # up the west side to the trapline and on to Frostsaber Rock
    "trapline":  ([(48, 136), (52, 118), (56, 100), (52, 80), (48, 60), (44, 46)], 2.8),
    # up the east side past the slumps to the glacier
    "glacier":   ([(152, 136), (158, 116), (164, 96), (156, 72), (146, 52), (136, 36)], 2.8),
    # across the flats from the trapline to the slumps
    "flats":     ([(56, 100), (78, 96), (100, 94), (124, 92), (146, 92), (164, 96)], 2.4),
    # an old track north off the flats toward the glacier's moraine, that stops at a lone block of ice
    "moraine":   ([(124, 92), (118, 78), (110, 68), (107, 63)], 1.8),
    # the short spurs to the Deeps' doors
    "deeps_w":   ([(36, 150), (44, 148)], 2.2),
    "deeps_e":   ([(164, 150), (156, 148)], 2.2),
}

#: the river off the glacier's snout, south-west across the flats (two channels braiding round long gravel bars was
#: tried: the engine paints the bars between close channels as mud, so it's one wide river with gravel shoals)
RIVERS = [
    ([(128, 40), (122, 56), (112, 72), (104, 86), (96, 100), (86, 112), (72, 120), (60, 132), (50, 160),
      (44, 179)], 2.8, 0.9),
]
FORDS = [(62, 130, 6), (97, 96, 6), (52, 154, 5)]

LAKES = {"tarn": [(140, 22, 10, 6, 0.2, 0.5), (60, 30, 5, 4, 0, 1.4)],
         "kettle": [(70, 72, 5, 4, 0, 2.2), (176, 120, 6, 4, 0, 0.8), (136, 108, 4, 3, 0, 2.9)]}
DEEP_SHRINK = {"tarn": 3.0, "kettle": 2.4}

MESAS = [
    # Frostsaber Rock: a great rock with its top a walkable shelf, ringed by four shoulders
    (32, 30, 9, 8, 0), (56, 28, 6, 6, 0), (30, 52, 6, 7, 0), (60, 48, 5, 5, 0),
    # the black peaks behind the glacier, the north rim
    (100, 8, 20, 8, 0), (168, 8, 22, 9, 0), (192, 36, 8, 18, 0), (12, 10, 12, 8, 0),
    # the east and west hills, the south ridge between the ways in
    (8, 90, 8, 22, 0), (194, 76, 6, 16, 0), (100, 172, 30, 8, 0), (8, 140, 8, 12, 0), (194, 150, 6, 14, 0),
    (100, 148, 10, 6, 0),
    # knuckles on the flats and by the slumps
    (180, 92, 6, 6, 0), (150, 112, 5, 4, 0), (76, 150, 6, 5, 0), (126, 154, 6, 5, 0),
]
RIDGES = [
    ([(116, 30), (124, 22), (134, 16)], 2.4),     # the glacier's lateral moraine
]

WOODS = [
    (28, 112, 9, 12, 0, 1.0), (80, 52, 9, 8, 0, 2.0), (172, 128, 8, 8, 0, 0.6), (116, 140, 8, 6, 0, 2.3),
    (84, 140, 8, 6, 0, 1.1), (180, 56, 6, 9, 0, 0.2), (36, 74, 6, 7, 0, 2.6), (150, 64, 6, 6, 0, 1.7),
    (24, 160, 6, 6, 0, 0.9), (178, 162, 6, 6, 0, 2.2),
]
BELTS = []
#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear of trees, with its cover in front
HIDDEN_DOOR = (104, 55)

CLEARINGS = [
    (30, 168, 7, 8), (170, 168, 7, 8),          # the two ways in
    (44, 150, 7, 5), (156, 150, 7, 5),          # the Deeps' doors
    (56, 100, 11, 8),                           # the trapline camp
    (44, 40, 9, 8),                             # the top of Frostsaber Rock
    (134, 34, 11, 7),                           # the glacier's foot
    (166, 90, 9, 8),                            # the slumps
    (HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5),
]
BLUEBELL_PATCHES = [(100, 100, 12, 6), (70, 108, 6, 4), (130, 100, 7, 4)]
#: the rot coming up out of the Deeps' two doors
CORRUPT_PATCHES = [(44, 148, 6, 4), (156, 148, 6, 4)]
#: the trapline's fire
BURNED_PATCHES = [(56, 100, 3, 2)]
PAVED_PATCHES = []
LUSH = 0.0

GAPS = [
    ("ell", 30, 177, 6, 6), ("ell", 170, 177, 6, 6), ("ell", 44, 148, 5, 4), ("ell", 156, 148, 5, 4),
    ("ell", 44, 40, 7, 6), ("ell", 46, 58, 4, 8),
]

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 7, "east": 6, "south": 7, "west": 6}, gaps=GAPS, fords=FORDS,
              thicket=None)


def plaza_field(P, wp):
    """No paving up here: a tiny ring of hearthstones at the trapline."""
    return P.blob(56, 100, 2, 2, 0.6, wp)


def satyr_field(P, wp):
    """Trodden snow: the trapline camp, the frostsabers' shelf, the gravel at the glacier's foot."""
    return np.maximum.reduce([P.blob(56, 100, 8, 6, 0.6, wp), P.blob(44, 40, 7, 6, 0.6, wp),
                              P.blob(134, 34, 8, 5, 0.6, wp)])


NPC_POSITIONS = {
    "ws_n_trap_mattie":  (62, 96),      # Mattie Kaye, a trapper from Carmacks who runs the trapline
    "ws_n_tm_orrin":     (40, 140),     # Orrin Mossmane, the Timbermaw watching the Deeps' west door
    "ws_n_glacier_eske": (128, 38),     # Eske Halvard, a glaciologist from Fairbanks camped at the snout
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(44, 148): ("ent_plague_cave", 7, 5), (156, 148): ("ent_root_cave", 7, 5)}

SUBZONES = [
    ("The Frozen North", 0, 0, 200, 180, "Winterspring North"),
    ("The Braided Flats", 64, 78, 80, 40, None),
    ("The Trapline", 40, 86, 30, 26, None),
    ("Frostsaber Rock", 20, 18, 50, 46, None),
    ("The High Glacier", 106, 10, 70, 44, None),
    ("The Slumps", 150, 74, 34, 30, None),
    ("The Deeps' West Door", 26, 136, 34, 24, None),
    ("The Deeps' East Door", 140, 136, 34, 24, None),
]

TREES = {
    "big":   [(PS + "ps_snow_pines.png", 11), (AS + "asp_pine_tall.png", 12), (PS + "ps_snow_pines.png", 12)],
    "mid":   [(AS + "asp_pine_young.png", 8), (MG + "mg_pine.png", 10), (PS + "ps_snow_pines.png", 9)],
    "small": [(AS + "asp_pine_krummholz.png", 6), (PS + "ps_frozen_dead_tree.png", 7), (AS + "asp_pine_bent.png", 7)],
    "woods": [(PS + "ps_snow_pines.png", 11), (AS + "asp_pine_krummholz.png", 7), (AS + "asp_pine_young.png", 9)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The top of the world: a cold river running wide across a mile of gravel, a glacier "
                             "coming down off black peaks, and the frostsabers' rock standing over all of it.",
                             "Kalimdor - Winterspring", PORTALS, ARRIVALS, NPC_POSITIONS)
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
    E.scatter_trees(L, TREES, seed=6301, spacing=6.2, grove_keep=0.5)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


#: the flats are gravel and channels, not forest; nothing grows on the glacier's foot
NO_TREES = [(100, 96, 40, 18), (134, 30, 16, 10)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in CLEARINGS + NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Gravel bars and talus on the flats, ice blocks under the glacier, the odd bone. Less is more."""
    import random
    rnd = random.Random(6303)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"boulder": 0, "talus": 0, "ice": 0, "scrub": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["boulder"] < 18 and r < 0.012:
            n["boulder"] += bool(L.prop("ps_snow_boulder", x, y, 3, path_dir=PS, solid=False, nudge=0))
        elif n["talus"] < 14 and r < 0.026:
            n["talus"] += bool(L.prop("asp_boulder_lichen", x, y, 3, path_dir=AS, solid=False, nudge=0))
        elif n["ice"] < 10 and r < 0.034 and y < 70:
            n["ice"] += bool(L.prop("ps_ice_boulder_frozen", x, y, 3, path_dir=PS, solid=False, nudge=0))
        elif n["scrub"] < 12 and r < 0.044:
            n["scrub"] += bool(L.prop("asp_dead_scrub", x, y, 2, path_dir=AS, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (20, 84), (70, 20), (100, 30), (176, 40), (186, 110), (120, 116), (80, 120), (30, 130), (68, 156),
    (134, 160), (176, 140), (146, 80), (88, 70),
]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


def dress(L):
    P_ = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=PS, **kw)        # noqa: E731
    A = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=AS, **kw)         # noqa: E731
    F = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=FW, **kw)         # noqa: E731
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)         # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)        # noqa: E731

    P_("ps_glacier_seracs", HIDDEN_DOOR[0], HIDDEN_DOOR[1] + 3, 7, solid="core", nudge=0)
    # ---- the two ways in
    C("ent_gate_snowpine", 30, 172, 7, solid=False, road_ok=True)
    C("ent_gate_snowpine", 170, 172, 7, solid=False, road_ok=True)
    # ---- the Deeps' doors: the rot coming up out of the ground, the Winterfall's totems split
    F("fw_deadwood_totem", 38, 144, 6, solid="core")
    F("fw_fel_mushrooms", 50, 144, 3, solid="core")
    F("fw_deadwood_totem", 162, 144, 6, solid="core")
    F("fw_corrupted_log", 150, 142, 3, solid="core")
    B("tm_paw_stone", 34, 136, 3, solid="core")
    # ---- the trapline: a trapper's lodge, hide racks, a cache, the fire
    P_("ps_ranger_lodge", 52, 94, 8, solid="core")
    P_("ps_hide_rack", 62, 104, 4, solid="core")
    P_("ps_hide_rack", 48, 104, 4, solid="core")
    P_("ps_stone_hearth", 56, 100, 3, solid="core")
    A("tau_drying_rack", 64, 94, 4, solid="core")
    A("tau_timber_stack", 46, 98, 3, solid="core")
    A("asp_elk_skull", 60, 108, 3, solid="core")
    # ---- Frostsaber Rock: the shelf on top, bones of the sabers' kills, a frozen fall down its face
    P_("ps_bone_heap_snow", 40, 38, 3, solid="core")
    P_("ps_bone_heap_snow", 50, 44, 3, solid="core")
    P_("ps_frozen_waterfall", 44, 26, 9, solid="core")
    A("asp_pine_krummholz", 38, 46, 5, solid="core")
    # ---- the High Glacier: seracs, ice blocks, the snout the river comes out of
    P_("ps_glacier_seracs", 122, 30, 7, solid="core")
    P_("ps_glacier_seracs", 146, 32, 7, solid="core")
    P_("ps_glacier_seracs", 158, 22, 6, solid="core")
    P_("ps_glacier_seracs", 112, 22, 6, solid="core")
    P_("ps_ice_boulder_frozen", 140, 40, 4, solid="core")
    P_("ps_frozen_waterfall", 170, 30, 9, solid="core")
    # ---- the Braided Flats: gravel bars, a mammoth the river cut out of the bank
    P_("ps_mammoth_skull", 108, 112, 4, solid="core")
    A("asp_talus_pile", 92, 88, 3, solid="core")
    A("asp_talus_pile", 118, 102, 3, solid="core")
    A("asp_willow_thicket", 76, 110, 4, solid="core")
    A("asp_willow_thicket", 132, 86, 4, solid="core")
    # ---- the Slumps: thawed ground fallen in, drowned spruce leaning every way, old bones showing
    P_("ps_bog_oak_stump", 160, 86, 3, solid="core")
    P_("ps_frozen_dead_tree", 172, 92, 6, solid="core")
    A("asp_trunk_snapped", 162, 96, 3, solid="core")
    A("asp_snag_standing", 170, 84, 6, solid="core")
    P_("ps_bone_heap_snow", 168, 100, 3, solid="core")
    P_("ps_mammoth_skull", 176, 104, 4, solid="core")


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_winterspring_north():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
