"""
Hand-built THE EIGHTH RING, levels 49-52: the first of Aurelion's three dungeons (project doc
claude/caelora_24_48_brief.md, "Aurelion's three dungeons"; Kyle's pick, 17 Dec 2026). One map, five bosses and one
heroic-only.

The canon (tools/aurelion_quests.py, the Eighth's Rest): the Eighth Ring fell in Elder Corrin Ashlane's lifetime after
cracking for a hundred years, its pasture and herds went down with it, and from the last stub there's "nothing at all,
and a long way down". It didn't fall all the way. Its last great arc came to rest on the anchor-roots under the city,
inside the cloud where nobody up top can see it. The Ascendancy found it from their ships and is stripping it for
crystal, the ring's wardens still keep their posts, the herds have gone wild, and the dead of the Eighth still walk its
streets.

A BROKEN CRESCENT, the only plan of its kind: the ring's arc seen from above, curving across the map, in five pieces
with walkable cloud between them. The pieces run west to east along the arc:
    The Breach ............ the west end, where the Rest's old hoist line comes down; the Ascendancy's salvage camp
        1 Salvage-Captain Ottilie Brand    runs the salvage crews, and has rigged the wreck with winches
    The Pasture ........... the second piece, the ring's grazing, with the upper pasture out past the edge
        2 The Old Bellwether               the lead ram of the herds that went down with the ring
    The Warden's Gate ..... the third piece, the district gate and its tower, inward of the arc
        3 The Last Ringwarden              the ring's warden construct, still holding the gate
    The Magistracy ........ the fourth piece, the district hall, inward of the arc
        4 Magistrate Odile Ashlane         Elder Corrin's grandmother, still taking the census of her ring
    The Nest .............. out past the fourth piece's outer edge, in the cloud (heroic only)
        Sorrowgill, the Cloud Eel          what has been feeding on the wreck
    The Anchor Socket ..... the east end, round the ring's cracked anchor crystal
        5 The Eighth Anchor                the crystal that held the ring up, awake, and still cracking
    then the fast exit, one way, off the socket's east edge and back up the cable to the Rest

HARD CONTRACTS (world/portal_manager.py)
  DOOR (0,110) <-> Aurelion, the end of the Eighth Ring's last stub
  FAST_EXIT (199,92) -> Aurelion, past the Eighth Anchor
"""
import math

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder
from tools.handbuilt_lapidary import _path, _shape, _reach, _seal, _dress, _snap  # noqa: F401 (shared helpers)
from tools import handbuilt_lapidary as _LP

NAME = "The Eighth Ring"
BAKED = "assets/tiles/sky/baked_eighth_ring"
REGION = "Aurelion"
DOOR = (0, 110)
FAST_EXIT = (199, 92)

#: the ring's arc: its centre (far below the map's foot, under the city), the band's inner and outer radius
ARC_C = (100, 140)
ARC_R = (86, 104)
#: the five pieces, by angle (degrees, 180 west to 360 east, measured round ARC_C), and the cloud between them
PIECES = {"The Breach": (199, 222), "The Pasture": (227, 252), "The Warden's Gate": (257, 271),
          "The Magistracy": (271, 300), "The Anchor Socket": (305, 341)}
CLOUD = [(222, 227), (252, 257), (300, 305)]
#: a cloud crossing is a bank this wide, at the middle of the band
CLOUD_WIDTH = 8


def arc_pt(deg, r):
    a = math.radians(deg)
    return (ARC_C[0] + r * math.cos(a), ARC_C[1] + r * math.sin(a))


SPEC = dict(
    size=(200, 130), start=(6, 108),
    #: rooms off the arc (the arc itself is carved from PIECES); lobes are (cx, cy, rx, ry)
    rooms={
        "The Upper Pasture":   ("lobes", [(41, 34, 15, 9), (28, 40, 6, 5)]),
        "The Gate Tower":      ("lobes", [(90, 66, 8, 6)]),
        "The Magistracy Hall": ("lobes", [(122, 70, 11, 7)]),
        "The Nest":            ("lobes", [(146, 28, 10, 7)]),
        "The Socket":          ("lobes", [(182, 90, 13, 12)]),
        "The Salvage Camp":    ("lobes", [(24, 78, 9, 7)]),
    },
    passages=[([(0, 110), (8, 108)], 5),                       # in off the Rest's hoist line
              ([(41, 43), (44, 52)], 5),                       # the pasture out over the edge
              ([(90, 60), (91, 55)], 5),                       # the gate tower off the arc's inner edge
              ([(119, 63), (117, 58)], 5),                     # the magistracy off the arc's inner edge
              ([(141, 34), (139, 47)], 3),                     # out over the edge to the nest
              ([(195, 92), (199, 92)], 4)],                    # past the anchor: the fast exit
    cells=[(2, 84, 10, 92), (60, 10, 70, 20), (156, 52, 166, 62)],
    cell_links=[([(10, 88), (16, 90)], 2), ([(60, 15), (52, 28)], 2), ([(156, 57), (150, 54)], 2)],
    #: the magistracy's columns, the gate tower's posts
    pillars=[(114, 66), (130, 66), (114, 73), (130, 73), (86, 62), (93, 62)],
    bosses=[(24, 78, "Salvage-Captain Ottilie Brand"), (41, 34, "The Old Bellwether"),
            (90, 66, "The Last Ringwarden"), (122, 70, "Magistrate Odile Ashlane"), (183, 90, "The Eighth Anchor")],
    final="The Eighth Anchor",
    heroic_bosses=[(146, 28, "Sorrowgill, the Cloud Eel")],
    doors=[DOOR, FAST_EXIT],
    #: (prop, x, y, height, solid)
    dressing=[("ae_soldier_tent", 18, 74, 4, True), ("az_dig_cart", 30, 82, 3, True),
              ("az_relic_crate", 28, 74, 3, True), ("ae_rubble", 12, 100, 3, False),
              ("di_rubble", 36, 64, 3, False),
              ("ae_crystal_memorial", 52, 52, 4, True), ("ae_rubble", 60, 58, 3, False),
              ("ae_crystal_stand", 84, 70, 3, True), ("ae_crystal_stand", 96, 70, 3, True),
              ("cs_crystal_lantern", 108, 50, 3, True), ("ae_rubble", 140, 52, 3, False),
              ("cs_magister_lens_statue", 122, 64, 6, True), ("cs_cut_crystal_lantern", 112, 76, 3, True),
              ("cs_cut_crystal_lantern", 132, 76, 3, True), ("ae_crystal_memorial", 160, 72, 4, True),
              ("di_rubble", 172, 80, 3, False), ("cs_crystal_lantern", 190, 100, 3, True),
              ("di_rubble", 150, 30, 3, False), ("ae_rubble", 76, 46, 3, False)],
)

