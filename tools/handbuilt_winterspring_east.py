"""
Hand-built Winterspring East (200x180), levels 56-58: Owl Wing Thicket, Winterfall Village, the muskeg, the Ice
Thistle Hills and Frostwhisper Gorge (docs/winterspring_brief.md).

Kyle, 4 Dec 2026: four zones round one huge Everlook. You come in here out of Everlook's east gate, on the west edge;
and the west side of this map has a way north into Winterspring North and a way south into Winterspring South (the
ring). The Earth that came through is the Yukon and Alaska, land only: here it's the muskeg, a wide wet flat of black
spruce, kettle ponds and cotton grass under the snow, in the middle of the map. It keeps WoW's shape: Owl Wing Thicket
north of the road, Winterfall Village in the north-east, the Ice Thistle Hills to the south-east, Frostwhisper Gorge
cut into the south.

    The Everlook Road ..... west edge (2,92): out of Everlook's east gate, east across the snow
    Owl Wing Thicket ...... north (78,38): the oldest, darkest spruce in Winterspring, and the giant owls' roost
    Winterfall Village .... north-east (150,40): the Winterfall's home, and where the rot is worst
    The Muskeg ............ the middle (94,104): black spruce, kettle ponds and frozen bog
    The Ice Thistle Hills . south-east (152,134): bare wind-scoured hills, the yetis, and their caves (the East cave)
    Frostwhisper Gorge .... south (102,158): a cold gorge, and the Watchers' camp at its mouth
    The North and South ways  the west side: up to Winterspring North (26,2), down to Winterspring South (26,177)

THE ART is what the game already has (docs/winterspring_art_audit.md), the same kit as West: the ground paints from
cold_lands and aspen (WINTERSPRING_SHEET), the Long Winter's snow set, the aspen conifers, the Timbermaw buildings for
the Winterfall's village (theirs is the same people's work, gone wrong), Felwood's corruption, the night elf kit for
the Watchers. Owl Wing Thicket is a roost of the giant owls already drawn (the audit's open point: owlkin aren't).

HARD CONTRACTS (world/portal_manager.py)
  portals  Everlook (2,92) <-> its east gate (158,60); Winterspring North (26,2), Winterspring South (26,177) and the
           Ice Thistle Caves (170,140) <-> their own doors as each map goes in
"""
import numpy as np

from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/winterspring/baked_east"
NAME = "Winterspring East"
W, H = 200, 180
PS = "assets/tiles/plaguelands_secrets/props/"   # the Long Winter's snow and ice
AS = "assets/tiles/aspen/props/"                 # conifers, creeks, beaver lodges, boulders
FW = "assets/tiles/felwood/props/"               # the Winterfall's corruption
MG = "assets/tiles/moonglade/props/"
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"

#: every way out of the map; the ones whose maps aren't built yet are added to the portal table as they go in
PORTALS = {(2, 92): "Everlook", (26, 2): "Winterspring North", (26, 177): "Winterspring South",
           (170, 140): "The Ice Thistle Caves"}
ARRIVALS = [(5, 92), (26, 5), (26, 174), (170, 143)]
START = (8, 92)       # just inside from Everlook: everything must be reachable from here

# ------------------------------------------------------------------ the plan
ROADS = {
    # the main road: out of Everlook's east gate, past the muskeg's north edge, up to Winterfall Village
    "main":      ([(1, 92), (20, 92), (40, 90), (60, 86), (80, 82), (100, 76), (118, 66), (134, 54),
                   (150, 44)], 3.4),
    # the west side's way north to Winterspring North
    "north":     ([(20, 92), (24, 74), (26, 54), (26, 34), (26, 14), (26, 1)], 3.0),
    # and south to Winterspring South
    "south":     ([(20, 92), (22, 112), (24, 132), (26, 154), (26, 178)], 3.0),
    # off the main road north into Owl Wing Thicket
    "thicket":   ([(70, 84), (74, 66), (78, 50), (78, 40)], 2.4),
    # down from the main road across the muskeg's boardless trail to the hills and the gorge
    "muskeg":    ([(60, 86), (72, 100), (90, 110), (108, 116), (126, 122), (144, 130), (156, 134)], 2.6),
    # up into the Ice Thistle Hills to the caves
    "hills":     ([(156, 134), (164, 138), (170, 140)], 2.4),
    # off the muskeg trail south into Frostwhisper Gorge
    "gorge":     ([(108, 116), (106, 132), (104, 146), (102, 158), (100, 170)], 2.6),
}

