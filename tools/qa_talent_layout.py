#!/usr/bin/env python3
"""Every talent tree is a waterfall, no zig-zags (entities/talent_layout.py). In the QA gate.

    PYTHONPATH=. python3 tools/qa_talent_layout.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def findings():
    from entities.talent_layout import is_zigzag
    out = []
    for f in sorted((ROOT / "data/talents").glob("*.json")):
        if is_zigzag(json.loads(f.read_text(encoding="utf-8")).get("nodes") or []):
            out.append(f"{f.name} zig-zags; run tools/talent_waterfall.py --fix")
    return out


if __name__ == "__main__":
    b = findings()
    for x in b:
        print(x)
    print("talent trees are waterfalls" if not b else f"{len(b)} zig-zag tree(s)")
    sys.exit(1 if b else 0)
