"""
Hand-built THE FOUNDERS' DEEP, levels 21-25: the Crownlands' dungeon, under the Founders' Isles (project doc
claude/caelora_24_48_brief.md, "Dungeons on the full 1-60 path"). One map, five bosses and one heroic-only.

Kyle, 17 Dec 2026: "Make the Dungeons fun, memorable, not boring tank and spanks", and "heroics continue mechanisms of
regular dungeon but an extra boss or two in Dungeons and old bosses have stronger + new mechanics". The theme is the
place and the story; every boss asks for something different (combat/encounters/founders_deep.py).

The founders of Aurelion's great houses were laid to rest under their monuments with their house regalia, and in the
deepest chapel lies the Founders' Charter, the compact the houses' council still sits under. The Lord-Warden's
archivists are digging for it, to rewrite what the houses are owed, and the digging has woken the guardians the
founders were buried with.

A CROSS, the only cruciform plan on the route: the Ascendancy's dig breaks into the foot of a long nave, a transept
crosses it, a chapel stands at each arm, two side chapels open off the nave, and the apse at its head holds the
Charter.
    The Dig ................ the south: the Ascendancy's excavation trench, where they broke through
    The Nave ............... the long hall, the founders' guard lining it
        1 Excavation-Master Dorran Teague   runs the dig for the Lord-Warden, with his crypt hounds
    The Herald's Chapel .... the west arm of the transept
        2 The Bound Herald                   who proclaimed the founders' charges, and still does
    The Bearers' Chapel .... the east arm of the transept
        3 The Pallbearers                    four bearers who never set the bier down
    The Vigil Chapel ....... off the nave's west side
        4 Lady Ermina Vael                   the founder who keeps a vigil for the others
    The Ossuary ............ off the nave's east side (heroic only)
        The Sexton                           who buries the living with the dead
    The Apse ............... the north: the Charter's chapel, octagonal, under the founders' dome
        5 Founder Casimir Ardenne            House Ardenne's founder, risen to keep the Charter where it lies
    then the fast exit, one way, up the apse's stair and back out onto the Founders' Isles

HARD CONTRACTS (world/portal_manager.py)
  DOOR (76,129) <-> the Crownlands, the Ascendancy's dig on the Founders' Isles
  FAST_EXIT (76,0) -> the Crownlands, past Founder Casimir Ardenne
"""
from world.tilemap import Tilemap
from tools.dungeon_builder import Builder
from tools.handbuilt_lapidary import _path, _shape, _reach, _seal, _dress, _snap  # noqa: F401 (shared helpers)
from tools import handbuilt_lapidary as _LP

NAME = "The Founders' Deep"
BAKED = "assets/tiles/sky/baked_founders_deep"
REGION = "The Crownlands"
DOOR = (76, 129)
FAST_EXIT = (76, 0)

SPEC = dict(
    size=(152, 130), start=(76, 124),
    rooms={
        "The Dig":              ("lobes", [(76, 116, 14, 8), (64, 110, 6, 5), (88, 112, 6, 5)]),
        "The Nave":             ("rect", 66, 38, 86, 104, 0),
        "The Transept":         ("rect", 22, 52, 130, 66, 0),
        "The Herald's Chapel":  ("lobes", [(14, 59, 10, 10), (8, 50, 4, 4), (8, 68, 4, 4)]),
        "The Bearers' Chapel":  ("rect", 130, 46, 148, 72, 4),
        "The Vigil Chapel":     ("rect", 38, 80, 58, 98, 3),
        "The Ossuary":          ("rect", 94, 80, 114, 98, 2),
        "The Apse":             ("rect", 54, 6, 98, 36, 9),
    },
    passages=[([(76, 129), (76, 122)], 5),
              ([(76, 108), (76, 103)], 6),                       # the dig breaks into the foot of the nave
              ([(66, 90), (58, 90)], 4),                         # the nave into the vigil chapel
              ([(86, 90), (94, 90)], 4),                         # the nave into the ossuary
              ([(22, 59), (20, 59)], 6),                         # the transept into the herald's chapel
              ([(76, 38), (76, 34)], 6),                         # the nave's head into the apse
              ([(76, 8), (76, 0)], 4)],                          # past the founder: the fast exit
    cells=[(2, 104, 12, 114), (138, 10, 148, 20), (116, 100, 126, 110)],
    cell_links=[([(64, 110), (12, 109)], 2), ([(98, 20), (138, 15)], 2), ([(112, 98), (120, 101)], 2)],
    #: the nave's columns and the apse's ring of founders' statues on plinths
    pillars=([(x, y) for x in (68, 83) for y in range(42, 102, 8) if not 52 <= y <= 66]
             + [(62, 14), (88, 14), (62, 28), (88, 28)]),
    bosses=[(76, 80, "Excavation-Master Dorran Teague"), (12, 59, "The Bound Herald"),
            (140, 59, "The Pallbearers"), (48, 89, "Lady Ermina Vael"), (76, 18, "Founder Casimir Ardenne")],
    final="Founder Casimir Ardenne",
    #: heroic only (Kyle, 17 Dec 2026: "an extra boss or two in Dungeons")
    heroic_bosses=[(104, 89, "The Sexton")],
    doors=[DOOR, FAST_EXIT],
    #: (prop, x, y, height, solid)
    dressing=[("az_dig_scaffold", 66, 114, 5, True), ("az_dig_cart", 86, 118, 3, True),
              ("az_relic_crate", 70, 120, 3, True), ("ae_rubble", 82, 110, 3, False),
              ("ae_soldier_tent", 62, 112, 4, True),
              ("cs_magister_lens_statue", 72, 46, 6, True), ("cs_magister_lens_statue", 80, 70, 6, True),
              ("ae_crystal_memorial", 30, 56, 4, True), ("ae_crystal_memorial", 120, 62, 4, True),
              ("ae_crystal_memorial", 44, 62, 4, True), ("ae_crystal_memorial", 108, 56, 4, True),
              ("cs_crystal_lantern", 10, 52, 3, True), ("cs_crystal_lantern", 10, 66, 3, True),
              ("ae_crystal_stand", 136, 50, 3, True), ("ae_crystal_stand", 144, 68, 3, True),
              ("cs_cut_crystal_lantern", 42, 84, 3, True), ("cs_cut_crystal_lantern", 54, 94, 3, True),
              ("ae_crystal_memorial", 48, 84, 4, True),
              ("di_rubble", 98, 84, 3, False), ("az_relic_crate", 110, 94, 3, True),
              ("cs_quiet_lens_banner", 66, 10, 5, True), ("cs_quiet_lens_banner", 86, 10, 5, True),
              ("ae_crystal_memorial", 76, 12, 6, True), ("cs_crystal_lantern", 58, 22, 3, True),
              ("cs_crystal_lantern", 94, 22, 3, True)],
)

