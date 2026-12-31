#!/usr/bin/env python3
"""Every map that comes ready-made with the game (assets/world_maps) is what its builder makes today. If this fails, run
tools/ship_maps.py and commit what it writes: an out-of-date map is only built again, but that's a friend's first launch waiting on it.

    PYTHONPATH=.:tools python3 tools/qa_ship_maps.py
"""
import json
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import world.map_cache as M  # noqa: E402

got = set(json.loads(zlib.decompress((M.SHIPPED / "index.z").read_bytes()))["maps"])
old = sorted(got - M.shipped_index())
gone = [n for n in got if not (M.SHIPPED / M.MapCache._path(n).name).is_file()]
if old or gone or len(got) < 800:
    print(f"{len(got)} maps ship ready-made; {len(old)} are out of date and {len(gone)} have no file: {(old + gone)[:8]}")
    sys.exit(1)
print(f"ready-made maps OK: all {len(got)} are up to date")
