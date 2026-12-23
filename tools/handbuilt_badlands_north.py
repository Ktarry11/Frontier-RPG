"""
Hand-built Badlands North (200x170), levels 35-41: the Badlands with the American desert Southwest laid over them
(claude/badlands_gorge_steppes_brief.md). Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

ONE GREAT SLAB, SMASHED. When Utah came down on top of the Badlands it came down as a single slab of banded sandstone, and it broke. In the
middle of the map the pieces still fit together, and the cracks between them are the Slot Canyons, two abreast and forty feet deep. The
further out you go the further the pieces have slid, until the last of them are buttes standing by themselves in the flats. Under it all
Uldaman's titan vault woke at the Integration, and its keepers are out on the land cataloguing what came through.

    The Algaz Road ........ west edge (2,80): in from the Dun Algaz pass out of the Wetlands
    The Uldaman Dig ....... north-west (50,34): the old dwarven dig in its quarry, the titan doors (46,18)
    The Trogg Runs ........ west middle (36,60): where the troggs pour out of the dig
    The Slot Canyons ...... the middle (100,96): where the cracks are narrowest
    The Dustbelch Mounds .. north-east (160,40): the ogres' mounds, and their grotto (176,24)
    The First Statues ..... east (150,104): the keepers' first catalogue ground, travellers turned to stone
    The Buttes ............ south-east (160,140): the pieces that slid furthest
    The Kargath Road ...... south edge (46,168): down to Kargath and on to the south

HARD CONTRACTS (world/portal_manager.py): (2,80) Wetlands South, (46,168) Kargath, (46,16) Uldaman, (176,24) Dustbelch Grotto.
The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/badlands/baked_north"
NAME = "Badlands North"
W, H = 200, 170
SN = "assets/tiles/southern_needles/props/"   # hoodoos, arches, layered stacks, saguaro, sage, bones
FE = "assets/tiles/feralas/props/"            # the ogres' huts, gate and skull totems
DW = "assets/tiles/deadwind/props/"           # ogre palisade, cookpot, bone heaps
DP = "assets/tiles/dungeon_props/"            # the dig's tools and crates, trogg tents
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"
PS = "assets/tiles/plaguelands_secrets/props/"

PORTALS = {(2, 80): "Wetlands South", (46, 168): "Kargath", (46, 16): "Uldaman", (176, 24): "Dustbelch Grotto"}
ARRIVALS = [(5, 80), (46, 165), (46, 19), (176, 27)]
START = (8, 80)

ROADS = {
    # in from the pass, east along the old dwarven road, along the top of the slot canyons, then down to the statues
    "algaz":    ([(1, 80), (18, 82), (36, 78), (54, 74), (74, 66), (94, 62), (116, 62), (134, 74), (144, 90), (150, 104)], 3.2),
    # north off it to the dig and the titan doors
    "dig":      ([(36, 78), (40, 60), (44, 42), (46, 30), (46, 19)], 3.0),
    # south off it down to Kargath's gate
    "kargath":  ([(54, 74), (52, 100), (48, 124), (46, 146), (46, 169)], 3.2),
    # east from the road up to the ogre mounds
    "mounds":   ([(116, 62), (130, 54), (148, 48), (162, 40), (176, 28)], 2.6),
    # out to the buttes, a track that gives up
    "buttes":   ([(150, 104), (156, 122), (162, 138), (166, 146)], 2.2),
}
S = Shapes(W, H, seed=35)
MID = (100, 98)
_SEEDS = S.scatter(-20, -20, 222, 192, 21, seed=4, jitter=0.33)


def _gap(x, y):
    """How far the pieces have slid: two abreast in the middle, a day's ride at the edges."""
    d = np.hypot((x - MID[0]) / 1.15, y - MID[1])
    return 5.4 + 13.5 * np.clip((d - 30) / 62, 0, 1) ** 1.25


SLAB = S.outside(S.cracked(_SEEDS, _gap, wander=1.8, seed=2))
#: what's been kept clear: the dig's quarry, the ogres' ground, the statues, the troggs, and the places in the canyons with room to stand
OPEN = S.many([S.ell(46, 33, 17, 15, 0, 1.6, seed=5), S.ell(160, 40, 19, 13, 0, 1.6, seed=6), S.ell(150, 105, 15, 11, 0, 1.6, seed=7),
               S.ell(33, 60, 11, 9, 0, 1.4, seed=8), S.ell(98, 97, 7, 5.5, 0, 1, seed=9), S.ell(122, 97, 8, 6, 0, 1, seed=10), S.ell(101, 91, 5, 4),
               S.ell(161, 129, 5, 4), S.ell(165, 145, 6, 5), S.ell(8, 80, 11, 9), S.ell(46, 163, 9, 9), S.ell(112, 130, 7, 5)])
