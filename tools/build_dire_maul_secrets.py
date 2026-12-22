#!/usr/bin/env python3
"""Dire Maul's hidden caches. Idempotent; replaces its own entries in data/world/secrets.json (tagged "dire_maul") and
touches nobody else's.

    PYTHONPATH=. python3 tools/build_dire_maul_secrets.py

Placed blind, like every secret (docs/secret_rules.md): rooms in the walls, chosen the way tools/build_secrets_pass3.py
chooses them, clear of doors, people, bosses and each other, and spread across each floor. This prints counts only.
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
TAG, PATH = "dire_maul", ROOT / "data/world/secrets.json"
WANT = {"Dire Maul": 1, "Dire Maul: The Warpwood Quarter": 2, "Dire Maul: The Capital Gardens": 2,
        "Dire Maul: The Gordok Commons": 2, "Dire Maul: The Evening Before": 2}
FOUND = ["Somebody built this room and never put it on a plan.", "There's a servants' way through the wall here.",
         "The dust in here hasn't been walked on in ten thousand years.", "This is where the good silver went.",
         "You've found a door that the palace forgot it had."]


def main():
    with contextlib.redirect_stdout(io.StringIO()):
        import build_secrets_pass3 as P3
        from world.zone_manager import ZoneManager
        zones = ZoneManager().zones
    doc = json.loads(PATH.read_text(encoding="utf-8"))
    others = [s for s in doc["secrets"] if not s.get(TAG)]
    used = [int(s["id"][6:]) for s in others if s["id"].startswith("cache_") and s["id"][6:].isdigit()]
    reuse = sorted(s["id"] for s in doc["secrets"] if s.get(TAG))
    n, out, short = max(used + [0]), [], []
    for zone, want in WANT.items():
        tm = zones[zone]["tilemap"]
        cands = P3.glades(tm, P3.taken_tiles(others, zone)) + P3.nooks(tm, P3.taken_tiles(others, zone))
        keep_off = [tuple(p[:2]) for a in ("boss_positions", "heroic_boss_positions")
                    for p in (getattr(tm, a, None) or [])]
        taken = []
        for gap in (60, 40, 25):
            for c in sorted(cands, key=lambda c: -c["depth"]):
                x, y = c["spot"]
                if len(taken) >= want:
                    break
                if any(abs(x - a) + abs(y - b) < gap for a, b in taken) \
                        or any(abs(x - a) <= 9 and abs(y - b) <= 9 for a, b in keep_off):
                    continue
                sid = reuse.pop(0) if reuse else f"cache_{(n := n + 1):03d}"
                out.append({"id": sid, "zone": zone, "kind": "glade", "passage": c["passage"], "area": c["area"],
                            "mask": c.get("mask"), "ground": c.get("ground"),
                            "cache": {"x": x, "y": y, "level": 60}, "vendor": None,
                            "found_text": FOUND[len(out) % len(FOUND)], TAG: True,
                            "added": "21 Dec 2026 (tools/build_dire_maul_secrets.py)"})
                taken.append((x, y))
        if len(taken) < want:
            short.append(f"{zone}: {len(taken)} of {want}")
    if short:
        print("FAILED:", short)
        return 1
    doc["secrets"] = others + out
    PATH.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(out)} hidden caches in Dire Maul")
    return 0


if __name__ == "__main__":
    sys.exit(main())
