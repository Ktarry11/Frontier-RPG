#!/usr/bin/env python3
"""The Fallen Bluff's shut until the last boss of each of the other three raids has given up its part for the lift and Torvah has all three (Kyle, 31 Dec 2026: "I want a lock on fallen bluffs. You get the items from the other 3 raids").

    PYTHONPATH=.:tools python3 tools/qa_fallen_bluff_lock.py
"""
import contextlib
import io
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def main():
    bad = []

    def check(ok, what):
        if not ok:
            bad.append(what)
    with contextlib.redirect_stdout(io.StringIO()):
        from entities.character import Character
        from entities.party import Party
        from world import raid
        from world.quest import QuestStatus
        from world.quest_manager import get_quest_manager
        me = Character("Hero", "Shaman", 60)
        qm = get_quest_manager()
    raid.account_has_key = lambda rid: False
    others = ("gallery_zero", "sunless_call", "underforge")
    quest = qm.quests["mq7_parts_for_the_lift"]
    check({raid.get(r)["part"]["for"] for r in others} == {"fallen_bluff"}, "one of the three has no part")
    check({raid.get(r)["part"]["item"] for r in others} == {o.target for o in quest.objectives}, "the quest asks for something else")
    check(raid.get("fallen_bluff")["unlock_quest"] == quest.quest_id and "mq7_the_horn" in quest.requires_quests, "the quest doesn't open the raid, or doesn't follow the horn")
    tm = type("T", (), {})()
    check(raid.refusal("The Fallen Bluff", me, tm) and not raid.unlocked("fallen_bluff", tm), "you can walk in")
    raid._tm = lambda t=None: tm
    raid.unlocked = lambda rid, t=None, was=raid.unlocked: was(rid, tm)
    quest.status = QuestStatus.ACTIVE
    me.inventory[:] = [object()] * me.inventory_capacity               # a full bag doesn't lose one
    for r in others:
        last = f"boss|{raid.final_boss(r)}"
        got = [i for k, i in raid.record_key(raid.get(r)["maps"][0], last) if k == "part"]
        check(len(got) == 1, f"{r}: its last boss left {len(got)}")
        for item in got:
            check(any((ROOT / "assets/icons").rglob(f"{item.icon_id}.png")), f"{item.name} has no picture")
            said = raid.give_part(me, item)
            check(said and not raid.give_part(me, raid.part_of(r)), f"{r}: two of them, or none")
        first = f"boss|{raid.get(r)['bosses'][0]}"
        check(not [1 for k, _i in raid.record_key(raid.get(r)["maps"][0], first) if k == "part"], f"{r}: its first boss has one")
    check(quest.status == QuestStatus.READY_TO_TURN_IN, f"all three in your bags, and the quest's {quest.status}")
    check(not raid.unlocked("fallen_bluff"), "it opens before she's got them")
    with contextlib.redirect_stdout(io.StringIO()):
        qm.turn_in_quest(quest.quest_id, me, Party(me))
    check(raid.unlocked("fallen_bluff") and raid.refusal("The Fallen Bluff", me, tm) is None, "it's handed in and it's still shut")
    check(not [i for i in me.inventory if getattr(i, "item_id", "").startswith("lift_")], "she didn't take them")
    check(not [1 for k, _i in raid.record_key("Gallery Zero", f"boss|{raid.final_boss('gallery_zero')}") if k == "part"], "it's still leaving parts once the lift's mended")
    for b in bad:
        print("  -", b)
    print("the Fallen Bluff's lock:", "OK" if not bad else f"FAIL ({len(bad)})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
