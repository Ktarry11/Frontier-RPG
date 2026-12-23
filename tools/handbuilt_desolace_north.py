"""
Hand-built Desolace North (200x170), levels 30-33: THE BURNING ROAD (claude/desolace_brief.md).
Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

A FLEET MADE OF STONE. The wind comes down off Stonetalon in one direction and never lets up, and it's carved every rock in the waste into the
same long low shape, blunt end first, so from any height it's a harbour full of ships all at anchor in a tide. In the south-east, where
Death Valley's gold rock came through, it's started on that too. The road to the fortress goes between the hulls, and there's always
somebody waiting behind one.

    The Stonetalon Road .. east edge (197,120): in from Stonetalon West's closed road, which opens here
    Ghost Walker Post .... (154,108): the tauren's quest camp on the road (quest givers only, no inn or flight)
    The Burning Road ..... the road west and then south through the middle, past the fortress's cliff
    Thunder Axe Ridge .... the north: a cliff right across the map with the fortress on the point of it (100,22)
    The Ashen Approach ... under the ridge (100-136, 44-76): the Burning Blade's camps, fel fires and summoning stones
    Kolkar Village ....... the north-west (44,46): the Kolkar's camp on the last spring, their den (36,30) behind it
    Ethel Rethor ......... the west coast (34,116): Highborne ruins, ley hunters nosing through them
    The Golden Breaks .... the south-east (156,140): the graft's gold rock, carved the same way as the grey
    The road south ....... south edge (94,168): on to Desolace Middle and Shadowprey

ART: Kyle's DS1 ground and DS2 props (claude/desolace_art_prompts.md, 20 Dec 2026), and everything else reused.
HARD CONTRACTS (world/portal_manager.py): (197,120) Stonetalon West, (94,168) Desolace Middle, (100,22) Thunder Axe Fortress, (36,30) Hoofrock
Hollow. The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from tools.handbuilt_central_barrens import _gauss
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/desolace/baked_north"
NAME = "Desolace North"
W, H = 200, 170
DW = "assets/tiles/deadwind/props/"
BR = "assets/tiles/barrens/props/"
SN = "assets/tiles/southern_needles/props/"
DP = "assets/tiles/dungeon_props/"
CE = "assets/tiles/cave_entrances/"
BLD = "assets/buildings/"
DS = "assets/tiles/desolace/props/"
ASP = "assets/tiles/aspen/props/"         # Kyle's DS2, when it lands

DOORS = {(197, 120): ("Stonetalon West", (194, 120)), (94, 168): ("Desolace Middle", (94, 165)),
         (100, 22): ("Thunder Axe Fortress", (100, 25)), (36, 30): ("Hoofrock Hollow", (36, 33))}
#: the doors whose maps exist; the rest are carved and framed but shut (qa_portals fails a door that leads nowhere)
BUILT = {"Stonetalon West", "Desolace Middle", "Hoofrock Hollow", "Thunder Axe Fortress"}
PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest in BUILT}
ARRIVALS = [a for xy, (dest, a) in DOORS.items() if dest in BUILT]
LATER_PORTALS = {xy: dest for xy, (dest, _a) in DOORS.items() if dest not in BUILT}
START = (190, 120)


def coast_x(gy):
    """The grey sea down the west side, with Ethel Rethor's bay bitten out of it."""
    gy = np.asarray(gy, float)
    return (20.0 + 3.0 * np.sin(0.09 * gy + 0.7) + 1.4 * np.sin(0.31 * gy + 1.9)
            + 9.0 * _gauss(gy, 124, 9) + 4.0 * _gauss(gy, 60, 14))


def sea(gx, gy):
    gx = np.asarray(gx, float)
    return coast_x(gy) - gx


