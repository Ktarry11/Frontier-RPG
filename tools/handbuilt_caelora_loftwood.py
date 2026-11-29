"""
Hand-built Loftwood (120x110): the Gilded Canopy's hanging village, 10-16 (Kyle's town rule: one town per open map, on
its own map, as the hub; docs/gilded_canopy_brief.md). Kyle, 28 Nov 2026: "A hanging village", "Tree-keepers", and from
Anchorhold, "Try to have variety. With town layout".

Lumen Reach is round, round a green; Anchorhold is square and straight; Loftwood is hung in a tree. The Sunmother's
trunk fills the middle of the map, and the village is a ring walk round it with platforms hung out in the boughs on
every side, each on its own plank walk, the sky showing between them. You come up the lift from the forest floor at the
south and step off onto the ring. The Keepers of the Bough run it, and they're split down the middle over the surge:
the Bloomwardens' gardens in the south-east, the Pruners' lodge in the south-west, and the keepers' hall at the top.

ORIENTATION FOLLOWS THE OVERWORLD. The lift basket stands at the Sunmother's foot on the Gilded Canopy, so you come up
at the village's SOUTH edge.

    the lift (60,104), south <- the Sunmother's foot on the Gilded Canopy (98,58)
    the Lift Landing ...... where the lift comes up, and the walk onto the ring
    the Ring .............. the walk round the Sunmother's trunk
    the Keepers' Hall ..... north: the order's hall, the Elder-Keeper and the Shearwarden argue here
    the Treehouse Inn ..... north-east: the inn and the mail
    the Canopy Market ..... east: the shop, the stalls, the forge, the vault
    the Bloomwarden Gardens south-east: hanging gardens left to grow as they like
    the Pruners' Lodge .... south-west: shears and saws, the cut-back crews
    the Infirmary ......... west: the healers' platform
    the Skiff Bough ....... north-west: the flight point, out on the highest branch

HARD CONTRACTS (world/portal_manager.py)
  portal   (60,104) <-> The Gilded Canopy (98,58): arrive (60,101) coming in, (98,61) going out
  NPC ids  lw_*: written by tools/build_gilded_canopy_people.py from NPC_POSITIONS
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob as _wob_lens

BAKED_DIR = "assets/tiles/sky/baked_loftwood"
NAME = "Loftwood"
W, H = 120, 110
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"

PORTALS = {(60, 104): "The Gilded Canopy"}
ARRIVALS = [(60, 101)]
LATER_PORTALS = {}
START = (60, 101)

#: the Sunmother's trunk and the ring walk round it
TRUNK = (60, 52)
RING = (10.0, 20.0)
#: the platforms hung in the boughs: name -> polygon
PLATFORMS = {
    "hall":    [(44, 6), (76, 6), (80, 18), (72, 26), (48, 26), (40, 18)],
    "inn":     [(90, 14), (110, 16), (114, 30), (104, 38), (88, 34), (86, 24)],
    "market":  [(94, 50), (116, 48), (118, 70), (108, 78), (92, 72)],
    "gardens": [(80, 84), (100, 82), (106, 96), (92, 104), (78, 98)],
    "landing": [(50, 88), (70, 88), (72, 100), (60, 106), (48, 100)],
    "pruners": [(14, 80), (36, 80), (40, 94), (26, 102), (12, 94)],
    "infirm":  [(4, 44), (24, 42), (28, 58), (20, 68), (4, 64)],
    "skiff":   [(6, 10), (26, 8), (32, 20), (24, 30), (8, 28)],
}
#: the plank walks: each platform to the ring, and a few platform to platform
WALKS = [
    ([(60, 26), (60, 33)], 2.2),        # the hall
    ([(90, 30), (74, 38)], 2.0),        # the inn
    ([(94, 60), (80, 56)], 2.2),        # the market
    ([(84, 88), (72, 68)], 2.0),        # the gardens
    ([(60, 88), (60, 71)], 2.6),        # the landing, the main walk up
    ([(34, 84), (46, 68)], 2.0),        # the pruners
    ([(26, 52), (40, 52)], 2.0),        # the infirmary
    ([(26, 24), (46, 38)], 1.8),        # the skiff bough, out on the highest branch
    ([(80, 14), (88, 22)], 1.6),        # the hall to the inn
    ([(108, 38), (106, 50)], 1.6),      # the inn to the market
    ([(16, 68), (20, 82)], 1.6),        # the infirmary to the pruners
    ([(60, 106), (60, 110)], 2.0),      # the lift's shaft
]

#: Kyle, 28 Nov 2026: over golden forests, not cloud, "So it looks like layers of trees" (tools/make_canopy_backdrop.py):
#: the forest floor's canopy far below, two looser layers of crowns above it, mist between, each at its own speed
SKY = {"layers": [
    {"name": "canopy_far", "tiles": 9, "parallax": 0.22, "drift": 0.0, "mist": 0.30},
    {"name": "canopy_mid", "tiles": 13, "parallax": 0.42, "drift": 0.0, "mist": 0.18},
    {"name": "canopy_near", "tiles": 19, "parallax": 0.62, "drift": 0.0},
], "sun": 0.5, "underside": 4.0}


def _wob(gx, gy):
    return 0.35 * _wob_lens(gx, gy)


def walk_mask(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.shape(gx), 99.0)
    for pts, hw in WALKS:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw)
    return out


def _ring(gx, gy):
    d = np.hypot(np.asarray(gx, float) - TRUNK[0], (np.asarray(gy, float) - TRUNK[1]) * 1.05)
    return np.maximum(RING[0] - d, d - RING[1])


def sea(gx, gy):
    """Everything that isn't the ring, a platform or a walk is the drop through the boughs."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    pl = np.minimum.reduce([_poly(gx, gy, P) for P in PLATFORMS.values()]) + _wob(gx, gy)
    land = np.minimum.reduce([pl, _ring(gx, gy), walk_mask(gx, gy)])
    edge = np.maximum.reduce([1.0 - gx, gx - (W - 2.0), 1.0 - gy, gy - (H + 1.0)])
    return np.maximum(land, edge * 3.0)


