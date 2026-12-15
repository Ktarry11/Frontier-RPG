"""
Hand-built underground of the Tilting Fields (project doc claude/caelora_24_48_brief.md). Kyle's standing rules: rooms
with loops, no hallway simulators, no blobs, shapes that vary from the caves before (the Crownlands had a serpentine
grotto and a wheel of strongrooms, the Coffer Ring a hanging pocket and a comb, the Lenswold a lab grid and a rift),
and, from 14 Dec 2026, "zones in zones": each cave has a part of it that doesn't look like the rest.

  THE SEEDVAULT    under the Long Furrows (150,30), 24-25, a cave: one boss.
                   MAN-MADE, THE STACKS. The Fields' seed bank, a thousand years of seed in drawers: five aisles of
                   drawer-walls running north, two cross-aisles through them so every aisle loops, the Receiving Hall
                   at the foot of the stair, and two rooms off the top. The Cold Store (north-east) is kept frozen, and
                   it is: snow on the floor and ice on the walls. The Sprouting Room (north-west) is where a broken
                   drawer spilled its seed in the dark and something grew: the Pale Shoot. The Gnawers have tunnelled
                   in from the side, two round burrows breaking the grid.

  SLIP HOLLOW      in the Leaning Acre's tear (196,176), 26, a cave: one boss.
                   NATURAL, THE TEAR. The crack the island tore open as it tipped: one long zigzag split, narrow and
                   wide by turns, with a ledge above it that rejoins it at both ends. Halfway along, the Fallen Acre: a
                   slab of orchard that dropped into the crack and still has its earth. Below, the Crystal Seam, the
                   anchor's crystal showing in the rock. At the far end the walls go square: the Sapper's Post, cut
                   by tools, where the first person who knows what's happening is waiting.

  THE ANCHOR PIT   under the Anchor Yards (30,24), 28-29, the Fields' story cave and its finale: one boss.
                   MAN-MADE, A SPIRAL. The works cut down round the fallen farm's anchor: a ramp spiralling twice round
                   the shaft, scaffold shortcuts across the turns, the Saw Gallery and the Hauling Bay off the outer
                   turn, and at the bottom the Anchor Root, the crystal itself, the saws in it, and the master sapper.
                   Dust from the bowl above lies on the upper ramp; the root chamber is gravity stone.

HARD CONTRACTS (world/portal_manager.py)
  the Seedvault    (48,69)  <-> the Tilting Fields (150,30)
  Slip Hollow      (3,28)   <-> the Tilting Fields (196,176)
  the Anchor Pit   (50,3)   <-> the Tilting Fields (30,24)
"""
import math
import os

from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube
from tools.handbuilt_caelora_canopy_caves import _near_walkable, _place

PARENT = "The Tilting Fields"
SEEDVAULT = "The Seedvault"
SLIP = "Slip Hollow"
PIT = "The Anchor Pit"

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


# ============================================================================================ THE SEEDVAULT
SEED_SIZE = (96, 74)
SEED_PORTAL = (48, 71)
SEED_BAKED = "assets/tiles/caelora/baked_seedvault"
SEED_BOSSES = {}
SEED_CHESTS = []
SEED_ROOMS = {}
AISLES = [16, 31, 48, 65, 80]          # the drawer aisles' x
AISLE_Y = (16, 54)                     # where they run
CROSS = [24, 40]                       # the cross-aisles' y
COLD = (80, 8, 7)                      # the Cold Store (octagon)
SPROUT = (18, 9, 11, 6, -6)            # the Sprouting Room (cavern)


