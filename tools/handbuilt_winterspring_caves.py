"""
Hand-built Winterspring's three caves (docs/winterspring_brief.md, "Caves"). Caves, not dungeons: bosses pinned by the
map, trash rolled from the cave's own table (zone.fixed_spawns = False), no set packs.

Kyle, 4 Dec 2026: "About 1 cave per east, west, and 2 in the north", then "Have the northern cave have 2 entrances to
one large cave system". So one in West, one in East, and one big two-door system in North. None of the shapes is a
string of round rooms (Kyle: "You default to blobs"), and none repeats one already in the game (the roots, the shell,
the web, the ladder, the grid, the switchback):

  THE FROSTFIRE GROTTO   under Frostfire Hot Springs, Winterspring West (130,152), 55-57. THE FAN. The hot vent
                         sits at the top of the cave, and five steaming basins fan out below it on an arc, each joined
                         to the vent by its own channel and to its neighbours along the rim. You come in at the middle
                         of the arc. The first Winterfall to go bad holed up here in the warmth: Ragepaw holds the vent,
                         and the spring itself (optional) has woken up angry in the farthest basin.
  THE ICE THISTLE CAVES  under the Ice Thistle Hills, Winterspring East (170,140), 56-58. THE PAW. The yetis' cave is
                         shaped like the print of a yeti's foot: a heel tunnel in from the door, the great pad of the
                         palm, four toes arcing above it, and a claw pocket off the tip of every toe. Matriarch Icemaw
                         dens in the biggest toe; Old Shatterhide (optional) keeps to the farthest one.
  THE WINTERFALL DEEPS   under Winterspring North, two doors (44,148) and (156,148), 58-60. THE ARCH. From each door
                         an earthen den tunnel climbs, burrows chambered off it on both sides, and the two meet at the
                         top in the Rot Hollow. Beyond the hollow a narrowing throat runs north into the glacier and
                         opens into the Ice Cavern. Sections, not one open space: the West Dens, the East Dens, the Rot
                         Hollow, the Throat and the Ice Cavern. Come in one door and out the other. One cave for
                         two doors, so it carries five bosses (Kyle, 4 Dec 2026: "make it have a few boss spawns"):
                         Den-Warden Ursok and the Thaw-Mother in the big burrows up either side (both optional),
                         Grumbar in the Rot Hollow, Rimecaller Vosh in the Throat, High Chieftain Snowmaw in the ice.

Every way in and out is a portal; you arrive two tiles inside it.
"""
import math

from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube

DP = "assets/tiles/dungeon_props/"
UD = "assets/tiles/underdark/props/"
PS = "assets/tiles/plaguelands_secrets/props/"
FW = "assets/tiles/felwood/props/"
ST = "assets/tiles/stonetalon/props/"
BLD = "assets/buildings/"

GROTTO, THISTLE, DEEPS = "The Frostfire Grotto", "The Ice Thistle Caves", "The Winterfall Deeps"
CAVES = (GROTTO, THISTLE, DEEPS)
SLUG = {GROTTO: "frostfire_grotto", THISTLE: "ice_thistle_caves", DEEPS: "winterfall_deeps"}
BAKED = {n: f"assets/tiles/winterspring/baked_{SLUG[n]}" for n in CAVES}
#: the open map each door is on (the Deeps' two doors are both on Winterspring North)
PARENT = {GROTTO: "Winterspring West", THISTLE: "Winterspring East", DEEPS: "Winterspring North"}
DESC = {
    GROTTO: "Steam caves under the hot springs, warm and dripping in the middle of the snow. Five basins fan out "
            "below the vent, and the first Winterfall to go bad have holed up in the warmth.",
    THISTLE: "The yetis' cave under the Ice Thistle Hills, shaped like the print of a great foot: the pad of the "
             "palm, four toes, and a claw pocket off every one.",
    DEEPS: "The Winterfall's deep dens, where the rot started. Two den tunnels climb from two doors and meet in the "
           "Rot Hollow; beyond it a throat runs into the glacier.",
}
SIZE = {GROTTO: (100, 90), THISTLE: (100, 96), DEEPS: (160, 112)}
#: every door; the first is where the layout's flood fill starts
PORTALS = {GROTTO: [(50, 87)], THISTLE: [(50, 93)], DEEPS: [(22, 109), (138, 109)]}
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
    return zone, CaveLayout(zone, (px, py - 2))


def _place(zone, L, name, bosses, chests, rooms):
    for (px, py) in PORTALS[name]:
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


