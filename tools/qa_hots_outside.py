"""A heal over time heals when there's no fight on (Kyle, 27 Dec 2026: "also hots dont work out of combat").

    PYTHONPATH=. python3 tools/qa_hots_outside.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from combat.abilities import Ability, is_castable_out_of_combat  # noqa: E402
from combat.status_effects import EffectType  # noqa: E402
from entities.character import Character  # noqa: E402

bad, tried = [], 0
for cls in ("Tideweaver", "Priest", "Druid", "Shaman", "Primalist", "Sun Cleric"):
    p = Character("Healer", cls, 60)
    for a in list(p.ability_book.abilities.values()):
        if getattr(a, "effect_type", None) != "hot" or not is_castable_out_of_combat(a):
            continue
        p.active_effects = [e for e in p._effects() if e.effect_type != EffectType.HOT]
        p.current_health, p.current_mana = 1, p.mana
        a.is_learned = True
        ok, _said = a.use(p, p, in_combat=False)
        hots = [e for e in p._effects() if e.effect_type == EffectType.HOT]
        if not ok or not hots:
            continue
        tried += 1
        before, turns = p.current_health, max(e.duration for e in hots)
        for _ in range(int((turns + 1) * Ability.OVERWORLD_SECONDS_PER_TURN * 10)):
            p.tick_hots_seconds(.1)
        if p.current_health <= before:
            bad.append(f"{cls}'s {a.name} healed nothing")
        if any(e.effect_type == EffectType.HOT for e in p._effects()):
            bad.append(f"{cls}'s {a.name} never ran out")
if tried < 5:
    bad.append(f"only {tried} heals tried")
print("FAIL\n  " + "\n  ".join(bad) if bad else f"PASS: {tried} heals over time heal outside a fight, and run out")
sys.exit(bool(bad))
