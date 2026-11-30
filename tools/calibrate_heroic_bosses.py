#!/usr/bin/env python3
"""Write data/balance/heroic_bosses.json: every heroic boss pulled onto the same footing.

    PYTHONPATH=. python3 tools/calibrate_heroic_bosses.py [--actions 16] [--refit]

Kyle, 18 Nov 2026: heroics are "Level 60 elites", every dungeon. Kyle, 29 Nov 2026: "a game that is a challenge but not
frustrating... you can't just get lvl 60 and steamroll raids and heroics."

tools/sim_endgame.py found the same heroic multiplier meant three different games. Lifted to 60, a boss from a 1-30
dungeon had a median 28k health and hit for 30% of a geared tank's health an action; a native 51-60 boss had 36k and hit
for 57%. A fresh 60 won 80-90% of the low dungeons' heroics and under 25% of the high ones'. The boss_damage factor that
puts every boss on the healing formula's reference was fitted at the boss's OWN level; its kit doesn't grow into
level-60 damage the same way when the heroic lifts it.

Per boss, at level 60 in a heroic (world/heroic.active on, this file's own factors off with FRONTIER_HEROIC_NORM=off):
its health, and the average damage of one action against a geared level-60 Protection Warrior. Each is moved to

    the ordinary bosses' median x clamp((its own / that median) ^ KEEP, *SPREAD)

and a run's LAST boss (the ones that always drop their T0 token) at LAST_OVER times that median. KEEP keeps a
little personality (a boss that hit harder than its peers still does), SPREAD caps it. The heroic row's "boss" sub-row
in data/balance/monster_difficulty.json then sets how hard the whole lot is. Rerun after a boss kit changes.
"""
import argparse
import contextlib
import io
import json
import os
import random
import statistics
import sys
from pathlib import Path

os.environ["FRONTIER_HEROIC_NORM"] = "off"
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

OUT = ROOT / "data/balance/heroic_bosses.json"
KEEP = 0.3
SPREAD = (0.85, 1.2)


def quiet():
    return contextlib.redirect_stdout(io.StringIO())


#: a run's last boss lands this far above the ordinary bosses' median (29 Nov 2026). Held to its own group's median,
#: it sat about 50% harder than everyone else, and with two tricks a careful, prepared party beat 11% of them.
LAST_OVER = 1.15


def fit(measured):
    from calibrate_boss_damage import finals
    last = finals()
    out = {}
    for what in ("health", "damage"):
        ordinary = [m[what] for n, m in measured.items() if n not in last]
        base = statistics.median(ordinary) if ordinary else 1.0
        for is_last in (True, False):
            group = {n: m for n, m in measured.items() if (n in last) == is_last}
            if not group:
                continue
            med = base * (LAST_OVER if is_last else 1.0)
            for n, m in group.items():
                rel = max(SPREAD[0], min(SPREAD[1], (m[what] / med) ** KEEP)) if med > 0 else 1.0
                out.setdefault(n, {})[what] = round(med * rel / m[what], 3) if m[what] > 0 else 1.0
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--actions", type=int, default=16)
    ap.add_argument("--refit", action="store_true")
    args = ap.parse_args()
    if args.refit:
        data = json.loads(OUT.read_text(encoding="utf-8"))
        data["bosses"] = fit(data["measured"])
        data.update(keep=KEEP, spread=list(SPREAD))
        OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
        print(f"refit {len(data['bosses'])} bosses")
        return 0
    import sim_endgame as E
    import sim_heal_formula as F
    import sim_matrix as M
    from combat import heal_formula as HF
    from entities.loot_generator import LootGenerator
    from world import heroic as H
    from world.creature_manager import CreatureManager
    with quiet():
        cm = CreatureManager()
        gen = LootGenerator()
    F._CM[0] = cm
    random.seed(7060)
    tank = M.build("warrior_protection", "tank", 60, "geared", gen)
    H.active = lambda *a, **k: True
    measured = {}
    for dungeon, name, lv in E.dungeon_bosses(cm):
        with quiet():
            try:
                foe = cm.spawn_creature(name, level=60)
            except Exception:                                   # noqa: BLE001
                continue
        avg = F.hits_on(tank, cm, [name], 60, actions=args.actions).get(name)
        if not avg:
            continue
        measured[name] = {"dungeon": dungeon, "level": lv, "health": int(foe.health),
                          "damage": round(avg / HF.tank(60), 3)}
    data = {"_about": "Per-boss heroic health and damage factors, putting every dungeon's heroic bosses on the same "
                      "footing. Written by tools/calibrate_heroic_bosses.py; read by world/difficulty.heroic_norm.",
            "keep": KEEP, "spread": list(SPREAD), "bosses": fit(measured), "measured": measured}
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print(f"{len(measured)} heroic bosses measured, wrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
