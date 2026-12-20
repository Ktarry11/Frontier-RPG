"""Sharing a quest with your co-op group (Kyle's answers, claude/coop_design.md: "share a quest with the group", and
"NEVER punish group questing. Hard rule.").

The quest journal's Share button (on a quest you have) sends it to everyone in your group. Each friend's own game
checks it against its own quest log, since every player's world is their own: they mustn't already have it or have
finished it, they need its level, and anything that has to come before it has to be done. If they can take it, their
game opens its own quest offer screen on it, the same one a quest giver opens, as soon as they're back on the map
(not in the middle of a fight or a menu). They accept or decline there. Handing it in is as normal, at whoever the
quest says.

The sharer hears back from each friend: accepted, declined, or why they couldn't take it.

Quests that belong to one game alone aren't shared: a recruit's own quest, a callboard notice and a faction's daily.

Messages: q_share {qid, title}; q_res {qid, title, what: "accepted" | "declined" | a reason}.
"""
import time

OFFER_FOR = 120.0          # seconds a shared quest waits to be shown before it's dropped
SHARE_EVERY = 3.0          # one share of the same quest every few seconds

REASONS = {
    "have": "{who} already has that quest.",
    "done": "{who} has already finished it.",
    "level": "{who} needs to be level {level} for it.",
    "locked": "{who} hasn't done the quests that lead to it.",
    "unknown": "{who}'s game doesn't have that quest.",
    "private": "That quest can't be shared.",
}


def shareable(quest):
    """True for a quest of yours that can go to the group."""
    from world.quest import QuestStatus
    if quest is None or quest.status not in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN):
        return False
    return not (getattr(quest, "recruit", None) or getattr(quest, "callboard", None)
                or getattr(quest, "faction_daily", None))


def why_not(qm, quest_id, level):
    """None when this game's character can take the quest, else a REASONS key."""
    from world.quest import QuestStatus
    quest = qm.quests.get(quest_id)
    if quest is None:
        return "unknown"
    if getattr(quest, "recruit", None) or getattr(quest, "callboard", None) or getattr(quest, "faction_daily", None):
        return "private"
    if quest.status in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN):
        return "have"
    if quest.status != QuestStatus.NOT_STARTED:
        return "done"
    if not qm._is_unlocked(quest_id):
        return "locked"
    if level is not None and not qm.is_quest_available_to_player(quest, level):
        return "level"
    return None


class SharedQuestGiver:
    """Stand-in giver for a shared quest (giver id 'share:<quest id>'): the quest dialog opens on it as it opens on
    a quest-starter item (world/quest.ItemQuestGiver). Duck-types what QuestDialogScreen reads from an NPC."""

    def __init__(self, quest_id, sharer, quest=None):
        self.npc_id = "share:" + quest_id
        self.shared_by = sharer
        # headed with the quest giver's name, since the text is theirs; the dialog adds "Shared by" under it
        self.name = sharer
        try:
            from world.quest_locator import npc_place
            who = npc_place(getattr(quest, "giver_npc_id", None)).split(" (")[0]
            if who:
                self.name = who
        except Exception:                                    # noqa: BLE001
            pass
        self.greeting = f"{sharer} shared this quest with you."
        self.zone = None
        self.shared_quest_id = quest_id