# ============================================================================================ THE FROSTFIRE GROTTO
VENT = (50, 16)
#: the five basins on the arc below the vent, west to east; the middle one is where you come in
BASINS = [(14, 52), (30, 66), (50, 72), (70, 66), (86, 52)]
SPRING_BASIN = BASINS[0]          # the farthest, up the west end of the arc


def build_grotto():
    name = GROTTO
    zone, L = _new(name)
    b = L.b
    cavern(b, VENT[0], VENT[1], 13, 9, 0, 0.4)
    # in from the door to the middle basin
    tube(b, [PORTALS[name][0], (50, 80), BASINS[2]], 5.0, 5.6, ph=0.3)
    pools = []
    for i, (bx, by) in enumerate(BASINS):
        cavern(b, bx, by, 9.5 if i != 0 else 11, 6.5 if i != 0 else 8, 0, 0.7 + i)
        # its own channel up to the vent: the spokes of the fan
        mx, my = (bx + VENT[0]) / 2, (by + VENT[1]) / 2 + 4
        tube(b, [(bx, by - 4), (mx, my), (VENT[0] + (bx - VENT[0]) * 0.25, VENT[1] + 6)], 3.6, 3.2, ph=1.3 + i)
        # the steaming pool in every basin, on its lower side
        pools.append((bx, by + 2.5, 4.2, 2.4, 0.4 + i))
    # the rim walk joining neighbouring basins along the arc
    for a, c in zip(BASINS, BASINS[1:]):
        tube(b, [a, ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2 + 3), c], 3.4, 3.4, ph=2.1)
    pools.append((VENT[0], VENT[1] - 3, 4.5, 2.6, 2.6))          # the vent's own boiling pool
    POOLS[name][:] = pools
    _apply_pools(zone, pools, shallow_only=True)
    _place(zone, L, name, [(VENT[0], VENT[1] + 3, "Ragepaw the Steam-Mad"),
                           (SPRING_BASIN[0], SPRING_BASIN[1] - 3, "The Scalding Spring")],
           [(30, 62), (86, 48), (62, 14)],
           {"The Vent": (34, 4, 32, 24), "The Spokes": (14, 22, 72, 30),
            "The Western Basins": (2, 42, 40, 34), "The Middle Basin": (38, 62, 24, 28),
            "The Eastern Basins": (58, 42, 40, 34), "The Scalding Basin": (2, 42, 24, 22)})
    return zone, L


def dress_grotto(zone, L):
    P = _snapped(zone, L)
    vx, vy = VENT
    P("st_fumarole", vx - 8, vy - 2, 5, where=ST, solid="core")
    P("st_fumarole", vx + 8, vy - 2, 5, where=ST, solid="core")
    P("fr_corrupt_totem", vx - 5, vy + 5, 4, solid="core")
    P("fr_corrupt_totem", vx + 5, vy + 5, 4, solid="core")
    P("den_nest_mound", vx + 9, vy + 4, 3, solid="core")
    P("fr_fel_mushrooms", vx - 10, vy + 4, 3, solid="core")
    for i, (bx, by) in enumerate(BASINS):
        P(("rf_steam_vent", "den_glow_mushrooms", "rf_steam_vent", "den_leg_bones", "rf_steam_vent")[i],
          bx + (5 if i % 2 else -5), by - 2, 3, solid="core")
    P("st_steam_vents", 30, 70, 4, where=ST, solid="core")
    P("st_steam_vents", 70, 70, 4, where=ST, solid="core")
    P("den_nest_mound", 74, 60, 3, solid="core")
    P("tm_smoke_pot", 26, 60, 3, where=BLD, solid="core")
    return zone, L


# ============================================================================================ THE ICE THISTLE CAVES
PALM = (50, 60)
#: the four toes on an arc above the palm, west to east, and each one's claw pocket further out
TOES = [(24, 40), (41, 31), (60, 31), (77, 40)]
CLAWS = [(12, 30), (36, 15), (65, 15), (89, 30)]
BIG_TOE, FAR_TOE = TOES[2], TOES[0]


