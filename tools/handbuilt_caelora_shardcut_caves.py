"""
Hand-built underground of the Shardcut (docs/shardcut_brief.md). Kyle's standing rules: rooms with loops, no hallway
simulators, no blobs, and shapes that vary across a zone and from the zones before (the Lenswold had a lab grid and a
rift with stations; the Coffer Ring a hanging pocket round a hole and a comb of bays).

  THE OLD WORKINGS   off the North Shardcut's haul road (26,160), 12-13, a cave: one boss.
                     MAN-MADE, A MINE PLAN. The first workings in the Brightvein, abandoned when the seam ran out up
                     here: one long main adit in from the door, three drifts crossing it like the rungs of a ladder, the
                     ends of the drifts joined by a back gallery so the level loops, and a lower level down a winze at
                     the far end, flooded where the pumps stopped. The Splitstone crews hold it now, and their boss
                     waits in the flooded level: "Crowbar" Dunn.

  THE SEAM HEART     off the South Shardcut's Brightvein (186,96), 16-17, the Shardcut's story cave: one boss.
                     NATURAL, ALONG THE SEAM. The Brightvein runs down into the island as one long diagonal vein of
                     crystal, and where it swells there are geodes, chambers lined with points. The way in follows the
                     vein down, the geodes hang off it on both sides, and two of them have broken through into each other
                     so the descent loops. At the bottom, the heart of the seam, where the Gnawers are eating it from
                     below: the Seam-Eater.

HARD CONTRACTS (world/portal_manager.py)
  the Old Workings   (4,40)   <-> the North Shardcut (26,160)
  the Seam Heart     (80,8)   <-> the South Shardcut (186,96)
"""
from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube
from tools.handbuilt_caelora_canopy_caves import _near_walkable, _place

SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
GEM = "assets/tiles/caelora/gems/"
BLD = "assets/buildings/"

NORTH, SOUTH = "The North Shardcut", "The South Shardcut"
WORKINGS = "The Old Workings"
HEART = "The Seam Heart"


def _dir(name):
    import os
    for d in (CSP, GEM, SKP, BLD):
        if os.path.exists(f"{d}{name}.png"):
            return d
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


# ============================================================================================ THE OLD WORKINGS
WORK_SIZE = (96, 72)
WORK_PORTAL = (4, 40)
WORK_BAKED = "assets/tiles/caelora/baked_old_workings"
WORK_BOSSES = {}
WORK_CHESTS = []
WORK_ROOMS = {}
#: the mine plan, square-cut: (x0, y0, x1, y1)
GALLERIES = {
    "The Main Adit":      (4, 37, 70, 42),
    "The North Drift":    (20, 10, 24, 37),
    "The Middle Drift":   (40, 8, 44, 64),
    "The East Drift":     (58, 8, 62, 37),
    "The South Drift":    (58, 42, 62, 66),
    "The Back Gallery":   (20, 8, 62, 12),
    "The Low Gallery":    (40, 62, 62, 66),
    "The Winze Head":     (66, 30, 76, 48),
}
#: the stalls cut off the drifts where the seam was followed, and the flooded lower level past the winze
STALLS = [(10, 18, 19, 24), (25, 24, 34, 30), (45, 22, 54, 28), (30, 50, 39, 56), (63, 52, 72, 58)]
FLOODED = (80, 22, 94, 58)
FLOOD_POOLS = [(84, 30, 3, 2), (90, 46, 3, 3), (84, 52, 2, 2)]


