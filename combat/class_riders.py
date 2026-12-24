"""
What a class's own marks do when a spell leaves them or spends them (23 Dec 2026).

The Starcaller's whole rotation is Scattered Stars: her small shots leave them, her big ones spend them. Every one of those spells said so, and only
Starsweep did it. The marks live here now, driven by four fields in data/abilities:

    leaves_stack      {"id", "name", "max", "turns", "mods"}   a mark on every enemy the cast hit
    consumes_target_stacks_of + damage_per_stack_pct          (combat/abilities.py) spending them for damage
    mana_per_stack    share of the caster's Mana back for each mark spent
    mana_per_enemy    share of the caster's Mana back for each enemy hit

and by two of the Starcaller's Aspects, read off the caster: the Moonwell doubles what a spent star is worth, and the Goddess turns
each one into healing for the party.
"""
from combat.status_effects import EffectType, StatusEffect

STARS = "starcaller_scattered_stars"
MOONWELL, GODDESS = "starcaller_aspect_of_the_moonwell", "starcaller_aspect_of_the_goddess"
#: each star spent under the Aspect of the Goddess heals everyone for this much of their own health
GODDESS_HEAL = 0.02


def has(who, effect_id):
    return hasattr(who, "_effects") and any(getattr(e, "effect_id", None) == effect_id for e in who._effects())


def star_worth(ability, caster):
    """How much more a spent star is worth to this caster: twice as much under the Aspect of the Moonwell."""
    return 2.0 if ability.consumes_target_stacks_of == STARS and has(caster, MOONWELL) else 1.0


def _living(party):
    return [m for m in (getattr(party, "members", party) or []) if m is not None and m.is_alive()]


def after_cast(ability, caster, party, target, message):
    foes = [f for f in (target if isinstance(target, (list, tuple)) else [target])
            if f is not None and getattr(f, "is_monster", False) and f.is_alive()]
    mark = ability.leaves_stack
    if mark and foes and not str(message).lower().count("miss"):
        for foe in foes:
            foe.apply_status_effect(StatusEffect(
                effect_id=mark["id"], name=mark["name"], effect_type=EffectType.DEBUFF, duration=int(mark.get("turns", 4)),
                stat_mods=dict(mark.get("mods") or {}), source_name=getattr(caster, "name", ""), max_stacks=int(mark.get("max", 5)),
                real_time_seconds=None))
    spent = getattr(ability, "_last_stacks_consumed", 0) or 0
    back = 0.0
    if spent and ability.mana_per_stack:
        back += ability.mana_per_stack * spent * star_worth(ability, caster)
    if foes and ability.mana_per_enemy:
        back += ability.mana_per_enemy * len(foes)
    if back and getattr(caster, "mana", 0) and hasattr(caster, "restore_mana"):
        before = caster.current_mana
        caster.restore_mana(int(caster.mana * back))
        if caster.current_mana > before:
            message = f"{message} {caster.name} gets back {caster.current_mana - before} Mana."
    if spent and ability.consumes_target_stacks_of == STARS and has(caster, GODDESS):
        healed = 0
        for m in _living(party) or [caster]:
            before = m.current_health
            m.heal(int(m.health * GODDESS_HEAL * spent))
            healed += m.current_health - before
        if healed:
            message = f"{message} The Goddess heals the party for {healed}."
    return message
