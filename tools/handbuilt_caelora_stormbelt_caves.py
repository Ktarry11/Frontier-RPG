"""
Hand-built underground of the Stormbelt (project doc claude/caelora_24_48_brief.md). Kyle's standing rules: rooms with
loops, no hallway simulators, no blobs, shapes that vary from the caves before (a grid of drawer-stacks, a zigzag tear,
a spiral, a branching growth, nested rings, a processional, a switchback, a ladder, a braided channel), and "zones in
zones": each cave has a part that doesn't look like the rest.

  STRIKEGLASS HOLLOW  off the Glass Fields, 30, a cave: one boss.
                      NATURAL, A STARBURST. Lightning struck one spot hard enough to drive it into the rock, and fused
                      glass cracks went out from it in every direction: a crater chamber in the middle, jagged rays of
                      different lengths, a glass pocket at the tip of each, and two cross-cracks that join neighbouring
                      rays so the cave loops. The crater's floor is still molten-bright where the bolt landed.

  THE FLOODED ADIT    off the Press Yards, 31, the Stormbelt's story cave: one boss.
                      MAN-MADE, A HERRINGBONE. The Ascendancy's mine: one long incline cut down from the yard, drifts
                      branching off it on the slant on alternate sides, their far ends joined by a gallery the rain has
                      flooded, and at the bottom the pumping chamber where the overseer keeps the prisoners working.

HARD CONTRACTS (world/portal_manager.py)
  Strikeglass Hollow  (48,1)  <-> the Stormbelt (the Glass Fields)
  the Flooded Adit    (2,4)   <-> the Stormbelt (36,46), the Press Yards
"""
import math
import os

from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube
from tools.handbuilt_caelora_canopy_caves import _near_walkable, _place

PARENT = "The Stormbelt"
GLASS = "Strikeglass Hollow"
ADIT = "The Flooded Adit"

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


def _jag(b, a, z, w, seed):
    """A jagged crack from a to z: straight runs with sharp kinks, the way glass breaks."""
    import random
    rnd = random.Random(seed)
    (ax, ay), (zx, zy) = a, z
    pts = [(ax, ay)]
    n = 4
    for i in range(1, n):
        t = i / n
        px, py = ax + (zx - ax) * t, ay + (zy - ay) * t
        nx, ny = -(zy - ay), (zx - ax)
        ln = math.hypot(nx, ny) or 1.0
        k = rnd.uniform(-4.0, 4.0)
        pts.append((px + nx / ln * k, py + ny / ln * k))
    pts.append((zx, zy))
    for i in range(len(pts) - 1):
        tube(b, [pts[i], pts[i + 1]], w, w, ph=0.3 * i + seed)


# ============================================================================================ STRIKEGLASS HOLLOW
GLASS_SIZE = (96, 90)
GLASS_PORTAL = (48, 1)
GLASS_BAKED = "assets/tiles/sky/baked_strikeglass_hollow"
GLASS_BOSSES = {}
GLASS_CHESTS = []
GLASS_ROOMS = {}
CRATER = (48, 48, 12)
#: the rays: (angle in degrees, length past the crater's rim); the way in comes down the north ray
RAYS = [(-90, 30), (-30, 32), (20, 26), (75, 30), (140, 28), (200, 33)]
POCKET_R = 5
POCKET_NAMES = ["The North Pocket", "The North-East Pocket", "The East Pocket", "The South Pocket",
                "The South-West Pocket", "The West Pocket"]


def _ray_tip(deg, ln):
    a = math.radians(deg)
    r = CRATER[2] + ln
    return (CRATER[0] + r * math.cos(a), CRATER[1] + r * math.sin(a))