def build_workings():
    W, H = WORK_SIZE
    zone = Tilemap(WORKINGS, W, H, "The first workings in the Brightvein, abandoned when the seam ran out up here: a "
                                   "mine plan of drifts off one long adit, and a lower level the pumps have stopped "
                                   "keeping dry.")
    zone.is_cave = True
    zone.region = NORTH
    zone.fixed_spawns = False
    px, py = WORK_PORTAL
    L = CaveLayout(zone, (px + 2, py))
    b = L.b
    for r in list(GALLERIES.values()) + STALLS:
        _rect(b, *r)
    _rect(b, 76, 36, 80, 42)                                  # the winze, down to the flooded level
    _rect(b, *FLOODED)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    for (cx, cy, rx, ry) in FLOOD_POOLS:
        for y in range(cy - ry, cy + ry + 1):
            for x in range(cx - rx, cx + rx + 1):
                if ((x - cx) / max(rx, 1)) ** 2 + ((y - cy) / max(ry, 1)) ** 2 <= 1.0:
                    zone.set_tile(x, y, "shallow_water", "base")
    rooms = {k: (x0, y0, x1 - x0 + 1, y1 - y0 + 1) for k, (x0, y0, x1, y1) in GALLERIES.items()}
    rooms["The Flooded Level"] = (FLOODED[0], FLOODED[1], FLOODED[2] - FLOODED[0] + 1, FLOODED[3] - FLOODED[1] + 1)
    _place(zone, L, WORKINGS, '"Crowbar" Dunn', (88, 40), [(14, 20), (50, 25), (68, 55)],
           rooms, WORK_BOSSES, WORK_CHESTS, WORK_ROOMS)
    return zone, L


def dress_workings(zone, L):
    """Pit props and old rails, cut blocks nobody hauled out, the Splitstone crews' stolen crystal and their tents, and
    the dead pump at the winze."""
    P = _snapped(zone, L)
    P("cs_cut_block_stack", 30, 40, 3)               # the main adit
    P("cs_crystal_haul_cart", 50, 39, 3)
    P("cs_cutters_rack", 14, 38, 3)
    P("cs_spoil_pile", 22, 30, 3)                    # the drifts and stalls
    P("cs_gem_cyan_bed", 11, 23, 2, solid=False)
    P("cs_gem_sapphire_spires", 46, 22, 3)
    P("cs_bandit_tarp_tent", 34, 53, 4)
    P("cs_spoil_pile", 64, 57, 3)
    P("cs_crystal_winch", 72, 38, 4)                 # the winze head
    P("ab_quench_tank", 70, 46, 4)
    P("cs_cut_crystal_lantern", 84, 26, 3, solid=False)   # the flooded level
    P("cs_gem_aquamarine_blades", 92, 34, 3)
    P("cs_toppled_crane", 86, 56, 4)
    return zone, L


def build_workings_full():
    zone, L = build_workings()
    dress_workings(zone, L)
    L.finish([WORK_PORTAL] + list(WORK_BOSSES.values()) + WORK_CHESTS)
    return zone, L


def build_workings_baked():
    return build_workings_full()


WORK_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                    light={"layer": "light_crystal_cave", "strength": 0.26, "breathe": 0.25},
                    particles={"sprites": ["p_mote_arcane"], "count": 4, "size": 0.4, "fall": 3,
                               "wind": 0, "sway": 4, "spin": 0})


def generate_workings():
    zone, _L = build_workings_full()
    register_baked(zone, WORK_BAKED)
    for k, v in WORK_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE SEAM HEART
HEART_SIZE = (92, 92)
HEART_PORTAL = (80, 8)
HEART_BAKED = "assets/tiles/caelora/baked_seam_heart"
HEART_BOSSES = {}
HEART_CHESTS = []
HEART_ROOMS = {}
#: the vein itself: one long diagonal run of crystal, down and west into the island
VEIN = [(80, 8), (74, 16), (66, 24), (58, 34), (50, 44), (40, 54), (30, 64), (22, 74)]
#: the geodes that hang off it, (cx, cy, rx, ry, rot): lined with points, none alike
GEODES = {
    "The Upper Geode":    (84, 34, 9, 6, 20),
    "The Twin Geodes":    (40, 28, 7, 9, -15),
    "The Rose Geode":     (70, 54, 10, 7, 30),
    "The Hollow":         (20, 44, 8, 6, 0),
    "The Heart":          (24, 80, 13, 9, 10),
}
#: where the geodes reach the vein, and where two of them broke through into each other
BRANCHES = [
    ([(66, 26), (76, 32)], 3.0),
    ([(58, 32), (46, 28)], 3.0),
    ([(52, 44), (64, 52)], 3.0),
    ([(42, 52), (26, 46)], 3.0),
    ([(36, 30), (24, 40)], 2.6),              # the Twin Geodes broke through into the Hollow
    ([(82, 38), (72, 50)], 2.6),              # the Upper Geode broke through into the Rose Geode
]


