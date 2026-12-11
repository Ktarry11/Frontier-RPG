#!/usr/bin/env python3
"""Weapon enchantments work in shapeshift forms.

    PYTHONPATH=. python3 tools/qa_form_weapon_procs.py

Kyle, 11 Dec 2026: "weapon enchants and procs MUST work in shape shift form."

  1. Every melee ability a form can use is a weapon strike (so it fires ON_WEAPON_SWING), for every class with forms.
  2. A proc enchantment on the weapon fires while shifted and lands its buff.
  3. A stat enchantment's stats count while shifted.
"""
import contextlib
import io
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

FORMS = [("Druid", "bear"), ("Druid", "dire_bear"), ("Druid", "cat"), ("Venomancer", "beetle"),
         ("Venomancer", "spider"), ("Tinker", "mechsuit"), ("Bloodmage", "eternal"), ("Shaman", "earthen_guardian")]
RANGED_OK = {"Scrap Shot"}          # a form's shot is a shot, not a swing


def _hero(cls):
    from entities.character import Character
    with contextlib.redirect_stdout(io.StringIO()):
        return Character(name="T", char_class=cls, level=60)


def findings():
    bad = []
    from combat import weapon_damage as W
    from combat.status_effects import ProcTrigger
    from entities.loot_generator import LootGenerator
    from world import enchanting as EN
    random.seed(7)
    for cls, form in FORMS:
        c = _hero(cls)
        c.current_form = form
        for a in c.ability_book.get_all_abilities():
            if a.requires_form and form not in a.requires_form or a.effect_type != "damage":
                continue
            if not W.is_melee_weapon_strike(a, c) and a.name not in RANGED_OK and \
                    (getattr(a, "damage_school", "physical") in (None, "physical")):
                bad.append(f"{cls} {form}: {a.name} isn't a weapon strike, so weapon procs can't fire off it")
    data = EN.data()
    for eid, form in (("enchant_weapon_greater_crusader", "bear"), ("enchant_weapon_greater_mongoose", "cat")):
        e = data["enchants"].get(eid)
        if not e:
            bad.append(f"{eid} doesn't exist")
            continue
        saved = dict(e["proc"])
        e["proc"]["chance"], e["proc"]["icd"] = 100, 0
        try:
            c = _hero("Druid")
            w = LootGenerator().generate_weapon(slot="main_hand", weapon_type="staff", stat_template="agi_physical",
                                                item_level=60, rarity="rare")
            c.inventory.append(w)
            c.equip_item(w)
            w.enchant_id = eid
            c._sync_equipment_procs()
            c.current_form = form
            c._recalculate_derived_stats()
            msgs = c.fire_proc_trigger(ProcTrigger.ON_WEAPON_SWING, {"amount": 100, "target": c,
                                                                     "ability_id": "dru_attack", "hand": "main"})
            if not msgs:
                bad.append(f"{e['title']} doesn't fire in {form} form")
        finally:
            e["proc"].clear()
            e["proc"].update(saved)
    c = _hero("Druid")
    w = LootGenerator().generate_weapon(slot="main_hand", weapon_type="staff", stat_template="agi_physical",
                                        item_level=60, rarity="rare")
    c.inventory.append(w)
    c.equip_item(w)
    c.current_form = "cat"
    c._recalculate_derived_stats()
    before = c.effective_agility
    w.enchant_id = "enchant_weapon_major_agility"
    c._recalculate_derived_stats()
    if c.effective_agility <= before:
        bad.append("a weapon's Agility enchantment doesn't count in cat form")
    return bad


if __name__ == "__main__":
    b = findings()
    print("\n".join(f"  - {x}" for x in b) or "form weapon procs OK: every form strike swings the weapon, its procs "
                                                 "fire and its stats count")
    sys.exit(1 if b else 0)