ROADS = {
    # THE BURNING ROAD: in from Stonetalon, west under the ridge, then south to the middle
    "burning":  ([(198, 120), (184, 118), (168, 112), (154, 108), (138, 102), (122, 100), (108, 104), (98, 114),
                  (92, 128), (92, 146), (94, 168)], 3.2),
    # north off it up the ridge to the fortress gate
    "fortress": ([(122, 100), (118, 84), (112, 66), (106, 48), (102, 34), (100, 25)], 2.8),
    # west to Kolkar Village and their den
    "kolkar":   ([(108, 104), (90, 96), (72, 84), (58, 68), (48, 54), (40, 40), (36, 33)], 2.6),
    # down the coast to Ethel Rethor
    "ethel":    ([(58, 68), (48, 86), (40, 102), (36, 114)], 2.2),
    # a track off the road into the Golden Breaks
    "breaks":   ([(154, 108), (154, 122), (152, 134)], 2.2),
}
RIVERS, FORDS, WOODS, BELTS = [], [], [], []
#: the last springs: the Kolkar's, and a seep below the tauren camp (cx, cy, rx, ry, rot, phase)
LAKES = {"spring": [(52, 44, 5, 3, 0.4, 0.6), (162, 96, 3, 2, 0, 1.3)]}
DEEP_SHRINK = {"spring": 2.6}
S = Shapes(W, H, seed=30)
WIND = 24                                                 # degrees: the way it blows
OPEN = [(154, 108, 15, 11), (44, 46, 17, 12), (36, 116, 14, 11), (112, 60, 17, 13), (134, 72, 9, 7), (100, 34, 14, 9), (84, 146, 13, 10), (8, 80, 12, 200),
        (192, 120, 12, 9), (94, 164, 9, 7)]


def _clear(x, y, ln):
    """Nobody parks a ship in a camp, or across the road."""
    if any(((x - cx) / (rx + ln * 0.4)) ** 2 + ((y - cy) / (ry + ln * 0.22)) ** 2 < 1 for cx, cy, rx, ry in OPEN):
        return True
    return E.Spec("r", W, H, ROADS).road_dist(np.array([[x]]), np.array([[y]]))[0, 0] > -(3.0 + ln * 0.24) or sea(np.array([x]), np.array([y]))[0] > -(4 + ln * 0.4)


GREY = S.boats(16, 40, 200, 172, 19, WIND, seed=2, clear=lambda x, y, ln: _clear(x, y, ln) or (x > 134 and y > 121)) + S.boats(
    20, 44, 196, 168, 27, WIND, seed=8, size=(5, 9), clear=lambda x, y, ln: _clear(x, y, ln) or (x > 134 and y > 121), thick=0.30)
GOLD = S.boats(138, 126, 200, 172, 14, WIND, seed=5, size=(11, 20), clear=_clear, thick=0.32)
#: the cliff the fortress stands on, and the hills that shut the map in
RIDGE = S.poly([(30, -20), (220, -20), (220, 40), (200, 46), (184, 38), (166, 44), (148, 34), (132, 38), (118, 30), (108, 30), (92, 30), (80, 38), (62, 30), (48, 20), (30, 14)],
               rough=2.6, seed=6) - S.poly([(88, 40), (92, 20), (108, 20), (114, 40)], 0.8, seed=7) - S.ell(36, 30, 8, 8, 0, 1, seed=9)
RIM = S.poly([(192, 30), (220, 30), (220, 112), (195, 111), (190, 92), (196, 70), (189, 52)], 2, seed=10) + S.poly(
    [(195, 129), (220, 128), (220, 200), (102, 200), (102, 165), (130, 164), (160, 168), (186, 164), (194, 150)], 2, seed=11) + S.poly(
    [(86, 200), (86, 165), (60, 164), (40, 168), (24, 163), (14, 200)], 2, seed=12)
CLEARINGS = [(154, 108, 10, 7), (44, 46, 11, 8), (36, 116, 10, 8), (112, 58, 12, 10), (100, 30, 8, 5)]
BLUEBELL_PATCHES = [(164, 142, 28, 20)]
CORRUPT_PATCHES = [(84, 146, 10, 7), (132, 120, 6, 4)]
BURNED_PATCHES = [(112, 58, 13, 9), (132, 72, 7, 5), (92, 64, 6, 4)]
PAVED_PATCHES = [(36, 116, 8, 6), (100, 30, 6, 3)]
LUSH = 0.0
GAPS = [("ell", 197, 120, 7, 6), ("ell", 94, 167, 6, 5), ("ell", 100, 24, 6, 6), ("ell", 36, 32, 5, 4), ("ell", 84, 146, 8, 6)]
SPEC = ZoneSpec(NAME, W, H, ROADS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, clearings=CLEARINGS, gaps=GAPS, rock=GREY + GOLD + RIDGE + RIM, road_corridor=1.4)
#: the lee of every rock: a tail of pale sand, pointing the same way the rock does
_dx, _dy = np.cos(np.radians(WIND)), np.sin(np.radians(WIND))