class Shares:
    def __init__(self, session, groups=None):
        self.co = session
        self._groups = groups
        self.sm = None
        self.pending = []           # [(when, peer id, sharer name, quest id)] to show here, oldest first
        self.showing = None         # (peer id, quest id) while its offer is open
        self._sent = {}             # quest id -> when we last shared it
        self.note = None            # the last line for the journal to show
        session.handlers["q_share"] = self._on_share
        session.handlers["q_res"] = self._on_res

    def bind(self, sm):
        self.sm = sm

    @property
    def groups(self):
        if self._groups is None:
            from coop.group import get_groups
            return get_groups()
        return self._groups

    # ------------------------------------------------------------------ sending
    def can_share(self, quest):
        return shareable(quest) and bool(self.groups.mates())

    def share(self, quest):
        """Send a quest to the group. A line to show."""
        if not shareable(quest):
            return REASONS["private"]
        mates = self.groups.mates()
        if not mates:
            return "There's nobody in your group to share it with."
        now = time.monotonic()
        if now - self._sent.get(quest.quest_id, -99.0) < SHARE_EVERY:
            return f'You\'ve just shared "{quest.title}".'
        self._sent[quest.quest_id] = now
        for p in mates:
            self.co.send_to(p.id, {"t": "q_share", "qid": quest.quest_id, "title": quest.title[:80]})
        self.note = f'You shared "{quest.title}" with your group.'
        return self.note

    def _on_res(self, peer, msg):
        title = str(msg.get("title") or "that quest")[:80]
        what = str(msg.get("what") or "")
        if what == "accepted":
            text = f'{peer.name} accepted "{title}".'
        elif what == "declined":
            text = f'{peer.name} declined "{title}".'
        elif what in REASONS:
            text = REASONS[what].format(who=peer.name, level=int(msg.get("level") or 0))
        else:
            return
        self.note = text
        self.co._system(text)
        self.co.toasts.append((text, (150, 210, 255)))

    # ------------------------------------------------------------------ receiving
    #: whose quest log this game checks against (a test gives each of its games its own)
    qm = None

    def _qm(self):
        if self.qm is not None:
            return self.qm
        from world.quest_manager import get_quest_manager
        return get_quest_manager()

    def _level(self):
        return getattr(getattr(self.sm, "player", None), "level", None)

    def _on_share(self, peer, msg):
        if not self.groups.mine() or peer.id not in {p.id for p in self.groups.mates()}:
            return                                   # only from someone in our group
        qid = str(msg.get("qid") or "")[:120]
        qm = self._qm()
        quest = qm.quests.get(qid)
        title = quest.title if quest is not None else str(msg.get("title") or "that quest")[:80]
        why = why_not(qm, qid, self._level())
        if why is None and any(p[3] == qid for p in self.pending):
            return                                   # already waiting to be shown
        if why is not None:
            reply = {"t": "q_res", "qid": qid, "title": title, "what": why}
            if why == "level":
                reply["level"] = int(getattr(quest, "level_min", 0) or 0)
            self.co.send_to(peer.id, reply)
            return
        self.pending.append((time.monotonic(), peer.id, peer.name, qid))
        text = f'{peer.name} shared "{title}" with you.'
        self.co._system(text)

    def _answer(self, pid, qid, what):
        quest = self._qm().quests.get(qid)
        self.co.send_to(pid, {"t": "q_res", "qid": qid, "title": getattr(quest, "title", qid), "what": what})

    def tick(self):
        """Once a frame: show the next shared quest when we're back on the map, and say how the last one went."""
        sm = self.sm
        if sm is None:
            return
        from core.game_states import GameState
        if self.showing is not None:
            if sm.current_state == GameState.QUEST_DIALOG:
                return
            pid, qid = self.showing
            self.showing = None
            from world.quest import QuestStatus
            quest = self._qm().quests.get(qid)
            took = quest is not None and quest.status != QuestStatus.NOT_STARTED
            self._answer(pid, qid, "accepted" if took else "declined")
            return
        now = time.monotonic()
        self.pending = [p for p in self.pending if now - p[0] < OFFER_FOR]
        if not self.pending or sm.current_state != GameState.OVERWORLD or getattr(sm, "player", None) is None:
            return
        _when, pid, name, qid = self.pending.pop(0)
        if why_not(self._qm(), qid, self._level()) is not None:
            return                                   # taken some other way meanwhile
        self.showing = (pid, qid)
        sm.transition_to(GameState.QUEST_DIALOG,
                         current_quest_npc=SharedQuestGiver(qid, name, self._qm().quests.get(qid)))


_SHARES = None


def get_shares():
    global _SHARES
    from coop.session import get_session
    co = get_session()
    if _SHARES is None or _SHARES.co is not co:
        _SHARES = Shares(co)
    return _SHARES
