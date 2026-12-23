"""
Hand-built Wetlands North (200x170), levels 30-33: the old Wetlands, with the bayou creeping in along the south
(claude/wetlands_plan.md, claude/badlands_gorge_steppes_brief.md).

Kyle, 8 Dec 2026: new levelling zones for the empty middle of the Eastern Kingdoms, "bit of both" classic and
reimagined, built "one zone at a time"; "wetlands be 30-37 is great". The Earth graft is a southern swamp, a Louisiana
bayou laid over the Wetlands' south; this map is the old country with the bayou only starting, and Wetlands South is
the bayou proper. Art is what the game already has (Kyle: "use old tiles / props... We have 1000s of art props").

THE FAN (redrawn 23 Dec 2026). The Mosshide creek comes down off Dun Modr's hills in one piece, gets to the edge of the
fen and forks, and every branch of it forks again, and by the time it gets to the sea there are nineteen of them. From the
top of the span it's a silver tree lying on its side with its roots in the hills. None of it's over your knees. The
murlocs, the gnolls and the raptors each have their own part of it and nobody can agree which channel's the border.

    The Thandol Span ...... north edge (150,2): down off the span from Arathi Central's south road
    Dun Modr .............. north-east (166,34): a dwarven hold the Dark Irons squat in
    Thelgen Rock .......... north middle (96,40): the ooze cave under the crag (this map's cave)
    Baradin Shore ......... north-west: the sea, the Bluegill murlocs' huts along the tide line
    The Mosshide Fen ...... the middle (98,96): reed pools and peat, the gnolls' camp
    Ironbeard's Tomb ...... (132,74): an old dwarf barrow on a rise
    Sundown Marsh ......... south-west (52,136): raptor ground in the sawgrass
    The Creep ............. the south edge: black water and duckweed coming up out of the bayou, a Dragonmaw scout camp
    Menethil Road ......... west edge (2,112): out to Menethil Harbor's east gate
    The South Road ........ south edge (124,168): down into the bayou, Wetlands South

HARD CONTRACTS (world/portal_manager.py)
  (150, 2)    <-> Arathi Central        the Thandol Span (Arathi Central's south portal)
  (2, 112)    <-> Menethil Harbor       its east gate
  (124, 168)  <-> Wetlands South        its north road
  (96, 44)    <-> Thelgen Rock          the cave
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module, thin
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/wetlands/baked_north"
NAME = "Wetlands North"
W, H = 200, 170
STV = "assets/tiles/stranglethorn/props/"     # mangrove, moss curtains, lily pads, raptor nests, fish racks, logs
FE = "assets/tiles/feralas/props/"            # moss-curtain trees, reeds, gnoll camp
MG = "assets/tiles/moonglade/props/"          # willows, reed beds, lilies, mossy logs
NB = "assets/tiles/barrens/props/"            # fen willow, cattails
EK = "assets/tiles/eastern_kingdoms/props/"   # willow, dead oak
PS = "assets/tiles/plaguelands_secrets/props/"
SC = "assets/tiles/scuttle_coast/props/"      # murloc huts
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"

PORTALS = {(150, 2): "Arathi Central", (2, 112): "Menethil Harbor", (124, 168): "Wetlands South",
           (96, 44): "Thelgen Rock"}
ARRIVALS = [(150, 5), (5, 112), (124, 165), (96, 47)]
START = (150, 8)

# ------------------------------------------------------------------ the plan
ROADS = {
    # off the span, down past Dun Modr's foot, and west across the fen: the old dwarven road to Menethil
    "span":     ([(150, 1), (150, 12), (146, 26), (136, 40), (124, 56), (110, 72), (96, 86), (80, 98), (60, 106),
                  (36, 110), (14, 112), (1, 112)], 3.2),
    # up to Dun Modr's gate
    "modr":     ([(146, 26), (156, 30), (164, 34)], 2.4),
    # north off the road to Thelgen Rock
    "thelgen":  ([(124, 56), (112, 52), (100, 48), (96, 46)], 2.4),
    # the barrow on the rise
    "tomb":     ([(124, 56), (130, 62), (132, 68)], 2.0),
    # the south road, off the fen down to the bayou
    "south":    ([(96, 86), (104, 104), (112, 124), (120, 144), (124, 169)], 3.0),
    # west to the murlocs' shore
    "shore":    ([(60, 106), (52, 90), (44, 72), (38, 56)], 2.2),
    # a track into the raptor marsh that stops at an old cairn
    "sundown":  ([(36, 110), (42, 124), (50, 136)], 1.8),
}

RIVERS = [   # the Mosshide creek off Dun Modr's hills, in one piece as far as the fen
    ([(184, 60), (166, 74), (148, 86), (128, 92)], 3.6, 1.2),
]
FORDS = [(129, 92, 6), (112, 100, 6)]


def coast_x(gy):
    """The Baradin shore along the north-west: x of the tide line as a function of y (the sea west of it)."""
    gy = np.asarray(gy, float)
    return 34.0 - 0.30 * gy + 4.0 * np.sin(0.09 * gy + 0.6) + 2.0 * np.sin(0.21 * gy + 1.4)


def sea(gx, gy):
    """Baradin Bay in the north-west corner. Extent > 0 is sea."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    return np.where(gy < 96, coast_x(gy) - gx, -99.0)


