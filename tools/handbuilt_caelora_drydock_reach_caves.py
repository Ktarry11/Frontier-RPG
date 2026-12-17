"""
Hand-built underground of the Drydock Reach (project doc claude/caelora_24_48_brief.md). Kyle's standing rules: rooms
with loops, no hallway simulators, no blobs, shapes that vary from the caves before (drawer-stacks, a zigzag tear, a
spiral, a branching growth, nested rings, a processional, a switchback, a ladder, a braided channel, a starburst, a
herringbone, a circuit, a comb, a figure eight, a honeycomb), and "zones in zones": each cave has a part that doesn't
look like the rest.

  THE HOLLOW BOLE     under the Felling, 41-42: one boss.
                      NATURAL, A FALLEN TRUNK AND ITS TANGLE. The biggest windwood on the Reach fell before anyone
                      could cut it, and it's hollow: one long trunk running corner to corner, swelling into knot
                      chambers where branches broke off, the stubs of those branches reaching off it, and at its foot
                      the root ball, a tangle of root tunnels crossing over and under each other (the zone in the
                      zone) where the thing that hollowed it lives.

  THE BALLAST HOLD    inside a condemned hull in the Breakers' Yard, 43-44, the Reach's story cave: one boss.
                      MAN-MADE, TWO DECKS. A hull the breakers haven't got to yet, laid on its keel: the upper deck
                      cut into compartments by its bulkheads, each opening into the next, and below it the hold, one
                      long dark space, the hatches joining them. Salvagers have taken the hold over (the zone in the
                      zone), and they aren't the breakers.

  THE SLAG RUN        under the Foundry, 44-45: one boss.
                      MAN-MADE, A FAN. Every furnace on the Foundry drains its slag down a channel cut in the rock,
                      and the channels run together as they fall, a fan of narrow runs joining into one broad run that
                      pools in the old casting pit at the bottom (the zone in the zone), where the slag never cools.

HARD CONTRACTS (world/portal_manager.py)
  the Hollow Bole     (6,2)   <-> the Reach (14,186), the Felling's foot
  the Ballast Hold    (48,1)  <-> the Reach (110,4), the Breakers' north tip
  the Slag Run        (44,1)  <-> the Reach (219,126), the Foundry's south-east corner
"""
import math
import os

from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube
from tools.handbuilt_caelora_canopy_caves import _near_walkable, _place

PARENT = "The Drydock Reach"
BOLE = "The Hollow Bole"
HOLD = "The Ballast Hold"
SLAG = "The Slag Run"

_PROP_INDEX = {}


def _dir(name):
    for d in ("assets/tiles/sky/props/", "assets/tiles/caelora/props/", "assets/buildings/"):
        if os.path.exists(f"{d}{name}.png"):
            return d
    if not _PROP_INDEX:
        import glob
        for path in glob.glob("assets/tiles/*/props/*.png"):
            _PROP_INDEX.setdefault(os.path.basename(path)[:-4], os.path.dirname(path) + "/")
    if name in _PROP_INDEX:
        return _PROP_INDEX[name]
    raise FileNotFoundError(name)


def _snapped(zone, L):
    def P(name, x, y, h, solid="core"):
        p = _near_walkable(zone, x, y, rad=3)
        return L.prop(name, p[0], p[1], h, where=_dir(name), solid=solid) if p else L.skipped.append((name, x, y))
    return P


