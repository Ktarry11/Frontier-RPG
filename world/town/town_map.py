"""Your town as a map (claude/unmapped_town_design.md, section 3).

The town is built at runtime from its state (world/town/state.py), never baked into the ready world, because every
character's town is different and it changes while you play.

THE CANVAS is SIZE x SIZE tiles with world tile (0, 0) at (ORIGIN, ORIGIN), so the first clearing sits in the middle
and the land can open ORIGIN tiles in every direction (25 land chunks each way: endless in practice, and raising
SIZE later moves nothing, since the town keeps everything in world tiles). Waystones and other fixed things therefore
have fixed map tiles.

  * Open land is walkable, on the biome's baked ground (tools/bake_town_ground.py), laid down repeating.
  * Land not opened yet is wild: the same ground, blocked, and thick with the biome's trees and rocks for WILD_DEPTH
    chunks out from the open land. Further out nobody can see it, so nothing is drawn there.
  * Everything placed is a landmark with its base solid, the way the handbuilt towns place props.
"""
import random

from world.tilemap import Tilemap
from world.town import biomes as B
from world.town.state import CHUNK

TOWN_ZONE = "Frontier Claim"
SIZE = 600
ORIGIN = 300
GROUND_CHUNK = 20
GROUND_FIELD = 120
#: chunks of wild trees drawn round the open land
WILD_DEPTH = 2
#: wild props per wild chunk
WILD_PER_CHUNK = (5, 8)


def to_map(wx, wy):
    return wx + ORIGIN, wy + ORIGIN


def to_world(mx, my):
    return mx - ORIGIN, my - ORIGIN


def _aspect(path):
    from PIL import Image
    with Image.open(path) as im:
        return im.width / im.height


_ASPECT = {}


def aspect(path):
    if path not in _ASPECT:
        try:
            _ASPECT[path] = _aspect(path)
        except OSError:
            _ASPECT[path] = 1.0
    return _ASPECT[path]


def footprint(path, height):
    """(width, height) in tiles for a sprite drawn `height` tiles tall."""
    return max(1, round(height * aspect(path))), max(1, round(height))