BOSSES = {}
SKIPPED = []


def _carve_arc(b, zone):
    """The ring's pieces as full bands, and the cloud between them as a bank down the band's middle."""
    W, H = zone.width, zone.height
    mid = (ARC_R[0] + ARC_R[1]) / 2
    for y in range(H):
        for x in range(W):
            dx, dy = x - ARC_C[0], y - ARC_C[1]
            r = math.hypot(dx, dy)
            if not ARC_R[0] <= r <= ARC_R[1]:
                continue
            deg = math.degrees(math.atan2(dy, dx)) % 360
            if any(a0 <= deg <= a1 for (a0, a1) in PIECES.values()):
                b._open(x, y)
            elif any(a0 <= deg <= a1 for (a0, a1) in CLOUD) and abs(r - mid) <= CLOUD_WIDTH / 2:
                b._open(x, y)


def in_cloud(x, y):
    """True on a cloud crossing (the bake paints these as cloud)."""
    dx, dy = x - ARC_C[0], y - ARC_C[1]
    r = math.hypot(dx, dy)
    deg = math.degrees(math.atan2(dy, dx)) % 360
    return ARC_R[0] - 1 <= r <= ARC_R[1] + 1 and any(a0 - 1 <= deg <= a1 + 1 for (a0, a1) in CLOUD)


def build():
    spec = SPEC
    W, H = spec["size"]
    zone = Tilemap(NAME, W, H, "The last great arc of Aurelion's Eighth Ring, caught on the anchor-roots under the city "
                               "inside the cloud: five broken pieces of a district with cloud between them, its pasture, "
                               "its gate, its hall, and its cracked anchor crystal at the far end.")
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    _carve_arc(b, zone)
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
    for pname, (a0, a1) in PIECES.items():
        pts = [arc_pt(d, rr) for d in range(a0, a1 + 1, 2) for rr in ARC_R]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        zone.add_subzone(pname, int(min(xs)), int(min(ys)), int(max(xs) - min(xs)) + 1, int(max(ys) - min(ys)) + 1)
    for rname, r in spec["rooms"].items():
        xs = [cx - rx for (cx, cy, rx, ry) in r[1]] + [cx + rx for (cx, cy, rx, ry) in r[1]]
        ys = [cy - ry for (cx, cy, rx, ry) in r[1]] + [cy + ry for (cx, cy, rx, ry) in r[1]]
        zone.add_subzone(rname, min(xs), min(ys), max(xs) - min(xs) + 1, max(ys) - min(ys) + 1)
    return zone, b


def build_baked():
    return build()[0], None


def trash():
    """Packs of four and five, climbing 49 to 52 along the arc: the Ascendancy's salvagers at the west end, the herds
    on the pasture, the wardens at the gate, the dead in the magistracy, and all of them near the anchor."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    SV, RG, CC = "Wreck Salvager", "Salvage Rigger", "Crystal Cutter"
    RM, GT = "Wreck-Wild Ram", "Feral Ringgoat"
    SN, LD = "Ringwarden Sentinel", "Ward-Lamp Drone"
    SH, LF = "Eighthfallen Shade", "Lost Ringfolk"
    # the Breach and the salvage camp
    pack(49, (12, 100, SV), (16, 98, RG), (10, 104, SV), (18, 104, CC))
    pack(49, (20, 90, SV), (24, 94, CC), (18, 94, RG), (26, 90, SV), (22, 98, RG))
    # the Pasture
    pack(50, (52, 64, RM), (56, 60, GT), (50, 58, GT), (58, 62, RM))
    pack(50, (66, 54, GT), (70, 50, RM), (64, 50, GT), (72, 56, GT), (68, 58, RM))
    # the Warden's Gate
    pack(51, (84, 48, SN), (88, 44, LD), (80, 44, LD), (90, 50, SN))
    # the Magistracy
    pack(51, (104, 50, SH), (108, 46, LF), (102, 46, LF), (110, 52, SH))
    pack(51, (126, 54, SH), (130, 50, LF), (134, 56, SH), (128, 58, LF), (124, 50, SN))
    # the Anchor Socket's approach
    pack(52, (150, 62, SN), (156, 66, LD), (152, 70, SH), (158, 60, SV))
    pack(52, (166, 76, SN), (170, 72, CC), (164, 80, SH), (172, 82, LD), (168, 86, SN))
    return T


def trash_names():
    return {m for p in trash() for (_x, _y, m, _l) in p}


EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.22},
               light={"layer": "light_crystal_cave", "strength": 0.16, "breathe": 0.25},
               particles={"sprites": ["p_mote_holy", "p_dust_puff"], "count": 5, "size": 0.3, "fall": 0, "wind": 2,
                          "sway": 6, "spin": 0})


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