#: the fen's standing pools: wading water with black cores (cx, cy, rx, ry, rot, phase)
LAKES = {
    # the Mosshide pools: one long broken fen round the gnolls' hump, never a round pond
    "fen": [(88, 98, 12, 6, 0.3, 0.4), (106, 104, 10, 5, -0.4, 1.3), (114, 92, 6, 4, 0.8, 2.2),
            (82, 112, 7, 4, 0.5, 1.1), (72, 86, 6, 3, -0.6, 0.8), (124, 110, 7, 3, 0.2, 2.0),
            (62, 146, 9, 4, 0.4, 1.6), (52, 152, 6, 3, -0.3, 0.2), (34, 130, 6, 3, 0.7, 2.4),
            (146, 116, 5, 3, -0.5, 0.3), (176, 98, 7, 3, 0.6, 0.5), (168, 104, 4, 3, 0, 1.4)],
    # the creep: black water up the south edge in fingers
    "creep": [(96, 160, 20, 6, 0.1, 0.6), (78, 152, 8, 3, 0.7, 1.9), (112, 150, 6, 3, -0.8, 2.6),
              (150, 158, 14, 5, -0.15, 1.8), (164, 148, 6, 3, 0.9, 0.7), (178, 138, 8, 4, 0.5, 2.7),
              (30, 162, 12, 4, 0.2, 1.2), (44, 154, 5, 3, -0.6, 0.4), (186, 150, 6, 6, 0, 1.0)],
    "mere": [(110, 24, 6, 4, 0.4, 1.9), (116, 28, 4, 3, -0.3, 0.5)],
}
#: the Mosshide camp's dry hump in the middle of the fen, and a hummock out in the creep
ISLETS = [(100, 97, 9, 5, 0.1, 0.9), (96, 159, 5, 2.4, 0, 0.3)]
DEEP_SHRINK = {"fen": 3.2, "creep": 2.6, "mere": 2.6}

# ---- rock: the crag over Thelgen Rock, Dun Modr's hills, the east ridge, the rise under the tomb
MESAS = [
    (96, 30, 16, 10, 0), (82, 22, 8, 6, 0),                                   # Thelgen Rock's crag
    (178, 18, 18, 14, 0), (190, 50, 8, 16, 0),                                 # Dun Modr's hills, the east ridge
    (196, 120, 6, 20, 0), (138, 78, 5, 4, 0), (66, 60, 6, 5, 0), (26, 84, 5, 4, 0),
]
RIDGES = [
    ([(128, 2), (120, 10), (118, 22)], 2.6),      # the span's west shoulder
    ([(172, 2), (176, 8)], 2.4),                  # its east shoulder
]

# ---- willow and fen-oak stands too thick to walk through (cx, cy, rx, ry, rot, phase)
WOODS = [
    (150, 60, 10, 8, 0, 1.0), (60, 70, 8, 10, 0, 2.0), (170, 112, 8, 10, 0, 0.6), (40, 96, 6, 6, 0, 2.3),
    (140, 140, 10, 6, 0, 1.1), (80, 146, 8, 5, 0, 0.2), (20, 140, 7, 8, 0, 2.6), (114, 76, 6, 5, 0, 1.7),
]
BELTS = []
#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear of trees, with its cover in front
HIDDEN_DOOR = (186, 82)

