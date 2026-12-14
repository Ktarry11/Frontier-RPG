#!/usr/bin/env python3
"""The Underforge's unlock chain, played through (tools/build_underforge_quests.py).

    PYTHONPATH=. python3 tools/qa_underforge_chain.py

  * the chain opens only once Aurelion's Council Hall has heard the ground (auq_a_voice_in_the_hall)
  * every giver is a real NPC in the town the quest says, every turn-in a real NPC, and no giver carries more than four
    quests in the whole game
  * every handed-over item is granted when its quest is taken; every fetch item drops from the creature named for it;
    every kill target is an endgame creature (54 or more: the sky's top zones and dungeons), on the map the objective
    names
  * the chain opens in order: 1 to 5 one at a time, 6 once the note's delivered, and 7 only once 5 AND 6 are done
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

from tools.qa_sunless_call_chain import _maps_of  # noqa: E402

FIRST_NEEDS = "auq_a_voice_in_the_hall"
ORDER = ["uf_the_light_under_the_seal", "uf_hammers_under_the_stone", "uf_a_record_cut_out", "uf_the_censors_pages",
         "uf_the_gate_rune", "uf_ash_for_the_storm", "uf_the_seal_of_the_first_house"]
NEEDS = {"uf_the_light_under_the_seal": [FIRST_NEEDS],
         "uf_hammers_under_the_stone": ["uf_the_light_under_the_seal"],
         "uf_a_record_cut_out": ["uf_hammers_under_the_stone"],
         "uf_the_censors_pages": ["uf_a_record_cut_out"],
         "uf_the_gate_rune": ["uf_the_censors_pages"],
         "uf_ash_for_the_storm": ["uf_a_record_cut_out"],
         "uf_the_seal_of_the_first_house": ["uf_the_gate_rune", "uf_ash_for_the_storm"]}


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
    icons = json.loads((ROOT / "data/items/quest_item_icons.json").read_text(encoding="utf-8"))["icons"]
    if R.get("underforge").get("unlock_quest") != ORDER[-1]:
        bad.append("raids.json's unlock_quest isn't the chain's last quest")
    givers = Counter(q.giver_npc_id for q in qm.quests.values() if q.giver_npc_id)
    raw = {q["quest_id"]: q for q in json.loads((ROOT / "data/quests/underforge.json").read_text(encoding="utf-8"))
           ["quests"]}
    for qid in ORDER:
        q = qm.quests.get(qid)
        if q is None:
            bad.append(f"{qid} isn't loaded")
            continue
        if q.giver_npc_id not in npcs:
            bad.append(f"{qid}: {q.giver_npc_id} isn't an NPC")
        elif zone_key(npcs[q.giver_npc_id].get("zone", "")) != zone_key(q.zone):
            bad.append(f"{qid}: {q.giver_npc_id} stands in {npcs[q.giver_npc_id].get('zone')}, not {q.zone}")
        tin = getattr(q, "turn_in_npc_id", None)
        if tin and tin not in npcs:
            bad.append(f"{qid}: turn-in {tin} isn't an NPC")
        if givers[q.giver_npc_id] > 4:
            bad.append(f"{qid}: {q.giver_npc_id} gives {givers[q.giver_npc_id]} quests (four at most)")
        granted = {g["item_id"] for g in (raw[qid].get("grant_items") or {}).get("on_accept", [])}
        for o in q.objectives:
            kind = getattr(o.objective_type, "value", o.objective_type)
            if kind == "deliver" and o.target not in granted:
                bad.append(f"{qid}: {o.target} is to be delivered but isn't handed over")
            if kind in ("deliver", "fetch") and o.target not in icons:
                bad.append(f"{qid}: {o.target} has no icon")
            if kind == "fetch" and o.target not in dropped_by:
                bad.append(f"{qid}: nothing drops {o.target}")
            if kind in ("kill", "kill_boss"):
                c = cm.creatures.get(o.target)
                if not c or (c.get("level_range") or [0])[-1] < 54:
                    bad.append(f"{qid}: {o.target} isn't an endgame creature")
                maps = {zone_key(m) for m in _maps_of(o.target)}
                if o.zone and zone_key(o.zone) not in maps:
                    bad.append(f"{qid}: {o.target} isn't in {o.zone} (it's in {sorted(maps)})")
        for iid in granted:
            if iid not in icons:
                bad.append(f"{qid}: {iid} has no icon")
    for o in ORDER:
        if qm._is_unlocked(o):
            bad.append(f"{o} is offered before {NEEDS[o]}")
    tm = TravelManager()
    if R.unlocked("underforge", tm):
        bad.append("the Underforge is open before the chain")
    done = set()
    qm.quests[FIRST_NEEDS].status = QuestStatus.COMPLETED
    done.add(FIRST_NEEDS)
    if not qm._is_unlocked(ORDER[0]):
        bad.append("the chain isn't offered once Aurelion's Council Hall has heard the ground")
    for qid in ORDER[:-1]:
        qm.quests[qid].status = QuestStatus.COMPLETED
        done.add(qid)
        for other in ORDER[1:]:
            if other in done:
                continue
            want = all(n in done for n in NEEDS[other])
            if qm._is_unlocked(other) != want:
                bad.append(f"{other} is {'offered' if not want else 'not offered'} with {sorted(done)} done")
    if R.unlocked("underforge", tm):
        bad.append("the Underforge opened before the last quest was handed in")
    import world.quest_manager as QM
    old = QM._quest_manager
    QM._quest_manager = qm
    try:
        qm.quests[ORDER[-1]].status = QuestStatus.COMPLETED
        if not R.unlocked("underforge", tm):
            bad.append("handing in the last quest didn't open the Underforge")
    finally:
        QM._quest_manager = old
    return bad


if __name__ == "__main__":
    out = findings()
    for b in out:
        print("FAIL", b)
    print("underforge chain:", "OK" if not out else f"{len(out)} problems")
    sys.exit(1 if out else 0)
