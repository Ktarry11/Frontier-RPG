"""
Hand-built Veyrward March (232x196), levels 36-41: where the high road and the low road meet (project doc
claude/caelora_24_48_brief.md).

Kyle, 15 Dec 2026: "Siege line", "Light on veyr", then "Veyr warbands", "A fortress on the wall" and "Breached in
places". The March is Aurelion's westernmost frontier, a wall of islands facing Vyr'kesh across the open sky. The Veyr
warbands come over in raids, dig in on the islands in front of the wall and throw themselves at it season after season.
This season the wall's south bastion fell, and the Veyr have their talons on it.

ONE IDENTITY, ONE SHAPE: a siege line seen from above. One long wall of islands runs north to south down the middle of
the map, a rampart of pale brick along its spine with towers and ballista platforms on it, Wardenrise built into its
middle. East of the wall is home: the supply yards, tents, carts and grass. West of it is no-man's land: churned earth,
trenches with duckboards, scorched craters, and past them the Veyr's own camps of nests and totems, and the roost
spires they ride out from. Every island west of the wall looks like it's been fought over, because it has.

    The Supply Yards ....... east: where both roads come in, the wall's stores and tents behind the line (36)
    The North Bastion ...... the wall's north end, still held, the Sallyport tunnels under it (37)
    The Wall Gate .......... the wall's middle, Wardenrise's two gates (the fortress is its own map) (37)
    The Trenches ........... west of the gate: no-man's land, trench lines and craters (37-38)
    The Fallen Bastion ..... the wall's south end, broken off and held by the Veyr (38-39)
    The Talon Camps ........ south-west: the Veyr warbands' siege camps (39-40)
    The Roost Spires ....... north-west: the spires the Veyr fly out from (40-41)

HARD CONTRACTS (world/portal_manager.py)
  portals  the Stonefallen (231,44); the Stormbelt (231,140); Wardenrise's east gate (154,100) and west gate (124,100), one map
  portals  the Sallyports (139,14); the Bastion Undercroft (139,188); the Hollow Nest (24,16)
  portals  the Drydock Reach (196,0), north out of the Supply Yards (live 16 Dec 2026)
  portals  the Sundered Bastion's two wings: the Keep (139,150) and the Footings (131,178), on the Fallen Bastion
"""
import os

import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_sunward_crown import _fbm, _puff, _poly, _seg_dist

BAKED_DIR = "assets/tiles/sky/baked_veyrward_march"
NAME = "The Veyrward March"
W, H = 232, 196
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"
_DIRS = (CSP, SKP, BLD)

PORTALS = {(231, 44): "The Stonefallen", (231, 140): "The Stormbelt", (154, 100): "Wardenrise",
           (124, 100): "Wardenrise", (139, 8): "The Sallyports", (139, 188): "The Bastion Undercroft",
           (24, 14): "The Hollow Nest", (196, 0): "The Drydock Reach",
           (139, 150): "The Sundered Bastion: The Keep",          # the keep's gate, the bastion's north end (17 Dec 2026)
           (131, 178): "The Sundered Bastion: The Footings"}      # the stair down to the footings
ARRIVALS = [(226, 44), (226, 140), (160, 100), (118, 100), (139, 12), (139, 183), (24, 18), (196, 5), (139, 155),
            (131, 183)]
LATER_PORTALS = {}
START = (226, 44)

# ---------------------------------------------------------------- the islands
SUPPLY = [(178, 12), (206, 4), (228, 24), (230, 70), (222, 104), (230, 160), (210, 190), (182, 186), (174, 150),
          (180, 104), (172, 60)]
