"""
Hand-built VORGRUN HALL: THE UPPER HALL, levels 35-37: the Stonefallen's dungeon, first wing (project doc
claude/caelora_24_48_brief.md). One map, four bosses.

Kyle, 15 Dec 2026: Vorgrun Hall in "Two wings", like Stratholme's living and dead: the upper hall (the giants' halls and
tombs) and the frozen deep below it (the bound titan). This is the upper hall: the Kharad's great hall, built at a
giant's scale, where the chain-singers were honoured and the kings sat. The titan's breath came up through the floor
and stood their dead back up in their own hall.

A BASILICA, the only cross-shaped plan on the route:
    The Gatehall .......... the south: the doors in from the Stonefallen, the guard's floor
        1 Hallwarden Bjarnok        where the gatehall meets the long hall: the hall's warden, frozen at his post
    The Long Hall ......... the nave: running north between two rows of pillars, frost on every one
    The Tomb Galleries .... the west arm: the singers' niches in rows, the dead in them
        2 The Tomb-Choir            three singers bound into one, still singing, and singing it wrong
    The Chain Forge ....... the east arm: where the chains were made and mended, the anvils cold
        3 Keeper Saldrun            the last chain-smith, with a hammer and a length of frozen chain
    The Throne Hall ....... the north: the kings' hall, the throne on its dais
        4 Queen Asvra the Frostcrowned   the last queen of Vorgrun, risen from her throne in a crown of ice
    then the fast exit, one way, out of the throne hall's east door and back out to Vorgrun

The arms loop: the tomb galleries and the chain forge each reach the throne hall by their own stair, as well as the
long hall itself, so a party can take the middle bosses in either order.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (75,137) <-> the Stonefallen (40,26)
  FAST_EXIT (148,26) -> the Stonefallen, past Queen Asvra
"""
import os
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

NAME = "Vorgrun Hall: The Upper Hall"
BAKED = "assets/tiles/sky/baked_vorgrun_upper"
REGION = "The Stonefallen"
DOOR = (75, 137)
FAST_EXIT = (148, 26)
_DIRS = ("assets/tiles/caelora/props/", "assets/tiles/sky/props/", "assets/buildings/")
_PROP_INDEX = {}