CLEARINGS = [   # carved back out of the willows
    (150, 10, 8, 8),            # the span's foot
    (164, 34, 12, 9),           # Dun Modr
    (96, 48, 8, 5),             # Thelgen Rock's mouth
    (100, 96, 14, 8),           # the Mosshide camp
    (132, 72, 7, 6),            # the tomb
    (40, 52, 10, 10),           # the Bluegill huts
    (52, 136, 10, 8),           # Sundown Marsh
    (150, 128, 10, 7),          # the Dragonmaw scout camp
    (8, 112, 7, 6),             # the Menethil road out
    (124, 162, 7, 7),           # the south road out
    (HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5),
]
#: sawgrass where the fen dries out
BLUEBELL_PATCHES = [(60, 128, 10, 6), (140, 100, 8, 5), (30, 120, 7, 5), (88, 140, 8, 4)]
#: the bayou's black water and duckweed coming up the south edge
CORRUPT_PATCHES = [(96, 156, 30, 9), (150, 152, 24, 8), (40, 156, 18, 7), (178, 136, 12, 9)]
#: the Dragonmaw's fire pit and the burned scout ground
BURNED_PATCHES = [(150, 128, 5, 4)]
#: Dun Modr's yard, the barrow's forecourt
PAVED_PATCHES = [(164, 34, 9, 6), (132, 74, 4, 3)]
LUSH = 0.0

GAPS = [
    ("ell", 150, 2, 6, 6), ("ell", 2, 112, 6, 5), ("ell", 124, 168, 6, 6), ("ell", 96, 44, 5, 4),
    ("ell", 164, 34, 10, 7), ("ell", 100, 96, 10, 6), ("ell", 40, 52, 8, 7), ("ell", 132, 72, 5, 4),
]

S = Shapes(W, H, 98)
#: the branches: (points, width at the top, width at the end)
_FAN = [([(130, 91), (110, 83), (90, 77), (70, 70), (50, 66), (20, 62)], 6.5, 4.0), ([(128, 92), (108, 88), (86, 89), (66, 95), (44, 89), (20, 92), (8, 90)], 5.5, 3.6), ([(118, 90), (110, 106), (92, 109), (74, 114), (52, 118), (30, 124), (4, 130)], 6.0, 3.6),
        ([(110, 106), (100, 122), (82, 130), (62, 136), (44, 148), (30, 172)], 5.0, 3.4), ([(110, 106), (116, 122), (108, 138), (98, 150), (92, 174)], 5.0, 4.0), ([(130, 92), (138, 108), (136, 124), (142, 142), (150, 174)], 6.0, 4.4),
        ([(90, 77), (76, 82), (58, 80), (40, 76), (16, 78)], 3.6, 2.6), ([(70, 70), (62, 58), (50, 50), (34, 44), (18, 38)], 3.6, 2.8), ([(66, 95), (56, 104), (38, 104), (18, 104)], 3.4, 2.4), ([(74, 114), (66, 124), (48, 130), (28, 138), (4, 148)], 3.6, 2.6),
        ([(82, 130), (76, 144), (66, 158), (62, 174)], 3.8, 3.0), ([(108, 138), (120, 150), (122, 174)], 3.4, 3.0), ([(138, 108), (152, 114), (164, 124), (176, 138), (190, 150)], 4.2, 3.0), ([(136, 124), (126, 134), (128, 150)], 3.0, 2.0),
        ([(164, 124), (166, 140), (172, 156), (170, 174)], 3.2, 2.8), ([(50, 66), (40, 58), (24, 54)], 2.8, 2.0), ([(44, 148), (34, 150), (14, 156)], 2.8, 2.0), ([(100, 122), (90, 120), (78, 122)], 2.6, 1.6)]
_DRY = S.many([S.ell(x, y, rx * 0.95, ry * 0.95, seed=2) for (x, y, rx, ry) in CLEARINGS if (x, y) not in ((124, 162),)])
FAN = S.many([S.stroke(p, [w0 + (w1 - w0) * k / (len(p) - 1) for k in range(len(p))], 0.8, seed=3 + i % 8) for i, (p, w0, w1) in enumerate(_FAN)]) - _DRY
SILT = FAN.grow(2.4)

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 5, "east": 6, "south": 4}, gaps=GAPS, fords=FORDS,
              thicket=None, water=FAN, water_deep=60.0, clear=FAN.grow(1.6))
