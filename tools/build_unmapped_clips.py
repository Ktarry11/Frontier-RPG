#!/usr/bin/env python3
"""Cut the Unmapped's depths out of the world (claude/unmapped_town_design.md section 5, claude/unmapped_build_plan.md U1).

    SDL_VIDEODRIVER=dummy python3 tools/build_unmapped_clips.py          # writes data/unmapped/clips.json

Each depth of the Unmapped is a CLIP: a 40 by 30 stretch of a real zone, cave or dungeon, torn out of its place. This
looks over every map with creatures of its own and keeps the stretches a party can really play through:

  * most of the stretch is walkable ground, all in one piece;
  * there's a start near one edge and an end arena a long walk from it (ARENA_WALK tiles at least);
  * 3 or 4 pulls stand on the way between them, each with room round it for a pack;
  * the stretch's own zone has trash to fill the pulls (its encounter table, without the bosses).

Up to PER_ZONE stretches are kept from each map, spread apart so they don't look alike. Towns, cities, your own town
and its rooms are left out, and so is anything with no creatures. A hidden zone's clips are kept but marked "hidden":
a run only uses them once that character has found the place (world/unmapped/clips.py).
"""
import json
import random
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
OUT = ROOT / "data" / "unmapped" / "clips.json"

W, H = 40, 30
MIN_W, MIN_H = 26, 20          # a smaller map is used whole if it's at least this big
STEP = 10
WALKABLE = 0.45
ARENA_WALK = 26
PER_ZONE = 6


def table_for(enc, tm):
    """(table zone, kind, cave name, trash names) for a map, or None if it has no trash of its own."""
    zones = enc.get("zones", enc)
    name, region = tm.name, getattr(tm, "region", "") or ""
    if getattr(tm, "is_cave", False):
        parent = zones.get(region) or {}
        cave = (parent.get("caves") or {}).get(name)
        if cave and cave.get("creatures"):
            return region, "cave", name, dict(cave["creatures"])
        return None
    z = zones.get(name)
    if z and (z.get("open_zone") or {}).get("creatures"):
        return name, "open_zone", None, dict(z["open_zone"]["creatures"])
    return None


def _bfs(walk, start):
    dist = {start: 0}
    prev = {}
    q = deque([start])
    while q:
        c = q.popleft()
        x, y = c
        for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if n in walk and n not in dist:
                dist[n] = dist[c] + 1
                prev[n] = c
                q.append(n)
    return dist, prev


