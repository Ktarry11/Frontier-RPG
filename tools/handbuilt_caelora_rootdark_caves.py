"""
Hand-built underground of the Rootdark (project doc claude/caelora_24_48_brief.md). Kyle's standing rules: rooms with
loops, no hallway simulators, no blobs, shapes that vary from the caves before (the Fields had a grid of drawer-stacks,
a zigzag tear and a spiral; the Coffer Ring a hanging pocket and a comb; the Crownlands a serpentine and a wheel), and
"zones in zones": each cave has a part that doesn't look like the rest.

  THE SPORE GALLERY  off the Glowcap Shelves (24,80), 27, a cave: one boss.
                     NATURAL, IT GREW. The Hangfolk's spore beds ran wild here generations ago, and the cave grew the
                     way a fungus grows: one trunk in from the Shelves, branching and branching again into round
                     fruiting chambers, the branches rejoining round the Weeping Gallery in the middle where the spore
                     drips glow blue. The far west has gone black: the Black Bloom, rot where the bloom turned, and in
                     it a warden who went in to burn it out and never came back the same.

  THE CHAIN SOCKET   off the Chainwood (228,120), 28, a cave: one boss.
                     MAN-MADE, NESTED RINGS. One of the old anchor sockets, bored into the rock to hold the island's
                     chain: three square galleries one inside the next, stepping down to the socket itself where the
                     chain's last link still hangs. The keepers walked the galleries to tend it, and the ways between
                     them are on alternating sides, so the descent winds. The Gnawers didn't bother with the doors:
                     they chewed a straight breach in from the east through every ring, crystal grit all down it.

  THE WARDENS' DEEP  under Wardens' Hollow (80,19), 30-31, the Rootdark's story cave: one boss.
                     MAN-MADE, THEN BROKEN. The wardens' own deep: a processional hall running north with oath alcoves
                     either side, a service passage behind each row so the hall loops, and the Oath Chamber at the
                     top where every warden swore on the root. Past it the floor gave way. The Breach is where the
                     Gnawers came up through the rock, ragged and chewed, and where the wardens made their last stand.

HARD CONTRACTS (world/portal_manager.py)
  the Spore Gallery   (90,36) <-> the Rootdark (24,80)
  the Chain Socket    (1,46)  <-> the Rootdark (228,120)
  the Wardens' Deep   (48,69) <-> the Rootdark (80,19)
"""
import os

from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube
from tools.handbuilt_caelora_canopy_caves import _near_walkable, _place

PARENT = "The Rootdark"
SPORE = "The Spore Gallery"
SOCKET = "The Chain Socket"
DEEP = "The Wardens' Deep"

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


# ============================================================================================ THE SPORE GALLERY
SPORE_SIZE = (92, 72)
SPORE_PORTAL = (90, 36)
SPORE_BAKED = "assets/tiles/caelora/baked_spore_gallery"
SPORE_BOSSES = {}
SPORE_CHESTS = []
SPORE_ROOMS = {}
#: the fruiting chambers: (cx, cy, rx, ry, rot)
FRUIT = {
    "The North Caps":     (40, 13, 9, 6, 12),
    "The Puffball Room":  (62, 14, 7, 5, -10),
    "The South Caps":     (36, 59, 10, 7, -14),
    "The Gill Room":      (62, 58, 7, 5, 18),
}
WEEPING = (47, 36, 11, 8, 6)
BLOOM = (14, 36, 11, 11, 0)


