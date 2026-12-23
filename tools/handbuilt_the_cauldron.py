"""
Hand-built Searing Gorge: the Cauldron (200x170), levels 48-52 (claude/badlands_gorge_steppes_brief.md).
Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

IT'S AN ACTUAL CAULDRON. One round pit, half a mile across, going down in rings like a pot's been turned out of the ground, with a lake of
lava at the bottom of it and a road across the lake on what's cooled. Ragnaros's loyalist Dark Irons hold the rings and mean to feed the
fire; the Firelord's elementals come up out of it. At the south end Blackrock Mountain stands over everything, its gate sealed.

    The Thorium Descent ... north (100,16): down from Thorium Point's south gate                       48-49
    The Black Crust ....... north-west (40,50): cooled lava on the top ring, golems and lava spiders   48-50
    The Seam .............. the middle: the lava lake, the road over it, and the river it lets out     49-51
    The Slag Works ........ east (156,60): the loyalists' smelters, on the second ring                 49-50
    The Firelord's Camp ... west (40,118): the loyalist priests' camp round a fire altar               50-51
    The Cinder Rise ....... south-east (154,126): where the fire elementals come up                    50-52
    The Blackrock Gate .... south (96,152): Blackrock Mountain's sealed gate                           51-52

HARD CONTRACTS (world/portal_manager.py): (100,2) Thorium Point, (198,150) the East Steppes, (184,120) the Seam Below.
Blackrock Mountain's gate (96,160) is a picture and a sealed door, not a portal.
The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/searing_gorge/baked_cauldron"
NAME = "The Cauldron"
W, H = 200, 170
SN = "assets/tiles/southern_needles/props/"
SR = "assets/tiles/skull_rock/props/"         # lava spikes, lava pools, ritual braziers, cracked pillars
DP = "assets/tiles/dungeon_props/"
CE = "assets/tiles/cave_entrances/"
SG = "assets/tiles/searing_gorge/props/"      # the Gorge's own (SG4, 8 Dec 2026)
BLD = "assets/buildings/"                     # the Dark Iron set (di_*)
ST = "assets/tiles/stonetalon/props/"         # cinder cones, fumaroles, obsidian boulders

PORTALS = {(100, 2): "Thorium Point", (198, 150): "The East Steppes", (184, 120): "The Seam Below"}
ARRIVALS = [(100, 5), (195, 150), (184, 123)]
START = (100, 8)

LUSH = 0.0
PAVED_PATCHES = [(96, 152, 8, 5)]
BURNED_PATCHES = [(158, 60, 12, 8), (42, 118, 10, 7)]
CORRUPT_PATCHES = [(154, 128, 16, 12), (100, 150, 10, 6)]
BLUEBELL_PATCHES = [(44, 52, 16, 10), (150, 108, 10, 6)]

ROADS = {
    # down from Thorium Point, round the lake's east side ring by ring, to the Blackrock gate
    "descent":  ([(100, 1), (101, 16), (108, 30), (122, 44), (130, 60), (132, 82), (126, 102), (114, 118), (104, 134), (96, 150)], 3.2),
    # west to the black crust, along the top ring
    "crust":    ([(101, 16), (84, 24), (62, 34), (44, 48)], 2.8),
    # east to the slag works
    "works":    ([(130, 58), (144, 58), (158, 60)], 2.8),
    # over the river the lake lets out, to the Firelord's camp
    "camp":     ([(114, 118), (98, 119), (84, 118), (64, 117), (42, 118)], 2.8),
    # straight over the lake on the crust
    "over":     ([(131, 80), (112, 78), (92, 80), (72, 78), (54, 76), (46, 62), (44, 48)], 2.4),
    # south-east past the cinder rise to the Steppes road
    "steppes":  ([(102, 138), (130, 140), (154, 134), (176, 142), (199, 150)], 3.0),
}
S = Shapes(W, H, seed=48)
C = (92, 79)
LAKE = S.ell(C[0], C[1], 27, 22.5, 0, 1.3, seed=1)
CRUST = S.stroke([(120, 80), (112, 78), (92, 80), (72, 78), (62, 78)], 6.0, rough=0.7, seed=2) + S.ell(92, 79, 7.5, 6, 0, 0.8, seed=3)
OUTLET = S.stroke([(86, 98), (83, 110), (85, 122), (76, 138), (64, 152), (56, 176)], (7, 7, 8, 8, 9, 11), rough=0.9, seed=4)
INLET = S.stroke([(158, -6), (146, 12), (128, 24), (116, 40), (106, 58)], (5, 6, 5, 5, 6), rough=0.8, seed=5)
FISSURE = S.stroke([(130, 112), (142, 108), (156, 114), (168, 112)], (2, 5, 6, 3), rough=0.8, seed=6)
POOLS = S.many([S.ell(36, 126, 7, 4.5, 10, 0.7, seed=7), S.ell(168, 50, 6, 3.6, 0, 0.7, seed=8), S.ell(160, 127, 8, 5, 20, 0.8, seed=9), S.ell(30, 54, 5, 3.4, 0, 0.6, seed=10)])
LAVA = ((LAKE - CRUST) + OUTLET + INLET + FISSURE + POOLS)
#: the rings: cliffs all the way round, each a step up from the last, with a ramp wherever there's a road and a few besides
RINGS = [S.ring(C[0], C[1], r, w, 0.7, seed=11 + i, squash=q) for i, (r, w, q) in enumerate([(41, 3.0, 0.84), (60, 3.4, 0.84), (81, 3.8, 0.84)])]
RAMPS = S.many([S.stroke([C, (x, y)], w, smooth=False) for (x, y, w) in ((20, 60, 9), (30, 130, 9), (150, 150, 9), (178, 60, 9), (92, 190, 14), (108, -20, 13), (160, 14, 7), (4, 96, 7), (190, 104, 8))])
LANDINGS = S.many([S.ell(40, 46, 13, 9, 0, 1, seed=15), S.ell(158, 58, 15, 11, 0, 1, seed=16), S.ell(40, 116, 17, 11, 0, 1, seed=17), S.ell(156, 128, 19, 12, 0, 1, seed=18),
                   S.ell(96, 150, 15, 9, 0, 1, seed=19), S.ell(94, 28, 7, 5, 0, 1, seed=20)])
RIM = S.outside(S.ell(98, 84, 101, 82, 0, 3.2, seed=21) + S.poly([(150, 138), (220, 140), (220, 160), (150, 158)], 1.5, seed=22) + S.rect(90, -30, 110, 16)
                + S.poly([(172, 108), (192, 112), (192, 130), (172, 132)], 1.2, seed=23) + S.ell(188, 14, 8, 8, 0, 1, seed=24) + S.stroke([(188, 14), (166, 26)], 8)
                + S.poly([(6, 130), (30, 124), (36, 150), (14, 150)], 2, seed=25))
FORDS = [(84, 118, 9.0), (123, 32, 8.0)]
RIVERS, WOODS, BELTS = [], [], []
LAKES, DEEP_SHRINK = {}, {}
NO_FOAM = [(100, 85, 400)]
CLEARINGS = [(158, 58, 12, 8), (42, 116, 12, 8), (96, 150, 10, 6)]
HIDDEN_DOOR = (190, 12)
GAPS = [("ell", 100, 2, 6, 5), ("ell", 198, 150, 6, 5), ("ell", 184, 122, 5, 4), ("ell", 96, 152, 11, 7), ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5)]
SPEC = ZoneSpec(NAME, W, H, ROADS, clearings=CLEARINGS, gaps=GAPS, fords=FORDS, rock=((S.many(RINGS) - RAMPS - LANDINGS) + RIM) - LAVA.grow(1.0),
                water=LAVA, water_deep=0.8, road_corridor=1.4)
STEPS = [S.ell(C[0], C[1], r, r * 0.84, 0, 0.6, seed=30 + i) for i, r in enumerate((42, 61, 82))]
dress_module(globals(), SPEC, sunk=[(s, 1.5) for s in STEPS], rock_h=2.4,
             ground=[("low", ("stonetalon/materials/st_scoria.png", 0.80), STEPS[0], 1.1, 2.0),
                     ("mid", ("stonetalon/materials/st_basalt.png", 1.15), STEPS[1] - STEPS[0], 0.95, 2.0),
                     ("top", ("stonetalon/materials/st_ash_plain.png", 0.92), STEPS[2] - STEPS[1], 0.95, 2.0),
                     ("crust", ("stonetalon/materials/st_obsidian.png", 1.1), CRUST + LAVA.grow(2.0) - LAVA, 1.2, 1.6),
                     ("slagw", "tempest/materials/tmp_ironslag.png", LANDINGS & S.rect(136, 40, 180, 74), 1.0, 3.0)],
             floor=[("molten", "searing_gorge/materials/sg_molten.png", LAVA.grow(-0.8) - S.many([S.ell(84, 118, 7, 5), S.ell(123, 32, 6, 5)]))],
             glows=[(LAVA, (255, 120, 40), 7.0, 0.20), (S.ell(C[0], C[1], 30, 25), (255, 130, 50), 24.0, 0.10)])


def plaza_field(P, wp):
    """The flagstones before the Blackrock gate."""
    return P.blob(96, 152, 8, 5, 0.6, wp)


def satyr_field(P, wp):
    """Steaming ground along the Seam's banks."""
    return np.maximum(P.blob(100, 70, 10, 8, 0.6, wp), P.blob(70, 130, 8, 6, 0.6, wp))


