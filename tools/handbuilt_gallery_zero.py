"""
Hand-built Gallery Zero (150x192), the Underdark raid under Kael's Bastion (claude/raid_tier1_design.md).

The Crimson Codex dug under their own town for three years looking for where the Underdark came from. Dig Site Zero
went deeper than any of the others, and one shift it broke through the floor into a room somebody had built. The crew
didn't come back up. The Codex sealed the shaft with a ward they call the Breach Seal and wrote the place off.

REBUILT 13 Dec 2026 (Kyle: "All raids should always be built with EXCELLENT care....even compared to open world or
Dungeons bro. Raids are capstone for rpgs. They shouldn't look identical to Dungeons", then "go back to rebuild the
look of Gallery Zero"). It was blobs of cave in the open Underdark's own ground. Now every act is built space, each
with its own character, read from the top down the way the dig went:

  THE DIG (the Codex's own works: timber, rope and measuring)
    the Shaft Foot, a timbered landing round the open shaft, which keeps going down into the dark
    the Lower Workings (west), a zigzag drift with dead-end adits cut off it, the way miners follow a seam
    the Survey Cut (east), a dead-straight survey tunnel with side bays at even intervals, the way surveyors measure
    the Cave-In, the one ragged room on the map, where the floor gave way: Overseer Sannoreth over her crew
  THE BREACH
    a jagged crack in the rock that opens into a perfectly square hole cut in stone: the first thing down here that
    somebody built. Its floor is broken through, and the Doorwatch Colossus still stands at the edge
  THE HALLS (whoever built this, they built it first, and they built it straight)
    the Mosaic Hall, long, pillared, with a rounded apse at each end
    the Lattice Gallery (west), a square hall in a grid of obelisks
    the Keeper's Antechamber (east), eight-sided
    the Mirror Hall, a round hall round a ring of still black water, and the Counterpart on the island in the middle
  THE THRESHOLD
    the Long Stair, narrowing as it goes down; the Kept Rooms, cells off both sides of a straight way; the Inner
    Door's apse, and the Hinge holding it shut. What's behind it stays shut.

Trash is authored pack by pack, as the sims fought it (tools/sim_gallery_zero.py), and isn't padded.

HARD CONTRACTS (world/portal_manager.py)
  the Shaft Foot's stair (75, 2) <-> Kael's Bastion, the dig scaffold in Gallery One (82, 69); arrive (75, 6)
  the fast way out past the Hinge (122, 178) -> Kael's Bastion
"""
import math

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder, _aspect
from tools.handbuilt_underforge import _cells_of, _room_shape, _open, _reach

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

G = lambda n: GZ + "gz_" + n + ".png"
D = lambda n: UD + "ud_" + n + ".png"

#: the Lattice Gallery's obelisks and the Mosaic Hall's pillars, on their own 2x2 stone
MOSAIC_PILLARS = [(x, y) for x in (44, 58, 90, 104) for y in (100, 107)]
LATTICE = [(x, y) for x in (19, 27, 35) for y in (121, 128, 135)]
#: the Mirror Hall's monoliths, a ring round the water
MIRROR_RING = [(int(75 + 13 * math.cos(a)) - 1, int(130 + 11 * math.sin(a)) - 1)
               for a in [i * math.pi / 4 + math.pi / 8 for i in range(8)]]

