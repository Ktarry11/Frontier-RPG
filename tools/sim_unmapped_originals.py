#!/usr/bin/env python3
"""How do the Unmapped's twenty originals fight? The standard five (tools/sim_viability) against each one at a depth.

    PYTHONPATH=. python3 tools/sim_unmapped_originals.py [--depth 1] [--config fresh_buffed] [--fights 3] [--only NAME]

Prints, for each original, wins out of fights, the mean turns and deaths. It measures; it doesn't tune. A fight that
runs out of turns counts as a loss and is flagged: that's a boss the party can't finish, which is a bug.
"""
import argparse
import os
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import sim_endgame as SE     # noqa: E402
import sim_viability as V    # noqa: E402


def one(cm, gen, name, depth, cfg, rep):
    import zlib
    from world.unmapped.run import dress, power_at
    from world.difficulty import apply_health
    random.seed(zlib.crc32(f"{name}|{rep}".encode()))
    tier, buffs, cons, *rest = SE.CONFIGS[cfg]
    V.BUFFS, V.CONSUMABLES = buffs, cons
    with V.quiet():
        chars = [V.make(s, r, 60, tier, gen) for r, s in SE.PARTY]
    for i, c in enumerate(chars):
        c.name = f"{c.name}#{i}"
    roles = {id(c): r for c, (r, _s) in zip(chars, SE.PARTY)}
    with V.quiet():
        foe = cm.spawn_creature(name, level=60)
    foe.location_type = "unmapped"
    dress(foe, {"power": power_at(depth), "elite": 0, "affixes": []})
    apply_health(foe)
    won, deaths, turns, _hp = V.fight(chars, roles, [foe])
    return won, deaths, turns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--depth", type=int, default=1)
    ap.add_argument("--config", default="fresh_buffed")
    ap.add_argument("--fights", type=int, default=3)
    ap.add_argument("--only", default=None)
    ap.add_argument("--world", default="", help="world bosses to fight the same way, for comparison (; between)")
    a = ap.parse_args()
    from world.creature_manager import CreatureManager
    from entities.loot_generator import LootGenerator
    from world.unmapped.originals import NAMES
    cm, gen = CreatureManager(), LootGenerator()
    rows = []
    for name in list(NAMES) + [n.strip() for n in a.world.split(";") if n.strip()]:
        if a.only and a.only.lower() not in name.lower():
            continue
        res = [one(cm, gen, name, a.depth, a.config, r) for r in range(a.fights)]
        wins = sum(1 for w, _d, _t in res if w)
        turns = statistics.mean(t for _w, _d, t in res)
        deaths = statistics.mean(d for _w, d, _t in res)
        rows.append((name, wins, len(res), turns, deaths))
        print(f"{name:28s} {wins}/{len(res)} won  {turns:5.1f} turns  {deaths:3.1f} deaths", flush=True)
    return rows


if __name__ == "__main__":
    main()
