"""
Hand-built Wetlands caves (claude/wetlands_plan.md, "Caves"). Caves, not dungeons: bosses pinned by the map, trash
rolled from the cave's own table (zone.fixed_spawns = False), no set packs.

Kyle, 8 Dec 2026: "even if we go through these areas quick, we can still get some caves or even a dungeon if needed.
Dont make them bare bones", and "still want quality". One cave on each half of the zone, each with real sections and
more than one boss, and neither a string of round rooms nor a shape already in the game (the fan, the paw, the arch,
the roots, the shell, the web, the ladder, the grid, the switchback):

  THELGEN ROCK      under the crag in Wetlands North (96,44), 31-33. THE TRIDENT. A single shaft down from the door
                    splits three ways at the Fork: the west prong falls into the Slime Pits (standing ooze, the
                    gelatinous things breeding), the middle runs straight to the Wellspring, where the ooze comes up
                    out of the rock and the oldest thing in the cave sits in it, and the east prong is an old dwarven
                    dig the Dark Irons of Dun Modr broke into and lost. Three bosses: the Mother of Ooze in the
                    Wellspring, Foreman Grisk in the dig (optional), the Slime-Glutted Lurker in the pits (optional).
  THE DROWNED PENS  under Grim Batol's foot in Wetlands South (168,70), 35-37. THE CELL ROW. Built, then flooded: a
                    straight run of the Dragonmaw's pens, wading water the whole way, square cells off both sides,
                    some with their bars rusted through. It drops by a broken ramp into the Breeding Floor, an eight-
                    sided hall where the brood mothers were kept chained. Off the row's middle a side passage runs to
                    the Handlers' Barracks. Three bosses: Pen-Master Grukhar in the barracks, Chainscale (optional), a
                    drake still chained in the last cell, and Kaelthrasa the Unchained on the Breeding Floor.

Every way in and out is a portal; you arrive two tiles inside it.
"""
from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube

DP = "assets/tiles/dungeon_props/"
UD = "assets/tiles/underdark/props/"
PS = "assets/tiles/plaguelands_secrets/props/"
STV = "assets/tiles/stranglethorn/props/"
FE = "assets/tiles/feralas/props/"
BLD = "assets/buildings/"

THELGEN, PENS = "Thelgen Rock", "The Drowned Pens"
CAVES = (THELGEN, PENS)
SLUG = {THELGEN: "thelgen_rock", PENS: "drowned_pens"}
BAKED = {n: f"assets/tiles/wetlands/baked_{SLUG[n]}" for n in CAVES}
PARENT = {THELGEN: "Wetlands North", PENS: "Wetlands South"}
DESC = {
    THELGEN: "The cave under the crag, where the ooze comes up out of the rock. One shaft down, then three ways: the "
             "slime pits, the wellspring, and a dwarven dig nobody came back out of.",
    PENS: "The Dragonmaw's dragon pens under Grim Batol, flooded when the bayou came through. A row of cells in black "
          "water, and below it the floor where the brood mothers were kept.",
}
SIZE = {THELGEN: (110, 92), PENS: (120, 100)}
PORTALS = {THELGEN: [(55, 89)], PENS: [(14, 50)]}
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


# ============================================================================================ THELGEN ROCK
FORK = (55, 58)
#: the three prongs: their line up from the fork, and the chamber each ends in
WEST_PRONG = [(48, 54), (34, 46), (22, 38)]
MID_PRONG = [(55, 50), (56, 36), (55, 24)]
EAST_PRONG = [(62, 54), (76, 46), (86, 38), (89, 30)]
PITS = (20, 30)          # the Slime Pits: a long, low chamber of standing ooze
WELL = (55, 15)          # the Wellspring
DIG = (90, 26)           # the Dwarven Dig: squared off where the Dark Irons cut it


