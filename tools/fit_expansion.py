#!/usr/bin/env python3
"""How much harder Thunvald's dungeons have to be, for a party in the gear that you'd really be wearing there.

    PYTHONPATH=. python3 tools/fit_expansion.py 85 heroic [--health 1.6] [--damage 1.5,2.0,2.6] [--fights 4] [--only "Boss;Boss"]
    PYTHONPATH=. python3 tools/fit_expansion.py 82 normal ...

The number's what the dungeon pays (docs/thunvald_plan.md: 76, 78, 80 and 82 on normal, 79, 81, 83 and 85 on heroic). It prints how often a careful party
wins at each strength, on top of whatever's in data/balance/monster_difficulty.json's "expansion" rows already. 28 Dec 2026: they'd all been measured with a
party in item level 66, and by the last step you're in 83, so nothing up there could touch you.
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import sim_dungeon_bosses as SDB  # noqa: E402
import sim_endgame as SE  # noqa: E402
import sim_viability as V  # noqa: E402
from world.heroic import HEROIC_PAYS  # noqa: E402

#: what the dungeon pays -> what the party's wearing: the step before's heroics and this step's quests
WEARING = {("normal", 76): 71, ("normal", 78): 75, ("normal", 80): 78, ("normal", 82): 81, ("heroic", 79): 75, ("heroic", 81): 78, ("heroic", 83): 81, ("heroic", 85): 83}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pays", type=int)
    ap.add_argument("mode", choices=("normal", "heroic"))
    ap.add_argument("--health", type=float, default=1.0)
    ap.add_argument("--damage", default="1.0")
    ap.add_argument("--fights", type=int, default=4)
    ap.add_argument("--only")
    ap.add_argument("--policies", default="smart")
    a = ap.parse_args()
    up = a.pays if a.mode == "heroic" else a.pays + 3
    runs = [d for d, p in HEROIC_PAYS.items() if p == up]
    worn = WEARING[(a.mode, a.pays)]
    SE.M.GEAR.setdefault(f"x{worn}", ("epic" if a.mode == "heroic" else "rare", worn - 60))
    SE.CONFIGS["here"] = (f"x{worn}", True, a.mode == "heroic")
    with SE.quiet():
        from entities.loot_generator import LootGenerator
        from world.creature_manager import CreatureManager
        cm, gen = CreatureManager(), LootGenerator()
    from world.mythic import WING_ZONES
    from world.zone_classification import DUNGEONS
    floors = runs + [z for z in DUNGEONS if z.split(":")[0] in runs and z not in runs and z not in WING_ZONES]
    party, tanks, plain, dial = list(SE.PARTY), SDB.tank_specs("all"), SE.spawn, [1.0]

    def spawn(*args):
        m = plain(*args)
        m._fight_damage, m._fight_health = dial[0], a.health
        return m
    SE.spawn = spawn
    want = set(a.only.split(";")) if a.only else None
    for x in map(float, a.damage.split(",")):
        dial[0], tot = x, []
        for zone, boss, _lv in SDB.bosses_of(floors):
            if want and boss not in want or cm.creatures[boss].get("heroic_only") and a.mode == "normal":
                continue
            for pol in a.policies.split(","):
                V.POLICY, res = pol, []
                for r in range(a.fights):
                    SE.PARTY = [("tank", tanks[r % len(tanks)])] + party[1:]
                    res.append(SE.one(cm, gen, boss, 60, a.mode == "heroic", "here", rep=r, zone=zone))
                SE.PARTY = party
                n = len(res)
                tot.append((sum(bool(q[0]) for q in res) / n, sum(q[1] for q in res) / n, sum(q[2] for q in res) / n))
                print(f"   x{x:.2f} {pol:8s} {boss[:42]:43s} {tot[-1][0]:4.0%} {tot[-1][1]:.1f} dead {tot[-1][2]:3.0f} turns", flush=True)
        k = len(tot)
        for q, pol in enumerate(a.policies.split(",")):
            mine = tot[q::len(a.policies.split(","))]
            print(f"   {pol}: wins {sum(t[0] for t in mine) / len(mine):.0%}, {sum(t[1] for t in mine) / len(mine):.1f} dead")
        print(f"{a.mode} {a.pays} in item level {worn}: damage x{x:.2f} health x{a.health:.2f}: wins {sum(t[0] for t in tot) / k:.0%}, {sum(t[1] for t in tot) / k:.1f} dead, {sum(t[2] for t in tot) / k:.0f} turns", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
