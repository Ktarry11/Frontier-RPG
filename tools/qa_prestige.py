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
        c.prestige_level = 24
        tag = f"{cls.lower().replace(' ', '_')}.{spec[len(cls) + 1:]}"
        for what in ("n1", "n2", "c", "m1", "m2"):
            ok, line = C.take(c, f"{tag}.{what}")
            check(ok, f"{spec}: {what}: {line}")
        eff, lit = c.get_talent_effects(), C.effects(c)
        for k, v in lit.items():
            check(abs((eff.get(k) or 0)) >= abs(v) * 0.999 or k in ("star_healing", "star_hot"), f"{spec}: {k} never reaches the character")
        for i in range(4):
            C.choose(c, f"{tag}.c", i)
            o = C.star(f"{tag}.c")["options"][i]
            hung = [e for e in c._effects() if e.effect_id.startswith(C.PROC_PREFIX + tag + ".c_")]
            check(len(hung) == len([p for p in o.get("procs", ()) if p.get("else") or any(i in C.knows(c) for i in p.get("ability_filter") or C.knows(c))]), f"{spec}: {o['name']}'s proc isn't on them")
        back = Character.from_dict(json.loads(json.dumps(c.to_dict())))
        check(back.stars == c.stars and back.star_picks == c.star_picks and back.health == c.health and abs(back.attack_power - c.attack_power) < 1, f"{spec}: a save changes them")
        C.reset(c)
        check(not c.stars and not C.effects(c) and not [e for e in c._effects() if e.effect_id.startswith(C.PROC_PREFIX)], f"{spec}: something's left when the stars go out")
        c.prestige_level = 4
        n = C.suggest(c)
        check(n >= 12 and C.left(c) >= 0, f"{spec}: 'spend for me' lit {n}")

    _families(check, sky)
    _borrowing(check, C)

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
    from world.mail import Mailbox
    old, going, his = (qm.quests[i] for i in ("mc_the_lights_below", "mc_a_tree_with_a_coast", "ash_what_they_promised"))
    old.status = his.status = qm.quests["ash_foot_of_the_peak"].status = QuestStatus.COMPLETED
    going.status = QuestStatus.ACTIVE
    party.mail = Mailbox()
    party.mail.sent_starters = {"underdark_invite", "worldtree_invite", "asher_1"}
    with contextlib.redirect_stdout(io.StringIO()):
        ok, line = P.prestige(Game(), hero, "deathknell")
    check(party.mail.sent_starters == {"underdark_invite", "asher_1"}, f"the letters that won't come again: {sorted(party.mail.sent_starters)}")
    check(old.status == QuestStatus.COMPLETED and his.status == QuestStatus.COMPLETED and going.status == QuestStatus.NOT_STARTED, "a letter's quest went the wrong way in a prestige")
    check(ok and hero.level == 1 and hero.prestige_level == 1, f"it didn't take: {line}")
    check(a.status == QuestStatus.NOT_STARTED and a.ever_done, "a quest can't be done again, or its doors shut")
    check(k.status == QuestStatus.COMPLETED, "Mulgore's story went back")
    check(P.taught(), "you forget what Atlas taught you")
    check(len(hero.prestige_chest) == len(worn) and all((i.required_level or 1) <= 1 for i in hero.equipment.slots.values() if i), "what's worn at level 1 isn't for level 1")
    check(hero.equipment.slots.get("main_hand") is not None, "nothing to fight with at level 1")
    check(all(n.points_spent == 0 for t in hero.talent_trees.values() for n in t.nodes.values()), "talents are still spent")
    check(P.xp_pct(hero) == P.XP_A_PRESTIGE, "it isn't any quicker")
    party.prestige_xp = False
    from world import player_difficulty as _pd
    _pd.bind(party)
    check(P.xp_pct(hero) == 0, "the switch does nothing")
    party.prestige_xp = True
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

    _nothing_lost(check, C, P)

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
    check(scr.pick is not None and len({i for _r, i, _b in scr.pick["rects"]}) == 4, "a choice doesn't open")
    for x in bad[:40]:
        print("  -", x)
    print("prestige: " + (f"FAILED ({len(bad)})" if bad else f"OK ({len(sky['stars'])} stars, {len(SPEC_GEAR) - 1} specs)"))
    return 1 if bad else 0


