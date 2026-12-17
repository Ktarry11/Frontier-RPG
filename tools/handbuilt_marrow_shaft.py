"""
Hand-built THE MARROW SHAFT, levels 26-30: the Rootdark's dungeon, bored up from the Crystal Heart into the island's
marrow (project doc claude/caelora_24_48_brief.md). One map, five bosses.

Kyle, 15 Dec 2026: the Hangfolk are losing "a long war" with the Gnawers, and "caelora will eventually be a full 1 to
60 path so we should ensure proper Dungeons for proper loot". The Gnawers aren't just eating rock. They're chewing UP,
toward the marrow: the crystal at the heart of the island that keeps it in the sky. Eat that and the island falls, and
Lanternhang falls with it. So the dungeon is a climb, south to north, from the mouth of their bore to the marrow itself.

Every room is the shape of what it's for, and none of them is square except the one people built:
    The Gnawed Mouth ...... the bore's mouth off the Crystal Heart, chewed wide
    The Borings ........... west: a cluster of round chambers where the borers start each new tunnel
        1 Tunnelmaster Krrik        the old borer that drives the rest; calls them out of the walls
    The Grit Mill ......... east: a great round chamber where they grind chewed crystal into grit, the grit piled in drifts
        2 The Grindstone            a lump of chewed rock the Gnawers turn like a millstone, and it's grown a will
    The Brood Halls ....... the middle: three linked hollows full of eggs, warm from the crystal
        3 Brood Matron Ssiv         the warren's mother; brood adds, acid
    The Swallowed Post .... north-west: a Hangfolk ward-post the warren swallowed whole, cut square, pillars still up
        4 Warden-Captain Orrin Vale, Broodbound   the wardens' captain, taken alive in the Hollow's fall and kept
    The Shed Hall ......... north-east: where the big ones moult, the old shells piled up; the other way to the top
    The Marrow ............ the top: the island's heart crystal, half eaten
        5 The Marrowmaw             grown fat on the marrow; it's what's been eating the island
    then the fast exit, one way, back out to the Crystal Heart

The halls loop (the Borings and the Grit Mill both reach the Brood Halls; the Swallowed Post and the Shed Hall both
reach the Marrow), so a party can take the bosses in more than one order.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (80,149) <-> the Rootdark (108,12)
  FAST_EXIT (158,22) -> the Rootdark, past the Marrowmaw
"""
import os
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

NAME = "The Marrow Shaft"
BAKED = "assets/tiles/caelora/baked_marrow_shaft"
REGION = "The Rootdark"
DOOR = (80, 149)
FAST_EXIT = (158, 22)
_DIRS = ("assets/tiles/caelora/props/", "assets/tiles/sky/props/", "assets/buildings/")
_PROP_INDEX = {}

