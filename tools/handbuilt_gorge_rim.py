"""
Hand-built Searing Gorge: the Gorge Rim (200x170), levels 44-48 (claude/badlands_gorge_steppes_brief.md).
Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

THE LAND'S COMING APART IN STRIPS. The graft is Iceland's rift, and the two worlds' crusts never stopped grinding, so the whole rim is torn
into long strips running south-west to north-east with splits between them that get wider every week. The ones nearest the glacier have
filled with meltwater so clear you can see all the way down. The ones nearest the Cauldron haven't got water in them.

    The Gorge Pass ........ east (198,124): in from Badlands South's Gorge pass                       44-45
    The Moss Fields ....... east middle (150,90): a strip of old lava under thick grey-green moss     44-45
    The Thorium Road ...... south (60,150): down to Thorium Point's gate                              44-46
    The Steam Fields ...... the middle (96,104): fumaroles, sulphur, blue hot springs                 45-46
    The Glacier Tongue .... north-west (36,34): the ice, lying on the first strip                     46-47
    Firewatch Ridge ....... north (104,34): the Dark Irons' watch over the rim                        47-48
    The Slag Pits ......... north-east (156,34): the Dark Iron slave pits, and the tunnels under them (172,18)  46-48

HARD CONTRACTS (world/portal_manager.py): (198,124) Badlands South, (60,168) Thorium Point, (172,18) the Slave Tunnels.
The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/searing_gorge/baked_rim"
NAME = "The Gorge Rim"
W, H = 200, 170
SN = "assets/tiles/southern_needles/props/"   # cairns, boulders, bones
SR = "assets/tiles/skull_rock/props/"         # lava spikes, cracked pillars
DP = "assets/tiles/dungeon_props/"
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"                     # the Dark Iron set (di_*)
PS = "assets/tiles/plaguelands_secrets/props/"
ST = "assets/tiles/stonetalon/props/"         # fumaroles, cinder cones, moss and obsidian boulders

PORTALS = {(198, 124): "Badlands South", (60, 168): "Thorium Point", (172, 18): "The Slave Tunnels"}
ARRIVALS = [(195, 124), (60, 165), (172, 21)]
START = (192, 124)

ROADS = {
    # in from the pass, west over the splits and the steam fields to the town road
    "pass":     ([(199, 124), (184, 121), (166, 114), (146, 106), (126, 102), (104, 108), (84, 118), (68, 132), (61, 150), (60, 169)], 3.2),
    # north from the steam fields up onto Firewatch Ridge and east to the slag pits
    "ridge":    ([(108, 106), (112, 82), (112, 60), (106, 42), (124, 32), (148, 32), (166, 26), (172, 21)], 2.8),
    # west from the steam fields to the glacier's foot
    "glacier":  ([(96, 112), (80, 92), (60, 70), (44, 50)], 2.6),
}
S = Shapes(W, H, seed=44)
#: the splits: the first two are full of meltwater, the other three aren't full of anything you'd want to touch
COLD = [S.stroke([(6, 122), (16, 102), (34, 82), (52, 58), (66, 38), (74, 14)], (2, 5, 8, 9, 7, 2), rough=1.0, seed=1),
        S.stroke([(26, 156), (38, 134), (58, 110), (78, 80), (92, 54), (94, 34)], (2, 7, 10, 10, 7, 2), rough=1.0, seed=2)]
HOT = [S.stroke([(82, 164), (90, 146), (108, 130), (126, 112), (136, 86), (140, 62), (138, 46)], (2, 6, 9, 10, 9, 6, 2), rough=1.0, seed=3),
       S.stroke([(116, 164), (134, 146), (152, 128), (164, 104), (172, 78), (178, 54), (190, 38)], (3, 9, 12, 13, 12, 8, 3), rough=1.0, seed=4),
       S.stroke([(158, 168), (174, 152), (184, 136), (189, 116), (190, 92), (196, 74)], (3, 7, 9, 9, 7, 3), rough=1.0, seed=5)]
#: the ones that opened this week
NEW = S.many([S.stroke(p, w, rough=0.4, seed=6 + i) for i, (p, w) in enumerate([
    ([(48, 104), (56, 92), (68, 82)], (1, 2.6, 1)), ([(98, 140), (112, 118), (118, 100)], (1, 2.4, 1)), ([(140, 128), (150, 110), (154, 90), (160, 68)], (1, 2.6, 2.4, 1)),
    ([(118, 74), (124, 58), (122, 46)], (1, 2.4, 1)), ([(66, 60), (78, 42), (84, 26)], (1, 2.4, 1)), ([(20, 140), (28, 124), (40, 112)], (1, 2.6, 1)),
    ([(172, 128), (180, 112), (182, 98)], (1, 2.4, 1))])])
WAYS = S.many([S.stroke(q, 5.8, rough=0.3, smooth=False) for q in [
    [(116, 104), (138, 104)], [(146, 106), (176, 118)], [(178, 121), (198, 123)], [(38, 118), (62, 130)], [(66, 74), (92, 92)], [(36, 62), (58, 74)],
    [(12, 94), (26, 104)], [(80, 52), (104, 56)], [(128, 58), (152, 62)], [(164, 60), (190, 66)], [(80, 142), (104, 150)], [(126, 144), (146, 156)],
    [(146, 40), (128, 48)], [(60, 24), (82, 32)], [(148, 84), (182, 90)], [(166, 146), (186, 152)], [(104, 108), (126, 116)], [(106, 62), (130, 66)], [(70, 118), (52, 100)]]] + [S.ell(186, 116, 5.5, 4.5)])
MESHES = S.many([S.ell(16, 70, 9, 13, 20, 1.6, seed=20), S.ell(128, 146, 7, 5, -40, 1.4, seed=21), S.ell(166, 80, 5, 8, 20, 1.2, seed=22) , S.ell(12, 144, 9, 10, 0, 1.6, seed=23),
                 S.ell(88, 20, 9, 6, 0, 1.4, seed=24), S.ell(46, 142, 6, 8, 30, 1.3, seed=25), S.ell(152, 52, 7, 4, -30, 1.2, seed=26), S.ell(122, 86, 4, 7, 20, 1.2, seed=27)])
RIM = S.outside(S.poly([(-20, 96), (6, 94), (4, 60), (10, 36), (6, 14), (20, 5), (50, 8), (70, 4), (96, 10), (120, 5), (150, 9), (186, 5), (195, 24), (190, 48),
                        (196, 80), (193, 108), (220, 112), (220, 136), (193, 138), (190, 160), (160, 165), (130, 160), (100, 166), (76, 161), (74, 190), (46, 190),
                        (44, 162), (16, 163), (5, 142), (8, 116), (-20, 112)], rough=2.4, seed=28))
#: the glacier, come down off the mountain onto the first strip
ICE = S.poly([(-20, -20), (66, -20), (58, 10), (54, 26), (48, 40), (40, 48), (32, 50), (26, 42), (20, 46), (12, 36), (-20, 40)], rough=1.8, seed=29)
CREVASSES = S.many([S.stroke(p, w, rough=0.3, seed=30 + i) for i, (p, w) in enumerate([
    ([(14, 22), (24, 18), (36, 20)], (1, 2.4, 1)), ([(20, 32), (32, 29), (44, 32)], (1, 2.4, 1)), ([(36, 10), (46, 13), (54, 12)], (1, 2, 1))])])
RIVERS, FORDS, WOODS, BELTS = [], [], [], []
#: blue hot springs in the steam fields
LAKES = {"spring": [(92, 126, 5, 3, 0.2, 0.4), (112, 122, 3.4, 2.4, 0, 1.2), (84, 104, 3.4, 2.4, 0.5, 2.2)]}
DEEP_SHRINK = {"spring": 1.6}
CLEARINGS = [(156, 34, 12, 8), (104, 34, 10, 6), (96, 104, 12, 8)]
BLUEBELL_PATCHES, CORRUPT_PATCHES = [], []
BURNED_PATCHES = [(156, 34, 14, 9)]
PAVED_PATCHES = [(104, 34, 6, 4)]
LUSH = 0.0
HIDDEN_DOOR = (8, 104)
GAPS = [("ell", 198, 124, 6, 5), ("ell", 60, 168, 6, 6), ("ell", 172, 20, 5, 4), ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5)]
SPLITS = S.many([*COLD, *HOT]) + NEW + CREVASSES
_WATER = S.many(COLD).grow(-1.0) - WAYS.grow(0.5)
_FIRE = S.many(HOT).grow(-1.5) - WAYS.grow(0.6)
SPEC = ZoneSpec(NAME, W, H, ROADS, lakes=LAKES, deep_shrink=DEEP_SHRINK, clearings=CLEARINGS, gaps=GAPS, rock=(RIM + MESHES) - ICE.grow(-6), chasm=SPLITS, bridges=WAYS,
                road_corridor=1.6)
MOSS = S.poly([(110, 158), (128, 136), (142, 112), (148, 84), (150, 60), (172, 56), (166, 84), (158, 108), (144, 130), (126, 152)], 3, seed=35)
STEAM = S.poly([(66, 150), (80, 120), (98, 90), (104, 74), (128, 76), (126, 100), (108, 124), (88, 142)], 3, seed=36)
dress_module(globals(), SPEC, sunk=[(ICE, -1.6)], chasm_d=6.0, dark=0.9, deep_col=(8, 8, 12), rock_h=2.6,
             ground=[("moss", ("stonetalon/materials/st_wet_moss.png", 1.05, 0.95), MOSS, 1.05, 5.0),
                     ("sulphur", ("stonetalon/materials/st_steaming_ground.png", 1.12), STEAM, 0.95, 6.0),
                     ("yellow", "stonetalon/materials/st_sulphur.png", S.many([S.ell(92, 126, 9, 6), S.ell(112, 122, 7, 5), S.ell(84, 104, 7, 5)]), 0.9, 3.0),
                     ("ice", "cold_lands/ground/cl_glacier_ice.png", ICE, 1.3, 1.6),
                     ("snow", "underdark/materials/ud_snow_pack.png", ICE.grow(6), 0.8, 5.0),
                     ("raw", ("stonetalon/materials/st_scoria.png", 0.9), S.many(HOT).grow(2.4), 1.0, 2.0)],
             floor=[("melt", ("stonetalon/materials/st_crater_shallow.png", 1.0), _WATER), ("deepm", ("stonetalon/materials/st_crater_deep.png", 0.92), _WATER.grow(-1.8)),
                    ("fire", "searing_gorge/materials/sg_molten.png", _FIRE)],
             glows=[(_FIRE, (255, 120, 40), 6.0, 0.30), (_WATER, (120, 215, 255), 4.0, 0.12)])


def plaza_field(P, wp):
    """The Dark Irons' watch on the ridge."""
    return P.blob(104, 34, 6, 4, 0.6, wp)


def satyr_field(P, wp):
    """Steaming ground: the fumarole fields."""
    return P.blob(96, 110, 12, 8, 0.6, wp)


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
    PS = "assets/tiles/plaguelands_secrets/props/"   # the glacier's seracs (the Plaguelands' north)
    L.prop("ps_glacier_seracs", 30, 36, 5, path_dir=PS, solid="core")
    L.prop("ps_glacier_seracs", 46, 28, 5, path_dir=PS, solid="core")
    L.prop("ps_glacier_seracs", 20, 30, 4, path_dir=PS, solid="core")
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
