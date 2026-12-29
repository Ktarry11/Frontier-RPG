#!/usr/bin/env python3
"""How dangerous Thunvald's open country is, for somebody on their own in the gear that they'd really be wearing there.

    PYTHONPATH=. python3 tools/fit_expansion_open.py ZONE[,ZONE] WORN [--fights 6] [--damage 1.0,1.3] [--health 1.0] [--rares] [--packs 1,2,3]

WORN's an item level (blues). Run it first on an ordinary level 60 zone (Winterspring in 62) and fit Thunvald to that: one creature costs you some of your health, two
are a fight, three are trouble. --damage and --health go on top of the zone's own row in data/balance/monster_difficulty.json ("zones"). docs/thunvald_plan.md has what
each step pays; what you'd be wearing is about 72 in step 1, 76 in step 2, 79 in step 3 and 82 in step 4. (29 Dec 2026)
"""
import argparse
import json
import random
import statistics
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import sim_matrix as M  # noqa: E402
import sim_viability as V  # noqa: E402

SPECS = [("warrior_protection", "tank"), ("warrior_arms", "dps"), ("rogue_combat", "dps"), ("mage_frost", "dps"), ("priest_holy", "healer"), ("hunter_beast_mastery", "dps")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("zones")
    ap.add_argument("worn", type=int)
    ap.add_argument("--fights", type=int, default=6)
    ap.add_argument("--damage", default="1.0")
    ap.add_argument("--health", default="1.0")
    ap.add_argument("--rares", action="store_true")
    ap.add_argument("--packs", default="1,2,3")
    ap.add_argument("--each", action="store_true", help="a line for every spec")
    a = ap.parse_args()
    M.GEAR["worn"] = ("rare", a.worn - 60)
    with V.quiet():
        from entities.loot_generator import LootGenerator
        from world.creature_manager import CreatureManager
        from world.difficulty import apply_health
        cm, gen = CreatureManager(), LootGenerator()
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"]
    pools = {}
    for z in a.zones.split(","):
        t = dict(enc[z]["open_zone"]["creatures"])
        for sub in (enc[z].get("subzones") or {}).values():
            for n, w in (sub.get("creatures") or {}).items():
                t[n] = max(w, t.get(n, 0))
        pools[z] = [n for n, w in t.items() if n in cm.creatures and bool(cm.creatures[n].get("is_boss")) == a.rares and (w or a.rares)]
    packs = [1] if a.rares else [int(x) for x in a.packs.split(",")]
    for dmg in map(float, a.damage.split(",")):
        for hp in map(float, a.health.split(",")):
            for count in packs:
                per = {}
                for spec, role in SPECS:
                    for r in range(a.fights):
                        random.seed(zlib.crc32(f"{spec}|{count}|{r}".encode()))
                        zone = random.choice(sorted(pools))
                        picks = [random.choice(pools[zone]) for _ in range(count)]
                        with V.quiet():
                            c = V.make(spec, role, 60, "worn", gen)
                            foes = [cm.spawn_creature(n, level=60) for n in picks]
                        for f in foes:
                            f.spawn_zone, f._fight_damage, f._fight_health = zone, dmg, hp
                            apply_health(f)
                        won, _d, t, left = V.fight([c], {id(c): role}, foes)
                        per.setdefault(spec, []).append((won, left.get(spec, 0) if won else 0.0, t))
                if a.each:
                    for s, rows in per.items():
                        print(f"      {s:24s} wins {sum(x[0] for x in rows) / len(rows):4.0%}, {statistics.mean(x[1] for x in rows):4.0%} left, {statistics.mean(x[2] for x in rows):4.1f} turns")
                rows = [x for v in per.values() for x in v]
                print(f"{a.zones[:40]:40s} in {a.worn} dmg x{dmg:.2f} hp x{hp:.2f}  {'a rare' if a.rares else f'{count} at once'}: wins {sum(x[0] for x in rows) / len(rows):4.0%}, "
                      f"{statistics.mean(x[1] for x in rows):4.0%} health left, {statistics.mean(x[2] for x in rows):4.1f} turns", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
