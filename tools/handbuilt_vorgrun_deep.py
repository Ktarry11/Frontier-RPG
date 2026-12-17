"""
Hand-built VORGRUN HALL: THE FROZEN DEEP, levels 37-39: the Stonefallen's dungeon, second wing (project doc
claude/caelora_24_48_brief.md). One map, five bosses.

Kyle, 15 Dec 2026: Vorgrun Hall in "Two wings", the upper hall and "the frozen deep below it (the bound titan)", the
titan a "Chained giant of ice": Hrimthal, the Bound Winter. This is the prison the Kharad built for him under their
hall. Its own door on Vorgrun, where the Breath pours out of the rock.

AN X IN A RING, a shape the route hasn't had:
    The Breath's Throat ... the north: the way down from Vorgrun, where the cold comes up
    The Thaw-less Round ... a raw ice tunnel looping right round the prison, the Breath's own work
    four corner hollows on the round, and from each one a straight Kharad chain-hall running in on the diagonal to the
    chain-post where one of the great chains is anchored, each held by one of the titan's warders:
        1 Skaldi the Unthawed       north-east: the chain-priest who tried to sing the chains shut, frozen into them
        2 Fenrok                    north-west: the titan's hound, two heads of glacier and blizzard
        3 The Shiver-Wyrm           south-east: an ice drake coiled round its chain-post
        4 Ulvgrim the First Thrall  south-west: the titan's first servant, and his chain-hall runs on into the Binding
    The Binding ........... the middle: the octagon where the four chains meet, and the titan in them
        5 Hrimthal, the Bound Winter
    then the fast exit, one way, from the Binding's south side back out to Vorgrun

The round loops, so the warders can be taken in any order; only the south-west hall runs on into the Binding.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (75,1) <-> the Stonefallen (VORGRUN_DEEP_DOOR in tools/handbuilt_caelora_stonefallen.py)
  FAST_EXIT (75,89) -> the Stonefallen: a portal on the Binding's south side, past Hrimthal
"""
import math
import os
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder
from tools.handbuilt_echo_caves import cavern, tube

NAME = "Vorgrun Hall: The Frozen Deep"
BAKED = "assets/tiles/sky/baked_vorgrun_deep"
REGION = "The Stonefallen"
DOOR = (75, 1)
FAST_EXIT = (75, 89)
_DIRS = ("assets/tiles/caelora/props/", "assets/tiles/sky/props/", "assets/buildings/")
_PROP_INDEX = {}

C = (75, 78)
ROUND_R = 60
#: the four corners (degrees, screen space), their warders, and the chain-post each hall runs to
CORNERS = {"north-east": -45, "north-west": -135, "south-east": 45, "south-west": 135}


def _pt(r, deg):
    a = math.radians(deg)
    return (int(round(C[0] + r * math.cos(a))), int(round(C[1] + r * math.sin(a))))


POSTS = {k: _pt(22, d) for k, d in CORNERS.items()}
HOLLOWS = {k: _pt(ROUND_R, d) for k, d in CORNERS.items()}

