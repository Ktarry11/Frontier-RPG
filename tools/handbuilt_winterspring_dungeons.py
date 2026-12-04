"""
Hand-built Winterspring's two dungeons, both off Winterspring South, both two floors (docs/winterspring_brief.md,
docs/winterspring_dungeon_boss_prompts.md). Kyle, 4 Dec 2026: "58-60 and 60 - both with heroics too".

MAZTHORIL (58-60): the blue dragonflight's caves. The cold pouring out of them is the flight trying to keep a clutch
alive that came through the Integration frozen solid.
  THE ICE HALLS (160x130), in at the bottom from the Mazthoril Slopes
    the Frozen Gate -> the Warden's Hall (Frostwarden Ylthas at the inner door) -> the Crystal Gallery, a long hall of
    blue crystal pillars, west to the Shard Nursery (the Shardmother) -> the Rime Walk along the top -> east to
    Neltheria's Study (Arcanist Neltheria) -> the stair down
  THE DEEP LAIR (150,120)
    the Melt Steps -> the Hoard (Hoardkeeper Rimescale on the frozen gold, the hoard's melt either side) -> the Clutch
    Cavern (Azurmaw round the frozen eggs) -> the fast exit up to the Slopes

DARKWHISPER GORGE (60): the Watchers' seal, breaking.
  THE GORGE (170x120), in at the bottom from the Darkwhisper Approach
    the Broken Seal (Gatewarden Zhaarok on the shattered seal-stones) -> the Whispering Narrows, winding north-west ->
    the Whisperer's Hollow (the Whisperer) -> the fel-lit ledge east -> the Pit (Grothak, on the rim of a fel pit) ->
    the stair down into the rift
  THE RIFT (150x130)
    the Rift's Edge -> the Watcher's Chains (the Bound Watcher, chained to the seal she held) -> the Breach (Lord
    Ixarath, Breaker of Seals, with the rift open behind him) -> the fast exit up to the Approach

HARD CONTRACTS (world/portal_manager.py)
  Mazthoril (80,128) <-> Winterspring South (42,92); its STAIR_DOWN <-> the Deep Lair's STAIR_UP; the Lair's FAST_EXIT
  -> Winterspring South. The same for Darkwhisper Gorge (85,118) <-> Winterspring South (124,158).
"""
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

DP = "assets/tiles/dungeon_props/"
UD = "assets/tiles/underdark/props/"
PS = "assets/tiles/plaguelands_secrets/props/"
FW = "assets/tiles/felwood/props/"

MAZ = "Mazthoril"
LAIR = "Mazthoril: The Deep Lair"
DWG = "Darkwhisper Gorge"
RIFT = "Darkwhisper Gorge: The Rift"
DUNGEONS = {MAZ: (MAZ, LAIR), DWG: (DWG, RIFT)}
FLOORS = (MAZ, LAIR, DWG, RIFT)
REGION = "Winterspring South"
BAKED = {MAZ: "assets/tiles/winterspring/baked_mazthoril_halls", LAIR: "assets/tiles/winterspring/baked_mazthoril_lair",
         DWG: "assets/tiles/winterspring/baked_darkwhisper_gorge", RIFT: "assets/tiles/winterspring/baked_darkwhisper_rift"}
DESC = {
    MAZ: "The blue dragonflight's caves under the mountain: halls of ice and blue crystal, frost runes on the floor, "
         "and a cold coming up from below that's colder than it should be.",
    LAIR: "The dragons' lair at the root of the mountain: a frozen hoard, a crack of sky in the roof, and in the "
          "deepest cavern something the flight would die to keep.",
    DWG: "A black gorge where the Watchers sealed something away long ago. The seal is broken, and the demons are "
         "walking out through it.",
    RIFT: "The end of the gorge, where the seal held and the rift is open. Fel light rises out of the ground, and the "
          "ice has turned black.",
}

DOOR = {MAZ: (80, 128), DWG: (85, 118)}
STAIR_DOWN = {MAZ: (150, 10), DWG: (150, 14)}
STAIR_UP = {LAIR: (20, 2), RIFT: (20, 2)}
FAST_EXIT = {LAIR: (147, 92), RIFT: (147, 100)}

