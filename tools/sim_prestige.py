#!/usr/bin/env python3
"""How much stronger the constellation makes each damage spec (world/constellation.py): the parity sim, with and without stars.

    PYTHONPATH=.:tools python3 tools/sim_prestige.py [--points 25,66] [--passes 3] [--class Mage] [--level 60]

The stars are what "Spend for Me" would light, so a player who chooses well does a bit better. Same gear and dice either way.
WANTED: around 1% a point early, and well under that later on; no spec far from the rest.
"""
import argparse
import os
import statistics
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]


def open_sky():
    """Everything cleared, Atlas's lesson learned: into a record that's thrown away."""
    from world import atlas, constellation as C, mythic, prestige as P, raid
    from world.quest import QuestStatus
    from world.quest_manager import get_quest_manager
    atlas.use_path(os.path.join(tempfile.mkdtemp(), "atlas.json"))
    rec = atlas.record()
    for d in atlas.catalogue():
        if d.get("mythic"):
            rec.note_killed(mythic.final_boss(d["run"]), heroic=True)
            rec.killed.setdefault(d["mythic"][-1], {})["mythic"] = 1
    for r in raid.raids():
        rec.note_killed(raid.final_boss(r))
    get_quest_manager().quests[P.QUEST].status = QuestStatus.COMPLETED
    return C


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--points", default="25,66")
    ap.add_argument("--passes", type=int, default=3)
    ap.add_argument("--turns", type=int, default=20)
    ap.add_argument("--level", type=int, default=60)
    ap.add_argument("--class", dest="cls")
    a = ap.parse_args()
    import sim_dps_parity as D
    import sim_matrix as M
    with D.quiet():
        from world.creature_manager import CreatureManager
        from entities.loot_generator import LootGenerator
        cm, gen, C = CreatureManager(), LootGenerator(), open_sky()
    marks = [int(x) for x in a.points.split(",")]
    plain, now = M.build, [0]

    def build(*args, **kw):
        c = plain(*args, **kw)
        if now[0]:
            C.points = lambda _c: now[0]
            C.suggest(c)
            c.current_health = c.health
            c.current_mana = c.mana
        return c
    M.build = build
    specs = [s for s, _r in M.specs_for(["dps"], a.cls)]
    rows = {p: [] for p in marks}
    for s in specs:
        out = []
        for p in [0] + marks:
            now[0] = p
            try:
                out.append(statistics.mean(D.damage_per_turn(s, a.level, a.turns, gen, cm, fight_seed=k, gear_seed=100 + k) for k in range(a.passes)))
            except Exception as exc:                                    # noqa: BLE001
                print(f"{s}: {type(exc).__name__}: {exc}", flush=True)
                out.append(0)
        if out[0]:
            print(f"{s:34} {out[0]:8.0f}  " + "  ".join(f"{p}: x{o / out[0]:.2f}" for p, o in zip(marks, out[1:])), flush=True)
            for p, o in zip(marks, out[1:]):
                rows[p].append((o / out[0], s))
    for p, r in rows.items():
        r.sort()
        if r:
            print(f"{p} points: median x{statistics.median(x for x, _ in r):.2f}, least {r[0][1]} x{r[0][0]:.2f}, most {r[-1][1]} x{r[-1][0]:.2f}")


if __name__ == "__main__":
    main()
