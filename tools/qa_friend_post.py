#!/usr/bin/env python3
"""Letters from friends (world/friend_post.py): how often, who from, what's in them, and an order from start to end.

    PYTHONPATH=.:tools python3 tools/qa_friend_post.py [--show]
"""
import collections
import json
import random
import sys


def main():
    from entities.character import Character
    from entities.party import Party
    from world import friend_post as P
    from world.bond_manager import get_bond_manager
    from world.mail import Mailbox
    from world.market import goods as G
    from world.recipe_manager import get_recipe_info
    bad = []

    def check(ok, what):
        if not ok:
            bad.append(what)
    check(__import__("build_friend_letters").main() == 0, "the letters themselves don't pass")
    bm, rng = get_bond_manager(), random.Random(5)
    folk = list(P.letters())
    kinds, count, prices = collections.Counter(), [], []
    for run in range(12):
        cls = rng.choice(("Druid", "Warrior", "Priest", "Hunter", "Mage", "Paladin"))
        hero = Character("Hero", cls, 5)
        party = Party(hero)
        party.mail = box = Mailbox()
        bm.deeds = 0
        for rid in folk:
            b = bm.get(rid)
            b.stints, b.stage, b.angry, b.last_with_you, b.in_party = 0, 0, False, -10, False
        pals = rng.sample(folk, 6)
        # nobody you haven't been out with ever writes
        for lv in range(5, 16):
            hero.level = lv
            P.process(lv, party, box, rng)
        check(not box.letters, "a stranger wrote")
        for i, rid in enumerate(pals):
            bm.get(rid).stints, bm.get(rid).stage = 1, 2 + i % 3
        hero.known_professions = ["enchanting", "alchemy"]
        n0 = len(box.letters)
        for lv in range(16, 61):
            hero.level = lv
            for p in hero.known_professions:
                hero.profession_skills[p] = min(300, lv * 5)
                for rid in P._ids_of(p):
                    r = get_recipe_info(rid)[1]
                    if r.get("source", "trainer") == "trainer" and r.get("skill_required", 0) <= hero.profession_skills[p]:
                        hero.known_recipes.add(rid)
            if lv % 9 == 0:
                P.note_boss(party, "Archmage Arugal" if lv < 40 else "King Gordok")
            for tick in range(4):
                bm.deeds += 1
                got = P.process(lv * 10 + tick, party, box, rng)
                if got is None:
                    continue
                kind = "cod" if got.cod else "order" if got.order else next(k for k in ("trade", "drop", "big", "miss") if any(x["subject"].split("{")[0][:6].lower() == got.subject[:len(x["subject"].split("{")[0][:6])].lower()
                                                                                                                      for x in P.letters()[P.state(box)["last"]][k]) or k == "miss")
                kinds[kind] += 1
                check("{" not in got.subject + got.body, f"a slot was left in {got.subject!r}")
                check(got.sender in {P_name(rid) for rid in pals}, f"{got.sender} isn't a friend")
                for g in got.goods:
                    item = G.unpack(g)
                    check(G.can_trade(item)[0], f"{G.name(g)} should never be in the post")
                    if g["kind"] == G.GEAR:
                        check((getattr(item, "required_level", 0) or 0) <= hero.level, f"{G.name(g)} is too high for you")
                        check(item.rarity == "rare" or bool(got.cod) == (item.rarity == "epic") or got.kind == "parcel" and not got.cod and getattr(item, "recipe_id", None), f"{G.name(g)} ({item.rarity}) came with {got.cod} to pay")
                        prices.append((G.name(g), item.rarity, hero.level, got.cod))
                if "--show" in sys.argv and run < 3:
                    print(f"  [{hero.level} {cls}] {got.sender}: {got.subject}\n      {got.body}\n      {[G.name(g) + ' x' + str(G.quantity(g)) for g in got.goods]} cod {got.cod} {got.order}")
                # answer it
                if got.order:
                    o = got.order
                    check(not P.send_order(got, party, box, 1.0, rng)[0], "an order was paid for with nothing sent")
                    made = _make(o)
                    check(made is not None, f"nobody can make {o['name']}")
                    if made is None:
                        continue
                    for m in made:
                        hero.add_consumable(m) if o["kind"] == "consumable" else hero.inventory.append(m)
                    ok, line = P.send_order(got, party, box, 1.0, rng)
                    check(ok, f"{o['name']}: {line}")
                    check(P.have(got, hero) == 0 and got.order is None, f"{o['name']} never left your bags")
                    check(any(x.copper == o["pay"] and "{" not in x.body for x in box.letters), "they never paid")
        count.append(len([x for x in box.letters if not x.copper]) - n0)
        back = Mailbox.from_dict(json.loads(json.dumps(box.to_dict())))
        check(back.friends == json.loads(json.dumps(box.friends)) and len(back.letters) == len(box.letters), "a save forgets who wrote")
        said = [x for v in P.state(box)["sent"].values() for x in [v]]
        check(all(len(v) == len(set(v)) for v in said), "somebody sent the same letter twice")
    check(6 <= sum(count) / len(count) <= 15, f"about {sum(count) / len(count):.1f} letters between 16 and 60, and it should be about 11")
    for k in ("trade", "drop", "cod", "order", "big", "miss"):
        check(k in kinds or k == "drop" and prices, f"nobody ever wrote a {k}")
    if "--show" in sys.argv:
        print(kinds, prices)
    # ---- the thank-yous after a quest (world/thank_yous.py): once each, later, and never for what an old save did long ago
    from entities.consumable_manager import get_consumable_manager
    from world import thank_yous as T
    from world.quest import QuestStatus
    from world.quest_manager import get_quest_manager
    qm = get_quest_manager()
    for r in T.rows():
        q = qm.quests.get(r["quest_id"])
        check(q is not None, f"no quest {r['quest_id']}")
        c = get_consumable_manager().get_consumable(*r["gift"])
        check(c is not None and G.can_trade(c)[0], f"{r['quest_id']}: nothing called {r['gift'][0]} to send")
        check(q is None or c is None or c.required_level <= (q.level_max or q.level_min) + 3, f"{r['quest_id']}: {r['gift'][0]} is for somebody much older")
        check("'" in r["body"] and "\u2014" not in r["body"] and 25 <= len(r["body"].split()) <= 90, f"{r['quest_id']}: how it's written")
    box = Mailbox()
    first, *rest = T.rows()
    qm.quests[first["quest_id"]].status = QuestStatus.COMPLETED
    T.process(0, party, box)
    check(not box.letters and not T.process(500, party, box), "a thank-you for something done long ago")
    for r in rest:
        qm.quests[r["quest_id"]].status = QuestStatus.COMPLETED
    T.process(500, party, box)
    check(not box.letters, "a thank-you came at once")
    box = Mailbox.from_dict(box.to_dict())
    check(len(T.process(600, party, box)) == len(rest) and not T.process(700, party, box), "the thank-yous didn't come once each")
    for b in bad[:30]:
        print("  -", b)
    print("letters from friends: " + (f"FAILED ({len(bad)})" if bad else f"OK (about {sum(count) / len(count):.0f} between 16 and 60, from {len(folk)} people who write)"))
    return 1 if bad else 0


def P_name(rid):
    from world.recruit_manager import get_recruit_manager
    return get_recruit_manager().recruits[rid].name


def _make(o):
    from world import friend_post as P
    from world.crafting_manager import get_crafting_manager
    from world.recipe_manager import get_recipe_info
    for t in ("enchanting", "alchemy"):
        for rid in P._ids_of(t):
            r = get_recipe_info(rid)[1]
            if (r.get("output") or {}).get("kind") not in ("consumable", "armor", "weapon", "fixed", "bag"):
                continue
            made = get_crafting_manager()._make_output(r)
            if getattr(made, "name", None) == o["name"]:
                if o["kind"] == "consumable":
                    made.quantity = o["n"]
                return [made]
    return None


if __name__ == "__main__":
    sys.exit(main())
