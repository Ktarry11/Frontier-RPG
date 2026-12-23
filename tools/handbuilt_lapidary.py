"""
Hand-built THE LAPIDARY, levels 13-16: Caelora's dungeon for the 12-17 gap, under the South Shardcut (project doc
claude/caelora_24_48_brief.md, "Dungeons on the full 1-60 path"). One map, five bosses.

Kyle, 17 Dec 2026: "Make the Dungeons fun, memorable, not boring tank and spanks", and on the old ones: "Dungeons are
'themes' which feels like every boss is the same. If the theme is disease, every boss drops a disease." So the theme is
the place and the story, and every boss here asks for something different (combat/encounters/lapidary.py).

Nine hundred years ago the Aetherians faceted the great anchor-stones here, in cutting halls under the gorge, and sealed
them when the seam moved on. The Splitstone crews blasted their way in from the South Shardcut's north wall to strip the
old cut stone, and the blasting has woken the works.

A RING round a sealed hall: the Breach Camp at the foot, then a loop you can walk either way (the Cutting Floor, the
Wash Pits in the middle, the Singing Gallery across the top), and off the gallery's far end the Grand Lens Hall, an
octagon cut like the stone it was built to shape.
    The Blast Hole ........ the south-west: the crews' way in, raw rubble and spoil
    The Breach Camp ....... the crews' camp in the first hall, tarps and powder
        1 Shotfirer Ness Callow       who blasted the way in, and hasn't put the fuses down since
    The Cutting Floor ..... the south: the long floor where the anchors were cut, the saws still standing
        2 The Old Faceter             a cutting engine nine hundred years old, and still running
    The Wash Pits ......... the middle: where the cutting water and the grit ran off
        3 The Slurry                  grit and cutting-water that got up and walked
    The Singing Gallery ... the north: the long gallery where the stones were tuned by ear
        4 Glass-Singer Ilsa Moor      the crews' finder, who hears the seam and has started to answer it
    The Grand Lens Hall ... the east: the octagon under the great lens
        5 Crew-Boss Maud Varrow       who runs the Splitstone crews, and means to carry the last uncut anchor-stone out
  heroic only (Kyle, 17 Dec 2026: "an extra boss or two in Dungeons"):
        The Lens-Warden               in the passage to the lens hall: it kept the halls shut for nine hundred years
        Tunnel-Mother Krick           in the Wash Pits' upper pool, where a Gnawer has chewed up from below
    then the fast exit, one way, out of the hall's east door and back up into the gorge

HARD CONTRACTS (world/portal_manager.py)
  DOOR (12,111) <-> the South Shardcut, the blast hole in the gorge's north wall
  FAST_EXIT (149,56) -> the South Shardcut, past Maud Varrow
"""
import os
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

NAME = "The Lapidary"
BAKED = "assets/tiles/sky/baked_lapidary"
REGION = "The South Shardcut"
DOOR = (12, 111)
FAST_EXIT = (149, 56)
_DIRS = ("assets/tiles/caelora/props/", "assets/tiles/sky/props/", "assets/buildings/")
_PROP_INDEX = {}

