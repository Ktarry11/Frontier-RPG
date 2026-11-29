"""
Hand-built underground of the Crownlands (docs/crownlands_brief.md). Kyle's standing rules: rooms with loops, no
hallway simulators, no blobs, and shapes that vary across a zone and from the zones before (the Shardcut had a mine
plan and a vein of geodes, the Coffer Ring a hanging pocket and a comb, the Lenswold a lab grid and a rift).

  THE FOLLY GROTTOES  under the Hanging Gardens (20,86), 20-21, a cave: one boss.
                      MAN-MADE, FOR PLEASURE. The grottoes an old house dug under its gardens for parties: a SERPENTINE
                      walk looping round the Nymphaeum and its island pool, a Shell Room off the north side, the long
                      Cascade stepping down east with water in every step, the Hermit's Cell tucked away, and at the
                      far end the Menagerie Grotto, where the house kept its gilded beasts. Both the serpentine and the
                      cascade reach it, so the cave loops. The menagerie's last beast is still there: Sovereign, the
                      gilded lion the house left behind when it fled.

  THE LEVY VAULTS     under the Valcrest Bastide (28,214), 23-24, the Crownlands' story cave and its finale: one boss.
                      MAN-MADE, A WHEEL. The strongrooms where the levy goes: a round Counting Hall at the hub, six
                      strongrooms off it like spokes, an outer ring passage joining the spokes' ends so you can go round
                      the rim or cut across the hub, and the Seal Room, the largest spoke, at the north. Lord-Warden
                      Ilvane Kestrane keeps the house seals there.

HARD CONTRACTS (world/portal_manager.py)
  the Folly Grottoes  (4,36)  <-> the Crownlands (20,86)
  the Levy Vaults     (48,77) <-> the Crownlands (28,214)
"""
import math

from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube
from tools.handbuilt_caelora_canopy_caves import _near_walkable, _place

SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"

PARENT = "The Crownlands"
GROTTOES = "The Folly Grottoes"
VAULTS = "The Levy Vaults"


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


def _ring(cx, cy, rx, ry, n=16, start=0.0):
    return [(cx + rx * math.cos(start + 2 * math.pi * i / n), cy + ry * math.sin(start + 2 * math.pi * i / n))
            for i in range(n + 1)]


def _octagon(b, cx, cy, r):
    k = r * 0.42
    for y in range(int(cy - r), int(cy + r) + 1):
        for x in range(int(cx - r), int(cx + r) + 1):
            dx, dy = abs(x - cx), abs(y - cy)
            if dx <= r and dy <= r and dx + dy <= r + k:
                b._open(x, y)


# ============================================================================================ THE FOLLY GROTTOES
GROT_SIZE = (92, 62)
GROT_PORTAL = (4, 36)
GROT_BAKED = "assets/tiles/caelora/baked_folly_grottoes"
GROT_BOSSES = {}
GROT_CHESTS = []
GROT_ROOMS = {}
NYMPH = (34, 36)                     # the Nymphaeum: the serpentine loops round it, the island pool in the middle
SERPENTINE = _ring(*NYMPH, 18, 14, n=18)
SHELL = (34, 8, 6)                   # the Shell Room: an octagon off the serpentine's north side
CASCADE = [(52, 40), (60, 46), (68, 50), (76, 52), (82, 46)]
HERMIT = (70, 14, 4)                 # the Hermit's Cell
MENAGERIE = (80, 32, 9, 11, 10)      # the Menagerie Grotto, the boss's den
GROT_POOLS = [(34, 36, 4, 2, 0.6), (60, 47, 2, 2, 1.2), (68, 51, 2, 2, 1.7), (76, 52, 2, 2, 2.2)]


