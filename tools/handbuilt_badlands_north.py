"""
Hand-built Badlands North (200x170), levels 35-41: the Badlands with the American desert Southwest laid over them
(claude/badlands_gorge_steppes_brief.md).

Kyle, 8 Dec 2026: the Badlands are 35-47, built zone by zone after the Wetlands, "bit of both" classic and reimagined,
from the art the game already has ("We have 1000s of art props"). The twist is THE DOUBLED LAND: two deserts came down
on top of each other. Utah and Arizona slickrock, banded buttes and slot canyons sit in among the Badlands' red ground,
and under it all Uldaman's titan vault woke at the Integration. Its stone keepers are out on the land cataloguing what
came through, and whatever doesn't fit their records they turn to stone.

    The Algaz Road ........ west edge (2,80): in from the Dun Algaz pass out of the Wetlands
    The Uldaman Dig ....... north-west (50,34): the old dwarven dig, the titan doors (Uldaman, the dungeon) at (46,18)
    The Trogg Runs ........ west middle (36,60): where the troggs pour out of the dig
    The Slot Canyons ...... the middle (100,80): the graft, narrow red canyons through banded rock
    The Dustbelch Mounds .. north-east (160,40): the ogres' mounds, and their grotto (this map's cave) at (176,24)
    The First Statues ..... east (150,104): the keepers' first catalogue ground, travellers turned to stone
    The Buttes ............ south-east (160,140): banded buttes, Monument Valley's, standing over the flats
    The Kargath Road ...... south edge (46,168): down to Kargath, the Badlands' town, and on to the south

HARD CONTRACTS (world/portal_manager.py)
  (2, 80)     <-> Wetlands South       the Dun Algaz pass (196,150)
  (46, 168)   <-> Kargath              its north gate
  (46, 16)    <-> Uldaman              the dungeon's door, when Uldaman goes in
  (176, 24)   <-> Dustbelch Grotto     the cave
"""
import numpy as np

from tools import ashenvale_engine as E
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

# ------------------------------------------------------------------ the plan
ROADS = {
    # in from the pass, east along the old dwarven road, north of the slot canyons, then down to the statues
    "algaz":    ([(1, 80), (18, 82), (36, 78), (54, 74), (74, 70), (94, 66), (114, 66), (132, 76), (144, 90),
                  (150, 104)], 3.2),
    # north off it to the dig and the titan doors
    "dig":      ([(36, 78), (40, 60), (44, 42), (46, 30), (46, 19)], 3.0),
    # south off it down to Kargath's gate
    "kargath":  ([(54, 74), (52, 100), (48, 124), (46, 146), (46, 169)], 3.2),
    # east from the road up to the ogre mounds
    "mounds":   ([(114, 66), (130, 56), (148, 48), (162, 40), (176, 28)], 2.6),
    # out to the buttes, a track that ends at a lone hoodoo
    "buttes":   ([(150, 104), (156, 122), (162, 138), (168, 150)], 2.2),
}

RIVERS = []   # no running water in the Badlands
FORDS = []

#: water's scarce: a spring under the dig and the cattle tank the keepers keep clean (cx, cy, rx, ry, rot, phase)
LAKES = {"spring": [(28, 40, 5, 3, 0.3, 0.6), (112, 130, 4, 3, 0, 1.4)]}
DEEP_SHRINK = {"spring": 2.6}

