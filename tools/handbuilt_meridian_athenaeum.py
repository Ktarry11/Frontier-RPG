"""
Hand-built THE MERIDIAN ATHENAEUM, levels 18-23: the Lenswold's dungeon, the sealed academy at the top of the slope,
its door behind the Warden Line (docs/lenswold_brief.md). Two layers, two maps, one dungeon.

Kyle, 28 Nov 2026: "This place can have a lvl 18-23 sprawling dungeon. Maybe 9 bosses, so large", "Two layers for it.
5 and 4", and on shapes, "some is fine bro, just not all or nothing...variety". So each room is the shape of what it
was: a stepped lecture theatre, a round observatory dome, a long pillared library, a works hall with bays, a square
court; and below, a grid of sealed labs, a natural breach the Gnawers came in by, one long instrument hall, and an
eight-sided vault.

THE ACADEMY (170x140), 18-21: the upper layer, the part that started working again on its own. In at the bottom from
the Athenaeum's door; the halls loop, so a party can take the bosses in more than one order; down by the stair behind
the Dean's Court.
        1 The Proctor              the exam construct, still invigilating: silences, locks the doors
        2 Astronomer Venn's Echo   the observatory's last astronomer, reading a sky that's fallen
        3 The Keeper of the Index  a golem of catalogue cards: calls the books off the shelves
        4 The Masterwork           the artificers' last great construct, never switched off
        5 Dean Aurelian Vey        the dean who ordered the doors shut, and stayed behind them

THE SEALED WING (160x130), 21-23: the lower layer, the part its scholars sealed off first.
        6 The Founding Specimen    the first thing the specimen labs ever kept, in the sealed labs' grid
        7 The Breach-Queen         where the Gnawers broke in from below, in the natural breach
        8 The Downward Lens        the great instrument the Athenaeum built to look down, in the long hall
        9 Archmagister Solenne     the founder, who sealed the Athenaeum with herself inside to hold what it found
    then the fast exit, one way, out to the Athenaeum's door

HARD CONTRACTS (world/portal_manager.py)
  DOOR (85,139) <-> the Lenswold (100,200)
  STAIR_DOWN (85,2) on the Academy <-> STAIR_UP (20,2) on the Sealed Wing
  FAST_EXIT (158,111) on the Sealed Wing -> the Lenswold, past Archmagister Solenne
"""
import os
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

NAME = "The Meridian Athenaeum"
ACADEMY, SEALED = NAME, "The Meridian Athenaeum: The Sealed Wing"
FLOORS = (ACADEMY, SEALED)
BAKED = {ACADEMY: "assets/tiles/caelora/baked_athenaeum_academy",
         SEALED: "assets/tiles/caelora/baked_athenaeum_sealed_wing"}
REGION = "The Lenswold"

DOOR = (85, 139)
STAIR_DOWN = (85, 2)
STAIR_UP = (20, 2)
FAST_EXIT = (158, 111)
_DIRS = ("assets/tiles/caelora/props/", "assets/tiles/sky/props/", "assets/buildings/")

#: the sealed labs' grid on the lower layer: the benches and partitions left standing between the aisles
LAB_BLOCKS = [(50, 10, 58, 16), (64, 10, 72, 16), (78, 10, 86, 16), (50, 26, 58, 32), (64, 26, 72, 32),
              (78, 26, 86, 32)]

