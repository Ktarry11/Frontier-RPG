"""
Hand-built Uldaman, the Badlands' dungeon (40-45), two floors, off Badlands North's dig (claude/badlands_gorge_steppes_brief.md).

Kyle, 8 Dec 2026: the Badlands are 35-47 with "caves or even a dungeon if needed. Dont make them bare bones". Uldaman is
the titan vault under the old dwarven dig. It woke at the Integration. Its stone keepers walked out to catalogue what
had come through, and its records describe a world that isn't Azeroth. The guard holds: the records show THAT two
worlds met, never why, and never point at the player.

ULDAMAN: THE EXCAVATION (160x120, 40-43), in at the bottom from Badlands North's titan doors
    the Dig Face, the dwarves' scaffolds where they broke through -> west, the Trogg Warrens (Revelosh) -> east, the
    Shadowforge Camp (Galgann Firehammer) -> both join the Long Gallery, the old dwarven cut, pillared -> north, the
    Map Chamber (Ironaya, at the sealed stair) -> the stair down
ULDAMAN: THE HALL OF RECORDS (150x120, 43-45)
    the Stair of Ages -> the Catalogue Galleries, a long pillared hall of shelved stone tablets (the Obsidian Sentinel at
    the far end) -> south-west, the Reading Room (the Archivist) -> the Chamber of Khaz'mul (Archaedas) -> the fast exit
    up to Badlands North

HARD CONTRACTS (world/portal_manager.py)
  The Excavation (80,118) <-> Badlands North (46,16); its STAIR_DOWN <-> the Hall's STAIR_UP; the Hall's FAST_EXIT
  -> Badlands North.
"""
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

DP = "assets/tiles/dungeon_props/"
SN = "assets/tiles/southern_needles/props/"
BLD = "assets/buildings/"
UD = "assets/tiles/underdark/props/"

EXC = "Uldaman"
HALL = "Uldaman: The Hall of Records"
FLOORS = (EXC, HALL)
REGION = "Badlands North"
BAKED = {EXC: "assets/tiles/badlands/baked_uldaman_excavation", HALL: "assets/tiles/badlands/baked_uldaman_records"}
DESC = {
    EXC: "The old dwarven dig under the Badlands, where the Explorers' League broke into something they couldn't read. "
         "Troggs pour up out of the deep galleries, the Shadowforge have camped in the east cut, and the stone doors "
         "at the top of the dig have opened on their own.",
    HALL: "The vault under the dig: long halls of carved stone tablets, every one of them full, and stone keepers "
          "still at work on them. The newest tablets describe a world with one moon, and they're still being written.",
}

DOOR = {EXC: (80, 118)}
STAIR_DOWN = {EXC: (150, 8)}
STAIR_UP = {HALL: (20, 2)}
FAST_EXIT = {HALL: (147, 100)}

