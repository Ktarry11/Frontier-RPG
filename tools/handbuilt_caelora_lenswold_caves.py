"""
Hand-built underground of the Lenswold (docs/lenswold_brief.md): Kyle, 28 Nov 2026, "We can still have 2 caves and a
dungeon". Kyle's standing rules: rooms with loops, no hallway simulators, no blobs, no shape the game already has.

  THE SPECIMEN VAULTS  off the Specimen Steps (22,118), 16-18, a cave: one boss.
                       MAN-MADE AND BLOCKY (Kyle, 28 Nov 2026: "vaults can be 'man made' and more blocky"; and "all
                       circles? Bruh" of the first draft, a wheel). Square-cut labs and cells in white stone, offset
                       from each other, every room with two doorways so the level is loops, and one ragged breach where
                       something broke through a wall. Every case was opened from the inside. The biggest room, the
                       one the scholars labelled with a number instead of a name: Specimen Nine.

  THE UNDERCROFT       under the Athenaeum's terrace (58,188), 19-20, the Lenswold's story cave: one boss.
                       THE RIFT. A natural crack runs down and away under the Athenaeum, jagged. The scholars followed
                       it down to measure something below Caelora, and bolted square-cut measuring stations onto it as
                       they went, alternating sides, with service stairs between the stations on each side so each side
                       loops back to the rift. At the rift's end is the engine they built to measure it and shut down
                       when they shut the doors. The World Tree's touch has started it again: the Meridian Engine.

HARD CONTRACTS (world/portal_manager.py)
  the Specimen Vaults  (40,73) <-> the Lenswold (22,118)
  the Undercroft       (44,85) <-> the Lenswold (58,188)
"""
from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube
from tools.handbuilt_caelora_canopy_caves import _near_walkable, _place

SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"

PARENT = "The Lenswold"
VAULTS = "The Specimen Vaults"
UNDERCROFT = "The Undercroft"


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


# ============================================================================================ THE SPECIMEN VAULTS
VAULTS_SIZE = (80, 76)
VAULTS_PORTAL = (40, 73)
VAULTS_BAKED = "assets/tiles/caelora/baked_specimen_vaults"
VAULTS_BOSSES = {}
VAULTS_CHESTS = []
VAULTS_ROOMS = {}
#: built rooms, square-cut (Kyle, 28 Nov 2026: "vaults can be 'man made' and more blocky"): (x0, y0, x1, y1)
LABS = {
    "The Receiving Room": (32, 58, 48, 68),
    "The Sorting Hall": (30, 42, 50, 53),
    "The West Lab": (7, 39, 24, 51),
    "The East Lab": (56, 37, 73, 48),
    "The Cell Block": (5, 16, 22, 31),
    "The Stacks": (28, 21, 43, 33),
    "Specimen Nine's Vault": (50, 6, 75, 28),
}
#: the doorways between them, square-cut too: (x0, y0, x1, y1); every room has two ways in, so the level is loops
DOORS = [
    (38, 53, 42, 58),      # receiving to sorting
    (24, 45, 30, 48),      # sorting to the west lab
    (50, 43, 56, 46),      # sorting to the east lab
    (13, 31, 16, 39),      # the west lab to the cell block
    (35, 33, 38, 42),      # sorting to the stacks
    (22, 25, 28, 28),      # the stacks to the cell block
    (63, 28, 66, 37),      # the east lab to Nine's vault
    (43, 15, 50, 18),      # the stacks round to Nine's vault, by the service passage
    (43, 15, 46, 21),
]
#: and one that isn't a doorway: where something broke through the wall from the receiving room into the west lab
BREACH = [(32, 64), (24, 60), (18, 55), (16, 51)]


