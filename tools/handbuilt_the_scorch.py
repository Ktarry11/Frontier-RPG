"""
Hand-built Burning Steppes: the Scorch (200x170), levels 58-60 (claude/badlands_gorge_steppes_brief.md).
Redrawn 23 Dec 2026 (docs/zone_rebuild.md).

A SHEET OF BLACK GLASS, AND SOMETHING HIT IT. The ground under Blackrock Mountain has been burned so often that it melted and set, a mile of
it, smooth as a window. Then something came down in the middle, hard, and it broke the way a window does: long straight cracks out from one
spot, shorter ones joining them up, and the fire that made it still showing in every crack. You walk from pane to pane.

    The Scorched Road ..... west (24,140): in from the West Steppes                                       58
    The Glass Plain ....... everywhere else: the panes, and the hole in the middle (122,66)               58-59
    The Bone Field ........ south (100,140): the bones of what the dragons brought down                   58-59
    The Hunting Ground .... east (164,100): where the black dragons hunt                                 59-60
    Blackrock Stronghold .. north (90,34): the Blackrock orcs' fortress at the mountain's foot           59-60
    The Ember Clutch ...... north-east (168,30): the brood's rise, and their eggs in the cave (176,18)    59-60

HARD CONTRACTS (world/portal_manager.py): (2,145) the West Steppes, (176,18) the Ember Clutch.
The spots roads, quests, people and doors are pinned to haven't moved (tools/zone_pins.py).
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/burning_steppes/baked_scorch"
NAME = "The Scorch"
W, H = 200, 170
AS = "assets/tiles/aspen/props/"              # boulders, tussocks, willows, charred snags, the tauren camp kit
SN = "assets/tiles/southern_needles/props/"   # cairns, bones, stone piles
CE = "assets/tiles/cave_entrances/"
MU = "assets/tiles/mulgore/props/"            # the burnt felt tent
FE = "assets/tiles/feralas/props/"            # the ogre camp kit
DW = "assets/tiles/deadwind/props/"
BLD = "assets/buildings/"
ST = "assets/tiles/stonetalon/props/"
SR = "assets/tiles/skull_rock/props/"
SG = "assets/tiles/searing_gorge/props/"

PORTALS = {(2, 145): "The West Steppes", (176, 18): "The Ember Clutch"}
ARRIVALS = [(5, 145), (176, 21)]
START = (8, 145)

HIDDEN_DOOR = None
LUSH = 0.0
PAVED_PATCHES = [(90, 38, 10, 6)]
BURNED_PATCHES = [(150, 100, 30, 20), (60, 130, 24, 16), (110, 60, 20, 12)]
CORRUPT_PATCHES = [(100, 90, 90, 70)]
BLUEBELL_PATCHES = []
CLEARINGS = [(90, 38, 16, 10), (168, 34, 10, 7), (108, 142, 14, 8)]
BELTS = []
WOODS = []

ROADS = {
    # in from the west, the old road across the glass toward the stronghold
    "road":     ([(1, 145), (30, 140), (58, 122), (78, 98), (88, 72), (90, 48)], 3.0),
    # east across the hunting ground to the brood's rise
    "hunt":     ([(78, 98), (104, 104), (134, 104), (158, 98), (172, 76), (176, 48), (174, 32), (176, 22)], 2.6),
    # south to the bone field
    "bones":    ([(58, 122), (82, 134), (104, 142)], 2.4),
}
S = Shapes(W, H, seed=60)
HIT = (122, 66)
_rnd = np.random.default_rng(6)
_ANG = [2 * np.pi * (i + _rnd.uniform(-0.26, 0.26)) / 15 for i in range(15)]


def _at(a, r):
    return (HIT[0] + r * np.cos(a) * 1.08, HIT[1] + r * np.sin(a) * 0.94)


def _breaks():
    """Straight cracks out from where it was hit, each in a few lengths a hair off true, and short ones across between them."""
    out, rings = [], []
    for i, a in enumerate(_ANG):
        r, pts, b = 11.0, [_at(a, 11.0)], a
        while r < 190:
            r += _rnd.uniform(26, 44)
            b += _rnd.uniform(-0.035, 0.035)
            pts.append(_at(b, r))
        out.append((pts, [max(1.2, 4.6 - 0.45 * k) if i % 3 else max(1.6, 6.0 - 0.6 * k) for k in range(len(pts))]))
        rings.append(b)
    for i, a in enumerate(_ANG):
        nxt = _ANG[(i + 1) % len(_ANG)] + (2 * np.pi if i + 1 == len(_ANG) else 0)
        for r in (30, 52, 80, 112, 148):
            if _rnd.random() < 0.80:
                out.append(([_at(a, r * _rnd.uniform(0.92, 1.08)), _at(nxt, r * _rnd.uniform(0.92, 1.08))], [2.6, 1.6]))
    return out


_LINES = _breaks()
CRACKS = S.many([S.stroke(p, w, rough=0.25, smooth=False, seed=1 + i % 9) for i, (p, w) in enumerate(_LINES)])
HOLE = S.poly([_at(a + (0.21 if k else 0), 13.5 if k else 9.5) for a in _ANG for k in (0, 1)], 0.4, seed=12)
#: where a pane's edge has crumbled in and you can step over: the roads, and a good many besides
STEPS = S.many([S.ell(x, y, 3.6, 3.3) for (x, y) in S.scatter(6, 6, 196, 166, 17, seed=13, jitter=0.4) if (x - HIT[0]) ** 2 + (y - HIT[1]) ** 2 > 26 ** 2]
               + [S.stroke(p, 5.4) for p, _w in ROADS.values()] + [S.ell(82, 88, 6, 5), S.ell(90, 54, 14, 8), S.ell(92, 36, 26, 12), S.ell(104, 140, 14, 9), S.ell(164, 97, 9, 7),
                  S.ell(168, 31, 12, 10), S.ell(25, 142, 9, 7), S.ell(120, 124, 6, 5), S.ell(22, 136, 6, 5), S.ell(156, 141, 5, 5), S.ell(178, 126, 5, 5), S.ell(148, 150, 5, 5)])
RIM = S.outside(S.poly([(-20, 130), (6, 128), (4, 100), (10, 72), (5, 44), (16, 26), (40, 20), (58, 22), (62, 12), (118, 12), (122, 24), (142, 20), (156, 6), (188, 5),
                        (195, 26), (190, 52), (197, 84), (192, 116), (197, 146), (180, 162), (150, 157), (120, 165), (90, 160), (60, 165), (34, 158), (-20, 162)], rough=2.4, seed=14))
#: panes that have tipped and stand up on edge
STOOD = S.many([S.poly([(x, y), (x + a, y + b), (x + c, y + d)], 0.3, seed=20 + i) for i, (x, y, a, b, c, d) in enumerate(
    [(50, 58, 12, -8, 4, 7), (34, 98, 10, 8, -3, 8), (142, 52, 13, 5, 3, 7), (60, 146, 12, 6, 1, 8), (138, 128, 12, -7, 6, 6), (182, 126, 8, 9, -4, 7), (106, 88, 10, -4, 7, 5),
     (40, 40, 9, 7, -2, 8), (184, 66, 7, 10, -3, 8), (24, 76, 9, -6, 5, 5), (150, 146, 11, 3, 3, 7)])])
RIVERS, FORDS, LAKES, DEEP_SHRINK = [], [], {}, {}
NO_FOAM = [(100, 85, 400)]
GAPS = [("ell", 2, 145, 6, 6), ("ell", 176, 20, 5, 4), ("ell", 90, 40, 26, 12)]
SPEC = ZoneSpec(NAME, W, H, ROADS, clearings=CLEARINGS, gaps=GAPS, rock=RIM + STOOD, chasm=(CRACKS - RIM.grow(-1)) + HOLE, bridges=STEPS, road_corridor=1.8)
#: every pane lies at its own tilt, so the light catches each one differently
_PANES = S.many([S.stroke(p, 1.4, smooth=False) for p, _w in _LINES])


def _panes():
    from scipy import ndimage as ndi
    lab, n = ndi.label(~_PANES.solid())
    rng = np.random.default_rng(8)
    groups = rng.integers(0, 4, n + 1)
    from tools.zone_shapes import Shape
    return [Shape(S, (groups[lab] == g) & (lab > 0)) for g in range(4)]


TILTS = _panes()
FIRE = ((CRACKS - RIM.grow(-1)) + HOLE).grow(-0.35) - STEPS.grow(0.5)
dress_module(globals(), SPEC, sunk=[(TILTS[0], 0.5), (TILTS[2], -0.5)], chasm_d=3.0, dark=0.5, deep_col=(30, 10, 4), rock_h=2.4,
             ground=[("paneA", ("stonetalon/materials/st_obsidian.png", 1.45, 0.9), TILTS[0] - RIM, 1.6, 0.4),
                     ("paneB", ("stonetalon/materials/st_obsidian.png", 1.00, 0.8), TILTS[1] - RIM, 1.6, 0.4),
                     ("paneC", ("stonetalon/materials/st_obsidian.png", 1.95, 0.7), TILTS[2] - RIM, 1.6, 0.4),
                     ("paneD", ("stonetalon/materials/st_obsidian.png", 1.22, 1.1), TILTS[3] - RIM, 1.6, 0.4),
                     ("yard", "aspen/materials/asp_char_ground.png", S.ell(90, 40, 30, 15, 0, 2, seed=40), 1.9, 3.0)],
             floor=[("molten", "searing_gorge/materials/sg_molten.png", FIRE)],
             glows=[(FIRE, (255, 120, 40), 3.6, 0.34), (HOLE, (255, 140, 50), 16.0, 0.22)])


#: the people out in the zone

NPC_POSITIONS = {
    "sc_road_rider": (22, 136),        # a Nine Banners rider at the edge of the glass
    "sc_horde_scout": (120, 124),      # a Flame Crest scout watching the stronghold
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {(176, 18): ("ent_volcanic_fissure", 8, 6)}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Glass Plain", 0, 0, 200, 170, "The Scorch"),
    ("The Scorched Road", 0, 120, 44, 50, None),
    ("The Bone Field", 70, 124, 70, 46, None),
    ("The Hunting Ground", 136, 64, 64, 70, None),
    ("Blackrock Stronghold", 60, 14, 64, 44, None),
    ("The Ember Clutch", 148, 10, 52, 46, None),
]

TREES = {   # nothing lives here: obsidian, charred snags, cinder cones
    "big":   [(ST + "st_cinder_cone.png", 6), (AS + "asp_snag_charred.png", 5)],
    "mid":   [(ST + "st_obsidian_boulder.png", 3), (AS + "asp_snag_charred.png", 4)],
    "small": [(ST + "st_pumice_pile.png", 2), (AS + "asp_stump_burned.png", 2)],
    "woods": [(ST + "st_cinder_cone.png", 6)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The steppe ends here. The ground's been burned so many times it melted and set like "
                             "black glass, and the mountain over it is smoking.",
                             "Eastern Kingdoms - The Burning Steppes", PORTALS, ARRIVALS, NPC_POSITIONS)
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
    E.scatter_trees(L, TREES, seed=7721, spacing=15.0, grove_keep=0.15)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


NO_TREES = [(90, 38, 18, 12), (168, 34, 12, 8), (108, 142, 14, 9), (8, 145, 8, 6)]


def open_ground(L):
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False


def sprinkle(L):
    """Ground clutter: bones, charred stumps, ash."""
    import random
    rnd = random.Random(7723)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = {"bones": 0, "stump": 0, "ash": 0}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if n["bones"] < 12 and r < 0.012:
            n["bones"] += bool(L.prop("sn_rib_bones", x, y, 3, path_dir=SN, solid=False, nudge=0))
        elif n["stump"] < 10 and r < 0.022:
            n["stump"] += bool(L.prop("asp_stump_burned", x, y, 2, path_dir=AS, solid=False, nudge=0))
        elif n["ash"] < 8 and r < 0.030:
            n["ash"] += bool(L.prop("dw_ember_ash", x, y, 2, path_dir=DW, solid=False, nudge=0))
    L.clutter = tuple(n.values())


CHEST_SPOTS = [
    (20, 60), (110, 40), (186, 80), (184, 130), (150, 160), (90, 160), (30, 160), (60, 90), (130, 80),
    (160, 116), (100, 100), (40, 128),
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
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)      # noqa: E731
    D = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=DW, **kw)       # noqa: E731
    K = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=SR, **kw)       # noqa: E731
    T = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=ST, **kw)       # noqa: E731

    # ---- Blackrock Stronghold: the gate into the mountain (Kyle's Blackrock Gate, from this side), the war tents,
    # the fighting pit, palisades and banners
    L.prop("sg_blackrock_gate", 90, 28, 12, path_dir=SG, solid="core")
    B("command_war_tent", 72, 40, 9, solid="core")
    B("command_war_tent", 108, 42, 9, solid="core")
    B("orc_fighting_pit", 90, 46, 7, solid="core")
    B("bd_palisade_section", 64, 50, 7, solid="core")
    B("bd_palisade_section", 116, 52, 7, solid="core")
    L.prop("war_banner", 82, 34, 5, path_dir="assets/tiles/orgrimmar/props/", solid="core")
    L.prop("war_banner", 98, 34, 5, path_dir="assets/tiles/orgrimmar/props/", solid="core")
    # ---- the bone field: the great bones of what the dragons brought down
    D("dw_many_ribs", 104, 140, 7, solid="core")
    D("dw_horse_skeleton", 118, 146, 4, solid="core")
    D("dw_bone_heap", 96, 150, 4, solid="core")
    S("sn_kodo_skull", 86, 138, 3, solid="core")
    # ---- the brood's rise: lava spikes, a nest of bones by the cave
    K("lava_spikes", 160, 30, 4, solid="core")
    K("lava_spikes", 182, 36, 4, solid="core")
    D("dw_bone_nest", 170, 40, 4, solid="core")
    # ---- the hunting ground: cinder cones, a fume vent
    T("st_cinder_cone", 150, 100, 6, solid="core")
    T("st_fumarole", 172, 90, 5, solid="core")
    D("dw_fume_vent", 156, 118, 4, solid="core")
    # ---- the road in: a cairn at the edge of the glass
    S("sn_cairn", 16, 140, 3, solid="core")


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_the_scorch():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