def build_grottoes():
    W, H = GROT_SIZE
    zone = Tilemap(GROTTOES, W, H, "The grottoes an old house dug under its gardens for parties: a serpentine walk round "
                                   "a pool, a room of shells, a cascade, and the den where it kept its gilded beasts.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = GROT_PORTAL
    L = CaveLayout(zone, (px + 2, py))
    b = L.b
    _rect(b, 3, 34, 16, 38)                                   # the way in, cut square
    tube(b, SERPENTINE, 4.2, 4.2, ph=0.3)                     # the serpentine walk
    cavern(b, NYMPH[0], NYMPH[1], 8, 5, 0, ph=0.6)            # the Nymphaeum, walled off from the walk
    tube(b, [(34, 24), (34, 31)], 2.4, 2.4, ph=0.8)           # ...but for two openings, north and south
    tube(b, [(34, 41), (34, 48)], 2.4, 2.4, ph=1.1)
    _octagon(b, SHELL[0], SHELL[1], SHELL[2])                 # the Shell Room
    tube(b, [(34, 14), (34, 22)], 3.0, 3.0, ph=0.9)
    tube(b, CASCADE, 4.0, 4.6, ph=1.4)                        # the Cascade, stepping down east
    tube(b, [(50, 30), (58, 22), (66, 16)], 2.8, 2.8, ph=2.0)  # the hermit's passage
    _octagon(b, HERMIT[0], HERMIT[1], HERMIT[2])
    tube(b, [(72, 18), (78, 24)], 2.6, 2.6, ph=2.5)           # the cell's back way into the menagerie
    cavern(b, *MENAGERIE, ph=3.1)                             # the Menagerie Grotto
    tube(b, [(82, 44), (80, 40)], 3.4, 3.4, ph=3.6)
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    _apply_pools(zone, GROT_POOLS, deep_ok=False, shallow_only=True)
    rooms = {"The Serpentine": (14, 20, 40, 32), "The Nymphaeum": (27, 31, 14, 10),
             "The Shell Room": (27, 1, 14, 14), "The Cascade": (50, 38, 36, 20),
             "The Hermit's Cell": (64, 8, 12, 12), "The Menagerie Grotto": (70, 20, 20, 24)}
    _place(zone, L, GROTTOES, "Sovereign", (82, 30), [(34, 6), (70, 12), (60, 56)],
           rooms, GROT_BOSSES, GROT_CHESTS, GROT_ROOMS)
    return zone, L


def dress_grottoes(zone, L):
    """Follies: shells and statues in niches, a nymph's fountain, garden benches gone green, the menagerie's cages."""
    P = _snapped(zone, L)
    P("sk_mist_fountain", 34, 26, 3)                 # the serpentine
    P("sk_toppled_statue", 18, 30, 3)
    P("ae_bench", 22, 46, 2, solid=False)
    P("sk_small_arch", 46, 44, 4)
    P("cs_crystal_lantern", 30, 8, 3, solid=False)   # the Shell Room
    P("sk_ivy_wall", 30, 12, 3)
    P("cs_tiered_fountain", 84, 50, 3)               # the Cascade's foot
    P("ae_lamp_post", 58, 42, 3, solid=False)
    P("ab_lectern", 68, 16, 3)                       # the Hermit's Cell
    P("ab_cage", 74, 26, 3)                          # the Menagerie
    P("di_cage", 86, 38, 3)
    P("sk_gold_boulder", 76, 40, 3)
    return zone, L


def build_grottoes_full():
    zone, L = build_grottoes()
    dress_grottoes(zone, L)
    L.finish([GROT_PORTAL] + list(GROT_BOSSES.values()) + GROT_CHESTS)
    return zone, L


def build_grottoes_baked():
    return build_grottoes_full()


GROT_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.45},
                    light={"layer": "light_crystal_cave", "strength": 0.22, "breathe": 0.20},
                    particles={"sprites": ["p_wisp_light"], "count": 4, "size": 0.4, "fall": -2,
                               "wind": 0, "sway": 6, "spin": 0})


def generate_grottoes():
    zone, _L = build_grottoes_full()
    register_baked(zone, GROT_BAKED)
    for k, v in GROT_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE LEVY VAULTS
VAULT_SIZE = (96, 80)
VAULT_PORTAL = (48, 77)
VAULT_BAKED = "assets/tiles/caelora/baked_levy_vaults"
VAULT_BOSSES = {}
VAULT_CHESTS = []
VAULT_ROOMS = {}
HUB = (48, 42)                       # the Counting Hall
RIM_R = 30                           # the outer ring passage
#: the six strongrooms, by angle round the hub (degrees, 0 = east, -90 = north); the Seal Room is the north one
SPOKES = {"The Seal Room": -90, "The Coin Room": -30, "The Plate Room": 30, "The South Stair": 90,
          "The Grain Room": 150, "The Ledger Room": 210}


