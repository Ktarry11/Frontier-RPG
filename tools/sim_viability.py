#!/usr/bin/env python3
"""Is every spec of every class viable at every stage of the game? Solo and in a group, through the real engine.

    PYTHONPATH=. python3 tools/sim_viability.py [--mode solo|group|both] [--levels 12,25,38,52,58]
                                               [--fights 4] [--class Rogue] [--role tank|healer|dps]
                                               [--no-talents] [--no-buffs] [--tier geared|under|naked|over]
                                               [--json out.json]

Kyle, 15 Nov 2026: "Are classes viable at each step? 1-15, 16-30, 31-45, and 46-60 ... everything should be
viable. What's the point of 30 classes if 90% of them suck." and "Are fights possible without buffs? Without
professions. How about talents? ... Can every Healer be viable? Every tank? Dps? Is support useful or a waste of
space?"

SOLO   every spec, built for its own role (a healer levels as a healer, a tank as a tank - tools/sim_matrix.build:
       talents for that role, spec gear, its stances and its pet), against 1 and then 2 same-level normal
       creatures from that bracket's open zones. A healer or hybrid heals itself under half health. Reports wins
       and health left. Kyle's open-world target: one monster costs about a third of your health, two is risky.

GROUP  a standard party - Protection Warrior, Holy Priest, Fire Mage, Combat Rogue, Marksmanship Hunter - with the
       spec under test swapped into its role's slot (a tank replaces the Warrior, a healer the Priest, a damage
       or support spec the Hunter), against that bracket's real dungeon bosses at their level. The healer heals
       anyone under 80%, everyone else fights; monsters pick targets off the real threat table, so a tank that
       cannot hold aggro shows up as a dead healer. Reports wins, deaths and turns. A support spec's value is the
       difference it makes: compare its row to a plain damage spec's.

--no-talents builds with no points spent, --no-buffs skips stances, aspects, presences and party buffs.
"""
import argparse
import contextlib
import io
import json
import os
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

TICK, MAX_TICKS = 0.25, 24000
BASE_PARTY = {"tank": "warrior_protection", "healer": "priest_holy",
              "dps": ["mage_fire", "rogue_combat", "hunter_marksmanship"]}
#: Kyle's brackets, and the bosses a group meets in each (dungeon, boss); the party is the boss's level
BRACKETS = [(1, 15), (16, 30), (31, 45), (46, 60)]
#: (dungeon, boss, the dungeon's level - which bracket it belongs to; the fight is at the boss's own level)
BOSSES = [("Ragefire Chasm", "Taragaman the Hungerer", 15), ("Ragefire Chasm", "Bazzalan", 15),
          ("Wailing Caverns", "Lord Pythas", 20), ("Shadowfang Keep", "Archmage Arugal", 23),
          ("Razorfen Kraul", "Agathelos the Raging", 30), ("The Drowning Floor", "Yearmaw", 35),
          ("The Cistern", "The Thirst", 52), ("Khaz Varun, the Black Hollow", "Thane Morrun the Unmade", 54),
          ("The Royal Hive", "Tunnel-King Ruzzak", 56), ("The Emberdeep", "The Caldera", 58)]

BUFFS = True
CONSUMABLES = False
#: How the party plays (29 Nov 2026, tools/sim_endgame.py; Kyle: "not being an idiot and using CC should matter"):
#:   careless  no crowd control, no potions, no cleansing, no interrupts: the rotation and heals, and a defensive only
#:             when it's nearly too late (under 35% health); it never reads a boss's warning
#:   plain     the old behaviour: a stun goes out whenever one is ready, no potions
#:   smart     reads the fight: interrupts a boss's wind-up (combat/windup.py) with a stun, silence or kick, stuns
#:             trash freely but saves its stuns on a boss for the wind-up, drinks a health potion under 35% and a
#:             mana potion under 20%
POLICY = "plain"
POTION_EVERY = 6


def interrupts_of(char):
    """The abilities that break a wind-up (a stun, a silence or a kick), cheapest cooldown first."""
    from combat.windup import breaks
    from combat.status_effects import StatusEffect, EffectType
    out = []
    for a in char.get_learned_abilities():
        mods = getattr(a, "stat_mods", None) or {}
        if getattr(a, "target_type", "enemy") not in (None, "enemy", "single_enemy", "enemy_aoe", "all_enemies"):
            continue
        if (getattr(a, "is_stun", False) or mods.get("silenced") or mods.get("hit_chance_spell", 0) <= -50):
            out.append(a)
    return sorted(out, key=lambda a: getattr(a, "cooldown", 0) or 0)


_POTIONS = {}


def best_potion(kind, level):
    if (kind, level) in _POTIONS:
        return _POTIONS[(kind, level)]
    from entities.consumable_manager import get_consumable_manager
    cm = get_consumable_manager()
    best = None
    for cid in cm.get_all_consumable_ids():
        c = cm.get_consumable(cid)
        if c is None or c.consumable_type != kind:
            continue
        if c is None or (getattr(c, "required_level", 0) or 0) > level:
            continue
        if best is None or c.restore_amount(level) > best.restore_amount(level):
            best = c
    _POTIONS[(kind, level)] = best
    return best


def _dispels(char, school):
    """This character's abilities that remove a debuff of this dispel school."""
    out = []
    for a in char.get_learned_abilities():
        if getattr(a, "effect_type", "") != "dispel":
            continue
        dt = getattr(a, "dispel_type", None)
        dts = dt if isinstance(dt, (list, tuple)) else [dt]
        if school in dts:
            out.append(a)
    return out


def _best_of(pred, level):
    """The highest-level consumable at or under `level` that pred() accepts (cached by pred's name)."""
    key = (getattr(pred, "__name__", str(pred)), level)
    if key in _POTIONS:
        return _POTIONS[key]
    from entities.consumable_manager import get_consumable_manager
    cm = get_consumable_manager()
    best = None
    for cid in cm.get_all_consumable_ids():
        c = cm.get_consumable(cid)
        if c is None or (getattr(c, "required_level", 0) or 0) > level or not pred(cid, c, cm):
            continue
        if best is None or (getattr(c, "required_level", 0) or 0) > (getattr(best, "required_level", 0) or 0):
            best = c
    _POTIONS[key] = best
    return best


