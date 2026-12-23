"""
Hand-built Wetlands South (200x170), levels 33-37: the bayou proper, laid over the Wetlands' south by the Integration
(claude/wetlands_plan.md).

Kyle, 8 Dec 2026: the Wetlands are 30-37, split through Menethil so a level 30 never walks into a 37; this half is
33-37 and every subzone keeps to its own band. The graft is a south Louisiana bayou: black water, cypress hung with
moss, sawgrass and duckweed, alligators in with the crocolisks. It drowned the bottom of Grim Batol; the Dragonmaw's
red dragons broke loose and nest out here, and the Dragonmaw are hunting them. The bayou families' landing is the one
friendly place on the map.

THE RIVER THAT CAN'T MAKE ITS MIND UP (redrawn 23 Dec 2026). Black Water isn't a lake, it's a river, and it comes out of the
Drowned Pens and takes eleven bends to cross forty minutes' walk. Every so often it gets bored with a bend and cuts straight
through the neck of it, and the bend stays behind, full of black water and going nowhere, in the shape of a horseshoe.
There are seven of those. Something big lives in most of them, and the loose reds nest in the middle of two, because
there's only one way in.

    The North Road ........ north edge (124,2): up into Wetlands North
    The Menethil Road ..... west edge (2,30): to Menethil Harbor's south gate
    The Families' Landing . west (40,62): the bayou families' camp on the one dry bank for a mile
    The Sawgrass Flats .... north middle (84,36): open sawgrass and wading water, the easy country
    Black Water ........... the middle (100,90): channels and cypress, deep water you cross on logs and boardwalks
    The Angerfang Camp .... north-east (146,40): the Dragonmaw's war camp
    The Drowned Pens ...... east (166,76): the flooded mouth of Grim Batol's dragon pens (the cave)
    Grim Batol ............ the east edge (192,56): the fortress door, sealed (a door for now, like Blackrock Mountain)
    The Nesting Isles ..... south-east (136,132): the loose reds' nests on islands in the black water
    The Cypress Deeps ..... south-west (52,136): the oldest, darkest stand, where the gators are biggest
    The Dun Algaz Pass .... the south-east corner (196,150): east into the Badlands, when the Badlands go in

HARD CONTRACTS (world/portal_manager.py)
  (124, 2)    <-> Wetlands North        its south road (124,168)
  (2, 30)     <-> Menethil Harbor       its south gate (112,108)
  (168, 70)   <-> The Drowned Pens      the cave
  (196, 150)  <-> Badlands North        the Dun Algaz pass, when the Badlands go in (fails safe until then)
"""
import math
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module, thin
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/wetlands/baked_south"
NAME = "Wetlands South"
W, H = 200, 170
STV = "assets/tiles/stranglethorn/props/"
FE = "assets/tiles/feralas/props/"
MG = "assets/tiles/moonglade/props/"
NB = "assets/tiles/barrens/props/"
EK = "assets/tiles/eastern_kingdoms/props/"
PS = "assets/tiles/plaguelands_secrets/props/"
WT = "assets/tiles/worldtree/props/"
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"

PORTALS = {(124, 2): "Wetlands North", (2, 30): "Menethil Harbor", (168, 70): "The Drowned Pens",
           (196, 150): "Badlands North"}
ARRIVALS = [(124, 5), (5, 30), (168, 73), (193, 150)]
START = (124, 8)