FLOOR = {
    MAZ: dict(
        size=(160, 130), start=(80, 124),
        rooms={
            "The Frozen Gate":      ("rect", 66, 108, 94, 126, 3),
            "The Warden's Hall":    ("lobes", [(80, 92, 20, 11), (62, 88, 7, 6), (98, 88, 7, 6)]),
            "The Crystal Gallery":  ("rect", 16, 62, 144, 78, 3),
            "The Shard Nursery":    ("lobes", [(28, 40, 15, 12), (18, 48, 8, 6)]),
            "The Rime Walk":        ("rect", 30, 12, 112, 22, 2),
            "Neltheria's Study":    ("lobes", [(130, 38, 17, 12), (146, 46, 6, 5), (116, 30, 7, 5)]),
        },
        deep=[(80, 96, 6, 3)],                      # the warden's rune-pool, frozen deep
        land=[],
        passages=[([(80, 129), (80, 120)], 2), ([(80, 108), (80, 101)], 2), ([(80, 82), (80, 76)], 2),
                  ([(24, 64), (26, 52)], 2), ([(30, 28), (36, 18)], 2), ([(112, 17), (124, 28)], 2),
                  ([(142, 30), (150, 18), (150, 10)], 1)],
        cells=[(146, 60, 156, 70), (4, 70, 12, 78), (60, 2, 70, 10)],
        cell_links=[([(144, 68), (148, 66)], 1), ([(10, 74), (17, 72)], 1), ([(65, 8), (65, 13)], 1)],
        pillars=[(36, 66), (36, 73), (56, 66), (56, 73), (104, 66), (104, 73), (124, 66), (124, 73)],
        bosses=[(80, 86, "Frostwarden Ylthas"), (28, 36, "The Shardmother"), (130, 34, "Arcanist Neltheria")],
        final="Arcanist Neltheria",
        doors=[DOOR[MAZ], STAIR_DOWN[MAZ]],
        dressing=[(UD + "ud_ice_stalagmites", 70, 112, 5, False), (UD + "ud_ice_stalagmites", 90, 112, 5, False),
                  (UD + "ud_rune_stone", 70, 92, 4, False), (UD + "ud_rune_stone", 90, 92, 4, False),
                  (UD + "ud_crystal_cyan", 24, 70, 4, False), (UD + "ud_crystal_cyan", 136, 70, 4, False),
                  (UD + "ud_crystal_spire", 80, 66, 6, False),
                  (DP + "fz_crystal_pillar", 20, 40, 5, False), (DP + "fz_crystal_pillar", 36, 32, 5, False),
                  (UD + "ud_crystal_float", 28, 46, 4, False),
                  (UD + "ud_ice_stalagmites", 50, 16, 4, False), (UD + "ud_ice_stalagmites", 96, 16, 4, False),
                  (UD + "ud_arcane_brazier", 122, 32, 4, False), (UD + "ud_arcane_brazier", 138, 32, 4, False),
                  (UD + "ud_field_desk", 130, 44, 3, False), (UD + "ud_specimen_rack", 142, 40, 4, False)],
    ),
    LAIR: dict(
        size=(150, 120), start=(20, 6),
        rooms={
            "The Melt Steps":     ("rect", 8, 4, 34, 24, 2),
            "The Hoard":          ("lobes", [(70, 40, 26, 14), (52, 46, 10, 7)]),
            "The Clutch Cavern":  ("lobes", [(90, 92, 34, 18), (120, 92, 10, 8)]),
        },
        deep=[(46, 38, 4, 3), (94, 40, 4, 3),       # the hoard's melt
              (62, 100, 5, 3), (118, 100, 5, 3)],   # meltwater either side of the clutch
        land=[],
        passages=[([(20, 2), (20, 8)], 2), ([(34, 14), (48, 32)], 2), ([(74, 54), (84, 74)], 2),
                  ([(130, 92), (147, 92)], 2)],
        cells=[(108, 22, 118, 32), (6, 60, 16, 70)],
        cell_links=[([(88, 38), (110, 28)], 1), ([(12, 60), (30, 46), (44, 46)], 1)],
        bosses=[(70, 34, "Hoardkeeper Rimescale"), (90, 84, "Azurmaw, Eldest of Mazthoril")],
        final="Azurmaw, Eldest of Mazthoril",
        doors=[STAIR_UP[LAIR], FAST_EXIT[LAIR]],
        dressing=[(DP + "vz_treasure_pile", 60, 42, 4, False), (DP + "vz_treasure_pile", 80, 42, 4, False),
                  (DP + "vz_treasure_pile", 70, 48, 3, False), (UD + "ud_frozen_crate", 54, 46, 2, False),
                  (UD + "ud_ice_stalagmites", 26, 12, 4, False), (PS + "ps_ice_boulder_frozen", 14, 20, 3, False),
                  (PS + "ps_glacier_seracs", 70, 82, 6, False), (PS + "ps_glacier_seracs", 110, 82, 6, False),
                  (UD + "ud_crystal_spire", 80, 100, 5, False), (UD + "ud_crystal_spire", 100, 100, 5, False),
                  (DP + "fz_crystal_pillar", 120, 86, 4, False)],
    ),
    DWG: dict(
        size=(170, 120), start=(85, 114),
        rooms={
            "The Broken Seal":          ("rect", 68, 98, 102, 116, 3),
            "The Whispering Narrows":   ("rect", 46, 64, 74, 90, 4),
            "The Whisperer's Hollow":   ("lobes", [(34, 50, 15, 11), (20, 58, 7, 5), (44, 41, 6, 4)]),
            "The Fel-Lit Ledge":        ("rect", 52, 30, 92, 40, 2),
            "The Pit":                  ("lobes", [(112, 40, 24, 16), (136, 50, 8, 6), (98, 28, 7, 5)]),
        },
        deep=[(114, 44, 10, 6)],                    # the fel pit
        land=[],
        passages=[([(85, 119), (85, 112)], 2), ([(74, 98), (66, 88)], 2), ([(52, 66), (40, 58)], 2),
                  ([(40, 40), (54, 34)], 2), ([(92, 35), (96, 38)], 2), ([(128, 30), (150, 18), (150, 14)], 1)],
        cells=[(146, 70, 156, 80), (14, 96, 24, 106), (60, 6, 70, 14)],
        cell_links=[([(130, 50), (148, 72)], 1), ([(24, 98), (68, 104)], 1), ([(65, 14), (65, 30)], 1)],
        pillars=[],
        bosses=[(85, 102, "Gatewarden Zhaarok"), (32, 46, "The Whisperer"), (112, 30, "Grothak the Pit-Fed")],
        final="Grothak the Pit-Fed",
        doors=[DOOR[DWG], STAIR_DOWN[DWG]],
        dressing=[(PS + "ps_broken_wardstone", 74, 110, 4, False), (PS + "ps_broken_wardstone", 96, 110, 4, False),
                  (PS + "ps_wardstone", 72, 100, 5, False), (FW + "fw_fel_crystals", 98, 100, 4, False),
                  (FW + "fw_demon_bones", 56, 80, 3, False), (FW + "fw_fel_brazier", 66, 72, 4, False),
                  (FW + "fw_summoning_dais", 34, 54, 3, False), (FW + "fw_fel_obelisk", 24, 44, 6, False),
                  (FW + "fw_fel_brazier", 60, 34, 4, False), (FW + "fw_fel_brazier", 84, 34, 4, False),
                  (FW + "fw_shard_cage", 96, 30, 4, False), (FW + "fw_fel_crystals", 128, 44, 4, False),
                  (FW + "fw_demon_bones", 100, 50, 3, False)],
    ),
    RIFT: dict(
        size=(150, 130), start=(20, 6),
        rooms={
            "The Rift's Edge":         ("rect", 6, 4, 40, 28, 2),
            "The Watcher's Chains":    ("lobes", [(70, 50, 22, 14), (52, 58, 7, 5), (88, 40, 6, 5)]),
            "The Breach":              ("lobes", [(90, 100, 36, 18), (120, 100, 12, 8)]),
        },
        deep=[(90, 112, 26, 4),                     # the rift itself, open behind Ixarath
              (70, 56, 5, 3)],                      # the seal's fel well in the chains
        land=[],
        passages=[([(20, 2), (20, 8)], 2), ([(40, 18), (58, 44)], 2), ([(78, 62), (86, 84)], 2),
                  ([(132, 100), (147, 100)], 2)],
        cells=[(110, 30, 120, 40), (6, 90, 16, 100)],
        cell_links=[([(92, 46), (112, 36)], 1), ([(12, 90), (40, 60), (50, 54)], 1)],
        bosses=[(70, 44, "The Bound Watcher"), (90, 92, "Lord Ixarath, Breaker of Seals")],
        final="Lord Ixarath, Breaker of Seals",
        doors=[STAIR_UP[RIFT], FAST_EXIT[RIFT]],
        dressing=[(FW + "fw_fel_crystals", 30, 10, 4, False), (FW + "fw_demon_bones", 12, 20, 3, False),
                  (PS + "ps_broken_wardstone", 60, 42, 4, False), (PS + "ps_broken_wardstone", 80, 42, 4, False),
                  (FW + "fw_shard_cage", 56, 54, 4, False), (FW + "fw_shard_cage", 84, 54, 4, False),
                  (FW + "fw_demon_portal", 90, 106, 6, False), (FW + "fw_fel_obelisk", 66, 90, 6, False),
                  (FW + "fw_fel_obelisk", 114, 90, 6, False), (FW + "fw_infernal_crater", 120, 104, 3, False)],
    ),
}