RIVERS = [   # the creek off Winterfall's ridge down through the muskeg
    ([(176, 2), (168, 20), (158, 52), (146, 74), (128, 92), (110, 100), (94, 104)], 2.6, 1.0),
]
FORDS = [(131, 90, 6), (154, 60, 5)]

LAKES = {"kettle": [(94, 104, 9, 6, 0.3, 0.5), (76, 116, 6, 4, 0, 1.4), (116, 98, 5, 4, 0, 2.2),
                    (60, 128, 5, 4, 0, 0.8), (128, 108, 4, 3, 0, 2.9)],
         "tarn": [(178, 96, 6, 5, 0, 1.1)]}
DEEP_SHRINK = {"kettle": 2.6, "tarn": 2.2}

# ---- rock: the hills round the edge, the Ice Thistle crests, the gorge's two walls
MESAS = [
    (8, 30, 8, 18, 0), (8, 150, 8, 14, 0), (110, 10, 18, 8, 0), (196, 50, 6, 18, 0),       # the edges
    (196, 120, 6, 16, 0), (60, 172, 16, 7, 0), (160, 174, 18, 7, 0),
    (140, 124, 7, 6, 0), (164, 120, 8, 6, 0), (182, 140, 7, 10, 0), (150, 152, 9, 6, 0),   # the Ice Thistle crests
    (172, 160, 7, 5, 0), (134, 142, 5, 4, 0),
    (90, 158, 6, 12, 0), (116, 160, 6, 12, 0),                                             # Frostwhisper's walls
    (48, 46, 5, 5, 0), (120, 30, 5, 4, 0),
]
RIDGES = [
    ([(94, 146), (92, 156), (94, 168)], 2.2),     # the gorge's west lip
    ([(112, 146), (114, 156), (112, 168)], 2.2),  # and its east lip
]

# ---- the boreal forest (cx, cy, rx, ry, rot, phase): Owl Wing Thicket is the big one
WOODS = [
    (78, 38, 22, 16, 0, 1.0), (46, 66, 8, 10, 0, 2.0), (176, 70, 8, 10, 0, 0.6), (140, 84, 8, 6, 0, 2.3),
    (52, 112, 8, 9, 0, 1.1), (80, 136, 9, 7, 0, 0.2), (130, 18, 10, 7, 0, 2.6), (46, 150, 7, 9, 0, 1.7),
    (176, 18, 7, 6, 0, 0.9), (120, 138, 6, 6, 0, 2.2),
]
BELTS = []
CLEARINGS = [   # carved back out of the forest
    (8, 92, 8, 6),              # inside Everlook's gate
    (78, 38, 10, 8),            # the owls' roost in the thicket
    (150, 42, 16, 12),          # Winterfall Village
    (94, 104, 14, 9),           # the muskeg round the big kettle
    (156, 134, 9, 7),           # the Ice Thistle crossing
    (102, 150, 6, 6),           # the Watchers' camp at the gorge mouth
    (102, 166, 6, 6),           # the gorge floor
    (26, 10, 7, 8),             # the north way out
    (26, 170, 7, 8),            # the south way out
]
#: cotton grass and frost moss on the muskeg
BLUEBELL_PATCHES = [(86, 112, 9, 5), (108, 106, 7, 4), (70, 122, 6, 4), (124, 116, 6, 4)]
#: the Winterfall's rot, soaked into their village and running down the creek
CORRUPT_PATCHES = [(150, 42, 15, 11), (160, 62, 6, 7), (140, 76, 5, 6)]
#: old fire: the Watchers' camp, a burned stand by the village
BURNED_PATCHES = [(102, 150, 3, 3), (128, 46, 5, 4)]
#: the Watchers' ring of standing stones
PAVED_PATCHES = [(102, 150, 4, 3)]
LUSH = 0.0

GAPS = [
    ("ell", 2, 92, 7, 6), ("ell", 26, 2, 6, 6), ("ell", 26, 177, 6, 6), ("ell", 170, 140, 6, 5),
    ("ell", 150, 42, 12, 9), ("ell", 78, 38, 8, 6), ("ell", 102, 158, 4, 12),
]

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 7, "east": 6, "south": 7, "west": 6}, gaps=GAPS, fords=FORDS,
              thicket=None)


def plaza_field(P, wp):
    """The Watchers' ring at the gorge mouth."""
    return P.blob(102, 150, 4, 3, 0.6, wp)


