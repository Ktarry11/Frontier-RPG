#!/usr/bin/env python3
"""Mulgore's open world against a party of five, one creature at a time: the fit behind each creature's own "tune".

    PYTHONPATH=. python3 tools/sim_mulgore.py [--configs fresh_buffed,h66] [--fights 6] [--only "Gorehide Brute,..."]
                                              [--mixed]

Kyle, 30 Nov 2026: no flat multiplier, "each mob will be hand crafted", and "i want this zone to be designed for ilvl
66+ people". The party, the gear configs and the fight are tools/sim_endgame's (the real engine, the standard five).

THE PULLS. The open world here pulls two at a time (sim_viability.PULL["frontier_open"]), so each regular creature is
measured as a pair of itself, and each rare alone. --mixed adds one random pull per area from its encounter table.

THE TARGET (docs/mulgore_brief.md, in numbers to argue with):
  h66            (heroic blues, buffs on): wins 90%+ of pairs, a death in some of them
  fresh_buffed   (normal-dungeon blues):   struggles, about half to two thirds of pairs won, deaths common
  rares          h66 wins 75-90% (the game's rare rule), fresh_buffed under half
"""
import argparse
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import sim_endgame as SE     # noqa: E402  (sets up the engine, the party and the configs)
if "--act3" in sys.argv:          # Narache (tools/build_narache_creatures.py)
    sys.argv.remove("--act3")
    from build_narache_creatures import CREATURES, ENCOUNTERS, ZONE     # noqa: E402
else:
    from build_mulgore_creatures import CREATURES, ENCOUNTERS, ZONE     # noqa: E402

QUEST_ONLY = {"Chieftain Hesk Thornmaw", "The Midwife of Hooks", "Pitborn Spawnling"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--configs", default="fresh_buffed,h66")
    ap.add_argument("--fights", type=int, default=6)
    ap.add_argument("--only")
    ap.add_argument("--mixed", action="store_true")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--k", type=float, help="probe: every creature at health 0.8k, damage k (instead of its tune)")
    ap.add_argument("--hk", type=float, help="probe: every creature's health factor (with --dk)")
    ap.add_argument("--dk", type=float, help="probe: every creature's damage factor (with --hk)")
    ap.add_argument("--tunes", help="probe: JSON {name: {health, damage}} instead of the creatures' own")
    args = ap.parse_args()
    if args.hk or args.dk:
        import world.difficulty as D
        D.creature_tune = lambda name, what: float((args.hk or 1.0) if what == "health" else (args.dk or 1.0))
    elif args.k or args.tunes:
        import json as _json
        import world.difficulty as D
        over = _json.loads(args.tunes) if args.tunes else {}
        D.creature_tune = lambda name, what: float(
            (over.get(name) or {}).get(what, (0.8 * args.k if what == "health" else args.k) if args.k else 1.0))
    from world.creature_manager import CreatureManager
    from entities.loot_generator import LootGenerator
    with SE.quiet():
        cm = CreatureManager()
        gen = LootGenerator()
    names = [n for n in CREATURES if n not in QUEST_ONLY]
    if args.only:
        want = {s.strip() for s in args.only.split(",")}
        names = [n for n in names if n in want]
    pulls = []
    for n in names:
        rare = CREATURES[n][4].get("is_boss")
        pulls.append((n, [n] if rare else [n, n], CREATURES[n][1][1]))
    if args.mixed:
        rng = random.Random(args.seed)
        for sub, w in ENCOUNTERS.items():
            pool = [k for k, v in w.items() if v > 0]
            pack = rng.choices(pool, weights=[w[k] for k in pool], k=2)
            pulls.append((f"[{sub}] " + " + ".join(pack), pack, 61))
    for cfg in args.configs.split(","):
        print(f"--- {cfg}")
        for label, pack, lv in pulls:
            res = []
            for rep in range(args.fights):
                won, deaths, turns = SE.one(cm, gen, label, lv, False, cfg, pack, rep, 60, ZONE)
                res.append((won, deaths, turns))
            w = sum(r[0] for r in res) / len(res)
            clean = sum(r[0] and r[1] == 0 for r in res) / len(res)
            dd = statistics.mean(r[1] for r in res)
            t = statistics.median(r[2] for r in res)
            print(f"  {label:44} win {w:5.0%}  no deaths {clean:5.0%}  deaths {dd:3.1f}  turns {t:.0f}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