SPEC = dict(
    size=(150, 140), start=(75, 132),
    rooms={
        "The Gatehall":        ("rect", 55, 114, 95, 133, 3),
        "The Long Hall":       ("rect", 63, 48, 87, 113, 0),
        "The Tomb Galleries":  ("rect", 12, 70, 50, 104, 2),
        "The Chain Forge":     ("lobes", [(120, 88, 18, 15), (134, 74, 8, 7)]),
        "The Throne Hall":     ("rect", 44, 10, 106, 42, 4),
    },
    passages=[([(75, 139), (75, 133)], 3),                   # in from Vorgrun's doors
              ([(62, 88), (51, 88)], 3),                     # the long hall to the tomb galleries
              ([(88, 88), (103, 88)], 3),                    # the long hall to the chain forge
              ([(75, 47), (75, 43)], 4),                     # the long hall up into the throne hall
              ([(24, 69), (24, 50), (43, 30)], 2),           # the tomb galleries' stair up to the throne hall
              ([(126, 73), (126, 50), (107, 30)], 2),        # the chain forge's stair up to the throne hall
              ([(107, 26), (148, 26)], 2)],                  # past the queen: the fast exit
    #: the singers' niches along the tomb galleries' west and south walls
    cells=[(4, 74, 10, 80), (4, 86, 10, 92), (4, 98, 10, 104), (18, 106, 26, 112), (34, 106, 42, 112)],
    cell_links=[([(10, 77), (13, 77)], 1), ([(10, 89), (13, 89)], 1), ([(10, 101), (13, 101)], 1),
                ([(22, 106), (22, 103)], 1), ([(38, 106), (38, 103)], 1)],
    #: the long hall's two rows of pillars, and the gatehall's four
    pillars=[(67, y) for y in range(54, 110, 8)] + [(82, y) for y in range(54, 110, 8)]
            + [(61, 118), (88, 118), (61, 128), (88, 128)],
    bosses=[(75, 110, "Hallwarden Bjarnok"), (30, 88, "The Tomb-Choir"), (122, 90, "Keeper Saldrun"),
            (75, 16, "Queen Asvra the Frostcrowned")],
    final="Queen Asvra the Frostcrowned",
    heroic_bosses=[(67, 81, "The Coldhearth")],              # heroic only (tools/build_route_heroic_bosses.py)
    doors=[DOOR, FAST_EXIT],
    dressing=[("kh_standard", 58, 116, 6, True), ("kh_standard", 92, 116, 6, True),
              ("kh_brazier", 64, 130, 4, True), ("kh_brazier", 86, 130, 4, True),
              ("kh_ancestor_statue", 16, 74, 7, True), ("kh_kneeling_statue", 46, 74, 6, True),
              ("kh_urn", 20, 100, 3, True), ("kh_urn", 44, 100, 3, True),
              ("ashx_frost_sarcophagus", 30, 80, 3, True),
              ("kh_forge", 132, 96, 9, True), ("kh_chain_anchor", 108, 80, 6, True),
              ("na_chain_heap", 114, 100, 3, False), ("ab_chain_coil", 134, 78, 3, False),
              ("kh_ore_pile", 104, 96, 3, True),
              ("kh_throne", 75, 13, 7, True), ("kh_obelisk", 52, 18, 6, True), ("kh_obelisk", 98, 18, 6, True),
              ("kh_standard", 60, 36, 6, True), ("kh_standard", 90, 36, 6, True),
              ("ashx_ice_stalagmites", 48, 38, 4, True), ("ud_ice_stalagmites", 102, 38, 4, True),
              ("ud_ice_stalagmites", 70, 66, 3, True), ("ud_ice_stalagmites", 80, 98, 3, True)],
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
    zone = Tilemap(NAME, W, H, "The Kharad's great hall at a giant's scale: a gatehall, a long pillared hall, the "
                               "chain-singers' tombs on one arm and the chain forge on the other, and the kings' throne "
                               "hall at the top, all of it frozen and its dead standing up.")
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
    zone.chest_spots = [((x0 + x1) // 2, (y0 + y1) // 2) for (x0, y0, x1, y1) in spec["cells"][::2]]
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
            lb = r[1]
            x0 = min(cx - rx for (cx, cy, rx, ry) in lb)
            y0 = min(cy - ry for (cx, cy, rx, ry) in lb)
            x1 = max(cx + rx for (cx, cy, rx, ry) in lb)
            y1 = max(cy + ry for (cx, cy, rx, ry) in lb)
            zone.add_subzone(rname, x0, y0, x1 - x0 + 1, y1 - y0 + 1)
    return zone, b


def build_baked():
    return build()[0], None


def trash():
    """Packs of four and five (Kyle: dungeon trash comes in packs of 4-5), climbing 35 to 37."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    G, C, S, D = "Vorgrun Honour Guard", "Tomb-Chanter", "Hall Sentinel", "Hall Shardling"
    # the Gatehall
    pack(35, (66, 124, G), (70, 126, G), (68, 120, D), (64, 128, D))
    pack(35, (84, 124, G), (80, 126, S), (82, 120, D), (86, 128, D))
    # the Long Hall
    pack(35, (72, 100, G), (78, 100, G), (75, 96, C), (73, 104, D))
    pack(36, (72, 80, S), (78, 80, G), (75, 76, C), (74, 84, D), (77, 84, D))
    pack(36, (72, 60, G), (78, 60, S), (75, 56, C), (75, 64, G))
    # the Tomb Galleries
    pack(36, (20, 80, C), (24, 78, C), (18, 84, G), (22, 86, D))
    pack(36, (40, 96, C), (44, 94, G), (38, 92, C), (42, 100, D), (46, 98, D))
    pack(36, (22, 60, G), (26, 56, C), (20, 56, D), (24, 64, D))
    # the Chain Forge
    pack(36, (110, 82, S), (114, 80, S), (108, 86, D), (112, 88, D))
    pack(36, (128, 98, S), (132, 92, G), (124, 100, D), (130, 102, D), (126, 94, G))
    pack(36, (126, 60, S), (124, 54, G), (128, 56, D), (126, 64, D))
    # the Throne Hall
    pack(37, (56, 30, G), (60, 28, G), (58, 34, C), (54, 26, S))
    pack(37, (94, 30, G), (90, 28, S), (92, 34, C), (96, 26, G), (88, 32, D))
    pack(37, (66, 24, G), (84, 24, G), (70, 30, C), (80, 30, C))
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
               light={"layer": "light_winter_sun", "strength": 0.16, "breathe": 0.10},
               particles={"sprites": ["p_snow_soft"], "count": 4, "size": 0.32, "fall": 4, "wind": 1,
                          "sway": 4, "spin": 10})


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
