"""
The wind-up: a heroic boss's telegraphed big cast, and what an interrupt is for (29 Nov 2026).

Kyle, 29 Nov 2026: "not being an idiot and using CC should matter. Hard but not impossible. Brains and tactics and
preparing makes it doable." And earlier the same day: "you can't just get lvl 60 and steamroll raids and heroics."

Before this a boss gave CC nothing to do. Bosses are immune to stuns (a friend's playtest, 23 Nov 2026), a silence
held one for a turn, and Kick, Pummel and Counterspell were placeholders because no cast existed to interrupt
(rogue_kick's own design note says so). tools/sim_endgame.py had a fresh level 60 party clearing 100% of heroics.

So, on a heroic boss: every few of its turns it spends one GATHERING its hardest-hitting ability (the log and the
foresight line say so, by name), and on its next turn it lets it go on the whole party, much harder than usual. Any
stun, silence or interrupt that lands on it in between breaks the cast and the turn it spent is wasted. A boss stays
immune to the stun itself; the interrupt is the part that lands. So every class's stuns and kicks have a boss job.

The numbers live in data/balance/monster_difficulty.json, heroic -> windup:
    first   the boss's own turn on which the first wind-up starts
    every   boss turns from one wind-up's start to the next
    power   what the released cast hits each party member for: power x T(L), a geared same-level tank's health at
            the boss's level (set_damage), through the usual armour, resistances, absorbs and defensives. Set damage,
            not a share of the victim's health: Kyle, 29 Nov 2026, "otherwise gear is pointless"
    window  party turns that must pass before it can be let go (a fast boss acting twice in a row made the first
            version unanswerable: gathered and released with nobody able to move in between). If its turn comes
            first it fights on as usual while the cast keeps building.
"""

from combat.status_effects import EffectType


def config(monster):
    """The wind-up settings for this monster, or None if it doesn't wind up. Heroic bosses use heroic -> windup; the
    top normal dungeons' bosses a gentler one (dungeon_ramp -> windup, from its from_level up), so a heroic isn't the
    first place a party meets it."""
    if not getattr(monster, "is_boss", False):
        return getattr(monster, "windup", None) or None
    from world.difficulty import table, in_normal_dungeon
    if getattr(monster, "_heroic", False):
        return (table().get("heroic") or {}).get("windup") or None
    cfg = (table().get("dungeon_ramp") or {}).get("windup")
    if cfg and in_normal_dungeon(monster) and (getattr(monster, "level", 1) or 1) >= int(cfg.get("from_level", 99)):
        return cfg
    return getattr(monster, "windup", None) or None


def _hardest(monster):
    """The ability it gathers: its biggest single hit (the basic attack counts if nothing beats it)."""
    hits = [a for a in getattr(monster, "abilities", []) if getattr(a, "kind", "") == "damage" and a.amount > 0]
    return max(hits, key=lambda a: a.amount) if hits else None


def set_damage(monster, power):
    """A heavy hit's damage: power x T(L), a geared same-level tank's health at the boss's level
    (combat/heal_formula.tank). SET damage, not a share of the victim's health (Kyle, 29 Nov 2026: "heavy hits are better
    as set damage, not percentages....otherwise gear is pointless"): more stamina, armour and resistance all help."""
    from combat.heal_formula import tank
    return max(1, int(float(power) * tank(getattr(monster, "level", 1) or 1) * _worn(monster)))


def _worn(monster):
    """Everybody in Thunvald's level 60, and T(L) only knows the level. A tank has 2.5 times the health in item level 83 that it has in 66, so a hit that's
    meant to be answered has to grow with what the dungeon pays ("hits" in data/balance/monster_difficulty.json's "expansion"; tools/fit_expansion.py)."""
    if getattr(monster, "_mythic", None) is not None:
        from world.mythic import hits                   # (a key has numbers of its own, wherever the dungeon is)
        return hits(monster)
    from world.difficulty import expansion
    return expansion(getattr(monster, "spawn_zone", None), getattr(monster, "_heroic", False), getattr(monster, "is_boss", False), "hits", getattr(monster, "name", None))


def winding(monster):
    """The name of the spell it's gathering (an interruptible wind-up), or None. A raised crush
    (combat/boss_tricks.py) is not a wind-up: nothing interrupts it."""
    held = getattr(monster, "_windup", None)
    return held["name"] if held and held.get("kind", "windup") == "windup" else None


def breaks(effect):
    """Does this incoming effect break a wind-up? A stun, a silence or a kick (a big cut to spell hit)."""
    if effect.effect_type != EffectType.DEBUFF:
        return False
    mods = effect.stat_mods or {}
    return bool(getattr(effect, "is_stun", False) or mods.get("silenced") or mods.get("hit_chance_spell", 0) <= -50)


def interrupt(monster, effect):
    """Called as an effect lands on a monster, before any immunity: break its wind-up if this effect does."""
    held = getattr(monster, "_windup", None)
    if not held or held.get("kind", "windup") != "windup" or not breaks(effect):
        return
    monster._windup = None
    who = getattr(effect, "source_name", "") or "Someone"
    monster._windup_note = f"{who} interrupts {monster.name}! {held['name']} fizzles."


def monster_turn(engine, monster):
    """Run the wind-up part of a monster's turn. True if it used the turn (gathered or released)."""
    cfg = config(monster)
    if not cfg:
        return False
    held = getattr(monster, "_windup", None)
    if held and held.get("window", 0) > 0:
        return False
    if held:
        monster._windup = None
        ability = held["ability"]
        power = cfg.get("power", 0.45)
        if isinstance(power, list):
            # a ramp of [level, share] points (the normal dungeons' gentler wind-up grows with their level)
            from world.difficulty import _ramp_at
            power = _ramp_at(power, getattr(monster, "level", 1) or 1)
        amount = set_damage(monster, power)
        school = getattr(ability, "school", "physical") or "physical"
        engine.combat_log.append(f"{monster.name} unleashes {held['name']} on the whole party!")
        for v in engine.living_allies():
            before = v.current_health
            v.take_damage(amount, school, attacker=monster)
            engine.combat_log.append(f"  {v.name} takes {int(before - max(0, v.current_health))}.")
            if not v.is_alive():
                engine.combat_log.append(f"{v.name} has fallen!")
        return True
    monster._windup_turns = getattr(monster, "_windup_turns", 0) + 1
    n, first, every = monster._windup_turns, int(cfg.get("first", 2)), max(1, int(cfg.get("every", 4)))
    if n < first or (n - first) % every:
        return False
    ability = _hardest(monster)
    if ability is None:
        return False
    monster._windup = {"ability": ability, "name": ability.name, "window": int(cfg.get("window", 2))}
    engine.combat_log.append(f"{monster.name} begins gathering {ability.name}! Interrupt it, or it hits the whole party.")
    return True


def ally_turn_ended(engine):
    """An ally's turn ended: every gathering monster is one party turn closer to letting go."""
    for e in getattr(engine, "enemies", []):
        held = getattr(e, "_windup", None)
        if held and held.get("window", 0) > 0:
            held["window"] -= 1
