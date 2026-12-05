#!/usr/bin/env python3
"""Quest markers stay cheap enough to draw every frame.

    PYTHONPATH=. python3 tools/qa_quest_marker_speed.py

Kyle, 4 Dec 2026: "omg org fps is tanked wtf", "so is aurelion", "and uc, all the big ones have no fps". The overworld
asks every quest giver on screen what marker to show, every frame, and each answer checks whether each of that
giver's quests is unlocked. That check walked all of the game's quests to find a quest's predecessor, so a capital
full of givers ran at 8 fps once Winterspring took the count past a few thousand. The lookup is built once now
(world/quest_manager._find_predecessor). This times the unlock check over every quest in the game and fails if it
creeps back toward a walk.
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
    if us > LIMIT_US:
        return [f"an unlock check takes {us:.0f} microseconds over {len(ids)} quests (limit {LIMIT_US}): "
                f"quest markers will drag the frame rate in the capitals"]
    return []


if __name__ == "__main__":
    bad = findings()
    for b in bad:
        print("FAIL:", b)
    print("quest marker speed OK." if not bad else "")
    sys.exit(1 if bad else 0)
