"""
Hand-built underground of the Veyrward March (project doc claude/caelora_24_48_brief.md). Kyle's standing rules: rooms
with loops, no hallway simulators, no blobs, shapes that vary from the caves before (drawer-stacks, a zigzag tear, a
spiral, a branching growth, nested rings, a processional, a switchback, a ladder, a braided channel, a starburst, a
herringbone, a circuit), and "zones in zones": each cave has a part that doesn't look like the rest.

  THE SALLYPORTS      under the North Bastion, 37: one boss.
                      MAN-MADE, A COMB. The wall's sally tunnels: one long gallery running under the wall, and the
                      sally tunnels going off it in a row like the teeth of a comb, each ending at a hidden door the
                      garrison used to slip out behind the Veyr. The Gnawers have come up from below and chewed round
                      burrows between the teeth, so the comb loops through their warren (the zone in the zone).

  THE BASTION UNDERCROFT under the Fallen Bastion, 38-39, the March's story cave: one boss.
                      MAN-MADE, A FIGURE EIGHT. The bastion's stores and chapel: two square cloisters of vaults sharing
                      one crossing in the middle. The Veyr broke in through the roof of the south cloister when the
                      bastion fell, and its middle is open to the sky now, nests built in the rubble (the zone in the
                      zone). Their warleader holds the crossing.

  THE HOLLOW NEST     inside the Roost Spires, 40-41: one boss.
                      NATURAL, A HONEYCOMB. The biggest spire is hollow, and the Veyr's war-birds have nested in it
                      for generations: round cells packed together, each opening into its neighbours, and at the top
                      the matriarch's cell, bigger than the rest, where the brood is raised.

HARD CONTRACTS (world/portal_manager.py)
  the Sallyports      (44,1)  <-> the March (139,8), the North Bastion's tip
  the Bastion Undercroft (44,1)  <-> the March (139,188), the Fallen Bastion
  the Hollow Nest     (44,88) <-> the March (24,14), the Roost Spires
"""
import math
import os

from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube
from tools.handbuilt_caelora_canopy_caves import _near_walkable, _place

PARENT = "The Veyrward March"
SALLY = "The Sallyports"
CROFT = "The Bastion Undercroft"
NEST = "The Hollow Nest"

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