SPEC = dict(
    size=(150, 192),
    rooms={
        # ---------------------------------------------------------------- the Dig
        "The Shaft Foot": ("rect", 60, 4, 90, 22, 2),
        "The Lower Workings": ("path", [(62, 20), (46, 24), (32, 21), (22, 30), (36, 38), (24, 47), (36, 55)], 5),
        "The Survey Cut": ("rect", 92, 30, 134, 36, 0),
        "The Cave-In": ("oval", 75, 62, 21, 10),
        # ---------------------------------------------------------------- the Breach
        "The Breach": ("rect", 63, 82, 87, 96, 0),
        # ---------------------------------------------------------------- the Halls
        "The Mosaic Hall": ("rect", 30, 98, 120, 110, 0),
        "The Lattice Gallery": ("rect", 14, 116, 42, 140, 1),
        "The Keeper's Antechamber": ("rect", 106, 116, 134, 140, 8),
        "The Mirror Hall": ("oval", 75, 130, 17, 14),
        # ---------------------------------------------------------------- the Threshold
        "The Long Stair": ("trap", 56, 94, 146, 68, 82, 156),
        "The Kept Rooms": ("rect", 68, 156, 82, 170, 0),
        "The Inner Door": ("oval", 75, 180, 22, 9),
    },
    extra=[
        # the adits off the drift, dead ends a miner gave up on
        ("rect", 14, 18, 31, 23, 1), ("rect", 44, 24, 50, 36, 1), ("rect", 14, 44, 24, 50, 1),
        # the Survey Cut's measured bays, north and south
        ("rect", 98, 24, 104, 29, 0), ("rect", 114, 24, 120, 29, 0), ("rect", 106, 37, 112, 42, 0),
        ("rect", 122, 37, 128, 42, 0),
        # the Cave-In's fallen edges
        ("oval", 57, 66, 8, 6), ("oval", 93, 57, 8, 6), ("oval", 70, 70, 7, 4),
        # the Mosaic Hall's apses
        ("oval", 30, 104, 8, 6), ("oval", 120, 104, 8, 6),
        # the Inner Door's apse runs to the door
        ("rect", 60, 180, 90, 188, 0),
        # the Kept Rooms' cells
        ("rect", 58, 157, 68, 161, 0), ("rect", 58, 165, 68, 169, 0), ("rect", 82, 157, 92, 161, 0),
        ("rect", 82, 165, 92, 169, 0),
    ],
    void=[("rect", 70, 9, 80, 15, 0),                 # the shaft, still going down
          ("rect", 70, 89, 80, 93, 0),                # the Breach's broken floor
          ("ring", 75, 130, 9, 5),                    # the Mirror Hall's still water
          ("oval", 76, 65, 4, 2)],                    # the cave-in's sump
    bridges=[("path", [(75, 121), (75, 139)], 3)],    # across the water to the island and on
    pillars=MOSAIC_PILLARS + LATTICE + MIRROR_RING + [(64, 60), (86, 64)],
    passes=[([(75, 0), (75, 6)], 3),                                  # the stair
            ([(88, 20), (96, 28), (96, 31)], 4),                      # the Survey Cut
            ([(36, 55), (52, 62)], 4), ([(132, 36), (132, 50), (100, 58)], 4),   # down to the Cave-In
            ([(75, 70), (73, 75), (77, 79), (75, 84)], 4),            # the crack down into the Breach
            ([(75, 96), (75, 100)], 5),                               # out of it into the Halls
            ([(28, 110), (28, 118)], 3), ([(120, 110), (120, 118)], 3),          # the wings
            ([(75, 110), (75, 118)], 4),                              # the Mirror Hall
            ([(42, 129), (59, 130)], 2), ([(106, 129), (91, 130)], 2),           # the wings' back doors
            ([(75, 143), (75, 147)], 6),                              # down the Long Stair
            ([(75, 170), (75, 174)], 6),                              # to the Inner Door
            ([(96, 180), (122, 178)], 3)],                            # the fast way out
    cells=[("oval", 8, 47, 5, 4), ("rect", 136, 96, 145, 104, 2), ("oval", 130, 160, 5, 4)],
    cell_links=[([(14, 47), (8, 47)], 2), ([(127, 104), (136, 100)], 2), ([(92, 163), (126, 160)], 2)],
    bosses=[(75, 58, "Overseer Sannoreth"), (75, 130, "The Counterpart"), (75, 176, "The Hinge")],
    final="The Hinge",
    doors=[STAIR_UP, FAST_EXIT],
)

