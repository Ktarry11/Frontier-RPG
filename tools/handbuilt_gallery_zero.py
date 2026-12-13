"""
Hand-built Gallery Zero (150x192), the Underdark raid under Kael's Bastion (claude/raid_tier1_design.md).

The Crimson Codex dug under their own town for three years looking for where the Underdark came from. Dig Site Zero
went deeper than any of the others, and one shift it broke through the floor into a room somebody had built. The crew
didn't come back up. The Codex sealed the shaft with a ward they call the Breach Seal and wrote the place off.

One map, read from the top down, the way the dig went:

  THE DIG (the Codex's own works)
    the Shaft Foot -> the Lower Workings (west) or the Survey Cut (east) -> the Cave-In, where Overseer Sannoreth
    stands over her crew in the crystal that took them
  THE BREACH
    the hole they broke through the floor, and the Doorwatch Colossus still standing in it
  THE HALLS (whoever built this, they built it first)
    the Mosaic Hall, long and pillared -> the Lattice Gallery (west) and the Keeper's Antechamber (east) -> the Mirror
    Hall, where the Counterpart waits
  THE THRESHOLD
    the Long Stair -> the Kept Rooms -> the Inner Door, and the Hinge holding it shut. What's behind it stays shut.

Trash is authored pack by pack, as the sims fought it (tools/sim_gallery_zero.py), and isn't padded: a raid's packs are
its set pieces. The Foreman's pack in the Lower Workings is the cave-in: he calls his diggers back to work out of the
rubble while he stands.

HARD CONTRACTS (world/portal_manager.py)
  the Shaft Foot's stair (75, 2) <-> Kael's Bastion, the dig scaffold in Gallery One (82, 69)
  the fast way out past the Hinge (122, 178) -> Kael's Bastion
"""
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

UD = "assets/tiles/underdark/props/"
GZ = "assets/tiles/gallery_zero/props/"     # the raid's own (Kyle's sheet GZP1)

NAME = "Gallery Zero"
FLOORS = (NAME,)
REGION = "The Crystalline Underdark"           # its parent, as the Hollow Geode and the Deep Bloom have
BAKED = "assets/tiles/underdark/baked_gallery_zero"
DESC = ("Dig Site Zero, under Kael's Bastion: the Codex's last dig, and the ancient halls it broke into. Every step down "
        "is older than the one before it.")

STAIR_UP = (75, 2)
FAST_EXIT = (122, 178)
START = (75, 6)

