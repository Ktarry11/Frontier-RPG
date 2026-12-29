#!/usr/bin/env python3
"""At the level cap a quest's experience is paid in gold (Kyle, 29 Dec 2026). Turns real quests in with real parties and counts the money.

    PYTHONPATH=. python3 tools/qa_exp_to_gold.py
"""
import contextlib
import io
import os
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


class _M:
    def __init__(self, level):
        self.level, self.inventory, self.inventory_capacity, self.name, self.recruit_id = level, [], 60, "Tester", None

    def add_to_inventory(self, item):
        self.inventory.append(item)
        return True


class _P:
    def __init__(self, *levels):
        self.members, self.bench, self.copper, self.exp = [_M(n) for n in levels], [], 0, 0

    def award_experience(self, n, **_kw):
        self.exp += n
        return []

    def add_currency(self, n):
        self.copper += n


def main():
    with contextlib.redirect_stdout(io.StringIO()):
        from combat.difficulty import COPPER_PER_EXP
        from world.quest_manager import get_quest_manager
        qm = get_quest_manager()
    bad, quests = [], list(qm.quests.values())
    top = next(q for q in quests if q.quest_id == "six_mind_the_pass")
    low = next(q for q in quests if q.reward_exp and q.quest_level <= 12)
    none = next(q for q in quests if getattr(q, "callboard", None) and not q.reward_exp)
    full = top.gold_for_experience(_P(60), 60)
    if not 0.5 * top.reward_exp * COPPER_PER_EXP <= full <= 1.2 * top.reward_exp * COPPER_PER_EXP:
        bad.append(f"{top.quest_id} pays {full} copper for {top.reward_exp} experience")
    if top.gold_for_experience(_P(59), 59) or top.gold_for_experience(_P(1, 40), 20):
        bad.append("somebody under the cap was paid in gold")
    if abs(top.gold_for_experience(_P(60, 60, 40, 40), 60) * 2 - full) > 2:
        bad.append("a party that's half at the cap isn't paid half")
    if low.gold_for_experience(_P(60), 60) > 3000:
        bad.append(f"a gray quest ({low.quest_id}) pays {low.gold_for_experience(_P(60), 60)} copper at 60")
    if none.gold_for_experience(_P(60), 60):
        bad.append("a daily that pays no experience pays gold for it")
    # and the real turn-in hands over just what the page says
    from world.quest import QuestStatus
    for levels in ((60,), (30,)):
        p = _P(*levels)
        top.status = QuestStatus.READY_TO_TURN_IN
        want = top.reward_gold + top.gold_for_experience(p, levels[0])
        with contextlib.redirect_stdout(io.StringIO()):
            ok = qm.turn_in_quest(top.quest_id, p.members[0], p)
        if not ok:
            bad.append("the turn-in was refused, so nothing was checked")
        elif p.copper != want:
            bad.append(f"at {levels[0]} the turn-in paid {p.copper} copper, and it should be {want}")
    for b in bad:
        print("  -", b)
    print(f"a level 60 quest worth {top.reward_exp} experience pays {full / 10000:.2f} gold on top at the cap, a gray one {low.gold_for_experience(_P(60), 60) / 10000:.2f}")
    print("EXPERIENCE TO GOLD:", "FAIL" if bad else "OK")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
