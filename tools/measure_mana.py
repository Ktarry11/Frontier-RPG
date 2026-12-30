#!/usr/bin/env python3
"""How many of their biggest heal each healer gets out of a full bar, in the real gear of each tier (entities/mana_curve.py).

    PYTHONPATH=.:tools python3 tools/measure_mana.py [--cap 69,75,86,95]
"""
import argparse
import contextlib
import io
import os
import random

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
HEALERS = ("priest_holy", "priest_discipline", "tideweaver_wellspring", "shaman_restoration", "paladin_holy", "druid_restoration")


def look(spec, cap, gen):
    """-> (bar, regen while casting, the heal's name, its cost, casts in a row)"""
    import calibrate_mana_costs as C
    import raid_gear as R
    random.seed(1)
    with contextlib.redirect_stdout(io.StringIO()):
        c = R.make(spec, "healer", cap, gen)
        m = C.main_spell(c, "healer")
    cost, back = m.talented_cost(c), c.mana_per_turn(True)
    return c.mana, back, m.name, cost, (c.mana / (cost - back) if cost > back else float("inf"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cap", default="69,75,86,95")
    a = ap.parse_args()
    from entities.loot_generator import LootGenerator
    gen = LootGenerator()
    for spec in HEALERS:
        for cap in (int(x) for x in a.cap.split(",")):
            bar, back, name, cost, casts = look(spec, cap, gen)
            print(f"{spec:24s} {cap}: {bar:6d} mana, {back:4.0f} back a turn, {name} for {cost}: {casts:.0f} in a row")


if __name__ == "__main__":
    main()
