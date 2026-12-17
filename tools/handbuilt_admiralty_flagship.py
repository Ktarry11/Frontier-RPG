"""
Hand-built THE ADMIRALTY YARDS: THE FLAGSHIP, levels 45-47: the Drydock Reach's dungeon, second wing (project doc
claude/caelora_24_48_brief.md). One map, five bosses.

Kyle, 15 Dec 2026: the Admiralty Yards in "Two wings": the yards, and the flagship itself, half built in its cradle.
This is the flagship: the Rootcutter, the biggest hull the Reach has ever laid, meant to lead the fleet that takes the
World Tree. Her keel's down, her frames are up, her batteries are mounted, and her engine's already lit, burning the
anchor crystals torn out of the Tilting Fields. She isn't finished, and she's already crewed.

AN ALMOND, the hull seen from above: the bow to the east and the stern to the west, joined by the two long batteries
down her sides (port to the north, starboard to the south), which meet at both ends and loop round the open waist.
The engine sits forward of the waist, between it and the forecastle; the stern castle, the admiral's quarters, is
reached only from the batteries' after ends.
    The Cradle ............ the south, outside the hull: the gantries and the gangway up into her
        1 Gantry-Captain Sefton Morrow  keeps the cradle, and nobody climbs into her without his say
    The Starboard Battery . the south side: the gun deck, the gangway comes up into its middle
    The Port Battery ...... the north side: the other gun deck, her heaviest guns
        2 Battery-Master Ysolde Vantry  who'll fire the first shot at the tree, and is proud of it
    The Waist ............. the middle, open to the sky: her masts, the crews' muster
    The Forecastle ........ the bow
        3 Ensign Commander Vellan Shrike the Academy's best, the flagship's first officer, and her conscience, once
    The Engine ............ forward of the waist: the anchor crystals in their cage, burning
        4 The Anchor Heart              every anchor they tore out of the Fields, fused and lit, and awake
    The Stern Castle ...... the west: the admiral's quarters and the chart room
        5 Rear Admiral Corvina Sallow   who signed the Fields' clearance orders and means to sail by midsummer
    then the fast exit, one way, out of the stern windows and down onto the Great Slip

The batteries loop: up the gangway into the starboard battery, and both ways round the hull, so a party can take the
port battery, the forecastle and the engine in either order. The stern castle opens only off the batteries' after ends.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (85,109) <-> the Drydock Reach (150,189), the flagship's foot
  FAST_EXIT (0,55) -> the Drydock Reach, past the Rear Admiral
"""
import os
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

NAME = "The Admiralty Yards: The Flagship"
BAKED = "assets/tiles/sky/baked_admiralty_flagship"
REGION = "The Drydock Reach"
DOOR = (85, 109)
FAST_EXIT = (0, 55)
_DIRS = ("assets/tiles/sky/props/", "assets/tiles/caelora/props/", "assets/buildings/")
_PROP_INDEX = {}

#: the batteries, each a gun deck down one side of the hull from the forecastle to the stern castle
PORT = [(148, 46), (132, 34), (108, 26), (84, 24), (60, 26), (38, 34), (26, 44)]
STARBOARD = [(148, 64), (132, 76), (108, 84), (84, 86), (60, 84), (38, 76), (26, 66)]

