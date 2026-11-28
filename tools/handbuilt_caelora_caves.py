"""
Hand-built White Expanse caves (claude/white_expanse_brief.md: "Two: the wellstone cistern under the town (the story's
cave) and a crystal grotto under the terraces"). Caves, not dungeons: one boss pinned by the map, trash rolled from the
cave's own table (zone.fixed_spawns = False). Kyle's standing rules: rooms with loops, no hallway simulators, no blobs,
and no shape the game already has.

  THE WELLSTONE CISTERN   off the White Expanse (112,52), 5-6. THE LADDER. Built, not dug: the Aetherian waterworks
                          under Lumen Reach. Three straight channels run up the works side by side, with a marble
                          walk down both banks of each, and the walks are joined across the water by a footbridge at
                          every level, so you climb it like the rungs of a ladder and can always go round. A sluice
                          hall at the foot, the gauge room off to the east (where the Quiet Lens keeps what it's been
                          writing down), and at the head the heart: a round chamber over the deep pool where the
                          wellstone's root comes down. The Wellstone's Warden, the construct set to keep it, has gone
                          wrong with the crystal.
  THE SHARDLIGHT GROTTO   off the White Expanse (22,124), 3-5. THE CLUSTER. Not built at all: bubbles in the rock where
                          the crystal grew, round geodes of every size strung together like a bunch of grapes, two
                          paths up through them that meet and part again, a glowing pool in the low ones. The Crystal
                          Queen broods in the biggest bubble at the back.

Every cave's way in and out is its one portal at the bottom; you arrive two tiles inside it.
"""
from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube

SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"

CISTERN, GROTTO = "The Wellstone Cistern", "The Shardlight Grotto"
CAVES = (CISTERN, GROTTO)
SLUG = {CISTERN: "wellstone_cistern", GROTTO: "shardlight_grotto"}
BAKED = {n: f"assets/tiles/caelora/baked_{SLUG[n]}" for n in CAVES}
PARENT = {CISTERN: "The White Expanse", GROTTO: "The White Expanse"}
DESC = {
    CISTERN: "The Aetherian waterworks under Lumen Reach: three channels climbing to the heart, where the wellstone's "
             "root comes down into the deep pool. The water's lower than it should be.",
    GROTTO: "Bubbles in the rock under the Glasswater Terraces where the crystal grew, strung together like grapes and "
            "lit from inside. Something's woken in them.",
}
SIZE = {CISTERN: (84, 92), GROTTO: (82, 86)}
PORTAL = {CISTERN: (42, 89), GROTTO: (40, 83)}
BOSSES = {n: {} for n in CAVES}
CHESTS = {n: [] for n in CAVES}
ROOM_NAMES = {n: {} for n in CAVES}
POOLS = {n: [] for n in CAVES}
CHANNEL_TILES = {n: set() for n in CAVES}      # the cistern's built channels (square water)


def _near_walkable(zone, x, y, rad=5, dry=True):
    best = None
    for dy in range(-rad, rad + 1):
        for dx in range(-rad, rad + 1):
            xx, yy = int(x) + dx, int(y) + dy
            if not zone.is_walkable(xx, yy):
                continue
            if dry and zone.base_layer[yy][xx] in ("shallow_water", "deep_water"):
                continue
            d = dx * dx + dy * dy
            if best is None or d < best[0]:
                best = (d, xx, yy)
    return None if best is None else (best[1], best[2])


def _snapped(zone, L):
    def P(name, x, y, h, **kw):
        p = _near_walkable(zone, x, y, rad=3)
        return L.prop(name, p[0], p[1], h, **kw) if p else L.skipped.append((name, x, y, "no floor near"))
    return P


def _room(b, x0, y0, x1, y1):
    for y in range(int(y0), int(y1) + 1):
        for x in range(int(x0), int(x1) + 1):
            b._open(x, y, None)


def _new(name):
    W, H = SIZE[name]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = PARENT[name]
    zone.fixed_spawns = False
    px, py = PORTAL[name]
    return zone, CaveLayout(zone, (px, py - 2))


