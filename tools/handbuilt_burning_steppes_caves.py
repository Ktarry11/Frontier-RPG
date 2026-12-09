"""
Hand-built Burning Steppes caves (claude/badlands_gorge_steppes_brief.md). Caves, not dungeons: bosses pinned by the
map, trash rolled from the cave's own table (zone.fixed_spawns = False), no set packs. Blackrock Mountain stays a sealed
door (Kyle: "we set it up but no dungeon yet").

Kyle, 8 Dec 2026: "Dont make them bare bones", "still want quality". One cave on each of the Steppes' three maps, each
with real sections and more than one boss, in a shape not already in the game (the fan, the paw, the arch, the roots,
the shell, the web, the ladder, the grid, the switchback, the trident, the cell row, the hourglass, the fishbone, the
chain, the ring):

  THE DREADMAUL DEN   under Dreadmaul Rock in the East Steppes (168,20), 53-54. THE SPIRAL. The ogres dug down and round
                      and round, one long tunnel winding inward to the warlord's hall in the middle, with the odd
                      shortcut knocked through between turns where somebody got impatient. Three bosses: Old Spit, the
                      cook, on the first turn (optional); Stormcaller Mok'gash, who works the Altar, on the second
                      (optional); and Warlord Krull Dreadmaul at the centre.
  THE KURGAN          under the kurgan field in the West Steppes (22,124), 56-57. THE CROSS. A burial mound: a long
                      entrance passage, a square central tomb, and four chambers off it like the arms of a cross, each
                      a grave of its own. Three bosses: the Balbal Warden in the west chamber (optional), the Horse Queen
                      in the south chamber (optional), and Tarqitai, the Gilded Rider, in the central tomb.
  THE EMBER CLUTCH    under the brood's rise on the Scorch (176,18), 59-60. THE HONEYCOMB. Small round egg-chambers
                      packed together in the hot rock, each opening into its neighbours by a short throat, so there's no
                      one way through. Three bosses: Scaldmaw the Clutchkeeper (optional), the Ashwing Twins (optional),
                      and Vaelathra, Brood of the Scorch, in the hottest chamber at the back.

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

DEN, KURGAN, CLUTCH = "The Dreadmaul Den", "The Kurgan", "The Ember Clutch"
CAVES = (DEN, KURGAN, CLUTCH)
SLUG = {DEN: "dreadmaul_den", KURGAN: "kurgan", CLUTCH: "ember_clutch"}
BAKED = {n: f"assets/tiles/burning_steppes/baked_{SLUG[n]}" for n in CAVES}
PARENT = {DEN: "The East Steppes", KURGAN: "The West Steppes", CLUTCH: "The Scorch"}
DESC = {
    DEN: "The Dreadmaul ogres' den under their rock: one long tunnel winding round and round and down to the warlord's "
         "hall in the middle. It smells of smoke and old meat.",
    KURGAN: "A burial mound that came through with the steppe: a long passage in, a square tomb, and four graves off "
            "it like the arms of a cross. The dead in it are awake.",
    CLUTCH: "The black dragonflight's egg-chambers in the hot rock under the brood's rise, packed together like a "
            "honeycomb. The eggs are warm, and some of them are moving.",
}
SIZE = {DEN: (120, 110), KURGAN: (120, 110), CLUTCH: (130, 110)}
PORTALS = {DEN: [(60, 107)], KURGAN: [(60, 107)], CLUTCH: [(10, 100)]}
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



# ============================================================================================ THE DREADMAUL DEN
SPIRAL_C = (60, 52)


def _spiral_pts(cx, cy, r0, r1, turns, start_deg):
    pts, n = [], int(28 * turns)
    for i in range(n + 1):
        t = i / n
        r = r0 + (r1 - r0) * t
        a = math.radians(start_deg + 360 * turns * t)
        pts.append((cx + r * math.cos(a), cy + r * 0.82 * math.sin(a)))
    return pts


def build_den():
    name = DEN
    zone, L = _new(name)
    b = L.b
    cx, cy = SPIRAL_C
    # in from the mound: straight up to the outer turn
    tube(b, [PORTALS[name][0], (60, 100), (60, 92)], 4.0, 4.0, ph=0.2)
    # the spiral: from the outer turn (radius 46) round two and a half times to the hall (radius 10)
    pts = _spiral_pts(cx, cy, 48, 11, 2.5, 90)
    for i in range(0, len(pts) - 1, 4):                 # in short pieces so the tube breathes along its length
        tube(b, pts[i:i + 6] if len(pts[i:i + 6]) > 1 else pts[i:i + 2], 4.6, 4.2, ph=0.3 * i)
    # the warlord's hall in the middle
    cavern(b, cx, cy, 10, 8, 0, 1.4)
    # where somebody got impatient: two shortcuts knocked through between turns
    tube(b, [(cx + 30, cy + 6), (cx + 18, cy + 4)], 3.0, 3.0, ph=2.0)
    tube(b, [(cx - 22, cy - 22), (cx - 14, cy - 12)], 3.0, 3.0, ph=2.6)
    # the cook's pit on the first turn, the stormcaller's shelf on the second
    cavern(b, cx + 46, cy - 18, 7, 6, 0, 2.2)
    tube(b, [(cx + 27, cy - 22), (cx + 38, cy - 20), (cx + 44, cy - 18)], 3.4, 3.4, ph=2.4)
    cavern(b, cx - 30, cy + 4, 6, 5, 0, 3.1)
    POOLS[name][:] = []
    _place(zone, L, name, [(cx, cy, "Warlord Krull Dreadmaul"),
                           (cx + 46, cy - 18, "Old Spit"),
                           (cx - 30, cy + 4, "Stormcaller Mok'gash")],
           [(cx + 50, cy - 14), (cx - 34, cy + 8), (cx + 6, cy + 6)],
           {"The Mound Door": (48, 86, 24, 24), "The Outer Turn": (2, 2, 116, 92),
            "The Cook's Pit": (96, 24, 22, 20), "The Middle Turn": (20, 18, 80, 68),
            "The Storm Shelf": (20, 46, 20, 18), "The Warlord's Hall": (46, 40, 28, 24)})
    return zone, L


def dress_den(zone, L):
    P = _snapped(zone, L)
    cx, cy = SPIRAL_C
    P("dw_ogre_cookpot", cx + 46, cy - 22, 3, where="assets/tiles/deadwind/props/", solid="core")
    P("bone_pile", cx + 42, cy - 12, 2, where=SR, solid="core")
    P("ritual_brazier", cx - 34, cy + 2, 3, where=SR, solid="core")
    P("fe_ogre_skull_totem", cx - 26, cy + 8, 4, where="assets/tiles/feralas/props/", solid="core")
    P("dw_ogre_banner", cx - 6, cy - 6, 4, where="assets/tiles/deadwind/props/", solid="core")
    P("dw_ogre_banner", cx + 6, cy - 6, 4, where="assets/tiles/deadwind/props/", solid="core")
    P("bone_pile", cx + 8, cy + 6, 2, where=SR, solid="core")
    for (x, y) in _spiral_pts(cx, cy, 44, 20, 1.5, 120)[::14]:
        P("rf_tool_rack", x, y, 3, solid="core")
    return zone, L


# ============================================================================================ THE KURGAN
TOMB = (60, 46)


def build_kurgan():
    name = KURGAN
    zone, L = _new(name)
    b = L.b
    cx, cy = TOMB
    # the dromos: the long straight passage in from the door
    tube(b, [PORTALS[name][0], (60, 90), (60, 74), (60, cy + 12)], 4.2, 4.0, ph=0.2)
    # the square central tomb (a cavern with a flattened edge)
    cavern(b, cx, cy, 12, 10, 0, 0.4)
    cavern(b, cx, cy, 10, 10, 45, 1.0)
    # the four arms of the cross, each a grave
    for (dx, dy, ph) in ((0, -1, 1.6), (-1, 0, 2.2), (1, 0, 2.8)):
        ex, ey = cx + dx * 34, cy + dy * 30
        tube(b, [(cx + dx * 10, cy + dy * 9), (ex - dx * 8, ey - dy * 6)], 3.6, 3.4, ph=ph)
        cavern(b, ex, ey, 9, 7, 0, ph + 0.5)
    # the south arm sits either side of the dromos: two small graves off it
    for sx, ph in ((-1, 3.4), (1, 3.9)):
        tube(b, [(60, 74), (60 + sx * 18, 78)], 3.2, 3.2, ph=ph)
        cavern(b, 60 + sx * 26, 80, 8, 6, 0, ph + 0.3)
    POOLS[name][:] = []
    _place(zone, L, name, [(cx, cy, "Tarqitai, the Gilded Rider"),
                           (cx - 34, cy, "The Balbal Warden"),
                           (60 + 26, 80, "The Horse Queen")],
           [(cx, cy - 30), (cx + 34, cy), (60 - 26, 80)],
           {"The Dromos": (50, 60, 20, 50), "The Central Tomb": (44, 32, 32, 28), "The North Grave": (48, 6, 24, 20),
            "The West Grave": (12, 36, 24, 20), "The East Grave": (84, 36, 24, 20),
            "The Horse Grave": (74, 70, 26, 20), "The Child's Grave": (20, 70, 26, 20)})
    return zone, L


def dress_kurgan(zone, L):
    P = _snapped(zone, L)
    cx, cy = TOMB
    MUL = "assets/tiles/mulgore/props/"
    DW = "assets/tiles/deadwind/props/"
    P("mu_rr_standing_stone", cx - 40, cy - 4, 4, where=MUL, solid="core")
    P("mu_rr_standing_stone", cx - 40, cy + 4, 4, where=MUL, solid="core")
    P("dw_horse_skeleton", 60 + 22, 84, 3, where=DW, solid="core")
    P("dw_horse_skeleton", 60 + 30, 76, 3, where=DW, solid="core")
    P("dw_graves", cx, cy - 30, 3, where=DW, solid="core")
    P("dw_graves", 60 - 26, 82, 3, where=DW, solid="core")
    P("bone_pile", cx + 36, cy + 3, 2, where=SR, solid="core")
    P("ritual_brazier", cx - 6, cy - 6, 3, where=SR, solid="core")
    P("ritual_brazier", cx + 6, cy - 6, 3, where=SR, solid="core")
    return zone, L


# ============================================================================================ THE EMBER CLUTCH
#: the cells of the honeycomb, from the door: (cx, cy, r)
CELLS = [(18, 92, 8), (34, 80, 8), (20, 70, 7), (50, 92, 7), (52, 68, 8), (36, 56, 8), (70, 80, 8), (70, 56, 7),
         (54, 44, 7), (88, 68, 8), (86, 44, 8), (70, 32, 7), (104, 52, 8), (102, 30, 8), (116, 40, 7), (88, 20, 7)]


def build_clutch():
    name = CLUTCH
    zone, L = _new(name)
    b = L.b
    tube(b, [PORTALS[name][0], (14, 96)], 3.6, 3.6, ph=0.2)
    for i, (x, y, r) in enumerate(CELLS):
        cavern(b, x, y, r, r * 0.85, (i * 37) % 90, 0.4 * i)
    # throats between neighbouring cells (closer than 23 tiles)
    for i, (x1, y1, r1) in enumerate(CELLS):
        for (x2, y2, r2) in CELLS[i + 1:]:
            if (x1 - x2) ** 2 + (y1 - y2) ** 2 < 23 ** 2:
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                tube(b, [((x1 + mx) / 2, (y1 + my) / 2), ((x2 + mx) / 2, (y2 + my) / 2)], 3.0, 3.0, ph=x1 * 0.1)
    POOLS[name][:] = [(102, 30, 4, 3, 0.4), (36, 56, 3, 2, 1.0), (70, 80, 3, 2, 2.0)]
    _apply_pools(zone, POOLS[name], shallow_only=False)
    _place(zone, L, name, [(102, 34, "Vaelathra, Brood of the Scorch"),
                           (52, 68, "Scaldmaw the Clutchkeeper"),
                           (86, 44, "The Ashwing Twins")],
           [(20, 70), (116, 40), (54, 44)],
           {"The Throat": (2, 84, 28, 24), "The Cold Cells": (8, 60, 50, 46), "The Warm Cells": (40, 36, 46, 56),
            "The Hot Cells": (76, 10, 52, 70), "The Brood Chamber": (92, 18, 24, 24)})
    return zone, L


def dress_clutch(zone, L):
    P = _snapped(zone, L)
    DW = "assets/tiles/deadwind/props/"
    for i, (x, y, r) in enumerate(CELLS):
        if i in (4, 10, 13):                                # the bosses' cells keep their floor
            continue
        if i % 2 == 0:
            P("dw_egg_sacs", x + r * 0.4, y - r * 0.3, 3, where=DW, solid="core")
        else:
            P("rf_lava_stalagmite", x - r * 0.5, y + r * 0.2, 3, solid="core")
    P("dw_bone_nest", 98, 26, 3, where=DW, solid="core")
    P("bone_pile", 110, 36, 2, where=SR, solid="core")
    P("rf_obsidian_spikes", 116, 44, 3, solid="core")
    return zone, L


BUILD = {DEN: (build_den, dress_den), KURGAN: (build_kurgan, dress_kurgan), CLUTCH: (build_clutch, dress_clutch)}


def build(name):
    zone, L = BUILD[name][0]()
    BUILD[name][1](zone, L)
    L.finish(list(PORTALS[name]) + list(BOSSES[name].values()) + CHESTS[name])
    return zone, L


def generate(name):
    zone, _L = build(name)
    register_baked(zone, BAKED[name])
    return zone


def build_den_baked():
    return build(DEN)


def build_kurgan_baked():
    return build(KURGAN)


def build_clutch_baked():
    return build(CLUTCH)


if __name__ == "__main__":
    for n in CAVES:
        z, L = build(n)
        walk = sum(1 for y in range(z.height) for x in range(z.width) if z.is_walkable(x, y))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", BOSSES[n], "| skipped", L.skipped)
