#!/usr/bin/env python3
"""Price the Tideweaver's mana like every other class, without touching anyone else's row.

    PYTHONPATH=. python3 tools/calibrate_tideweaver_mana.py            # print what it would write
    PYTHONPATH=. python3 tools/calibrate_tideweaver_mana.py --write    # merge the rows into mana_costs.json

WHY. data/balance/mana_costs.json holds a cost multiplier per class (tools/calibrate_mana_costs.py) and a factor per
spec on top (tools/calibrate_spec_mana.py). A class missing from the table is priced at its raw template costs, and
the Tideweaver arrived missing: at level 60 its heals cost about 1% of its pool against a Holy Priest's 5% and a
Restoration Shaman's 10-20%, so the measured Wellspring healed twice the healer median and never spent a point of
mana net. Neither tool can be rerun as it is: calibrate_mana_costs --write rewrites every class's row (and drops the
"specs" table), which would move every class in the game.

HOW. The same two measurements, with the spec list cut to the Tideweaver's damage and healer specs:
  1. calibrate_mana_costs' class rows: main heal ~12 casts from a full bar, the damage rotation ~14 turns
     (merged into "classes" as "tideweaver"; nothing else in the file is rewritten);
  2. calibrate_spec_mana's spec pass (it already updates only the specs it measured), run twice as its docstring
     says, because a rotation can shift when its costs move, each pass in its own process (see main).
Leviathan is a tank and, like every tank, takes its class's damage row with no spec factor.
"""
import argparse
import contextlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

OUT = ROOT / "data" / "balance" / "mana_costs.json"
SPECS = {"tideweaver_abyss": "dps", "tideweaver_tempest": "dps", "tideweaver_wellspring": "healer"}


def _only_tideweaver():
    import sim_matrix as M
    full = M.specs_for

    def cut(roles):
        return [(s, r) for s, r in full(roles) if s in SPECS]
    M.specs_for = cut


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--specs", action="store_true",
                    help="internal: the spec pass, in its own process (see below)")
    args = ap.parse_args()
    _only_tideweaver()
    import calibrate_spec_mana as S
    if args.specs:
        sys.argv = [sys.argv[0]] + (["--write"] if args.write else [])
        return S.main()
    import calibrate_mana_costs as C

    # 1. the class rows. calibrate_mana_costs.main() builds its table in memory and only writes with --write, so
    # it is run without --write and its table is caught by wrapping the file write it would have made.
    caught = {}
    real_write = Path.write_text

    def catch(self, text, *a, **k):
        if self == C.OUT:
            caught["doc"] = json.loads(text)
            return len(text)
        return real_write(self, text, *a, **k)
    sys.argv = [sys.argv[0], "--write"]
    Path.write_text = catch
    try:
        C.main()
    finally:
        Path.write_text = real_write
    row = caught["doc"]["classes"].get("tideweaver")
    if not row:
        print("no Tideweaver row was measured")
        return 1
    doc = json.loads(OUT.read_text(encoding="utf-8"))
    doc["classes"]["tideweaver"] = row
    # a stale spec factor from an earlier run would be multiplied in again by the spec pass
    for spec in SPECS:
        doc.get("specs", {}).pop(spec, None)
    print("\nclass row", json.dumps(row))
    if not args.write:
        return 0
    OUT.write_text(json.dumps(doc, indent=1), encoding="utf-8")

    # 2. the spec factors, twice, IN A FRESH PROCESS: calibrate_mana_costs switches the cost table off for the whole
    # process (ability_scaling.USE_MANA_TABLE = False, to measure raw costs), and a spec pass run after it in the same
    # process measured unpriced spells and pinned every factor at its 3.0 ceiling.
    # ONE PASS PER PROCESS as well: combat/mana_economy caches the spec table on first read, so a second pass in the
    # same process measures with the factors it started with and multiplies the correction in twice.
    import subprocess
    for _ in range(2):
        subprocess.call([sys.executable, __file__, "--specs", "--write"], cwd=ROOT)
    return subprocess.call([sys.executable, __file__, "--specs"], cwd=ROOT)


if __name__ == "__main__":
    sys.exit(main())
