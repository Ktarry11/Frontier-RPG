"""
Hand-built Searing Gorge: the Gorge Rim (200x170), levels 44-48 (claude/badlands_gorge_steppes_brief.md).

Kyle, 8 Dec 2026: the Searing Gorge is 44-52, built zone by zone after the Badlands from the art the game already has,
towns as their own maps ("i want seperate maps bro"). The graft is ICELAND'S RIFT: black basalt and columnar cliffs,
moss grown over old lava, steam fields and hot springs, and one glacier tongue melting into the north-west. The twist
is THE SEAM: where the two worlds' crusts ground together they never stopped, and the Gorge widens every week. The rim
is the cold side of it; the Cauldron, past Thorium Point, is the hot one.

    The Gorge Pass ........ east (198,124): in from Badlands South's Gorge pass                       44-45
    The Moss Fields ....... east middle (150,90): old lava under thick grey-green moss                44-45
    The Thorium Road ...... south (60,150): down to Thorium Point's gate                              44-46
    The Steam Fields ...... the middle (96,96): fumaroles, sulphur, blue hot springs                  45-46
    The Glacier Tongue .... north-west (40,36): the ice and its meltwater river                       46-47
    Firewatch Ridge ....... north (100,30): the Dark Irons' watch over the rim                        47-48
    The Slag Pits ......... north-east (156,36): the Dark Iron slave pits, and the tunnels under them
                            (this map's cave) at (172,18)                                             46-48

HARD CONTRACTS (world/portal_manager.py)
  (198, 124)  <-> Badlands South      the Gorge pass (2,150)
  (60, 168)   <-> Thorium Point       its north gate
  (172, 18)   <-> The Slave Tunnels   the cave
"""
import numpy as np

from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/searing_gorge/baked_rim"
NAME = "The Gorge Rim"
W, H = 200, 170
SN = "assets/tiles/southern_needles/props/"   # cairns, boulders, bones
SR = "assets/tiles/skull_rock/props/"         # lava spikes, cracked pillars
DP = "assets/tiles/dungeon_props/"
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"                     # the Dark Iron set (di_*)
UD = "assets/tiles/underdark/props/"          # ice stalagmites
PS = "assets/tiles/plaguelands_secrets/props/"
ST = "assets/tiles/stonetalon/props/"         # fumaroles, cinder cones, moss and obsidian boulders

PORTALS = {(198, 124): "Badlands South", (60, 168): "Thorium Point", (172, 18): "The Slave Tunnels"}
ARRIVALS = [(195, 124), (60, 165), (172, 21)]
START = (192, 124)

# ------------------------------------------------------------------ the plan
ROADS = {
    # in from the pass, west across the moss fields and the steam fields to the town road
    "pass":     ([(199, 124), (180, 120), (160, 112), (140, 104), (118, 100), (96, 104), (78, 116), (66, 132),
                  (60, 150), (60, 169)], 3.2),
    # north from the steam fields up onto Firewatch Ridge and east to the slag pits
    "ridge":    ([(118, 100), (110, 76), (104, 52), (104, 36), (124, 30), (148, 30), (166, 24), (172, 21)], 2.8),
    # west from the steam fields to the glacier's foot
    "glacier":  ([(96, 104), (76, 88), (58, 66), (44, 50)], 2.6),
}

#: the meltwater river off the glacier tongue, south-east through the steam fields to a sink in the moss
RIVERS = [([(30, 22), (44, 40), (60, 58), (76, 72), (90, 82), (104, 86), (122, 80), (138, 70)], 3.0, 0.6)]
FORDS = [(76, 72, 4.0), (104, 86, 4.0)]
#: blue hot springs in the steam fields, a glacial lagoon under the tongue
LAKES = {"spring": [(88, 118, 5, 3, 0.2, 0.4), (110, 126, 4, 3, 0, 1.2), (78, 100, 3, 2, 0.5, 2.2)],
         "lagoon": [(26, 18, 9, 5, 0.3, 0.8)]}
DEEP_SHRINK = {"spring": 2.0, "lagoon": 2.4}

