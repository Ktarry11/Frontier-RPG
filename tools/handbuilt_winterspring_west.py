"""
Hand-built Winterspring West (200x180), levels 55-57: the way in from the Timbermaw Tunnel and Moonglade, Lake
Kel'Theril, Starfall Village and the Frostfire Hot Springs (docs/winterspring_brief.md).

Kyle, 4 Dec 2026: four zones round one huge Everlook. You come in here from the Timbermaw Tunnel; Everlook's west gate
is on the east edge; and the east side of this map has a way north into Winterspring North and a way south into
Winterspring South (the ring). The Earth that came through is the Yukon and Alaska, land only: boreal spruce on deep
snow, braided creeks, kettle ponds, muskeg, and the old bones the permafrost gives up. It keeps WoW's shape: the
Timbermaw's post at the tunnel's mouth in the south-west, Lake Kel'Theril and its highborne ruins in the middle,
Starfall in the north-west, the hot springs to the south.

    The Tunnel Mouth ...... south-west (20,177): out of the Timbermaw Tunnel, the switchback down into the snow
    Timbermaw Post ........ (34,150): the Hold's foothold here, a lodge, a den and a fire
    Moonglade Pass ........ west edge (2,40): the old pass over from Moonglade, open again
    Starfall Village ...... north-west (60,44): a small night elf camp round a moonwell (quest givers, no town)
    Lake Kel'Theril ....... the middle (92,94): a frozen lake, the highborne ruins along its north shore
    Winterfall Hollow ..... north-east (132,60): the first Winterfall camp gone bad, fel in the snow
    Frostfire Hot Springs . south (130,146): steaming pools in the snow, and the grotto under them (the West cave)
    The Everlook Road ..... east, out to Everlook's west gate (197,92)
    The North and South ways  the east side: up to Winterspring North (176,2), down to Winterspring South (176,177)

THE ART is what the game already has (Kyle: "Use what we have before adding more art"; docs/winterspring_art_audit.md):
the ground paints from cold_lands and aspen (WINTERSPRING_SHEET in tools/bake_ashenvale.py), the props are the Long
Winter's snow set (plaguelands_secrets), the aspen conifers and creek props, the Timbermaw buildings, Felwood's
highborne ruins and Moonglade's and Feathermoon's night elf kit.

HARD CONTRACTS (world/portal_manager.py)
  portals  Timbermaw Tunnel (20,177) <-> its Winterspring door (146,8); Moonglade (2,40) <-> its north-east pass;
           Everlook (197,92), Winterspring North (176,2), Winterspring South (176,177) and the Frostfire Grotto
           (130,152) <-> their own doors as each map goes in
"""
import numpy as np

from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/winterspring/baked_west"
NAME = "Winterspring West"
W, H = 200, 180
PS = "assets/tiles/plaguelands_secrets/props/"   # the Long Winter's snow and ice
AS = "assets/tiles/aspen/props/"                 # conifers, creeks, beaver lodges, boulders
FW = "assets/tiles/felwood/props/"               # highborne ruins, the Winterfall's corruption
MG = "assets/tiles/moonglade/props/"
ST = "assets/tiles/stonetalon/props/"            # steam vents and fumaroles: the hot springs
UD = "assets/tiles/underdark/props/"
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"

#: every way out of the map; the ones whose maps aren't built yet are added to the portal table as they go in
PORTALS = {(20, 177): "Timbermaw Tunnel", (2, 40): "Moonglade", (197, 92): "Everlook",
           (176, 2): "Winterspring North", (176, 177): "Winterspring South", (130, 152): "The Frostfire Grotto"}
ARRIVALS = [(20, 174), (5, 40), (194, 92), (176, 5), (176, 174), (130, 155)]
START = (34, 156)     # Timbermaw Post: everything must be reachable from here

