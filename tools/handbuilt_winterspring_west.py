"""
Hand-built Winterspring West (200x180), levels 55-57 (docs/winterspring_brief.md). Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

THERE'S A CITY UNDER THE ICE. Lake Kel'Theril used to be Kel'Theril, and when the lake's frozen, which is always, you can stand in the middle
of it and look down at the streets. You can make out the avenues, and the roofs, and the big round hall in the middle. Some of the windows have
got a light in them. The ice is thick enough to walk on, and most people go round.

Kyle, 4 Dec 2026: four zones round one huge Everlook. You come in here from the Timbermaw Tunnel; Everlook's west gate is on the east edge; and
the east side has a way north into Winterspring North and a way south into Winterspring South (the ring). The Earth that came through is the
Yukon and Alaska, land only.

    The Tunnel Mouth ...... south-west (20,177): out of the Timbermaw Tunnel, the switchback down into the snow
    Timbermaw Post ........ (34,150): the Hold's foothold here, a lodge, a den and a fire
    Moonglade Pass ........ west edge (2,40): the old pass over from Moonglade, open again
    Starfall Village ...... north-west (60,44): a small night elf camp round a moonwell (quest givers, no town)
    Lake Kel'Theril ....... the middle (91,97): the ice, and the ruins that stick out of it along the north shore
    Winterfall Hollow ..... north-east (132,60): the first Winterfall camp gone bad, fel in the snow
    Frostfire Hot Springs . south (130,146): pools down the hillside in steps, and the grotto under them
    The Everlook Road ..... east, out to Everlook's west gate (197,92)
    The North and South ways  the east side: up to Winterspring North (176,2), down to Winterspring South (176,177)

HARD CONTRACTS (world/portal_manager.py): Timbermaw Tunnel (20,177), Moonglade (2,40), Everlook (197,92), Winterspring North (176,2),
Winterspring South (176,177), the Frostfire Grotto (130,152). The spots roads, quests, people and doors are pinned to haven't moved.
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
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

LUSH = 0.0
PAVED_PATCHES = [(92, 64, 10, 4), (60, 44, 5, 4)]
BURNED_PATCHES = [(34, 150, 4, 3), (148, 70, 5, 4)]
CORRUPT_PATCHES = [(134, 60, 11, 8), (110, 46, 5, 6)]
BLUEBELL_PATCHES = [(70, 76, 8, 5), (150, 110, 7, 5), (40, 130, 6, 5), (120, 50, 6, 4)]

ROADS = {
    # up out of the tunnel to the Timbermaw's post
    "tunnel":    ([(20, 178), (20, 168), (24, 160), (32, 154)], 3.0),
    # the main road: the post, round the south of the ice, out east to Everlook
    "main":      ([(32, 154), (46, 146), (62, 138), (80, 134), (100, 132), (120, 126), (138, 114), (156, 101), (174, 94), (197, 92)], 3.4),
    # the old pass from Moonglade down to Starfall
    "moonglade": ([(1, 40), (14, 42), (30, 44), (48, 44), (60, 44)], 2.8),
    # Starfall south along the lake's west shore, to join the main road
    "westshore": ([(60, 48), (52, 64), (46, 82), (44, 102), (48, 122), (58, 138)], 2.6),
    # Starfall east to the ruins on the north shore
    "ruins":     ([(60, 44), (74, 50), (86, 56), (94, 63), (95, 70)], 2.4),
    # the north way, up the east side to Winterspring North
    "north":     ([(174, 94), (176, 76), (172, 56), (176, 34), (176, 14), (176, 1)], 3.0),
    # the south way, down the east side to Winterspring South
    "south":     ([(174, 94), (170, 114), (174, 134), (172, 154), (176, 178)], 3.0),
    # off the north way west to Winterfall Hollow
    "hollow":    ([(174, 64), (160, 64), (144, 62), (134, 60)], 2.4),
    # off the main road down to the hot springs
    "springs":   ([(124, 124), (120, 134), (124, 144), (130, 154)], 2.4),
    # an old track south off the main road toward the ridge, that stops at a lone stone
    "spur":      ([(84, 134), (82, 142), (84, 150)], 1.8),
}
S = Shapes(W, H, seed=55)
LAKE = S.poly([(58, 86), (68, 76), (82, 72), (96, 71), (110, 74), (122, 82), (128, 94), (127, 108), (117, 119), (102, 126), (84, 127), (68, 121), (57, 110), (53, 97)],
              rough=1.6, seed=1)
LINES = (S.cracked(S.scatter(48, 64, 136, 134, 17, seed=2, jitter=0.45), 0.42, wander=0.5, seed=3) & LAKE.grow(-0.6))
CREEK = S.stroke([(116, -8), (112, 14), (116, 32), (108, 48), (106, 62), (104, 74)], (5, 5, 6, 5, 6, 8), rough=0.7, seed=4)
RIVERS, WOODS, BELTS = [], [], []
FORDS = [(100, 65, 6)]
#: the springs come out hot at the top and go down the hill in basins, each a bit cooler than the last
BASINS = [(143, 131, 5.2, 3.2, -14), (137, 136, 5.6, 3.2, -10), (143, 141, 4.4, 2.6, 8), (135.5, 143, 4.6, 2.6, -6), (141, 148, 5.2, 2.8, 4), (150, 137, 4.0, 2.6, 10), (148, 146, 4.2, 2.6, -8)]
SPRINGS = S.many([S.ell(x, y, a, b, r, 0.5, seed=5 + i) for i, (x, y, a, b, r) in enumerate(BASINS)])
LAKES = {"kettle": [(160, 40, 6, 4, 0, 2.4), (28, 116, 5, 4, 0, 1.9)]}
DEEP_SHRINK = {"kettle": 2.4}
HILLS = S.many([S.poly([(-20, -20), (104, -20), (102, 4), (88, 10), (70, 8), (54, 18), (38, 16), (24, 30), (-20, 34)], 2.4, seed=13), S.poly([(-20, 47), (8, 48), (22, 58), (20, 76), (28, 92), (18, 108), (22, 126), (14, 146), (8, 160), (-20, 164)], 2.4, seed=14),
                S.poly([(122, -20), (170, -20), (168, 8), (156, 22), (142, 16), (130, 24), (122, 10)], 2.4, seed=15), S.poly([(182, -20), (220, -20), (220, 86), (196, 85), (186, 74), (190, 52), (182, 34), (186, 14)], 2.2, seed=16),
                S.poly([(220, 99), (220, 200), (184, 200), (184, 172), (190, 150), (183, 130), (190, 112), (197, 100)], 2.2, seed=17), S.poly([(30, 200), (32, 176), (52, 166), (70, 172), (78, 162), (92, 162), (104, 170), (120, 164), (140, 168), (158, 162), (168, 172), (168, 200)], 2.2, seed=18),
                S.poly([(147, 124), (156, 126), (160, 138), (156, 150), (146, 154), (138, 153), (146, 150), (154, 141), (153, 131)], 0.9, seed=19), S.ell(152, 82, 7, 5, 10, 1.4, seed=20), S.ell(74, 60, 5, 4, 0, 1.1, seed=21)])
CLEARINGS = [(34, 152, 13, 10), (60, 44, 14, 10), (92, 64, 18, 7), (132, 60, 13, 10), (130, 145, 12, 9), (190, 92, 9, 7), (8, 40, 7, 6)]
HIDDEN_DOOR = (84, 156)
GAPS = [("ell", 20, 177, 6, 6), ("ell", 2, 40, 6, 6), ("ell", 197, 92, 7, 6), ("ell", 176, 2, 6, 6), ("ell", 176, 177, 6, 6), ("ell", 130, 153, 5, 4), ("ell", 34, 152, 13, 9),
        ("ell", 60, 44, 13, 9), ("ell", 132, 60, 12, 9), ("ell", 32, 68, 5, 5), ("ell", 39, 91, 6, 5), ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5)]
SPRUCE = S.many([S.poly([(26, 58), (40, 54), (44, 66), (38, 76), (28, 74)], 1.8, seed=22), S.poly([(30, 96), (38, 98), (38, 112), (32, 112)], 1.4, seed=23), S.poly([(136, 78), (146, 72), (152, 92), (142, 100), (136, 92)], 1.8, seed=24),
                 S.poly([(148, 30), (160, 28), (164, 52), (152, 54)], 1.8, seed=25), S.poly([(60, 146), (74, 142), (76, 158), (60, 160)], 1.6, seed=26), S.poly([(98, 142), (112, 138), (114, 156), (100, 158)], 1.6, seed=27),
                 S.poly([(76, 16), (96, 18), (98, 36), (82, 40), (74, 30)], 1.8, seed=28), S.poly([(154, 110), (164, 108), (164, 126), (156, 122)], 1.4, seed=29)])
SPEC = ZoneSpec(NAME, W, H, ROADS, lakes=LAKES, deep_shrink=DEEP_SHRINK, fords=FORDS, clearings=CLEARINGS, gaps=GAPS, rock=HILLS - LAKE.grow(2), water=CREEK - LAKE, wood=SPRUCE - LAKE.grow(2))
dress_module(globals(), SPEC, sunk=[(LAKE, 1.4), (SPRINGS, 0.9)], decals=[("winterspring/decals/ws_drowned_city.png", 54, 72, 74, 54, 0.0)],
             ground=[("snow", ("cold_lands/ground/cl_snow_wind.png", 1.22, 0.85), S.rect(-20, -20, 220, 200), 0.93), ("drift", ("cold_lands/ground/cl_snow_trampled.png", 1.14, 0.85), S.rect(-20, -20, 220, 200), 0.80), ("ice", ("cold_lands/ground/cl_river_ice.png", 0.86), LAKE, 2.4, 0.8), ("line", ("cold_lands/ground/cl_snow_wind.png", 1.05), LINES, 3.2, 0.15),
                     ("shore", "cold_lands/ground/cl_snow_wind.png", LAKE.grow(3) - LAKE, 1.6, 2.0),
                     ("pool", ("stonetalon/materials/st_crater_shallow.png", 1.25), SPRINGS, 2.8, 0.4), ("rime", ("shimmering_flats/materials/sf_salt_white.png", 1.0), SPRINGS.grow(1.1) - SPRINGS, 2.4, 0.4),
                     ("warm", "cold_lands/ground/cl_snow_steppe.png", SPRINGS.grow(6), 1.0, 5.0)],
             floor=[("under", ("cold_lands/ground/cl_snow_wind.png", 0.86, 0.9), SPRUCE)],
             glows=[(LAKE.grow(-4), (110, 200, 255), 8.0, 0.08), (SPRINGS, (150, 240, 240), 5.0, 0.14)])


def plaza_field(P, wp):
    """Starfall's ring of moonstone round the well, and the ruins' terrace."""
    return np.maximum(P.blob(60, 44, 6, 4, 0.6, wp), P.blob(92, 63, 9, 4, 0.6, wp))


def satyr_field(P, wp):
    """Trodden snow: the Timbermaw's yard, the Winterfall's camp, the hot springs' banks."""
    return np.maximum.reduce([P.blob(34, 152, 9, 6, 0.6, wp), P.blob(134, 60, 8, 6, 0.6, wp),
                              P.blob(130, 144, 8, 6, 0.6, wp)])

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
    ys, xs = np.mgrid[0:H, 0:W]
    L.free_mask &= (LAKE + SPRINGS.grow(1))(xs + 0.5, ys + 0.5) < -1.5                    # nothing grows there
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
    P_("ps_bone_heap_snow", 165, 119, 3, solid="core")
    P_("ps_frozen_waterfall", 118, 15, 9, solid="core")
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
