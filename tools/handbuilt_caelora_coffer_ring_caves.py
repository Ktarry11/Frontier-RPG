"""
Hand-built underground of the Coffer Ring (docs/coffer_ring_brief.md). Kyle's standing rules: rooms with loops, no
hallway simulators, no blobs, and shapes that vary across a zone and from the zone before (the Lenswold had a grid of
square labs and a rift with stations bolted on).

  THE UNDERHANG       under the Gnawed Rim (16,112), 19-20, a cave: one boss.
                      NATURAL, AND HANGING. Under the ring's west rim the rock is a shell over open sky. Ledges and
                      pockets cling round a great hole in the floor, the Drop, that the Gnawers chewed through from
                      below; the way round is a broken loop of ledges, and two narrow necks of rock cross the Drop
                      itself. Where they came up, the one that chewed the hole: the Rim-Eater.

  THE BONDED VAULTS   under the Tithe Yards (48,160), 21-22, the Coffer Ring's story cave: one boss.
                      MAN-MADE, A COMB. The Ascendancy's bonded store: a long upper aisle with storage bays off one side
                      like the teeth of a comb, a parallel lower aisle with bays off the other, two ramps joining the
                      aisles at either end so the floor is a loop, the Tally Hall where everything's booked in, and at
                      the far end the Strongroom, where the most important thing they took is kept. Depot-Marshal
                      Hadria Vence locked herself in with it.

HARD CONTRACTS (world/portal_manager.py)
  the Underhang       (40,77) <-> the Coffer Ring (16,112)
                      (42,46) <-> the Rootdark (30,166), the rope down through the Drop
  the Bonded Vaults   (6,40)  <-> the Coffer Ring (48,160)
"""
from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube
from tools.handbuilt_caelora_canopy_caves import _near_walkable, _place

SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"

PARENT = "The Coffer Ring"
UNDERHANG = "The Underhang"
VAULTS = "The Bonded Vaults"


def _dir(name):
    import os
    for d in (CSP, SKP, BLD):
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


# ============================================================================================ THE UNDERHANG
HANG_SIZE = (84, 80)
HANG_PORTAL = (40, 77)
#: the under-folk's rope, hung off the west neck where it crosses the Drop: down to the Rootdark (15 Dec 2026)
HANG_ROPE = (42, 46)
HANG_BAKED = "assets/tiles/caelora/baked_underhang"
HANG_BOSSES = {}
HANG_CHESTS = []
HANG_ROOMS = {}
#: the pockets round the Drop, (cx, cy, rx, ry, rot): uneven, none alike
POCKETS = {
    "The Shelf":          (40, 66, 13, 6, 8),
    "The West Pockets":   (14, 46, 8, 13, -12),
    "The Roost":          (24, 18, 11, 7, 20),
    "The East Hollows":   (68, 30, 9, 12, 16),
    "The Gnawing":        (64, 60, 10, 7, -18),
}
#: the ledges between the pockets, a broken loop round the Drop: (points, width)
LEDGES = [
    ([(30, 64), (20, 58), (15, 52)], 3.2),
    ([(14, 34), (16, 26), (22, 20)], 3.0),
    ([(34, 16), (48, 14), (60, 22), (66, 24)], 3.0),
    ([(70, 42), (68, 50), (66, 56)], 2.8),
    ([(54, 64), (50, 66)], 3.0),
]
#: two narrow necks of rock across the Drop itself
NECKS = [([(40, 60), (42, 46), (38, 32), (30, 22)], 2.4), ([(60, 58), (52, 44), (60, 36)], 2.2)]
#: the Drop: the hole the Gnawers chewed, open sky below; rock, nothing walks it except the necks
DROP = (42, 42, 14, 11)


