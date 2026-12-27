#!/usr/bin/env python3
"""Fit Mythic +2, +3 and +4 (world/mythic.PLUS_ITEM_LEVEL) -> the "mythic_plus" rows of data/balance/monster_difficulty.json.

    PYTHONPATH=.:tools python3 tools/fit_mythic_keys.py [--keys 2,3,4] [--sample 36] [--report]

Every boss has already been fitted to the same win rate at one level (tools/sim_mythic.py), so a key's one row for everybody. Kyle, 26 Dec 2026: "balance higher raid with the assumption of prestige", and keys sit between the raids' difficulties, so each is fought by a
party in the gear of the key below it, with this many points in stars spent:

    +2  76s, 25 points      +3  78s, 35 points      +4  80s, 44 points

A careful party's to win about seven in ten, in as many actions as it takes at +1.
"""
import argparse
import contextlib
import io
import json
import random
import statistics as st
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
import fit_raid_tiers as FT  # noqa: E402

FILE = ROOT / "data/balance/monster_difficulty.json"
PARTY = {1: (73, 0), 2: (76, 25), 3: (78, 35), 4: (80, 44)}
WIN = 0.7


class Rig(FT.Rig):
    def __init__(self):
        super().__init__()
        from world import atlas, mythic as MY
        self.MY, self.key = MY, 1
        self.runs = [r for r in atlas.catalogue() if r["run"] in MY.WINGS]
        self.today = MY.affixes_of(0)
        MY.key_level = lambda _z: self.key
        MY.active = lambda _z=None: True
        MY.running = lambda: list(self.today)

    def fight(self, zone, boss, rep):
        from world.difficulty import apply_health
        SE, V, F = self.SE, self.V, FT.F
        random.seed(zlib.crc32(f"{boss}|{rep}".encode()))
        V.BUFFS, V.CONSUMABLES, V.POLICY = True, True, "smart"
        self.today = self.MY.affixes_of(rep)
        cap = PARTY[self.key][0]
        with F.quiet():
            chars = [self.RG.make(s, r, cap, self.gen) for r, s in SE.PARTY]
            for c, (r, _s) in zip(chars, SE.PARTY):
                SE.enchant_all(c, r)
                if self.stars:
                    c.prestige_level = 1
                    self.C.suggest(c)
                c.current_health, c.current_mana = c.health, c.mana
            roles = {id(c): r for c, (r, _s) in zip(chars, SE.PARTY)}
            m = SE.spawn(self.cm, boss, 60, True)
            m.spawn_zone, m._mythic = zone, tuple(self.today)
            apply_health(m)
        for i, c in enumerate(chars):
            c.name = f"{c.name}#{i}"
        with contextlib.redirect_stdout(io.StringIO()):
            won, deaths, turns, _hp = V.fight(chars, roles, [m])
        return bool(won), deaths, turns / len(chars)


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
        rig.key, rig.stars = k, PARTY[k][1]
        out = [rig.fight(z, b, i) for i, (z, b) in enumerate(rows)]
        return sum(w for w, _d, _t in out) / len(out), st.mean(d for _w, d, _t in out), st.median(t for _w, _d, t in out)

    w, d, base = go(1)
    print(f"+1: wins {w:.0%}, {d:.1f} dead, {base:.0f} actions", flush=True)
    for k in map(int, a.keys.split(",")):
        if a.report:
            w, d, t = go(k)
            print(f"+{k}: wins {w:.0%}, {d:.1f} dead, {t:.0f} actions", flush=True)
            continue
        under = live[str(k - 1)]
        row = live[str(k)] = json.loads(json.dumps(under))
        health, lo, hi, seen = under["boss"]["health"] * 1.3, 1.0, 1.7, []
        for _ in range(6):
            x = (lo * hi) ** .5
            row["boss"] = {"health": round(health, 2), "damage": round(under["boss"]["damage"] * x, 2)}
            w, d, t = go(k)
            print(f"   +{k}: {row['boss']}: wins {w:.0%}, {d:.1f} dead, {t:.0f} actions", flush=True)
            seen.append((abs(w - WIN) + abs(t / base - 1) * .4, dict(row["boss"]), w, t))
            health *= max(.85, min(1.18, (base / t) ** .8))
            lo, hi = (x, max(hi, x * 1.25)) if w > WIN else (min(lo, x / 1.25), x)
        _, best, w, t = min(seen, key=lambda s: s[0])
        row["boss"] = best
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
