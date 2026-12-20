"""Potions on the hotbar survive a save (entities/character.py: _bar_out, _take_bar_placeholders, relink_bars).

The bars held the Consumable object itself, which JSON can't write, so with a potion (or food, or a bomb) on any
bar every save failed, quietly (found 19 Dec 2026 by tools/qa_coop_mirror.py). Checks: a character with a potion on
the hotbar and another on an extra slot saves; loading puts the very stacks back on the same slots, even where
loading's own autofill would have filled the slot; a recruit's bar holding one of the hero's potions finds it
through the party; a potion that's gone by the time the save loads leaves an empty slot, not a broken one.

Run: python tools/qa_bar_potions_save.py
"""
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

FAILS = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


def main():
    from entities.character import Character
    from entities.consumable_manager import get_consumable_manager
    from entities.party import Party
    cm = get_consumable_manager()
    hero = Character(name="Kyle", char_class="Shaman", level=24)
    hero.add_consumable(cm.get_consumable("healing_potion_minor", quantity=3))
    hero.add_consumable(cm.get_consumable("healing_potion_standard", quantity=2))
    minor = next(c for c in hero.consumables if c.consumable_id == "healing_potion_minor")
    std = next(c for c in hero.consumables if c.consumable_id == "healing_potion_standard")
    hero.hotbar[9] = minor
    hero.extra_slots[2] = std
    rec = Character(name="Selene", char_class="Priest", level=24)
    rec.hotbar[8] = minor                        # one of the hero's potions on a recruit's bar
    party = Party(hero)
    party.add_member(rec)
    try:
        hj = json.dumps(hero.to_dict())
        pj = json.dumps(party.to_dict())
        ok = True
    except TypeError as exc:
        print(exc)
        ok = False
    check(ok, "a character and party with potions on their bars save")
    if not ok:
        return 1
    hero2 = Character.from_dict(json.loads(hj))
    party2 = Party.from_dict(json.loads(pj), hero2)
    m2 = next(c for c in hero2.consumables if c.consumable_id == "healing_potion_minor")
    s2 = next(c for c in hero2.consumables if c.consumable_id == "healing_potion_standard")
    check(hero2.hotbar[9] is m2 and m2.quantity == 3, "the hotbar potion is back on its slot, the same stack")
    check(hero2.extra_slots[2] is s2, "the extra-slot potion is back too")
    rec2 = next(m for m in party2.members if m.name == "Selene")
    check(rec2.hotbar[8] is m2, "a recruit's bar finds the hero's potion through the party")
    check(all(isinstance(x, (str, type(None))) or hasattr(x, "consumable_id") for x in hero2.hotbar + rec2.hotbar),
          "no placeholder is left on any bar")
    d = json.loads(hj)
    d["consumables"] = [c for c in d["consumables"] if c["consumable_id"] != "healing_potion_minor"]
    hero3 = Character.from_dict(d)
    Party.from_dict({"members": []}, hero3)
    check(not isinstance(hero3.hotbar[9], dict) and getattr(hero3.hotbar[9], "consumable_id", None) is None,
          "a potion gone by load time leaves no broken slot")
    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