#: the wall: one long thin island down the middle, wider where Wardenrise sits, broken off at the south
WALL_N = [(131, 6), (147, 6), (148, 74), (130, 74)]
WALL_GATE = [(124, 82), (154, 82), (154, 118), (124, 118)]
WALL_S = [(131, 126), (147, 126), (147, 132), (131, 132)]          # the stub that's left above the breach
FALLEN = [(127, 148), (151, 148), (151, 192), (127, 192)]          # the bastion that fell, broken off below the breach
TRENCHES = [(72, 62), (102, 56), (108, 80), (106, 138), (88, 148), (70, 126), (68, 90)]
CAMPS = [(6, 102), (46, 96), (54, 130), (50, 178), (26, 190), (4, 164)]
ROOST = [(8, 6), (56, 4), (68, 20), (60, 44), (34, 52), (6, 42)]
ISLANDS = (SUPPLY, WALL_N, WALL_GATE, WALL_S, FALLEN, TRENCHES, CAMPS, ROOST)

#: the lobes, each with a cache behind its cover (tools/build_veyrward_march_secrets.py)
LOBES = [
    ([(214, 182), (226, 180), (228, 192), (216, 194)], 0.4),
    ([(4, 70), (14, 68), (16, 80), (4, 82)], 0.4),
    ([(84, 168), (96, 166), (98, 178), (86, 180)], 0.4),
]
NECKS = [
    ([(222, 44), (236, 44)], 4.0),               # the road down from the Stonefallen, run out to the map's edge
    ([(222, 140), (236, 140)], 4.0),             # the road over from the Stormbelt
    ([(196, 10), (196, -4)], 3.0),               # the Drydock Reach's road north, later
    ([(212, 174), (220, 186)], 2.6),
    ([(10, 100), (10, 76)], 2.6),
    ([(86, 144), (90, 172)], 2.6),
    ([(139, 2), (139, 12)], 3.0),                # the Sallyports' stair at the North Bastion's tip
]
#: the wall-walks and spans
BRIDGES = [
    ([(176, 44), (146, 44)], 2.8),               # the Supply Yards to the North Bastion
    ([(182, 100), (152, 100)], 3.2),             # the Supply Yards to Wardenrise's east gate
    ([(139, 72), (139, 84)], 2.6),               # the North Bastion to the Wall Gate along the wall-walk
    ([(139, 116), (139, 128)], 2.6),             # the Wall Gate to the stub above the breach
    ([(178, 170), (148, 170)], 2.6),             # the Supply Yards to the Fallen Bastion: the old supply span
    ([(126, 100), (104, 100)], 3.0),             # Wardenrise's west gate out into the Trenches
    ([(132, 56), (104, 62)], 2.4),               # a sally span off the North Bastion into the Trenches
    ([(130, 160), (100, 140)], 2.4),             # the Fallen Bastion to the Trenches
    ([(74, 126), (50, 134)], 2.6),               # the Trenches to the Talon Camps
    ([(76, 66), (56, 42)], 2.6),                 # the Trenches up to the Roost Spires
]
#: the breach: where the south bastion broke off the wall, a gap nobody's bridged back
BREACH = [(126, 136), (152, 136), (154, 146), (124, 146)]
#: the rampart: the wall's spine, a line of pale brick down the whole of it
RAMPART = [(139, 6), (139, 134)]
FALLEN_RAMPART = [(139, 150), (139, 192)]
#: the trench lines, each a curve across no-man's land facing the wall
TRENCH_LINES = [
    [(78, 70), (90, 66), (102, 70)],
    [(72, 90), (88, 86), (104, 92)],
    [(74, 116), (90, 110), (104, 118)],
    [(80, 138), (92, 134), (102, 138)],
]
#: the craters, where the ballistae and the Veyr's fire pots landed
CRATERS = [(84, 78, 3.0), (96, 104, 3.5), (82, 128, 2.6), (94, 60, 2.4), (100, 126, 2.8), (134, 162, 3.2),
           (145, 178, 2.6), (76, 100, 2.4)]
MESAS = []
LINKS = []


def _wob(gx, gy, amp=1.0):
    return amp * (1.4 * _puff(gx, gy, 2.9) + 0.6 * np.sin(0.39 * gx + 0.21 * gy) + 0.5 * np.sin(0.63 * gy - 0.27 * gx))


