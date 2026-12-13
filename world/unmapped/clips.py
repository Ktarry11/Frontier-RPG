"""The Unmapped's maps: a clip of a real zone (data/unmapped/clips.json), rebuilt as its own small map.

The clip keeps its zone's ground, water, roads and props exactly as they are, so a depth is recognisably a piece of
somewhere you know, torn out of its place. Nothing else comes with it: no portals, no people, no nodes or chests (those
are all kept by the zone's own name). A hidden zone's clips only come once that character has found the place.
"""
import json
import random
from functools import lru_cache
from pathlib import Path

from world.unmapped import UNMAPPED_ZONE

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "unmapped" / "clips.json"
GATE_ART = "assets/buildings/tb_unmapped_gate.png"


@lru_cache(maxsize=1)
def clips():
    try:
        return json.loads(DATA.read_text(encoding="utf-8")).get("clips") or []
    except (OSError, ValueError):
        return []


def found(zone):
    try:
        from world.atlas import record
        return zone in record().discovered
    except Exception:                       # noqa: BLE001
        return False


def usable():
    """The clips a run can use now: hidden ones only once found."""
    return [c for c in clips() if not c.get("hidden") or found(c["zone"]) or found(c.get("table_zone"))]


def pick(n, rng=random, avoid=()):
    """n different clips from different zones, avoiding the zones in `avoid`."""
    pool = usable()
    rng.shuffle(pool)
    out, zones = [], set(avoid)
    for c in pool:
        if c["zone"] in zones:
            continue
        out.append(c)
        zones.add(c["zone"])
        if len(out) >= n:
            break
    return out


#: the zone manager, set when a run starts, so a door can name the part of a zone it was cut from
ZM = None


