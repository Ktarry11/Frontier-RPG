#!/usr/bin/env python3
"""Prestige and the constellation (world/prestige.py, world/constellation.py, combat/laws.py).

    PYTHONPATH=.:tools python3 tools/qa_prestige.py
"""
import contextlib
import io
import json
import os
import random
import sys
import tempfile

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def main():
    import pygame
    pygame.init()
    pygame.display.set_mode((1280, 720))
    from world import atlas
    atlas.use_path(os.path.join(tempfile.mkdtemp(), "atlas.json"))
    from entities.character import Character
    from entities.party import Party
    from world import constellation as C, mythic, prestige as P, raid
    from world.quest import QuestStatus
    from world.quest_manager import get_quest_manager
    from world.spec_gear_needs import SPEC_GEAR
    bad = []

    def check(ok, what):
        if not ok:
            bad.append(what)
    import build_constellation as B
    with contextlib.redirect_stdout(io.StringIO()) as said:
        sys.argv = ["x"]
        rc = B.main()
    check(rc == 0, "the sky doesn't build: " + said.getvalue()[-300:])
    sky = C.sky()
    fresh = {i: json.loads(json.dumps(s)) for i, s in B.NODES.items()}
    check(fresh == sky["stars"], "constellation.json is behind tools/stars/: run tools/build_constellation.py --write")
    check(len(sky["stars"]) >= 2000, f"only {len(sky['stars'])} stars")

    # ---- the gates, one at a time
    rec = atlas.record()
    check(C.depth() == 0 and not C.cleared_points(), "a new game can go somewhere")
    runs = [d for d in atlas.catalogue() if d.get("mythic")]
    rec.note_killed(mythic.final_boss(runs[0]["run"]), heroic=True)
    check(C.depth() == 1, "a heroic doesn't open the first gate")
    rec.killed.setdefault(runs[0]["mythic"][-1], {})["mythic"] = 1
    check(C.depth() == 2, "a mythic doesn't open the second")
    rec.note_killed(raid.final_boss("gallery_zero"))
    check(C.depth() == 3, "a raid doesn't open the third")
    rec.note_killed(raid.final_boss("fallen_bluff"))
    check(C.depth() == 4, "the Fallen Bluffs don't open the fourth")

    # ---- everybody can be taught, and nobody before
    qm = get_quest_manager()
    hero = Character("Hero", "Warrior", 60)
    check(C.points(hero) == 0 and not C.is_open(hero), "points before Atlas")
    check(P.why_not(hero) is not None, "prestige before Atlas")
    qm.quests[P.QUEST].status = QuestStatus.COMPLETED
    check(P.why_not(hero) is None and C.points(hero) > 0, "Atlas's quest doesn't teach it")

    # ---- every class: its stars can be reached, bought, saved, and they do what they say
    for spec, need in SPEC_GEAR.items():
        if spec == "_unassigned":
            continue
        cls = next(c for c in sorted(sky["ring"], key=len, reverse=True) if spec.startswith(c.lower().replace(" ", "_") + "_"))
        c = Character("X", cls, 60)
        c.prestige_level = 12
        tag = f"{cls.lower().replace(' ', '_')}.{spec[len(cls) + 1:]}"
        for what in ("n1", "n2", "c"):
            ok, line = C.take(c, f"{tag}.{what}")
            check(ok, f"{spec}: {what}: {line}")
        eff, lit = c.get_talent_effects(), C.effects(c)
        for k, v in lit.items():
            check(abs((eff.get(k) or 0)) >= abs(v) * 0.999 or k in ("star_healing", "star_hot"), f"{spec}: {k} never reaches the character")
        for i in (0, 1):
            C.choose(c, f"{tag}.c", i)
            o = C.star(f"{tag}.c")["options"][i]
            hung = [e for e in c._effects() if e.effect_id.startswith(C.PROC_PREFIX + tag + ".c_")]
            check(len(hung) == len(o.get("procs", ())), f"{spec}: {o['name']}'s proc isn't on them")
        back = Character.from_dict(json.loads(json.dumps(c.to_dict())))
        check(back.stars == c.stars and back.star_picks == c.star_picks and back.health == c.health and abs(back.attack_power - c.attack_power) < 1, f"{spec}: a save changes them")
        C.reset(c)
        check(not c.stars and not C.effects(c) and not [e for e in c._effects() if e.effect_id.startswith(C.PROC_PREFIX)], f"{spec}: something's left when the stars go out")
        c.prestige_level = 4
        n = C.suggest(c)
        check(n >= 12 and C.left(c) >= 0, f"{spec}: 'spend for me' lit {n}")

    # ---- the rules, one by one, in a real fight's numbers
    _laws(check)

    # ---- the whole thing: 60 to 1, what's kept, what's done again, and back up
    rng = random.Random(3)
    party = Party(hero)
    from entities.loot_generator import LootGenerator
    gen = LootGenerator()
    for slot in ("head", "chest", "main_hand"):
        it = gen.generate_item_for_class("Warrior", 60, slot=slot, rarity="rare")
        it.required_level = 60 if slot != "head" else 30
        hero.inventory.append(it)
        hero.equip_item(it)
    worn = {s: i.name for s, i in hero.equipment.slots.items() if i}
    hero.copper = getattr(hero, "copper", 0)
    done = [q for q in qm.quests.values() if not P.keeps(q)]
    a, k = rng.choice(done), next(q for q in qm.quests.values() if str(q.zone).lower() == "narache")
    a.status = k.status = QuestStatus.COMPLETED

    class Game:
        player = hero

        def get_party(self):
            return party

        def _live_zone_manager(self):
            return None
    with contextlib.redirect_stdout(io.StringIO()):
        ok, line = P.prestige(Game(), hero, "deathknell")
    check(ok and hero.level == 1 and hero.prestige_level == 1, f"it didn't take: {line}")
    check(a.status == QuestStatus.NOT_STARTED and a.ever_done, "a quest can't be done again, or its doors shut")
    check(k.status == QuestStatus.COMPLETED, "Mulgore's story went back")
    check(P.taught(), "you forget what Atlas taught you")
    check(len(hero.prestige_chest) == len(worn) and all((i.required_level or 1) <= 1 for i in hero.equipment.slots.values() if i), "what's worn at level 1 isn't for level 1")
    check(hero.equipment.slots.get("main_hand") is not None, "nothing to fight with at level 1")
    check(all(n.points_spent == 0 for t in hero.talent_trees.values() for n in t.nodes.values()), "talents are still spent")
    check(P.xp_pct(hero) == P.XP_A_PRESTIGE, "it isn't any quicker")
    hero = Character.from_dict(json.loads(json.dumps(hero.to_dict())))
    check(len(hero.prestige_chest) == len(worn), "the chest's lost on a reload")
    while hero.level < 60:
        hero.level_up()
    check({s: i.name for s, i in hero.equipment.slots.items() if s in worn} == worn and not hero.prestige_chest, "what was worn didn't come back by 60")
    qm.load_from_dict(json.loads(json.dumps(qm.to_dict())))
    check(a.ever_done, "a save forgets what was done before")

    # ---- a companion climbs it, and isn't caught up by asking them back
    from world.recruit_manager import get_recruit_manager
    rm = get_recruit_manager()
    r = rm.recruits["dan_warrior"]
    dan = r.build_character(60)
    while dan.level < 60:
        dan.level_up()
    party = Party(hero)
    party.add_member(dan)
    check(C.points(dan) == 0, "a companion who's never prestiged has points")
    ok, line = P.prestige(Game(), dan)
    check(ok and dan.level == 1 and hero.level == 60 and C.points(dan) >= 5, f"Dan: {line}")
    party.award_experience(10 ** 7, kill=True)
    check(dan.level <= 2, f"Dan was carried to {dan.level} by one fight")
    rm.dismiss(dan)
    check(rm.join_level(r, 60) == dan.level, "asking Dan back catches him up")

    # ---- what it costs to change your mind
    hero.prestige_level, hero.free_sky = 5, False
    C.suggest(hero)
    last, n, party.copper = hero.stars[-1], C.spent(hero), 0
    check(not C.give_back(hero, last, party)[0] and C.spent(hero) == n, "a star's given back for nothing")
    party.copper = 10 ** 7
    check(C.give_back(hero, last, party)[0] and party.copper == 10 ** 7 - (n - C.spent(hero)) * C.REFUND_COPPER, "giving one back costs the wrong money")
    hero.free_sky, party.copper = True, 0
    check(C.reset(hero, party)[0] and not hero.stars, "the first reset after a prestige isn't free")
    # ---- the letter
    from world import quest_mail
    row = next(x for x in quest_mail.rows() if x["id"] == "prestige_invite")
    q = qm.quests[row["quest_id"]]
    q.status = QuestStatus.NOT_STARTED
    check(quest_mail.due(row, party, qm), "Atlas never writes")
    # ---- and the screen
    from ui.screens.constellation_screen import ConstellationScreen
    sm = type("SM", (), {"get_party": lambda s: party, "states": {}, "_live_zone_manager": lambda s: None, "transition_to": lambda s, x: None, "player": hero})()
    scr = ConstellationScreen(sm)
    surf = pygame.display.get_surface()
    hero.prestige_level = 6
    for teacher in (False, True):
        scr.open(teacher=teacher)
        for z in (0.056, 0.3, 1.0):
            scr.zoom = z
            scr._hover_at((774, 330))
            scr.render(surf)
    scr._open_rite()
    scr.render(surf)
    scr.rite = None
    scr._click("warrior.arms.c")
    scr.render(surf)
    check(scr.pick is not None and len(scr.pick["rects"]) == 2, "a choice doesn't open")
    for x in bad[:40]:
        print("  -", x)
    print("prestige: " + (f"FAILED ({len(bad)})" if bad else f"OK ({len(sky['stars'])} stars, {len(SPEC_GEAR) - 1} specs)"))
    return 1 if bad else 0


