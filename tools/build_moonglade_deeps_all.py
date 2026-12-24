#!/usr/bin/env python3
"""Moonglade's dungeons, built in the one order that works, start to finish.

    PYTHONPATH=. python3 tools/build_moonglade_deeps_all.py

The content builders write their items from scratch, so the two variety passes (spread_boss_loot, vary_clones) have to come
after them, and the lists made out of everything else (effects, the Atlas, the collection) after those. Running one builder
on its own puts its loot back to how it was typed in, and the push checks refuse it (Un'Goro, 21 Dec 2026, twice).
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STEPS = [["build_moonglade_deeps_art.py"], ["build_moonglade_deeps_content.py"], ["build_moonglade_quests.py"], ["build_heroic_rewards.py"], ["build_late_gem_patterns.py"],
         ["build_epic_drops.py"], ["spread_boss_loot.py", "--write"],
         ["vary_clones.py", "--write"], ["curve_pass.py"], ["vary_clones.py", "--write"], ["build_item_effects.py"],
         ["build_atlas_abilities.py"], ["build_collection.py", "--write"]]


def main():
    env = {**os.environ, "PYTHONPATH": str(ROOT), "SDL_VIDEODRIVER": "dummy", "SDL_AUDIODRIVER": "dummy"}
    for step in STEPS:
        r = subprocess.run([sys.executable, str(ROOT / "tools" / step[0]), *step[1:]], cwd=ROOT, env=env,
                           capture_output=True, text=True)
        last = (r.stdout.strip().splitlines() or [""])[-1]
        print(f"{'ok  ' if r.returncode == 0 else 'FAIL'} {' '.join(step)}: {last[:150]}")
        if r.returncode:
            print(r.stdout[-2500:] + r.stderr[-2500:])
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
