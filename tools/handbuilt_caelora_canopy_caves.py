"""
Hand-built underground of the Gilded Canopy (docs/gilded_canopy_brief.md): Kyle, 28 Nov 2026, "Two caves". Kyle's
standing rules: rooms with loops, no hallway simulators, no blobs, no shape the game already has.

  THE GLIMMERPOOLS     off the Strangled Sanctuary (22,96), 12-14, a cave: one boss.
                       THE TERRACES. The surge's sap seeps down through the rock and pools, and the pools glow. They've
                       built themselves into terraces the way hot springs do: three long shelves stepping up the
                       grotto, each with its glowing pools set into it and the path winding between them, joined by a
                       stair at each end so every shelf is a loop. At the top, the deepest pool, and the thing that's
                       grown fat drinking from it: Lanternjaw.

  ROOTMOTHER'S HOLLOW  under the fastest-growing tree (60,150), 14-16, the Canopy's story cave: one boss.
                       THE ROOTS, UPSIDE DOWN. You go in down the taproot and it forks, and forks again, the way a
                       tree does upside down: the outer roots end in hollows where the Gnawers are climbing up, the
                       inner ones grow back together round the Knot, and from the Knot one last root runs up to the
                       heart of the system, where the Rootmother has grown into the tree's own roots. A thin root off
                       the west hollow reaches the heart from the side, for a party that wants round the Knot.

HARD CONTRACTS (world/portal_manager.py)
  the Glimmerpools       (42,77) <-> the Gilded Canopy (22,96)
  Rootmother's Hollow    (46,89) <-> the Gilded Canopy (60,150)
"""
from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube

SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"

PARENT = "The Gilded Canopy"
POOLS_NAME = "The Glimmerpools"
HOLLOW = "Rootmother's Hollow"


def _near_walkable(zone, x, y, rad=5, dry=True):
    best = None
    for dy in range(-rad, rad + 1):
        for dx in range(-rad, rad + 1):
            xx, yy = int(x) + dx, int(y) + dy
            if not (0 <= xx < zone.width and 0 <= yy < zone.height) or not zone.is_walkable(xx, yy):
                continue
            if dry and zone.base_layer[yy][xx] in ("shallow_water", "deep_water"):
                continue
            d = dx * dx + dy * dy
            if best is None or d < best[0]:
                best = (d, xx, yy)
    return None if best is None else (best[1], best[2])


def _place(zone, L, name, boss_name, boss_at, chests, rooms, out_bosses, out_chests, out_rooms):
    W, H = zone.width, zone.height
    boss = _near_walkable(zone, *boss_at)
    out_bosses.clear()
    out_bosses[boss_name] = boss
    L.mark("boss_marker", *boss)
    zone.boss_position = boss
    zone.boss_positions = [(boss[0], boss[1], boss_name)]
    out_chests[:] = []
    for (x, y) in chests:
        p = _near_walkable(zone, x, y)
        assert p, (name, x, y)
        out_chests.append(p)
        L.mark("chest", *p)
    zone.add_subzone(name, 0, 0, W, H)
    out_rooms.clear()
    out_rooms.update(rooms)
    for rname, r in rooms.items():
        zone.add_subzone(rname, *r)


def _snapped(zone, L):
    def P(name, x, y, h, where=CSP, solid="core"):
        p = _near_walkable(zone, x, y, rad=3)
        return L.prop(name, p[0], p[1], h, where=where, solid=solid) if p else L.skipped.append((name, x, y))
    return P


# ============================================================================================ THE GLIMMERPOOLS
POOLS_SIZE = (84, 80)
POOLS_PORTAL = (42, 77)
POOLS_BAKED = "assets/tiles/caelora/baked_glimmerpools"
POOLS_BOSSES = {}
POOLS_CHESTS = []
POOLS_ROOMS = {}
#: the terraces, bottom to top: (cx, cy, rx, ry, tilt): long shelves, not rooms
TERRACES = [(42, 63, 31, 7, 3), (40, 44, 32, 7, -4), (44, 26, 26, 6, 2)]
#: the stairs between them, one at each end of every shelf, so each shelf is a loop
STAIRS = [[(14, 60), (12, 54), (15, 47)], [(70, 60), (73, 53), (69, 47)],
          [(15, 41), (16, 35), (22, 29)], [(66, 41), (68, 34), (63, 29)]]
#: the glowing pools set into the shelves: (cx, cy, rx, ry, phase); the Wellpool at the top is the deep one
GLIMMER_POOLS = [(26, 64, 5.0, 2.6, 0.2), (44, 62, 4.0, 2.4, 0.9), (60, 64, 5.0, 2.6, 1.7),
                 (28, 44, 5.0, 2.6, 2.3), (52, 45, 6.0, 2.8, 0.5),
                 (34, 26, 4.0, 2.2, 1.1), (54, 26, 4.0, 2.2, 2.8),
                 (42, 9, 7.0, 3.2, 0.4)]


