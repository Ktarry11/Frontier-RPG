#!/usr/bin/env python3
"""No skill's "with your gear" number is ever under its base (Kyle, 31 Dec 2026: "Things should never be below baseline ever").

    PYTHONPATH=.:tools python3 tools/qa_base_and_gear.py

Every skill of every spec, damage and healing, read off its own tooltip: with nothing on, in poor gear, and in raid gear.
"""
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def main():
    import sim_endgame  # noqa: F401  (it's where raid gear comes from)
    import sim_viability as V
    from entities.loot_generator import LootGenerator
    gen, bad, n = LootGenerator(), [], 0
    for p in sorted((ROOT / "data/talents").glob("*.json")):
        for level, gear in ((12, "naked"), (30, "under"), (60, "h71")):
            me = V.make(p.stem, "dps", level, gear, gen)
            for ab in me.get_learned_abilities():
                lines = ab.get_tooltip_lines(me)[1:]
                base = next((x for x in lines if x.startswith(("Base damage", "Base healing"))), None)
                real = next((x for x in lines if "with your gear" in x), None)
                if not base or not real:
                    continue
                n += 1
                low, high = ([int(v) for v in re.findall(r"\d+", re.sub(r"\(.*?\)", "", x))] for x in (base, real))
                if any(a > b for a, b in zip(low, high)):
                    bad.append(f"{p.stem}, level {level}, {ab.name}: {base} | {real}")
    for b in bad[:30]:
        print("FAIL", b)
    print(f"base and gear: {n} tooltips, {'OK' if not bad else str(len(bad)) + ' under their base'}")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
