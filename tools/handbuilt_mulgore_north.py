"""
Hand-built the Fallen Bluff Approach (180x200), level 60: Mulgore Act 7, the Road North (docs/mulgore_act7_plan.md).

North of Stonebull Lake's bridge: the old road to Thunder Bluff, and the foot of the bluffs. You come in from
Bloodhoof's north bridge on the south edge and the road runs north to the cliffs.

    The North Bridge ......... the south edge (90,197): in from Bloodhoof's north bridge.
    The Thunder Road ......... the old road north, lined with the three earlier attempts' dead.
    Thunderhorn Water Well ... the north-east (146,104): the last well, and we came too late.
    Torvah's Path ............ the west: a narrow way under the cliffs behind a ridge you can't cross, in at the south end
                               only, past his own camp from the fourth attempt (32,96). Dressing only: nothing is said.
    The Foot ................. the north (90,52): the ground under the bluffs, where the siege camp goes up in two
                               stages (siege camp landmarks swap from rubble to tents, then towers), the broken lifts
                               at the cliff's base. The lift pad is the raid's door, sealed until the raid exists.
    The Rises ................ the top of the map, NEVER WALKABLE (Kyle, 6 Dec 2026: "The rises are part of the raid
                               though. Keep it in mind"): four great mesas carved into the land, standing high over a
                               cliff wall. Terrain, never a prop (Kyle's gorge rule).

A SPOT FOR ASHER (Kyle, 6 Dec 2026: "save a spot for Asher at the foot of the bluffs"): ASHER_SPOT is kept clear of
props and people at the siege camp's east side. Nothing stands there yet. Asher Coleman's profile guardrails govern
whatever goes there later.

REUSE FIRST: Mulgore's ground and scatter, the war camp's kit (MW1); Kyle's AP1 for the lifts and the old camp.

HARD CONTRACT (world/portal_manager.py): (90,197) <-> the Bloodhoof Approach (80,2)
"""
import math
import os

import numpy as np

from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists  # noqa: E402

BAKED_DIR = "assets/tiles/mulgore/baked_north"
NAME = "The Fallen Bluff Approach"
W, H = 180, 200
BLD = "assets/buildings/"
MU = "assets/tiles/mulgore/props/"

SOUTH_DOOR = (90, 197)
PORTALS = {SOUTH_DOOR: "The Bloodhoof Approach"}
ARRIVALS = [(90, 193)]
START = (90, 191)

FOOT = (90, 54)
LIFTS = (90, 40)
WELL = (146, 104)
OLD_CAMP = (32, 96)
PATH_MOUTH = (44, 182)
ASHER_SPOT = (114, 56)

#: the rises: (x, y, rx, ry) - four great mesas standing over the cliff wall at the top of the map
RISES = [(30, 12, 22, 12), (74, 8, 20, 10), (118, 10, 22, 12), (160, 16, 18, 12)]
CLIFF_Y = 36                      # the foot of the cliff wall under the rises

ROADS = {
    "road":   ([SOUTH_DOOR, (92, 182), (90, 164), (86, 144), (90, 124), (94, 104), (90, 84), (90, 68), FOOT], 3.0),
    "well":   ([(94, 104), (112, 108), (128, 106), (WELL[0] - 6, WELL[1] + 2)], 2.2),
    "path":   ([(84, 184), (64, 184), PATH_MOUTH, (34, 172), (28, 148), (30, 122), (OLD_CAMP[0] + 2, OLD_CAMP[1] + 6),
               (34, 82), (38, 66), (54, 56), (FOOT[0] - 12, FOOT[1])], 2.0),
}
RIVERS = []
FORDS = []
LAKES = {}
DEEP_SHRINK = {}

#: the ridge between Torvah's path and the plain (a chain of mesas you can't cross), and the plain's outcrops
MESAS = [(50, y, 5, 7, 0.2) for y in range(70, 178, 9)] + [
    (128, 140, 7, 5, 0.3), (150, 160, 8, 6, 0.1), (120, 70, 6, 5, 0.4), (66, 120, 5, 4, 0.2), (160, 60, 6, 9, 0.2),
    (168, 130, 6, 12, 0), (112, 180, 9, 5, 0.3),
]
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(FOOT[0], FOOT[1], 26, 12), (WELL[0], WELL[1], 12, 9), (OLD_CAMP[0], OLD_CAMP[1], 8, 7),
             (SOUTH_DOOR[0], SOUTH_DOOR[1] - 4, 8, 6), (LIFTS[0], LIFTS[1] + 2, 16, 5)]
GAPS = [("ell", SOUTH_DOOR[0], SOUTH_DOOR[1], 8, 6)]

CORRUPT_PATCHES = [(FOOT[0], FOOT[1] - 8, 50, 16), (WELL[0], WELL[1], 14, 10), (90, 30, 90, 14)]
BURNED_PATCHES = [(OLD_CAMP[0], OLD_CAMP[1], 8, 6)]
BLUEBELL_PATCHES = [(120, 150, 12, 8), (70, 150, 8, 6)]
LAWN_PATCHES = []
PAVED_PATCHES = []
LUSH = 0.6
GRADE = None


