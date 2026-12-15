"""
Hand-built underground of the Stonefallen (project doc claude/caelora_24_48_brief.md). Kyle's standing rules: rooms with
loops, no hallway simulators, no blobs, shapes that vary from the caves before (the Fields had a grid of drawer-stacks,
a zigzag tear and a spiral; the Rootdark a branching growth, nested rings and a processional), and "zones in zones":
each cave has a part that doesn't look like the rest.

  THE SLEEPING TOMB  off the Giants' Steps (150,18), 33, a cave: one boss.
                     MAN-MADE, A SWITCHBACK. A Kharad tomb dug at a giant's scale: three long landings stacked one above
                     the next, joined by stairs at alternate ends so the way up zigzags, burial niches along every
                     landing, and the Sleeping Chamber at the top where the tombwarden keeps his post. The ice broke in
                     on the east side: the Ice Breach is a raw frozen grotto from the first landing straight up to the
                     third, so the climb loops.

  THE RIME CELLARS   under the Rimefields (176,196), 34, a cave: one boss.
                     MAN-MADE, A LADDER. The giants' grain cellars: two long barrel cellars side by side, joined by
                     cross halls like the rungs of a ladder, the Granary Hall across the top. At the bottom the
                     icevein crawlers bored up out of the cold and made a nest: the Bored Warren is all round frozen
                     chambers, nothing square left in it, and their tunnels cut across one rung on the slant.

  THE SNAPPED CHAIN  under the Chainfall (70,128), 35-36, the Stonefallen's story cave: one boss.
                     NATURAL, A BRAIDED RIVER OF ICE. Where one of the titan's chains tore out of its anchor, the
                     Breath poured down the hole and froze into a glacier channel that winds east through the rock. It's
                     wide, and ice islands stand in it and split it into lanes, with frozen side grottoes off its banks.
                     At its end is the Torn Anchor, the socket the chain came out of, and what broke it.

HARD CONTRACTS (world/portal_manager.py)
  the Sleeping Tomb  (44,84) <-> the Stonefallen (150,18)
  the Rime Cellars   (45,1)  <-> the Stonefallen (176,196)
  the Snapped Chain  (1,44)  <-> the Stonefallen (70,128)
"""
import math
import os

from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube
from tools.handbuilt_caelora_canopy_caves import _near_walkable, _place

PARENT = "The Stonefallen"
TOMB = "The Sleeping Tomb"
CELLARS = "The Rime Cellars"
CHAIN = "The Snapped Chain"

_PROP_INDEX = {}


def _dir(name):
    for d in ("assets/tiles/caelora/props/", "assets/tiles/sky/props/", "assets/buildings/"):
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


def _octagon(b, cx, cy, r):
    k = r * 0.42
    for y in range(int(cy - r), int(cy + r) + 1):
        for x in range(int(cx - r), int(cx + r) + 1):
            dx, dy = abs(x - cx), abs(y - cy)
            if dx <= r and dy <= r and dx + dy <= r + k:
                b._open(x, y)


def _shut(zone, cx, cy, rx, ry, rot=0.0):
    """Close an ellipse of rock back up (an ice island standing in a channel)."""
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for y in range(int(cy - max(rx, ry)) - 1, int(cy + max(rx, ry)) + 2):
        for x in range(int(cx - max(rx, ry)) - 1, int(cx + max(rx, ry)) + 2):
            dx, dy = x - cx, y - cy
            u, v = dx * c + dy * s, -dx * s + dy * c
            if (u / rx) ** 2 + (v / ry) ** 2 <= 1.0:
                zone.set_tile(x, y, "rock", "collision")


# ============================================================================================ THE SLEEPING TOMB
TOMB_SIZE = (88, 86)
TOMB_PORTAL = (44, 84)
TOMB_BAKED = "assets/tiles/sky/baked_sleeping_tomb"
TOMB_BOSSES = {}
TOMB_CHESTS = []
TOMB_ROOMS = {}
#: the three landings, bottom to top: (x0, y0, x1, y1)
LANDINGS = [(12, 70, 76, 76), (12, 52, 76, 58), (12, 34, 76, 40)]
CHAMBER = (44, 15, 10)
#: the burial niches: (x, landing index); each a small room off the landing's north side
NICHES = [(20, 0), (32, 0), (54, 0), (64, 0), (24, 1), (36, 1), (50, 1), (60, 1), (20, 2), (62, 2)]


