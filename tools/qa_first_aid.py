#!/usr/bin/env python3
"""First Aid works (tools/build_first_aid.py): bandages heal what they say over three turns, and at once outside a fight; one every 15 turns for each person, and you pick who; they don't touch the potion's wait; the dressings clear what they say; the salts and splints are real.

    PYTHONPATH=.:tools python3 tools/qa_first_aid.py
"""
import contextlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    bad = []

    def check(ok, what):
        if not ok:
            bad.append(what)
    with contextlib.redirect_stdout(io.StringIO()):
        from combat.status_effects import EffectType, StatusEffect
        from entities.character import Character
        from entities.consumable import BANDAGED
        from entities.consumable_manager import get_consumable_manager
        cons = get_consumable_manager()
    recipes = json.loads((ROOT / "data/crafting/recipes.json").read_text(encoding="utf-8"))["professions"]["first_aid"]["recipes"]
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    for rid, r in recipes.items():
        cid = r["output"]["consumable_id"]
        d = cons.consumables_db[cid]
        check(all(m in mats for m in r["inputs"]), f"{r['name']} takes something that isn't there")
        check((r["skill_required"] > 325) == bool(r.get("needs_zone")), f"{r['name']} is shut in the wrong place")
        check((ROOT / f"assets/icons/consumables/{cid}.png").exists(), f"{r['name']} has no picture")
        with contextlib.redirect_stdout(io.StringIO()):
            c = Character("Hero", "Warrior", 60)
        c._recalculate_derived_stats()
        if d["consumable_type"] != "bandage":
            continue
        thing = cons.get_consumable(cid)
        c.current_health = 1
        check(thing.use(c) and c.current_health - 1 >= d["effect_value"] * .99, f"{r['name']} heals {c.current_health - 1} outside a fight, and it says {d['effect_value']}")
        thing = cons.get_consumable(cid)
        c.current_health, c.consumable_cooldown = 1, 4
        c.apply_status_effect(StatusEffect("cut", "A Cut", EffectType.DOT, 9, potency=1, damage_school="physical", real_time_seconds=None))
        c.apply_status_effect(StatusEffect("snake", "Snakebite", EffectType.DOT, 9, potency=1, damage_school="nature", dispel_type="poison", real_time_seconds=None))
        check(thing.use(c, []), f"{r['name']} can't be used while a potion's on its wait")
        check(c.consumable_cooldown == 4, f"{r['name']} changes the potion's wait")
        on = {e.effect_id for e in c.active_effects}
        check(("cut" in on) != ("bleed" in d.get("cleanse", [])) and ("snake" in on) != ("poison" in d.get("cleanse", [])), f"{r['name']} clears the wrong things: {on}")
        check(BANDAGED in on and not cons.get_consumable(cid).can_use(c), f"{r['name']} can be used twice running")
        c.active_effects = [e for e in c.active_effects if e.effect_id not in ("cut", "snake")]
        c.current_health = 1
        for _ in range(3):
            c.tick_status_effects()
        check(abs(c.current_health - 1 - d["effect_value"]) <= max(3, d["effect_value"] * .02), f"{r['name']} heals {c.current_health - 1} in a fight, and it says {d['effect_value']}")
        for _ in range(13):
            c.tick_status_effects()
        check(cons.get_consumable(cid).can_use(c), f"{r['name']} never comes off its wait")
    # in a fight it goes on whoever needs it most, a kit goes round, and food stays in the bag (31 Dec 2026)
    def hero(name, frac):
        with contextlib.redirect_stdout(io.StringIO()):
            h = Character(name, "Warrior", 60)
        h._recalculate_derived_stats()
        h.current_health = max(1, int(h.health * frac))
        return h

    def on(h, what):
        return any(e.effect_id == what for e in h.active_effects)
    a, b, c = hero("Ana", 1.0), hero("Bo", .3), hero("Cy", .6)
    log = []
    check(cons.get_consumable("fa_runecloth_bandage").use(a, log, party=[a, b, c], on=c) and on(c, BANDAGED) and not on(a, BANDAGED) and not on(b, BANDAGED), f"a bandage didn't go on the person who was picked: {log}")
    check(not cons.get_consumable("fa_runecloth_bandage").use(a, log, on=c), "somebody was bandaged twice running")
    check(cons.get_consumable("fa_runecloth_bandage").use(a, log, on=b), "one person's wait stops somebody else's bandage")
    hurt = b.current_health
    b.heal(50)
    check(b.current_health > hurt, "being bandaged stops other healing")
    mark = next(e for e in b.active_effects if e.effect_id == BANDAGED)
    check(mark.duration == 15, f"the wait's {mark.duration} turns")
    for cid, dot in (("fa_icecap_dressing", dict(damage_school="fire")), ("fa_plague_dressing", dict(damage_school="nature", dispel_type="disease")), ("fa_goldthorn_dressing", dict(damage_school="nature", dispel_type="poison"))):
        a, b = hero("Ana", .9), hero("Bo", .3)
        a.apply_status_effect(StatusEffect("ill", "Ill", EffectType.DOT, 9, potency=1, real_time_seconds=None, **dot))
        check(cons.get_consumable(cid).use(b, log, on=a) and not on(a, "ill"), f"{cid} doesn't clear what it says")
    a, b, c = hero("Ana", 1.0), hero("Bo", .3), hero("Cy", 0)
    c.current_health = 0
    kit = cons.get_consumable("fa_surgeons_kit")
    check(kit.use(a, log, party=[a, b, c]) and on(a, BANDAGED) and on(b, BANDAGED) and not on(c, BANDAGED) and kit.quantity == 0, "a field kit doesn't go round the party")
    a, b = hero("Ana", .3), hero("Bo", .3)
    was = a.current_health, b.current_health
    check(cons.get_consumable("fa_surgeons_kit").use(a, party=[a, b]) and a.current_health > was[0] and b.current_health > was[1], "a field kit outside a fight doesn't heal everybody")
    for row in cons.consumables_db.values():
        if row["consumable_type"] in ("meal", "drink", "food"):
            h = hero("Ana", .5)
            h.level = 60
            food = cons.get_consumable(row["consumable_id"])
            check(not food.use(h, []) and food.quantity == 1, f"{row['name']} can be eaten in a fight")
    import world.challenges as CH
    was_on, CH.on = CH.on, lambda what, *a, **k: what == "dry"
    check(not cons.get_consumable("fa_runecloth_bandage").can_use(hero("Ana", .5)), "Dry Throat lets bandages through")
    CH.on = was_on
    # and a recruit reaches for one by themselves
    from types import SimpleNamespace as NS
    from combat.autoplay import Turn
    a, b = hero("Ana", 1.0), hero("Bo", .3)
    turn = Turn.__new__(Turn)
    turn.actor, turn.engine = a, NS(living_allies=lambda: [a, b], pets=[], party=None, combat_log=[])
    a.consumables = [cons.get_consumable("fa_runecloth_bandage")]
    check(not turn.bandage(), "a recruit used a bandage that wasn't on their hotbar")
    a.hotbar[3] = a.consumables.pop()
    check(turn.bandage() and on(b, BANDAGED) and a.hotbar[3] is None, "a recruit with a bandage on their hotbar lets their friend bleed")
    taught = sum(r["source"] == "trainer" for r in recipes.values())
    check(.35 <= taught / len(recipes) <= .6, f"{taught} of {len(recipes)} are taught")
    for b in bad:
        print("  -", b)
    print(f"First Aid: {len(recipes)} recipes, {'OK' if not bad else 'FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