def build_spore():
    W, H = SPORE_SIZE
    zone = Tilemap(SPORE, W, H, "Spore beds gone wild: a cave that grew like a fungus, branching into fruiting "
                                "chambers round a gallery where the spore drips glow, and a far end gone black.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = SPORE_PORTAL
    L = CaveLayout(zone, (px - 3, py))
    b = L.b
    tube(b, [SPORE_PORTAL, (80, 36), (70, 35), (60, 35)], 4.0, 3.6, ph=0.3)      # the trunk, in from the Shelves
    cavern(b, *WEEPING, ph=0.9)                                                   # the Weeping Gallery
    for i, (cx, cy, rx, ry, rot) in enumerate(FRUIT.values()):
        cavern(b, cx, cy, rx, ry, rot, 1.3 + 0.7 * i)
    # the branches: north and south off the trunk, each splitting in two, rejoining round the gallery
    tube(b, [(66, 34), (64, 24), (62, 18)], 3.2, 3.2, ph=1.7)
    tube(b, [(56, 31), (48, 22), (42, 17)], 3.2, 3.2, ph=2.1)
    tube(b, [(55, 14), (48, 13)], 3.2, 3.2, ph=2.5)
    tube(b, [(66, 38), (64, 48), (62, 54)], 3.2, 3.2, ph=2.9)
    tube(b, [(54, 41), (46, 50), (40, 54)], 3.2, 3.2, ph=3.3)
    tube(b, [(55, 58), (46, 59)], 3.2, 3.2, ph=3.6)
    # west to the Black Bloom: three ways in, so it can't be cut off
    tube(b, [(32, 13), (22, 20), (16, 27)], 3.2, 3.2, ph=4.0)
    tube(b, [(27, 58), (20, 50), (16, 45)], 3.2, 3.2, ph=4.4)
    tube(b, [(37, 36), (26, 36)], 3.2, 3.2, ph=4.8)
    cavern(b, *BLOOM, ph=5.2)                                                     # the Black Bloom
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {n: (int(cx - rx), int(cy - ry), int(2 * rx), int(2 * ry)) for n, (cx, cy, rx, ry, _r) in FRUIT.items()}
    rooms["The Weeping Gallery"] = (WEEPING[0] - 11, WEEPING[1] - 8, 22, 16)
    rooms["The Black Bloom"] = (BLOOM[0] - 11, BLOOM[1] - 11, 22, 22)
    rooms["The Trunk"] = (60, 31, 31, 9)
    _place(zone, L, SPORE, "The Sporebound Warden", (12, 36), [(64, 12), (64, 60), (34, 62)],
           rooms, SPORE_BOSSES, SPORE_CHESTS, SPORE_ROOMS)
    return zone, L


def dress_spore(zone, L):
    """Caps and shelves in the fruiting chambers, spore vents along the branches, glow pools and moss curtains in the
    Weeping Gallery, and black growth and a fallen warden's lantern in the Bloom."""
    P = _snapped(zone, L)
    P("ud_shroom_canopy", 40, 10, 7)                 # the North Caps
    P("ud_shroom_small", 46, 14, 3)
    P("ud_shroom_cluster_blue", 58, 16, 4)           # the Puffball Room
    P("ud_shroom_tall_violet", 40, 62, 7)            # the South Caps
    P("ud_fungal_shelf", 42, 58, 5)
    P("ud_fungal_node", 60, 56, 4)                   # the Gill Room
    P("ud_spore_vent", 64, 26, 3, solid=False)       # the branches
    P("ud_spore_vent", 50, 48, 3, solid=False)
    P("ud_glow_pool", 47, 36, 3, solid=False)        # the Weeping Gallery
    P("ud_moss_curtain", 40, 30, 5)
    P("cs_glow_moss_curtain", 54, 31, 5)
    P("cs_lantern_fungus", 52, 41, 5)
    P("ud_cocooned_shape", 10, 28, 4)                # the Black Bloom
    P("ud_cocooned_shape", 20, 44, 4)
    P("ff_fallen_lantern", 18, 34, 3)
    P("ud_spore_vent", 8, 40, 3, solid=False)
    return zone, L


def build_spore_full():
    zone, L = build_spore()
    dress_spore(zone, L)
    L.finish([SPORE_PORTAL] + list(SPORE_BOSSES.values()) + SPORE_CHESTS)
    return zone, L


SPORE_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.45},
                     light={"layer": "light_crystal_cave", "strength": 0.22, "breathe": 0.30},
                     particles={"sprites": ["p_seed_glow"], "count": 6, "size": 0.35, "fall": -4,
                                "wind": 2, "sway": 6, "spin": 0})


def generate_spore():
    zone, _L = build_spore_full()
    register_baked(zone, SPORE_BAKED)
    for k, v in SPORE_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE CHAIN SOCKET
SOCKET_SIZE = (92, 92)
SOCKET_PORTAL = (1, 46)
SOCKET_BAKED = "assets/tiles/caelora/baked_chain_socket"
SOCKET_BOSSES = {}
SOCKET_CHESTS = []
SOCKET_ROOMS = {}
SC = (48, 46)
#: the three galleries' half-sizes, outermost first; the socket in the middle
RINGS = (37, 26, 15)
SOCKET_R = 7


def _ring(b, s, w=2):
    cx, cy = SC
    for y in range(cy - s - w, cy + s + w + 1):
        for x in range(cx - s - w, cx + s + w + 1):
            if s - w <= max(abs(x - cx), abs(y - cy)) <= s + w:
                b._open(x, y)