FLOOR = {
    EXC: dict(
        size=(160, 120), start=(80, 114),
        rooms={
            "The Dig Face":          ("rect", 62, 96, 98, 116, 3),
            "The Trogg Warrens":     ("lobes", [(34, 80, 16, 10), (20, 66, 8, 7), (44, 64, 7, 6)]),
            "The Shadowforge Camp":  ("lobes", [(126, 80, 17, 10), (142, 66, 8, 6), (114, 64, 7, 5)]),
            "The Long Gallery":      ("rect", 38, 40, 122, 50, 2),
            "The Map Chamber":       ("lobes", [(80, 18, 20, 11), (60, 12, 6, 5), (100, 12, 6, 5)]),
        },
        deep=[],
        land=[],
        passages=[([(80, 119), (80, 112)], 2), ([(64, 104), (48, 92), (40, 88)], 2),
                  ([(96, 104), (112, 92), (120, 88)], 2), ([(30, 72), (34, 58), (42, 48)], 2),
                  ([(130, 72), (126, 58), (118, 48)], 2), ([(80, 40), (80, 28)], 2),
                  ([(104, 12), (124, 10), (150, 8)], 1)],
        cells=[(4, 30, 14, 40), (146, 38, 156, 48), (74, 56, 86, 64)],
        cell_links=[([(12, 40), (16, 60)], 1), ([(150, 48), (144, 62)], 1), ([(80, 50), (80, 57)], 1)],
        pillars=[(52, 42), (52, 47), (66, 42), (66, 47), (94, 42), (94, 47), (108, 42), (108, 47)],
        bosses=[(22, 64, "Revelosh"), (142, 64, "Galgann Firehammer"), (80, 14, "Ironaya")],
        final="Ironaya",
        doors=[DOOR[EXC], STAIR_DOWN[EXC]],
        dressing=[(SN + "sn_scaffold", 68, 100, 7, False), (SN + "sn_scaffold", 92, 100, 7, False),
                  (SN + "sn_pulley_hoist", 86, 110, 6, False), (DP + "rf_tool_rack", 72, 110, 3, False),
                  (DP + "rf_supply_crates", 90, 112, 3, False), (BLD + "di_ore_cart", 66, 112, 3, False),
                  (DP + "rf_trogg_tent", 28, 84, 4, False), (DP + "rf_trogg_totem", 42, 76, 4, False),
                  (DP + "rf_trogg_nest", 16, 70, 3, False), (DP + "bbc_skull_pile", 46, 84, 2, False),
                  (BLD + "di_brazier", 118, 78, 3, False), (BLD + "di_forge_anvil", 132, 84, 3, False),
                  (DP + "bbc_weapon_rack", 138, 76, 3, False), (BLD + "di_rubble", 112, 84, 3, False),
                  (DP + "rf_fallen_pillar", 58, 46, 3, False), (DP + "rf_fallen_pillar", 102, 44, 3, False),
                  (BLD + "di_dwarf_statue", 66, 18, 7, False), (BLD + "di_dwarf_statue", 94, 18, 7, False),
                  (BLD + "di_rune_obelisk", 80, 24, 6, False)],
    ),
    HALL: dict(
        size=(150, 120), start=(20, 6),
        rooms={
            "The Stair of Ages":        ("rect", 8, 4, 34, 22, 2),
            "The Catalogue Galleries":  ("rect", 14, 40, 136, 54, 2),
            "The Reading Room":         ("lobes", [(40, 82, 14, 10), (24, 88, 6, 5), (54, 74, 6, 4)]),
            "The Chamber of Khaz'mul":  ("lobes", [(100, 92, 24, 15), (124, 96, 8, 6), (80, 84, 6, 5)]),
        },
        deep=[],
        land=[],
        passages=[([(20, 2), (20, 8)], 2), ([(22, 22), (22, 40)], 2), ([(40, 54), (40, 72)], 2),
                  ([(100, 54), (100, 77)], 2), ([(54, 84), (76, 88)], 1), ([(132, 96), (147, 100)], 2)],
        cells=[(110, 14, 120, 24), (6, 96, 16, 106)],
        cell_links=[([(115, 40), (115, 24)], 1), ([(22, 90), (12, 98)], 1)],
        pillars=[(30, 42), (30, 51), (46, 42), (46, 51), (62, 42), (62, 51), (78, 42), (78, 51), (94, 42), (94, 51),
                 (110, 42), (110, 51)],
        bosses=[(128, 47, "The Obsidian Sentinel"), (38, 78, "The Archivist"), (100, 86, "Archaedas")],
        final="Archaedas",
        doors=[STAIR_UP[HALL], FAST_EXIT[HALL]],
        dressing=[(BLD + "di_rune_obelisk", 12, 8, 6, False), (BLD + "di_rune_obelisk", 30, 8, 6, False),
                  (DP + "fz_rune_stone", 38, 44, 3, False), (DP + "fz_rune_stone", 70, 50, 3, False),
                  (DP + "fz_rune_stone", 102, 44, 3, False), (DP + "rf_fallen_pillar", 86, 50, 3, False),
                  (DP + "bbc_bookshelf", 30, 80, 4, False), (DP + "bbc_bookshelf", 48, 76, 4, False),
                  (DP + "bbc_warlock_desk", 44, 86, 3, False), (DP + "bbc_candelabra", 32, 90, 3, False),
                  (BLD + "di_dwarf_statue", 84, 82, 7, False), (BLD + "di_dwarf_statue", 116, 82, 7, False),
                  (DP + "bbc_rune_pillar", 92, 100, 5, False), (DP + "bbc_rune_pillar", 108, 100, 5, False),
                  (DP + "rf_summoning_circle", 100, 94, 3, False)],
    ),
}

BOSSES = {}


def _shape(b, spec, base=None):
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        b.rect(x0, y0, x1, y1, chamfer=(spec[5] if len(spec) > 5 else 0), base=base)
    elif spec[0] == "lobes":
        b.lobes(spec[1], base=base)
        hub = spec[1][0][:2]
        for lobe in spec[1][1:]:                # each side lobe opens off the main one
            b.corridor([hub, lobe[:2]], width=2)
    else:
        b.lobes([spec], base=base)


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
    for (path, x, y, h, solid) in spec["dressing"]:
        spot = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-3, 4) for dx in range(-3, 4)
                    if z.is_walkable(x + dx, y + dy)), default=None)
        if spot is None:
            raise AssertionError((z.name, "prop with no floor within reach", path, x, y))
        b.prop(f"{path}.png", spot[1], spot[2], h, solid=solid, fraction=0.3)