BOSSES = {}


def _shape(b, spec, base=None):
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        b.rect(x0, y0, x1, y1, chamfer=(spec[5] if len(spec) > 5 else 0), base=base)
    elif spec[0] == "lobes":
        b.lobes(spec[1], base=base)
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
    for d in spec["land"]:
        _shape(b, d)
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
            raise AssertionError((name, "boss standing in rock or the pit", n, x, y))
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


build_maz_baked, build_lair_baked = _baked(MAZ), _baked(LAIR)
build_dwg_baked, build_rift_baked = _baked(DWG), _baked(RIFT)


def _trash(name):
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    if name == MAZ:
        pack(58, (74, 118, "Mazthoril Frostguard"), (86, 118, "Mazthoril Frostguard"), (80, 114, "Rime Elemental"))
        pack(58, (66, 92, "Mazthoril Frostguard"), (94, 92, "Azure Spellweaver"))
        pack(59, (30, 70, "Mazthoril Crystal Guardian"), (40, 66, "Rime Elemental"), (40, 74, "Clutch Whelp"))
        pack(59, (66, 70, "Azure Spellweaver"), (70, 66, "Clutch Whelp"), (70, 74, "Clutch Whelp"))
        pack(59, (96, 70, "Mazthoril Frostguard"), (92, 66, "Mazthoril Crystal Guardian"))
        pack(59, (116, 70, "Azure Spellweaver"), (130, 70, "Rime Elemental"), (130, 66, "Clutch Whelp"))
        pack(59, (18, 46, "Mazthoril Crystal Guardian"), (38, 44, "Mazthoril Crystal Guardian"))
        pack(59, (50, 18, "Rime Elemental"), (60, 16, "Azure Spellweaver"))
        pack(59, (90, 18, "Mazthoril Frostguard"), (100, 16, "Mazthoril Frostguard"), (96, 20, "Rime Elemental"))
        pack(59, (120, 40, "Azure Spellweaver"), (140, 40, "Azure Spellweaver"))
    elif name == LAIR:
        pack(59, (14, 14, "Clutch Whelp"), (24, 18, "Clutch Whelp"), (20, 12, "Rime Elemental"))
        pack(60, (52, 44, "Hoard Drake"), (60, 36, "Mazthoril Frostguard"))
        pack(60, (86, 36, "Hoard Drake"), (80, 46, "Azure Spellweaver"), (84, 44, "Clutch Whelp"))
        pack(60, (70, 88, "Mazthoril Frostguard"), (66, 94, "Mazthoril Frostguard"), (72, 96, "Azure Spellweaver"))
        pack(60, (110, 90, "Hoard Drake"), (114, 96, "Clutch Whelp"), (108, 96, "Clutch Whelp"))
        pack(60, (90, 104, "Mazthoril Crystal Guardian"), (82, 104, "Rime Elemental"))
    elif name == DWG:
        pack(60, (76, 106, "Seal-Breaker Felguard"), (94, 106, "Seal-Breaker Felguard"), (85, 110, "Rift Imp"))
        pack(60, (56, 84, "Whispering Eredar"), (62, 80, "Rift Imp"), (66, 84, "Rift Imp"))
        pack(60, (52, 70, "Pit Felhound"), (60, 68, "Pit Felhound"), (56, 74, "Whispering Eredar"))
        pack(60, (40, 56, "Whispering Eredar"), (26, 56, "Seal-Breaker Felguard"))
        pack(60, (62, 36, "Rift Doomguard"), (72, 34, "Rift Imp"), (70, 38, "Rift Imp"))
        pack(60, (86, 36, "Pit Felhound"), (90, 32, "Seal-Breaker Felguard"))
        pack(60, (100, 46, "Rift Doomguard"), (126, 46, "Pit Felhound"), (128, 38, "Pit Felhound"))
    else:
        pack(60, (14, 18, "Rift Imp"), (26, 22, "Rift Imp"), (30, 14, "Seal-Breaker Felguard"))
        pack(60, (56, 50, "Fallen Watcher"), (62, 46, "Whispering Eredar"))
        pack(60, (84, 50, "Fallen Watcher"), (80, 56, "Fallen Watcher"), (86, 54, "Rift Imp"))
        pack(60, (66, 92, "Rift Doomguard"), (70, 98, "Seal-Breaker Felguard"), (64, 98, "Pit Felhound"))
        pack(60, (112, 92, "Rift Doomguard"), (110, 98, "Whispering Eredar"), (118, 96, "Pit Felhound"))
        pack(60, (124, 100, "Seal-Breaker Felguard"), (122, 96, "Rift Imp"))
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
