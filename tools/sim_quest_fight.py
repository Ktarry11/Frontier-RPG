#!/usr/bin/env python3
"""A scripted quest fight (data/quests/quest_fights.json) against the standard five, its waves back to back with no
rest, the way world/quest_fights.py runs them: the party's health and deaths carry from one wave to the next.

    PYTHONPATH=. python3 tools/sim_quest_fight.py mq3_the_midwife_of_hooks [more ids] [--configs fresh_buffed,h66]
                                                 [--fights 8] [--tunes '{"The Midwife of Hooks": {"damage": 20}}']

The target the Mulgore acts are sized to (tools/mulgore_act2_quests.py, Hesk): an item level 66 party wins about four
in five at under two deaths, fresh 60s in normal-dungeon blues rarely.
"""
import argparse
import json
import random
import statistics
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import sim_endgame as SE     # noqa: E402
import sim_viability as V    # noqa: E402


LEVELS = False


def run(cm, gen, fid, f, cfg, rep):
    random.seed(zlib.crc32(f"{fid}|{rep}".encode()))
    tier, buffs, cons, *rest = SE.CONFIGS[cfg]
    V.BUFFS, V.CONSUMABLES = buffs, cons
    with SE.quiet():
        chars = [V.make(s, r, min(60, f["level"]) if LEVELS else 60, tier, gen) for r, s in SE.PARTY]
        if rest and rest[0]:
            for c, (r, _s) in zip(chars, SE.PARTY):
                SE.enchant_all(c, r)
    for i, c in enumerate(chars):
        c.name = f"{c.name}#{i}"
    roles = {id(c): r for c, (r, _s) in zip(chars, SE.PARTY)}
    turns, low = 0, 1.0
    from world.difficulty import apply_health
    for wave in f["waves"]:
        foes = [SE.spawn(cm, n, f["level"], False) for n in wave]
        for x in foes:
            x.spawn_zone = f["zone"]
            if LEVELS:
                for what, by in (f.get("tune") or {}).items():
                    setattr(x, f"_fight_{what}", float(by))
            apply_health(x)
        alive = [c for c in chars if c.is_alive()]
        if not alive:
            return False, len(chars), turns, 0
        won, _d, t, _hp = V.fight(alive, roles, foes)
        turns += t
        low = min(low, sum(max(0, c.current_health) for c in chars) / max(1, sum(c.health for c in chars)))
        if not won:
            return False, sum(1 for c in chars if not c.is_alive()), turns, low
    return True, sum(1 for c in chars if not c.is_alive()), turns, low


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="+")
    ap.add_argument("--configs", default="fresh_buffed,h66")
    ap.add_argument("--fights", type=int, default=8)
    ap.add_argument("--level", action="store_true", help="a party of the fight's own level, with the fight's own tune")
    ap.add_argument("--tunes", help="JSON {name: {health, damage}} laid over the creatures' own")
    args = ap.parse_args()
    global LEVELS
    LEVELS = args.level
    if args.tunes:
        import world.difficulty as D
        over = json.loads(args.tunes)
        base = D.creature_tune
        D.creature_tune = lambda name, what: float((over.get(name) or {}).get(what, base(name, what)))
    from world.creature_manager import CreatureManager
    from entities.loot_generator import LootGenerator
    with SE.quiet():
        cm = CreatureManager()
        gen = LootGenerator()
    fj = json.loads((ROOT / "data/quests/quest_fights.json").read_text(encoding="utf-8"))["fights"]
    for cfg in args.configs.split(","):
        print(f"--- {cfg}")
        for fid in args.ids:
            res = [run(cm, gen, fid, fj[fid], cfg, rep) for rep in range(args.fights)]
            w = sum(r[0] for r in res) / len(res)
            d = statistics.mean(r[1] for r in res if r[0]) if any(r[0] for r in res) else float("nan")
            print(f"  {fid:32} win {w:5.0%}  deaths when won {d:3.1f}  turns {statistics.median(r[2] for r in res):.0f}  health at the lowest wave's end {statistics.mean(r[3] for r in res):.0%}",
                  flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