def _cure_for(school, level):
    def cure(cid, c, cm, school=school):
        return c.consumable_type == "cure" and (cm.consumables_db.get(cid) or {}).get("cleanse") == [school]
    cure.__name__ = f"cure_{school}"
    return _best_of(cure, level)


def _shield_potion(cid, c, cm):
    spec = (cm.consumables_db.get(cid) or {}).get("apply_effect") or {}
    return c.consumable_type == "status_potion" and (spec.get("absorb") or
                                                      (spec.get("stat_mods") or {}).get("damage_taken_pct", 0) < 0)


def _stagger_bomb(cid, c, cm):
    spec = (cm.consumables_db.get(cid) or {}).get("apply_effect_targets") or {}
    return c.consumable_type == "explosive" and bool(spec.get("is_stun"))


def _prepared_move(actor, engine, chars, H, ints):
    """What a party that came prepared uses from its bags. Returns None, "free" (a potion, no turn) or "turn" (a bomb).

    - a cure, when something on this member is of a school nobody in the party can cleanse;
    - a shielding potion or Steadfastness, when a mechanic says this member must brace and they have no shield up;
    - a stagger bomb, when a cast must be broken and this member has no interrupt of their own."""
    from combat.encounters.base import braced
    living = [c for c in chars if c.is_alive()]
    from combat.status_effects import EffectType
    for e in list(getattr(actor, "active_effects", []) or []):
        school = getattr(e, "dispel_type", None)
        if school is None and e.effect_type == EffectType.DOT and \
                str(getattr(e, "damage_school", "physical") or "physical") == "physical" and getattr(e, "potency", 0):
            school = "bleed"          # a leatherworker's tourniquet; no class cleanses a bleed
        if school in ("poison", "curse", "disease", "magic", "bleed") \
                and e.effect_type in (EffectType.DEBUFF, EffectType.DOT) \
                and (school == "bleed" or not any(_dispels(c, school) for c in living)):
            cure = _cure_for(school, actor.level)
            if cure is not None:
                cure.quantity = 5
                actor.consumable_cooldown = 0
                if cure.use(actor, engine.combat_log):
                    return "free"
    if actor in (H.get("defend") or []) and not braced(actor):
        pot = _best_of(_shield_potion, actor.level)
        if pot is not None:
            pot.quantity = 5
            actor.consumable_cooldown = 0
            if pot.use(actor, engine.combat_log):
                return "free"
    if H.get("interrupt") and not ints:
        bomb = _best_of(_stagger_bomb, actor.level)
        if bomb is not None:
            bomb.quantity = 5
            actor.consumable_cooldown = 0
            if bomb.use(actor, engine.combat_log, enemies=engine.living_enemies()):
                return "turn"
    return None


def smart_move(actor, engine, chars, enemies, ints, potion_turn, turns, plan=None):
    """The smart player's extras before its ordinary turn. True if it spent the turn."""
    from combat.windup import winding
    from combat.boss_tricks import bracing_on
    hp = actor.current_health / max(1, actor.health)
    if turns - potion_turn.get(id(actor), -99) >= POTION_EVERY:
        kind = "health_potion" if hp < 0.35 else (
            "mana_potion" if getattr(actor, "mana", 0) and actor.current_mana / max(1, actor.mana) < 0.2 else None)
        if kind:
            pot = best_potion(kind, actor.level)
            if pot is not None:
                pot.quantity = 5
                if pot.use(actor, []):
                    potion_turn[id(actor)] = turns
    foes = engine.living_enemies() if hasattr(engine, "living_enemies") else [e for e in enemies if e.is_alive()]
    # the tank takes back whatever has walked off it (tools/add_tank_taunts.py)
    if getattr(actor, "_sim_role", None) == "tank":
        for foe in foes:
            if getattr(engine, "_aggro", {}).get(foe) not in (None, actor):
                for a in actor.get_learned_abilities():
                    if (getattr(a, "stat_mods", None) or {}).get("taunt"):
                        if engine.execute_ability(actor, a.ability_id, foe)[0]:
                            return True
    for foe in foes:
        if winding(foe):
            for a in ints:
                if engine.execute_ability(actor, a.ability_id, foe)[0]:
                    return True
    heals, _att, defensives = plan or ([], [], [])
    # a raised crush (combat/boss_tricks.py): the one under it braces, the healer fills them up first
    for foe in foes:
        target = bracing_on(foe)
        if target is None or not target.is_alive():
            continue
        if target is actor:
            for d in defensives:
                # Recklessness sits in the defensives list and makes you take MORE: never brace with it
                if (getattr(d, "stat_mods", None) or {}).get("damage_taken_pct", 0) > 0:
                    continue
                if engine.execute_ability(actor, d.ability_id, actor)[0]:
                    return True
        if getattr(actor, "_sim_role", None) == "healer" and target.current_health < target.health * 0.98:
            for h in heals:
                if engine.execute_ability(actor, h.ability_id, target)[0]:
                    return True
    # an affliction: whoever carries the right cleanse takes it off, worst first
    hit = []
    for c in chars:
        if not c.is_alive():
            continue
        for e in getattr(c, "active_effects", []):
            if str(getattr(e, "effect_id", "")).startswith("heroic_affliction_"):
                hit.append((getattr(e, "potency", 0), c, e.dispel_type))
    # ENCOUNTER SCRIPTS (combat/encounters): what this fight's mechanics ask for right now
    try:
        from combat import encounters as _enc
        H = _enc.hints(engine)
    except Exception:                                               # noqa: BLE001
        H = {"focus": [], "hold": None, "defend": [], "dispel": [], "interrupt": [], "save": [], "mend": []}
    actor._sim_hint = H
    # A PREPARED PARTY (29 Nov 2026 crafting expansion): consumables cover what the line-up can't
    if CONSUMABLES and turns - potion_turn.get(id(actor), -99) >= POTION_EVERY:
        used = _prepared_move(actor, engine, chars, H, ints)
        if used:
            potion_turn[id(actor)] = turns
            if used == "turn":
                return True
    # a mechanic that wants the tank to taunt (Sable's pack, a rampage, Grevan's shove)
    tf = H.get("taunt")
    if tf is not None and tf.is_alive() and getattr(actor, "_sim_role", None) == "tank":
        from combat.encounters.base import is_taunt
        for a in getattr(actor, "abilities", []) or []:
            if is_taunt(a) and engine.execute_ability(actor, a.ability_id, tf)[0]:
                return True
    for foe in H.get("interrupt", []):
        # a cast that can't be stopped (gather(interruptible=False): the Warheart's Ram) only wastes the kick
        held = getattr(foe, "_windup", None)
        if held and held.get("kind") == "cast":
            continue
        if foe.is_alive():
            for a in ints:
                if engine.execute_ability(actor, a.ability_id, foe)[0]:
                    return True
    for ally in H.get("defend", []):
        if not ally.is_alive():
            continue
        from combat.encounters.base import braced
        if braced(ally):
            continue
        if ally is actor:
            for d in defensives:
                if (getattr(d, "stat_mods", None) or {}).get("damage_taken_pct", 0) > 0:
                    continue
                if engine.execute_ability(actor, d.ability_id, actor)[0]:
                    return True
        # a shield on someone who's about to take a big hit, but never instead of the heal a falling ally needs:
        # the old version had the priest shielding a brace target while the tank went under (task 128)
        if any(c.is_alive() and c.current_health < c.health * 0.4 for c in chars if c is not ally):
            continue
        for h in heals:
            if getattr(h, "effect_type", "") in ("absorb", "shield") or getattr(h, "absorb_pct_max_health", 0):
                if engine.execute_ability(actor, h.ability_id, ally)[0]:
                    return True
    # vuln (playbook): someone other than the tank shields or guards them at the peak
    for ally in H.get("save", []):
        if not ally.is_alive() or ally is actor:
            continue
        from combat.encounters.base import is_defensive
        for a in actor.get_learned_abilities():
            ally_cast = getattr(a, "target_type", None) == "ally" or getattr(a, "effect_type", "") in ("absorb", "shield") \
                or getattr(a, "absorb_pct_max_health", 0)
            if ally_cast and is_defensive(a) and engine.execute_ability(actor, a.ability_id, ally)[0]:
                return True
    # absorb (playbook): the healer heals the captive free
    if getattr(actor, "_sim_role", None) == "healer":
        for ally in H.get("mend", []):
            if ally.is_alive():
                for h in heals:
                    if getattr(h, "effect_type", "") in ("absorb", "shield"):
                        continue
                    if engine.execute_ability(actor, h.ability_id, ally)[0]:
                        return True
    # a healer never trades the heal someone needs for a cleanse (18 Dec 2026: the careful healer was cleansing a
    # jumping disease while the tank went under, and careful parties lost fights careless ones won)
    triage = getattr(actor, "_sim_role", None) == "healer" and any(
        c.is_alive() and c.current_health < c.health * 0.4 for c in chars)
    for ally, school in ([] if triage else H.get("dispel", [])):
        if ally.is_alive():
            for a in _dispels(actor, school):
                if engine.execute_ability(actor, a.ability_id, ally)[0]:
                    return True
    # the healer cleanses only while nobody is in danger: a dispel that costs the heal someone needed loses the fight
    if getattr(actor, "_sim_role", None) == "healer" and any(
            c.is_alive() and c.current_health < c.health * 0.5 for c in chars):
        hit = []
    for _p, c, school in sorted(hit, key=lambda x: -x[0]):
        for a in _dispels(actor, school):
            if engine.execute_ability(actor, a.ability_id, c)[0]:
                return True
    return False
