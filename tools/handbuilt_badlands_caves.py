"""
Hand-built Badlands caves (claude/badlands_gorge_steppes_brief.md, "One cave per half"). Caves, not dungeons: bosses
pinned by the map, trash rolled from the cave's own table (zone.fixed_spawns = False), no set packs. Uldaman, the
dungeon, is its own module.

Kyle, 8 Dec 2026: "even if we go through these areas quick, we can still get some caves or even a dungeon if needed.
Dont make them bare bones", and "still want quality". One cave on each half, each with real sections and more than one
boss, in a shape not already in the game (the fan, the paw, the arch, the roots, the shell, the web, the ladder, the
grid, the switchback, the trident, the cell row):

  DUSTBELCH GROTTO  under the ogre mounds in Badlands North (176,24), 39-41. THE HOURGLASS. The ogres dug two great
                    hollows one under the other and joined them with a single narrow neck. The upper bulb is the
                    Feasting Hall, all fire pits and bones, with the larders dug off its rim. Through the neck, the lower
                    bulb is the Brawl Pit, sunk in the middle, with a ring gallery running right round its rim where the
                    crowd stands. Behind the pit, a short tunnel goes up to the chieftains' den. Three bosses: Gorlash the
                    Glutton in the hall (optional), Brawlmaster Urg in the pit, and Krog and Vagga, the two heads of the
                    Dustbelch chieftain, in the den.
  THE BONE HOLLOW   under the dragon bones in the Scar, Badlands South (172,16), 45-47. THE FISHBONE. The black
                    dragonflight's cult dug in along a buried dragon's spine: one long curving passage down the
                    backbone, with short rib chambers off it in pairs, left and right. Halfway down, the rock is cracked
                    open into the Heart Cavity below, where the cult keeps its fire. The spine ends in the Skull, a domed
                    chamber inside the dragon's own skull. Three bosses: Cinderwing in the last rib (optional),
                    Flamecaller Ozrath in the Heart Cavity (optional), and Ashvex, Brood of the Scar, in the Skull.

Every way in and out is a portal; you arrive two tiles inside it.
"""
import math

from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube

DP = "assets/tiles/dungeon_props/"
SN = "assets/tiles/southern_needles/props/"
DW = "assets/tiles/deadwind/props/"
FE = "assets/tiles/feralas/props/"
SR = "assets/tiles/skull_rock/props/"
BLD = "assets/buildings/"

GROTTO, HOLLOW = "Dustbelch Grotto", "The Bone Hollow"
CAVES = (GROTTO, HOLLOW)
SLUG = {GROTTO: "dustbelch_grotto", HOLLOW: "bone_hollow"}
BAKED = {n: f"assets/tiles/badlands/baked_{SLUG[n]}" for n in CAVES}
PARENT = {GROTTO: "Badlands North", HOLLOW: "Badlands South"}
DESC = {
    GROTTO: "The ogres' warren under the Dustbelch mounds: a feasting hall on top, a brawling pit underneath, and one "
            "tight neck of rock between them that every ogre has to squeeze through.",
    HOLLOW: "A black dragonflight cult dug into the rock along a buried dragon's spine. The ribs are rooms, and the "
            "skull is the cult's temple. Something down here still breathes fire.",
}
SIZE = {GROTTO: (100, 110), HOLLOW: (130, 96)}
PORTALS = {GROTTO: [(50, 107)], HOLLOW: [(4, 20)]}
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


# ============================================================================================ DUSTBELCH GROTTO
#: the hourglass stands upright: in at the bottom, the brawl pit is the lower bulb, the feasting hall the upper one
PIT = (50, 70)           # the Brawl Pit's middle (the lower bulb)
NECK = (50, 48)          # the neck between the bulbs
HALL = (50, 26)          # the Feasting Hall (the upper bulb)
DEN = (84, 84)           # the chieftains' den, up a tunnel behind the pit
LARDERS = [(24, 16), (76, 14), (20, 34)]     # dug off the hall's rim