def build_socket():
    W, H = SOCKET_SIZE
    zone = Tilemap(SOCKET, W, H, "An old anchor socket bored into the rock: three galleries one inside the next, "
                                 "stepping down to where the chain's last link still hangs, and a breach the Gnawers "
                                 "chewed straight through all of them.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = SOCKET_PORTAL
    L = CaveLayout(zone, (px + 3, py))
    b = L.b
    cx, cy = SC
    tube(b, [SOCKET_PORTAL, (6, 46), (9, 46)], 3.2, 3.2, ph=0.4)                 # in from the Chainwood
    for s in RINGS:
        _ring(b, s)
    _octagon(b, cx, cy, SOCKET_R)                                                 # the socket
    # the ways down between the galleries, on alternating sides so the descent winds; two each, so each gallery loops
    _rect(b, cx + 8, cy - 37, cx + 11, cy - 26)          # outer to middle: north, east of centre
    _rect(b, cx - 37, cy + 14, cx - 26, cy + 17)         # and west, low down
    _rect(b, cx - 11, cy + 15, cx - 8, cy + 26)          # middle to inner: south, west of centre
    _rect(b, cx + 15, cy - 11, cx + 26, cy - 8)          # and east, high up
    _rect(b, cx - 15, cy - 2, cx - SOCKET_R + 1, cy + 2)  # inner to the socket: west
    # the Gnawers' breach: chewed straight in from the east through every ring, with a nest where it broke in
    tube(b, [(86, 70), (76, 62), (66, 54), (55, 48)], 3.2, 3.2, ph=1.6)
    cavern(b, 84, 74, 6, 6, 20, ph=2.0)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Outer Gallery": (cx - 39, cy - 39, 79, 79), "The Middle Gallery": (cx - 28, cy - 28, 57, 57),
             "The Inner Gallery": (cx - 17, cy - 17, 35, 35), "The Socket": (cx - 7, cy - 7, 15, 15),
             "The Breach": (62, 46, 28, 34)}
    _place(zone, L, SOCKET, "Old Linkjaw", (cx, cy + 2), [(cx + 37, cy + 37), (cx - 26, cy - 26), (84, 76)],
           rooms, SOCKET_BOSSES, SOCKET_CHESTS, SOCKET_ROOMS)
    return zone, L


def dress_socket(zone, L):
    """The chain coming down into the socket, the keepers' winches and lanterns round the galleries, chain heaps where
    links were cut away, and the Gnawers' nest and chewed crystal down the breach."""
    P = _snapped(zone, L)
    cx, cy = SC
    P("sk_sky_chain", cx, cy - 3, 9)                 # the last link, hanging into the socket
    P("cs_chain_anchor", cx + 4, cy + 4, 5)
    P("cs_crystal_winch", cx - 37, cy - 37, 4)       # the outer gallery's corners
    P("cs_crystal_winch", cx + 37, cy - 37, 4)
    P("cs_crystal_lantern", cx - 37, cy + 37, 4)
    P("cs_chain_pile", cx + 26, cy + 26, 3)          # the middle gallery
    P("ab_chain_coil", cx - 26, cy - 10, 3)
    P("cs_cut_crystal_lantern", cx + 15, cy + 15, 4)  # the inner gallery
    P("cs_gnawer_burrow", 84, 72, 3, solid=False)    # the breach
    P("cs_gnawed_crystal_boulder", 74, 60, 3)
    P("dw_bone_nest", 80, 70, 3)
    return zone, L


def build_socket_full():
    zone, L = build_socket()
    dress_socket(zone, L)
    L.finish([SOCKET_PORTAL] + list(SOCKET_BOSSES.values()) + SOCKET_CHESTS)
    return zone, L


SOCKET_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                      light={"layer": "light_crystal_cave", "strength": 0.24, "breathe": 0.16},
                      particles={"sprites": ["p_mote_arcane"], "count": 4, "size": 0.35, "fall": 4,
                                 "wind": 2, "sway": 4, "spin": 0})


def generate_socket():
    zone, _L = build_socket_full()
    register_baked(zone, SOCKET_BAKED)
    for k, v in SOCKET_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE WARDENS' DEEP
DEEP_SIZE = (96, 72)
DEEP_PORTAL = (48, 69)
DEEP_BAKED = "assets/tiles/caelora/baked_wardens_deep"
DEEP_BOSSES = {}
DEEP_CHESTS = []
DEEP_ROOMS = {}
ALCOVE_Y = (24, 33, 42, 51)
OATH = (48, 12, 8)
BREACH = (80, 16, 12, 9, 14)