# ------------------------------------------------------------------ the plan
ROADS = {
    # the old causeway down from the north road, along the flats and east to the pass: the way through the bayou
    "causeway": ([(124, 1), (122, 14), (114, 28), (100, 40), (84, 44), (70, 52), (56, 60), (42, 62)], 3.0),
    # Menethil's road in from the west to the landing
    "menethil": ([(1, 30), (14, 34), (26, 44), (36, 56), (42, 62)], 2.8),
    # east off the causeway to the Dragonmaw camp and on to the Drowned Pens and Grim Batol
    "angerfang": ([(114, 28), (130, 34), (146, 40), (158, 52), (166, 66), (168, 72)], 2.6),
    "batol":    ([(158, 52), (172, 54), (182, 57)], 2.2),
    # the long way south from the landing through the deeps to the nesting isles and the pass
    "deeps":    ([(42, 62), (46, 80), (50, 100), (56, 120), (66, 140), (88, 150), (112, 152), (136, 150),
                  (160, 152), (180, 150), (197, 150)], 2.8),
    # a boardwalk track through Black Water joining the two, past the middle
    "blackwater": ([(84, 44), (92, 62), (100, 80), (104, 100), (108, 122), (112, 150)], 2.4),
}

RIVERS = []
FORDS = []


#: the bayou's broken water: wide wading flats with black cores (cx, cy, rx, ry, rot, phase)
LAKES = {
    "flats": [(90, 30, 14, 6, 0.2, 0.4), (104, 54, 9, 5, -0.3, 1.2), (60, 26, 8, 5, 0.5, 2.0),
              (126, 64, 8, 5, -0.6, 1.6)],
    # the bayou proper: wading water spread wide under the cypress, only its middles deep
    "bayou": [(150, 134, 9, 5, -0.2, 2.2), (92, 156, 10, 4, 0.1, 1.7)],
}
DEEP_SHRINK = {"flats": 3.6, "bayou": 9.0, "black": 2.6}
#: dry hummocks in the bayou where the cypress stands and the gators haul out, and the nesting isles
ISLETS = []

# ---- rock: Grim Batol's mountain on the east edge, the pass's walls, the hill the landing sits under
MESAS = [
    (190, 34, 14, 26, 0), (196, 74, 8, 12, 0),             # Grim Batol's mountain
    (186, 172, 16, 8, 0), (196, 126, 6, 14, 0),            # the pass's walls
    (8, 54, 8, 10, 0),                                     # the bluff above the landing
]
RIDGES = []

# ---- cypress stands too thick to walk through (cx, cy, rx, ry, rot, phase)
WOODS = [
    (70, 140, 12, 8, 0, 1.0), (24, 112, 8, 7, 0, 2.0), (140, 104, 10, 6, 0, 0.6), (96, 70, 6, 6, 0, 2.3),
    (160, 20, 10, 8, 0, 1.1), (30, 20, 8, 8, 0, 0.2), (176, 110, 6, 6, 0, 2.6), (100, 156, 8, 5, 0, 1.7),
    (52, 40, 6, 5, 0, 0.9),
]
BELTS = []
#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear of trees, with its cover in front
HIDDEN_DOOR = (14, 160)

CLEARINGS = [   # carved back out of the cypress
    (124, 8, 7, 7),             # the north road in
    (6, 30, 7, 6),              # the Menethil road in
    (40, 62, 12, 9),            # the families' landing
    (146, 40, 12, 9),           # the Angerfang camp
    (168, 74, 8, 6),            # the Drowned Pens' mouth
    (184, 56, 7, 6),            # Grim Batol's door
    (124, 130, 6, 4),           # the nests
    (70, 120, 6, 5),            # the deeps' old cypress
    (192, 150, 7, 6),           # the pass
    (HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5),
]
#: sawgrass across the flats
BLUEBELL_PATCHES = [(84, 36, 18, 8), (60, 30, 10, 6), (110, 44, 10, 5), (30, 90, 8, 5), (130, 70, 8, 5)]
#: the bayou's black bog and duckweed everywhere south of the flats
CORRUPT_PATCHES = [(100, 100, 60, 22), (60, 130, 34, 16), (150, 130, 30, 18), (30, 120, 18, 20), (176, 96, 14, 10)]
#: the Dragonmaw's burned ground round the camp and the nests the reds scorched
BURNED_PATCHES = [(146, 40, 9, 6), (124, 130, 6, 4), (178, 128, 4, 3)]
#: Grim Batol's flagged approach
PAVED_PATCHES = [(184, 56, 6, 4)]
LUSH = 0.0

