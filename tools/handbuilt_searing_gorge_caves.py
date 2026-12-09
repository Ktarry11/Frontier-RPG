"""
Hand-built Searing Gorge caves (claude/badlands_gorge_steppes_brief.md). Caves, not dungeons: bosses pinned by the map,
trash rolled from the cave's own table (zone.fixed_spawns = False), no set packs. Blackrock Mountain stays a sealed door
(Kyle: "we set it up but no dungeon yet").

Kyle, 8 Dec 2026: "Dont make them bare bones", "still want quality". One cave on each of the Gorge's two maps, each with
real sections and more than one boss, in a shape not already in the game (the fan, the paw, the arch, the roots, the
shell, the web, the ladder, the grid, the switchback, the trident, the cell row, the hourglass, the fishbone):

  THE SLAVE TUNNELS  under the slag pits on the Gorge Rim (172,18), 46-48. THE CHAIN. The Dark Irons cut their slave
                     workings as a run of oval galleries, each one dug round a pillar of ore they left standing, joined
                     end to end like the links of a chain and bending back on itself. You walk round each pillar to
                     find the way on. Three bosses: the Chainmistress in the second link (optional), a slag golem the
                     slaves were made to feed in the third (optional), and Overseer Maltorius in the last.
  THE SEAM BELOW     under the cinder rise in the Cauldron (184,120), 50-52. THE RING. A lava tube that runs in one great
                     loop round a lake of the Seam's own fire, with a single spur in from the door and short tubes
                     breaking outward off the ring. Go either way round. Three bosses: Lathoric the Black, the
                     loyalists' high priest, at his altar on the far side; Emberwyrm in a side tube (optional); and
                     Obsidion, the thing they've been feeding, where the ring meets the lake.

Every way in and out is a portal; you arrive two tiles inside it.
"""
import math

from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube

DP = "assets/tiles/dungeon_props/"
SR = "assets/tiles/skull_rock/props/"
ST = "assets/tiles/stonetalon/props/"
BLD = "assets/buildings/"

TUNNELS, BELOW = "The Slave Tunnels", "The Seam Below"
CAVES = (TUNNELS, BELOW)
SLUG = {TUNNELS: "slave_tunnels", BELOW: "seam_below"}
BAKED = {n: f"assets/tiles/searing_gorge/baked_{SLUG[n]}" for n in CAVES}
PARENT = {TUNNELS: "The Gorge Rim", BELOW: "The Cauldron"}
DESC = {
    TUNNELS: "The Dark Irons' slave workings under the slag pits: oval galleries dug round pillars of ore, joined end "
             "to end like a chain. The chains on the walls are real ones.",
    BELOW: "A lava tube under the cinder rise that runs in one great ring round a lake of the Seam's own fire. The "
           "loyalists come down here to pray, and to feed something.",
}
SIZE = {TUNNELS: (120, 96), BELOW: (130, 110)}
PORTALS = {TUNNELS: [(10, 88)], BELOW: [(64, 107)]}
BOSSES = {n: {} for n in CAVES}
CHESTS = {n: [] for n in CAVES}
ROOM_NAMES = {n: {} for n in CAVES}
POOLS = {n: [] for n in CAVES}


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


def _new(name):
    W, H = SIZE[name]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = PARENT[name]
    zone.fixed_spawns = False
    px, py = PORTALS[name][0]
    start = (px, py - 2) if py > H // 2 else (px + 2, py)
    return zone, CaveLayout(zone, start)


def _place(zone, L, name, bosses, chests, rooms):
    for (px, py) in PORTALS[name]:
        zone.collision_layer[py][px] = None
        L.mark("portal", px, py)
    fixed = []
    for (x, y, n) in bosses:
        p = _near_walkable(zone, x, y, dry=False)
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


def _ring(b, cx, cy, rx, ry, w, rot, ph):
    """An oval gallery dug round a pillar left standing in the middle: a band rx/ry out from the centre, w wide."""
    pts = []
    for i in range(25):
        a = 2 * math.pi * i / 24
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        dx, dy = rx * math.cos(a), ry * math.sin(a)
        pts.append((cx + c * dx - s * dy, cy + s * dx + c * dy))
    tube(b, pts, w, w, ph=ph)


