#!/usr/bin/env python3
"""First Aid works (tools/build_first_aid.py): bandages heal what they say over three turns, and at once outside a fight; one every six turns; they don't touch the potion's wait; the dressings clear what they say; the salts and splints are real.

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
        for _ in range(4):
            c.tick_status_effects()
        check(cons.get_consumable(cid).can_use(c), f"{r['name']} never comes off its wait")
    taught = sum(r["source"] == "trainer" for r in recipes.values())
    check(.35 <= taught / len(recipes) <= .6, f"{taught} of {len(recipes)} are taught")
    for b in bad:
        print("  -", b)
    print(f"First Aid: {len(recipes)} recipes, {'OK' if not bad else 'FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