def build_glass():
    W, H = GLASS_SIZE
    zone = Tilemap(GLASS, W, H, "Where a bolt struck hard enough to drive into the rock: a crater chamber still bright "
                                "where it landed, jagged cracks of fused glass going out from it in every direction, and "
                                "a glass pocket at the end of each.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = GLASS_PORTAL
    L = CaveLayout(zone, (px, py + 3))
    b = L.b
    cavern(b, CRATER[0], CRATER[1], CRATER[2], CRATER[2] - 1, 0, ph=0.2)           # the Crater
    tips = {}
    for i, (deg, ln) in enumerate(RAYS):
        a = math.radians(deg)
        start = (CRATER[0] + (CRATER[2] - 3) * math.cos(a), CRATER[1] + (CRATER[2] - 3) * math.sin(a))
        tip = _ray_tip(deg, ln)
        _jag(b, start, tip, 3.4, 1.1 + i)
        cavern(b, tip[0], tip[1], POCKET_R, POCKET_R - 1, 15 * i, ph=2.0 + i)
        tips[deg] = tip
    tube(b, [GLASS_PORTAL, (48, 6), tips[-90]], 3.6, 3.6, ph=0.9)                  # down into the north pocket
    # the cross-cracks: two pairs of neighbouring rays joined, so the cave loops
    _jag(b, _ray_tip(20, 16), _ray_tip(75, 14), 3.2, 9.0)
    _jag(b, _ray_tip(140, 14), _ray_tip(200, 18), 3.2, 11.0)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {"The Crater": (CRATER[0] - 12, CRATER[1] - 12, 24, 24)}
    for name, (x, y) in zip(POCKET_NAMES, tips.values()):
        rooms[name] = (int(x - POCKET_R), int(y - POCKET_R), 2 * POCKET_R, 2 * POCKET_R)
    chests = [tuple(int(v) for v in _ray_tip(d, ln)) for d, ln in ((200, 33), (-30, 32), (140, 28))]
    _place(zone, L, GLASS, "The Fulgurite", (CRATER[0], CRATER[1]), chests, rooms, GLASS_BOSSES, GLASS_CHESTS,
           GLASS_ROOMS)
    return zone, L


def dress_glass(zone, L):
    """Glass spikes along the rays, lightning breaks in the crater, burnt crystal in the pockets."""
    P = _snapped(zone, L)
    for i, (deg, ln) in enumerate(RAYS):
        x, y = _ray_tip(deg, ln * 0.5)
        P("cs_crystal_burst" if i % 2 else "sk_crystal_spire", int(x), int(y), 4)
    for deg in (-60, 50, 170):
        a = math.radians(deg)
        P("sk_lightning_breach", int(CRATER[0] + 8 * math.cos(a)), int(CRATER[1] + 8 * math.sin(a)), 3, solid=False)
    for deg, ln in RAYS[1::2]:
        x, y = _ray_tip(deg, ln)
        P("ff_burnt_crystal", int(x) + 2, int(y), 3)
    return zone, L


def build_glass_full():
    zone, L = build_glass()
    dress_glass(zone, L)
    L.finish([GLASS_PORTAL] + list(GLASS_BOSSES.values()) + GLASS_CHESTS)
    return zone, L


GLASS_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.42},
                     light={"layer": "light_crystal_cave", "strength": 0.28, "breathe": 0.34},
                     particles={"sprites": ["p_spark_lightning"], "count": 4, "size": 0.35, "fall": 0,
                                "wind": 2, "sway": 6, "spin": 30})


def generate_glass():
    zone, _L = build_glass_full()
    register_baked(zone, GLASS_BAKED)
    for k, v in GLASS_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE FLOODED ADIT
ADIT_SIZE = (104, 90)
ADIT_PORTAL = (2, 4)
ADIT_BAKED = "assets/tiles/sky/baked_flooded_adit"
ADIT_BOSSES = {}
ADIT_CHESTS = []
ADIT_ROOMS = {}
#: the incline: down from the yard, north-west to south-east
INCLINE = [(4, 4), (26, 22), (50, 42), (72, 62), (88, 76)]
#: the drifts: (fraction along the incline, side +1 north-east / -1 south-west, length)
DRIFTS = [(0.18, 1, 20), (0.30, -1, 22), (0.46, 1, 24), (0.58, -1, 24), (0.74, 1, 20), (0.84, -1, 20)]
PUMP = (88, 78, 11, 8)


def _incline_at(f):
    pts = INCLINE
    seg = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    tot = sum(seg)
    d = f * tot
    for i, s in enumerate(seg):
        if d <= s:
            t = d / s
            return (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * t, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * t)
        d -= s
    return pts[-1]


def _drift_end(f, side, ln):
    x, y = _incline_at(f)
    # the incline runs down-right; a drift leaves it at forty-five degrees, up-right on one side, down-left on the other
    dx, dy = (0.94, -0.34) if side > 0 else (-0.34, 0.94)
    return (x + dx * ln, y + dy * ln)


