"""
Hand-built THE SPIRE'S ROOT, level 60: the third of Aurelion's three dungeons, the pure-60 one (project doc
claude/caelora_24_48_brief.md, "Aurelion's three dungeons"; Kyle's pick, 17 Dec 2026). Three floors (Kyle: "make
bigger dungeons multi-floor"), six bosses and one heroic-only.

The canon: under the Spire Palace is the crystal anchor that holds Aurelion in the sky, and the Ascendancy has made
its last push to seize it, and the city with it. THE MYSTERY PIECE (Kyle's pick, "One small piece"): the anchor is held
by three great braces, one cut for a Kharad's hands, one bored with a Veyr's wind-channels, one Aetherian. Only two
still hold. The third was cut away long ago, on purpose. Nothing more is said: no boss in the cut hall, no lore in it,
no quest about it, only the cut.

THE SPIRE'S ROOT: THE UNDERVAULTS (170x124), in at the top from the palace isle, where the Ascendancy came down
    the Breach Stair -> the Long Undervault, a nave with vaults off both sides
        1 Siege-Marshal Helmund Bramm       leads the push down through the palace's foundations
    the East Vaults (heroic only)
        Halverd, the Last Spireguard        the palace's last guard, holding the treasury vault against everyone
    -> the Foundation Gate
        2 The Root Sentinel                 the palace's oldest guardian, woken by the siege, and trusting nobody
THE SPIRE'S ROOT: THE BRACE HALLS (180x150)
    the Rotunda round the anchor's shaft, and the three brace halls off it
        3 The Stone Hand                    in the Kharad brace: the guardian made for the brace's giant hands
        4 Grand Artificer Isembard Tolle     in the Aetherian brace: cutting it, to take the anchor
    the Veyr brace's hall ends in the cut. Nothing is there.
THE SPIRE'S ROOT: THE ANCHOR HEART (170x150)
    the Long Bridge over the drop -> the Choir Ledge
        5 Cutter-General Odalys Vantren      the Ascendancy's crews at the anchor itself
    -> the Anchor Heart, a diamond of crystal round the anchor
        6 Hierarch Cassius Morvaine          leads the push, and has bound himself to the anchor to take it
    then the fast exit, one way, back up to the palace isle

HARD CONTRACTS (world/portal_manager.py)
  the Undervaults' DOOR (85,0) <-> Aurelion (112,112); STAIR_DOWN (85,123) <-> the Brace Halls' STAIR_UP (90,0);
  the Brace Halls' STAIR_DOWN (179,71) <-> the Anchor Heart's STAIR_UP (0,20); FAST_EXIT (169,95) -> Aurelion
"""
from world.tilemap import Tilemap
from tools.dungeon_builder import Builder
from tools.handbuilt_lapidary import _path, _shape, _reach, _seal, _dress, _snap  # noqa: F401 (shared helpers)
from tools import handbuilt_lapidary as _LP
from tools.handbuilt_oubliette import _more_props

NAME = "The Spire's Root"
VAULTS = NAME
BRACES = "The Spire's Root: The Brace Halls"
HEART = "The Spire's Root: The Anchor Heart"
FLOORS = (VAULTS, BRACES, HEART)
REGION = "Aurelion"
BAKED = {VAULTS: "assets/tiles/sky/baked_spires_root", BRACES: "assets/tiles/sky/baked_spires_root_braces",
         HEART: "assets/tiles/sky/baked_spires_root_heart"}
DESC = {
    VAULTS: "The Spire Palace's foundations, older than the palace on top of them: a long vaulted nave with treasuries "
            "and record vaults off both sides. The Ascendancy came down the palace's own stair, and its banners are "
            "already up.",
    BRACES: "The anchor's shaft runs straight down through a rotunda here, and off the rotunda three great halls lead "
            "to the braces that hold it. Two of the braces are still there.",
    HEART: "A long bridge over the drop, and at the end of it the anchor that holds Aurelion in the sky, in a chamber "
           "of crystal grown round it over more years than anyone has counted.",
}