GAPS = [
    ("ell", 124, 2, 6, 6), ("ell", 2, 30, 6, 5), ("ell", 168, 70, 5, 4), ("ell", 196, 150, 6, 6),
    ("ell", 40, 62, 10, 7), ("ell", 146, 40, 10, 7), ("ell", 184, 56, 6, 5),
]

S = Shapes(W, H, 99)
BLACK_WATER = [(206, 96), (190, 92), (180, 104), (166, 114), (152, 106), (152, 90), (139, 82), (126, 90), (126, 108), (115, 120), (102, 114), (98, 98), (90, 82), (78, 88), (80, 106), (78, 124), (64, 134), (53, 126), (58, 110), (52, 96), (38, 96),
               (32, 112), (36, 128), (24, 138), (10, 132), (-6, 138)]


def _oxbow(x, y, r, opens, squash=0.86):
    """A bend the river left behind: a horseshoe round (x, y), open the way it points (degrees)."""
    a = [math.radians(opens + d) for d in range(48, 313, 12)]
    n = len(a)
    return S.stroke([(x + r * math.cos(t), y + r * math.sin(t) * squash) for t in a], [2.0 + 4.4 * math.sin(math.pi * k / (n - 1)) for k in range(n)], 0.6, seed=int(x) % 9 + 1)


#: the seven horseshoes: (x, y, how big, which way they open)
_BENDS = [(124, 131, 13, -60), (177, 128, 11.5, 200), (96, 138, 10, 20), (40, 146, 9.5, 250), (112, 62, 9, 100), (66, 74, 8, 0), (20, 88, 8, 300)]
_ROADS = S.many([S.stroke(p, w + 2.8) for p, w in ROADS.values()])
_PLACES = S.many([S.ell(x, y, rx, ry, seed=2) for (x, y, rx, ry) in ((40, 62, 12, 9), (146, 40, 12, 9), (168, 74, 8, 7), (184, 56, 7, 6), (HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5), (105, 87, 5, 4), (66, 116, 5, 4))])
RIVER = S.stroke(BLACK_WATER, [9.0, 8.4, 8.0, 8.4, 7.6, 8.0, 8.4, 7.6, 8.2, 8.6, 7.8, 8.0, 8.4, 7.8, 8.0, 8.6, 8.8, 8.0, 7.6, 8.0, 8.2, 8.0, 8.6, 9.4, 10.0, 11.0], 0.8, seed=3)
HORSESHOES = S.many([_oxbow(*b) for b in _BENDS])
BLACK = (RIVER + HORSESHOES) - _ROADS - _PLACES
#: the outside of every bend's been cut away and the inside's silted up
MUD = (RIVER + HORSESHOES).grow(3.2)

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 4, "east": 5, "south": 5, "west": 4}, gaps=GAPS, fords=FORDS,
              thicket=None, water=BLACK, water_deep=1.3, clear=(RIVER + HORSESHOES).grow(1.4))
dress_module(globals(), SPEC, sunk=[(BLACK, 1.1)], rock_h=2.4,
             ground=[("mud", ("feralas/ground/fe_river_mud.png", 0.85, 0.85), MUD, 1.35, 1.8), ("walk", ("azshara/ground/az_plank_walk.png", 0.72, 0.7), _ROADS & (RIVER + HORSESHOES).grow(1.2), 3.4, 0.3)])

def plaza_field(P, wp):
    """Grim Batol's flagged approach."""
    return P.blob(184, 56, 5, 3, 0.6, wp)


def satyr_field(P, wp):
    """Trodden mud: the families' landing, the Dragonmaw camp."""
    return np.maximum(P.blob(40, 62, 9, 6, 0.6, wp), P.blob(146, 40, 9, 6, 0.6, wp))


