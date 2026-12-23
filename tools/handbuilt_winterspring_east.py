"""
Hand-built Winterspring East (200x180), levels 56-58 (docs/winterspring_brief.md). Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

MORE HOLES THAN GROUND. The muskeg fills the whole middle of the map now: hundreds of small round black ponds, packed so close there's only a
strip of moss and snow between one and the next, so from above it's a piece of lace. The caribou know the way through it. Everybody else goes
in circles, and the frost giants just walk straight across.

Kyle, 4 Dec 2026: four zones round one huge Everlook. You come in here out of Everlook's east gate, on the west edge; and the west side of this
map has a way north into Winterspring North and a way south into Winterspring South (the ring).

    The Everlook Road ..... west edge (2,92): out of Everlook's east gate, east across the snow
    Owl Wing Thicket ...... north (78,38): the oldest, darkest spruce in Winterspring, grown in a ring with one way in
    Winterfall Village .... north-east (150,40): the Winterfall's home, and where the rot is worst
    The Muskeg ............ the middle (98,108): the ponds
    The Ice Thistle Hills . south-east (152,134): bare wind-scoured crests, the yetis, and their caves (170,140)
    Frostwhisper Gorge .... south (102,158): a cold gorge, and the Watchers' camp at its mouth
    The North and South ways  the west side: up to Winterspring North (26,2), down to Winterspring South (26,177)

HARD CONTRACTS (world/portal_manager.py): Everlook (2,92), Winterspring North (26,2), Winterspring South (26,177), the Ice Thistle Caves
(170,140). The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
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

LUSH = 0.0
PAVED_PATCHES = [(102, 150, 4, 3)]
BURNED_PATCHES = [(102, 150, 3, 3), (128, 46, 5, 4)]
CORRUPT_PATCHES = [(150, 42, 15, 11), (160, 62, 6, 7), (140, 76, 5, 6)]
BLUEBELL_PATCHES = [(86, 112, 9, 5), (108, 106, 7, 4), (70, 122, 6, 4), (124, 116, 6, 4)]

ROADS = {
    # the main road: out of Everlook's east gate, past the muskeg's north edge, up to Winterfall Village
    "main":      ([(1, 92), (20, 92), (38, 88), (56, 78), (76, 70), (98, 68), (118, 62), (134, 52), (150, 44)], 3.4),
    # the west side's way north to Winterspring North
    "north":     ([(20, 92), (22, 74), (28, 54), (24, 34), (26, 14), (26, 1)], 3.0),
    # and south to Winterspring South
    "south":     ([(20, 92), (24, 112), (20, 132), (27, 154), (26, 178)], 3.0),
    # off the main road north into Owl Wing Thicket
    "thicket":   ([(72, 71), (76, 60), (78, 50), (78, 40)], 2.4),
    # the caribou's way through the ponds, to the hills and the gorge
    "muskeg":    ([(56, 78), (66, 92), (80, 102), (94, 114), (110, 118), (126, 122), (142, 128), (156, 134)], 2.6),
    # up into the Ice Thistle Hills to the caves
    "hills":     ([(156, 134), (162, 142), (170, 143)], 2.4),
    # off the muskeg trail south into Frostwhisper Gorge
    "gorge":     ([(110, 118), (106, 132), (104, 146), (102, 158), (103, 168)], 2.6),
}
RIVERS, FORDS, WOODS, BELTS, LAKES, DEEP_SHRINK = [], [], [], [], {}, {}
S = Shapes(W, H, seed=56)
MUSKEG = S.poly([(44, 100), (56, 88), (76, 80), (100, 76), (124, 74), (142, 80), (160, 92), (170, 106), (160, 118), (138, 118), (124, 130), (114, 134), (92, 132), (78, 138), (56, 134), (42, 120)], 3, seed=1)
_FEET = [(84, 98, 5), (71, 110, 5), (94, 112, 4.5), (98, 110, 5), (150, 125, 6), (151, 74, 5), (124, 60, 5), (98, 148, 6)]


def _ponds():
    """Kettle ponds: no two alike. Some are puddles, some are long, and here and there two or three have run together."""
    out, rnd = [], np.random.default_rng(9)
    road = E.Spec("r", W, H, ROADS)
    for i, (x, y) in enumerate(S.scatter(40, 72, 174, 142, 7.4, seed=2, jitter=0.44)):
        r = float(rnd.choice([1.5, 2.2, 2.9, 3.6, 4.6], p=[.2, .25, .25, .2, .1]))
        if MUSKEG(np.array([x]), np.array([y]))[0] < 0.5 or road.road_dist(np.array([[x]]), np.array([[y]]))[0, 0] > -(r + 2.0):
            continue
        if any(np.hypot(x - a, y - b) < r + k + 0.6 for a, b, k in _FEET):
            continue
        rot = float(rnd.uniform(0, 180))
        out.append(S.ell(x, y, r * float(rnd.uniform(1.0, 1.35)), r * float(rnd.uniform(0.55, 0.95)), rot, min(1.0, r * 0.34), seed=3 + i % 9))
    return S.many(out)


PONDS = _ponds()
#: the thicket, grown in a ring: the oldest trees are the outside ones
THICKET = S.ring(79, 37, 17.5, 12, 1.6, seed=13, squash=0.84) - S.stroke([(78, 40), (78, 66)], 6, smooth=False)
SPRUCE = S.many([THICKET, S.poly([(38, 60), (46, 56), (50, 68), (42, 74)], 1.4, seed=14), S.poly([(168, 60), (182, 56), (186, 74), (174, 80), (168, 72)], 1.8, seed=15), S.poly([(36, 136), (46, 140), (48, 158), (38, 156)], 1.6, seed=16),
                 S.poly([(64, 146), (78, 146), (80, 158), (66, 160)], 1.6, seed=17), S.poly([(112, 18), (124, 16), (128, 34), (116, 38)], 1.6, seed=18), S.poly([(124, 142), (132, 140), (136, 154), (128, 156)], 1.4, seed=19)])
#: the Ice Thistle crests: long knife-backed ridges, all leaning the one way
CRESTS = S.boats(134, 114, 200, 172, 15, 68, seed=5, size=(13, 22), thick=0.18, clear=lambda x, y, ln: any(np.hypot(x - a, y - b) < k for a, b, k in (
    (150, 125, 12), (156, 134, 9), (160, 143, 10), (170, 142, 10))) or x - 134 + (y - 114) < 14 or E.Spec("r", W, H, ROADS).road_dist(np.array([[x]]), np.array([[y]]))[0, 0] > -4)
GORGE = S.poly([(88, 200), (90, 172), (93, 158), (92, 146), (97, 142), (112, 142), (116, 150), (112, 160), (114, 172), (118, 200)], 1.0, seed=20)
GORGE_WALLS = S.poly([(74, 200), (78, 170), (84, 156), (84, 142), (92, 138), (116, 138), (124, 146), (120, 160), (126, 174), (128, 200)], 1.6, seed=21) - GORGE - S.stroke([(107, 130), (105, 150)], 10, smooth=False)
HILLS = S.many([S.poly([(-20, -20), (17, -20), (15, 20), (12, 40), (14, 60), (10, 84), (-20, 85)], 2.2, seed=22), S.poly([(-20, 100), (8, 100), (13, 116), (9, 136), (15, 156), (14, 200), (-20, 200)], 2.2, seed=23),
                S.poly([(36, -20), (220, -20), (220, 60), (192, 58), (186, 40), (194, 24), (176, 14), (150, 18), (134, 8), (110, 12), (88, 6), (62, 12), (48, 6), (38, 12)], 2.4, seed=24),
                S.poly([(220, 60), (220, 200), (128, 200), (130, 174), (150, 166), (170, 170), (186, 162), (193, 140), (188, 120), (194, 98), (188, 80)], 2.2, seed=25), S.poly([(38, 200), (38, 170), (54, 164), (74, 168), (80, 200)], 2.0, seed=26),
                S.ell(40, 46, 6, 8, 0, 1.4, seed=27), S.ell(118, 44, 5, 4, 0, 1.0, seed=28)])
CLEARINGS = [(78, 38, 9, 7), (150, 42, 20, 13), (156, 134, 12, 8), (103, 158, 8, 12), (8, 92, 8, 7)]
GAPS = [("ell", 2, 92, 6, 6), ("ell", 26, 2, 6, 6), ("ell", 26, 177, 6, 6), ("ell", 170, 142, 6, 5), ("ell", 150, 42, 19, 12), ("ell", 172, 96, 5, 4), ("ell", 172, 95, 6, 5)]
SPEC = ZoneSpec(NAME, W, H, ROADS, clearings=CLEARINGS, gaps=GAPS, rock=HILLS + CRESTS + GORGE_WALLS, water=PONDS, water_deep=0.9, wood=SPRUCE)
dress_module(globals(), SPEC, sunk=[(GORGE, 2.2)], rock_h=2.6,
             ground=[("snow", ("cold_lands/ground/cl_snow_wind.png", 1.22, 0.85), S.rect(-20, -20, 220, 200), 0.93), ("drift", ("cold_lands/ground/cl_snow_trampled.png", 1.14, 0.85), S.rect(-20, -20, 220, 200), 0.80), ("moss", ("cold_lands/ground/cl_sphagnum.png", 0.95), MUSKEG, 1.15, 5.0), ("peat", ("cold_lands/ground/cl_peat_water.png", 0.8), PONDS.grow(0.9) - PONDS, 1.9, 0.4),
                     ("scour", "cold_lands/ground/cl_scree_snow.png", S.poly([(136, 116), (200, 104), (200, 172), (140, 168), (134, 140)], 3, seed=29), 1.0, 6.0), ("cold", ("cold_lands/ground/cl_stone_frost.png", 0.72), GORGE, 1.5, 1.6)],
             floor=[("under", ("cold_lands/ground/cl_snow_wind.png", 0.86, 0.9), SPRUCE), ("black", ("cold_lands/ground/cl_mere_deep.png", 0.62), PONDS.grow(-0.5))])


def plaza_field(P, wp):
    """The Watchers' ring at the gorge mouth."""
    return P.blob(102, 150, 4, 3, 0.6, wp)


def satyr_field(P, wp):
    """Trodden snow: the Winterfall's village yards, the owls' roost floor, the Ice Thistle crossing."""
    return np.maximum.reduce([P.blob(150, 42, 13, 9, 0.6, wp), P.blob(78, 38, 7, 5, 0.6, wp),
                              P.blob(156, 134, 6, 5, 0.6, wp)])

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
    ys, xs = np.mgrid[0:H, 0:W]
    L.free_mask &= (PONDS.grow(-1.2) + GORGE)(xs + 0.5, ys + 0.5) < -1.5                    # nothing grows there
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
    (36, 70), (60, 26), (100, 30), (118, 46), (172, 36), (186, 84), (150, 100), (46, 128), (54, 146),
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
    L.deco("fw_dead_ironwood", 91, 33, 10, path_dir=FW)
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
