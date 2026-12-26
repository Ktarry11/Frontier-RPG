"""
Hand-built Winterspring North (200x180), levels 58-60 (docs/winterspring_brief.md). Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

A RIVER OF ICE WITH STRIPES DOWN IT. The High Glacier comes off the black peaks in the corner and runs half the length of the map, and wherever
two arms of it have met on the way down there's a dark line of broken rock carried along the join, so it looks like a road with lanes on it
that somebody built for giants. It moves a yard a day. At the bottom it turns into an actual river, all of it at once, spread out over a mile
of gravel.

Kyle, 4 Dec 2026: North sits above Everlook and has no door to town. It has two ways in: one from the eastern side of Winterspring West, one
from the western side of Winterspring East. "Have the northern cave have 2 entrances to one large cave system".

    The two ways in ........ the south edge: from West (30,177), from East (170,177)
    The Deeps' doors ....... (44,148) by the West way, (156,148) by the East way: one cave, two doors
    The Trapline ........... west (56,100): a transplant trapper's camp; Wade Lindgren camps here
    Frostsaber Rock ........ north-west (44,40): a great rock in the snow with a bowl in it, the frostsabers' ground
    The High Glacier ....... from the north-east corner to its snout at (112,66). You can walk on it
    The Braided Flats ...... the middle (100,96): the river running wide across the gravel
    The Slumps ............. east (166,90): where the frozen ground has thawed and gone down in steps

HARD CONTRACTS (world/portal_manager.py): Winterspring West (30,177), Winterspring East (170,177), the Winterfall Deeps (44,148) and (156,148).
The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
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

DEEPS, THAW = "The Winterfall Deeps", "The Long Thaw"
PORTALS = {(30, 177): "Winterspring West", (170, 177): "Winterspring East",
           (44, 148): DEEPS, (156, 148): DEEPS, (45, 30): THAW}
ARRIVALS = [(30, 174), (170, 174), (44, 151), (156, 151), (45, 33)]
START = (30, 170)

LUSH = 0.0
PAVED_PATCHES = []
BURNED_PATCHES = [(56, 100, 3, 2)]
CORRUPT_PATCHES = [(44, 148, 6, 4), (156, 148, 6, 4)]
BLUEBELL_PATCHES = [(100, 100, 12, 6), (70, 108, 6, 4), (130, 100, 7, 4)]

ROADS = {
    "west_in":   ([(30, 178), (30, 164), (36, 150), (48, 136)], 3.0),
    "east_in":   ([(170, 178), (170, 164), (164, 150), (152, 136)], 3.0),
    # the crossing between the two ways in: the ring's top
    "cross":     ([(48, 136), (70, 130), (100, 128), (130, 130), (152, 136)], 3.2),
    # up the west side to the trapline and on to Frostsaber Rock
    "trapline":  ([(48, 136), (52, 118), (56, 100), (52, 80), (47, 62), (45, 48)], 2.8),
    # up the east side past the slumps to the ice
    "glacier":   ([(152, 136), (160, 116), (164, 96), (160, 76), (152, 60), (144, 48)], 2.8),
    # across the flats from the trapline to the slumps
    "flats":     ([(56, 100), (78, 97), (104, 98), (126, 96), (146, 92), (164, 92)], 2.4),
    # an old track north off the flats toward the glacier's moraine, that stops at a lone block of ice
    "moraine":   ([(92, 97), (96, 82), (100, 70), (104, 60)], 1.8),
    # the short spurs to the Deeps' doors
    "deeps_w":   ([(36, 150), (44, 151)], 2.2),
    "deeps_e":   ([(164, 150), (156, 151)], 2.2),
}
S = Shapes(W, H, seed=58)
FLOW = [(208, -14), (184, 8), (164, 20), (146, 30), (130, 42), (119, 54), (112, 64)]
WIDE = (62, 52, 44, 38, 32, 25, 15)
GLACIER = S.stroke(FLOW, WIDE, rough=1.3, seed=1) + S.stroke([(130, -14), (138, 6), (148, 18), (152, 28)], (26, 22, 18, 12), rough=1.0, seed=2)


def _lane(k):
    """A line of rock carried along inside the ice: k is how far across it is, -1 to 1."""
    out = []
    for i, ((x, y), w) in enumerate(zip(FLOW, WIDE)):
        (ax, ay), (bx, by) = FLOW[max(0, i - 1)], FLOW[min(len(FLOW) - 1, i + 1)]
        n = np.hypot(bx - ax, by - ay)
        out.append((x - (by - ay) / n * w * 0.5 * k, y + (bx - ax) / n * w * 0.5 * k))
    return out


LANES = S.many([S.stroke(_lane(k), w, rough=0.35, seed=3 + i) for i, (k, w) in enumerate([(-0.62, 1.1), (-0.30, 2.0), (0.06, 1.2), (0.40, 2.3), (0.70, 1.1)])]) & GLACIER
SPLITS = S.many([S.stroke(p, w, rough=0.3, seed=9 + i) for i, (p, w) in enumerate([
    ([(156, 6), (162, 10), (166, 16)], (0.8, 2.2, 0.8)), ([(168, 26), (174, 32), (178, 40)], (0.8, 2.4, 0.8)), ([(116, 40), (121, 45), (123, 51)], (0.8, 2.0, 0.8)),
    ([(134, 46), (140, 51), (143, 56)], (0.8, 2.0, 0.8)), ([(138, 16), (143, 21), (147, 23)], (0.8, 2.0, 0.8)), ([(184, 18), (191, 24), (194, 32)], (0.8, 2.6, 0.8))])])
#: the river: it comes out from under the ice all at once and can't decide
GRAVEL = S.poly([(106, 64), (122, 66), (128, 80), (138, 98), (132, 112), (112, 118), (96, 122), (82, 134), (70, 150), (64, 178), (62, 200), (36, 200), (42, 176), (50, 156), (56, 140), (62, 124), (68, 106), (78, 92), (92, 80), (100, 72)], 2.4, seed=16)
STRANDS = S.many([S.stroke(p, w, rough=0.4, seed=17 + i) for i, (p, w) in enumerate([
    ([(112, 66), (108, 80), (96, 90), (84, 104), (78, 120), (68, 136), (58, 154), (52, 186)], (5, 4, 3.4, 4, 3.6, 4.4, 5, 6)), ([(114, 68), (118, 82), (112, 96), (98, 106), (88, 118), (78, 130), (68, 146), (60, 160)], (4, 3.2, 3, 3.4, 3, 3.4, 3, 2)),
    ([(108, 80), (102, 96), (106, 108), (96, 114), (84, 122)], (2.6, 2.4, 2.2, 2.4, 1.6)), ([(118, 82), (128, 94), (122, 106), (108, 112), (98, 116)], (2.6, 2.4, 2.4, 2.2, 1.6)), ([(84, 104), (72, 112), (66, 126), (62, 140)], (2.4, 2.2, 2.4, 1.6)),
    ([(94, 90), (80, 94), (72, 104)], (2, 1.8, 1.4))])])
RIVERS, WOODS, BELTS = [], [], []
FORDS = [(62, 132, 8), (72, 131, 8), (84, 130, 6), (100, 98, 10), (112, 98, 8), (124, 97, 8), (84, 98, 9), (72, 100, 7)]
LAKES = {"tarn": [(146, 38, 4, 2.6, 0.2, 0.5)], "kettle": [(70, 72, 5, 4, 0, 2.2), (178, 122, 5, 4, 0, 0.8), (124, 146, 5, 3, 0, 2.9)]}
DEEP_SHRINK = {"tarn": 1.4, "kettle": 2.4}
#: Frostsaber Rock: one great block with a bowl worn into its south side
ROCK = S.poly([(18, 24), (30, 14), (50, 12), (68, 20), (74, 34), (70, 50), (60, 57), (30, 58), (20, 50), (15, 38)], 1.6, seed=26) - S.poly([(34, 60), (32, 44), (36, 32), (46, 27), (56, 32), (59, 44), (55, 60)], 1.0, seed=27)
PEAKS = S.many([S.poly([(74, -20), (128, -20), (126, 6), (118, 16), (110, 30), (98, 40), (92, 30), (84, 20), (76, 8)], 2.4, seed=28), S.poly([(152, -20), (176, -20), (166, 2), (156, 6), (150, -2)], 1.4, seed=29),
                S.poly([(220, 22), (220, 200), (184, 200), (184, 176), (190, 160), (184, 146), (192, 130), (188, 108), (194, 90), (188, 70), (184, 56), (192, 44)], 2.4, seed=30),
                S.poly([(-20, -20), (74, -20), (70, 6), (44, 5), (22, 8), (8, 20), (10, 40), (5, 58), (12, 78), (8, 98), (14, 116), (9, 134), (15, 154), (16, 200), (-20, 200)], 2.2, seed=31),
                S.poly([(82, 200), (84, 172), (98, 162), (116, 166), (136, 160), (156, 168), (156, 200)], 2.2, seed=32), S.ell(166, 56, 8, 5, 40, 1.4, seed=33), S.ell(142, 74, 7, 5, 0, 1.3, seed=34), S.ell(136, 118, 6, 5, 0, 1.2, seed=35),
                S.ell(76, 74, 5, 6, 0, 1.2, seed=36), S.ell(28, 82, 7, 9, 0, 1.4, seed=37)])
#: the slumps: the ground's let go in three steps, each with a raw face on it
STEPS = [S.ell(173, 92, r, r * 1.05, 0, 1.0, seed=38 + i) for i, r in enumerate((17, 11.5, 6.5))]
CLEARINGS = [(30, 170, 7, 8), (170, 170, 7, 8), (56, 100, 11, 9), (45, 44, 10, 11), (165, 90, 9, 8), (44, 150, 7, 5), (156, 150, 7, 5)]
HIDDEN_DOOR = (104, 55)
GAPS = [("ell", 30, 177, 6, 6), ("ell", 170, 177, 6, 6), ("ell", 44, 149, 6, 5), ("ell", 156, 150, 6, 5), ("ell", 165, 90, 9, 8), ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5), ("ell", 46, 46, 8, 8), ("ell", 45, 32, 5, 5)]
SPRUCE = S.many([S.poly([(20, 104), (34, 100), (38, 118), (24, 124)], 1.8, seed=41), S.poly([(76, 40), (88, 44), (88, 62), (78, 60)], 1.6, seed=42), S.poly([(108, 136), (120, 136), (118, 148), (106, 148)], 1.4, seed=43),
                 S.poly([(172, 126), (184, 130), (180, 144), (170, 140)], 1.6, seed=44), S.poly([(88, 142), (98, 140), (100, 152), (90, 154)], 1.4, seed=45), S.poly([(136, 142), (146, 144), (144, 156), (134, 156)], 1.4, seed=46), S.poly([(60, 66), (66, 60), (68, 68)], 1.0, seed=47)])
SPEC = ZoneSpec(NAME, W, H, ROADS, lakes=LAKES, deep_shrink=DEEP_SHRINK, fords=FORDS, clearings=CLEARINGS, gaps=GAPS, rock=(PEAKS - GLACIER.grow(1)) + ROCK, chasm=SPLITS, water=STRANDS - GLACIER, water_deep=1.0, wood=SPRUCE - GLACIER)
dress_module(globals(), SPEC, sunk=[(GLACIER, -2.0), *[(s, 1.1) for s in STEPS]], chasm_d=5.0, dark=0.75, deep_col=(14, 52, 96), rock_h=2.8,
             ground=[("snow", ("cold_lands/ground/cl_snow_wind.png", 1.22, 0.85), S.rect(-20, -20, 220, 200), 0.93), ("drift", ("cold_lands/ground/cl_snow_trampled.png", 1.14, 0.85), S.rect(-20, -20, 220, 200), 0.80), ("ice", "cold_lands/ground/cl_glacier_ice.png", GLACIER, 2.4, 1.0), ("lane", ("cold_lands/ground/cl_moraine.png", 0.72), LANES, 3.2, 0.4), ("bar", ("cold_lands/ground/cl_moraine.png", 1.05), GRAVEL - GLACIER, 1.4, 2.4),
                     ("till", ("cold_lands/ground/cl_scree_snow.png", 0.9), GLACIER.grow(3.5) - GLACIER, 1.5, 2.0), ("raw", ("cold_lands/ground/cl_mud_bank.png", 0.62), S.many([STEPS[0] - STEPS[1].grow(3.4), STEPS[1] - STEPS[2].grow(3.0), STEPS[2]]), 1.5, 1.0)],
             floor=[("under", ("cold_lands/ground/cl_snow_wind.png", 0.86, 0.9), SPRUCE)])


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


CAVES = {(44, 148): ("ent_plague_cave", 7, 5), (156, 148): ("ent_root_cave", 7, 5), (45, 30): ("ent_door_wellstone", 7, 5)}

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
    ys, xs = np.mgrid[0:H, 0:W]
    L.free_mask &= (GLACIER + GRAVEL)(xs + 0.5, ys + 0.5) < -1.5                    # nothing grows there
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