SPEC = dict(
    size=(150, 150), start=(75, 6),
    bosses=[(*POSTS["north-east"], "Skaldi the Unthawed"), (*POSTS["north-west"], "Fenrok"),
            (*POSTS["south-east"], "The Shiver-Wyrm"), (*POSTS["south-west"], "Ulvgrim the First Thrall"),
            (C[0], C[1], "Hrimthal, the Bound Winter")],
    final="Hrimthal, the Bound Winter",
    heroic_bosses=[(74, 9, "The Titan's Breath")],              # heroic only (tools/build_route_heroic_bosses.py)
    doors=[DOOR, FAST_EXIT],
    dressing=[("ashx_ice_stalagmites", 70, 14, 4, True), ("ud_ice_stalagmites", 82, 16, 4, True),
              ("kh_chain_anchor", 98, 50, 6, True), ("kh_chain_anchor", 52, 50, 6, True),
              ("kh_chain_anchor", 98, 106, 6, True), ("kh_chain_anchor", 52, 106, 6, True),
              ("kh_chained_stone", 112, 30, 5, True), ("kh_chained_stone", 38, 30, 5, True),
              ("na_chain_heap", 112, 126, 3, False), ("ab_chain_coil", 38, 126, 3, False),
              ("ud_ice_stalagmites", 20, 78, 4, True), ("ud_ice_stalagmites", 130, 78, 4, True),
              ("ashx_ice_stalagmites", 75, 138, 4, True), ("kh_obelisk", 66, 70, 5, True),
              ("kh_obelisk", 84, 70, 5, True)],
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
    zone = Tilemap(NAME, W, H, "The titan's prison under Vorgrun: a raw ice tunnel looping round it, four straight "
                               "chain-halls running in on the diagonal to the posts where the great chains are anchored, "
                               "and the Binding in the middle, where the four chains meet.")
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    # the Breath's Throat, down from Vorgrun
    tube(b, [(75, 1), (73, 10), (76, 18)], 4.2, 4.6, ph=0.3)
    # the Thaw-less Round: an organic ice tunnel, all the way round
    ring = [_pt(ROUND_R + 3 * math.sin(i * 1.7), i * 15 - 90) for i in range(25)]
    for i in range(24):
        tube(b, [ring[i], ring[i + 1]], 4.4, 4.4, ph=0.2 * i)
    # the corner hollows on the round
    for i, (k, (x, y)) in enumerate(HOLLOWS.items()):
        cavern(b, x, y, 8, 7, 20 * i, ph=1.0 + 0.5 * i)
    # the chain-halls: straight, cut, on the diagonal; and the chain-posts at their inner ends
    for k, deg in CORNERS.items():
        b.corridor([_pt(ROUND_R - 6, deg), _pt(24, deg)], width=6)
        px, py = POSTS[k]
        b.rect(px - 6, py - 6, px + 6, py + 6, chamfer=3)
    # the Binding: the south-west hall runs on into it
    cx, cy = C
    r = 13
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            dx, dy = abs(x - cx), abs(y - cy)
            if dx + dy <= r + r * 0.42:
                b._open(x, y)
    b.corridor([POSTS["south-west"], (cx - 8, cy + 8)], width=5)
    zone.collision_layer[DOOR[1]][DOOR[0]] = None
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
    zone.chest_spots = [HOLLOWS["north-east"], HOLLOWS["south-west"], (cx, 18)]
    seen = _reach(zone, spec["start"])
    missing = [t for t in fixed + heroic + [(x, y, "chest") for (x, y) in zone.chest_spots]
               + [(d[0], d[1], "door") for d in spec["doors"]] if (t[0], t[1]) not in seen]
    if missing:
        raise AssertionError((NAME, "unreachable", missing))
    zone.add_subzone(NAME, 0, 0, W, H)
    zone.add_subzone("The Breath's Throat", 66, 0, 18, 20)
    zone.add_subzone("The Binding", cx - 14, cy - 14, 29, 29)
    for k, (px, py) in POSTS.items():
        zone.add_subzone(f"The {k.title()} Chain-Hall", min(px, HOLLOWS[k][0]) - 6, min(py, HOLLOWS[k][1]) - 6,
                         abs(px - HOLLOWS[k][0]) + 13, abs(py - HOLLOWS[k][1]) + 13)
    return zone, b


def build_baked():
    return build()[0], None


def trash():
    """Packs of four and five (Kyle: dungeon trash comes in packs of 4-5), deepening 37 to 39."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    K, O, X, S = "Shard-Knight", "Rime Oracle", "Rime Colossus", "Deep Stalker"
    # the Breath's Throat and the round's north arc
    pack(37, (73, 14, K), (78, 15, K), (75, 18, S), (71, 18, S))
    pack(37, (100, 22, K), (104, 24, O), (98, 26, S), (102, 20, S))
    pack(37, (50, 22, K), (46, 24, O), (52, 26, S), (48, 20, S))
    # the corner hollows
    for (x, y), lvl in zip(HOLLOWS.values(), (37, 37, 38, 38)):
        pack(lvl, (x - 3, y - 2, K), (x + 3, y - 2, K), (x, y + 3, O), (x - 2, y + 2, S), (x + 2, y + 2, S))
    # the round's east, west and south arcs
    pack(38, (134, 70, X), (135, 76, K), (133, 82, O), (136, 86, S))
    pack(38, (16, 70, X), (15, 76, K), (17, 82, O), (14, 86, S))
    pack(38, (60, 136, X), (66, 138, K), (56, 134, O), (62, 132, S))
    pack(38, (90, 136, X), (84, 138, K), (94, 134, O), (88, 132, S))
    # the chain-halls
    for k, deg in CORNERS.items():
        x, y = _pt(40, deg)
        pack(39 if k == "south-west" else 38, (x - 2, y, K), (x + 2, y, O), (x, y - 2, K), (x, y + 2, X))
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


EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
               light={"layer": "light_crystal_cave", "strength": 0.26, "breathe": 0.24},
               particles={"sprites": ["p_snowflake", "p_snow_soft"], "count": 6, "size": 0.34, "fall": 7,
                          "wind": 6, "sway": 6, "spin": 20})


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
