"""Recruits' personal quests: the thing each of them is after, played as a short chain, and the way to Sworn.

Kyle, 2 Dec 2026: "recruit quests. We have their dreams and goals....let's do actual quests to unlock sworn". Each
profile (claude/recruit_profile_<name>.md) already says what the recruit is after, how the quest goes and how it ends;
these are those quests, written to the quest standard (tools/recruit_quests_content.py, built by
tools/build_recruit_quests.py into data/quests/recruit_quests.json).

How it plays (world/bond_manager.py already holds Sworn back until the flag goal_done is set):
  * the chain opens when the recruit becomes a Friend: its first quest is handed to you then and there, and the
    party log says they've asked you for something (on_stage below; sync() catches saves already past Friend);
  * every quest in a recruit's chain wants that recruit with you to hand it in ("with_recruit"), because it's theirs;
  * the last quest's turn-in marks the bond goal_done ("completes_bond"), and if their trust is already there they
    swear on the spot. If not, they swear when it gets there.
Nothing else changes: no recruit's quest is ever offered to someone who hasn't earned their friendship, and nobody can
take a recruit's quest for them.
"""

import json
from pathlib import Path

FRIEND = "friend"
_PATH = Path(__file__).resolve().parent.parent / "data" / "quests" / "recruit_quests.json"
_WORDS = None


def words(rid):
    """{"ask", "after", "lines": {qid: line}}: what the recruit says as their quest opens, at each step, and at the end."""
    global _WORDS
    if _WORDS is None:
        try:
            _WORDS = json.loads(_PATH.read_text(encoding="utf-8")).get("recruits") or {}
        except (OSError, ValueError):
            _WORDS = {}
    return _WORDS.get(rid) or {}


def _say(rid, text):
    if not text:
        return
    try:
        from world.bond_manager import get_bond_manager
        get_bond_manager().say(rid, text, hold=9.0)
    except Exception:
        pass


def chains():
    """{rid: [quest ids in order]} from the loaded quests."""
    from world.quest_manager import get_quest_manager
    qm = get_quest_manager()
    out = {}
    for qid, q in qm.quests.items():
        rid = getattr(q, "recruit", None)
        if rid and getattr(q, "recruit_first", False):
            chain, cur = [], q
            while cur is not None and cur.quest_id not in chain:
                chain.append(cur.quest_id)
                cur = qm.quests.get(cur.next_quest_id) if cur.next_quest_id else None
            out[rid] = chain
    return out


def _stage_ok(rid):
    from world.bond_manager import get_bond_manager, STAGES
    b = get_bond_manager().get(rid)
    return b is not None and b.stage >= STAGES.index(FRIEND)


def offer(rid, log=True):
    """Hand the recruit's first quest to the player if they've earned it and haven't had it yet."""
    if not _stage_ok(rid):
        return False
    from world.quest_manager import get_quest_manager
    from world.quest import QuestStatus
    qm = get_quest_manager()
    chain = chains().get(rid)
    if not chain:
        return False
    first = qm.quests.get(chain[0])
    if first is None or first.status != QuestStatus.NOT_STARTED:
        return False
    if not qm.accept_quest(first.quest_id):
        return False
    if log:
        from world.bond_manager import get_bond_manager
        bm = get_bond_manager()
        _say(rid, words(rid).get("ask"))
        bm.log.append((rid, f"[{bm.name_of(rid)} has asked you for something. It's in your quest log: "
                            f"{first.title}.]"))
        if getattr(bm, "notifier", None):
            try:
                bm.notifier(f"{bm.name_of(rid)} has asked you for something: {first.title}")
            except Exception:
                pass
    return True


def on_stage(rid, stage):
    if stage == FRIEND:
        offer(rid)
    elif stage == "sworn":
        from world.bond_manager import get_bond_manager
        b = get_bond_manager().get(rid)
        if b is not None and "goal_done" in b.flags:
            _say(rid, words(rid).get("after"))


def sync():
    """Saves made before these quests existed: anyone already a Friend gets their quest now."""
    for rid in chains():
        offer(rid, log=False)


def advance(quest):
    """A recruit's quest handed in: the next one in their chain goes straight into the log, since it's theirs."""
    if not quest.next_quest_id:
        return
    from world.quest_manager import get_quest_manager
    qm = get_quest_manager()
    nxt = qm.quests.get(quest.next_quest_id)
    from world.quest import QuestStatus
    if nxt is not None and nxt.status == QuestStatus.NOT_STARTED:
        if qm.accept_quest(nxt.quest_id):
            _say(quest.recruit, (words(quest.recruit).get("lines") or {}).get(nxt.quest_id))


def with_party(quest, party):
    """True when the recruit whose quest this is stands in the party (or the quest isn't anybody's)."""
    rid = getattr(quest, "with_recruit", None)
    if not rid:
        return True
    return any(getattr(m, "recruit_id", None) == rid for m in getattr(party, "members", []) or [])


def complete(rid):
    """The chain's last turn-in: the goal's done, and they swear if their trust is already there."""
    from world.bond_manager import get_bond_manager
    bm = get_bond_manager()
    b = bm.get(rid)
    if b is None:
        return
    if "goal_done" not in b.flags:
        b.flags.append("goal_done")
    bm._trust(b, 0)
