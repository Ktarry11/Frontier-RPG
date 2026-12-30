#!/usr/bin/env python3
"""Fit Mythic +2 to +10 (world/mythic.PLUS_ITEM_LEVEL) -> the "mythic_plus" rows of data/balance/monster_difficulty.json.

    PYTHONPATH=.:tools python3 tools/fit_mythic_keys.py [--keys 2,3,4] [--sample 36] [--report]

Every boss has already been fitted to the same win rate at one level (tools/sim_mythic.py), so a key's one row for everybody. Kyle, 26 Dec 2026: "balance higher raid with the assumption of prestige", and keys sit between the raids' difficulties, so each is fought by a
party in the gear of the key below it, with this many points in stars spent:

    +2  76s, 25 points      +3  78s, 35 points      +4  80s, 44 points      and from +5 (82s, 52 points) on, two levels and eight points a key (28 Dec 2026)

A careful party's to win about seven in ten, in as many actions as it takes at +1.
"""
import argparse
import json
import random
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

FILE = ROOT / "data/balance/monster_difficulty.json"
PARTY = {1: (73, 0), 2: (76, 25), 3: (78, 35), 4: (80, 44), 5: (82, 52), 6: (84, 60), 7: (86, 68), 8: (88, 76), 9: (90, 84), 10: (92, 92)}
WIN = 0.7
#: how much a boss's warned blows and mechanics grow, key by key: a bit more than the party's health does (15,100 for a tank on a +1, 25,600 on a +4, 57,300 on a +10)
HITS = {1: 1.0, 2: 1.3, 3: 1.5, 4: 1.75, 5: 2.05, 6: 2.35, 7: 2.7, 8: 3.1, 9: 3.6, 10: 4.1}


class Rig:
    """The same party and the same fights as tools/sim_mythic.py, which fitted every boss: rolled epics, enchantments from +2 on, and the stars that "Spend for Me" lights."""

    def __init__(self):
        import sim_dungeon_bosses as SDB
        import sim_endgame as SE
        import sim_mythic as SM
        import sim_prestige
        from world import atlas, mythic as MY
        self.SE, self.MY, self.SM, self.key = SE, MY, SM, 1
        with SE.quiet():
            from entities.loot_generator import LootGenerator
            from world.creature_manager import CreatureManager
            self.cm, self.gen = CreatureManager(), LootGenerator()
            self.C = sim_prestige.open_sky()
        self.runs = [r for r in atlas.catalogue() if r["run"] in MY.WINGS]
        self.C.points = lambda _c: PARTY[self.key][1]
        SM.as_mythic()
        MY.key_level = lambda _z=None: self.key
        for k, (level, _stars) in PARTY.items():
            SE.M.GEAR[f"k{k}"] = ("epic", level - 60)
            SE.CONFIGS[f"k{k}"] = (f"k{k}", True, True, k > 1)
        self.party, self.tanks = list(SE.PARTY), SDB.tank_specs("all")
        make = SE.V.make

        def starred(*a, **k):
            c = make(*a, **k)
            if PARTY[self.key][1]:
                c.prestige_level = 1
                self.C.suggest(c)
                c.current_health, c.current_mana = c.health, c.mana
            return c
        SE.V.make = starred

    policy = "smart"

    def fight(self, zone, boss, rep):
        SE = self.SE
        SE.V.POLICY = self.policy
        SE.PARTY = [("tank", self.tanks[rep % len(self.tanks)])] + self.party[1:]
        self.SM.AFFIXES[0] = self.MY.affixes_of(rep)
        won, deaths, turns = SE.one(self.cm, self.gen, boss, 60, True, f"k{self.key}", rep=rep, zone=zone)
        return bool(won), deaths, turns / 5


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--keys", default="2,3,4")
    ap.add_argument("--sample", type=int, default=36)
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    from world import difficulty as DF
    rig = Rig()
    rows = [(r["run"], b) for r in rig.runs for b in r["bosses"]]
    random.Random(27).shuffle(rows)
    wings = [(rig.MY.WINGS[r["run"]]["zone"], b) for r in rig.runs for b in r["mythic"]]
    random.Random(28).shuffle(wings)
    rows = rows[:a.sample * 3 // 4] + wings[:a.sample // 4]
    live = DF.table()["mythic_plus"]

    def go(k):
        rig.key = k
        out = [rig.fight(z, b, i) for i, (z, b) in enumerate(rows)]
        return sum(w for w, _d, _t in out) / len(out), st.mean(d for _w, d, _t in out), st.median(t for _w, _d, t in out)

    w, d, base = go(1)
    print(f"+1: wins {w:.0%}, {d:.1f} dead, {base:.0f} actions", flush=True)
    for k in map(int, a.keys.split(",")):
        if a.report:
            w, d, t = go(k)
            rig.policy = "careless"
            w2, d2, t2 = go(k)
            rig.policy = "smart"
            print(f"+{k}: wins {w:.0%}, {d:.1f} dead, {t:.0f} actions    ignoring what they're told: {w2:.0%}, {d2:.1f} dead", flush=True)
            continue
        under = live[str(k - 1)]
        row = live[str(k)] = json.loads(json.dumps(under))
        health, lo, hi, seen = under["boss"]["health"] * 1.2, 0.8, 1.6, []
        for _ in range(6):
            x = (lo * hi) ** .5
            row["boss"] = {"health": round(health, 2), "damage": round(under["boss"]["damage"] * x, 2), "hits": HITS[k]}
            w, d, t = go(k)
            print(f"   +{k}: {row['boss']}: wins {w:.0%}, {d:.1f} dead, {t:.0f} actions", flush=True)
            seen.append((abs(w - WIN) + abs(t / base - 1) * .4, dict(row["boss"]), w, t))
            health *= max(.85, min(1.18, (base / t) ** .8))
            lo, hi = (x, max(hi, x * 1.25)) if w > WIN else (min(lo, x / 1.25), x)
        _, best, w, t = min(seen, key=lambda s: s[0])
        row["boss"] = best
        row["trash"]["hits"] = round(1 + (HITS[k] - 1) * .7, 2)
        for what in ("health", "damage"):                       # its trash climbs by as much as its bosses do
            row["trash"][what] = round(under["trash"][what] * best[what] / under["boss"][what], 2)
        raw = FILE.read_text(encoding="utf-8")
        doc = json.loads(raw)
        doc["mythic_plus"][str(k)] = row
        FILE.write_text(json.dumps(doc, ensure_ascii="\\u" in raw, indent=2) + "\n", encoding="utf-8")
        print(f"+{k}: {row}, wins {w:.0%} in {t:.0f} actions", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