def _rect(b, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            b._open(x, y)


def _seg(b, a, z, w):
    """A cut passage: straight, square-ish, the width w."""
    (ax, ay), (zx, zy) = a, z
    if ax == zx:
        _rect(b, int(ax - w // 2), min(ay, zy), int(ax + (w - 1) // 2), max(ay, zy))
    elif ay == zy:
        _rect(b, min(ax, zx), int(ay - w // 2), max(ax, zx), int(ay + (w - 1) // 2))
    else:
        tube(b, [a, z], w / 2, w / 2, ph=0.0)


# ============================================================================================ THE HOLLOW BOLE
BOLE_SIZE = (96, 88)
BOLE_PORTAL = (6, 2)
BOLE_BAKED = "assets/tiles/sky/baked_hollow_bole"
BOLE_BOSSES = {}
BOLE_CHESTS = []
BOLE_ROOMS = {}
#: the trunk, from where it broke (the way in, north-west) to the root ball (south-east)
TRUNK = [(8, 8), (26, 22), (46, 38), (62, 52), (72, 62)]
#: the knot chambers along the trunk, where branches tore off: (x, y, r)
#: (x, y, r): each bulges off the trunk's north-east side, where a branch tore out and took the wall with it
KNOTS = [(30, 14, 7), (50, 30, 8), (64, 42, 6)]
#: the broken branch stubs, each running off a knot and thinning out: (start, end)
STUBS = [((22, 24), (8, 46)), ((30, 14), (46, 4)), ((40, 42), (26, 66)), ((50, 30), (74, 16)),
         ((56, 56), (44, 80))]
#: the root ball: root tunnels crossing over each other round the heart of it
ROOT_HEART = (76, 68)
ROOTS = [[(64, 58), (80, 62), (90, 76)], [(68, 78), (76, 58), (88, 56)], [(62, 70), (78, 74), (86, 84)],
         [(70, 56), (72, 84)], [(80, 56), (82, 82), (66, 84)]]


def build_bole():
    W, H = BOLE_SIZE
    zone = Tilemap(BOLE, W, H, "The inside of the biggest windwood on the Reach, fallen and hollow: one long trunk "
                               "swelling into knot chambers where branches broke off, the stubs reaching off it, and "
                               "at its foot the root ball, a tangle of root tunnels round its rotten heart.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = BOLE_PORTAL
    L = CaveLayout(zone, (px + 2, py + 3))
    b = L.b
    tube(b, [(px, py), TRUNK[0]], 6.0, 6.0, ph=0.2)                         # in where the trunk broke open
    tube(b, TRUNK, 12.0, 9.0, ph=0.6)                                         # the trunk: wide, wobbling, hollow
    for (x, y, r) in KNOTS:
        cavern(b, x, y, r + 1, r, 40, ph=x * 0.09)
    for (a, z) in STUBS:
        tube(b, [a, z], 5.6, 4.0, ph=a[0] * 0.13)                            # each stub thins as it goes out
        cavern(b, z[0], z[1], 5, 4, 0, ph=z[1] * 0.1)                        # and ends in a little hollow
    for pts in ROOTS:
        tube(b, pts, 5.6, 5.0, ph=pts[0][0] * 0.11)
    cavern(b, ROOT_HEART[0], ROOT_HEART[1], 7, 6, 20, ph=0.9)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Trunk": (6, 6, 60, 50), "The Root Ball": (60, 54, 34, 32), "The Pith": (68, 61, 16, 14)}
    for i, (x, y, r) in enumerate(KNOTS):
        rooms[f"Knot {i + 1}"] = (x - r, y - r, 2 * r, 2 * r)
    chests = [STUBS[0][1], STUBS[3][1], STUBS[4][1]]
    _place(zone, L, BOLE, "Grandfather Pith", ROOT_HEART, chests, rooms, BOLE_BOSSES, BOLE_CHESTS, BOLE_ROOMS)
    return zone, L


def dress_bole(zone, L):
    """Fungus in the knots, sap and splinters, the root ball's glowing rot."""
    P = _snapped(zone, L)
    for (x, y, _r) in KNOTS:
        P("stv_stump_fungus", x + 3, y + 2, 3)
    for (a, z) in STUBS[::2]:
        P("cs_rot_stump", z[0], z[1] + 1, 3)
    P("wt_lightning_stump", 46, 38, 4)
    P("fe_shelf_stump", ROOT_HEART[0] + 6, ROOT_HEART[1] - 3, 4)
    P("stv_stump_fungus", ROOT_HEART[0] - 6, ROOT_HEART[1] + 2, 3)
    return zone, L


def build_bole_full():
    zone, L = build_bole()
    dress_bole(zone, L)
    L.finish([BOLE_PORTAL] + list(BOLE_BOSSES.values()) + BOLE_CHESTS)
    return zone, L


BOLE_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.44},
                    light={"layer": "light_golden_canopy", "strength": 0.12, "breathe": 0.12})


def generate_bole():
    zone, _L = build_bole_full()
    register_baked(zone, BOLE_BAKED)
    for k, v in BOLE_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE BALLAST HOLD
HOLD_SIZE = (96, 80)
HOLD_PORTAL = (48, 1)
HOLD_BAKED = "assets/tiles/sky/baked_ballast_hold"
HOLD_BOSSES = {}
HOLD_CHESTS = []
HOLD_ROOMS = {}
#: the two decks, each the hull's plan: the upper deck on top, the hold under it (drawn below it on the map)
DECK_Y, HOLD_Y = 22, 58
DECK_HALF, HOLD_HALF = 11, 9
STERN_X, BOW_X = 8, 88
#: the upper deck's bulkheads, each with a doorway through it
BULKHEADS = [22, 36, 50, 64, 76]
#: the hatches down into the hold
HATCHES = [16, 44, 70]
SALVAGE_BOSS = (60, HOLD_Y)


def _hull_half(x, half):
    t = (x - STERN_X) / (BOW_X - STERN_X)
    return half * (0.75 + 0.25 * math.sin(math.pi * min(t, 0.6) / 0.6)) if t < 0.6 else half * (1 - ((t - 0.6) / 0.4) ** 1.6)


def _deck(b, y_mid, half, bulkheads=()):
    for x in range(STERN_X, BOW_X + 1):
        h = _hull_half(x, half)
        if h < 1.0:
            continue
        if any(abs(x - bx) <= 1 for bx in bulkheads):
            _rect(b, x, int(y_mid - 2), x, int(y_mid + 2))                    # the bulkhead's doorway, through 3 tiles of timber
            continue
        _rect(b, x, int(round(y_mid - h)), x, int(round(y_mid + h)))


def build_hold():
    W, H = HOLD_SIZE
    zone = Tilemap(HOLD, W, H, "A condemned hull in the Breakers' Yard, laid on its keel: the upper deck cut into "
                               "compartments by its bulkheads, and below it the hold, one long dark space, the "
                               "hatches joining them. Salvagers have taken the hold.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = HOLD_PORTAL
    L = CaveLayout(zone, (px, py + 3))
    b = L.b
    _seg(b, (px, 0), (px, DECK_Y - DECK_HALF + 2), 6)                         # down the gangway onto the deck
    _deck(b, DECK_Y, DECK_HALF, BULKHEADS)
    _deck(b, HOLD_Y, HOLD_HALF)
    for x in HATCHES:
        _seg(b, (x, DECK_Y), (x, HOLD_Y), 6)                                  # the hatches and their ladders
    # the hold's bilge: a lower run under the keel at the bow end, where the salvagers keep what they've taken
    tube(b, [(52, HOLD_Y + 6), (60, HOLD_Y + 12), (68, HOLD_Y + 14), (80, HOLD_Y + 8)], 6.4, 6.0, ph=0.4)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Upper Deck": (STERN_X, DECK_Y - DECK_HALF, BOW_X - STERN_X, 2 * DECK_HALF),
             "The Hold": (STERN_X, HOLD_Y - HOLD_HALF, BOW_X - STERN_X, 2 * HOLD_HALF),
             "The Bilge": (50, HOLD_Y + 2, 32, 16)}
    edges = [STERN_X] + BULKHEADS + [BOW_X]
    for i in range(len(edges) - 1):
        rooms[f"Compartment {i + 1}"] = (edges[i], DECK_Y - DECK_HALF, edges[i + 1] - edges[i], 2 * DECK_HALF)
    chests = [(12, DECK_Y + 6), (82, DECK_Y), (66, HOLD_Y + 13)]
    _place(zone, L, HOLD, "Salvage-Master Idris Kade", SALVAGE_BOSS, chests, rooms, HOLD_BOSSES, HOLD_CHESTS,
           HOLD_ROOMS)
    return zone, L


def dress_hold(zone, L):
    """Cargo and old fittings on the deck, the salvagers' camp in the hold: crates, chain, what they've stripped."""
    P = _snapped(zone, L)
    for x in (14, 30, 58, 72):
        P("ae_crystal_crates", x, DECK_Y - 6, 3)
    P("ab_chain_coil", 42, DECK_Y + 6, 2)
    P("ab_rivet_bin", 28, DECK_Y + 6, 3)
    P("shipwreck_fragment", 82, DECK_Y - 2, 3)
    for x in (22, 38, 74):
        P("ab_ore_cart", x, HOLD_Y + 3, 3)
    P("ae_crystal_crates", 60, HOLD_Y + 12, 3)
    P("ab_cage", 70, HOLD_Y + 10, 4)
    P("ab_war_table", 52, HOLD_Y - 4, 3)
    return zone, L


def build_hold_full():
    zone, L = build_hold()
    dress_hold(zone, L)
    L.finish([HOLD_PORTAL] + list(HOLD_BOSSES.values()) + HOLD_CHESTS)
    return zone, L


HOLD_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                    light={"layer": "light_ember_underglow", "strength": 0.10, "breathe": 0.16})


def generate_hold():
    zone, _L = build_hold_full()
    register_baked(zone, HOLD_BAKED)
    for k, v in HOLD_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE SLAG RUN
SLAG_SIZE = (92, 84)
SLAG_PORTAL = (44, 1)
SLAG_BAKED = "assets/tiles/sky/baked_slag_run"
SLAG_BOSSES = {}
SLAG_CHESTS = []
SLAG_ROOMS = {}
#: the furnace mouths along the top, each draining down its own channel
MOUTHS = [(8, 10), (24, 6), (44, 8), (64, 6), (82, 10)]
#: where the channels join: pairs meet, then the pairs meet, then the broad run goes down to the pit
JOINS = [(18, 30), (44, 28), (70, 30), (34, 48), (58, 48)]
RUN = [(46, 56), (46, 66)]
CASTING_PIT = (46, 72, 11)


def build_slag():
    W, H = SLAG_SIZE
    zone = Tilemap(SLAG, W, H, "The Foundry's slag drains: a fan of narrow channels cut from the furnace mouths, "
                               "running together as they fall into one broad run that pools in the old casting pit, "
                               "where the slag never cools.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = SLAG_PORTAL
    L = CaveLayout(zone, (px, py + 3))
    b = L.b
    _seg(b, (px, 0), (px, 8), 6)                                              # down the drain-keepers' stair
    _rect(b, 4, 5, 88, 12)                                                    # the furnace gallery along the top
    for (x, y) in MOUTHS:
        cavern(b, x, y, 3, 3, 0, ph=x * 0.1)
    # the fan: each mouth drains to a first join, the first joins to the second, the second to the run
    first = {0: 0, 1: 0, 2: 1, 3: 2, 4: 2}
    for i, (x, y) in enumerate(MOUTHS):
        tube(b, [(x, y), JOINS[first[i]]], 5.0, 4.6, ph=x * 0.07)
    tube(b, [JOINS[0], JOINS[3]], 5.4, 5.2, ph=0.3)
    tube(b, [JOINS[1], JOINS[3]], 5.4, 5.2, ph=0.5)
    tube(b, [JOINS[1], JOINS[4]], 5.4, 5.2, ph=0.7)
    tube(b, [JOINS[2], JOINS[4]], 5.4, 5.2, ph=0.9)
    for (x, y) in JOINS:
        cavern(b, x, y, 4, 3, 20, ph=y * 0.1)
    tube(b, [JOINS[3], RUN[0]], 6.0, 6.0, ph=0.2)
    tube(b, [JOINS[4], RUN[0]], 6.0, 6.0, ph=0.4)
    tube(b, RUN, 9.0, 9.0, ph=0.6)                                           # the broad run
    cavern(b, CASTING_PIT[0], CASTING_PIT[1], CASTING_PIT[2], CASTING_PIT[2] - 3, 0, ph=1.1)
    # a ledge round the pit's east side, cut for the old casting crews, back up to the gallery
    tube(b, [(56, 76), (64, 72), (72, 66), (80, 60), (82, 50), (84, 40), (84, 30), (83, 20), (82, 12)], 5.2, 5.0,
         ph=1.4)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Furnace Gallery": (6, 4, 80, 9), "The Casting Pit": (CASTING_PIT[0] - 11, CASTING_PIT[1] - 9, 22, 18),
             "The Broad Run": (40, 50, 12, 18), "The Founders' Ledge": (76, 14, 10, 50)}
    for i, (x, y) in enumerate(JOINS):
        rooms[f"Join {i + 1}"] = (x - 4, y - 3, 8, 6)
    chests = [(8, 10), (82, 10), (82, 32)]
    _place(zone, L, SLAG, "Clinkerhide", CASTING_PIT[:2], chests, rooms, SLAG_BOSSES, SLAG_CHESTS, SLAG_ROOMS)
    return zone, L


def dress_slag(zone, L):
    """Slag heaps and old moulds down the channels, crucibles at the gallery, the pit's rim."""
    P = _snapped(zone, L)
    for (x, y) in JOINS[::2]:
        P("ab_slag_heap", x + 3, y + 1, 3)
    P("ab_crucible", 24, 9, 4)
    P("ab_crucible", 64, 9, 4)
    P("ab_casting_mould", 36, 48, 3)
    P("ab_slag_heap", 58, 78, 3)
    P("ab_quench_tank", 80, 46, 3)
    return zone, L


def build_slag_full():
    zone, L = build_slag()
    dress_slag(zone, L)
    L.finish([SLAG_PORTAL] + list(SLAG_BOSSES.values()) + SLAG_CHESTS)
    return zone, L


SLAG_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.46},
                    light={"layer": "light_ember_underglow", "strength": 0.22, "breathe": 0.24})


def generate_slag():
    zone, _L = build_slag_full()
    register_baked(zone, SLAG_BAKED)
    for k, v in SLAG_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


CAVES = {BOLE: generate_bole, HOLD: generate_hold, SLAG: generate_slag}