def build_heart():
    W, H = HEART_SIZE
    zone = Tilemap(HEART, W, H, "The Brightvein's heart: one long vein of crystal running down into the island, geodes "
                                "swelling off it, and at the bottom the place where something is eating the seam from "
                                "below.")
    zone.is_cave = True
    zone.region = SOUTH
    zone.fixed_spawns = False
    px, py = HEART_PORTAL
    L = CaveLayout(zone, (px, py + 2))
    b = L.b
    tube(b, VEIN, 6.0, 5.0, ph=0.4)
    for i, (cx, cy, rx, ry, rot) in enumerate(GEODES.values()):
        cavern(b, cx, cy, rx, ry, rot, 0.7 + 0.8 * i)
    for i, (pts, w) in enumerate(BRANCHES):
        tube(b, pts, w, w * 0.9, ph=1.7 + i)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {n: (int(cx - rx), int(cy - ry), int(2 * rx), int(2 * ry)) for n, (cx, cy, rx, ry, _r) in GEODES.items()}
    rooms["The Vein"] = (20, 8, 64, 70)
    _place(zone, L, HEART, "The Seam-Eater", (22, 82), [(86, 36), (40, 24), (72, 56)],
           rooms, HEART_BOSSES, HEART_CHESTS, HEART_ROOMS)
    return zone, L


def dress_heart(zone, L):
    """Gems lining the geodes, sapphire high up and amethyst lower down where the seam turns, the Gnawers' burrows and
    the dull chewed crystal at the bottom, the heart itself."""
    P = _snapped(zone, L)
    P("cs_gem_sapphire_pillar", 88, 30, 4)           # the Upper Geode: still blue up here
    P("cs_gem_blue_burst", 80, 38, 3)
    P("cs_gem_amethyst_spires", 44, 24, 4)           # the Twin Geodes: turning violet
    P("cs_gem_lilac_fan", 36, 32, 3)
    P("cs_gem_rose_bed", 74, 52, 2, solid=False)     # the Rose Geode
    P("cs_gem_violet_burst", 66, 58, 3)
    P("cs_gem_amethyst_blades", 18, 42, 3)           # the Hollow
    P("cs_gnawer_burrow", 30, 76, 3, solid=False)    # the Heart: chewed from below
    P("cs_gnawer_burrow", 16, 84, 3, solid=False)
    P("cs_gnawed_crystal_boulder", 32, 84, 4)
    P("cs_gem_amethyst_pillar", 14, 76, 4)
    return zone, L


def build_heart_full():
    zone, L = build_heart()
    dress_heart(zone, L)
    L.finish([HEART_PORTAL] + list(HEART_BOSSES.values()) + HEART_CHESTS)
    return zone, L


def build_heart_baked():
    return build_heart_full()


HEART_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.45},
                     light={"layer": "light_crystal_cave", "strength": 0.34, "breathe": 0.40},
                     particles={"sprites": ["p_mote_arcane"], "count": 7, "size": 0.4, "fall": -6,
                                "wind": 0, "sway": 6, "spin": 0})


def generate_heart():
    zone, _L = build_heart_full()
    register_baked(zone, HEART_BAKED)
    for k, v in HEART_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone
