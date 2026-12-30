#!/usr/bin/env python3
"""Sizes the class weapons' fights: how long (health) and how hard (damage), kept in tools/class_weapon_chains/fit.json and laid over each fight's own by the builder.

    PYTHONPATH=.:tools python3 tools/fit_trials.py [clw_the_gate ...] [--rounds 5]        no names: every fight that hasn't been fitted

Kyle, 29 Dec 2026: they're a party's fights. Item level 71 should win, in about LONG rounds, and 66 should have about even odds (LOW to HIGH).
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
FIT = ROOT / "tools/class_weapon_chains/fit.json"
LONG, LOW, HIGH = (9.5, 15), .3, .75


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--rounds", type=int, default=6)
    ap.add_argument("--fights", type=int, default=4)
    a = ap.parse_args()
    import sim_endgame as SE
    import sim_trials as ST
    from entities.loot_generator import LootGenerator
    from entities.monster import Monster
    from tools.build_class_weapons import chains
    from world.creature_manager import CreatureManager
    from world.quest_fights import fights
    with SE.quiet():
        cm, gen = CreatureManager(), LootGenerator()
        Monster._creature_manager = cm
    kept = json.loads(FIT.read_text(encoding="utf-8")) if FIT.exists() else {}
    for m in chains():
        for f in m.FIGHTS:
            fid = f["id"]
            if (a.ids and fid not in a.ids) or (not a.ids and fid in kept):
                continue
            base = dict(f["tune"])
            fit = dict(kept.get(fid, {"health": 1.0, "damage": 1.0}))
            builds = ST.specs_of(m)
            for turn in range(a.rounds):
                fights()[fid]["tune"] = {k: base[k] * fit[k] for k in base}

                def runs(gear):
                    return [ST.one(fid, ST.party_with(role, spec), gear, 100 * turn + i, False, gen, cm) for role, spec, _l in builds for i in range(a.fights if len(builds) < 4 else 3)]
                hi, lo = runs("h71"), runs("h66")
                won, long_, even = sum(r[0] for r in hi) / len(hi), sum(r[1] for r in hi) / len(hi), sum(r[0] for r in lo) / len(lo)
                down = sum(r[3] for r in hi) / len(hi)
                print(f"{fid:24} health {fit['health']:.2f} damage {fit['damage']:.2f}: 71 wins {won:.0%} in {long_:.0f} rounds, {down:.1f} down; 66 wins {even:.0%}", flush=True)
                good = True
                if not LONG[0] <= long_ <= LONG[1] and won > .5:
                    fit["health"] *= max(.6, min(1.7, 12 / long_))
                    good = False
                if won < .9 or even < LOW:
                    fit["damage"] *= .85 if won < .75 else .92
                    good = False
                elif even > HIGH:
                    fit["damage"] *= 1.2 if even > .95 and down < .3 else 1.09
                    good = False
                if good:
                    break
            kept[fid] = {k: round(v, 3) for k, v in fit.items()}
            FIT.write_text(json.dumps(dict(sorted(kept.items())), indent=1) + "\n", encoding="utf-8")
    print("now run tools/build_class_weapons.py")


if __name__ == "__main__":
    main()