def _tails(shape):
    from scipy import ndimage as ndi
    from tools.zone_shapes import R, Shape
    m, out = shape.solid(), shape.solid().copy()
    for k in range(1, 9):
        out |= ndi.shift(ndi.binary_erosion(m, iterations=int(k * 0.55) or 1).astype(np.uint8), (_dy * k * 1.5 * R, _dx * k * 1.5 * R), order=0) > 0
    return Shape(S, out)


def plaza_field(P, wp):
    """Ethel Rethor's old paving."""
    return P.blob(36, 116, 7, 5, 0.6, wp)


def satyr_field(P, wp):
    """Trodden ground: the Kolkar's camp, churned by hooves round their spring."""
    return np.maximum(P.blob(44, 48, 10, 7, 0.6, wp), P.blob(154, 110, 6, 4, 0.6, wp))


#: THE WASTE IS NOT ONE GREY (Kyle, 20 Dec 2026: "Let's see if you can make desolace not boring"). Kyle's DS1 tiles the
#: base sheet doesn't have a slot for are laid over it in broad, soft patches: warm and pale ash, cracked clay, sage
#: and yellowed grass round the springs, and in the Golden Breaks the graft's gold badland, Joshua flats and fan gravel.
_DSG = "assets/tiles/desolace/ground/"


def _g(name):
    return (_DSG + name + ".png", 0.5, None, None)


