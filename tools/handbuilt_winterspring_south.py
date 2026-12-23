"""
Hand-built Winterspring South (200x180), levels 58-60 (docs/winterspring_brief.md). Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

SPRING'S LEAKING OUT. Hyjal's border is a wall of light across the south-west corner, and nobody's getting through it, but it doesn't fit as well
as it did. For sixty paces this side of it the snow's gone. There's grass, and there are flowers, and water running, in the middle of a country
that's been frozen since before anybody was counting. Then it stops, in a line, and it's winter again.

Kyle, 4 Dec 2026: South sits below Everlook and has no door to town. It has two ways in: one from the eastern side of Winterspring West, one from
the western side of Winterspring East. No caves here: it has the two dungeons, Mazthoril (58-60) and Darkwhisper Gorge (60).

    The two ways in ........ the north edge: from West (30,2), from East (170,2), joined by the moraine road
    The Glacier Foot ....... the middle (104,82): a tongue of ice with the rubble it pushed ahead of it in rings (Ximena's camp)
    Mazthoril .............. west (42,98): the blue dragonflight's caves, the dungeon door in the cliff
    The Hyjal Border ....... south-west (24,156): the wall of light, and the spring in front of it
    Darkwhisper Gorge ...... far south (124,166): a black gorge, the dungeon door cut into its end wall
    The Frostsaber Run ..... east (166,96): open snow where the cats hunt

HARD CONTRACTS (world/portal_manager.py): Winterspring West (30,2), Winterspring East (170,2), Mazthoril (42,92), Darkwhisper Gorge (124,158).
The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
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

LUSH = 0.0
PAVED_PATCHES = [(26, 152, 5, 3), (44, 96, 3, 3)]
BURNED_PATCHES = [(124, 150, 4, 6), (126, 170, 3, 3)]
CORRUPT_PATCHES = [(124, 160, 6, 14), (130, 136, 5, 6)]
BLUEBELL_PATCHES = [(26, 158, 8, 5), (38, 160, 6, 4), (112, 86, 6, 3)]

ROADS = {
    "west_in":   ([(30, 1), (30, 16), (38, 30), (54, 38)], 3.0),
    "east_in":   ([(170, 1), (170, 16), (162, 30), (146, 38)], 3.0),
    # the moraine road between the two ways in, straight over the ice
    "cross":     ([(54, 38), (76, 40), (100, 38), (124, 40), (146, 38)], 3.2),
    # down the west to Mazthoril's door
    "mazthoril": ([(54, 38), (54, 60), (52, 80), (42, 97)], 2.8),
    # down off the ice to the glacier foot and on south to the gorge
    "foot":      ([(130, 40), (134, 60), (126, 78), (106, 86)], 2.6),
    "gorge":     ([(106, 86), (118, 98), (130, 112), (132, 132), (128, 148), (124, 162)], 2.8),
    # off to the Hyjal border, and east to the frostsabers' run
    "hyjal":     ([(52, 80), (58, 104), (52, 128), (42, 146), (34, 152)], 2.4),
    "run":       ([(146, 38), (158, 60), (166, 80), (168, 98), (156, 118), (132, 132)], 2.4),
}
S = Shapes(W, H, seed=59)
CORNER = (-6, 190)
#: the wall of light, and how far the warm gets
BEYOND = S.ell(*CORNER, 38, 38, 0, 0.0, seed=1)
WALL = S.ring(*CORNER, 38, 2.0, 0.0, seed=2)
THAW = S.ell(*CORNER, 92, 88, 0, 5.0, seed=3)
SLUSH = S.ell(*CORNER, 104, 99, 0, 5.0, seed=4)
MELT = S.many([S.stroke([(44, 116), (40, 132), (46, 146), (58, 156), (60, 172), (58, 200)], (1.4, 2.4, 3, 3.4, 4, 5), rough=0.5, seed=5), S.stroke([(74, 142), (66, 150), (59, 158)], (1.2, 2.2, 2.6), rough=0.4, seed=6)])
#: the ice, and the rubble in front of it: every time it's stopped for a rest it's left a ring
TONGUE = S.poly([(72, -20), (134, -20), (132, 10), (126, 34), (122, 54), (114, 70), (104, 75), (94, 70), (86, 54), (80, 34), (74, 10)], 1.6, seed=7)
RINGS = S.many([S.ring(104, 26, r, w, 0.8, seed=8 + i, squash=q) for i, (r, w, q) in enumerate([(67, 3.0, 1.0), (82, 2.6, 0.98)])]) & S.rect(30, 62, 178, 140)
RINGS = RINGS - S.many([S.stroke([(104, 26), (x, y)], w, smooth=False) for (x, y, w) in ((104, 140, 12), (150, 130, 10), (54, 110, 9), (176, 90, 9), (76, 130, 8), (30, 90, 9), (128, 140, 10))])
LANES = S.many([S.stroke(p, 1.3, rough=0.3, seed=11 + i) for i, p in enumerate([[(88, -10), (92, 20), (96, 44), (100, 66)], [(104, -10), (104, 20), (105, 44), (105, 70)], [(120, -10), (117, 20), (113, 44), (109, 66)]])]) & TONGUE
SPLITS = S.many([S.stroke(p, w, rough=0.3, seed=14 + i) for i, (p, w) in enumerate([([(88, 52), (95, 55), (102, 54)], (0.8, 2.2, 0.8)), ([(108, 60), (114, 59), (119, 55)], (0.8, 2.0, 0.8)), ([(84, 20), (92, 23), (100, 21)], (0.8, 2.2, 0.8)),
                                                                              ([(108, 14), (116, 17), (125, 15)], (0.8, 2.2, 0.8))])])
RIVERS, WOODS, BELTS = [], [], []
FORDS = [(52, 126, 6), (44, 144, 7)]
LAKES = {"melt": [(92, 84, 8, 4, 0.2, 0.6), (118, 86, 5, 3, 0, 1.0)], "kettle": [(150, 74, 5, 4, 0, 1.4), (178, 142, 5, 4, 0, 0.9)]}
DEEP_SHRINK = {"melt": 2.0, "kettle": 2.4}
#: Darkwhisper Gorge, coming to a point
GORGE = S.poly([(110, 128), (152, 128), (146, 142), (136, 154), (130, 168), (118, 168), (116, 154), (112, 142)], 1.0, seed=18)
WALLS = S.poly([(94, 200), (98, 160), (104, 146), (102, 130), (110, 124), (118, 127), (146, 126), (158, 122), (166, 132), (156, 150), (148, 166), (152, 200)], 1.8, seed=19) - GORGE - S.stroke([(130, 112), (132, 136)], 12, smooth=False) - S.stroke([(146, 126), (132, 134)], 8, smooth=False)
CRACKS = S.many([S.stroke(p, w, rough=0.4, seed=20 + i) for i, (p, w) in enumerate([([(114, 134), (118, 142), (117, 150)], (0.8, 2.2, 0.8)), ([(146, 134), (141, 144), (136, 152)], (0.8, 2.2, 0.8))])])
MOUNT = S.poly([(-20, 70), (14, 68), (30, 74), (40, 82), (38, 91), (42, 90), (46, 92), (40, 104), (28, 112), (10, 114), (-20, 112)], 1.6, seed=22)
HILLS = S.many([S.poly([(-20, -20), (20, -20), (18, 14), (10, 30), (16, 48), (8, 70), (-20, 72)], 2.2, seed=23), S.poly([(42, -20), (72, -20), (74, 12), (64, 22), (52, 14), (42, 8)], 1.8, seed=24), S.poly([(134, -20), (158, -20), (158, 10), (146, 22), (134, 14)], 1.8, seed=25),
                S.poly([(182, -20), (220, -20), (220, 200), (152, 200), (154, 170), (172, 164), (186, 154), (190, 130), (184, 112), (192, 92), (186, 70), (192, 48), (184, 24)], 2.2, seed=26), S.poly([(70, 200), (72, 170), (84, 160), (96, 168), (96, 200)], 1.8, seed=27),
                S.ell(70, 66, 6, 5, 0, 1.2, seed=28), S.ell(146, 98, 6, 5, 0, 1.2, seed=29)])
CLEARINGS = [(30, 10, 7, 8), (170, 10, 7, 8), (104, 84, 12, 8), (46, 97, 7, 6), (32, 150, 10, 9), (124, 162, 7, 6), (170, 94, 12, 9)]
GAPS = [("ell", 30, 2, 6, 6), ("ell", 170, 2, 6, 6), ("ell", 42, 95, 6, 4), ("ell", 124, 160, 6, 5), ("ell", 104, 86, 9, 5), ("ell", 172, 95, 8, 6), ("ell", 31, 150, 6, 6), ("ell", 28, 160, 4, 4), ("ell", 128, 145, 6, 5)]
SPRUCE = S.many([S.poly([(60, 46), (70, 48), (72, 58), (62, 58)], 1.4, seed=30), S.poly([(142, 50), (152, 54), (150, 66), (142, 64)], 1.4, seed=31), S.poly([(176, 40), (184, 44), (182, 62), (174, 58)], 1.6, seed=32), S.poly([(76, 104), (88, 104), (88, 116), (78, 116)], 1.4, seed=33),
                 S.poly([(164, 116), (178, 118), (176, 130), (166, 130)], 1.6, seed=34)])
SPEC = ZoneSpec(NAME, W, H, ROADS, lakes=LAKES, deep_shrink=DEEP_SHRINK, fords=FORDS, clearings=CLEARINGS, gaps=GAPS, rock=((HILLS + MOUNT + WALLS + RINGS) - BEYOND.grow(2) + BEYOND) - TONGUE, chasm=SPLITS + CRACKS,
                water=MELT - BEYOND, water_deep=1.4, wood=SPRUCE)
dress_module(globals(), SPEC, sunk=[(TONGUE, -1.8)], chasm_d=5.0, dark=0.8, deep_col=(14, 40, 86), rock_h=2.6,
             ground=[("snow", ("cold_lands/ground/cl_snow_wind.png", 1.22, 0.85), S.rect(-20, -20, 220, 200), 0.93), ("drift", ("cold_lands/ground/cl_snow_trampled.png", 1.14, 0.85), S.rect(-20, -20, 220, 200), 0.80), ("ice", "cold_lands/ground/cl_glacier_ice.png", TONGUE, 2.4, 1.0), ("lane", ("cold_lands/ground/cl_moraine.png", 0.72), LANES, 3.2, 0.4),
                     ("wet", ("cold_lands/ground/cl_snow_steppe.png", 0.95), SLUSH, 1.6, 6.0), ("grass", ("moonglade/ground/mg_clover.png", 0.80, 0.9), THAW, 1.9, 5.0), ("bloom", ("ashenvale/materials/av_bluebell.png", 1.0), S.ell(*CORNER, 72, 68, 0, 6, seed=35), 1.1, 9.0),
                     ("dark", ("deadwind/ground/dw_black_rock.png", 0.95), GORGE, 1.8, 1.6)],
             floor=[("under", ("cold_lands/ground/cl_snow_wind.png", 0.86, 0.9), SPRUCE - S.ell(-6, 190, 100, 96)), ("sealed", ("moonglade/ground/mg_clover.png", 0.95), BEYOND), ("light", ("shimmering_flats/materials/sf_salt_white.png", 1.1, 0.2), WALL)],
             glows=[(WALL, (255, 240, 170), 11.0, 1.0), (CRACKS, (170, 80, 255), 5.0, 0.35)])


def plaza_field(P, wp):
    """The ward ring at the Hyjal edge and the worked floor before Mazthoril."""
    return np.maximum(P.blob(26, 152, 4, 3, 0.6, wp), P.blob(44, 96, 3, 2, 0.6, wp))


def satyr_field(P, wp):
    """Trodden snow: the glacier foot camp, the frostsabers' run, the gorge mouth."""
    return np.maximum.reduce([P.blob(104, 82, 9, 6, 0.6, wp), P.blob(166, 96, 7, 6, 0.6, wp),
                              P.blob(132, 132, 6, 5, 0.6, wp)])