#: the columnar basalt: rock standing up in hexagonal pillars, and the black cliffs of the gorge's edge
MESAS = [
    (40, 96, 12, 10, 0), (20, 140, 10, 12, 0), (130, 150, 12, 8, 0), (170, 150, 10, 10, 0),   # the south walls
    (72, 24, 8, 6, 20), (140, 56, 7, 6, 0), (186, 70, 8, 18, 0), (60, 84, 5, 4, 0),          # the ridge and the east
    (160, 92, 5, 4, 0), (128, 120, 5, 4, 0), (12, 64, 6, 12, 0),
    (36, 60, 6, 4, 30), (124, 40, 6, 4, 0), (176, 140, 5, 4, 0), (100, 136, 6, 5, 0), (64, 40, 4, 4, 0),
]
RIDGES = [
    ([(80, 40), (90, 52), (88, 64)], 3.0),          # the ridge's western spine
    ([(150, 46), (166, 56), (178, 50)], 3.2),       # the slag pits' southern rim
    # the first crack of the Seam: a long split in the black ground, east of the steam fields
    ([(132, 62), (146, 70), (160, 72), (174, 80), (182, 94)], 2.4),
]
WOODS = []
BELTS = []
CLEARINGS = [(156, 34, 12, 8), (104, 34, 10, 6), (96, 104, 12, 8)]
#: thick moss over the old lava
BLUEBELL_PATCHES = [(150, 92, 22, 16), (176, 116, 12, 8), (40, 120, 12, 8), (130, 134, 10, 6)]
#: the glacier tongue's ice and old snow
CORRUPT_PATCHES = [(34, 30, 20, 14), (54, 46, 10, 6)]
#: the slag pits' slag and the steam fields' sulphur
BURNED_PATCHES = [(156, 34, 12, 8)]
#: the Dark Irons' flagstones at the watch on the ridge
PAVED_PATCHES = [(104, 34, 6, 4)]
LUSH = 0.0

HIDDEN_DOOR = (8, 104)
GAPS = [
    ("ell", 198, 124, 6, 5), ("ell", 60, 168, 6, 6), ("ell", 172, 20, 5, 4),
    ("ell", 156, 34, 12, 8), ("ell", 104, 34, 8, 6), ("ell", 96, 104, 10, 8),
    ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5),
]

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 6, "east": 5, "south": 5, "west": 5}, gaps=GAPS, fords=FORDS,
              thicket=None)


def plaza_field(P, wp):
    """The Dark Irons' watch on the ridge."""
    return P.blob(104, 34, 6, 4, 0.6, wp)


def satyr_field(P, wp):
    """Steaming ground: the fumarole fields."""
    return np.maximum(P.blob(96, 110, 14, 9, 0.6, wp), P.blob(120, 118, 8, 5, 0.6, wp))