def build_deep():
    W, H = DEEP_SIZE
    zone = Tilemap(DEEP, W, H, "The wardens' deep under their hall: a processional with oath alcoves either side, "
                               "the chamber where every warden swore on the root, and past it the breach where the "
                               "floor gave way and they made their last stand.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = DEEP_PORTAL
    L = CaveLayout(zone, (px, py - 2))
    b = L.b
    _rect(b, 46, 58, 50, 69)                                      # the stair down from the hall
    _rect(b, 41, 18, 55, 59)                                      # the Processional
    for y in ALCOVE_Y:                                            # the oath alcoves, both sides
        _rect(b, 31, y, 40, y + 4)
        _rect(b, 56, y, 65, y + 4)
    _rect(b, 25, 24, 30, 55)                                      # the service passages behind them
    _rect(b, 66, 24, 71, 55)
    for y in (ALCOVE_Y[0], ALCOVE_Y[-1]):                         # the end alcoves open onto them: loops
        _rect(b, 29, y + 1, 32, y + 3)
        _rect(b, 64, y + 1, 67, y + 3)
    _octagon(b, OATH[0], OATH[1], OATH[2])                        # the Oath Chamber
    _rect(b, 45, 18, 51, 21)
    # the Breach: ragged and chewed, in through the Oath Chamber's east wall and back down to the east passage
    tube(b, [(55, 12), (62, 13), (70, 15)], 3.2, 3.2, ph=1.2)
    cavern(b, *BREACH, ph=1.8)
    tube(b, [(80, 24), (76, 30), (71, 34)], 3.2, 3.2, ph=2.4)
    tube(b, [(90, 20), (92, 34), (84, 46), (72, 50)], 3.2, 3.2, ph=3.1)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Processional": (41, 18, 15, 42), "The Oath Chamber": (OATH[0] - 8, OATH[1] - 8, 17, 17),
             "The West Alcoves": (25, 22, 16, 36), "The East Alcoves": (56, 22, 16, 36),
             "The Breach": (BREACH[0] - 12, BREACH[1] - 9, 24, 18)}
    _place(zone, L, DEEP, "Hesk the Wardenbane", (82, 14), [(32, 25), (64, 52), (90, 32)],
           rooms, DEEP_BOSSES, DEEP_CHESTS, DEEP_ROOMS)
    return zone, L


def dress_deep(zone, L):
    """Braziers down the Processional, a statue at each alcove, the oath stone and its root in the chamber, and in the
    Breach the wardens' last stand: their gate torn down, bones, a banner still up."""
    P = _snapped(zone, L)
    for y in (22, 38, 54):
        P("ud_arcane_brazier", 43, y, 4)
        P("ud_arcane_brazier", 53, y, 4)
    P("ud_statue_armless", 36, 33, 5)                # the alcoves
    P("ud_statue_armless", 63, 33, 5)
    P("dh_bedrolls", 34, 43, 2)
    P("dh_weapon_rack", 62, 43, 3)
    P("ud_rune_stone", 48, 9, 4)                     # the Oath Chamber: the stone they swore on
    P("cs_root_knot", 44, 14, 4)
    P("cs_root_knot", 52, 14, 4)
    P("cs_chained_gate", 66, 14, 4)                  # the Breach: their gate, torn down
    P("dw_bone_heap", 76, 20, 3)
    P("bone_pile", 86, 12, 3)
    P("cs_banner_pole", 72, 18, 5)
    P("cs_gnawer_burrow", 88, 20, 3, solid=False)
    P("cs_gnawed_crystal_boulder", 78, 26, 3)
    return zone, L


def build_deep_full():
    zone, L = build_deep()
    dress_deep(zone, L)
    L.finish([DEEP_PORTAL] + list(DEEP_BOSSES.values()) + DEEP_CHESTS)
    return zone, L


DEEP_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                    light={"layer": "light_crystal_cave", "strength": 0.2, "breathe": 0.14},
                    particles={"sprites": ["p_dust_mote"], "count": 4, "size": 0.35, "fall": 3,
                               "wind": 1, "sway": 3, "spin": 0})


def generate_deep():
    zone, _L = build_deep_full()
    register_baked(zone, DEEP_BAKED)
    for k, v in DEEP_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


CAVES = {SPORE: generate_spore, SOCKET: generate_socket, DEEP: generate_deep}
BUILDS = {SPORE: build_spore_full, SOCKET: build_socket_full, DEEP: build_deep_full}