def _seg(b, a, z, w):
    """A cut tunnel: straight, square-ish, the width w."""
    (ax, ay), (zx, zy) = a, z
    if ax == zx:
        _rect(b, int(ax - w // 2), min(ay, zy), int(ax + (w - 1) // 2), max(ay, zy))
    elif ay == zy:
        _rect(b, min(ax, zx), int(ay - w // 2), max(ax, zx), int(ay + (w - 1) // 2))
    else:
        tube(b, [a, z], w / 2, w / 2, ph=0.0)


# ============================================================================================ THE SALLYPORTS
SALLY_SIZE = (92, 72)
SALLY_PORTAL = (44, 1)
SALLY_BAKED = "assets/tiles/sky/baked_sallyports"
SALLY_BOSSES = {}
SALLY_CHESTS = []
SALLY_ROOMS = {}
SPINE_Y = 14
TEETH_X = [10, 24, 38, 52, 66, 80]
TOOTH_END = 56
#: the Gnawers' burrows, chewed between the teeth: (x, y, r)
BURROWS = [(17, 30, 5), (31, 44, 5), (45, 28, 6), (59, 42, 5), (73, 30, 5), (45, 50, 7)]
GNAW_LAIR = (45, 50)


def build_sally():
    W, H = SALLY_SIZE
    zone = Tilemap(SALLY, W, H, "The North Bastion's sally tunnels: one long gallery under the wall and the sallies going "
                                "off it like the teeth of a comb, each to a hidden door, and between them the round "
                                "burrows the Gnawers have chewed up from below.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = SALLY_PORTAL
    L = CaveLayout(zone, (px, py + 3))
    b = L.b
    _seg(b, (px, 0), (px, SPINE_Y), 4)                                       # the stair down from the bastion
    _rect(b, 6, SPINE_Y - 3, 84, SPINE_Y + 2)                                # the gallery
    for x in TEETH_X:
        _seg(b, (x, SPINE_Y), (x, TOOTH_END), 4)                             # the sallies
        _rect(b, x - 3, TOOTH_END - 2, x + 3, TOOTH_END + 4)                 # each one's hidden door
    for (x, y, r) in BURROWS:
        cavern(b, x, y, r, r - 1, 20, ph=x * 0.1)
    # the burrows chew through the teeth either side, so the comb loops
    for (x, y, r) in BURROWS[:5]:
        tube(b, [(x - 8, y), (x + 8, y)], 2.4, 2.4, ph=y * 0.2)
    tube(b, [(45, 28), (45, 50)], 2.6, 2.6, ph=1.3)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Gallery": (6, SPINE_Y - 3, 78, 6), "The Warren": (10, 22, 70, 36)}
    for i, x in enumerate(TEETH_X):
        rooms[f"Sally Door {i + 1}"] = (x - 3, TOOTH_END - 2, 6, 6)
    chests = [(TEETH_X[0], TOOTH_END + 2), (TEETH_X[-1], TOOTH_END + 2), (24, 20)]
    _place(zone, L, SALLY, "Gnashmother", GNAW_LAIR, chests, rooms, SALLY_BOSSES, SALLY_CHESTS, SALLY_ROOMS)
    return zone, L


def dress_sally(zone, L):
    """The garrison's kit along the gallery, barricades at the hidden doors, the Gnawers' mess in the burrows."""
    P = _snapped(zone, L)
    for x in (16, 44, 72):
        P("ae_crystal_crates", x, SPINE_Y - 1, 3)
    for x in TEETH_X[1::2]:
        P("ff_barricade", x, TOOTH_END + 2, 3)
    for (x, y, r) in BURROWS[::2]:
        P("fe_bone_pile", x + 2, y, 2, solid=False)
    P("cs_gnawer_burrow", 48, 52, 3)
    return zone, L


def build_sally_full():
    zone, L = build_sally()
    dress_sally(zone, L)
    L.finish([SALLY_PORTAL] + list(SALLY_BOSSES.values()) + SALLY_CHESTS)
    return zone, L


SALLY_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                     light={"layer": "light_ember_underglow", "strength": 0.14, "breathe": 0.2})


def generate_sally():
    zone, _L = build_sally_full()
    register_baked(zone, SALLY_BAKED)
    for k, v in SALLY_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE UNDERCROFT
CROFT_SIZE = (88, 96)
CROFT_PORTAL = (44, 1)
CROFT_BAKED = "assets/tiles/sky/baked_undercroft"
CROFT_BOSSES = {}
CROFT_CHESTS = []
CROFT_ROOMS = {}
#: the two cloisters: (x0, y0, x1, y1), each a ring of vaults round a solid middle
NORTH_CLOISTER = (14, 10, 74, 46)
SOUTH_CLOISTER = (14, 50, 74, 88)
CROSSING = (44, 48)
#: the hole the Veyr broke in through: the south cloister's middle, open to the sky
BREAK_IN = (44, 70, 12)


def _cloister(b, box, w=6):
    x0, y0, x1, y1 = box
    _rect(b, x0, y0, x1, y0 + w - 1)
    _rect(b, x0, y1 - w + 1, x1, y1)
    _rect(b, x0, y0, x0 + w - 1, y1)
    _rect(b, x1 - w + 1, y0, x1, y1)


def build_croft():
    W, H = CROFT_SIZE
    zone = Tilemap(CROFT, W, H, "The Fallen Bastion's undercroft: two cloisters of vaults sharing one crossing, the "
                                "south one's roof broken in where the Veyr came through, their nests in the rubble.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = CROFT_PORTAL
    L = CaveLayout(zone, (px, py + 3))
    b = L.b
    _seg(b, (px, 0), (px, NORTH_CLOISTER[1] + 2), 4)                          # down the bastion's stair
    _cloister(b, NORTH_CLOISTER)
    _cloister(b, SOUTH_CLOISTER)
    _rect(b, CROSSING[0] - 5, NORTH_CLOISTER[3] - 6, CROSSING[0] + 5, SOUTH_CLOISTER[1] + 6)   # the crossing
    _seg(b, (CROSSING[0], NORTH_CLOISTER[1] + 6), (CROSSING[0], NORTH_CLOISTER[3] - 6), 4)    # the north nave
    # the vaults off the north cloister's outer walls: stores and a chapel
    for (x, y) in [(8, 20), (8, 36), (80, 20), (80, 36)]:
        _rect(b, 4, y - 3, 16, y + 3) if x < 40 else _rect(b, 72, y - 3, 84, y + 3)
    # the break-in: the south cloister's middle, opened up to the sky
    cavern(b, BREAK_IN[0], BREAK_IN[1], BREAK_IN[2], BREAK_IN[2] - 2, 0, ph=0.7)
    for (x, y) in [(20, 70), (68, 70)]:
        tube(b, [(x, y), (BREAK_IN[0], BREAK_IN[1])], 2.6, 2.6, ph=x * 0.1)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The North Cloister": (NORTH_CLOISTER[0], NORTH_CLOISTER[1], 60, 36),
             "The Crossing": (CROSSING[0] - 5, NORTH_CLOISTER[3] - 6, 10, 12),
             "The South Cloister": (SOUTH_CLOISTER[0], SOUTH_CLOISTER[1], 60, 38),
             "The Break-In": (BREAK_IN[0] - 12, BREAK_IN[1] - 12, 24, 24),
             "The Chapel Vault": (76, 33, 8, 7), "The Bolt Store": (4, 17, 8, 7)}
    chests = [(6, 36), (82, 20), (44, 84)]
    _place(zone, L, CROFT, "Warleader Kaskra Bloodcrest", CROSSING, chests, rooms, CROFT_BOSSES, CROFT_CHESTS,
           CROFT_ROOMS)
    return zone, L


def dress_croft(zone, L):
    """The garrison's stores in the north cloister, the Veyr's nests and totems in the broken south."""
    P = _snapped(zone, L)
    for (x, y) in [(18, 14), (70, 14), (18, 42), (70, 42)]:
        P("ae_crystal_crates", x, y, 3)
    P("ae_banner", 82, 36, 5)
    P("vy_feather_banner", 44, 52, 5)
    for (x, y) in [(36, 64), (52, 76), (40, 78)]:
        P("vy_nest_bowl", x, y, 3)
    P("vy_clan_totem", 52, 64, 5)
    P("vy_talon_brazier", 34, 74, 3, solid=False)
    return zone, L


def build_croft_full():
    zone, L = build_croft()
    dress_croft(zone, L)
    L.finish([CROFT_PORTAL] + list(CROFT_BOSSES.values()) + CROFT_CHESTS)
    return zone, L


CROFT_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.44},
                     light={"layer": "light_cave_skylight", "strength": 0.22, "breathe": 0.1})


def generate_croft():
    zone, _L = build_croft_full()
    register_baked(zone, CROFT_BAKED)
    for k, v in CROFT_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE HOLLOW NEST
NEST_SIZE = (88, 92)
NEST_PORTAL = (44, 88)
NEST_BAKED = "assets/tiles/sky/baked_hollow_nest"
NEST_BOSSES = {}
NEST_CHESTS = []
NEST_ROOMS = {}
CELL_R = 5
#: the honeycomb: cells on a hex grid, rising from the way in at the bottom to the matriarch's cell at the top
CELL_STEP = 17.0
MATRIARCH = (44, 16, 10)


def _cells():
    out = []
    for row in range(4):
        y = 78 - row * CELL_STEP * 0.87
        n = 5 if row % 2 == 0 else 4
        x0 = 44 - (n - 1) * CELL_STEP / 2
        for i in range(n):
            out.append((x0 + i * CELL_STEP, y, row))
    return out


def build_nest():
    W, H = NEST_SIZE
    zone = Tilemap(NEST, W, H, "The hollow inside the tallest of the Roost Spires: the war-birds' cells packed like a "
                               "honeycomb, each opening into the next, and at the top the matriarch's cell, where the "
                               "brood is raised.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = NEST_PORTAL
    L = CaveLayout(zone, (px, py - 3))
    b = L.b
    cells = _cells()
    for (x, y, row) in cells:
        cavern(b, x, y, CELL_R, CELL_R - 1, 30 * row, ph=x * 0.07 + row)
    # each cell opens into its neighbours
    for i, (x, y, _r) in enumerate(cells):
        for (x2, y2, _r2) in cells[i + 1:]:
            if math.hypot(x2 - x, y2 - y) < CELL_STEP * 1.05:
                tube(b, [(x, y), (x2, y2)], 1.7, 1.7, ph=x * 0.05)
    cavern(b, MATRIARCH[0], MATRIARCH[1], MATRIARCH[2], MATRIARCH[2] - 2, 0, ph=0.4)
    top = [c for c in cells if c[2] == 3]
    for (x, y, _r) in top:
        if abs(x - MATRIARCH[0]) < 12:
            tube(b, [(x, y), (MATRIARCH[0], MATRIARCH[1])], 2.0, 2.0, ph=y * 0.1)
    tube(b, [(px, py), (px, 78)], 2.2, 2.2, ph=0.1)                          # in at the spire's foot
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Matriarch's Cell": (MATRIARCH[0] - 11, MATRIARCH[1] - 11, 22, 22)}
    for i, (x, y, row) in enumerate(cells):
        rooms[f"Cell {i + 1}"] = (int(x - CELL_R), int(y - CELL_R), 2 * CELL_R, 2 * CELL_R)
    chests = [(int(cells[0][0]), int(cells[0][1])), (int(cells[4][0]), int(cells[4][1])),
              (int(cells[-1][0]), int(cells[-1][1]))]
    _place(zone, L, NEST, "Mother Skreeva", MATRIARCH[:2], chests, rooms, NEST_BOSSES, NEST_CHESTS, NEST_ROOMS)
    return zone, L


def dress_nest(zone, L):
    """Nests in the cells, the matriarch's great nest, bones everywhere."""
    P = _snapped(zone, L)
    for i, (x, y, _row) in enumerate(_cells()):
        if i % 3 == 1:
            P("vy_nest_bowl", int(x), int(y) + 2, 3)
        elif i % 3 == 2:
            P("fe_bone_pile", int(x) + 2, int(y), 2, solid=False)
    P("vy_war_roost", MATRIARCH[0] + 6, MATRIARCH[1] - 4, 6)
    P("vy_clan_totem", MATRIARCH[0] - 7, MATRIARCH[1] - 3, 5)
    return zone, L


def build_nest_full():
    zone, L = build_nest()
    dress_nest(zone, L)
    L.finish([NEST_PORTAL] + list(NEST_BOSSES.values()) + NEST_CHESTS)
    return zone, L


NEST_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.4},
                    light={"layer": "light_cave_skylight", "strength": 0.18, "breathe": 0.12})


def generate_nest():
    zone, _L = build_nest_full()
    register_baked(zone, NEST_BAKED)
    for k, v in NEST_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


CAVES = {SALLY: generate_sally, CROFT: generate_croft, NEST: generate_nest}
