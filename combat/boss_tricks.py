"""
Heroic boss tricks: what each heroic boss asks of the party (29 Nov 2026).

Kyle, 29 Nov 2026: "are all heroic bosses identical? Or are there ones that are more physical, more magical, different
gimmicks?" The kits differ (105 heroic bosses hit mostly physical, 152 mostly magic; 83 summon, ~125 lay dispellable
debuffs, 31 heal, 25 shield), but the first heroic pass gave every one the same extra trick, the wind-up. Now each
heroic boss carries the trick that fits what it already is (data/balance/heroic_tricks.json, written by
tools/build_heroic_tricks.py), and a run's last bosses carry two:

    windup      the casters. Gathers its hardest spell, then lets it go on the whole party. A stun, silence or kick
                breaks it (combat/windup.py). Asks: interrupt.
    crush       the bruisers. Raises its weapon over whoever it's fighting, then brings it down: set damage sized to
                the boss's level, so armour and health decide how much it hurts. Nothing interrupts it. Asks: brace (a defensive cooldown), or top them
                up and shield them first, or taunt it onto someone who can take it.
    affliction  the ones that already lay curses, poisons, diseases or hexes. Every few turns it marks two of the
                party with a damage-over-time of its own school that grows each time it lands again. Asks: dispel,
                which means bringing someone who can (a party with no poison cleanse feels a poison boss).

Every hit here is SET damage sized to the boss's level (windup.set_damage), never a share of the victim's health.
Kyle, 29 Nov 2026: "heavy hits are better as set damage, not percentages....otherwise gear is pointless" and "each
tank is different bro. They have to be": armour, dodge, block, absorbs and resistances each answer a different trick.

Numbers: data/balance/monster_difficulty.json, heroic -> windup / crush / affliction. A normal dungeon boss from
level 45 gets the gentle wind-up only (dungeon_ramp -> windup).
"""
import json
import random
from functools import lru_cache
from pathlib import Path

from combat import windup as W
from combat.status_effects import StatusEffect, EffectType

ROOT = Path(__file__).resolve().parent.parent


@lru_cache(maxsize=1)
def assignments():
    try:
        return json.loads((ROOT / "data/balance/heroic_tricks.json").read_text(encoding="utf-8")).get("bosses") or {}
    except (OSError, ValueError):
        return {}


def tricks_of(monster):
    """[(trick, settings)] this monster runs this fight. A boss with its own encounter script (combat/encounters)
    runs that instead."""
    if not getattr(monster, "is_boss", False):
        return []
    import os
    from combat import encounters
    if encounters.scripted(getattr(monster, "name", None)) and os.environ.get("FRONTIER_ENCOUNTERS", "") != "off":
        return []
    if getattr(monster, "_heroic", False):
        from world.difficulty import table
        row = table().get("heroic") or {}
        entry = assignments().get(getattr(monster, "name", None)) or {"tricks": ["windup"]}
        out = []
        for i, t in enumerate(entry.get("tricks") or ["windup"]):
            cfg = row.get(t)
            if cfg:
                cfg = dict(cfg)
                if i:
                    # a last boss's second trick comes round less often than its first (two at full pace walled
                    # even a careful, fully prepared party: 0-33%, tools/sim_endgame.py)
                    cfg["every"] = int(cfg.get("every", 3)) + 2
                if t == "affliction":
                    cfg["dispel"] = entry.get("dispel", "magic")
                out.append((t, cfg))
        return out
    cfg = W.config(monster)
    return [("windup", cfg)] if cfg else []


def _due(monster, key, cfg, turn):
    first, every = int(cfg.get("first", 2)), max(1, int(cfg.get("every", 3)))
    offset = int(cfg.get("offset", 0))
    n = turn - offset
    return n >= first and (n - first) % every == 0