def _warp(gx, gy, amp):
    return (gx + amp * _fbm(gx, gy, 2.1) + 0.5 * amp * _puff(gx, gy, 3.3),
            gy + amp * _fbm(gx, gy, 4.7) + 0.5 * amp * _puff(gx, gy, 5.9))


#: the wall is built, not grown: its islands keep straight edges, the rest wobble
_BUILT = (WALL_N, WALL_GATE, WALL_S, FALLEN)


def _rock_raw(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    wx, wy = _warp(gx, gy, 2.2)
    wild = np.minimum.reduce([_poly(wx, wy, P) for P in ISLANDS if P not in _BUILT]) + _wob(gx, gy)
    built = np.minimum.reduce([_poly(gx, gy, P) for P in _BUILT]) + 0.25 * _wob(gx, gy)
    c = np.minimum(wild, built)
    for pts, amp in LOBES:
        c = np.minimum(c, _poly(gx, gy, pts) + _wob(gx, gy, amp))
    for pts, hw in NECKS:
        c = np.minimum(c, _seg_dist(gx, gy, pts) - hw)
    # the breach: torn out of the wall, ragged
    c = np.maximum(c, -(_poly(gx, gy, BREACH) + 1.2 * _wob(gx, gy)))
    return c


def bridge_mask(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.shape(gx), 99.0)
    for pts, hw in BRIDGES:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw)
    return out


_GRID_R = 4
_CACHE = {}


def _cached(name, fn):
    if name not in _CACHE:
        xs = (np.arange((W + 4) * _GRID_R) + 0.5) / _GRID_R - 2.0
        ys = (np.arange((H + 4) * _GRID_R) + 0.5) / _GRID_R - 2.0
        GX, GY = np.meshgrid(xs, ys)
        _CACHE[name] = np.asarray(fn(GX, GY), np.float32)
    return _CACHE[name]


def _sample(arr, gx, gy):
    from scipy.ndimage import map_coordinates
    fx = (np.asarray(gx, float) + 2.0) * _GRID_R - 0.5
    fy = (np.asarray(gy, float) + 2.0) * _GRID_R - 0.5
    shp = np.shape(fx)
    return map_coordinates(arr, [np.ravel(fy), np.ravel(fx)], order=1, mode="nearest").reshape(shp)


def _smoothed(name, raw, tiles):
    def fn(GX, GY):
        from scipy.ndimage import gaussian_filter
        return gaussian_filter(np.asarray(raw(GX, GY), np.float32), tiles * _GRID_R, mode="nearest")
    return _cached(name, fn)


def rock_field(gx, gy):
    return _sample(_smoothed("rock", _rock_raw, 1.2), gx, gy)


def _sea_exact(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum(rock_field(gx, gy), bridge_mask(gx, gy) + 0.1 * _fbm(gx, gy, 1.0))
    edge = np.maximum.reduce([-0.5 - gx, gx - (W - 0.5), -0.5 - gy, gy - (H - 2.0)])
    return np.maximum(land, edge * 3.0)


def sea(gx, gy):
    return _sample(_cached("sea", _sea_exact), gx, gy)


#: a dusk sky over the front: smoke-grey and gold, the island undersides dark
SKY = {"far": "sky_far_dusk", "parallax": 0.30, "drift": 4.0, "wisps": 0.5, "sun": 0.30, "far_tiles": 10,
       "underside": 6.0, "side_drop": 3.4, "side_dark": 0.66, "side_col": (120, 110, 104), "lip_light": 22.0}


def plaza_field(P, wp):
    """The wall-walks and spans, over the gaps only."""
    from tools.bake_ashenvale import smoothstep
    over_the_gap = smoothstep(-1.5, 0.5, rock_field(P.gx, P.gy))
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy))) * over_the_gap


# ---------------------------------------------------------------- the ground
_T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tiles")


def _tile(rel, rec=None):
    return (os.path.join(_T, rel + ".png"), 0.5, rec, None)