def build_seedvault():
    W, H = SEED_SIZE
    zone = Tilemap(SEEDVAULT, W, H, "The Fields' seed bank under the Long Furrows: aisles of drawers holding a thousand "
                                     "years of seed, a frozen cold store, and a room where spilled seed grew in the "
                                     "dark.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = SEED_PORTAL
    L = CaveLayout(zone, (px, py - 2))
    b = L.b
    _rect(b, 46, 58, 50, 71)                                  # the stair down from the hatch
    _rect(b, 24, 54, 72, 61)                                  # the Receiving Hall
    for x in AISLES:                                          # the aisles between the drawer-walls
        _rect(b, x - 2, AISLE_Y[0], x + 2, AISLE_Y[1])
    for y in CROSS:                                           # the cross-aisles, so every aisle loops
        _rect(b, AISLES[0] - 2, y - 2, AISLES[-1] + 2, y + 2)
    _rect(b, AISLES[0] - 2, AISLE_Y[0] - 2, AISLES[-1] + 2, AISLE_Y[0] + 2)   # the top aisle
    _octagon(b, COLD[0], COLD[1], COLD[2])                    # the Cold Store
    _rect(b, 79, 14, 81, 17)
    cavern(b, *SPROUT, ph=0.7)                                # the Sprouting Room
    tube(b, [(18, 14), (16, 16)], 3.0, 3.0, ph=1.1)
    tube(b, [(3, 46), (8, 42), (12, 36), (15, 32)], 2.8, 2.4, ph=1.6)   # a Gnawer burrow in from the west...
    tube(b, [(3, 46), (8, 52), (16, 58), (24, 58)], 2.6, 2.8, ph=2.2)   # ...round to the hall: a loop
    tube(b, [(92, 30), (86, 34), (82, 40)], 2.6, 2.6, ph=2.8)           # and one from the east
    tube(b, [(92, 30), (90, 46), (80, 54)], 2.4, 2.8, ph=3.3)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Receiving Hall": (24, 54, 49, 8), "The Stacks": (12, 14, 72, 41),
             "The Cold Store": (COLD[0] - 7, COLD[1] - 7, 15, 15), "The Sprouting Room": (6, 2, 24, 14),
             "The Burrows": (0, 28, 12, 30)}
    _place(zone, L, SEEDVAULT, "The Pale Shoot", (16, 8), [(84, 6), (40, 40), (4, 46)],
           rooms, SEED_BOSSES, SEED_CHESTS, SEED_ROOMS)
    return zone, L


def dress_seedvault(zone, L):
    """Drawers and seed sacks in the aisles, the receiving desk, ice in the cold store, the pale growth spreading out of
    the Sprouting Room, and the Gnawers' spoil where their burrows break in."""
    P = _snapped(zone, L)
    P("ae_supply_crates", 30, 57, 3)                 # the Receiving Hall
    P("ab_lectern", 56, 56, 3)
    P("ft_cold_lean_to", 66, 57, 4)
    for x, y in [(16, 30), (48, 47), (65, 31), (80, 47)]:     # spilled drawers among the stacks
        P("cs_overturned_cart", x, y, 2)
    P("ashx_ice_stalagmites", 76, 6, 4)              # the Cold Store
    P("ps_ice_boulder_frozen", 85, 10, 3)
    P("ashx_black_ice_patch", 80, 12, 2, solid=False)
    P("cs_root_knot", 24, 8, 3)                      # the Sprouting Room
    P("cs_glow_mushrooms", 10, 10, 2, solid=False)
    P("cs_root_knot", 12, 4, 3)
    P("ab_slag_heap", 6, 40, 2)                      # the burrows' spoil
    P("ab_slag_heap", 88, 38, 2)
    return zone, L


def build_seedvault_full():
    zone, L = build_seedvault()
    dress_seedvault(zone, L)
    L.finish([SEED_PORTAL] + list(SEED_BOSSES.values()) + SEED_CHESTS)
    return zone, L


SEED_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                    light={"layer": "light_crystal_cave", "strength": 0.18, "breathe": 0.12},
                    particles={"sprites": ["p_petal_gold"], "count": 3, "size": 0.3, "fall": 1,
                               "wind": 0, "sway": 6, "spin": 10})


def generate_seedvault():
    zone, _L = build_seedvault_full()
    register_baked(zone, SEED_BAKED)
    for k, v in SEED_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ SLIP HOLLOW
SLIP_SIZE = (112, 58)
SLIP_PORTAL = (3, 28)
SLIP_BAKED = "assets/tiles/caelora/baked_slip_hollow"
SLIP_BOSSES = {}
SLIP_CHESTS = []
SLIP_ROOMS = {}
#: the tear, west to east, each leg with its own width: narrow, wide, narrow, wide
TEAR = [((3, 28), (16, 24), 2.4), ((16, 24), (28, 31), 4.6), ((28, 31), (40, 23), 2.2), ((40, 23), (52, 30), 5.2),
        ((52, 30), (64, 21), 2.4), ((64, 21), (76, 31), 4.8), ((76, 31), (90, 27), 2.6)]
LEDGE = [(24, 25), (30, 14), (46, 9), (64, 11), (80, 16), (84, 26)]
FALLEN = (52, 32, 9, 6, 8)             # the Fallen Acre (cavern)
SEAM = (68, 45, 9, 5, -10)             # the Crystal Seam (cavern)
POST = (92, 18, 107, 38)               # the Sapper's Post (cut square)


