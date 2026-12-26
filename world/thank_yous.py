"""A letter afterwards from somebody you helped, with a little something in it.

Kyle, 25 Dec 2026: "Some quests you complete for people might send you gifts afterwards etc. But mostly recruits who you befriend might send you
more stuff." So there are only a few (data/quests/thank_yous.json), a day or two after the quest, and what's in them is what that person would
have to give: a meal, a bottle, a jar of something. They say how it turned out. Nobody asks for anything.

    {"quest_id", "sender", "subject", "body", "gift": [consumable id, how many], "hours": market hours after you've finished}

A game that's already going doesn't get letters for things it did long ago. The mailbox remembers who's written (Mailbox.friends["thanks"]).
"""
import json
from pathlib import Path

TABLE = Path(__file__).resolve().parent.parent / "data" / "quests" / "thank_yous.json"
_ROWS = None


def rows():
    global _ROWS
    if _ROWS is None:
        try:
            _ROWS = json.loads(TABLE.read_text(encoding="utf-8")).get("letters", [])
        except (OSError, ValueError):
            _ROWS = []
    return _ROWS


def letter_for(row, now):
    from entities.consumable_manager import get_consumable_manager
    from world.mail import Letter
    from world.market import goods as G
    cid, n = row["gift"]
    return Letter(row["sender"], row["subject"], body=row["body"], goods=[G.pack(get_consumable_manager().get_consumable(cid, n))], kind="parcel",
                  sent_at=now, arrives_at=now, sender_kind="npc")


def process(now, party, mailbox, qm=None):
    """Post the letters that have come due. Returns the quest ids they were for."""
    from world.quest import QuestStatus
    if qm is None:
        from world.quest_manager import get_quest_manager
        qm = get_quest_manager()
    if mailbox is None or qm is None:
        return []
    done = {r["quest_id"] for r in rows() if getattr(qm.quests.get(r["quest_id"]), "status", None) == QuestStatus.COMPLETED}
    st = mailbox.friends.get("thanks")
    if st is None:                                  # {quest id: when it's to arrive, or None once it has}
        mailbox.friends["thanks"] = {q: None for q in done}
        return []
    posted = []
    for r in rows():
        q = r["quest_id"]
        if q not in done:
            continue
        if q not in st:
            st[q] = float(now) + float(r.get("hours", 24))
        elif st[q] is not None and now >= st[q]:
            mailbox.deliver(letter_for(r, float(now)))
            st[q] = None
            posted.append(q)
    return posted
