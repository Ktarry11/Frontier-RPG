"""
Hand-built Narache (200x180), level 60: Mulgore Act 3, the Spawning Ground (docs/mulgore_act3_plan.md).

Red Cloud Mesa under the eclipse. You come up from the Quillboar Ground's Narache Road in the south-east and the army
pushes north across it to the gorge, where Ottavin builds the crossing to Bloodhoof.

    The March ............... the south-east (196,140): up from the Quillboar Ground.
    Camp Narache ............ the middle: the old training camp. Longhouses, the well, the practice ground. Torvah's
                              longhouse is the big one on the north side (the Longhouse landmark).
    The Spawning Pits ....... the east: three pits CARVED INTO THE GROUND. Kyle, 5 Dec 2026: "pits can be 'built' by
                              similar stuff as glittervein to show an indent in the world". Each is a sunken floor
                              inside a wall you can't climb, with one ramp down; the relief light reads them as holes.
    The Hook Orchard ........ the north-east: what the demons hang up.
    The Engine Ledge ........ the north middle: a tongue of mesa out over the gorge at its narrowest. Ottavin's engine
                              stands half-built on it, and whole once *Across* is done.
    The Gorge ............... the whole north: the chasm (the Quillboar Ground's Torn Edge, carried on). Never walkable.
    The Southern Shelf ...... the mountains' foot in the south, and the door to the survivors' cave.

REUSE FIRST (Kyle, 5 Dec 2026: "lets try to reuse demons and props when possible. we dont want to flood everything
right. Buildings should be only new props or some special demons in here"). The scatter across the open mesa is the
Quillboar Ground's own (MG3 to MG7, mu_*). Kyle's new Narache props (MN2 to MN5, na_*) are placed by hand, only at
the buildings and the special places: the camp, the pits, the orchard, the ledge, the cave mouth. The ground is
Mulgore's (MG1, MG2) with the new MN1 tiles only where the place is its own: the camp, the pits, the orchard, the ledge.

HARD CONTRACTS (world/portal_manager.py)
  portals  The Quillboar Ground's Narache Road (4,118) <-> (196,140); the survivors' cave (66,166); the bridge's tip
           (100,18) <-> the Bloodhoof Approach (80,126), open after mq3_across

THE STITCHES (redrawn 23 Dec 2026). What you'd tell a friend: somebody's sewn the ground shut. There's a wound across Narache from one side to the other, and it's been stitched, with stitches of
bone as long as a cart, and it's good neat work. It's holding. You can see it pull a little when it breathes.
"""
import math

import numpy as np

from tools.zone_shapes import Shapes, dress_module
from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists  # noqa: E402

BAKED_DIR = "assets/tiles/mulgore/baked_narache"
NAME = "Narache"
W, H = 200, 180
BLD = "assets/buildings/"
MU = "assets/tiles/mulgore/props/"
LM = "assets/tiles/mulgore/landmarks/"
CE = "assets/tiles/cave_entrances/"

CAVE_NAME = "The Survivors' Cave"
CAVE_DOOR = (66, 166)
#: the bridge's tip (100,18) carries you over once Across is done (world/zone_gates.PORTAL_NEEDS_QUEST)
PORTALS = {(196, 140): "The Quillboar Ground", (100, 18): "The Bloodhoof Approach"}
ARRIVALS = [(192, 140), (102, 22)]
START = (190, 140)

# ------------------------------------------------------------------ the plan
CAMP = (96, 100)
WELL = (105, 96)
LEDGE = (100, 24)
ORCHARD = (156, 52)
#: THE PITS: (x, y, floor radius, lip radius, ramp bearing in degrees, 0 = east, 90 = south). The ramp is the one way
#: down, cut through the wall on the side facing the camp.
PITS = [
    (150, 90, 8.0, 12.5, 180.0),    # the Great Pit: the Midwife's
    (132, 142, 4.5, 7.5, 270.0),    # south of the march, its ramp up to the road
    (176, 106, 4.5, 7.5, 200.0),
]
RAMP_HALF = 2.6                       # tiles either side of the ramp's line
PIT_DEPTH = 4.0