SPEC = dict(
    size=(150, 192),
    rooms={
        # ---------------------------------------------------------------- the Dig
        "The Shaft Foot":          ("rect", 62, 4, 88, 20, 3),
        "The Lower Workings":      ("lobes", [(38, 42, 16, 10), (24, 50, 8, 6), (50, 34, 7, 5)]),
        "The Survey Cut":          ("rect", 92, 34, 130, 46, 2),
        "The Cave-In":             ("lobes", [(75, 62, 22, 11), (56, 66, 7, 5), (94, 66, 7, 5)]),
        # ---------------------------------------------------------------- the Breach
        "The Breach":              ("rect", 64, 78, 86, 92, 3),
        # ---------------------------------------------------------------- the Halls
        "The Mosaic Hall":         ("rect", 28, 98, 122, 110, 2),
        "The Lattice Gallery":     ("rect", 18, 114, 42, 138, 3),
        "The Keeper's Antechamber": ("lobes", [(114, 124, 13, 10), (124, 132, 6, 5)]),
        "The Mirror Hall":         ("lobes", [(75, 130, 20, 10), (75, 120, 8, 4)]),
        # ---------------------------------------------------------------- the Threshold
        "The Kept Rooms":          ("rect", 50, 152, 100, 164, 2),
        "The Inner Door":          ("lobes", [(75, 177, 24, 9), (75, 186, 8, 3)]),
    },
    deep=[(75, 66, 5, 2)],                       # the cave-in's sump, where the seep pooled
    passages=[([(75, 0), (75, 6)], 2),           # the stair
              ([(68, 18), (52, 30)], 2), ([(84, 18), (100, 36)], 2),         # out of the Shaft Foot, both ways
              ([(44, 50), (58, 62)], 2), ([(118, 46), (96, 60)], 2),         # down to the Cave-In
              ([(75, 72), (75, 80)], 3),                                     # into the Breach
              ([(75, 92), (75, 100)], 3),                                    # through it to the Halls
              ([(32, 110), (30, 116)], 2), ([(116, 110), (114, 116)], 2),    # the wings
              ([(75, 110), (75, 118)], 3),                                   # the Mirror Hall
              ([(42, 128), (56, 130)], 1), ([(102, 128), (94, 130)], 1),     # the wings' back doors
              ([(75, 140), (75, 154)], 3),                                   # the Long Stair
              ([(75, 164), (75, 170)], 3),                                   # down to the Inner Door
              ([(98, 178), (122, 178)], 2)],                                 # the fast way out
    cells=[(6, 30, 16, 40), (132, 92, 142, 102), (124, 152, 136, 162)],
    cell_links=[([(16, 36), (24, 46)], 1), ([(122, 104), (134, 98)], 1), ([(100, 158), (126, 157)], 1)],
    pillars=[(40, 100), (40, 107), (56, 100), (56, 107), (94, 100), (94, 107), (110, 100), (110, 107),
             (24, 120), (36, 120), (24, 130), (36, 130)],
    bosses=[(75, 58, "Overseer Sannoreth"), (75, 126, "The Counterpart"), (75, 174, "The Hinge")],
    final="The Hinge",
    doors=[STAIR_UP, FAST_EXIT],
    dressing=[
        # the Shaft Foot: where the Codex came down, and what they left
        (GZ + "gz_ore_cart", 84, 10, 3, False), (GZ + "gz_buckets_rope", 66, 16, 3, False),
        (GZ + "gz_tool_rack", 84, 17, 3, False), (GZ + "gz_dig_lamp", 70, 11, 4, False),
        (UD + "ud_dig_scaffold", 64, 9, 6, False),
        # the Lower Workings and the Survey Cut
        (GZ + "gz_pit_props", 30, 44, 3, False), (GZ + "gz_dig_lamp", 46, 38, 4, False),
        (UD + "ud_survey_tripod", 52, 33, 4, False), (GZ + "gz_ore_cart", 22, 52, 3, False),
        (GZ + "gz_tool_rack", 100, 38, 3, False), (GZ + "gz_dig_lamp", 112, 36, 4, False),
        (UD + "ud_specimen_rack", 120, 40, 4, False), (UD + "ud_survey_tripod", 127, 44, 4, False),
        # the Cave-In: the crew, still in the crystal
        (GZ + "gz_crystal_crewman", 60, 60, 4, False), (GZ + "gz_crystal_crewman", 90, 60, 4, False),
        (GZ + "gz_crystal_crewman", 54, 69, 4, False), (UD + "ud_crystal_violet", 66, 67, 3, False),
        (UD + "ud_crystal_violet", 86, 67, 3, False), (GZ + "gz_cave_in_rubble", 97, 68, 3, False),
        # the Breach: the hole they broke through the floor
        (GZ + "gz_broken_floor", 68, 85, 3, False), (GZ + "gz_fallen_lintel", 82, 82, 2, False),
        (UD + "ud_broken_column", 84, 89, 5, False),
        # the Mosaic Hall (its pillars stand on the pillar tiles, below)
        (GZ + "gz_guardian_statue", 32, 102, 5, False), (GZ + "gz_guardian_statue", 118, 102, 5, False),
        (GZ + "gz_bronze_brazier", 66, 101, 4, False), (GZ + "gz_bronze_brazier", 84, 101, 4, False),
        (GZ + "gz_mosaic_fragment", 48, 109, 4, False), (GZ + "gz_bronze_urn", 102, 109, 3, False),
        # the Lattice Gallery and the Keeper's Antechamber
        (UD + "ud_lattice_growth", 21, 117, 4, False), (UD + "ud_lattice_growth", 39, 135, 4, False),
        (GZ + "gz_offering_basin", 120, 122, 3, False), (GZ + "gz_bronze_brazier", 106, 127, 4, False),
        (GZ + "gz_bronze_urn", 127, 130, 3, False),
        # the Mirror Hall
        (GZ + "gz_mirror_monolith", 62, 131, 4, False), (GZ + "gz_mirror_monolith", 88, 131, 4, False),
        (GZ + "gz_mosaic_pillar_broken", 68, 137, 4, False),
        # the Long Stair and the Kept Rooms
        (GZ + "gz_bronze_brazier", 71, 146, 4, False),
        (GZ + "gz_kept_slab", 54, 156, 4, False), (GZ + "gz_kept_slab", 96, 156, 4, False),
        (GZ + "gz_kept_slab", 68, 163, 4, False), (GZ + "gz_floor_seam", 84, 161, 2, False),
        # the Inner Door, shut behind the Hinge
        (GZ + "gz_inner_door", 75, 188, 6, False), (GZ + "gz_hinge_pin", 60, 183, 5, False),
        (GZ + "gz_hinge_pin", 90, 183, 5, False), (GZ + "gz_floor_seam", 66, 178, 2, False),
    ],
)

