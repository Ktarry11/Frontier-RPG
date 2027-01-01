"""No talent opens long before the skill it improves (tools/fix_talent_order.py, 1 Jan 2027). Fails when a swap would still help, or more than a handful are left.

    python3 tools/qa_talent_order.py
"""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]
from fix_talent_order import NEAR, trees  # noqa: E402

LEFT = 5         # nothing in their trees can change places with these, and their boxes say when the skill is learned


def main():
    late, could = [], 0
    for tid, t in trees():
        late += [f"{tid}: {n['name']} opens at {t.opens(n['tier'])}, its first skill at {t.need(n)}" for n in t.nodes if t.gap(n)]
        was = sum(t.gap(n) for n in t.nodes)
        t.fix()
        could += was - sum(t.gap(n) for n in t.nodes)
    print(f"{len(late)} talents open more than {NEAR} levels before their skill ({LEFT} can't be helped), {could} levels could be saved by swapping")
    bad = could or len(late) > LEFT
    if bad:
        print("\n".join("  " + x for x in late))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