def _rises(gx, gy):
    """0..1: the four rises and the cliff wall they stand on (the top of the map)."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wall = np.clip((CLIFF_Y - gy) / 3.0, 0.0, 1.0)
    wob = 2.5 * np.sin(gx / 7.0) + 1.6 * np.sin(gx / 3.1 + 1.3)
    wall = np.clip((CLIFF_Y + wob - gy) / 3.0, 0.0, 1.0)
    m = np.zeros(np.broadcast(gx, gy).shape)
    for (cx, cy, rx, ry) in RISES:
        m = np.maximum(m, np.clip(1.3 - (((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2), 0.0, 1.0))
    return wall, m


class NorthSpec(E.Spec):
    """Everything above the cliff wall is rock: the rises are the raid's, and nobody walks up them."""

    def tile_kind(self, gx, gy):
        kind = super().tile_kind(gx, gy)
        wall, _ = _rises(gx, gy)
        kind[wall > 0.5] = 3
        return kind


SPEC = NorthSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=None,
                 mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
                 rim={}, rock_rim={"north": 6, "south": 8, "west": 18, "east": 8}, gaps=GAPS, fords=FORDS)

#: who stands here (tools/build_mulgore_people.py MAPS["north"]): the siege camp, which the story brings
NPC_POSITIONS = {
    "ft_torvah": (FOOT[0] - 2, FOOT[1] + 4), "ft_thrall": (FOOT[0] + 6, FOOT[1] + 5),
    "ft_keiko": (FOOT[0] + 12, FOOT[1] + 1),
    "ft_merrit": (FOOT[0] - 14, FOOT[1] + 6), "ft_caelith": (FOOT[0] + 2, FOOT[1] + 9),
    "ft_sylvorin": (FOOT[0] - 6, FOOT[1] + 9), "ft_siege_qm": (FOOT[0] - 16, FOOT[1] - 1),
    "ft_horn_scout": (FOOT[0] - 16, FOOT[1] - 1), "ft_innkeeper": (FOOT[0] + 16, FOOT[1] + 7),
    "ft_brave_1": (FOOT[0] + 8, FOOT[1] - 4), "ft_brave_2": (FOOT[0] - 10, FOOT[1] - 5),
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def _smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def elevation(gx, gy):
    """The plain at 0, the rock 3 high, the cliff wall under the rises 6, and the rises themselves towering 12 over the
    foot, so they throw their shade down across the camp."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    rock = _smooth(-0.6, 2.2, SPEC.fields(gx, gy)["cliff"])
    wall, rises = _rises(gx, gy)
    return 3.0 * rock + 3.0 * wall + 6.0 * rises


def satyr_field(P, wp):
    """The rises' flesh (na_pit_cracks): the cliff wall and the rises paint as split crimson earth."""
    wall, rises = _rises(P.gx, P.gy)
    return np.clip(np.maximum(wall * 0.7, rises), 0, 1).astype(np.float32)


def plaza_field(P, wp):
    """Trodden earth (na_camp_earth): the siege camp at the foot."""
    return P.blob(FOOT[0], FOOT[1] + 3, 22, 9, 0.6, wp)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Thunder Road", 0, 0, 180, 200, None),
    ("The North Bridge", 70, 176, 40, 24, None),
    ("Thunderhorn Water Well", 124, 88, 44, 32, None),
    ("Torvah's Path", 10, 60, 38, 130, None),
    ("The Foot", 56, 36, 70, 32, None),
]

#: the siege camp, built in two stages (ui/tilemap_renderer._landmark_key): each spot starts as the foot's rubble and
#: becomes the camp. (x, y, h, before, stage 1 (mq7_raising_the_camp), stage 2 (mq7_the_camp_holds) or None)
STAGE1, STAGE2 = "mq7_raising_the_camp", "mq7_the_camp_holds"
CAMP = [
    (FOOT[0] - 10, FOOT[1] - 2, 6, "wm_spoil_heap", BLD + "mw_braves_war_tent.png", None),
    (FOOT[0] + 9, FOOT[1] - 1, 6, "wm_spoil_heap", BLD + "mw_wakened_tent.png", None),
    (FOOT[0] - 20, FOOT[1] + 3, 6, "wm_spoil_heap", BLD + "mw_argent_tent.png", None),
    (FOOT[0] + 18, FOOT[1] + 2, 6, "wm_spoil_heap", BLD + "tau_tent_medium.png", None),
    (FOOT[0] + 1, FOOT[1] + 2, 3, "ft_broken_horns", BLD + "mw_eclipse_brazier.png", None),
    (FOOT[0] - 26, FOOT[1] - 6, 6, "wm_spoil_heap", BLD + "mw_sandbag_wall.png", BLD + "mw_palisade_tower.png"),
    (FOOT[0] + 26, FOOT[1] - 6, 6, "wm_spoil_heap", BLD + "mw_sandbag_wall.png", BLD + "mw_palisade_tower.png"),
    (FOOT[0] - 4, FOOT[1] - 8, 5, "wm_spoil_heap", BLD + "mw_log_barricade.png", BLD + "mw_siege_engine_frame.png"),
    (FOOT[0] + 4, FOOT[1] + 12, 5, "wm_spoil_heap", None, BLD + "mw_risen_pyre.png"),
]


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The old road north to the bluffs, and the ground at their foot. Three attempts came this "
                             "way before us, and none of them came back down.",
                             "Kalimdor - Mulgore", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, list(NPC_POSITIONS.values()) + [ASHER_SPOT])
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    _keep_clear(L)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


