#!/usr/bin/env python3
"""The first five levels, alone, for every class (26 Dec 2026: Kyle's friend is starting a character).

    PYTHONPATH=.:tools python3 tools/sim_newcomer.py [--fights 12] [--class Druid] [--zone "Valley of Trials"]

Each class is made the way the game makes one: its starting weapon and clothes, the few skills it's born with, nobody with it. It fights
what's really out there at each level, one at a time outside and two in a cave, with everyday sense (combat/autoplay.py on its ordinary setting), and starts every fight
full. It says how often it wins, what health it has left, how many turns that takes, and any turn that went wrong.
"""
import argparse
import random
import sys
import traceback
from collections import Counter

import sim_autoplay as SA
import sim_viability as V


#: what's really there: {level: (who's about where the quests send you, who's in the cave they send you to)}, data/creatures/encounters.json
OUT = {1: (("Mottled Boar", "Mottled Boar", "Dustwind Jackal"), None), 2: (("Mottled Boar", "Dustwind Jackal", "Carrion Vulture", "Trailwater Toad"), ("Cave Skitterer", "Den Webspinner", "Husk Crawler")),
       3: (("Scorpid Worker", "Venomtail Scorpid", "Sandpincer Crawler"), ("Cave Skitterer", "Den Webspinner", "Husk Crawler")), 5: (("Dust Devil", "Cinderjaw Skitterling", "Ashback Basilisk"), ("Burning Blade Initiate", "Vile Familiar", "Fel Pup"))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fights", type=int, default=12)
    ap.add_argument("--class", dest="cls", default="")
    ap.add_argument("--zone", default="Valley of Trials")
    ap.add_argument("--levels", default="1,2,3,5")
    a = ap.parse_args()
    with V.quiet():
        from smoke_play_all_classes import all_classes
        from entities.character import Character
        from entities.starting_gear import grant_starting_gear
        from world.creature_manager import CreatureManager
        from world.personal_kits import grant
        cm = CreatureManager()
    bad, low = Counter(), []
    real = V.prepull
    for cls in ([a.cls] if a.cls else sorted(all_classes())):
        line = f"{cls:18s}"
        for lv in (int(x) for x in a.levels.split(",")):
            for many in (1, 2):
                who = OUT[lv][many - 1]
                if who is None:
                    continue
                won = left = turns = 0
                for i in range(a.fights):
                    random.seed(f"{cls}{lv}{many}{i}")
                    with V.quiet():
                        c = Character("New", cls)
                        c.enable_training()
                        grant_starting_gear(c)
                        c.race = random.choice(("orc", "tauren", "human", "blood_elf", "undead"))
                        grant(c)
                        while c.level < lv:
                            c.level_up()
                        c.current_health = c.health
                        c.current_mana = c.mana
                        foes = [cm.spawn_creature(n, zone_name=a.zone) for n in random.choices(who, k=many)]
                        foes = [f for f in foes if f is not None]
                    try:
                        w, _d, t, _x = SA.by_themselves([c], {id(c): "dps"}, foes)
                    except Exception as exc:                    # noqa: BLE001
                        bad[f"{cls}: {traceback.format_exc().splitlines()[-3].strip()[-110:]} | {type(exc).__name__}: {exc}"] += 1
                        continue
                    won, left, turns = won + w, left + max(0, c.current_health) / c.health, turns + t
                n = a.fights
                line += f" | {lv}x{many} {won / n:4.0%} {left / n:4.0%} {turns / n:4.1f}t"
                if won / n < (0.9 if many == 1 else 0.5):
                    low.append(f"{cls} at level {lv} against {many}: wins {won / n:.0%}")
        print(line, flush=True)
    V.prepull = real
    for k in low:
        print("  -", k)
    for k, n in bad.items():
        print("  !", n, k)
    print("newcomer: OK" if not low and not bad else f"newcomer: {len(low)} hard starts, {sum(bad.values())} turns that went wrong")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