# ------------------------------------------------------------------ the plan
ROADS = {
    # up out of the tunnel to the Timbermaw's post
    "tunnel":    ([(20, 178), (20, 168), (24, 160), (32, 154)], 3.0),
    # the main road: the post, the lake's south shore, out east to Everlook
    "main":      ([(32, 154), (46, 144), (60, 134), (76, 124), (96, 120), (116, 116), (136, 108), (156, 100),
                   (174, 94), (197, 92)], 3.4),
    # the old pass from Moonglade down to Starfall
    "moonglade": ([(1, 40), (14, 42), (30, 44), (48, 44), (60, 44)], 2.8),
    # Starfall south along the lake's west shore, to join the main road
    "westshore": ([(60, 48), (54, 66), (50, 84), (48, 104), (50, 122), (56, 136)], 2.6),
    # Starfall east to the ruins on the north shore
    "ruins":     ([(60, 44), (74, 52), (88, 60), (100, 64)], 2.4),
    # the north way, up the east side to Winterspring North
    "north":     ([(174, 94), (176, 76), (176, 56), (176, 34), (176, 14), (176, 1)], 3.0),
    # the south way, down the east side to Winterspring South
    "south":     ([(174, 94), (172, 114), (172, 134), (174, 154), (176, 178)], 3.0),
    # off the north way west to Winterfall Hollow
    "hollow":    ([(176, 66), (160, 64), (144, 62), (134, 60)], 2.4),
    # off the main road down to the hot springs
    "springs":   ([(116, 116), (122, 128), (128, 140), (130, 150)], 2.4),
    # an old track south off the main road toward the ridge, that stops at a lone stone
    "spur":      ([(76, 124), (78, 136), (82, 146), (84, 150)], 1.8),
}

RIVERS = [   # the braided creek off the north hills into Lake Kel'Theril
    ([(112, 0), (110, 18), (106, 36), (102, 54), (98, 68), (94, 76)], 2.8, 1.1),
]
FORDS = [(101, 63, 6)]

LAKES = {"kel": [(92, 94, 30, 17, 0.1, 0.4), (70, 100, 12, 10, 0, 1.3)],
         "kettle": [(150, 132, 7, 5, 0, 0.6), (40, 112, 5, 4, 0, 1.9), (160, 40, 6, 4, 0, 2.4)]}
DEEP_SHRINK = {"kel": 3.6, "kettle": 2.4}

# ---- rock: the hills round the edge, the crag the springs steam out of, the knuckles above the lake
MESAS = [
    (12, 120, 10, 22, 0), (8, 76, 8, 14, 0), (26, 12, 18, 9, 0), (70, 10, 14, 7, 0),     # the west and north hills
    (140, 18, 12, 9, 0), (196, 40, 6, 14, 0), (194, 150, 7, 16, 0),                     # the north-east, the east
    (106, 168, 18, 9, 0), (60, 172, 14, 7, 0), (150, 172, 12, 7, 0),                    # the south ridge
    (142, 150, 8, 6, 0),                                                               # the springs' crag
    (122, 86, 6, 5, 0), (40, 24, 5, 5, 0), (154, 80, 5, 4, 0),
]
RIDGES = [
    ([(16, 170), (12, 160), (16, 150)], 2.4),     # the tunnel mouth's west wall
]

# ---- the boreal forest: black spruce too thick to walk through (cx, cy, rx, ry, rot, phase)
WOODS = [
    (30, 86, 10, 16, 0, 1.0), (84, 30, 14, 10, 0, 2.0), (150, 128, 10, 8, 0, 0.6), (128, 30, 10, 9, 0, 2.3),
    (186, 118, 8, 12, 0, 1.1), (100, 146, 10, 7, 0, 0.2), (20, 56, 8, 8, 0, 2.6), (156, 44, 6, 7, 0, 1.7),
    (66, 158, 9, 6, 0, 0.9), (130, 84, 6, 6, 0, 2.2), (186, 64, 6, 10, 0, 1.3), (44, 168, 6, 5, 0, 0.5),
]
BELTS = []
#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear of trees, with its cover in front
HIDDEN_DOOR = (84, 156)

