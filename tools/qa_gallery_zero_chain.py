#!/usr/bin/env python3
"""Gallery Zero's unlock chain, played through (tools/build_gallery_zero_quests.py).

    PYTHONPATH=. python3 tools/qa_gallery_zero_chain.py

  * the letter is posted at level 60 and its item starts the first quest
  * every quest's giver and turn-in is a real Kael's Bastion NPC, and the chain opens one quest at a time
  * every fetch item drops from the creature that's named for it, and every kill target exists at level 60
  * the Hollowed Diggers walk the Underdark only while the second quest wants them
  * the raid is sealed before the last quest, and open the moment it's handed in
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

CHAIN = ["gz_word_from_the_bastion", "gz_what_climbed_out", "gz_the_watchers_way", "gz_the_chain_that_held",
         "gz_glass_that_remembers", "gz_the_breach_seal"]


def findings():
    bad = []
    from world.quest_manager import QuestManager
    from world.quest import QuestStatus
    from world import raid as R
    from world.travel_manager import TravelManager
    from world.creature_manager import CreatureManager
    qm = QuestManager()
    cm = CreatureManager()
    npcs = {n["npc_id"]: n for n in json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))
            .get("npcs", []) if isinstance(n, dict)}
    drops = json.loads((ROOT / "data/creatures/quest_drops.json").read_text(encoding="utf-8"))["drops"]
    dropped_by = {d["item_id"]: c for c, rows in drops.items() for d in rows}
    if R.get("gallery_zero").get("unlock_quest") != CHAIN[-1]:
        bad.append("raids.json's unlock_quest isn't the chain's last quest")
    for qid in CHAIN:
        q = qm.quests.get(qid)
        if q is None:
            bad.append(f"{qid} isn't loaded")
            continue
        for who in (q.giver_npc_id, getattr(q, "turn_in_npc_id", None)):
            if who and not who.startswith("item:") and (who not in npcs or npcs[who].get("zone") != "kaels_bastion"):
                bad.append(f"{qid}: {who} isn't a Kael's Bastion NPC")
        for o in q.objectives:
            kind = getattr(o.objective_type, "value", o.objective_type)
            if kind == "fetch" and o.target not in dropped_by:
                bad.append(f"{qid}: nothing drops {o.target}")
            if kind in ("kill", "kill_boss"):
                c = cm.creatures.get(o.target)
                if not c or (c.get("level_range") or [0])[-1] < 60:
                    bad.append(f"{qid}: {o.target} isn't a level 60 creature")
    # the letter
    from world import quest_mail
    row = next((r for r in quest_mail.rows() if r.get("quest_id") == CHAIN[0]), None)
    if row is None or (row.get("trigger") or {}).get("level") != 60:
        bad.append("the letter isn't posted at level 60")
    elif CHAIN[0] not in [getattr(x, "quest_id", x) for x in qm.quests_started_by_item(row["item"]["id"])]:
        bad.append("the letter's item doesn't start the first quest")
    # diggers walk only while wanted
    table = cm.get_encounter_table("The Crystalline Underdark", "open_zone", None) or {}
    if "Hollowed Digger" not in table:
        bad.append("the Hollowed Diggers aren't in the Underdark's table")
    import random
    random.seed(3)

    def name_of(c):
        return getattr(c, "name", c if isinstance(c, str) else None)
    without = [name_of(cm.get_random_creature("The Crystalline Underdark", "open_zone", None, quest_targets=set()))
               for _ in range(300)]
    wanted = [name_of(cm.get_random_creature("The Crystalline Underdark", "open_zone", None,
                                             quest_targets={"Hollowed Digger"})) for _ in range(300)]
    if "Hollowed Digger" in without:
        bad.append("a Hollowed Digger walked the Underdark with no quest wanting it")
    if "Hollowed Digger" not in wanted:
        bad.append("no Hollowed Digger turned up in 300 rolls while the quest wanted them")
    # one at a time, and the raid opens with the last
    tm = TravelManager()
    if R.unlocked("gallery_zero", tm):
        bad.append("Gallery Zero is open before the chain")
    for i, qid in enumerate(CHAIN[1:], 1):
        if qm._is_unlocked(qid):
            bad.append(f"{qid} is offered before {CHAIN[i - 1]} is done")
        qm.quests[CHAIN[i - 1]].status = QuestStatus.COMPLETED
        if not qm._is_unlocked(qid):
            bad.append(f"{qid} isn't offered after {CHAIN[i - 1]}")
    if R.unlocked("gallery_zero", tm):
        bad.append("Gallery Zero opened before the last quest was handed in")
    import world.quest_manager as QM
    old = QM._quest_manager
    QM._quest_manager = qm
    try:
        qm.quests[CHAIN[-1]].status = QuestStatus.COMPLETED
        if not R.unlocked("gallery_zero", tm):
            bad.append("handing in The Breach Seal didn't open Gallery Zero")
    finally:
        QM._quest_manager = old
    return bad


if __name__ == "__main__":
    out = findings()
    for b in out:
        print("FAIL", b)
    print("gallery zero chain:", "OK" if not out else f"{len(out)} problems")
    sys.exit(1 if out else 0)