#: what each role wants from an elixir, food or oil (--consumables: "what do professions add?")
ROLE_STATS = {"tank": ("stamina", "armor", "defense", "dodge", "parry", "block", "strength", "agility"),
              "healer": ("healing_power", "intellect", "spirit", "mp5", "spell_power"),
              "melee": ("attack_power", "strength", "agility", "crit_chance_physical", "hit_rating"),
              "caster": ("spell_power", "intellect", "crit_chance_spell", "fire_spell_power",
                         "frost_spell_power", "shadow_spell_power", "nature_spell_power", "arcane_spell_power",
                         "holy_spell_power")}


#: How much each point of a consumable's stat is worth to a role (29 Nov 2026). The first version summed every stat
#: at 1, so a tank drank the +110 Attack Power flask over stamina and a Hunter, filed as "ranged dps", took the caster
#: elixirs: +103 spell power and 28 attack power, measured. Rough Classic stat weights: a point of a primary stat is
#: worth about two of attack or spell power.
WEIGHTS = {
    "tank": {"stamina": 4, "armor": 0.3, "defense": 3, "dodge": 20, "parry": 20, "block": 15, "hp5": 2,
             "strength": 1, "agility": 1.5, "attack_power": 0.2},
    "healer": {"healing_power": 1, "intellect": 1.5, "spirit": 1, "mp5": 3, "spell_power": 0.6, "stamina": 0.5},
    "physical": {"attack_power": 1, "strength": 2, "agility": 2.2, "crit_chance_physical": 25, "hit_rating": 2,
                 "stamina": 0.5},
    "caster": {"spell_power": 1, "intellect": 1, "crit_chance_spell": 25, "fire_spell_power": 0.9,
               "frost_spell_power": 0.9, "shadow_spell_power": 0.9, "nature_spell_power": 0.9,
               "arcane_spell_power": 0.9, "holy_spell_power": 0.9, "stamina": 0.5},
}


def consumable_weights(c, role):
    import sim_matrix as M
    from entities.spec_gear import profile
    spec = getattr(c, "_matrix_spec", "")
    real = M.real_role(spec, role)
    if real in ("tank", "healer"):
        return WEIGHTS[real]
    template = (profile(spec) or {}).get("stat_template", "")
    return WEIGHTS["caster" if "caster" in template or template.startswith("int") else "physical"]


def use_consumables(c, role):
    """The best elixir in each slot (battle, guardian, oil), the best meal and the best drink for this character's
    role and level. Meals and drinks count (151 meals and 45 drinks carry a buff_category; only the 8 'food' items
    used to)."""
    from entities.consumable_manager import get_consumable_manager
    cm = get_consumable_manager()
    w = consumable_weights(c, role)
    best = {}
    for cid in cm.get_all_consumable_ids():
        cons = cm.get_consumable(cid)
        cat = getattr(cons, "buff_category", None)
        if cons is None or cons.consumable_type not in ("elixir", "food", "meal", "drink") or not cat:
            continue
        if (cons.required_level or 1) > c.level:
            continue
        score = sum(v * w.get(k, 0) for k, v in (cons.stat_bonuses or {}).items() if isinstance(v, (int, float)))
        if score > best.get(cat, (0, None))[0]:
            best[cat] = (score, cons)
    for cat, (_sc, cons) in best.items():
        try:
            c.apply_consumable_buff(cat, cons)
        except Exception:                                       # noqa: BLE001
            pass
    c._recalculate_derived_stats()
    return {cat: cons.consumable_id if hasattr(cons, "consumable_id") else cons.name for cat, (_s, cons) in best.items()}


