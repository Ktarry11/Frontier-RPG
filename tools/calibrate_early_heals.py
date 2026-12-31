#!/usr/bin/env python3
"""What a heal costs under level 38, so that a healer gets about two health for a mana (combat/mana_economy.early_thrift; Kyle, 31 Dec 2026).

    PYTHONPATH=.:tools python3 tools/calibrate_early_heals.py            # measure, before and after
    PYTHONPATH=.:tools python3 tools/calibrate_early_heals.py --write    # and write data/balance/early_heals.json
"""
import contextlib
import io
import json
import re
import statistics
import sys
from pathlib import Path

sys.path[:0] = [".", "tools"]
import sim_viability as V                                         # noqa: E402
from combat import mana_economy as M                              # noqa: E402
from entities.loot_generator import LootGenerator                 # noqa: E402

OUT = Path("data/balance/early_heals.json")
LEVELS = (4, 8, 12, 16, 20, 24, 30, 34)
FULL = 38                                                         # back to the table's price from here
AIM, LOWEST, CASTS = 2.1, .35, 26                                 # health a mana, the biggest discount, and how many casts in a row it may ever buy
SPECS = ("priest_discipline", "priest_holy", "paladin_holy", "druid_restoration", "shaman_restoration", "chronomancer_time", "pyromancer_flameweaving", "sun_cleric_blessings",
         "tideweaver_wellspring", "tinker_invention", "venomancer_vizier", "witch_doctor_brewing", "cultist_heretic", "starcaller_moon_priest")


def best(spec, level, gen):
    """-> (health, mana) of the best value direct heal they can cast over and over, their bar, and what comes back a turn"""
    with contextlib.redirect_stdout(io.StringIO()):
        me = V.make(spec, "healer", level, "geared", gen)
    out = None
    for a in me.ability_book.get_all_abilities():
        rank = a.current_rank
        if "mana" not in str(a.resource_type).lower() or a.effect_type != "heal" or not rank or rank["level_req"] > level or (a.cooldown or 0) > 2:
            continue
        says = " ".join(map(str, a.get_tooltip_lines(me)))
        cost, heal = re.search(r"Cost: ([\d,]+) Mana", says), re.search(r"Heals (?:for )?about ([\d,]+)(?: to ([\d,]+))?", says)
        if cost and heal:
            lo = int(heal[1].replace(",", ""))
            hp, mp = (lo + int((heal[2] or heal[1]).replace(",", ""))) / 2, int(cost[1].replace(",", ""))
            if mp and (out is None or hp / mp > out[0] / out[1]):
                out = (hp, mp)
    return out, me.mana, me.mana_per_turn(True)


def main():
    import random
    gen, table = LootGenerator(), {}
    was, M._EARLY = M._EARLY, {}
    for spec in SPECS:
        row = []
        for lv in LEVELS:
            random.seed(lv)
            got = [best(spec, lv, gen) for _ in range(3)]
            got = [g for g in got if g[0]]
            if not got:
                continue
            hp, mp = (statistics.mean(g[0][i] for g in got) for i in (0, 1))
            bar, back = (statistics.mean(g[i] for g in got) for i in (1, 2))
            least = (bar / CASTS + back) / mp
            x = max(LOWEST, min(1.0, max(hp / mp / AIM, least)))
            row.append([lv, round(x, 3)])
            print(f"{spec:26s} {lv:2d}: {hp:4.0f} for {mp:4.0f} ({hp / mp:.2f}) -> {mp * x:4.0f} ({hp / mp / x:.2f}), {bar / max(1, mp * x - back):3.0f} casts")
        table[spec] = row + [[FULL, 1.0]]
    for cls in {s.rsplit("_", 1)[0] for s in SPECS} | {"priest", "starcaller"}:
        mine = [dict(map(tuple, r)) for s, r in table.items() if s.startswith(cls + "_")]
        if mine:
            table[cls] = [[lv, round(statistics.mean(m[lv] for m in mine if lv in m), 3)] for lv in LEVELS if any(lv in m for m in mine)] + [[FULL, 1.0]]
    M._EARLY = was
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(table, indent=1), encoding="utf-8")
        print("wrote", OUT)


if __name__ == "__main__":
    main()
