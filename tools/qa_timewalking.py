#!/usr/bin/env python3
"""Timewalking holds (world/timewalking.py, docs/timewalking_design.md). Part of the QA gate.

    PYTHONPATH=. python3 tools/qa_timewalking.py

  * the pool is every Atlas run at 52 or under (27 on 4 Dec 2026, the Mother Vein included), and each market day opens
    two or three of them, never one from the day before;
  * a level 60 scaled to a run is that level: core stats, talent points, ability ranks, and gear scaled down;
  * nobody gains experience while scaled;
  * taking a scaled piece off hands back the real item, and putting a piece on scales it;
  * a save taken mid-run writes the real character, and the run stays scaled after it;
  * walking back out puts everything back exactly;
  * the board shows the day's timewalking dailies and no others, and each one counts only on a timewalking run.
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def _hero():
    from entities.character import Character
    from entities.loot_generator import LootGenerator
    import random
    random.seed(7)
    with contextlib.redirect_stdout(io.StringIO()):
        c = Character("QA", "Warrior", 60)
        lg = LootGenerator()
        for _ in range(60):
            it = lg.generate_item_for_class("Warrior", 66, rarity="rare")
            if it and it.slot and c.equipment.slots.get(it.slot, 1) is None:
                c.equipment.equip(it)
        c._recalculate_derived_stats()
        c.auto_spend_talents()
    return c


def _real(d):
    d = json.loads(json.dumps(d, sort_keys=True, default=str))
    d.pop("current_health", None)
    d.pop("current_mana", None)
    return d


def findings():
    from world import timewalking as T
    bad = []
    pool = T.pool()
    # the upper bound is only a sanity check: Kyle wants every run 52 and under in it ("eventually all them"),
    # and the pool grows with each new dungeon (43 once Maraudon's three wings joined, 20 Dec 2026)
    if not 25 <= len(pool) <= 60 or max(pool.values()) > T.POOL_MAX_LEVEL:
        bad.append(f"the pool is {len(pool)} runs, top {max(pool.values()) if pool else None}")
    if "The Mother Vein" not in pool:
        bad.append("the Mother Vein (52) isn't in the pool")
    for d in range(1, 60):
        today, yday = T.todays(d), T.todays(d - 1)
        if len(today) not in T.PER_DAY:
            bad.append(f"day {d} opens {len(today)} runs")
        if set(today) & set(yday):
            bad.append(f"day {d} repeats {sorted(set(today) & set(yday))} from the day before")

    c = _hero()
    lvl = 30
    before = _real(c.to_dict())
    stats60 = (c.level, c.attack_power, c.health, c.armor)
    learned60 = sum(1 for a in c.ability_book.get_all_abilities() if a.is_learned)
    T.apply(c, lvl)
    spent = sum(t.total_points_spent() for t in c.talent_trees.values())
    if c.level != lvl or spent > lvl - 4:
        bad.append(f"scaled to {lvl}: level {c.level}, {spent} talent points")
    if not c.attack_power < stats60[1] or not c.health < stats60[2] or not c.armor < stats60[3]:
        bad.append(f"scaled to {lvl} but the numbers didn't drop: {stats60} -> {(c.attack_power, c.health, c.armor)}")
    if sum(1 for a in c.ability_book.get_all_abilities() if a.is_learned) >= learned60:
        bad.append("no ability went out of reach at level 30")
    worn = [i for i in c.equipment.get_all_equipped() if (getattr(i, "item_level", 0) or 0) > lvl
            and getattr(i, "tw_original", None) is None]
    if worn:
        bad.append(f"{len(worn)} pieces above the run's level aren't scaled")
    c.gain_experience(10 ** 7)
    if c.level != lvl:
        bad.append(f"experience moved a scaled character to {c.level}")
    mid = _real(c.to_dict())
    if mid != before:
        bad.append(f"a save mid-run differs from the real character in {[k for k in mid if mid[k] != before.get(k)]}")
    if c.level != lvl or not getattr(c, "tw_saved", None):
        bad.append("saving mid-run dropped the scaling")
    slot = next((s for s, i in c.equipment.slots.items() if i is not None and getattr(i, "tw_original", None)), None)
    if slot:
        it = c.equipment.unequip(slot)
        if getattr(it, "tw_original", None) is not None:
            bad.append("taking off a scaled piece handed back the copy")
        c.equipment.equip(it)
        c._recalculate_derived_stats()
        if getattr(c.equipment.slots.get(slot), "tw_original", None) is None:
            bad.append("a piece put on mid-run isn't scaled")
    T.restore(c)
    after = _real(c.to_dict())
    if after != before or (c.level, c.attack_power, c.health, c.armor) != stats60:
        bad.append(f"walking out didn't put everything back: {[k for k in after if after[k] != before.get(k)]}")

    # the board: today's timewalking, and only on a timewalking run
    from world import callboard as CB
    rows = [q for q in CB.data().get("quests", []) if (q.get("callboard") or {}).get("tab") == "timewalk"]
    if len(rows) != len(pool):
        bad.append(f"{len(rows)} timewalking dailies for {len(pool)} runs (tools/build_callboard.py)")
    for d in (3, 4, 5):
        shown = {q["quest_id"] for q in rows} & CB.today(d)
        want = {"cbt_" + __import__("world.zone_keys", fromlist=["zone_key"]).zone_key(r) for r in T.todays(d)}
        if shown != want:
            bad.append(f"day {d}: the board shows {sorted(shown)}, the doors open {sorted(want)}")
    if rows and not all(o.get("timewalk") for q in rows for o in q["objectives"]):
        bad.append("a timewalking daily would count off a run that isn't timewalking")
    # the door offers Timewalking only to a leader holding that run's notice (Kyle, 11 Dec 2026: "Time walking only is
    # given as a choice if you have the quest"), and the board says its daily is once a day
    from types import SimpleNamespace
    from world.quest import QuestStatus
    run = T.todays(3)[0]
    clock = 3 * T.DAY_HOURS + 1
    lead = SimpleNamespace(level=60)
    notice = SimpleNamespace(callboard={"tab": "timewalk", "dungeon": run}, status=QuestStatus.ACTIVE)
    other = SimpleNamespace(callboard={"tab": "timewalk", "dungeon": "Somewhere Else"}, status=QuestStatus.ACTIVE)
    if T.offers(run, lead, clock, qm=SimpleNamespace(quests={})):
        bad.append(f"the door offers Timewalking at {run} without its notice")
    if T.offers(run, lead, clock, qm=SimpleNamespace(quests={"x": other})):
        bad.append(f"another run's notice opens Timewalking at {run}")
    if not T.offers(run, lead, clock, qm=SimpleNamespace(quests={"x": notice})):
        bad.append(f"holding {run}'s notice doesn't open Timewalking at its door")
    if CB.repeats("timewalk") != 1:
        bad.append("the board says a timewalking daily can be done more than once a day")
    return bad


def main():
    bad = findings()
    for b in bad:
        print("  -", b)
    print("FAIL" if bad else "PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