def _place(zone, L, name, bosses, chests, rooms):
    px, py = PORTAL[name]
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    fixed = []
    for (x, y, n) in bosses:
        p = _near_walkable(zone, x, y)
        assert p, (name, n, x, y)
        fixed.append((p[0], p[1], n))
        L.mark("boss_marker", p[0], p[1])
    BOSSES[name].clear()
    BOSSES[name].update({n: (x, y) for (x, y, n) in fixed})
    zone.boss_position = (fixed[0][0], fixed[0][1])
    zone.boss_positions = list(fixed)
    CHESTS[name][:] = []
    for (x, y) in chests:
        p = _near_walkable(zone, x, y)
        assert p, (name, x, y)
        CHESTS[name].append(p)
        L.mark("chest", *p)
    W, H = SIZE[name]
    zone.add_subzone(name, 0, 0, W, H)
    ROOM_NAMES[name].clear()
    for rname, (x, y, w, h) in rooms.items():
        zone.add_subzone(rname, x, y, w, h)
        ROOM_NAMES[name][rname] = (x, y, w, h)


# ============================================================================================ THE WELLSTONE CISTERN
#: the three channels (x of the water's middle), from the sluice hall up to the heart
CHANNELS = (24, 42, 60)
RUNGS = (68, 54, 40)            # the footbridges' rows


def build_cistern():
    name = CISTERN
    zone, L = _new(name)
    CHANNEL_TILES[name].clear()
    b = L.b
    _room(b, 38, 80, 46, 91)                    # the stair down
    _room(b, 12, 70, 72, 80)                    # the sluice hall, right across the foot of the works
    for cx in CHANNELS:                         # each channel with a walk down both banks
        _room(b, cx - 6, 32, cx + 6, 70)
    for ry in RUNGS:                            # the footbridges across, a rung at every level
        _room(b, 14, ry - 2, 70, ry + 2)
    _room(b, 72, 46, 82, 62)                    # the gauge room, east, off the second rung
    _room(b, 70, 52, 72, 56)
    _room(b, 36, 20, 48, 32)                    # the last stair up to the heart
    cavern(b, 42, 15, 16, 10, 0, 0.6)           # the heart: round, over the deep pool
    # the channels: one straight run of low water down the middle of each, built, so it's square-edged, with a
    # footbridge over it at every rung; and the heart's deep pool
    pools = [(42, 13, 6.0, 4.0, 0.7)]
    POOLS[name][:] = pools
    _apply_pools(zone, pools)
    rung_rows = {y for ry in RUNGS for y in range(ry - 2, ry + 3)}
    for cx in CHANNELS:
        for y in range(34, 70):
            if y in rung_rows:
                continue
            for x in range(cx - 1, cx + 2):
                zone.set_tile(x, y, "shallow_water", "base")
                zone.collision_layer[y][x] = None
                CHANNEL_TILES[name].add((x, y))
    _place(zone, L, name, [(42, 22, "The Wellstone's Warden")],
           [(78, 50), (16, 74), (66, 34)],
           {"The Sluice Hall": (12, 70, 61, 11), "The West Channel": (16, 32, 15, 38),
            "The Middle Channel": (34, 32, 17, 38), "The East Channel": (52, 32, 15, 38),
            "The Gauge Room": (72, 46, 11, 17), "The Heart": (26, 4, 33, 23)})
    return zone, L


def dress_cistern(zone, L):
    P = _snapped(zone, L)
    P("cs_wellstone_heart", 42, 10, 6, where=CSP, solid="core")
    P("cs_valve_wheel", 22, 74, 3, where=CSP, solid="core")
    P("cs_sluice_gate", 42, 72, 4, where=CSP, solid="core")
    P("cs_valve_wheel", 66, 72, 3, where=CSP, solid="core")
    P("cs_hidden_instruments", 80, 54, 4, where=CSP, solid="core")      # the Quiet Lens's, under its tarp
    P("cs_crystal_grey_core", 32, 18, 4, where=CSP, solid="core")
    P("cs_crystal_grey_core", 52, 18, 4, where=CSP, solid="core")
    P("cs_water_channel", 30, 44, 3, where=CSP, solid="core")
    P("cs_crystal_lantern", 36, 30, 3, where=CSP, solid="core")
    P("cs_crystal_lantern", 48, 30, 3, where=CSP, solid="core")
    return zone, L


# ============================================================================================ THE SHARDLIGHT GROTTO
#: the bubbles: (cx, cy, rx, ry), from the mouth up to the Queen's
BUBBLES = [(40, 74, 7, 5), (26, 62, 8, 6), (54, 60, 7, 6), (38, 48, 9, 7), (18, 40, 6, 5), (60, 40, 8, 6),
           (30, 28, 7, 5), (54, 24, 6, 5), (40, 12, 13, 8)]


