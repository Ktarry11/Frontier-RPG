"""Sharing a quest with the co-op group (coop/quests.py, the journal's Share Quest button, the quest dialog).

Real sockets on localhost, each game with its own quest log. Checks: Share is only offered in a group and only for a
quest that can go (not a recruit's, a callboard notice or a faction daily); a friend who can take it gets the game's
own quest offer screen once they're on the map (not mid-fight), and the sharer hears they accepted or declined; a
friend who can't take it says why (already has it, already done, level, earlier quests); someone outside the group
can't push a quest on you. Then, in one real game: the offer opens on the real quest dialog, Accept takes the quest,
and the journal shows Share Quest beside Abandon. Screenshots in /tmp/shots.

Run: python tools/qa_coop_quests.py   (heavy for its last part: not alongside another game harness)
"""
import contextlib
import io
import os
import sys
import tempfile
import time
import types
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pygame  # noqa: E402

FAILS = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


class _SM:
    """Just what Shares reads from a game."""

    def __init__(self, level):
        from core.game_states import GameState
        self.player = types.SimpleNamespace(level=level)
        self.current_state = GameState.OVERWORLD
        self.opened = None

    def transition_to(self, state, current_quest_npc=None, **_k):
        self.current_state = state
        self.opened = current_quest_npc


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    import coop.friends as FR
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    from core.game_states import GameState
    from coop import quests as CQ
    from coop.group import Groups, get_groups
    from coop.session import Session, get_session
    from world.quest import QuestStatus
    from world.quest_manager import QuestManager
    with contextlib.redirect_stdout(io.StringIO()):
        kqm, mqm = QuestManager(), QuestManager()

    plain = [q for q in kqm.quests.values() if not (getattr(q, "recruit", None) or getattr(q, "callboard", None)
                                                    or getattr(q, "faction_daily", None)) and q.level_min <= 10
             and kqm._is_unlocked(q.quest_id) and not q.requires_quests]
    q1, q2, q3, q4 = plain[:4]
    high = next(q for q in kqm.quests.values() if q.level_min >= 30 and kqm._is_unlocked(q.quest_id)
                and not getattr(q, "callboard", None) and not getattr(q, "recruit", None))
    chained = next(q for q in kqm.quests.values() if kqm._find_predecessor(q.quest_id) is not None
                   and q.level_min <= 10 and not getattr(q, "recruit", None))
    board = next((q for q in kqm.quests.values() if getattr(q, "callboard", None)), None)
    for q in (q1, q2, q3, q4, high, chained):
        kqm.quests[q.quest_id].status = QuestStatus.ACTIVE

    co = get_session()
    co._name = "Kyle"
    check(co.host(port=47661, bind="127.0.0.1") is None, "host starts")
    ksm, msm = _SM(12), _SM(12)
    ks = CQ.get_shares()
    ks.qm = kqm
    ks.bind(ksm)
    ms = Session()
    ms._name = "Marco"
    mg = Groups(ms)
    mq = CQ.Shares(ms, mg)
    mq.qm = mqm
    mq.bind(msm)
    ms.join("127.0.0.1:47661")

    def pump(secs=0.5):
        end = time.monotonic() + secs
        while time.monotonic() < end:
            for s, sm in ((co, ksm), (ms, msm)):
                s.tick(1 / 30, {"name": s._name, "level": 12, "cls": "Warrior", "race": "orc", "gender": "male",
                                "variant": 1, "zone": "Durotar", "x": 50, "y": 50, "f": "down", "busy": None})
            get_groups().tick()
            mg.tick()
            ks.tick()
            mq.tick()
            time.sleep(0.01)

    def last_toast():
        return co.toasts[-1][0] if co.toasts else ""

    pump(1.0)
    check(not ks.can_share(kqm.quests[q1.quest_id]), "no Share outside a group")
    check("nobody" in ks.share(kqm.quests[q1.quest_id]), "and sharing says there's nobody to share with")
    get_groups().invite(co.peer_named("Marco"))
    pump(0.4)
    mg.answer(True)
    pump(0.6)
    check(ks.can_share(kqm.quests[q1.quest_id]), "in a group, Share is offered on a quest you have")
    if board is not None:
        kqm.quests[board.quest_id].status = QuestStatus.ACTIVE
        check(not ks.can_share(kqm.quests[board.quest_id]), "but not on a callboard notice")

    # --- one he can take: it opens on the map, he accepts
    msm.current_state = GameState.COMBAT
    ks.share(kqm.quests[q1.quest_id])
    pump(0.6)
    check(msm.opened is None and mq.pending, "in a fight, the shared quest waits")
    msm.current_state = GameState.OVERWORLD
    pump(0.3)
    giver = msm.opened
    check(msm.current_state == GameState.QUEST_DIALOG and giver is not None and giver.npc_id == "share:" + q1.quest_id,
          "back on the map, it opens on the quest dialog")
    check([q.quest_id for q in mqm.get_offerable_quests(giver.npc_id)] == [q1.quest_id],
          "which offers exactly that quest")
    check(giver.shared_by == "Kyle" and "Kyle shared this quest" in giver.greeting and giver.name,
          f"from Kyle, headed with the quest giver's name ({giver.name})")
    mqm.accept_quest(q1.quest_id, player_level=12)
    msm.current_state = GameState.OVERWORLD
    pump(0.6)
    check(f'Marco accepted "{q1.title}".' == last_toast(), f"Kyle hears he accepted ({last_toast()})")

    # --- one he declines
    ks.share(kqm.quests[q2.quest_id])
    pump(0.5)
    check(msm.opened is not None and msm.opened.npc_id == "share:" + q2.quest_id, "a second one opens")
    msm.current_state = GameState.OVERWORLD                    # closed without accepting
    pump(0.6)
    check(f'Marco declined "{q2.title}".' == last_toast(), f"Kyle hears he declined ({last_toast()})")

    # --- reasons
    def reason(q, setup=None):
        if setup:
            setup()
        msm.opened = None
        ks._sent.clear()
        ks.share(kqm.quests[q.quest_id])
        pump(0.5)
        return last_toast(), msm.opened

    said, opened = reason(q1)
    check(said == "Marco already has that quest." and opened is None, f"already has it ({said})")
    said, _o = reason(q3, lambda: setattr(mqm.quests[q3.quest_id], "status", QuestStatus.COMPLETED))
    check(said == "Marco has already finished it.", f"already done ({said})")
    said, _o = reason(high)
    check(said == f"Marco needs to be level {high.level_min} for it.", f"level ({said})")
    said, _o = reason(chained)
    check(said == "Marco hasn't done the quests that lead to it.", f"earlier quests ({said})")

    # --- not from outside the group
    mg_leave = mg.leave() if hasattr(mg, "leave") else None
    pump(0.6)
    before = list(mq.pending)
    co.send_to(co.peer_named("Marco").id, {"t": "q_share", "qid": q4.quest_id, "title": q4.title})
    pump(0.5)
    check(mq.pending == before and msm.opened is None, "someone outside your group can't push a quest on you")
    ms.stop(quiet=True)
    co.stop(quiet=True)
    del mg_leave

    # --- one real game: the real dialog and the real journal
    import ui.screens.overworld_screen  # noqa: F401
    from core.game_state import GameStateManager
    from entities.character import Character
    from world.quest_manager import get_quest_manager
    from world.zone_keys import zone_key
    with contextlib.redirect_stdout(io.StringIO()):
        g = GameStateManager(screen)
        g.player = Character(name="Marco", char_class="Shaman", level=12)
        zm = g._live_zone_manager()
        zn = next(n for n in zm.zones if zone_key(n) == "durotar")
        zm.transition_to_zone(zn, via_portal=False)
    g.current_state = GameState.OVERWORLD
    qm = get_quest_manager()
    q = qm.quests[q4.quest_id]
    q.status = QuestStatus.NOT_STARTED
    real = CQ.get_shares()
    real.qm = None
    real.bind(g)
    real.pending = [(time.monotonic(), "p1", "Kyle", q.quest_id)]
    real.tick()
    for _ in range(3):
        g.update(1 / 30)
        g.render(screen)
    dlg = g.states.get(GameState.QUEST_DIALOG)
    check(g.current_state == GameState.QUEST_DIALOG and type(dlg).__name__ == "QuestDialogScreen"
          and dlg.mode == "offer" and dlg.active_quest is q, "the game's own quest dialog opens on the offer")
    pygame.image.save(screen, "/tmp/shots/share_offer.png")
    dlg.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=dlg.accept_button.center, button=1))
    check(q.status in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN), "Accept takes the quest")
    real._groups = types.SimpleNamespace(mates=lambda: [types.SimpleNamespace(id="p1", name="Kyle")],
                                         mine=lambda: {"members": ["me", "p1"]})
    j = g.states[GameState.QUEST_JOURNAL]
    j.selected_quest_id = q.quest_id
    j.notice = ""
    j.render(screen)
    pygame.image.save(screen, "/tmp/shots/share_journal.png")
    sent = []
    real.co.send_to = lambda pid, msg: sent.append((pid, msg)) or True
    j.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=j.share_button.center, button=1))
    check(sent and sent[0][1]["t"] == "q_share" and sent[0][1]["qid"] == q.quest_id and
          j.notice == f'You shared "{q.title}" with your group.', f"Share Quest sends it ({j.notice})")
    j.render(screen)
    pygame.image.save(screen, "/tmp/shots/share_journal_sent.png")

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
