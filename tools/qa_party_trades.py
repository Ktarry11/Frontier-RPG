#!/usr/bin/env python3
"""Recruits have trades of their own (world/party_trades.py).

  1. one learns from a trainer for your gold, buys a recipe, and makes the thing: your materials go, it lands in your bags, and it's their skill that moves and nobody else's;
  2. every trade's first trainer recipe can be made that way;
  3. out in the world it's the least skilled of you who can still do it, and you're told why not when nobody can;
  3b. every recruit comes with a trade out of who they were, at a skill that goes by their level, and never gives it up; a codex does nothing for them;
  4. they keep it through a save, and through being sent home and asked back;
  5. a stranger from the dungeon finder and Asher aren't on the list;
  6. the Professions screen and a trainer's page draw with a face picked.

    PYTHONPATH=.:tools python3 tools/qa_party_trades.py
"""
import contextlib
import io
import os
import sys
from types import SimpleNamespace as NS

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
        from world import party_trades as T
        from world import profession_manager as pm
        from world.crafting_manager import get_crafting_manager
        from world.gathering_manager import get_gathering_node_manager
        from world.recruit_manager import get_recruit_manager
        cm, gm, rm = get_crafting_manager(), get_gathering_node_manager(), get_recruit_manager()
        me = Character("Hero", "Warrior", 60)
        ama = rm.build_or_restore(rm.recruits["ama_boateng" if "ama_boateng" in rm.recruits else next(k for k, r in rm.recruits.items() if r.name.startswith("Ama "))], 60)
        party = Party(me)
        party.add_member(ama) if hasattr(party, "add_member") else party.members.append(ama)
        party.copper = 10 ** 9
    check(T.people(me, party) == [me, ama], f"the list is {[m.name for m in T.people(me, party)]}")
    made = 0
    for trade in cm.professions():
        if trade in ("mining", "herbalism", "skinning", "fishing"):
            continue
        for p in list(ama.known_professions):
            ama.unlearn_profession(p)
        ama.known_recipes.clear()
        ok, said = pm.learn(ama, party, trade)
        check(ok and not me.knows_profession(trade), f"{trade}: {said}")
        ama.profession_skills[trade] = 60
        book = pm.recipe_offers(ama, trade)
        hands, done = T.of(ama, me), False
        for o in book:
            r = cm.all_recipes(trade).get(o["recipe_id"])
            if r is None:
                continue
            pm.buy_recipe(ama, party, trade, o["recipe_id"])
            me.inventory[:], me.materials[:], me.consumables[:] = [], [], []
            for mid, n in list(r["inputs"].items()) + [(t, 1) for t in cm.tools_of(r)[-1:]]:
                m = gm.make_material_instance(mid)
                if m is not None:
                    m.quantity = n
                    me.add_material(m)
            theirs = len(ama.inventory), len(ama.materials), len(ama.consumables)
            ok, said, thing = cm.craft(hands, trade, o["recipe_id"])
            if not ok:
                continue
            done = True
            check((len(ama.inventory), len(ama.materials), len(ama.consumables)) == theirs, f"{trade}: {r['name']} went in the wrong bags")
            check(me.inventory or me.materials or me.consumables, f"{trade}: {r['name']} went nowhere")
            check(not me.profession_skills.get(trade), f"{trade}: your own skill moved")
            break
        check(done or not book, f"{trade}: nothing could be made ({book[0]['name'] if book else ''})")
        made += done
    # out in the world
    check(T.doing(me, party, "mining", 1) is me, "nobody can mine, and it isn't you who's told so")
    ama.learn_profession("mining")
    ama.profession_skills["mining"] = 70
    who = T.doing(me, party, "mining", 50)
    check(getattr(who, "worker", None) is ama and T.name(who, me) == "Ama", "Ama can mine it, and she doesn't")
    check(T.doing(me, party, "mining", 100) is me, "Ama mines something that's too hard for her")
    me.learn_profession("mining")
    me.profession_skills["mining"] = 55
    check(T.gathering(me, party, "mining", 50) is me, "Ama's at 70 and you're at 55, and she does the mining")
    me.profession_skills["mining"] = 200
    who = T.gathering(me, party, "mining", 50)
    check(getattr(who, "worker", None) is ama, "somebody at 200 mines what somebody at 70 could've learned from")
    check(T.gathering(me, party, "mining", 100) is me, "Ama mines something that's too hard for her")
    ama.profession_skills["mining"] = 75
    check(T.gathering(me, party, "mining", 1, lambda m: m.profession_skills["mining"] < m.profession_cap("mining") or m is me) is me, "somebody who can't learn any more goes before somebody who can")
    ama.profession_skills["mining"] = 70
    me.unlearn_profession("mining")
    who = T.doing(me, party, "mining", 1)
    who.gain_profession_skill("mining", 1)
    check(ama.profession_skills["mining"] == 71 and not me.profession_skills.get("mining"), "the wrong one's mining went up")
    check("mining" in T.known(me, party), "nobody sees the veins")
    # saved, and sent home and asked back
    with contextlib.redirect_stdout(io.StringIO()):
        again = Character.from_dict(ama.to_dict())
    check(again.known_professions == ama.known_professions and again.profession_skills["mining"] == 71 and again.known_recipes == ama.known_recipes, "a save forgets what they've learned")
    # what they come with
    from world import craftsman_codex, recruit_trades as RT
    with contextlib.redirect_stdout(io.StringIO()):
        every = [r for r in rm.recruits if r != "asher"]
        check(set(every) == set(RT.trades()), f"no trade for {sorted(set(every) - set(RT.trades()))[:5]}")
        for rid, (main, second) in RT.trades().items():
            check(not pm.is_secondary(main) and main in pm.professions() and (second is None or pm.is_secondary(second)), f"{rid}: {main}, {second}")
        new = rm.recruits["ama_priest"].build_character(7)
        check(new.known_professions == ["tailoring", "first_aid"] and new.profession_skills["tailoring"] == 28 and new.profession_skills["first_aid"] == 21, f"Ama comes with {new.known_professions}, {new.profession_skills}")
        check(new.known_recipes and all(r["skill"] <= 28 for r in pm.recipe_offers(new, "tailoring")) and not pm.recipe_offers(new, "tailoring"), "Ama has to buy what she'd already know")
        old = rm.recruits["dan_warrior"].build_character(60)
        check(old.profession_skills["blacksmithing"] == old.level * RT.MAIN and old.profession_cap("blacksmithing") < 325, f"Dan at {old.level} has {old.profession_skills['blacksmithing']} of {old.profession_cap('blacksmithing')}")
        rows = pm.offers(new, "tailoring")
        check(not any(r["kind"] == "unlearn" for r in rows) and pm.unlearn(new, "tailoring")[0] is False and new.knows_profession("tailoring"), "Ama can be made to give up tailoring")
        new.codices = 3
        check(pm.max_primary(new) == 3, "a codex works on a recruit")
        for t in ("mining", "alchemy"):
            check(new.learn_profession(t), f"Ama can't be taught {t}")
        check(not new.learn_profession("herbalism"), "Ama has more than three trades")
        check(pm.unlearn(new, "mining")[0], "Ama can't give up something you taught her")
        d = new.to_dict()
        check(Character.from_dict(d).profession_skills["tailoring"] == 28 and "mining" not in Character.from_dict(d).known_professions, "a save changes her trades")
        d.pop("trades_given")
        d["known_professions"], d["profession_skills"], d["profession_tiers"], d["known_recipes"] = ["alchemy", "mining", "herbalism"], {"alchemy": 90, "mining": 5, "herbalism": 9}, {"alchemy": 1}, []
        was = Character.from_dict(d)
        check(set(was.known_professions) == {"alchemy", "mining", "herbalism", "tailoring", "first_aid"} and was.profession_skills["alchemy"] == 90, f"somebody from an old save has {was.known_professions}")
    guest = NS(recruit_id="x", finder_guest=True, name="Guest")
    asher = NS(recruit_id="asher", name="Asher")
    check(T.people(me, NS(members=[me, guest, asher], bench=[])) == [me], "somebody's on the list who shouldn't be")
    # the two screens
    import pygame
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    from shot_screen import StubSM
    from ui.screens.professions_screen import ProfessionsScreen
    from ui.screens.travel_service_screen import TravelServiceScreen
    with contextlib.redirect_stdout(io.StringIO()):
        sm = StubSM(me, party)
        s = ProfessionsScreen(sm)
        s.render(screen)
        check(len(s.face_rects) == 2, "no faces on the Professions screen")
        s.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=s.face_rects[1][0].center))
        s.render(screen)
        check(s.subject is ama and getattr(s._crafter(), "worker", None) is ama, "her face doesn't pick her")
        s.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=s.face_rects[0][0].center))
        check(s._crafter() is me, "your face doesn't pick you")
        t = TravelServiceScreen(sm)
        t.npc, t.kind = NS(name="Trainer", portable_professions=["cooking", "fishing"], zone="Orgrimmar"), "train_prof"
        t.render(screen)
        t.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=t.face_rects[1][0].center))
        check(t._learner() is ama, "the trainer won't teach her")
        ama.unlearn_profession("fishing")
        t._act("prof_learn", "fishing" if not ama.knows_profession("fishing") else "cooking")
        t.render(screen)
        check(not me.knows_profession("fishing"), "the trainer taught you instead")
    for b in bad:
        print("  -", b)
    print(f"recruits' trades: {made} trades worked, {'OK' if not bad else 'FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
