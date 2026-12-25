#!/usr/bin/env python3
"""Quest markers stay cheap enough to draw every frame.

    PYTHONPATH=. python3 tools/qa_quest_marker_speed.py

Kyle, 4 Dec 2026: "omg org fps is tanked wtf", "so is aurelion", "and uc, all the big ones have no fps". The overworld
asks every quest giver on screen what marker to show, every frame, and each answer checks whether each of that
giver's quests is unlocked. That check walked all of the game's quests to find a quest's predecessor, so a capital
full of givers ran at 8 fps once Winterspring took the count past a few thousand. The lookup is built once now
(world/quest_manager._find_predecessor). This times the unlock check over every quest in the game and fails if it
creeps back toward a walk.

Kyle, 16 Dec 2026: "booty bay is too laggy to play....i noticed a lot of zones are stuttering badly". Two more walks
had crept in. Every callboard daily asked for the day's whole board, worked out from scratch (Booty Bay: 3.7 seconds
a frame at 60), and the achievement check every four seconds counted every quest once per zone achievement (half a
second each time, anywhere in the world). Both are remembered now; this times them too.
"""
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

#: microseconds an unlock check may take on average; the walk took about 140, the lookup takes well under 10
LIMIT_US = 40
#: microseconds a callboard daily's "can I take this?" may take; working out the board each time took about 4000
WHY_NOT_LIMIT_US = 100
#: milliseconds one achievement check may take; it took about 500
ACH_LIMIT_MS = 30


def findings():
    from world.quest_manager import get_quest_manager
    qm = get_quest_manager()
    ids = list(qm.quests)
    if not ids:
        return ["no quests loaded"]
    qm._is_unlocked(ids[0])                     # builds the lookup
    t = time.perf_counter()
    for qid in ids:
        qm._is_unlocked(qid)
    us = (time.perf_counter() - t) / len(ids) * 1e6
    bad = []
    if us > LIMIT_US:
        bad.append(f"an unlock check takes {us:.0f} microseconds over {len(ids)} quests (limit {LIMIT_US}): "
                   f"quest markers will drag the frame rate in the capitals")

    from world import callboard
    boards = [q for q in qm.quests.values() if callboard.info(q)]
    if boards:
        callboard.why_not(qm, boards[0])
        t = time.perf_counter()
        for q in boards:
            callboard.why_not(qm, q)
        us = (time.perf_counter() - t) / len(boards) * 1e6
        if us > WHY_NOT_LIMIT_US:
            bad.append(f"a callboard daily's check takes {us:.0f} microseconds over {len(boards)} dailies "
                       f"(limit {WHY_NOT_LIMIT_US}): every board in town will drag the frame rate")

    from entities.character import Character
    from world import achievements
    hero = Character(name="Tester", char_class="warrior", level=60)
    achievements.progress(achievements.all_achievements()[0], hero, None)
    best = 1e9
    for turn in range(6):            # the first pass reads the lists it counts from files, once a session; the best of the rest, so a busy machine isn't the game's fault
        t = time.perf_counter()
        for a in achievements.all_achievements():
            if not achievements.done(a["id"]):
                achievements.progress(a, hero, None)
        best = min(best, time.perf_counter() - t)
    ms = best * 1000
    if ms > ACH_LIMIT_MS:
        bad.append(f"working out every achievement's progress takes {ms:.0f} ms (limit {ACH_LIMIT_MS}): the "
                   f"overworld does it every four seconds, so the game will hitch that often")
    return bad


if __name__ == "__main__":
    bad = findings()
    for b in bad:
        print("FAIL:", b)
    print("quest marker speed OK." if not bad else "")
    sys.exit(1 if bad else 0)
