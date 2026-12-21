#!/usr/bin/env python3
"""Two things that were wrong until 21 Dec 2026 and that nothing noticed.

    PYTHONPATH=. python3 tools/qa_stat_conversions.py

1. "Increases your spell power by 15% of your Intellect" paid twice: Character._apply_stat_conversions folded it in,
   and an older pass at the end of the recalculation paid it all again. About 100 talents gave double what they said.
   Each target is checked on a bare level 60 character with a 100% conversion: the sheet must move by exactly what
   the same number of points from gear moves it.
2. A Felguard's strikes cost energy and it had a mana pool, so a level 50 Warlock crashed the game on its first swing.
   Every pet must own the pool each of its abilities spends.
"""
import contextlib
import io
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

#: conversion target -> (the sheet's attribute, the pool key and amount one converted point must equal)
TARGETS = {
    "attack_power": ("attack_power", "attack_power", 1.0),
    "ranged_ap": ("ranged_attack_power", "ranged_attack_power", 1.0),
    "spell_power": ("spell_power", "spell_power", 1.0),
    "spell_damage": ("spell_power", "spell_power", 1.0),
    "healing_power": ("healing_power", "healing_power", 1.0),
    "armor": ("armor", "armor", 1.0),
    "block_value": ("block_value", "block_value", 1.0),
    "crit_chance_spell": ("crit_chance_spell", "crit_chance_spell", 0.1),
    "crit_chance": ("crit_chance_physical", "crit_chance_physical", 0.1),
    "haste": ("haste", "haste", 0.1),
}


def _sheet(cls, attr, effects):
    from entities.character import Character
    c = Character("Check", cls, level=60)
    c.get_talent_effects = lambda: dict(effects)
    if not c.talent_trees:
        c.talent_trees = {"_": None}
    c._recalculate_derived_stats()
    return getattr(c, attr), c.effective_spirit


def findings():
    out = []
    with contextlib.redirect_stdout(io.StringIO()):
        for target, (attr, key, per) in TARGETS.items():
            base, spirit = _sheet("Mage", attr, {})
            got, _ = _sheet("Mage", attr, {f"{target}_from_spirit_pct": 1.0})
            want, _ = _sheet("Mage", attr, {key: spirit * per})
            if got - base <= 0 or abs((got - base) - (want - base)) > max(1.5, 0.02 * abs(want - base)):
                out.append(f"{target}_from_spirit_pct moves {attr} by {got - base:.2f}, the same points move it "
                           f"{want - base:.2f}")
        from combat.pet_templates import PET_TEMPLATES
        from entities.character import Character
        from entities.pet import Pet
        owner = Character("Owner", "Warlock", level=60)
        for t in PET_TEMPLATES:
            p = Pet("x", t, owner, 60)
            for a in p.ability_book.get_all_abilities():
                rt = getattr(a.resource_type, "value", a.resource_type)
                if not hasattr(p, f"current_{rt}"):
                    out.append(f"pet {t}: {a.name} spends {rt} and the pet has no {rt}")
    return out


if __name__ == "__main__":
    bad = findings()
    print("\n".join(bad) or "stat conversions: OK")
    sys.exit(1 if bad else 0)
