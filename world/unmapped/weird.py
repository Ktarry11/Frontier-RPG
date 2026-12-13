"""THE DEEPER, THE WEIRDER (Kyle, 13 Dec 2026: "The further down you go the weirder it becomes", "Let's make it weird",
and on the ladder below: "The concepts are good though bro. So let's do that to 200+ for now").

Up to depth 24 a depth is a clean clip of somewhere you know. Past that the place itself starts coming apart, one step
at a time, and every step stacks on the ones before it:

  25+   SEAMS          faint violet cracks over the ground, more of them the deeper you go       (art: um_seam_*)
  50+   STITCHED       the depth is two clips from two zones sewn together along a torn line
  75+   WRONG LIGHT    another zone's light, shade and weather over this one, and a violet cast
  100+  STRAY THINGS   props from another zone standing where they don't belong; some clips come mirrored
  150+  BROKEN GROUND  the clip in pieces, with dark void between them                         (art: um_void_*)
  200+  THE DEEP       all of it at full strength, the originals come more often than world bosses, and the
                       depth's own line stops being sure where the place came from

The ladder stops at 200 for now; it'll be stretched as the Unmapped goes deeper (Kyle: "Eventually it will go to
depth 1000 as we add more raids").

What a depth gets is decided when its door appears (Run.roll_doors), so the door can say so truthfully, and built in
clips.build. Nothing here may block the way: every stitched, stray-strewn or broken depth is walked from the start
through every pull to the arena before it's used, and falls back a step if the walk fails.

Art-gated steps (seams, broken ground) switch on by themselves once their pictures are on disk.
"""
import os
import random
from collections import deque

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

SEAMS_FROM, STITCH_FROM, LIGHT_FROM, STRAY_FROM, BROKEN_FROM, DEEP_FROM = 25, 50, 75, 100, 150, 200
FULL_AT = 200                     # every step is at full strength by here

SEAM_ART = "assets/effects/ground/um_seam_{}.png"      # um_seam_1 .. um_seam_6
SEAM_KINDS = 6
VOID_ART = "assets/effects/ground/um_void.png"         # one seamless texture of the dark under the world

#: the violet cast at full strength (multiplied over the screen; white is no change)
CAST = (196, 168, 240)


def ramp(depth, start, lo, hi, full=FULL_AT):
    """lo at `start`, rising in a straight line to hi at `full`; 0 before `start`."""
    d = int(depth)
    if d < start:
        return 0.0
    k = min(1.0, (d - start) / float(max(1, full - start)))
    return lo + (hi - lo) * k


def stitch_chance(d):
    return ramp(d, STITCH_FROM, 0.15, 0.6)


def light_chance(d):
    return ramp(d, LIGHT_FROM, 0.2, 0.65)


def cast_strength(d):
    """How far toward CAST the violet cast goes: a touch at 75, all the way by 200."""
    return ramp(d, LIGHT_FROM, 0.2, 1.0)


def mirror_chance(d):
    return ramp(d, STRAY_FROM, 0.15, 0.4)


def stray_count(d, rng=random):
    """How many props from somewhere else stand in this depth."""
    if d < STRAY_FROM:
        return 0
    hi = 1 + int(ramp(d, STRAY_FROM, 1, 5))
    return rng.randint(max(0, hi - 2), hi)


def seam_count(d):
    return int(round(ramp(d, SEAMS_FROM, 2, 14)))


def broken_chance(d):
    return ramp(d, BROKEN_FROM, 0.2, 0.55)


def unsure_chance(d):
    return ramp(d, DEEP_FROM, 0.35, 0.8, full=260)


def original_share(d):
    """What share of the ends are the Unmapped's own originals. Below the deep they come about as often as their
    weight of 3 gives (about one in seventeen); from 200 down they outnumber the world's bosses."""
    if int(d) < DEEP_FROM:
        return None
    return ramp(d, DEEP_FROM, 0.52, 0.65, full=260)


