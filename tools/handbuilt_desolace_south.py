"""
Hand-built Desolace South (210x170), levels 37-40: THE SUNKEN COVEN (claude/desolace_brief.md).

Kyle, 20 Dec 2026: "Let's see if you can make desolace not boring". Death Valley is the lowest, hottest ground on Earth,
and the demons sank Mannoroc Coven into the bottom of that basin: a ring of cliffs round a pit of fel salt, heat
shimmer, and green light coming up out of the floor. North-east the graft's salt flats turn to a mirror wherever the
brine lies. Up the ravine in the north-west the Maraudine guard Maraudon's door, and the Earthborn who came through with
Death Valley run an aid camp on the coast and named it after the lowest place back home.

    The road in .......... north edge (106,2): down from Desolace Middle
    Maraudon's Ravine .... the north-west: a narrow cut between two ridges up to Maraudon's door (36,34)
    The Valley of Spears . (56,84): the Maraudine camp below the ravine
    The Mirror Flats ..... the north-east (170,52): salt flats and brine mirrors, salt pinnacles
    The Coven Rim ........ round the basin's north side, the Hollow of Masks (150,84) going down under it
    Mannoroc Coven ....... the middle (132,118): the sunken basin, the satyrs and the bound demons
    Badwater Camp ........ (62,128): the aid camp on the coast, safe
    The Grey Strand ...... the west coast
    The Feralas Road ..... the south-east, down to the south edge (155,168) and the Twin Colossals

ART: Kyle's DS1 ground and DS2 props (claude/desolace_art_prompts.md); everything else is reused (Kyle, 20 Dec 2026: "use
existing for what we can before going for new art too"): Felwood's and the Burning Blade's demon kit for the Coven, the
crystal rift for Maraudon's door, the fel obsidian mouth for the Hollow, Mojache tents and Stranglethorn's spear racks
for the Maraudine.

HARD CONTRACTS (world/portal_manager.py)
  (106, 2)   <-> Desolace Middle       its south road (106,177)
  (155, 168) <-> The Twin Colossals    its new north road (60,2)
  (36, 34)   <-> Maraudon              (later, the dungeon)
  (150, 84)  <-> The Hollow of Masks   (later, the cave)
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_central_barrens import _gauss
from world.chunk_paths import exists as _chunk_exists  # noqa: E402

BAKED_DIR = "assets/tiles/desolace/baked_south"
NAME = "Desolace South"
W, H = 210, 170
DW = "assets/tiles/deadwind/props/"
SN = "assets/tiles/southern_needles/props/"
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"
DS = "assets/tiles/desolace/props/"
DP = "assets/tiles/dungeon_props/"
ASP = "assets/tiles/aspen/props/"

DOORS = {(106, 2): ("Desolace Middle", (106, 5)), (155, 168): ("The Twin Colossals", (155, 165)),
         (36, 34): ("Maraudon", (36, 37)), (150, 84): ("The Hollow of Masks", (150, 87))}
BUILT = {"Desolace Middle", "The Twin Colossals", "The Hollow of Masks", "Maraudon"}
PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest in BUILT}
ARRIVALS = [a for xy, (dest, a) in DOORS.items() if dest in BUILT]
LATER_PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest not in BUILT}
START = (106, 6)


def coast_x(gy):
    """The grey sea down the west side, with Badwater's cove."""
    gy = np.asarray(gy, float)
    return (12.0 + 2.4 * np.sin(0.09 * gy + 0.3) + 1.2 * np.sin(0.29 * gy + 1.6)
            + 7.0 * _gauss(gy, 128, 9) + 3.0 * _gauss(gy, 70, 12))


def sea(gx, gy):
    gx = np.asarray(gx, float)
    return coast_x(gy) - gx


ROADS = {
    # the sunken road: down from Middle, round the Coven's west rim, on south-east to Feralas
    "sunken":   ([(106, 2), (104, 20), (98, 40), (92, 62), (94, 84), (92, 108), (100, 132), (124, 148),
                  (146, 158), (155, 168)], 3.2),
    # up the ravine to Maraudon's door
    "ravine":   ([(98, 40), (76, 40), (56, 38), (36, 37)], 2.6),
    # down off the ravine road to the Valley of Spears
    "spears":   ([(76, 40), (68, 60), (58, 78)], 2.4),
    # west to Badwater Camp on the coast
    "badwater": ([(92, 108), (76, 118), (62, 126)], 2.6),
    # down into the Coven
    "coven":    ([(100, 132), (114, 126), (126, 120)], 2.4),
    # north-east to the Mirror Flats
    "mirror":   ([(104, 20), (128, 30), (154, 42), (170, 50)], 2.4),
    # off the flats road down to the Hollow of Masks on the rim
    "hollow":   ([(154, 42), (156, 62), (150, 86)], 2.0),
}

