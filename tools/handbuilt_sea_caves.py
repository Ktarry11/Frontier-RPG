"""
Hand-built: the sea's four caves, one off each tier, level 60, not heroic. Caves, not dungeons: bosses pinned by the
map, trash rolled from the cave's own table under its sea map's "caves" (zone.fixed_spawns = False), no set packs.

Kyle, 11 Dec 2026: "yeah bro build some caves, when theyre built then ill send art if you need new rares and mobs bro",
then "Ensure good loot distribution and difficulty", and "Don't make everything blobs and spirals. Have variety." So
each has a shape of its own, none a spiral or a fishbone, and its rooms are angular (polygons), not ellipses:

THE HUMMING HOLE (100x120), the Shallows: down a blue hole in the Pearl Lagoon (104,33). THE FAULT. The hole is a
    crack in the limestone dropping in a jagged zigzag that pinches and widens, with side cracks splitting off into
    angular pockets. The brief's "the blue holes hum": at the bottom something sleeps and hums, and the murlocs who
    heard it came down and stayed. Old Bluejaw in the east crack; Mrrgle the Hum-Struck on the west ledge (optional);
    the Sleeping Note at the bottom.
THE BLADDER GROTTO (124x96), the Kelp: under the Sunlit Canopy's Bladder Fields (69,29). THE HONEYCOMB. Gas bladders
    packed together like cells in a comb: hexagonal rooms, some burst and some never grown, only some walls chewed
    through, so you pick your way across. Gaspgill in a top cell; Mother Swell in a bottom one (optional); the
    Listener in the Stem in the comb's heart.
THE PALE MEANDER (120x100), the Coral: off the Lightless Shelf in the Coral Gardens (127,97). THE MEANDER. The grooves
    of a brain coral the size of a hill, one long channel folding back and forth on itself, row under row, with a few
    side pockets. The pallid polyps grow thickest here, glowing in a pattern that isn't the Oaren's (the whisper stays
    a mystery: the old-god thread is saved for later).
    The Bleached Matron at the end of the second fold; the Glowing Count in a pocket (optional); the Pallid Heart at the
    end of the last fold.
THE WHALE FALL (140x92), the Abyss: on the Whispering Ledges of the Lantern Trench (87,105). THE CARCASS. A whale that
    sank to the trench floor long ago: in through the tail into one great angular hall inside its body, its ribs
    crossing it as bones you weave between, then the neck and the skull. Hagfish, bone-worms and the drowned whalers who
    came for its ambergris. Gnawmaw the Hagfish Queen among the ribs; Morrow the Last Flenser in the whalers' pocket
    through a breach in the belly (optional); What Ate the Whale in the skull.

Every way in and out is a portal; you arrive inside it. Every boss but the last can be walked past.
"""
import math
import os
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

SEA = "assets/tiles/sea/props/"

HOLE, GROTTO, MEANDER, FALL = "The Humming Hole", "The Bladder Grotto", "The Pale Meander", "The Whale Fall"
CAVES = (HOLE, GROTTO, MEANDER, FALL)
#: the sea map each opens off, its door there, and where you come back out
OUTSIDE = {HOLE: ("The Pearl Lagoon", (104, 33), (104, 30)),
           GROTTO: ("The Sunlit Canopy", (69, 29), (69, 26)),
           MEANDER: ("The Coral Gardens", (127, 97), (127, 94)),
           FALL: ("The Lantern Trench", (87, 105), (87, 102))}
PARENT = {c: OUTSIDE[c][0] for c in CAVES}
TIER = {HOLE: "shallows", GROTTO: "kelp", MEANDER: "coral", FALL: "abyss"}
SLUG = {HOLE: "humming_hole", GROTTO: "bladder_grotto", MEANDER: "pale_meander", FALL: "whale_fall"}
BAKED = {c: f"assets/tiles/sea/baked_{SLUG[c]}" for c in CAVES}
DESC = {
    HOLE: "A blue hole in the lagoon floor, going down further than the light does. The walls hum, very low, and the "
          "murlocs who came down to listen never went back up.",
    GROTTO: "Hollows in the stems under the Sunlit Canopy, with gas bladders the size of huts. The murlocs live in "
            "them, and something else listens in the stem.",
    MEANDER: "The grooves of a brain coral the size of a hill, one channel folding back and forth on itself. The "
             "pallid polyps grow thick here, and they glow in a pattern that isn't the Oaren's.",
    FALL: "A whale that sank to the trench floor before Lastglow was built, and everything in the deep has been eating "
          "it since. You walk in down its spine.",
}
SIZE = {HOLE: (100, 120), GROTTO: (124, 96), MEANDER: (120, 100), FALL: (140, 92)}
#: the cave's own door (back out to the sea map) and where you arrive inside
DOOR = {HOLE: (50, 2), GROTTO: (2, 56), MEANDER: (8, 2), FALL: (2, 46)}
START = {HOLE: (50, 6), GROTTO: (6, 56), MEANDER: (8, 6), FALL: (6, 46)}