def art_ready(kind):
    if kind == "void":
        return os.path.exists(os.path.join(ROOT, VOID_ART))
    return all(os.path.exists(os.path.join(ROOT, SEAM_ART.format(i))) for i in range(1, SEAM_KINDS + 1))


# ---------------------------------------------------------------------- deciding, at the door
def plan(clip, depth, rng=random, pick=None):
    """What's strange about the depth behind a door: a dict, empty for a clean one. `pick(n, rng, avoid)` is
    clips.pick."""
    d = int(depth)
    out = {}
    if pick is None:
        from world.unmapped.clips import pick
    here = [clip["zone"]]
    if d >= STITCH_FROM and rng.random() < stitch_chance(d):
        other = pick(1, rng, avoid=here)
        if other:
            out["stitch"] = other[0]
            out["stitch_side"] = rng.choice(("left", "right", "top", "bottom"))
            here.append(other[0]["zone"])
    if d >= LIGHT_FROM:
        if rng.random() < light_chance(d):
            donor = pick(1, rng, avoid=here)
            if donor:
                out["light_from"] = donor[0]["zone"]
        out["cast"] = round(cast_strength(d), 3)
    if d >= STRAY_FROM:
        n = stray_count(d, rng)
        if n:
            src = out.get("stitch") or (pick(1, rng, avoid=here) or [None])[0]
            if src:
                out["strays"] = {"zone": src["zone"], "n": n}
        if rng.random() < mirror_chance(d):
            out["mirror"] = True
    if d >= SEAMS_FROM and art_ready("seam"):
        out["seams"] = seam_count(d)
    if d >= BROKEN_FROM and art_ready("void") and rng.random() < broken_chance(d):
        out["broken"] = True
    if d >= DEEP_FROM and rng.random() < unsure_chance(d):
        out["unsure"] = True
    return out


UNSURE = (
    "It might have been part of {p} once.",
    "It could have been part of {p} once, or somewhere very like it.",
    "Parts of it remember {p}, and the rest remembers nowhere at all.",
    "It was part of {p} once, or {p} was part of it.",
    "It looks like {p}, if {p} had been left out in the dark for a very long time.",
)


def depth_line(depth, place, unsure=False, rng=random):
    if not unsure:
        return f"Depth {depth} of the Unmapped. It was part of {place} once."
    return f"Depth {depth} of the Unmapped. " + rng.choice(UNSURE).format(p=place)


def door_notes(weird, place_of):
    """Plain lines for a door card: what's strange about the depth behind it. `place_of(clip)` names a clip."""
    notes = []
    if weird.get("stitch"):
        notes.append(f"It's torn in two, and half of it comes from {place_of(weird['stitch'])}.")
    if weird.get("light_from"):
        notes.append(f"It's lit by {weird['light_from']}'s light instead of its own.")
    if weird.get("mirror"):
        notes.append("It's mirrored left to right.")
    if weird.get("strays"):
        notes.append("Things stand in it that don't belong there.")
    if weird.get("broken"):
        notes.append("It's broken into pieces over the dark.")
    return notes