def build_adit():
    W, H = ADIT_SIZE
    zone = Tilemap(ADIT, W, H, "The Ascendancy's crystal mine: one long incline cut down from the yard, drifts off it on "
                               "alternate sides, their far ends joined by a gallery the rain has flooded, and the pumping "
                               "chamber at the bottom where the prisoners are kept working.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = ADIT_PORTAL
    L = CaveLayout(zone, (px + 3, py + 2))
    b = L.b
    _rect(b, 1, 1, 9, 9)                                            # the landing in off the yard
    for i in range(len(INCLINE) - 1):                               # the incline, cut square
        b.corridor([INCLINE[i], INCLINE[i + 1]], width=5)
    ends = {}
    for i, (f, side, ln) in enumerate(DRIFTS):                      # the drifts, cut square, a face at each end
        a = _incline_at(f)
        z = _drift_end(f, side, ln)
        b.corridor([(int(a[0]), int(a[1])), (int(z[0]), int(z[1]))], width=3)
        _rect(b, int(z[0]) - 3, int(z[1]) - 3, int(z[0]) + 3, int(z[1]) + 3)
        ends.setdefault(side, []).append(z)
    # the flooded galleries: raw and wet, joining the drifts' far ends on each side, so the mine loops
    for side, pts in ends.items():
        pts = [(int(x), int(y)) for (x, y) in pts]
        for i in range(len(pts) - 1):
            tube(b, [pts[i], pts[i + 1]], 3.6, 3.6, ph=1.5 + side + 0.4 * i)
    cavern(b, *PUMP, 0, ph=2.4)                                     # the pumping chamber
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    ne = ends[1]
    sw = ends[-1]
    rooms = {"The Incline": (4, 4, 86, 74),
             "The North Drifts": (int(min(x for x, _ in ne)) - 4, int(min(y for _, y in ne)) - 4,
                                  int(max(x for x, _ in ne) - min(x for x, _ in ne)) + 8,
                                  int(max(y for _, y in ne) - min(y for _, y in ne)) + 8),
             "The Flooded Gallery": (int(min(x for x, _ in sw)) - 4, int(min(y for _, y in sw)) - 4,
                                     int(max(x for x, _ in sw) - min(x for x, _ in sw)) + 8,
                                     int(max(y for _, y in sw) - min(y for _, y in sw)) + 8),
             "The Pumping Chamber": (PUMP[0] - 11, PUMP[1] - 8, 22, 16)}
    _place(zone, L, ADIT, "Overseer Kalla Venn", (PUMP[0], PUMP[1]),
           [tuple(int(v) for v in ne[1]), tuple(int(v) for v in sw[2]), tuple(int(v) for v in ne[-1])],
           rooms, ADIT_BOSSES, ADIT_CHESTS, ADIT_ROOMS)
    return zone, L


def dress_adit(zone, L):
    """Ore carts and lamps down the incline, cages and a winch in the drifts, the pumps and the overseer's crates in the
    chamber at the bottom."""
    P = _snapped(zone, L)
    for f in (0.12, 0.40, 0.66):
        x, y = _incline_at(f)
        P("ab_ore_cart", int(x) + 2, int(y) - 1, 3)
    for (f, side, ln) in DRIFTS[::2]:
        x, y = _drift_end(f, side, ln)
        P("ab_cage", int(x), int(y), 4)
    x, y = _drift_end(*DRIFTS[3])
    P("gz_shaft_winch", int(x), int(y), 5)
    P("ae_crystal_crates", PUMP[0] - 6, PUMP[1] - 3, 3)
    P("ae_crystal_boiler", PUMP[0] + 5, PUMP[1] - 4, 6)
    P("cs_crystal_haul_cart", PUMP[0] - 4, PUMP[1] + 4, 3)
    return zone, L


def build_adit_full():
    zone, L = build_adit()
    dress_adit(zone, L)
    L.finish([ADIT_PORTAL] + list(ADIT_BOSSES.values()) + ADIT_CHESTS)
    return zone, L


ADIT_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                    light={"layer": "light_crystal_cave", "strength": 0.18, "breathe": 0.12},
                    particles={"sprites": ["p_raindrop"], "count": 4, "size": 0.32, "fall": 14,
                               "wind": 0, "sway": 1, "spin": 0})


def generate_adit():
    zone, _L = build_adit_full()
    register_baked(zone, ADIT_BAKED)
    for k, v in ADIT_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


CAVES = {GLASS: generate_glass, ADIT: generate_adit}
BUILDS = {GLASS: build_glass_full, ADIT: build_adit_full}
