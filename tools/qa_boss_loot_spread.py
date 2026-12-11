"""
No boss pigeonholes anyone (Kyle, 11 Dec 2026: "all bosses should be spread out bro....for dungeons, caves, etc.
dont pigeon hole people").

Fails on any boss pool that leans to one role (tools/spread_boss_loot.leans) while tools/spread_boss_loot.py could
still spread it, so a builder that rewrites a loot file and puts the lean back is caught. The few pools it can't
spread (every crowded piece carries a hand-built proc or a role name) are allowed.
"""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))


def findings():
    import spread_boss_loot as S
    bad = []
    for path in sorted(S.LOOT.glob("*.json")):
        if path.name in S.SKIP_FILES:
            continue
        for boss, items in json.loads(path.read_text(encoding="utf-8")).items():
            if boss.startswith("_") or not isinstance(items, list) or not S.leans(items):
                continue
            if S.spread(copy.deepcopy(items)):
                bad.append(f"{boss} ({path.name}) leans to one role: run tools/spread_boss_loot.py --write")
    return bad


if __name__ == "__main__":
    b = findings()
    for x in b:
        print(" -", x)
    print("boss loot spread OK" if not b else f"FAILED: {len(b)}")
    sys.exit(1 if b else 0)
