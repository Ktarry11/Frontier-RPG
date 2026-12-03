"""
QA for the world chains (data/quests/world_chains.json, built by tools/build_world_chains.py).

Plays every chain end to end on a fresh game, the way play does it: a gated opener isn't offered until its gate is
done, then it is; each step is offered at its giver only once the step before it is handed in; accepting a deliver
step puts the thing to deliver in the bag; objectives are filled the way play fills them (topics asked, fights won,
kills, spots reached, the bag carried); the turn-in NPC is the one who takes it; the last step pays a reward. It also
holds the file to the builder's own promises: every chain leaves the zone it starts in, every fight is in the fights
file, every new person stands in the world.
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


class _Party:
    def __init__(self, members):
        self.members = members
        self.bench = []
        self.copper = 0
        self.exp = 0

    def award_experience(self, n):
        self.exp += n

    def add_currency(self, n):
        self.copper += n


class _M:
    name = "Tester"
    recruit_id = None

    def __init__(self, level=60):
        self.level = level
        self.inventory = []
        self.inventory_capacity = 40

    def add_to_inventory(self, item):
        self.inventory.append(item)
        return True


def findings():
    import world.quest_manager as qmm
    saved = qmm._quest_manager
    try:
        return _play()
    finally:
        qmm._quest_manager = saved


def _play():
    bad = []
    data = json.loads((ROOT / "data/quests/world_chains.json").read_text(encoding="utf-8"))
    with contextlib.redirect_stdout(io.StringIO()):
        import world.quest_manager as qmm
        from world.quest import QuestStatus, ObjectiveType
        from world.quest_dialogue import get_topic
        from world.quest_fights import fights
        qmm._quest_manager = qmm.QuestManager()
        qm = qmm.get_quest_manager()
    amb = {r["npc_id"] for r in json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))["npcs"]}
    chains = {}
    for q in data["quests"]:
        chains.setdefault(q["world_chain"], []).append(q)
    for cid, chain in chains.items():
        zones = {q["zone"] for q in chain} | {o.get("zone") or o.get("target") for q in chain for o in q["objectives"]
                                              if o["type"] in ("kill", "explore")}
        if len(zones - {None}) < 2:
            bad.append(f"{cid}: never leaves its zone")
        if not chain[-1].get("unique_item_defs"):
            bad.append(f"{cid}: no reward at the end")
        first = qm.quests.get(chain[0]["quest_id"])
        if first is None:
            bad.append(f"{cid}: not loaded by the quest manager")
            continue
        gate = chain[0].get("requires_quests") or []
        if gate and first in qm.get_offerable_quests(first.giver_npc_id, 60):
            bad.append(f"{cid}: offered before its gate {gate}")
        for g in gate:
            qm.quests[g].status = QuestStatus.COMPLETED
        hero = _M()
        party = _Party([hero])
        for i, qd in enumerate(chain):
            qid = qd["quest_id"]
            q = qm.quests[qid]
            for npc in (qd["giver_npc_id"], qd["turn_in_npc_id"]):
                if npc not in amb and not npc.startswith("item:"):
                    if npc.startswith("wc_"):
                        bad.append(f"{qid}: {npc} isn't standing in the world")
            if i + 1 < len(chain) and qm.quests[chain[i + 1]["quest_id"]] in \
                    qm.get_offerable_quests(chain[i + 1]["giver_npc_id"], 60):
                bad.append(f"{chain[i + 1]['quest_id']}: offered before {qid} is done")
            if q not in qm.get_offerable_quests(q.giver_npc_id, 60):
                bad.append(f"{qid}: not offered at {q.giver_npc_id}")
                break
            with contextlib.redirect_stdout(io.StringIO()):
                ok = qm.accept_quest(qid, 60, hero)
            if not ok:
                bad.append(f"{qid}: couldn't be accepted")
                break
            for o in q.objectives:
                if o.objective_type == ObjectiveType.DIALOGUE:
                    for tid in o.topics:
                        if not get_topic(qid, tid):
                            bad.append(f"{qid}: topic {tid} has no text in game")
                        o.topics_asked.append(tid)
                elif o.objective_type == ObjectiveType.FIGHT:
                    if o.target not in fights():
                        bad.append(f"{qid}: fight {o.target} missing")
                    qm.record_fight_won(o.target)
                elif o.objective_type in (ObjectiveType.KILL, ObjectiveType.KILL_BOSS):
                    for _ in range(o.count):
                        qm.record_kill(o.target, o.zone, is_boss=o.objective_type == ObjectiveType.KILL_BOSS)
                elif o.objective_type == ObjectiveType.EXPLORE:
                    qm.record_position_reached(o.target, o.target_x, o.target_y)
                elif o.objective_type == ObjectiveType.DELIVER:
                    if not any(getattr(it, "item_id", None) == o.target for it in hero.inventory):
                        bad.append(f"{qid}: {o.target} wasn't put in the bag on accept")
            qm.refresh_gather_progress(hero)
            if not q.is_complete():
                bad.append(f"{qid}: objectives not complete after playing them")
                break
            q.status = QuestStatus.READY_TO_TURN_IN
            if q not in qm.get_turn_in_ready_quests(qd["turn_in_npc_id"]):
                bad.append(f"{qid}: {qd['turn_in_npc_id']} won't take it")
            with contextlib.redirect_stdout(io.StringIO()):
                ok = qm.turn_in_quest(qid, hero, party)
            if not ok:
                bad.append(f"{qid}: refused at turn-in ({qm.last_error})")
                break
            for o in qd["objectives"]:
                if o["type"] == "deliver" and any(getattr(it, "item_id", None) == o["target"] for it in hero.inventory):
                    bad.append(f"{qid}: {o['target']} still in the bag after the hand-in")
        if party.exp <= 0 or party.copper <= 0:
            bad.append(f"{cid}: the chain paid nothing")
    for fid, f in fights().items():
        if f.get("chain") and f["chain"] not in chains:
            bad.append(f"fight {fid}: belongs to a chain that isn't in the file")
    return bad


def main():
    bad = findings()
    if bad:
        print(f"FAILED ({len(bad)}):")
        for x in bad:
            print("  -", x)
        return 1
    print("world chains QA OK: every chain played end to end")
    return 0


if __name__ == "__main__":
    sys.exit(main())
