"""
Hand-built Badlands South (200x170), levels 41-47: the deep half of the doubled land
(claude/badlands_gorge_steppes_brief.md).

Kyle, 8 Dec 2026: the Badlands are 35-47, built zone by zone from the art the game already has. This half is where the
two deserts sit worst on each other: a field of hoodoos where there was flat red ground, the old dragon bones of the
Scar with a dinosaur's bones lying in the rock beside them, the Dark Irons' Angor Fortress, and the keepers' catalogue
ground, where whatever the stone keepers couldn't match to their records stands turned to stone.

    The Kargath Road ...... west (2,60): in from Kargath's east gate                                  41-42
    The Hoodoo Fields ..... west middle (60,100): stone pillars, the basilisks' ground                42-43
    The Scorpid Wash ...... north (80,34): a dry wash, scorpids and buzzards                          42-44
    Angor Fortress ........ the middle (116,82): the Dark Irons' fort, still flying Ragnaros's colours 44-46
    The Catalogue Ground .. south-east (150,132): the keepers' field of statues                       44-46
    The Scar .............. north-east (160,40): the dragon bones, the black dragonflight's cultists,
                            and their hollow under the bones (this map's cave) at (172,16)            45-47
    The Gorge Pass ........ south-west (2,150): west into the Searing Gorge                           46-47

HARD CONTRACTS (world/portal_manager.py)
  (2, 60)     <-> Kargath              its east gate (138,72)
  (2, 150)    <-> Searing Gorge        when the Gorge goes in (fails safe until then)
  (172, 16)   <-> The Bone Hollow      the cave
"""
import numpy as np

from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/badlands/baked_south"
NAME = "Badlands South"
W, H = 200, 170
SN = "assets/tiles/southern_needles/props/"   # hoodoos, arches, layered stacks, saguaro, sage, bones
CL = "assets/tiles/cave_landmarks/"           # the dragon's bones and the dinosaur's
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"                     # the Dark Iron set (di_*)
DP = "assets/tiles/dungeon_props/"

PORTALS = {(2, 60): "Kargath", (2, 150): "Searing Gorge", (172, 16): "The Bone Hollow"}
ARRIVALS = [(5, 60), (5, 150), (172, 19)]
START = (8, 60)

# ------------------------------------------------------------------ the plan
ROADS = {
    # in from Kargath, east through the hoodoos to the fortress and on to the catalogue ground
    "kargath":  ([(1, 60), (20, 62), (40, 68), (60, 78), (80, 84), (100, 86), (116, 90)], 3.2),
    "keepers":  ([(116, 90), (128, 104), (140, 118), (150, 130)], 2.8),
    # north from the hoodoos up the wash and east to the Scar
    "wash":     ([(40, 68), (56, 52), (74, 38), (96, 32), (120, 34), (144, 40), (160, 36), (172, 20)], 2.8),
    # south-west down to the Gorge pass
    "gorge":    ([(60, 78), (50, 100), (36, 122), (20, 140), (1, 150)], 3.0),
}
RIVERS = []
FORDS = []
#: one spring in the hoodoos, and a tank at the fortress the Dark Irons dug
LAKES = {"spring": [(78, 120, 4, 3, 0.4, 0.9)]}
DEEP_SHRINK = {"spring": 2.6}

#: the hoodoos: stone pillars standing out of the flats (drawn as props in dress)
_HOODOOS = [(52, 92), (60, 104), (70, 96), (46, 110), (66, 116), (80, 104), (56, 124), (88, 118), (42, 98),
            (74, 132), (96, 132), (84, 92)]