def build_thistle():
    name = THISTLE
    zone, L = _new(name)
    b = L.b
    # the heel: in from the door, the pad of the palm
    tube(b, [PORTALS[name][0], (50, 84), (50, 74)], 5.2, 6.0, ph=0.5)
    cavern(b, PALM[0], PALM[1], 19, 13, 0, 0.9)
    for i, ((tx, ty), (cx, cy)) in enumerate(zip(TOES, CLAWS)):
        big = (tx, ty) == BIG_TOE
        # the short gap between the pad and the toe
        tube(b, [(PALM[0] + (tx - PALM[0]) * 0.5, PALM[1] - 6), (tx, ty + 5)], 4.4, 4.0, ph=1.2 + i)
        cavern(b, tx, ty, 9.5 if big else 8, 8 if big else 6.8, 0, 1.4 + i)
        # the claw pocket off the toe's tip
        tube(b, [(tx, ty - 4), (cx, cy + 2)], 2.8, 2.4, ph=2.3 + i)
        cavern(b, cx, cy, 3.6, 3.0, 0, 2.6 + i)
    # a frozen melt pool in the middle of the pad
    POOLS[name][:] = [(PALM[0], PALM[1] + 2, 5.5, 3.0, 1.1)]
    _apply_pools(zone, POOLS[name], shallow_only=True)
    _place(zone, L, name, [(BIG_TOE[0], BIG_TOE[1] - 2, "Matriarch Icemaw"),
                           (FAR_TOE[0], FAR_TOE[1] - 2, "Old Shatterhide")],
           [CLAWS[1], CLAWS[3], (66, 66)],
           {"The Heel": (40, 72, 20, 24), "The Pad": (28, 46, 44, 28), "The Toes": (12, 22, 76, 26),
            "Icemaw's Den": (50, 22, 20, 18), "Shatterhide's Toe": (14, 32, 20, 16),
            "The Claws": (4, 8, 92, 16)})
    return zone, L


def dress_thistle(zone, L):
    P = _snapped(zone, L)
    px, py = PALM
    P("ud_ice_stalagmites", px - 14, py - 4, 5, where=UD, solid="core")
    P("ud_ice_stalagmites", px + 14, py - 4, 5, where=UD, solid="core")
    P("ps_bone_heap_snow", px - 8, py + 6, 3, where=PS, solid="core")
    P("ps_bone_heap_snow", px + 9, py + 7, 3, where=PS, solid="core")
    P("ps_painted_cave", px, py - 10, 4, where=PS, solid="core")
    P("ps_ice_boulder_frozen", 47, 78, 4, where=PS, solid="core")
    P("ps_mammoth_skull", BIG_TOE[0] + 5, BIG_TOE[1] - 4, 4, where=PS, solid="core")
    P("den_nest_mound", BIG_TOE[0] - 5, BIG_TOE[1] + 2, 3, solid="core")
    P("den_nest_mound", FAR_TOE[0] + 4, FAR_TOE[1] + 2, 3, solid="core")
    P("den_leg_bones", 41, 33, 3, solid="core")
    P("den_leg_bones", 77, 43, 3, solid="core")
    P("fz_crystal_pillar", 34, 58, 4, solid="core")
    P("ud_frozen_crate", 63, 18, 2, where=UD, solid="core")
    return zone, L


# ============================================================================================ THE WINTERFALL DEEPS
#: each den tunnel's line, from its door up to the Rot Hollow
WEST_TUNNEL = [(22, 109), (24, 96), (30, 82), (40, 68), (56, 58), (70, 52)]
EAST_TUNNEL = [(138, 109), (136, 96), (130, 82), (120, 68), (104, 58), (90, 52)]
HOLLOW = (80, 50)
#: the burrows chambered off each tunnel: (where on the tunnel, the burrow's end)
WEST_BURROWS = [((24, 96), (8, 90)), ((30, 82), (44, 88)), ((40, 68), (24, 60)), ((56, 58), (54, 72))]
EAST_BURROWS = [((136, 96), (152, 90)), ((130, 82), (116, 88)), ((120, 68), (136, 60)), ((104, 58), (106, 72))]
THROAT = [(80, 42), (78, 32), (82, 24), (80, 18)]
ICE = (80, 12)
THAW_DEN = EAST_BURROWS[2][1]       # the optional bear's den, up the east side
WARDEN_DEN = WEST_BURROWS[2][1]     # the den-warden's burrow, up the west side (its mirror)


