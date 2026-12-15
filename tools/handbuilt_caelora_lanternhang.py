"""
Hand-built Lanternhang (120x110): the Rootdark's town, hung under the Rootmat on the Mother Root
(project doc claude/caelora_24_48_brief.md).

Kyle, 15 Dec 2026: "Hangs upside down", the Hangfolk ("Forgotten Aetherians": the keepers who tended the islands' roots
and anchors, left below and forgotten by Aurelion's houses centuries ago), and the Gnawers as "a long war they're
losing". So Lanternhang is a town that has been hanging off one root for longer than Aurelion has kept records, and
is running out of rope.

Lumen Reach is round, Anchorhold is square, Loftwood hangs in a tree, Lowstair is a stair, Bracewell is a tipping
hillside. Lanternhang is a WHEEL: the Mother Root comes down through the middle, a collar of woven root is lashed round
it, and six platforms hang off the collar on rope bridges like the baskets of a chandelier, tied to their neighbours
round the rim. Lanterns everywhere, because there's no sun down here.

    the ladder (60,1) <- the Rootdark (118,198)
    The Landing ........... north: the ladder down from the Rootmat, the Ladderwarden's gate
    The Collar ............ the ring of woven root lashed round the Mother Root: the Root Speaker, the lamplighter, the
                            mail; everything else hangs off it
    The Lamplit Basket .... north-east: the inn (the Low Lamp) and the trainer
    The Glowcap Market .... east: the stalls, the provisioner and the trader
    The Drop Basket ....... south: the drying racks, the basket-lift down into the dark (the flight point)
    The Cradle ............ south-west: the homes, the cookfires
    The Weavers' Basket ... west: the rope-walks, where the town's rope is made and never fast enough

HARD CONTRACTS (world/portal_manager.py)
  portals  the Rootdark (60,1)
  NPC ids  lh_*: written by tools/build_rootdark_people.py from NPC_POSITIONS
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_lanternhang"
NAME = "Lanternhang"
W, H = 120, 110
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(60, 1): "The Rootdark"}
ARRIVALS = [(60, 5)]
LATER_PORTALS = {}
START = (60, 5)

ROOT_C = (60, 54)
#: the collar round the Mother Root, and the root itself through the middle
COLLAR_R = 20.0
ROOT_R = 9.5
#: the baskets: (cx, cy, rx, ry)
BASKETS = {
    "The Landing":         (60, 9, 16, 8),
    "The Lamplit Basket":  (99, 26, 16, 12),
    "The Glowcap Market":  (101, 78, 15, 12),
    "The Drop Basket":     (60, 99, 19, 9),
    "The Cradle":          (19, 82, 14, 12),
    "The Weavers' Basket": (19, 36, 14, 12),
}
#: the rope bridges: the spokes to the collar, then round the rim
BRIDGES = [
    ([(60, 15), (60, 36)], 2.2), ([(87, 33), (76, 43)], 2.2), ([(88, 72), (77, 64)], 2.2),
    ([(60, 92), (60, 72)], 2.2), ([(30, 76), (43, 64)], 2.2), ([(31, 42), (42, 47)], 2.2),
    ([(75, 9), (88, 18)], 1.8), ([(106, 37), (104, 67)], 1.8), ([(90, 87), (77, 96)], 1.8),
    ([(42, 96), (30, 89)], 1.8), ([(17, 70), (17, 48)], 1.8), ([(26, 26), (45, 10)], 1.8),
]


def _wob(gx, gy, amp=1.0):
    return amp * (1.0 * _puff(gx, gy, 2.7) + 0.4 * np.sin(0.47 * gx + 0.21 * gy) + 0.4 * np.sin(0.59 * gy - 0.33 * gx))


def _ell(gx, gy, cx, cy, rx, ry):
    return (np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2) - 1.0) * min(rx, ry)


def bridge_mask(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.shape(gx), 99.0)
    for pts, hw in BRIDGES:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw)
    return out


def land_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    c = np.hypot(gx - ROOT_C[0], gy - ROOT_C[1]) - COLLAR_R
    for (cx, cy, rx, ry) in BASKETS.values():
        c = np.minimum(c, _ell(gx, gy, cx, cy, rx, ry))
    return c + 0.8 * _wob(gx, gy)


def sea(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum(land_raw(gx, gy), bridge_mask(gx, gy) + 0.1 * _fbm(gx, gy, 1.0))
    edge = np.maximum.reduce([1.0 - gx, gx - (W - 0.5), -0.5 - gy, gy - (H - 1.0)])
    return np.maximum(land, edge * 3.0)


def plaza_field(P, wp):
    """The rope bridges, over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, land_raw(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


#: the Rootdark's sky, the cloud's light from below
SKY = {"far": "sky_far_dusk", "parallax": 0.30, "drift": 2.5, "wisps": 0.55, "sun": 0.10, "far_tiles": 10,
       "underside": 6.0, "side_drop": 3.6, "side_dark": 0.80, "side_col": (30, 24, 18), "lip_light": 14.0}

# ---------------------------------------------------------------- each basket's floor
_T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tiles")


def _tile(rel):
    return (os.path.join(_T, rel + ".png"), 0.5, None, None)


EXTRA_MATERIALS = {
    "deck":    ("lh_deck", _tile("caelora/ground/cs_rope_decking")),        # the market and the lamplit basket
    "boards":  ("lh_boards", _tile("caelora/ground/cs_heartwood_boards")),  # the collar, round the root
    "net":     ("lh_net", _tile("caelora/ground/cs_rope_net")),             # the weavers' basket
    "glow":    ("lh_glow", _tile("caelora/ground/cs_glow_moss")),           # the cradle's gardens
    "lashed":  ("lh_lashed", _tile("worldtree/ground/wt_lashed_planks")),   # the drop basket
}


def _basket(gx, gy, name, grow=0.0):
    from tools.bake_ashenvale import smoothstep
    cx, cy, rx, ry = BASKETS[name]
    return 1.0 - smoothstep(-1.0, 1.0, _ell(gx, gy, cx, cy, rx + grow, ry + grow))


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P.gx, P.gy
    rd = road_dist(gx, gy)
    on_road = smoothstep(-1.0, 0.4, rd)
    land = 1.0 - smoothstep(-1.5, 0.5, land_raw(gx, gy))
    collar = 1.0 - smoothstep(-1.0, 1.0, np.hypot(gx - ROOT_C[0], gy - ROOT_C[1]) - COLLAR_R)
    n = P.noise(5.0, "lh_mix", octaves=2)
    a = smoothstep(0.45, 0.62, n)
    return {
        "deck": (3.2 * np.maximum(_basket(gx, gy, "The Glowcap Market"), _basket(gx, gy, "The Lamplit Basket"))
                 * land - 0.6).astype(np.float32),
        "boards": (3.4 * collar * on_road * land - 0.6).astype(np.float32),
        "net": (3.0 * _basket(gx, gy, "The Weavers' Basket") * (1 - on_road) * (0.4 + 0.6 * a) * land
                - 0.6).astype(np.float32),
        "glow": (3.0 * _basket(gx, gy, "The Cradle") * (1 - on_road) * a * land - 0.8).astype(np.float32),
        "lashed": (3.2 * _basket(gx, gy, "The Drop Basket") * land - 0.6).astype(np.float32),
    }


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
#: the Mother Root, coming down through the middle of the town
MESAS = [(ROOT_C[0], ROOT_C[1], ROOT_R, ROOT_R * 0.9, 0.0)]
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(60, 9, 10, 5), (60, 99, 12, 6)]
CORRUPT_PATCHES = []
BURNED_PATCHES = []
BLUEBELL_PATCHES = [(24, 80, 4, 3), (104, 20, 3, 2)]
PAVED_PATCHES = []
LUSH = 0.0
DARK_SUPPRESS = 0.6
GRADE = (0.92, 0.82)
DROP = None
GAPS = [("ell", 60, 3, 4, 3)]

