#!/usr/bin/env python3
"""Doors look like the country they're in, no picture's doing too many of them, and a gate to another country isn't in the middle of a field (Kyle, 30 Dec 2026).

    PYTHONPATH=.:tools python3 tools/qa_door_looks.py

  1. every picture in data/world/door_looks.json is on disk, and every line of it found the door it was written for
  2. no way out has a sunny day painted in it on more than a handful of maps, and no picture does more than 80 doors
  3. a new country's gate has something behind it: a well, a hole, a dock or a town may stand in the open, a gate may not
"""
import collections
import json
import sys
from pathlib import Path

from find_gate_spots import open_ground, world

ROOT = Path(__file__).resolve().parent.parent
MOST = 80
#: may stand in open ground, and why
OPEN = {"ent_sinkhole_stairs": "a hole", "ent_exit_wishing_well": "a well", "ent_un_well": "a well", "ent_town_tauren_totems": "a town", "ent_pt_hull": "a wreck", "ent_way_longship": "on a shore"}


def main():
    from world.atlas import _links
    bad = []
    looks = json.loads((ROOT / "data/world/door_looks.json").read_text(encoding="utf-8"))
    shore = looks.pop("shore")
    zm = world()
    maps = {n: e["tilemap"] for n, e in zm.zones.items()}
    want = sum(len(t) for t in looks.values()) + sum(len(t) for t in shore.values())
    if zm.doors_dressed != want:
        bad.append(f"{want} looks are written and {zm.doors_dressed} found their door: run tools/build_door_looks.py --write")
    for t in looks.values():
        for p in t.values():
            if not (ROOT / f"assets/tiles/cave_entrances/{p}.png").exists():
                bad.append(f"no picture called {p}")
    for t in shore.values():
        for v in t.values():
            if not (ROOT / f"assets/tiles/{v[1]}.png").exists():
                bad.append(f"no picture called {v[1]}")
    c = collections.Counter(Path(str(m["sprite_key"])).stem for n, tm in maps.items() for m in tm.landmarks if "cave_entrances/" in str(m["sprite_key"])
                            and (m.get("exit_post") or any(m["anchor_x"] - 1 <= x <= m["anchor_x"] + m["width_tiles"] and m["anchor_y"] - 1 <= y <= m["anchor_y"] + m["height_tiles"] for x, y in _links().get(n, ()))))          # some of them stand about as scenery too
    bad += [f"{k} is on {n} doors" for k, n in c.most_common(8) if n > MOST]
    if c["ent_exit_cave_daylight"] > 12:
        bad.append(f"the sunny cave mouth is on {c['ent_exit_cave_daylight']} doors again")
    from world import homebrew_zones as H
    for z in H.ZONES.values():
        for old, (x, y), _l, art, (w, _h), new, _to in z["doors"]:
            stem, tm = Path(art).stem, maps.get(old)
            if not art or stem in OPEN or "dock" in stem or "zeppelin" in art or getattr(tm, "is_town", False) or old in H.ZONES:
                continue
            edge = min(x, y, tm.width - 1 - x, tm.height - 1 - y)
            free = [sum(open_ground(tm, x + dx * k + (0 if dx else s), y + dy * k + (0 if dy else s)) for k in range(3, 11) for s in range(-2, 3)) for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0))]
            if edge > 30 and min(free) > 30:
                bad.append(f"the gate from {old} to {new} is out in the open, {edge} tiles from any edge")
    for b in bad:
        print("  -", b)
    print("FAIL" if bad else f"doors OK: {want} looks, {len(c)} pictures, the busiest on {c.most_common(1)[0][1]}")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
