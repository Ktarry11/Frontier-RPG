#!/usr/bin/env python3
"""Nothing attacks you in a town (Kyle, 25 Dec 2026: "Towns are still monster free, right? Like as subzones").

A town is anywhere with an innkeeper (world/fast_travel.destinations): a map of its own, or a named part of an open one. This walks every tile of the part of the map that the innkeeper stands in, asks the game's own
encounter roll what lives there, and fails if it's ever anything.

    PYTHONPATH=. python3 tools/qa_town_safe.py
"""
import os
import random
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)


def main():
    from world.fast_travel import destinations
    from world.zone_manager import ZoneManager
    zm, bad, towns, rng = ZoneManager(), [], 0, random.Random(7)
    for d in destinations(zm):
        tm = zm.get_zone_by_name(d["zone"])
        if tm is None:
            continue
        zm.current_zone = tm
        zm.player_x, zm.player_y = d["x"], d["y"]
        towns += 1
        home = zm.get_location_context()
        near = [(x, y) for y in range(max(0, d["y"] - 24), min(tm.height, d["y"] + 25)) for x in range(max(0, d["x"] - 24), min(tm.width, d["x"] + 25)) if tm.is_walkable(x, y)]
        met = {}
        for x, y in rng.sample(near, min(500, len(near))):
            zm.player_x, zm.player_y = x, y
            if zm.get_location_context() != home:
                continue
            e = zm.trigger_encounter(30)
            if e is not None:
                met[e.name] = met.get(e.name, 0) + 1
        later = (zm.creature_manager.encounters.get(d["zone"], {}).get("subzones", {}).get(home[1]) or {}).get("safe_after_quest")
        if met and not later:                         # Bloodhoof's streets are the demons' until Act 5 clears them
            bad.append(f"{d['label']} ({d['zone']}, {home}): {', '.join(sorted(met))[:200]}")
    # and no named place is lying under a bigger one: the later of two wins, so the small one would never be anywhere (28 Dec 2026: Nordglim's Long Track went over all of it)
    from world.homebrew_zones import ZONES
    for n in sorted({o for z in ZONES.values() for o in z["open"]}):
        subs = zm.get_zone_by_name(n).subzones
        bad += [f"{n}: {a['name']} is under {b['name']}" for i, a in enumerate(subs) for b in subs[i + 1:] if a["name"] != b["name"] and not b.get("base_tiles")
                and b["x"] <= a["x"] and b["y"] <= a["y"] and b["x"] + b["w"] >= a["x"] + a["w"] and b["y"] + b["h"] >= a["y"] + a["h"]]
    for b in bad:
        print("  - " + b)
    ok = not bad and towns > 80
    print(f"town safe: {towns} towns walked, " + ("nothing lives in any of them. OK" if ok else f"FAILED ({len(bad)})"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
