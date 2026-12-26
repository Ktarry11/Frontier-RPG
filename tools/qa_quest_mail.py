#!/usr/bin/env python3
"""Plays the quests-by-mail system end to end (world/quest_mail.py).

    PYTHONPATH=. python3 tools/qa_quest_mail.py

Checks the live table (data/quests/mail_starters.json): ids unique, every quest real, every item named, every trigger
one the code understands, and no starter item id shared with another item. Then plays a made-up row against a real,
ungated quest the same way the game does: nothing is posted before the trigger holds; at the trigger the letter
arrives with the starter item in it; it's never posted twice, not even after the mailbox goes through a save; the item
comes out of the letter still knowing which quest it starts; a quest already taken gets no letter; and a quest_done
trigger waits for its quest.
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

TRIGGERS = {"level", "quest_done", "heroic", "prestige"}


class _Hero:
    name = "Tester"

    def __init__(self, level):
        self.level = level
        self.inventory = []
        self.inventory_capacity = 40

    def add_to_inventory(self, item):
        self.inventory.append(item)
        return True


class _Party:
    def __init__(self, hero):
        self.player = hero
        self.members = [hero]
        self.bench = []


def _table_findings(qm):
    bad = []
    from world import quest_mail
    seen = set()
    item_ids = set()
    for f in (ROOT / "data/quests").glob("*.json"):
        if f.name == "mail_starters.json":
            continue
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for q in (d.get("quests", []) if isinstance(d, dict) else []):
            for it in (q.get("unique_item_defs") or []) if isinstance(q, dict) else []:
                if isinstance(it, dict) and it.get("item_id"):
                    item_ids.add(it["item_id"])
    for row in quest_mail.rows():
        rid = row.get("id")
        if not rid or rid in seen:
            bad.append(f"mail starter id {rid!r} missing or used twice")
        seen.add(rid)
        if row.get("quest_id") not in qm.quests:
            bad.append(f"{rid}: no quest {row.get('quest_id')}")
        trig = row.get("trigger") or {}
        if not trig or set(trig) - TRIGGERS:
            bad.append(f"{rid}: trigger {trig} isn't one of {sorted(TRIGGERS)}")
        if "quest_done" in trig and trig["quest_done"] not in qm.quests:
            bad.append(f"{rid}: waits on a quest that doesn't exist, {trig['quest_done']}")
        it = row.get("item") or {}
        if not it.get("id") or not it.get("name"):
            bad.append(f"{rid}: the starter item needs an id and a name")
        elif it["id"] in item_ids:
            bad.append(f"{rid}: starter item {it['id']} is already another quest's item")
        for k in ("sender", "subject", "body"):
            if not (row.get(k) or "").strip():
                bad.append(f"{rid}: the letter has no {k}")
    return bad


def _play_findings(qm):
    bad = []
    from world import quest_mail
    from world.mail import Mailbox
    from world.quest import QuestStatus
    # a real quest nobody has to unlock, to stand in for a mail-started one
    target = next(q for q in qm.quests.values()
                  if q.status == QuestStatus.NOT_STARTED and not getattr(q, "requires_quests", None)
                  and not getattr(q, "prerequisite_quest_id", None))
    gate = next(q for q in qm.quests.values() if q is not target and q.status == QuestStatus.NOT_STARTED)
    row = {"id": "qa_test_letter", "quest_id": target.quest_id, "trigger": {"level": 60},
           "sender": "A Tester", "subject": "A test", "body": "This is a test letter.",
           "item": {"id": "qa_test_starter", "name": "A Test Starter", "description": "It starts a quest."}}
    saved = quest_mail._ROWS
    try:
        quest_mail._ROWS = [row]
        hero = _Hero(59)
        party = _Party(hero)
        box = Mailbox()
        if quest_mail.process(0.0, party, box, qm):
            bad.append("a level-60 letter was posted at 59")
        hero.level = 60
        if quest_mail.process(1.0, party, box, qm) != ["qa_test_letter"]:
            bad.append("the letter wasn't posted when the trigger held")
        if len(box.letters) != 1 or not box.letters[0].goods:
            bad.append("the letter didn't arrive with its starter item")
        if quest_mail.process(2.0, party, box, qm):
            bad.append("the same letter was posted twice")
        box2 = Mailbox.from_dict(json.loads(json.dumps(box.to_dict())))
        if quest_mail.process(3.0, party, box2, qm):
            bad.append("after a save the letter was posted again")
        ok, _msg = box.take_good(box.letters[0], 0, hero)
        got = [i for i in hero.inventory if getattr(i, "item_id", None) == "qa_test_starter"]
        if not ok or not got or getattr(got[0], "starts_quest_id", None) != target.quest_id:
            bad.append("the item out of the letter doesn't start its quest")
        # a quest already taken gets no letter
        target.status = QuestStatus.ACTIVE
        if quest_mail.process(4.0, party, Mailbox(), qm):
            bad.append("a letter came for a quest already taken")
        target.status = QuestStatus.NOT_STARTED
        # a quest_done trigger waits for its quest
        quest_mail._ROWS = [dict(row, id="qa_test_after", trigger={"quest_done": gate.quest_id})]
        if quest_mail.process(5.0, party, Mailbox(), qm):
            bad.append("a quest_done letter came before its quest was done")
        gate.status = QuestStatus.COMPLETED
        if not quest_mail.process(6.0, party, Mailbox(), qm):
            bad.append("a quest_done letter didn't come once its quest was done")
        gate.status = QuestStatus.NOT_STARTED
    finally:
        quest_mail._ROWS = saved
    return bad


def findings():
    import world.quest_manager as qmm
    saved = qmm._quest_manager
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            qmm._quest_manager = qmm.QuestManager()
            qm = qmm.get_quest_manager()
        return _table_findings(qm) + _play_findings(qm)
    finally:
        qmm._quest_manager = saved


def main():
    bad = findings()
    if bad:
        print(f"FAILED ({len(bad)}):")
        for b in bad:
            print("  -", b)
        return 1
    print("quest mail QA OK: letters post once, at their trigger, and their items start their quests")
    return 0


if __name__ == "__main__":
    sys.exit(main())