def build_thelgen():
    name = THELGEN
    zone, L = _new(name)
    b = L.b
    # the shaft down from the door to the fork, with a ledge off it halfway
    tube(b, [PORTALS[name][0], (54, 80), (56, 70), FORK], 4.6, 5.4, ph=0.4)
    cavern(b, 44, 74, 5.5, 3.6, 20, 0.8)                 # the ledge: a dead Dark Iron's camp
    tube(b, [(55, 77), (48, 75)], 3.0, 3.0, ph=0.9)
    cavern(b, FORK[0], FORK[1], 10, 6, 0, 1.2)
    # the west prong winds down into the pits
    tube(b, [FORK] + WEST_PRONG + [PITS], 4.0, 4.6, ph=1.6)
    cavern(b, PITS[0], PITS[1], 15, 8, 25, 2.0)
    cavern(b, 10, 46, 6, 4.5, 0, 2.4)                    # a side pocket off the pits, where the lurker sleeps
    tube(b, [(14, 36), (10, 44)], 3.0, 3.0, ph=2.6)
    # the middle prong runs straight north to the wellspring
    tube(b, [FORK] + MID_PRONG + [WELL], 4.4, 4.0, ph=2.9)
    cavern(b, WELL[0], WELL[1], 13, 9, 0, 3.1)
    # the east prong climbs into the dig, which the dwarves cut square
    tube(b, [FORK] + EAST_PRONG, 4.0, 3.6, ph=3.4)
    b.rect(DIG[0] - 9, DIG[1] - 7, DIG[0] + 9, DIG[1] + 7, chamfer=2)
    b.rect(DIG[0] - 3, DIG[1] - 16, DIG[0] + 3, DIG[1] - 7)          # the dig's last gallery, where they broke through
    b.rect(DIG[0] - 7, DIG[1] - 22, DIG[0] + 7, DIG[1] - 15, chamfer=1)
    # a crawl joining the dig back to the wellspring's east side, for a party that wants to go round
    tube(b, [(DIG[0] - 7, DIG[1] - 18), (78, 12), (67, 14)], 2.6, 2.6, ph=3.8)
    pools = [(PITS[0], PITS[1] + 1, 10, 4.0, 0.3), (6, 30, 3.0, 2.0, 1.1),   # the pits' standing ooze
             (WELL[0], WELL[1] + 2, 6.0, 3.4, 1.7)]                         # the spring itself
    POOLS[name][:] = pools
    _apply_pools(zone, pools, shallow_only=True)
    _place(zone, L, name, [(WELL[0], WELL[1] - 4, "The Mother of Ooze"),
                           (DIG[0], DIG[1] - 18, "Foreman Grisk"),
                           (10, 46, "The Slime-Glutted Lurker")],
           [(44, 74), (32, 24), (DIG[0] + 6, DIG[1] + 4)],
           {"The Shaft": (44, 62, 22, 30), "The Fork": (44, 50, 22, 14), "The Slime Pits": (2, 20, 40, 34),
            "The Lurker's Pocket": (2, 40, 16, 12), "The Wellspring": (40, 2, 30, 26),
            "The Dwarven Dig": (78, 2, 26, 40)})
    return zone, L


def dress_thelgen(zone, L):
    P = _snapped(zone, L)
    # the ledge: a Dark Iron who came down here and didn't leave
    P("den_campfire_ashes", 41, 74, 2, solid="core")
    P("den_backpack", 47, 73, 2, solid="core")
    # the fork
    P("den_stalagmite_pair", FORK[0] - 8, FORK[1] - 1, 4, solid="core")
    P("den_stalactites", FORK[0] + 8, FORK[1] - 2, 4, solid="core")
    # the slime pits
    P("fr_ooze_pool", PITS[0] + 8, PITS[1] - 5, 3, solid="core")
    P("fr_ooze_pool", PITS[0] - 9, PITS[1] - 4, 3, solid="core")
    P("den_glow_mushrooms", PITS[0] + 12, PITS[1] + 4, 3, solid="core")
    P("den_leg_bones", 30, 26, 2, solid="core")
    P("den_dead_recruit", 10, 48, 2, solid="core")
    # the wellspring
    P("fz_ooze_fall", WELL[0] - 9, WELL[1] - 3, 5, solid="core")
    P("fz_ooze_fall", WELL[0] + 9, WELL[1] - 3, 5, solid="core")
    P("fz_flesh_sac", WELL[0] - 6, WELL[1] + 5, 3, solid="core")
    P("den_glow_mushrooms", WELL[0] + 7, WELL[1] + 6, 3, solid="core")
    # the dig: dwarven supports, carts, the dead Dark Irons' gear
    P("di_ore_cart", DIG[0] - 5, DIG[1] + 3, 3, where=BLD, solid="core")
    P("fz_collapsed_support", DIG[0] + 5, DIG[1] - 3, 4, solid="core")
    P("rf_tool_rack", DIG[0] - 6, DIG[1] - 4, 3, solid="core")
    P("rf_supply_crates", DIG[0] + 6, DIG[1] + 1, 3, solid="core")
    P("di_brazier", DIG[0] - 4, DIG[1] - 20, 3, where=BLD, solid="core")
    P("di_rubble", DIG[0] + 4, DIG[1] - 19, 3, where=BLD, solid="core")
    return zone, L


