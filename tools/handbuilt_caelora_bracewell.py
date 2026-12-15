"""
Hand-built Bracewell (120x100): the Tilting Fields' town, built on a slope that's still getting steeper
(project doc claude/caelora_24_48_brief.md).

Kyle, 14 Dec 2026: "A town on a tilt", and then "Have some fun bro! Branch out", "Don't be boring". So Bracewell isn't
another white-and-gold Aetherian town. It's a farmers' town of timber and thatch (the Unmapped town's own set), four
terraces stepped down the slope, and the lean shows in the masonry: every retaining wall slopes a little more than the
one above it, and the houses stand on longer legs the further down they are.

Lumen Reach is round, Anchorhold is square, Loftwood hangs in a tree, Lowstair is a stair, Low Hoist is an L round a
pit, Ardenhall is an estate. Bracewell is a tipping hillside.

    the gate (60,1) <- the Tilting Fields (126,100)
    The Upper Terrace ..... the gate, the Reeve's hall, the inn, the trainer; terracotta underfoot, solid houses
    The Plumb Terrace ..... the square: the Plumb (a great weight on a frame that the Plumbwarden reads every dawn to
                            see how far the town has leaned), the stalls, the mail; herringbone brick
    The Stilts ............ the houses on legs, the granary, the smokehouse and the bathhouse, longer legs further down
    The Low Lip ........... the boardwalk at the low edge, the winches and anchor ropes that hold the town on, the
                            counterweights hung off the edge, the skiff dock (the flight point)

HARD CONTRACTS (world/portal_manager.py)
  portals  the Tilting Fields (60,1)
  NPC ids  bw_*: written by tools/build_tilting_fields_people.py from NPC_POSITIONS
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _wob as _wob_lens

BAKED_DIR = "assets/tiles/sky/baked_bracewell"
NAME = "Bracewell"
W, H = 120, 100
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(60, 1): "The Tilting Fields"}
ARRIVALS = [(60, 5)]
LATER_PORTALS = {}
START = (60, 5)

#: the hillside: narrow at the top where the gate is, widening down the slope, the low edge ragged where it's pulled
LAND = [(50, -2), (70, -2), (86, 10), (104, 18), (116, 36), (116, 60), (110, 78), (98, 92), (70, 97), (40, 96),
        (18, 88), (6, 70), (4, 46), (12, 24), (30, 10)]

#: the same hazy harvest sky as the Fields
SKY = {"far": "sky_far_day", "parallax": 0.35, "drift": 4.0, "wisps": 0.42, "sun": 0.30, "far_tiles": 10,
       "underside": 5.5, "side_drop": 3.2, "side_dark": 0.72, "side_col": (44, 34, 24), "lip_light": 22.0}


def terrace_line(i, x):
    """The foot of terrace i's retaining wall at column x: every wall slopes, and each slopes more than the one above
    it (the lean grows toward the low edge)."""
    y0, k = [(30.0, 0.10), (54.0, 0.15), (77.0, 0.21)][i]
    return y0 + k * (x - 60.0)


def _wob(gx, gy):
    return 0.5 * _wob_lens(gx, gy)


def sea(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = _poly(gx, gy, LAND) + _wob(gx, gy)
    edge = np.maximum.reduce([1.0 - gx, gx - (W - 0.5), -0.5 - gy, gy - (H - 1.0)])
    return np.maximum(land, edge * 3.0)


def plaza_field(P, wp):
    return np.zeros(np.shape(P.gx))


# ---------------------------------------------------------------- the ground of each terrace, from other sets
_T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tiles")


def _tile(rel):
    return (os.path.join(_T, rel + ".png"), 0.5, None, None)


EXTRA_MATERIALS = {
    "terra":  ("bw_terra", _tile("frontier_town/roads/road_terracotta")),     # the Upper Terrace's lanes and yards
    "herring": ("bw_herring", _tile("frontier_town/roads/road_brick")),       # the Plumb's square
    "boards": ("bw_boards", _tile("frontier_town/roads/road_boardwalk")),     # the Low Lip
    "straw":  ("bw_straw", _tile("caelora/ground/cs_camp_straw")),            # under the stilts
}


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P.gx, P.gy
    rd = road_dist(gx, gy)
    on_road = smoothstep(-1.2, 0.4, rd)
    land = 1.0 - smoothstep(-2.5, -0.5, sea(gx, gy))
    t1 = 1.0 - smoothstep(-1.0, 1.0, gy - terrace_line(0, gx))
    t2 = smoothstep(-1.0, 1.0, gy - terrace_line(0, gx)) * (1.0 - smoothstep(-1.0, 1.0, gy - terrace_line(1, gx)))
    t3 = smoothstep(-1.0, 1.0, gy - terrace_line(1, gx)) * (1.0 - smoothstep(-1.0, 1.0, gy - terrace_line(2, gx)))
    t4 = smoothstep(-1.0, 1.0, gy - terrace_line(2, gx))
    near_edge = 1.0 - smoothstep(-9.0, -6.0, sea(gx, gy))     # the deck runs along the lip, not over the whole tier
    sq = 1.0 - smoothstep(0.8, 1.05, np.hypot((gx - 58) / 17.0, (gy - 42) / 8.0))
    yard = 1.0 - smoothstep(0.8, 1.05, np.hypot((gx - 60) / 14.0, (gy - 16) / 7.0))
    n = P.noise(6.0, "bw_straw", octaves=2)
    return {
        # terracotta on the upper lanes and the gate yard, herringbone in the square, boards the whole Low Lip
        "terra": (3.0 * t1 * np.maximum(on_road, yard) * land - 0.6).astype(np.float32),
        "herring": (3.0 * t2 * np.maximum(sq, on_road * 0.9) * land - 0.6).astype(np.float32),
        "boards": (3.2 * t4 * near_edge * land - 0.6).astype(np.float32),
        "straw": (2.4 * t3 * smoothstep(0.45, 0.65, n) * (1 - on_road) * land - 0.6).astype(np.float32),
    }


ISLETS = []
#: the town cistern on the Upper Terrace, the bathhouse's tank on the Stilts
LAKES = {"pools": [(86, 22, 3, 2, 0.0, 0.5)]}
DEEP_SHRINK = {"pools": 5.0}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(60, 14, 12, 8), (58, 42, 16, 8), (60, 66, 20, 8), (60, 86, 26, 7)]
CORRUPT_PATCHES = []
BURNED_PATCHES = []
BLUEBELL_PATCHES = [(30, 22, 5, 3), (92, 34, 4, 3)]
PAVED_PATCHES = []
LUSH = 0.15
GRADE = (0.85, 1.0)
DROP = None
GAPS = [("ell", 60, 3, 4, 3)]

#: one road switching back down the slope through the stairs in each wall, and the terrace lanes off it
ROADS = {
    "stair":    ([(60, 1), (60, 18), (44, 26), (40, 34), (52, 42), (72, 46), (78, 54), (70, 62), (48, 68),
                  (42, 76), (54, 84), (66, 88)], 2.4),
    "upper":    ([(40, 18), (60, 18), (86, 20)], 2.0),
    "plumb":    ([(26, 41), (52, 42), (94, 44)], 2.0),
    "stilts":   ([(28, 62), (48, 68), (66, 70)], 1.8),
    "lip":      ([(24, 84), (54, 84), (100, 82)], 2.0),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Bracewell's people (tools/build_tilting_fields_people.py writes their records)
NPC_POSITIONS = {
    # the Upper Terrace
    "bw_gate_ward":      (54, 8),     # the town's gate-ward, a farmer with a pitchfork and a list
    "bw_reeve":          (36, 25),    # Reeve Hester Dunmore, on the hall's steps
    "bw_innkeeper":      (82, 16),    # the Level Best: the inn
    "bw_trainer":        (100, 22),    # the drill yard behind the inn
    # the Plumb Terrace
    "bw_plumbwarden":    (64, 38),    # who reads the Plumb at dawn and chalks the lean on the board
    "bw_assessor":       (36, 44),    # the Ascendancy's land assessor, with resettlement papers
    "bw_provisioner":    (76, 40),
    "bw_trader":         (86, 46),
    "mailbox_bw":        (46, 38),
    # the Stilts
    "bw_ropewright":     (28, 60),    # who keeps the ropes that hold the town on
    "bw_earthborn":      (70, 70),    # an Earthborn farmer who's grown cocoa and now grows sky barley
    "pt_bracewell_cook": (98, 78),    # cooking and fishing, from the smokehouse
    # the Low Lip
    "bw_winchmaster":    (40, 86),    # who works the winches, and the skiff that leaves from beside them
    "pt_bracewell_herbs": (84, 84),   # herbalism and alchemy, by the drying racks
}
RECRUIT_SPOTS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}


def _band(i):
    """The terrace between wall i-1 and wall i as a rough subzone rectangle (the walls slope, the labels don't)."""
    ys = [0, 30, 54, 77, H]
    return ys[i], ys[i + 1] - ys[i]


SUBZONES = [
    ("Bracewell", 0, 0, W, H, None),
    ("The Upper Terrace", 0, 0, W, 30, None),
    ("The Plumb Terrace", 0, 30, W, 24, None),
    ("The Stilts", 0, 54, W, 23, None),
    ("The Low Lip", 0, 77, W, 23, None),
]


def drop_mask(L=None):
    ys, xs = np.mgrid[0:H, 0:W]
    return sea(xs + 0.5, ys + 0.5) > 0


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "A farmers' town of timber and thatch built down a slope that's still getting steeper: "
                             "four terraces, the walls between them leaning, the houses on longer legs the further "
                             "down they go, and the whole town roped to its anchors at the low edge.",
                             "Caelora - The Tilting Fields", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.seal_unreachable(L, START)
    E.register_subzones(L, SUBZONES)
    L.z.is_town = True
    return L


_PROP_INDEX = {}


def _dir(name):
    for d in _DIRS:
        if os.path.exists(f"{d}{name}.png"):
            return d
    if not _PROP_INDEX:
        import glob
        for path in glob.glob("assets/tiles/*/props/*.png"):
            _PROP_INDEX.setdefault(os.path.basename(path)[:-4], os.path.dirname(path) + "/")
    if name in _PROP_INDEX:
        return _PROP_INDEX[name]
    raise FileNotFoundError(name)


def walls(L):
    """The retaining walls: a stone course along each terrace's foot, sloping with it, broken where the stair road
    comes down through it."""
    for i in range(3):
        for x in range(10, W - 8, 3):
            y = int(round(terrace_line(i, x)))
            if float(sea(np.array([x + 0.5]), np.array([y + 0.5]))[0]) > -2.0:
                continue
            if road_dist(np.array([x + 0.5]), np.array([y + 0.5]))[0] > -2.5:
                continue                     # the stair's gap
            L.prop("cs_farm_wall", x, y, 3, path_dir=CSP, solid="core", nudge=0)


#: what hangs off the low edge: crystal counterweights in their cages on chains, over the drop (deco)
HANGING = [("ae_chain_hoist", 18, 94, 7), ("ae_chain_hoist", 106, 92, 7), ("ae_chain_hoist", 68, 100, 7)]


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 1)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    walls(L)
    for (n, x, y, h) in HANGING:
        L.deco(n, x, y, h, path_dir=_dir(n))
    # ---- the Upper Terrace: the gate, the Reeve's hall, the inn and its drill yard, the cistern, solid houses
    P("tb_gatehouse", 60, 12, 9, nudge=0, road_ok=True, allow_overlap=True, solid=False)
    P("tb_house", 28, 22, 10)                 # the Reeve's hall
    P("dh_notice_board", 38, 22, 3)
    P("tb_cookhouse", 80, 13, 9)              # the Level Best
    P("ek_signpost", 70, 22, 4)
    P("dh_training_dummy", 106, 26, 3)
    P("dh_training_dummy", 104, 30, 3)
    P("tb_um_house", 92, 28, 8)
    P("ek_farm_well", 90, 24, 3)
    # ---- the Plumb Terrace: the Plumb in the square, the chalk board beside it, the stalls, the mailbox
    P("ae_chain_hoist", 58, 38, 11, nudge=0)  # the Plumb: a great weight on a frame, the whole town's level
    P("dh_notice_board", 66, 41, 3)           # today's lean, in chalk
    P("dh_stall_fruit", 74, 36, 5)
    P("dh_stall_cloth", 88, 40, 5)
    P("cs_cider_barrel", 80, 44, 3)
    P("dh_handcart", 44, 46, 3)
    P("tb_jeweller", 18, 40, 8)
    P("tb_healer_house", 104, 51, 8)
    P("cs_hay_cart", 30, 48, 3)
    # ---- the Stilts: longer legs the further down; the granary up on its own, the smokehouse, the bathhouse
    P("tb_home_stilted_1", 22, 60, 9)
    P("tb_home_stilted_2", 88, 73, 9)
    P("tb_granary", 56, 62, 9)
    P("tb_smokehouse", 104, 74, 8)
    P("tb_home_stilted_3", 38, 69, 10)
    P("tb_home_stilted_4", 80, 76, 10)
    P("tb_bathhouse", 62, 74, 8)
    P("cs_haystack", 16, 70, 4)
    # ---- the Low Lip: the boardwalk, the winch house, the winches and anchor ropes, the skiff dock, drying racks
    P("bd_winch_house", 30, 90, 8)
    P("na_cable_winch", 46, 92, 4)
    P("na_cable_winch", 76, 92, 4)
    P("na_anchor_rope", 58, 94, 3)
    P("na_anchor_rope", 94, 88, 3)
    P("ae_skiff_dock", 106, 82, 6)
    P("mu_hide_frame", 88, 80, 4)
    P("tb_warehouse", 16, 80, 8)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.12, "breathe": 0.08}
SCREEN_PARTICLES = {"sprites": ["p_petal_gold"], "count": 4, "size": 0.35, "fall": 4, "wind": 12, "sway": 10,
                    "spin": 20}


def generate_bracewell():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
