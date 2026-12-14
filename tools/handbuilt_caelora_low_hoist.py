"""
Hand-built Low Hoist (120x100): the Shardcut's town, at the corner where the gorge turns (docs/shardcut_brief.md).

Kyle, 29 Nov 2026: "Mining camp", "the town in the middle", and "cut this zone in half through a town hub. Similar to
how Camp T splits central and southern Barrens". The North Shardcut comes down into it from the north, the South
Shardcut runs out of it to the east.

Lumen Reach is round, Anchorhold is square, Loftwood hangs in a tree, Lowstair is a stair, Farbeacon sits on its open
map. Low Hoist is an L, the shape of the corner it's built on: a broad ledge bent round a quarry PIT, the oldest working
in the Brightvein, open all the way down to the crystal. Bunkhouses, the assay office and the hoist houses line the two
arms; the lifts stand at the pit's lip; and down in the pit's depths the seam shows both its colours at once, the
north's sapphire and the south's amethyst, because this is where it turns.

    the north gate (35,1) <- the North Shardcut's haul road (75,198)
    the east gate (118,72) <- the South Shardcut (2,40)
    The Cutters' Row ...... the north arm: the bunkhouses, the mess hall (the inn), the mender
    The Pit ............... the corner: the quarry pit, the lifts and the hoist houses round its lip
    The Assay Yard ........ the east arm: the assay office, the tally house, the stalls, the skiff dock (the flight point)

HARD CONTRACTS (world/portal_manager.py)
  portals  the North Shardcut (35,1); the South Shardcut (118,72)
  NPC ids  sc_*: written by the Shardcut's people builder from NPC_POSITIONS
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _wob as _wob_lens

BAKED_DIR = "assets/tiles/sky/baked_low_hoist"
NAME = "Low Hoist"
W, H = 120, 100
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
GEM = "assets/tiles/caelora/gems/"
_DIRS = (CSP, GEM, SKP, BLD)

PORTALS = {(35, 1): "The North Shardcut", (118, 72): "The South Shardcut"}
ARRIVALS = [(35, 5), (114, 72)]
LATER_PORTALS = {}
START = (35, 5)

#: the ledge: an L, the north arm coming down, the east arm running out, the corner rounded where the pit is
LAND = [(14, 2), (58, 2), (62, 10), (62, 46), (72, 50), (112, 50), (119, 56), (119, 92), (110, 98), (22, 98), (8, 90),
        (6, 54), (8, 10)]
#: the quarry pit in the corner: open to the depths, an uneven worked edge
PIT = [(26, 62), (40, 58), (52, 62), (56, 72), (50, 82), (36, 86), (24, 80), (20, 70)]

#: the seam turns here: both of the gorge's colours in the pit, the north's floor and the south's spires
SKY = {"side_drop": 4.0, "side_dark": 0.86, "side_col": (12, 8, 28), "lip_light": 30.0, "layers": [
    {"name": "gem_n_far", "tiles": 9, "parallax": 0.22, "drift": 0.0, "mist": 0.18},
    {"name": "gem_s_mid", "tiles": 13, "parallax": 0.42, "drift": 0.0, "mist": 0.08},
    {"name": "gem_n_near", "tiles": 19, "parallax": 0.62, "drift": 0.0},
], "sun": 0.14, "underside": 4.0}


def _wob(gx, gy):
    return 0.45 * _wob_lens(gx, gy)


def sea(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = _poly(gx, gy, LAND) + _wob(gx, gy)
    land = np.maximum(land, -(_poly(gx, gy, PIT) + 0.6 * _wob(gx, gy)))
    # THE HAUL ROAD RUNS ON TO THE NORTH GATE (35,1): the ledge stopped two tiles short and left the gate over the drop
    over = np.maximum.reduce([gy - 6.5, -1.0 - gy, np.zeros_like(gy)])
    land = np.minimum(land, np.hypot(gx - 35.5, over) - 2.2 + 0.3 * _wob(gx, gy))
    edge = np.maximum.reduce([1.0 - gx, gx - (W - 0.5), -0.5 - gy, gy - (H - 1.0)])
    return np.maximum(land, edge * 3.0)


def plaza_field(P, wp):
    return np.zeros(np.shape(P.gx))


ISLETS = []
LAKES = {"pools": [(92, 90, 3, 2, 0.0, 0.5)]}       # the assay yard's wash tank
DEEP_SHRINK = {"pools": 6.0}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(35, 20, 12, 8), (38, 50, 14, 5), (66, 72, 8, 12), (92, 72, 14, 10)]
CORRUPT_PATCHES = []
BURNED_PATCHES = []
#: crystal glitter round the pit's lip
BLUEBELL_PATCHES = [(60, 64, 4, 3), (18, 86, 4, 3)]
#: the camp's ground, trodden and paved round the buildings
PAVED_PATCHES = [(35, 20, 14, 10), (92, 72, 16, 12), (66, 72, 6, 8)]
LUSH = 0.0
GRADE = None
DROP = None
GAPS = [("ell", 35, 4, 4, 3), ("ell", 114, 72, 4, 3)]

ROADS = {
    "north":    ([(35, 1), (35, 20), (36, 46), (42, 52)], 2.6),
    "lip_n":    ([(42, 52), (58, 54), (62, 64)], 2.2),
    "lip_w":    ([(36, 46), (16, 56), (14, 74), (20, 90), (36, 92)], 2.0),
    "lip_s":    ([(36, 92), (54, 90), (62, 82), (62, 64)], 2.2),
    "east":     ([(62, 72), (80, 72), (100, 72), (118, 72)], 2.6),
    "row":      ([(35, 20), (20, 24), (14, 40)], 1.8),
    "row_e":    ([(35, 30), (52, 30)], 1.8),
    "yard_n":   ([(92, 72), (92, 56)], 1.8),
    "yard_s":   ([(92, 72), (92, 88), (108, 90)], 1.8),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Low Hoist's people (the Shardcut's people builder writes their records)
NPC_POSITIONS = {
    # the Cutters' Row
    "sc_quarrymaster":   (38, 24),    # the quarrymaster, at the head of the row
    "sc_innkeeper":      (28, 36),    # the mess hall: the inn
    "sc_mender":         (48, 34),    # the camp's mender
    "sc_foreman":        (24, 44),    # the cutting crews' foreman
    "sc_trainer":        (48, 16),    # keeper-at-arms
    "mailbox_sc":        (40, 32),
    # the Pit
    "sc_liftmaster":     (58, 60),    # the liftmaster, at the north lift
    "sc_seam_reader":    (18, 64),    # a Lenswold reader, studying the pit's walls
    "sc_turncoat":       (30, 92),    # a Splitstone cutter who came back
    "pt_hoist_forge":    (64, 88),    # mining and blacksmithing, the hoist forge
    # the Assay Yard
    "sc_assayer":        (86, 58),    # the assayer, at the assay office
    "sc_tally_clerk":    (100, 60),   # the tally clerk, who counts what leaves for the anchors
    "sc_anchor_warden":  (104, 84),   # an anchor-warden from the Reaches, come for the quota
    "sc_skiffmaster":    (114, 86),   # the skiff dock: the flight point
    "sc_provisioner":    (78, 80),
    "sc_trader":         (86, 86),
}
RECRUIT_SPOTS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("Low Hoist", 0, 0, W, H, None),
    ("The Cutters' Row", 0, 0, 64, 50, None),
    ("The Pit", 0, 50, 72, 50, None),
    ("The Assay Yard", 72, 50, 48, 50, None),
]


def drop_mask(L=None):
    ys, xs = np.mgrid[0:H, 0:W]
    return sea(xs + 0.5, ys + 0.5) > 0


def _gate_lanes():
    """The road from each gate to where you arrive. The drop must never cut it: it took the two tiles before a gate
    at the map's edge, the gate was left alone in the void, and seal_unreachable walled it up (qa_portals)."""
    keep = set()
    for (px, py), (ax, ay) in zip(PORTALS, ARRIVALS):
        steps = max(abs(ax - px), abs(ay - py), 1)
        for i in range(steps + 1):
            cx, cy = round(px + (ax - px) * i / steps), round(py + (ay - py) * i / steps)
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    keep.add((cx + dx, cy + dy))
    return keep


