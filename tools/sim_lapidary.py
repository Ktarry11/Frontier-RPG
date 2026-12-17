#!/usr/bin/env python3
"""Every Lapidary boss alone, careless against smart, normal and heroic (combat/encounters/lapidary.py).

    PYTHONPATH=. python3 tools/sim_lapidary.py [--fights 8] [--only "The Slurry"]

NORMAL: the standard five at the boss's own level in level-appropriate gear ("geared", as tools/sim_dungeon_runs.py
dresses them). HEROIC: level 60, spawned as a heroic run spawns it, in heroic boss gear with consumables (h66_full),
the party tools/sim_endgame.py measures heroics with. CARELESS ignores every mechanic; SMART answers them with class
tools (the scripts' hint(): focus, interrupts, dispels, defensives, taunts).

The targets (docs/memorable_dungeons_pilot.md, docs/encounter_rollout.md): normal, ignoring the mechanics hurts but
isn't instantly fatal and answering them wins nearly always; heroic, ignoring them is almost always fatal and a smart
party wins about three in four.
"""
import argparse
import random
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import sim_endgame as SE  # noqa: E402
import sim_viability as V  # noqa: E402

BOSSES = [("Shotfirer Ness Callow", 13), ("The Old Faceter", 14), ("The Slurry", 15),
          ("Glass-Singer Ilsa Moor", 15), ("Crew-Boss Maud Varrow", 16)]
HEROIC_ONLY = [("The Lens-Warden", 16), ("Tunnel-Mother Krick", 16)]
ZONE = "The Lapidary"


def normal_fight(cm, gen, boss, level, rep):
    random.seed(zlib.crc32(f"{boss}|{rep}".encode()))
    V.BUFFS, V.CONSUMABLES = True, False
    with SE.quiet():
        chars = [V.make(s, r, level, "geared", gen) for r, s in SE.PARTY]
    for i, c in enumerate(chars):
        c.name = f"{c.name}#{i}"
    roles = {id(c): r for c, (r, _s) in zip(chars, SE.PARTY)}
    foe = SE.spawn(cm, boss, level, False)
    from world.difficulty import apply_health
    foe.spawn_zone = ZONE
    apply_health(foe)
    won, deaths, turns, _hp = V.fight(chars, roles, [foe])
    return won, deaths, turns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fights", type=int, default=8)
    ap.add_argument("--only")
    ap.add_argument("--heroic-config", default="h66_full")
    ap.add_argument("--skip-heroic", action="store_true")
    ap.add_argument("--skip-normal", action="store_true")
    args = ap.parse_args()
    with SE.quiet():
        from world.creature_manager import CreatureManager
        from entities.loot_generator import LootGenerator
        cm, gen = CreatureManager(), LootGenerator()
    only = set(args.only.split(";")) if args.only else None
    rows = []
    for (boss, level) in BOSSES + HEROIC_ONLY:
        if only and boss not in only:
            continue
        for pol in ("careless", "smart"):
            V.POLICY = pol
            if not args.skip_normal and (boss, level) in BOSSES:
                res = [normal_fight(cm, gen, boss, level, r) for r in range(args.fights)]
                w = sum(1 for x in res if x[0])
                rows.append((boss, "normal", pol, w, len(res), sum(x[1] for x in res) / len(res),
                             sum(x[2] for x in res) / len(res)))
                print(f"{boss:26s} normal {pol:8s} {w}/{len(res)} won, {rows[-1][5]:.1f} deaths, "
                      f"{rows[-1][6]:.0f} turns", flush=True)
            if not args.skip_heroic:
                res = [SE.one(cm, gen, boss, 60, True, args.heroic_config, rep=r, zone=ZONE)
                       for r in range(args.fights)]
                w = sum(1 for x in res if x[0])
                rows.append((boss, "heroic", pol, w, len(res), sum(x[1] for x in res) / len(res),
                             sum(x[2] for x in res) / len(res)))
                print(f"{boss:26s} heroic {pol:8s} {w}/{len(res)} won, {rows[-1][5]:.1f} deaths, "
                      f"{rows[-1][6]:.0f} turns", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
