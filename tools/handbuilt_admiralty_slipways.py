"""
Hand-built THE ADMIRALTY YARDS: THE SLIPWAYS, levels 43-45: the Drydock Reach's dungeon, first wing (project doc
claude/caelora_24_48_brief.md). One map, four bosses.

Kyle, 15 Dec 2026: the Admiralty Yards in "Two wings": the yards (slipways, the foundry) and the flagship itself, half
built in its cradle. This is the yards: the Admiralty's own covered slips under the Great Slip, where the hulls the Keel
Guild never sees are framed, and the foundry that pours their plate. The Guild's crews aren't allowed in. The Admiralty
works these slips with its own: press-ganged labour, constructs, and officers from the Academy.

A TRIDENT, the only plan of its kind on the route: three long covered slipway halls side by side, a hull being framed
in each, their heads joined in the mould loft across the top, where the hulls are drawn out full-size on the floor
before a timber's cut. Launch ways cross between the halls halfway down, and the plate foundry hangs off the west
slip's foot.
    The Gate Shed ......... the south: the doors in from the Great Slip, where the gangs are mustered
    The East Slip ......... the first hall, a hull's ribs going up in it
        1 Yard Bosun Harrow Quaile      drives the press-gangs, with a whip and a ledger
    The Middle Slip ....... the second hall, the keel laid and the frames half set
        2 The Riveting Engine           the Admiralty's construct riveter, built to work all night; it doesn't stop
    The Mould Loft ........ the north: the long loft across all three heads, the hulls drawn on its floor
        3 Master Loftsman Severin Ash   draws every hull the Admiralty builds, and has started drawing something else
    The West Slip ......... the third hall, the newest hull, barely begun
    The Plate Foundry ..... the south-west: the furnaces that pour the plate
        4 Commodore Ilona Sarth         the Mistress of the Yards, who answers to the Rear Admiral and no one else
    then the fast exit, one way, out of the foundry's west door and back up onto the Great Slip

The launch ways loop (the east and middle slips, the middle and west slips), so a party can take the east and middle
bosses in either order; the loft and the west slip are the only way down to the foundry.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (75,129) <-> the Drydock Reach (104,193), the Great Slip
  FAST_EXIT (0,116) -> the Drydock Reach, past Commodore Sarth
"""
import os
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

NAME = "The Admiralty Yards: The Slipways"
BAKED = "assets/tiles/sky/baked_admiralty_slipways"
REGION = "The Drydock Reach"
DOOR = (75, 129)
FAST_EXIT = (0, 116)
_DIRS = ("assets/tiles/sky/props/", "assets/tiles/caelora/props/", "assets/buildings/")
_PROP_INDEX = {}

SLIPS_X = {"The West Slip": (24, 46), "The Middle Slip": (64, 86), "The East Slip": (104, 126)}

