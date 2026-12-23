"""
Hand-built Western Mulgore (200x170), level 60: Mulgore Act 6, the West (docs/mulgore_act6_plan.md).

Classic western Mulgore's shape under the eclipse. You come in from the Bloodhoof Approach's west road on the east edge
and the plain opens out west to the mountains.

THE HERD'S RING (23 Dec 2026). The kodo died and didn't stop walking. They go round the middle of the Golden Plains, the
same way, all day and all night, and they've worn a road eighteen inches deep in the first week and as deep as a man by
now: a great trampled ring of red mud with banks on it. Nothing's trodden on the inside. That's the last gold grass in
Mulgore, an island of it, and it's the colour the whole plain used to be.

    The East Road ........... the east edge (196,92): in from the Bloodhoof Approach.
    The Golden Plains ....... the open middle, red now, where the dead kodo herds walk.
    Wildmane Water Well ..... the south-west (44,132): the tauren camp that lived down the well. Sinaya's.
    The Venture Co. Mine .... the west, in the mountains (door 14,78): the goblins' yard outside, the mine's insides
                              (tools/handbuilt_mulgore_venture_mine.py) behind the barricade.
    Bael'dun Digsite ........ the north-west (56,46): the dwarves' dig. THE PIT IS LAND (Kyle, 6 Dec 2026: "for pits we
                              dont want to try to use props for them, they look weird, we wanted to indent the land"):
                              a sunken floor inside a wall you can't climb, one ramp down to the south-east, carved by
                              elevation() the way Narache's pits are. The props only dress its rim.
    Windfury Ridge .......... the north-east: rock spires and the harpies' aeries.
    The Ravaged Caravan ..... the south-east, by the road.
    Kodo Rock ............... the far south-east corner.
    The north edge is shut: the way to the bluffs is Act 7's, from Bloodhoof's north bridge.

REUSE FIRST. The ground is Mulgore's (Narache's sheet); the open scatter is the Quillboar Ground's props; Kyle's WM1
and WM2 (assets/tiles/mulgore/props/wm_*) are placed by hand at the places that are their own.

HARD CONTRACTS (world/portal_manager.py)
  portals  the Bloodhoof Approach's west road (2,86) <-> (196,92); the Venture Co. Mine (14,78) <-> its door
"""
import math
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from world.chunk_paths import exists as _chunk_exists  # noqa: E402

BAKED_DIR = "assets/tiles/mulgore/baked_west"
NAME = "Western Mulgore"
W, H = 200, 170
BLD = "assets/buildings/"
MU = "assets/tiles/mulgore/props/"

EAST_DOOR = (196, 92)
PORTALS = {EAST_DOOR: "The Bloodhoof Approach"}
ARRIVALS = [(192, 92)]
START = (190, 92)

MINE_NAME = "The Venture Co. Mine"
MINE_DOOR = (14, 78)
MINE_YARD = (30, 78)
PLAINS = (110, 92)
WILDMANE = (44, 132)
BAELDUN = (56, 46)
RIDGE = (146, 30)
CARAVAN = (132, 128)
KODO_ROCK = (170, 146)

#: THE PIT (x, y, floor radius, lip radius, ramp bearing in degrees, 0 = east, 90 = south): Narache's shape, one pit,
#: the ramp down to the south-east where the dig road comes in
PITS = [(BAELDUN[0], BAELDUN[1], 7.5, 12.5, 45.0)]
RAMP_HALF = 2.6
PIT_DEPTH = 5.0
RAMP_FOOT = (BAELDUN[0] + int(14 * math.cos(math.radians(45))) + 1, BAELDUN[1] + int(14 * math.sin(math.radians(45))) + 1)

ROADS = {
    "east":    ([EAST_DOOR, (180, 92), (160, 90), (140, 91), (124, 92), PLAINS], 3.0),
    "well":    ([PLAINS, (96, 102), (80, 114), (62, 124), (WILDMANE[0] + 6, WILDMANE[1] - 3)], 2.4),
    "mine":    ([PLAINS, (92, 88), (72, 84), (52, 80), MINE_YARD, (MINE_DOOR[0] + 3, MINE_DOOR[1])], 2.4),
    "dig":     ([(84, 86), (78, 72), (72, 62), RAMP_FOOT], 2.2),
    "ridge":   ([(150, 90), (152, 72), (150, 54), (RIDGE[0], RIDGE[1] + 10)], 2.2),
    "caravan": ([(152, 90), (146, 106), (CARAVAN[0] + 4, CARAVAN[1] - 6)], 2.0),
}
RIVERS = []
FORDS = []
LAKES = {}
DEEP_SHRINK = {}