def quiet():
    return contextlib.redirect_stdout(io.StringIO())


def bracket_of(level):
    for i, (lo, hi) in enumerate(BRACKETS):
        if lo <= level <= hi:
            return i
    return len(BRACKETS) - 1


def make(spec, role, level, tier, gen):
    import sim_matrix as M
    c = M.build(spec, role, level, tier, gen)
    c.name = spec
    c._sim_role = role
    return c


def posture(chars, engine):
    """Each tank into its tank posture. Run before the buffs and again after them: a caster buff (Mark of the Wild)
    drops a Druid out of Bear Form, so a real player buffs first and shifts last."""
    # THE TANK'S POSTURE, ALWAYS (29 Nov 2026). Defensive Stance, Righteous Fury and the other tank toggles
    # (combat/tank_stance.py) are how a tank holds threat (x3), not an optional buff, and nothing here ever put them
    # up: precast_stances only casts effect_type "buff" in an exclusive group, and a Warrior's stance is
    # Character.set_stance, not an ability. Every group sim until today had its tank in Battle Stance, so a buffed
    # Hunter (Hawk + Trueshot) pulled the boss and the "buffed" party lost more than the unbuffed one.
    with quiet():
        for c in chars:
            if getattr(c, "_sim_role", None) != "tank":
                continue
            if getattr(c, "current_stance", None) is not None:
                c.set_stance("defensive", free=True)
            from combat.tank_stance import TANK_FORMS
            if getattr(c, "current_form", None) not in TANK_FORMS:
                forms = [a for a in c.get_learned_abilities() if getattr(a, "shapeshift_form_id", None) in TANK_FORMS]
                forms.sort(key=lambda a: a.shapeshift_form_id != "dire_bear")
                for a in forms[:1]:
                    a.turns_remaining = 0
                    engine.execute_ability(c, a.ability_id, c)
                    a.turns_remaining = 0
            for a in c.get_learned_abilities():
                if getattr(a, "effect_type", "") == "tank_stance" and not getattr(c, "tank_stance", None):
                    a.turns_remaining = 0
                    engine.execute_ability(c, a.ability_id, c)
                    a.turns_remaining = 0


def prepull(chars, engine):
    """Stances, aspects, forms, then every long party buff anyone carries, on everyone, before the pull."""
    import sim_role_balance as R
    posture(chars, engine)
    if not BUFFS:
        return
    with quiet():
        for c in chars:
            R.precast_stances(c, engine)
        for c in chars:
            for a in c.get_learned_abilities():
                if (a.effect_type == "buff" and getattr(a, "target_type", None) in ("party", "ally")
                        and getattr(a, "buff_scope", None) in ("raid", "party")):
                    targets = chars if a.target_type == "ally" else [c]
                    for t in targets:
                        a.turns_remaining = 0
                        engine.execute_ability(c, a.ability_id, t)
                        if a.target_type == "party":
                            break
                    a.turns_remaining = 0
        if CONSUMABLES:
            for c in chars:
                use_consumables(c, getattr(c, "_sim_role", "dps"))
    posture(chars, engine)
    with quiet():
        for c in chars:
            c.current_health = c.health
            if getattr(c, "mana", 0):
                c.current_mana = c.mana


_PARTY_TARGETING = []


def party_targeting():
    """Aim party-wide abilities at the whole party, as the combat screen does (ui/screens/combat_screen.py hands a
    "party" ability every living ally). The sim called execute_ability with one character, and Ability._recipients
    falls back to the caster when it isn't given a list, so until 29 Nov 2026 every group sim had Fortitude,
    Commanding Shout and Arcane Intellect buffing only their caster and Prayer of Healing healing only the priest."""
    if _PARTY_TARGETING:
        return
    from combat.combat_engine import CombatEngine
    real = CombatEngine.execute_ability

    def execute_ability(self, actor, ability_id, target):
        if not isinstance(target, (list, tuple)):
            book = getattr(actor, "ability_book", None)
            ab = book.get_ability(ability_id) if book is not None and hasattr(book, "get_ability") else None
            if ab is not None and getattr(ab, "target_type", None) == "party" and self.is_ally(actor):
                target = self.living_allies() or [actor]
        return real(self, actor, ability_id, target)
    CombatEngine.execute_ability = execute_ability
    _PARTY_TARGETING.append(real)