RIVERS = []
FORDS = []
#: Badwater's spring, and the Maraudine's in the Valley of Spears
LAKES = {"spring": [(50, 132, 4, 3, 0.4, 0.5), (46, 88, 4, 3, 0.2, 1.4)]}
DEEP_SHRINK = {"spring": 2.6}

MESAS = [
    (20, 20, 10, 8, 0), (130, 12, 12, 6, 0), (196, 20, 9, 12, 0), (120, 66, 6, 4, 0), (188, 98, 8, 10, 0),
    (76, 150, 10, 6, 0), (30, 104, 6, 5, 0), (196, 150, 8, 10, 0), (112, 164, 8, 4, 0), (70, 96, 4, 4, 0),
]
RIDGES = [
    # MARAUDON'S RAVINE: two ridges either side of the road up to the door
    ([(86, 31), (66, 29), (48, 28), (28, 26)], 4.2),
    ([(86, 50), (68, 48), (50, 47), (28, 45)], 4.2),
    # MANNOROC COVEN: the basin's ring of cliffs, open on the west (the road down) and the north (the Hollow)
    ([(104, 106), (108, 96), (122, 91), (140, 93)], 3.8),
    ([(160, 94), (168, 104), (170, 118), (166, 134)], 4.0),
    ([(160, 142), (144, 146), (128, 144), (110, 138)], 3.8),
    # the Mirror Flats' south lip
    ([(150, 72), (166, 76), (184, 74)], 2.2),
]
WOODS = []
BELTS = []

CLEARINGS = [(132, 118, 24, 17), (56, 84, 11, 8), (62, 126, 11, 8), (172, 50, 24, 14), (40, 36, 8, 6),
             (150, 84, 6, 5), (106, 6, 6, 5), (155, 164, 6, 5)]
#: no badland gold here
BLUEBELL_PATCHES = []
#: bone dust under the Coven's altars
CORRUPT_PATCHES = [(126, 116, 6, 4)]
#: the Coven's fel-scorched floor
BURNED_PATCHES = [(132, 118, 20, 14), (150, 84, 5, 4)]
PAVED_PATCHES = [(132, 118, 6, 4)]
LUSH = 0.0

GAPS = [
    ("ell", 106, 3, 6, 5), ("ell", 155, 167, 6, 5), ("ell", 36, 36, 5, 4), ("ell", 150, 86, 4, 4),
    ("ell", 132, 118, 22, 15), ("ell", 56, 84, 10, 7), ("ell", 62, 126, 10, 7), ("ell", 172, 50, 22, 12),
    ("ell", 60, 38, 22, 4),         # the ravine's floor stays open between its ridges
]


SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={"north": 5, "east": 6, "south": 5}, gaps=GAPS, fords=FORDS, thicket=None)


def plaza_field(P, wp):
    """The Coven's old altar floor."""
    return P.blob(132, 118, 5, 3, 0.6, wp)


def satyr_field(P, wp):
    """Trodden ground: the Maraudine's camp and Badwater."""
    return np.maximum(P.blob(56, 84, 9, 6, 0.6, wp), P.blob(62, 126, 8, 6, 0.6, wp))


_DSG = "assets/tiles/desolace/ground/"


def _g(name):
    return (_DSG + name + ".png", 0.5, None, None)


