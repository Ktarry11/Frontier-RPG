#!/usr/bin/env python3
"""Asher on the road (world/asher.py, tools/build_asher_road.py): he comes, somebody sits down for him, he waits when you leave, and he goes.

    PYTHONPATH=.:tools python3 tools/qa_asher_road.py
"""
import contextlib
import io
import json
import os
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def main():
    bad = []

    def check(ok, what):
        if not ok:
            bad.append(what)
    with contextlib.redirect_stdout(io.StringIO()):
        import pygame
        pygame.init()
        pygame.display.set_mode((1280, 720))
        import build_asher_road as B
        from entities.character import Character
        from entities.party import Party
        from world import asher, quest_mail
        from world.ambient_npc_manager import get_ambient_npc_manager
        from world.quest import ObjectiveType, QuestStatus
        from world.quest_manager import get_quest_manager
        from world.recruit_manager import get_recruit_manager
        for p in B.problems():
            bad.append(p)
        qm, rm = get_quest_manager(), get_recruit_manager()

        def people(n):
            return [rm.recruits[r].build_character(20) for r in ("dan_warrior", "ryan_warlock", "ivan_warrior", "amber_druid", "carolina_shaman", "marcus_stormbringer", "lucia_priest", "marco_paladin") if r in rm.recruits][:n]
        # ---- the letters: one for a friend and one for a stranger
        rows = [r for r in quest_mail.rows() if r["id"].startswith("asher_")]
        check(len(rows) == 5, f"{len(rows)} letters")
        cave = qm.quests["vot_yarrog_baneshadow"]
        cave.status = QuestStatus.NOT_STARTED
        check("You don't know me" in quest_mail.letter_for(rows[0], 0).body, "a stranger gets a friend's letter")
        cave.status = QuestStatus.COMPLETED
        check("from that cave" in quest_mail.letter_for(rows[0], 0).body, "a friend gets a stranger's letter")
        # ---- every meeting
        levels = [15, 25, 36, 48, 57]
        last = 0
        for (camp, quests), lv in zip(asher.road()["there"].items(), levels):
            hero = Character("Hero", "Mage", lv)
            party = Party(hero)
            for c in people(4):
                party.add_member(c)
            for c in people(8)[4:]:
                party.add_member(c)
            before, bench = [m.name for m in party.members], len(party.bench)
            check(len(before) == 5, "the party isn't full to start with")
            check(not asher.at_camp(camp), f"{camp}: he's there before he's written")
            q = qm.quests[quests[0]]
            q.status = QuestStatus.ACTIVE
            check(asher.at_camp(camp), f"{camp}: he isn't there when you come looking")
            q.status = QuestStatus.COMPLETED
            for i in quests[1:]:
                q = qm.quests[i]
                zone = asher.road()["with"][i][0]
                q.status = QuestStatus.ACTIVE
                check(asher.sync(party, zone) == "came", f"{i}: he doesn't come")
                him = next((m for m in party.members if asher.is_him(m)), None)
                check(him is not None and len(party.members) == 5 and len(party.bench) == bench + 1 and hero in party.members, f"{i}: nobody sat down for him")
                check(not asher.at_camp(camp), f"{i}: he's in two places")
                check(him.level > lv and him.health > last, f"{i}: he's no stronger")
                check(him.name == "Asher", "his name")
                back = Character.from_dict(json.loads(json.dumps(him.to_dict())))
                check([a.ability_id for a in back.ability_book.get_all_abilities()] == [a.ability_id for a in him.ability_book.get_all_abilities()]
                      and [getattr(a, "power_scale", 1) for a in back.ability_book.get_all_abilities()] == [getattr(a, "power_scale", 1) for a in him.ability_book.get_all_abilities()], f"{i}: a save changes him")
                check(asher.sync(party, zone) is None, f"{i}: he comes twice")
                party.bench_member(him) or (party.members.remove(him), party.bench.append(him))
                asher.sync(party, zone)
                check(him in party.members, f"{i}: somebody can sit him down")
                check(asher.sync(party, "Orgrimmar") == "went" and [m.name for m in party.members if m.name in before] and len(party.members) == 5 and not any(asher.is_him(m) for m in party.members + party.bench),
                      f"{i}: he follows you to town")
                check(asher.sync(party, zone) == "came", f"{i}: he doesn't wait")
                q.status = QuestStatus.READY_TO_TURN_IN
                check(asher.sync(party, zone) == "went" and asher.at_camp(camp), f"{i}: he isn't at the camp when it's done")
                check(sorted(m.name for m in party.members) == sorted(before) and len(party.bench) == bench, f"{i}: whoever sat down is still sitting")
                q.status = QuestStatus.COMPLETED
                last = him.health if i == quests[-1] else last
            check(not asher.at_camp(camp), f"{camp}: he's still there when it's over")
        him = asher.build(57)
        check(len(him.ability_book.get_all_abilities()) == 7, "he hasn't got everything by the end")
        # ---- the bottom of the hill, and giving a quest up
        ams = get_ambient_npc_manager()
        foot = ams.npcs["asher_foot"]
        check(ams._arrived(foot), "he isn't at the foot of the Bluffs at the end")
        qm.quests["ash_come_and_see"].status = QuestStatus.NOT_STARTED
        check(not ams._arrived(foot), "he's at the Bluffs too soon")
        for q in qm.quests.values():
            if q.quest_id.startswith("ash_"):
                q.status = QuestStatus.NOT_STARTED
                for o in q.objectives:
                    check(o.objective_type != ObjectiveType.FIGHT or o.target in B.FIGHTS, f"{q.quest_id}: no such fight")
        # ---- nothing here gives him another name
        for f in ("data/quests/asher_road.json", "data/npcs/recruits.json", "data/quests/mail_starters.json"):
            t = open(f, encoding="utf-8").read().lower()
            check("cole" + "man" not in t, f"{f}: he only goes by the one name")
    for x in bad[:40]:
        print("  -", x)
    print("Asher's road: " + (f"FAILED ({len(bad)})" if bad else f"OK ({len(B.QUESTS)} quests, five meetings)"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