#: the dressing, placed by hand: (prop, x, base_y, height, on_pillar)
DRESS = [
    # the Shaft Foot: the headframe over the stair up, and the landing round the shaft
    (G("shaft_winch"), 75, 5, 5, 1), (D("dig_scaffold"), 63, 12, 6, 0), (D("dig_scaffold"), 87, 12, 6, 0),
    (G("buckets_rope"), 68, 20, 3, 0), (G("ore_cart"), 83, 20, 3, 0), (G("dig_lamp"), 66, 7, 4, 0),
    (G("dig_lamp"), 84, 7, 4, 0),
    # the Lower Workings: props holding up the drift, carts left where the seam ran out
    (G("pit_props"), 46, 26, 3, 0), (G("pit_props"), 26, 32, 3, 0), (G("ore_cart"), 18, 23, 3, 0),
    (G("dig_lamp"), 47, 36, 4, 0), (G("tool_rack"), 17, 49, 3, 0), (G("pit_props"), 33, 51, 3, 0),
    # the Survey Cut: tripods and racks in its bays, every one the same distance apart
    (D("survey_tripod"), 101, 28, 4, 0), (D("survey_tripod"), 117, 28, 4, 0), (G("tool_rack"), 109, 41, 3, 0),
    (D("specimen_rack"), 125, 41, 4, 0), (G("dig_lamp"), 94, 35, 4, 0), (G("dig_lamp"), 132, 35, 4, 0),
    # the Cave-In: the crew, still in the crystal, and what fell on them
    (G("crystal_crewman"), 61, 59, 4, 0), (G("crystal_crewman"), 89, 59, 4, 0), (G("crystal_crewman"), 55, 69, 4, 0),
    (D("crystal_violet"), 67, 68, 3, 0), (D("crystal_violet"), 92, 61, 3, 0), (G("cave_in_rubble"), 96, 57, 3, 0),
    (G("cave_in_rubble"), 52, 64, 3, 0),
    # the Breach: the hole they broke through, and the first stone anyone built
    (G("fallen_lintel"), 67, 86, 2, 0), (G("broken_floor"), 83, 95, 3, 0), (G("guardian_statue"), 65, 95, 5, 0),
    (G("guardian_statue"), 85, 88, 5, 0),
    # the Mosaic Hall: braziers down the middle, the guardians in the apses
    (G("guardian_statue"), 25, 106, 5, 0), (G("guardian_statue"), 125, 106, 5, 0),
    (G("bronze_brazier"), 67, 103, 4, 0), (G("bronze_brazier"), 83, 103, 4, 0),
    (G("mosaic_fragment"), 51, 109, 4, 0), (G("bronze_urn"), 98, 109, 3, 0), (G("bronze_urn"), 36, 101, 3, 0),
    # the Lattice Gallery and the Keeper's Antechamber
    (D("lattice_growth"), 16, 118, 4, 0), (D("lattice_growth"), 40, 139, 4, 0),
    (G("offering_basin"), 120, 128, 3, 0), (G("bronze_brazier"), 112, 122, 4, 0),
    (G("bronze_brazier"), 128, 122, 4, 0), (G("bronze_urn"), 112, 137, 3, 0), (G("bronze_urn"), 128, 137, 3, 0),
    # the Long Stair and the Kept Rooms
    (G("bronze_brazier"), 62, 150, 4, 0), (G("bronze_brazier"), 88, 150, 4, 0),
    (G("kept_slab"), 62, 160, 4, 0), (G("kept_slab"), 62, 168, 4, 0), (G("kept_slab"), 88, 160, 4, 0),
    (G("kept_slab"), 88, 168, 4, 0), (G("floor_seam"), 75, 165, 2, 0),
    # the Inner Door, shut behind the Hinge
    (G("inner_door"), 75, 188, 6, 1), (G("hinge_pin"), 63, 184, 5, 0), (G("hinge_pin"), 87, 184, 5, 0),
    (G("floor_seam"), 68, 178, 2, 0),
] + [(G("mosaic_pillar_broken" if i in (2, 5) else "mosaic_pillar"), x + 1, y + 1, 4, 1)
     for i, (x, y) in enumerate(MOSAIC_PILLARS)] \
  + [(G("lattice_obelisk"), x + 1, y + 1, 4, 1) for (x, y) in LATTICE] \
  + [(G("mirror_monolith"), x + 1, y + 1, 4, 1) for (x, y) in MIRROR_RING]