GROUNDS = {
    "rampart":  "caelora/ground/cs_terrace_paving",        # the wall's spine: pale brick
    "yard":     "deadwind/ground/dw_camp_mud",             # the Supply Yards' trodden mud
    "churn":    "feralas/ground/fe_dug_earth",             # no-man's land, churned
    "ashgrass": "plaguelands/ground/pl_grass_ash",         # what grass is left west of the wall
    "boards":   "plaguelands/ground/pl_bulwark_earth",     # the trenches' duckboards
    "scorch":   "azshara/ground/az_scorched",               # the craters
    "nest":     "sky/ground/vy_nest_floor",                # the Talon Camps' nesting ground
    "parade":   "sky/ground/vy_parade_ground_clean",       # the camps' trampled muster ground
    "spire":    "sky/ground/sk_storm_rock",                # the Roost Spires' bare rock
    "talon":    "sky/ground/vy_talon_stone",               # the spires' carved ledges
}
EXTRA_MATERIALS = {f"vm_{k}": (f"vm_{k}", _tile(v)) for k, v in GROUNDS.items()}
#: the rampart is weathered stone, not new brick: greyed and darkened so it reads as the wall's spine, not a stripe
EXTRA_MATERIALS["vm_rampart"] = ("vm_rampart", _tile(GROUNDS["rampart"], rec=(34, 0.10, 0.74)))
#: the trenches' duckboards, dark with mud
EXTRA_MATERIALS["vm_boards"] = ("vm_boards", _tile(GROUNDS["boards"], rec=(28, 0.30, 0.62)))


def _region(gx, gy, poly, soft=4.0):
    from tools.bake_ashenvale import smoothstep
    return 1.0 - smoothstep(-soft, 1.0, _poly(gx, gy, poly))


def _any_seg(gx, gy, lines):
    out = np.full(np.shape(gx), 99.0)
    for pts in lines:
        out = np.minimum(out, _seg_dist(gx, gy, pts))
    return out


def extra_scores(P, S):
    from tools.bake_ashenvale import smoothstep
    gx, gy = P.gx, P.gy
    rd = road_dist(gx, gy)
    core = smoothstep(-0.6, 0.6, rd)
    over_gap = smoothstep(-1.5, 0.5, rock_field(gx, gy))
    land = (1 - core) * (1 - over_gap)
    path = core * (1 - over_gap)
    n = P.noise(5.0, "vm_mix", octaves=2)
    a = smoothstep(0.40, 0.62, n)
    n2 = P.noise(11.0, "vm_mix2", octaves=2)
    wx, wy = _warp(gx, gy, 1.2)
    rampart = 1.0 - smoothstep(1.6, 3.0, np.minimum(_seg_dist(wx, wy, RAMPART), _seg_dist(wx, wy, FALLEN_RAMPART))
                                + 0.8 * _fbm(gx, gy, 4.3))
    wall = np.maximum.reduce([_region(gx, gy, p, 1.5) for p in _BUILT])
    supply = _region(gx, gy, SUPPLY)
    west = np.maximum(_region(gx, gy, TRENCHES), smoothstep(0.0, 1.0, _region(gx, gy, FALLEN, 1.5)))
    camps = _region(gx, gy, CAMPS)
    roost = _region(gx, gy, ROOST)
    tw = _warp(gx, gy, 1.5)
    tdist = _any_seg(tw[0], tw[1], TRENCH_LINES) + 0.7 * _fbm(gx, gy, 5.1)
    trench = 1.0 - smoothstep(1.6, 3.2, tdist)                 # the dug trench, dark earth
    duck = 1.0 - smoothstep(0.3, 0.9, tdist)                   # the duckboards down its middle, broken in places
    duck = duck * smoothstep(0.35, 0.5, n2)
    crater = np.zeros_like(gx, dtype=np.float32)
    for (cx, cy, r) in CRATERS:
        d = np.hypot(gx - cx, gy - cy) + 0.8 * _fbm(gx, gy, 3.7)
        crater = np.maximum(crater, 1.0 - smoothstep(r - 0.6, r + 0.8, d))
    out = {
        "vm_rampart": (4.0 * rampart * wall - 0.6).astype(np.float32),
        "vm_yard": (3.2 * supply * (1 - a) * smoothstep(0.45, 0.6, n2) * land - 1.0).astype(np.float32),
        "vm_churn": (3.4 * west * np.maximum(np.maximum(a, crater) * (1 - trench), trench) * land - 0.8)
        .astype(np.float32),
        "vm_ashgrass": (3.2 * west * (1 - a) * (1 - trench) * land - 0.9).astype(np.float32),
        "vm_boards": (4.4 * west * duck * (1 - crater) - 0.5).astype(np.float32),
        "vm_scorch": (4.2 * crater * (land + path * 0.6) - 0.4).astype(np.float32),
        "vm_nest": (3.4 * camps * a * land - 0.8).astype(np.float32),
        "vm_parade": (3.4 * camps * (1 - a) * smoothstep(0.5, 0.65, n2) * land - 1.0).astype(np.float32),
        "vm_spire": (3.4 * roost * a * land - 0.8).astype(np.float32),
        "vm_talon": (3.6 * roost * path - 0.6).astype(np.float32),
    }
    return out


