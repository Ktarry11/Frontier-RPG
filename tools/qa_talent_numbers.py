#!/usr/bin/env python3
"""A talent that fires says its numbers, and they're numbers it can mean.

    PYTHONPATH=. python3 tools/qa_talent_numbers.py [--all]

Kyle, 23 Dec 2026: "Also values. Like what % increase?" Writing the numbers out found five talents that healed for 10 to 25
TIMES the damage dealt: leech_pct is a fraction (0.15) and they said 15. Living Seed had the other half of it, and healed
0.3% where it says 30. So: every fraction is one, every percentage is one, and every proc talent's line reads.
"""
import json
import os
import re
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
FRACTIONS = ("leech_pct", "shield_pct", "bonus_pct", "splash_heal", "splash_damage")


def walk(o, where, bad, name=""):
    if isinstance(o, dict):
        name = o.get("name") or name
        for k, v in o.items():
            if k == "on_low_health":
                continue            # its own mechanic, written in whole percentages throughout
            x = v.get("pct") if isinstance(v, dict) else v
            if isinstance(x, (int, float)) and not isinstance(x, bool):
                if k in FRACTIONS and x > 1.5:
                    bad.append(f"{where} {name}: {k} is {x}, which is {x * 100:g}%")
                if k == "smart_heal_pct" and 0 < x < 1.5:
                    bad.append(f"{where} {name}: smart_heal_pct is {x}, which is {x}%")
            walk(v, where, bad, name)
    elif isinstance(o, list):
        for v in o:
            walk(v, where, bad, name)


def main():
    from entities.character import Character
    from combat.proc_text import talent_lines
    from combat.talent_text import lines as says
    bad, n, said = [], 0, 0
    for path in sorted((ROOT / "data").rglob("*.json")):
        text = path.read_text(encoding="utf-8")
        if "_pct" in text and any(k in text for k in FRACTIONS + ("smart_heal_pct",)):
            walk(json.loads(text), path.stem, bad)
    classes = sorted({v["class"] for v in json.loads((ROOT / "data/items/spec_gear.json").read_text(encoding="utf-8")).values()})
    for cls in classes:
        c = Character("Hero", cls, 60)
        for tid, tree in c.talent_trees.items():
            for node in (tree.nodes.values() if hasattr(tree.nodes, "values") else tree.nodes):
                # said once (Kyle, 24 Dec 2026, on Blood Craze: "How can we deal with this redundancy"): never "per rank" beside the
                # ladder of ranks, and never the same chance twice
                told = " ".join(says(node, c))
                if re.search(r"per rank", told) or len(re.findall(r"% chance (?!to )", told)) > 1:
                    bad.append(f"{tid} {node.name} says it twice: {told}")
                if not isinstance(node.proc, dict):
                    continue
                n += 1
                lines = talent_lines(node, c)
                said += bool(lines)
                for line in lines:
                    if "--all" in sys.argv:
                        print(f"{tid} | {node.name} | {node.description} || {line}")
                    if re.search(r"\d{4,}%|None|\{|_", line):
                        bad.append(f"{tid} {node.name}: {line}")
                if not lines and not re.search(r"\d|Teaches|Learn|strikes an extra|Glyph", node.description):
                    bad.append(f"{tid} {node.name}: no number anywhere: {node.description}")
    print("\n".join("  FAIL " + b for b in bad) or f"talent numbers OK: {n} that fire, {said} say what it comes to.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