def cut(tm, x0, y0, w, h, rng):
    """A clip of this window, or None."""
    # a secret room behind a wall that isn't one is walkable where it is, and it's shut once it's been cut out: sixteen bosses were walled up in them
    # until the delver went round (26 Dec 2026)
    shut = set(getattr(tm, "secret_walkable", ()) or ())
    walk = {(x, y) for y in range(y0, y0 + h) for x in range(x0, x0 + w) if (x, y) not in shut and tm.is_walkable(x, y)}
    if len(walk) < WALKABLE * w * h:
        return None
    # the biggest piece of walkable ground
    best, seen = set(), set()
    for t in walk:
        if t in seen:
            continue
        d, _p = _bfs(walk, t)
        seen |= set(d)
        if len(d) > len(best):
            best = set(d)
    if len(best) < WALKABLE * w * h * 0.9:
        return None
    # start: the piece's tile nearest the middle of the bottom edge; end: the farthest walk from it
    sx = min(best, key=lambda t: (abs(t[1] - (y0 + h - 2)) * 3 + abs(t[0] - (x0 + w // 2)), t))
    dist, prev = _bfs(best, sx)
    far = max(dist.values())
    if far < ARENA_WALK:
        return None
    # the arena: a far tile with open ground all round it (5 by 5)
    arena = None
    for t in sorted(best, key=lambda t: (-dist[t], t)):
        if dist[t] < far * 0.8:
            break
        if all((t[0] + dx, t[1] + dy) in best for dx in range(-2, 3) for dy in range(-2, 3)):
            arena = t
            break
    if arena is None:
        return None
    path = [arena]
    while path[-1] != sx:
        path.append(prev[path[-1]])
    path.reverse()
    n = rng.choice((3, 4))
    pulls = []
    for i in range(n):
        frac = 0.22 + (0.62 * i / max(1, n - 1))
        px, py = path[int(len(path) * frac)]
        # step off the path a little, onto open ground, so the pack stands beside the way rather than on it
        spot = None
        for r in (2, 1, 0):
            for dx, dy in ((r, 0), (-r, 0), (0, r), (0, -r)):
                t = (px + dx, py + dy)
                if t in best and sum((t[0] + a, t[1] + b) in best for a in (-1, 0, 1) for b in (-1, 0, 1)) >= 7:
                    spot = t
                    break
            if spot:
                break
        if spot is None or any(abs(spot[0] - q[0]) + abs(spot[1] - q[1]) < 5 for q in pulls):
            continue
        pulls.append(spot)
    if len(pulls) < 3:
        return None
    return {"x": x0, "y": y0, "w": w, "h": h, "start": [sx[0] - x0, sx[1] - y0],
            "arena": [arena[0] - x0, arena[1] - y0], "pulls": [[p[0] - x0, p[1] - y0] for p in pulls]}


def arrives(c, zm):
    """Can you walk from the start to the boss and every fight once it's been cut out? (The last word on it, whatever the reason.)"""
    from world.unmapped import clips as C
    tm = C.build(c, zm, 1)
    if tm is None:
        return False
    walk = {(x, y) for y in range(tm.height) for x in range(tm.width) if tm.is_walkable(x, y)}
    if tuple(c["start"]) not in walk:
        return False
    got, _p = _bfs(walk, tuple(c["start"]))
    return all(tuple(t) in got for t in [c["arena"], *c["pulls"]])


def maps(zm, enc):
    """Every map that it ought to have looked at: tools/qa_kept_up.py asks whether it has."""
    from world.town.town_map import TOWN_ZONE
    return [n for n in sorted(zm.zones) if n != TOWN_ZONE and not n.startswith("Frontier Claim") and not getattr(zm.zones[n]["tilemap"], "is_town_interior", False)
            and table_for(enc, zm.zones[n]["tilemap"])]


def main():
    from world.zone_manager import ZoneManager
    from world.hidden_zones import is_hidden
    from world.town.town_map import TOWN_ZONE
    from world.zone_classification import is_dungeon_any
    zm = ZoneManager()
    enc = json.loads((ROOT / "data" / "creatures" / "encounters.json").read_text(encoding="utf-8"))
    creatures = json.loads((ROOT / "data" / "creatures" / "creatures.json").read_text(encoding="utf-8"))["creatures"]
    out, looked = [], []
    rng = random.Random(1)
    for name in sorted(zm.zones):
        tm = zm.zones[name]["tilemap"]
        if name == TOWN_ZONE or name.startswith("Frontier Claim") or getattr(tm, "is_town_interior", False):
            continue
        got = table_for(enc, tm)
        if not got:
            continue
        tz, kind, cave, table = got
        looked.append(name)
        trash = {c: w for c, w in table.items() if c in creatures and not creatures[c].get("is_boss")
                 and not creatures[c].get("quest_only") and w > 0}
        if len(trash) < 2:
            continue
        w, h = min(W, tm.width), min(H, tm.height)
        if w < MIN_W or h < MIN_H:
            continue
        kept = []
        for y0 in range(0, tm.height - h + 1, STEP):
            for x0 in range(0, tm.width - w + 1, STEP):
                if any(abs(x0 - k["x"]) < w and abs(y0 - k["y"]) < h for k in kept):
                    continue            # never two clips over the same ground
                c = cut(tm, x0, y0, w, h, rng)
                if c and arrives(dict(c, zone=name, table_zone=tz, table_kind=kind, cave=cave, trash=trash), zm):
                    kept.append(c)
        rng.shuffle(kept)
        for c in kept[:PER_ZONE]:
            c.update({"zone": name, "table_zone": tz, "table_kind": kind, "cave": cave,
                      "hidden": bool(is_hidden(name) or is_hidden(tz)), "dungeon": bool(is_dungeon_any(name)),
                      "trash": trash})
            out.append(c)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"_about": "The Unmapped's depths, cut from the world by tools/build_unmapped_clips.py. "
                                         "Coordinates are the clip's top-left in its zone; start, arena and pulls are "
                                         "inside the clip.", "looked": looked, "clips": out}, indent=1) + "\n", encoding="utf-8")
    zones = len({c["zone"] for c in out})
    print(f"{len(out)} clips from {zones} maps ({sum(c['hidden'] for c in out)} hidden) -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