RIM = S.outside(S.poly([(-20, 70), (6, 66), (9, 44), (6, 24), (16, 10), (34, 8), (60, 6), (84, 10), (108, 5), (130, 9), (152, 5), (184, 8), (194, 24),
                        (189, 48), (195, 74), (190, 100), (196, 124), (197, 160), (178, 165), (150, 160), (120, 165), (92, 161), (66, 164), (60, 190),
                        (34, 190), (32, 162), (12, 160), (5, 136), (10, 110), (-20, 92)], rough=2.4, seed=12))
RIVERS, FORDS, WOODS, BELTS = [], [], [], []
LAKES = {"spring": [(28, 44, 5, 3, 0.3, 0.6), (112, 130, 4, 3, 0, 1.4)]}
DEEP_SHRINK = {"spring": 2.6}
CLEARINGS = [(46, 34, 10, 7), (160, 42, 10, 7), (150, 104, 8, 6)]
BLUEBELL_PATCHES = []
#: the keepers' catalogue ground: the red bleached pale where they've walked, stone dust over everything
CORRUPT_PATCHES = [(150, 104, 14, 10)]
BURNED_PATCHES = [(160, 40, 9, 6)]                      # the ogres' fire pits
PAVED_PATCHES = [(46, 24, 8, 5), (40, 40, 6, 4)]        # the dig's terraces and the old flagstones at the titan doors
LUSH = 0.0
#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear, with its cover in front
HIDDEN_DOOR = (190, 152)
GAPS = [("ell", 2, 80, 6, 5), ("ell", 46, 168, 6, 6), ("ell", 46, 18, 6, 5), ("ell", 176, 26, 5, 4), ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5)]
ROCK = (SLAB - OPEN) + RIM
SPEC = ZoneSpec(NAME, W, H, ROADS, lakes=LAKES, deep_shrink=DEEP_SHRINK, clearings=CLEARINGS, gaps=GAPS, rock=ROCK, road_corridor=1.6)
QUARRY = S.ell(46, 32, 19, 16, 0, 1.0, seed=13)
dress_module(globals(), SPEC, sunk=[(QUARRY, 1.2), (S.ell(46, 31, 13, 11, 0, 0.8, seed=14), 1.2)], rock_h=3.4,
             ground=[("sand", "southern_needles/materials/sn_red_sand.png", S.ell(100, 98, 52, 42, 0, 4, seed=15), 0.9, 10.0),
                     ("sage", "southern_needles/materials/sn_desert_scrub.png", S.poly([(-20, 110), (40, 96), (46, 130), (90, 146), (150, 150), (200, 118), (220, 200), (-20, 200)], 4, seed=16), 0.85, 9.0),
                     ("dug", "southern_needles/materials/sn_dry_mud.png", QUARRY, 1.0, 2.0)],
             floor=[("top", ("southern_needles/materials/sn_sandstone_pale.png", 0.96), ROCK.grow(-2.6) - RIM.grow(2)),
                    ("band", "southern_needles/materials/sn_layered_stone.png", RIM.grow(-3.0))])


def plaza_field(P, wp):
    """The dig's terraces at the titan doors."""
    return P.blob(46, 24, 7, 4, 0.6, wp)


def satyr_field(P, wp):
    """Trodden ground: the ogres' mounds and the troggs' runs."""
    return np.maximum(P.blob(160, 40, 9, 6, 0.6, wp), P.blob(36, 60, 7, 5, 0.6, wp))


#: the people out in the zone (Kargath gives most of the quests; tools/build_badlands_people.py)

