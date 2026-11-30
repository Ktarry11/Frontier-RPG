#!/usr/bin/env python3
"""The Earth-arrival weapon lines (data/items/weapon_flavor_text.json) are a one-time pool for the Valley of Trials.
No quest reward outside it carries one, and none is used twice. In the QA gate.

Kyle, 30 Nov 2026: "numerous quest reward is the same green item that has some flavor text on it...all over the
place. I originally had these items as just in VoT only now theyre everywhere."

    PYTHONPATH=. python3 tools/qa_reward_flavor.py
"""
import io
import contextlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def findings():
    pool = set(json.loads((ROOT / "data/items/weapon_flavor_text.json").read_text(encoding="utf-8"))
               ["weapon_flavor_text"].values())
    with contextlib.redirect_stdout(io.StringIO()):
        from world.quest_manager import QuestManager
        from entities.loot_generator import LootGenerator
        qm, lg = QuestManager(), LootGenerator()
    bad, used = [], Counter()
    for qid, q in qm.quests.items():
        for c in q.get_gear_choices(lg, None):
            it = getattr(c, "item", c)
            if it.flavor_text in pool:
                used[it.flavor_text] += 1
                if not qid.startswith("vot_"):
                    bad.append(f"{qid}: {it.name} carries a Valley of Trials arrival line")
    bad += [f"arrival line used {n} times: {t[:50]}" for t, n in used.items() if n > 1]
    return bad


if __name__ == "__main__":
    b = findings()
    for x in b[:30]:
        print(x)
    print("reward flavor OK" if not b else f"{len(b)} problem(s)")
    sys.exit(1 if b else 0)
