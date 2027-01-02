"""No talent opens long before the skill it improves (tools/fix_talent_order.py and tools/late_talents.py, 1 Jan 2027).

Every talent is measured, the bottom rows too. It may open up to NEAR levels before its first skill, or DEEP in the last two rows, where there's nowhere
lower to go. A talent that also gives you something that isn't about a skill (attack power, armor) is some use straight away, so it's only counted.

    python3 tools/qa_talent_order.py [-v]
"""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]
from fix_talent_order import NEAR, trees  # noqa: E402

DEEP = 5


def main():
    late, mixed = [], []
    for tid, t in trees():
        for n in t.nodes:
            gap = t.need(n) - t.opens(n["tier"])
            if gap > (DEEP if n["tier"] >= max(t.req) - 1 else NEAR):
                general = any(not k.startswith("ability_") for k in n.get("effects") or {} if "legionnaire" not in k)
                (mixed if general else late).append(f"{tid}: {n['name']} opens at {t.opens(n['tier'])}, its first skill at {t.need(n)}")
    print(f"{len(late)} talents open long before their skill; {len(mixed)} more do but give something else straight away")
    print("\n".join("  " + x for x in (late + mixed if "-v" in sys.argv else late)))
    return 1 if late else 0


if __name__ == "__main__":
    sys.exit(main())