# ---------------------------------------------------------------------- building
def mirror(tm, clip):
    """Flip a freshly built depth left to right, and its clip's spots with it. Returns the flipped clip."""
    w = tm.width
    for layer in ("base_layer", "visual_layer", "collision_layer"):
        for row in getattr(tm, layer):
            row.reverse()

    def flip_key(k):
        return k if (not isinstance(k, str) or k.endswith("#mirror")) else k + "#mirror"

    for name in ("ground_chunks", "water_chunks", "obstacle_chunks"):
        lookup = {"ground_chunks": "_ground_chunk_lookup", "water_chunks": "_water_chunk_lookup",
                  "obstacle_chunks": "_obstacle_chunk_lookup"}[name]
        chunks = getattr(tm, name, None) or []
        table = getattr(tm, lookup, None)
        if table is not None:
            table.clear()
        for c in chunks:
            c["anchor_x"] = w - c["anchor_x"] - c["width_tiles"]
            c["sprite_key"] = flip_key(c["sprite_key"])
            if "only" in c:
                c["only"] = frozenset((w - 1 - x, y) for x, y in c["only"])
            if table is not None:
                for dy in range(c["height_tiles"]):
                    for dx in range(c["width_tiles"]):
                        x, y = c["anchor_x"] + dx, c["anchor_y"] + dy
                        if 0 <= x < w and 0 <= y < tm.height and ("only" not in c or (x, y) in c["only"]):
                            table[(x, y)] = c
    for lm in tm.landmarks:
        lm["anchor_x"] = w - lm["anchor_x"] - lm["width_tiles"]
        lm["sprite_key"] = flip_key(lm["sprite_key"])
        if lm.get("after_sprite"):
            lm["after_sprite"] = flip_key(lm["after_sprite"])
        if lm.get("later"):
            lm["later"] = [[q, flip_key(s)] for q, s in lm["later"]]
    for r in tm.road_segments:
        r["x0"], r["x1"] = w - 1 - r["x0"], w - 1 - r["x1"]
    st = getattr(tm, "stitch", None)
    if st:
        st["side"] = {"left": "right", "right": "left"}.get(st["side"], st["side"])
        st["curve"] = [(w - x, y) for x, y in st["curve"]]
        for kind in ("ground", "water", "obstacle"):
            st[kind] = [dict(c, anchor_x=w - c["anchor_x"] - c["width_tiles"], sprite_key=flip_key(c["sprite_key"]))
                        for c in st[kind]]
        st["roads"] = [dict(r, x0=w - 1 - r["x0"], x1=w - 1 - r["x1"]) for r in st["roads"]]
        for k in ("base", "collision"):
            for row in st[k]:
                row.reverse()
    fx = lambda p: [w - 1 - p[0], p[1]]       # noqa: E731
    out = dict(clip, start=fx(clip["start"]), arena=fx(clip["arena"]), pulls=[fx(p) for p in clip["pulls"]])
    return out


def _seam_line(side, w, h, rng, keep=()):
    """The torn line: for each row (left/right) or column (top/bottom), where the other place begins. It wanders,
    never crosses a tile in `keep`, and never jumps more than a tile from one row to the next, so the curve drawn
    through it (tear_curve) stays smooth and true to the tiles under it."""
    across = side in ("left", "right")
    n, span = (h, w) if across else (w, h)
    lo, hi = int(span * 0.3), int(span * 0.7)
    at = int(span * rng.uniform(0.42, 0.58))
    drift = rng.uniform(-0.6, 0.6)
    line = []
    for _ in range(n):
        at = max(lo, min(hi, at + rng.choice((-1, 0, 0, 1)) + (1 if rng.random() < abs(drift) * 0.3 else 0)
                         * (1 if drift > 0 else -1)))
        line.append(at)
    # keep: the other place may not reach a kept tile. "theirs" is x < line (left) or x >= line (right): work in
    # "how far theirs reaches" terms, reach = line (left/top) or span - line (right/bottom), and cap it
    near = side in ("left", "top")
    reach = [v if near else span - v for v in line]
    for (x, y) in keep:
        i, j = (y, x) if across else (x, y)
        if 0 <= i < n:
            cap = j if near else span - 1 - j
            reach[i] = min(reach[i], cap)
    for _ in range(n):                    # no more than a tile between neighbours, only ever by giving way
        changed = False
        for i in range(n):
            for k in (i - 1, i + 1):
                if 0 <= k < n and reach[i] > reach[k] + 1:
                    reach[i] = reach[k] + 1
                    changed = True
        if not changed:
            break
    return [max(0, r) if near else span - max(0, r) for r in reach]


def other_side(side, line, x, y):
    """True if (x, y) is on the stitched-in side of the line."""
    if side == "left":
        return x < line[y]
    if side == "right":
        return x >= line[y]
    if side == "top":
        return y < line[x]
    return y >= line[x]