# ============================================================================================ THE DROWNED PENS
#: the pen row runs east from the door; cells hang off both sides of it
ROW_Y = 50
ROW_X0, ROW_X1 = 18, 84
CELLS_N = [26, 40, 54, 68]          # x of each cell's middle, north side
CELLS_S = [33, 47, 75]              # south side (the middle south door is the passage to the barracks)
LAST_CELL = (80, 34)                # the last cell north, where Chainscale is still chained
BARRACKS = (61, 78)
FLOOR = (100, 50)                   # the Breeding Floor


def _octagon(b, cx, cy, r):
    """An eight-sided hall: a square with its corners cut, the shape the Dragonmaw built the floor in."""
    b.rect(cx - r, cy - r, cx + r, cy + r, chamfer=int(r * 0.42))


def build_pens():
    name = PENS
    zone, L = _new(name)
    b = L.b
    # in from the door: a short flooded stair down to the row
    b.rect(PORTALS[name][0][0], ROW_Y - 3, ROW_X0 + 2, ROW_Y + 3)
    # the pen row: straight and built, wading water its whole length
    b.rect(ROW_X0, ROW_Y - 3, ROW_X1, ROW_Y + 3)
    for x in CELLS_N:
        b.rect(x - 4, ROW_Y - 15, x + 4, ROW_Y - 6)      # the cell
        b.rect(x - 1, ROW_Y - 6, x + 1, ROW_Y - 3)       # its door
    for x in CELLS_S:
        b.rect(x - 4, ROW_Y + 6, x + 4, ROW_Y + 15)
        b.rect(x - 1, ROW_Y + 3, x + 1, ROW_Y + 6)
    # the last cell: bigger, and its bars rusted through into a crack in the rock behind it
    b.rect(LAST_CELL[0] - 6, LAST_CELL[1] - 8, LAST_CELL[0] + 6, LAST_CELL[1] + 6)
    b.rect(LAST_CELL[0] - 1, LAST_CELL[1] + 6, LAST_CELL[0] + 1, ROW_Y - 3)
    cavern(b, LAST_CELL[0] + 4, LAST_CELL[1] - 13, 5, 4, 30, 1.1)
    # off the row's middle, south, the passage down to the handlers' barracks
    tube(b, [(61, ROW_Y + 3), (60, 62), (61, 70)], 3.6, 3.6, ph=0.6)
    b.rect(BARRACKS[0] - 12, BARRACKS[1] - 8, BARRACKS[0] + 12, BARRACKS[1] + 8, chamfer=2)
    b.rect(BARRACKS[0] + 12, BARRACKS[1] - 3, BARRACKS[0] + 20, BARRACKS[1] + 3)    # the stores behind it
    # the broken ramp down from the row's end into the breeding floor
    tube(b, [(ROW_X1, ROW_Y), (88, 50), (FLOOR[0] - 12, FLOOR[1])], 5.0, 6.0, ph=1.4)
    _octagon(b, FLOOR[0], FLOOR[1], 15)
    # the chain posts' alcoves round the floor, where the brood mothers were held
    for (ax, ay) in ((FLOOR[0], FLOOR[1] - 20), (FLOOR[0] + 18, FLOOR[1] - 12), (FLOOR[0] + 18, FLOOR[1] + 12),
                     (FLOOR[0], FLOOR[1] + 20)):
        b.rect(ax - 3, ay - 3, ax + 3, ay + 3, chamfer=1)
        tube(b, [(ax, ay), FLOOR], 2.6, 2.6, ph=0.2)
    # the water: the whole row wades, the cells are deeper at the back, the floor is a black pool in the middle
    pools = [((ROW_X0 + ROW_X1) / 2, ROW_Y, (ROW_X1 - ROW_X0) / 2 + 2, 3.6, 0.0)]
    pools += [(x, ROW_Y - 11, 3.2, 3.0, 0.5 + i) for i, x in enumerate(CELLS_N)]
    pools += [(x, ROW_Y + 11, 3.2, 3.0, 1.5 + i) for i, x in enumerate(CELLS_S)]
    pools += [(FLOOR[0], FLOOR[1] + 2, 8.0, 5.0, 2.2)]
    POOLS[name][:] = pools
    _apply_pools(zone, pools, shallow_only=True)
    _place(zone, L, name, [(FLOOR[0], FLOOR[1] - 9, "Kaelthrasa the Unchained"),
                           (BARRACKS[0], BARRACKS[1] - 3, "Pen-Master Grukhar"),
                           (LAST_CELL[0], LAST_CELL[1] - 3, "Chainscale")],
           [(CELLS_N[0], ROW_Y - 12), (BARRACKS[0] + 17, BARRACKS[1]), (FLOOR[0] + 18, FLOOR[1] + 12)],
           {"The Flooded Stair": (8, 44, 14, 12), "The Pen Row": (18, 32, 66, 36),
            "The Last Cell": (72, 18, 18, 24), "The Handlers' Barracks": (46, 66, 38, 22),
            "The Breeding Floor": (82, 26, 38, 50)})
    return zone, L