EXTRA_MATERIALS = {
    "ds_warm":     ("ds_ash_warm", _g("ds_ash_warm")),
    "ds_pale":     ("ds_ash_pale2", _g("ds_ash_pale")),
    "ds_crack":    ("ds_ash_cracked2", _g("ds_ash_cracked")),
    "ds_sage":     ("ds_sagebrush", _g("ds_sagebrush")),
    "ds_yellow":   ("ds_yellow_grass", _g("ds_yellow_grass")),
    "ds_gold":     ("ds_badland_gold2", _g("ds_badland_gold")),
    "ds_flats":    ("ds_joshua_flats", _g("ds_joshua_flats")),
    "ds_fan":      ("ds_fan_gravel", _g("ds_fan_gravel")),
    "ds_seam":     ("ds_seam_sand", _g("ds_seam_sand")),
    "ds_fel":      ("ds_fel_basin2", _g("ds_fel_basin")),
    "ds_bones":    ("ds_bone_dust2", _g("ds_bone_dust")),
    "ds_hooves":   ("ds_hoof_trampled2", _g("ds_hoof_trampled")),
    "ds_bcliff":   ("ds_badland_red2", _g("ds_badland_red")),
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P.gx, P.gy
    off_road = smoothstep(-0.6, -2.4, road_dist(gx, gy))           # 1 well off the road, 0 on it
    land = 1.0 - smoothstep(-6.0, -2.0, sea(gx, gy))                # keep the coast's sand and the sea alone
    k = off_road * land

    def patches(scale, key, lo, hi):
        return smoothstep(lo, hi, P.noise(scale, key, octaves=3))

    def ell(cx, cy, rx, ry):
        return 1.0 - smoothstep(0.75, 1.05, np.hypot((gx - cx) / rx, (gy - cy) / ry))

    graft = np.maximum(ell(164, 142, 30, 22), ell(136, 154, 14, 10))          # the Golden Breaks and its fan
    waste = 1.0 - graft
    springs = np.maximum(ell(52, 44, 11, 8), ell(162, 96, 8, 6))
    fel = np.maximum.reduce([ell(112, 58, 15, 11), ell(132, 72, 8, 6), ell(92, 64, 7, 5)])
    kolkar = ell(44, 48, 13, 10)
    bones = np.maximum(ell(84, 146, 12, 9), ell(132, 120, 7, 5))
    return {
        # the waste's own variety: big soft patches, so the eye reads country and not a carpet
        "ds_warm":   (2.0 * patches(26, "ds_warm", 0.50, 0.62) * waste * k - 0.55).astype(np.float32),
        "ds_pale":   (2.0 * patches(22, "ds_pale", 0.56, 0.68) * waste * k - 0.55).astype(np.float32),
        "ds_crack":  (2.0 * patches(14, "ds_crack", 0.62, 0.74) * waste * k - 0.55).astype(np.float32),
        "ds_sage":   (2.0 * patches(11, "ds_sage", 0.64, 0.75) * waste * k * (1 - fel) - 0.55).astype(np.float32),
        "ds_yellow": (1.50 * springs * patches(5, "ds_yel", 0.35, 0.55) * k - 0.50).astype(np.float32),
        # the graft: gold badland in the breaks, Joshua flats round them, gravel fanning out of the mouths
        "ds_gold":   (1.60 * graft * patches(9, "ds_gold", 0.30, 0.55) * land - 0.45).astype(np.float32),
        "ds_flats":  (1.45 * graft * patches(9, "ds_gold", 0.55, 0.30) * k - 0.40).astype(np.float32),
        "ds_fan":    (1.35 * ell(136, 154, 14, 10) * k - 0.50).astype(np.float32),
        "ds_seam":   (1.30 * (ell(164, 142, 36, 28) - graft).clip(0, 1) * k - 0.30).astype(np.float32),
        # the Burning Blade's fel-scorched ground, the Kolkar's trampled camp, the stray bones
        "ds_fel":    (2.2 * fel * patches(6, "ds_fel", 0.30, 0.55) * k - 0.45).astype(np.float32),
        "ds_hooves": (1.55 * kolkar * k - 0.50).astype(np.float32),
        "ds_bones":  (1.55 * bones * patches(6, "ds_bn", 0.30, 0.50) * k - 0.45).astype(np.float32),
        # the breaks' walls are the graft's red banded rock, which reads as wall against the gold floor
        "ds_bcliff": (np.maximum(S["cliff_a"], S["cliff_d"]) + 0.5 * graft - 0.5 * (1 - graft)).astype(np.float32),
    }




dress_module(globals(), SPEC, rock_h=2.6,
             ground=[("tail", ("desolace/ground/ds_ash_pale.png", 1.14), _tails(GREY) - GREY, 1.7, 1.6), ("gtail", ("desolace/ground/ds_joshua_flats.png", 1.05), _tails(GOLD) - GOLD, 1.7, 1.6)],
             floor=[("goldrock", "desolace/ground/ds_badland_gold.png", GOLD.grow(-0.2))])

NPC_POSITIONS = {
    "dn_ghostwalker_elder": (150, 104),      # the camp's elder, who keeps the road for Sun Rock
    "dn_ghostwalker_scout": (160, 104),      # a scout who's watched the fortress since the fires came back
    "dn_ghostwalker_healer": (148, 114),     # a healer for whoever the road spits out
    "dn_road_warden": (184, 114),            # an Orgrimmar grunt at the Stonetalon gate
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(100, 22): ("ent_castle_portcullis", 9, 8), (36, 30): ("entrance_gray_glow", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Grey Waste", 0, 0, 200, 170, "Desolace North"),
    ("The Burning Road", 80, 96, 120, 74, None),
    ("The Stonetalon Road", 172, 100, 28, 34, None),
    ("Ghost Walker Post", 140, 96, 26, 22, None),
    ("Thunder Axe Ridge", 70, 0, 80, 40, None),
    ("The Ashen Approach", 86, 40, 56, 40, None),
    ("Kolkar Village", 22, 24, 50, 42, None),
    ("Ethel Rethor", 14, 98, 44, 36, None),
    ("The Golden Breaks", 136, 124, 64, 46, None),
    ("The Stray Bones", 72, 136, 26, 22, None),
]

#: the waste's "trees": dead grey trees, dead mesquite and creosote, sparse. The Joshua trees grow only in the graft
TREES = {
    "big":   [(DW + "dw_dead_tree.png", 7), (DS + "ds_dead_mesquite.png", 6)],
    "mid":   [(DS + "ds_dead_mesquite.png", 5), (DS + "ds_creosote.png", 3), (SN + "sn_thornbush.png", 3)],
    "small": [(DS + "ds_creosote.png", 2), (SN + "sn_desert_sage.png", 3), (SN + "sn_dead_shrub.png", 3)],
    "woods": [(DW + "dw_dead_tree.png", 6)],
}


def ds(name, fallback):
    """A Desolace DS2 prop if Kyle's sheet has landed, else what stands in for it: (stem, dir)."""
    for ext in (".png", ".webp"):
        if os.path.exists(DS + name + ext):
            return name, DS
    return fallback


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Grey ash to the sea and bone under it. Up on the ridge the old fortress burns green "
                             "again, and the road in from Stonetalon runs right underneath it.",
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
    E.scatter_trees(L, TREES, seed=8101, spacing=10.0, grove_keep=0.2)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


#: kept clear of trees: the camps, the gates, the forecourt and the breaks' canyons
NO_TREES = [(154, 108, 12, 9), (44, 46, 12, 9), (36, 116, 10, 8), (112, 58, 13, 10), (100, 30, 8, 6),
            (192, 120, 8, 6), (94, 162, 6, 6), (164, 142, 22, 16)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Ground clutter: grey stones, bones and tumbleweed. Less is more."""
    import random
    rnd = random.Random(8103)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"stones": 0, "bones": 0, "weed": 0, "skull": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["stones"] < 14 and r < 0.012:
            n["stones"] += bool(L.prop("asp_boulder", x, y, 2, path_dir=ASP, solid=False, nudge=0))
        elif n["bones"] < 10 and r < 0.020:
            n["bones"] += bool(L.prop("sn_rib_bones", x, y, 3, path_dir=SN, solid=False, nudge=0))
        elif n["weed"] < 10 and r < 0.028:
            n["weed"] += bool(L.prop("asp_boulder_split", x, y, 2, path_dir=ASP, solid=False, nudge=0))
        elif n["skull"] < 5 and r < 0.031:
            n["skull"] += bool(L.prop("sn_kodo_skull", x, y, 3, path_dir=SN, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (30, 60), (80, 30), (130, 30), (186, 50), (176, 90), (130, 120), (110, 150), (60, 140), (24, 96), (66, 104),
    (188, 156), (150, 84),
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
    def put(stem_dir, x, y, h, **kw):
        stem, d = stem_dir
        return L.prop(stem, x, y, h, path_dir=d, **kw)

    D = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DW, **kw)       # noqa: E731
    R = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BR, **kw)       # noqa: E731
    S = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=SN, **kw)       # noqa: E731
    G = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DP, **kw)       # noqa: E731
    C = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=CE, **kw)       # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)      # noqa: E731

    # ---- the Stonetalon road in: the pass gate and a Horde signpost
    C("ent_gate_kodo_tusks", 194, 120, 7, solid=False, road_ok=True)
    # ---- Ghost Walker Post: the tauren's camp on the road, a few tents round a totem and a fire
    B("tau_tent_medium", 146, 100, 6, solid="core", nudge=10)
    B("tau_tent_small", 160, 100, 5, solid="core", nudge=10)
    B("tau_tent_small", 144, 116, 5, solid="core", nudge=10)
    put(ds("ds_horn_ring", ("sn_kodo_skull", SN)), 154, 102, 4, solid="core", nudge=10)
    put(ds("ds_water_trough", ("sn_plank_stack", SN)), 162, 114, 3, solid="core", nudge=10)
    put(ds("ds_jars_baskets", ("sn_plank_stack", SN)), 140, 108, 3, solid="core", nudge=10)
    put(ds("ds_burial_marker", ("br_tauren_totem", BR)), 166, 106, 5, solid="core", nudge=10)
    # ---- Thunder Axe Ridge: the fortress gate between ruined towers, the Burning Blade's banners and fires on it
    B("di_ruined_tower", 86, 20, 9, solid="core", nudge=0, allow_overlap=True)
    B("di_ruined_tower", 115, 20, 9, solid="core", nudge=0, allow_overlap=True)
    G("bbc_banner", 94, 28, 5, solid="core")
    G("bbc_banner", 106, 28, 5, solid="core")
    G("bbc_fel_brazier", 96, 34, 4, solid="core")
    G("bbc_fel_brazier", 104, 34, 4, solid="core")
    B("be_ruined_tower", 140, 40, 8, solid="core", nudge=8)
    B("be_ruined_tower", 66, 26, 7, solid="core", nudge=8)
    # ---- the Ashen Approach: the Blade's camps under the ridge, a summoning circle, pylons and cages
    G("bbc_summon_circle", 112, 58, 5, solid=False)
    G("bbc_tent", 102, 52, 6, solid="core")
    G("bbc_tent", 124, 54, 6, solid="core")
    G("bbc_fel_pylon", 118, 66, 6, solid="core")
    G("bbc_fel_bonfire", 106, 64, 3, solid="core")
    G("bbc_cage", 128, 64, 4, solid="core")
    G("bbc_skull_pile", 96, 60, 3, solid="core")
    G("bbc_fel_barrels", 132, 50, 3, solid="core")
    G("bbc_tent", 132, 74, 6, solid="core")
    G("bbc_fel_brazier", 92, 66, 4, solid="core")
    # ---- Kolkar Village: their tents round the spring, the den behind
    B("moj_tent_medium", 36, 44, 6, solid="core", nudge=8)
    B("moj_tent_small", 54, 36, 5, solid="core", nudge=8)
    B("moj_tent_small", 58, 54, 5, solid="core", nudge=8)
    D("dw_skull_totem", 44, 38, 5, solid="core")
    put(ds("ds_magram_stakes", ("dw_warning_cairn", DW)), 66, 70, 4, solid="core")
    D("dw_bone_heap", 30, 52, 3, solid="core")
    # ---- Ethel Rethor: Highborne ruins on the coast
    B("be_wall_arch", 34, 110, 7, solid="core", nudge=8)
    B("be_ruined_tower", 44, 120, 8, solid="core", nudge=8)
    B("be_ruined_tower", 26, 124, 6, solid="core", nudge=8)
    # ---- the Golden Breaks: the graft's first gold badland, hoodoos at the breaks' mouths, the first Joshua trees
    put(ds("ds_badland_hoodoo", ("sn_rock_spire", SN)), 144, 128, 8, solid="core")
    put(ds("ds_badland_hoodoo", ("sn_layered_stack", SN)), 186, 130, 7, solid="core")
    put(ds("ds_badland_boulder", ("sn_split_stone", SN)), 140, 146, 3, solid="core")
    put(ds("ds_badland_boulder", ("sn_split_stone", SN)), 188, 154, 3, solid="core")
    put(ds("ds_joshua_tall", ("sn_saguaro", SN)), 150, 124, 6, solid="core")
    put(ds("ds_joshua_short", ("sn_saguaro", SN)), 136, 134, 4, solid="core")
    put(ds("ds_joshua_stand", ("sn_saguaro", SN)), 178, 124, 6, solid="core")
    put(ds("ds_joshua_tall", ("sn_saguaro", SN)), 132, 158, 6, solid="core")
    put(ds("ds_joshua_short", ("sn_saguaro", SN)), 194, 140, 4, solid="core")
    put(ds("ds_desert_gold", ("sn_desert_sage", SN)), 146, 140, 2, solid=False)
    put(ds("ds_joshua_buried", ("sn_dead_shrub", SN)), 160, 160, 3, solid="core")
    S("sn_kodo_skull", 172, 160, 3, solid="core")
    # ---- out on the waste: a dead kodo the Kolkar picked clean, a cairn on the road south
    put(ds("ds_kodo_ribcage", ("dw_bone_heap", DW)), 84, 144, 5, solid="core")
    put(ds("ds_kodo_skull_giant", ("sn_kodo_skull", SN)), 72, 142, 4, solid="core")
    put(ds("ds_kodo_spine", ("sn_rib_bones", SN)), 76, 150, 4, solid="core")
    S("sn_kodo_skull", 92, 140, 3, solid="core")
    D("dw_warning_cairn", 96, 150, 4, solid="core")
    # ---- the road south
    C("ent_gate_kodo_tusks", 94, 164, 7, solid=False, road_ok=True)


def register_baked(zone):
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_desolace_north():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