MESAS = [
    (100, 14, 14, 7, 0), (30, 20, 14, 9, 0), (130, 60, 7, 5, 0),             # the north mesas
    (186, 80, 9, 18, 0), (176, 160, 14, 7, 0), (110, 152, 12, 8, 0),         # the east wall, the south mesas
    (24, 92, 8, 10, 0), (140, 82, 5, 6, 0), (96, 60, 6, 4, 10),             # the west mesa, the fortress rocks
    (60, 150, 8, 6, 0), (160, 96, 6, 5, 0), (70, 40, 6, 4, 0), (110, 122, 6, 5, 0), (176, 112, 6, 8, 0),
]
RIDGES = [   # the Scar: a ravine walled on the west and south, the wash road the only way in from the west
    ([(134, 8), (138, 22), (140, 32)], 4.0),                   # the west lip, north of the road
    ([(142, 48), (144, 60), (150, 68)], 4.0),                  # the west lip, south of the road
    ([(150, 68), (164, 70), (178, 66), (190, 60)], 4.0),       # the south lip
]
WOODS = []
BELTS = []
CLEARINGS = [(116, 86, 12, 8), (160, 40, 12, 9), (150, 132, 14, 10)]
#: slickrock across the hoodoo fields and the Scar's floor
BLUEBELL_PATCHES = [(64, 108, 24, 18), (160, 40, 12, 8), (40, 30, 10, 6)]
#: the keepers' catalogue ground, bleached
CORRUPT_PATCHES = [(150, 132, 18, 14), (128, 108, 8, 6)]
#: the fortress yard's slag and ash
BURNED_PATCHES = [(116, 86, 10, 7)]
#: the fortress's flagstones and the Scar's old dragonflight altar
PAVED_PATCHES = [(116, 82, 8, 5), (164, 30, 5, 4)]
LUSH = 0.0

#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear, with its cover in front
HIDDEN_DOOR = (12, 12)
GAPS = [
    ("ell", 2, 60, 6, 5), ("ell", 2, 150, 6, 6), ("ell", 172, 18, 5, 4),
    ("ell", 116, 86, 12, 8), ("ell", 160, 40, 10, 8), ("ell", 150, 132, 12, 9),
    ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5),
]

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 6, "east": 5, "south": 5, "west": 5}, gaps=GAPS, fords=FORDS,
              thicket=None)


def plaza_field(P, wp):
    """The fortress yard."""
    return P.blob(116, 82, 7, 4, 0.6, wp)


def satyr_field(P, wp):
    """Trodden ground: the cultists' camp on the Scar's floor."""
    return P.blob(160, 44, 8, 5, 0.6, wp)