dress_module(globals(), SPEC, sunk=[(FAN, 0.7)], rock_h=2.4,
             ground=[("silt", ("feralas/ground/fe_river_mud.png", 1.15, 0.9), SILT, 1.25, 1.4), ("sedge", ("feralas/ground/fe_marsh_grass.png", 1.05, 0.9), FAN.grow(7.0), 0.75, 4.0)],
             glows=[(FAN, (190, 220, 225), 1.4, 0.26)])

def plaza_field(P, wp):
    """Dun Modr's flagged yard."""
    return P.blob(164, 34, 7, 4, 0.6, wp)


def satyr_field(P, wp):
    """Trodden mud: the gnolls' camp, the murlocs' huts, the Dragonmaw scouts' ground."""
    return np.maximum.reduce([P.blob(100, 96, 8, 5, 0.6, wp), P.blob(40, 52, 7, 6, 0.6, wp),
                              P.blob(150, 128, 7, 5, 0.6, wp)])


#: the people out in the zone (Menethil gives most of the quests; tools/build_wetlands_people.py)
NPC_POSITIONS = {
    "wn_span_warden":    (146, 14),     # the span's watch: a dwarf rope-keeper who mended it
    "wn_modr_scout":     (150, 42),     # a Horde scout watching Dun Modr
    "wn_fen_trapper":    (82, 92),      # an Earthborn trapper who came north out of the bayou
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(96, 44): ("entrance_dark_mossy", 7, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Wet Grass", 0, 0, 200, 170, "Wetlands North"),
    ("Baradin Shore", 0, 0, 56, 96, None),
    ("The Bluegill Huts", 26, 40, 30, 26, None),
    ("Thelgen Rock", 76, 14, 42, 40, None),
    ("Dun Modr", 140, 14, 46, 36, None),
    ("The Thandol Span", 134, 0, 32, 16, None),
    ("The Mosshide Fen", 64, 80, 70, 40, None),
    ("Ironbeard's Tomb", 122, 62, 22, 20, None),
    ("Sundown Marsh", 20, 118, 60, 36, None),
    ("The Creep", 0, 144, 200, 26, None),
    ("The Dragonmaw Watch", 136, 116, 32, 24, None),
    ("The Menethil Road", 0, 100, 30, 22, None),
]

TREES = {
    "big":   [(FE + "fe_moss_curtain_tree.png", 11), (EK + "ek_willow.png", 10), (FE + "fe_giant_tree.png", 11)],
    "mid":   [(MG + "mg_willow.png", 9), (EK + "ek_willow.png", 9), (EK + "ek_dead_oak.png", 9)],
    "small": [(PS + "ps_bog_oak_stump.png", 4), (FE + "fe_dead_snag.png", 7), (FE + "fe_sinking_tree.png", 7)],
    "woods": [(FE + "fe_moss_curtain_tree.png", 11), (EK + "ek_willow.png", 10), (FE + "fe_giant_tree.png", 10)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Wet grass, peat and reed pools under grey skies, willows heavy with moss, and a "
                             "dwarven road that floods every spring. Along the south edge the water's gone black "
                             "and still, and it's creeping north.",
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
    thin(L, FAN.grow(1.0))
    E.scatter_trees(L, TREES, seed=7101, spacing=5.8, grove_keep=0.55)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


#: no trees on the span's foot, the camp grounds or the barrow
NO_TREES = [(150, 8, 8, 8), (100, 96, 12, 7), (164, 34, 12, 9)]


def open_ground(L):
    """No trees in the clearings: the places the quests send you to are dressed by hand and stay open."""
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in CLEARINGS + NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """A little ground clutter: reed clumps, cattails, mossy logs, the odd lily raft. Less is more."""
    import random
    rnd = random.Random(7103)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"reeds": 0, "cattails": 0, "log": 0, "boulder": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["reeds"] < 18 and r < 0.014:
            n["reeds"] += bool(L.prop("ps_reed_clump", x, y, 3, path_dir=PS, solid=False, nudge=0))
        elif n["cattails"] < 12 and r < 0.026:
            n["cattails"] += bool(L.prop("nb_lily_cattails", x, y, 3, path_dir=NB, solid=False, nudge=0))
        elif n["log"] < 8 and r < 0.032:
            n["log"] += bool(L.prop("mg_mossy_log", x, y, 3, path_dir=MG, solid=False, nudge=0))
        elif n["boulder"] < 8 and r < 0.038:
            n["boulder"] += bool(L.prop("stv_boulder_mossy", x, y, 3, path_dir=STV, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (30, 70), (70, 46), (120, 30), (186, 40), (176, 74), (150, 98), (108, 124), (72, 160), (20, 150),
    (40, 132), (88, 70), (166, 150), (186, 158),
]


def chests(L):
    """Each on the nearest open ground to its spot (the willows grow where they like)."""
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
    K = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=SC, **kw)        # noqa: E731
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)        # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)       # noqa: E731

    P_("ps_bog_oak_stump", HIDDEN_DOOR[0], HIDDEN_DOOR[1] + 2, 5, solid="core", nudge=0)
    # ---- the Thandol Span's foot: the rope bridge's last stretch, mended, and the warden's lamp
    C("ent_gate_rope_bridge", 150, 6, 7, solid=False, road_ok=True)
    P_("ps_bog_lantern_post", 144, 12, 4, solid="core")
    # ---- Dun Modr: a dwarven hold the Dark Irons have taken, half-ruined, their smoke going up
    B("di_ruined_gate", 164, 28, 8, solid="core")
    B("di_ruined_hall", 176, 32, 9, solid="core")
    B("di_ruined_tower", 154, 26, 9, solid="core")
    B("di_brazier", 160, 38, 3, solid="core")
    B("di_brazier", 170, 38, 3, solid="core")
    B("di_slag_heap", 178, 42, 4, solid="core")
    B("di_rubble", 150, 36, 3, solid="core")
    B("di_dwarf_statue", 182, 44, 6, solid="core")
    # ---- Thelgen Rock: the cave's mouth under the crag, slime down the rock
    P_("ps_bog_lantern_post", 102, 50, 4, solid="core")
    # ---- Baradin Shore: the Bluegill's stilted huts along the tide line
    K("murloc_hut_stilted", 36, 48, 6, solid="core")
    K("murloc_hut_net", 46, 56, 5, solid="core")
    K("murloc_hut_basket", 32, 60, 5, solid="core")
    S_("stv_fish_rack", 44, 46, 3, solid="core")
    S_("stv_driftwood", 26, 70, 3, solid="core")
    S_("stv_crab_trap", 30, 40, 3, solid="core")
    # ---- the Mosshide Fen: the gnolls' tents and totems on the dry hump in the middle of the pools
    F("fe_gnoll_hut", 94, 92, 6, solid="core")
    F("fe_gnoll_tent", 106, 92, 5, solid="core")
    F("fe_gnoll_tent", 102, 102, 5, solid="core")
    F("fe_gnoll_totem", 100, 88, 5, solid="core")
    F("fe_gnoll_lookout", 112, 98, 7, solid="core")
    M("mg_reed_bed", 86, 104, 4, solid=False)
    M("mg_lily_cluster", 92, 110, 3, solid=False)
    # ---- Ironbeard's Tomb: an old dwarf barrow on the rise
    C("ent_burial_barrow", 136, 66, 6, solid="core")
    P_("ps_bog_lantern_post", 126, 74, 4, solid="core")
    # ---- Sundown Marsh: raptor nests in the sawgrass, a cairn where the track stops
    S_("stv_raptor_nest", 56, 132, 3, solid="core")
    S_("stv_raptor_nest", 46, 140, 3, solid="core")
    C("ent_gate_pass_cairns", 50, 136, 4, solid="core")
    # ---- the Dragonmaw Watch: a scout camp at the creep's edge, chains for what they mean to catch
    B("orc_stockade_section", 144, 124, 5, solid="core")
    B("orc_signal_beacon", 156, 122, 7, solid="core")
    L.prop("war_banner", 150, 132, 5, path_dir="assets/tiles/orgrimmar/props/", solid="core")
    S_("stv_chain_heap", 158, 130, 3, solid="core")
    S_("stv_cookfire_orc", 150, 128, 3, solid="core")
    # ---- the creep: dead trees standing in black water, moss curtains, lily rafts
    S_("stv_moss_curtain", 80, 154, 5, solid="core")
    S_("stv_tree_dead_giant", 120, 156, 8, solid="core")
    F("fe_sinking_tree", 170, 146, 7, solid="core")
    S_("stv_log_mossy", 60, 158, 3, solid="core")
    # ---- the ways out
    C("ent_gate_logs", 8, 112, 7, solid=False, road_ok=True)
    C("ent_gate_logs", 124, 164, 7, solid=False, road_ok=True)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_wetlands_north():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