def tear_curve(side, line, wobble=0.18, seed=0):
    """The tear as a smooth curve in tile units: [(x, y), ...] through the line's boundary at each row's middle,
    eased between rows (Catmull-Rom) with a slight wobble, from one edge of the map to the other."""
    import math
    across = side in ("left", "right")
    n = len(line)
    pts = []
    def at(i):
        return line[max(0, min(n - 1, i))]
    for i in range(n):
        p0, p1, p2, p3 = at(i - 1), at(i), at(i + 1), at(i + 2)
        for step in range(8):
            t = step / 8.0
            v = 0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                       + (-p0 + 3 * p1 - 3 * p2 + p3) * t * t * t)
            u = i + 0.5 + t
            v += wobble * math.sin(u * 2.3 + seed) * math.sin(u * 0.7 + seed * 1.7)
            pts.append((v, u) if across else (u, v))
    first = (line[0], 0.0) if across else (0.0, line[0])
    last = (line[-1], float(n)) if across else (float(n), line[-1])
    return [first] + pts + [last]


def stitch(tm, other, side, rng, keep=()):
    """Sew `other` (a tilemap built from another clip, the same size) into `tm` past a torn line on `side`. The
    tiles (what you walk on) change tile by tile; the picture of the other place is laid over this one along a
    smooth curve (ui/tilemap_renderer._draw_stitch), so the tear never reads as a staircase of tiles. `keep` is
    tiles that must stay this clip's (round the start, pulls and arena). Returns the set of stitched tiles."""
    w, h = tm.width, tm.height
    line = _seam_line(side, w, h, rng, keep)
    theirs = {(x, y) for y in range(h) for x in range(w) if other_side(side, line, x, y)}
    mine = {(x, y) for y in range(h) for x in range(w)} - theirs
    for (x, y) in theirs:
        for layer in ("base_layer", "visual_layer", "collision_layer"):
            getattr(tm, layer)[y][x] = getattr(other, layer)[y][x]

    def cells(c):
        return {(c["anchor_x"] + dx, c["anchor_y"] + dy) for dy in range(c["height_tiles"])
                for dx in range(c["width_tiles"])}

    # this place's own water and rock stop at the tear (they're drawn only on their own kind of tile, and those
    # tiles are the other place's now); its ground runs on under the other place's picture
    # props and roads stand wholly on one side or not at all; a prop that would straddle the tear is left out, and
    # the invisible wall its footprint left is taken away with it
    lms = []
    for src, side_cells in ((tm.landmarks, mine), (other.landmarks, theirs)):
        for lm in src:
            fp = {(x, y) for x, y in cells(lm) if 0 <= x < w and 0 <= y < h}
            if fp and fp <= side_cells:
                lms.append(lm)
            else:
                for x, y in fp & side_cells:
                    if tm.collision_layer[y][x] == "landmark":
                        tm.collision_layer[y][x] = None
    tm.landmarks = lms
    roads = []
    for r in tm.road_segments:
        if (r["x0"], r["y0"]) in mine and (r["x1"], r["y1"]) in mine:
            roads.append(r)
    tm.road_segments = roads
    other_roads = [r for r in other.road_segments if (r["x0"], r["y0"]) in theirs and (r["x1"], r["y1"]) in theirs]
    # the other place's tiles are covered by its own picture (the stitch overlay), so the tile-by-tile pass mustn't
    # draw them again from this zone's textures: point those tiles at the other place's chunks
    for lookup in ("_ground_chunk_lookup", "_water_chunk_lookup", "_obstacle_chunk_lookup"):
        mine_t, theirs_t = getattr(tm, lookup, None), getattr(other, lookup, None)
        if mine_t is None or theirs_t is None:
            continue
        for xy in theirs:
            if xy in theirs_t:
                mine_t[xy] = theirs_t[xy]
            else:
                mine_t.pop(xy, None)
    tm.stitched_line = (side, line)
    tm.stitch = {"side": side, "curve": tear_curve(side, line, seed=rng.random() * 6.28),
                 "ground": list(other.ground_chunks), "water": list(other.water_chunks),
                 "obstacle": list(getattr(other, "obstacle_chunks", []) or []), "roads": other_roads,
                 "base": [list(r) for r in other.base_layer], "collision": [list(r) for r in other.collision_layer]}
    return theirs