def place_name(clip):
    """What a door calls the place: the cave, else the named part of the zone it was cut from, else the zone."""
    if clip.get("cave"):
        return clip["cave"]
    try:
        src = ZM.get_zone_by_name(clip["zone"]) if ZM is not None else None
        sz = src.get_subzone_at(clip["x"] + clip["w"] // 2, clip["y"] + clip["h"] // 2) if src is not None else None
        if sz and sz.get("name"):
            return sz["name"]
    except Exception:                       # noqa: BLE001
        pass
    return clip["zone"]


def build(clip, zm, depth, weird=None, rng=random):
    """The depth's Tilemap, cut from the clip's zone (None if the zone isn't loaded), with whatever is strange about
    it (world/unmapped/weird.py; `weird` is the door's plan for it). tm.clip_used is the clip as built: a mirrored
    depth has its start, pulls and arena flipped too."""
    tm = _cut(clip, zm, depth)
    if tm is None:
        return None
    tm.clip_used = clip
    if weird:
        _make_weird(tm, clip, zm, depth, weird, rng)
    return tm


def _make_weird(tm, clip, zm, depth, weird, rng):
    from world.unmapped import weird as W
    line = None
    need = W.reached(tm, clip)          # what you can walk to in the clean clip stays walkable to
    if weird.get("stitch"):
        other = _cut(weird["stitch"], zm, depth)
        # a map that floats over a sky is see-through where its land ends, and one drawn tile by tile needs its
        # own zone's textures: neither can be the other half
        if other is not None and not getattr(other, "sky", None) and _painted(other) \
                and (other.width, other.height) == (tm.width, tm.height):
            keep = W.keep_tiles(clip, tm.width, tm.height)
            saved = _snapshot(tm)
            W.stitch(tm, other, weird.get("stitch_side", "right"), rng, keep=keep)
            if W.walkable_path(tm, clip, need):
                line = tm.stitched_line
                tm.stitched_from = place_name(weird["stitch"])
            else:
                _restore(tm, saved)
    if weird.get("light_from"):
        src = zm.get_zone_by_name(weird["light_from"])
        if src is not None:
            W.borrow_light(tm, src)
    if weird.get("cast"):
        W.cast(tm, weird["cast"])
    if weird.get("strays"):
        src = zm.get_zone_by_name(weird["strays"]["zone"])
        if src is not None:
            props = W.stray_props(src, weird["strays"]["n"], rng)
            W.place_strays(tm, clip, props, rng, avoid=W.keep_tiles(clip, tm.width, tm.height), need=need)
    if weird.get("broken"):
        W.break_ground(tm, clip, rng, need=need)
    if weird.get("seams"):
        W.add_seams(tm, clip, weird["seams"], rng, line=line)
    if weird.get("mirror"):
        flipped = W.mirror(tm, clip)
        if getattr(tm, "seams", None):
            for sm in tm.seams:
                sm["x"] = tm.width - sm["x"] - sm["size"]
        if getattr(tm, "void", None):
            tm.void["blobs"] = [(tm.width - b[0], b[1], b[2], b[3], b[4], not b[5]) for b in tm.void["blobs"]]
        tm.clip_used = flipped
    if weird.get("unsure"):
        tm.description = W.depth_line(depth, place_name(clip), unsure=True, rng=rng)
    tm.weird = {k: v for k, v in weird.items() if k not in ("stitch",)}


def _painted(tm):
    """True if a cut's ground is painted (baked chunks under nearly every tile). The other half of a stitch is laid
    over as a picture, and a place drawn tile by tile from its zone's own textures can't be: out of its zone it'd
    come out as plain grid."""
    lookup = getattr(tm, "_ground_chunk_lookup", {}) or {}
    return len(lookup) >= 0.9 * tm.width * tm.height


def _snapshot(tm):
    import copy
    keys = ("base_layer", "visual_layer", "collision_layer", "ground_chunks", "water_chunks", "obstacle_chunks",
            "landmarks", "road_segments", "_ground_chunk_lookup", "_water_chunk_lookup", "_obstacle_chunk_lookup")
    return {k: copy.copy(getattr(tm, k)) if not k.endswith("_layer") else [list(r) for r in getattr(tm, k)]
            for k in keys if hasattr(tm, k)}


def _restore(tm, saved):
    for k, v in saved.items():
        setattr(tm, k, v)
    tm.stitched_line = None
    tm.stitch = None


def _cut(clip, zm, depth):
    from world.tilemap import Tilemap
    src = zm.get_zone_by_name(clip["zone"])
    if src is None:
        return None
    x0, y0, w, h = clip["x"], clip["y"], clip["w"], clip["h"]
    tm = Tilemap(UNMAPPED_ZONE, w, h, f"Depth {depth} of the Unmapped. It was part of {place_name(clip)} once.")
    for y in range(h):
        for x in range(w):
            for layer in ("base_layer", "visual_layer", "collision_layer"):
                getattr(tm, layer)[y][x] = getattr(src, layer)[y0 + y][x0 + x]

    def inside(ax, ay, aw, ah):
        return ax < x0 + w and ay < y0 + h and ax + aw > x0 and ay + ah > y0

    for c in src.ground_chunks:
        if inside(c["anchor_x"], c["anchor_y"], c["width_tiles"], c["height_tiles"]):
            tm.add_ground_chunk(c["sprite_key"], c["anchor_x"] - x0, c["anchor_y"] - y0, c["width_tiles"],
                                c["height_tiles"])
    for c in src.water_chunks:
        if inside(c["anchor_x"], c["anchor_y"], c["width_tiles"], c["height_tiles"]):
            tm.add_water_chunk(c["sprite_key"], c["anchor_x"] - x0, c["anchor_y"] - y0, c["width_tiles"],
                               c["height_tiles"])
    for c in getattr(src, "obstacle_chunks", []):
        if inside(c["anchor_x"], c["anchor_y"], c["width_tiles"], c["height_tiles"]):
            tm.add_obstacle_chunk(c["sprite_key"], c["anchor_x"] - x0, c["anchor_y"] - y0, c["width_tiles"],
                                  c["height_tiles"])
    for r in getattr(src, "road_segments", []):
        lo_x, hi_x = sorted((r["x0"], r["x1"]))
        lo_y, hi_y = sorted((r["y0"], r["y1"]))
        if inside(lo_x, lo_y, hi_x - lo_x + 1, hi_y - lo_y + 1):
            tm.road_segments.append(dict(r, x0=r["x0"] - x0, x1=r["x1"] - x0, y0=r["y0"] - y0, y1=r["y1"] - y0))
    for lm in src.landmarks:
        if inside(lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]):
            tm.landmarks.append(dict(lm, anchor_x=lm["anchor_x"] - x0, anchor_y=lm["anchor_y"] - y0))
    for attr in ("light", "sky", "shade", "weather", "overhead"):
        if hasattr(src, attr):
            setattr(tm, attr, getattr(src, attr))
    tm.region = UNMAPPED_ZONE
    tm.is_cave = True
    tm.fixed_spawns = True
    tm.is_unmapped = True
    tm.unmapped_from = place_name(clip)
    return tm


def add_gate(tm, ax, ay):
    """The way on: the Unmapped gate standing at the arena, its foot at (ax, ay). Returns the tile in front of it,
    where the way on is used."""
    from world.town.town_map import footprint
    w, h = footprint(GATE_ART, 3.4)
    left, top = ax - w // 2, ay - h + 1
    tm.add_landmark(GATE_ART, left, top, w, h, solid=False)
    for x in range(left, left + w):
        if x != ax and 0 <= x < tm.width and 0 <= ay < tm.height:
            tm.collision_layer[ay][x] = "landmark"
    return ax, ay + 1