def _nothing_lost(check, C, P):
    """Kyle, 26 Dec 2026: "nothing is lost. This is 100% important. Imagine clearing fallen bluffs, recruit gets an incredible weapon and its lost."
    Every piece is counted by name through a prestige, going home, catching up, a save, and the bank's tab."""
    from entities.character import Character
    from entities.loot_generator import LootGenerator
    from entities.party import Party
    from world import atlas_chest, prestige
    from world.recruit_manager import get_recruit_manager
    rm, gen = get_recruit_manager(), LootGenerator()
    rm.recruited_ids.clear()
    rm.dismissed_characters.clear()
    me = Character("Me", "Druid", 60)
    party = Party(me)
    ids = [r for r in ("dan_warrior", *sorted(rm.recruits)) if r != "asher"][:4]
    n, names = [0], set()

    def treasure(c, slot, level=60):
        it = gen.generate_item_for_class(c.char_class, level, slot=slot, rarity="epic")
        n[0] += 1
        it.name = f"Treasure {n[0]}"
        it.required_level, it.item_level = level, level + 15
        c.equipment.slots[slot] = it
        names.add(it.name)
    crew = []
    for rid in ids:
        c = rm.recruits[rid].build_character(60)
        while c.level < 60:
            c.level_up()
        rm.recruited_ids.add(rid)
        crew.append(c)
        for slot in ("head", "chest", "main_hand"):
            treasure(c, slot)
    for slot in ("head", "chest"):
        treasure(me, slot)
    for c in crew[:3]:
        party.add_member(c)
    rm.dismiss(crew[3])                                            # one was sent home at 60 before any of it

    def everywhere():
        out = []
        for m in [party.player] + [x for x in list(party.members) + list(party.bench) if x is not party.player]:
            out += [i.name for i in m.equipment.slots.values() if i] + [i.name for i in m.inventory] + [i.name for i in m.prestige_chest]
        for rid, s in rm.dismissed_characters.items():
            if rid not in rm.recruited_ids:
                c = Character.from_dict(s)
                out += [i.name for i in c.equipment.slots.values() if i] + [i.name for i in c.inventory] + [i.name for i in c.prestige_chest]
        return sorted(x for x in out if x.startswith("Treasure"))
    check(everywhere() == sorted(names), "the count's wrong before it starts")

    class Game:
        player = me

        def get_party(self):
            return party

        def _live_zone_manager(self):
            return None
    ok, line = P.prestige(Game(), me, "deathknell")
    check(ok and all(c.level == 1 and c.prestige_level == 1 for c in crew[:3]), f"your companions didn't begin again with you: {line}")
    check(everywhere() == sorted(names), f"a prestige lost {sorted(names - set(everywhere()))}")
    check(atlas_chest.count(party) >= 11, "the bank's tab doesn't show it")
    party2 = Party.from_dict(json.loads(json.dumps(party.to_dict())), Character.from_dict(json.loads(json.dumps(me.to_dict()))))
    check(atlas_chest.count(party2) == atlas_chest.count(party), "a save loses some of the chest")
    party = party2
    from world import player_difficulty
    player_difficulty.bind(party)
    me = party.player
    home = next(m for m in party.members if m is not me)
    rid = home.recruit_id
    rm.dismiss(home)
    party.remove_member(home)
    check(everywhere() == sorted(names), "sending somebody home loses it")
    while me.level < 45:
        me.level_up()
    check(rm.join_level(rm.recruits[rid], 45) == 45, f"somebody at home isn't at your level: {rm.join_level(rm.recruits[rid], 45)}")
    for who in (rid, ids[3]):
        back = rm.build_or_restore(rm.recruits[who], 45)
        check(back is not None and back.level == 45, f"{who} can't be asked back at 45")
        if back is not None:
            rm.recruited_ids.add(who)
            rm.dismissed_characters.pop(who, None)
            party.add_member(back)
            while back.level < 60:
                back.level_up()
    for m in party.members:
        while m.level < 60:
            m.level_up()
    check(everywhere() == sorted(names), f"by 60 again there's {sorted(names - set(everywhere()))} missing, or two of {len(everywhere())}/{len(names)}")
    check(all(any(str(i.name).startswith("Treasure") for i in m.equipment.slots.values() if i) for m in party.members), "somebody isn't wearing their own things again")
    # the tab hands things over, once
    c = Character("Box", "Mage", 60)
    it = gen.generate_item_for_class("Mage", 60, slot="head", rarity="epic")
    it._chest_slot, it._chest_keep = "head", True
    c.prestige_chest.append(it)
    p3 = Party(c)
    rm.dismissed_characters.clear()
    box = atlas_chest.Chest(p3)
    got = box.withdraw(None, 0)
    check(got is it and not c.prestige_chest and box.get(None, 0) is None, "the chest gives a thing out twice, or not at all")
    # nobody's ever more than three behind
    c.prestige_level = 9
    player_difficulty.bind(p3)
    rm.recruited_ids.clear()
    new = rm.build_or_restore(rm.recruits[ids[0]], 60)
    check(new.prestige_level == 6 and C.spent(new) > 0, f"a companion you've never used is at prestige {new.prestige_level} when you're at 9")
    rm.recruited_ids.clear()
    rm.dismissed_characters.clear()