FLOOR = {
    ACADEMY: dict(
        size=(170, 140), start=(85, 134),
        rooms={
            "The Entrance Hall":     ("rect", 64, 112, 106, 136, 3),
            "The Lecture Theatre":   ("lobes", [(40, 94, 22, 13), (40, 104, 14, 6)]),
            "The Observatory Dome":  ("lobes", [(130, 92, 17, 15)]),
            "The Great Library":     ("rect", 18, 28, 80, 62, 2),
            "The Artifice Works":    ("rect", 100, 24, 152, 56, 2),
            "The Dean's Court":      ("rect", 68, 4, 102, 20, 2),
            "The Reading Room":      ("rect", 86, 64, 104, 80, 1),
        },
        passages=[([(85, 139), (85, 134)], 2),                   # the door, in from the terrace
                  ([(66, 122), (52, 108)], 2),                   # the hall to the theatre
                  ([(104, 122), (120, 106)], 2),                 # the hall to the dome
                  ([(40, 81), (40, 62)], 2),                     # the theatre up to the library
                  ([(130, 77), (128, 56)], 2),                   # the dome up to the works
                  ([(80, 46), (100, 46)], 2),                    # the library across to the works
                  ([(95, 112), (95, 80)], 1),                    # the hall up to the reading room
                  ([(95, 64), (95, 56)], 1),                     # and on into the works' south door
                  ([(70, 30), (76, 20)], 2),                     # the library up to the court
                  ([(104, 26), (98, 20)], 2),                    # the works up to the court
                  ([(85, 4), (85, 2)], 2)],                      # the stair down, behind the court
        cells=[(6, 100, 16, 110), (152, 96, 162, 106), (148, 30, 160, 40)],
        cell_links=[([(16, 103), (22, 99), (26, 97)], 1), ([(146, 100), (152, 100)], 1), ([(150, 36), (148, 36)], 1)],
        blocks=[],
        pillars=[(26, 34), (26, 44), (26, 54), (40, 34), (40, 44), (40, 54), (58, 34), (58, 44), (58, 54),
                 (72, 34), (72, 54), (110, 30), (110, 50), (126, 30), (126, 50), (142, 50)],
        bosses=[(40, 90, "The Proctor"), (130, 98, "Astronomer Venn's Echo"), (50, 32, "The Keeper of the Index"),
                (126, 40, "The Masterwork"), (85, 9, "Dean Aurelian Vey")],
        final="Dean Aurelian Vey",
        doors=[DOOR, STAIR_DOWN],
        dressing=[("ae_grand_stair", 85, 134, 4, False), ("ae_winged_column", 70, 118, 6, True),
                  ("ae_winged_column", 100, 118, 6, True), ("ae_magister_statue", 85, 116, 6, True),
                  ("ab_lectern", 40, 84, 3, True), ("ae_bench", 30, 100, 2, False), ("ae_bench", 50, 100, 2, False),
                  ("ae_great_telescope", 130, 84, 6, True), ("ae_astrolabe", 118, 96, 4, True),
                  ("cs_orrery", 142, 96, 4, True),
                  ("cs_floating_books", 34, 40, 2, False), ("cs_floating_books", 66, 50, 2, False),
                  ("cs_scroll_crate", 76, 58, 3, True),
                  ("ae_construct_cradle", 116, 44, 4, True), ("ab_crystal_lathe", 140, 30, 4, True),
                  ("ab_broken_construct", 106, 52, 3, True),
                  ("ae_light_fountain", 95, 72, 3, True),
                  ("cs_scholar_statue", 74, 8, 4, True), ("cs_scholar_statue", 96, 8, 4, True)],
    ),
    SEALED: dict(
        size=(160, 130), start=(20, 6),
        rooms={
            "The Quarantine Stair":      ("rect", 8, 4, 34, 24, 2),
            "The Sealed Laboratories":   ("rect", 44, 6, 92, 36, 0),
            "The Gnawer Breach":         ("lobes", [(124, 42, 15, 11), (136, 58, 11, 9), (116, 54, 7, 6)]),
            "The Instrument of the Deep": ("rect", 36, 70, 126, 86, 2),
            "The Founders' Vault":       ("rect", 40, 96, 140, 126, 8),
        },
        passages=[([(20, 2), (20, 8)], 2),                       # down from the stair
                  ([(34, 14), (44, 14)], 2),                     # the stair to the labs
                  ([(92, 22), (110, 36)], 2),                    # the labs out to the breach
                  ([(60, 36), (60, 70)], 2),                     # the labs down to the instrument hall
                  ([(132, 66), (118, 72)], 2),                   # the breach down to the instrument hall
                  ([(82, 86), (82, 96)], 3),                     # the hall into the vault
                  ([(140, 111), (158, 111)], 2)],                # past Solenne: the fast exit
        cells=[(10, 34, 22, 44), (140, 76, 152, 86), (24, 104, 34, 114)],
        cell_links=[([(16, 24), (16, 34)], 1), ([(126, 80), (140, 80)], 1), ([(34, 110), (40, 110)], 1)],
        blocks=LAB_BLOCKS,
        pillars=[(56, 74), (56, 82), (76, 74), (76, 82), (92, 74), (92, 82), (108, 74), (108, 82)],
        bosses=[(88, 20, "The Founding Specimen"), (136, 56, "The Breach-Queen"), (82, 78, "The Downward Lens"),
                (128, 111, "Archmagister Solenne")],
        final="Archmagister Solenne",
        doors=[STAIR_UP, FAST_EXIT],
        dressing=[("cs_vault_door_white", 20, 22, 4, False), ("cs_specimen_case", 61, 22, 3, True),
                  ("cs_specimen_case", 75, 22, 3, True), ("ab_quench_tank", 90, 10, 4, True),
                  ("cs_lab_bench", 47, 34, 3, True), ("cs_gnawer_burrow", 128, 36, 3, False),
                  ("cs_gnawed_root", 112, 52, 4, True), ("cs_gnawer_burrow", 142, 64, 3, False),
                  ("cs_lens_telescope", 82, 72, 5, True), ("cs_broken_lens", 46, 76, 3, True),
                  ("cs_crystal_sundial", 118, 80, 3, True),
                  ("ae_crystal_stand", 60, 104, 3, True), ("ae_crystal_stand", 104, 104, 3, True),
                  ("cs_magister_lens_statue", 82, 118, 6, True), ("ae_candelabra", 50, 118, 3, True),
                  ("ae_candelabra", 114, 118, 3, True), ("ae_grand_stair", 150, 111, 4, False)],
    ),
}

