#!/usr/bin/env python3
"""The Sunless Call's unlock chain, played through (tools/build_sunless_call_quests.py).

    PYTHONPATH=. python3 tools/qa_sunless_call_chain.py

  * the Thane's letter is posted at level 60 and its item starts the first quest
  * every giver and turn-in is a real NPC in the town the quest says, and no giver carries more than four quests
  * every fetch item drops from the creature named for it, every kill target is a level 60 creature, and every kill or
    boss objective names a map that creature is in
  * the chain opens in order: 1 to 5 one at a time, 6 once the conches are in, and 7 only once 5 AND 6 are done
  * the raid is sealed before the last quest, and open the moment it's handed in
"""
import json
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

ORDER = ["sun_the_sea_that_sings", "sun_conches_on_the_coast", "sun_where_the_pearls_go", "sun_the_name_in_the_deep",
         "sun_the_old_courts_rite", "sun_a_ward_against_the_song", "sun_the_drowned_call"]
#: quest -> the quests that must be done before it's offered
NEEDS = {"sun_conches_on_the_coast": ["sun_the_sea_that_sings"],
         "sun_where_the_pearls_go": ["sun_conches_on_the_coast"],
         "sun_the_name_in_the_deep": ["sun_where_the_pearls_go"],
         "sun_the_old_courts_rite": ["sun_the_name_in_the_deep"],
         "sun_a_ward_against_the_song": ["sun_conches_on_the_coast"],
         "sun_the_drowned_call": ["sun_the_old_courts_rite", "sun_a_ward_against_the_song"]}


def _maps_of(creature):
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"]
    out = set()

    def walk(name, node):
        if isinstance(node, dict):
            if creature in (node.get("creatures") or {}):
                out.add(name)
            for k, v in node.items():
                if k in ("caves",) and isinstance(v, dict):
                    for cave, sub in v.items():
                        walk(cave, sub)
                elif k != "creatures":
                    walk(name, v)
    for z, n in enc.items():
        walk(z, n)
    return out


def findings():
    bad = []
    from world.quest_manager import QuestManager
    from world.quest import QuestStatus
    from world import raid as R
    from world.travel_manager import TravelManager
    from world.creature_manager import CreatureManager
    from world.zone_keys import zone_key
    qm = QuestManager()
    cm = CreatureManager()
    npcs = {n["npc_id"]: n for n in json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))
            .get("npcs", []) if isinstance(n, dict)}
    drops = json.loads((ROOT / "data/creatures/quest_drops.json").read_text(encoding="utf-8"))["drops"]
    dropped_by = {d["item_id"]: c for c, rows in drops.items() for d in rows}
    if R.get("sunless_call").get("unlock_quest") != ORDER[-1]:
        bad.append("raids.json's unlock_quest isn't the chain's last quest")
    givers = Counter(q.giver_npc_id for q in qm.quests.values() if q.giver_npc_id and not getattr(q, "prestige", 0))      # the ones a prestige opens come on top
    for qid in ORDER:
        q = qm.quests.get(qid)
        if q is None:
            bad.append(f"{qid} isn't loaded")
            continue
        for who in (q.giver_npc_id, getattr(q, "turn_in_npc_id", None)):
            if not who or who.startswith("item:"):
                continue
            if who not in npcs:
                bad.append(f"{qid}: {who} isn't an NPC")
            elif zone_key(npcs[who].get("zone", "")) != zone_key(q.zone):
                bad.append(f"{qid}: {who} stands in {npcs[who].get('zone')}, not {q.zone}")
        if q.giver_npc_id and not q.giver_npc_id.startswith("item:") and givers[q.giver_npc_id] > 4:
            bad.append(f"{qid}: {q.giver_npc_id} gives {givers[q.giver_npc_id]} quests (four at most)")
        for o in q.objectives:
            kind = getattr(o.objective_type, "value", o.objective_type)
            if kind == "fetch" and o.target not in dropped_by:
                bad.append(f"{qid}: nothing drops {o.target}")
            if kind in ("kill", "kill_boss"):
                c = cm.creatures.get(o.target)
                if not c or (c.get("level_range") or [0])[-1] < 60:
                    bad.append(f"{qid}: {o.target} isn't a level 60 creature")
                maps = {zone_key(m) for m in _maps_of(o.target)}
                if o.zone and zone_key(o.zone) not in maps:
                    bad.append(f"{qid}: {o.target} isn't in {o.zone} (it's in {sorted(maps)})")
    from world import quest_mail
    row = next((r for r in quest_mail.rows() if r.get("quest_id") == ORDER[0]), None)
    if row is None or (row.get("trigger") or {}).get("level") != 60:
        bad.append("the letter isn't posted at level 60")
    elif ORDER[0] not in [getattr(x, "quest_id", x) for x in qm.quests_started_by_item(row["item"]["id"])]:
        bad.append("the letter's item doesn't start the first quest")
    # the gates, quest by quest: nothing offered early, everything offered once its needs are met
    tm = TravelManager()
    if R.unlocked("sunless_call", tm):
        bad.append("the Sunless Call is open before the chain")
    for qid in ORDER[1:]:
        if qm._is_unlocked(qid):
            bad.append(f"{qid} is offered before {NEEDS[qid]}")
    done = set()
    for qid in ORDER[:-1]:
        qm.quests[qid].status = QuestStatus.COMPLETED
        done.add(qid)
        for other in ORDER[1:]:
            if other in done:
                continue
            want = all(n in done for n in NEEDS[other])
            if qm._is_unlocked(other) != want:
                bad.append(f"{other} is {'offered' if not want else 'not offered'} with {sorted(done)} done")
    if R.unlocked("sunless_call", tm):
        bad.append("the Sunless Call opened before the last quest was handed in")
    import world.quest_manager as QM
    old = QM._quest_manager
    QM._quest_manager = qm
    try:
        qm.quests[ORDER[-1]].status = QuestStatus.COMPLETED
        if not R.unlocked("sunless_call", tm):
            bad.append("handing in The Drowned Call didn't open the Sunless Call")
    finally:
        QM._quest_manager = old
    return bad


if __name__ == "__main__":
    out = findings()
    for b in out:
        print("FAIL", b)
    print("sunless call chain:", "OK" if not out else f"{len(out)} problems")
    sys.exit(1 if out else 0)