# ============================================================================================ THE SLAVE TUNNELS
#: the links of the chain, from the door: each an oval gallery round its pillar
LINKS = [(26, 70, 14, 9, -20), (50, 46, 14, 9, 35), (80, 34, 14, 9, -10), (98, 62, 12, 10, 60)]


def build_tunnels():
    name = TUNNELS
    zone, L = _new(name)
    b = L.b
    # in from the mine head: a ramp down to the first link
    tube(b, [PORTALS[name][0], (12, 82), (16, 76)], 3.4, 3.4, ph=0.2)
    for i, (cx, cy, rx, ry, rot) in enumerate(LINKS):
        _ring(b, cx, cy, rx, ry, 3.8, rot, 0.6 + i)
    # where the links overlap they open into each other; a short throat makes sure of it
    for (a, c) in zip(LINKS, LINKS[1:]):
        mx, my = (a[0] + c[0]) / 2, (a[1] + c[1]) / 2
        tube(b, [((a[0] + mx) / 2, (a[1] + my) / 2), ((c[0] + mx) / 2, (c[1] + my) / 2)], 3.0, 3.0, ph=2.2)
    # the overseer's office, off the last link, and the slaves' pen off the first
    cavern(b, 108, 84, 8, 6, 0, 3.0)
    tube(b, [(104, 70), (108, 80)], 3.0, 3.0, ph=3.3)
    cavern(b, 8, 52, 6, 5, 0, 3.6)
    tube(b, [(16, 72), (12, 64), (8, 54)], 2.8, 2.8, ph=3.8)
    POOLS[name][:] = []
    _place(zone, L, name, [(108, 84, "Overseer Maltorius"),
                           (LINKS[1][0], LINKS[1][1] - LINKS[1][3], "The Chainmistress"),
                           (LINKS[2][0] + LINKS[2][2], LINKS[2][1], "Slag-Fed Golem")],
           [(8, 52), (LINKS[2][0] - LINKS[2][2], LINKS[2][1]), (114, 88)],
           {"The Mine Ramp": (4, 72, 20, 24), "The First Link": (8, 56, 38, 28), "The Second Link": (32, 32, 38, 28),
            "The Third Link": (62, 20, 38, 28), "The Last Link": (82, 46, 34, 34),
            "The Overseer's Office": (98, 76, 20, 18), "The Slave Pen": (0, 44, 16, 16)})
    return zone, L


def dress_tunnels(zone, L):
    P = _snapped(zone, L)
    for i, (cx, cy, rx, ry, rot) in enumerate(LINKS):
        if i == 2:                       # the golem's link: its own floor is the slag golem's
            continue
        P("rf_shackle_frame", cx + rx * 0.9, cy, 3, solid="core")
        P("rf_ore_cart", cx - rx * 0.9, cy, 3, solid="core")
    P("rf_ore_cart", LINKS[2][0], LINKS[2][1] + LINKS[2][3], 3, solid="core")
    P("di_cage", 11, 49, 3, where=BLD, solid="core")
    P("den_dead_recruit", 10, 56, 2, solid="core")
    P("rf_tool_rack", 40, 40, 3, solid="core")
    P("di_slag_heap", 92, 30, 3, where=BLD, solid="core")
    P("di_brazier", 104, 80, 3, where=BLD, solid="core")
    P("bbc_warlock_desk", 112, 82, 3, solid="core")
    P("bbc_chains", 100, 88, 3, solid="core")
    return zone, L


# ============================================================================================ THE SEAM BELOW
LAKE = (64, 50)               # the lake of the Seam's fire the ring runs round
RING = (64, 50, 40, 30)       # the tube's loop (cx, cy, rx, ry)


