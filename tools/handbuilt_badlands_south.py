"""
Hand-built Badlands South (200x170), levels 41-47: the deep half of the doubled land (claude/badlands_gorge_steppes_brief.md).
Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

A DRAGON FELL HERE. It came in low from the west, on fire, and it dug a furrow a hundred and fifty paces long before it stopped. The sand in
the bottom of the furrow melted to black glass, the sides are banked up higher than a cart, and the dragon is still lying at the far end of
it with its cultists round it. Everything else in the zone has grown up beside that line.

    The Kargath Road ...... west (2,60): in from Kargath's east gate                                  41-42
    The Hoodoo Fields ..... west middle (60,100): stone pillars, packed like a crowd that stopped walking 42-43
    The Scorpid Wash ...... north (80,38): the furrow itself; you can walk along the glass             42-44
    Angor Fortress ........ the middle (116,82): the Dark Irons' fort behind a ditch of slag             44-46
    The Catalogue Ground .. south-east (150,132): the keepers' field of statues, in dead straight rows   44-46
    The Scar .............. north-east (160,40): the bowl at the end, the bones, the cultists,
                            and their hollow under the bones at (172,16)                              45-47
    The Gorge Pass ........ south-west (2,150): west into the Searing Gorge                           46-47

HARD CONTRACTS (world/portal_manager.py): (2,60) Kargath, (2,150) the Gorge Rim, (172,16) the Bone Hollow.
The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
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

ROADS = {
    # in from Kargath, east through the hoodoos to the fortress and on to the catalogue ground
    "kargath":  ([(1, 60), (20, 63), (40, 70), (60, 78), (80, 84), (100, 92), (114, 98)], 3.2),
    "keepers":  ([(114, 98), (124, 110), (136, 122), (150, 130)], 2.8),
    # up into the furrow, along the glass, and out at the dragon
    "wash":     ([(24, 64), (32, 56), (46, 50), (70, 43), (96, 38), (122, 38), (146, 40), (158, 44)], 2.4),
    "hollow":   ([(158, 44), (170, 34), (172, 20)], 2.4),
    # south-west down to the Gorge pass
    "gorge":    ([(60, 78), (46, 100), (34, 122), (20, 140), (1, 150)], 3.0),
}
S = Shapes(W, H, seed=41)
FURROW = S.stroke([(26, 60), (46, 50), (70, 43), (96, 38), (122, 38), (146, 40), (160, 40)], (3, 8, 11, 13, 15, 19, 26), rough=0.8, seed=1)
BOWL = S.ell(163, 38, 24, 21, -10, rough=1.4, seed=2)
DUG = FURROW + BOWL
#: the banks it threw up, broken where the wind's had them down
BANKS = (S.stroke([(30, 58), (46, 50), (70, 43), (96, 38), (122, 38), (146, 40), (160, 40)], (6, 15, 18, 20, 23, 27, 34), rough=1.4, seed=3)
         + S.ell(164, 38, 30, 27, -10, rough=1.8, seed=4)) - DUG.grow(0.8) - S.many([
             S.stroke([(56, 30), (60, 62)], 6), S.stroke([(86, 22), (90, 58)], 7), S.stroke([(116, 20), (112, 60)], 6), S.stroke([(134, 58), (140, 48)], 7),
             S.stroke([(150, 60), (154, 80)], 7), S.stroke([(180, 50), (196, 62)], 7), S.stroke([(20, 62), (40, 54)], 9)])
#: what it scattered in front of it
RAYS = S.many([S.stroke([(166, 38), (x, y)], (7, 0.6), smooth=False) for (x, y) in
               ((204, 20), (206, 42), (204, 66), (190, 84), (172, 92), (152, 84), (196, 4), (150, 4))])
RIM = S.outside(S.poly([(-20, 50), (6, 48), (10, 30), (4, 18), (4, 4), (22, 4), (36, 14), (58, 10), (80, 14), (104, 8), (130, 10), (150, 5), (180, 5), (194, 14),
                        (196, 40), (194, 70), (188, 92), (194, 112), (188, 140), (176, 154), (150, 160), (124, 156), (104, 162), (80, 154), (60, 160),
                        (36, 158), (20, 160), (-20, 164), (-20, 138), (12, 136), (18, 118), (10, 98), (14, 78), (-20, 72)], rough=2.4, seed=5))
DITCH = S.ring(116, 80, 21, 4.4, 0.8, seed=6, squash=0.86)
DITCH_WAY = S.many([S.stroke([(106, 86), (112, 104)], 8), S.stroke([(116, 84), (113, 104)], 8), S.stroke([(116, 56), (116, 68)], 6)])
OUTCROPS = S.many([S.ell(30, 88, 8, 7, 20, 1.6, seed=7), S.ell(92, 128, 8, 5, 10, 1.4, seed=8), S.ell(176, 104, 6, 9, 0, 1.4, seed=9), S.ell(70, 142, 8, 5, 0, 1.4, seed=10),
                   S.ell(20, 30, 9, 6, 0, 1.4, seed=11), S.ell(112, 142, 8, 6, 0, 1.5, seed=12), S.ell(72, 22, 8, 4, 0, 1.2, seed=13)])
RIVERS, FORDS, WOODS, BELTS = [], [], [], []
LAKES = {"spring": [(78, 120, 4, 3, 0.4, 0.9)]}
DEEP_SHRINK = {"spring": 2.6}

#: the hoodoos: a crowd of them, thick in the middle, all come to a stop round the same empty place (drawn as props in dress)
_HOODOOS = [(x, y) for (x, y) in ((int(a), int(b)) for (a, b) in S.scatter(38, 88, 102, 142, 7.2, seed=14, jitter=0.30))
            if ((x - 68) / 32) ** 2 + ((y - 112) / 26) ** 2 < 1 and ((x - 60) / 8) ** 2 + ((y - 108) / 6.5) ** 2 > 1
            and ((x - 78) / 8) ** 2 + ((y - 120) / 6) ** 2 > 1 and not (x < 52 and 100 < y < 126)]
CLEARINGS = [(116, 86, 12, 8), (160, 40, 12, 9), (150, 132, 14, 10)]
BLUEBELL_PATCHES = [(64, 108, 24, 18)]
CORRUPT_PATCHES, BURNED_PATCHES = [], [(116, 80, 14, 11)]
PAVED_PATCHES = [(116, 82, 8, 5)]
LUSH = 0.0
#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear, with its cover in front
HIDDEN_DOOR = (12, 12)
GAPS = [("ell", 2, 60, 6, 5), ("ell", 2, 150, 6, 6), ("ell", 172, 18, 5, 4), ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5)]
ROCK = RIM + BANKS + OUTCROPS
SPEC = ZoneSpec(NAME, W, H, ROADS, lakes=LAKES, deep_shrink=DEEP_SHRINK, clearings=CLEARINGS, gaps=GAPS, rock=ROCK - DITCH.grow(3), chasm=DITCH,
                bridges=DITCH_WAY, road_corridor=1.4)
#: the catalogue ground: a square, ruled off in lines, because the keepers like things square
CATALOGUE = S.rect(128, 112, 176, 150)
LINES = S.many([S.stroke([(x, 112), (x, 150)], 0.6, smooth=False) for x in range(128, 177, 8)] + [S.stroke([(128, y), (176, y)], 0.6, smooth=False) for y in range(112, 151, 8)])
dress_module(globals(), SPEC, sunk=[(FURROW, 1.4), (BOWL, 1.6)], chasm_d=3.0, dark=0.7, deep_col=(24, 10, 6), rock_h=2.6, decals=[("badlands/decals/bl_dragon_skeleton.png", 134, 21, 46, 28)],
             ground=[("ray", "southern_needles/materials/sn_firepit_ash.png", RAYS, 0.95, 1.4),
                     ("scorch", "southern_needles/materials/sn_firepit_ash.png", DUG.grow(4), 1.0, 5.0),
                     ("glass", ("stonetalon/materials/st_obsidian.png", 1.25), DUG.grow(-1.2), 1.6, 2.0),
                     ("counted", ("southern_needles/materials/sn_salt_crust.png", 0.86, 0.9), CATALOGUE, 1.1, 2.2),
                     ("line", ("southern_needles/materials/sn_dust_drift.png", 0.62), LINES & CATALOGUE.grow(0.6), 1.5, 0.3)],
             floor=[("slag", "searing_gorge/materials/sg_molten.png", DITCH.grow(-0.9) - DITCH_WAY.grow(0.5)),
                    ("band", "southern_needles/materials/sn_layered_stone.png", RIM.grow(-3.0)),
                    ("bank", "southern_needles/materials/sn_scree.png", BANKS.grow(-1.0) - RIM)],
             glows=[(DITCH.grow(-0.9) - DITCH_WAY.grow(0.5), (255, 120, 40), 5.0, 0.42), (S.ell(161, 38, 8, 6), (255, 110, 40), 14.0, 0.14)])


def plaza_field(P, wp):
    """The fortress yard."""
    return P.blob(116, 82, 7, 4, 0.6, wp)


def satyr_field(P, wp):
    """Trodden ground: the cultists' camp on the Scar's floor."""
    return P.blob(160, 48, 7, 4, 0.6, wp)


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
        if i % 4 == 1:
            S("sn_layered_stack", x, y, 6, solid="core")
        else:
            S("sn_rock_spire", x, y, 7 + (i * 7 % 4), solid="core")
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
    for i, (x, y) in enumerate((x, y) for y in range(116, 150, 8) for x in range(132, 176, 8)):      # one to a square, every square
        if abs(x - 150) > 6 or not 122 < y < 140:
            S(("sn_cairn", "sn_split_stone", "sn_toppled_column", "sn_cairn", "sn_layered_stack")[i % 5], x, y, (4, 4, 3, 3, 4)[i % 5], solid="core", nudge=1)
    # ---- the Scar: the dragon's bones, the cultists' camp
    S("sn_hide_tent", 150, 50, 5, solid="core")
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