#: the packs, as the sims fought them (tools/sim_gallery_zero.FIGHTS), level 60 throughout
PACKS = [
    # the Dig
    [(64, 18, "Hollowed Digger"), (86, 18, "Hollowed Digger"), (75, 20, "Survey-Golem")],
    [(36, 38, "Foreman Remnant"), (32, 40, "Hollowed Digger"), (40, 40, "Hollowed Digger")],     # the cave-in
    [(26, 30, "Shaft Crawler"), (22, 32, "Shaft Crawler"), (28, 28, "Shaft Crawler")],
    [(104, 33, "Survey-Golem"), (110, 32, "Hollowed Digger"), (108, 34, "Hollowed Digger")],
    [(126, 33, "Shaft Crawler"), (130, 32, "Shaft Crawler"), (128, 35, "Survey-Golem")],
    # the Breach: the Colossus alone
    [(75, 86, "Doorwatch Colossus")],
    # the Halls
    [(50, 104, "Lattice Warden"), (52, 102, "Echo Shard"), (52, 106, "Echo Shard")],
    [(98, 104, "Mosaic Sentinel"), (102, 104, "Mosaic Sentinel"), (100, 101, "Glass Flutter")],
    [(23, 124, "Lattice Warden"), (31, 125, "Echo Shard"), (31, 132, "Glass Flutter")],
    [(120, 124, "Antechamber Keeper"), (116, 128, "Glass Flutter"), (124, 132, "Glass Flutter"),
     (120, 133, "Echo Shard")],
    [(68, 118, "Mosaic Sentinel"), (82, 118, "Mosaic Sentinel")],
    # the Threshold
    [(66, 150, "Breach Hound"), (70, 152, "Breach Hound"), (64, 152, "Door-Kept"), (68, 148, "Door-Kept")],
    [(84, 150, "Unfinished Thing"), (80, 152, "Door-Kept"), (86, 152, "Breach Hound")],
    [(75, 164, "Unfinished Thing"), (72, 160, "Door-Kept"), (78, 160, "Door-Kept")],
]


def build_floor(name=NAME):
    W, H = SPEC["size"]
    zone = Tilemap(NAME, W, H, DESC)
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in list(SPEC["rooms"].values()) + SPEC["extra"] + SPEC["cells"]:
        for x, y in _cells_of(_room_shape(r)):
            _open(zone, x, y)
    for pts, w in SPEC["passes"] + SPEC["cell_links"]:
        for x, y in _cells_of(("path", pts, w)):
            _open(zone, x, y)
    for sh in SPEC["void"]:
        for x, y in _cells_of(sh):
            if 1 <= x < W - 1 and 1 <= y < H - 1 and zone.collision_layer[y][x] is None:
                zone.set_tile(x, y, "lava", "base")      # unwalkable by itself; painted as the drop or the water
    for sh in SPEC["bridges"]:
        for x, y in _cells_of(sh):
            _open(zone, x, y)
    for (x, y) in SPEC["pillars"]:
        b.pillar(x, y, 2)
    for (dx, dy) in SPEC["doors"]:
        for yy in (dy - 1, dy, dy + 1):
            if 0 <= yy < H:
                zone.collision_layer[yy][dx] = None
    seen = _reach(zone, START)
    for y in range(H):
        for x in range(W):
            if (x, y) not in seen and zone.is_walkable(x, y):
                zone.collision_layer[y][x] = "rock"
    chests = [((c[1] + c[3]) // 2, (c[2] + c[4]) // 2) if c[0] == "rect" else (c[1], c[2]) for c in SPEC["cells"]]
    keep = {(x, y) for (x, y, _n) in SPEC["bosses"]} | set(SPEC["doors"]) | set(chests)
    taken = set()
    for (path, x, by, h, on_pillar) in DRESS:
        wt = max(1, round(h * _aspect(path)))
        ax, ay = x - wt // 2, by - h + 1
        foot = {(xx, yy) for xx in range(ax, ax + wt) for yy in range(ay, by + 1)}
        if foot & taken:
            raise AssertionError((NAME, "props overlap", path, x, by))
        if not on_pillar:
            bad = [t for t in {(xx, by) for xx in range(ax, ax + wt)} if t not in seen]
            if bad:
                raise AssertionError((NAME, "prop not standing on floor", path, x, by, bad))
            if foot & keep:
                raise AssertionError((NAME, "prop on a boss, chest or door", path, x, by))
        taken |= foot
        b.prop(path, x, by, h, solid=(False if on_pillar else "core"), fraction=0.34)
    after = _reach(zone, START)
    lost = [t for t in seen if zone.is_walkable(*t) and t not in after]
    if lost:
        raise AssertionError((NAME, "props cut off floor", lost[:5]))
    for (x, y, n) in SPEC["bosses"]:
        if (x, y) not in after:
            raise AssertionError((NAME, "boss out of reach", n, x, y))
    missing = [p for p in chests + list(SPEC["doors"]) if p not in after]
    if missing:
        raise AssertionError((NAME, "unreachable", missing))
    zone.boss_positions = list(SPEC["bosses"])
    zone.boss_position = next(f for f in SPEC["bosses"] if f[2] == SPEC["final"])[:2]
    zone.chest_spots = chests
    zone.add_subzone(NAME, 0, 0, W, H)
    for rname, r in SPEC["rooms"].items():
        cells = list(_cells_of(_room_shape(r)))
        xs, ys = [c[0] for c in cells], [c[1] for c in cells]
        zone.add_subzone(rname, max(0, min(xs)), max(0, min(ys)), max(xs) - max(0, min(xs)) + 1,
                         max(ys) - max(0, min(ys)) + 1)
    return zone, b


def build_baked():
    return build_floor()[0], None


def _snap(zone, pack, rad=6):
    out, used = [], set()
    for (x, y, m) in pack:
        if not zone.is_walkable(x, y) or (x, y) in used:
            best = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-rad, rad + 1)
                        for dx in range(-rad, rad + 1)
                        if 0 <= x + dx < zone.width and 0 <= y + dy < zone.height and zone.is_walkable(x + dx, y + dy)
                        and (x + dx, y + dy) not in used), default=None)
            if best is None:
                raise AssertionError(("trash with no floor within reach", NAME, m, x, y))
            x, y = best[1], best[2]
        used.add((x, y))
        out.append((x, y, m, 60))
    return out


