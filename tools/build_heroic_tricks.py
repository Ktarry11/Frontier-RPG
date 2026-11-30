#!/usr/bin/env python3
"""Write data/balance/heroic_tricks.json: which trick each heroic boss runs (combat/boss_tricks.py).

    PYTHONPATH=. python3 tools/build_heroic_tricks.py

Kyle, 29 Nov 2026: "are all heroic bosses identical? Or are there ones that are more physical, more magical, different
gimmicks?" Each heroic boss gets the trick its own kit already points at:

  - a boss that hits mostly physical:   affliction if it already lays a dispellable debuff, else crush
  - a boss that hits mostly with spells: affliction or windup if it lays one (split by a stable hash of its name, so
                                         the two spread evenly), else windup
  - a run's LAST boss (it always drops its T0 token): its own trick and a second (windup, or crush if windup is
    already its own)

The affliction's school is the dispel school its kit uses most. Rerun after a dungeon boss's kit changes.
"""
import collections
import contextlib
import io
import json
import os
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
OUT = ROOT / "data/balance/heroic_tricks.json"
SCHOOLS = ("curse", "poison", "disease", "magic")


def main():
    import sim_endgame as E
    from calibrate_boss_damage import finals
    from world.creature_manager import CreatureManager
    with contextlib.redirect_stdout(io.StringIO()):
        cm = CreatureManager()
    last = finals()
    out, count = {}, collections.Counter()
    for dungeon, name, _lv in E.dungeon_bosses(cm):
        foe = E.spawn(cm, name, 60, True)
        hits = [a for a in foe.abilities if a.kind in ("damage", "dot")]
        physical = sum(a.school == "physical" for a in hits) > sum(a.school != "physical" for a in hits)
        disp = collections.Counter(a.dispel_type for a in foe.abilities if a.dispel_type in SCHOOLS)
        if physical:
            trick = "affliction" if disp else "crush"
        elif disp and zlib.crc32(name.encode()) % 2 == 0:
            trick = "affliction"
        else:
            trick = "windup"
        tricks = [trick]
        if name in last:
            tricks.append("crush" if trick == "windup" else "windup")
        entry = {"dungeon": dungeon, "tricks": tricks}
        if "affliction" in tricks:
            entry["dispel"] = disp.most_common(1)[0][0]
        out[name] = entry
        for t in tricks:
            count[t] += 1
    OUT.write_text(json.dumps({"_about": "Which trick each heroic boss runs (combat/boss_tricks.py). Written by "
                                         "tools/build_heroic_tricks.py; rerun after a dungeon boss's kit changes.",
                               "bosses": out}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(out)} heroic bosses: {dict(count)}; wrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