def build(state, at=None):
    """The town's Tilemap, from scratch. `at` is the market hour (for what's still being built)."""
    tm = Tilemap(TOWN_ZONE, SIZE, SIZE, "Your own claim at the edge of the world.")
    tm.region = ""
    tm.is_cave = False
    tm.is_player_town = True
    biome = B.get(state.biome) or B.get("forest")
    base = {"island": "sand", "desert": "sand", "coast": "grass", "tundra": "stone", "mountain": "stone",
            "seam_waste": "dirt"}.get(state.biome, "grass")
    # every tile blocked, then the open land opened
    for y in range(SIZE):
        row_b, row_c = tm.base_layer[y], tm.collision_layer[y]
        for x in range(SIZE):
            row_b[x] = base
            row_c[x] = "landmark"
    for (cx, cy) in state.chunks:
        mx0, my0 = to_map(cx * CHUNK, cy * CHUNK)
        for y in range(my0, my0 + CHUNK):
            for x in range(mx0, mx0 + CHUNK):
                if 0 <= x < SIZE and 0 <= y < SIZE:
                    tm.collision_layer[y][x] = None
    _ground(tm, state)
    # water you've dug (world/town/roads.py WATER) can't be walked on
    from world.town.roads import WATER, unkey
    for k, s in state.roads.items():
        if s == WATER:
            mx, my = to_map(*unkey(k))
            if 0 <= mx < SIZE and 0 <= my < SIZE:
                tm.collision_layer[my][mx] = "water"
    _wilds(tm, state, biome)
    # STRANGE PLOTS (world/unmapped/plots.py): what came through stands at their corners
    try:
        from world.unmapped.plots import corner_props
        for path, h, bx, by in corner_props(state):
            w, hh = footprint(path, h)
            mx, my = to_map(bx - w // 2, by - hh + 1)
            tm.add_landmark(path, mx, my, w, hh, solid=False)
    except Exception:          # noqa: BLE001
        pass
    for rec in state.placed:
        add_placed(tm, rec, at)
    _event_decor(tm, state, at)
    return tm


def _event_decor(tm, state, at):
    """Today's event decor round the waystone (world/town/events.py): drawn, but nobody's in its way."""
    from world.town.events import decor
    from world.town.catalog import get as item
    for pid, x, y in decor(state, at):
        it = item(pid)
        rec = {"uid": -100, "item": pid, "x": x, "y": y}
        ax, ay, w, h = box(rec)
        tm.add_landmark(it["sprite"], ax, ay, w, h, solid=False)
        tm.landmarks[-1]["event_decor"] = pid


def _ground(tm, state):
    """The biome's baked field, repeating. Only round the open land: nobody sees further."""
    d = B.baked_dir(state.biome or "forest")
    min_cx, min_cy, max_cx, max_cy = state.bounds()
    pad = (WILD_DEPTH + 1) * CHUNK
    x0, y0 = to_map(min_cx * CHUNK - pad, min_cy * CHUNK - pad)
    x1, y1 = to_map((max_cx + 1) * CHUNK + pad, (max_cy + 1) * CHUNK + pad)
    x0, y0 = max(0, x0 - x0 % GROUND_CHUNK), max(0, y0 - y0 % GROUND_CHUNK)
    for my in range(y0, min(SIZE, y1), GROUND_CHUNK):
        for mx in range(x0, min(SIZE, x1), GROUND_CHUNK):
            fx, fy = mx % GROUND_FIELD, my % GROUND_FIELD
            path = f"{d}/ground_{fx}_{fy}.webp"
            if state.roads:                       # painted road (world/town/roads.py) bakes onto its ground chunk
                from world.chunk_paths import resolve
                from world.town.roads import bake_chunk, ROOT
                wx, wy = to_world(mx, my)
                try:
                    path = bake_chunk(resolve(ROOT / path), state, wx, wy, GROUND_CHUNK) or path
                except OSError:
                    pass
            tm.add_ground_chunk(path, mx, my, GROUND_CHUNK, GROUND_CHUNK)


def wild_chunks(state):
    """The not-yet-opened chunks within WILD_DEPTH of the open land: the ones you can see."""
    out = set()
    for (cx, cy) in state.chunks:
        for dy in range(-WILD_DEPTH, WILD_DEPTH + 1):
            for dx in range(-WILD_DEPTH, WILD_DEPTH + 1):
                c = (cx + dx, cy + dy)
                if c not in state.chunks:
                    out.add(c)
    return out


def wild_props(state, cx, cy):
    """[(path, height, kind, x, y)] standing on a wild chunk, x, y the bottom-centre in world tiles: the same every
    time for a given chunk and biome, so clearing pays for exactly what the map showed."""
    biome = B.get(state.biome) or B.get("forest")
    # trees are most of it, then rocks, then the odd bit of debris (world/town/biomes.py keeps them apart)
    weight = {"tree": 5, "rock": 2, "debris": 2}
    wilds = B.wilds(biome)
    if not wilds:
        return []
    pool = [w for w in wilds for _ in range(weight[w[2]])]
    rng = random.Random(f"{state.biome}:{cx}:{cy}")
    out = []
    for _ in range(rng.randint(*WILD_PER_CHUNK)):
        path, h, kind = rng.choice(pool)
        out.append((path, h, kind, cx * CHUNK + rng.randint(0, CHUNK - 1), cy * CHUNK + rng.randint(0, CHUNK - 1)))
    return out


def _wilds(tm, state, biome):
    """Trees, rocks and debris on the wild land you can see; a survey stake on land being cleared."""
    for (cx, cy) in sorted(wild_chunks(state)):
        for path, h, _kind, bx, by in wild_props(state, cx, cy):
            w, h = footprint(path, h)
            mx, my = to_map(bx - w // 2, by - h + 1)
            tm.add_landmark(path, mx, my, w, h, solid=False)
        if f"{cx},{cy}" in state.clearing:
            from world.town import art
            sx, sy = to_map(cx * CHUNK + CHUNK // 2, cy * CHUNK + CHUNK // 2)
            w, h = footprint(art("tb_cleared_marker"), 3)
            tm.add_landmark(art("tb_cleared_marker"), sx - w // 2, sy - h + 1, w, h, solid=False)


def add_placed(tm, rec, at=None):
    """Put one placed thing on the map: its picture, and its base made solid. A plan is a survey stake you can walk
    through; a building going up is scaffolding on its own footprint (world/town/works.py)."""
    from world.town.catalog import get as item
    from world.town.works import status
    it = item(rec["item"])
    if not it:
        return None
    st = status(rec, at)
    if st == "plan":
        from world.town import art
        bx, by = to_map(rec["x"], rec["y"])
        w, h = footprint(art("tb_cleared_marker"), 2)
        tm.add_landmark(art("tb_cleared_marker"), bx - w // 2, by - h + 1, w, h, solid=False)
        tm.landmarks[-1]["town_uid"] = rec["uid"]
        return None
    ax, ay, w, h = box(rec)
    sprite = it["sprite"] + ("#mirror" if rec.get("mirror") and it.get("mirror", True) else "")
    if st == "building":
        from world.town import art
        scaffold = art("tb_scaffold_large" if it["height"] > 5.5 else "tb_scaffold_small")
        sw, sh = footprint(scaffold, it["height"])
        bx, by = to_map(rec["x"], rec["y"])
        ax, ay, w, h = bx - sw // 2, by - sh + 1, sw, sh
        sprite = scaffold
    lm = tm.add_landmark(sprite, ax, ay, w, h, solid=False)
    for (x, y) in base_tiles(rec):
        if 0 <= x < SIZE and 0 <= y < SIZE and tm.interaction_layer[y][x] is None:
            tm.collision_layer[y][x] = "landmark"
    if tm.landmarks:
        tm.landmarks[-1]["town_uid"] = rec["uid"]
    return lm


def box(rec):
    """(anchor_x, anchor_y, width, height) on the map for a placed record: x, y is the bottom-centre of its base."""
    from world.town.catalog import get as item
    it = item(rec["item"])
    w, h = footprint(it["sprite"], it["height"])
    bx, by = to_map(rec["x"], rec["y"])
    return bx - w // 2, by - h + 1, w, h


def base_tiles(rec):
    """The map tiles a placed thing's solid base covers (its bottom `solid` share, full width)."""
    from world.town.catalog import get as item
    it = item(rec["item"])
    if not it:
        return []
    ax, ay, w, h = box(rec)
    rows = round(h * float(it.get("solid", 0.35)))
    by = ay + h - 1
    return [(x, y) for y in range(by - rows + 1, by + 1) for x in range(ax, ax + w)]
