#!/usr/bin/env python3
"""Every class has at least five skills of its own before level 10, and never waits more than three levels for the next.

    python3 tools/qa_early_skills.py            # check
    python3 tools/qa_early_skills.py --write    # move the skills in EARLIER to their levels, then check

Kyle, 23 Dec 2026: "All classes should get about 4-5 skills before lvl 10". Counted: what a character with no talents
knows, leaving out Attack, Shoot and Wand. Only the level a skill is first taught moved; its numbers and its later
ranks are what they were, so level 10 and up plays as it did.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAIN = {"Attack", "Shoot", "Wand"}
NEED, WAIT = 5, 4

#: {class file: {skill: the level it's taught at}}
EARLIER = {
    "barbarian": {"Throw Weapon": 2, "Unbridled Rage": 4, "Keg Smash": 6},
    "reaper": {"Crow's Harvest": 2, "Soulrend": 4, "Soul Strike": 8},
    "felsworn": {"Cripple": 4},
    "rogue": {"Slice and Dice": 8},
    "guardian": {"Brace": 4, "Sound of War": 8},
    "hunter": {"Arcane Shot": 8},
    "witch_hunter": {"Vault": 4},
    "mage": {"Living Flame": 4},
    "pyromancer": {"Blaze": 2},
    "priest": {"Power Word: Shield": 4},
    "ranger": {"Ravage": 2, "Snapseed": 4},
}


def write():
    for cls, moves in EARLIER.items():
        path = ROOT / "data/abilities" / f"{cls}.json"
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)
        for a in data["abilities"]:
            if a["name"] in moves and not a.get("requires_talent"):
                a["ranks"][0]["level_req"] = moves[a["name"]]
        path.write_text(json.dumps(data, indent=2, ensure_ascii="\\u" in raw) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")


def main():
    if "--write" in sys.argv:
        write()
    bad = []
    for path in sorted((ROOT / "data/abilities").glob("*.json")):
        if path.stem in ("_universal", "asher_unique"):
            continue
        got = sorted((min(r["level_req"] for r in a["ranks"]), a["name"]) for a in json.loads(path.read_text(encoding="utf-8"))["abilities"]
                     if a["name"] not in PLAIN and not a.get("requires_talent"))
        early = [g for g in got if g[0] < 10]
        levels = sorted({lv for lv, _ in early} | {10})
        gap = max(b - a for a, b in zip(levels, levels[1:]))
        print(f"  {path.stem:17s} {len(early):2d}  " + ", ".join(f"{lv} {n}" for lv, n in early))
        if len(early) < NEED:
            bad.append(f"{path.stem}: only {len(early)} skills before level 10")
        if gap > WAIT:
            bad.append(f"{path.stem}: {gap} levels with nothing new")
    print("\n".join(f"  FAIL {b}" for b in bad) or "early skills OK.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