def build_underhang():
    W, H = HANG_SIZE
    zone = Tilemap(UNDERHANG, W, H, "The hollow under the Coffer Ring's west rim: ledges and pockets clinging round a "
                                    "hole the Gnawers chewed right through the island, open sky below.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = HANG_PORTAL
    L = CaveLayout(zone, (px, py - 2))
    b = L.b
    tube(b, [HANG_PORTAL, (40, 72), (40, 68)], 4.0, 4.0, ph=0.2)         # down from the rim
    for i, (cx, cy, rx, ry, rot) in enumerate(POCKETS.values()):
        cavern(b, cx, cy, rx, ry, rot, 0.6 + 0.9 * i)
    for i, (pts, w) in enumerate(LEDGES):
        tube(b, pts, w, w * 0.85, ph=1.4 + i)
    # the Drop, then the two necks laid back over it
    dx0, dy0, rx, ry = DROP
    for y in range(dy0 - ry, dy0 + ry + 1):
        for x in range(dx0 - rx, dx0 + rx + 1):
            if ((x - dx0) / rx) ** 2 + ((y - dy0) / ry) ** 2 <= 1.0 + 0.15 * ((x * 7 + y * 3) % 5) / 5:
                zone.collision_layer[y][x] = "rock"
    for i, (pts, w) in enumerate(NECKS):
        tube(b, pts, w, w, ph=2.8 + i)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rx_, ry_ = HANG_ROPE
    zone.collision_layer[ry_][rx_] = None
    L.mark("portal", rx_, ry_)
    rooms = {n: (int(cx - rx), int(cy - ry), int(2 * rx), int(2 * ry)) for n, (cx, cy, rx, ry, _r) in POCKETS.items()}
    rooms["The Drop"] = (dx0 - rx, dy0 - ry, 2 * rx, 2 * ry)
    _place(zone, L, UNDERHANG, "The Rim-Eater", (68, 28), [(10, 48), (24, 14), (66, 62)],
           rooms, HANG_BOSSES, HANG_CHESTS, HANG_ROOMS)
    return zone, L


def dress_underhang(zone, L):
    """Burrows and chewed rock round the Drop, crystal the Gnawers haven't eaten yet, the rim's roots hanging through,
    an old roost on the north ledge."""
    P = _snapped(zone, L)
    P("cs_gnawer_burrow", 62, 58, 3, solid=False)
    P("cs_gnawer_burrow", 72, 34, 3, solid=False)
    P("cs_gnawer_burrow", 12, 42, 3, solid=False)
    P("cs_gnawed_root", 30, 18, 4)
    P("cs_root_crystal", 18, 52, 4)
    P("cs_crystal_dark", 66, 22, 3)
    P("sk_trailing_roots", 46, 62, 4, solid=False)
    P("cs_bird_nest", 20, 16, 3)
    P("cs_split_outcrop", 36, 70, 4)
    P("cs_heaved_slab", 58, 64, 3)
    return zone, L


def build_underhang_full():
    zone, L = build_underhang()
    dress_underhang(zone, L)
    L.finish([HANG_PORTAL, HANG_ROPE] + list(HANG_BOSSES.values()) + HANG_CHESTS)
    return zone, L


def build_underhang_baked():
    return build_underhang_full()


HANG_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.45},
                    light={"layer": "light_crystal_cave", "strength": 0.24, "breathe": 0.30},
                    particles={"sprites": ["p_mote_arcane"], "count": 5, "size": 0.4, "fall": -8,
                               "wind": 6, "sway": 6, "spin": 0})


def generate_underhang():
    zone, _L = build_underhang_full()
    register_baked(zone, HANG_BAKED)
    for k, v in HANG_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE BONDED VAULTS
