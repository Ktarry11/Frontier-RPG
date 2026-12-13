#!/usr/bin/env python3
"""Write what each recruit says about the Unmapped (tools/unmapped_recruit_lines.py) to data/npcs/unmapped_lines.json,
checking every line with the writing checker first (no AI tics, no dashes, no one- or two-word sentences).

    PYTHONPATH=. python3 tools/build_unmapped_recruit_lines.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from tools.build_tempest_quests import voice_problems  # noqa: E402
import unmapped_recruit_lines as U  # noqa: E402

KEYS = ("first", "deep", "wipe", "remember")


def problems():
    bad = []
    bonds = json.loads((ROOT / "data/npcs/bonds.json").read_text(encoding="utf-8"))["bonds"]
    for rid in bonds:
        if rid not in U.LINES:
            bad.append(f"{rid} has no Unmapped lines")
    for rid, lines in U.LINES.items():
        if set(lines) != set(KEYS):
            bad.append(f"{rid}: lines {sorted(lines)}")
        if "{depth}" not in lines.get("remember", ""):
            bad.append(f"{rid}: remember doesn't say the depth")
        for k, t in lines.items():
            for p in voice_problems(t.replace("{depth}", "40")):
                bad.append(f"{rid} {k}: {p}")
            for w in ("Theodoric", "Primordial"):
                if w in t:
                    bad.append(f"{rid} {k}: {w}")
    return bad


def main():
    bad = problems()
    for b in bad:
        print("FAIL", b)
    if bad:
        raise SystemExit(1)
    out = {"_about": "Built by tools/build_unmapped_recruit_lines.py from tools/unmapped_recruit_lines.py; don't edit "
                     "by hand.", "lines": U.LINES}
    (ROOT / "data/npcs/unmapped_lines.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n",
                                                        encoding="utf-8")
    print(f"{len(U.LINES)} recruits' Unmapped lines written")


if __name__ == "__main__":
    main()