def build_pools():
    W, H = POOLS_SIZE
    zone = Tilemap(POOLS_NAME, W, H, "A grotto under the Canopy where the surge's sap seeps through the rock and pools, "
                                     "and the pools glow, stepped up the rock in terraces.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = POOLS_PORTAL
    L = CaveLayout(zone, (px, py - 2))
    b = L.b
    tube(b, [POOLS_PORTAL, (42, 72), (44, 68)], 4.0, 5.0, ph=0.4)
    for i, (cx, cy, rx, ry, rot) in enumerate(TERRACES):
        cavern(b, cx, cy, rx, ry, rot, 0.3 + 0.7 * i)
    for i, pts in enumerate(STAIRS):
        tube(b, pts, 3.2, 3.0, ph=0.6 + 0.5 * i)
    tube(b, [(44, 22), (42, 17), (42, 14)], 3.6, 4.2, ph=1.9)        # the last stair, up to the Wellpool
    cavern(b, 42, 9, 15, 6, -2, 2.4)                                   # the Wellpool's chamber
    cavern(b, 76, 44, 5, 4, 20, 1.3)                                   # a side pocket off the middle shelf
    tube(b, [(70, 44), (76, 44)], 3.0, 3.0, ph=0.2)
    POOLS_POOLS[:] = GLIMMER_POOLS
    _apply_pools(zone, GLIMMER_POOLS)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    _place(zone, L, POOLS_NAME, "Lanternjaw", (42, 14), [(76, 44), (12, 64), (70, 26)],
           {"The Low Terrace": (10, 55, 64, 16), "The Middle Terrace": (8, 36, 66, 16),
            "The High Terrace": (18, 19, 52, 14), "The Wellpool": (26, 2, 32, 14)},
           POOLS_BOSSES, POOLS_CHESTS, POOLS_ROOMS)
    return zone, L


POOLS_POOLS = []


def dress_pools(zone, L):
    """Kyle's CS15 (28 Nov 2026): travertine lips where the terraces step down, sap-crystal and sap columns where the
    roots drip, glowing lilies on the pools, lantern fungi and moss curtains on the walls."""
    P = _snapped(zone, L)
    P("cs_pool_rim", 42, 4, 3)                       # the Wellpool's lip, worn smooth
    P("cs_travertine_lip", 26, 22, 4)                # the terraces stepping down into each other
    P("cs_travertine_lip", 62, 22, 4)
    P("cs_travertine_lip", 40, 52, 4)
    P("cs_glow_lilies", 26, 61, 2, solid=False)      # on the pools
    P("cs_glow_lilies", 52, 42, 2, solid=False)
    P("cs_sap_column", 20, 66, 5)                    # the roots come down through the roof, dripping
    P("cs_sap_crystal_cluster", 66, 46, 4)
    P("cs_sap_crystal_cluster", 30, 30, 3)
    P("cs_root_crystal", 18, 26, 4)
    P("cs_lantern_fungus", 30, 8, 4)
    P("cs_lantern_fungus", 56, 10, 4)
    P("cs_lantern_fungus", 76, 40, 3)
    P("cs_glow_moss_curtain", 10, 44, 4)
    P("cs_glow_moss_curtain", 60, 58, 4)
    P("cs_glow_mushrooms", 36, 58, 2, solid=False)
    P("cs_glow_mushrooms", 64, 40, 2, solid=False)
    P("cs_crystal_lantern", 48, 70, 3)               # someone's been down here before you
    return zone, L


def build_pools_full():
    zone, L = build_pools()
    dress_pools(zone, L)
    L.finish([POOLS_PORTAL] + list(POOLS_BOSSES.values()) + POOLS_CHESTS)
    return zone, L


def build_pools_baked():
    return build_pools_full()


POOLS_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.45},
                     light={"layer": "light_crystal_cave", "strength": 0.35, "breathe": 0.35},
                     particles={"sprites": ["p_seed_glow", "p_bubble"], "count": 7, "size": 0.4, "fall": -4,
                                "wind": 0, "sway": 10, "spin": 20})


def generate_pools():
    zone, _L = build_pools_full()
    register_baked(zone, POOLS_BAKED)
    for k, v in POOLS_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ ROOTMOTHER'S HOLLOW
HOLLOW_SIZE = (92, 92)
HOLLOW_PORTAL = (46, 89)
HOLLOW_BAKED = "assets/tiles/caelora/baked_rootmothers_hollow"
HOLLOW_BOSSES = {}
HOLLOW_CHESTS = []
HOLLOW_ROOMS = {}
#: the roots: (points, width at the start, width at the end), thick near the taproot and thinning out
ROOTS = [
    ([HOLLOW_PORTAL, (46, 80), (47, 72), (46, 64)], 5.0, 4.4),           # the taproot
    ([(46, 64), (38, 60), (30, 55), (20, 50)], 4.0, 3.4),                # the west root
    ([(46, 64), (55, 59), (63, 55), (72, 50)], 4.0, 3.4),                # the east root
    ([(20, 50), (12, 42), (10, 34), (12, 26)], 3.2, 2.8),                # the west outer root, to the hollow
    ([(72, 50), (80, 42), (82, 34), (80, 26)], 3.2, 2.8),                # the east outer root, to the hollow
    ([(20, 50), (28, 44), (36, 37), (42, 33)], 3.0, 3.0),                # the west inner root, grown into the Knot
    ([(72, 50), (64, 44), (56, 37), (50, 33)], 3.0, 3.0),                # the east inner root, grown into the Knot
    ([(46, 27), (45, 21), (46, 16)], 3.8, 4.4),                          # the last root, up to the heart
    ([(14, 19), (22, 14), (32, 11)], 2.4, 2.4),                          # the thin root, from the west hollow
]
#: where the roots fork they swell: (cx, cy, rx, ry, rot)
KNOTS = [(46, 64, 6, 4, 10), (20, 50, 5, 4, -20), (72, 50, 5, 4, 25)]