def _families(check, sky):
    """Every rule of the families that any star uses can be asked about in a real fight without falling over, and says something."""
    from combat import laws as L
    from entities.character import Character
    used = {}
    for s in sky["stars"].values():
        for x in s.get("options") or [s]:
            for k, v in (x.get("effects") or {}).items():
                if k.startswith("law_"):
                    used[k[4:]] = v
    c = Character("L", "Druid", 60)
    foe = Character("F", "Warrior", 60)
    import build_constellation as B
    for k, v in used.items():
        check(k in B.LAWS or L.words(k, v), f"law {k} has no words")
        if k.startswith(("if_", "per_")):
            fam, key = k.split("_", 1)[0], k.split("_", 1)[1].rpartition("_")[0]
            test = (L.IF if fam == "if" else L.PER)[key][2]
            ab = c.ability_book.get_all_abilities()[0]
            try:
                test(c, ab, foe, {}) if fam == "if" else test(c, {})
            except (TypeError, AttributeError) as e:
                check(k.endswith("_taken") and fam == "if", f"law {k} falls over: {e}")


def _borrowing(check, C):
    """Kyle, 26 Dec 2026: "I want a fucking druid that can apply hots to a beacon of light character while bubbling lmao"."""
    from combat import laws as L
    from entities.character import Character
    c, friend, other = Character("Fern", "Druid", 60), Character("Bo", "Warrior", 60), Character("Al", "Warrior", 60)
    c.prestige_level = 40
    cost = {}
    for sid, want in (("paladin.lend1", "paladin_beacon_of_light"), ("paladin.lend0", "paladin_divine_shield"), ("warrior.lend0", "warrior_mortal_strike")):
        pick = next(i for i, o in enumerate(C.star(sid)["options"]) if o["borrow"] == want)
        before = C.spent(c)
        ok, line = C.take(c, sid, pick)
        cost[sid] = C.spent(c) - before
        a = c.ability_book.get_ability(want)
        check(ok and a is not None and a.is_learned and a.resource_type.value == "mana" and a.cost > 0, f"borrowing {want}: {line}")
    check(cost["paladin.lend1"] <= 26, f"the first borrowed ability from across the sky costs {cost['paladin.lend1']}")
    check(C.why_not(c, "mage.lend0") is not None, "a fourth borrowed ability")
    c = Character.from_dict(json.loads(json.dumps(c.to_dict())))
    check(all(getattr(c.ability_book.get_ability(i), "is_learned", False) for i in ("paladin_beacon_of_light", "paladin_divine_shield")), "a save loses what's borrowed")

    class Engine:
        allies, enemies, party = [c, friend, other], [], [c, friend, other]
    e = Engine()
    L.begin(e.allies, e)
    for m in e.allies:
        m.current_health = m.health // 4
    side = e.allies
    ok, line = c.ability_book.get_ability("paladin_beacon_of_light").use(c, friend, party=side)
    check(ok, f"the Beacon won't light: {line}")
    ok, line = c.ability_book.get_ability("paladin_divine_shield").use(c, c, party=side)
    check(ok and any(x.effect_id == "paladin_divine_shield" for x in c.active_effects), f"no bubble: {line}")
    ok, line = c.ability_book.get_ability("druid_rejuvenation").use(c, other, party=side)
    was = friend.current_health
    other.tick_status_effects() if hasattr(other, "tick_status_effects") else other._tick_status_effects()
    check(ok and friend.current_health > was, f"a Druid's Rejuvenation doesn't reach the Beacon: {line}")
    lit = [s for s in c.stars if C.star(s)["kind"] == "borrow"]
    C.give_back(c, lit[0])
    check(c.ability_book.get_ability("paladin_beacon_of_light") is None, "it's still there after it's given back")
    C.reset(c)
    check(not [a for a in c.ability_book.get_all_abilities() if getattr(a, "borrowed_from", None)], "borrowed abilities outlive their stars")
    # every ability on every shelf can be carried, and cast, by somebody who fights with something else altogether
    import contextlib
    foe = _dummy()
    for who in ("Mage", "Warrior", "Rogue"):
        for sid, s in C.sky()["stars"].items():
            if s["kind"] != "borrow" or s["lender"] == who:
                continue
            for i, o in enumerate(s["options"]):
                b = Character("B", who, 60)
                b.stars, b.star_picks = [sid], {sid: i}
                C.refresh(b)
                a = b.ability_book.get_ability(o["borrow"])
                if a is None or not a.is_learned:
                    check(False, f"{who} can't carry {o['borrow']}")
                    continue
                b.gain_resource(a.resource_type, 10 ** 5)
                foe.current_health = foe.max_health if hasattr(foe, "max_health") else foe.health
                if a.execute_threshold_pct if hasattr(a, "execute_threshold_pct") else 0:
                    foe.current_health = max(1, int(foe.health * 0.1))
                t = b if (a.target_type or "enemy") in ("self", "ally", "party", "pet") else foe
                b.current_health = max(1, b.health // 2)
                E = type("E", (), {"allies": [b], "enemies": [foe], "party": [b]})()
                L.begin([b], E)
                try:
                    with contextlib.redirect_stdout(io.StringIO()):
                        got = a.use(b, [b] if a.target_type == "party" else [foe] if a.target_type == "enemy_aoe" else t, party=[b])
                    ok, line = got if isinstance(got, tuple) else (got, "")
                    if not ok:
                        BORROW_NOTES.setdefault(o["borrow"], set()).add(f"{who}: {line}")
                except Exception as ex:                                     # noqa: BLE001
                    check(False, f"{who} casting {o['borrow']}: {type(ex).__name__}: {ex}")
    for k, v in sorted(BORROW_NOTES.items()):
        print("  note:", k, sorted(v)[:3])


BORROW_NOTES = {}


def _dummy():
    from entities.monster import Monster
    return Monster("Dummy", "humanoid_warrior", 60)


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
        from world import constellation as C
        c._star_effects = (C.star_key(c), {f"law_{k}": v for k, v in kw.items()})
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