SPEC = dict(
    size=(160, 152), start=(80, 145),
    rooms={
        "The Gnawed Mouth":   ("lobes", [(80, 132, 18, 10), (70, 138, 8, 6), (90, 138, 8, 6)]),
        "The Borings":        ("lobes", [(36, 112, 11, 9), (24, 96, 10, 8), (46, 94, 9, 8), (30, 80, 8, 6)]),
        "The Grit Mill":      ("lobes", [(124, 106, 17, 14)]),
        "The Brood Halls":    ("lobes", [(80, 80, 19, 11), (60, 70, 9, 7), (100, 70, 9, 7)]),
        "The Swallowed Post": ("rect", 18, 34, 54, 60, 3),
        "The Shed Hall":      ("lobes", [(130, 56, 12, 10), (142, 44, 6, 6)]),
        "The Marrow":         ("lobes", [(94, 22, 24, 14), (80, 32, 10, 6)]),
    },
    passages=[([(80, 151), (80, 140)], 3),                    # in from the Crystal Heart
              ([(66, 128), (46, 116)], 3),                    # the mouth to the Borings
              ([(94, 128), (112, 116)], 3),                   # the mouth to the Grit Mill
              ([(42, 88), (62, 76)], 2),                      # the Borings up to the Brood Halls
              ([(114, 96), (100, 76)], 2),                    # the Grit Mill up to the Brood Halls
              ([(56, 64), (50, 58)], 2),                      # the Brood Halls to the Swallowed Post
              ([(104, 66), (122, 60)], 2),                    # the Brood Halls to the Shed Hall
              ([(128, 92), (130, 66)], 2),                    # the Grit Mill up to the Shed Hall
              ([(48, 36), (72, 30)], 2),                      # the Swallowed Post up to the Marrow
              ([(124, 48), (112, 30)], 2),                    # the Shed Hall up to the Marrow
              ([(118, 22), (158, 22)], 2),                    # past the Marrowmaw: the fast exit
              # inside the rooms: the chambers of each joined properly, never just touching
              ([(34, 106), (26, 98)], 2), ([(40, 106), (46, 96)], 2), ([(26, 90), (30, 82)], 2),
              ([(46, 90), (34, 80)], 2),
              ([(66, 74), (74, 78)], 2), ([(94, 74), (86, 78)], 2),
              ([(86, 30), (90, 24)], 2), ([(136, 50), (140, 46)], 2),
              ([(70, 136), (76, 132)], 2), ([(90, 136), (84, 132)], 2)],
    cells=[(6, 116, 16, 126), (146, 108, 156, 118), (62, 98, 72, 106)],
    cell_links=[([(16, 120), (26, 116)], 1), ([(136, 110), (148, 112)], 1), ([(67, 99), (76, 86)], 1)],
    pillars=[(26, 40), (26, 52), (36, 40), (36, 52), (46, 40), (46, 52)],
    bosses=[(26, 96, "Tunnelmaster Krrik"), (124, 104, "The Grindstone"), (80, 78, "Brood Matron Ssiv"),
            (36, 46, "Warden-Captain Orrin Vale, Broodbound"), (96, 18, "The Marrowmaw")],
    final="The Marrowmaw",
    heroic_bosses=[(133, 52, "Elder Skrrath, Half-Moulted")],              # heroic only (tools/build_route_heroic_bosses.py)
    doors=[DOOR, FAST_EXIT],
    dressing=[("cs_gnawer_burrow", 72, 128, 3, False), ("cs_gnawed_crystal_boulder", 92, 134, 3, True),
              ("cs_gnawer_burrow", 30, 106, 3, False), ("cs_gnawer_burrow", 50, 98, 3, False),
              ("cs_gnawed_root", 22, 86, 4, True),
              ("cs_crystal_dark", 116, 96, 3, True), ("cs_gnawed_crystal_boulder", 134, 116, 4, True),
              ("cs_crystal_burst", 112, 112, 3, True),
              ("ud_cocooned_shape", 70, 74, 3, True), ("ud_cocooned_shape", 90, 86, 3, True),
              ("ud_cocooned_shape", 98, 72, 3, True), ("dw_bone_nest", 62, 70, 3, False),
              ("cs_chained_gate", 50, 58, 4, False), ("ud_statue_armless", 22, 38, 5, True),
              ("ud_arcane_brazier", 50, 38, 3, True), ("dh_weapon_rack", 22, 58, 3, True),
              ("bone_pile", 136, 60, 3, False), ("dw_bone_heap", 126, 50, 3, False),
              ("ud_crystal_spire", 84, 14, 6, True), ("ud_crystal_violet", 106, 12, 5, True),
              ("cs_root_crystal", 110, 28, 5, True), ("ud_crystal_cyan", 76, 26, 4, True)],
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
    zone = Tilemap(NAME, W, H, "A Gnawer bore climbing up through the rock from the Crystal Heart to the island's marrow: "
                               "borings, a grit mill, brood halls, a ward-post the warren swallowed, and at the top the "
                               "heart crystal itself, half eaten.")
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
    """Packs of four and five (Kyle: dungeon trash comes in packs of 4-5), climbing 26 to 30."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    # the Gnawed Mouth
    pack(26, (74, 130, "Shaft Borer"), (78, 128, "Shaft Borer"), (72, 134, "Marrow Mite"), (76, 136, "Marrow Mite"))
    pack(26, (88, 130, "Shaft Drone"), (92, 128, "Shaft Borer"), (90, 134, "Marrow Mite"), (86, 136, "Shaft Borer"))
    # the Borings
    pack(26, (38, 114, "Shaft Borer"), (40, 110, "Shaft Borer"), (34, 116, "Grit Hauler"), (32, 110, "Shaft Borer"))
    pack(27, (44, 96, "Shaft Borer"), (48, 92, "Shaft Drone"), (42, 100, "Shaft Borer"), (50, 96, "Marrow Mite"),
         (46, 90, "Marrow Mite"))
    pack(27, (30, 82, "Shaft Drone"), (28, 78, "Shaft Borer"), (34, 80, "Shaft Borer"), (32, 84, "Marrow Spitter"))
    # the Grit Mill
    pack(27, (114, 112, "Grit Hauler"), (118, 114, "Grit Hauler"), (112, 108, "Chewed Shard"), (116, 108, "Chewed Shard"))
    pack(27, (134, 110, "Grit Hauler"), (136, 104, "Chewed Shard"), (132, 114, "Shaft Drone"), (138, 108, "Chewed Shard"))
    pack(28, (124, 96, "Grit Hauler"), (120, 94, "Marrow Spitter"), (128, 94, "Chewed Shard"), (126, 98, "Grit Hauler"),
         (122, 98, "Chewed Shard"))
    # the Brood Halls
    pack(28, (64, 72, "Brood Nurse"), (60, 68, "Brood Nurse"), (58, 74, "Broodling"), (62, 76, "Broodling"),
         (56, 70, "Broodling"))
    pack(28, (98, 72, "Brood Nurse"), (102, 68, "Brood Nurse"), (100, 74, "Broodling"), (104, 72, "Broodling"))
    pack(28, (70, 86, "Marrow Spitter"), (74, 88, "Brood Nurse"), (68, 82, "Broodling"), (72, 82, "Broodling"))
    pack(29, (90, 86, "Marrow Spitter"), (86, 88, "Brood Nurse"), (92, 82, "Broodling"), (88, 82, "Broodling"),
         (94, 84, "Crystal-Fed Hulk"))
    # the Swallowed Post
    pack(29, (28, 56, "Broodbound Warden"), (32, 56, "Shaft Drone"), (30, 58, "Marrow Spitter"), (26, 58, "Shaft Drone"))
    pack(29, (44, 56, "Broodbound Warden"), (48, 54, "Broodbound Warden"), (42, 58, "Crystal-Fed Hulk"),
         (46, 58, "Marrow Mite"))
    # the Shed Hall
    pack(29, (126, 60, "Crystal-Fed Hulk"), (130, 62, "Shaft Drone"), (134, 58, "Marrow Spitter"),
         (128, 64, "Shaft Drone"))
    pack(29, (138, 46, "Crystal-Fed Hulk"), (142, 48, "Marrow Mite"), (140, 42, "Marrow Mite"), (144, 44, "Shaft Drone"))
    # the Marrow
    pack(30, (78, 32, "Crystal-Fed Hulk"), (82, 34, "Marrow Spitter"), (76, 28, "Chewed Shard"), (84, 30, "Chewed Shard"))
    pack(30, (108, 30, "Crystal-Fed Hulk"), (112, 26, "Marrow Spitter"), (104, 32, "Marrow Mite"),
         (110, 34, "Chewed Shard"), (106, 26, "Marrow Mite"))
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


EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.45},
               light={"layer": "light_crystal_cave", "strength": 0.26, "breathe": 0.28},
               particles={"sprites": ["p_mote_arcane"], "count": 5, "size": 0.4, "fall": -4, "wind": 0,
                          "sway": 6, "spin": 0})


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
    print(NAME, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions))