ISLETS = []
LAKES = {"pools": [(196, 120, 3, 2, 0.0, 0.6)]}
DEEP_SHRINK = {"pools": 4.0}
RIVERS = []
FORDS = []
WOODS = []
BELTS = []
CLEARINGS = [
    (222, 44, 8, 6),            # the road in from the Stonefallen
    (222, 140, 8, 6),           # the road in from the Stormbelt
    (150, 100, 4, 6),           # Wardenrise's east gate
    (128, 100, 4, 6),           # Wardenrise's west gate
    (139, 12, 5, 4),            # the Sallyports
    (139, 183, 6, 4),           # the Undercroft
    (24, 18, 6, 5),             # the Hollow Nest
]
BLUEBELL_PATCHES = []
CORRUPT_PATCHES = []
BURNED_PATCHES = [(100, 104, 4, 3), (134, 160, 4, 3), (48, 140, 3, 2)]
PAVED_PATCHES = []
LUSH = 0.0
DARK_SUPPRESS = 0.6
GRADE = (0.92, 1.02)
DROP = None

GAPS = [("ell", 228, 44, 4, 3), ("ell", 228, 140, 4, 3), ("ell", 156, 100, 3, 3), ("ell", 122, 100, 3, 3),
        ("ell", 139, 9, 3, 2), ("ell", 139, 187, 3, 2), ("ell", 24, 15, 3, 2), ("ell", 196, 3, 4, 3)]

ROADS = {
    "stonefallen": ([(226, 44), (206, 46), (192, 56), (186, 74), (186, 90), (182, 100)], 2.4),
    "stormbelt":   ([(226, 140), (206, 136), (192, 124), (186, 110), (182, 100)], 2.4),
    "east_gate":   ([(182, 100), (160, 100)], 2.6),
    "north":       ([(192, 56), (180, 46), (160, 44), (146, 44), (139, 40), (139, 12)], 2.2),
    "wall_walk":   ([(139, 40), (139, 84)], 1.8),
    "drydock":     ([(192, 56), (194, 30), (196, 3)], 2.0),
    "fallen":      ([(192, 124), (188, 150), (178, 170), (148, 170), (139, 172), (139, 183)], 2.2),
    "trench":      ([(118, 100), (100, 100), (90, 108), (80, 120), (74, 126), (50, 134), (36, 150), (26, 162)], 2.2),
    "roost":       ([(100, 100), (96, 84), (86, 72), (76, 66), (56, 42), (40, 28), (24, 18)], 2.0),
    "sally":       ([(139, 56), (132, 56), (104, 62), (96, 84)], 1.8),
    "fallen_w":    ([(139, 172), (130, 160), (100, 140), (90, 130), (80, 120)], 1.8),
}


class _Spec(E.Spec):
    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.minimum(out, -(np.asarray(rock_field(gx, gy)) + 3.0))


SPEC = _Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
             mesas=MESAS, ridges=[], woods=WOODS, belts=BELTS, clearings=CLEARINGS,
             rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: the people out on the line (tools/build_veyrward_march_people.py writes their records); most live in Wardenrise