def build_grotto():
    name = GROTTO
    zone, L = _new(name)
    b = L.b
    # in from the mound: a short dug tunnel up into the bottom of the lower bulb
    tube(b, [PORTALS[name][0], (50, 100), (49, 92), (50, 86)], 4.0, 4.6, ph=0.3)
    # the lower bulb: the ring gallery (the bulb's outer edge) round a sunk pit in the middle
    cavern(b, PIT[0], PIT[1], 22, 16, 0, 0.7)
    # the neck: one narrow squeeze, three wide
    tube(b, [(PIT[0], PIT[1] - 14), NECK, (HALL[0], HALL[1] + 14)], 3.0, 3.0, ph=1.1)
    # the upper bulb: the feasting hall, as wide as the pit's bulb
    cavern(b, HALL[0], HALL[1], 22, 14, 0, 1.6)
    # the larders off the hall's rim
    for i, (lx, ly) in enumerate(LARDERS):
        cavern(b, lx, ly, 6, 4.5, 15 * i, 2.0 + i)
        tube(b, [(lx, ly), (HALL[0] + (lx - HALL[0]) * 0.55, HALL[1] + (ly - HALL[1]) * 0.55)], 3.0, 3.0,
             ph=2.4 + i)
    # behind the pit, a tunnel climbs east and up to the chieftains' den
    tube(b, [(PIT[0] + 20, PIT[1] + 4), (76, 78), DEN], 3.6, 3.6, ph=2.9)
    cavern(b, DEN[0], DEN[1], 10, 8, 10, 3.3)
    # the pit itself: the floor drops into a ring of standing ogre-muck in the middle, which you wade
    pools = [(PIT[0], PIT[1] + 1, 7.0, 4.6, 0.4)]
    POOLS[name][:] = pools
    _apply_pools(zone, pools, shallow_only=True)
    _place(zone, L, name, [(DEN[0], DEN[1] - 3, "Krog and Vagga, the Two Heads"),
                           (PIT[0], PIT[1] - 6, "Brawlmaster Urg"),
                           (HALL[0], HALL[1] - 7, "Gorlash the Glutton")],
           [(LARDERS[1][0], LARDERS[1][1]), (DEN[0] + 6, DEN[1] + 4), (PIT[0] - 18, PIT[1] + 6)],
           {"The Mound Tunnel": (40, 84, 20, 26), "The Brawl Pit": (26, 52, 48, 34),
            "The Neck": (42, 38, 16, 16), "The Feasting Hall": (26, 10, 48, 30),
            "The Larders": (12, 6, 76, 34), "The Chieftains' Den": (70, 72, 28, 24)})
    return zone, L


def dress_grotto(zone, L):
    P = _snapped(zone, L)
    # the tunnel in: ogre totems at the foot of the climb
    P("fe_ogre_skull_totem", 46, 94, 4, where=FE, solid="core")
    P("dw_bone_heap", 54, 88, 3, where=DW, solid="core")
    # the brawl pit: the crowd's ring, banners and a cookpot, weapon racks where the fighters wait
    P("dw_ogre_banner", PIT[0] - 18, PIT[1] - 6, 4, where=DW, solid="core")
    P("dw_ogre_banner", PIT[0] + 18, PIT[1] - 6, 4, where=DW, solid="core")
    P("bbc_weapon_rack", PIT[0] - 19, PIT[1] + 2, 3, solid="core")
    P("dw_ogre_cookpot", PIT[0] + 15, PIT[1] + 9, 3, where=DW, solid="core")
    P("skull_pile", PIT[0] + 6, PIT[1] + 12, 2, solid="core")
    # the neck: stalagmites pinching it
    P("den_stalagmite_pair", NECK[0] - 4, NECK[1], 4, solid="core")
    # the feasting hall: fire pits, carcasses, bones everywhere
    P("vot_fire_pit", HALL[0] - 10, HALL[1] + 2, 2, solid="core")
    P("vot_fire_pit", HALL[0] + 10, HALL[1] + 2, 2, solid="core")
    P("fz_carcass_heap", HALL[0] - 4, HALL[1] + 7, 3, solid="core")
    P("dw_bone_heap", HALL[0] + 15, HALL[1] - 6, 3, where=DW, solid="core")
    P("dw_ogre_cookpot", HALL[0] + 4, HALL[1] - 2, 3, where=DW, solid="core")
    # the larders: hanging meat, stolen crates, a kodo carcass
    P("vot_hide_rack", LARDERS[0][0], LARDERS[0][1] - 2, 3, solid="core")
    P("rf_supply_crates", LARDERS[1][0] - 3, LARDERS[1][1] + 1, 3, solid="core")
    P("mu_kodo_ribcage", LARDERS[2][0], LARDERS[2][1], 3, where="assets/tiles/mulgore/props/", solid="core")
    # the chieftains' den: a throne for two, the trophies
    P("bbc_throne", DEN[0], DEN[1] - 6, 4, solid="core")
    P("fe_ogre_skull_totem", DEN[0] - 7, DEN[1] - 3, 4, where=FE, solid="core")
    P("bbc_skull_pile", DEN[0] + 6, DEN[1] - 2, 2, solid="core")
    return zone, L


# ============================================================================================ THE BONE HOLLOW
#: the spine runs east from the door, curving gently; ribs hang off it in pairs
def _spine(t):
    """The backbone's line, t in 0..1, from the door to the skull."""
    x = 14 + t * 88
    y = 30 + 12 * math.sin(t * math.pi * 1.1)
    return (x, y)


SPINE = [_spine(i / 10) for i in range(11)]
RIB_T = [0.18, 0.36, 0.72, 0.88]          # where along the spine each rib pair hangs (the heart crack is at 0.54)
HEART = (64, 74)                         # the Heart Cavity, below the crack
SKULL = (112, 36)