def fight(chars, roles, enemies):
    """One fight to its end -> (won, deaths, turns, {name: hp fraction})."""
    party_targeting()
    from combat.combat_engine import CombatEngine
    from entities.party import Party
    from tools.sim_class_balance import plan
    import sim_matrix as M
    party = Party(chars[0])
    for c in chars[1:]:
        party.add_member(c) if hasattr(party, "add_member") else party.members.append(c)
    with quiet():
        engine = CombatEngine(chars[0], enemies[0], party=party, enemies=enemies)
    prepull(chars, engine)
    plans = {}
    for c in chars:
        h, att, _s, dfs = plan(c)
        if M.real_role(getattr(c, "_matrix_spec", ""), roles[id(c)]) in ("melee_dps", "tank"):
            att = [a for a in att if not getattr(a, "requires_ranged_weapon", None)] or att
        form = getattr(c, "current_form", None)
        if form:
            from combat.forms import resource_for_form
            from combat.abilities import ResourceType
            if resource_for_form(form) not in (None, ResourceType.MANA):
                def in_form(a, form=form):
                    rf = getattr(a, "requires_form", None)
                    rf = rf if isinstance(rf, (list, tuple)) else ([rf] if rf else [])
                    return form in rf or a.ability_id.endswith("_attack")
                att = [a for a in att if in_form(a)] or att
                h = [a for a in h if in_form(a)]
                dfs = [a for a in dfs if not getattr(a, "requires_form", None) or in_form(a)]
        plans[id(c)] = (h, att, dfs)
    from tools.sim_class_balance import mana_tools
    tools_of = {id(c): mana_tools(c) for c in chars}
    turns = 0
    last_def = {}
    ints = {id(c): interrupts_of(c) for c in chars}
    potion_turn = {}
    for _ in range(MAX_TICKS):
        with quiet():
            engine.update(TICK)
        if not engine.is_active:
            break
        actor = engine.current_actor
        if actor is None:
            continue
        if actor not in chars:
            with quiet():
                if getattr(actor, "is_monster", False) or actor in enemies:
                    engine.execute_monster_action()
                elif hasattr(engine, "execute_pet_action"):
                    engine.execute_pet_action()
                else:
                    engine._end_turn(actor)
            continue
        turns += 1
        heals, attacks, defensives = plans[id(actor)]
        from combat.encounters.base import is_removed as _removed
        living = [c for c in chars if c.current_health > 0 and not _removed(c)]
        if not living:
            if any(c.current_health > 0 for c in chars):
                with quiet():
                    engine.execute_defend(actor)
                continue
            break
        hurt = min(living, key=lambda c: c.current_health / max(1, c.health))
        healer = roles[id(actor)] == "healer"
        threshold = 0.8 if healer else 0.45
        acted = False
        with quiet():
            if POLICY == "smart":
                acted = smart_move(actor, engine, chars, enemies, ints[id(actor)], potion_turn, turns,
                                   plans[id(actor)])
            if acted:
                pass
            elif heals and hurt.current_health / max(1, hurt.health) < threshold and (healer or hurt is actor):
                for h in heals:
                    if engine.execute_ability(actor, h.ability_id, hurt)[0]:
                        acted = True
                        break
            # DEFENSIVE COOLDOWNS (20 Nov 2026): a player under 60% reaches for Mana Shield, Ice Barrier, Shield
            # Wall. This loop never did (sim_matrix.fight always has), so every solo and group run here measured
            # the squishy classes without the buttons that keep them alive. Same rationing as sim_matrix.
            me = actor.current_health / max(1, actor.health)
            # A SMART TANK KEEPS ITS BIG COOLDOWN FOR THE HIT IT CAN SEE COMING (17 Dec 2026). Reaching for Shield
            # Wall at 60% spent the warrior's one brace (a 10-turn cooldown) on ordinary damage, so it was gone when a
            # warned tank-buster landed: careful play got nothing for it on Grulgash, Ironshell and Brunn. In a boss
            # fight the smart tank waits for the warning (smart_move) and only panics under 30%.
            floor = 0.6
            # A CARELESS PLAYER ONLY PANICS (17 Dec 2026, Kyle: "change the careless"). Pressing a defensive at 60% left
            # careless tanks braced by accident for warned tank-busters, so on Rethilgore, Aldric, Fenris and the Lens
            # careless play scored the same as careful play. Careless parties reach for one only under 35%.
            if POLICY == "careless":
                floor = 0.35
            if POLICY == "smart" and getattr(actor, "_sim_role", None) == "tank" and any(
                    getattr(e, "is_boss", False) and e.is_alive() for e in enemies):
                floor = 0.3
            if not acted and defensives and me < floor and turns - last_def.get(id(actor), -99) >= 4:
                for d in defensives:
                    if engine.execute_ability(actor, d.ability_id, actor)[0]:
                        acted = True
                        last_def[id(actor)] = turns
                        break
            if not acted:
                from tools.sim_class_balance import mana_move
                acted = mana_move(actor, engine, tools_of[id(actor)])
            if not acted:
                foes = engine.enemies_in_reach(actor) if hasattr(engine, "enemies_in_reach") else \
                    [e for e in enemies if e.is_alive()]
                foes = sorted(foes, key=lambda e: not getattr(e, "is_boss", False))
                hint = getattr(actor, "_sim_hint", None) if POLICY == "smart" else None
                if hint:
                    focus = [f for f in hint.get("focus", []) if f in foes]
                    foes = focus + [f for f in foes if f not in focus]
                    # the Fallen Bluff's jobs: one that's this person's own, things to keep off, a move not to repeat, a
                    # boss that heals hurt
                    mine = (hint.get("mine") or {}).get(actor)
                    foes = [f for f in foes if f not in hint.get("leave", []) or f is mine] or foes
                    if mine is not None and mine in foes:
                        foes = [mine] + [f for f in foes if f is not mine]
                    seen = (hint.get("not") or {}).get(actor)
                    if seen:
                        attacks = [a for a in attacks if a.ability_id != seen] or attacks
                        heals = [h for h in heals if h.ability_id != seen]
                    if hint.get("mend_foe") is not None and healer and hurt.current_health > hurt.health * 0.55:
                        for h in heals:
                            if engine.execute_ability(actor, h.ability_id, hint["mend_foe"])[0]:
                                acted = True
                                break
                        if acted:
                            continue
                    if hint.get("dot") is not None and hint["dot"] in foes:
                        # Everliving (Verdan): a damage-over-time must stay on it, so dots go first
                        attacks = sorted(attacks, key=lambda a: a.effect_type not in ("dot", "spell_dot"))
                    if hint.get("hold") == "attack" or actor in (hint.get("hold_for") or []):
                        # told to stop: top someone up if there's a heal, else hold the turn
                        for h in heals:
                            if engine.execute_ability(actor, h.ability_id, hurt)[0]:
                                acted = True
                                break
                        if not acted:
                            engine.execute_defend(actor)
                        continue
                    if hint.get("hold") == "boss":
                        # a wall that hits back (thorns=): leave the boss alone; hit what else is up, or heal
                        foes = [f for f in foes if not getattr(f, "is_boss", False)]
                        if not foes:
                            for h in heals:
                                if engine.execute_ability(actor, h.ability_id, hurt)[0]:
                                    acted = True
                                    break
                            if not acted:
                                engine.execute_defend(actor)
                            continue
                    if hint.get("hold") == "spells":
                        from combat.encounters.base import is_spell as _is_spell
                        attacks = [a for a in attacks if not _is_spell(a)]
                    if hint.get("hold") == "fire":
                        # the Mother Vein's firedamp: no fire while the gas is up
                        from combat.encounters.batch3_north import is_fire as _is_fire
                        attacks = [a for a in attacks if not _is_fire(a)]
                if not foes and engine.is_active and any(e.is_alive() for e in engine.enemies):
                    for h in heals:                          # nothing in reach: patch somebody up, or wait
                        if engine.execute_ability(actor, h.ability_id, hurt)[0]:
                            break
                    else:
                        engine.execute_defend(actor)
                    continue
                if not foes:
                    break
                live = {getattr(fx, "effect_id", None) for fx in foes[0]._effects()} if hasattr(foes[0], "_effects") else set()
                from tools.sim_class_balance import stun_now
                st = stun_now(attacks, foes[0])
                if POLICY == "careless" or (POLICY == "smart" and getattr(foes[0], "is_boss", False)):
                    st = None
                if st is not None and engine.execute_ability(actor, st.ability_id, foes[0])[0]:
                    acted = True
                for a in ([] if acted else attacks):
                    if a.effect_type in ("dot", "spell_dot") and a.ability_id in live:
                        continue
                    if engine.execute_ability(actor, a.ability_id, foes[0])[0]:
                        acted = True
                        break
            if not acted:
                engine.execute_defend(actor)
    won = bool(getattr(engine, "victory", False))
    deaths = sum(1 for c in chars if c.current_health <= 0)
    return won, deaths, turns, {c.name: max(0.0, c.current_health / max(1, c.health)) for c in chars}