CLEARINGS = [   # carved back out of the forest
    (34, 152, 12, 9),           # Timbermaw Post
    (20, 170, 6, 6),            # the tunnel mouth
    (60, 44, 12, 9),            # Starfall Village
    (8, 40, 7, 5),              # the Moonglade pass
    (92, 64, 16, 7),            # the ruins on the north shore
    (134, 60, 12, 9),           # Winterfall Hollow
    (130, 144, 12, 10),         # the hot springs
    (186, 92, 10, 8),           # before Everlook's gate
    (176, 10, 7, 8),            # the north way out
    (176, 170, 7, 8),           # the south way out
    (HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5),
]
#: frost moss and ice heather where the snow's blown thin
BLUEBELL_PATCHES = [(70, 76, 8, 5), (150, 110, 7, 5), (40, 130, 6, 5), (120, 50, 6, 4)]
#: the Winterfall's fel, soaked into the snow round their camp and down the creek
CORRUPT_PATCHES = [(134, 60, 11, 8), (110, 46, 5, 6)]
#: char and old ash: the Timbermaw's fire pit and the burned line of spruce near the hollow
BURNED_PATCHES = [(34, 150, 4, 3), (148, 70, 5, 4)]
#: the highborne flags under the snow on the north shore, and Starfall's ring
PAVED_PATCHES = [(92, 64, 10, 4), (60, 44, 5, 4)]
LUSH = 0.0

GAPS = [
    ("ell", 20, 177, 6, 6), ("ell", 2, 40, 6, 5), ("ell", 197, 92, 7, 6), ("ell", 176, 2, 6, 6),
    ("ell", 176, 177, 6, 6), ("ell", 130, 150, 6, 5), ("ell", 34, 152, 9, 7), ("ell", 60, 44, 9, 7),
    ("ell", 134, 60, 9, 7), ("ell", 92, 64, 10, 5),
]

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 7, "east": 6, "south": 7, "west": 6}, gaps=GAPS, fords=FORDS,
              thicket=None)


def plaza_field(P, wp):
    """Starfall's ring of moonstone round the well, and the ruins' terrace."""
    return np.maximum(P.blob(60, 44, 6, 4, 0.6, wp), P.blob(92, 63, 9, 4, 0.6, wp))


def satyr_field(P, wp):
    """Trodden snow: the Timbermaw's yard, the Winterfall's camp, the hot springs' banks."""
    return np.maximum.reduce([P.blob(34, 152, 9, 6, 0.6, wp), P.blob(134, 60, 8, 6, 0.6, wp),
                              P.blob(130, 144, 8, 6, 0.6, wp)])