def build_slip():
    W, H = SLIP_SIZE
    zone = Tilemap(SLIP, W, H, "The crack the Leaning Acre tore open as it tipped: a long zigzag split with a ledge "
                               "above it, a fallen slab of orchard, the anchor's crystal in the rock, and a square "
                               "room at the end that no crack ever made.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = SLIP_PORTAL
    L = CaveLayout(zone, (px + 2, py))
    b = L.b
    for i, (a, c, w) in enumerate(TEAR):
        tube(b, [a, c], w, TEAR[i + 1][2] if i + 1 < len(TEAR) else w, ph=0.4 * i)
    tube(b, LEDGE, 2.4, 2.4, ph=2.1)                          # the ledge, rejoining the tear at both ends
    cavern(b, *FALLEN, ph=0.9)                                # the Fallen Acre
    tube(b, [(66, 28), (68, 36), (68, 40)], 2.6, 2.6, ph=1.3)  # down to the Crystal Seam...
    cavern(b, *SEAM, ph=1.8)
    tube(b, [(76, 46), (84, 40), (88, 32)], 2.4, 2.4, ph=2.6)  # ...and back up to the tear's end: a loop
    _rect(b, *POST)                                           # the Sapper's Post, cut square
    _rect(b, 88, 25, 92, 29)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Tear": (3, 18, 90, 18), "The Ledge": (24, 6, 62, 22), "The Fallen Acre": (42, 25, 20, 14),
             "The Crystal Seam": (58, 38, 22, 14), "The Sapper's Post": (POST[0], POST[1], POST[2] - POST[0] + 1,
                                                                       POST[3] - POST[1] + 1)}
    _place(zone, L, SLIP, "Sapper-Sergeant Rook Hallam", (102, 28), [(46, 9), (70, 48), (106, 20)],
           rooms, SLIP_BOSSES, SLIP_CHESTS, SLIP_ROOMS)
    return zone, L


def dress_slip(zone, L):
    """Rock fallen into the tear, the orchard slab's trees still standing in their earth, crystal in the seam, and the
    sapper's post: a saw rig, a winch, crates of cut crystal, a lamp, all very tidy."""
    P = _snapped(zone, L)
    P("cs_split_outcrop", 20, 26, 3)                 # the tear
    P("sk_gold_boulder", 36, 26, 2)
    P("cs_split_outcrop", 78, 30, 3)
    P("sk_fruit_tree", 48, 32, 5)                    # the Fallen Acre
    P("sk_fruit_tree", 56, 34, 5)
    P("cs_haystack", 52, 28, 3)
    P("cs_tilted_pylon", 64, 47, 4)                  # the Crystal Seam
    P("sk_crystal_boulder", 72, 44, 3)
    P("cs_crystal_saw_rig", 98, 22, 4)               # the Sapper's Post
    P("cs_crystal_winch", 104, 34, 4)
    P("ae_crystal_crates", 96, 34, 3)
    P("ae_lamp_post", 94, 26, 3, solid=False)
    return zone, L


def build_slip_full():
    zone, L = build_slip()
    dress_slip(zone, L)
    L.finish([SLIP_PORTAL] + list(SLIP_BOSSES.values()) + SLIP_CHESTS)
    return zone, L


SLIP_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.45},
                    light={"layer": "light_crystal_cave", "strength": 0.24, "breathe": 0.2},
                    particles={"sprites": ["p_mote_arcane"], "count": 3, "size": 0.35, "fall": 3,
                               "wind": 0, "sway": 4, "spin": 0})


def generate_slip():
    zone, _L = build_slip_full()
    register_baked(zone, SLIP_BAKED)
    for k, v in SLIP_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE ANCHOR PIT
PIT_SIZE = (100, 100)
PIT_PORTAL = (50, 3)
PIT_BAKED = "assets/tiles/caelora/baked_anchor_pit"
PIT_BOSSES = {}
PIT_CHESTS = []
PIT_ROOMS = {}
PC = (50, 54)                          # the shaft's centre
SPIRAL = (42.0, 14.0, 2.0)             # outer radius, inner radius, turns