ROADS = {
    # the march up from the Quillboar Ground to the camp
    "march":   ([(196, 140), (180, 136), (164, 132), (146, 126), (128, 118), (112, 110), (CAMP[0], CAMP[1])], 3.0),
    # north out of the camp to the Engine Ledge
    "ledge":   ([(CAMP[0], CAMP[1]), (98, 84), (100, 66), (101, 48), (100, LEDGE[1] + 6)], 3.0),
    # east to the Great Pit's ramp
    "pits":    ([(112, 104), (124, 96), (136, 92), (150 - 12.5 - 3, 90)], 2.4),
    # from the march north-east to the Hook Orchard
    "orchard": ([(146, 126), (150, 110), (166, 96), (168, 78), (162, 64), ORCHARD], 2.4),
    # south to the shelf and the cave
    "shelf":   ([(CAMP[0], CAMP[1]), (88, 118), (78, 134), (70, 150), (CAVE_DOOR[0], CAVE_DOOR[1] - 4)], 2.2),
}
RIVERS = []
FORDS = []
LAKES = {}
DEEP_SHRINK = {}


def gorge_edge(gx):
    """The gorge's south lip along the north of the map, with the Engine Ledge jutting out into it at x 100."""
    gx = np.asarray(gx, float)
    return (30.0 + 4.0 * np.sin(0.05 * gx + 0.4) + 2.5 * np.sin(0.13 * gx + 1.7)
            - 13.0 * np.exp(-((gx - LEDGE[0]) / 7.0) ** 4))


def gorge(gx, gy):
    """The Spec's sea: > 0 in the gorge. Scaled as the Quillboar Ground's chasm, a drop and not a shoreline."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    return 0.45 * (gorge_edge(gx) - gy)


sea = gorge
DROP = {"haze": (20, 9, 28), "fade": 0.64, "sat": 0.4, "shadow": (1.0, -6.0)}

MESAS = [
    (30, 70, 9, 12, 0.2), (18, 120, 10, 14, 0), (176, 160, 10, 6, 0), (120, 160, 12, 6, 0.1),
    (60, 46, 6, 4, 0.4), (186, 40, 7, 9, 0),                   # outcrops; the Orchard's north-east shoulder
    (126, 66, 4, 3, 0.5), (66, 112, 4, 3, 0),
]
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(CAMP[0], CAMP[1], 16, 12), (150, 90, 14, 14), (ORCHARD[0], ORCHARD[1], 12, 9), (190, 140, 8, 6),
             (LEDGE[0], LEDGE[1] + 6, 8, 6), (CAVE_DOOR[0], CAVE_DOOR[1] - 6, 7, 5)]
GAPS = [("ell", 196, 140, 8, 7), ("ell", CAVE_DOOR[0], CAVE_DOOR[1] - 2, 5, 4)]

#: the ground (MULGORE_NARACHE_SHEET in tools/bake_ashenvale.py): the pits' ash spreads past their lips, the Orchard's
#: earth is the burned layer, the camp is the plaza, the practice ground the lawn, the ledge's planks the paving
CORRUPT_PATCHES = [(150, 90, 17, 16), (132, 142, 10, 9), (176, 106, 10, 9)]
BURNED_PATCHES = [(ORCHARD[0], ORCHARD[1], 15, 11)]
BLUEBELL_PATCHES = []
LAWN_PATCHES = [(112, 114, 7, 5)]
PAVED_PATCHES = [(LEDGE[0], LEDGE[1] + 2, 6, 7)]
LUSH = 0.5
GRADE = None


def _pit_parts(gx, gy):
    """(depth 0..1, wall mask, ramp mask) for all the pits together. Depth is 1 on a floor, 0 outside the lip; on a
    ramp the depth follows how far down the ramp you are, and does not vary across it (Glittervein's lesson: rock is
    the slope's magnitude, so a ramp has to be level side to side)."""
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
        along = dx * ux + dy * uy                    # distance out along the ramp's bearing
        across = np.abs(-dx * uy + dy * ux)
        on_ramp = (across < RAMP_HALF) & (along > 0) & (r > rf - 0.5) & (r < rl + 1.5)
        ramp_t = np.clip((rl - along) / (rl - rf), 0.0, 1.0)
        d = np.where(on_ramp, ramp_t, t * t * (3 - 2 * t))
        depth = np.maximum(depth, d)
        wall |= (r > rf + 0.4) & (r < rl - 0.6) & ~on_ramp
        ramp |= on_ramp
    return depth, wall, ramp


class NaracheSpec(E.Spec):
    """The gorge is never walkable, its lip included; a pit's wall is rock, its floor and its ramp are ground."""

    def tile_kind(self, gx, gy):
        kind = super().tile_kind(gx, gy)
        kind[np.asarray(gorge(gx, gy)) > -0.6] = 3
        _, wall, ramp = _pit_parts(gx, gy)
        kind[wall] = 3
        kind[ramp & (kind == 3) & (np.asarray(gorge(gx, gy)) <= -0.6)] = 0
        return kind


S = Shapes(W, H, 605)
_W = [(18, 64), (46, 60), (74, 68), (98, 92), (122, 112), (150, 116), (184, 138)]
WOUND = S.stroke(_W, [0.8, 3.4, 5.2, 6.4, 5.4, 3.8, 0.8], 0.6, seed=1)
_run = [(_W[k][0] + (_W[k + 1][0] - _W[k][0]) * t, _W[k][1] + (_W[k + 1][1] - _W[k][1]) * t, math.atan2(_W[k + 1][1] - _W[k][1], _W[k + 1][0] - _W[k][0])) for k in range(6) for t in (0.18, 0.52, 0.86)]
STITCHES = S.many([S.stroke([(x - 7.5 * math.sin(a + 0.25), y + 7.5 * math.cos(a + 0.25)), (x + 7.5 * math.sin(a + 0.25), y - 7.5 * math.cos(a + 0.25))], 1.3, 0.2, smooth=False, seed=2 + i % 6) for i, (x, y, a) in enumerate(_run)])
HOLES = S.many([S.ell(x + q * 7.5 * math.sin(a + 0.25), y - q * 7.5 * math.cos(a + 0.25), 1.5, 1.3, 0, 0.2, seed=3 + i % 5) for i, (x, y, a) in enumerate(_run) for q in (-1, 1)])
_KEEP = S.many([S.ell(100, 24, 14, 14)])


SPEC = NaracheSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=gorge,
                   mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
                   rim={}, rock_rim={"south": 9, "west": 8, "east": 6}, gaps=GAPS, fords=FORDS)

