"""
Hand-built THUNDER AXE FORTRESS, levels 34-38: Desolace North's dungeon, the Burning Blade's stronghold on the ridge
(claude/desolace_brief.md; Kyle, 20 Dec 2026: "Both now", Thunder Axe Fortress at about 34-38). One map, five bosses and
one more on heroic.

The canon: the fortress is older than anyone in Desolace. The Highborne built it on the ridge before the Sundering, round
a moonwell, with a library under the north wall. It stood empty for ten thousand years until the Burning Blade came west
out of Ashenvale and took it. They poisoned the moonwell to feed their warlocks, dug kennels into the ridge for their
hounds, and under the great hall they found a pit that goes down a long way. Whatever they're calling up from it is why
the fires on the ridge burn green.

Kyle, 20 Dec 2026 on caves and dungeons: "No spirals or half spirals", "Try some more creative builds", and a page of
hand-drawn cave maps for ideas. The fortress itself is built, so its rooms are built: walls cut square, then broken. What
the Blade dug is organic: the kennels are lobed burrows with stalls of rock left standing between them, and the pit is a
cavern round a fel lake with fingers of rock pushing into it.

    The Burned Gate ......... the gatehouse, its doors burned off      1 Gate-Burner Urzog
    The Outer Yard .......... the courtyard, the Blade's camp in it, broken wall lying across it in lumps
    The Kennel Cut .......... west: burrows dug into the ridge          2 Houndmaster Skarra
    The Fouled Moonwell ..... east: the old court round the well       3 Felweaver Ishkara
    The Hall of Axes ........ north: the great hall, pillared           4 Blademaster Torvash
    The Sunken Library ...... north-west, off the kennels' far burrow  Archivist Sael'thera (heroic only)
    The Fel Pit ............. under the hall, down the stair            5 Warlord Kazhrok
                              then the fast exit, east, out onto the ridge

The ways loop: the yard reaches the hall straight up the middle, round the west through the kennels, or round the east
through the moonwell court, so a party can take the first four bosses in more than one order.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (85,159) <-> Desolace North (100,22)
  FAST_EXIT (169,16) -> Desolace North, past Warlord Kazhrok
"""
from world.tilemap import Tilemap
from tools.dungeon_builder import Builder
from tools.handbuilt_lapidary import _path, _shape, _reach, _seal, _dress, _snap  # noqa: F401 (shared helpers)
from tools import handbuilt_lapidary as _LP
from tools.handbuilt_oubliette import _more_props
from tools.handbuilt_desolace_caves import chamber, rock
from tools.handbuilt_echo_caves import tube

NAME = "Thunder Axe Fortress"
BAKED = "assets/tiles/desolace/baked_thunder_axe_fortress"
REGION = "Desolace North"
DOOR = (85, 159)
FAST_EXIT = (169, 16)
LEVELS = (34, 38)

GATE = (85, 146)
KENNEL = (18, 50)
WELL = (138, 74)
HALL = (85, 56)
LIBRARY = (28, 20)
PIT = (136, 24)