#: the packs, as the sims fought them (tools/sim_gallery_zero.FIGHTS), level 60 throughout
PACKS = [
    # the Dig
    [(70, 12, "Hollowed Digger"), (78, 12, "Hollowed Digger"), (74, 15, "Survey-Golem")],
    [(36, 40, "Foreman Remnant"), (32, 44, "Hollowed Digger"), (42, 44, "Hollowed Digger")],     # the cave-in
    [(22, 50, "Shaft Crawler"), (26, 52, "Shaft Crawler"), (24, 48, "Shaft Crawler")],
    [(104, 40, "Survey-Golem"), (110, 42, "Hollowed Digger"), (108, 38, "Hollowed Digger")],
    [(122, 42, "Shaft Crawler"), (126, 40, "Shaft Crawler"), (118, 44, "Survey-Golem")],
    # the Breach: the Colossus alone
    [(75, 86, "Doorwatch Colossus")],
    # the Halls
    [(46, 104, "Lattice Warden"), (50, 102, "Echo Shard"), (50, 106, "Echo Shard")],
    [(100, 104, "Mosaic Sentinel"), (104, 104, "Mosaic Sentinel"), (102, 101, "Glass Flutter")],
    [(26, 124, "Lattice Warden"), (30, 126, "Echo Shard"), (32, 122, "Glass Flutter")],
    [(114, 124, "Antechamber Keeper"), (110, 128, "Glass Flutter"), (118, 128, "Glass Flutter"),
     (114, 120, "Echo Shard")],
    [(66, 122, "Mosaic Sentinel"), (84, 122, "Mosaic Sentinel")],
    # the Threshold
    [(60, 158, "Breach Hound"), (64, 160, "Breach Hound"), (62, 156, "Door-Kept"), (58, 160, "Door-Kept")],
    [(88, 158, "Unfinished Thing"), (92, 160, "Door-Kept"), (90, 156, "Breach Hound")],
    [(75, 160, "Unfinished Thing"), (72, 156, "Door-Kept"), (78, 156, "Door-Kept")],
]


def _shape(b, spec, base=None):
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        b.rect(x0, y0, x1, y1, chamfer=(spec[5] if len(spec) > 5 else 0), base=base)
    else:
        b.lobes(spec[1] if spec[0] == "lobes" else [spec], base=base)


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


def _dress(b):
    z = b.zone
    for (path, x, y, h, solid) in SPEC["dressing"]:
        spot = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-3, 4) for dx in range(-3, 4)
                    if z.is_walkable(x + dx, y + dy)), default=None)
        if spot is None:
            raise AssertionError((NAME, "prop with no floor within reach", path, x, y))
        b.prop(f"{path}.png", spot[1], spot[2], h, solid=solid, fraction=0.3)