def build_below():
    name = BELOW
    zone, L = _new(name)
    b = L.b
    cx, cy, rx, ry = RING
    # the spur in from the door, up to the ring's south side
    tube(b, [PORTALS[name][0], (64, 98), (64, cy + ry)], 4.0, 4.0, ph=0.3)
    # the ring itself: one lava tube all the way round
    _ring(b, cx, cy, rx, ry, 4.2, 0, 1.1)
    # the lake in the middle: walkable crust at its edge on the north side only, where Obsidion stands
    cavern(b, cx, cy, rx - 10, ry - 8, 0, 1.8)
    tube(b, [(cx, cy - ry), (cx, cy - ry + 16)], 3.6, 3.6, ph=2.1)
    # short tubes breaking outward: Lathoric's altar east, the wyrm's tube west, a dead end north-west
    cavern(b, cx + rx + 12, cy, 8, 7, 0, 2.6)
    tube(b, [(cx + rx, cy), (cx + rx + 6, cy)], 3.4, 3.4, ph=2.8)
    cavern(b, cx - rx - 10, cy + 10, 7, 6, 0, 3.0)
    tube(b, [(cx - rx, cy + 6), (cx - rx - 5, cy + 9)], 3.0, 3.0, ph=3.2)
    cavern(b, cx - 30, cy - ry - 6, 5, 4, 0, 3.5)
    tube(b, [(cx - 26, cy - ry + 4), (cx - 30, cy - ry - 4)], 2.6, 2.6, ph=3.7)
    # the lake: molten in the middle, a crust rim you can stand on
    pools = [(cx, cy + 2, rx - 14, ry - 11, 0.4)]
    POOLS[name][:] = pools
    _apply_pools(zone, pools, shallow_only=False)
    _place(zone, L, name, [(cx, cy - ry + 8, "Obsidion"),
                           (cx + rx + 12, cy, "Lathoric the Black"),
                           (cx - rx - 10, cy + 10, "Emberwyrm")],
           [(cx - 30, cy - ry - 6), (cx + rx + 16, cy + 4), (cx, cy + ry)],
           {"The Spur": (54, 78, 22, 32), "The Ring": (18, 14, 94, 72), "The Lake of Fire": (34, 28, 60, 44),
            "Lathoric's Altar": (106, 40, 24, 22), "The Wyrm's Tube": (8, 50, 26, 22)})
    return zone, L


def dress_below(zone, L):
    P = _snapped(zone, L)
    cx, cy, rx, ry = RING
    for a in (0, 45, 135, 180, 225, 270, 315):          # not at 90: the spur comes in there
        x = cx + (rx + 2) * math.cos(math.radians(a))
        y = cy + (ry + 2) * math.sin(math.radians(a))
        P("rf_lava_stalagmite", x, y, 3, solid="core")
    P("rf_sacrificial_altar", cx + rx + 14, cy - 3, 3, solid="core")
    P("ritual_brazier", cx + rx + 9, cy - 5, 3, where=SR, solid="core")
    P("ritual_brazier", cx + rx + 9, cy + 5, 3, where=SR, solid="core")
    P("rf_cult_banner", cx + rx + 18, cy, 4, solid="core")
    P("rf_obsidian_spikes", cx - rx - 13, cy + 6, 3, solid="core")
    P("bone_pile", cx - rx - 8, cy + 14, 2, where=SR, solid="core")
    P("rf_golem_husk", cx - 8, cy - ry + 6, 3, solid="core")
    P("rf_lava_fissure", cx + 8, cy - ry + 6, 3, solid="core")
    return zone, L


BUILD = {TUNNELS: (build_tunnels, dress_tunnels), BELOW: (build_below, dress_below)}


def build(name):
    zone, L = BUILD[name][0]()
    BUILD[name][1](zone, L)
    L.finish(list(PORTALS[name]) + list(BOSSES[name].values()) + CHESTS[name])
    return zone, L


def generate(name):
    zone, _L = build(name)
    register_baked(zone, BAKED[name])
    return zone


def build_tunnels_baked():
    return build(TUNNELS)


def build_below_baked():
    return build(BELOW)


if __name__ == "__main__":
    for n in CAVES:
        z, L = build(n)
        walk = sum(1 for y in range(z.height) for x in range(z.width) if z.is_walkable(x, y))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", BOSSES[n], "| skipped", L.skipped)
