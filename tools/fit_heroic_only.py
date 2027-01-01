#!/usr/bin/env python3
"""Fit the second set of heroic-only bosses to a careful party in heroic gear -> data/balance/heroic_only.json.

    PYTHONPATH=. python3 tools/fit_heroic_only.py [--part 0/2] [--only NAME] [--report] [--fights 6]

One dial a boss: its ordinary attacks ("kit") and its mechanics ("hits") go up and down together, until a careful party in item level 66
wins WIN of its fights. Each fight's tanked by the next of the game's tanks in turn. A mechanic
never goes past HITS_CAP, so one missed answer hurts and doesn't end it. --part splits the list between two processes.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import sim_dungeon_bosses as SDB  # noqa: E402
import sim_endgame as SE  # noqa: E402
import sim_lapidary as L  # noqa: E402
import sim_viability as V  # noqa: E402
from combat.encounters import heroic_only_2 as CD  # noqa: E402
from fit_raids import curve  # noqa: E402
from tools.heroic_bosses_data_2 import BOSSES  # noqa: E402

OUT = ROOT / "data/balance/heroic_only.json"
WIN, HITS_CAP = 0.85, 1.25


def load():
    try:
        return json.loads(OUT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"_about": "How hard each of the second set of heroic-only bosses hits. Fitted by tools/fit_heroic_only.py, read by combat/encounters/heroic_only_2.py.", "bosses": {}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", default="0/1")
    ap.add_argument("--only")
    ap.add_argument("--fights", type=int, default=6)
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    i, n = map(int, a.part.split("/"))
    with SE.quiet():
        from entities.loot_generator import LootGenerator
        from world.creature_manager import CreatureManager
        cm, gen = CreatureManager(), LootGenerator()
    party, tanks = list(SE.PARTY), SDB.tank_specs("all")
    CD.scale("x")
    CD._SCALE.update(load()["bosses"])

    def fights(floor, boss, policy, start):
        L.ZONE, V.POLICY = floor, policy
        res = []
        for r in range(start, start + a.fights):
            SE.PARTY = [("tank", tanks[r % len(tanks)])] + party[1:]
            res.append(SE.one(cm, gen, boss, 60, True, "h66_full", rep=r, zone=floor))
        SE.PARTY = party
        return sum(1 for x in res if x[0]) / len(res), sum(x[1] for x in res) / len(res), sum(x[2] for x in res) / len(res) / 5

    rows = [(d["dungeon"], b) for b, d in BOSSES.items()]
    for f, b in rows[i::n]:
        if a.only and a.only.lower() not in b.lower():
            continue
        if a.report:
            print(f"{b[:40]:41s}" + "  |  ".join("%s %3.0f%% %.1f dead %2.0f" % (p, w * 100, d, t) for p in ("careless", "smart") for w, d, t in [fights(f, b, p, 50)]), flush=True)
            continue
        want = WIN
        lo, hi, seen = 0.2, 3.6, []
        for _ in range(5):
            x = (lo * hi) ** 0.5
            CD._SCALE[b] = {"kit": x, "hits": min(x * 1.25, HITS_CAP)}
            w, d, t = fights(f, b, "smart", 10)
            seen.append((x, w))
            print(f"   {b}: x{x:.2f}: wins {w:.0%}, {d:.1f} dead, {t:.0f} actions", flush=True)
            lo, hi = (x, hi) if w > want else (lo, x)
        x = min(3.2, max(0.2, curve(seen, want)))
        CD._SCALE[b] = {"kit": round(x, 3), "hits": round(min(x * 1.25, HITS_CAP), 3)}
        out = load()                          # read again: the other half may be running beside this one
        out["bosses"][b] = CD._SCALE[b]
        OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{b}: {CD._SCALE[b]}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