ROADS = {
    "ladder":   ([(60, 1), (60, 14), (60, 33)], 2.4),
    "collar":   ([(60, 33), (75, 39), (81, 54), (75, 69), (60, 75), (45, 69), (39, 54), (45, 39), (60, 33)], 2.2),
    "lamplit":  ([(76, 43), (88, 32), (99, 26)], 1.8),
    "market":   ([(77, 64), (90, 73), (101, 78)], 1.8),
    "drop":     ([(60, 75), (60, 99)], 2.0),
    "cradle":   ([(43, 64), (28, 78), (19, 82)], 1.8),
    "weavers":  ([(42, 47), (28, 40), (19, 36)], 1.8),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Lanternhang's people (tools/build_rootdark_people.py writes their records)
NPC_POSITIONS = {
    # the Landing
    "lh_ladderwarden":   (54, 10),    # keeps the ladder, counts who comes down it
    # the Collar
    "lh_root_speaker":   (66, 38),    # Root Speaker Ysolde, who speaks for the town
    "lh_lamplighter":    (44, 44),    # who keeps the lanterns lit, all of them, every night
    "lh_warden_widow":   (42, 62),    # a fallen warden's widow, still in his colours
    "lh_topsider":       (78, 60),    # an Earthborn who came down the hoist and stayed
    "mailbox_lh":        (70, 70),
    # the Lamplit Basket
    "lh_innkeeper":      (94, 22),    # the Low Lamp
    "lh_trainer":        (108, 30),
    # the Glowcap Market
    "lh_provisioner":    (96, 74),
    "lh_trader":         (108, 80),
    # the Drop Basket
    "lh_basketmaster":   (70, 100),   # works the basket-lift (the flight point)
    "pt_lanternhang_herbs": (48, 98),  # herbalism and alchemy, by the drying racks
    # the Cradle
    "pt_lanternhang_cook": (24, 76),  # cooking and fishing, at the cookfires
    "lh_grandmother":    (29, 74),    # the oldest woman in town, who remembers the last warden's oath
    # the Weavers' Basket
    "lh_ropewright":     (14, 32),    # makes the rope, never fast enough
    "lh_netmender":      (24, 42),    # mends the nets the town hangs from
}
RECRUIT_SPOTS = {}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}