def build_tomb():
    W, H = TOMB_SIZE
    zone = Tilemap(TOMB, W, H, "A Kharad tomb dug at a giant's scale: three long landings joined by stairs at "
                               "alternate ends, burial niches all along them, the Sleeping Chamber at the top, and "
                               "a breach on the east where the ice broke in.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = TOMB_PORTAL
    L = CaveLayout(zone, (px, py - 2))
    b = L.b
    _rect(b, 41, 76, 47, 84)                                      # the stair down from the Steps
    for (x0, y0, x1, y1) in LANDINGS:                             # the landings
        _rect(b, x0, y0, x1, y1)
    _rect(b, 12, 58, 19, 70)                                      # first to second, at the west end
    _rect(b, 69, 40, 76, 52)                                      # second to third, at the east end
    _rect(b, 40, 25, 48, 34)                                      # third up to the chamber
    for (x, i) in NICHES:                                         # the niches, each off a landing's north side
        y0 = LANDINGS[i][1]
        _rect(b, x, y0 - 6, x + 5, y0 - 1)
    _octagon(b, *CHAMBER)                                         # the Sleeping Chamber
    # the Ice Breach: raw frozen grotto, from the first landing's east end straight up to the third
    tube(b, [(76, 73), (82, 66), (83, 56), (81, 46), (76, 37)], 3.6, 3.6, ph=0.7)
    cavern(b, 82, 58, 4.5, 6, 8, ph=1.3)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The First Landing": (12, 64, 65, 13), "The Second Landing": (12, 46, 65, 13),
             "The Third Landing": (12, 28, 65, 13), "The Sleeping Chamber": (34, 5, 21, 21),
             "The Ice Breach": (76, 36, 11, 40)}
    _place(zone, L, TOMB, "Tombwarden Askar", (44, 9), [(22, 66), (62, 48), (83, 58)],
           rooms, TOMB_BOSSES, TOMB_CHESTS, TOMB_ROOMS)
    return zone, L


def dress_tomb(zone, L):
    """Ancestor statues and urns at the niches, braziers gone cold down the landings, the warden's shrine and throne
    in the Sleeping Chamber, and ice spikes and a frozen sarcophagus in the Breach."""
    P = _snapped(zone, L)
    for (x, i) in NICHES[::2]:
        P("kh_urn", x + 2, LANDINGS[i][1] - 2, 3)
    P("kh_ancestor_statue", 33, 66, 7)
    P("kh_ancestor_statue", 51, 48, 7)
    P("kh_kneeling_statue", 22, 30, 7)
    for (x, y) in [(28, 74), (60, 74), (28, 56), (60, 56), (28, 38), (60, 38)]:
        P("sk_cold_brazier", x, y, 4)
    P("kh_ancestor_shrine", 44, 8, 7)                # the Sleeping Chamber
    P("kh_obelisk", 37, 19, 6)
    P("kh_obelisk", 51, 19, 6)
    P("ashx_ice_stalagmites", 83, 64, 4)             # the Ice Breach
    P("ud_ice_stalagmites", 80, 46, 4)
    P("ashx_frost_sarcophagus", 82, 54, 3)
    return zone, L


def build_tomb_full():
    zone, L = build_tomb()
    dress_tomb(zone, L)
    L.finish([TOMB_PORTAL] + list(TOMB_BOSSES.values()) + TOMB_CHESTS)
    return zone, L


TOMB_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                    light={"layer": "light_winter_sun", "strength": 0.14, "breathe": 0.10},
                    particles={"sprites": ["p_snow_soft"], "count": 3, "size": 0.3, "fall": 4,
                               "wind": 1, "sway": 4, "spin": 10})


def generate_tomb():
    zone, _L = build_tomb_full()
    register_baked(zone, TOMB_BAKED)
    for k, v in TOMB_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE RIME CELLARS
CELLARS_SIZE = (90, 84)
CELLARS_PORTAL = (45, 1)
CELLARS_BAKED = "assets/tiles/sky/baked_rime_cellars"
CELLARS_BOSSES = {}
CELLARS_CHESTS = []
CELLARS_ROOMS = {}
#: the two barrel cellars (x0, x1), top and bottom; the rungs between them (y0, y1); the Granary Hall across the top
CELLAR_X = [(16, 25), (63, 72)]
CELLAR_Y = (10, 62)
RUNGS = [(27, 31), (44, 48)]
GRANARY = (12, 8, 76, 15)
NEST = (44, 71, 17, 8)