SPEC = dict(
    size=(150, 130), start=(75, 124),
    rooms={
        "The Gate Shed":    ("rect", 56, 108, 94, 126, 2),
        "The East Slip":    ("rect", 104, 24, 126, 100, 0),
        "The Middle Slip":  ("rect", 64, 24, 86, 100, 0),
        "The West Slip":    ("rect", 24, 24, 46, 100, 0),
        "The Mould Loft":   ("rect", 18, 4, 132, 18, 2),
        "The Plate Foundry": ("lobes", [(22, 116, 16, 9), (8, 108, 6, 6), (38, 120, 7, 5)]),
    },
    passages=[([(75, 129), (75, 120)], 5),
              ([(75, 108), (75, 99)], 6),                      # the gate shed up into the middle slip
              ([(92, 116), (115, 116), (115, 99)], 5),          # the gate shed round into the east slip
              ([(35, 25), (35, 17)], 6),                       # each slip's head into the loft
              ([(75, 25), (75, 17)], 6),
              ([(115, 25), (115, 17)], 6),
              ([(45, 62), (65, 62)], 4),                       # the launch ways across between the halls
              ([(85, 62), (105, 62)], 4),
              ([(35, 99), (35, 108)], 6),                      # the west slip's foot down into the foundry
              ([(8, 110), (0, 116)], 4)],                      # past the commodore: the fast exit
    cells=[(130, 112, 140, 122), (52, 34, 60, 42), (136, 6, 144, 14)],
    cell_links=[([(115, 116), (131, 116)], 2), ([(63, 38), (59, 38)], 2), ([(131, 10), (137, 10)], 2)],
    #: the slips' gantry posts, down both sides of every hall
    pillars=[(x, y) for (x0, x1) in SLIPS_X.values() for x in (x0 + 2, x1 - 3) for y in range(32, 96, 12)
             if not (58 <= y <= 66)],
    bosses=[(115, 60, "Yard Bosun Harrow Quaile"), (75, 40, "The Riveting Engine"),
            (75, 10, "Master Loftsman Severin Ash"), (22, 116, "Commodore Ilona Sarth")],
    final="Commodore Ilona Sarth",
    heroic_bosses=[(35, 62, "Shipwright Dorcas Fenn")],              # heroic only (tools/build_route_heroic_bosses.py)
    doors=[DOOR, FAST_EXIT],
    #: (prop, x, y, height, solid): a hull at a different stage in each slip, the loft's drawing tables, the foundry
    dressing=[("ab_ship_ribs", 115, 84, 14, True), ("ab_ship_ribs", 75, 84, 12, True),
              ("ae_dock_cradle", 35, 84, 11, True),
              ("ab_crane", 110, 40, 8, True), ("ab_crane", 80, 70, 8, True), ("ab_crane", 30, 44, 8, True),
              ("ab_rivet_bin", 70, 52, 3, True), ("ab_rivet_bin", 120, 74, 3, True), ("ab_chain_coil", 40, 70, 2, False),
              ("ab_cage", 62, 112, 4, True), ("ab_cage", 88, 112, 4, True), ("ae_crystal_crates", 66, 122, 3, True),
              ("ab_war_table", 50, 10, 3, True), ("ab_war_table", 100, 10, 3, True), ("ab_lectern", 24, 8, 3, True),
              ("ab_lectern", 126, 8, 3, True), ("ab_plate_shelves", 60, 6, 4, True),
              ("ab_furnace", 12, 106, 7, True), ("ab_furnace", 34, 108, 7, True), ("ab_crucible", 40, 122, 5, True),
              ("ab_casting_mould", 12, 124, 3, True), ("ab_quench_tank", 6, 116, 3, True)],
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
    zone = Tilemap(NAME, W, H, "The Admiralty's own covered slips under the Great Slip: three long halls side by side "
                               "with a hull framing in each, their heads joined in the mould loft where the hulls are "
                               "drawn out full-size, and the plate foundry off the west slip's foot.")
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
    """Packs of four and five (Kyle: dungeon trash comes in packs of 4-5), climbing 43 to 45."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    G, O, C, R, F = "Pressed Yardhand", "Admiralty Overseer", "Yard Construct", "Rivet Drone", "Foundry Scald"
    # the Gate Shed
    pack(43, (64, 116, G), (68, 114, G), (66, 120, O), (62, 120, G))
    pack(43, (84, 116, G), (88, 114, G), (86, 120, R), (82, 120, R))
    # the East Slip
    pack(43, (110, 92, G), (114, 90, O), (118, 92, G), (112, 96, R))
    pack(44, (110, 70, C), (114, 72, R), (118, 70, R), (116, 76, G), (110, 76, G))
    pack(44, (110, 40, O), (114, 36, C), (118, 40, G), (120, 34, R))
    # the Middle Slip
    pack(44, (70, 92, C), (74, 94, R), (78, 92, R), (80, 96, G))
    pack(44, (70, 72, O), (76, 70, C), (80, 72, G), (72, 76, G), (78, 76, R))
    # the Mould Loft
    pack(44, (30, 10, O), (34, 12, O), (38, 10, C), (32, 14, G))
    pack(45, (110, 10, O), (114, 12, C), (118, 10, O), (112, 14, R))
    # the West Slip
    pack(45, (30, 40, C), (34, 42, R), (40, 40, R), (36, 46, O))
    pack(45, (30, 74, F), (34, 72, C), (40, 74, F), (36, 78, G), (32, 78, G))
    # the Plate Foundry
    pack(45, (34, 104, F), (38, 108, F), (30, 104, O), (36, 112, C))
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


EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.40},
               light={"layer": "light_ember_underglow", "strength": 0.18, "breathe": 0.2},
               particles={"sprites": ["p_ash"], "count": 4, "size": 0.35, "fall": 2, "wind": 3, "sway": 6, "spin": 12})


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
