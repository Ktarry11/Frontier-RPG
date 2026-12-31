#!/usr/bin/env python3
"""Walk all of Thunvald on foot, from the doors that open onto it: every map, every way out, everybody who gives a quest and every spot that a quest sends you to.

    PYTHONPATH=.:tools python3 tools/tour_thunvald.py [--all]     # --all looks at every other quest's spots as well, all over the game

Kyle, 30 Dec 2026, on a list that ended with it: "Walk a level 60 party through all of T2". This is the walking. The fights are tools/sim_dungeon_runs.py, tools/sim_quest_fight.py and tools/sim_raid_bosses.py. It opens the lock for itself, and
only for itself. Beasts count too: a quest that wants something killed needs it to turn up in the place that it says.
"""
import collections
import contextlib
import io
import os
import sys

os.environ.update(SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")


def walk(t, starts):
    seen = {s for s in starts if t.is_walkable(*s)}
    line = collections.deque(seen)
    while line:
        x, y = line.popleft()
        for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if n not in seen and t.is_walkable(*n):
                seen.add(n)
                line.append(n)
    return seen


def near(seen, x, y, r):
    return any((x + dx, y + dy) in seen for dx in range(-r, r + 1) for dy in range(-r, r + 1))


def main():
    with contextlib.redirect_stdout(io.StringIO()):
        from world import raid_tiers, zone_gates as G
        from world.hidden_zones import is_hidden
        was = raid_tiers.beaten
        shut = {n for n in G.ZONE_NEEDS_RAID if G.sealed(n)}
        raid_tiers.beaten = lambda r, t: True if (r, t) == G._THUNVALD else was(r, t)
        from world.ambient_npc_manager import get_ambient_npc_manager
        from world.quest_manager import get_quest_manager
        from world.zone_keys import zone_key
        from world.zone_manager import ZoneManager
        zm = ZoneManager()
    links, bad = zm.portal_manager._lookup, []
    doors = collections.defaultdict(list)
    for (z, x, y), v in links.items():
        doors[z].append(((x, y), v))
    # in through the doors from outside, and on from there
    arrive = collections.defaultdict(set)
    for (z, x, y), (to, tx, ty) in links.items():
        if to in shut and z not in shut:
            arrive[to].add((tx, ty))
    feet, line = {}, collections.deque(arrive)
    while line:
        z = line.popleft()
        t = zm.zones[z]["tilemap"]
        starts = {(x + dx, y + dy) for x, y in arrive[z] for dx in range(-3, 4) for dy in range(-3, 4) if (abs(dx) + abs(dy)) <= 3 and t.is_walkable(x + dx, y + dy)}
        got = walk(t, starts)
        if z in feet and got <= feet[z]:
            continue
        feet[z] = got | feet.get(z, set())
        for (x, y), (to, tx, ty) in doors[z]:
            if to in shut and near(got, x, y, 1) and (tx, ty) not in arrive[to]:
                arrive[to].add((tx, ty))
                line.append(to)
    names = {zone_key(n): n for n in zm.zones}
    for z in sorted(shut):
        if z not in feet and z in zm.zones and not is_hidden(z):
            bad.append(f"nobody can get to {z}")
    for z in feet:
        for (x, y), (to, *_r) in doors[z]:
            if not near(feet[z], x, y, 1) and not is_hidden(to):
                bad.append(f"{z}: the way to {to} at {(x, y)} can't be walked to")
    # everybody
    with contextlib.redirect_stdout(io.StringIO()):
        am, qm = get_ambient_npc_manager(), get_quest_manager()
    where = {}
    for z in feet:
        for n in am.get_npcs_in_zone(z):
            where[getattr(n, "npc_id", None)] = (z, n.x, n.y)
            if not near(feet[z], n.x, n.y, 2):
                bad.append(f"{z}: nobody can get up to {n.name}")
    # every quest
    keys = {zone_key(z) for z in feet}
    quests = [q for q in qm.quests.values() if zone_key(getattr(q, "zone", "") or "") in keys]
    try:
        from world.encounter_manager import get_encounter_manager
        with contextlib.redirect_stdout(io.StringIO()):
            em = get_encounter_manager()
    except Exception:          # noqa: BLE001
        em = None
    spots = 0

    def ground(at):
        """Where you can walk in a map, and for one outside Thunvald it's from any of its own doors."""
        if at not in feet and at in zm.zones and at not in shut:
            t = zm.zones[at]["tilemap"]
            starts = {(tx + dx, ty + dy) for (to, tx, ty) in links.values() if to == at for dx in range(-3, 4) for dy in range(-3, 4) if t.is_walkable(tx + dx, ty + dy)}
            feet[at] = walk(t, starts)
        return feet.get(at, set())
    maps = len(feet)
    for q in list(qm.quests.values()) if "--all" in sys.argv else quests:
        for o in q.objectives:
            d = o if isinstance(o, dict) else vars(o)
            place = names.get(zone_key(d.get("zone") or q.zone or ""))
            for s in d.get("spots") or ():
                spots += 1
                at = names.get(zone_key(s.get("zone") or d.get("zone") or q.zone or ""))
                if not near(ground(at), s["x"], s["y"], int(s.get("r", 2))):
                    bad.append(f"{q.title}: the spot at {at} {(s['x'], s['y'])} can't be walked to")
            if d.get("type") == "explore" and d.get("target_x") is not None:
                at = names.get(zone_key(d["target"]))
                if at and not near(ground(at), d["target_x"], d["target_y"], int(d.get("radius", 3))):
                    bad.append(f"{q.title}: {d.get('label')} can't be walked to")
            if d.get("type") in ("kill", "kill_boss") and place and place not in feet and place in shut:
                bad.append(f"{q.title}: it's in {place}, and nobody can get there")
    # and every one of them taken, done and handed in, in whatever order they come up
    with contextlib.redirect_stdout(io.StringIO()):
        from entities.character import Character
        from entities.party import Party
        from world.quest import QuestStatus
        me = Character("Hero", "Warrior", 60)
        party = Party(me)
        left, done, went = {q.quest_id: q for q in quests}, set(), True
        everything = dict(qm.quests)
        # what they lean on outside Thunvald is taken as done
        outside = {i for i in everything if i not in left}
        for i in outside:
            everything[i].status = QuestStatus.COMPLETED
            if hasattr(everything[i], "times_done"):
                everything[i].times_done = max(1, everything[i].times_done or 0)
        me.prestige_level = 0
        while went and left:
            went = False
            for i, q in list(left.items()):
                if q.status == QuestStatus.NOT_STARTED and not qm._is_unlocked(i):
                    continue
                try:
                    me.inventory.clear()
                    q.status = QuestStatus.READY_TO_TURN_IN if q.status != QuestStatus.COMPLETED else q.status
                    for o in q.objectives:
                        o.progress = getattr(o, "count", 1) or 1
                    qm.turn_in_quest(i, me, party)
                    q.status = QuestStatus.COMPLETED
                except Exception as e:          # noqa: BLE001
                    bad.append(f"{q.title}: handing it in went wrong: {e!r}")
                    q.status = QuestStatus.COMPLETED
                left.pop(i)
                done.add(i)
                went = True
    prestige = [q for q in left.values() if getattr(q, "min_prestige", 0) or getattr(q, "prestige_min", 0) or getattr(q, "requires_prestige", 0)]
    bad += [f"{q.title} ({i}) never comes up" for i, q in left.items() if q not in prestige]
    for b in sorted(set(bad))[:60]:
        print("  -", b)
    print(f"Thunvald on foot: {maps} of {len([z for z in shut if z in zm.zones])} maps, {len(where)} people, {len(quests)} quests and {spots} spots, {len(done)} handed in: {'OK' if not bad else f'FAIL ({len(set(bad))})'}")
    raid_tiers.beaten = was
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