#: the people out in the zone (Everlook gives most of the quests; tools/build_winterspring_people.py)
NPC_POSITIONS = {
    "ws_tm_ruuk":        (38, 148),     # Ruuk Frostpaw, the Timbermaw's post-keeper
    "ws_tm_ghala":       (28, 156),     # Ghala, the post's shaman
    "ws_sf_ilyara":      (56, 40),      # Sentinel Ilyara Dawnsong, Starfall's watch
    "ws_sf_thalonius":   (66, 46),      # Thalonius Frostbrow, the druid at the moonwell
    "ws_springs_sabine": (122, 140),    # Sabine Lachance, a transplant who keeps the springs
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(130, 152): ("ent_door_ice_steps", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Snowfields", 0, 0, 200, 180, "Winterspring West"),
    ("The Spruce Barrens", 0, 60, 70, 60, None),
    ("Lake Kel'Theril", 58, 74, 70, 40, None),
    ("The Ruins of Kel'Theril", 76, 54, 34, 18, None),
    ("Starfall Village", 46, 32, 28, 22, None),
    ("Moonglade Pass", 0, 30, 24, 20, None),
    ("Winterfall Hollow", 118, 48, 34, 26, None),
    ("Frostfire Hot Springs", 110, 124, 40, 36, None),
    ("Timbermaw Post", 18, 138, 32, 26, None),
    ("The Tunnel Mouth", 6, 160, 28, 20, None),
    ("The Everlook Road", 150, 82, 50, 22, None),
]

TREES = {
    "big":   [(PS + "ps_snow_pines.png", 11), (AS + "asp_pine_tall.png", 12), (PS + "ps_snow_pines.png", 12)],
    "mid":   [(AS + "asp_pine_young.png", 8), (MG + "mg_pine.png", 10), (PS + "ps_snow_pines.png", 9)],
    "small": [(AS + "asp_pine_krummholz.png", 6), (PS + "ps_frozen_dead_tree.png", 7), (AS + "asp_pine_bent.png", 7)],
    "woods": [(PS + "ps_snow_pines.png", 11), (AS + "asp_pine_tall.png", 12), (AS + "asp_pine_young.png", 9)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Spruce on deep snow, a frozen lake with old elven stone along its shore, and steam "
                             "rising off the springs in the south. The Timbermaw keep the way in; the Winterfall have "
                             "stopped being anyone's cousins.",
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
    E.scatter_trees(L, TREES, seed=6101, spacing=5.4, grove_keep=0.6)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


#: no trees on the frozen lake's ice, in the tunnel mouth or on the springs' banks
NO_TREES = [(92, 94, 34, 20), (20, 172, 8, 8)]


def open_ground(L):
    """No trees in the clearings: the places the quests send you to are dressed by hand and stay open."""
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in CLEARINGS + NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """A little ground clutter: snowy boulders, deadfall, talus, the odd frozen stump. Less is more."""
    import random
    rnd = random.Random(6103)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"boulder": 0, "deadfall": 0, "talus": 0, "ice": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["boulder"] < 16 and r < 0.012:
            n["boulder"] += bool(L.prop("ps_snow_boulder", x, y, 3, path_dir=PS, solid=False, nudge=0))
        elif n["deadfall"] < 12 and r < 0.026:
            n["deadfall"] += bool(L.prop("asp_deadfall_pile", x, y, 3, path_dir=AS, solid=False, nudge=0))
        elif n["talus"] < 10 and r < 0.034:
            n["talus"] += bool(L.prop("asp_boulder_lichen", x, y, 3, path_dir=AS, solid=False, nudge=0))
        elif n["ice"] < 8 and r < 0.040:
            n["ice"] += bool(L.prop("ps_ice_boulder_frozen", x, y, 3, path_dir=PS, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (24, 100), (44, 70), (82, 38), (120, 36), (150, 50), (160, 120), (108, 156), (70, 150), (16, 140),
    (190, 130), (140, 92), (96, 132), (186, 24),
]


def chests(L):
    """Each on the nearest open ground to its spot (the forest grows where it likes)."""
    z = L.z
    for (x, y) in CHEST_SPOTS:
        best = min(((dx * dx + dy * dy, x + dx, y + dy) for dx in range(-6, 7) for dy in range(-6, 7)
                    if z.is_walkable(x + dx, y + dy) and z.collision_layer[y + dy][x + dx] is None),
                   default=None)
        if best:
            L.chest(best[1], best[2])


def dress(L):
    P_ = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=PS, **kw)        # noqa: E731
    A = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=AS, **kw)         # noqa: E731
    F = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=FW, **kw)         # noqa: E731
    M = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=MG, **kw)         # noqa: E731
    S = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=ST, **kw)         # noqa: E731
    U = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=UD, **kw)         # noqa: E731
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)         # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)        # noqa: E731

    P_("ps_painted_cave", HIDDEN_DOOR[0], HIDDEN_DOOR[1] + 2, 6, solid="core", nudge=0)
    # ---- the tunnel mouth: the Timbermaw's warning totem where the switchback comes out
    B("tm_warning_totem", 26, 166, 5, solid="core")
    B("tm_paw_stone", 14, 168, 3, solid="core")
    # ---- Timbermaw Post: a cliff lodge against the west wall, a round den, a fire, a lookout
    B("tm_cliff_lodge", 22, 146, 9, solid="core")
    B("tm_round_den", 42, 146, 6, solid="core")
    B("tm_bonfire_pit", 34, 152, 3, solid="core")
    B("tm_lookout", 46, 158, 8, solid="core")
    B("tm_war_banner", 30, 144, 5, solid="core")
    B("tm_woodpile", 44, 152, 3, solid="core")
    B("tm_supply_cache", 26, 158, 3, solid="core")
    B("tm_herb_rack", 40, 140, 4, solid="core")
    # ---- the Moonglade pass: cairns where the old road comes over
    C("ent_gate_pass_cairns", 6, 38, 6, solid=False, road_ok=True)
    # ---- Starfall Village: a moonwell, sentinels' tents and a tower, lanterns (a camp, not a town)
    B("fm_moonwell", 60, 44, 5, solid="core")
    B("fw_sentinel_tower", 70, 36, 10, solid="core")
    B("fw_sentinel_tent", 52, 36, 5, solid="core")
    B("fw_sentinel_tent", 50, 50, 5, solid="core")
    B("nightelf_house_small", 70, 52, 7, solid="core")
    B("fm_moon_lantern", 56, 48, 4, solid="core")
    B("fm_moon_lantern", 64, 40, 4, solid="core")
    B("fm_nightsaber_stable", 44, 44, 6, solid="core")
    # ---- the Ruins of Kel'Theril along the north shore: arches, columns, a fallen statue half under the snow
    F("fw_highborne_arch", 92, 60, 9, solid="core")
    F("fw_highborne_column", 82, 62, 7, solid="core")
    F("fw_highborne_column", 102, 66, 7, solid="core")
    F("fw_fallen_statue", 86, 68, 4, solid="core")
    M("mg_elven_pillar", 98, 58, 6, solid="core")
    P_("ps_elven_arch", 108, 62, 6, solid="core")
    U("ud_broken_column", 78, 66, 4, solid="core")
    U("ud_fallen_arch", 96, 70, 4, solid="core")
    P_("ps_elven_lamp_post", 88, 56, 5, solid="core")
    # ---- the frozen lake: ice holes, a seracked shelf on the far side, a beaver lodge where the creek runs in
    P_("ps_glacier_seracs", 124, 88, 6, solid="core")
    A("asp_beaver_lodge", 96, 76, 4, solid="core")
    A("asp_beaver_dam", 104, 56, 3, solid="core")
    # ---- Winterfall Hollow: a furbolg camp gone bad, the fel in the snow, totems turned
    F("fw_deadwood_totem", 134, 54, 7, solid="core")
    F("fw_deadwood_totem", 142, 64, 7, solid="core")
    B("tm_round_den", 128, 58, 6, solid="core")
    B("tm_round_den", 140, 54, 6, solid="core")
    B("tm_smoke_pot", 134, 62, 3, solid="core")
    F("fw_fel_mushrooms", 126, 66, 3, solid="core")
    F("fw_corrupted_log", 146, 58, 3, solid="core")
    F("fw_fel_crystals", 112, 46, 4, solid="core")
    # ---- Frostfire Hot Springs: steam out of the snow, fumaroles, the grotto's door under the crag
    S("st_steam_vents", 124, 142, 4, solid="core")
    S("st_steam_vents", 136, 146, 4, solid="core")
    S("st_fumarole", 128, 136, 5, solid="core")
    S("st_fumarole", 138, 138, 4, solid="core")
    P_("ps_reflecting_pool_rim", 130, 144, 4, solid="core")
    A("asp_boulder_split", 118, 148, 4, solid="core")
    # ---- out on the snowfields: what the permafrost gives up, and the frozen falls off the north hills
    P_("ps_mammoth_skull", 44, 116, 4, solid="core")
    P_("ps_bone_heap_snow", 160, 116, 3, solid="core")
    P_("ps_frozen_waterfall", 124, 12, 9, solid="core")
    A("asp_elk_skull", 76, 140, 3, solid="core")
    P_("ps_glacier_seracs", 148, 22, 6, solid="core")
    A("asp_talus_pile", 22, 126, 4, solid="core")
    A("asp_talus_pile", 192, 56, 4, solid="core")
    # ---- the ways out east, north and south
    C("ent_gate_snowpine", 176, 6, 7, solid=False, road_ok=True)
    C("ent_gate_snowpine", 176, 172, 7, solid=False, road_ok=True)
    C("ent_gate_goblin_port", 192, 92, 8, solid=False, road_ok=True)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_winterspring_west():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
