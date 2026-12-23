"""
Hand-built The Quillboar Ground (220x160), level 60: Mulgore's first open map under the eclipse (docs/mulgore_brief.md).

Kyle, 30 Nov 2026: the way west out of Eclipsed Taurajo is "the disgusting quillboar area", then Narache. The
quillboar are WARPED BY THE ECLIPSE, still quillboar, grown into flesh-and-thorn horrors and serving no one. The map is
LARGE (about 220x160), and three of old Mulgore's landmarks survive, warped: BRAMBLEBLADE RAVINE, RED ROCKS and
PALEMANE ROCK. It's built for item level 66+, like all of Mulgore.

    The Line ................ the east edge (216,80): out of Eclipsed Taurajo's west gate. Act 1's fights out of the
                              camp are here: Hakan's totem south of the road, Sasha's readings on the chasm's lip.
    The Torn Edge ........... the north: THE CHASM, where the worlds ripped into each other. It cuts the direct road
                              to Bloodhoof, which is why the way is south, through here and Narache. You can see it
                              and walk its lip; you can't go in.
    Red Rocks ............... the north-east, by the chasm: the tauren's burial ground, where the dead don't stay down.
    Palemane Rock ........... the middle north: the great rock, the gnolls' old camp, abandoned to the thorns.
    The Gorefields .......... the middle and south: the quillboar's open warrens.
    Brambleblade Ravine ..... the south-west, cut into the mountains: the quillboar's main den.
    The Narache Road ........ the west edge (4,118): on to Narache (its map comes next).

THE ART: Kyle's Mulgore sheets (docs/mulgore_art_prompts.md, 30 Nov 2026). The ground paints from MG1 and MG2
(MULGORE_SHEET in tools/bake_ashenvale.py); the props are MG3 to MG7 (assets/tiles/mulgore/props), with the war camp's
MW1 kit at the Line, and MG8's nine big landmarks (assets/tiles/mulgore/landmarks).

THE CHASM is the Spec's sea (it paints from the sea, beach and wet-sand slots, apart from the streams), and every tile
of it, the lip included, is impassable (MulgoreSpec.tile_kind).

HARD CONTRACTS (world/portal_manager.py)
  portals  Eclipsed Taurajo (216,80) <-> its west gate (1,40); the Narache road (4,118), linked when Narache is built

THE TUSKS (redrawn 23 Dec 2026). What you'd tell a friend: there's a pair of tusks coming up out of the plain, eighty paces long, one either side, and they're still in whatever they belong to. The
quillboar say it's their mother. Nobody's dug to see.
"""
import math

import numpy as np

from tools.zone_shapes import Shapes, dress_module
from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/mulgore/baked_quillboar_ground"
NAME = "The Quillboar Ground"
W, H = 220, 160
BP = "assets/tiles/barrens/props/"
DP = "assets/tiles/dungeon_props/"
BLD = "assets/buildings/"
FE = "assets/tiles/feralas/props/"
MU = "assets/tiles/mulgore/props/"
LM = "assets/tiles/mulgore/landmarks/"
SKP = "assets/tiles/sky/props/"     # not SKY: the baker reads a module SKY as a sky map

PORTALS = {(216, 80): "Eclipsed Taurajo", (4, 118): "Narache"}
ARRIVALS = [(213, 80), (7, 118)]
START = (210, 82)      # just inside the line: everything must be reachable from here

# ------------------------------------------------------------------ the plan
ROADS = {
    # the war road west, from the camp to Narache
    "line":      ([(216, 80), (200, 81), (184, 85), (164, 89), (144, 92), (124, 95), (104, 99), (84, 103),
                   (64, 108), (44, 112), (24, 116), (4, 118)], 3.2),
    # north from the line to Red Rocks
    "red_rocks": ([(184, 85), (182, 70), (178, 56), (172, 46)], 2.6),
    # out to the chasm's lip, where the Liquidators read the rift
    "lip":       ([(200, 81), (203, 66), (205, 52), (205, 42)], 2.2),
    # north to Palemane Rock
    "palemane":  ([(124, 95), (120, 80), (114, 66), (110, 58)], 2.6),
    # south-west into Brambleblade Ravine: the road IS the ravine, its corridor carved through the massif (a canyon
    # about eight tiles wide between sheer walls), winding to the den chamber at the dead end
    "ravine":    ([(86, 103), (80, 112), (74, 120), (66, 126), (62, 132), (68, 138), (64, 144), (54, 148), (48, 150)],
                  2.2),
    # south from the line to Hakan's totem
    "totem":     ([(200, 81), (198, 94), (194, 106)], 2.0),
}