SPEC = dict(
    size=(170, 160), start=(85, 155),
    rooms={
        "The Burned Gate":     ("rect", 66, 138, 104, 154, 2),
        "The Outer Yard":      ("rect", 28, 96, 142, 128, 3),
        "The Fouled Moonwell": ("rect", 118, 58, 158, 90, 7),
        "The Hall of Axes":    ("rect", 58, 40, 112, 74, 2),
        "The Sunken Library":  ("rect", 12, 10, 44, 30, 3),
    },
    #: the dug places: organic chambers (core and lobes), drawn after the built rooms
    caverns=[(24, 76, 11, 4, 701, 1.0),           # the Kennel Cut's first burrow, off the yard
             (KENNEL[0], KENNEL[1], 12, 5, 702, 1.2),   # the den where Skarra keeps the pack
             (36, 58, 7, 3, 703, 1.0),            # a side burrow, the loop round to the hall
             (PIT[0], PIT[1], 22, 7, 704, 0.8),   # the Fel Pit
             (114, 14, 8, 4, 705, 0.9)],          # the pit's west lobe
    subzones={"The Kennel Cut": (4, 34, 44, 56), "The Fel Pit": (104, 2, 62, 46)},
    passages=[([(85, 159), (85, 154)], 5),                    # in from the ridge
              ([(85, 138), (85, 128)], 5),                    # the gate into the yard
              ([(85, 96), (85, 74)], 5),                      # straight up the middle to the hall
              ([(130, 96), (134, 90)], 4),                    # the yard to the moonwell court
              ([(118, 66), (112, 62)], 4),                    # the court to the hall: the east loop
              ([(30, 98), (26, 86)], 3),                      # the yard down into the kennels
              ([(42, 58), (58, 60)], 3),                      # the side burrow out to the hall: the west loop
              ([(108, 41), (114, 34), (122, 30), (128, 28)], 4),   # the stair down to the pit
              ([(16, 38), (22, 30)], 3),                      # the kennels' far burrow up to the library
              ([(148, 16), (169, 16)], 3)],                   # past Kazhrok: the fast exit
    #: inside the dug places: the burrows joined, never just touching
    tubes=[([(24, 66), (20, 60)], 3.0, 3.2), ([(28, 70), (34, 62)], 2.8, 3.0), ([(120, 18), (116, 16)], 3.0, 3.0)],
    cells=[(148, 130, 158, 140), (4, 100, 14, 110), (160, 64, 168, 72)],
    cell_links=[([(142, 120), (148, 134)], 2), ([(28, 104), (14, 104)], 2), ([(156, 68), (162, 68)], 2)],
    #: the hall's pillars, an aisle left down the middle
    pillars=[(x, y) for x in (64, 72, 96, 104) for y in (46, 56, 66)],
    #: broken wall lying across the yard, stalls in the kennels, fingers into the pit
    rocks=[([(46, 108), (54, 112), (58, 110)], 2.0, 801), ([(112, 104), (118, 108)], 1.8, 802),
           ([(66, 118), (70, 122)], 1.6, 803), ([(100, 116), (104, 112)], 1.6, 804),
           ([(8, 46), (13, 47)], 1.3, 805), ([(8, 56), (13, 55)], 1.3, 806), ([(28, 46), (24, 48)], 1.3, 807),
           ([(134, 8), (136, 14)], 1.8, 808), ([(148, 36), (144, 32)], 1.6, 809), ([(122, 34), (126, 30)], 1.5, 810)],
    bosses=[(GATE[0], GATE[1], "Gate-Burner Urzog"), (KENNEL[0], KENNEL[1], "Houndmaster Skarra"),
            (WELL[0], WELL[1] - 8, "Felweaver Ishkara"), (HALL[0], HALL[1], "Blademaster Torvash"),
            (PIT[0] + 4, PIT[1], "Warlord Kazhrok")],
    final="Warlord Kazhrok",
    heroic_bosses=[(LIBRARY[0], LIBRARY[1], "Archivist Sael'thera")],
    doors=[DOOR, FAST_EXIT],
    dressing=[
        # the Burned Gate
        ("uc_portcullis", 85, 152, 4, False), ("tiragarde_rubble_pile", 72, 142, 3, False),
        ("bbc_fel_brazier", 76, 140, 3, True), ("bbc_fel_brazier", 94, 140, 3, True),
        ("horde_spike_banner", 100, 148, 3, True), ("burned_house_ruin", 70, 150, 4, True),
        # the Outer Yard: the Blade's camp
        ("az_ruin_wall", 36, 100, 4, True), ("ash_elven_ruin_wall", 134, 100, 4, True),
        ("bbc_fel_bonfire", 60, 104, 3, True), ("bbc_fel_bonfire", 110, 120, 3, True),
        ("bbc_fel_barrels", 40, 122, 3, True), ("orc_brazier", 124, 106, 3, True),
        ("horde_spike_banner", 76, 100, 3, True), ("horde_spike_banner", 94, 100, 3, True),
        ("loot_crate_barrel", 130, 124, 3, True), ("bbc_chains", 50, 124, 3, False),
        ("fw_highborne_column", 32, 126, 4, True), ("fw_highborne_column", 138, 126, 4, True),
        # the Kennel Cut
        ("bbc_chains", 22, 78, 3, False), ("fw_demon_bones", 18, 72, 3, False), ("orc_brazier", 30, 74, 3, True),
        ("bbc_chains", 12, 44, 3, False), ("fw_demon_bones", 24, 56, 3, False), ("na_chain_pillar", 10, 52, 3, True),
        ("fw_fel_mushrooms", 36, 60, 2, False),
        # the Fouled Moonwell
        ("ashx_corrupt_moonwell", WELL[0], WELL[1] + 2, 5, True), ("fw_highborne_arch", 124, 62, 5, True),
        ("fw_highborne_column", 152, 62, 4, True), ("fw_highborne_column", 152, 86, 4, True),
        ("fw_highborne_column", 124, 86, 4, True), ("fw_fel_crystals", 146, 70, 3, True),
        ("bbc_summon_circle", 130, 80, 3, False), ("fw_fel_obelisk", 150, 78, 4, True),
        # the Hall of Axes
        ("war_banner", 62, 44, 3, True), ("war_banner", 108, 44, 3, True), ("bbc_throne", 85, 43, 4, True),
        ("dh_weapon_rack", 62, 70, 3, True), ("dh_weapon_rack", 108, 70, 3, True),
        ("bbc_fel_brazier", 78, 64, 3, True), ("bbc_fel_brazier", 92, 64, 3, True),
        # the Sunken Library
        ("mg_elven_pillar", 16, 14, 4, True), ("mg_elven_pillar", 40, 14, 4, True),
        ("ip_elven_table", 34, 24, 3, True), ("ab_scroll_brazier", 18, 26, 3, True),
        ("fe_ruin_window", 28, 12, 4, True), ("ip_elven_rug", 22, 18, 2, False),
        # the Fel Pit
        ("fw_summoning_dais", PIT[0] + 10, PIT[1] - 4, 4, True), ("fw_demon_portal", 144, 10, 5, True),
        ("fw_fel_brazier", 124, 12, 3, True), ("bbc_fel_pylon", 150, 30, 4, True),
        ("vot_fel_crystals", 110, 10, 3, True), ("fw_demon_bones", 116, 22, 3, False)],
)