def build_floor(name):
    spec = FLOOR[name]
    W, H = spec["size"]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in spec["rooms"].values():
        _shape(b, r)
    for (x0, y0, x1, y1) in spec["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for d in spec["deep"]:
        _shape(b, d, base="lava")
    for pts, wdt in spec["passages"] + spec["cell_links"]:
        b.corridor(pts, width=wdt)
    for (x, y) in spec.get("pillars", []):
        for yy in range(y, y + 2):
            for xx in range(x, x + 2):
                zone.collision_layer[yy][xx] = "rock"
    for (dx, dy) in spec["doors"]:
        for yy in (dy - 1, dy, dy + 1):
            if 0 <= yy < H:
                zone.collision_layer[yy][dx] = None
    _seal(zone, spec["start"])
    _dress(b, spec)
    _seal(zone, spec["start"])

    fixed = []
    for (x, y, n) in spec["bosses"]:
        if not zone.is_walkable(x, y):
            raise AssertionError((name, "boss standing in rock", n, x, y))
        fixed.append((x, y, n))
    BOSSES[name] = {n: (x, y) for (x, y, n) in fixed}
    final = next(f for f in fixed if f[2] == spec["final"])
    zone.boss_position = final[:2]
    zone.boss_positions = list(fixed)
    zone.chest_spots = [((x0 + x1) // 2, (y0 + y1) // 2) for (x0, y0, x1, y1) in spec["cells"]]
    seen = _reach(zone, spec["start"])
    missing = [t for t in fixed + [(x, y, "chest") for (x, y) in zone.chest_spots]
               + [(d[0], d[1], "door") for d in spec["doors"]] if (t[0], t[1]) not in seen]
    if missing:
        raise AssertionError((name, "unreachable", missing))
    zone.add_subzone(name, 0, 0, W, H)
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


def _baked(name):
    def f():
        return build_floor(name)[0], None
    return f


build_exc_baked, build_hall_baked = _baked(EXC), _baked(HALL)


def _trash(name):
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    if name == EXC:
        pack(40, (74, 102, "Stonevault Ambusher"), (86, 102, "Stonevault Ambusher"), (80, 98, "Stonevault Oracle"))
        pack(40, (48, 90, "Stonevault Ambusher"), (52, 94, "Stonevault Brute"))
        pack(41, (34, 82, "Stonevault Brute"), (28, 78, "Stonevault Oracle"), (40, 78, "Stonevault Ambusher"))
        pack(41, (44, 64, "Stonevault Oracle"), (40, 60, "Stonevault Brute"))
        pack(41, (112, 92, "Shadowforge Surveyor"), (116, 94, "Shadowforge Sharpshooter"))
        pack(41, (126, 82, "Shadowforge Surveyor"), (120, 78, "Shadowforge Sharpshooter"),
             (132, 78, "Shadowforge Surveyor"))
        pack(42, (114, 64, "Shadowforge Sharpshooter"), (118, 60, "Earthen Custodian"))
        pack(42, (46, 45, "Earthen Custodian"), (58, 44, "Stonevault Brute"))
        pack(42, (80, 45, "Earthen Custodian"), (74, 44, "Shadowforge Surveyor"), (86, 46, "Stonevault Oracle"))
        pack(42, (114, 45, "Earthen Custodian"), (100, 46, "Shadowforge Sharpshooter"))
        pack(42, (64, 16, "Earthen Custodian"), (96, 16, "Earthen Custodian"))
    else:
        pack(43, (14, 14, "Stone Steward"), (26, 16, "Stone Steward"), (20, 10, "Vault Warder"))
        pack(43, (24, 46, "Vault Warder"), (36, 48, "Record Keeper"))
        pack(44, (54, 46, "Stone Steward"), (58, 50, "Waking Earthen"), (52, 50, "Stone Steward"))
        pack(44, (72, 46, "Record Keeper"), (84, 48, "Vault Warder"))
        pack(44, (100, 46, "Waking Earthen"), (104, 50, "Record Keeper"), (98, 50, "Stone Steward"))
        pack(44, (118, 46, "Vault Warder"), (120, 50, "Vault Warder"))
        pack(44, (40, 66, "Record Keeper"), (44, 70, "Stone Steward"))
        pack(45, (24, 86, "Waking Earthen"), (52, 74, "Record Keeper"))
        pack(45, (100, 72, "Vault Warder"), (96, 76, "Waking Earthen"))
        pack(45, (82, 92, "Waking Earthen"), (120, 94, "Waking Earthen"), (118, 98, "Record Keeper"))
    return T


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


def generate_floor(name):
    zone, _b = build_floor(name)
    from world.dungeon_packs import attach_packs
    avoid = list(FLOOR[name]["doors"]) + [tuple(b[:2]) for b in zone.boss_positions]
    attach_packs(zone, [_snap(zone, p) for p in _trash(name)], avoid=avoid)
    from tools.handbuilt_vot_caves import register_baked
    register_baked(zone, BAKED[name])
    for (x, y) in zone.chest_spots:
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    return zone


if __name__ == "__main__":
    for n in FLOORS:
        z, _b = build_floor(n)
        walk = sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions))
        for y in range(0, z.height, 2):
            print(''.join('B' if any(abs(x - bx) < 2 and abs(y - by) < 2 for bx, by, _n in z.boss_positions)
                          else ('.' if z.is_walkable(x, y) else ' ') for x in range(0, z.width)))