EXTRA_MATERIALS = {
    "ds_warm":     ("ds_ash_warm", _g("ds_ash_warm")),
    "ds_pale":     ("ds_ash_pale2", _g("ds_ash_pale")),
    "ds_crack":    ("ds_ash_cracked2", _g("ds_ash_cracked")),
    "ds_sage":     ("ds_sagebrush", _g("ds_sagebrush")),
    "ds_yellow":   ("ds_yellow_grass", _g("ds_yellow_grass")),
    "ds_pave":     ("ds_desert_pavement", _g("ds_desert_pavement")),
    "ds_hooves":   ("ds_hoof_trampled2", _g("ds_hoof_trampled")),
    "ds_fel":      ("ds_fel_basin2", _g("ds_fel_basin")),
    "ds_felsalt":  ("ds_fel_salt", _g("ds_fel_salt")),
    "ds_borax":    ("ds_borax_crust", _g("ds_borax_crust")),
    "ds_smud":     ("ds_salt_mud", _g("ds_salt_mud")),
    "ds_mirror":   ("ds_mirror_flat", _g("ds_mirror_flat")),
    "ds_mpools":   ("ds_mirror_pools", _g("ds_mirror_pools")),
    "ds_scliff":   ("ds_salt_cliff", _g("ds_salt_cliff")),
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P.gx, P.gy
    off_road = smoothstep(-0.6, -2.4, road_dist(gx, gy))
    land = 1.0 - smoothstep(-6.0, -2.0, sea(gx, gy))
    k = off_road * land

    def patches(scale, key, lo, hi):
        return smoothstep(lo, hi, P.noise(scale, key, octaves=3))

    def ell(cx, cy, rx, ry):
        return 1.0 - smoothstep(0.75, 1.05, np.hypot((gx - cx) / rx, (gy - cy) / ry))

    def rough(cx, cy, rx, ry, key, amt=0.45):
        warp = amt * (P.noise(7, key, octaves=3) - 0.5) + 0.25 * amt * (P.noise(2.5, key + "f", octaves=2) - 0.5)
        return 1.0 - smoothstep(0.70, 1.0, np.hypot((gx - cx) / rx, (gy - cy) / ry) + warp)

    coven = rough(132, 118, 30, 22, "dsc_cv")
    coven_core = rough(132, 118, 18, 12, "dsc_cc", 0.6)
    flats = np.maximum(rough(172, 50, 30, 18, "dsc_mf"), 0.8 * rough(190, 34, 12, 9, "dsc_mf2"))
    flats_core = rough(174, 50, 20, 11, "dsc_mfc", 0.7)
    special = np.maximum(coven, flats)
    waste = 1.0 - special
    springs = np.maximum(ell(50, 132, 9, 6), ell(46, 88, 8, 6))
    camps = np.maximum(ell(56, 84, 12, 9), ell(62, 126, 11, 8))
    rim = np.maximum(ell(150, 84, 9, 7), (rough(132, 118, 38, 28, "dsc_rim") - coven).clip(0, 1))
    return {
        "ds_warm":   (2.0 * patches(26, "dsc_warm", 0.48, 0.60) * waste * k - 0.55).astype(np.float32),
        "ds_pale":   (2.0 * patches(22, "dsc_pale", 0.58, 0.70) * waste * k - 0.55).astype(np.float32),
        "ds_crack":  (2.0 * patches(14, "dsc_crack", 0.58, 0.70) * waste * k - 0.55).astype(np.float32),
        "ds_sage":   (2.0 * patches(11, "dsc_sage", 0.66, 0.77) * waste * k - 0.55).astype(np.float32),
        "ds_pave":   (2.0 * patches(18, "dsc_pave", 0.62, 0.74) * waste * k - 0.55).astype(np.float32),
        "ds_yellow": (1.50 * springs * patches(5, "dsc_yel", 0.35, 0.55) * k - 0.50).astype(np.float32),
        "ds_hooves": (1.55 * camps * k - 0.50).astype(np.float32),
        # the Coven: fel-scorched ground round the rim, fel salt in the pit, green light in the cracks
        "ds_fel":    (1.9 * np.maximum(rim * 0.8, coven - coven_core).clip(0, 1) * patches(6, "dsc_fe", 0.30, 0.55)
                      * k - 0.40).astype(np.float32),
        "ds_felsalt": (2.2 * coven_core * land - 0.35).astype(np.float32),
        # the Mirror Flats: white crust, salt mud at the edge, mirrors and pools at the heart
        "ds_borax":  (1.8 * flats * land - 0.40).astype(np.float32),
        "ds_smud":   (1.6 * (flats - flats_core).clip(0, 1) * patches(6, "dsc_sm", 0.35, 0.60) * land
                      - 0.30).astype(np.float32),
        "ds_mirror": (2.3 * flats_core * patches(9, "dsc_mr", 0.40, 0.62) * land - 0.40).astype(np.float32),
        "ds_mpools": (2.3 * flats_core * patches(6, "dsc_mp", 0.64, 0.76) * land - 0.40).astype(np.float32),
        # the flats' lip is salt; every other wall stays grey
        "ds_scliff": (np.maximum(S["cliff_a"], S["cliff_d"]) + 0.6 * ell(172, 60, 40, 26)
                      - 0.6 * (1 - ell(172, 60, 40, 26))).astype(np.float32),
    }


#: the people out on this map (tools/build_desolace_people.py): Badwater Camp
NPC_POSITIONS = {
    "dsth_aid_keeper": (58, 122),       # an Unclaimed healer who keeps the camp
    "dsth_geologist": (70, 124),        # an Earthborn geologist reading the Mirror Flats
    "dsth_ghost_walker": (64, 134),     # a Ghost Walker who watches the Coven
    "dsth_coven_scout": (78, 116),      # an Orgrimmar scout counting the demons
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(36, 34): ("ent_door_crystal_rift", 9, 8), (150, 84): ("ent_fel_obsidian_cave", 8, 6)}

SUBZONES = [
    ("The Sunken Waste", 0, 0, 210, 170, "Desolace South"),
    ("The Grey Strand", 0, 60, 30, 110, None),
    ("The Valley of Spears", 36, 66, 40, 34, None),
    ("Maraudon's Ravine", 20, 18, 70, 36, None),
    ("The Mirror Flats", 140, 26, 70, 46, None),
    ("The Coven Rim", 104, 74, 70, 22, None),
    ("Mannoroc Coven", 106, 96, 62, 48, None),
    ("Badwater Camp", 46, 114, 36, 26, None),
    ("The Feralas Road", 120, 144, 90, 26, None),
]

TREES = {
    "big":   [(DS + "ds_dead_mesquite.png", 6), (DW + "dw_dead_tree.png", 5)],
    "mid":   [(DS + "ds_dead_mesquite.png", 5), (DS + "ds_creosote.png", 4), (DS + "ds_desert_holly.png", 3)],
    "small": [(DS + "ds_creosote.png", 3), (SN + "sn_dead_shrub.png", 3), (DS + "ds_desert_holly.png", 2)],
    "woods": [(DW + "dw_dead_tree.png", 6)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The ground falls away to the south, down into a pit of green-lit salt where the "
                             "demons sank their Coven. Up the ravine the centaur guard a door, and on the coast "
                             "the Earthborn keep a camp for whoever crawls out.",
                             "Kalimdor - Desolace", PORTALS, ARRIVALS, NPC_POSITIONS)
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
    E.scatter_trees(L, TREES, seed=8301, spacing=10.5, grove_keep=0.2)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


NO_TREES = [(132, 118, 26, 19), (56, 84, 12, 9), (62, 126, 12, 9), (172, 50, 26, 16), (40, 36, 9, 7),
            (150, 84, 7, 6), (106, 6, 6, 6), (155, 162, 6, 6), (60, 38, 26, 6)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Ground clutter: grey stones and a few bones. Less is more."""
    import random
    rnd = random.Random(8303)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"stones": 0, "bones": 0, "split": 0, "skull": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["stones"] < 16 and r < 0.012:
            n["stones"] += bool(L.prop("asp_boulder", x, y, 2, path_dir=ASP, solid=False, nudge=0))
        elif n["bones"] < 8 and r < 0.020:
            n["bones"] += bool(L.prop("sn_rib_bones", x, y, 3, path_dir=SN, solid=False, nudge=0))
        elif n["split"] < 10 and r < 0.028:
            n["split"] += bool(L.prop("asp_boulder_split", x, y, 2, path_dir=ASP, solid=False, nudge=0))
        elif n["skull"] < 4 and r < 0.031:
            n["skull"] += bool(L.prop("sn_kodo_skull", x, y, 3, path_dir=SN, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (14, 14), (60, 16), (186, 14), (204, 70), (140, 66), (180, 110), (120, 108), (24, 80), (40, 156),
    (90, 150), (186, 140), (204, 160), (84, 90),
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
    P = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DS, **kw)       # noqa: E731
    D = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DW, **kw)       # noqa: E731
    S = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=SN, **kw)       # noqa: E731
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)       # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)      # noqa: E731
    G = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DP, **kw)       # noqa: E731

    def any_(name, x, y, h, **kw):
        """A prop from wherever the town kit finds it (Stranglethorn's spear racks, Felwood's demon kit)."""
        from tools.ashenvale_town_kit import INDEX
        return L.prop(name, x, y, h, path_dir=INDEX[name], **kw)

    # ---- the roads in and out
    C("ent_gate_kodo_tusks", 106, 6, 7, solid=False, road_ok=True)
    C("ent_gate_kodo_tusks", 155, 164, 7, solid=False, road_ok=True)
    P("ds_watch_post", 112, 12, 6, solid="core", nudge=8)
    # ---- Maraudon's Ravine: cairns up the cut, the Maraudine's stakes at the door
    P("ds_spirit_cairn", 70, 40, 4, solid="core", nudge=4)
    P("ds_spirit_cairn", 52, 36, 4, solid="core", nudge=4)
    P("ds_magram_stakes", 44, 32, 4, solid="core", nudge=4)
    P("ds_magram_stakes", 44, 42, 4, solid="core", nudge=4)
    P("ds_gelkis_totem", 30, 40, 6, solid="core", nudge=4)
    # ---- the Valley of Spears: the Maraudine's camp, spears racked everywhere
    B("moj_tent_medium", 50, 78, 6, solid="core", nudge=8)
    B("moj_tent_small", 64, 88, 5, solid="core", nudge=8)
    B("moj_tent_small", 44, 92, 5, solid="core", nudge=8)
    any_("stv_troll_spear_rack", 58, 76, 4, solid="core", nudge=8)
    any_("stv_troll_spear_rack", 62, 92, 4, solid="core", nudge=8)
    P("ds_gelkis_stones", 56, 84, 5, solid="core", nudge=8)
    P("ds_gelkis_drum", 66, 80, 4, solid="core", nudge=8)
    # ---- the Mirror Flats: salt pinnacles standing in the mirrors
    for (x, y, h) in ((160, 42, 6), (182, 46, 7), (170, 58, 5), (192, 38, 6), (156, 56, 4), (186, 60, 5),
                      (176, 36, 4)):
        P("ds_salt_pinnacles", x, y, h, solid="core")
    P("ds_kodo_skull_giant", 168, 48, 4, solid="core")
    # ---- the Coven Rim: the Hollow's mouth, fel braziers on the lip
    G("bbc_fel_brazier", 144, 88, 4, solid="core")
    G("bbc_fel_brazier", 156, 88, 4, solid="core")
    G("bbc_banner", 112, 100, 5, solid="core")
    # ---- Mannoroc Coven: the satyrs' summoning ring, pylons, bonfires, cages and the bound
    G("bbc_summon_circle", 132, 118, 6, solid=False)
    G("bbc_fel_pylon", 120, 110, 6, solid="core")
    G("bbc_fel_pylon", 146, 112, 6, solid="core")
    G("bbc_fel_pylon", 134, 132, 6, solid="core")
    G("bbc_fel_bonfire", 124, 124, 3, solid="core")
    G("bbc_fel_bonfire", 142, 124, 3, solid="core")
    G("bbc_cage", 150, 120, 4, solid="core")
    G("bbc_cage", 116, 120, 4, solid="core")
    G("bbc_skull_pile", 138, 108, 3, solid="core")
    G("bbc_tent", 118, 132, 6, solid="core")
    G("bbc_tent", 152, 130, 6, solid="core")
    G("bbc_fel_barrels", 144, 136, 3, solid="core")
    G("bbc_fel_brazier", 128, 106, 4, solid="core")
    # ---- Badwater Camp: the Earthborn's aid camp on the coast, round its spring
    S("sn_hide_tent", 54, 118, 5, solid="core", nudge=8)
    P("ds_unclaimed_tent", 74, 130, 6, solid="core", nudge=8)
    S("sn_hide_tent", 66, 138, 5, solid="core", nudge=8)
    P("ds_water_trough", 56, 130, 3, solid="core", nudge=8)
    P("ds_jars_baskets", 70, 118, 3, solid="core", nudge=8)
    P("ds_watch_post", 80, 124, 6, solid="core", nudge=8)
    S("sn_cook_fire", 64, 126, 3, solid="core", nudge=8)
    P("ds_earthmother_shrine", 60, 116, 4, solid="core", nudge=8)
    # ---- the Feralas Road: Joshua trees where the graft meets the south, a cairn at the turn
    P("ds_joshua_tall", 138, 156, 6, solid="core")
    P("ds_joshua_stand", 170, 152, 6, solid="core")
    P("ds_joshua_short", 128, 160, 4, solid="core")
    D("dw_warning_cairn", 118, 146, 4, solid="core")
    # ---- the Grey Strand: wreck timber on the shingle
    S("sn_kodo_skull", 22, 72, 3, solid="core")
    P("ds_kodo_spine", 20, 150, 4, solid="core")


def register_baked(zone):
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_desolace_south():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
