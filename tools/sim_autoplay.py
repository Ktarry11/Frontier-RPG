#!/usr/bin/env python3
"""How well the recruits fight for themselves (combat/autoplay.py), next to a careless player and a careful one.

    PYTHONPATH=.:tools python3 tools/sim_autoplay.py [--fights 4] [--bosses 10] [--heroic] [--seed 1]

The same fights three times each: the same bosses, gear and dice, with the party played carelessly, carefully (tools/sim_viability.py)
and by themselves. Every spec gets a turn in the party. It counts the fights won, who died, and how long it took, and any turn somebody
couldn't decide what to do.
"""
import argparse
import random
import sys

import sim_endgame as SE
import sim_viability as V
import sim_role_balance as R


def by_themselves(chars, roles, foes):
    """tools/sim_viability.fight, with every member's turn taken by combat/autoplay.py."""
    from combat import autoplay
    from combat.combat_engine import CombatEngine
    from entities.party import Party
    party = Party(chars[0])
    for c in chars[1:]:
        party.add_member(c)
    for c in chars:
        c.party_role = {"healer": "healer", "tank": "tank"}.get(roles[id(c)], "dps")
    with V.quiet():
        engine = CombatEngine(chars[0], foes[0], party=party, enemies=foes)
        V.prepull(chars, engine)
        turns = 0
        for _ in range(V.MAX_TICKS):
            engine.update(V.TICK)
            if not engine.is_active:
                break
            who = engine.current_actor
            if who is None:
                continue
            if who in chars:
                turns += 1
                autoplay.Turn(engine, who).play()
                if engine.current_actor is who and engine.is_active:
                    raise RuntimeError(f"{who.name} never ended the turn")
            elif who in engine.pets:
                engine.execute_pet_action()
            else:
                engine.execute_monster_action()
    return bool(getattr(engine, "victory", False)), sum(1 for c in chars if c.current_health <= 0), turns, {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fights", type=int, default=4)
    ap.add_argument("--bosses", type=int, default=10)
    ap.add_argument("--heroic", action="store_true")
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    with SE.quiet():
        from entities.loot_generator import LootGenerator
        from world import atlas
        from world.creature_manager import CreatureManager
        cm, gen = CreatureManager(), LootGenerator()
        runs = [r for r in atlas.catalogue() if r["bosses"] and r.get("levels")]
    specs = {"tank": [], "healer": [], "dps": []}
    for s in sorted(R.SPEC_ROLES):
        r = R.roles_of(s)[0]
        specs["tank" if r == "tank" else "healer" if r == "healer" else "dps"].append(s)
    rows = [(r["run"], b, r) for r in runs for b in r["bosses"]]
    rows = rng.sample([x for x in rows if not a.heroic or x[2]["levels"][1] >= 58], a.bosses)
    real, tot, bad = V.fight, {}, {}
    for run, boss, r in rows:
        lv = 60 if a.heroic else min(60, r["levels"][1])
        line = f"{run[:26]:27s}{boss[:28]:29s}{lv:3d}"
        for how in ("careless", "smart", "alone"):
            V.POLICY, V.fight = how, (by_themselves if how == "alone" else real)
            won = dead = turns = 0
            for i in range(a.fights):
                pick = random.Random(f"{boss}{i}")
                SE.PARTY = [("tank", pick.choice(specs["tank"])), ("healer", pick.choice(specs["healer"]))] + [("dps", s) for s in pick.sample(specs["dps"], 3)]
                try:
                    w, d, t = SE.one(cm, gen, boss, lv, a.heroic, "h66_full" if a.heroic else "green_buffed", rep=i, party_level=lv, zone=run)
                except Exception as exc:                            # noqa: BLE001
                    import traceback
                    key = traceback.format_exc().splitlines()[-3].strip()[-110:] + f" | {type(exc).__name__}: {exc}"
                    bad[key] = bad.get(key, 0) + 1
                    continue
                won, dead, turns = won + w, dead + d, turns + t
            tot.setdefault(how, []).append((won, dead, turns))
            line += f" | {how} {won}/{a.fights} {dead / a.fights:.1f} dead {turns / a.fights / 5:4.0f}"
        print(line, flush=True)
    V.fight = real
    for how, xs in tot.items():
        n = len(xs) * a.fights
        print(f"{how:9s} wins {sum(x[0] for x in xs) / n:4.0%}, {sum(x[1] for x in xs) / n:.2f} dead, {sum(x[2] for x in xs) / n / 5:.0f} turns each")
    for k, n in sorted(bad.items(), key=lambda x: -x[1]):
        print(n, k)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