# ----------------------------------------------------------------------------------------------- solo
def solo(specs, levels, fights, tier, gen, cm, rng):
    import sim_matrix as M
    out = {}
    for lv in levels:
        pool = M.pool(cm, lv)
        for spec, role in specs:
            row = {}
            for count in (1, 2):
                wins, left, turns = 0, [], []
                for _ in range(fights):
                    try:
                        c = make(spec, role, lv, tier, gen)
                        with quiet():
                            foes = [cm.spawn_creature(rng.choice(pool), level=lv) for _ in range(count)]
                        won, _d, t, hp = fight([c], {id(c): role}, foes)
                    except Exception as e:                       # noqa: BLE001
                        print(f"  {spec} L{lv}: {type(e).__name__}: {e}")
                        won, t, hp = False, 0, {spec: 0}
                    wins += won
                    left.append(hp.get(spec, 0) if won else 0.0)
                    turns.append(t)
                row[count] = (wins / fights, statistics.mean(left), statistics.mean(turns))
            out[(spec, role, lv)] = row
    return out


# ---------------------------------------------------------------------------------------------- group
def bosses_for(level, cm):
    """This level's bracket's bosses, each with the level the party meets it at."""
    b = bracket_of(level)
    out = []
    for cave, boss, dlv in BOSSES:
        info = cm.creatures.get(boss)
        if not info:
            continue
        blv = info["level_range"][1]
        if bracket_of(dlv) == b:
            out.append((cave, boss, blv))
    return out


def group(specs, levels, fights, tier, gen, cm, rng):
    out = {}
    done_brackets = set()
    for lv in levels:
        b = bracket_of(lv)
        if b in done_brackets:
            continue
        done_brackets.add(b)
        targets = bosses_for(lv, cm)
        if not targets:
            print(f"  bracket {BRACKETS[b]}: no dungeon bosses to fight")
            continue
        for spec, role in specs:
            res = []
            for cave, boss, blv in targets:
                for _ in range(fights):
                    slots = [("tank", BASE_PARTY["tank"]), ("healer", BASE_PARTY["healer"])] + \
                            [("dps", s) for s in BASE_PARTY["dps"]]
                    idx = {"tank": 0, "healer": 1, "dps": 4}[role]
                    slots[idx] = (role, spec)
                    try:
                        chars = [make(s, r, blv, tier, gen) for r, s in slots]
                        for i, c in enumerate(chars):
                            c.name = f"{c.name}#{i}"
                        roles = {id(c): r for c, (r, _s) in zip(chars, slots)}
                        with quiet():
                            foe = cm.spawn_creature(boss, level=blv)
                        foe.location_type = "cave"
                        won, deaths, t, _hp = fight(chars, roles, [foe])
                    except Exception as e:                       # noqa: BLE001
                        print(f"  {spec} vs {boss}: {type(e).__name__}: {e}")
                        won, deaths, t = False, 5, 0
                    res.append((boss, won, deaths, t))
            out[(spec, role, b)] = res
    return out


# --------------------------------------------------------------------------------------------- hidden
def hidden(fights, tier, gen, cm, rng):
    """Skull zones, hidden layers and frontier zones: a standard party of 5 and of 3 (tank, healer, mage - a
    friend's group, 15 Nov 2026: "no way an at level group can take on the shoals area") against two of the
    zone's normal creatures and against each of its bosses, at the creature's own level. Reported by KIND -
    never by place (Kyle's standing rule: the game and the reports never say where a hidden zone is)."""
    from world.hidden_zones import creature_kinds
    kinds = {}
    for name, k in creature_kinds().items():
        info = cm.creatures.get(name)
        if info:
            kinds.setdefault(k, []).append((name, info))
    party5 = [("tank", BASE_PARTY["tank"]), ("healer", BASE_PARTY["healer"])] + [("dps", s) for s in BASE_PARTY["dps"]]
    party3 = party5[:3]
    out = {}
    for k in sorted(kinds):
        trash = [(n, i) for n, i in kinds[k] if not i.get("is_boss")]
        bosses = [(n, i) for n, i in kinds[k] if i.get("is_boss")]
        for label, comp in (("party of 5", party5), ("party of 3", party3)):
            for what, pool, count in (("2 trash", trash, 2), ("boss", bosses, 1)):
                if not pool:
                    continue
                wins, deaths = 0, []
                for _ in range(fights):
                    name, info = rng.choice(pool)
                    lv = info["level_range"][1]
                    try:
                        chars = [make(sp, r, lv, tier, gen) for r, sp in comp]
                        for i, c in enumerate(chars):
                            c.name = f"{c.name}#{i}"
                        roles = {id(c): r for c, (r, _s) in zip(chars, comp)}
                        with quiet():
                            foes = [cm.spawn_creature(name if what == "boss" else rng.choice(pool)[0], level=lv)
                                    for _ in range(count)]
                        won, d, _t, _hp = fight(chars, roles, foes)
                    except Exception as e:                       # noqa: BLE001
                        print(f"  {k} {what}: {type(e).__name__}: {e}")
                        won, d = False, len(comp)
                    wins += won
                    deaths.append(d)
                out[(k, label, what)] = (wins / fights, statistics.mean(deaths), len(pool))
    return out