NPC_POSITIONS = {
    "bn_dig_foreman": (56, 40),        # a dwarf of the old excavation, who stayed when the doors opened
    "bn_geologist": (126, 100),        # an Earthborn geologist from Moab, reading the doubled rock
    "bn_algaz_scout": (14, 76),        # a Kargath scout at the pass
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(46, 16): ("ent_dwarven_vault", 9, 7), (176, 24): ("ent_ogre_mound", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Red Flats", 0, 0, 200, 170, "Badlands North"),
    ("The Algaz Road", 0, 64, 40, 32, None),
    ("The Uldaman Dig", 24, 10, 46, 40, None),
    ("The Trogg Runs", 18, 46, 36, 28, None),
    ("The Slot Canyons", 76, 76, 50, 40, None),
    ("The Dustbelch Mounds", 140, 14, 56, 44, None),
    ("The First Statues", 132, 92, 40, 30, None),
    ("The Buttes", 140, 122, 60, 48, None),
    ("The Kargath Road", 30, 120, 36, 50, None),
]

TREES = {   # the desert's "trees": saguaro, juniper-like dead shrubs, sage
    "big":   [(SN + "sn_saguaro.png", 7), (SN + "sn_rock_spire.png", 9), (SN + "sn_saguaro.png", 6)],
    "mid":   [(SN + "sn_barrel_cactus.png", 3), (SN + "sn_dead_shrub.png", 4), (SN + "sn_thornbush.png", 3)],
    "small": [(SN + "sn_desert_sage.png", 3), (SN + "sn_grass_tuft.png", 2), (SN + "sn_dead_shrub.png", 3)],
    "woods": [(SN + "sn_saguaro.png", 7)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Red ground under a hard sky, and banded rock the colour of a sunset standing up out "
                             "of it. Two deserts came down here on top of each other, and something old under the "
                             "dig woke up to count them.",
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
    E.scatter_trees(L, TREES, seed=7301, spacing=9.0, grove_keep=0.25)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


NO_TREES = [(46, 26, 12, 10), (160, 40, 12, 8), (150, 104, 10, 8), (8, 80, 8, 6), (46, 162, 6, 6),
            (100, 98, 34, 28)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Ground clutter: red boulders, split stones, bleached bones, cairns. Less is more."""
    import random
    rnd = random.Random(7303)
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
        elif n["bones"] < 8 and r < 0.028:
            n["bones"] += bool(L.prop("sn_rib_bones", x, y, 3, path_dir=SN, solid=False, nudge=0))
        elif n["pile"] < 8 and r < 0.034:
            n["pile"] += bool(L.prop("sn_stone_pile", x, y, 2, path_dir=SN, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (20, 30), (70, 40), (128, 16), (188, 40), (180, 96), (134, 140), (100, 156), (70, 132), (16, 150),
    (100, 58), (186, 150), (14, 104), (90, 116),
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
    F = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=FE, **kw)       # noqa: E731
    D = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DW, **kw)       # noqa: E731
    G = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DP, **kw)       # noqa: E731
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)       # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)      # noqa: E731

    S("sn_rock_spire", HIDDEN_DOOR[0] - 3, HIDDEN_DOOR[1] + 4, 8, solid="core", nudge=0)
    # ---- the Algaz road in: a dwarven gate in the pass, a cairn
    C("ent_gate_stone_pillars", 6, 80, 7, solid=False, road_ok=True)
    S("sn_cairn", 22, 76, 3, solid="core")
    # ---- the Uldaman dig: scaffolds and hoists on the quarry terraces, crates and tools, the titan doors
    S("sn_scaffold", 34, 28, 7, solid="core")
    S("sn_pulley_hoist", 58, 30, 7, solid="core")
    B("di_crane_hook", 36, 42, 7, solid="core")
    B("di_ore_cart", 54, 44, 3, solid="core")
    G("rf_tool_rack", 40, 34, 3, solid="core")
    G("rf_supply_crates", 52, 36, 3, solid="core")
    S("sn_plank_stack", 32, 36, 3, solid="core")
    S("sn_toppled_column", 58, 22, 3, solid="core")
    B("di_dwarf_statue", 38, 22, 7, solid="core")
    B("di_dwarf_statue", 54, 22, 7, solid="core")
    # ---- the trogg runs: their tents and totems where they've spilled out of the dig
    G("rf_trogg_tent", 30, 60, 4, solid="core")
    G("rf_trogg_totem", 40, 64, 4, solid="core")
    G("rf_trogg_nest", 26, 54, 3, solid="core")
    # ---- the slot canyons: arches and layered stacks at the canyon mouths
    S("sn_rock_arch", 72, 92, 7, solid="core")
    S("sn_layered_stack", 128, 86, 6, solid="core")
    S("sn_rock_arch", 128, 114, 6, solid="core")
    # ---- the Dustbelch mounds: the ogres' huts, palisade, skull totems, a cookpot
    F("fe_ogre_hut", 152, 34, 7, solid="core")
    F("fe_ogre_hut", 170, 46, 7, solid="core")
    F("fe_ogre_tent", 150, 48, 5, solid="core")
    F("fe_ogre_skull_totem", 162, 30, 5, solid="core")
    D("dw_ogre_palisade", 140, 40, 5, solid="core")
    D("dw_ogre_cookpot", 160, 44, 3, solid="core")
    D("dw_ogre_banner", 172, 34, 5, solid="core")
    # ---- the first statues: the keepers' catalogue ground, travellers caught mid-step (the petrified are creatures;
    #      these are the stones the keepers set up to mark what they've counted)
    S("sn_cairn", 144, 100, 4, solid="core")
    S("sn_cairn", 158, 108, 4, solid="core")
    B("kh_chained_stone", 150, 98, 5, solid="core")
    S("sn_toppled_column", 140, 110, 3, solid="core")
    # ---- the buttes: hoodoos and spires on the flats under them
    S("sn_rock_spire", 146, 132, 9, solid="core")
    S("sn_rock_spire", 176, 146, 8, solid="core")
    S("sn_kodo_skull", 168, 150, 3, solid="core")
    # ---- the Kargath road out
    C("ent_gate_tusk_banners", 46, 164, 7, solid=False, road_ok=True)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_badlands_north():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
