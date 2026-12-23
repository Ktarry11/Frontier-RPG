"""
Hand-built Desolace South (210x170), levels 37-40: THE SUNKEN COVEN (claude/desolace_brief.md).
Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

THE STONES ARE WALKING. Death Valley has a dry lake where the boulders move by themselves and leave a track in the mud, and nobody ever sees
one go. That came through too. The demons sank Mannoroc Coven in the lowest ground there was, and now every loose stone for a mile is dragging
itself toward it. You can see how far each one's come by the line behind it, and none of them has turned back.

    The road in .......... north edge (106,2): down from Desolace Middle
    Maraudon's Ravine .... the north-west: a narrow cut between two ridges up to Maraudon's door (36,34)
    The Valley of Spears . (56,84): the Maraudine camp below the ravine
    The Mirror Flats ..... the north-east (170,52): salt flats and brine mirrors, salt pinnacles
    The Coven Rim ........ round the basin's north side, the Hollow of Masks (150,84) going down under it
    Mannoroc Coven ....... the middle (132,118): the sunken basin, the satyrs and the bound demons
    Badwater Camp ........ (62,128): the aid camp on the coast, safe
    The Grey Strand ...... the west coast
    The Feralas Road ..... the south-east, down to the south edge (155,168) and the Twin Colossals

HARD CONTRACTS (world/portal_manager.py): (106,2) Desolace Middle, (155,168) the Twin Colossals, (36,34) Maraudon, (150,84) the Hollow of Masks.
The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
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
    "sunken":   ([(106, 2), (104, 20), (98, 40), (90, 62), (86, 84), (86, 108), (94, 132), (116, 152), (140, 158), (155, 168)], 3.2),
    # up the ravine to Maraudon's door
    "ravine":   ([(98, 40), (76, 40), (56, 39), (36, 37)], 2.6),
    # down off the ravine road to the Valley of Spears
    "spears":   ([(76, 40), (68, 60), (58, 78)], 2.4),
    # west to Badwater Camp on the coast
    "badwater": ([(86, 108), (74, 118), (62, 126)], 2.6),
    # down into the Coven
    "coven":    ([(90, 122), (102, 122), (114, 120), (126, 119)], 2.4),
    # north-east to the Mirror Flats
    "mirror":   ([(104, 20), (128, 30), (154, 42), (170, 50)], 2.4),
    # off the flats road down to the Hollow of Masks on the rim
    "hollow":   ([(154, 42), (158, 62), (150, 88)], 2.0),
}
RIVERS, FORDS, WOODS, BELTS = [], [], [], []
#: Badwater's spring, and the Maraudine's in the Valley of Spears
LAKES = {"spring": [(50, 132, 4, 3, 0.4, 0.5), (46, 88, 4, 3, 0.2, 1.4)]}
DEEP_SHRINK = {"spring": 2.6}
S = Shapes(W, H, seed=37)
COVEN = (132, 119)
PIT = S.ell(*COVEN, 27, 19, 0, 1.4, seed=1)
STEP = S.ell(*COVEN, 17, 11.5, 0, 0.9, seed=2)
LIP = S.ring(*COVEN, 29.5, 3.6, 0.9, seed=3, squash=0.72) - S.many([S.stroke([(96, 122), (120, 119)], 9, smooth=False), S.stroke([COVEN, (172, 140)], 8, smooth=False),
                                                                S.stroke([COVEN, (150, 90)], 8, smooth=False), S.stroke([COVEN, (116, 152)], 7, smooth=False)])
#: (where it's got to, where it set out from, how far its path bends)
_STONES = ('asp_boulder', 'asp_boulder_lichen', 'asp_boulder_split')
WALKERS = [((84, 74), (44, 58), 6), ((116, 88), (92, 26), -8), ((130, 88), (128, 38), 6), ((140, 90), (158, 28), 7), ((168, 100), (198, 60), -8), ((172, 112), (204, 96), 5),
           ((174, 126), (204, 134), -5), ((166, 142), (196, 160), 6), ((148, 146), (172, 164), -4), ((124, 146), (112, 164), 5), ((106, 142), (74, 160), 7), ((92, 118), (56, 108), -5),
           ((98, 98), (62, 72), -7), ((104, 90), (76, 46), 8), ((158, 92), (186, 42), -6), ((180, 106), (206, 82), 4), ((100, 134), (60, 146), -6), ((78, 96), (38, 100), 5),
           ((136, 150), (132, 164), 3), ((158, 134), (184, 146), 4), ((122, 80), (112, 50), 4), ((176, 86), (200, 40), 7), ((112, 104), (98, 84), 2), ((150, 100), (164, 78), -2)]


def _track(to, frm, bend):
    (x1, y1), (x0, y0) = to, frm
    n = np.hypot(x1 - x0, y1 - y0)
    px, py = -(y1 - y0) / n, (x1 - x0) / n
    return [(x0, y0), (x0 + (x1 - x0) * 0.33 + px * bend, y0 + (y1 - y0) * 0.33 + py * bend), (x0 + (x1 - x0) * 0.68 - px * bend * 0.5, y0 + (y1 - y0) * 0.68 - py * bend * 0.5), (x1, y1)]


TRACKS = S.many([S.stroke(_track(*w), (0.7, 1.7, 2.2, 2.6), rough=0.15, seed=4) for w in WALKERS])
RAVINE = S.many([S.poly([(20, 14), (50, 20), (78, 24), (92, 28), (90, 33), (66, 34), (46, 33), (26, 28)], 1.3, seed=5), S.poly([(24, 44), (46, 44), (62, 45), (64, 52), (46, 56), (28, 54)], 1.3, seed=6)])
HILLS = S.many([S.poly([(18, -20), (98, -20), (98, 5), (80, 10), (60, 6), (40, 12), (22, 8)], 2.0, seed=7), S.poly([(114, -20), (230, -20), (230, 22), (204, 20), (184, 10), (160, 14), (136, 8), (114, 5)], 2.0, seed=8),
                S.poly([(230, 20), (230, 200), (205, 200), (201, 160), (206, 130), (202, 100), (208, 70), (203, 44)], 2.0, seed=9), S.poly([(30, 200), (28, 164), (60, 166), (100, 163), (130, 167), (147, 164), (147, 200)], 1.6, seed=10),
                S.poly([(163, 200), (163, 165), (190, 166), (210, 160), (210, 200)], 1.6, seed=11), S.ell(36, 70, 7, 5, 0, 1.3, seed=12), S.ell(70, 92, 5, 4, 0, 1.0, seed=13), S.ell(44, 112, 5, 4, 0, 1.0, seed=14),
                S.ell(188, 118, 5, 4, 0, 1.0, seed=15), S.ell(136, 60, 6, 4, 0, 1.2, seed=16)])
CLEARINGS = [(132, 118, 24, 17), (56, 84, 11, 8), (62, 126, 11, 8), (172, 50, 24, 14), (40, 36, 8, 6), (150, 84, 6, 5), (106, 6, 6, 5), (155, 164, 6, 5)]
BLUEBELL_PATCHES = []
CORRUPT_PATCHES = [(126, 116, 6, 4)]
BURNED_PATCHES = [(132, 118, 20, 14), (150, 84, 5, 4)]
PAVED_PATCHES = [(132, 118, 6, 4)]
LUSH = 0.0
GAPS = [("ell", 106, 3, 6, 5), ("ell", 155, 167, 6, 5), ("ell", 36, 36, 5, 4), ("ell", 150, 86, 5, 5), ("ell", 56, 84, 10, 7), ("ell", 62, 126, 10, 7), ("ell", 60, 39, 24, 4)]
SPEC = ZoneSpec(NAME, W, H, ROADS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, clearings=CLEARINGS, gaps=GAPS, rock=HILLS + RAVINE + LIP, road_corridor=1.6)
FLAT = S.poly([(60, 60), (98, 48), (112, 24), (150, 20), (200, 24), (206, 90), (204, 150), (180, 164), (120, 164), (70, 162), (56, 146), (60, 110), (50, 74)], 4, seed=17) - PIT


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




dress_module(globals(), SPEC, sunk=[(PIT, 2.0), (STEP, 2.0), (TRACKS - PIT, 0.7)], rock_h=2.6,
             ground=[("mud", ("desolace/ground/ds_ash_cracked.png", 1.10), FLAT, 1.0, 7.0),
                     ("track", ("desolace/ground/ds_ash_dirt.png", 0.52), TRACKS - PIT, 2.6, 0.3),
                     ("heave", ("desolace/ground/ds_ash_pale.png", 1.22), (TRACKS.grow(0.6) - TRACKS) - PIT, 2.0, 0.3),
                     ("felfloor", "desolace/ground/ds_fel_salt.png", STEP, 1.9, 1.6), ("felring", "desolace/ground/ds_fel_basin.png", PIT - STEP, 1.7, 2.0)],
             glows=[(STEP, (130, 230, 70), 12.0, 0.20)])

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
    # ---- the walking stones, each at the end of its own line
    for i, ((x, y), _from, _b) in enumerate(WALKERS):
        L.prop(_STONES[i % len(_STONES)], x, y + 1, 3 + (i * 5 % 3 == 0),
               path_dir=ASP, solid="core", nudge=0, road_ok=True)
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