def _laws(check):
    """combat/laws.py on two made-up fighters."""
    from combat import laws as L
    from entities.character import Character

    class Ab:
        ability_id, effect_type, target_type, cost = "x", "damage", "enemy", 10

    class Foe:
        name, health, current_health, active_effects = "Foe", 100, 100, ()

        def is_alive(self):
            return self.current_health > 0
    c, ab, foe, other = Character("L", "Warrior", 60), Ab(), Foe(), Foe()

    def rule(**kw):
        c.stars = ["warrior.star"]
        c.star_picks = {}
        c._star_effects = ((("warrior.star",), ()), {f"law_{k}": v for k, v in kw.items()})
        c._law = {}
        c.current_health = c.health

    def p(who=foe, school="physical"):
        return round(L.power(ab, c, school, who), 3)
    rule(first_strike=60)
    check(p() == 1.6, "first_strike")
    L.after(ab, c, [(foe, 5, True)], 10)
    check(p() == 1.0 and p(other) == 1.6, "first_strike twice")
    rule(same_target=3)
    for _ in range(9):
        L.after(ab, c, [(foe, 5, True)], 10)
    check(p() == 1.15 and p(other) == 1.0, "same_target")
    rule(every_third=30)
    seen = []
    for _ in range(6):
        seen.append(p())
        L.after(ab, c, [(foe, 5, True)], 10)
    check(seen == [1, 1, 1.3, 1, 1, 1.3], f"every_third {seen}")
    rule(fourth_free=1)
    seen = []
    for _ in range(5):
        seen.append(L.cost(ab, c, 10))
        L.after(ab, c, [], 10)
    check(seen == [10, 10, 10, 0, 10], f"fourth_free {seen}")
    rule(hardening=4)
    check([round(L.taken(c, 100)) for _ in range(7)] == [100, 96, 92, 88, 84, 80, 80], "hardening")
    L.turn(c)
    check(L.taken(c, 100) == 100, "hardening never ends")
    rule(relentless=4)
    for _ in range(3):
        L.after(ab, c, [(foe, 5, True)], 10)
        L.turn(c)
    check(p() == 1.12, "relentless")
    L.turn(c)
    check(p() == 1.0, "relentless never ends")
    rule(wounded_fury=24)
    c.current_health = c.health / 2
    check(p() == 1.12, "wounded_fury")
    rule(death_save=35)
    c.current_health = 50
    left = c.current_health - L.death_save(c, 900)
    check(left == int(c.health * 0.35) and L.death_save(c, 900) == 900, "death_save")
    rule(blood_price=30)
    check(L.cost(ab, c, 10) == 7, "blood_price")
    L.after(ab, c, [], 7)
    check(c.current_health == c.health - int(c.health * 0.02), "blood_price is free")
    rule(kill_heal=6)
    c.current_health = 100
    dead = Foe()
    dead.current_health = 0
    L.after(ab, c, [(dead, 5, True)], 10)
    check(c.current_health > 100, "kill_heal")
    class Dot:
        effect_type, source_name = "dot", "L"
    rule(afflicted=12)
    foe.active_effects = (Dot(),)
    check(p() == 1.12 and p(other) == 1.0, "afflicted")
    foe.active_effects = ()
    rule(no_crit=32)
    check(p() == 1.32, "no_crit")
    rule(triage=20, healthy_less=20)
    foe.current_health = 20
    check(p(school="healing") == 1.2, "triage")
    foe.current_health = 100
    check(p(school="healing") == 0.8, "healthy_less")
    rule(first_cc=1)
    check(L.shrugs(c, None) and not L.shrugs(c, None), "first_cc")


if __name__ == "__main__":
    sys.exit(main())