SPEC = dict(
    size=(150, 112), start=(12, 106),
    rooms={
        "The Blast Hole":       ("lobes", [(12, 100, 7, 6), (20, 94, 6, 5)]),
        "The Breach Camp":      ("rect", 8, 62, 38, 88, 3),
        "The Cutting Floor":    ("rect", 44, 76, 102, 96, 2),
        "The Wash Pits":        ("lobes", [(62, 48, 12, 9), (84, 52, 11, 9), (72, 38, 8, 5)]),
        "The Singing Gallery":  ("rect", 18, 8, 102, 24, 3),
        "The Grand Lens Hall":  ("rect", 112, 30, 146, 82, 9),
    },
    passages=[([(12, 111), (12, 104)], 5),
              ([(20, 90), (22, 88)], 6),                         # up out of the blast hole into the camp
              ([(38, 82), (44, 82)], 6),                         # the camp east onto the cutting floor
              ([(20, 62), (20, 24)], 5),                         # the camp's back stair north to the gallery
              ([(72, 76), (72, 58)], 5),                         # the cutting floor up into the wash pits
              ([(84, 44), (84, 24)], 5),                         # the wash pits up into the gallery
              ([(102, 16), (128, 16), (128, 30)], 6),            # the gallery's far end round to the lens hall
              ([(146, 56), (149, 56)], 4)],                      # past Maud: the fast exit
    cells=[(2, 40, 10, 48), (106, 84, 114, 92), (136, 10, 146, 20)],
    cell_links=[([(10, 44), (18, 44)], 2), ([(102, 88), (107, 88)], 2), ([(131, 15), (137, 15)], 2)],
    #: the cutting floor's saw-bed posts, and a ring of crystal columns round the lens
    pillars=([(x, y) for x in range(52, 100, 10) for y in (79, 92)]
             + [(120, 40), (138, 40), (120, 72), (138, 72), (116, 56), (142, 56)]),
    bosses=[(26, 72, "Shotfirer Ness Callow"), (94, 86, "The Old Faceter"), (70, 50, "The Slurry"),
            (60, 14, "Glass-Singer Ilsa Moor"), (129, 56, "Crew-Boss Maud Varrow")],
    final="Crew-Boss Maud Varrow",
    #: heroic only (Kyle, 17 Dec 2026: "an extra boss or two in Dungeons"): empty chambers on a normal run
    heroic_bosses=[(128, 26, "The Lens-Warden"), (72, 37, "Tunnel-Mother Krick")],
    doors=[DOOR, FAST_EXIT],
    #: (prop, x, y, height, solid)
    dressing=[("gz_cave_in_rubble", 6, 96, 4, True), ("ae_rubble", 26, 98, 3, False),
              ("cs_bandit_tarp_tent", 14, 66, 5, True), ("cs_bandit_tarp_tent", 32, 66, 5, True),
              ("gob_dynamite_crate", 12, 80, 2, True), ("gob_explosive_barrels", 34, 84, 3, True),
              ("cs_tarp_crates", 30, 76, 3, True), ("cs_crystal_haul_cart", 16, 84, 3, True),
              ("cs_crystal_saw_frame", 56, 86, 6, True), ("cs_crystal_saw_rig", 76, 86, 6, True),
              ("ab_crystal_lathe", 88, 80, 4, True), ("kh_quarry_blocks", 64, 92, 3, True),
              ("cs_crystal_winch", 100, 92, 4, True), ("cs_crystal_haul_cart", 48, 92, 3, True),
              ("cs_sluice_gate", 72, 60, 4, True), ("cs_valve_wheel", 90, 58, 2, True),
              ("cs_pool_rim", 56, 44, 2, False), ("cs_pool_rim", 88, 50, 2, False),
              ("ae_lens_bench", 30, 12, 3, True), ("ae_lens_bench", 46, 20, 3, True),
              ("cs_crystal_burst", 76, 10, 4, True), ("cs_cut_crystal_lantern", 96, 12, 3, True),
              ("cs_crystal_lantern", 22, 20, 3, True), ("ae_crystal_stand", 66, 20, 3, True),
              ("cs_broken_lens", 129, 46, 8, True), ("cs_magister_lens_statue", 118, 36, 6, True),
              ("cs_magister_lens_statue", 140, 76, 6, True), ("cs_crystal_dark", 140, 34, 4, True),
              ("cs_crystal_dark", 118, 78, 4, True), ("ae_crystal_crates", 136, 66, 3, True)],
)

BOSSES = {}
#: props that found no floor (the content check fails on any)
SKIPPED = []


def _path(name):
    for d in _DIRS:
        if os.path.exists(f"{d}{name}.png"):
            return f"{d}{name}.png"
    if name not in _PROP_INDEX and "" not in _PROP_INDEX:        # "" marks that everything's been looked through once
        _PROP_INDEX[""] = ""
        import glob
        for where in ("assets/tiles/*/props/*.png", "assets/tiles/*_props/*.png", "assets/tiles/*/*_props/*.png", "assets/tiles/*/*/props/*.png"):
            for p in sorted(glob.glob(where)):
                _PROP_INDEX.setdefault(os.path.basename(p)[:-4], p)
    if name in _PROP_INDEX:
        return _PROP_INDEX[name]
    raise FileNotFoundError(name)


