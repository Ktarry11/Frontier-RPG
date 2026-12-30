#!/usr/bin/env python3
"""Add every zone that has quests, and no story achievement yet, to data/achievements/zones.json. It only ever adds.

    PYTHONPATH=.:tools python3 tools/build_zone_stories.py [--write]

30 Dec 2026: 92 zones had fallen behind, all of Thunvald and most of the homebrew ones among them. A country that's still shut is written down as well, and world/achievements.py says nothing about it until it opens. A
hidden place never goes in.
"""
import contextlib
import io
import json
import sys
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data/achievements/zones.json"


def missing():
    with contextlib.redirect_stdout(io.StringIO()):
        from world import achievements as A
        from world.hidden_zones import is_hidden
        from world.zone_generator import create_all_zones
        from world.zone_keys import zone_key
        names = {zone_key(n): n for n in create_all_zones()}
    have = {zone_key(k) for k in A.zone_data()["zones"]}
    return {k: names[k] for k, n in sorted(A._zone_counts().items()) if n >= A.ZONE_MIN and k not in have and k in names and not is_hidden(names[k])}


if __name__ == "__main__":
    got = missing()
    print(f"{len(got)} zones without a story achievement: {', '.join(got.values())}")
    if "--write" in sys.argv and got:
        d = json.loads(PATH.read_text(encoding="utf-8"))
        d["zones"].update(got)
        PATH.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    sys.exit(1 if got and "--write" not in sys.argv else 0)
