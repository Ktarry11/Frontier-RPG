#!/usr/bin/env python3
"""No cooking recipe from skill 75 up can be made from vendor goods alone.

Kyle, 3 Dec 2026: "vendors that sell cooking items should have some form of level gate behind them. Currently you can
push yourself over lvl 100 cooking in crossroads with no issues." He chose a gathered extra: past 75 every recipe
needs at least one thing you gather, fish, skin or loot (tools/build_crafting_expansion_nov16._gathered, and the eggs in
tools/build_cooking_expansion.py's Orchard Tart, Mender's Gratin and Vigil Pudding).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GATE = 75


def findings():
    rec = json.loads((ROOT / "data/crafting/recipes.json").read_text(encoding="utf-8"))["professions"]["cooking"]
    rec = rec.get("recipes", rec)
    sold = set()
    for v in json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]:
        for s in v.get("sells") or []:
            sold.add(s if isinstance(s, str) else s.get("id"))
    bad = sorted((r.get("skill_required", 0), rid) for rid, r in rec.items()
                 if r.get("skill_required", 0) >= GATE and r.get("inputs") and all(i in sold for i in r["inputs"]))
    return [f"cooking: {rid} (skill {s}) is made from vendor goods alone" for s, rid in bad]


def main():
    bad = findings()
    for b in bad[:20]:
        print(f"  FAIL {b}")
    if bad:
        return 1
    print("cooking vendor gate OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