def _more_props():
    """Also the cave props' bones, Ragefire's shackles and Scholomance's cages and jars: _path only reads assets/tiles/*/props."""
    import glob
    for pat in ("assets/tiles/*/props/*.png", "assets/tiles/cave_props/*.png", "assets/tiles/dungeon_props/*.png",
                "assets/tiles/plaguelands/dungeon_props/*.png"):
        for f in glob.glob(pat):
            _PROP_INDEX.setdefault(os.path.basename(f)[:-4], f)


def _shape(b, spec):
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        b.rect(x0, y0, x1, y1, chamfer=(spec[5] if len(spec) > 5 else 0))
    else:
        b.lobes(spec[1])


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
            SKIPPED.append((name, x, y))
            continue
        b.prop(_path(name), spot[1], spot[2], h, solid=solid, fraction=0.3)


def build():
    spec = SPEC
    W, H = spec["size"]
    zone = Tilemap(NAME, W, H, "The Aetherians' first cutting halls under the Shardcut, where the great anchor-stones "
                               "were faceted nine hundred years ago: a ring of halls round a sealed octagon under the "
                               "great lens, blasted open again by the Splitstone crews.")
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
    SKIPPED.clear()
    _dress(b, spec)
    _seal(zone, spec["start"])
    fixed = []
    for (x, y, n) in spec["bosses"]:
        if not zone.is_walkable(x, y):
            raise AssertionError((NAME, "boss standing in rock", n, x, y))
        fixed.append((x, y, n))
    heroic = []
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
    """Packs of four and five (Kyle: dungeon trash comes in packs of 4-5), climbing 13 to 16. Ringing Stone (the
    dungeon's rule) makes every pack a question of kill order, so each mixes something fragile with something tough."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    C, B, L = "Splitstone Breacher", "Splitstone Blaster", "Splitstone Watchman"
    S, D, G, W = "Facet Sentinel", "Polishing Drone", "Lapidary Shardling", "Silt Crawler"
    # the Blast Hole and the Breach Camp
    pack(13, (14, 98, C), (18, 96, L), (22, 98, C), (16, 102, B))
    pack(13, (14, 74, C), (18, 70, B), (12, 70, L), (20, 78, C))
    pack(14, (30, 70, C), (34, 72, B), (28, 80, L), (34, 78, C), (24, 82, B))
    # the camp's back stair
    pack(14, (20, 52, L), (20, 46, C), (20, 38, B), (20, 32, C))
    # the Cutting Floor
    pack(14, (50, 82, S), (54, 86, D), (50, 90, D), (58, 82, G))
    pack(14, (66, 84, S), (70, 88, D), (74, 82, G), (62, 90, G), (68, 92, D))
    pack(15, (82, 84, S), (84, 90, S), (80, 92, D), (86, 80, D))
    # the Wash Pits
    pack(15, (56, 48, W), (60, 54, W), (54, 52, G), (66, 44, W))
    pack(15, (80, 48, W), (86, 56, W), (90, 52, G), (82, 58, G), (78, 54, W))
    # the Singing Gallery
    pack(15, (28, 16, C), (32, 20, L), (36, 14, B), (30, 12, G))
    pack(15, (80, 16, S), (84, 20, G), (88, 14, G), (92, 18, D))
    pack(16, (96, 14, C), (98, 20, B), (100, 12, L), (94, 22, C), (100, 18, B))
    # the way round to the lens hall
    pack(16, (108, 16, C), (112, 14, B), (116, 18, L), (110, 18, C))
    pack(16, (122, 64, S), (126, 68, G), (134, 66, G), (130, 72, S))
    return T


def trash_names():
    return {m for p in trash() for (_x, _y, m, _l) in p}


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


EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.38},
               light={"layer": "light_crystal_cave", "strength": 0.22, "breathe": 0.3},
               particles={"sprites": ["p_shard_crystal", "p_dust_puff"], "count": 4, "size": 0.32, "fall": 2, "wind": 1, "sway": 5, "spin": 10})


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
