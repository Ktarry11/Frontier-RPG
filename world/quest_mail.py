"""Quests that start by mail.

Kyle, 9 Dec 2026: "We can have quests starting via mail, thats one thing we didnt do yet." The mailbox already carries
items (world/mail.py) and a quest-starter item already opens its quest from the bags (right-click, the same as a drop
starter), so a mail starter is just a letter with the starter item in it, posted once when its moment comes.

THE TABLE. data/quests/mail_starters.json, a list of:

    {"id":        "pearlwatch_invite",               unique, and the key the save remembers it by
     "quest_id":  "pw_the_uncharted_east",            the quest the item starts
     "trigger":   {"level": 60}                       or {"quest_done": "<quest id>"} or {"heroic": 1} or {"prestige": 2}, or any together (all must hold)
     "sender":    "Captain Fizzle Brightwake",        who it's from
     "subject":   "Work for somebody who can swim",
     "body":      "...",                              the letter itself, in the sender's voice
     "item":      {"id": "pw_salvage_contract", "name": "A Salvage Contract", "description": "...", "icon": "qi_letter"},
     "unless_quest": "<quest id>", "body_unless": "...",   the letter for somebody who's never done that quest (optional)
     "delay_hours": 0}                                market hours after the trigger before it arrives (optional)

ONCE ONLY. A letter is posted the first time its trigger holds and the quest hasn't been taken, finished or
abandoned for good, and the mailbox remembers it (Mailbox.sent_starters, saved with the party). Losing the item is
the same as losing a dropped starter: the destroy dialog warns that it starts a quest.

WHEN. The market clock works through the post every hour of play and on every event (world/market/market.py), and
this runs beside the recruits' letters there, so a letter arrives within the hour of the trigger and waits in the
mailbox until you next visit one.
"""
import json
import logging
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLE = ROOT / "data" / "quests" / "mail_starters.json"

_ROWS = None


def rows():
    global _ROWS
    if _ROWS is None:
        try:
            raw = json.loads(TABLE.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            raw = {}
        _ROWS = list(raw.get("starters", []))
    return _ROWS


def _player(party):
    return getattr(party, "player", None) or (getattr(party, "members", None) or [None])[0]


def _quest_manager():
    try:
        from world.quest_manager import get_quest_manager
        return get_quest_manager()
    except Exception:              # noqa: BLE001
        return None


def due(row, party, qm):
    """True when this letter should be posted now (its trigger holds and its quest is still waiting to be taken)."""
    from world.quest import QuestStatus
    q = qm.quests.get(row["quest_id"]) if qm else None
    if q is None or q.status != QuestStatus.NOT_STARTED:
        return False
    trig = row.get("trigger") or {}
    who = _player(party)
    if "level" in trig and int(getattr(who, "level", 0) or 0) < int(trig["level"]):
        return False
    if "prestige" in trig and int(getattr(who, "prestige_level", 0) or 0) < int(trig["prestige"]):
        return False
    if "heroic" in trig:                                  # that many different dungeons cleared on heroic (Atlas's letter)
        from world.constellation import clears
        if clears()["heroic"] < int(trig["heroic"]) or int(getattr(who, "level", 0) or 0) < 60:
            return False
    if "quest_done" in trig:
        other = qm.quests.get(trig["quest_done"])
        if other is None or other.status != QuestStatus.COMPLETED:
            return False
    return True


def letter_for(row, now):
    """The Letter, with the starter item packed in it as a good."""
    from entities.loot_item import LootItem
    from world.mail import Letter
    from world.market import goods as G
    it = row["item"]
    item = LootItem(it["id"], it["name"], category="quest", description=it.get("description", ""),
                    icon_id=it.get("icon"), starts_quest_id=row["quest_id"])
    arrives = now + float(row.get("delay_hours", 0) or 0)
    body = row.get("body", "")
    if row.get("unless_quest"):                               # somebody that you may have met already, or may not have (Asher)
        qm = _quest_manager()
        met = row["unless_quest"] if isinstance(row["unless_quest"], list) else [row["unless_quest"]]
        if not any(q.ever_done for q in (qm.quests.get(i) for i in met) if q is not None and qm):
            body = row.get("body_unless") or body
    return Letter(row["sender"], row["subject"], body=body, goods=[G.pack(item)], kind="parcel",
                  sent_at=now, arrives_at=arrives, sender_kind="npc")


def process(now, party, mailbox, qm=None):
    """Post every mail starter that has come due. Returns the ids posted (for the QA and the log)."""
    qm = qm or _quest_manager()
    if qm is None or mailbox is None or party is None:
        return []
    sent = mailbox.sent_starters
    posted = []
    for row in rows():
        if row["id"] in sent:
            continue
        try:
            if not due(row, party, qm):
                continue
            mailbox.deliver(letter_for(row, now))
        except Exception as e:     # a letter must never stop the clock
            logging.getLogger(__name__).warning("mail starter %s: %s", row.get("id"), e)
            continue
        sent.add(row["id"])
        posted.append(row["id"])
    return posted
