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
                               at the cliff's base. The lift pad is the raid's door.
    The Rises ................ the top of the map, NEVER WALKABLE (Kyle, 6 Dec 2026: "The rises are part of the raid
                               though. Keep it in mind"): four great mesas carved into the land, standing high over a
                               cliff wall. Terrain, never a prop (Kyle's gorge rule).

THE FALLEN BLUFF (23 Dec 2026). There was a fifth bluff, an outlier south of the others, and it's lying down. It came over
northward and broke across the plain like a column: five great drums of it end to end, a hundred tiles long, with the
bands in the rock running the wrong way up. The stump's still standing by the bridge. The village that was on top is
strewn on the ground in front of its head, and the blocks that flew off went skipping away east and left a furrow each.
The Thunder Road runs beside it the whole way. It's the wall of Torvah's Path, too: you go in through the break.

A SPOT FOR ASHER (Kyle, 6 Dec 2026: "save a spot for Asher at the foot of the bluffs"): ASHER_SPOT is kept clear of
props and people at the siege camp's east side. Nothing stands there yet. Asher Coleman's profile guardrails govern
whatever goes there later.

REUSE FIRST: Mulgore's ground and scatter, the war camp's kit (MW1); Kyle's AP1 for the lifts and the old camp.

HARD CONTRACT (world/portal_manager.py): (90,197) <-> the Bloodhoof Approach (80,2); (90,43) <-> the Fallen Bluff (70,129)
"""
import math
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from world.chunk_paths import exists as _chunk_exists  # noqa: E402

BAKED_DIR = "assets/tiles/mulgore/baked_north"
NAME = "The Fallen Bluff Approach"
W, H = 180, 200
BLD = "assets/buildings/"
MU = "assets/tiles/mulgore/props/"

SOUTH_DOOR = (90, 197)
RAID_DOOR = (90, 43)               # the lift pad, down from the lifts: the Fallen Bluff (world/raid.py)
PORTALS = {SOUTH_DOOR: "The Bloodhoof Approach", RAID_DOOR: "The Fallen Bluff"}
ARRIVALS = [(90, 193), (90, 46)]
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

S = Shapes(W, H, 71)
#: the drums of the fallen bluff: (x, y, half width, half length, degrees off true)
DRUMS = [(54, 165, 10.0, 11.0, -9), (52, 142, 10.5, 10.5, 7), (54, 120, 10.0, 10.0, -6), (51, 98.5, 11.0, 10.5, 10), (54, 77, 11.5, 9.5, -12)]


def _slab(cx, cy, hw, y0, y1, rot, rough=0.7, seed=1):
    """A piece of a drum, from y0 to y1 along its own length."""
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return S.poly([(cx + x * c - y * s, cy + x * s + y * c) for x, y in ((-hw, y0), (hw, y0), (hw, y1), (-hw, y1))], rough, seed=seed)


BODY = S.many([_slab(x, y, hw, -hl, hl, r, 0.9, 3 + i) for i, (x, y, hw, hl, r) in enumerate(DRUMS)])
#: the bands in the rock, that used to be level
BANDS = [S.many([_slab(x, y, hw + 1, -hl + a * 2 * hl, -hl + b * 2 * hl, r, 0.5, 9 + i) for i, (x, y, hw, hl, r) in enumerate(DRUMS)]) & BODY
         for (a, b) in ((0.16, 0.34), (0.46, 0.58), (0.72, 0.92))]
CROWN = _slab(54, 77, 12.5, -9.5, -5.0, -12, 0.6, 8) & BODY                      # the grass that was on top of it
RUBBLE = S.stroke([(54, 172), (53, 142), (53, 110), (53, 80)], 11, 2.0, seed=10)
STUMP = S.poly([(20, 200), (24, 190), (31, 192), (36, 187.6), (44, 190), (50, 187.4), (58, 189.5), (66, 188), (72, 192), (77, 200)], 0.8, seed=11)
STUMP_BAND = STUMP & S.poly([(16, 194), (80, 193), (80, 196.5), (16, 197)], 0.5, seed=15)
#: what flew off it: (x, y, size, turn). Each one ploughed a furrow on its way.
BLOCKS = [(74, 150, 3.4, 20), (72, 112, 3.0, 50), (110, 134, 5.0, 15), (128, 150, 7.0, 40), (154, 164, 8.0, 10), (112, 174, 5.5, 60), (140, 184, 4.5, 30), (120, 86, 4.6, 25),
          (144, 76, 7.0, 55), (164, 90, 4.0, 5), (128, 122, 4.0, 70), (160, 130, 6.0, 35)]


def _block(x, y, r, a, i):
    return S.poly([(x + r * k * math.cos(math.radians(a + t)), y + r * k * 0.86 * math.sin(math.radians(a + t))) for t, k in ((0, 1.1), (62, .92), (118, 1.0), (176, 1.12), (240, .9), (300, 1.0))], 0.4, seed=20 + i)


THROWN = S.many([_block(*b, i) for i, b in enumerate(BLOCKS)])


def _furrow(x, y, r, _a, i):
    dx, dy = x - 60, (y - 122) * 0.55
    d = math.hypot(dx, dy)
    n = min(d - 8, 9 + r * 3.2)
    return S.stroke([(x, y), (x - dx / d * n * 0.5, y - dy / d * n * 0.5 + 0.8), (x - dx / d * n, y - dy / d * n)], [r * 1.5, r * 1.15, 0.8], 0.6, seed=40 + i)


FURROWS = S.many([_furrow(*b, i) for i, b in enumerate(BLOCKS)])
HILLS = S.many([S.poly([(-20, 30), (14, 34), (18, 52), (12, 70), (20, 84), (15, 104), (22, 122), (16, 146), (20, 164), (16, 182), (24, 200), (-20, 200)], 2.0, seed=12),
                S.poly([(200, 30), (168, 36), (160, 50), (170, 64), (176, 82), (168, 104), (174, 122), (166, 146), (172, 170), (164, 186), (166, 220), (200, 220)], 2.4, seed=13),
                S.poly([(100, 220), (101, 194), (118, 189), (132, 193), (150, 191), (166, 196), (170, 220)], 1.8, seed=14)])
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


class NorthSpec(ZoneSpec):
    """Everything above the cliff wall is rock: the rises are the raid's, and nobody walks up them."""

    def tile_kind(self, gx, gy):
        kind = super().tile_kind(gx, gy)
        wall, _ = _rises(gx, gy)
        kind[wall > 0.5] = 3
        return kind


SPEC = NorthSpec(NAME, W, H, ROADS, clearings=CLEARINGS, gaps=GAPS, rock=HILLS + BODY + RUBBLE + STUMP + THROWN, rock_rim={"north": 6})
dress_module(globals(), SPEC, sunk=[(FURROWS, 1.3), (BODY, -2.0), (BODY.grow(5.0), -0.5)], rock_h=2.6,
             ground=[("furrow", ("mulgore/ground/mu_burial_earth.png", 0.72), FURROWS, 1.6, 1.2), ("shoved", ("mulgore/ground/mu_burial_earth.png", 1.0), BODY.grow(4.5) + STUMP.grow(3.0), 1.15, 4.0)],
             floor=[("flesh", ("mulgore/ground/mu_red_sandstone.png", 1.4), BODY.grow(0.3) + THROWN + STUMP), ("band", ("mulgore/ground/mu_granite_cliff.png", 1.75), BANDS[0] + BANDS[2] + STUMP_BAND),
                    ("pale", ("mulgore/ground/na_mesa_clay.png", 2.0, 0.5), BANDS[1]), ("crown", ("mulgore/ground/mu_rot_gold_grass.png", 1.1), CROWN)])
_land = elevation                                                               # noqa: F821  (dress_module's)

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
    """The land's own shape, the cliff wall under the rises, and the rises themselves towering over the foot, so they throw
    their shade down across the camp."""
    wall, rises = _rises(gx, gy)
    return _land(gx, gy) + 3.0 * wall + 6.0 * rises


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


CHEST_SPOTS = [(160, 150), (24, 130), (130, 80), (72, 98), (152, 184), (110, 120)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


def dress(L):
    N = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=MU, **kw)                     # noqa: E731

    # ---- the broken lifts at the cliff's base: the pad is the raid's door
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

    # ---- the village that was on top of the bluff, where it landed
    for (n, x, y, h) in [("na_collapsed_roof", 72, 72, 5), ("mu_split_tent", 76, 82, 5), ("mu_rr_fallen_totem", 70, 88, 4), ("bh_split_totem", 68, 64, 4), ("na_broken_tent", 80, 76, 4),
                         ("mu_slashed_windbreak", 74, 94, 4), ("mu_split_oak", 66, 104, 7), ("na_abandoned_goods", 80, 86, 3), ("mu_hide_frame", 70, 80, 3), ("mu_falling_tree", 72, 126, 6)]:
        N(n, x, y, h, solid="core", nudge=3)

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