VAULTS_SIZE = (92, 64)
VAULTS_PORTAL = (6, 40)
VAULTS_BAKED = "assets/tiles/caelora/baked_bonded_vaults"
VAULTS_BOSSES = {}
VAULTS_CHESTS = []
VAULTS_ROOMS = {}
#: the aisles and halls, square-cut: (x0, y0, x1, y1)
HALLS = {
    "The Tally Hall":   (4, 30, 18, 48),
    "The Upper Aisle":  (18, 18, 70, 23),
    "The Lower Aisle":  (18, 42, 70, 47),
    "The Strongroom":   (74, 24, 89, 44),
}
#: the bays: the upper aisle's open north, the lower aisle's open south, like the teeth of a comb
BAYS = [(22, 6, 29, 17), (34, 6, 41, 17), (46, 6, 53, 17), (58, 6, 65, 17),
        (24, 48, 31, 59), (38, 48, 45, 59), (52, 48, 59, 59)]
#: the ramps that join the aisles at either end, so the floor is a loop; the Strongroom's two doors
RAMPS = [(18, 23, 22, 42), (66, 23, 70, 42), (70, 30, 74, 34), (70, 40, 74, 44)]


def build_vaults():
    W, H = VAULTS_SIZE
    zone = Tilemap(VAULTS, W, H, "The Ascendancy's bonded store under the Tithe Yards: two long aisles of bays like the "
                                 "teeth of a comb, the Tally Hall, and the Strongroom at the far end.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = VAULTS_PORTAL
    L = CaveLayout(zone, (px + 2, py))
    b = L.b
    _rect(b, 1, 37, 4, 43)                                     # the loading stair, in from the Yards
    for r in list(HALLS.values()) + BAYS + RAMPS:
        _rect(b, *r)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {k: (x0, y0, x1 - x0 + 1, y1 - y0 + 1) for k, (x0, y0, x1, y1) in HALLS.items()}
    _place(zone, L, VAULTS, "Depot-Marshal Hadria Vence", (84, 34), [(25, 8), (62, 8), (55, 57)],
           rooms, VAULTS_BOSSES, VAULTS_CHESTS, VAULTS_ROOMS)
    return zone, L


def dress_vaults(zone, L):
    """Every bay stacked with what was taken, tagged and tallied: Athenaeum instruments, specimen cases, crates of
    books; the Tally Hall's desks and ledgers; the Strongroom's great vault door and what's inside it."""
    P = _snapped(zone, L)
    P("cs_notetaking_desk", 8, 34, 3)                # the Tally Hall
    P("cs_scroll_crate", 14, 44, 3)
    P("ae_chart_desk", 12, 32, 3)
    P("ae_crystal_crates", 28, 14, 3)                 # the upper bays
    P("ae_instrument_shelf", 38, 8, 4)
    P("cs_specimen_case", 50, 9, 3)
    P("ae_star_globe", 64, 14, 4)
    P("ae_supply_crates", 27, 57, 3)                 # the lower bays
    P("cs_tarp_crates", 41, 57, 3)
    P("ae_armillary", 53, 51, 4)
    P("ae_hover_cart", 44, 20, 3)                    # the aisles
    P("ae_sigil_banner", 30, 44, 4)
    P("cs_vault_door_white", 73, 32, 4)              # the Strongroom
    P("ae_vault", 86, 28, 6)
    P("ae_crystal_stand", 80, 42, 3)
    P("ae_candelabra", 78, 26, 3)
    return zone, L


def build_vaults_full():
    zone, L = build_vaults()
    dress_vaults(zone, L)
    L.finish([VAULTS_PORTAL] + list(VAULTS_BOSSES.values()) + VAULTS_CHESTS)
    return zone, L


def build_vaults_baked():
    return build_vaults_full()


VAULTS_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.45},
                      light={"layer": "light_crystal_cave", "strength": 0.26, "breathe": 0.20},
                      particles={"sprites": ["p_mote_arcane"], "count": 4, "size": 0.4, "fall": -3,
                                 "wind": 0, "sway": 6, "spin": 0})


def generate_vaults():
    zone, _L = build_vaults_full()
    register_baked(zone, VAULTS_BAKED)
    for k, v in VAULTS_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone
