#!/usr/bin/env python3
"""Day, night and weather in the open world (world/daylight.py): the weather suits the country, it's never too much of it, and it's only where there's a sky.

    PYTHONPATH=.:tools python3 tools/qa_daylight.py

Kyle, 30 Dec 2026: "Never too much. And it should be reflected in the environment. Like no rain in everlook. Light/no rain in durotar. Storms possible in STV or feralas or Ungoro. So logic is CRITICAL".
"""
import contextlib
import io
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
WET = {"drizzle", "rain", "storm"}
MAJOR = {"storm", "sand", "blizzard"}
#: where a thunderstorm can be: on an ocean, or over a jungle
STORMY = {"jungle", "shore", "island"}


def main():
    from world import daylight as D
    from world import zone_effects as Z
    from world.zone_classification import is_dungeon_any
    with contextlib.redirect_stdout(io.StringIO()):
        from world.zone_manager import ZoneManager
        zm = ZoneManager()
    bad = []
    seen = [z for _c, zones in D.REGIONS.values() for z in zones]
    bad += [f"{z} is in two regions" for z, n in Counter(seen).items() if n > 1]
    for region, (climate, zones) in D.REGIONS.items():
        days = Counter(D._roll(region, b) for b in range(4000))
        share = {k: v / 40.0 for k, v in days.items()}
        if share.get(None, 0) < 45 or max(share, key=share.get) is not None:
            bad.append(f"{region}: it's only clear {share.get(None, 0):.0f}% of the time")
        if sum(share.get(k, 0) for k in MAJOR) > 9:
            bad.append(f"{region}: too many storms ({sum(share.get(k, 0) for k in MAJOR):.0f}%)")
        if "storm" in share and climate not in STORMY:
            bad.append(f"{region}: a thunderstorm in {climate} country")
        if climate in ("snow", "desert") and WET & set(share):
            bad.append(f"{region}: rain in {climate} country")
        if climate == "dry" and ("rain" in share or share.get("drizzle", 0) > 6):
            bad.append(f"{region}: that's a lot of rain for dry country")
        if ("snow" in share or "blizzard" in share) != (climate == "snow") or ("sand" in share) != (climate == "desert"):
            bad.append(f"{region}: snow or sand where there isn't any ({climate})")
        for z in zones:
            fx = Z.ZONES.get(z) or {}
            shade = fx.get("shade") or []
            if z not in zm.zones:
                bad.append(f"{z}: there's no such map")
            if is_dungeon_any(z) or z in zm.cave_names:
                bad.append(f"{z} is indoors")
            if any(s["layer"] in ("shade_night", "shade_cave_vignette", "shade_underwater") for s in ([shade] if isinstance(shade, dict) else shade)):
                bad.append(f"{z} is a place where it's always night, or one with no sky")
    for zone, climate in {"Everlook": "snow", "Durotar": "dry", "Orgrimmar": "dry", "Booty Bay": "jungle", "Camp Mojache": "jungle", "Marshal's Refuge": "jungle"}.items():
        if D.REGIONS[D._WHERE[zone]][0] != climate:
            bad.append(f"{zone} isn't {climate} any more")
    # the light: noon's plain, midnight's dark, and nothing jumps
    if D.darkness(12) or D.darkness(0) != 1:
        bad.append("noon's dark, or midnight isn't")
    was = None
    for m in range(24 * 60):
        d = D.darkness(m / 60)
        if was is not None and abs(d - was) > .02:
            bad.append(f"it goes dark in one step at {m // 60:02d}:{m % 60:02d}")
        was = d
    last = {}
    for m in range(24 * 60 * 20):
        for z in ("Booty Bay", "Tarren Mill", "Everlook"):
            k, much = D.weather(z, m / 60)
            if z in last and last[z][0] != k and max(much, last[z][1]) > .34:
                bad.append(f"{z}: {last[z][0]} turned into {k} all at once")
            last[z] = (k, much)
    for b in bad[:30]:
        print("  BAD", b)
    print(f"{len(D.REGIONS)} regions, {len(seen)} maps with a sky: {'FAILED' if bad else 'OK'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