def dress_pens(zone, L):
    P = _snapped(zone, L)
    for x in CELLS_N + CELLS_S:
        y = ROW_Y - 13 if x in CELLS_N else ROW_Y + 13
        P("rf_shackle_frame", x - 2, y, 3, solid="core")
    P("kennel_cage_empty", CELLS_S[1] + 2, ROW_Y + 12, 3, solid="core")
    P("den_eggshell_pile", CELLS_N[2] + 2, ROW_Y - 12, 2, solid="core")
    P("grotto_shackle_frame", LAST_CELL[0] - 4, LAST_CELL[1] - 5, 4, solid="core")
    P("stv_chain_heap", LAST_CELL[0] + 3, LAST_CELL[1] + 2, 2, where=STV, solid="core")
    # the barracks: bunks gone to rot, the handlers' weapons, a fire, the pen-master's table
    P("bbc_weapon_rack", BARRACKS[0] - 9, BARRACKS[1] - 5, 3, solid="core")
    P("rf_supply_crates", BARRACKS[0] + 9, BARRACKS[1] + 5, 3, solid="core")
    P("vot_fire_pit", BARRACKS[0] - 4, BARRACKS[1] + 4, 2, solid="core")
    P("kennel_cage_worg", BARRACKS[0] + 9, BARRACKS[1] - 5, 3, solid="core")
    P("vot_war_banner", BARRACKS[0], BARRACKS[1] - 7, 4, solid="core")
    # the breeding floor: chain posts in the alcoves, bones, eggs
    for (ax, ay) in ((FLOOR[0], FLOOR[1] - 20), (FLOOR[0] + 18, FLOOR[1] - 12), (FLOOR[0] + 18, FLOOR[1] + 12)):
        P("kh_chain_anchor", ax, ay + 1, 3, where=BLD, solid="core")
    P("den_egg_cluster", FLOOR[0] - 10, FLOOR[1] - 8, 3, solid="core")
    P("fz_carcass_heap", FLOOR[0] + 10, FLOOR[1] + 9, 3, solid="core")
    P("skull_pile", FLOOR[0] - 11, FLOOR[1] + 8, 2, solid="core")
    P("rf_brazier", FLOOR[0] - 12, FLOOR[1] - 1, 3, solid="core")
    return zone, L


BUILD = {THELGEN: (build_thelgen, dress_thelgen), PENS: (build_pens, dress_pens)}


def build(name):
    zone, L = BUILD[name][0]()
    BUILD[name][1](zone, L)
    L.finish(list(PORTALS[name]) + list(BOSSES[name].values()) + CHESTS[name])
    return zone, L


def generate(name):
    zone, _L = build(name)
    register_baked(zone, BAKED[name])
    return zone


def build_thelgen_baked():
    return build(THELGEN)


def build_pens_baked():
    return build(PENS)


if __name__ == "__main__":
    for n in CAVES:
        z, L = build(n)
        walk = sum(1 for y in range(z.height) for x in range(z.width) if z.is_walkable(x, y))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", BOSSES[n], "| skipped", L.skipped)