# -------------------------------------------------------------------------------------------- content
#: Kyle, 15 Nov 2026: "We need to test in open world, Dungeons, skull zones (open and dungeon) and frontier zone
#: (open and dungeon) as well. I want this to be exhaustive."
CONTENT = ("dungeon", "skull_open", "skull_dungeon", "frontier_open", "frontier_deep")
HIDDEN_KIND = {"skull_open": "skull_zone", "skull_dungeon": "hidden_layer",
               "frontier_open": "frontier_open", "frontier_deep": "frontier_deep"}
PULL = {"dungeon": 3, "skull_open": 2, "skull_dungeon": 3, "frontier_open": 2, "frontier_deep": 3}


def content_pools(cm):
    """{content: {bracket: {"trash": [...], "boss": [...]}}} from the real tables. Hidden places by kind only."""
    from world.hidden_zones import creature_kinds
    from world.zone_classification import DUNGEONS
    hidden = creature_kinds()
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))
    in_dungeon = set()

    def walk(node, key):
        if isinstance(node, dict):
            if isinstance(node.get("creatures"), dict) and (node.get("name") or key) in set(DUNGEONS):
                in_dungeon.update(node["creatures"])
            for k, v in node.items():
                walk(v, k)
    walk(enc, None)
    pools = {}

    def add(content, name):
        info = cm.creatures.get(name)
        if not info or not info.get("level_range"):
            return
        b = bracket_of(info["level_range"][1])
        kind = "boss" if info.get("is_boss") else "trash"
        pools.setdefault(content, {}).setdefault(b, {"trash": [], "boss": []})[kind].append(name)
    for name in in_dungeon:
        if name not in hidden:
            add("dungeon", name)
    for name, k in hidden.items():
        for content, hk in HIDDEN_KIND.items():
            if k == hk:
                add(content, name)
    return pools


def content(specs, fights, tier, gen, cm, rng, only=None):
    """Every spec in its slot of the standard party, against trash pulls and bosses of every content kind in
    every bracket that has it. -> {(spec, role, content, bracket): {"trash": [won...], "boss": [won...]}}"""
    pools = content_pools(cm)
    out = {}
    for spec, role in specs:
        slots = [("tank", BASE_PARTY["tank"]), ("healer", BASE_PARTY["healer"])] + \
                [("dps", s) for s in BASE_PARTY["dps"]]
        slots[{"tank": 0, "healer": 1, "dps": 4}[role]] = (role, spec)
        for c_kind in CONTENT:
            if only and c_kind not in only:
                continue
            for b, pool in sorted((pools.get(c_kind) or {}).items()):
                cell = {"trash": [], "boss": []}
                for what in ("trash", "boss"):
                    names = pool[what]
                    if not names:
                        continue
                    for _ in range(fights):
                        lead = rng.choice(names)
                        lv = cm.creatures[lead]["level_range"][1]
                        try:
                            chars = [make(sp, r, lv, tier, gen) for r, sp in slots]
                            for i, c in enumerate(chars):
                                c.name = f"{c.name}#{i}"
                            roles = {id(c): r for c, (r, _s) in zip(chars, slots)}
                            picks = [lead] if what == "boss" else [lead] + [rng.choice(names) for _ in range(PULL[c_kind] - 1)]
                            with quiet():
                                foes = [cm.spawn_creature(n, level=cm.creatures[n]["level_range"][1]) for n in picks]
                            for f in foes:
                                if c_kind in ("dungeon", "skull_dungeon", "frontier_deep"):
                                    f.location_type = "cave"
                            won, d, t, _hp = fight(chars, roles, foes)
                        except Exception as e:                   # noqa: BLE001
                            print(f"  {spec} {c_kind} {what}: {type(e).__name__}: {e}")
                            won, d, t = False, 5, 0
                        cell[what].append((won, d, t))
                out[(spec, role, c_kind, b)] = cell
    return out


def trio(specs, fights, tier, gen, cm, rng):
    """A tank, a healer and ONE damage spec - the spec under test in its slot - against its bracket's dungeon
    bosses. In a party of five the other four carry a weak spec; with three, its own output decides the kill.
    -> {(spec, role, bracket): [(boss, won, deaths, turns)]}"""
    pools = content_pools(cm)
    base = [("tank", BASE_PARTY["tank"]), ("healer", BASE_PARTY["healer"]), ("dps", "mage_fire")]
    out = {}
    for spec, role in specs:
        slots = list(base)
        slots[{"tank": 0, "healer": 1, "dps": 2}[role]] = (role, spec)
        for b, pool in sorted((pools.get("dungeon") or {}).items()):
            rows = []
            for boss in sorted(pool["boss"])[:6]:
                lv = cm.creatures[boss]["level_range"][1]
                for _ in range(fights):
                    try:
                        chars = [make(sp, r, lv, tier, gen) for r, sp in slots]
                        for i, c in enumerate(chars):
                            c.name = f"{c.name}#{i}"
                        roles = {id(c): r for c, (r, _s) in zip(chars, slots)}
                        with quiet():
                            foe = cm.spawn_creature(boss, level=lv)
                        foe.location_type = "cave"
                        won, d, t, _hp = fight(chars, roles, [foe])
                    except Exception as e:                       # noqa: BLE001
                        print(f"  {spec} vs {boss}: {type(e).__name__}: {e}")
                        won, d, t = False, 3, 0
                    rows.append((boss, won, d, t))
            out[(spec, role, b)] = rows
    return out


def report_trio(res):
    print("\nTRIO - tank, healer and one damage spec (the one under test in its slot) vs its bracket's bosses")
    by = {}
    for (spec, role, b), rows in res.items():
        wins = sum(1 for r in rows if r[1]) / len(rows)
        won_t = [r[3] for r in rows if r[1]]
        by.setdefault((role, b), []).append((spec, wins, statistics.mean(won_t) if won_t else 0))
    for (role, b), rows in sorted(by.items()):
        med_w = statistics.median(r[1] for r in rows)
        med_t = statistics.median(r[2] for r in rows if r[2]) if any(r[2] for r in rows) else 0
        print(f"\n  {role} {BRACKETS[b]}: median win {med_w:.0%}, median turns to kill {med_t:.0f}")
        for spec, w, t in sorted(rows, key=lambda r: (r[1], -r[2])):
            flag = "  <- behind" if (w < med_w - 0.2 or (t and med_t and t > med_t * 1.35)) else ""
            print(f"     {spec:<30} win {w:>4.0%}  turns {t:>5.1f}{flag}")