def _goals(clip):
    ax, ay = clip["arena"]
    return [tuple(p) for p in clip["pulls"]] + [(ax, ay + 2)]


def reached(tm, clip):
    """Which of the clip's pulls and its boss spot you can walk to from the start (4-way, like the party walks)."""
    sx, sy = clip["start"]
    if not tm.is_walkable(sx, sy):
        return set()
    seen, q = {(sx, sy)}, deque([(sx, sy)])
    while q:
        x, y = q.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if (nx, ny) not in seen and 0 <= nx < tm.width and 0 <= ny < tm.height and tm.is_walkable(nx, ny):
                seen.add((nx, ny))
                q.append((nx, ny))
    return {g for g in _goals(clip) if g in seen}


def walkable_path(tm, clip, need=None):
    """Can you still walk to everything you could walk to before? `need` is reached() of the clean clip (all of
    the pulls and the boss spot if not given)."""
    need = set(_goals(clip)) if need is None else set(need)
    return need <= reached(tm, clip)


def keep_tiles(clip, w, h):
    """The tiles a stitch never takes: round the start, each pull and the arena, and a corridor between them."""
    pts = [tuple(clip["start"])] + [tuple(p) for p in clip["pulls"]] + [tuple(clip["arena"])]
    out = set()
    for (x, y) in pts:
        for dy in range(-3, 4):
            for dx in range(-3, 4):
                if 0 <= x + dx < w and 0 <= y + dy < h:
                    out.add((x + dx, y + dy))
    return out


def stray_props(src_tm, n, rng):
    """Props from another place that a depth could carry: modest ones (at most 4 by 5 tiles), never a building or
    a way in or out."""
    bad = ("portal", "door", "gate", "mouth", "entrance", "building", "house", "tower", "bridge", "inn", "hut",
           "tent", "wall", "dock", "ship")
    pool = []
    for lm in getattr(src_tm, "landmarks", []):
        k = str(lm.get("sprite_key", "")).lower()
        if lm.get("rotation") or lm.get("after_quest") or lm.get("later") or lm.get("cutscene_hide"):
            continue
        if not (1 <= lm["width_tiles"] <= 4 and 1 <= lm["height_tiles"] <= 5):
            continue
        if any(b in k for b in bad):
            continue
        pool.append(lm)
    rng.shuffle(pool)
    seen, out = set(), []
    for lm in pool:
        if lm["sprite_key"] in seen:
            continue
        seen.add(lm["sprite_key"])
        out.append(lm)
        if len(out) >= n:
            break
    return out


def place_strays(tm, clip, props, rng, avoid=(), need=None):
    """Stand each stray prop on open ground away from the way through, solid like the prop it came from; a stray
    that would cut the way is taken back up. Returns how many stand."""
    avoid = set(avoid)
    placed = 0
    for lm in props:
        w, h = lm["width_tiles"], lm["height_tiles"]
        for _ in range(40):
            ax, ay = rng.randrange(1, max(2, tm.width - w - 1)), rng.randrange(1, max(2, tm.height - h - 1))
            fp = [(ax + dx, ay + dy) for dy in range(h) for dx in range(w)]
            if any(p in avoid or not tm.is_walkable(*p) for p in fp):
                continue
            # the bottom row stands, the rest is the picture rising behind it
            feet = [(ax + dx, ay + h - 1) for dx in range(w)]
            before = {p: tm.collision_layer[p[1]][p[0]] for p in feet}
            for x, y in feet:
                tm.collision_layer[y][x] = "landmark"
            if walkable_path(tm, clip, need):
                tm.landmarks.append({"sprite_key": lm["sprite_key"], "anchor_x": ax, "anchor_y": ay,
                                     "width_tiles": w, "height_tiles": h, "rotation": 0, "stray": True})
                for p in fp:
                    avoid.add(p)
                placed += 1
                break
            for (x, y), v in before.items():
                tm.collision_layer[y][x] = v
    return placed