def _rect(name):
    cx, cy, rx, ry = BASKETS[name]
    return (name, cx - rx, cy - ry, 2 * rx, 2 * ry, None)


SUBZONES = [("Lanternhang", 0, 0, W, H, None),
            ("The Collar", ROOT_C[0] - 21, ROOT_C[1] - 21, 42, 42, None)] + [_rect(n) for n in BASKETS]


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
                             "A town hung off one great root under the islands: a collar of woven root lashed round "
                             "the trunk, six baskets hanging off it on rope bridges, and lanterns everywhere, because "
                             "there's no sun down here.",
                             "Caelora - The Rootdark", PORTALS, ARRIVALS, NPC_POSITIONS)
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


#: what hangs below the baskets over the drop: more houses on longer ropes, gardens, stores, the lift's basket (deco)
HANGING = [
    ("cs_hanging_house", 36, 106, 8), ("cs_hanging_house", 88, 106, 9), ("cs_hanging_garden", 4, 96, 5),
    ("cs_root_cocoon", 116, 92, 5), ("cs_hanging_planter", 116, 44, 4), ("cs_hanging_garden", 3, 52, 5),
    ("cs_root_cocoon", 44, 24, 5), ("cs_hanging_planter", 80, 8, 4), ("vy_hanging_cage", 84, 88, 5),
]


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 1)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    for (n, x, y, h) in HANGING:
        L.deco(n, x, y, h, path_dir=_dir(n))
    # the Mother Root itself: root growth coming down over the trunk from above (deco, the trunk is the collision)
    for (n, x, y, h) in [("cs_root_wall", 60, 50, 13), ("cs_root_wall", 53, 57, 10), ("cs_root_wall", 67, 57, 10),
                         ("sk_trailing_roots", 60, 60, 9), ("cs_root_knot", 55, 49, 5), ("cs_root_knot", 66, 50, 5)]:
        L.deco(n, x, y, h, path_dir=_dir(n))
    # a lantern post at the collar end of every bridge
    for (x, y) in [(56, 36), (64, 36), (74, 42), (80, 62), (64, 72), (56, 72), (44, 66), (38, 48)]:
        P("cs_rope_rail_lantern", x, y, 4, solid=False, nudge=2)
    # ---- the Landing: the ladder's foot, the Ladderwarden's arch, lanterns on the rails
    P("cs_root_arch", 60, 12, 6, nudge=0, road_ok=True, allow_overlap=True, solid=False)
    P("cs_rope_rail_lantern", 50, 6, 4, solid=False)
    P("cs_rope_rail_lantern", 70, 6, 4, solid=False)
    P("cs_hanging_house", 72, 12, 10)
    P("dh_notice_board", 48, 12, 3)
    # ---- the Collar: the Root Speaker's seat at the root's foot, the lamp store, the mail, offerings at the root
    P("cs_root_heart", 52, 68, 7, nudge=1)
    P("wt_root_offerings", 50, 40, 4)
    P("cs_branch_lantern", 72, 44, 5, solid=False)
    P("cs_branch_lantern", 48, 66, 5, solid=False)
    P("cs_branch_lantern", 72, 66, 5, solid=False)
    P("cs_lantern_fungus", 42, 54, 5)
    P("cs_lantern_fungus", 78, 50, 5)
    # ---- the Lamplit Basket: the Low Lamp, its lanterns, the drill frame
    P("pw_stilt_house", 98, 20, 11)                # the Low Lamp
    P("cs_rope_rail_lantern", 88, 26, 4, solid=False)
    P("cs_hanging_house", 110, 22, 10)
    P("cs_hanging_planter", 104, 32, 4)
    P("cs_root_house", 90, 34, 8)
    P("dh_training_dummy", 100, 36, 3)
    P("dh_training_dummy", 106, 36, 3)
    # ---- the Glowcap Market: the stalls, the caps drying, the scales
    P("cs_herb_stall", 94, 82, 5)
    P("cs_crystal_stall", 104, 72, 5)
    P("dh_stall_cloth", 112, 76, 5)
    P("cs_glow_mushrooms", 98, 88, 3)
    P("cs_cider_barrel", 108, 86, 3)
    P("cs_hanging_house", 96, 70, 10, nudge=3)
    P("cs_rope_rail_lantern", 100, 88, 4, solid=False)
    # ---- the Drop Basket: the lift that goes down into the dark, the drying racks, the winch
    P("ae_chain_hoist", 76, 98, 8)
    P("cs_crystal_winch", 66, 104, 4)
    P("mu_hide_frame", 52, 102, 4)
    P("mu_hide_frame", 44, 100, 4)
    P("cs_hanging_house", 52, 92, 10)
    P("cs_root_house", 70, 94, 8)
    P("cs_rope_rail_lantern", 42, 96, 4, solid=False)
    # ---- the Cradle: the homes, the cookfires, the gardens
    P("cs_hanging_house", 14, 74, 10)
    P("cs_root_house", 26, 88, 9)
    P("cs_hanging_house", 10, 90, 10)
    P("cs_hanging_house", 8, 80, 9, nudge=3)
    P("cs_hanging_planter", 20, 92, 4)
    P("cs_glow_mushrooms", 30, 80, 3)
    # ---- the Weavers' Basket: the rope-walks, coils, the frames, the town's rope never enough
    P("cs_hanging_house", 12, 28, 10)
    P("cs_hanging_house", 28, 36, 9, nudge=3)
    P("cs_rope_ladder", 16, 46, 4, solid=False)
    P("mu_hide_frame", 26, 32, 4)
    P("cs_chain_pile", 28, 44, 3)
    P("ab_chain_coil", 10, 42, 3)
    P("cs_root_knot", 22, 46, 3)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


SCREEN_SHADE = {"layer": "shade_canopy_dapple", "strength": 0.25}
SCREEN_LIGHT = {"layer": "light_cave_skylight", "strength": 0.18, "breathe": 0.12}
SCREEN_PARTICLES = {"sprites": ["p_seed_glow"], "count": 4, "size": 0.35, "fall": -5, "wind": 4, "sway": 8,
                    "spin": 0}


def generate_lanternhang():
    L = build_layout()
    register_baked(L.zone)
    L.zone.shade = dict(SCREEN_SHADE)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
