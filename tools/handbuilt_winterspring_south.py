"""
Hand-built Winterspring South (200x180), levels 58-60: the glacier foot, Mazthoril's caves, Darkwhisper Gorge and the
Hyjal border (docs/winterspring_brief.md).

Kyle, 4 Dec 2026: South sits below Everlook and has no door to town. It has two ways in: one from the eastern side of
Winterspring West, one from the western side of Winterspring East, the bottom of the ring. No caves here ("0 caves in
the south"): it has the two dungeons, Mazthoril (58-60) and Darkwhisper Gorge (60), both with heroics. The Hyjal
border stays sealed, a raid hook for later. The three threats are separate: the blue dragonflight's caves have nothing
to do with what's in the gorge.

The Earth that came through is the Yukon and Alaska, land only: here a valley glacier coming down to its terminal
moraine, a milky meltwater lake, and the first green beyond the snow at the Hyjal edge.

    The two ways in ........ the north edge: from West (30,2), from East (170,2), joined by the moraine road
    The Glacier Foot ....... the middle (104,82): the icefall, the moraine, the meltwater lake (Ximena's camp)
    Mazthoril .............. west (42,98): the blue dragonflight's caves, the dungeon door in the cliff
    The Hyjal Border ....... south-west (24,156): where winter stops at a wall of pale light (sealed)
    Darkwhisper Gorge ...... far south (124,166): a black gorge, the dungeon door cut into its end wall
    The Frostsaber Run ..... east (166,96): open snow where the cats hunt

THE ART is the same kit as the other three (docs/winterspring_art_audit.md), with Felwood's fel at the gorge and the
crystal and ward stones of the Long Winter for Mazthoril and the border.

HARD CONTRACTS (world/portal_manager.py)
  portals  Winterspring West (30,2) <-> West's south way (176,177); Winterspring East (170,2) <-> East's south way
           (26,177); Mazthoril (42,92) and Darkwhisper Gorge (124,176) <-> their dungeons when they go in
"""
import numpy as np

from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/winterspring/baked_south"
NAME = "Winterspring South"
W, H = 200, 180
PS = "assets/tiles/plaguelands_secrets/props/"
AS = "assets/tiles/aspen/props/"
FW = "assets/tiles/felwood/props/"
MG = "assets/tiles/moonglade/props/"
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"

PORTALS = {(30, 2): "Winterspring West", (170, 2): "Winterspring East",
           (42, 92): "Mazthoril", (124, 158): "Darkwhisper Gorge"}
ARRIVALS = [(30, 5), (170, 5), (42, 95), (124, 161)]
START = (30, 10)

# ------------------------------------------------------------------ the plan
ROADS = {
    "west_in":   ([(30, 1), (30, 16), (38, 30), (52, 40)], 3.0),
    "east_in":   ([(170, 1), (170, 16), (162, 30), (148, 40)], 3.0),
    # the moraine road between the two ways in: the bottom of the ring
    "cross":     ([(52, 40), (76, 46), (100, 48), (124, 46), (148, 40)], 3.2),
    # down the west to Mazthoril's door
    "mazthoril": ([(52, 40), (50, 60), (46, 78), (42, 94)], 2.8),
    # down the middle to the glacier foot and on south to the gorge
    "foot":      ([(100, 48), (100, 66), (104, 80)], 2.6),
    "gorge":     ([(104, 80), (116, 96), (130, 112), (132, 132), (128, 150), (124, 166), (124, 170)], 2.8),
    # off to the Hyjal border, and east to the frostsabers' run
    "hyjal":     ([(46, 78), (40, 110), (32, 134), (26, 152)], 2.4),
    "run":       ([(148, 40), (158, 60), (166, 80), (166, 100), (156, 118), (132, 132)], 2.4),
}

RIVERS = [   # the meltwater out of the lake, west past Mazthoril's foot to the border
    ([(96, 96), (84, 104), (72, 114), (60, 122), (48, 130), (36, 140), (22, 150), (8, 156)], 2.4, 1.0),
]
FORDS = [(42, 135, 5), (85, 103, 5)]

LAKES = {"melt": [(104, 98, 11, 6, 0.2, 0.6)],
         "kettle": [(150, 70, 5, 4, 0, 1.4), (70, 70, 4, 3, 0, 2.6), (176, 140, 5, 4, 0, 0.9)]}
DEEP_SHRINK = {"melt": 3.0, "kettle": 2.4}