BOSSES = {}


def _path(name):
    for d in _DIRS:
        if os.path.exists(f"{d}{name}.png"):
            return f"{d}{name}.png"
    raise FileNotFoundError(name)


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
    for (name, x, y, h, solid) in spec["dressing"]:
        spot = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-3, 4) for dx in range(-3, 4)
                    if z.is_walkable(x + dx, y + dy)), default=None)
        if spot is None:
            raise AssertionError((z.name, "prop with no floor within reach", name, x, y))
        b.prop(_path(name), spot[1], spot[2], h, solid=solid, fraction=0.3)


def build_floor(name):
    spec = FLOOR[name]
    W, H = spec["size"]
    zone = Tilemap(name, W, H, {
        ACADEMY: "The Meridian Athenaeum, shut four hundred years and working again on its own: lecture theatre, "
                 "observatory, library and works, still keeping their hours.",
        SEALED: "The wing the Athenaeum's scholars sealed off first: the labs, the breach where something came up "
                "from below, the instrument they built to look down, and the founder's vault.",
    }[name])
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in spec["rooms"].values():
        _shape(b, r)
    for (x0, y0, x1, y1) in spec["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for pts, wdt in spec["passages"] + spec["cell_links"]:
        b.corridor(pts, width=wdt)
    for (x0, y0, x1, y1) in spec.get("blocks", []):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                zone.collision_layer[yy][xx] = "rock"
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


def build_academy_baked():
    return build_floor(ACADEMY)[0], None


def build_sealed_baked():
    return build_floor(SEALED)[0], None


def _trash(name):
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    if name == ACADEMY:
        # the Entrance Hall
        pack(18, (74, 128, "Athenaeum Doorwarden"), (78, 126, "Lecture Hall Phantom"), (72, 124, "Lecture Hall Phantom"))
        pack(18, (98, 128, "Athenaeum Doorwarden"), (94, 124, "Lecture Hall Phantom"), (100, 124, "Lecture Hall Phantom"))
        # the Lecture Theatre's tiers
        pack(18, (28, 96, "Lecture Hall Phantom"), (30, 102, "Lecture Hall Phantom"), (26, 100, "Athenaeum Doorwarden"))
        pack(19, (52, 96, "Lecture Hall Phantom"), (54, 102, "Waking Page Golem"), (50, 100, "Lecture Hall Phantom"))
        # the Observatory Dome
        pack(19, (120, 100, "Fallen Starlight"), (122, 104, "Fallen Starlight"), (118, 96, "Athenaeum Doorwarden"))
        pack(19, (140, 100, "Fallen Starlight"), (142, 92, "Spark-Arm Prototype"), (138, 104, "Fallen Starlight"))
        # the Reading Room
        pack(19, (92, 72, "Loose Bookswarm"), (98, 74, "Loose Bookswarm"), (94, 68, "Athenaeum Ink Thrall"))
        # the Great Library, between the shelves
        pack(20, (32, 50, "Waking Page Golem"), (34, 56, "Loose Bookswarm"), (30, 46, "Athenaeum Ink Thrall"))
        pack(20, (64, 40, "Waking Page Golem"), (66, 46, "Athenaeum Ink Thrall"), (62, 36, "Loose Bookswarm"))
        pack(20, (48, 58, "Loose Bookswarm"), (52, 60, "Loose Bookswarm"), (46, 56, "Athenaeum Ink Thrall"))
        # the Artifice Works
        pack(20, (106, 40, "Artifice Apprentice"), (112, 36, "Spark-Arm Prototype"), (104, 34, "Artifice Apprentice"))
        pack(20, (140, 42, "Artifice Apprentice"), (144, 38, "Spark-Arm Prototype"), (138, 46, "Artifice Apprentice"))
        pack(21, (118, 52, "Spark-Arm Prototype"), (134, 52, "Artifice Apprentice"), (126, 52, "Artifice Apprentice"))
        # the Dean's Court
        pack(21, (74, 14, "Fellow's Revenant"), (78, 16, "Fellow's Revenant"), (72, 10, "Athenaeum Doorwarden"))
        pack(21, (96, 14, "Fellow's Revenant"), (92, 16, "Athenaeum Ink Thrall"), (98, 10, "Athenaeum Doorwarden"))
    else:
        # the Quarantine Stair
        pack(21, (16, 16, "Sealed Specimen"), (24, 18, "Lab Homunculus"), (20, 14, "Lab Homunculus"))
        # the Sealed Laboratories' aisles
        pack(21, (48, 22, "Sealed Specimen"), (50, 20, "Lab Homunculus"), (46, 24, "Lab Homunculus"))
        pack(21, (62, 20, "Sealed Specimen"), (68, 20, "Lab Homunculus"), (66, 24, "Sealed Specimen"))
        pack(22, (76, 34, "Sealed Specimen"), (80, 34, "Founder's Warden"), (74, 34, "Lab Homunculus"))
        pack(22, (62, 8, "Founder's Warden"), (68, 8, "Sealed Specimen"), (74, 8, "Lab Homunculus"))
        # the Gnawer Breach
        pack(22, (116, 40, "Breach Gnawer"), (120, 44, "Breach Gnawer"), (114, 46, "Breach Spitter"))
        pack(22, (130, 36, "Breach Gnawer"), (134, 40, "Breach Spitter"), (128, 42, "Breach Gnawer"))
        pack(22, (118, 56, "Breach Spitter"), (114, 54, "Breach Gnawer"), (116, 58, "Breach Gnawer"))
        # the Instrument of the Deep
        pack(22, (44, 78, "Deep-Lens Shard"), (48, 74, "Deep-Lens Shard"), (46, 82, "Founder's Warden"))
        pack(22, (64, 78, "Sealed Fellow"), (68, 74, "Deep-Lens Shard"), (66, 82, "Sealed Fellow"))
        pack(23, (100, 78, "Deep-Lens Shard"), (104, 74, "Sealed Fellow"), (102, 82, "Founder's Warden"))
        pack(23, (118, 78, "Breach Gnawer"), (120, 82, "Deep-Lens Shard"), (114, 74, "Breach Spitter"))
        # the Founders' Vault
        pack(23, (56, 110, "Founder's Warden"), (60, 114, "Sealed Fellow"), (54, 116, "Founder's Warden"))
        pack(23, (82, 104, "Sealed Fellow"), (86, 108, "Founder's Warden"), (78, 108, "Sealed Fellow"))
        pack(23, (104, 116, "Founder's Warden"), (108, 112, "Sealed Fellow"), (100, 112, "Sealed Fellow"))
    return T


def trash_names():
    return {m for floor in FLOORS for p in _trash(floor) for (_x, _y, m, _l) in p}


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


EFFECTS = {ACADEMY: dict(shade={"layer": "shade_cave_vignette", "strength": 0.35},
                         light={"layer": "light_crystal_cave", "strength": 0.28, "breathe": 0.25},
                         particles={"sprites": ["p_mote_arcane"], "count": 6, "size": 0.4, "fall": -4, "wind": 0,
                                    "sway": 8, "spin": 0}),
           SEALED: dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                        light={"layer": "light_crystal_cave", "strength": 0.24, "breathe": 0.35},
                        particles={"sprites": ["p_mote_arcane"], "count": 5, "size": 0.4, "fall": 6, "wind": 0,
                                   "sway": 4, "spin": 0})}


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
    for k, v in EFFECTS[name].items():
        setattr(zone, k, dict(v))
    return zone


if __name__ == "__main__":
    for n in FLOORS:
        z, _b = build_floor(n)
        walk = sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions))
