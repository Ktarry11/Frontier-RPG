#!/usr/bin/env python3
"""How do the Underforge's fights go? The standard five (tools/sim_viability) against each boss and each kind of group.

    PYTHONPATH=. python3 tools/sim_underforge.py [--configs h66_prepared,t1] [--fights 6] [--only NAME]
                                                    [--tunes '{"The Hinge": {"health": 1.4, "damage": 2.0}}']

Kyle's bar for the raid (13 Dec 2026, "like the leviathans"): a heroic-geared party with consumables and enchants
(h66_prepared) can win the first bosses, the last needs some raid gear (t1 wins it). Trash should be a real fight but
not a wall: a prepared heroic party wins nearly every group. Prints wins, mean turns and deaths per fight and config.
It measures; tuning goes in data/raids/underforge_tune.json, then tools/build_underforge.py writes it in.
"""
import argparse
import json
import os
import random
import statistics
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import sim_endgame as SE     # noqa: E402
import sim_viability as V    # noqa: E402

#: every fight in the raid: name -> the enemies in it (the packs as tools/handbuilt_underforge.py lays them out)
FIGHTS = {
    "Skarnvald, the Gate-Thane": ["Skarnvald, the Gate-Thane"],
    "Skald-Chief Vey'thrar": ["Skald-Chief Vey'thrar"],
    "The Foundry Sentinel": ["The Foundry Sentinel"],
    "Calyx, the Living Crucible": ["Calyx, the Living Crucible"],
    "Corvane the Grafted": ["Corvane the Grafted"],
    "Forgemaster Ilvane Ostra": ["Forgemaster Ilvane Ostra"],
    "Thrundvar, the Engine That Hungers": ["Thrundvar, the Engine That Hungers"],
    "Lancer Prime Kaedris": ["Lancer Prime Kaedris"],
    "Breach: wisps": ["Gale Wisp", "Gale Wisp", "Crystal-Grafted Apprentice", "Crystal-Grafted Apprentice"],
    "Watch: wardens": ["Kharad Seal-Warden", "Thunderhall Hound", "Thunderhall Hound"],
    "Watch: sentries": ["Rune-Hewn Sentry", "Rune-Hewn Sentry", "Gale Wisp", "Bound Choir Singer"],
    "Watch: choir": ["Bound Choir Singer", "Bound Choir Singer", "Kharad Seal-Warden"],
    "Foundry: golem": ["Forge-Bound Golem", "Forge Slag Crawler", "Forge Slag Crawler"],
    "Foundry: bombers": ["First House Bombardier", "First House Bombardier", "Crystal-Grafted Apprentice",
                         "Molten Shard"],
    "Foundry: apprentices": ["Crystal-Grafted Apprentice", "Crystal-Grafted Apprentice", "Molten Shard",
                             "Forge Slag Crawler"],
    "Heart: ghosts": ["Ghost of the First House", "Ghost of the First House", "First House Lancer"],
    "Heart: lightning": ["Living Lightning", "Living Lightning", "Hunger-Wrought"],
    "Heart: wrought": ["Hunger-Wrought", "Ghost of the First House", "Living Lightning", "Forge-Bound Golem"],
}


def one(cm, gen, fight, cfg, rep, tunes):
    from world.difficulty import apply_health
    import world.difficulty as D
    random.seed(zlib.crc32(f"{fight}|{cfg}|{rep}".encode()))
    tier, buffs, cons, *rest = SE.CONFIGS[cfg]
    V.BUFFS, V.CONSUMABLES = buffs, cons
    with V.quiet():
        chars = [V.make(s, r, 60, tier, gen) for r, s in SE.PARTY]
    for i, c in enumerate(chars):
        c.name = f"{c.name}#{i}"
    roles = {id(c): r for c, (r, _s) in zip(chars, SE.PARTY)}
    if tunes:
        D._TUNES = None
        D.creature_tune("x", "health")
        for n, t in tunes.items():
            D._TUNES[n] = t
    foes = []
    with V.quiet():
        for name in FIGHTS[fight]:
            m = cm.spawn_creature(name, level=60)
            m.location_type = "cave"
            m.spawn_zone = "The Underforge of the First House"
            apply_health(m)
            foes.append(m)
    won, deaths, turns, _hp = V.fight(chars, roles, foes)
    return won, deaths, turns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--configs", default="h66_prepared,t1")
    ap.add_argument("--fights", type=int, default=6)
    ap.add_argument("--only", default=None)
    ap.add_argument("--tunes", default="")
    a = ap.parse_args()
    from world.creature_manager import CreatureManager
    from entities.loot_generator import LootGenerator
    cm, gen = CreatureManager(), LootGenerator()
    tunes = json.loads(a.tunes) if a.tunes else {}
    for fight in FIGHTS:
        if a.only and not any(o.strip().lower() in fight.lower() for o in a.only.split(",")):
            continue
        cells = []
        for cfg in a.configs.split(","):
            res = [one(cm, gen, fight, cfg, r, tunes) for r in range(a.fights)]
            wins = sum(1 for w, _d, _t in res if w)
            turns = statistics.mean(t for _w, _d, t in res)
            deaths = statistics.mean(d for _w, d, _t in res)
            cells.append(f"{cfg}: {wins}/{len(res)} won, {turns:.0f} turns, {deaths:.1f} dead")
        print(f"{fight:24s} " + "   ".join(cells), flush=True)


if __name__ == "__main__":
    main()