def report_content(res):
    """Win rates per spec, and the specs well below their own role on the same content and bracket."""
    by_cell = {}
    for (spec, role, ck, b), cell in res.items():
        for what in ("trash", "boss"):
            if cell[what]:
                w = sum(1 for x in cell[what] if x[0]) / len(cell[what])
                by_cell.setdefault((role, ck, b, what), []).append((spec, w))
    print("\nCONTENT - the standard party's win rate with each spec in its slot (trash pulls / bosses)")
    for (role, ck, b, what), rows in sorted(by_cell.items()):
        ws = [w for _s, w in rows]
        med = statistics.median(ws)
        low = [f"{s} {w:.0%}" for s, w in sorted(rows, key=lambda r: r[1]) if w < med - 0.34]
        print(f"  {ck:<14}{str(BRACKETS[b]):<9}{what:<6}{role:<7} median {med:>4.0%}  range {min(ws):.0%}-{max(ws):.0%}"
              + (f"   BEHIND: {', '.join(low)}" if low else ""))


def main():
    global BUFFS, CONSUMABLES
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", default="both", choices=("solo", "group", "both", "hidden", "content", "trio"))
    ap.add_argument("--content", help="comma list of: " + ",".join(CONTENT))
    ap.add_argument("--levels", default="12,25,38,52,58")
    ap.add_argument("--fights", type=int, default=4)
    ap.add_argument("--class", dest="only_class")
    ap.add_argument("--role", choices=("tank", "healer", "dps"))
    ap.add_argument("--tier", default="geared")
    ap.add_argument("--no-talents", action="store_true")
    ap.add_argument("--no-buffs", action="store_true")
    ap.add_argument("--consumables", action="store_true", help="best elixirs, food and oil for the role")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--json")
    args = ap.parse_args()
    import sim_matrix as M
    import sim_role_balance as R
    from entities.loot_generator import LootGenerator
    from world.creature_manager import CreatureManager
    if args.no_talents:
        R.SPEND_TALENTS = False
    BUFFS = not args.no_buffs
    CONSUMABLES = args.consumables
    random.seed(args.seed)
    rng = random.Random(args.seed)
    gen = LootGenerator()
    with quiet():
        cm = CreatureManager()
    roles = [args.role] if args.role else ["tank", "healer", "dps"]
    specs = M.specs_for(roles, args.only_class)
    levels = [int(x) for x in args.levels.split(",")]
    print(f"{len(specs)} spec-roles, levels {levels}, {args.fights} fights each, tier {args.tier}, "
          f"talents {'off' if args.no_talents else 'on'}, buffs {'off' if args.no_buffs else 'on'}")
    dump = {}
    if args.mode == "trio":
        res = trio(specs, args.fights, args.tier, gen, cm, rng)
        report_trio(res)
        if args.json:
            Path(args.json).write_text(json.dumps({"|".join(map(str, k)): v for k, v in res.items()}), encoding="utf-8")
        return 0
    if args.mode == "content":
        res = content(specs, args.fights, args.tier, gen, cm, rng,
                      only=set(args.content.split(",")) if args.content else None)
        report_content(res)
        if args.json:
            Path(args.json).write_text(json.dumps({"|".join(map(str, k)): v for k, v in res.items()}), encoding="utf-8")
        return 0
    if args.mode == "hidden":
        res = hidden(args.fights, args.tier, gen, cm, rng)
        print(f"\nHIDDEN ZONES - by kind (at the creature's level): wins, mean deaths")
        for (k, label, what), (w, d, n) in sorted(res.items()):
            print(f"  {k:<14}{label:<12}{what:<9}{w:>5.0%}  deaths {d:.1f}   ({n} creatures of this sort)")
        return 0
    if args.mode in ("solo", "both"):
        res = solo(specs, levels, args.fights, args.tier, gen, cm, rng)
        print(f"\nSOLO - 1 mob: win% / health left     2 mobs: win% / health left")
        print(f"{'spec':<30}{'role':<7}" + "".join(f"{'L' + str(lv):>22}" for lv in levels))
        weak = []
        for spec, role in specs:
            cells = []
            for lv in levels:
                r = res.get((spec, role, lv))
                if not r:
                    cells.append(f"{'-':>22}")
                    continue
                w1, h1, _ = r[1]
                w2, h2, _ = r[2]
                flag = "!" if w1 < 0.75 else " "
                if w1 < 0.75:
                    weak.append((spec, role, lv, w1))
                cells.append(f"{w1:>5.0%} {h1:>4.0%} | {w2:>4.0%} {h2:>4.0%}{flag}")
            print(f"{spec:<30}{role:<7}" + "".join(cells))
        print(f"\n{len(weak)} spec-levels win under 75% of single same-level fights:")
        for w in weak:
            print(f"   {w[0]} ({w[1]}) L{w[2]}: {w[3]:.0%}")
        dump["solo"] = {f"{s}|{r}|{lv}": v for (s, r, lv), v in res.items()}
    if args.mode in ("group", "both"):
        res = group(specs, levels, args.fights, args.tier, gen, cm, rng)
        print(f"\nGROUP - the spec in its slot of a standard party, against its bracket's bosses: wins, mean deaths")
        weak = []
        for (spec, role, b), rows in sorted(res.items(), key=lambda kv: (kv[0][2], kv[0][1], kv[0][0])):
            wins = sum(1 for r in rows if r[1]) / len(rows)
            deaths = statistics.mean(r[2] for r in rows)
            per = {}
            for boss, won, d, t in rows:
                per.setdefault(boss, []).append(won)
            detail = "  ".join(f"{bo.split()[0]} {sum(v)}/{len(v)}" for bo, v in per.items())
            flag = "!" if wins < 0.6 else " "
            if wins < 0.6:
                weak.append((spec, role, BRACKETS[b], wins))
            print(f"  {str(BRACKETS[b]):<9}{role:<7}{spec:<30}{wins:>5.0%}{flag} deaths {deaths:.1f}   {detail}")
        print(f"\n{len(weak)} spec-brackets win under 60% of their bracket's bosses:")
        for w in weak:
            print(f"   {w[0]} ({w[1]}) {w[2]}: {w[3]:.0%}")
        dump["group"] = {f"{s}|{r}|{b}": v for (s, r, b), v in res.items()}
    if args.json:
        Path(args.json).write_text(json.dumps(dump), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
