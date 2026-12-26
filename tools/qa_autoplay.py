#!/usr/bin/env python3
"""Companions who fight alone (combat/autoplay.py): off unless it's asked for, and every spec can do it.

    PYTHONPATH=.:tools python3 tools/qa_autoplay.py

Kyle, 25 Dec 2026: "I can not stress enough how this can be activated or deactivated. Since I'd never personally want my characters
automatically controlled."
"""
import random
import sys

import sim_autoplay as A
import sim_endgame as SE
import sim_role_balance as R
import sim_viability as V


def main():
    from combat import autoplay
    from entities.character import Character
    from entities.party import Party
    bad = []

    def check(ok, what):
        if not ok:
            bad.append(what)
    hero, pal = Character("Hero", "Warrior", 20), Character("Pal", "Priest", 20)
    pal.recruit_id = "ama_priest"
    party = Party(hero)
    party.add_member(pal)
    check(not autoplay.allowed(hero) and not pal.fights_alone, "it's on for a new character")
    pal.fights_alone = True
    check(not autoplay.is_on(pal, hero), "a companion can fight alone with the Menu's switch off")
    autoplay.allow(hero, party, True)
    check(autoplay.is_on(pal, hero), "a companion set to fight alone doesn't")
    hero.fights_alone = True
    check(not autoplay.is_on(hero, hero), "your own character can be played for you")
    back = Character.from_dict(pal.to_dict())
    check(back.fights_alone and Character.from_dict(hero.to_dict()).companions_may_fight_alone, "a save forgets it")
    old = hero.to_dict()
    for k in ("fights_alone", "companions_may_fight_alone"):
        old.pop(k)
    check(not Character.from_dict(old).companions_may_fight_alone, "an old save turns it on")

    class Engine:
        player = hero
    check(autoplay.acting_alone(Engine, pal), "the turn isn't theirs")
    e = Engine()
    autoplay.take_back(e, pal)
    check(not autoplay.acting_alone(e, pal), "you can't take somebody back in a fight")
    autoplay.take_back(e, pal)
    check(autoplay.acting_alone(e, pal), "you can't hand them back")
    autoplay.allow(hero, party, False)
    check(not pal.fights_alone, "turning it off leaves somebody set to it")

    # everybody can: each spec takes its turns in a real fight, at a low level and at 60
    with SE.quiet():
        from entities.loot_generator import LootGenerator
        from world.creature_manager import CreatureManager
        cm, gen = CreatureManager(), LootGenerator()
    real, V.fight = V.fight, A.by_themselves
    specs = sorted(R.SPEC_ROLES)
    random.Random(3).shuffle(specs)
    won = n = 0
    for level, boss in ((18, "Sporeback the Bloated"), (60, "Lorekeeper Polkelt")):
        for i in range(0, len(specs), 5):
            five = (specs[i:i + 5] + specs[:5])[:5]
            SE.PARTY = [(("tank" if "tank" in R.roles_of(s) else "healer" if "healer" in R.roles_of(s) else "dps"), s) for s in five]
            try:
                w, _d, _t = SE.one(cm, gen, boss, level, False, "green_buffed", rep=i, party_level=level)
                won, n = won + w, n + 1
            except Exception as exc:                                # noqa: BLE001
                bad.append(f"level {level}, {', '.join(five)}: {type(exc).__name__}: {exc}")
    V.fight = real
    for b in bad:
        print("  -", b)
    print("companions who fight alone: " + (f"FAILED ({len(bad)})" if bad else f"OK (off until it's asked for; {len(specs)} specs, {won} of {n} fights won)"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