DOOR = {VAULTS: (85, 0)}
STAIR_DOWN = {VAULTS: (85, 123), BRACES: (179, 71)}
STAIR_UP = {BRACES: (90, 0), HEART: (0, 20)}
FAST_EXIT = {HEART: (169, 95)}

#: walled off and baked as a drop: the anchor's shaft through the Rotunda
SHAFT = (83, 63, 97, 77)
#: the Anchor Heart: a diamond round the anchor, centre and radii, and the anchor itself (solid)
DIAMOND = (115, 95, 38, 32)
ANCHOR = (111, 91, 119, 99)


FLOOR = {
    VAULTS: dict(
        size=(170, 124), start=(85, 4),
        rooms={
            "The Breach Stair":     ("rect", 74, 2, 96, 15, 2),
            "The Long Undervault":  ("rect", 70, 16, 100, 90, 2),
            "The West Vaults":      ("rect", 46, 22, 64, 36, 1),
            "The Record Vault":     ("rect", 46, 48, 64, 62, 1),
            "The East Vaults":      ("rect", 106, 22, 124, 36, 1),
            "The Treasury Vault":   ("rect", 130, 40, 152, 58, 2),
            "The Foundation Gate":  ("rect", 62, 96, 108, 116, 3),
            "The Old Cistern":      ("rect", 18, 40, 34, 82, 2),
        },
        passages=[([(85, 0), (85, 4)], 5),
                  ([(64, 29), (70, 29)], 4), ([(64, 55), (70, 55)], 4),
                  ([(100, 29), (106, 29)], 4), ([(124, 29), (141, 29), (141, 40)], 4),
                  ([(46, 29), (26, 29), (26, 40)], 4),                  # a way round by the old cistern
                  ([(26, 82), (26, 88), (70, 88)], 4),
                  ([(85, 90), (85, 96)], 6),
                  ([(85, 116), (85, 123)], 5)],                         # down to the brace halls
        cells=[(46, 72, 56, 80), (114, 70, 124, 78), (150, 64, 158, 72)],
        cell_links=[([(56, 76), (70, 76)], 2), ([(100, 74), (114, 74)], 2), ([(141, 58), (154, 64)], 2)],
        pillars=[(74, 22), (94, 22), (74, 34), (94, 34), (74, 46), (94, 46), (74, 58), (94, 58), (74, 70), (94, 70),
                 (74, 82), (94, 82), (70, 102), (98, 102), (70, 110), (98, 110)],
        bosses=[(85, 48, "Siege-Marshal Helmund Bramm"), (85, 106, "The Root Sentinel")],
        heroic_bosses=[(141, 49, "Halverd, the Last Spireguard")],
        doors=[DOOR[VAULTS], STAIR_DOWN[VAULTS]],
        dressing=[("ab_standard", 78, 6, 4, True), ("ab_standard", 92, 6, 4, True),
                  ("ab_war_table", 84, 30, 3, True), ("ae_candelabra", 72, 40, 3, True),
                  ("ae_candelabra", 98, 40, 3, True), ("ab_knight_statue", 48, 24, 4, True),
                  ("ab_plate_shelves", 62, 24, 3, True), ("cs_scroll_crate", 50, 58, 3, True),
                  ("ab_lectern", 60, 50, 3, True), ("ab_vault_door", 150, 42, 4, True),
                  ("ab_armour_rack", 110, 24, 3, True), ("ab_lance_rack", 120, 34, 3, True),
                  ("sk_dry_fountain", 26, 60, 4, True), ("sk_broken_column", 22, 46, 4, True),
                  ("sk_ancient_arch", 85, 94, 5, False), ("ae_gold_doorway", 85, 98, 5, False),
                  ("sk_dormant_golem", 66, 112, 4, True), ("sk_dormant_golem", 104, 112, 4, True)],
    ),
    BRACES: dict(
        size=(180, 150), start=(90, 4),
        rooms={
            "The Rotunda":          ("rect", 68, 48, 112, 92, 10),
            "The Kharad Brace":     ("rect", 4, 54, 62, 88, 3),
            "The Aetherian Brace":  ("rect", 118, 58, 174, 84, 3),
            "The Veyr Brace":       ("rect", 76, 98, 104, 132, 2),
            "The Cut":              ("rect", 70, 132, 110, 146, 1),
        },
        passages=[([(90, 0), (90, 48)], 6),
                  ([(62, 71), (68, 71)], 8), ([(112, 71), (118, 71)], 8),
                  ([(90, 92), (90, 98)], 6),
                  ([(174, 71), (179, 71)], 5)],                         # down to the anchor heart
        cells=[(20, 20, 30, 30), (150, 30, 160, 40), (20, 110, 30, 120)],
        cell_links=[([(25, 30), (25, 54)], 2), ([(155, 40), (155, 58)], 2), ([(25, 88), (25, 110)], 2)],
        pillars=[(10, 60), (10, 80), (56, 60), (56, 80), (124, 62), (124, 78), (166, 62), (166, 78)],
        bosses=[(28, 71, "The Stone Hand"), (150, 71, "Grand Artificer Isembard Tolle")],
        heroic_bosses=[],
        doors=[STAIR_UP[BRACES], STAIR_DOWN[BRACES]],
        dressing=[("ff_giant_hand", 12, 70, 7, True), ("sk_giant_stair", 46, 58, 5, True),
                  ("sk_ancestor_pillar", 40, 84, 5, True), ("sk_giant_head", 18, 58, 5, True),
                  ("ae_crystal_stand", 168, 70, 4, True), ("sk_crystal_spire", 132, 64, 5, True),
                  ("ab_crane", 140, 80, 5, True), ("ab_crystal_lathe", 158, 62, 4, True),
                  ("sk_broken_channel", 84, 106, 4, True), ("vy_rune_pillar_broken", 98, 116, 4, True),
                  ("vy_rune_pillar_broken", 80, 124, 4, True), ("sk_broken_column", 100, 140, 4, False),
                  ("sk_gravity_cradle", 74, 56, 4, True), ("sk_gravity_cradle", 106, 84, 4, True)],
    ),
    HEART: dict(
        size=(170, 150), start=(4, 20),
        rooms={
            "The Long Bridge":      ("rect", 0, 17, 56, 23, 0),
            "The Choir Ledge":      ("lobes", [(66, 30, 12, 9), (76, 42, 8, 6)]),
        },
        passages=[([(0, 20), (4, 20)], 4),
                  ([(54, 20), (64, 26)], 6),                            # off the bridge onto the ledge
                  ([(80, 46), (96, 68), (106, 82)], 6),                 # down from the ledge into the heart
                  ([(153, 95), (169, 95)], 4)],                         # the fast exit
        cells=[(40, 50, 48, 58), (140, 40, 148, 48), (100, 136, 108, 144)],
        cell_links=[([(60, 36), (44, 50)], 2), ([(128, 74), (144, 48)], 2), ([(114, 122), (104, 136)], 2)],
        pillars=[(96, 80), (134, 80), (96, 108), (134, 108)],
        bosses=[(68, 30, "Cutter-General Odalys Vantren"), (115, 80, "Hierarch Cassius Morvaine")],
        heroic_bosses=[],
        doors=[STAIR_UP[HEART], FAST_EXIT[HEART]],
        dressing=[("ab_crane", 58, 24, 5, True), ("ab_crystal_lathe", 74, 26, 4, True),
                  ("ab_standard", 62, 38, 4, True), ("sk_crystal_spire", 92, 92, 5, True),
                  ("sk_crystal_spire", 138, 98, 5, True), ("sk_crystal_gold", 115, 118, 4, True),
                  ("sk_crystal_blue", 104, 74, 3, True), ("sk_crystal_blue", 128, 112, 3, True),
                  ("sk_float_crystal", 115, 100, 12, True)],          # the anchor itself, over its solid core
    ),
}

