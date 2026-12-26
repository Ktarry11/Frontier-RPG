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
        check(len(rows) == 10, f"{len(rows)} letters")
        cave = qm.quests["vot_yarrog_baneshadow"]
        cave.status = QuestStatus.NOT_STARTED
        check("You don't know me" in quest_mail.letter_for(rows[0], 0).body, "a stranger gets a friend's letter")
        cave.status = QuestStatus.COMPLETED
        check("from that cave" in quest_mail.letter_for(rows[0], 0).body, "a friend gets a stranger's letter")
        # ---- every meeting
        levels = [15, 25, 36, 48, 57]
        meetings = [(c, q) for c, q in asher.road()["there"].items() if c != "asher_taurajo"]
        last = 0
        for (camp, quests), lv in zip(meetings, levels):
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
        last_talk = [qm.quests[i] for i in asher.road()["there"]["asher_taurajo"]]
        town = ams.npcs["asher_taurajo"]
        check(not ams._arrived(town) and not ams._arrived(ams.npcs["asher_foot"]), "he's in Eclipsed Taurajo before he's written")
        check(asher.look(59) == 2, "the new armor's on before you've been shown it")
        last_talk[0].status = QuestStatus.ACTIVE
        check(ams._arrived(town), "he isn't in Eclipsed Taurajo when he said")
        last_talk[0].status = QuestStatus.COMPLETED
        check(ams._arrived(town) and asher.look(59) == 3, "he's gone before he's told you, or he's changed back")
        last_talk[1].status = QuestStatus.COMPLETED
        check(not ams._arrived(town), "he's in two places at the end")
        foot = ams.npcs["asher_foot"]
        check(ams._arrived(foot), "he isn't at the foot of the Bluffs at the end")
        last_talk[1].status = QuestStatus.NOT_STARTED
        check(not ams._arrived(foot), "he's at the Bluffs too soon")
        for q in qm.quests.values():
            if q.quest_id.startswith("ash_"):
                q.status, q.done_before = QuestStatus.NOT_STARTED, False
                for o in q.objectives:
                    check(o.objective_type != ObjectiveType.FIGHT or o.target in B.FIGHTS, f"{q.quest_id}: no such fight")
        # ---- the letters that only come once you've begun again, each after the last, and none on the first climb
        from world import player_difficulty
        hero = Character("Hero", "Mage", 60)
        player_difficulty._PARTY = Party(hero)
        late = [r for r in rows if r["trigger"].get("prestige")]
        check([r["trigger"]["prestige"] for r in late] == [1, 4, 7, 10], "the later letters are out of order")
        for q in qm.quests.values():
            if q.quest_id.startswith("ash_"):
                q.status, q.done_before = QuestStatus.NOT_STARTED, False
        for r, (camp, quests) in zip(late, [m for m in asher.road()["there"].items() if m[0] != "asher_taurajo"][5:]):
            n = r["trigger"]["prestige"]
            hero.prestige_level = n - 1
            check(not quest_mail.due(r, player_difficulty._PARTY, qm), f"{r['id']} comes a climb early")
            hero.prestige_level = n
            check([x["id"] for x in late if quest_mail.due(x, player_difficulty._PARTY, qm)] == [r["id"]], f"{r['id']} isn't the one that's due at prestige {n}")
            check(quests[0] == r["quest_id"], f"{r['id']} starts the wrong thing")
            for i in quests:
                q = qm.quests[i]
                check(q.prestige == n, f"{i} opens at prestige {q.prestige}")
                check(qm.accept_quest(i, 60, hero), f"{i} can't be taken: {qm.last_error}")
                q.status = QuestStatus.ACTIVE
                check((asher.wanted(asher.road()["with"][i][0]) == i) if i in asher.road()["with"] else True, f"{i}: he doesn't come")
                check(asher.at_camp(camp) == (i not in asher.road()["with"]), f"{i}: he's in the wrong place")
                for o in q.objectives:
                    o.progress = o.count
                q.status = QuestStatus.COMPLETED
        for q in qm.quests.values():
            if q.quest_id.startswith("ash_"):
                q.status, q.done_before = QuestStatus.NOT_STARTED, False
        # ---- how he looks, and where he is, on another climb
        from world import player_difficulty
        hero = Character("Hero", "Mage", 5)
        player_difficulty._PARTY = Party(hero)
        him, was = rm.recruits["asher"], {q: qm.quests[q].status for q in ("vot_vile_familiars", "vot_yarrog_baneshadow", "ash_the_bottom_of_the_hill")}
        qm.quests["vot_vile_familiars"].status, qm.quests["vot_yarrog_baneshadow"].status = QuestStatus.ACTIVE, QuestStatus.NOT_STARTED
        qm.quests["vot_yarrog_baneshadow"].done_before = True
        from ui.recruit_portrait import get_recruit_portrait
        lines = set()
        for climb, looks, there in ((0, (1, 2, 3), True), (1, (3, 3, 3), True), (4, (3, 3, 3), True), (9, (3, 3, 3), True), (10, (4, 4, 4), False), (20, (4, 4, 4), False)):
            hero.prestige_level = climb
            check(tuple(asher.look(lv) for lv in (5, 58, 60)) == looks, f"prestige {climb}: he looks like {[asher.look(lv) for lv in (5, 58, 60)]}")
            check(him.is_available() == there, f"prestige {climb}: he's {'not ' if there else ''}at the cave")
            check(get_recruit_portrait("asher") is not None and os.path.exists(asher.picture("assets/npcs/recruits/asher_1") + "/down.png"), f"prestige {climb}: no picture")
            lines.add(him.greeting)
            qm.quests["ash_the_bottom_of_the_hill"].status = QuestStatus.COMPLETED
            check(asher.gone(True) == (not there), f"prestige {climb}: the foot of the Bluffs")
        check(len(lines) == 4, f"{len(lines)} different greetings at the cave")
        qm.quests["vot_yarrog_baneshadow"].done_before = False
        for q, st in was.items():
            qm.quests[q].status = st
        # ---- nothing here gives him another name
        for f in ("data/quests/asher_road.json", "data/npcs/recruits.json", "data/quests/mail_starters.json"):
            t = open(f, encoding="utf-8").read().lower()
            check("cole" + "man" not in t, f"{f}: he only goes by the one name")
    for x in bad[:40]:
        print("  -", x)
    print("Asher's road: " + (f"FAILED ({len(bad)})" if bad else f"OK ({len(B.QUESTS)} quests, every meeting)"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