HAND_DRESSED = [(FOOT[0], FOOT[1], 30, 14), (WELL[0], WELL[1], 12, 9), (OLD_CAMP[0], OLD_CAMP[1], 9, 8),
                (ASHER_SPOT[0], ASHER_SPOT[1], 4, 4)]


def _keep_clear(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in HAND_DRESSED:
        L.free_mask[((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2 < 1.0] = False


SCATTER = {
    "tree":  ([("mu_split_oak", 7), ("mu_tendril_tree", 7), ("mu_sinew_tree", 7), ("mu_bleeding_stump", 4)], "core", 18),
    "scrub": ([("mu_red_grass_tuft", 2), ("mu_black_grass_tuft", 2), ("mu_pod_bush", 3), ("mu_bone_thorn_bush", 3)],
              False, 120),
    "rock":  ([("mu_growth_crack_boulder", 3), ("mu_stained_rocks", 3), ("mu_veined_boulder", 3)], "core", 26),
    "dead":  ([("mu_spear_shield", 3), ("mu_kodo_skull", 3), ("mu_bone_scatter", 3), ("mu_kodo_ribcage", 4),
               ("ft_broken_horns", 3)], False, 40),
    "warp":  ([("mu_crimson_blister", 3), ("mu_crimson_stalks", 3), ("mu_sinew_roots", 3), ("mu_scab", 3)], False, 28),
}


def sprinkle(L):
    import random
    rnd = random.Random(7007)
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


CHEST_SPOTS = [(160, 150), (24, 130), (130, 80), (60, 96), (150, 186), (110, 120)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


def dress(L):
    N = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=MU, **kw)                     # noqa: E731

    # ---- the broken lifts at the cliff's base: the pad is the raid's door, sealed until the raid exists
    N("ft_lift_pad_sealed", LIFTS[0], LIFTS[1], 6, solid="core", nudge=1)
    N("ft_fallen_lift", LIFTS[0] - 14, LIFTS[1] + 1, 5, solid="core", nudge=2)
    N("ft_counterweight", LIFTS[0] + 13, LIFTS[1] + 2, 4, solid="core", nudge=2)
    N("ft_winch_house", LIFTS[0] + 24, LIFTS[1] + 3, 5, solid="core", nudge=2)
    N("ft_fallen_lift", LIFTS[0] - 28, LIFTS[1] + 3, 5, solid="core", nudge=2)

    # ---- the siege camp: rubble until the story builds it (two stages)
    for (x, y, h, before, s1, s2) in CAMP:
        if N(before, x, y, h, solid="core", nudge=2):
            lm = L.z.landmarks[-1]
            if lm["sprite_key"].endswith(before + ".png"):
                if s1:
                    lm["after_quest"], lm["after_sprite"] = STAGE1, s1
                    if s2:
                        lm["later"] = [[STAGE2, s2]]
                elif s2:
                    lm["after_quest"], lm["after_sprite"] = STAGE2, s2

    # ---- Torvah's old camp from the fourth attempt, on his path (dressing only: nothing is said)
    ox, oy = OLD_CAMP
    N("ft_torn_horn_banner", ox - 3, oy - 4, 5, solid="core", nudge=1)
    N("ft_cold_lean_to", ox + 7, oy - 2, 4, solid="core", nudge=1)
    N("ft_empty_rack", ox - 5, oy + 3, 4, solid="core", nudge=1)
    N("ft_broken_horns", ox + 4, oy + 5, 3, solid="core", nudge=1)

    # ---- Thunderhorn Water Well: the last well, and nobody left at it
    wx, wy = WELL
    N("wm_wildmane_well", wx, wy - 2, 5, solid="core", nudge=1)
    N("wm_hide_lean_to", wx - 9, wy + 3, 5, solid="core", nudge=2)
    N("wm_kodo_pen", wx + 9, wy + 4, 5, solid="core", nudge=2)
    N("mu_bone_scatter", wx + 3, wy + 7, 2, nudge=2)
    N("mu_spear_shield", wx - 4, wy + 8, 3, nudge=2)

    # ---- the Thunder Road: the earlier attempts' wrecks, a little further north each time
    for (x, y) in [(98, 166), (84, 138), (98, 118), (82, 92), (98, 76)]:
        N("ft_broken_horns", x, y, 3, solid="core", nudge=2)
    N("mu_overturned_cart", 100, 150, 4, solid="core", nudge=2)
    N("ft_torn_horn_banner", 80, 108, 5, solid="core", nudge=2)
    N("ft_torn_horn_banner", 100, 88, 5, solid="core", nudge=2)


def register_baked(zone):
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_north():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()) + [ASHER_SPOT])