#: the people out on the rim (Thorium Point gives most of the quests; tools/build_searing_gorge_people.py)
NPC_POSITIONS = {
    "gr_pass_lookout": (186, 116),     # a Thorium Brotherhood lookout at the pass
    "gr_vent_crew": (100, 112),        # an Icelandic engineer measuring the vents
    "gr_escaped_slave": (126, 64),     # a slave out of the pits, hiding under the ridge
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(172, 18): ("ent_volcanic_fissure", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Black Sands", 0, 0, 200, 170, "The Gorge Rim"),
    ("The Gorge Pass", 164, 100, 36, 40, None),
    ("The Moss Fields", 130, 74, 46, 36, None),
    ("The Thorium Road", 40, 126, 50, 44, None),
    ("The Steam Fields", 74, 88, 56, 42, None),
    ("The Glacier Tongue", 6, 6, 60, 58, None),
    ("Firewatch Ridge", 80, 20, 50, 30, None),
    ("The Slag Pits", 136, 6, 60, 42, None),
]

TREES = {   # no trees on the rim: cinder cones, moss-grown boulders, obsidian, pumice
    "big":   [(ST + "st_cinder_cone.png", 6), (ST + "st_moss_boulder.png", 4)],
    "mid":   [(ST + "st_moss_boulder.png", 3), (ST + "st_obsidian_boulder.png", 3)],
    "small": [(ST + "st_pumice_pile.png", 2), (ST + "st_obsidian_boulder.png", 2)],
    "woods": [(ST + "st_cinder_cone.png", 6)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Black sand, black cliffs standing up in columns, moss over everything that's cooled, "
                             "and steam coming out of the ground. The gorge is wider than it was last week.",
                             "Eastern Kingdoms - The Searing Gorge", PORTALS, ARRIVALS, NPC_POSITIONS)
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
    E.scatter_trees(L, TREES, seed=7501, spacing=11.0, grove_keep=0.2)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


NO_TREES = [(156, 34, 14, 10), (104, 34, 10, 6), (96, 104, 14, 10), (192, 124, 8, 6), (60, 162, 6, 6)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Ground clutter: boulders, split stones, the odd bone, cairns."""
    import random
    rnd = random.Random(7503)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"boulder": 0, "split": 0, "bones": 0, "pile": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["boulder"] < 14 and r < 0.012:
            n["boulder"] += bool(L.prop("st_moss_boulder", x, y, 3, path_dir=ST, solid=False, nudge=0))
        elif n["split"] < 8 and r < 0.020:
            n["split"] += bool(L.prop("st_pumice_pile", x, y, 2, path_dir=ST, solid=False, nudge=0))
        elif n["bones"] < 6 and r < 0.026:
            n["bones"] += bool(L.prop("sn_rib_bones", x, y, 3, path_dir=SN, solid=False, nudge=0))
        elif n["pile"] < 8 and r < 0.032:
            n["pile"] += bool(L.prop("sn_stone_pile", x, y, 2, path_dir=SN, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (20, 40), (60, 20), (124, 14), (190, 40), (184, 96), (150, 130), (100, 150), (24, 120), (66, 104),
    (120, 60), (150, 70), (40, 150),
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
    K = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=SR, **kw)       # noqa: E731
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)       # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)      # noqa: E731
    G = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DP, **kw)       # noqa: E731
    U = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=UD, **kw)       # noqa: E731

    S("sn_layered_stack", HIDDEN_DOOR[0] + 3, HIDDEN_DOOR[1] + 4, 6, solid="core", nudge=0)
    # ---- the pass in: the Brotherhood's stone gate and a cairn
    C("ent_gate_stone_pillars", 194, 124, 7, solid=False, road_ok=True)
    S("sn_cairn", 176, 112, 3, solid="core")
    # ---- the steam fields: vents, sulphur, a survey camp
    T = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=ST, **kw)       # noqa: E731
    T("st_fumarole", 90, 108, 5, solid="core")
    T("st_fumarole", 104, 118, 5, solid="core")
    T("st_fumarole", 118, 110, 4, solid="core")
    T("st_fumarole", 82, 126, 4, solid="core")
    T("st_fumarole", 126, 96, 4, solid="core")
    G("rf_tool_rack", 96, 114, 3, solid="core")
    G("rf_supply_crates", 106, 108, 3, solid="core")
    # ---- the glacier tongue: ice standing up out of the snow, the lagoon below it
    U("ud_ice_stalagmites", 30, 36, 5, solid="core")
    U("ud_ice_stalagmites", 46, 28, 5, solid="core")
    U("ud_ice_stalagmites", 20, 30, 4, solid="core")
    # ---- Firewatch Ridge: the Dark Irons' watchtower and braziers
    B("di_watchtower", 98, 30, 11, solid="core")
    B("di_brazier", 108, 36, 3, solid="core")
    B("di_wall_section", 112, 28, 6, solid="core")
    # ---- the slag pits: the slave pens, the cages, the slag heaps and the mine head over the tunnels
    B("di_mine_head", 160, 22, 9, solid="core")
    B("di_cage", 146, 34, 4, solid="core")
    B("di_cage", 150, 40, 4, solid="core")
    B("di_slag_heap", 168, 38, 4, solid="core")
    B("di_slag_heap", 142, 26, 4, solid="core")
    B("di_ore_cart", 156, 28, 3, solid="core")
    G("rf_shackle_frame", 164, 32, 3, solid="core")
    B("di_brazier", 152, 30, 3, solid="core")
    # ---- the moss fields: lava spikes standing out of the moss
    K("lava_spikes", 150, 86, 3, solid="core")
    K("lava_spikes", 164, 98, 3, solid="core")
    # ---- the Thorium road down: a Brotherhood marker
    S("sn_cairn", 64, 140, 3, solid="core")
    C("ent_town_dark_iron_gate", 60, 164, 7, solid=False, road_ok=True)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_gorge_rim():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
