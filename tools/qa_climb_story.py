#!/usr/bin/env python3
"""The story that only opens as you prestige (tools/build_climb_story.py): nothing shows before its climb, it plays from the first letter to the last
quest, it survives a prestige, and everybody and everywhere it needs can be reached.

    PYTHONPATH=.:tools python3 tools/qa_climb_story.py
"""
import contextlib
import io
import json
import os
import sys
import tempfile
import time
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
AT = {"1": 12, "2": 28, "3": 42, "5": 53, "10": 60, "20": 60}


def main():
    from world import atlas
    atlas.use_path(os.path.join(tempfile.mkdtemp(), "atlas.json"))
    from entities.character import Character
    from entities.party import Party
    from world import player_difficulty, prestige as P, quest_fights, quest_mail
    from world.creature_manager import CreatureManager
    from world.mail import Mailbox
    from world.quest import QuestStatus
    from world.quest_manager import get_quest_manager
    bad = []

    def check(ok, what):
        if not ok:
            bad.append(what)
    with contextlib.redirect_stdout(io.StringIO()):
        cm = CreatureManager()
    qm = get_quest_manager()
    defs = json.loads((ROOT / "data/quests/climb_story.json").read_text(encoding="utf-8"))["quests"]
    npcs = {n["npc_id"]: n for n in json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))["npcs"]}
    hero = Character("Hero", "Warrior", 60)
    party = Party(hero)
    player_difficulty._PARTY = party
    rows = [r for r in quest_mail.rows() if r["id"].startswith("second_name_")]
    mine = [q["quest_id"] for q in defs]
    seen = []
    for climb in ("0",) + tuple(AT):
        hero.prestige_level = int(climb)
        due = [r for r in rows if quest_mail.due(r, party, qm)]
        if climb == "0":
            check(not due, "a letter comes to somebody who's never prestiged")
            for n in npcs:
                check(not [q for q in qm.get_offerable_quests(n, 60) if q.quest_id in mine], f"{n} offers one of these at prestige 0")
            continue
        check(len(due) == 1, f"prestige {climb}: {len(due)} letters are due")
        hero.prestige_level -= 1
        check(not [r for r in rows if quest_mail.due(r, party, qm)], f"prestige {climb}'s letter comes a climb early")
        hero.prestige_level += 1
        level, hero.level = hero.level, AT[climb] - 1
        check(not [r for r in rows if quest_mail.due(r, party, qm)], f"prestige {climb}'s letter comes a level early")
        hero.level = level
        if not due:
            break
        box = Mailbox()
        box.sent_starters = {r["id"] for r in rows if r is not due[0]} | {r["id"] for r in quest_mail.rows() if not r["id"].startswith("second_name_")}
        check(quest_mail.process(time.time(), party, box, qm) == [due[0]["id"]], f"prestige {climb}'s letter isn't posted")
        qid = due[0]["quest_id"]
        while qid:
            q = qm.quests[qid]
            seen.append(qid)
            check(int(q.prestige or 0) == int(climb), f"{qid} opens at prestige {q.prestige}, not {climb}")
            check(qm.accept_quest(qid, 60, hero), f"{qid} can't be taken: {qm.last_error}")
            for o in q.objectives:
                kind = getattr(o.objective_type, "value", str(o.objective_type))
                if kind == "fight":
                    f = quest_fights.fights()[o.target]
                    check(f.get("stars"), f"{o.target} doesn't grow with your stars")
                    for w in f["waves"]:
                        for c in w:
                            check(c in cm.creatures, f"{o.target}: there's no {c}")
                    run = quest_fights.QuestFightRunner()
                    run.fight_id = o.target
                    plain = run.enemies(cm)
                    hero.stars = getattr(hero, "stars", None) or {}
                    check(len(plain) == len(f["waves"][0]), f"{o.target}: the first wave's short")
                    qm.record_fight_won(o.target)
                o.progress = o.count
            q.status = QuestStatus.READY_TO_TURN_IN
            who = q.turn_in_npc_id or q.giver_npc_id
            check(who in npcs, f"{qid} is handed in to {who}, who isn't anywhere")
            with contextlib.redirect_stdout(io.StringIO()):
                qm.turn_in_quest(qid, hero, party)
            check(q.status == QuestStatus.COMPLETED, f"{qid} won't hand in: {qm.last_error}")
            nxt = [d["quest_id"] for d in defs if d["quest_id"] not in seen and str(d["prestige"]) == climb and qm._is_unlocked(d["quest_id"])]
            qid = nxt[0] if nxt else None
    check(set(seen) == set(mine), f"never reached: {sorted(set(mine) - set(seen))}")
    # ---- every other batch: nothing before its climb, everything on it, and each one can be taken, done and handed in, in its order
    import build_climb_story as B
    count = len(mine)
    for batch in B.BATCHES[1:]:
        B.turn_to(batch)
        rows_ = json.loads((ROOT / f"data/quests/{B.FILE}.json").read_text(encoding="utf-8"))["quests"]
        if [q["quest_id"] for q in rows_] != [q["quest_id"] for q in batch.QUESTS]:
            bad.append(f"{B.FILE}.json is behind tools/{batch.__name__}.py")
        mine += [q["quest_id"] for q in rows_]
        first = {q["quest_id"] for q in rows_} - {q["next_quest_id"] for q in rows_}
        for d in rows_:
            qid, q = d["quest_id"], qm.quests[d["quest_id"]]
            who = q.giver_npc_id
            for before in q.requires_quests:                 # it waits for something else that they want done: do that first
                check(before in qm.quests, f"{qid} waits for {before}, which isn't a quest")
                if before in qm.quests:
                    qm.quests[before].status = QuestStatus.COMPLETED
            check(who in npcs or str(who).startswith("item:"), f"{qid}: nobody's called {who}")
            check((q.turn_in_npc_id or who) in npcs, f"{qid}: nobody to hand it in to")
            hero.prestige_level = int(q.prestige) - 1
            check(qid not in {x.quest_id for x in qm.get_offerable_quests(who, 60)}, f"{qid} is offered a climb early")
            hero.prestige_level = int(q.prestige)
            for lv, there in ((d["level_min"], True), (60, True)):
                if lv > 0:
                    check((qid in {x.quest_id for x in qm.get_offerable_quests(who, lv)}) == (there and (qid in first or qm._is_unlocked(qid))), f"{qid} at level {lv}")
            hero.level = 60
            check(qm.accept_quest(qid, 60, hero), f"{qid} can't be taken: {qm.last_error}")
            for o in q.objectives:
                if o.objective_type.value == "kill":
                    check(o.target in cm.creatures, f"{qid}: there's no {o.target}")
                if o.objective_type.value == "dialogue":
                    check(len(o.topics) > 1, f"{qid}: no choice of answers")
                    o.ask_topic(o.topics[-1])
                    check(o.is_complete(), f"{qid}: one answer doesn't settle it")
                o.progress = o.count
            q.status = QuestStatus.READY_TO_TURN_IN
            with contextlib.redirect_stdout(io.StringIO()):
                qm.turn_in_quest(qid, hero, party)
            check(q.status == QuestStatus.COMPLETED, f"{qid} won't hand in: {qm.last_error}")
            count += 1
    check(set(mine) <= P.kept_quests(), "a prestige wipes some of it")
    for b in bad:
        print("  -", b)
    print(f"the climb's story: {'OK' if not bad else f'{len(bad)} problems'} ({count} quests played through)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