def borrow_light(tm, src_tm):
    """Another place's light, shade and weather over this one."""
    for attr in ("light", "shade", "weather"):
        v = getattr(src_tm, attr, None)
        if v:
            setattr(tm, attr, [dict(x) for x in v] if isinstance(v, list) else dict(v))
        elif hasattr(tm, attr):
            setattr(tm, attr, None)


def cast(tm, strength):
    """The violet cast: tm.tint = (r, g, b), multiplied over the world. strength 1 is CAST itself."""
    if strength <= 0:
        return
    k = min(1.0, strength)
    tm.tint = tuple(int(round(255 + (c - 255) * k)) for c in CAST)


def add_seams(tm, clip, n, rng, line=None):
    """Lay n seam cracks on open ground (and along a stitched tear, if there is one). Decoration: walked over."""
    spots = []
    if line:
        side, ln = line
        for i in range(0, len(ln), 4):
            if side in ("left", "right"):
                spots.append((ln[i], i))
            else:
                spots.append((i, ln[i]))
    for _ in range(n):
        spots.append((rng.randrange(1, tm.width - 2), rng.randrange(1, tm.height - 2)))
    tm.seams = [{"art": SEAM_ART.format(rng.randint(1, SEAM_KINDS)), "x": x, "y": y, "size": rng.choice((2, 2, 3)),
                 "mirror": rng.random() < 0.5} for x, y in spots]


def blob_radius(blob, ang):
    """How far a hole in the ground reaches at an angle, in tiles: an ellipse with a ragged edge."""
    import math
    cx, cy, rx, ry, seed = blob[:5]
    if len(blob) > 5 and blob[5]:          # a mirrored depth's hole: the same ragged edge, flipped
        ang = math.pi - ang
    wob = 1 + 0.16 * math.sin(ang * 3 + seed) + 0.09 * math.sin(ang * 7 + seed * 2.1) + 0.05 * math.sin(ang * 13 + seed)
    return wob * (rx * ry) / math.hypot(ry * math.cos(ang), rx * math.sin(ang))


def in_blob(blob, x, y):
    import math
    cx, cy = blob[0], blob[1]
    dx, dy = x - cx, y - cy
    return math.hypot(dx, dy) <= blob_radius(blob, math.atan2(dy, dx))


def break_ground(tm, clip, rng, need=None):
    """BROKEN GROUND: patches of the depth have fallen away into the dark. Each hole is a ragged ellipse drawn
    smooth over the ground (ui/tilemap_renderer._draw_void), and the tiles whose middle lies in it block like a
    prop's footprint. A hole never touches the way through, and is put back if the walk fails."""
    keep = keep_tiles(clip, tm.width, tm.height)
    blobs = []
    for _ in range(rng.randint(3, 6)):
        blob = (rng.uniform(3, tm.width - 3), rng.uniform(3, tm.height - 3), rng.uniform(1.8, 4.2),
                rng.uniform(1.4, 3.2), rng.uniform(0, 6.28), False)
        tiles = {(x, y) for y in range(tm.height) for x in range(tm.width) if in_blob(blob, x + 0.5, y + 0.5)}
        if not tiles or tiles & keep:
            continue
        before = {p: tm.collision_layer[p[1]][p[0]] for p in tiles}
        for x, y in tiles:
            tm.collision_layer[y][x] = "landmark"
        if walkable_path(tm, clip, need):
            blobs.append(blob)
            tm.landmarks = [lm for lm in tm.landmarks
                            if not any((lm["anchor_x"] + dx, lm["anchor_y"] + lm["height_tiles"] - 1) in tiles
                                       for dx in range(lm["width_tiles"]))]
        else:
            for (x, y), v in before.items():
                tm.collision_layer[y][x] = v
    tm.void = {"art": VOID_ART, "blobs": blobs}
    return blobs