BOSSES = {}
SKIPPED = []


def build():
    spec = SPEC
    W, H = spec["size"]
    zone = Tilemap(NAME, W, H, "The crypt under the Founders' Isles where Aurelion's great houses laid their founders: "
                               "a long nave and a transept in a cross, a chapel at every arm, and the apse at its "
                               "head where the Founders' Charter lies. The Ascendancy's dig broke into its foot.")
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in spec["rooms"].values():
        _shape(b, r)
    for (x0, y0, x1, y1) in spec["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for pts, wdt in spec["passages"] + spec["cell_links"]:
        b.corridor(pts, width=wdt)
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
    _dress(b, spec)
    SKIPPED[:] = list(_LP.SKIPPED)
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
        if r[0] == "rect":
            zone.add_subzone(rname, r[1], r[2], r[3] - r[1] + 1, r[4] - r[2] + 1)
        else:
            xs = [cx - rx for (cx, cy, rx, ry) in r[1]] + [cx + rx for (cx, cy, rx, ry) in r[1]]
            ys = [cy - ry for (cx, cy, rx, ry) in r[1]] + [cy + ry for (cx, cy, rx, ry) in r[1]]
            zone.add_subzone(rname, min(xs), min(ys), max(xs) - min(xs) + 1, max(ys) - min(ys) + 1)
    return zone, b


def build_baked():
    return build()[0], None


def trash():
    """Packs of four and five, climbing 21 to 25. The rule (Restless Dead) raises a fallen guardian or shade once unless
    fire or holy finished it, so packs mix the founders' dead with the Ascendancy's living diggers."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    D, A, H = "Ascendancy Digger", "Ascendancy Archivist", "Crypt Hound"
    G, S, M = "Founders' Guard", "Restless Shade", "Marble Sentinel"
    # the Dig
    pack(21, (70, 114, D), (74, 112, D), (80, 116, A), (72, 118, H))
    pack(21, (84, 112, D), (88, 114, A), (86, 118, H), (82, 120, D))
    # the Nave, south of the crossing
    pack(22, (72, 98, G), (78, 98, G), (76, 94, S), (74, 102, D))
    pack(22, (72, 88, A), (80, 88, D), (76, 86, H), (78, 92, H), (74, 92, D))
    # the Transept
    pack(22, (34, 58, G), (38, 62, S), (32, 62, M), (40, 56, S))
    pack(23, (50, 58, M), (54, 62, G), (56, 56, S), (48, 62, G), (52, 64, S))
    pack(23, (98, 58, M), (102, 62, G), (104, 56, S), (96, 62, S))
    pack(23, (116, 58, G), (120, 62, M), (122, 56, S), (114, 64, G), (118, 54, S))
    # the Nave, north of the crossing
    pack(24, (72, 48, G), (80, 48, M), (76, 44, S), (74, 50, A))
    # the Apse's approach
    pack(25, (66, 30, G), (86, 30, G), (70, 26, S), (82, 26, S), (76, 32, M))
    return T


def trash_names():
    return {m for p in trash() for (_x, _y, m, _l) in p}


EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.42},
               light={"layer": "light_crystal_cave", "strength": 0.18, "breathe": 0.2},
               particles={"sprites": ["p_mote_holy", "p_dust_puff"], "count": 4, "size": 0.3, "fall": 1, "wind": 0,
                          "sway": 4, "spin": 0})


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
    print(NAME, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions), "| skipped", SKIPPED)
