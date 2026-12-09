"""
Hand-built Searing Gorge: the Cauldron (200x170), levels 48-52 (claude/badlands_gorge_steppes_brief.md).

The hot side of the Seam. Past Thorium Point the rim drops into the open rift: a river of lava runs down the middle
where the two crusts grind together, black crust round it, and fissures splitting off it that weren't there last week.
Ragnaros's loyalist Dark Irons hold the Cauldron and mean to feed the rift; the Firelord's elementals come up out of
it. At the south end Blackrock Mountain stands over everything, its gate sealed (Kyle: "we set it up but no dungeon
yet"), and the road runs on south-east toward the Burning Steppes.

    The Thorium Descent ... north (100,16): down from Thorium Point's south gate                       48-49
    The Black Crust ....... north-west (40,50): cooled lava fields, golems and lava spiders            48-50
    The Seam .............. the middle: the lava river, its crust bridges and the fissures             49-51
    The Slag Works ........ east (156,60): the loyalists' smelters and slag heaps                       49-50
    The Firelord's Camp ... west (40,118): the loyalist priests' camp round a fire altar                50-51
    The Cinder Rise ....... south-east (154,126): where the fire elementals come up                     50-52
    The Blackrock Gate .... south (96,152): Blackrock Mountain's sealed gate                            51-52

HARD CONTRACTS (world/portal_manager.py)
  (100, 2)    <-> Thorium Point        its Cauldron gate (70,108)
  (198, 150)  <-> Burning Steppes      when the Steppes go in (fails safe until then)
  (184, 120)  <-> The Seam Below       the cave under the cinder rise
  Blackrock Mountain's gate (96,160) is a picture and a sealed door, not a portal.
"""
import numpy as np

from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/searing_gorge/baked_cauldron"
NAME = "The Cauldron"
W, H = 200, 170
SN = "assets/tiles/southern_needles/props/"
SR = "assets/tiles/skull_rock/props/"         # lava spikes, lava pools, ritual braziers, cracked pillars
DP = "assets/tiles/dungeon_props/"
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"                     # the Dark Iron set (di_*)
ST = "assets/tiles/stonetalon/props/"         # cinder cones, fumaroles, obsidian boulders

PORTALS = {(100, 2): "Thorium Point", (198, 150): "Burning Steppes", (184, 120): "The Seam Below"}
ARRIVALS = [(100, 5), (195, 150), (184, 123)]
START = (100, 8)

# ------------------------------------------------------------------ the plan
ROADS = {
    # down from Thorium Point, south along the Seam's east side to the Blackrock gate
    "descent":  ([(100, 1), (102, 16), (112, 34), (124, 52), (128, 76), (122, 100), (110, 122), (100, 140),
                  (96, 152)], 3.2),
    # west across the Seam's northern bridge to the black crust
    "crust":    ([(102, 16), (84, 26), (66, 40), (44, 50)], 2.8),
    # east to the slag works
    "works":    ([(124, 52), (142, 56), (158, 60)], 2.8),
    # across the southern bridge to the Firelord's camp
    "camp":     ([(110, 122), (88, 118), (64, 116), (42, 118)], 2.8),
    # south-east past the cinder rise to the Steppes road
    "steppes":  ([(100, 140), (130, 140), (154, 132), (176, 142), (199, 150)], 3.0),
}

#: THE SEAM: lava down the middle where the two crusts grind (shallow = black crust you can walk, deep = molten).
#: Its crust bridges are the fords.
RIVERS = [([(150, 2), (128, 20), (96, 36), (82, 60), (90, 84), (78, 104), (84, 128), (66, 150), (56, 168)],
           7.5, 5.5),
          # a fissure splitting off east toward the cinder rise
          ([(90, 84), (112, 92), (138, 104), (158, 112)], 4.5, 3.0)]
FORDS = [(108, 26, 9.0), (84, 118, 9.0), (123, 99, 7.0)]
#: lava pools: the Firelord's altar pool, the slag works' run-off, the cinder rise's vent
LAKES = {"lava": [(36, 124, 6, 4, 0.2, 0.6), (166, 50, 5, 3, 0, 1.4), (160, 128, 7, 5, 0.4, 2.2),
                  (40, 40, 4, 3, 0, 3.1)]}
DEEP_SHRINK = {"lava": 1.6}

MESAS = [
    (20, 80, 10, 14, 0), (60, 84, 6, 5, 0), (146, 88, 8, 6, 0), (178, 92, 8, 14, 0), (20, 150, 10, 8, 0),
    (130, 160, 14, 6, 0), (176, 26, 10, 8, 0), (52, 14, 12, 6, 0), (140, 30, 6, 4, 0),
    # Blackrock Mountain's foot, either side of its gate
    (74, 164, 14, 8, 0), (120, 164, 14, 8, 0),
]
RIDGES = [
    ([(150, 150), (164, 156), (176, 164)], 3.0),
]
WOODS = []
BELTS = []
CLEARINGS = [(42, 118, 12, 8), (158, 60, 12, 8), (154, 128, 12, 9), (96, 150, 10, 6)]
#: obsidian glass where lava cooled fast
BLUEBELL_PATCHES = [(44, 52, 16, 10), (150, 108, 10, 6)]
#: ash fields round the cinder rise
CORRUPT_PATCHES = [(154, 128, 16, 12), (100, 150, 10, 6)]
#: the slag works' slag, the Firelord's camp's burned ground
BURNED_PATCHES = [(158, 60, 12, 8), (42, 118, 10, 7)]
#: the loyalists' flagstones before the Blackrock gate
PAVED_PATCHES = [(96, 152, 8, 5)]
LUSH = 0.0

HIDDEN_DOOR = (190, 12)
GAPS = [
    ("ell", 100, 2, 6, 5), ("ell", 198, 150, 6, 6),
    ("ell", 42, 118, 10, 7), ("ell", 158, 60, 10, 7), ("ell", 96, 152, 8, 5), ("ell", 184, 122, 5, 4),
    ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5),
]

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 6, "east": 5, "south": 6, "west": 5}, gaps=GAPS, fords=FORDS,
              thicket=None)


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
    # ---- the Blackrock gate: the mountain's sealed portcullis between its feet, braziers, the old statues
    C("ent_castle_portcullis", 96, 160, 12, solid="core")
    B("di_dwarf_statue", 84, 152, 8, solid="core")
    B("di_dwarf_statue", 108, 152, 8, solid="core")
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
