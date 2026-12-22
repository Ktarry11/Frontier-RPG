"""
Nothing that points at a tile inside another map may be left behind when that map's rebuilt (22 Dec 2026: Stoyan's scene in the
Flooded Adit ended up inside a wall, and the Unmapped was still cutting its depths out of caves that had changed shape).

    PYTHONPATH=. SDL_VIDEODRIVER=dummy python3 tools/qa_cave_spots.py

  * every scripted fight (data/quests/quest_fights.json) indoors stands on a tile you can walk to from a door;
  * every stretch the Unmapped uses (data/unmapped/clips.json) still has its start, its pulls and its end on walkable ground,
    all joined up.
Mend with tools/build_recruit_quests.py and tools/build_unmapped_clips.py.
"""
import json
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _flood(tm, start, box=None):
    x0, y0, x1, y1 = box or (0, 0, tm.width, tm.height)
    seen, q = {start}, deque([start])
    while q:
        x, y = q.popleft()
        for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if n not in seen and x0 <= n[0] < x1 and y0 <= n[1] < y1 and tm.is_walkable(*n):
                seen.add(n)
                q.append(n)
    return seen


def findings(zm=None, count=None):
    from world.zone_manager import ZoneManager
    zm = zm or ZoneManager()
    maps = {n: z["tilemap"] for n, z in zm.zones.items()}
    bad, ways = [], {}
    for z in zm.portal_manager._links.values():
        for to in z.values():
            ways.setdefault(to[0], []).append((to[1], to[2]))
    fights = json.loads((ROOT / "data/quests/quest_fights.json").read_text(encoding="utf-8"))["fights"]
    fields = {}
    n = 0
    for fid, f in fights.items():
        tm, at = maps.get(f.get("zone")), f.get("at")
        if tm is None or not at or not getattr(tm, "is_cave", False):
            continue
        n += 1
        if f["zone"] not in fields:
            fields[f["zone"]] = [_flood(tm, w) for w in ways.get(f["zone"], [])[:1] if tm.is_walkable(*w)]
        if not tm.is_walkable(*at):
            bad.append(f"{fid}: {tuple(at)} in {f['zone']} is inside a wall")
        elif fields[f["zone"]] and tuple(at) not in fields[f["zone"]][0]:
            bad.append(f"{fid}: {tuple(at)} in {f['zone']} can't be walked to")
    clips = json.loads((ROOT / "data/unmapped/clips.json").read_text(encoding="utf-8"))["clips"]
    for c in clips:
        tm = maps.get(c["zone"])
        if tm is None:
            bad.append(f"a clip of {c['zone']}, which isn't a map")
            continue
        box = (c["x"], c["y"], c["x"] + c["w"], c["y"] + c["h"])
        spots = [(c["x"] + a, c["y"] + b) for a, b in [c["start"], c["arena"]] + c["pulls"]]
        if box[2] > tm.width or box[3] > tm.height or not tm.is_walkable(*spots[0]):
            bad.append(f"the clip of {c['zone']} at {box[:2]} doesn't start on the ground any more")
            continue
        seen = _flood(tm, spots[0], box)
        if not all(s in seen for s in spots):
            bad.append(f"the clip of {c['zone']} at {box[:2]} can't be walked through any more")
    if count is not None:
        count += [n, len(clips)]
    return bad


def main():
    count = []
    bad = findings(count=count)
    for b in bad:
        print("FAIL", b)
    print(f"cave spots: {'OK' if not bad else str(len(bad)) + ' bad'} ({count[0]} indoor scenes, {count[1]} clips)")
    return not bad


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