#: the one person out on the mesa (tools/build_mulgore_people.py): Ottavin's crew foreman in the yard behind the engine.
#: Every quest giver stays back at Eclipsed Taurajo (docs/mulgore_act3_plan.md).
NPC_POSITIONS = {"na_ledge_foreman": (106, 36),
                 # Act 5: Dr. Osei at the wrecked supply wagon on the march road, until she goes to Eclipsed Taurajo
                 "na_osei": (168, 130)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def _smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def elevation(gx, gy):
    """Height in tiles for the baker's relief light: the mesa at 0, the rock 3 high, the gorge falling to -5, and each
    pit sunk PIT_DEPTH below the mesa, so its wall throws shade across its floor."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    rock = _smooth(-0.6, 2.2, SPEC.fields(gx, gy)["cliff"])
    depth = np.asarray(gorge(gx, gy), float) / 0.45
    pit, _, _ = _pit_parts(gx, gy)
    return 3.0 * rock - 5.0 * _smooth(-0.5, 8.0, depth) - PIT_DEPTH * pit


def satyr_field(P, wp):
    """The pits' walls paint as cracked pit earth (na_pit_cracks), so the riser reads as a wall of earth."""
    gx, gy = P.gx, P.gy
    pit, wall, _ = _pit_parts(gx, gy)
    band = np.clip(pit * (1 - pit) * 4.0, 0, 1)
    return band.astype(np.float32)


def plaza_field(P, wp):
    """Camp Narache's trodden earth (na_camp_earth)."""
    return P.blob(CAMP[0], CAMP[1], 15, 11, 0.6, wp)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {CAVE_DOOR: ("ent_savanna_cave", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("Red Cloud Mesa", 0, 0, 200, 180, None),
    ("The Gorge", 0, 0, 200, 30, None),
    ("The Engine Ledge", 86, 6, 28, 30, None),
    ("The Southern Shelf", 30, 136, 90, 44, None),
    ("The March", 160, 124, 40, 34, None),
    ("Camp Narache", 76, 84, 44, 34, None),
    ("The Hook Orchard", 138, 36, 40, 32, None),
    ("The Spawning Pits", 122, 72, 64, 58, None),
]


SPEC.rock = SPEC.chasm = None
_own_land = elevation
dress_module(globals(), SPEC, rock_h=0.0, sunk=[(WOUND, 1.7), (WOUND.grow(4.0) - WOUND, -0.6), (STITCHES, -1.0), (HOLES, 1.0)], ground=[("raw", ("mulgore/ground/na_pit_membrane.png", 0.95), WOUND, 4.6, 0.7), ("sore", ("mulgore/ground/na_pit_membrane.png", 0.62, 0.8), WOUND.grow(3.2) - WOUND, 1.5, 2.0), ("hole", ("deadwind/ground/dw_root_soil.png", 0.35), HOLES, 5.0, 0.2, True),
             ("bone", ("azshara/ground/az_wet_marble.png", 1.0, 0.35, (1.12, 1.02, 0.84)), STITCHES, 6.0, 0.2, True)])
_drawn = elevation                                        # noqa: F821


def elevation(gx, gy):                                    # noqa: F811
    """The zone's own land with the drawing pressed into it."""
    return _own_land(gx, gy) + _drawn(gx, gy)


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Red Cloud Mesa under the eclipse, where the tauren once trained their young. The camp "
                             "is half a birthing ground now, and the gorge cuts the way north.",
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
    _keep_pits_clear(L)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


#: the places dressed by hand, kept free of the open mesa's scatter: (x, y, rx, ry)
HAND_DRESSED = [(CAMP[0], CAMP[1] + 2, 22, 17), (ORCHARD[0], ORCHARD[1], 16, 14), (LEDGE[0], LEDGE[1] + 14, 16, 14)]


def _keep_pits_clear(L):
    """No scatter on a pit's floor, wall or ramp (the pits are dressed by hand), nor in the camp, the Orchard or
    Ottavin's yard, which have their own."""
    ys, xs = np.mgrid[0:H, 0:W]
    depth, _, _ = _pit_parts(xs + 0.5, ys + 0.5)
    L.free_mask[depth > 0.05] = False
    for (cx, cy, rx, ry) in HAND_DRESSED:
        L.free_mask[((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2 < 1.0] = False


#: the open mesa's scatter, all the Quillboar Ground's own props (MG3 to MG7): reused, not new
SCATTER = {
    "tree":  ([("mu_split_oak", 7), ("mu_tendril_tree", 7), ("mu_sinew_tree", 7), ("mu_bleeding_stump", 4)], "core", 22),
    "scrub": ([("mu_red_grass_tuft", 2), ("mu_black_grass_tuft", 2), ("mu_pod_bush", 3), ("mu_bone_thorn_bush", 3)],
              False, 110),
    "rock":  ([("mu_growth_crack_boulder", 3), ("mu_stained_rocks", 3), ("mu_veined_boulder", 3), ("mu_rib_geode", 3)],
              "core", 28),
    "dead":  ([("mu_strider_skeleton", 3), ("mu_kodo_skull", 3), ("mu_bone_scatter", 3), ("mu_spear_shield", 3)],
              False, 26),
    "warp":  ([("mu_crimson_blister", 3), ("mu_crimson_stalks", 3), ("mu_sinew_roots", 3), ("mu_fungal_stalk", 3),
               ("mu_scab", 3)], False, 26),
}


def sprinkle(L):
    import random
    rnd = random.Random(6003)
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


CHEST_SPOTS = [(40, 96), (70, 60), (124, 146), (182, 96), (60, 140), (140, 46), (150, 90), (118, 76)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


def dress(L):
    N = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=MU, **kw)                     # noqa: E731
    G = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=LM, **kw)                     # noqa: E731
    K = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)                    # noqa: E731

    # ---- the landmarks (MN5) first
    G("na_the_longhouse", 84, 88, 10, solid="core", nudge=2)          # Torvah's longhouse, the camp's north side
    G("na_old_well_great", WELL[0], WELL[1], 6, solid="core", nudge=1)
    G("na_great_pit", 150, 90, 8, solid=False, allow_overlap=True, road_ok=True, nudge=0)   # dressing on the floor
    G("na_orchard_heart", ORCHARD[0], ORCHARD[1] - 4, 10, solid="core", nudge=2)
    G("na_engine_half", LEDGE[0] - 4, LEDGE[1] + 3, 9, solid="core", nudge=1)
    for lm in L.z.landmarks:                 # whole once the army is across (ui/tilemap_renderer._landmark_key)
        if lm["sprite_key"].endswith("na_engine_half.png"):
            lm["after_quest"] = "mq3_across"
            lm["after_sprite"] = LM + "na_engine_bridge.png"

    # ---- Camp Narache (MN2): the ruined longhouses and the young braves' tents ring the yard, the practice ground
    #      south-east of the well. The ring repeats Kyle's ruins rather than asking for more (reuse first).
    for (x, y), n in zip([(74, 98), (110, 90), (76, 112), (118, 100), (68, 88), (100, 82), (90, 120), (120, 110),
                          (64, 104)],
                         ("na_longhouse_wall", "na_collapsed_roof", "na_burnt_tent", "na_broken_tent",
                          "na_collapsed_roof", "na_longhouse_wall", "na_burnt_tent", "na_broken_tent",
                          "na_longhouse_wall")):
        N(n, x, y, 6, solid="core", nudge=3)
    for (x, y) in [(112, 84), (80, 80), (100, 122)]:
        N("na_broken_tent", x, y, 6, solid="core", nudge=3)
    for (x, y), n in zip([(106, 116), (116, 118), (112, 110), (104, 112)],
                         ("na_sparring_ring", "na_burnt_targets", "na_hooked_dummy", "na_spear_rack")):
        N(n, x, y, 4, solid=n != "na_sparring_ring", nudge=3)
    N("na_child_shield", 110, 114, 2, solid=False, nudge=2)
    N("na_defaced_totem", 92, 92, 6, solid="core", nudge=2)
    N("na_chained_spirit_totem", 88, 104, 5, solid="core", nudge=2)
    N("na_dry_trough", 96, 108, 3, solid="core", nudge=2)
    N("na_empty_spit", 90, 112, 3, solid="core", nudge=2)
    N("na_torn_banner", 100, 88, 5, solid="core", nudge=2)
    N("na_chained_door", 84, 96, 3, solid=False, nudge=1)            # the Longhouse's door, chained (Torvah's)
    # half of it is a birthing ground now
    N("na_birthing_frame", 72, 104, 5, solid="core", nudge=3)
    N("na_pod_cluster", 80, 116, 4, solid="core", nudge=3)
    N("na_closed_pod", 70, 92, 3, solid="core", nudge=3)

    # ---- the Spawning Pits (MN3): on the lips and the floors, never on the walls
    N("na_pit_winch", 150, 76, 5, solid="core", nudge=2)              # over the Great Pit's north lip
    N("na_birthing_frame", 162, 84, 5, solid="core", nudge=2)
    N("na_stake_ring", 156, 94, 4, solid=False, allow_overlap=True, road_ok=True, nudge=1)
    N("na_burst_pod", 145, 94, 3, solid=False, allow_overlap=True, road_ok=True, nudge=1)
    N("na_shackle_stake", 160, 102, 4, solid="core", nudge=2)
    N("na_iron_cage", 164, 96, 4, solid="core", nudge=2)
    N("na_chain_pillar", 138, 104, 5, solid="core", nudge=2)
    for (px, py, rf, rl, bear) in PITS[1:]:
        N("na_small_pit", px, py, 3, solid=False, allow_overlap=True, road_ok=True, nudge=0)
        N("na_closed_pod", px + int(rl) + 2, py - 2, 3, solid="core", nudge=2)
        N("na_shackle_stake", px - int(rl) - 2, py + 1, 4, solid="core", nudge=2)
    N("na_chain_heap", 128, 108, 3, solid="core", nudge=2)
    N("na_dark_brazier", 140, 84, 4, solid="core", nudge=2)
    N("na_dark_brazier", 140, 98, 4, solid="core", nudge=2)

    # ---- the Hook Orchard (MN3)
    for (x, y) in [(146, 44), (166, 46), (150, 60), (168, 58), (144, 54), (160, 40)]:
        N("na_hook_tree", x, y, 7, solid="core", nudge=3)
    N("na_great_hook", 172, 52, 6, solid="core", nudge=2)
    N("na_hook_standard", 150, 66, 5, solid="core", nudge=2)
    N("na_mask_post", 140, 62, 4, solid="core", nudge=2)
    N("na_mask_pile", 162, 66, 3, solid="core", nudge=2)
    N("na_candle_ring", 156, 60, 3, solid=False, nudge=2)
    N("na_bone_altar", 166, 40, 4, solid="core", nudge=2)

    # ---- the Engine Ledge (MN4): Ottavin's yard behind the engine
    for (x, y), n in zip([(92, 32), (108, 30), (94, 38), (110, 38), (104, 40), (88, 40)],
                         ("na_scaffold_tower", "na_cable_winch", "na_beam_stack", "na_gear_crate", "na_drafting_table",
                          "na_rope_cart")):
        N(n, x, y, 6 if n == "na_scaffold_tower" else 4, solid="core", nudge=2)
    N("na_half_span", LEDGE[0] + 5, LEDGE[1] + 4, 4, solid="core", nudge=2)
    N("na_engine_core", 96, 44, 4, solid="core", nudge=2)
    N("na_anchor_rope", 108, 30, 3, solid="core", nudge=2)
    N("na_tool_table", 104, 46, 3, solid="core", nudge=2)
    N("na_barrel_brazier", 98, 48, 3, solid="core", nudge=2)
    # the war camp's own kit (MW1), reused: the army's line on the ledge
    K("mw_log_barricade", 88, 46, 4, solid="core", nudge=2)
    K("mw_log_barricade", 114, 44, 4, solid="core", nudge=2)

    # ---- the cave mouth on the Southern Shelf (MN4): what the five leave outside
    N("na_old_backpack", CAVE_DOOR[0] + 5, CAVE_DOOR[1] - 7, 2, solid=False, nudge=2)
    N("na_abandoned_goods", CAVE_DOOR[0] - 6, CAVE_DOOR[1] - 8, 3, solid="core", nudge=2)

    # ---- the open mesa: a few of the Quillboar Ground's pieces, reused (the warp's growth reaches here too)
    M_ = N
    M_("mu_kodo_ribcage", 60, 80, 4, solid="core", nudge=3)
    M_("mu_overturned_cart", 170, 132, 4, solid="core", nudge=3)        # the march: a wagon that came up first
    M_("mu_handprint_marker", 184, 138, 4, solid="core", nudge=3)
    M_("mu_sinew_bone_heap", 50, 120, 4, solid="core", nudge=3)
    M_("mu_fused_column", 128, 140, 4, solid="core", nudge=3)
    M_("mu_slashed_windbreak", 44, 66, 4, solid="core", nudge=3)
    M_("mu_crimson_sac", 76, 130, 3, solid="core", nudge=3)
    for (x, y, h) in [(40, 14, 5), (150, 10, 6), (176, 18, 4), (64, 8, 4)]:
        M_(("mu_floating_earth", "mu_floating_stones", "mu_floating_roots")[(x + y) % 3], x, y, h, solid=False,
           allow_overlap=True, road_ok=True, nudge=0)
    for (x, y) in [(30, 36), (70, 38), (132, 40), (186, 32)]:
        M_(("mu_tilted_slab", "mu_rift_crystal", "mu_fused_kodo", "mu_rift_obelisk")[(x // 2 + y) % 4], x, y, 4,
           solid="core", nudge=4)


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_narache():
    L = build_layout()
    register_baked(L.zone)
    # Across (tools/mulgore_act3_quests.py): the end of the Engine Ledge plays the crossing once, while the quest's open
    from world.cutscenes import register_trigger
    from tools import mulgore_act3_quests as A3
    register_trigger(NAME, A3.ACROSS_CUTSCENE, A3.ACROSS_TILES, during_quest="mq3_across")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + [CAVE_DOOR], npc=list(NPC_POSITIONS.values()))