def build_cellars():
    W, H = CELLARS_SIZE
    zone = Tilemap(CELLARS, W, H, "The giants' grain cellars under the Rimefields: two long barrel cellars joined by "
                                  "cross halls like a ladder, and at the bottom a nest the icevein crawlers bored up "
                                  "out of the cold.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = CELLARS_PORTAL
    L = CaveLayout(zone, (px, py + 2))
    b = L.b
    _rect(b, 42, 1, 48, 8)                                        # the stair down from the Rimefields
    _rect(b, *GRANARY)                                            # the Granary Hall
    for (x0, x1) in CELLAR_X:                                     # the barrel cellars
        _rect(b, x0, CELLAR_Y[0], x1, CELLAR_Y[1])
    for (y0, y1) in RUNGS:                                        # the cross halls
        _rect(b, 26, y0, 62, y1)
    # the Bored Warren: round frozen chambers, bored up out of the cold into both cellars' feet
    cavern(b, *NEST, 0, ph=0.4)
    cavern(b, 20, 72, 6, 5, 10, ph=1.1)
    cavern(b, 68, 73, 6, 5, -12, ph=1.7)
    tube(b, [(20, 60), (20, 67)], 4.0, 4.0, ph=2.0)
    tube(b, [(68, 60), (68, 68)], 4.0, 4.0, ph=2.3)
    tube(b, [(25, 72), (30, 71)], 3.6, 3.6, ph=2.6)
    tube(b, [(58, 72), (63, 73)], 3.6, 3.6, ph=2.9)
    # their tunnels, cut across the lower rung on the slant, up through the floor between the cellars
    tube(b, [(34, 63), (40, 54), (47, 47), (54, 38), (58, 33)], 3.4, 3.2, ph=3.3)
    cavern(b, 50, 42, 4, 3, 20, ph=3.8)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Granary Hall": (12, 8, 65, 8), "The West Cellar": (16, 16, 10, 47),
             "The East Cellar": (63, 16, 10, 47), "The Cross Halls": (26, 26, 37, 23),
             "The Bored Warren": (12, 62, 66, 19)}
    _place(zone, L, CELLARS, "The Cellar Queen", (44, 73), [(20, 40), (68, 20), (20, 74)],
           rooms, CELLARS_BOSSES, CELLARS_CHESTS, CELLARS_ROOMS)
    return zone, L


def dress_cellars(zone, L):
    """Grain sacks and barrels down the cellars, a mill and the giants' crates in the Granary, frozen spill on the
    cross halls, and in the Warren the crawlers' eggs and the ice they've bored."""
    P = _snapped(zone, L)
    for y in (18, 36, 54):
        P("barrel_group", 18, y, 3)
        P("crate_stack", 70, y, 3)
    P("kh_quarry_blocks", 24, 11, 4)                 # the Granary Hall
    P("kh_table", 58, 11, 3)
    P("cs_haystack", 34, 12, 4)
    P("ud_frozen_crate", 40, 29, 2)                  # the cross halls
    P("ud_frozen_crate", 52, 46, 2)
    P("ud_ice_stalagmites", 38, 72, 4)               # the Bored Warren
    P("ud_ice_stalagmites", 52, 70, 4)
    P("ud_cocooned_shape", 18, 74, 3)
    P("ashx_ice_stalagmites", 70, 74, 4)
    return zone, L


def build_cellars_full():
    zone, L = build_cellars()
    dress_cellars(zone, L)
    L.finish([CELLARS_PORTAL] + list(CELLARS_BOSSES.values()) + CELLARS_CHESTS)
    return zone, L


CELLARS_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                       light={"layer": "light_crystal_cave", "strength": 0.14, "breathe": 0.12},
                       particles={"sprites": ["p_dust_mote"], "count": 3, "size": 0.3, "fall": 2,
                                  "wind": 1, "sway": 3, "spin": 0})


def generate_cellars():
    zone, _L = build_cellars_full()
    register_baked(zone, CELLARS_BAKED)
    for k, v in CELLARS_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE SNAPPED CHAIN