def _rect(b, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            b._open(x, y)


def build_vaults():
    W, H = VAULTS_SIZE
    zone = Tilemap(VAULTS, W, H, "The Athenaeum's old specimen labs under the Specimen Steps: square-cut halls and "
                                 "cells in white stone, every case opened from the inside.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = VAULTS_PORTAL
    L = CaveLayout(zone, (px, py - 2))
    b = L.b
    _rect(b, 38, 68, 42, 75)                                   # the receiving stair, in from the Specimen Steps
    for r in LABS.values():
        _rect(b, *r)
    for d in DOORS:
        _rect(b, *d)
    tube(b, BREACH, 3.2, 2.6, ph=0.9)                          # the breach: ragged, not built
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    _place(zone, L, VAULTS, "Specimen Nine", (64, 14), [(10, 20), (70, 42), (30, 24)],
           dict(LABS), VAULTS_BOSSES, VAULTS_CHESTS, VAULTS_ROOMS)
    VAULTS_ROOMS.clear()
    VAULTS_ROOMS.update({k: (x0, y0, x1 - x0 + 1, y1 - y0 + 1) for k, (x0, y0, x1, y1) in LABS.items()})
    return zone, L


def dress_vaults(zone, L):
    """Cases broken open from the inside, cages bent outward, lab benches and tanks, the stacks' ledgers, and Nine's
    door chained shut by somebody who didn't trust the lock."""
    P = _snapped(zone, L)
    P("cs_specimen_case", 33, 44, 3)                 # the sorting hall: the cases, all opened from the inside
    P("cs_specimen_case", 47, 44, 3)
    P("cs_specimen_case", 33, 51, 3)
    P("cs_lab_bench", 47, 51, 3)
    P("ae_crystal_stand", 40, 47, 3)
    P("ab_quench_tank", 9, 41, 4)                    # the west lab
    P("cs_lab_bench", 20, 49, 3)
    P("ab_cage", 59, 39, 3)                          # the east lab
    P("tl_relic_cage", 70, 46, 3)
    P("cs_crystal_birdcage", 7, 18, 3)               # the cell block
    P("di_cage", 20, 18, 3)
    P("ab_cage", 7, 29, 3)
    P("cs_scroll_crate", 41, 23, 3)                  # the stacks
    P("cs_floating_books", 36, 26, 2, solid=False)
    P("ae_candelabra", 42, 31, 3)
    P("cs_chained_gate", 64, 30, 4)                  # Nine's door, chained from outside, broken from in
    P("ab_broken_construct", 54, 10, 3)              # what was sent in to feed it
    P("ff_dead_construct", 72, 24, 3)
    P("cs_floating_books", 34, 66, 2, solid=False)   # the receiving room's ledgers
    P("ae_candelabra", 46, 60, 3)
    return zone, L


def build_vaults_full():
    zone, L = build_vaults()
    dress_vaults(zone, L)
    L.finish([VAULTS_PORTAL] + list(VAULTS_BOSSES.values()) + VAULTS_CHESTS)
    return zone, L


def build_vaults_baked():
    return build_vaults_full()


VAULTS_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                      light={"layer": "light_crystal_cave", "strength": 0.28, "breathe": 0.25},
                      particles={"sprites": ["p_mote_arcane"], "count": 5, "size": 0.4, "fall": -5,
                                 "wind": 0, "sway": 8, "spin": 0})


def generate_vaults():
    zone, _L = build_vaults_full()
    register_baked(zone, VAULTS_BAKED)
    for k, v in VAULTS_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE UNDERCROFT
UNDER_SIZE = (88, 88)
UNDER_PORTAL = (44, 85)
UNDER_BAKED = "assets/tiles/caelora/baked_undercroft"
UNDER_BOSSES = {}
UNDER_CHESTS = []
UNDER_ROOMS = {}
#: THE RIFT: a natural crack running down and away under the Athenaeum, jagged, which the scholars followed down,
#: bolting square-cut measuring rooms onto either side of it as they went
RIFT = [(44, 82), (40, 74), (36, 70), (44, 64), (46, 60), (40, 52), (38, 46), (46, 40), (50, 36), (48, 28),
        (52, 22), (58, 16)]
#: the measuring rooms off the rift, alternating sides, (x0, y0, x1, y1), with the doorway that joins each to it
CHAMBERS = [
    ("The First Station", (20, 64, 31, 74), (31, 68, 37, 71)),
    ("The Second Station", (53, 53, 66, 63), (46, 57, 53, 60)),
    ("The Third Station", (18, 40, 30, 50), (30, 44, 39, 47)),
    ("The Fourth Station", (57, 30, 72, 41), (49, 34, 57, 37)),
]
#: the scholars' service stairs between stations on the same side, so each side is a loop with the rift
SERVICE = [[(25, 64), (23, 57), (24, 50)], [(60, 53), (64, 47), (64, 41)]]
ENGINE = (60, 11)


def build_undercroft():
    W, H = UNDER_SIZE
    zone = Tilemap(UNDERCROFT, W, H, "A rift under the Athenaeum that its scholars followed down to measure something "
                                     "below Caelora, square-cut stations bolted onto it, and an engine at the bottom "
                                     "that has started again.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = UNDER_PORTAL
    L = CaveLayout(zone, (px, py - 2))
    b = L.b
    tube(b, [UNDER_PORTAL] + RIFT, 4.4, 3.4, ph=0.3)                     # the rift itself, natural and jagged
    for _name, room, door in CHAMBERS:
        _rect(b, *room)
        _rect(b, *door)
    for i, pts in enumerate(SERVICE):
        tube(b, pts, 2.8, 2.8, ph=1.2 + i)
    cavern(b, ENGINE[0], ENGINE[1], 13, 7, 15, 0.8)                     # the rift's end, where the engine sits
    _rect(b, 52, 6, 68, 16)                                             # its built floor
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    rooms = {n: (r[0], r[1], r[2] - r[0] + 1, r[3] - r[1] + 1) for n, r, _d in CHAMBERS}
    rooms["The Rift"] = (30, 18, 30, 68)
    rooms["The Engine"] = (44, 2, 32, 18)
    _place(zone, L, UNDERCROFT, "The Meridian Engine", (60, 10), [(22, 66), (70, 32), (19, 48)],
           rooms, UNDER_BOSSES, UNDER_CHESTS, UNDER_ROOMS)
    return zone, L


def dress_undercroft(zone, L):
    """Instruments in every station pointed down the rift, the scholars' desks left where they stopped, a Gnawer
    burrow broken through the rift wall, the engine's orrery at the bottom."""
    P = _snapped(zone, L)
    P("cs_orrery", 60, 14, 5)                        # the engine: the measuring orrery, turning again
    P("ae_astrolabe", 29, 66, 4)                     # the stations
    P("cs_scholar_desk", 29, 72, 3)
    P("cs_lens_telescope", 64, 56, 4)
    P("cs_glowing_book", 55, 61, 2, solid=False)
    P("cs_crystal_sundial", 20, 42, 3)
    P("cs_scholar_desk", 28, 48, 3)
    P("ae_lens_bench", 70, 39, 3)
    P("cs_floating_books", 60, 32, 2, solid=False)
    P("cs_broken_lens", 46, 46, 3)                   # dropped in the rift
    P("sk_dormant_golem", 38, 58, 4)                 # a measuring construct, still standing its post
    P("cs_gnawer_burrow", 50, 26, 3, solid=False)    # something came up through the rift wall
    P("cs_gnawed_root", 66, 18, 4)
    P("ae_candelabra", 44, 78, 3)
    return zone, L


def build_undercroft_full():
    zone, L = build_undercroft()
    dress_undercroft(zone, L)
    L.finish([UNDER_PORTAL] + list(UNDER_BOSSES.values()) + UNDER_CHESTS)
    return zone, L


def build_undercroft_baked():
    return build_undercroft_full()


UNDER_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.55},
                     light={"layer": "light_crystal_cave", "strength": 0.30, "breathe": 0.40},
                     particles={"sprites": ["p_mote_arcane"], "count": 6, "size": 0.4, "fall": 6,
                                "wind": 0, "sway": 4, "spin": 0})


def generate_undercroft():
    zone, _L = build_undercroft_full()
    register_baked(zone, UNDER_BAKED)
    for k, v in UNDER_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone
