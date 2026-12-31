#!/usr/bin/env python3
"""Mana stays worth thinking about in raid gear, and no gear ever makes a bar smaller (entities/mana_curve.py).

    PYTHONPATH=.:tools python3 tools/qa_mana_curve.py

Kyle, 30 Dec 2026: "at a certain point int becomes pointless if we get too much mana", and "I still want the feeling of getting stronger. But not to fully punish gear either."
  1. below a fresh 60's gear nothing's changed, and past it more Intellect, Spirit or MP5 always gives more
  2. in tier 1 gear and in tier 2's best, every healer gets between 9 and 40 of their biggest heal out of a bar
  3. better gear gets them more casts and never fewer
"""
import sys

import measure_mana as M

from entities import mana_curve as C


def main():
    bad = []
    for f, knee in ((C.pool, C.POOL_KNEE), (C.regen_spirit, C.SPIRIT_KNEE), (C.regen_mp5, C.MP5_KNEE)):
        if f(knee * .7) != knee * .7:
            bad.append(f"{f.__name__} changes what a fresh 60 has")
        rows = [f(knee * k / 4) for k in range(1, 120)]
        if any(b <= a for a, b in zip(rows, rows[1:])):
            bad.append(f"{f.__name__}: more isn't more")
    from entities.loot_generator import LootGenerator
    gen = LootGenerator()
    for spec in M.HEALERS:
        rows = [M.look(spec, cap, gen) for cap in (75, 95)]
        for cap, r in zip((75, 95), rows):
            print(f"{spec:24s} {cap}: {r[0]} mana, {r[4]:.0f} of {r[2]} in a row")
            if not 9 <= r[4] <= 40:
                bad.append(f"{spec} at {cap} gets {r[4]:.0f} casts of {r[2]}")
        if rows[1][4] < rows[0][4]:
            bad.append(f"{spec} gets fewer casts in better gear")
    # and early on a heal's worth its mana (Kyle, 31 Dec 2026: "Her mana/heal ratio is almost one to one and low")
    import random
    import calibrate_early_heals as E
    for spec in E.SPECS:
        for lv in (12, 20, 30):
            random.seed(lv)
            got, _bar, _back = E.best(spec, lv, gen)
            if got and got[0] / got[1] < 1.8:
                bad.append(f"{spec} at {lv} heals {got[0]:.0f} for {got[1]} mana")
    for b in bad:
        print("  -", b)
    print("FAIL" if bad else "mana curve OK")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