def build_grotto():
    name = GROTTO
    zone, L = _new(name)
    b = L.b
    tube(b, [PORTAL[name], (40, 78)], 4.0, 4.5, ph=0.2)
    for i, (cx, cy, rx, ry) in enumerate(BUBBLES):
        cavern(b, cx, cy, rx, ry, 10 * i, 0.4 + 0.3 * i)
    # two paths up through the bubbles, meeting and parting: west and east, crossing at the middle bubble
    tube(b, [(40, 74), (26, 62), (38, 48), (30, 28), (40, 12)], 3.6, 3.6, ph=0.9)
    tube(b, [(40, 74), (54, 60), (38, 48), (54, 24), (40, 12)], 3.6, 3.6, ph=1.4)
    tube(b, [(26, 62), (18, 40), (30, 28)], 3.0, 3.0, ph=2.1)          # the west side-loop
    tube(b, [(54, 60), (60, 40), (54, 24)], 3.0, 3.0, ph=2.6)          # the east side-loop
    pools = [(26, 64, 3.6, 2.4, 0.4), (60, 42, 3.2, 2.2, 1.1), (40, 50, 2.8, 2.0, 1.7)]
    POOLS[name][:] = pools
    _apply_pools(zone, pools, deep_ok=False, shallow_only=True)
    _place(zone, L, name, [(40, 10, "The Crystal Queen")],
           [(18, 38), (62, 38), (54, 22)],
           {"The Mouth": (30, 66, 22, 18), "The Low Bubbles": (14, 52, 50, 16), "The Middle Geode": (28, 40, 22, 16),
            "The West Bubble": (10, 34, 16, 12), "The East Bubble": (50, 32, 20, 14),
            "The High Bubbles": (20, 18, 42, 16), "The Queen's Geode": (24, 2, 34, 18)})
    return zone, L


def dress_grotto(zone, L):
    P = _snapped(zone, L)
    P("sk_crystal_spire", 30, 10, 5, where=SKP, solid="core")
    P("sk_crystal_spire", 52, 12, 5, where=SKP, solid="core")
    P("cs_mite_eggs", 36, 16, 3, where=CSP, solid=False)
    P("cs_mite_eggs", 46, 16, 3, where=CSP, solid=False)
    P("cs_crystal_burst", 20, 60, 4, where=CSP, solid="core")
    P("cs_crystal_dark", 64, 58, 4, where=CSP, solid="core")
    P("sk_crystal_blue", 34, 46, 3, where=SKP, solid="core")
    P("sk_float_crystal", 44, 46, 3, where=SKP, solid=False)
    P("cs_mite_eggs", 16, 42, 3, where=CSP, solid=False)
    P("sk_crystal_dim", 58, 26, 3, where=SKP, solid="core")
    P("sk_crystal_blue", 26, 26, 3, where=SKP, solid="core")
    return zone, L


BUILD = {CISTERN: (build_cistern, dress_cistern), GROTTO: (build_grotto, dress_grotto)}


def build(name):
    zone, L = BUILD[name][0]()
    BUILD[name][1](zone, L)
    L.finish([PORTAL[name]] + list(BOSSES[name].values()) + CHESTS[name])
    return zone, L


#: each cave's air: the cistern's cold blue drip, the grotto's crystal glow and drifting shards
EFFECTS = {
    CISTERN: dict(shade={"layer": "shade_cave_vignette", "strength": 0.45},
                  light={"layer": "light_crystal_cave", "strength": 0.28, "breathe": 0.3},
                  particles={"sprites": ["p_mote_arcane", "p_bubble"], "count": 5, "size": 0.4, "fall": -8, "wind": 0,
                             "sway": 10, "spin": 0}),
    GROTTO: dict(shade={"layer": "shade_cave_vignette", "strength": 0.35},
                 light={"layer": "light_crystal_cave", "strength": 0.45, "breathe": 0.25},
                 particles={"sprites": ["p_shard_crystal", "p_mote_arcane"], "count": 7, "size": 0.4, "fall": -6,
                            "wind": 2, "sway": 12, "spin": 40}),
}


def generate(name):
    zone, _L = build(name)
    register_baked(zone, BAKED[name])
    for k, v in EFFECTS.get(name, {}).items():
        setattr(zone, k, dict(v))
    return zone


def build_cistern_baked():
    return build(CISTERN)


def build_grotto_baked():
    return build(GROTTO)


if __name__ == "__main__":
    for n in CAVES:
        z, L = build(n)
        walk = sum(1 for y in range(z.height) for x in range(z.width) if z.is_walkable(x, y))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", BOSSES[n], "| skipped", L.skipped)