BOSSES = {}
SKIPPED = []


def _diamond(b, zone):
    cx, cy, rx, ry = DIAMOND
    for y in range(zone.height):
        for x in range(zone.width):
            if abs(x - cx) / rx + abs(y - cy) / ry <= 1.0:
                b._open(x, y)


def build_floor(name):
    spec = FLOOR[name]
    W, H = spec["size"]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    if name == HEART:
        _diamond(b, zone)
    for r in spec["rooms"].values():
        _shape(b, r)
    for (x0, y0, x1, y1) in spec["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for pts, wdt in spec["passages"] + spec["cell_links"]:
        b.corridor(pts, width=wdt)
    walled = {BRACES: [SHAFT], HEART: [ANCHOR]}.get(name, [])
    for (x0, y0, x1, y1) in walled:                    # the shaft and the anchor: nobody walks there
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                zone.collision_layer[y][x] = "rock"
    for (x, y) in spec["pillars"]:
        for yy in range(y, y + 2):
            for xx in range(x, x + 2):
                zone.collision_layer[yy][xx] = "rock"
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
    _dress(b, spec)
    SKIPPED.extend((name,) + s for s in _LP.SKIPPED)
    _seal(zone, spec["start"])
    fixed, heroic = [], []
    for (x, y, n) in spec["bosses"]:
        if not zone.is_walkable(x, y):
            raise AssertionError((name, "boss standing in rock", n, x, y))
        fixed.append((x, y, n))
    for (x, y, n) in spec["heroic_bosses"]:
        if not zone.is_walkable(x, y):
            raise AssertionError((name, "heroic boss standing in rock", n, x, y))
        heroic.append((x, y, n))
    zone.heroic_boss_positions = heroic
    for (x, y, n) in fixed + heroic:
        BOSSES[n] = (name, x, y)
    zone.boss_position = fixed[-1][:2]
    zone.boss_positions = list(fixed)
    zone.chest_spots = [((x0 + x1) // 2, (y0 + y1) // 2) for (x0, y0, x1, y1) in spec["cells"]]
    seen = _reach(zone, spec["start"])
    missing = [t for t in fixed + heroic + [(x, y, "chest") for (x, y) in zone.chest_spots]
               + [(d[0], d[1], "door") for d in spec["doors"]] if (t[0], t[1]) not in seen]
    if missing:
        raise AssertionError((name, "unreachable", missing))
    zone.add_subzone(name, 0, 0, W, H)
    for rname, r in spec["rooms"].items():
        if r[0] == "rect":
            _k, x0, y0, x1, y1 = r[:5]
        else:
            x0 = min(cx - rx for (cx, cy, rx, ry) in r[1])
            x1 = max(cx + rx for (cx, cy, rx, ry) in r[1])
            y0 = min(cy - ry for (cx, cy, rx, ry) in r[1])
            y1 = max(cy + ry for (cx, cy, rx, ry) in r[1])
        zone.add_subzone(rname, x0, y0, x1 - x0 + 1, y1 - y0 + 1)
    if name == HEART:
        cx, cy, rx, ry = DIAMOND
        zone.add_subzone("The Anchor Heart", cx - rx, cy - ry, 2 * rx + 1, 2 * ry + 1)
    return zone, b


def build_all():
    BOSSES.clear()
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


def build_vaults_baked():
    return build_floor(VAULTS)[0], None


def build_braces_baked():
    return build_floor(BRACES)[0], None


def build_heart_baked():
    return build_floor(HEART)[0], None


def trash(name):
    """Packs of four and five, all 60. The Ascendancy's push all the way down, and what the push woke up: the palace's
    own guardians in the Undervaults, the braces' stone in the halls, the anchor's crystal at the heart."""
    T = []

    def pack(*spots):
        T.append([(x, y, m, 60) for (x, y, m) in spots])

    if name == VAULTS:
        VG, SP, RW = "Ascendancy Vanguard", "Ascendancy Vault-Sapper", "Undervault Warden"
        pack((80, 10, VG), (90, 10, VG), (84, 13, SP), (88, 7, SP))
        pack((78, 26, VG), (90, 28, SP), (84, 24, VG), (86, 36, RW), (80, 32, SP))
        pack((52, 28, RW), (58, 32, RW), (50, 34, SP), (60, 26, VG))
        pack((112, 28, VG), (118, 30, SP), (114, 34, VG), (120, 26, RW))
        pack((80, 66, RW), (90, 64, RW), (84, 72, VG), (86, 78, SP), (78, 76, RW))
        pack((24, 52, RW), (28, 64, RW), (22, 72, SP), (30, 76, VG))
    elif name == BRACES:
        BC, LA, BG = "Ascendancy Brace-Cutter", "Ascendancy Lens-Adept", "Brace-Stone Golem"
        pack((88, 20, BC), (92, 26, LA), (88, 32, BC), (92, 40, LA))
        pack((80, 54, BG), (100, 54, BC), (74, 86, LA), (104, 86, BG), (90, 52, BC))
        pack((48, 64, BG), (52, 76, BG), (40, 70, BG), (56, 70, BC))
        pack((126, 70, BC), (136, 74, LA), (132, 78, BC), (138, 70, LA), (128, 66, BC))
        pack((86, 104, BG), (94, 110, BG), (88, 118, BC), (92, 124, LA))
    else:
        AB, CS, HE = "Ascendancy Anchor-Binder", "Choir Shard", "Heart-Crystal Elemental"
        pack((10, 20, AB), (18, 19, AB), (26, 21, CS), (34, 20, CS))
        pack((60, 26, AB), (72, 34, CS), (58, 34, AB), (70, 38, CS), (66, 38, AB))
        pack((100, 94, HE), (104, 88, CS), (102, 100, CS), (106, 92, HE))
        pack((130, 90, HE), (136, 96, CS), (128, 100, HE), (122, 108, CS), (140, 94, AB))
        pack((104, 112, HE), (110, 118, CS), (118, 114, AB), (112, 106, HE))
    return T


def trash_names():
    return {m for f in FLOORS for p in trash(f) for (_x, _y, m, _l) in p}


EFFECTS = {
    VAULTS: dict(shade={"layer": "shade_cave_vignette", "strength": 0.24},
                 light={"layer": "light_crystal_cave", "strength": 0.14, "breathe": 0.2},
                 particles={"sprites": ["p_dust_puff"], "count": 4, "size": 0.3, "fall": 1, "wind": 0, "sway": 4,
                            "spin": 0}),
    BRACES: dict(shade={"layer": "shade_cave_vignette", "strength": 0.26},
                 light={"layer": "light_crystal_cave", "strength": 0.16, "breathe": 0.25},
                 particles={"sprites": ["p_dust_puff"], "count": 3, "size": 0.3, "fall": 1, "wind": 1, "sway": 4,
                            "spin": 0}),
    HEART: dict(shade={"layer": "shade_cave_vignette", "strength": 0.2},
                light={"layer": "light_crystal_cave", "strength": 0.24, "breathe": 0.35},
                particles={"sprites": ["p_mote_holy"], "count": 5, "size": 0.3, "fall": 0, "wind": 0, "sway": 6,
                           "spin": 0}),
}


def generate_floor(name):
    zone, _b = build_floor(name)
    from world.dungeon_packs import attach_packs
    spec = FLOOR[name]
    avoid = list(spec["doors"]) + [tuple(b[:2]) for b in zone.boss_positions + zone.heroic_boss_positions]
    attach_packs(zone, [_snap(zone, p) for p in trash(name)], avoid=avoid)
    from tools.handbuilt_vot_caves import register_baked
    register_baked(zone, BAKED[name])
    for (x, y) in zone.chest_spots:
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    for k, v in EFFECTS[name].items():
        setattr(zone, k, dict(v))
    return zone


if __name__ == "__main__":
    zs = build_all()
    for f, z in zs.items():
        walk = sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width))
        bad = sum(not z.is_walkable(x, y) for p in trash(f) for (x, y, m, l) in p)
        print(f, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions),
              "| heroic", len(z.heroic_boss_positions), "| packs off floor", bad)
    print("skipped", SKIPPED)