def satyr_field(P, wp):
    """Trodden snow: the Winterfall's village yards, the owls' roost floor, the Ice Thistle crossing."""
    return np.maximum.reduce([P.blob(150, 42, 13, 9, 0.6, wp), P.blob(78, 38, 7, 5, 0.6, wp),
                              P.blob(156, 134, 6, 5, 0.6, wp)])


#: the people out in the zone (Everlook gives most of the quests; tools/build_winterspring_people.py)
NPC_POSITIONS = {
    "ws_e_tm_burr":      (124, 60),     # Burr Ashpelt, the Timbermaw scout watching his cousins' village
    "ws_e_owl_maelis":   (72, 42),      # Maelis Featherveil, a druid keeping the owls' roost
    "ws_e_muskeg_june":  (84, 98),      # June Tetlichi, a Fort McPherson transplant who reads the muskeg
    "ws_e_watcher_ryn":  (98, 148),     # Watcher Ryn Coldvigil, at the mouth of Frostwhisper Gorge
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(170, 140): ("ent_door_ice_steps_b", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Frozen Reach", 0, 0, 200, 180, "Winterspring East"),
    ("The Everlook Road", 0, 80, 60, 24, None),
    ("Owl Wing Thicket", 54, 18, 50, 40, None),
    ("Winterfall Village", 128, 22, 46, 40, None),
    ("The Winterfall Creek", 130, 60, 40, 30, None),
    ("The Muskeg", 60, 94, 76, 34, None),
    ("The Ice Thistle Hills", 130, 116, 66, 54, None),
    ("Frostwhisper Gorge", 88, 140, 32, 40, None),
]

TREES = {
    "big":   [(PS + "ps_snow_pines.png", 11), (AS + "asp_pine_tall.png", 12), (PS + "ps_snow_pines.png", 12)],
    "mid":   [(AS + "asp_pine_young.png", 8), (MG + "mg_pine.png", 10), (PS + "ps_snow_pines.png", 9)],
    "small": [(AS + "asp_pine_krummholz.png", 6), (PS + "ps_frozen_dead_tree.png", 7), (AS + "asp_pine_bent.png", 7)],
    "woods": [(PS + "ps_snow_pines.png", 11), (AS + "asp_pine_tall.png", 12), (AS + "asp_pine_young.png", 9)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Old dark spruce full of owls, a wide frozen muskeg, and the Winterfall's village gone "
                             "black at the edges. South, the hills are bare and something big lives in them.",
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
    E.scatter_trees(L, TREES, seed=6201, spacing=5.4, grove_keep=0.6)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


#: no trees on the big kettle's ice or the gorge floor
NO_TREES = [(94, 104, 12, 8), (102, 160, 5, 12)]


def open_ground(L):
    """No trees in the clearings: the places the quests send you to are dressed by hand and stay open."""
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in CLEARINGS + NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """A little ground clutter: snowy boulders, deadfall, talus, the odd frozen stump. Less is more."""
    import random
    rnd = random.Random(6203)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"boulder": 0, "deadfall": 0, "talus": 0, "ice": 0, "reed": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["boulder"] < 16 and r < 0.012:
            n["boulder"] += bool(L.prop("ps_snow_boulder", x, y, 3, path_dir=PS, solid=False, nudge=0))
        elif n["deadfall"] < 10 and r < 0.024:
            n["deadfall"] += bool(L.prop("asp_deadfall_pile", x, y, 3, path_dir=AS, solid=False, nudge=0))
        elif n["talus"] < 12 and r < 0.034:
            n["talus"] += bool(L.prop("asp_boulder_lichen", x, y, 3, path_dir=AS, solid=False, nudge=0))
        elif n["ice"] < 8 and r < 0.040:
            n["ice"] += bool(L.prop("ps_ice_boulder_frozen", x, y, 3, path_dir=PS, solid=False, nudge=0))
        elif n["reed"] < 10 and r < 0.048 and 60 < x < 136 and 94 < y < 128:
            n["reed"] += bool(L.prop("ps_reed_clump", x, y, 2, path_dir=PS, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (36, 70), (60, 26), (100, 30), (118, 46), (172, 36), (186, 84), (150, 100), (46, 128), (72, 150),
    (136, 160), (186, 160), (122, 132), (40, 168),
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
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)        # noqa: E731

    # ---- the Everlook Road: the goblins' gate behind you, a toll cairn
    C("ent_gate_goblin_port", 6, 92, 8, solid=False, road_ok=True)
    A("asp_talus_pile", 16, 84, 4, solid="core")
    # ---- Owl Wing Thicket: the roost, a ring of the oldest trees, feathers and pellets, a druid's lean-to
    F("fw_dead_ironwood", 70, 32, 10, solid="core")
    F("fw_dead_ironwood", 90, 30, 10, solid="core")
    F("fw_ashenvale_tree", 88, 44, 9, solid="core")
    M("mg_pine", 62, 42, 9, solid="core")
    P_("ps_bone_heap_snow", 80, 36, 3, solid="core")
    P_("ps_stone_hearth", 68, 40, 3, solid="core")
    F("fw_moonflowers", 76, 42, 2, solid=False)
    # ---- Winterfall Village: the Timbermaw's own buildings, turned; the rot round them, the totems split
    B("tm_long_hall", 150, 34, 9, solid="core")
    B("tm_round_den", 138, 40, 6, solid="core")
    B("tm_round_den", 162, 40, 6, solid="core")
    B("tm_round_den", 144, 52, 6, solid="core")
    B("tm_cave_lodge", 136, 28, 8, solid="core")
    B("tm_drum_circle", 150, 46, 4, solid="core")
    B("tm_great_totem", 156, 52, 8, solid="core")
    B("tm_fel_crack", 146, 44, 3, solid=False)
    B("tm_smoke_pot", 158, 46, 3, solid="core")
    B("tm_tannery", 132, 58, 6, solid="core")
    F("fw_deadwood_totem", 132, 48, 7, solid="core")
    F("fw_deadwood_totem", 168, 50, 7, solid="core")
    F("fw_fel_mushrooms", 140, 46, 3, solid="core")
    F("fw_fel_pool", 160, 58, 3, solid="core")
    F("fw_corrupted_tree", 172, 44, 8, solid="core")
    F("fw_corrupted_log", 130, 40, 3, solid="core")
    F("fw_fel_brazier", 142, 34, 4, solid="core")
    F("fw_demon_bones", 166, 56, 3, solid=False)
    # ---- the creek below the village carries the rot down
    F("fw_fel_crystals", 158, 64, 4, solid="core")
    F("fw_corrupted_log", 142, 76, 3, solid="core")
    A("asp_beaver_lodge", 126, 94, 4, solid="core")
    # ---- the muskeg: kettle ponds, ice holes, the bog-oak stumps and lanterns of whoever passed this way
    P_("ps_bog_oak_stump", 80, 108, 3, solid="core")
    P_("ps_bog_oak_stump", 110, 112, 3, solid="core")
    P_("ps_mammoth_skull", 104, 96, 4, solid="core")
    A("asp_willow_thicket", 70, 110, 4, solid="core")
    A("asp_willow_thicket", 120, 104, 4, solid="core")
    A("asp_dead_scrub", 88, 118, 3, solid=False)
    # ---- the Ice Thistle Hills: bare crests, bones, the yetis' cave under the high crest
    P_("ps_bone_heap_snow", 150, 128, 3, solid="core")
    P_("ps_bone_heap_snow", 162, 146, 3, solid="core")
    P_("ps_glacier_seracs", 178, 128, 6, solid="core")
    P_("ps_ice_boulder_frozen", 166, 132, 4, solid="core")
    A("asp_elk_skull", 146, 138, 3, solid="core")
    A("asp_dead_scrub", 156, 124, 3, solid=False)
    A("asp_dead_scrub", 140, 148, 3, solid=False)
    # ---- Frostwhisper Gorge: the Watchers' standing stones at the mouth, a ward gone dark on the floor
    C("ent_gate_standing_stones", 102, 144, 7, solid=False, road_ok=True)
    P_("ps_ranger_lodge", 94, 152, 7, solid="core")
    M("mg_elven_pillar", 108, 150, 6, solid="core")
    P_("ps_broken_wardstone", 102, 164, 4, solid="core")
    # ---- out on the snow: what the permafrost gives up
    P_("ps_mammoth_skull", 40, 120, 4, solid="core")
    P_("ps_frozen_waterfall", 140, 10, 9, solid="core")
    A("asp_talus_pile", 186, 106, 4, solid="core")
    A("asp_talus_pile", 52, 40, 4, solid="core")
    # ---- the ways out north and south
    C("ent_gate_snowpine", 26, 6, 7, solid=False, road_ok=True)
    C("ent_gate_snowpine", 26, 172, 7, solid=False, road_ok=True)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_winterspring_east():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