def monster_turn(engine, monster):
    """Run this monster's tricks for its turn. True if a trick used the turn."""
    tricks = tricks_of(monster)
    if not tricks:
        return False
    held = getattr(monster, "_windup", None)
    if held:
        kind = held.get("kind", "windup")
        if held.get("window", 0) > 0:
            return False
        if kind == "crush":
            return _release_crush(engine, monster, held, dict(tricks).get("crush") or {})
        return W.monster_turn(engine, monster)
    monster._trick_turns = getattr(monster, "_trick_turns", 0) + 1
    turn = monster._trick_turns
    # two tricks never start on the same turn: the second runs a turn behind the first
    for i, (kind, cfg) in enumerate(tricks):
        cfg = dict(cfg, offset=i)
        if not _due(monster, kind, cfg, turn):
            continue
        if kind == "windup":
            return _start_windup(engine, monster, cfg)
        if kind == "crush":
            return _start_crush(engine, monster, cfg)
        if kind == "affliction":
            return _afflict(engine, monster, cfg)
    return False


def _start_windup(engine, monster, cfg):
    ability = W._hardest(monster)
    if ability is None:
        return False
    monster._windup = {"ability": ability, "name": ability.name, "window": int(cfg.get("window", 2)), "kind": "windup"}
    engine.combat_log.append(f"{monster.name} begins gathering {ability.name}! Interrupt it, or it hits the whole party.")
    return True


def _start_crush(engine, monster, cfg):
    ability = W._hardest(monster)
    target = engine.default_target_for(monster, commit=False)
    if ability is None or target is None:
        return False
    monster._windup = {"ability": ability, "name": ability.name, "window": int(cfg.get("window", 1)), "kind": "crush",
                       "target": target}
    engine.combat_log.append(f"{monster.name} raises {ability.name} over {target.name}! Brace for it.")
    return True


def _release_crush(engine, monster, held, cfg):
    monster._windup = None
    target = held.get("target")
    if target is None or not target.is_alive():
        target = engine.default_target_for(monster)
    if target is None:
        return True
    before = target.current_health
    target.take_damage(W.set_damage(monster, cfg.get("power", 1.0)), "physical", attacker=monster)
    engine.combat_log.append(f"{monster.name} brings {held['name']} down on {target.name} for "
                             f"{int(before - max(0, target.current_health))}!")
    if not target.is_alive():
        engine.combat_log.append(f"{target.name} has fallen!")
    return True


def _afflict(engine, monster, cfg):
    living = engine.living_allies()
    if not living:
        return False
    school = cfg.get("dispel", "magic")
    victims = random.sample(living, min(int(cfg.get("targets", 2)), len(living)))
    eid = f"heroic_affliction_{school}"
    label = {"curse": "Creeping Curse", "poison": "Seeping Venom", "disease": "Spreading Rot",
             "magic": "Unravelling Hex"}.get(school, "Affliction")
    names = []
    for v in victims:
        tick = W.set_damage(monster, cfg.get("power", 0.05))
        old = next((e for e in getattr(v, "active_effects", []) if getattr(e, "effect_id", None) == eid), None)
        if old is not None:
            # it grows each time it lands again while it's still on them
            tick = int(max(tick, old.potency) * float(cfg.get("growth", 1.5)))
            v._discard_effect(old) if hasattr(v, "_discard_effect") else None
        v.apply_status_effect(StatusEffect(effect_id=eid, name=label, effect_type=EffectType.DOT,
                                           duration=int(cfg.get("duration", 6)), potency=tick,
                                           damage_school="shadow" if school in ("curse", "magic") else "nature",
                                           dispel_type=school, source_name=monster.name))
        names.append(v.name)
    engine.combat_log.append(f"{monster.name} lays {label} on {' and '.join(names)}! Dispel it ({school}) before it "
                             f"grows.")
    return True


def bracing_on(monster):
    """Who this monster's raised crush will land on, or None."""
    held = getattr(monster, "_windup", None)
    return held.get("target") if held and held.get("kind") == "crush" else None