def build_deeps():
    name = DEEPS
    zone, L = _new(name)
    b = L.b
    tube(b, WEST_TUNNEL, 5.0, 4.4, ph=0.4)
    tube(b, EAST_TUNNEL, 5.0, 4.4, ph=1.4)
    for i, (start, end) in enumerate(WEST_BURROWS + EAST_BURROWS):
        tube(b, [start, end], 3.2, 3.0, ph=0.9 + i)
        big = end in (THAW_DEN, WARDEN_DEN)
        cavern(b, end[0], end[1], 6.5 if big else 4.6, 5.2 if big else 3.8, 20 * (i % 3), 1.1 + i)
    cavern(b, HOLLOW[0], HOLLOW[1], 13, 9, 0, 2.2)
    tube(b, THROAT, 3.8, 3.2, ph=2.8)
    cavern(b, ICE[0], ICE[1], 18, 8, 0, 3.1)
    pools = [(HOLLOW[0], HOLLOW[1] + 3, 5.0, 2.8, 0.6),       # the rot pooled in the hollow's floor
             (ICE[0] - 9, ICE[1] + 2, 4.0, 2.2, 1.7), (ICE[0] + 10, ICE[1] + 1, 3.6, 2.0, 2.4)]   # melt in the ice
    POOLS[name][:] = pools
    _apply_pools(zone, pools, shallow_only=True)
    _place(zone, L, name, [(ICE[0], ICE[1] - 3, "High Chieftain Snowmaw"),
                           (HOLLOW[0], HOLLOW[1] - 5, "Grumbar the Rot-Speaker"),
                           (THAW_DEN[0], THAW_DEN[1] - 1, "The Thaw-Mother"),
                           (WARDEN_DEN[0], WARDEN_DEN[1] - 1, "Den-Warden Ursok"),
                           (THROAT[2][0], THROAT[2][1], "Rimecaller Vosh")],
           [(8, 90), (152, 90), (ICE[0] + 14, ICE[1] - 2)],
           {"The West Dens": (0, 52, 66, 60), "The East Dens": (94, 52, 66, 60),
            "The Rot Hollow": (62, 38, 36, 24), "The Throat": (70, 18, 20, 22),
            "The Ice Cavern": (58, 0, 44, 22), "The Thaw-Mother's Den": (128, 52, 18, 16),
            "The Warden's Burrow": (14, 52, 18, 16)})
    return zone, L


def dress_deeps(zone, L):
    P = _snapped(zone, L)
    hx, hy = HOLLOW
    P("fr_corrupt_totem", hx - 8, hy - 3, 4, solid="core")
    P("fr_corrupt_totem", hx + 8, hy - 3, 4, solid="core")
    P("fw_fel_crystals", hx - 10, hy + 4, 4, where=FW, solid="core")
    P("fr_fel_mushrooms", hx + 10, hy + 4, 3, solid="core")
    P("fw_deadwood_totem", hx - 5, hy - 7, 5, where=FW, solid="core")
    for (_s, end) in WEST_BURROWS + EAST_BURROWS:
        if end not in (THAW_DEN, WARDEN_DEN, (8, 90), (152, 90)):       # those two are chest pockets
            P("den_nest_mound", end[0], end[1] - 1, 3, solid="core")
    P("den_leg_bones", THAW_DEN[0] - 3, THAW_DEN[1] + 2, 3, solid="core")
    P("ps_bone_heap_snow", THAW_DEN[0] + 3, THAW_DEN[1] - 2, 3, where=PS, solid="core")
    P("fr_corrupt_totem", WARDEN_DEN[0] - 3, WARDEN_DEN[1] - 2, 4, solid="core")
    P("den_leg_bones", WARDEN_DEN[0] + 3, WARDEN_DEN[1] + 2, 3, solid="core")
    P("tm_smoke_pot", 30, 84, 3, where=BLD, solid="core")
    P("tm_smoke_pot", 130, 84, 3, where=BLD, solid="core")
    P("den_glow_mushrooms", 40, 70, 3, solid="core")
    P("den_glow_mushrooms", 120, 70, 3, solid="core")
    ix, iy = ICE
    P("ud_ice_stalagmites", ix - 14, iy - 1, 5, where=UD, solid="core")
    P("ud_ice_stalagmites", ix + 15, iy + 2, 5, where=UD, solid="core")
    P("fz_crystal_pillar", ix - 6, iy - 4, 4, solid="core")
    P("fz_bone_altar", ix, iy - 6, 3, solid="core")
    P("ps_ice_boulder_frozen", 82, 28, 3, where=PS, solid="core")
    return zone, L


BUILD = {GROTTO: (build_grotto, dress_grotto), THISTLE: (build_thistle, dress_thistle),
         DEEPS: (build_deeps, dress_deeps)}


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


def build_thistle_baked():
    return build(THISTLE)


def build_deeps_baked():
    return build(DEEPS)


if __name__ == "__main__":
    for n in CAVES:
        z, L = build(n)
        walk = sum(1 for y in range(z.height) for x in range(z.width) if z.is_walkable(x, y))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", BOSSES[n], "| skipped", L.skipped)