def build_vaults():
    W, H = VAULT_SIZE
    zone = Tilemap(VAULTS, W, H, "The strongrooms under the Valcrest Bastide where the levy goes: a counting hall at the "
                                 "hub, six strongrooms off it like the spokes of a wheel, and a ring passage round "
                                 "them all.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = VAULT_PORTAL
    L = CaveLayout(zone, (px, py - 2))
    b = L.b
    hx, hy = HUB
    _octagon(b, hx, hy, 9)                                    # the Counting Hall
    rooms = {"The Counting Hall": (hx - 9, hy - 9, 19, 19)}
    for name, ang in SPOKES.items():
        a = math.radians(ang)
        ex, ey = hx + RIM_R * math.cos(a), hy + RIM_R * 0.92 * math.sin(a)
        tube(b, [(hx + 8 * math.cos(a), hy + 8 * math.sin(a)), (ex, ey)], 3.2, 3.2, ph=ang / 40.0)
        if name == "The South Stair":
            _rect(b, int(ex) - 3, int(ey), int(ex) + 3, H - 2)          # the stair up to the Bastide
            continue
        r = 8 if name == "The Seal Room" else 5
        _octagon(b, ex, ey, r)
        rooms[name] = (int(ex - r), int(ey - r), 2 * r + 1, 2 * r + 1)
    tube(b, _ring(hx, hy, RIM_R, RIM_R * 0.92, n=24), 3.0, 3.0, ph=0.7)   # the ring passage
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms["The Ring Passage"] = (hx - RIM_R - 3, hy - RIM_R - 3, 2 * RIM_R + 6, 2 * RIM_R + 6)
    seal = (hx, int(hy - RIM_R * 0.92) - 2)
    coin = (int(hx + RIM_R * math.cos(math.radians(-30))), int(hy + RIM_R * 0.92 * math.sin(math.radians(-30))))
    grain = (int(hx + RIM_R * math.cos(math.radians(150))), int(hy + RIM_R * 0.92 * math.sin(math.radians(150))))
    plate = (int(hx + RIM_R * math.cos(math.radians(30))), int(hy + RIM_R * 0.92 * math.sin(math.radians(30))))
    _place(zone, L, VAULTS, "Lord-Warden Ilvane Kestrane", seal, [coin, grain, plate],
           rooms, VAULT_BOSSES, VAULT_CHESTS, VAULT_ROOMS)
    return zone, L


def dress_vaults(zone, L):
    """Levied goods in every strongroom: coin chests, plate, grain sacks, ledgers; the counting tables at the hub; the
    house seals on their stands in the Seal Room."""
    P = _snapped(zone, L)
    hx, hy = HUB
    P("ae_crystal_crates", hx - 5, hy - 4, 3)        # the Counting Hall
    P("ab_lectern", hx + 5, hy + 4, 3)
    P("ae_sigil_banner", hx, hy - 7, 4)
    P("tl_vault_crate", hx + 26, hy - 18, 3)         # the Coin Room
    P("ae_supply_crates", hx + 24, hy + 18, 3)       # the Plate Room
    P("ae_supply_crates", hx - 26, hy - 14, 3)       # the Grain Room
    P("ab_lectern", hx - 24, hy + 18, 3)             # the Ledger Room
    P("ae_golden_throne", hx, hy - 34, 4)            # the Seal Room
    P("ae_guard_statue", hx - 6, hy - 30, 4)
    P("ae_guard_statue", hx + 6, hy - 30, 4)
    return zone, L


def build_vaults_full():
    zone, L = build_vaults()
    dress_vaults(zone, L)
    L.finish([VAULT_PORTAL] + list(VAULT_BOSSES.values()) + VAULT_CHESTS)
    return zone, L


def build_vaults_baked():
    return build_vaults_full()


VAULT_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                     light={"layer": "light_crystal_cave", "strength": 0.24, "breathe": 0.15},
                     particles={"sprites": ["p_mote_arcane"], "count": 3, "size": 0.4, "fall": 2,
                                "wind": 0, "sway": 4, "spin": 0})


def generate_vaults():
    zone, _L = build_vaults_full()
    register_baked(zone, VAULT_BAKED)
    for k, v in VAULT_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone
