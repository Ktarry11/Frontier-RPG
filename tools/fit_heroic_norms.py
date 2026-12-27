#!/usr/bin/env python3
"""Fit the heroic bosses of the dungeons that wait for a prestige, one at a time, onto the bar Kyle set for heroics: "a geared smart group winning about 75% on heroic is good".

    PYTHONPATH=. python3 tools/fit_heroic_norms.py [--new] [--part 0/2] [--only NAME] [--report]

Kyle, 26 Dec 2026: "for heroics and mythics in P1 and P5 zones these will be tuned to a higher level than the farshore". The prestige row in data/balance/monster_difficulty.json lifts them all by the same amount, and the same amount's far too
much for one boss and nothing at all to the next. This finds each boss's own damage factor and keeps it in data/balance/heroic_bosses.json, which world/difficulty.heroic_norm reads (its rows for every other heroic boss are
tools/calibrate_heroic_bosses.py's, and aren't touched here). Fought in heroic gear from the Far Shore with food and flasks (h71_full). --new: only bosses with no row yet. Run it before tools/sim_mythic.py, since a mythic stands on its heroic.
"""
import argparse
import fcntl
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import sim_dungeon_bosses as SDB  # noqa: E402
import sim_endgame as SE  # noqa: E402
import sim_viability as V  # noqa: E402

OUT = ROOT / "data/balance/heroic_bosses.json"
WIN, LAST = 0.75, 0.65


def keep(boss, x):
    with open(OUT, "r+", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        raw = f.read()
        doc = json.loads(raw)
        doc["bosses"][boss] = {"health": 1.0, "damage": x}
        f.seek(0)
        json.dump(doc, f, ensure_ascii="\\u" in raw, indent=1 if '\n "' in raw else 2)
        f.write("\n")
        f.truncate()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--new", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--part", default="0/1")
    ap.add_argument("--only")
    ap.add_argument("--fights", type=int, default=10)
    ap.add_argument("--steps", type=int, default=6)
    a = ap.parse_args()
    i, n = map(int, a.part.split("/"))
    with SE.quiet():
        from entities.loot_generator import LootGenerator
        from world import atlas, difficulty as DF
        from world.creature_manager import CreatureManager
        from world.heroic import prestige_of
        cm, gen = CreatureManager(), LootGenerator()
        runs = [r for r in atlas.catalogue() if prestige_of(r["run"])]
    party, tanks = list(SE.PARTY), SDB.tank_specs("all")
    DF.heroic_norm("x", "damage")
    norm = DF._HEROIC_NORM

    def fights(boss, policy, zone):
        V.POLICY, res = policy, []
        for r in range(a.fights):
            SE.PARTY = [("tank", tanks[r % len(tanks)])] + party[1:]
            res.append(SE.one(cm, gen, boss, 60, True, "h71_full", rep=r, zone=zone))
        SE.PARTY = party
        return sum(1 for x in res if x[0]) / len(res), sum(x[1] for x in res) / len(res), sum(x[2] for x in res) / len(res) / 5

    rows = [(r["run"], b, k == len(r["bosses"]) - 1) for r in runs for k, b in enumerate(r["bosses"])]
    if a.new:
        rows = [r for r in rows if r[1] not in norm]
    for zone, b, last in rows[i::n]:
        if a.only and a.only.lower() not in b.lower():
            continue
        if a.report:
            print(f"{b[:40]:41s}" + "  |  ".join("%s %3.0f%% %.1f dead %2.0f" % (p, w * 100, d, t) for p in ("careless", "smart") for w, d, t in [fights(b, p, zone)]), flush=True)
            continue
        want, lo, hi, seen = (LAST if last else WIN), 0.25, 1.8, []
        for _ in range(a.steps):
            x = (lo * hi) ** 0.5
            norm[b] = {"health": 1.0, "damage": x}
            w, d, t = fights(b, "smart", zone)
            seen.append((abs(w - want), -x, w, d, t))
            lo, hi = (x, hi) if w > want else (lo, x)
        _, x, w, d, t = min(seen)
        x = -x
        norm[b] = {"health": 1.0, "damage": round(x, 3)}
        keep(b, round(x, 3))
        print(f"{b}: x{x:.2f}: smart wins {w:.0%}, {d:.1f} dead, {t:.0f} actions", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