MESAS = [
    # the icefall and the peaks the glacier comes down from, north of the foot
    (104, 62, 14, 6, 0), (84, 58, 6, 6, 0), (124, 58, 6, 6, 0),
    # Mazthoril's mountain: the door is cut into its east face
    (28, 92, 14, 14, 0), (40, 76, 6, 6, 0),
    # Darkwhisper Gorge's two walls, closing in towards the door
    (110, 152, 8, 18, 0), (140, 152, 8, 18, 0), (108, 128, 5, 7, 0), (154, 132, 6, 8, 0),
    # the rims
    (8, 40, 8, 22, 0), (194, 60, 6, 22, 0), (194, 150, 6, 18, 0), (100, 6, 26, 7, 0), (70, 172, 22, 7, 0),
    (170, 172, 20, 7, 0), (8, 110, 6, 10, 0),
    (180, 112, 5, 5, 0), (76, 136, 5, 5, 0),
]
RIDGES = [
    ([(118, 140), (120, 156), (118, 170)], 2.0),   # the gorge's west lip
    ([(132, 140), (130, 156), (130, 170)], 2.0),   # and its east lip
]

WOODS = [
    (70, 26, 10, 8, 0, 1.0), (134, 26, 10, 8, 0, 2.0), (66, 96, 7, 9, 0, 0.6), (150, 100, 6, 8, 0, 2.3),
    (180, 36, 6, 8, 0, 1.1), (56, 150, 9, 7, 0, 0.2), (176, 160, 6, 6, 0, 2.6), (90, 130, 6, 6, 0, 1.7),
    # the Hyjal edge: the trees get greater towards the barrier
    (16, 172, 10, 6, 0, 0.9), (40, 168, 8, 6, 0, 2.2),
]
BELTS = []
CLEARINGS = [
    (30, 10, 7, 8), (170, 10, 7, 8),            # the two ways in
    (104, 82, 12, 8),                           # the glacier foot
    (44, 96, 6, 6),                             # before Mazthoril's door
    (26, 152, 8, 7),                            # the Hyjal border
    (124, 168, 5, 8),                           # the gorge floor before the door
    (166, 96, 9, 8),                            # the frostsabers' run
]
BLUEBELL_PATCHES = [(26, 158, 8, 5), (38, 160, 6, 4), (112, 86, 6, 3)]
#: the fel up the gorge, worst at its end
CORRUPT_PATCHES = [(124, 160, 6, 14), (130, 136, 5, 6)]
#: scorched ground where the fel has burned through the snow
BURNED_PATCHES = [(124, 150, 4, 6), (126, 170, 3, 3)]
#: the old ward ring at the Hyjal edge, the blue-veined floor before Mazthoril
PAVED_PATCHES = [(26, 152, 5, 3), (44, 96, 3, 3)]
LUSH = 0.0

GAPS = [
    ("ell", 30, 2, 6, 6), ("ell", 170, 2, 6, 6), ("ell", 42, 92, 5, 5),
    ("ell", 124, 164, 5, 9), ("ell", 104, 82, 9, 6),
]

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 7, "east": 6, "south": 7, "west": 6}, gaps=GAPS, fords=FORDS,
              thicket=None)


def plaza_field(P, wp):
    """The ward ring at the Hyjal edge and the worked floor before Mazthoril."""
    return np.maximum(P.blob(26, 152, 4, 3, 0.6, wp), P.blob(44, 96, 3, 2, 0.6, wp))


def satyr_field(P, wp):
    """Trodden snow: the glacier foot camp, the frostsabers' run, the gorge mouth."""
    return np.maximum.reduce([P.blob(104, 82, 9, 6, 0.6, wp), P.blob(166, 96, 7, 6, 0.6, wp),
                              P.blob(132, 132, 6, 5, 0.6, wp)])


NPC_POSITIONS = {
    "ws_s_tomas":        (98, 78),      # Tomas Quispe, a mountain guide from Huaraz who came through with Ximena
    "ws_s_kirin_vael":   (50, 98),      # Apprentice Vael Frostquill, Magister Coldspark's watcher at Mazthoril
    "ws_s_watcher_ise":  (130, 128),    # Watcher Ise Nightfrost, holding the mouth of Darkwhisper Gorge
    "ws_s_hyjal_aeris":  (34, 148),     # Aeris Greenwarden, the druid keeping watch at the Hyjal border
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(42, 92): ("ent_door_crystal_rift", 9, 7), (124, 158): ("ent_fel_obsidian_cave", 9, 7)}

SUBZONES = [
    ("The Southern Snows", 0, 0, 200, 180, "Winterspring South"),
    ("The Moraine", 40, 20, 120, 34, None),
    ("The Glacier Foot", 82, 64, 44, 44, None),
    ("The Mazthoril Slopes", 12, 72, 46, 40, None),
    ("The Hyjal Border", 0, 132, 56, 48, None),
    ("The Darkwhisper Approach", 104, 120, 50, 60, None),
    ("The Frostsaber Run", 150, 70, 44, 50, None),
]