def build_floor(name=NAME):
    W, H = SPEC["size"]
    zone = Tilemap(NAME, W, H, DESC)
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in SPEC["rooms"].values():
        _shape(b, r)
    for (x0, y0, x1, y1) in SPEC["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for d in SPEC["deep"]:
        _shape(b, d, base="lava")
    for pts, wdt in SPEC["passages"] + SPEC["cell_links"]:
        b.corridor(pts, width=wdt)
    for (x, y) in SPEC["pillars"]:
        for yy in range(y, y + 2):
            for xx in range(x, x + 2):
                zone.collision_layer[yy][xx] = "rock"
    for (dx, dy) in SPEC["doors"]:
        for yy in (dy - 1, dy, dy + 1):
            if 0 <= yy < H:
                zone.collision_layer[yy][dx] = None
    _seal(zone, START)
    _dress(b)
    # the pillars stand on their own rock tiles: the Mosaic Hall's mosaic columns (two of them broken), the Lattice
    # Gallery's obelisks
    for i, (x, y) in enumerate(SPEC["pillars"]):
        if y < 112:
            art = "gz_mosaic_pillar_broken" if i in (2, 5) else "gz_mosaic_pillar"
        else:
            art = "gz_lattice_obelisk"
        b.prop(f"{GZ}{art}.png", x + 1, y + 1, 4, solid=False)
    # the headframe over the stair up: the way out is the shaft
    b.prop(f"{GZ}gz_shaft_winch.png", STAIR_UP[0], 5, 5, solid=False)
    _seal(zone, START)
    fixed = []
    for (x, y, n) in SPEC["bosses"]:
        if not zone.is_walkable(x, y):
            raise AssertionError((NAME, "boss standing in rock or the sump", n, x, y))
        fixed.append((x, y, n))
    zone.boss_position = next(f for f in fixed if f[2] == SPEC["final"])[:2]
    zone.boss_positions = list(fixed)
    zone.chest_spots = [((x0 + x1) // 2, (y0 + y1) // 2) for (x0, y0, x1, y1) in SPEC["cells"]]
    seen = _reach(zone, START)
    missing = [t for t in fixed + [(x, y, "chest") for (x, y) in zone.chest_spots]
               + [(d[0], d[1], "door") for d in SPEC["doors"]] if (t[0], t[1]) not in seen]
    if missing:
        raise AssertionError((NAME, "unreachable", missing))
    zone.add_subzone(NAME, 0, 0, W, H)
    for rname, r in SPEC["rooms"].items():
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


def build_baked():
    return build_floor()[0], None


def _snap(zone, pack, rad=6):
    out = []
    for (x, y, m) in pack:
        if not zone.is_walkable(x, y):
            best = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-rad, rad + 1)
                        for dx in range(-rad, rad + 1)
                        if 0 <= x + dx < zone.width and 0 <= y + dy < zone.height and zone.is_walkable(x + dx, y + dy)
                        and (x + dx, y + dy) not in {(o[0], o[1]) for o in out}), default=None)
            if best is None:
                raise AssertionError(("trash with no floor within reach", NAME, m, x, y))
            x, y = best[1], best[2]
        out.append((x, y, m, 60))
    return out


def generate_floor(name=NAME):
    zone, _b = build_floor()
    # authored, not padded (the module's note): the raid's packs are its set pieces
    packs = [_snap(zone, p) for p in PACKS]
    zone.trash_packs = packs
    zone.trash_spawns = [m for p in packs for m in p]
    from tools.handbuilt_vot_caves import register_baked
    register_baked(zone, BAKED)
    for (x, y) in zone.chest_spots:
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    return zone


if __name__ == "__main__":
    z, _b = build_floor()
    walk = sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width))
    print(NAME, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions))