def build_hollow():
    W, H = HOLLOW_SIZE
    zone = Tilemap(HOLLOW, W, H, "Down among the roots of the fastest-growing tree on Caelora, where they fork and "
                                 "fork again and grow back together round something at their heart.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = HOLLOW_PORTAL
    L = CaveLayout(zone, (px, py - 2))
    b = L.b
    for i, (pts, w0, w1) in enumerate(ROOTS):
        tube(b, pts, w0, w1, ph=0.35 * i)
    for i, (cx, cy, rx, ry, rot) in enumerate(KNOTS):
        cavern(b, cx, cy, rx, ry, rot, 0.8 + 0.6 * i)
    cavern(b, 12, 22, 7, 5, -10, 1.4)               # the west hollow, where the Gnawers climb up
    cavern(b, 80, 22, 7, 5, 15, 2.1)                # the east hollow
    cavern(b, 46, 32, 10, 5, 0, 0.6)                # the Knot: the inner roots grown together
    cavern(b, 40, 35, 4, 3, 30, 1.9)                # its lobes where each root came in
    cavern(b, 53, 35, 4, 3, -30, 2.6)
    cavern(b, 46, 10, 15, 6, 0, 3.1)                # the heart, where the Rootmother has grown in
    cavern(b, 34, 12, 5, 4, -15, 0.9)               # its west side, where the thin root comes out
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    _place(zone, L, HOLLOW, "The Rootmother", (46, 9), [(10, 22), (82, 22), (46, 30)],
           {"The Taproot": (40, 60, 14, 32), "The West Roots": (4, 26, 40, 36), "The East Roots": (50, 26, 40, 36),
            "The Knot": (34, 26, 24, 14), "The Heart of the Roots": (26, 2, 40, 16)},
           HOLLOW_BOSSES, HOLLOW_CHESTS, HOLLOW_ROOMS)
    return zone, L


def dress_hollow(zone, L):
    """Kyle's CS15: the Root Heart behind the Rootmother, root walls and arches down the roots, the Gnawers' side gone
    black with their burrows, cocoons in the Knot, a Pruner's gear left where he turned back."""
    P = _snapped(zone, L)
    P("cs_root_heart", 46, 4, 7)                    # what she's grown round
    P("cs_root_wall", 36, 6, 5)
    P("cs_root_wall", 56, 6, 5)
    P("cs_amber_sap_pool", 54, 12, 3, solid=False)
    P("cs_root_arch", 46, 22, 5, solid=False)       # the last root, up to the heart
    P("cs_root_crystal", 46, 36, 4)                 # the Knot's middle: the roots grown together round a crystal
    P("cs_root_cocoon", 40, 30, 4)
    P("cs_root_cocoon", 53, 30, 4)
    P("cs_gnawed_root", 12, 18, 4)                  # the Gnawers' side: the roots gone black
    P("cs_gnawer_burrow", 16, 20, 3, solid=False)
    P("cs_gnawed_root", 80, 18, 4)
    P("cs_gnawer_burrow", 76, 20, 3, solid=False)
    P("cs_root_knot", 20, 54, 4)
    P("cs_root_knot", 72, 54, 4)
    P("cs_glow_mushrooms", 34, 14, 3, solid=False)
    P("cs_glow_mushrooms", 44, 74, 2, solid=False)
    P("cs_pruner_gear", 50, 82, 3, solid=False)     # the Pruners came this far
    return zone, L


def build_hollow_full():
    zone, L = build_hollow()
    dress_hollow(zone, L)
    L.finish([HOLLOW_PORTAL] + list(HOLLOW_BOSSES.values()) + HOLLOW_CHESTS)
    return zone, L


def build_hollow_baked():
    return build_hollow_full()


HOLLOW_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.55},
                      light={"layer": "light_ember_underglow", "strength": 0.22, "breathe": 0.25},
                      particles={"sprites": ["p_sap_drop", "p_seed_glow"], "count": 6, "size": 0.4, "fall": 7,
                                 "wind": 0, "sway": 6, "spin": 10})


def generate_hollow():
    zone, _L = build_hollow_full()
    register_baked(zone, HOLLOW_BAKED)
    for k, v in HOLLOW_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone
