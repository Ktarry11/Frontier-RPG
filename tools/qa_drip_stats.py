#!/usr/bin/env python3
"""No hand-authored item in data/ carries a drip stat (tools/drip_stats.py). In the QA gate.

    PYTHONPATH=. python3 tools/qa_drip_stats.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))


def findings():
    from drip_stats import scan
    return [f"{f.relative_to(ROOT)}: {name} carries a drip ({', '.join(f'+{v} {k}' for _g, k, v in d)}); "
            f"run tools/drip_stats.py --fix" for f, name, d in scan()]


if __name__ == "__main__":
    bad = findings()
    for b in bad[:40]:
        print(b)
    print("drip stats OK" if not bad else f"{len(bad)} drip(s)")
    sys.exit(1 if bad else 0)
