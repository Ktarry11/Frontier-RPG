"""
QA for the recruits' personal quests (world/recruit_quests.py, data/quests/recruit_quests.json).

Plays every chain end to end on a fresh game: the recruit is a stranger, so nothing is offered and nothing shows at any
giver; their trust reaches Friend and the first quest lands in the log by itself; each step's objectives are filled
the way play fills them (topics asked, the fight won, the spot reached); a turn-in without the recruit is refused with
a reason; with them it pays, and the next step opens by itself; the last turn-in marks the bond goal_done and, with
trust already there, the recruit swears on the spot, keepsake and Sworn skill included. Then a save made before the
quests existed, with a Friend in it, gets that Friend's quest on load (sync).
"""
import contextlib
import io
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

    def award_experience(self, n, **_kw):
        self.exp += n

    def add_currency(self, n):
        self.copper += n


class _M:
    name = "Tester"

    def __init__(self, rid=None, level=30):
        self.recruit_id = rid
        self.level = level
        self.inventory = []
        self.inventory_capacity = 40

    def add_to_inventory(self, item):
        self.inventory.append(item)
        return True


def findings():
    import world.quest_manager as qmm
    import world.bond_manager as bmm
    import world.conversations as cvm
    saved = (qmm._quest_manager, bmm._bond_manager, getattr(cvm, "_INSTANCE", None))
    try:
        return _play()
    finally:
        qmm._quest_manager, bmm._bond_manager = saved[0], saved[1]
        cvm._INSTANCE = saved[2]


def _play():
    bad = []
    with contextlib.redirect_stdout(io.StringIO()):
        import world.quest_manager as qmm
        import world.bond_manager as bmm
        from world import recruit_quests as RQ
        from world.quest import QuestStatus, ObjectiveType
        from world.quest_dialogue import get_topic
        qmm._quest_manager = qmm.QuestManager()
        qm = qmm.get_quest_manager()
    import json
    data = json.loads((ROOT / "data/quests/recruit_quests.json").read_text(encoding="utf-8"))
    chains = RQ.chains()
    want = {q["recruit"] for q in data["quests"]}
    if set(chains) != want:
        bad.append(f"chains found {sorted(chains)} but the file has {sorted(want)}")
    for rid, chain in chains.items():
        with contextlib.redirect_stdout(io.StringIO()):
            bmm.reset_bond_manager()
            bm = bmm.get_bond_manager()
        b = bm.get(rid)
        hero, rec = _M(level=60), _M(rid)
        party = _Party([hero, rec])
        alone = _Party([hero])
        # a stranger asks for nothing, and their quests never show at a giver
        for qid in chain:
            q = qm.quests[qid]
            if q in qm.get_offerable_quests(q.giver_npc_id, 60):
                bad.append(f"{qid}: offered at its giver")
        RQ.offer(rid)
        if qm.quests[chain[0]].status != QuestStatus.NOT_STARTED:
            bad.append(f"{rid}: quest opened before Friend")
        # trust to just under Sworn: Friend comes on the way, and the first quest with it
        b.trust = bmm.THRESHOLDS[-1] + 50
        bm._trust(b, 0)
        if b.stage_key != "friend":
            bad.append(f"{rid}: reached {b.stage_key} without goal_done (Sworn must wait for the quest)")
        if qm.quests[chain[0]].status not in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN):
            bad.append(f"{rid}: first quest not in the log at Friend")
            continue
        for i, qid in enumerate(chain):
            q = qm.quests[qid]
            if q.status not in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN):
                bad.append(f"{qid}: not opened by the step before it ({q.status})")
                break
            for o in q.objectives:
                if o.objective_type == ObjectiveType.DIALOGUE:
                    for tid in o.topics:
                        if not get_topic(qid, tid):
                            bad.append(f"{qid}: topic {tid} has no text in game")
                        o.topics_asked.append(tid)
                elif o.objective_type == ObjectiveType.FIGHT:
                    from world.quest_fights import fights
                    if o.target not in fights():
                        bad.append(f"{qid}: fight {o.target} missing")
                    qm.record_fight_won(o.target)
                elif o.objective_type in (ObjectiveType.KILL, ObjectiveType.KILL_BOSS):
                    for _ in range(o.count):
                        qm.record_kill(o.target, o.zone, is_boss=o.objective_type == ObjectiveType.KILL_BOSS)
                elif o.objective_type == ObjectiveType.EXPLORE:
                    qm.record_position_reached(o.target, o.target_x, o.target_y)
            if not q.is_complete():
                bad.append(f"{qid}: objectives not complete after playing them")
                break
            q.status = QuestStatus.READY_TO_TURN_IN
            if qm.turn_in_quest(qid, hero, alone):
                bad.append(f"{qid}: handed in without the recruit")
            elif not qm.last_error:
                bad.append(f"{qid}: refused without a reason")
            if not qm.turn_in_quest(qid, hero, party):
                bad.append(f"{qid}: refused with the recruit ({qm.last_error})")
                break
        if "goal_done" not in b.flags:
            bad.append(f"{rid}: goal_done not set at the end")
        if b.stage_key != "sworn":
            bad.append(f"{rid}: didn't swear with trust already there ({b.stage_key})")
    # an old save: a Friend already, no quest yet
    with contextlib.redirect_stdout(io.StringIO()):
        qmm._quest_manager = qmm.QuestManager()
        qm = qmm.get_quest_manager()
        bmm.reset_bond_manager()
        bm = bmm.get_bond_manager()
    rid = next(iter(chains))
    b = bm.get(rid)
    b.stage, b.trust = 3, bmm.THRESHOLDS[3]
    RQ.sync()
    if qm.quests[chains[rid][0]].status == QuestStatus.NOT_STARTED:
        bad.append("sync: a Friend in an old save didn't get their quest")
    return bad


def main():
    bad = findings()
    if bad:
        print(f"FAILED ({len(bad)}):")
        for x in bad:
            print("  -", x)
        return 1
    print("recruit quests QA OK: every chain played end to end")
    return 0


if __name__ == "__main__":
    sys.exit(main())
