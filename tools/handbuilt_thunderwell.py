"""
Hand-built THE THUNDERWELL, levels 30-34: the Stormbelt's dungeon, under the Eye (project doc
claude/caelora_24_48_brief.md). One map, five bosses.

Kyle, 15 Dec 2026: the Stormbelt is an "Endless thunderstorm" with crystal mines run by Ascendancy press-gangs. The
Thunderwell is why. The Kharad built it, ages ago, as a storm-engine: it drew the lightning down into a well of crystal
and kept the storms off their islands. The Ascendancy found it, restarted it and turned it round. Now it pulls the
storm down on purpose, every bolt charging crystal for the Admiralty's warships, and it never stops pulling.

A CIRCUIT, the only plan of its kind on the route: the engine was built like one, and the Ascendancy has wired it like
one. Straight traces at right angles between pads, every room a part:
    The Intake ............ south-west: the way in from the Eye, the press-gangs' muster floor
        1 Press-Captain Orrel Dask      the press-gangs' captain, east of the intake on the press floor
    The Press Floor ....... south: where the prisoners are sorted for the mines
    The Capacitor Banks ... south-east: rows of coils holding the charge, the storm bottled in them
        2 The Bottled Tempest           a storm elemental they caught and stoppered in crystal; it got out
    The Charging Rail ..... the middle: one long hall where crystal rides the rail under the lightning
    The Artificers' Gallery north-west: the Ascendancy's engineers and their workshop
        3 Chief Artificer Maren Coyle   who rebuilt the engine and turned it round
    The Relay ............. north: the junction every trace runs through
        4 Stormwright Ilsabeth Quist    the Ascendancy's storm-caller, who keeps the engine pulling
    The Well .............. north-east: the well itself, an octagon round the shaft
        5 The Thunderwell's Heart       the storm the engine has pulled down, caught at the bottom and furious
    then the fast exit, one way, out of the well's east side and back up into the Eye

The traces loop (the intake, the press floor, the banks and the rail make one circuit; the rail, the gallery and the
relay another), so a party can take the middle bosses in either order.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (0,112) <-> the Stormbelt (100,82), the Eye
  FAST_EXIT (149,40) -> the Stormbelt, past the Heart
"""
import os
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

NAME = "The Thunderwell"
BAKED = "assets/tiles/sky/baked_thunderwell"
REGION = "The Stormbelt"
DOOR = (0, 112)
FAST_EXIT = (149, 40)
_DIRS = ("assets/tiles/caelora/props/", "assets/tiles/sky/props/", "assets/buildings/")
_PROP_INDEX = {}

SPEC = dict(
    size=(150, 130), start=(6, 112),
    rooms={
        "The Intake":              ("rect", 4, 100, 30, 124, 2),
        "The Press Floor":         ("rect", 50, 100, 76, 122, 2),
        "The Capacitor Banks":     ("rect", 96, 94, 140, 124, 0),
        "The Charging Rail":       ("rect", 14, 60, 128, 70, 0),
        "The Artificers' Gallery": ("rect", 6, 18, 40, 48, 3),
        "The Relay":               ("rect", 58, 30, 78, 48, 0),
        "The Well":                ("rect", 102, 24, 134, 56, 8),
    },
    #: the traces: straight, at right angles, three wide
    passages=[([(0, 112), (7, 112)], 3),
              ([(28, 112), (53, 112)], 3),                    # the intake to the press floor
              ([(73, 110), (99, 110)], 3),                    # the press floor to the banks
              ([(18, 103), (18, 67)], 3),                     # the intake up onto the rail
              ([(120, 97), (120, 67)], 3),                    # the banks up onto the rail
              ([(26, 63), (26, 45)], 3),                      # the rail up to the gallery
              ([(68, 63), (68, 45)], 3),                      # the rail up to the relay
              ([(37, 34), (61, 34)], 3),                      # the gallery across to the relay
              ([(75, 40), (105, 40)], 3),                     # the relay across to the well
              ([(131, 40), (149, 40)], 2)],                   # past the Heart: the fast exit
    cells=[(36, 74, 44, 82), (84, 74, 92, 82), (82, 16, 92, 24)],
    cell_links=[([(40, 68), (40, 76)], 1), ([(88, 68), (88, 76)], 1), ([(70, 32), (70, 20), (85, 20)], 1)],
    #: the capacitor banks' coils, in rows; the rail's pylons; the relay's four posts
    pillars=[(x, y) for x in range(102, 138, 8) for y in (100, 108, 116)]
            + [(x, 64) for x in range(30, 124, 12)]
            + [(62, 34), (74, 34), (62, 44), (74, 44)],
    bosses=[(64, 110, "Press-Captain Orrel Dask"), (118, 112, "The Bottled Tempest"),
            (22, 30, "Chief Artificer Maren Coyle"), (68, 39, "Stormwright Ilsabeth Quist"),
            (118, 40, "The Thunderwell's Heart")],
    final="The Thunderwell's Heart",
    heroic_bosses=[(71, 65, "Railmaster Odo Pryce")],              # heroic only (tools/build_route_heroic_bosses.py)
    doors=[DOOR, FAST_EXIT],
    dressing=[("ae_crystal_crates", 10, 104, 3, True), ("ab_cage", 24, 120, 4, True), ("ab_cage", 10, 120, 4, True),
              ("ae_storm_artillery", 26, 104, 6, True),
              ("ab_cage", 54, 104, 4, True), ("ab_cage", 72, 104, 4, True), ("ab_ore_cart", 60, 120, 3, True),
              ("ae_storm_collector", 98, 96, 6, True), ("ae_crystal_boiler", 136, 96, 6, True),
              ("cs_crystal_haul_cart", 20, 66, 3, False), ("cs_crystal_haul_cart", 100, 66, 3, False),
              ("ab_crystal_lathe", 12, 22, 4, True), ("ae_crystal_engine", 34, 22, 5, True),
              ("ab_test_core", 10, 44, 4, True),
              ("ae_engine_pylon", 60, 32, 5, True), ("ae_engine_pylon", 76, 32, 5, True),
              ("kh_lightning_core", 118, 30, 8, True), ("sk_rune_circle_storm", 118, 46, 3, False),
              ("ab_storm_pillar", 106, 28, 5, True), ("ab_storm_pillar", 130, 28, 5, True),
              ("ab_storm_pillar", 106, 52, 5, True), ("ab_storm_pillar", 130, 52, 5, True)],
)