#: the people out in the zone (Kargath gives most of the quests; tools/build_badlands_people.py)
NPC_POSITIONS = {
    "bs_bone_reader": (34, 64),        # an Earthborn palaeontologist at the Kargath road, over the dinosaur's bones
    "bs_fortress_spy": (98, 100),      # a Kargath scout watching Angor
    "bs_stone_wife": (128, 126),       # a woman waiting by the statue she says is her husband
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(172, 16): ("ent_redrock_crack", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Red Waste", 0, 0, 200, 170, "Badlands South"),
    ("The Kargath Road", 0, 44, 40, 34, None),
    ("The Hoodoo Fields", 36, 84, 64, 56, None),
    ("The Scorpid Wash", 44, 20, 84, 36, None),
    ("Angor Fortress", 96, 68, 40, 34, None),
    ("The Catalogue Ground", 120, 106, 66, 50, None),
    ("The Scar", 140, 4, 56, 64, None),
    ("The Gorge Pass", 0, 120, 44, 50, None),
]

TREES = {
    "big":   [(SN + "sn_rock_spire.png", 9), (SN + "sn_saguaro.png", 7), (SN + "sn_layered_stack.png", 6)],
    "mid":   [(SN + "sn_dead_shrub.png", 4), (SN + "sn_thornbush.png", 3), (SN + "sn_barrel_cactus.png", 3)],
    "small": [(SN + "sn_desert_sage.png", 3), (SN + "sn_grass_tuft.png", 2), (SN + "sn_dead_shrub.png", 3)],
    "woods": [(SN + "sn_rock_spire.png", 8)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Hoodoos standing in the flats like a crowd that stopped walking, dragon bones in the "
                             "Scar, and a field where the stone keepers set down everything they couldn't name.",
                             "Eastern Kingdoms - The Badlands", PORTALS, ARRIVALS, NPC_POSITIONS)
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
    E.scatter_trees(L, TREES, seed=7401, spacing=9.0, grove_keep=0.25)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


NO_TREES = [(116, 86, 14, 10), (160, 40, 12, 9), (150, 132, 14, 10), (8, 60, 8, 6), (6, 150, 8, 6)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Ground clutter: red boulders, split stones, bleached bones, stone piles."""
    import random
    rnd = random.Random(7403)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"boulder": 0, "split": 0, "bones": 0, "pile": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["boulder"] < 16 and r < 0.012:
            n["boulder"] += bool(L.prop("sn_boulder_red", x, y, 3, path_dir=SN, solid=False, nudge=0))
        elif n["split"] < 8 and r < 0.020:
            n["split"] += bool(L.prop("sn_split_stone", x, y, 3, path_dir=SN, solid=False, nudge=0))
        elif n["bones"] < 10 and r < 0.028:
            n["bones"] += bool(L.prop("sn_rib_bones", x, y, 3, path_dir=SN, solid=False, nudge=0))
        elif n["pile"] < 8 and r < 0.034:
            n["pile"] += bool(L.prop("sn_stone_pile", x, y, 2, path_dir=SN, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (20, 30), (60, 20), (126, 20), (190, 30), (186, 120), (136, 156), (90, 150), (40, 140), (70, 60),
    (100, 110), (176, 64), (150, 100), (24, 110),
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
    K = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CL, **kw)       # noqa: E731
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)       # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)      # noqa: E731

    S("sn_layered_stack", HIDDEN_DOOR[0] + 3, HIDDEN_DOOR[1] + 4, 6, solid="core", nudge=0)
    # ---- the Kargath road in: a tusk gate, and the dinosaur's bones lying where the doubled rock split open
    C("ent_gate_tusk_banners", 6, 60, 7, solid=False, road_ok=True)
    K("dino_skeleton", 28, 54, 7, solid="core")
    S("sn_cairn", 22, 70, 3, solid="core")
    # ---- the hoodoo fields: spires on the big hoodoos, an arch, bones
    for i, (x, y) in enumerate(_HOODOOS):           # the hoodoos themselves: spires and stacks, solid
        if i % 3 == 1:
            S("sn_layered_stack", x, y, 6, solid="core")
        else:
            S("sn_rock_spire", x, y, 8 + (i % 2), solid="core")
    S("sn_rock_arch", 92, 110, 7, solid="core")
    # ---- the scorpid wash: a dry crossing, the bones of something that didn't make it
    S("sn_kodo_skull", 88, 40, 3, solid="core")
    S("sn_driftwood_salt", 104, 30, 3, solid="core")
    # ---- Angor Fortress: the Dark Irons' gatehouse, wall, watchtowers, forge and great hall
    B("di_gatehouse", 112, 92, 12, solid="core")
    B("di_wall_section", 100, 84, 7, solid="core")
    B("di_wall_section", 128, 84, 7, solid="core")
    B("di_watchtower", 98, 74, 11, solid="core")
    B("di_watchtower", 132, 74, 11, solid="core")
    B("di_great_hall", 116, 72, 13, solid="core")
    B("di_smithy", 106, 80, 8, solid="core")
    B("di_brazier", 120, 86, 4, solid="core")
    B("di_slag_heap", 126, 78, 4, solid="core")
    # ---- the catalogue ground: cairns marking what's been counted, toppled columns, a rune obelisk
    B("di_rune_obelisk", 150, 126, 8, solid="core")
    S("sn_cairn", 140, 120, 4, solid="core")
    S("sn_cairn", 162, 128, 4, solid="core")
    S("sn_cairn", 146, 142, 4, solid="core")
    S("sn_toppled_column", 158, 138, 3, solid="core")
    S("sn_toppled_column", 136, 132, 3, solid="core")
    # ---- the Scar: the dragon's bones, the cultists' camp
    K("dragon_bones", 160, 34, 12, solid="core")
    S("sn_hide_tent", 150, 48, 5, solid="core")
    S("sn_cook_fire", 156, 50, 3, solid="core")
    S("sn_rib_bones", 170, 44, 4, solid="core")
    # ---- the Gorge pass out: a gate of standing stones, and the first black rock
    C("ent_gate_stone_pillars", 8, 150, 7, solid=False, road_ok=True)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_badlands_south():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