NPC_POSITIONS = {
    "vm_quartermaster":  (200, 70),    # the Supply Yards' quartermaster, counting what comes in off both roads
    "vm_road_warden":    (214, 128),   # meets the Stormbelt road
    "vm_bastion_captain": (146, 34),   # holds the North Bastion
    "vm_trench_sergeant": (96, 96),    # the last sergeant still in the Trenches
    "vm_breach_scout":   (184, 162),   # watches the Fallen Bastion from the old supply span's east end
    "vm_veyr_deserter":  (42, 114),    # a Veyr who's had enough, hiding at the camps' edge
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
    ("The Supply Yards", 166, 0, 66, 196, None),
    ("The North Bastion", 120, 0, 40, 80, None),
    ("The Wall Gate", 116, 80, 46, 46, None),
    ("The Fallen Bastion", 120, 126, 40, 70, None),
    ("The Trenches", 62, 52, 54, 104, None),
    ("The Talon Camps", 0, 90, 62, 106, None),
    ("The Roost Spires", 0, 0, 74, 60, None),
]

#: trees only behind the wall, where there's anything left to grow
TREES = {"The Supply Yards": [("sk_wind_tree", 6), ("cs_young_tree", 6)], None: [("sk_wind_tree", 6)]}
NO_TREES = {"The North Bastion", "The Wall Gate", "The Fallen Bastion", "The Trenches", "The Talon Camps",
            "The Roost Spires"}


def _grid():
    ys, xs = np.mgrid[0:H, 0:W]
    return xs + 0.5, ys + 0.5


def drop_mask(L=None):
    return sea(*_grid()) > 0


def on_a_bridge(pad=1.5):
    return bridge_mask(*_grid()) < pad


def in_a_camp():
    gx, gy = _grid()
    m = np.zeros((H, W), bool)
    for (cx, cy, rx, ry) in [(224, 44, 6, 5), (224, 140, 6, 5), (156, 100, 5, 5), (122, 100, 5, 5),
                             (139, 10, 5, 4), (139, 185, 5, 4), (24, 16, 5, 4), (196, 4, 5, 4)]:
        m |= (np.abs(gx - cx) < rx) & (np.abs(gy - cy) < ry)
    return m


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "Aurelion's westernmost frontier: a wall of islands facing the open sky toward "
                             "Vyr'kesh, Wardenrise built into its middle, and in front of it the trenches and the "
                             "Veyr warbands' camps. The south bastion fell this season.",
                             "Caelora - The Veyrward March", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.place_links(L, LINKS)
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, list(NPC_POSITIONS.values()) + list(RECRUIT_SPOTS.values()) + CHEST_SPOTS
                      + list(LATER_PORTALS))
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.free_mask[drop_mask(L)] = False
    L.free_mask[on_a_bridge()] = False
    L.free_mask[in_a_camp()] = False
    place_trees(L)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


def _subzone_at(x, y):
    hit = None
    for (key, sx, sy, sw, sh, _d) in SUBZONES:
        if sx <= x < sx + sw and sy <= y < sy + sh:
            hit = key
    return hit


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