#: the people out in the zone (Menethil gives most of the quests; tools/build_wetlands_people.py)
NPC_POSITIONS = {
    "ws_odile":          (36, 58),      # Odile Arceneaux, the families' matriarch, who runs the landing
    "ws_thibault":       (46, 66),      # Thibault Arceneaux, her eldest, the families' best tracker
    "ws_defector":       (118, 24),     # a Dragonmaw defector hiding on the flats, waiting for the envoy
    "ws_pens_watcher":   (156, 74),     # a Horde scout watching the Drowned Pens
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(168, 70): ("ent_mangrove_cave", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Bayou", 0, 0, 200, 170, "Wetlands South"),
    ("The Sawgrass Flats", 50, 14, 70, 36, None),
    ("The Families' Landing", 22, 46, 36, 30, None),
    ("Black Water", 60, 62, 100, 60, None),
    ("The Angerfang Camp", 130, 26, 34, 30, None),
    ("The Drowned Pens", 152, 60, 30, 26, None),
    ("Grim Batol's Door", 172, 44, 28, 24, None),
    ("The Nesting Isles", 100, 112, 90, 36, None),
    ("The Cypress Deeps", 0, 116, 90, 54, None),
    ("The Dun Algaz Pass", 172, 136, 28, 34, None),
]

TREES = {
    "big":   [(FE + "fe_moss_curtain_tree.png", 12), (EK + "ek_willow.png", 10), (FE + "fe_giant_tree.png", 11)],
    "mid":   [(FE + "fe_moss_curtain_tree.png", 9), (MG + "mg_willow.png", 9), (EK + "ek_dead_oak.png", 9)],
    "small": [(PS + "ps_bog_oak_stump.png", 4), (FE + "fe_dead_snag.png", 7), (FE + "fe_sinking_tree.png", 7)],
    "woods": [(FE + "fe_moss_curtain_tree.png", 12), (FE + "fe_moss_curtain_tree.png", 10), (EK + "ek_willow.png", 10)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Black water under cypress hung with moss, sawgrass to your waist, and gators lying "
                             "still as logs. The bayou came through with its own people, and the Dragonmaw's "
                             "dragons came out of Grim Batol when the water went in.",
                             "Eastern Kingdoms - The Wetlands", PORTALS, ARRIVALS, NPC_POSITIONS)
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
    thin(L, BLACK.grow(1.2))
    E.scatter_trees(L, TREES, seed=7201, spacing=5.2, grove_keep=0.6)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


NO_TREES = [(124, 8, 7, 7), (40, 62, 12, 8), (146, 40, 12, 8)]


def open_ground(L):
    """No trees in the clearings: the places the quests send you to are dressed by hand and stay open."""
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in CLEARINGS + NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Ground clutter: cattails, reed clumps, mossy logs, cypress knees (stumps). Less is more."""
    import random
    rnd = random.Random(7203)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"cattails": 0, "reeds": 0, "log": 0, "knee": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["cattails"] < 18 and r < 0.014:
            n["cattails"] += bool(L.prop("nb_lily_cattails", x, y, 3, path_dir=NB, solid=False, nudge=0))
        elif n["reeds"] < 14 and r < 0.026:
            n["reeds"] += bool(L.prop("fe_reeds", x, y, 3, path_dir=FE, solid=False, nudge=0))
        elif n["log"] < 10 and r < 0.034:
            n["log"] += bool(L.prop("stv_log_mossy", x, y, 3, path_dir=STV, solid=False, nudge=0))
        elif n["knee"] < 10 and r < 0.042:
            n["knee"] += bool(L.prop("ps_bog_oak_stump", x, y, 3, path_dir=PS, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (20, 40), (66, 18), (100, 20), (170, 30), (130, 84), (88, 98), (30, 100), (60, 158), (146, 160),
    (176, 140), (100, 140), (186, 84), (12, 146),
]


def chests(L):
    """Each on the nearest open ground to its spot."""
    z = L.z
    for (x, y) in CHEST_SPOTS:
        best = min(((dx * dx + dy * dy, x + dx, y + dy) for dx in range(-6, 7) for dy in range(-6, 7)
                    if z.is_walkable(x + dx, y + dy) and z.collision_layer[y + dy][x + dx] is None),
                   default=None)
        if best:
            L.chest(best[1], best[2])


def dress(L):
    S_ = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=STV, **kw)      # noqa: E731
    F = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=FE, **kw)        # noqa: E731
    M = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=MG, **kw)        # noqa: E731
    P_ = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=PS, **kw)       # noqa: E731
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)        # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)       # noqa: E731

    F("fe_sinking_tree", HIDDEN_DOOR[0], HIDDEN_DOOR[1] + 2, 6, solid="core", nudge=0)
    # ---- the ways in
    C("ent_gate_logs", 124, 6, 7, solid=False, road_ok=True)
    C("ent_gate_logs", 6, 32, 7, solid=False, road_ok=True)
    # ---- the Families' Landing: stilt houses on the one dry bank, boats pulled up, fish drying, a fire
    B("ev_home_stilts", 32, 56, 9, solid="core")
    B("ek_fishery_shed", 48, 56, 7, solid="core")
    B("ek_boathouse", 30, 70, 7, solid="core")
    S_("stv_fish_rack", 44, 70, 3, solid="core")
    S_("stv_rowboat", 52, 68, 3, solid="core")
    S_("stv_crab_trap", 26, 64, 3, solid="core")
    S_("stv_lamp_cluster", 40, 66, 4, solid="core")
    P_("ps_bog_lantern_post", 46, 60, 4, solid="core")
    # ---- the Sawgrass Flats: reed beds and a lone dead cypress
    M("mg_reed_bed", 80, 34, 4, solid=False)
    F("fe_reeds", 96, 40, 4, solid=False)
    S_("stv_tree_dead_giant", 70, 30, 8, solid="core")
    # ---- the Angerfang Camp: the Dragonmaw's stockade, chains and cages for the reds, a signal fire
    B("orc_stockade_section", 136, 34, 6, solid="core")
    B("orc_stockade_section", 156, 34, 6, solid="core")
    B("orc_signal_beacon", 152, 46, 8, solid="core")
    B("orc_warbeast_stable", 140, 46, 8, solid="core")
    B("di_cage", 146, 36, 5, solid="core")
    B("kh_chain_anchor", 156, 42, 4, solid="core")
    S_("stv_chain_heap", 132, 42, 3, solid="core")
    S_("stv_cookfire_orc", 146, 42, 3, solid="core")
    L.prop("war_banner", 140, 32, 5, path_dir="assets/tiles/orgrimmar/props/", solid="core")
    # ---- the Drowned Pens' mouth: chains running down into the water
    B("kh_chained_stone", 162, 72, 5, solid="core")
    S_("stv_chain_heap", 174, 74, 3, solid="core")
    # ---- Grim Batol: the fortress door, sealed (no portal yet)
    B("di_ruined_gate", 186, 54, 9, solid="core")
    B("di_brazier", 180, 60, 3, solid="core")
    B("di_brazier", 192, 60, 3, solid="core")
    # ---- the Nesting Isles: the loose reds' nests, bones, scorched snags
    S_("stv_raptor_nest", 122, 132, 4, solid="core")
    S_("stv_raptor_nest", 176, 130, 3, solid="core")
    B("di_rubble", 118, 126, 3, solid="core")
    F("fe_dead_snag", 126, 128, 7, solid="core")
    # ---- the Cypress Deeps: the oldest cypress, moss curtains, a sunken boat
    S_("stv_moss_curtain", 52, 113, 5, solid="core")
    S_("stv_boat_wreck", 24, 119, 4, solid="core")
    F("fe_giant_tree", 70, 120, 12, solid="core")
    # ---- out in Black Water: lily rafts, lanterns the families hung on the channel posts
    P_("ps_bog_lantern_post", 102, 90, 4, solid="core")
    P_("ps_bog_lantern_post", 100, 147, 4, solid="core")
    # ---- the Dun Algaz pass: a dwarven gate in the cliff
    C("ent_gate_stone_pillars", 192, 150, 7, solid=False, road_ok=True)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_wetlands_south():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