BOSSES = {c: {} for c in CAVES}
FINAL = {HOLE: "The Sleeping Note", GROTTO: "The Listener in the Stem", MEANDER: "The Pallid Heart",
         FALL: "What Ate the Whale"}
OPTIONAL = {HOLE: "Mrrgle the Hum-Struck", GROTTO: "Mother Swell", MEANDER: "The Glowing Count",
            FALL: "Morrow, the Last Flenser"}


# ------------------------------------------------------------------------------------------------- the shapes
def _poly(b, pts, base=None):
    """Open every tile inside a polygon: angular rooms, not ellipses."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    for y in range(int(min(ys)), int(max(ys)) + 1):
        for x in range(int(min(xs)), int(max(xs)) + 1):
            inside, j = False, len(pts) - 1
            for i in range(len(pts)):
                (xi, yi), (xj, yj) = pts[i], pts[j]
                if (yi > y + 0.5) != (yj > y + 0.5) and x + 0.5 < (xj - xi) * (y + 0.5 - yi) / (yj - yi) + xi:
                    inside = not inside
                j = i
            if inside:
                b._open(x, y, base)


def _crack(b, pts, widths):
    """A fissure: segments whose width changes at every bend, so it pinches and widens like a real crack."""
    for (a, c), wa, wc in zip(zip(pts, pts[1:]), widths, widths[1:]):
        dx, dy = c[0] - a[0], c[1] - a[1]
        n = math.hypot(dx, dy) or 1
        px, py = -dy / n, dx / n
        _poly(b, [(a[0] + px * wa, a[1] + py * wa), (c[0] + px * wc, c[1] + py * wc),
                  (c[0] - px * wc, c[1] - py * wc), (a[0] - px * wa, a[1] - py * wa)])
        b.lobes([(int(c[0]), int(c[1]), int(wc), int(wc))])     # round the joint so the crack never pinches shut


def _wall(zone, a, c, w=1):
    """A line of rock: a rib bone across the hall."""
    n = int(max(abs(c[0] - a[0]), abs(c[1] - a[1]))) + 1
    for k in range(n + 1):
        x = int(round(a[0] + (c[0] - a[0]) * k / n))
        y = int(round(a[1] + (c[1] - a[1]) * k / n))
        for yy in range(y - w + 1, y + w):
            for xx in range(x - w + 1, x + w):
                if 0 <= xx < zone.width and 0 <= yy < zone.height:
                    zone.collision_layer[yy][xx] = "rock"


def _hole(b, zone):
    """THE FAULT: the blue hole is a crack in the limestone, dropping in a jagged zigzag that pinches and widens, with
    side cracks splitting off it into angular pockets."""
    main = [DOOR[HOLE], (50, 10), (36, 24), (60, 38), (40, 54), (64, 70), (44, 86), (56, 100)]
    _crack(b, main, [2, 3, 5, 3, 6, 3, 5, 4])
    # the bottom: a broken slab chamber, five-sided
    _poly(b, [(42, 98), (70, 96), (76, 108), (58, 116), (38, 110)])
    # side cracks: east to Bluejaw's den, west to the murloc king's ledge, and two dead ends
    _crack(b, [(60, 38), (74, 44), (86, 42)], [3, 2, 2])
    _poly(b, [(82, 34), (96, 36), (94, 52), (80, 50)])
    _crack(b, [(40, 54), (26, 50), (16, 58)], [3, 2, 2])
    _poly(b, [(6, 52), (20, 50), (22, 64), (10, 68)])
    _crack(b, [(36, 24), (20, 18)], [2, 2])
    _poly(b, [(12, 12), (22, 12), (24, 22), (14, 24)])
    _crack(b, [(64, 70), (80, 76)], [2, 2])
    _poly(b, [(78, 72), (88, 70), (90, 80), (80, 82)])
    bosses = [(88, 43, "Old Bluejaw"), (14, 58, "Mrrgle the Hum-Struck"), (57, 106, "The Sleeping Note")]
    chests = [(17, 18), (84, 76), (70, 102)]
    rooms = {"The Lip": (40, 0, 22, 18), "The Crack": (26, 16, 46, 80), "Bluejaw's Den": (78, 32, 20, 22),
             "The Listening Ledge": (4, 48, 20, 22), "The Bottom of the Hole": (36, 94, 42, 24)}
    return bosses, chests, rooms


#: the Bladder Grotto's honeycomb: (column, row) cells that exist, and which neighbours open into each other
HEX_CELLS = [(0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (1, 3), (2, 0), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (3, 3),
             (4, 0), (4, 1), (4, 2), (5, 1), (5, 2)]
HEX_LINKS = [((0, 2), (1, 2)), ((0, 1), (1, 1)), ((1, 2), (1, 3)), ((1, 1), (1, 0)), ((1, 1), (2, 1)), ((1, 3), (2, 3)),
             ((2, 1), (2, 0)), ((2, 1), (3, 1)), ((2, 3), (2, 2)), ((2, 2), (3, 2)), ((3, 2), (3, 3)), ((3, 1), (4, 1)),
             ((4, 1), (4, 0)), ((3, 2), (4, 2)), ((4, 2), (5, 2)), ((4, 1), (5, 1)), ((0, 1), (0, 2)), ((1, 2), (2, 2))]


def _hex_centre(c, r):
    return (14 + c * 19, 16 + r * 20 + (10 if c % 2 else 0))


def _grotto(b, zone):
    """THE HONEYCOMB: the gas bladders under the canopy grow packed together like cells in a comb. Some have burst
    and some never grew, and only some walls between them have been chewed through, so you pick your way across."""
    for (c, r) in HEX_CELLS:
        x, y = _hex_centre(c, r)
        _poly(b, [(x + 9 * math.cos(math.radians(a)), y + 8 * math.sin(math.radians(a))) for a in range(0, 360, 60)])
    for a, c in HEX_LINKS:
        b.corridor([_hex_centre(*a), _hex_centre(*c)], width=3)
    b.corridor([DOOR[GROTTO], _hex_centre(0, 2)], width=3)
    bosses = [(*_hex_centre(2, 0), "Gaspgill, Keeper of the Bladders"), (*_hex_centre(2, 3), "Mother Swell"),
              (*_hex_centre(5, 1), "The Listener in the Stem")]
    chests = [_hex_centre(1, 0), _hex_centre(4, 0), _hex_centre(3, 3)]
    rooms = {"The Outer Comb": (0, 0, 44, 96), "The Middle Comb": (44, 0, 40, 96), "The Inner Comb": (84, 0, 40, 96),
             "Gaspgill's Bladder": (_hex_centre(2, 0)[0] - 9, _hex_centre(2, 0)[1] - 8, 18, 16),
             "The Bloated Bladder": (_hex_centre(2, 3)[0] - 9, _hex_centre(2, 3)[1] - 8, 18, 16),
             "The Stem's Heart": (_hex_centre(5, 1)[0] - 9, _hex_centre(5, 1)[1] - 8, 18, 16)}
    return bosses, chests, rooms


def _meander(b, zone):
    """THE MEANDER: one channel folding back and forth, row under row, with a few angular pockets cut off it."""
    rows = [10, 30, 50, 70, 88]
    pts = [DOOR[MEANDER], (8, rows[0])]
    for i, y in enumerate(rows):
        left, right = 8, 110
        a, z = (left, right) if i % 2 == 0 else (right, left)
        # a gentle wave along each fold, like the coral's ridges
        for k in range(0, 11):
            x = a + (z - a) * k / 10
            pts.append((int(round(x)), int(round(y + 2 * math.sin(k * 1.3 + i)))))
        if i + 1 < len(rows):
            ny = rows[i + 1]
            ex = z + (4 if z == right else -4)
            pts += [(ex, y + 6), (ex, ny - 6), (z, ny)]
    b.corridor(pts, width=4)
    # angular pockets cut off the folds: a lozenge, a wedge, a slab
    _poly(b, [(60, 14), (66, 19), (60, 24), (54, 19)])
    b.corridor([(60, 12), (60, 16)], width=2)
    _poly(b, [(24, 55), (38, 55), (34, 65), (26, 65)])
    b.corridor([(30, 52), (30, 56)], width=2)
    _poly(b, [(83, 36), (93, 36), (93, 44), (83, 44)])
    b.corridor([(88, 32), (88, 37)], width=2)
    _poly(b, [(10, rows[4] - 5), (30, rows[4] - 4), (28, rows[4] + 6), (12, rows[4] + 5)])
    bosses = [(14, rows[1], "The Bleached Matron"), (30, 60, "The Glowing Count"), (20, rows[4], "The Pallid Heart")]
    chests = [(60, 20), (88, 40), (104, rows[3])]
    rooms = {"The First Fold": (2, 2, 116, 16), "The Second Fold": (2, 22, 116, 16), "The Third Fold": (2, 42, 116, 16),
             "The Fourth Fold": (2, 62, 116, 16), "The Last Fold": (2, 80, 116, 16),
             "The Counting Pocket": (24, 54, 14, 12)}
    return bosses, chests, rooms


def _fall(b, zone):
    """THE CARCASS: one great hall inside the whale's body, its ribs crossing it as bones you weave between, a narrow
    tail you come in by, the neck, and the skull beyond. A breach in its belly opens into a pocket where the whalers
    worked."""
    b.corridor([DOOR[FALL], (12, 46), (22, 46)], width=3)                       # in through the tail
    hull = [(22, 40), (40, 22), (92, 16), (112, 30), (112, 62), (92, 76), (40, 70), (22, 52)]
    _poly(b, hull)
    # the ribs: bones from the spine (the hull's top edge) and the belly, staggered so the way through weaves
    for k, x in enumerate(range(38, 108, 10)):
        if k % 2 == 0:
            _wall(zone, (x, 18), (x - 6, 50), 2)
        else:
            _wall(zone, (x, 74), (x - 6, 42), 2)
    # the neck and the skull: an angular room with the jaw closing on it
    b.corridor([(110, 46), (120, 46)], width=4)
    _poly(b, [(118, 30), (136, 26), (138, 66), (118, 62)])
    _wall(zone, (122, 40), (132, 36), 1)                                          # the upper jaw
    # the breach in the belly and the whalers' pocket under it
    b.corridor([(70, 72), (70, 80)], width=3)
    _poly(b, [(58, 80), (84, 80), (80, 88), (62, 88)])
    bosses = [(44, 30, "Gnawmaw the Hagfish Queen"), (71, 84, "Morrow, the Last Flenser"),
              (128, 50, "What Ate the Whale")]
    chests = [(100, 24), (62, 86), (134, 30)]
    rooms = {"The Tail": (0, 38, 24, 16), "The Body": (22, 14, 92, 64), "The Neck": (108, 40, 12, 12),
             "The Skull": (116, 24, 24, 44), "The Whalers' Pocket": (56, 78, 30, 12)}
    return bosses, chests, rooms


SHAPE = {HOLE: _hole, GROTTO: _grotto, MEANDER: _meander, FALL: _fall}

#: props (name, x, y, height), each moved to the nearest floor; sea props only
DRESSING = {
    HOLE: [("sea_barnacle_rock", 44, 16, 3), ("sea_sea_fan", 62, 36, 4), ("sea_tube_sponges", 40, 52, 3),
           ("sea_glow_clam", 50, 104, 2), ("sea_anemone_bed", 60, 68, 2), ("pw_brass_heap", 90, 48, 2),
           ("kf_murloc_hut", 12, 62, 4), ("sea_sea_stars", 46, 84, 2)],
    GROTTO: [("kf_gas_bladders", 33, 26, 4), ("kf_gas_bladders", 71, 46, 4), ("kf_gas_bladders", 90, 36, 4),
             ("kf_murloc_hut", 52, 36, 4), ("kf_kelp_stalk", 14, 36, 6), ("kf_fallen_stalk", 71, 66, 3),
             ("kf_abalone", 109, 56, 2), ("kf_coilspawn_nest", 33, 66, 3)],
    MEANDER: [("dc_brain_coral_ring", 40, 10, 4), ("dc_bleached_cluster", 90, 30, 3), ("dc_barrel_sponge", 20, 50, 3),
              ("dc_bleached_cluster", 70, 70, 3), ("dc_pillar_coral", 100, 88, 4), ("dc_staghorn_thicket", 50, 50, 3),
              ("dc_giant_clam", 60, 20, 2), ("dc_bleached_cluster", 26, 88, 3)],
    FALL: [("ab_bones_helmet", 30, 46, 2), ("ab_tube_worms", 58, 30, 3), ("ab_tube_worms", 80, 64, 3),
           ("ab_glass_sponge", 98, 46, 3), ("ab_dead_veil", 126, 60, 3), ("ab_bones_helmet", 76, 86, 2),
           ("ab_deep_clam", 64, 56, 2), ("ab_glow_anemones", 104, 60, 2)],
}


# ------------------------------------------------------------------------------------------------- the build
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


def _near(zone, x, y, rad=4, avoid=()):
    best = None
    for dy in range(-rad, rad + 1):
        for dx in range(-rad, rad + 1):
            xx, yy = int(x) + dx, int(y) + dy
            if 0 <= xx < zone.width and 0 <= yy < zone.height and zone.is_walkable(xx, yy) \
                    and all(abs(xx - a) > 2 or abs(yy - c) > 2 for (a, c) in avoid):
                d = dx * dx + dy * dy
                if best is None or d < best[0]:
                    best = (d, xx, yy)
    return None if best is None else (best[1], best[2])


def build(name):
    W, H = SIZE[name]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = PARENT[name]
    zone.fixed_spawns = False
    b = Builder(zone, wall_id="rock", floor_id="stone")
    bosses, chests, rooms = SHAPE[name](b, zone)
    dx, dy = DOOR[name]
    zone.collision_layer[dy][dx] = None
    _seal(zone, START[name])
    fixed = []
    for (x, y, n) in bosses:
        p = _near(zone, x, y)
        assert p, (name, "a boss with no floor", n, x, y)
        fixed.append((p[0], p[1], n))
    BOSSES[name].clear()
    BOSSES[name].update({n: (x, y) for (x, y, n) in fixed})
    final = next(f for f in fixed if f[2] == FINAL[name])
    zone.boss_position = final[:2]
    zone.boss_positions = list(fixed)
    spots = []
    for (x, y) in chests:
        p = _near(zone, x, y, avoid=[f[:2] for f in fixed])
        assert p, (name, "a chest with no floor", x, y)
        spots.append(p)
    zone.chest_spots = spots
    taken = [f[:2] for f in fixed] + spots + [DOOR[name], START[name]]
    for (pn, x, y, h) in DRESSING[name]:
        p = _near(zone, x, y, rad=5, avoid=taken)
        if p:
            b.prop(SEA + pn + ".png", p[0], p[1], h, solid=False, fraction=0.3)
            taken.append(p)
    seen = _reach(zone, START[name])
    missing = [t for t in fixed + [(x, y, "chest") for (x, y) in spots] + [(dx, dy, "door")]
               if (t[0], t[1]) not in seen]
    assert not missing, (name, "unreachable", missing)
    zone.add_subzone(name, 0, 0, W, H)
    for rname, (x, y, w, h) in rooms.items():
        zone.add_subzone(rname, x, y, w, h)
    return zone, b


def build_baked(name):
    return build(name)[0], None


def generate(name):
    zone, _b = build(name)
    from tools.handbuilt_vot_caves import register_baked
    if os.path.isdir(BAKED[name]):
        register_baked(zone, BAKED[name])
    for (x, y) in zone.chest_spots:
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    from world import underwater_effects as UW
    UW.apply(zone, TIER[name])
    return zone


if __name__ == "__main__":
    import sys
    only = [c for c in CAVES if SLUG[c] in sys.argv[1:]] or CAVES
    for n in only:
        z, _b = build(n)
        walk = sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", BOSSES[n])
        for y in range(0, z.height, 2):
            print(''.join('B' if any(abs(x - bx) < 2 and abs(y - by) < 2 for bx, by, _n in z.boss_positions)
                          else ('c' if any(abs(x - cx) < 2 and abs(y - cy) < 2 for cx, cy in z.chest_spots)
                                else ('.' if z.is_walkable(x, y) else ' ')) for x in range(0, z.width, 2)))