def plaza_field(P, wp):
    """The plank walks and the ring are boards (the "plaza" layer); the platforms keep their own floors."""
    from tools.bake_ashenvale import smoothstep
    return 1.9 * np.maximum(1.0 - smoothstep(-0.4, 1.2, walk_mask(P.gx, P.gy)),
                            1.0 - smoothstep(-0.4, 1.2, _ring(P.gx, P.gy)))


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(60, 96, 8, 5)]
CORRUPT_PATCHES = []
BURNED_PATCHES = []
#: the Bloomwardens' gardens grow wild; moss on the hall's platform
BLUEBELL_PATCHES = [(92, 92, 9, 7), (60, 14, 6, 3)]
PAVED_PATCHES = [(60, 16, 10, 5), (100, 26, 7, 5), (104, 62, 8, 7), (60, 96, 6, 4), (24, 90, 7, 5), (16, 54, 6, 5),
                 (18, 18, 6, 5)]
LUSH = 0.0
GRADE = None
DROP = None
GAPS = [("ell", 60, 101, 4, 3)]

ROADS = {
    "ring_n":   ([(60, 34), (72, 37), (78, 46)], 2.2),
    "ring_e":   ([(78, 46), (80, 58), (72, 68)], 2.2),
    "ring_s":   ([(72, 68), (60, 71), (48, 68)], 2.2),
    "ring_w":   ([(48, 68), (40, 58), (42, 46), (48, 37), (60, 34)], 2.2),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Loftwood's people (tools/build_gilded_canopy_people.py writes their records)
NPC_POSITIONS = {
    "lw_envoy": (48, 55),  # the Horde envoy (29 Nov 2026)
    # the Lift Landing
    "lw_lift_keeper":    (54, 96),     # townsfolk: the lift-keeper
    # the Keepers' Hall
    "lw_sylvane":        (52, 18),     # Elder-Keeper Sylvane Rook, of the Bloomwardens
    "lw_halden":         (68, 18),     # Shearwarden Halden Moor, of the Pruners
    "lw_oriel":          (60, 22),     # Archivist Oriel Fane, who keeps the order's records of the trees
    # the Treehouse Inn
    "lw_innkeeper":      (98, 30),     # the inn
    "mailbox_lw_innkeeper": (104, 32),
    "pt_loft_hearth":    (92, 28),     # cooking and fishing
    # the Canopy Market
    "lw_provisioner":    (100, 68),    # food and drink
    "lw_trader":         (108, 64),    # goods
    "lw_banker":         (112, 56),    # the vault
    "pt_loft_forge":     (98, 56),     # mining and blacksmithing
    "pt_loft_cloth":     (104, 72),    # tailoring, leatherworking and skinning
    "ct_loftwood":       (96, 62),     # the class trainer
    # the Bloomwarden Gardens
    "lw_petra":          (90, 92),     # Gardener Petrel Quill, of the Bloomwardens
    "pt_loft_herbs":     (96, 98),     # herbalism and alchemy
    # the Pruners' Lodge
    "lw_garrick":        (26, 88),     # Cutter Garrick Holm, of the Pruners
    # the Infirmary
    "lw_mender":         (12, 52),     # Mender Rosalind Lark, an Earthborn who runs the infirmary
    # the Skiff Bough
    "lw_skiffmaster":    (16, 18),     # the flight point
}
#: Nadim Saab keeps the infirmary's burns ward (Sheet 8's healer, 15); placed after the route's zones
RECRUIT_SPOTS = {"nadim_saab": (18, 60)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
SUBZONES = [
    ("Loftwood", 0, 0, W, H, None),
    ("The Ring", 36, 30, 48, 44, None),
    ("The Keepers' Hall", 38, 2, 44, 26, None),
    ("The Treehouse Inn", 84, 10, 34, 30, None),
    ("The Canopy Market", 88, 44, 32, 36, None),
    ("The Bloomwarden Gardens", 74, 80, 36, 28, None),
    ("The Lift Landing", 46, 84, 28, 26, None),
    ("The Pruners' Lodge", 8, 76, 36, 30, None),
    ("The Infirmary", 0, 38, 32, 34, None),
    ("The Skiff Bough", 0, 2, 36, 30, None),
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
                             "The hanging village in the boughs of the Sunmother, the oldest golden tree on Caelora's "
                             "north: a ring walk round its trunk and platforms hung out on every side.",
                             "Caelora - The Gilded Canopy", PORTALS, ARRIVALS, NPC_POSITIONS)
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


def dress(L):
    def B(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 1)
        return L.prop(n, x, y, h, path_dir=BLD, **kw)

    def C(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 1)
        return L.prop(n, x, y, h, path_dir=CSP, **kw)

    # ---- the Sunmother's trunk in the middle of everything, drawn over the hole the ring goes round
    L.z.add_landmark(f"{CSP}cs_colossal_trunk.png", TRUNK[0] - 16, TRUNK[1] - 30, 32, 42, solid=False)
    # ---- the Lift Landing: the lift basket, lanterns, the walk up to the ring
    C("cs_lift_basket", 66, 100, 4)
    C("cs_branch_lantern", 54, 90, 4)
    C("cs_branch_lantern", 66, 90, 4)
    C("cs_rope_ladder", 50, 98, 3)
    # ---- the Ring: lanterns hung on the walk round the trunk, a spirit post at each quarter
    for (x, y) in ((60, 35), (79, 52), (60, 70), (41, 52)):
        C("cs_spirit_post", x, y, 3, solid=False, nudge=0, road_ok=True)
    # ---- the Keepers' Hall: the order's lodge, its records, the two sides' banners either side
    B("cs_keepers_lodge", 60, 14, 9)
    C("cs_hanging_garden", 46, 20, 3)
    C("cs_offering_bowl", 74, 20, 2)
    C("cs_notetaking_desk", 64, 24, 3)
    # ---- the Treehouse Inn: the inn on its platform, the sign, the tables
    B("cs_treehouse_inn", 100, 24, 10)
    C("cs_inn_signpost", 92, 34, 4)
    C("cs_cider_barrel", 108, 30, 2)
    # ---- the Canopy Market: the canopy shop round its trunk, the stalls, the forge, the vault
    B("cs_canopy_shop", 104, 58, 8)
    B("cs_town_vault", 112, 68, 6)
    C("cs_fruit_stall", 98, 72, 3)
    C("cs_herb_stall", 110, 74, 3)
    C("cs_crystal_stall", 96, 52, 3)
    # ---- the Bloomwarden Gardens: hanging gardens let grow as they like, pod houses in the green
    B("cs_hanging_house", 98, 90, 8)
    C("cs_hanging_garden", 84, 90, 4)
    C("cs_hanging_garden", 88, 100, 4)
    C("cs_gold_fern", 102, 98, 2, solid=False)
    C("cs_mote_bush", 82, 96, 2, solid=False)
    # ---- the Pruners' Lodge: the cutters' lodge, cut branches stacked, the shears' rack
    B("cs_root_house", 24, 86, 7)
    C("cs_fallen_branch", 34, 92, 3)
    C("cs_rot_stump", 16, 90, 3)
    C("cs_walk_platform", 30, 98, 3)
    # ---- the Infirmary: a pod house for the ward, cots outside, the herb rack
    C("cs_pod_house", 14, 50, 6)
    C("cs_mismatched_chairs", 22, 56, 3, solid=False)
    C("cs_herb_stall", 8, 60, 3)
    # ---- the Skiff Bough: the observatory platform out on the highest branch, the skiff's mooring
    B("cs_branch_observatory", 16, 14, 8)
    C("cs_chain_anchor", 26, 22, 3)
    C("cs_branch_lantern", 10, 24, 3)
    # ---- Kyle's CS15 (28 Nov 2026): the lift's pulley, the keepers' totems, rope rails with lanterns, chimes and
    # planters hung from the boughs, the gardens' drying racks, a swing, a shrine to the tree
    C("cs_lift_pulley", 54, 102, 5)
    C("cs_keepers_totem", 50, 10, 4)
    C("cs_keepers_totem", 70, 10, 4)
    C("cs_rope_rail_lantern", 56, 84, 3, solid=False)
    C("cs_rope_rail_lantern", 64, 84, 3, solid=False)
    C("cs_leaf_chimes", 112, 22, 3, solid=False)
    C("cs_hanging_planter", 88, 18, 3, solid=False)
    C("cs_herb_drying_rack", 104, 94, 4)
    C("cs_bough_swing", 30, 92, 4, solid=False)
    C("cs_branch_shrine", 64, 16, 4)
    C("cs_leaf_chimes", 20, 10, 3, solid=False)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


SCREEN_LIGHT = {"layer": "light_golden_canopy", "strength": 0.3, "breathe": 0.14}
SCREEN_PARTICLES = {"sprites": ["p_petal_gold", "p_leaf_elven"], "count": 7, "size": 0.45, "fall": 9, "wind": 12,
                    "sway": 18, "spin": 40}


def generate_loftwood():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