#: one stream down out of the southern mountains, north across the plains and over the lip into the chasm
RIVERS = [([(150, 160), (148, 140), (142, 120), (138, 100), (134, 80), (130, 60), (126, 40), (124, 26)], 3.0, 1.2)]
FORDS = [(137, 93, 6)]

LAKES = {
    "pools": [(96, 132, 6, 4, 0, 0.6), (166, 120, 5, 3, 0, 1.4)],      # stagnant red pools in the Gorefields
}
DEEP_SHRINK = {"pools": 2.2}


def chasm_edge(gx):
    """The chasm's south edge (y) along the north of the map: it starts in the north-west mountains and runs east to
    the map's edge, widest in the middle, with a bite south toward Palemane Rock."""
    gx = np.asarray(gx, float)
    return (22.0 + 5.0 * np.sin(0.045 * gx + 1.0) + 3.0 * np.sin(0.11 * gx + 2.0)
            + 7.0 * np.exp(-((gx - 104.0) / 14.0) ** 2))


def chasm(gx, gy):
    """The Spec's sea: > 0 inside the chasm. West of x 34 it gives way to the mountains. Scaled by 0.45 so the torn wall
    (the sea's shallow band, its first 3.4 units) runs about eight tiles down from the lip before the depth starts:
    a drop, not a shoreline."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    s = chasm_edge(gx) - gy
    fade = np.clip((gx - 34.0) / 10.0, 0, 1)
    return np.where(fade > 0, 0.45 * (s - (1 - fade) * 30.0), -99.0)


#: the baker paints the sea (its own slots, apart from the stream and pools) from the module's own `sea`
sea = chasm

#: THE DROP (tools/bake_ashenvale.drop_depth, the World Tree's way of showing a long way down): over the chasm the
#: ground fades toward a near-black violet the deeper it goes, the plains' edge throws its shadow north down into it,
#: and the rim darkens where the land falls away. Kyle, 30 Nov 2026, on the first try (a flat purple sea): "wtf".
DROP = {"haze": (20, 9, 28), "fade": 0.64, "sat": 0.4, "shadow": (1.0, -6.0)}


# ---- rock: the mountains along the south and west, red mesas on the plains, the ravine's walls
MESAS = [
    (110, 50, 7, 5, 0.3),                                   # Palemane Rock (the rock itself; its camp at the foot)
    (186, 38, 5, 4, 0), (160, 52, 4, 3, 0.6),               # Red Rocks' sandstone
    (150, 130, 5, 4, 0), (30, 60, 8, 10, 0), (12, 30, 12, 18, 0),       # outcrops; the north-west mountains
    # THE BRAMBLEBLADE MASSIF: the rock the ravine is cut through (Kyle, 30 Nov 2026: "a ravine is not a prop, its a
    # massive gorge you bake into the land"). The ravine road's corridor and the chamber's gap carve the canyon.
    (56, 142, 40, 24, 0.10), (24, 142, 22, 20, 0), (92, 152, 18, 12, 0), (40, 128, 14, 8, 0.2),
    (70, 76, 4, 3, 0.5), (176, 132, 4, 3, 0),
]
RIDGES = [
    ([(196, 116), (210, 112), (219, 110)], 2.4),            # the ridge south of the line, behind Hakan's totem
]
WOODS = []
BELTS = []
CLEARINGS = [(210, 82, 8, 6), (176, 46, 10, 8), (110, 60, 10, 6), (48, 148, 10, 7)]   # the camps (the baker needs some)
GAPS = [
    ("ell", 216, 80, 8, 7), ("ell", 4, 118, 8, 7),
    ("ell", 48, 148, 12, 8),        # the ravine's den chamber, where the Great Bramble grows
    ("ell", 64, 133, 5, 4),         # a pocket at the ravine's bend
]

CORRUPT_PATCHES = [(60, 122, 14, 12), (96, 124, 16, 10), (140, 112, 14, 10)]   # the warrens' filth
BURNED_PATCHES = [(176, 48, 10, 7)]                                            # Red Rocks' pyres
BLUEBELL_PATCHES = [(150, 70, 10, 8), (60, 86, 9, 7), (196, 128, 8, 6)]        # the warp: ground grown into flesh
PAVED_PATCHES = [(176, 46, 5, 4)]                                              # Red Rocks' sacred path
LUSH = 0.8
GRADE = None           # Kyle's own ground (MG1, MG2) is painted for this place already


class MulgoreSpec(E.Spec):
    """The chasm is never walkable, its lip included: the sea's whole extent is rock to the tile grid."""

    def tile_kind(self, gx, gy):
        kind = super().tile_kind(gx, gy)
        kind[np.asarray(chasm(gx, gy)) > -0.6] = 3
        return kind