S = Shapes(W, H, 61)
#: the ring the dead herd has worn, and the island of gold grass nothing has trodden
HERD = S.poly([(60, 92), (68, 70), (92, 57), (120, 54), (146, 62), (161, 82), (158, 106), (142, 120), (114, 127), (86, 124), (68, 112)], 1.0, smooth=True, seed=1)
ISLAND = HERD.grow(-13.5)
TRACK = HERD - ISLAND
#: the banks: as high as a man where the turn is tight, and nothing at all where the herd spills out wide
BANKS = ((HERD.grow(3.4) - HERD.grow(0.8)) & S.many([S.poly([(80, 40), (126, 40), (122, 70), (92, 70)], 2, seed=2), S.poly([(150, 50), (176, 62), (172, 84), (150, 80)], 2, seed=3),
         S.poly([(150, 104), (176, 100), (160, 126), (146, 124)], 2, seed=4), S.poly([(78, 116), (112, 118), (112, 140), (76, 136)], 2, seed=5), S.poly([(50, 88), (66, 92), (70, 110), (52, 112)], 2, seed=6)])) + \
        ((ISLAND.grow(0.2) - ISLAND.grow(-2.4)) & S.many([S.poly([(76, 80), (90, 66), (96, 84), (84, 94)], 1.5, seed=7), S.poly([(112, 104), (146, 98), (140, 116), (112, 118)], 1.5, seed=8)]))
#: Windfury Ridge: the wind's cut it into fins, and the harpies nest between them
FINS = S.boats(104, 6, 188, 50, 13, 62, seed=9, size=(11, 21), thick=0.24, clear=lambda x, y, ln: np.hypot(x - 146, y - 36) < 8 + ln * 0.2 or abs(x - 150) < 5 and y > 34)
HILLS = S.many([S.poly([(-20, -20), (112, -20), (106, 6), (92, 12), (80, 6), (66, 14), (48, 11), (36, 22), (24, 20), (30, 36), (20, 50), (24, 62), (12, 72), (-20, 72)], 2.4, seed=10),
                S.poly([(-20, 84), (12, 85), (22, 92), (17, 104), (27, 112), (22, 126), (12, 134), (20, 150), (40, 153), (52, 162), (74, 158), (86, 164), (84, 200), (-20, 200)], 2.4, seed=11),
                S.poly([(84, 200), (86, 166), (104, 160), (124, 163), (140, 156), (152, 162), (180, 160), (186, 148), (182, 128), (190, 116), (188, 101), (220, 100), (220, 200)], 2.2, seed=12),
                S.poly([(220, 84), (189, 83), (184, 70), (191, 56), (182, 44), (190, 28), (176, 12), (150, 5), (128, 8), (110, -20), (220, -20)], 2.2, seed=13),
                S.poly([(10, 72), (-20, 72), (-20, 86), (10, 86)], 0.6, seed=14),
                S.ell(40, 104, 6, 4, 30, 1.4, seed=15), S.ell(100, 146, 8, 4, -12, 1.4, seed=16), S.ell(76, 34, 5, 7, 20, 1.2, seed=17)])
RIDGES = []
WOODS = []
BELTS = []

CLEARINGS = [(PLAINS[0], PLAINS[1], 14, 10), (WILDMANE[0], WILDMANE[1], 14, 10), (MINE_YARD[0], MINE_YARD[1], 12, 9),
             (BAELDUN[0], BAELDUN[1], 18, 18), (RIDGE[0], RIDGE[1] + 6, 12, 8), (CARAVAN[0], CARAVAN[1], 9, 6),
             (KODO_ROCK[0], KODO_ROCK[1], 9, 7), (EAST_DOOR[0] - 4, EAST_DOOR[1], 8, 6)]
GAPS = [("ell", EAST_DOOR[0], EAST_DOOR[1], 8, 6), ("ell", MINE_DOOR[0] + 2, MINE_DOOR[1], 6, 4)]

#: the ground (MULGORE_NARACHE_SHEET in tools/bake_ashenvale.py): the pit's ash spreads past its lip, the caravan and
#: the ridge are scorched, the mine yard and the well camp are trodden earth
CORRUPT_PATCHES = [(BAELDUN[0], BAELDUN[1], 18, 17), (RIDGE[0], RIDGE[1], 18, 12)]
BURNED_PATCHES = [(CARAVAN[0], CARAVAN[1], 10, 7)]
BLUEBELL_PATCHES = [(120, 120, 12, 8), (70, 100, 10, 7)]
LAWN_PATCHES = []
PAVED_PATCHES = []
LUSH = 0.7
GRADE = None


