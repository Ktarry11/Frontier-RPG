#!/usr/bin/env python3
"""Fit each Quillboar Ground creature's own damage factor (its "tune"), one creature at a time.

    PYTHONPATH=. python3 tools/tune_mulgore.py [--fights 8] [--only "..."] > /tmp/tune.txt

Bisects the damage factor until the item level 66 party (tools/sim_endgame config h66) meets the target, then reports
fresh_buffed (normal-dungeon blues) at that number. It prints a TUNE dict for tools/build_mulgore_creatures.py.

THE TARGET (1 Dec 2026, from docs/mulgore_brief.md "designed for item level 66+" and what the engine showed: both gear
sets win nearly every pair, so the difference a player feels is deaths, and a death in the open world is a corpse run):
  a regular, measured as a pair: health x1.6 (fights stay quick), damage so h66 averages 0.3 deaths a pull
  a rare, alone: its own row already scales it; damage so h66 wins about 82% (the game's rare rule, 75-90%)
"""
import argparse
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import sim_endgame as SE     # noqa: E402
if "--bounties" in sys.argv:      # the Horn's bounty elites (tools/build_mulgore_bounties.py)
    sys.argv.remove("--bounties")
    from build_mulgore_bounties import CREATURES, ZONE     # noqa: E402
elif "--act7" in sys.argv:        # the Fallen Bluff Approach (tools/build_north_mulgore_creatures.py)
    sys.argv.remove("--act7")
    from build_north_mulgore_creatures import CREATURES, ZONE     # noqa: E402
elif "--act6" in sys.argv:        # Western Mulgore (tools/build_west_mulgore_creatures.py)
    sys.argv.remove("--act6")
    from build_west_mulgore_creatures import CREATURES, ZONE     # noqa: E402
elif "--act4" in sys.argv:        # the Bloodhoof Approach (tools/build_bloodhoof_creatures.py)
    sys.argv.remove("--act4")
    from build_bloodhoof_creatures import CREATURES, ZONE     # noqa: E402
elif "--act3" in sys.argv:        # Narache (tools/build_narache_creatures.py)
    sys.argv.remove("--act3")
    from build_narache_creatures import CREATURES, ZONE     # noqa: E402
else:
    from build_mulgore_creatures import CREATURES, ZONE     # noqa: E402
import world.difficulty as D     # noqa: E402

QUEST_ONLY = {"Chieftain Hesk Thornmaw", "The Midwife of Hooks", "Pitborn Spawnling"}
HEALTH = 1.6
DEATHS_TARGET = 0.3
RARE_WIN_TARGET = 0.82


def measure(cm, gen, name, rare, dmg, cfg, fights):
    D.creature_tune = lambda n, what: (1.0 if rare else HEALTH) if what == "health" else dmg
    pack = [name] if rare else [name, name]
    lv = CREATURES[name][1][1]
    res = [SE.one(cm, gen, name, lv, False, cfg, pack, rep, 60, ZONE) for rep in range(fights)]
    win = sum(r[0] for r in res) / len(res)
    deaths = statistics.mean(r[1] for r in res)
    return win, deaths


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fights", type=int, default=8)
    ap.add_argument("--only")
    args = ap.parse_args()
    from world.creature_manager import CreatureManager
    from entities.loot_generator import LootGenerator
    with SE.quiet():
        cm = CreatureManager()
        gen = LootGenerator()
    names = [n for n in CREATURES if n not in QUEST_ONLY]
    if args.only:
        sep = ";" if ";" in args.only else ","          # a risen boss's name has a comma in it
        names = [n for n in names if n in {s.strip() for s in args.only.split(sep)}]
    out = {}
    for name in names:
        rare = bool(CREATURES[name][4].get("is_boss"))
        # up to 64 since the item curve steepened (5 Dec 2026): an item level 66 party is a third stronger than it
        # was, and the old ceiling of 16 left most creatures short of the target
        lo, hi = 1.0, 64.0
        for _ in range(7):
            mid = (lo * hi) ** 0.5
            win, deaths = measure(cm, gen, name, rare, mid, "h66", args.fights)
            too_easy = (win > RARE_WIN_TARGET) if rare else (deaths < DEATHS_TARGET)
            lo, hi = (mid, hi) if too_easy else (lo, mid)
        dmg = round((lo * hi) ** 0.5, 2)
        w66, d66 = measure(cm, gen, name, rare, dmg, "h66", args.fights * 2)
        wf, df = measure(cm, gen, name, rare, dmg, "fresh_buffed", args.fights * 2)
        out[name] = {"health": 1.0 if rare else HEALTH, "damage": dmg}
        print(f"{name:26} damage {dmg:5.2f}   h66 win {w66:4.0%} deaths {d66:3.1f}   "
              f"fresh_buffed win {wf:4.0%} deaths {df:3.1f}", flush=True)
    print("TUNE = {")
    for n, t in out.items():
        print(f'    "{n}": {{"health": {t["health"]}, "damage": {t["damage"]}}},')
    print("}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