SPEC = dict(
    size=(170, 112), start=(85, 104),
    rooms={
        "The Cradle":            ("rect", 64, 94, 106, 108, 2),
        "The Waist":             ("rect", 66, 44, 100, 66, 3),
        "The Engine":            ("lobes", [(117, 55, 11, 9)]),
        "The Forecastle":        ("lobes", [(146, 55, 13, 11), (160, 55, 5, 5)]),
        "The Stern Castle":      ("rect", 6, 38, 34, 72, 4),
        "The Port Battery":      ("lobes", [(x, y, 7, 5) for (x, y) in PORT[1:-1]]),
        "The Starboard Battery": ("lobes", [(x, y, 7, 5) for (x, y) in STARBOARD[1:-1]]),
    },
    passages=[([(85, 109), (85, 100)], 5),
              ([(85, 95), (85, 86)], 5),                       # the gangway up into the starboard battery
              (PORT, 7), (STARBOARD, 7),                       # the two gun decks, bow to stern
              ([(85, 30), (85, 45)], 5),                       # the waist out to both batteries
              ([(85, 65), (85, 80)], 5),
              ([(100, 55), (107, 55)], 5),                     # the waist forward into the engine
              ([(127, 55), (134, 55)], 5),                     # the engine forward to the forecastle
              ([(8, 55), (0, 55)], 4)],                        # out of the stern windows: the fast exit
    cells=[(150, 32, 160, 40), (150, 70, 160, 78), (40, 90, 50, 100)],
    cell_links=[([(140, 42), (151, 36)], 2), ([(140, 68), (151, 74)], 2), ([(50, 84), (46, 91)], 2)],
    #: the masts in the waist
    pillars=[(76, 50), (92, 58)],
    bosses=[(85, 99, "Gantry-Captain Sefton Morrow"), (84, 25, "Battery-Master Ysolde Vantry"),
            (148, 55, "Ensign Commander Vellan Shrike"), (117, 55, "The Anchor Heart"),
            (16, 55, "Rear Admiral Corvina Sallow")],
    final="Rear Admiral Corvina Sallow",
    heroic_bosses=[(83, 55, "Master-at-Arms Brannoc Teale")],              # heroic only (tools/build_route_heroic_bosses.py)
    doors=[DOOR, FAST_EXIT],
    #: (prop, x, y, height, solid)
    dressing=[("ab_gantry_pillar", 70, 100, 7, True), ("ab_gantry_pillar", 100, 100, 7, True),
              ("ab_crane", 98, 106, 7, True), ("ae_crystal_crates", 72, 106, 3, True),
              # the batteries' guns, run out along the hull
              ("ae_storm_artillery", 108, 30, 5, True), ("ae_storm_artillery", 60, 30, 5, True),
              ("ae_storm_artillery", 132, 38, 5, True),
              ("ae_storm_artillery", 108, 80, 5, True), ("ae_storm_artillery", 60, 80, 5, True),
              ("ab_lance_rack", 44, 32, 3, True), ("ab_chain_coil", 120, 82, 2, False),
              # the waist: the masts' rigging, the muster
              ("ae_mast", 76, 49, 9, True), ("ae_mast", 92, 57, 9, True), ("ab_standard", 70, 62, 5, True),
              # the engine: the crystals in their cage
              ("ae_anchor_column", 112, 50, 7, True), ("ae_anchor_column", 122, 50, 7, True),
              ("ae_crystal_boiler", 117, 62, 5, True),
              # the forecastle
              ("ab_standard", 152, 48, 6, True), ("ab_knight_statue", 156, 60, 6, True),
              # the stern castle: the admiral's table, her chair, her charts
              ("ab_war_table", 22, 46, 4, True), ("ab_command_seat", 12, 62, 5, True), ("ab_lectern", 28, 64, 3, True),
              ("ab_sky_window", 10, 44, 5, True)],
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
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        b.rect(x0, y0, x1, y1, chamfer=(spec[5] if len(spec) > 5 else 0))
    else:
        b.lobes(spec[1])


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
    zone = Tilemap(NAME, W, H, "Inside the Rootcutter, the flagship, half built in her cradle: two gun batteries down "
                               "her sides from the forecastle to the stern castle, looping round the open waist, and "
                               "her engine already burning the Tilting Fields' anchors.")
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
        if r[0] == "rect":
            zone.add_subzone(rname, r[1], r[2], r[3] - r[1] + 1, r[4] - r[2] + 1)
        else:
            xs = [cx - rx for (cx, cy, rx, ry) in r[1]] + [cx + rx for (cx, cy, rx, ry) in r[1]]
            ys = [cy - ry for (cx, cy, rx, ry) in r[1]] + [cy + ry for (cx, cy, rx, ry) in r[1]]
            zone.add_subzone(rname, min(xs), min(ys), max(xs) - min(xs) + 1, max(ys) - min(ys) + 1)
    return zone, b


def build_baked():
    return build()[0], None


def trash():
    """Packs of four and five (Kyle: dungeon trash comes in packs of 4-5), climbing 45 to 47."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    M, G, L, C, K = "Rootcutter Marine", "Rootcutter Gunner", "Academy Lieutenant", "Deck Construct", "Anchor Shard"
    # the Cradle
    pack(45, (74, 98, M), (78, 96, M), (76, 102, G), (72, 102, C))
    pack(45, (94, 98, M), (98, 96, G), (96, 102, M), (100, 102, C))
    # the Starboard Battery
    pack(45, (66, 84, G), (70, 82, G), (68, 86, M), (62, 86, M))
    pack(46, (104, 84, G), (110, 82, G), (106, 86, L), (100, 86, M), (112, 86, C))
    pack(46, (40, 76, G), (44, 74, M), (36, 76, M), (42, 80, C))
    # the Port Battery
    pack(46, (60, 28, G), (64, 26, G), (56, 28, M), (62, 30, L))
    pack(46, (110, 28, G), (114, 30, G), (106, 30, M), (112, 26, C), (118, 32, M))
    # the Waist
    pack(46, (72, 56, L), (78, 60, M), (90, 50, M), (96, 56, C), (82, 62, G))
    # the Engine
    pack(47, (110, 58, K), (114, 60, K), (120, 60, K), (124, 56, C))
    # the Forecastle
    pack(47, (140, 50, L), (140, 60, L), (136, 54, M), (152, 62, M))
    # the stern, before the castle
    pack(47, (32, 40, L), (36, 44, M), (32, 70, L), (36, 66, M))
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


EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.30},
               light={"layer": "light_crystal_cave", "strength": 0.20, "breathe": 0.3},
               particles={"sprites": ["p_smoke_grey"], "count": 3, "size": 0.35, "fall": 0, "wind": 6, "sway": 6,
                          "spin": 8})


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