def _pit_parts(gx, gy):
    """(depth 0..1, wall mask, ramp mask): Narache's pit, carved the same way (a ramp level side to side)."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    depth = np.zeros(np.broadcast(gx, gy).shape)
    wall = np.zeros(depth.shape, bool)
    ramp = np.zeros(depth.shape, bool)
    for (px, py, rf, rl, bear) in PITS:
        dx, dy = gx - px, gy - py
        r = np.hypot(dx, dy)
        t = np.clip((rl - r) / (rl - rf), 0.0, 1.0)
        a = math.radians(bear)
        ux, uy = math.cos(a), math.sin(a)
        along = dx * ux + dy * uy
        across = np.abs(-dx * uy + dy * ux)
        on_ramp = (across < RAMP_HALF) & (along > 0) & (r > rf - 0.5) & (r < rl + 1.5)
        ramp_t = np.clip((rl - along) / (rl - rf), 0.0, 1.0)
        d = np.where(on_ramp, ramp_t, t * t * (3 - 2 * t))
        depth = np.maximum(depth, d)
        wall |= (r > rf + 0.4) & (r < rl - 0.6) & ~on_ramp
        ramp |= on_ramp
    return depth, wall, ramp


class WestSpec(ZoneSpec):
    """A pit's wall is rock; its floor and its ramp are ground."""

    def tile_kind(self, gx, gy):
        kind = super().tile_kind(gx, gy)
        _, wall, ramp = _pit_parts(gx, gy)
        kind[wall] = 3
        kind[ramp & (kind == 3)] = 0
        return kind


SPEC = WestSpec(NAME, W, H, ROADS, clearings=CLEARINGS, gaps=GAPS, rock=HILLS + BANKS + FINS)
dress_module(globals(), SPEC, sunk=[(TRACK, 1.7), (ISLAND, -0.5)], rock_h=2.8,
             ground=[("mud", ("mulgore/ground/mu_red_hoof_mud.png", 1.0), TRACK.grow(-1.5), 1.35, 3.0), ("worn", ("mulgore/ground/mu_hoof_trail.png", 1.0), TRACK.grow(1.5), 1.05, 3.0),
                     ("gold", ("mulgore/ground/mu_rot_gold_grass.png", 1.22, 1.05), ISLAND.grow(-0.5), 1.5, 3.0), ("scoured", ("mulgore/ground/na_mesa_clay.png", 0.8, 0.9), S.poly([(104, 0), (190, 0), (188, 54), (150, 60), (112, 48)], 4, seed=18), 0.9, 8.0)],
             floor=[("capstone", ("mulgore/ground/mu_red_sandstone.png", 0.92), FINS)])
_land = elevation                                                               # noqa: F821  (dress_module's)

