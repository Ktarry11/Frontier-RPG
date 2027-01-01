#!/usr/bin/env python3
"""The older dungeons' heroic-only bosses stand somewhere real, and only on heroic.

    PYTHONPATH=. python3 tools/qa_heroic_only_spots.py

data/dungeons/heroic_only_bosses.json (tools/build_old_heroic_bosses.py) places a heroic-only boss in each dungeon
that was built without one, so tools/qa_heroic.py's hand-built map check can't see them. This
loads the world the way the game does and, for every entry: the dungeon exists; the spot is walkable and reachable from
its door; it's at least 10 tiles from every other boss; the boss is flagged heroic_only and is in the dungeon's table; a
heroic run places it and a normal run doesn't (world/zone_manager.heroic_boss_positions, world/cave_spawns.populate).
"""
import collections
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def main():
    from tools.build_fast_exits import load_world
    Z = load_world()
    from world import heroic as H
    from world import zone_manager as ZM
    from world.cave_spawns import CaveSpawnManager
    from world.creature_manager import CreatureManager
    spots = {k: v for k, v in json.loads((ROOT / "data/dungeons/heroic_only_bosses.json").read_text(encoding="utf-8"))
             .items() if not k.startswith("_")}
    cm = CreatureManager()
    bad = []
    real_active = H.active
    try:
        for dungeon, entries in spots.items():
            t = Z.get(dungeon)
            if t is None:
                bad.append(f"{dungeon}: not in the world")
                continue
            portals = [(x, y) for y in range(t.height) for x in range(t.width) if t.interaction_layer[y][x] == "portal"]
            start = min(((x, y) for y in range(t.height) for x in range(t.width) if t.is_walkable(x, y)),
                        key=lambda p: (p[0] - portals[0][0]) ** 2 + (p[1] - portals[0][1]) ** 2)
            seen, q = {start}, collections.deque([start])
            while q:
                x, y = q.popleft()
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    n = (x + dx, y + dy)
                    if 0 <= n[0] < t.width and 0 <= n[1] < t.height and n not in seen and t.is_walkable(*n):
                        seen.add(n)
                        q.append(n)
            others = [(b[0], b[1]) for b in (t.boss_positions or [])]
            names = set()
            for (x, y, name) in entries:
                names.add(name)
                if not t.is_walkable(x, y):
                    bad.append(f"{dungeon}: {name} stands in rock at ({x}, {y})")
                elif (x, y) not in seen:
                    bad.append(f"{dungeon}: {name} at ({x}, {y}) can't be reached from the door")
                near = [o for o in others if (o[0] - x) ** 2 + (o[1] - y) ** 2 < 100]
                if near:
                    bad.append(f"{dungeon}: {name} stands within 10 tiles of another boss {near[0]}")
                if not cm.creatures.get(name, {}).get("heroic_only"):
                    bad.append(f"{dungeon}: {name} isn't flagged heroic_only")
            for on in (False, True):
                H.active = lambda *a, _on=on, **k: _on
                pos = ZM.heroic_boss_positions(t) or []
                csm = CaveSpawnManager(cm)
                try:
                    csm.populate(t, t.region, boss_position=t.boss_position, boss_positions=pos, place_trash=False)
                except Exception as e:              # noqa: BLE001
                    bad.append(f"{dungeon}: populating a {'heroic' if on else 'normal'} run fails: {e}"[:200])
                    continue
                spawned = {s.creature_name for s in csm.spawns if getattr(s, "is_boss", False)}
                if on and not names <= spawned:
                    bad.append(f"{dungeon}: a heroic run doesn't place {sorted(names - spawned)}")
                if not on and names & spawned:
                    bad.append(f"{dungeon}: a normal run places {sorted(names & spawned)}")
                if not on and len(spawned) != len(others):
                    bad.append(f"{dungeon}: a normal run places {len(spawned)} bosses, the map has {len(others)}")
    finally:
        H.active = real_active
    # every dungeon, old or new (Kyle, 31 Dec 2026: "All Dungeons need heroic boss and extra 2 + wing for mythic"); the hidden places aren't dungeons
    from world import atlas
    from world import mythic as MY
    from world.hidden_zones import registry
    hidden, runs = registry(), 0
    for r in atlas.catalogue():
        if r["run"] in hidden or not H.is_heroic_dungeon(r["run"]):
            continue
        runs += 1
        if not any(cm.creatures.get(b, {}).get("heroic_only") for b in atlas.bosses_for(r, "heroic")):
            bad.append(f"{r['run']}: no boss of its own on heroic")
        if r["run"] not in MY.WINGS or len(r.get("mythic") or []) != 2:
            bad.append(f"{r['run']}: no mythic wing with two bosses in it")
    if bad:
        print(f"FAIL {len(bad)}:")
        for b in bad:
            print("  -", b)
        return 1
    print(f"heroic-only spots OK: {sum(len(v) for v in spots.values())} bosses in {len(spots)} dungeons whose maps don't carry their own, each "
          "standing somewhere real, there on heroic and not on normal; all {runs} dungeons have one and a mythic wing with two more".replace("{runs}", str(runs)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