# ---- rock: the buttes and mesas (the graft), the slot canyons' walls, the dig's quarry faces
MESAS = [
    (160, 140, 12, 8, 0), (186, 124, 8, 14, 0), (132, 150, 7, 6, 0),       # the buttes
    (120, 24, 10, 7, 0), (84, 22, 12, 8, 0), (190, 70, 8, 16, 0),          # the north mesas, the east wall
    (20, 120, 10, 14, 0), (90, 146, 12, 8, 0), (70, 122, 6, 5, 0),         # the west mesa, the south rocks
    (24, 18, 10, 6, 0),                                                  # the dig's quarry face
    (100, 42, 9, 6, 20), (138, 70, 6, 5, 0), (76, 48, 5, 4, 0),          # the middle mesas
    (126, 130, 5, 6, 0), (22, 150, 6, 5, 0),
]
#: THE SLOT CANYONS: banded rock with narrow, winding canyons cut through it, wide enough to walk two abreast
SLOT_ROCK = [(100, 100, 24, 19, 0)]
RIDGES = [
    ([(64, 34), (70, 48), (68, 62)], 3.0),          # the dig's east rim
]

WOODS = []          # no forest in the Badlands: the mesas and the canyons are the walls
BELTS = []

CLEARINGS = [(46, 34, 10, 7), (160, 42, 10, 7), (150, 104, 8, 6)]
#: slickrock: pale banded sandstone showing through the red
BLUEBELL_PATCHES = [(100, 100, 22, 18), (160, 128, 16, 8), (80, 30, 12, 6), (124, 40, 10, 6)]
#: the keepers' catalogue ground: the red bleached pale where they've walked, stone dust over everything
CORRUPT_PATCHES = [(150, 104, 14, 10), (140, 118, 8, 6)]
#: the ogres' fire pits and burned ground
BURNED_PATCHES = [(160, 40, 9, 6)]
#: the dig's terraces and the old dwarven flagstones at the titan doors
PAVED_PATCHES = [(46, 24, 8, 5), (40, 40, 6, 4)]
LUSH = 0.0

#: a hidden way in (tools/handbuilt_skull_zones.EXTRA_DOORS): kept clear, with its cover in front
HIDDEN_DOOR = (190, 152)
GAPS = [
    ("ell", 2, 80, 6, 5), ("ell", 46, 168, 6, 6), ("ell", 46, 18, 6, 5), ("ell", 176, 26, 5, 4),
    ("ell", 46, 34, 12, 9), ("ell", 160, 42, 12, 8), ("ell", 150, 104, 10, 8),
    ("ell", HIDDEN_DOOR[0], HIDDEN_DOOR[1], 5, 5),
    # the canyon mouths, so each canyon opens onto the flats
    ("ell", 76, 92, 4, 3), ("ell", 124, 92, 4, 3), ("ell", 76, 110, 4, 3), ("ell", 124, 110, 4, 3),
    ("ell", 96, 81, 3, 4), ("ell", 96, 119, 3, 4),
]


def _slot_rock(gx, gy):
    """The slot canyons: a block of banded rock with three winding canyons cut through it, each about four wide."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    block = np.full(np.shape(gx), -99.0)
    for (cx, cy, rx, ry, _r) in SLOT_ROCK:
        d = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
        block = np.maximum(block, (1 - d) * min(rx, ry) + 0.8 * np.sin(gx * 0.31) * np.cos(gy * 0.27))
    # the canyons: sinuous lines through the block, cut back out of it
    cut = np.full(np.shape(gx), -99.0)
    for (y0, amp, ph) in ((92, 4.0, 0.0), (110, 4.0, 2.4)):
        line = y0 + amp * np.sin(gx * 0.16 + ph)
        cut = np.maximum(cut, 1.7 - np.abs(gy - line))
    for (x0, amp, ph) in ((96, 3.0, 0.8),):
        line = x0 + amp * np.sin(gy * 0.18 + ph)
        cut = np.maximum(cut, 1.6 - np.abs(gx - line))
    return np.minimum(block, -cut)


class _Spec(E.Spec):
    def cliff_raw(self, gx, gy):
        return np.maximum(super().cliff_raw(gx, gy), _slot_rock(gx, gy))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK,
             mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={"north": 6, "east": 5, "south": 5, "west": 5}, gaps=GAPS, fords=FORDS,
             thicket=None)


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
            (100, 100, 26, 21)]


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