NPC_POSITIONS = {
    "ws_s_tomas":        (98, 78),      # Tomas Quispe, a porter from Caraz in the Cordillera Blanca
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
    ys, xs = np.mgrid[0:H, 0:W]
    L.free_mask &= (TONGUE + THAW + GORGE)(xs + 0.5, ys + 0.5) < -1.5                    # nothing grows there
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
    (166, 134), (178, 108), (20, 124), (94, 154),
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

    # ---- spring: what's grown on this side of the light, and the summer you can see on the other side of it
    for (n, x, y, h) in (("mg_blossom_tree", 38, 134, 8), ("mg_silver_birch", 52, 142, 8), ("mg_blossom_tree", 56, 166, 9), ("mg_silver_birch", 40, 166, 8), ("mg_sapling", 30, 138, 4),
                         ("mg_sapling", 48, 160, 4), ("mg_flower_hedge", 66, 144, 3), ("mg_silver_birch", 18, 124, 8), ("mg_blossom_tree", 68, 158, 8)):
        M(n, x, y, h, solid="core", nudge=3)
    for i, (x, y) in enumerate(((24, 142), (36, 142), (44, 138), (50, 150), (38, 158), (46, 172), (64, 166), (58, 134), (30, 126), (12, 132), (66, 174), (50, 128))):
        M(("mg_gold_flowers", "mg_lupins", "mg_star_flowers", "mg_moon_lilies")[i % 4], x, y, 2 + i % 2, solid=False, nudge=3)
    for (n, x, y, h) in (("mg_ancient_oak", 8, 172, 13), ("mg_willow", 2, 162, 10), ("mg_blossom_tree", 16, 178, 9), ("mg_violet_tree", 22, 178, 8)):
        L.deco(n, x, y, h, path_dir=MG)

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
    L.deco("fw_ashenvale_tree", 9, 164, 11, path_dir=FW)
    F("fw_ashenvale_tree", 30, 168, 11, solid="core")
    F("fw_half_cleansed_tree", 40, 156, 9, solid="core")
    F("fw_moonflowers", 22, 156, 2, solid=False)
    L.deco("ent_runed_waygate", 22, 167, 9, path_dir=CE)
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