def place_trees(L, seed=9401):
    """A few wind-bent windbreaks behind the wall, never west of it."""
    import math
    import random
    from scipy import ndimage
    rnd = random.Random(seed)
    yy, xx = np.mgrid[0:H, 0:W]
    for d in L.zone.landmarks:
        ax, ay, w, h = d["anchor_x"], d["anchor_y"], d["width_tiles"], d["height_tiles"]
        L.free_mask[max(0, ay - 2):ay + h + 6, max(0, ax - 4):ax + w + 4] = False
    for pts, hw in NECKS:
        L.free_mask[_seg_dist(xx + 0.5, yy + 0.5, pts) < hw + 3.5] = False
    ok = ndimage.binary_erosion(L.free_mask, np.ones((5, 5), bool))
    cands = list(zip(*np.nonzero(ok)))
    rnd.shuffle(cands)
    centres, placed = [], 0
    for cy, cx in cands:
        cx, cy = int(cx), int(cy)
        sub = _subzone_at(cx, cy)
        if sub in NO_TREES:
            continue
        if not L.free_mask[cy, cx] or any(math.hypot(cx - px, cy - py) < 24 for px, py in centres):
            continue
        kinds = TREES.get(sub) or TREES[None]
        name, h = kinds[rnd.randrange(len(kinds))]
        trunks = []
        for _ in range(30):
            if len(trunks) >= rnd.randint(2, 3):
                break
            ang, rr = rnd.uniform(0, 6.283), rnd.uniform(0.0, 4.0)
            tx, ty = int(round(cx + rr * math.cos(ang))), int(round(cy + 0.75 * rr * math.sin(ang)))
            if not (2 <= tx < W - 2 and 2 <= ty < H - 2) or not L.free_mask[ty, tx]:
                continue
            if any(math.hypot(tx - ax, ty - ay) < 2.6 for ax, ay in trunks):
                continue
            if L.prop(name, tx, ty, h + rnd.choice((-1, 0, 0, 1)), path_dir=_dir(name), solid="core", nudge=0):
                trunks.append((tx, ty))
        if len(trunks) >= 2:
            centres.append((cx, cy))
            placed += len(trunks)
            yy2, xx2 = np.ogrid[0:H, 0:W]
            L.free_mask[(xx2 - cx) ** 2 + ((yy2 - cy) / 0.8) ** 2 <= 6.0 ** 2] = False
    for d in L.zone.landmarks:
        ax, ay, w, h = d["anchor_x"], d["anchor_y"], d["width_tiles"], d["height_tiles"]
        L.free_mask[max(0, ay - 1):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    L.trees_placed = placed
    L.groves = len(centres)


def sprinkle(L):
    """Behind the wall, crates and barrels; in no-man's land, broken bolts, rubble and bones; in the camps, the Veyr's
    feathers and bones. Nothing on the paths."""
    import random
    rnd = random.Random(9403)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    by_side = {
        "home": [("ae_crystal_crates", 0.012, 10, 3), ("mg_rain_barrel", 0.022, 8, 3), ("cs_haystack", 0.028, 4, 3)],
        "front": [("ff_barricade", 0.016, 10, 3), ("pl_bone_barricade", 0.026, 8, 3), ("fe_bone_pile", 0.036, 10, 2),
                  ("bone_pile", 0.044, 8, 2)],
        "veyr": [("vy_nest_bowl", 0.014, 8, 3), ("fe_bone_pile", 0.024, 6, 2), ("nb_feather_charms", 0.032, 6, 3)],
    }
    n = {}
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        sub = _subzone_at(x, y)
        side = ("home" if sub in ("The Supply Yards", None) else
                "veyr" if sub in ("The Talon Camps", "The Roost Spires") else "front")
        r = rnd.random()
        for name, upto, cap, h in by_side[side]:
            if r < upto:
                if n.get(name, 0) < cap and L.prop(name, x, y, h, path_dir=_dir(name), solid=False, nudge=0):
                    n[name] = n.get(name, 0) + 1
                    L.free_mask[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = False
                break
    L.clutter = tuple(n.values())


CHEST_SPOTS = [(186, 24), (214, 90), (196, 160), (178, 176), (146, 60), (132, 26), (146, 112), (130, 186),
               (148, 158), (84, 100), (100, 128), (78, 70), (30, 110), (44, 176), (14, 140), (40, 170),
               (30, 40), (64, 20), (50, 30)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


#: what stands in front of each lobe's cache (tools/build_veyrward_march_secrets.py)
COVERS = [("ae_crystal_crates", 220, 188, 3), ("vy_clan_totem", 9, 76, 6), ("ff_barricade", 91, 174, 3)]

#: nothing hangs off these islands: a chain over the drop reads as floating (the Stormbelt's lesson)
HANGING = []


def dress(L):
    def P(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=_dir(n), **kw)

    for (n, x, y, h) in COVERS:
        P(n, x, y, h, nudge=0)
    for (n, x, y, h) in HANGING:
        L.deco(n, x, y, h, path_dir=_dir(n))
    # ---- the Supply Yards: tents in rows, crates and carts, the field infirmary, the signal tower
    for (x, y) in [(198, 70), (206, 78), (214, 86), (198, 88), (214, 70)]:
        P("ae_soldier_tent", x, y, 5)
    P("command_war_tent", 206, 60, 7)
    P("be_command_tent", 200, 112, 7)
    P("cs_overturned_cart", 214, 52, 3)
    P("cs_crystal_haul_cart", 184, 112, 3)
    P("ae_crystal_crates", 178, 60, 3)
    P("ae_crystal_crates", 210, 150, 3)
    P("frontier_watchtower", 220, 100, 10)
    P("ae_banner", 186, 92, 6)
    P("ae_banner", 186, 108, 6)
    # ---- the North Bastion: the tower, a ballista platform, the stair down to the Sallyports
    P("ae_wall_tower", 132, 30, 10)
    P("kh_siege_platform", 146, 54, 6)
    P("ae_bombard_tower", 130, 64, 8)
    P("ae_sigil_banner", 146, 22, 6)
    # ---- the Wall Gate: Wardenrise's walls either side of its gates (the fortress is its own map)
    P("ae_fortress_wall", 126, 84, 9, road_ok=True)
    P("ae_fortress_wall", 126, 112, 9, road_ok=True)
    P("ae_wall_tower", 150, 84, 10)
    P("ae_wall_tower", 150, 114, 10)
    P("kh_siege_platform", 136, 118, 6)
    # ---- the stub above the breach: the last of the wall, a broken tower looking over the gap
    P("cs_toppled_tower", 140, 128, 6)
    # ---- the Fallen Bastion: the Veyr's now: their banners on the wall's own stone, a war roost on the tower
    P("be_ruined_tower", 130, 156, 9)
    P("vy_feather_banner", 146, 160, 6)
    P("vy_war_roost", 132, 176, 8)
    P("vy_talon_brazier", 148, 178, 4, solid=False)
    # ---- the Trenches: barricades along the lines, a wrecked ballista, stakes facing the wall
    P("ff_barricade", 92, 78, 3)
    P("fw_stake_barricade", 100, 116, 4)
    P("ash_glaive_barricade", 82, 100, 4)
    P("fe_trench_edge", 74, 136, 3, solid=False)
    P("ff_trench", 92, 62, 3, solid=False)
    # ---- the Talon Camps: the warbands' nests, totems and roosts
    P("vy_clan_totem", 36, 120, 7)
    P("vy_war_roost", 20, 136, 8)
    P("vy_war_roost", 46, 172, 8)
    P("vy_talon_arch", 36, 150, 8, road_ok=True)
    P("vy_feather_banner", 28, 150, 6)
    P("vy_talon_brazier", 40, 132, 4, solid=False)
    P("vy_nest_bowl", 14, 170, 4)
    # ---- the Roost Spires: the watch perches the riders launch from, the lightning spire
    P("vy_watch_perch", 50, 18, 9)
    P("vy_watch_perch", 54, 34, 9)
    P("vy_lightning_spire", 18, 44, 10)
    P("vy_market_perch", 36, 44, 7)
    P("vy_rune_pillar_broken", 32, 36, 5)


def register_baked(zone):
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


#: dusk over the front, ash and a little smoke on the wind, a haze over everything
SCREEN_LIGHT = {"layer": "light_dusk", "strength": 0.16, "breathe": 0.05}
SCREEN_SHADE = {"layer": "shade_dust_haze", "strength": 0.22}
SCREEN_PARTICLES = {"sprites": ["p_ash", "p_ash_burning", "p_smoke_grey"], "count": 7, "size": 0.45, "fall": 4,
                    "wind": 18, "sway": 6, "spin": 12}


def generate_veyrward_march():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.shade = dict(SCREEN_SHADE)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS) + list(LATER_PORTALS),
                              npc=list(NPC_POSITIONS.values()))