#: the fel lake in the pit, and the fouled water round the moonwell (cx, cy, rx, ry, deep)
POOLS = [(PIT[0] - 4, PIT[1] + 6, 7.0, 3.5, 0.5), (WELL[0], WELL[1] + 8, 5.0, 2.5, 0.0)]

BOSSES = {}
SKIPPED = []


def build():
    spec = SPEC
    W, H = spec["size"]
    zone = Tilemap(NAME, W, H, "The Highborne fortress on Thunder Axe Ridge, older than anything else in Desolace. The "
                               "Burning Blade hold it now: a camp in the yard, hounds in burrows dug into the ridge, "
                               "the moonwell fouled green, and under the great hall a pit that goes down a long way.")
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in spec["rooms"].values():
        _shape(b, r)
    for (cx, cy, r, lobes, seed, squash) in spec["caverns"]:
        chamber(b, cx, cy, r, lobes, seed, squash)
    for pts, w0, w1 in spec["tubes"]:
        tube(b, pts, w0, w1, ph=0.4)
    for (x0, y0, x1, y1) in spec["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for pts, wdt in spec["passages"] + spec["cell_links"]:
        b.corridor(pts, width=wdt)
    for pts, w, seed in spec["rocks"]:
        rock(zone, pts, w, seed)
    for (x, y) in spec["pillars"]:
        for yy in range(y, y + 2):
            for xx in range(x, x + 2):
                zone.collision_layer[yy][xx] = "rock"
    from tools.handbuilt_vot_caves import _apply_pools
    _apply_pools(zone, POOLS, shallow_only=False)
    for (dx, dy) in spec["doors"]:
        for yy in (dy - 1, dy, dy + 1):
            if 0 <= yy < H:
                zone.collision_layer[yy][dx] = None
        for xx in (dx - 1, dx, dx + 1):
            if 0 <= xx < W:
                zone.collision_layer[dy][xx] = None
    _seal(zone, spec["start"])
    _LP.SKIPPED.clear()
    _more_props()
    import glob
    import os
    for f in glob.glob("assets/props/interiors/*.png"):          # the library's elven furniture
        _LP._PROP_INDEX.setdefault(os.path.basename(f)[:-4], f)
    _dress(b, spec)
    SKIPPED.clear()
    SKIPPED.extend(_LP.SKIPPED)
    _seal(zone, spec["start"])
    fixed, heroic = [], []
    for (x, y, n) in spec["bosses"]:
        if not zone.is_walkable(x, y):
            raise AssertionError((NAME, "boss standing in rock", n, x, y))
        fixed.append((x, y, n))
    for (x, y, n) in spec["heroic_bosses"]:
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
        _k, x0, y0, x1, y1 = r[:5]
        zone.add_subzone(rname, x0, y0, x1 - x0 + 1, y1 - y0 + 1)
    for rname, (x0, y0, w, h) in spec["subzones"].items():
        zone.add_subzone(rname, x0, y0, w, h)
    return zone, b


def build_baked():
    return build()[0], None


GW, CT, FC = "Burning Blade Gatewatch", "Burning Blade Cutthroat", "Burning Blade Felcaller"
FH, MS, PI = "Fortress Felhound", "Moon-Drowned Sentinel", "Pit Imp"
PV, BS, IN, HE = "Pit Voidwalker", "Burning Blade Bladesworn", "Pit Infernal", "Unquiet Highborne"


def trash():
    """Packs of four and five, climbing 34 to 38. The Blade's gatewatch and cutthroats at the gate and in the yard, their
    hounds in the kennels, the drowned sentinels the moonwell won't let rest, the bladesworn in the hall, and in the pit
    whatever the felcallers have brought up."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    # the Burned Gate
    pack(34, (74, 150, GW), (78, 152, GW), (92, 152, CT), (96, 150, CT))
    # the Outer Yard
    pack(34, (40, 106, GW), (44, 102, CT), (36, 112, GW), (50, 100, CT))
    pack(35, (64, 112, GW), (70, 108, FC), (60, 116, CT), (74, 114, GW), (66, 104, FH))
    pack(35, (100, 106, GW), (106, 110, FC), (96, 112, CT), (110, 104, FH))
    pack(35, (124, 114, CT), (130, 118, GW), (120, 120, FC), (134, 112, CT), (128, 108, FH))
    # the Kennel Cut
    pack(35, (20, 78, FH), (26, 74, FH), (18, 82, CT), (28, 80, FH))
    pack(36, (34, 58, FH), (38, 56, FH), (32, 62, FC), (40, 60, FH), (32, 58, CT))
    # the Fouled Moonwell
    pack(36, (126, 82, MS), (130, 86, MS), (124, 76, FC), (132, 78, MS))
    pack(36, (146, 82, MS), (150, 74, MS), (144, 66, FC), (152, 68, MS), (148, 86, MS))
    # the Hall of Axes
    pack(37, (68, 68, BS), (74, 70, FC), (66, 62, BS), (76, 62, PI))
    pack(37, (100, 68, BS), (96, 70, FC), (104, 62, BS), (94, 62, PI), (100, 72, PI))
    pack(37, (68, 48, BS), (76, 50, PV), (100, 48, BS), (94, 50, PV))
    # the Sunken Library (on any run; its keeper only on heroic)
    pack(37, (18, 18, HE), (22, 24, MS), (36, 20, HE), (38, 26, MS))
    # the Fel Pit
    pack(38, (116, 20, PI), (120, 16, IN), (112, 14, PV), (122, 22, PI))
    pack(38, (140, 36, IN), (142, 34, PV), (132, 38, PI), (148, 22, IN), (144, 40, PI))
    return T


def trash_names():
    return {m for p in trash() for (_x, _y, m, _l) in p}


EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.3},
               light={"layer": "light_crystal_cave", "strength": 0.1, "breathe": 0.3},
               particles={"sprites": ["p_ember"], "count": 5, "size": 0.35, "fall": -3, "wind": 1, "sway": 5,
                          "spin": 0})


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
    print(NAME, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions),
          "| heroic", len(z.heroic_boss_positions), "| skipped", SKIPPED)
    bad = [(x, y, m) for p in trash() for (x, y, m, _l) in p if not z.is_walkable(x, y)]
    print("packs in rock:", bad)