def open_the_drop(L):
    z = L.z
    lanes = _gate_lanes()
    for y, x in zip(*np.nonzero(drop_mask(L))):
        if (int(x), int(y)) in lanes:
            continue
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The quarry camp on its ledge at the corner of the Shardcut, built round the oldest pit in "
                             "the Brightvein, where the seam turns from sapphire to amethyst.",
                             "Caelora - The Shardcut", PORTALS, ARRIVALS, NPC_POSITIONS)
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


def _dir(name):
    for d in _DIRS:
        if os.path.exists(f"{d}{name}.png"):
            return d
    raise FileNotFoundError(name)


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 1)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    # ---- the Cutters' Row: the gate, the bunkhouses down both sides, the mess hall, the mender's hut
    P("cs_waymarker", 40, 8, 3, solid=False)
    P("cs_refugee_longhouse", 20, 16, 8)
    P("cs_stilt_bunkhouse", 52, 22, 7)
    P("cs_halcyon_inn", 26, 32, 9)
    P("cs_patched_cottage", 54, 38, 6)
    P("cs_inn_signpost", 32, 34, 3, solid=False)
    P("cs_camp_kettle", 32, 38, 2, solid=False)
    P("cs_washing_line", 44, 42, 3, solid=False)
    P("cs_trainers_hall", 48, 12, 8)
    # ---- the Pit: the lifts and hoist houses round the lip, the forge, crystal crates waiting to go up
    P("cs_lift_tower", 56, 58, 6)
    P("cs_lift_tower", 20, 60, 6)
    P("cs_lift_basket", 52, 86, 4)
    P("cs_crystal_forge", 66, 92, 7)
    P("ae_crystal_crates", 44, 54, 3)
    P("cs_crystal_winch", 60, 76, 4)
    P("cs_crystal_haul_cart", 46, 92, 3)
    P("cs_cutters_rack", 30, 46, 3)
    P("cs_crystal_saw_frame", 14, 46, 4)
    P("cs_spoil_pile", 24, 94, 3)
    # ---- the Assay Yard: the assay office, the tally house, the stalls, the skiff dock at the east end
    P("cs_research_hall", 86, 54, 8)
    P("cs_general_store", 104, 56, 8)
    P("cs_assay_table", 78, 84, 3)
    P("cs_cut_block_stack", 86, 92, 3)
    P("ae_supply_crates", 98, 92, 3)
    P("ae_skiff_dock", 112, 94, 6)
    P("cs_cut_crystal_lantern", 96, 66, 4, solid=False)
    P("cs_cut_crystal_lantern", 80, 66, 4, solid=False)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: crystal dust in the light, rising out of the pit
SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.2, "breathe": 0.10}
SCREEN_PARTICLES = {"sprites": ["p_mote_arcane"], "count": 6, "size": 0.4, "fall": -5, "wind": 2, "sway": 10,
                    "spin": 0}


def generate_low_hoist():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
