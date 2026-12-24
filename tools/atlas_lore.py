#!/usr/bin/env python3
"""Write Dungeon Atlas lore where the Atlas reads it. Idempotent.

    from tools.atlas_lore import write_lore; write_lore({name: text, ...})
    PYTHONPATH=. python3 tools/atlas_lore.py          # move any stranded top-level entries into place

The Atlas screen (ui/screens/atlas_screen.py) reads data/atlas/lore.json's "dungeons" section for a run's story and its
"bosses" section for a boss's. From 14 to 17 Dec 2026 seven content builders (the Marrow Shaft, the Thunderwell, Vorgrun
Hall, the Admiralty Yards, the Lapidary, the Founders' Deep and the route's heroic-only bosses) wrote theirs at the
file's top level instead, so 55 dungeons and bosses had lore nobody could see. Every builder now writes through here, and
tools/qa_atlas.py fails on a top-level entry or a dungeon or boss in the Atlas with no lore.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
LORE = ROOT / "data/atlas/lore.json"


def _is_dungeon(name):
    from world.zone_classification import DUNGEONS
    from world import atlas
    return name in DUNGEONS or any(name == d["run"] for d in atlas.raid_runs())


def _place(data):
    """Move any top-level text entry (other than _notes) into "dungeons" or "bosses"."""
    moved = 0
    for k in [k for k, v in data.items() if isinstance(v, str) and k != "_notes"]:
        data.setdefault("dungeons" if _is_dungeon(k) else "bosses", {})[k] = data.pop(k)
        moved += 1
    return moved


def write_lore(entries):
    from tools import build_gilded_canopy_content as GCC
    raw = LORE.read_text(encoding="utf-8")
    data = json.loads(raw)
    for k, v in entries.items():
        data.setdefault("dungeons" if _is_dungeon(k) else "bosses", {})[k] = v
    _place(data)
    GCC._write(LORE, data, raw)


def main():
    from tools import build_gilded_canopy_content as GCC
    raw = LORE.read_text(encoding="utf-8")
    data = json.loads(raw)
    n = _place(data)
    if n:
        GCC._write(LORE, data, raw)
    print(f"atlas lore: {n} stranded entries moved into place")
    return 0


if __name__ == "__main__":
    sys.exit(main())
