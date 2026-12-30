#!/usr/bin/env python3
"""Where a gate to another country could stand on a map: with a wall of cliff or trees behind it, near the edge, near a road, and nothing in its way.

    PYTHONPATH=.:tools python3 tools/find_gate_spots.py "Durotar>The Glass Vale" ...      # the best few spots for a door that's there already

Kyle, 30 Dec 2026: "Ensure portals to new zones are not just....middle of zone for no reason". A well, a sinkhole or a town in the open has its reason; a gate hasn't.
"""
import collections
import contextlib
import io
import sys

ROAD = ("path", "road", "cobble", "bridge")


def world():
    with contextlib.redirect_stdout(io.StringIO()):
        from world.zone_manager import ZoneManager
        return ZoneManager()


def open_ground(tm, x, y):
    return 0 <= x < tm.width and 0 <= y < tm.height and tm.is_walkable(x, y) and not tm.collision_layer[y][x]


def spots(tm, here, doors, taken, want=6, half=3, tall=6):
    """[(score, x, y)] best first. `doors`: the map's other doors. `taken`: tiles to keep well away from."""
    seen, todo = {here}, collections.deque([here])
    while todo:
        x, y = todo.popleft()
        for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if n not in seen and open_ground(tm, *n):
                seen.add(n)
                todo.append(n)
    roads = [(x, y) for y in range(0, tm.height, 2) for x in range(0, tm.width, 2) if any(k in (tm.base_layer[y][x] or "") for k in ROAD)]
    npcs = [(x, y) for y, row in enumerate(tm.interaction_layer) for x, k in enumerate(row) if k == "npc"]
    big = [m for m in tm.landmarks if m["width_tiles"] * m["height_tiles"] > 6]
    out = []
    for x, y in seen:
        edge = min(x, y, tm.width - 1 - x, tm.height - 1 - y)
        if edge > 30 or y < 6 or x < half + 1 or x > tm.width - half - 2 or y > tm.height - 7:
            continue
        if not all(open_ground(tm, x + i, y + j) for j in range(5) for i in range(-1, 2)):
            continue
        back = [(x + i, y - j) for j in range(3, 8) for i in range(-half, half + 1)]
        shut = [p for p in back if not open_ground(tm, *p)]
        if len(shut) < len(back) * .85:
            continue
        water = sum("water" in (tm.base_layer[max(0, q)][p] or "") for p, q in back if q >= 0)
        if water > len(back) * .2:
            continue
        if any(abs(x - a) < 14 and abs(y - b) < 14 for a, b in doors) or any(abs(x - a) < 8 and abs(y - b) < 8 for a, b in taken):
            continue
        if any(x - half - 1 <= a <= x + half + 1 and y - tall <= b <= y + 3 for a, b in npcs):
            continue
        over = sum(not (m["anchor_x"] >= x + half + 1 or m["anchor_x"] + m["width_tiles"] <= x - half or m["anchor_y"] >= y + 2 or m["anchor_y"] + m["height_tiles"] <= y - 2) for m in big)
        road = min((max(abs(x - a), abs(y - b)) for a, b in roads), default=40)
        far = max(abs(x - here[0]), abs(y - here[1]))
        out.append((round(edge * .8 + road * 1.2 + far * .35 + over * 5, 1), x, y, edge, road, far, over))
    out.sort()
    keep = []
    for s in out:
        if all(max(abs(s[1] - k[1]), abs(s[2] - k[2])) > 12 for k in keep):
            keep.append(s)
        if len(keep) == want:
            break
    return keep


def main():
    from world import homebrew_zones as H
    from world.atlas import _links
    from world.secrets import get_secrets
    zm, S = world(), get_secrets()
    for ask in sys.argv[1:]:
        old, new = ask.split(">")
        tm = zm.zones[old]["tilemap"]
        door, land = next((d[1], d[2]) for z in H.ZONES.values() for d in z["doors"] if d[0] == old and d[5] == new)
        doors = [k for k in _links()[old] if k != door]
        hidden = [k for k in doors if S.is_door(old, *k)]
        print(f"{ask} at {door} on {tm.width}x{tm.height}")
        for s in spots(tm, land, doors, hidden):
            print("   score %s  at (%d, %d)  edge %d  road %d  moved %d  over %d" % s)


if __name__ == "__main__":
    main()