def generate_floor(name=NAME):
    import os
    zone, _b = build_floor()
    # authored, not padded (the module's note): the raid's packs are its set pieces
    packs = [_snap(zone, p) for p in PACKS]
    zone.trash_packs = packs
    zone.trash_spawns = [m for p in packs for m in p]
    from tools.handbuilt_vot_caves import register_baked
    if os.path.isdir(BAKED):
        register_baked(zone, BAKED)
    for (x, y) in zone.chest_spots:
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    return zone


def preview(path, scale=5):
    """The layout as a picture: floor, the drop and the water, the bosses, the packs, the doors, the chests."""
    from PIL import Image, ImageDraw, ImageFont
    zone, _b = build_floor()
    W, H = zone.width, zone.height
    im = Image.new("RGB", (W * scale, H * scale), (22, 22, 28))
    d = ImageDraw.Draw(im)
    for y in range(H):
        for x in range(W):
            if zone.get_tile(x, y, "base") == "lava":
                c = (60, 30, 90)
            elif zone.is_walkable(x, y):
                c = (196, 190, 172)
            else:
                continue
            d.rectangle([x * scale, y * scale, (x + 1) * scale - 1, (y + 1) * scale - 1], fill=c)
    for lm in zone.landmarks:
        spr = Image.open(lm["sprite_key"]).convert("RGBA").resize((lm["width_tiles"] * scale,
                                                                   lm["height_tiles"] * scale))
        im.paste(spr, (lm["anchor_x"] * scale, lm["anchor_y"] * scale), spr)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 13)
    except OSError:
        font = ImageFont.load_default()
    for pack in PACKS:
        for (x, y, _m) in pack:
            d.ellipse([x * scale - 4, y * scale - 4, x * scale + 4, y * scale + 4], fill=(230, 140, 30))
    for (x, y, n) in zone.boss_positions:
        d.ellipse([x * scale - 9, y * scale - 9, x * scale + 9, y * scale + 9], fill=(210, 30, 40),
                  outline=(255, 255, 255), width=2)
        d.text((x * scale + 12, y * scale - 8), n, fill=(255, 235, 235), font=font)
    for (x, y) in zone.chest_spots:
        d.rectangle([x * scale - 5, y * scale - 5, x * scale + 5, y * scale + 5], fill=(240, 200, 40))
    for (x, y) in SPEC["doors"]:
        d.rectangle([x * scale - 7, y * scale - 7, x * scale + 7, y * scale + 7], fill=(60, 200, 90))
    for rname, r in SPEC["rooms"].items():
        cells = list(_cells_of(_room_shape(r)))
        cx = sum(c[0] for c in cells) // len(cells)
        cy = sum(c[1] for c in cells) // len(cells)
        d.text((cx * scale - len(rname) * 3, cy * scale + 14), rname, fill=(120, 200, 255), font=font)
    im.save(path)
    return path


if __name__ == "__main__":
    import sys
    print(preview(sys.argv[1] if len(sys.argv) > 1 else "/tmp/gallery_zero.png"))