BOSSES = {}
#: props that found no floor (the content check fails on any)
SKIPPED = []


def _path(name):
    for d in _DIRS:
        if os.path.exists(f"{d}{name}.png"):
            return f"{d}{name}.png"
    if not _PROP_INDEX:
        import glob
        for p in glob.glob("assets/tiles/*/props/*.png"):
            _PROP_INDEX.setdefault(os.path.basename(p)[:-4], p)
    if name in _PROP_INDEX:
        return _PROP_INDEX[name]
    raise FileNotFoundError(name)


def _shape(b, spec):
    _k, x0, y0, x1, y1 = spec[:5]
    b.rect(x0, y0, x1, y1, chamfer=(spec[5] if len(spec) > 5 else 0))


def _reach(zone, start):
    seen, q = {start}, deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n not in seen and 0 <= n[0] < zone.width and 0 <= n[1] < zone.height and zone.is_walkable(*n):
                seen.add(n)
                q.append(n)
    return seen


def _seal(zone, start):
    seen = _reach(zone, start)
    for y in range(zone.height):
        for x in range(zone.width):
            if (x, y) not in seen and zone.is_walkable(x, y):
                zone.collision_layer[y][x] = "rock"


def _dress(b, spec):
    z = b.zone
    for (name, x, y, h, solid) in spec["dressing"]:
        spot = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-3, 4) for dx in range(-3, 4)
                    if z.is_walkable(x + dx, y + dy)), default=None)
        if spot is None:
            SKIPPED.append((name, x, y))
            continue
        b.prop(_path(name), spot[1], spot[2], h, solid=solid, fraction=0.3)