TREES = {
    "big":   [(PS + "ps_snow_pines.png", 11), (AS + "asp_pine_tall.png", 12), (PS + "ps_snow_pines.png", 12)],
    "mid":   [(AS + "asp_pine_young.png", 8), (MG + "mg_pine.png", 10), (PS + "ps_snow_pines.png", 9)],
    "small": [(AS + "asp_pine_krummholz.png", 6), (PS + "ps_frozen_dead_tree.png", 7), (AS + "asp_pine_bent.png", 7)],
    "woods": [(PS + "ps_snow_pines.png", 11), (AS + "asp_pine_tall.png", 12), (AS + "asp_pine_young.png", 9)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "A glacier comes down to its moraine here, and the blue dragons keep the caves in the "
                             "mountain beside it. Far south a black gorge burns green, and south-west the winter stops "
                             "at a wall of pale light.",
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
    E.scatter_trees(L, TREES, seed=6401, spacing=5.8, grove_keep=0.55)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


#: no trees on the lake, the moraine below the icefall or the gorge floor
NO_TREES = [(104, 92, 16, 14), (124, 156, 6, 20)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in CLEARINGS + NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Moraine boulders, talus, ice blocks, dead scrub. Less is more."""
    import random
    rnd = random.Random(6403)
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
        elif n["ice"] < 10 and r < 0.034:
            n["ice"] += bool(L.prop("ps_ice_boulder_frozen", x, y, 3, path_dir=PS, solid=False, nudge=0))
        elif n["scrub"] < 10 and r < 0.042:
            n["scrub"] += bool(L.prop("asp_dead_scrub", x, y, 2, path_dir=AS, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (20, 30), (88, 30), (184, 20), (60, 64), (150, 54), (180, 84), (74, 120), (110, 112), (52, 136),
    (166, 134), (184, 164), (20, 124), (94, 154),
]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


def dress(L):
    P_ = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=PS, **kw)        # noqa: E731
    A = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=AS, **kw)         # noqa: E731
    F = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=FW, **kw)         # noqa: E731
    M = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=MG, **kw)         # noqa: E731
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)         # noqa: E731

    # ---- the two ways in
    C("ent_gate_snowpine", 30, 6, 7, solid=False, road_ok=True)
    C("ent_gate_snowpine", 170, 6, 7, solid=False, road_ok=True)
    # ---- the glacier foot: the icefall's blocks, the moraine, the guide's camp
    P_("ps_glacier_seracs", 96, 70, 7, solid="core")
    P_("ps_glacier_seracs", 112, 70, 7, solid="core")
    P_("ps_glacier_seracs", 104, 68, 8, solid="core")
    P_("ps_ice_boulder_frozen", 90, 80, 4, solid="core")
    P_("ps_ice_boulder_frozen", 118, 80, 4, solid="core")
    P_("ps_stone_hearth", 104, 84, 3, solid="core")
    P_("ps_hide_rack", 110, 86, 4, solid="core")
    A("tau_hide_tent_small", 96, 86, 5, solid="core")
    A("asp_talus_pile", 86, 88, 4, solid="core")
    A("asp_talus_pile", 122, 88, 4, solid="core")
    # ---- Mazthoril: the door in the mountain's east face, blue crystal in the rock, frost-runed stones
    P_("ps_crystal_wardstone", 48, 90, 5, solid="core")
    P_("ps_crystal_wardstone", 50, 102, 5, solid="core")
    P_("ps_frozen_waterfall", 56, 82, 8, solid="core")
    P_("ps_elven_arch", 46, 84, 6, solid="core")
    P_("ps_ice_boulder_frozen", 54, 94, 4, solid="core")
    # ---- the Hyjal border: the trees go great and green, old wardstones, a wall of pale light (sealed)
    P_("ps_wardstone", 18, 150, 5, solid="core")
    P_("ps_wardstone", 34, 158, 5, solid="core")
    P_("ps_broken_wardstone", 26, 146, 4, solid="core")
    F("fw_ashenvale_tree", 14, 164, 11, solid="core")
    F("fw_ashenvale_tree", 30, 168, 11, solid="core")
    F("fw_half_cleansed_tree", 40, 156, 9, solid="core")
    F("fw_moonflowers", 22, 156, 2, solid=False)
    C("ent_runed_waygate", 22, 170, 9, solid="core")
    # ---- Darkwhisper Gorge: broken stones at the mouth, the fel coming up, demon bones, the door at the end
    P_("ps_broken_wardstone", 126, 134, 4, solid="core")
    M("mg_elven_pillar", 136, 128, 6, solid="core")
    F("fw_fel_crystals", 122, 148, 4, solid="core")
    F("fw_fel_crystals", 128, 168, 4, solid="core")
    F("fw_fel_brazier", 118, 170, 4, solid="core")
    F("fw_demon_bones", 128, 144, 3, solid=False)
    F("fw_fel_pool", 126, 170, 3, solid="core")
    F("fw_fel_obelisk", 120, 140, 7, solid="core")
    # ---- the Frostsaber Run: open snow, bones of the cats' kills
    P_("ps_bone_heap_snow", 162, 92, 3, solid="core")
    P_("ps_bone_heap_snow", 172, 102, 3, solid="core")
    A("asp_elk_skull", 160, 104, 3, solid="core")
    P_("ps_mammoth_skull", 70, 40, 4, solid="core")


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_winterspring_south():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