S = Shapes(W, H, 668)
_T = [(64, 100), (47, 86), (44, 66), (52, 48), (66, 36)]
TUSKS = S.stroke(_T, [10, 9, 7, 4.6, 0.9], 0.35, seed=1) + S.stroke([(166 - x, y + 2) for x, y in _T], [10, 9, 7, 4.6, 0.9], 0.35, seed=2)
GUMS = S.ell(65, 101, 12, 8, 20, 0.8, seed=3) + S.ell(101, 103, 12, 8, -20, 0.8, seed=4)


SPEC = MulgoreSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=chasm,
                   mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
                   rim={}, rock_rim={"south": 7, "west": 6}, gaps=GAPS, fords=FORDS)

#: Sasha's post on the chasm's lip (tools/build_mulgore_people.py)
#: Act 5 (docs/mulgore_act5_plan.md): Kauth at the cave under Palemane Rock, Narm holding his totem at Red Rocks,
#: each until you walk them home
NPC_POSITIONS = {"qg_sasha": (202, 50), "qg_kauth": (111, 55), "qg_narm": (176, 47)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def _smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def elevation(gx, gy):
    """Height in tiles, for the baker's relief light (tools/bake_ashenvale._relief): the plains at 0, the rock (the
    Brambleblade massif, the mesas, the mountains) standing 3 high so the ravine is a slot between walls, and the
    chasm falling away to -5."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    rock = _smooth(-0.6, 2.2, SPEC.fields(gx, gy)["cliff"])
    depth = np.asarray(chasm(gx, gy), float) / 0.45
    return 3.0 * rock - 5.0 * _smooth(-0.5, 8.0, depth)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Gorefields", 0, 0, 220, 160, None),
    ("The Torn Edge", 34, 0, 186, 34, None),
    ("The Line", 186, 56, 34, 70, None),
    ("Red Rocks", 156, 30, 40, 30, None),
    ("Palemane Rock", 92, 36, 38, 30, None),
    ("Brambleblade Ravine", 30, 116, 58, 44, None),
    ("The Narache Road", 0, 96, 34, 40, None),
]


SPEC.rock = SPEC.chasm = None
_own_land = elevation
dress_module(globals(), SPEC, rock_h=0.0, sunk=[(TUSKS, -2.2), (GUMS, 0.8)], ground=[("gum", ("mulgore/ground/mu_burial_earth.png", 0.75), GUMS, 2.0, 1.2), ("tusk", ("azshara/ground/az_wet_marble.png", 0.98, 0.35, (1.12, 1.03, 0.84)), TUSKS, 5.0, 0.3, True)])
_drawn = elevation                                        # noqa: F821


def elevation(gx, gy):                                    # noqa: F811
    """The zone's own land with the drawing pressed into it."""
    return _own_land(gx, gy) + _drawn(gx, gy)


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Mulgore's plains under the eclipse, the grass gone red and the ground grown flesh. The "
                             "quillboar have become something worse, and the dead of Red Rocks won't stay down.",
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
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


#: the plains' scatter, by kind: (name, height, solid). Open grassland, not a forest: a few dead trees, a lot of scrub.
SCATTER = {
    "tree":  ([("mu_split_oak", 7), ("mu_tendril_tree", 7), ("mu_sinew_tree", 7), ("mu_bleeding_stump", 4)], "core", 30),
    "scrub": ([("mu_red_grass_tuft", 2), ("mu_black_grass_tuft", 2), ("mu_pod_bush", 3), ("mu_bone_thorn_bush", 3)],
              False, 120),
    "rock":  ([("mu_flesh_crack_boulder", 3), ("mu_stained_rocks", 3), ("mu_veined_boulder", 3), ("mu_rib_geode", 3)],
              "core", 30),
    "dead":  ([("mu_strider_skeleton", 3), ("mu_kodo_skull", 3), ("mu_bone_scatter", 3), ("mu_spear_shield", 3)],
              False, 26),
    "warp":  ([("mu_crimson_blister", 3), ("mu_crimson_stalks", 3), ("mu_sinew_roots", 3), ("mu_fungal_stalk", 3),
               ("mu_scab", 3)], False, 30),
}
for _k, (_items, _solid, _n) in list(SCATTER.items()):
    SCATTER[_k] = ([(n.replace("mu_flesh_crack_boulder", "mu_growth_crack_boulder"), h) for n, h in _items], _solid, _n)


def sprinkle(L):
    """The plains, sparse: dead trees, scrub, red rock, the old dead and the warp's growths."""
    import random
    rnd = random.Random(6001)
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


CHEST_SPOTS = [
    (192, 120), (150, 40), (96, 66), (60, 96), (40, 140), (120, 140), (170, 104), (24, 100), (140, 60),
]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


def dress(L):
    M = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=MU, **kw)                     # noqa: E731
    K = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)                    # noqa: E731
    G = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=LM, **kw)                     # noqa: E731

    # ---- the nine landmarks (MG8) first, so the smaller pieces fit round them
    G("mu_brambleblade_mouth", 76, 121, 9, solid=False, road_ok=True, nudge=1)   # over the canyon's mouth
    G("mu_great_bramble", 52, 152, 10, solid="core", nudge=2)                    # the ravine's heart
    G("mu_red_rocks_spire", 176, 46, 11, solid="core", nudge=2)
    G("mu_torn_burial_ground", 190, 54, 8, solid="core", nudge=3)
    G("mu_palemane_rock", 110, 54, 12, solid=False, allow_overlap=True, nudge=1)   # stands on the mesa itself
    G("mu_rising_kodo", 136, 74, 8, solid="core", nudge=3)
    G("mu_floating_island", 152, 14, 9, solid=False, allow_overlap=True, road_ok=True, nudge=0)
    G("mu_braves_last_stand", 186, 108, 7, solid=False, nudge=3)                 # Hakan's braves fell round his totem

    # ---- the Line: the war camp's outer posts just past its gate
    K("mw_log_barricade", 206, 74, 4, solid="core", nudge=2)
    K("mw_log_barricade", 206, 90, 4, solid="core", nudge=2)
    K("mw_eclipse_brazier", 210, 76, 4, solid="core", nudge=2)
    K("mw_eclipse_brazier", 210, 87, 4, solid="core", nudge=2)
    M("mu_bloody_marker".replace("bloody", "handprint"), 196, 78, 4, solid="core", nudge=2)
    # Hakan's totem (Act 1): the braves' war totem the quillboar defiled. The cleansed one (mu_hakan_totem_raised)
    # replaces it once the quest is done.
    M("mu_hakan_totem_defiled", 194, 102, 6, solid="core", nudge=2)
    for lm in L.z.landmarks:                 # cleansed by The Braves' Totem (ui/tilemap_renderer._landmark_key)
        if lm["sprite_key"].endswith("mu_hakan_totem_defiled.png"):
            lm["after_quest"] = "mq_the_braves_totem"
            lm["after_sprite"] = MU + "mu_hakan_totem_raised.png"
    M("mu_slashed_drum", 200, 106, 3, solid="core", nudge=3)
    # Sasha's readings (Act 1): the Liquidators' post on the chasm's lip, and what the rip left there
    K("mw_rift_instruments", 205, 46, 3, solid="core", nudge=3)
    K("mw_sandbag_wall", 200, 47, 3, solid="core", nudge=3)
    M("mu_rift_crystal", 211, 44, 3, solid="core", nudge=3)
    M("mu_leaking_boulder", 196, 42, 3, solid="core", nudge=3)
    # ---- the Torn Edge: ground floating loose over the chasm, and what the rip left along its lip
    for (x, y, h) in [(70, 14, 5), (128, 8, 6), (170, 16, 5), (92, 20, 4), (150, 12, 4), (200, 14, 5)]:
        M(rnd_pick(("mu_floating_earth", "mu_floating_stones", "mu_floating_roots"), x, y), x, y, h, solid=False,
          allow_overlap=True, road_ok=True, nudge=0)
    for (x, y) in [(60, 36), (84, 30), (140, 34), (166, 28), (188, 30)]:
        M(rnd_pick(("mu_tilted_slab", "mu_falling_tree", "mu_rift_crystal", "mu_fused_kodo", "mu_rift_obelisk"), x, y),
          x, y, 4, solid="core", nudge=4)
    M("mu_split_tent", 134, 40, 4, solid="core", nudge=4)
    # ---- Red Rocks: torn scaffolds, open graves, the sacred stones
    for (x, y), n in zip([(168, 42), (180, 40), (186, 50), (164, 52)],
                         ("mu_rr_scaffold_torn", "mu_rr_scaffold", "mu_rr_chief_scaffold", "mu_rr_scaffold_slipping")):
        M(n, x, y, 5, solid="core", nudge=3)
    for (x, y), n in zip([(172, 50), (160, 44), (178, 56), (190, 44)],
                         ("mu_rr_mound_open", "mu_rr_grave_pit", "mu_rr_grave_clawed", "mu_rr_cairn_pulled")):
        M(n, x, y, 4, solid="core", nudge=3)
    M("mu_rr_sacred_arch", 176, 60, 5, solid=False, road_ok=True, nudge=2)
    M("mu_rr_standing_stone", 170, 36, 5, solid="core", nudge=3)
    M("mu_rr_spirit_totem", 184, 34, 5, solid="core", nudge=3)
    M("mu_rr_offering_ring", 170, 52, 3, solid=False, nudge=3)
    M("mu_rr_pyre_trail", 158, 36, 4, solid="core", nudge=3)
    M("mu_rr_bier_clawed", 192, 54, 3, solid="core", nudge=3)
    M("mu_rr_fallen_totem", 164, 60, 3, solid="core", nudge=3)
    # ---- Palemane Rock: the gnolls' camp at the rock's foot, overrun (the camp on top is the landmark's own)
    for (x, y), n in zip([(104, 60), (118, 60), (98, 52), (112, 64), (122, 54), (100, 66), (108, 70), (126, 64)],
                         ("mu_pm_gnoll_hut", "mu_pm_torn_tent", "mu_pm_gnoll_lookout", "mu_pm_gnoll_totem",
                          "mu_pm_bramble_palisade", "mu_pm_cold_fire", "mu_pm_weapon_heap", "mu_pm_flag_stake")):
        M(n, x, y, 4 if "fire" in n or "heap" in n else 5, solid="core", nudge=3)
    M("mu_pm_gnoll_bones", 114, 72, 3, solid=False, nudge=3)
    M("mu_pm_snare", 92, 62, 3, solid=False, nudge=3)
    # ---- the Gorefields: the quillboar's open warrens
    for w, (cx, cy) in enumerate([(96, 124), (154, 108), (166, 134), (116, 140)]):
        homes = ("mu_qb_hut", "mu_qb_longhouse", "mu_qb_hut", "mu_qb_lean_to")
        for k in range(4):
            a = math.radians(45 + 90 * k)
            M(homes[(k + w) % 4], int(cx + 7 * math.cos(a)), int(cy + 5 * math.sin(a)), 5, solid="core", nudge=3)
        M("mu_qb_spit", cx, cy, 3, solid=False, nudge=2)
        M("mu_qb_wall", cx - 3, cy - 8, 4, solid="core", nudge=3)
        M("mu_qb_wall", cx + 4, cy - 8, 4, solid="core", nudge=3)
        M(("mu_qb_skull_totem", "mu_qb_banner", "mu_qb_hide_rack", "mu_qb_lookout")[w], cx + 10, cy - 2, 5,
          solid="core", nudge=3)
        M(("mu_qb_bone_heap", "mu_qb_slop_trough", "mu_qb_chopping_stump", "mu_qb_bone_cage")[w], cx - 10, cy + 1, 3,
          solid="core", nudge=3)
        M(("mu_qb_egg_nest", "mu_qb_crimson_pod", "mu_qb_pen", "mu_qb_ritual_slab")[w], cx, cy + 9, 4,
          solid="core", nudge=6)
    # ---- Brambleblade Ravine: barricades either side of the mouth, the chieftain's den under the Great Bramble
    M("mu_qb_barricade", 84, 114, 4, solid="core", nudge=2)
    M("mu_qb_barricade", 70, 113, 4, solid="core", nudge=2)
    M("mu_qb_chieftain_den", 60, 150, 6, solid="core", nudge=3)
    for (x, y), n in zip([(44, 144), (60, 144), (42, 154), (62, 154), (52, 142)],
                         ("mu_qb_hut", "mu_qb_longhouse", "mu_qb_lean_to", "mu_qb_hut", "mu_qb_skull_totem")):
        M(n, x, y, 5, solid="core", nudge=3)
    M("mu_qb_wall_corner", 40, 138, 4, solid="core", nudge=2)
    M("mu_qb_wall_corner", 64, 138, 4, solid="core", nudge=2)
    M("mu_hung_carcass".replace("hung_carcass", "bone_heap_tree"), 70, 122, 5, solid="core", nudge=3)
    # ---- the open plain: what rose, and what's growing
    M("mu_kodo_regrowing", 100, 84, 5, solid="core", nudge=3)
    M("mu_kodo_ribcage", 80, 84, 4, solid="core", nudge=3)
    M("mu_sinew_bone_heap", 150, 66, 4, solid="core", nudge=3)
    M("mu_orb_growth", 152, 72, 3, solid="core", nudge=3)
    M("mu_crimson_sac", 62, 88, 3, solid="core", nudge=3)
    M("mu_bone_thorn_ring", 196, 130, 4, solid="core", nudge=3)
    M("mu_fused_column", 58, 84, 4, solid="core", nudge=3)
    M("mu_burst_sac", 194, 126, 3, solid="core", nudge=3)
    M("mu_boar_skull_spike", 86, 100, 4, solid="core", nudge=3)
    M("mu_boar_skull_spike", 78, 108, 4, solid="core", nudge=3)
    M("mu_hide_frame", 142, 100, 4, solid="core", nudge=3)
    M("mu_torn_hide_heap", 126, 120, 3, solid=False, nudge=3)
    M("mu_fungal_rot", 108, 112, 3, solid=False, nudge=3)
    M("mu_overturned_cart", 64, 106, 4, solid="core", nudge=3)          # the road west, a caravan that didn't make it
    M("mu_slashed_windbreak", 30, 110, 4, solid="core", nudge=3)
    M("mu_growth_spire", 30, 96, 5, solid="core", nudge=3)
    M("mu_handprint_marker", 14, 112, 4, solid="core", nudge=3)         # the waymarker at the edge of the known


def rnd_pick(options, x, y):
    return options[(x * 7349 + y * 1931) % len(options)]


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_quillboar_ground():
    L = build_layout()
    register_baked(L.zone)
    # Act 2's lookout over the chasm (tools/mulgore_act2_quests.py): Keiko's ledge plays its cutscene once
    from world.cutscenes import register_trigger
    from tools import mulgore_act2_quests as A2
    register_trigger(NAME, A2.LOOKOUT_CUTSCENE, A2.LOOKOUT_TILES, during_quest="mq2_the_lookout")
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