CHAIN_SIZE = (98, 88)
CHAIN_PORTAL = (1, 44)
CHAIN_BAKED = "assets/tiles/sky/baked_snapped_chain"
CHAIN_BOSSES = {}
CHAIN_CHESTS = []
CHAIN_ROOMS = {}
#: the glacier channel's line, west to east
CHANNEL = [(2, 44), (16, 41), (30, 28), (48, 22), (63, 32), (64, 50), (72, 64), (84, 67)]
#: the ice islands standing in it: (cx, cy, rx, ry, rot)
ISLANDS = [(23, 35, 5.5, 2.4, -43), (48, 23, 6.0, 2.4, 0), (64, 41, 2.4, 5.5, 0), (68, 57, 5.5, 2.4, 60)]
#: the frozen grottoes off its banks
GROTTOES = {"The North Grotto": (42, 8, 6, 4, 8), "The South Grotto": (46, 46, 6, 4, -6),
            "The West Grotto": (14, 60, 5, 4, 0)}
ANCHOR = (84, 68, 10, 10, 0)


def build_chain():
    W, H = CHAIN_SIZE
    zone = Tilemap(CHAIN, W, H, "Where a chain tore out of its anchor and the Breath poured down after it: a glacier "
                                "channel winding east through the rock, ice islands splitting it into lanes, frozen "
                                "grottoes off its banks, and the torn socket at its end.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = CHAIN_PORTAL
    L = CaveLayout(zone, (px + 3, py))
    b = L.b
    tube(b, CHANNEL, 13.0, 13.0, ph=0.5)                         # the channel, wide enough to split
    cavern(b, *ANCHOR, ph=1.4)                                    # the Torn Anchor
    for i, (cx, cy, rx, ry, rot) in enumerate(GROTTOES.values()):
        cavern(b, cx, cy, rx, ry, rot, 2.0 + 0.6 * i)
    tube(b, [(40, 20), (41, 12)], 3.4, 3.4, ph=2.9)              # up to the North Grotto
    tube(b, [(58, 40), (51, 45)], 3.4, 3.4, ph=3.2)              # out to the South Grotto
    tube(b, [(16, 47), (14, 56)], 3.4, 3.4, ph=3.5)              # down to the West Grotto
    tube(b, [(18, 62), (34, 64), (52, 62), (66, 64)], 3.4, 3.4, ph=3.9)   # the West Grotto's crawl back to the channel
    for isl in ISLANDS:                                           # the ice islands, closed back up
        _shut(zone, *isl)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Glacier Channel": (2, 14, 72, 48), "The Torn Anchor": (74, 58, 21, 21)}
    rooms.update({n: (int(cx - rx), int(cy - ry), int(2 * rx), int(2 * ry)) for n, (cx, cy, rx, ry, _r)
                  in GROTTOES.items()})
    _place(zone, L, CHAIN, "Linkbreaker", (88, 70), [(42, 7), (47, 47), (13, 61)],
           rooms, CHAIN_BOSSES, CHAIN_CHESTS, CHAIN_ROOMS)
    return zone, L


def dress_chain(zone, L):
    """Ice spikes along the channel's banks, frozen rubble in the grottoes, and at the Torn Anchor the snapped chain
    still lying where it fell and the socket's broken stone."""
    P = _snapped(zone, L)
    for (x, y) in [(10, 38), (34, 34), (56, 18), (70, 36), (60, 58), (78, 62)]:
        P("ud_ice_stalagmites", x, y, 4)
    P("ashx_ice_stalagmites", 42, 10, 4)             # the grottoes
    P("ps_snow_boulder", 46, 44, 3)
    P("ud_frozen_crate", 12, 58, 2)
    P("kh_chain_anchor", 88, 62, 7)                  # the Torn Anchor
    P("kh_chained_stone", 80, 74, 6)
    P("na_chain_heap", 78, 66, 3)
    P("ab_chain_coil", 90, 76, 3)
    return zone, L


def build_chain_full():
    zone, L = build_chain()
    dress_chain(zone, L)
    L.finish([CHAIN_PORTAL] + list(CHAIN_BOSSES.values()) + CHAIN_CHESTS)
    return zone, L


CHAIN_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.42},
                     light={"layer": "light_crystal_cave", "strength": 0.24, "breathe": 0.18},
                     particles={"sprites": ["p_snowflake", "p_snow_soft"], "count": 5, "size": 0.32, "fall": 6,
                                "wind": 6, "sway": 6, "spin": 20})


def generate_chain():
    zone, _L = build_chain_full()
    register_baked(zone, CHAIN_BAKED)
    for k, v in CHAIN_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


CAVES = {TOMB: generate_tomb, CELLARS: generate_cellars, CHAIN: generate_chain}
BUILDS = {TOMB: build_tomb_full, CELLARS: build_cellars_full, CHAIN: build_chain_full}