#: who stands out here (tools/build_mulgore_people.py MAPS["west"]): the Wildmane camp round the well until it walks
#: home, and Gazzik's lookouts at the mine yard
NPC_POSITIONS = {
    "wm_sinaya": (WILDMANE[0] - 4, WILDMANE[1] + 2),
    "wm_well_folk_1": (WILDMANE[0] + 7, WILDMANE[1] + 3), "wm_well_folk_2": (WILDMANE[0] - 8, WILDMANE[1] - 3),
    "wm_well_folk_3": (WILDMANE[0] + 3, WILDMANE[1] + 7),
    "wm_lookout_1": (MINE_YARD[0] + 4, MINE_YARD[1] - 4), "wm_lookout_2": (MINE_YARD[0] + 5, MINE_YARD[1] + 4),
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def _smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def elevation(gx, gy):
    """The land's own shape, with Bael'dun sunk PIT_DEPTH below the plain, so its wall throws shade across its floor."""
    pit, _, _ = _pit_parts(gx, gy)
    return _land(gx, gy) - PIT_DEPTH * pit


def satyr_field(P, wp):
    """The pit's wall paints as cracked pit earth (na_pit_cracks), so the riser reads as a wall of earth."""
    pit, _, _ = _pit_parts(P.gx, P.gy)
    return np.clip(pit * (1 - pit) * 4.0, 0, 1).astype(np.float32)


def plaza_field(P, wp):
    """Trodden earth (na_camp_earth): the mine yard and the well camp."""
    return np.maximum(P.blob(MINE_YARD[0], MINE_YARD[1], 10, 7, 0.6, wp), P.blob(WILDMANE[0], WILDMANE[1], 11, 8, 0.6, wp))


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


#: the mine's door is Kyle's own mine entrance (WM1), copied to the cave entrances as ent_venture_mine
CAVES = {MINE_DOOR: ("ent_venture_mine", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Golden Plains", 0, 0, 200, 170, None),
    ("The East Road", 168, 76, 32, 32, None),
    ("Windfury Ridge", 110, 0, 80, 50, None),
    ("Bael'dun Digsite", 30, 22, 52, 50, None),
    ("The Venture Co. Mine", 0, 60, 46, 36, None),
    ("Wildmane Water Well", 22, 114, 46, 36, None),
    ("The Ravaged Caravan", 118, 116, 30, 24, None),
    ("Kodo Rock", 154, 130, 34, 30, None),
]


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The western plains under the eclipse, the grass gone red. The wells, the dwarves' dig "
                             "and the goblins' mine are all out here, and so is everyone nobody went looking for.",
                             "Kalimdor - Mulgore", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, NPC_POSITIONS.values())
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    _keep_clear(L)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


#: the places dressed by hand, kept free of the open plain's scatter: (x, y, rx, ry)
HAND_DRESSED = [(MINE_YARD[0], MINE_YARD[1], 14, 10), (WILDMANE[0], WILDMANE[1], 15, 11), (CARAVAN[0], CARAVAN[1], 9, 7),
                (KODO_ROCK[0], KODO_ROCK[1], 8, 7), (RIDGE[0], RIDGE[1] + 6, 14, 10)]


def _keep_clear(L):
    """No scatter on the pit (floor, wall or ramp) or in the places dressed by hand."""
    ys, xs = np.mgrid[0:H, 0:W]
    depth, _, _ = _pit_parts(xs + 0.5, ys + 0.5)
    L.free_mask[depth > 0.05] = False
    for (cx, cy, rx, ry) in HAND_DRESSED:
        L.free_mask[((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2 < 1.0] = False


#: the open plain's scatter, all the Quillboar Ground's own props (MG3 to MG7): reused, not new
SCATTER = {
    "tree":  ([("mu_split_oak", 7), ("mu_tendril_tree", 7), ("mu_sinew_tree", 7), ("mu_bleeding_stump", 4)], "core", 26),
    "scrub": ([("mu_red_grass_tuft", 2), ("mu_black_grass_tuft", 2), ("mu_pod_bush", 3), ("mu_bone_thorn_bush", 3)],
              False, 140),
    "rock":  ([("mu_growth_crack_boulder", 3), ("mu_stained_rocks", 3), ("mu_veined_boulder", 3), ("mu_rib_geode", 3)],
              "core", 30),
    "dead":  ([("mu_strider_skeleton", 3), ("mu_kodo_skull", 3), ("mu_bone_scatter", 3), ("mu_spear_shield", 3),
               ("mu_kodo_ribcage", 4)], False, 30),
    "warp":  ([("mu_crimson_blister", 3), ("mu_crimson_stalks", 3), ("mu_sinew_roots", 3), ("mu_fungal_stalk", 3),
               ("mu_scab", 3)], False, 28),
}


def sprinkle(L):
    import random
    rnd = random.Random(6006)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    got = dict.fromkeys(SCATTER, 0)
    kinds = list(SCATTER)
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x] or rnd.random() > 0.05:
            continue
        k = rnd.choice(kinds)
        items, solid, want = SCATTER[k]
        if got[k] >= want:
            continue
        name, h = rnd.choice(items)
        if L.prop(name, x, y, h, path_dir=MU, solid=solid, nudge=0):
            got[k] += 1
    L.clutter = got


CHEST_SPOTS = [(30, 40), (86, 30), (176, 60), (100, 128), (60, 150), (150, 156), (76, 56), (120, 70)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: the bury path (docs/mulgore_act6_plan.md, the heart): the dig's spoil round the rim gives way to the Liquidators'
#: seal stakes once the heart is buried (ui/tilemap_renderer._landmark_key)
BURY_QUEST = "mq6_bury_the_heart"


def dress(L):
    N = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=MU, **kw)                     # noqa: E731
    K = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)                    # noqa: E731

    # ---- Bael'dun: the pit is land. On the rim only: the scaffold over the north lip, the broken winch's chain down,
    #      the collapsed tent, and the spoil heaps round the lip that the seal stakes replace on the bury path.
    bx, by = BAELDUN
    N("wm_dig_scaffold", bx - 2, by - 15, 6, solid="core", nudge=2)
    N("wm_broken_winch", bx + 13, by - 8, 5, solid="core", nudge=2)
    N("wm_dig_tent", bx - 16, by - 4, 5, solid="core", nudge=2)
    N("wm_dig_tent", bx + 4, by + 17, 5, solid="core", nudge=2)
    for ang in (100, 170, 250, 320):
        a = math.radians(ang)
        if N("wm_spoil_heap", int(bx + 15 * math.cos(a)), int(by + 15 * math.sin(a)), 4, solid="core", nudge=2):
            lm = L.z.landmarks[-1]
            if lm["sprite_key"].endswith("wm_spoil_heap.png"):
                lm["after_quest"] = BURY_QUEST
                lm["after_sprite"] = MU + "wm_seal_stake.png"
    K("mw_rift_instruments", bx - 10, by + 12, 3, solid="core", nudge=2)     # the dwarves' survey kit, reused

    # ---- the Venture Co. Mine's yard: the shack, the rig, the carts; the door is the mine entrance itself
    mx, my = MINE_YARD
    N("wm_scrap_shack", mx + 2, my - 8, 6, solid="core", nudge=2)
    N("wm_drill_rig", mx - 6, my - 10, 7, solid="core", nudge=2)
    N("wm_ore_cart", mx - 4, my + 5, 3, solid="core", nudge=2)
    N("wm_ore_cart", mx + 8, my + 7, 3, solid="core", nudge=2)
    N("wm_scrap_shack", mx + 10, my + 1, 6, solid="core", nudge=2)
    K("mw_sandbag_wall", mx + 14, my - 5, 3, solid="core", nudge=2)
    K("mw_sandbag_wall", mx + 14, my + 6, 3, solid="core", nudge=2)

    # ---- Wildmane Water Well: the camp round the well
    wx, wy = WILDMANE
    N("wm_wildmane_well", wx, wy - 3, 5, solid="core", nudge=1)
    N("wm_hide_lean_to", wx - 9, wy + 5, 5, solid="core", nudge=2)
    N("wm_hide_lean_to", wx + 10, wy - 2, 5, solid="core", nudge=2)
    N("wm_kodo_pen", wx + 2, wy + 11, 5, solid="core", nudge=2)
    N("mu_hide_frame", wx - 12, wy - 4, 4, solid="core", nudge=2)
    N("mu_pm_torn_tent", wx + 13, wy + 7, 5, solid="core", nudge=2)

    # ---- Windfury Ridge: the aeries between the spires
    for (x, y) in [(RIDGE[0] - 10, RIDGE[1] + 2), (RIDGE[0] + 6, RIDGE[1] - 4), (RIDGE[0] + 16, RIDGE[1] + 6),
                   (RIDGE[0] - 2, RIDGE[1] + 12)]:
        N("wm_harpy_aerie", x, y, 7, solid="core", nudge=3)

    # ---- the Ravaged Caravan and Kodo Rock
    N("wm_ravaged_wagon", CARAVAN[0], CARAVAN[1], 4, solid="core", nudge=2)
    N("mu_overturned_cart", CARAVAN[0] - 7, CARAVAN[1] + 3, 4, solid="core", nudge=2)
    N("mu_kodo_ribcage", CARAVAN[0] + 7, CARAVAN[1] + 2, 4, solid="core", nudge=2)
    N("wm_kodo_rock", KODO_ROCK[0], KODO_ROCK[1], 6, solid="core", nudge=1)

    # ---- the open plain: a few of the Quillboar Ground's set pieces, reused
    N("mu_fused_kodo", 100, 78, 4, solid="core", nudge=3)
    for (n, x, y, h) in [("mu_kodo_regrowing", 72, 88, 4), ("mu_fused_kodo", 126, 62, 4), ("mu_kodo_regrowing", 152, 78, 4), ("mu_kodo_ribcage", 146, 110, 4), ("mu_kodo_regrowing", 118, 121, 4),
                         ("mu_kodo_ribcage", 82, 70, 4), ("mu_kodo_skull", 98, 119, 3), ("mu_kodo_skull", 154, 98, 3)]:      # the ones that fell and were walked round
        N(n, x, y, h, nudge=3)
    N("mu_handprint_marker", 160, 96, 4, solid="core", nudge=3)
    N("mu_sinew_bone_heap", 74, 140, 4, solid="core", nudge=3)
    N("mu_fused_column", 128, 62, 4, solid="core", nudge=3)
    N("mu_kodo_regrowing", 90, 112, 4, solid="core", nudge=3)


def register_baked(zone):
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_west():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + [MINE_DOOR], npc=list(NPC_POSITIONS.values()))