def build():
    spec = SPEC
    W, H = spec["size"]
    zone = Tilemap(NAME, W, H, "The Kharad's storm-engine under the Eye, rewired by the Ascendancy: straight traces at "
                               "right angles between its rooms, banks of coils holding the charge, a long rail where "
                               "crystal rides under the lightning, and the well at the end where the storm comes down.")
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in spec["rooms"].values():
        _shape(b, r)
    for (x0, y0, x1, y1) in spec["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for pts, wdt in spec["passages"] + spec["cell_links"]:
        b.corridor(pts, width=wdt)
    for (x, y) in spec["pillars"]:
        for yy in range(y, y + 2):
            for xx in range(x, x + 2):
                zone.collision_layer[yy][xx] = "rock"
    for (dx, dy) in spec["doors"]:
        for yy in (dy - 1, dy, dy + 1):
            if 0 <= yy < H:
                zone.collision_layer[yy][dx] = None
    _seal(zone, spec["start"])
    SKIPPED.clear()
    _dress(b, spec)
    _seal(zone, spec["start"])
    fixed = []
    for (x, y, n) in spec["bosses"]:
        if not zone.is_walkable(x, y):
            raise AssertionError((NAME, "boss standing in rock", n, x, y))
        fixed.append((x, y, n))
    # heroic-only bosses (Kyle, 17 Dec 2026: "an extra boss or two in Dungeons" on heroic): they join the boss list
    # only on a heroic run (world/zone_manager.heroic_boss_positions)
    heroic = []
    for (x, y, n) in spec.get("heroic_bosses", ()):
        if not zone.is_walkable(x, y):
            raise AssertionError((NAME, "heroic boss standing in rock", n, x, y))
        heroic.append((x, y, n))
    zone.heroic_boss_positions = heroic
    BOSSES.clear()
    BOSSES.update({n: (x, y) for (x, y, n) in fixed + heroic})
    final = next(f for f in fixed if f[2] == spec["final"])
    zone.boss_position = final[:2]
    zone.boss_positions = list(fixed)
    zone.chest_spots = [((x0 + x1) // 2, (y0 + y1) // 2) for (x0, y0, x1, y1) in spec["cells"]]
    seen = _reach(zone, spec["start"])
    missing = [t for t in fixed + heroic + [(x, y, "chest") for (x, y) in zone.chest_spots]
               + [(d[0], d[1], "door") for d in spec["doors"]] if (t[0], t[1]) not in seen]
    if missing:
        raise AssertionError((NAME, "unreachable", missing))
    zone.add_subzone(NAME, 0, 0, W, H)
    for rname, r in spec["rooms"].items():
        zone.add_subzone(rname, r[1], r[2], r[3] - r[1] + 1, r[4] - r[2] + 1)
    return zone, b


def build_baked():
    return build()[0], None


def trash():
    """Packs of four and five (Kyle: dungeon trash comes in packs of 4-5), climbing 30 to 34."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    G, A, C, S, E_ = "Press-Ganger", "Ascendancy Artificer", "Storm Construct", "Loose Spark", "Charged Elemental"
    # the Intake
    pack(30, (12, 108, G), (16, 106, G), (14, 112, A), (10, 112, G))
    pack(30, (22, 116, G), (26, 112, G), (24, 120, S), (20, 120, S))
    # the Press Floor
    pack(31, (56, 106, G), (60, 104, G), (58, 112, A), (54, 112, S))
    pack(31, (70, 116, G), (72, 112, C), (68, 120, S), (74, 120, S))
    # the Capacitor Banks
    pack(32, (106, 104, E_), (110, 104, S), (104, 112, S), (108, 112, C))
    pack(32, (130, 104, E_), (126, 104, C), (132, 112, S), (128, 112, S), (134, 108, S))
    pack(32, (112, 120, C), (116, 120, E_), (108, 120, S), (120, 120, S))
    # the Charging Rail
    pack(32, (36, 66, C), (40, 66, A), (38, 62, G), (42, 62, G))
    pack(33, (60, 66, E_), (64, 66, C), (62, 62, S), (66, 62, S), (58, 62, S))
    pack(33, (88, 66, C), (92, 66, A), (90, 62, G), (94, 62, G))
    pack(33, (110, 66, E_), (114, 66, C), (112, 62, S), (116, 62, S))
    # the Artificers' Gallery
    pack(33, (14, 40, A), (18, 40, A), (16, 44, C), (12, 44, S))
    pack(33, (30, 40, A), (34, 38, C), (32, 44, G), (28, 44, G))
    # the Relay
    pack(34, (66, 46, A), (70, 46, C), (64, 32, E_), (72, 32, S))
    # the Well
    pack(34, (108, 40, E_), (110, 46, C), (108, 34, S), (112, 34, S), (112, 50, S))
    pack(34, (128, 40, E_), (126, 46, C), (128, 34, S), (124, 34, S))
    return T


def trash_names():
    return {m for p in trash() for (_x, _y, m, _l) in p}


def _snap(zone, spots, rad=8):
    out = []
    for (x, y, m, lvl) in spots:
        if zone.is_walkable(x, y):
            out.append((x, y, m, lvl))
            continue
        best = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-rad, rad + 1) for dx in range(-rad, rad + 1)
                    if 0 <= x + dx < zone.width and 0 <= y + dy < zone.height and zone.is_walkable(x + dx, y + dy)),
                   default=None)
        if best is None:
            raise AssertionError(("trash with no floor within reach", zone.name, m, x, y))
        out.append((best[1], best[2], m, lvl))
    return out


EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.42},
               light={"layer": "light_crystal_cave", "strength": 0.30, "breathe": 0.40},
               particles={"sprites": ["p_spark_lightning"], "count": 5, "size": 0.35, "fall": 0, "wind": 3,
                          "sway": 8, "spin": 30})


def generate():
    zone, _b = build()
    from world.dungeon_packs import attach_packs
    avoid = list(SPEC["doors"]) + [tuple(b[:2]) for b in zone.boss_positions + zone.heroic_boss_positions]
    attach_packs(zone, [_snap(zone, p) for p in trash()], avoid=avoid)
    from tools.handbuilt_vot_caves import register_baked
    register_baked(zone, BAKED)
    for (x, y) in zone.chest_spots:
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    for k, v in EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


if __name__ == "__main__":
    z, _b = build()
    walk = sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width))
    print(NAME, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions), "| skipped", SKIPPED)
