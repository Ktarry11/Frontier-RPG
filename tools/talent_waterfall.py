#!/usr/bin/env python3
"""Rewrite every zig-zag talent tree in data/talents as a waterfall (entities/talent_layout.py says why).

    PYTHONPATH=. python3 tools/talent_waterfall.py          # report
    PYTHONPATH=. python3 tools/talent_waterfall.py --fix    # rewrite the files
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from entities.talent_layout import is_zigzag, waterfall  # noqa: E402


#: The nine Classic classes' trees were authored as waterfalls and are left exactly as they are. Every CoA tree is
#: laid out again, zig-zag or not ("remove all the weird ass zig zags in CoA").
CLASSIC = ("warrior_", "paladin_", "hunter_", "rogue_", "priest_", "shaman_", "mage_", "warlock_", "druid_")


def main():
    fix = "--fix" in sys.argv
    hit = 0
    for f in sorted((ROOT / "data/talents").glob("*.json")):
        raw = f.read_text(encoding="utf-8")
        d = json.loads(raw)
        coa = not f.name.startswith(CLASSIC)
        if not (is_zigzag(d.get("nodes") or []) or (fix and coa and "--all-coa" in sys.argv)):
            continue
        hit += 1
        if fix:
            waterfall(d["nodes"])
            f.write_text(json.dumps(d, indent=2, ensure_ascii=False) + ("\n" if raw.endswith("\n") else ""),
                         encoding="utf-8")
        print(("rewrote " if fix else "zig-zag: ") + f.name)
    print(f"{hit} tree(s) {'rewritten' if fix else 'zig-zag'}")


if __name__ == "__main__":
    main()