#: the people out in the Cauldron (tools/build_searing_gorge_people.py)

NPC_POSITIONS = {
    "ca_vent_team": (92, 28),         # the Icelandic crew's forward vent team on the descent
    "ca_brotherhood_scout": (136, 112),  # a Brotherhood scout watching the cinder rise
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(184, 120): ("ent_volcanic_fissure", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Molten Floor", 0, 0, 200, 170, "The Cauldron"),
    ("The Thorium Descent", 90, 0, 50, 40, None),
    ("The Black Crust", 6, 20, 70, 50, None),
    ("The Seam", 60, 40, 60, 100, None),
    ("The Slag Works", 136, 36, 50, 40, None),
    ("The Firelord's Camp", 14, 98, 56, 40, None),
    ("The Cinder Rise", 128, 104, 60, 46, None),
    ("The Blackrock Gate", 76, 138, 44, 32, None),
]

TREES = {
    "big":   [(ST + "st_cinder_cone.png", 6), (SR + "cracked_pillar.png", 6)],
    "mid":   [(ST + "st_obsidian_boulder.png", 3), (SR + "lava_spikes.png", 3)],
    "small": [(ST + "st_pumice_pile.png", 2), (ST + "st_obsidian_boulder.png", 2)],
    "woods": [(ST + "st_cinder_cone.png", 6)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "A river of lava where the two worlds grind together, black crust round it, and "
                             "Blackrock Mountain standing over the far end. The Seam is wider than it was yesterday.",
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
    E.scatter_trees(L, TREES, seed=7601, spacing=11.0, grove_keep=0.2)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


NO_TREES = [(42, 118, 12, 8), (158, 60, 12, 8), (96, 152, 10, 7), (100, 8, 8, 6), (194, 150, 8, 6)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Ground clutter: obsidian, pumice, the odd bone."""
    import random
    rnd = random.Random(7603)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"obs": 0, "pum": 0, "bones": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["obs"] < 14 and r < 0.012:
            n["obs"] += bool(L.prop("st_obsidian_boulder", x, y, 3, path_dir=ST, solid=False, nudge=0))
        elif n["pum"] < 8 and r < 0.020:
            n["pum"] += bool(L.prop("st_pumice_pile", x, y, 2, path_dir=ST, solid=False, nudge=0))
        elif n["bones"] < 6 and r < 0.026:
            n["bones"] += bool(L.prop("bone_pile", x, y, 2, path_dir=SR, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (20, 30), (60, 20), (130, 14), (190, 40), (186, 112), (150, 150), (40, 150), (24, 100), (140, 80),
    (110, 60), (50, 80), (176, 130),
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
    K = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=SR, **kw)       # noqa: E731
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)       # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)      # noqa: E731
    G = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DP, **kw)       # noqa: E731
    T = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=ST, **kw)       # noqa: E731

    T("st_obsidian_boulder", HIDDEN_DOOR[0] - 3, HIDDEN_DOOR[1] + 4, 4, solid="core", nudge=0)
    # ---- the descent: the Brotherhood's gate at the top, the vent team's rig on the way down
    C("ent_town_dark_iron_gate", 100, 8, 8, solid=False, road_ok=True)
    G("rf_steam_vent", 88, 32, 3, solid="core")
    G("rf_tool_rack", 96, 22, 3, solid="core")
    # ---- the black crust: lava spikes, the odd golem husk
    K("lava_spikes", 36, 44, 3, solid="core")
    G("rf_golem_husk", 54, 56, 4, solid="core")
    G("rf_obsidian_spikes", 28, 58, 3, solid="core")
    # ---- the slag works: smelter, crucible, slag heaps, the blast furnace
    B("di_smeltery", 164, 48, 10, solid="core")
    B("di_blast_furnace", 150, 50, 10, solid="core")
    B("di_crucible", 172, 62, 4, solid="core")
    B("di_slag_heap", 146, 66, 4, solid="core")
    B("di_slag_heap", 168, 70, 4, solid="core")
    B("di_ore_cart", 156, 66, 3, solid="core")
    # ---- the Firelord's camp: the priests' altar over the lava pool, braziers, a shrine
    G("rf_sacrificial_altar", 42, 112, 4, solid="core")
    K("ritual_brazier", 34, 112, 4, solid="core")
    K("ritual_brazier", 50, 112, 4, solid="core")
    B("di_shrine", 52, 124, 7, solid="core")
    G("rf_cult_banner", 30, 122, 4, solid="core")
    B("di_barracks", 24, 108, 9, solid="core")
    # ---- the cinder rise: cinder cones round the vent, lava spikes
    T("st_cinder_cone", 146, 124, 6, solid="core")
    T("st_cinder_cone", 170, 120, 6, solid="core")
    K("lava_spikes", 152, 136, 3, solid="core")
    # ---- the Blackrock gate: the mountain's sealed gate, braziers
    L.prop("sg_blackrock_gate", 96, 160, 11, path_dir=SG, solid="core")      # SG4, Kyle's art: statues and all
    B("di_brazier", 90, 148, 3, solid="core")
    B("di_brazier", 102, 148, 3, solid="core")
    # ---- the Steppes road out
    C("ent_gate_stone_pillars", 192, 150, 7, solid=False, road_ok=True)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_the_cauldron():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