def build_hollow():
    name = HOLLOW
    zone, L = _new(name)
    b = L.b
    tube(b, [PORTALS[name][0], (10, 22), SPINE[0]], 3.8, 3.8, ph=0.2)
    # the spine: one long curving passage
    tube(b, SPINE, 4.6, 4.2, ph=0.8)
    # the ribs: a short chamber left (north) and right (south) at each station
    ribs = []
    for i, t in enumerate(RIB_T):
        sx, sy = _spine(t)
        for side in (-1, 1):
            rx, ry = sx + 3 * side, sy + 15 * side
            tube(b, [(sx, sy), (rx, ry)], 2.8, 2.8, ph=1.3 + i + side * 0.2)
            cavern(b, rx, ry, 6, 4.2, 20 * side, 1.7 + i + side)
            ribs.append((rx, ry))
    # the crack down to the heart cavity
    cx, cy = _spine(0.54)
    tube(b, [(cx, cy), (cx + 2, cy + 18), (HEART[0], HEART[1] - 8)], 3.4, 3.8, ph=2.7)
    cavern(b, HEART[0], HEART[1], 15, 10, 0, 3.0)
    # the skull: a domed chamber at the spine's end
    cavern(b, SKULL[0], SKULL[1], 13, 13, 0, 3.5)
    # the heart cavity's fire: a ring of lava round the cult's altar
    pools = []
    POOLS[name][:] = pools
    _place(zone, L, name, [(SKULL[0] + 4, SKULL[1], "Ashvex, Brood of the Scar"),
                           (HEART[0], HEART[1] - 2, "Flamecaller Ozrath"),
                           (ribs[-2][0], ribs[-2][1], "Cinderwing")],
           [(ribs[0][0], ribs[0][1]), (HEART[0] + 11, HEART[1] + 4), (ribs[5][0], ribs[5][1])],
           {"The Spine": (8, 14, 100, 34), "The Ribs": (8, 0, 104, 64), "The Heart Cavity": (46, 54, 36, 34),
            "The Skull": (96, 20, 34, 34)})
    RIBS[:] = ribs
    return zone, L


RIBS = []


def dress_hollow(zone, L):
    P = _snapped(zone, L)
    # the spine: the dragon's own vertebrae showing through the walls
    for i, t in enumerate((0.1, 0.3, 0.46, 0.64, 0.8)):
        x, y = _spine(t)
        P("fz_rib_arch", x, y - 3 if i % 2 else y + 3, 4, solid="core")
    P("rf_cult_banner", 20, 26, 4, solid="core")
    # the ribs: the cult's cells, eggs in one, bones in another, supplies
    P("den_egg_cluster", RIBS[1][0], RIBS[1][1], 3, solid="core")
    P("bbc_skull_pile", RIBS[2][0], RIBS[2][1], 2, solid="core")
    P("rf_supply_crates", RIBS[3][0], RIBS[3][1], 3, solid="core")
    P("den_eggshell_pile", RIBS[4][0], RIBS[4][1], 2, solid="core")
    P("bone_pile", RIBS[7][0], RIBS[7][1], 3, where=SR, solid="core")
    # the heart cavity: the cult's fire and altar
    P("rf_cult_circle", HEART[0], HEART[1] + 3, 3, solid="core")
    P("rf_lava_pool", HEART[0] - 9, HEART[1] + 1, 3, solid="core")
    P("rf_lava_pool", HEART[0] + 9, HEART[1] + 1, 3, solid="core")
    P("rf_brazier", HEART[0] - 5, HEART[1] - 7, 3, solid="core")
    P("rf_brazier", HEART[0] + 5, HEART[1] - 7, 3, solid="core")
    P("rf_obsidian_spikes", HEART[0] + 12, HEART[1] - 4, 3, solid="core")
    # the skull: the dome, the eye sockets' light, the brood's nest
    P("den_nest_mound", SKULL[0] + 6, SKULL[1] + 6, 3, solid="core")
    P("rf_sacrificial_altar", SKULL[0] - 6, SKULL[1], 3, solid="core")
    P("rf_obsidian_spikes", SKULL[0] + 2, SKULL[1] - 10, 3, solid="core")
    P("fz_bone_altar", SKULL[0] - 3, SKULL[1] + 9, 3, solid="core")
    return zone, L


BUILD = {GROTTO: (build_grotto, dress_grotto), HOLLOW: (build_hollow, dress_hollow)}


def build(name):
    zone, L = BUILD[name][0]()
    BUILD[name][1](zone, L)
    L.finish(list(PORTALS[name]) + list(BOSSES[name].values()) + CHESTS[name])
    return zone, L


def generate(name):
    zone, _L = build(name)
    register_baked(zone, BAKED[name])
    return zone


def build_grotto_baked():
    return build(GROTTO)


def build_hollow_baked():
    return build(HOLLOW)


if __name__ == "__main__":
    for n in CAVES:
        z, L = build(n)
        walk = sum(1 for y in range(z.height) for x in range(z.width) if z.is_walkable(x, y))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", BOSSES[n], "| skipped", L.skipped)