def _spiral_pts(n=90):
    r0, r1, turns = SPIRAL
    out = []
    for i in range(n + 1):
        t = i / n
        r = r0 + (r1 - r0) * t
        a = math.radians(-90 + 360 * turns * t)
        out.append((PC[0] + r * math.cos(a), PC[1] + r * math.sin(a)))
    return out


def build_pit():
    W, H = PIT_SIZE
    zone = Tilemap(PIT, W, H, "The works cut down round the fallen farm's anchor: a ramp spiralling twice round the "
                              "shaft, scaffolds across the turns, and at the bottom the anchor's root with the saws "
                              "in it.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = PIT_PORTAL
    L = CaveLayout(zone, (px, py + 2))
    b = L.b
    _rect(b, 48, 3, 52, 13)                                   # the way down from the yards
    pts = _spiral_pts()
    for i in range(0, len(pts) - 1, 6):                       # the ramp, in pieces so it keeps its width round
        tube(b, pts[i:i + 7], 3.4, 3.4, ph=0.2 * i)
    cavern(b, PC[0], PC[1], 11, 10, 0, ph=1.7)                # the Anchor Root
    tube(b, [pts[-1], (PC[0], PC[1] - 8)], 3.4, 3.4, ph=1.9)  # the ramp's foot, into the root chamber
    for ang in (0, 180):                                      # scaffold shortcuts across the turns, east and west
        a = math.radians(ang)
        tube(b, [(PC[0] + 41 * math.cos(a), PC[1] + 41 * math.sin(a)),
                 (PC[0] + 22 * math.cos(a), PC[1] + 22 * math.sin(a))], 2.2, 2.2, ph=ang / 60)
    cavern(b, 82, 16, 9, 6, 20, ph=2.4)                       # the Saw Gallery, off the outer turn
    tube(b, [(74, 22), (80, 18)], 2.8, 2.8, ph=2.9)
    cavern(b, 16, 86, 9, 6, -15, ph=3.2)                      # the Hauling Bay
    tube(b, [(22, 80), (26, 76)], 2.8, 2.8, ph=3.6)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Spiral": (6, 10, 88, 88), "The Anchor Root": (PC[0] - 11, PC[1] - 10, 23, 21),
             "The Saw Gallery": (72, 8, 20, 16), "The Hauling Bay": (6, 78, 20, 16)}
    _place(zone, L, PIT, "Master Sapper Venna Crale", (PC[0], PC[1] + 4), [(86, 14), (12, 88), (92, 54)],
           rooms, PIT_BOSSES, PIT_CHESTS, PIT_ROOMS)
    return zone, L


def dress_pit(zone, L):
    """Winches and scaffold down the spiral, the saws in their gallery, carts in the hauling bay, and at the bottom the
    anchor itself with the cutting rig in it."""
    P = _snapped(zone, L)
    P("na_pit_winch", 56, 10, 4)                     # the way down
    P("na_scaffold_tower", 84, 40, 5)                # on the ramp
    P("wm_dig_scaffold", 14, 50, 4)
    P("sf_hand_winch", 70, 84, 3)
    P("cs_crystal_saw_frame", 82, 14, 4)             # the Saw Gallery
    P("cs_crystal_saw_rig", 88, 18, 4)
    P("cs_crystal_haul_cart", 20, 84, 3)             # the Hauling Bay
    P("ae_crystal_crates", 20, 90, 3)
    P("ae_gravity_anchor", PC[0], PC[1] - 2, 8)      # the Anchor Root: the anchor, the rig cutting into it
    P("cs_crystal_saw_rig", PC[0] - 7, PC[1] + 2, 4)
    P("cs_crystal_winch", PC[0] + 7, PC[1] + 2, 4)
    return zone, L


def build_pit_full():
    zone, L = build_pit()
    dress_pit(zone, L)
    L.finish([PIT_PORTAL] + list(PIT_BOSSES.values()) + PIT_CHESTS)
    return zone, L


PIT_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                   light={"layer": "light_crystal_cave", "strength": 0.26, "breathe": 0.18},
                   particles={"sprites": ["p_mote_arcane"], "count": 4, "size": 0.35, "fall": 4,
                              "wind": 2, "sway": 4, "spin": 0})


def generate_pit():
    zone, _L = build_pit_full()
    register_baked(zone, PIT_BAKED)
    for k, v in PIT_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


CAVES = {SEEDVAULT: generate_seedvault, SLIP: generate_slip, PIT: generate_pit}
BUILDS = {SEEDVAULT: build_seedvault_full, SLIP: build_slip_full, PIT: build_pit_full}
