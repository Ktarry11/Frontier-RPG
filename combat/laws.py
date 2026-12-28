"""The constellation's rules that a number in the talent pool can't say (tools/build_constellation.py LAWS has the words for each).

A star carries "law_<name>": n in its effects (world/constellation.py), so it's read out of the same pool as a talent. What a rule has to
remember lives in char._law, new for every fight (`begin`), and nothing here changes anything unless the character has stars.

  power    what the rules do to a hit or a heal (Ability._damage_multiplier). Only looks: it's asked for tooltips too.
  cost     what they do to a price (Ability.talented_cost)
  after    an ability's been used: count it, take the blood, heal for the kill (Ability._use_core)
  taken    a hit on its way in (Character.take_damage)
  turn     somebody's turn is over (Character.restore_resources_between_turns)
  tick     one of their damage or healing over time effects has ticked (StatusEffectMixin._tick_status_effects)

WHOLE FAMILIES OF RULES (Kyle, 26 Dec 2026: "massively complex and make entirely new builds"). A key says its own rule:
  law_if_<when>_<what>    n% while something's so (IF)            law_per_<count>_<what>    n% for each of something (PER)
<what> is dmg (damage dealt), heal (healing done) or taken (damage taken, less of it). The rest are named one by one below (REST).
"""
import random

AREA = ("enemy_aoe", "all_enemies")
#: the most hits, turns or deaths that a growing rule counts
FIVE, FOUR = 5, 4
BLOOD = 0.02
HEALER = None                       # whoever's healing right now, so that a full ally knows whose spare healing it is


def _absorbing(c):
    return any((getattr(e, "absorb", 0) or 0) > 0 for e in getattr(c, "active_effects", None) or ())


def _kind(e):
    return getattr(getattr(e, "effect_type", None), "value", getattr(e, "effect_type", None))


def _mine(e, c):
    return getattr(e, "source_caster", None) is c or getattr(e, "source_name", None) == getattr(c, "name", None)


def _foes(c):
    return [x for x in getattr(_st(c).get("engine"), "enemies", None) or () if x is not None and x.is_alive()]


def _side(c):
    return [x for x in getattr(_st(c).get("engine"), "allies", None) or (c,) if x is not None]


def _pool(c):
    """How full their main resource is, 0 to 1."""
    from combat.abilities import get_class_resource
    try:
        r = get_class_resource(c.char_class)
        top = c.get_resource_max(r)
        return c.get_resource(r) / top if top else 1.0
    except Exception:                                   # noqa: BLE001
        return 1.0


def _held(c, slot="main_hand"):
    slots = getattr(getattr(c, "equipment", None), "slots", None) or {}
    return slots.get(slot)


def _two_hander(c):
    if _held(c, "two_hand") is not None:
        return True
    w = str(getattr(_held(c), "weapon_type", "") or "")
    return w.endswith("_2h") or w in ("staff", "polearm")


def _shield(c):
    return str(getattr(_held(c, "off_hand"), "weapon_type", "") or "") == "shield"


def _pets(c):
    return [p for p in getattr(c, "all_pets", None) or () if getattr(p, "is_alive", lambda: True)()]


def _bad_on(t):
    return [e for e in getattr(t, "active_effects", None) or () if _kind(e) in ("dot", "debuff")]


def _phys(a):
    return a is not None and str(getattr(a, "damage_school", None) or "physical") == "physical" and getattr(a, "effect_type", "") in ("damage", "ranged_damage", "dot")


def _row(c):
    from combat.rows import row_of
    return row_of(c)


def _boss(t):
    return bool(getattr(t, "is_boss", False))


def _speed(a):
    return "instant" if getattr(a, "is_instant", False) else str(getattr(a, "cast_speed", "") or "medium")


#: when: (how it's said, which of d(mg) h(eal) t(aken) it can be about, the test (who, ability, target, state))
IF = {
    "hurt": ("while you're below 50% health", "dht", lambda c, a, t, s: _share(c) < .5),
    "hale": ("while you're above 80% health", "dht", lambda c, a, t, s: _share(c) > .8),
    "early": ("in the first 3 turns of a fight", "dht", lambda c, a, t, s: s.get("turns", 0) < 3),
    "late": ("after the fifth turn of a fight", "dht", lambda c, a, t, s: s.get("turns", 0) >= 5),
    "duel": ("while only one enemy is standing", "dht", lambda c, a, t, s: len(_foes(c)) == 1),
    "crowd": ("while 3 or more enemies are standing", "dht", lambda c, a, t, s: len(_foes(c)) >= 3),
    "shielded": ("while something on you is absorbing damage", "dht", lambda c, a, t, s: _absorbing(c)),
    "mending": ("while a heal over time is on you", "dht", lambda c, a, t, s: any(_kind(e) == "hot" for e in c.active_effects)),
    "dry": ("while your main resource is below 30%", "dht", lambda c, a, t, s: _pool(c) < .3),
    "brim": ("while your main resource is above 80%", "dht", lambda c, a, t, s: _pool(c) > .8),
    "form": ("while you're in a form or a tank stance", "dht", lambda c, a, t, s: bool(getattr(c, "current_form", None) or getattr(c, "tank_stance", None)
                                                                                       or getattr(c, "guardian_stance_active", False) or getattr(c, "current_mechsuit", False))),
    "pet": ("while you have a pet or a summon out", "dht", lambda c, a, t, s: bool(_pets(c))),
    "dual": ("while you hold two weapons", "dht", lambda c, a, t, s: bool(getattr(c, "is_dual_wielding", False))),
    "great": ("while you hold a two-handed weapon", "dht", lambda c, a, t, s: _two_hander(c)),
    "board": ("while you hold a shield", "dht", lambda c, a, t, s: _shield(c)),
    "fallen": ("while one of your allies is down", "dht", lambda c, a, t, s: any(not x.is_alive() for x in _side(c))),
    "needed": ("while one of your allies is below 40% health", "dht", lambda c, a, t, s: any(x.is_alive() and _share(x) < .4 for x in _side(c) if x is not c)),
    "ailing": ("while something harmful is on you", "dht", lambda c, a, t, s: bool(_bad_on(c))),
    # to somebody
    "fresh_foe": ("to enemies above 80% health", "d", lambda c, a, t, s: t is not None and _share(t) > .8),
    "marked": ("to enemies with one of your debuffs on them", "d", lambda c, a, t, s: any(_kind(e) == "debuff" and _mine(e, c) for e in _bad_on(t))),
    "piled": ("to enemies with 3 or more harmful effects on them", "d", lambda c, a, t, s: len(_bad_on(t)) >= 3),
    "stunned": ("to enemies that are stunned", "d", lambda c, a, t, s: any(getattr(e, "is_stun", False) for e in _bad_on(t))),
    "boss": ("to bosses", "d", lambda c, a, t, s: _boss(t)),
    "small": ("to enemies that aren't bosses", "d", lambda c, a, t, s: t is not None and not _boss(t)),
    "tended": ("on allies who already have one of your heals over time", "h", lambda c, a, t, s: any(_kind(e) == "hot" and _mine(e, c) for e in getattr(t, "active_effects", None) or ())),
    "own": ("on yourself", "h", lambda c, a, t, s: t is c),
    "warded": ("on allies with something on them that's absorbing damage", "h", lambda c, a, t, s: t is not None and _absorbing(t)),
    # with something
    "change": ("when you use a different ability from the one before", "dh", lambda c, a, t, s: s.get("last") not in (None, a.ability_id)),
    "again": ("when you use the same ability twice in a row", "dh", lambda c, a, t, s: s.get("last") == a.ability_id),
    "after_heal": ("with a damaging ability right after a heal", "d", lambda c, a, t, s: s.get("did") == "heal"),
    "after_hit": ("with a heal right after a damaging ability", "h", lambda c, a, t, s: s.get("did") == "dmg"),
    "borrowed": ("with abilities that you've borrowed from another class", "dh", lambda c, a, t, s: bool(getattr(a, "borrowed_from", None))),
    "swift": ("with instant abilities", "dh", lambda c, a, t, s: _speed(a) == "instant"),
    "slow": ("with slow abilities", "dh", lambda c, a, t, s: _speed(a) == "long"),
    "rare": ("with abilities that have a cooldown of 3 turns or more", "dh", lambda c, a, t, s: (a.cooldown or 0) >= 3),
    "plain": ("with abilities that have no cooldown", "dh", lambda c, a, t, s: (a.cooldown or 0) <= 0),
    "spell_after_blade": ("with a spell right after a physical ability", "dh", lambda c, a, t, s: s.get("phys") is True and not _phys(a)),
    "blade_after_spell": ("with a physical ability right after a spell", "d", lambda c, a, t, s: s.get("phys") is False and _phys(a)),
    # twelve more (27 Dec 2026, Kyle: "add in an additional 3000+ outwards AND inwards")
    "clean": ("until the first time you're hit in a fight", "dht", lambda c, a, t, s: s.get("scars", 0) == 0),
    "weary": ("after the tenth turn of a fight", "dht", lambda c, a, t, s: s.get("turns", 0) >= 10),
    "lone": ("while nobody's fighting beside you", "dht", lambda c, a, t, s: not any(x is not c and x.is_alive() for x in _side(c))),
    "whole": ("while everybody in your party is above 80% health", "dht", lambda c, a, t, s: all(_share(x) > .8 for x in _side(c))),
    "front": ("while you stand in the front row", "dht", lambda c, a, t, s: _row(c) == "front"),
    "back": ("while you stand in the back row", "dht", lambda c, a, t, s: _row(c) == "back"),
    "blessed": ("while 4 or more helpful effects are on you", "dht", lambda c, a, t, s: PER["gifts"][2](c, s) >= 4),
    "winded": ("to enemies below 50% health", "d", lambda c, a, t, s: t is not None and _share(t) < .5),
    "low_friend": ("on allies below 50% health", "h", lambda c, a, t, s: t is not None and _share(t) < .5),
    "debut": ("the first time you use each ability in a fight", "dh", lambda c, a, t, s: a.ability_id not in s.get("used", ())),
    "wide": ("with abilities that hit more than one target", "dh", lambda c, a, t, s: getattr(a, "target_type", "") in AREA + ("party", "all_allies", "ally_aoe")),
    "narrow": ("with abilities that have one target", "dh", lambda c, a, t, s: getattr(a, "target_type", "") not in AREA + ("party", "all_allies", "ally_aoe")),
    "prism": ("with a different kind of damage from the last kind you dealt", "d", lambda c, a, t, s: s.get("school") not in (None, str(getattr(a, "damage_school", None) or "physical"))),
}
#: count: (how it's said, the most that count, the count (who, state))
PER = {
    "hots": ("for each of your heals over time on the party", 6, lambda c, s: sum(1 for x in _side(c) for e in getattr(x, "active_effects", None) or () if _kind(e) == "hot" and _mine(e, c))),
    "dots": ("for each of your damage over time effects on your enemies", 6, lambda c, s: sum(1 for x in _foes(c) for e in getattr(x, "active_effects", None) or () if _kind(e) == "dot" and _mine(e, c))),
    "foes": ("for each enemy that's standing", 5, lambda c, s: len(_foes(c))),
    "friends": ("for each ally that's standing", 4, lambda c, s: sum(1 for x in _side(c) if x is not c and x.is_alive())),
    "pets": ("for each pet or summon you have out", 4, lambda c, s: len(_pets(c))),
    "turns": ("for each turn you've taken in the fight", 10, lambda c, s: s.get("turns", 0)),
    "kinds": ("for each different ability you've used in the fight", 8, lambda c, s: len(s.get("used", ()))),
    "crits": ("for each critical strike you've landed in the fight", 8, lambda c, s: s.get("crits", 0)),
    "scars": ("for each time you've been hit in the fight", 10, lambda c, s: s.get("scars", 0)),
    "mended": ("for each heal you've cast in the fight", 8, lambda c, s: s.get("mended", 0)),
    "borrowed": ("for each ability that you've borrowed", 3, lambda c, s: s.get("borrows", 0)),
    "classes": ("for each other class whose stars you've lit", 5, lambda c, s: s.get("classes", 0)),
    "gifts": ("for each helpful effect on you", 8, lambda c, s: sum(1 for e in c.active_effects if _kind(e) in ("buff", "hot") and not str(e.effect_id).startswith(("star_proc_", "talent_proc")))),
    "curses": ("for each of your debuffs on your enemies", 6, lambda c, s: sum(1 for x in _foes(c) for e in getattr(x, "active_effects", None) or () if _kind(e) == "debuff" and _mine(e, c))),
    "worries": ("for each ally below 60% health", 4, lambda c, s: sum(1 for x in _side(c) if x is not c and x.is_alive() and _share(x) < .6)),
    "fallen_foes": ("for each enemy that's died in the fight", 5, lambda c, s: _dead(c)),
    "empty": ("for each tenth of your main resource that you've spent", 9, lambda c, s: int((1 - _pool(c)) * 10)),
    "wounds": ("for each tenth of your health that you've lost", 9, lambda c, s: int((1 - _share(c)) * 10)),
    "schools": ("for each kind of damage you've dealt in the fight", 5, lambda c, s: len(s.get("schools", ()))),
}
WHAT = {"dmg": ("You deal {n}% more damage", ""), "heal": ("You heal for {n}% more", ""), "taken": ("You take {n}% less damage", "")}
#: the ones with a hook of their own: how each is said
REST = {
    "burn": "{n}% of your healing also burns the enemy with the least health, as Holy damage.",
    "mend": "{n}% of your damage also heals the most hurt ally.",
    "thorns": "{n}% of the damage you take is dealt back to whoever dealt it.",
    "overkill": "When you kill an enemy, another one takes {n}% of the blow that did it.",
    "selfish": "{n}% of your healing on other people heals you as well.",
    "recall": "An ability you use has a {n}% chance to be ready again at once.",
    "refund": "An ability you use has a {n}% chance to give back what it cost.",
    "opening_shield": "You start each fight with a shield that absorbs {n}% of your maximum health.",
    "opening_pool": "You start each fight with {n}% more of your main resource.",
    "second_wind": "Once a fight, when you end your turn below 35% health, you heal for {n}% of your maximum health.",
    "pulse": "At the end of each of your turns, the most hurt ally heals for {n}% of your maximum health.",
    "party_dmg": "Everybody in your party deals {n}% more damage.",
    "party_heal": "Everybody in your party heals for {n}% more.",
    "party_taken": "Everybody in your party takes {n}% less damage.",
    "beacon_ticks": "Your heals over time heal your Beacon of Light target for {n}% more.",
}


def words(name, n):
    """What a rule of one of the families does, in a sentence, or None."""
    if name in REST:
        return REST[name].format(n=n)
    head, _, what = name.rpartition("_")
    fam, _, key = head.partition("_")
    if what not in WHAT:
        return None
    if fam == "if" and key in IF and what[0] in IF[key][1]:
        return f"{WHAT[what][0].format(n=n)} {IF[key][0]}."
    if fam == "per" and key in PER:
        return f"{WHAT[what][0].format(n=n)} {PER[key][0]}, up to {n * PER[key][1]}%."
    return None


def words_together(fam, key, got):
    """Two or three rules of one family about the same thing, in one sentence. got: {"dmg": n, ...}."""
    rows = [f"{'deal' if w == 'dmg' else 'heal for' if w == 'heal' else 'take'} {n}% {'more damage' if w == 'dmg' else 'more' if w == 'heal' else 'less damage'}" for w, n in got.items()]
    said = rows[0] if len(rows) == 1 else ", ".join(rows[:-1]) + " and " + rows[-1]
    if fam == "if":
        return f"You {said} {IF[key][0]}." if not IF[key][0].startswith(("while", "in the", "after", "until")) else f"{IF[key][0][0].upper()}{IF[key][0][1:]}, you {said}."
    n = PER[key][1]
    most = " and ".join(dict.fromkeys(f"{v * n}%" for v in got.values())) if len(set(got.values())) < 3 else None
    return f"{PER[key][0][0].upper()}{PER[key][0][1:]}, you {said}. This stacks up to {n} times."


def _families(c):
    """This character's family rules, once: {what: [(test or count, most, n)]}."""
    from world.constellation import effects
    e = effects(c)
    kept = getattr(c, "_law_rows", None)
    if kept is None or kept[0] is not e:
        rows = {"dmg": [], "heal": [], "taken": []}
        for k, n in e.items():
            if k.startswith("law_if_"):
                key, _, what = k[7:].rpartition("_")
                rows[what].append((IF[key][2], 0, n))
            elif k.startswith("law_per_"):
                key, _, what = k[8:].rpartition("_")
                rows[what].append((PER[key][2], PER[key][1], n))
        kept = c._law_rows = (e, rows)
    return kept[1]


#: A BORROWED ABILITY WORKS OFF WHAT YOU'VE GOT. What a point of each kind of power is worth in the others, by what people wear at 60: attack power 1,250,
#: spell power 125, healing 180. So a Warrior's borrowed Pyroblast runs on attack power, and a Priest's borrowed Mortal Strike on healing.
AP_FOR_SPELL, HEAL_FOR_SPELL = 10.0, 1.45


def lend_power(ability, c):
    """Raise the power this ability reads to whatever the borrower's best is worth. -> what to put back afterward."""
    try:
        best = max(c.spell_power, c.attack_power / AP_FOR_SPELL, getattr(c, "ranged_attack_power", 0) / AP_FOR_SPELL, c.healing_power / HEAL_FOR_SPELL)
        want = {"spell_power": int(best), "healing_power": int(best * HEAL_FOR_SPELL), "attack_power": int(best * AP_FOR_SPELL), "ranged_attack_power": int(best * AP_FOR_SPELL)}
        was = {k: (getattr(c, k), v) for k, v in want.items() if v > getattr(c, k)}
        for k, (_w, v) in was.items():
            setattr(c, k, v)
        return was
    except (AttributeError, TypeError):
        return None


def take_power_back(c, was):
    for k, (w, v) in was.items():
        if getattr(c, k) == v:                               # unless something worked it all out again in between
            setattr(c, k, w)


def _family(c, what, ability, target):
    """The sum of what's true right now, as a share."""
    got, s = 0, _st(c)
    for test, most, n in _families(c)[what]:
        try:
            got += n * min(most, test(c, s)) if most else n * bool(test(c, ability, target, s))
        except (AttributeError, TypeError):
            continue
    return got / 100


def begin(allies, engine=None):
    allies = [c for c in allies or () if c is not None]
    if not any(getattr(c, "stars", None) for c in allies):
        for c in allies:
            if getattr(c, "_law", None):
                c._law = {}
        return
    share = {k: sum(has(c, "party_" + k) for c in allies) / 100 for k in ("dmg", "heal", "taken")}
    for c in allies:
        c._law = {"engine": engine, "party": share}
        if getattr(c, "stars", None):
            from world import constellation as C
            c._law["borrows"], c._law["classes"] = len(C.borrowed(c)), C.classes_lit(c)
            n = has(c, "opening_shield")
            if n and hasattr(c, "apply_status_effect"):
                from combat.status_effects import EffectType, StatusEffect
                c.apply_status_effect(StatusEffect(effect_id="star_opening_shield", name="Opening Shield", effect_type=EffectType.BUFF, duration=6,
                                                   absorb=max(1, int(c.health * n / 100)), real_time_seconds=None))
            n = has(c, "opening_pool")
            if n:
                from combat.abilities import get_class_resource
                r = get_class_resource(c.char_class)
                c.gain_resource(r, int(c.get_resource_max(r) * n / 100))


def _st(c):
    s = getattr(c, "_law", None)
    if s is None:
        s = c._law = {}
    return s


def has(c, name):
    if not getattr(c, "stars", None):
        return 0
    from world.constellation import effects
    return effects(c).get("law_" + name, 0)


def _share(who):
    top = getattr(who, "health", 0) or 0
    return (getattr(who, "current_health", 0) or 0) / top if top else 1.0


def _dead(c):
    e = _st(c).get("engine")
    return sum(1 for x in (getattr(e, "enemies", None) or ()) if not x.is_alive()) if e is not None else 0


def power(ability, caster, school, recipient):
    party = (getattr(caster, "_law", None) or {}).get("party")
    m = 1.0 + (party["heal" if school == "healing" else "dmg"] if party else 0)
    if not getattr(caster, "stars", None):
        return m
    from world.constellation import effects
    e, s = effects(caster), _st(caster)
    m *= 1 + _family(caster, "heal" if school == "healing" else "dmg", ability, recipient)
    young = getattr(ability, "borrowed_level", 0)               # borrowed before its time: as strong as the borrower is
    if young > getattr(caster, "level", 60):
        m *= max(.1, caster.level / young)
    g = e.get
    nth = s.get("uses", 0) + 1
    if g("law_every_third") and nth % 3 == 0:
        m *= 1 + g("law_every_third") / 100
    if g("law_every_fourth") and nth % 4 == 0:
        m *= 1 + g("law_every_fourth") / 100
    if school == "healing":
        m *= 1 + g("star_healing", 0) + (g("star_hot", 0) if ability.effect_type == "hot" else 0)
        if g("law_heal_no_crit"):
            m *= 1 + g("law_heal_no_crit") / 100
        if recipient is not None:
            hp = _share(recipient)
            if hp < 0.35 and g("law_triage"):
                m *= 1 + g("law_triage") / 100
            elif hp > 0.75 and g("law_healthy_less"):
                m *= 1 - g("law_healthy_less") / 100
        return m
    if g("law_wounded_fury"):
        m *= 1 + g("law_wounded_fury") / 100 * (1 - min(1.0, max(0.0, _share(caster))))
    if g("law_rested") and _share(caster) > 0.7:
        m *= 1 + g("law_rested") / 100
    if g("law_no_crit"):
        m *= 1 + g("law_no_crit") / 100
    if g("law_reaping"):
        m *= 1 + g("law_reaping") / 100 * min(FOUR, _dead(caster))
    if g("law_relentless"):
        m *= 1 + g("law_relentless") / 100 * min(FIVE, s.get("run", 0))
    if g("law_alone") and not getattr(caster, "all_pets", None):
        m *= 1 + g("law_alone") / 100
    if ability.target_type not in AREA:
        m *= 1 + (g("law_single_better", 0) - g("law_single_worse", 0)) / 100
    if recipient is not None:
        if g("law_same_target") and s.get("on") == id(recipient):
            m *= 1 + g("law_same_target") / 100 * min(FIVE, s.get("in_a_row", 0))
        if g("law_first_strike") and id(recipient) not in s.get("struck", ()):
            m *= 1 + g("law_first_strike") / 100
        if g("law_afflicted") and any(x.effect_type == "dot" and x.source_name == caster.name
                                      for x in getattr(recipient, "active_effects", None) or ()):
            m *= 1 + g("law_afflicted") / 100
    return m


def cost(ability, caster, price):
    """The price after the rules: a round number of points."""
    if price <= 0 or not getattr(caster, "stars", None):
        return price
    if has(caster, "fourth_free") and _st(caster).get("paid", 0) % 4 == 3:
        return 0
    b = has(caster, "blood_price")
    return price * (1 - b / 100) if b else price


def after(ability, caster, events, price, engine=None):
    """An ability has been used in a fight. `events`: (who, how much, whether it was damage). Returns lines for the log."""
    if not getattr(caster, "stars", None):
        return []
    s, out = _st(caster), []
    if engine is not None:
        s["engine"] = engine
    if ability.cost > 0:
        s["paid"] = s.get("paid", 0) + 1
    if price > 0 and has(caster, "blood_price"):
        caster.current_health = max(1, caster.current_health - int(caster.health * BLOOD))
    if price > 0 and random.uniform(0, 100) < has(caster, "refund"):
        caster.gain_resource(ability.resource_type, price)
        out.append(f"{ability.name} costs {caster.name} nothing.")
    if getattr(ability, "turns_remaining", 0) > 0 and random.uniform(0, 100) < has(caster, "recall"):
        ability.turns_remaining = 0
        out.append(f"{ability.name} is ready again.")
    s.setdefault("used", set()).add(ability.ability_id)
    s["last"] = ability.ability_id
    if not events:
        return out
    s["uses"] = s.get("uses", 0) + 1
    if getattr(ability, "_last_crit", False):
        s["crits"] = s.get("crits", 0) + 1
    done = sum(n for r, n, dmg in events if dmg and n > 0)
    healed = sum(n for r, n, dmg in events if not dmg and n > 0)
    s["did"] = "dmg" if done else "heal"
    if healed:
        s["mended"] = s.get("mended", 0) + 1
    if done:
        s["phys"], s["school"] = _phys(ability), str(getattr(ability, "damage_school", None) or "physical")
        s.setdefault("schools", set()).add(s["school"])
    else:
        s["phys"] = False
    out += _shares(caster, done, healed, s)
    hurt = [r for r, n, dmg in events if dmg and r is not None and n > 0]
    if hurt:
        s["hit"] = True
        if ability.target_type not in AREA:
            s["in_a_row"] = s.get("in_a_row", 0) + 1 if s.get("on") == id(hurt[0]) else 1
            s["on"] = id(hurt[0])
        s.setdefault("struck", set()).update(id(r) for r in hurt)
    n = has(caster, "overkill")
    if n and hurt:
        over = max((amount for r, amount, dmg in events if dmg and r is not None and not r.is_alive()), default=0)
        nxt = next(iter(_foes(caster)), None)
        if over > 0 and nxt is not None:
            nxt.take_damage(max(1, int(over * n / 100)), s.get("school") or "physical", attacker_level=caster.level)
            out.append(f"It carries on into {nxt.name}.")
    k = has(caster, "kill_heal")
    dead = sum(1 for r in hurt if not r.is_alive()) if k else 0
    if dead and caster.is_alive():
        caster.heal(caster.health * k / 100 * dead)
        out.append(f"{caster.name} takes heart from it.")
    return out


def _shares(c, done, healed, s, quiet=False):
    """What a hit or a heal does besides: law_burn, law_mend, law_selfish."""
    out = []
    n = has(c, "burn")
    if n and healed:
        foe = min(_foes(c), key=lambda x: x.current_health, default=None)
        if foe is not None:
            got = foe.take_damage(max(1, int(healed * n / 100)), "holy", attacker_level=c.level)
            eng = s.get("engine")
            if eng is not None and hasattr(eng, "credit_tick_threat"):
                eng.credit_tick_threat(c, foe, got or 0, True)
            out.append(f"{c.name}'s healing burns {foe.name} for {got}.")
    n = has(c, "mend")
    if n and done:
        ally = min((x for x in _side(c) if x.is_alive()), key=_share, default=None)
        if ally is not None and _share(ally) < 1:
            got = max(1, int(done * n / 100))
            ally.heal(got)
            out.append(f"{c.name}'s damage heals {ally.name} for {got}.")
    n = has(c, "selfish")
    if n and healed and c.is_alive() and _share(c) < 1:
        c.heal(max(1, int(healed * n / 100)))
    return [] if quiet else out


def tick(caster, holder, amount, harm):
    """One of their effects over time has ticked. Returns lines for the log."""
    if caster is None or amount <= 0:
        return []
    out = [] if harm else _beacon(caster, holder, amount)
    if not getattr(caster, "stars", None):
        return out
    out += _shares(caster, amount if harm else 0, 0 if harm else amount, _st(caster), quiet=True)
    return out


def _beacon(caster, holder, amount):
    """A heal over time reaches whoever's carrying the healer's Beacon of Light, the same as any other heal of theirs does."""
    eng, out = (getattr(caster, "_law", None) or {}).get("engine"), []
    for x in getattr(eng, "allies", None) or ():
        if x is None or x is holder or not x.is_alive() or not any(e.effect_id == "paladin_beacon_of_light" and e.source_name == caster.name for e in x.active_effects):
            continue
        n, was = max(1, int(amount * (1 + has(caster, "beacon_ticks") / 100))), x.current_health
        x.heal(n)
        if x.current_health > was:
            out.append(f"The Beacon heals {x.name} for {x.current_health - was}.")
    return out


def turn(c):
    if getattr(c, "stars", None):
        s = _st(c)
        s["turns"] = s.get("turns", 0) + 1
        n = has(c, "second_wind")
        if n and c.is_alive() and _share(c) < .35 and not s.get("wind"):
            s["wind"] = True
            c.heal(int(c.health * n / 100))
        n = has(c, "pulse")
        if n and c.is_alive() and s.get("engine") is not None:
            ally = min((x for x in _side(c) if x.is_alive()), key=_share, default=None)
            if ally is not None and _share(ally) < 1:
                ally.heal(int(c.health * n / 100))
        s["run"] = s.get("run", 0) + 1 if s.pop("hit", False) else 0
        s["hits"] = 0


def taken(c, amount, attacker=None):
    """What's left of a hit: law_fresh, and law_hardening once the hits before it have counted."""
    if amount <= 0:
        return amount
    party = (getattr(c, "_law", None) or {}).get("party")
    if party and party["taken"]:
        amount *= max(.4, 1 - party["taken"])
    if not getattr(c, "stars", None):
        return amount
    amount *= max(.5, 1 - _family(c, "taken", None, None))
    n = has(c, "thorns")
    if n and attacker is not None and attacker is not c and getattr(attacker, "is_monster", False) and attacker.is_alive():
        attacker.take_damage(max(1, int(amount * n / 100)), "physical", attacker_level=getattr(c, "level", None))
    _st(c)["scars"] = _st(c).get("scars", 0) + 1
    f = has(c, "fresh")
    if f and _share(c) > 0.8:
        amount *= 1 - f / 100
    n = has(c, "hardening")
    if not n:
        return amount
    s = _st(c)
    k, s["hits"] = min(FIVE, s.get("hits", 0)), s.get("hits", 0) + 1
    return amount * (1 - n / 100 * k)


def death_save(c, actual):
    """A blow that would kill, once a fight: they're left standing with this much instead. Returns what the blow takes."""
    n = has(c, "death_save")
    if not n or actual < c.current_health or _st(c).get("saved"):
        return actual
    _st(c)["saved"] = True
    pending = getattr(c, "_pending_proc_messages", None)
    if pending is None:
        pending = c._pending_proc_messages = []
    pending.append(f"{c.name} won't go down!")
    return c.current_health - max(1, int(c.health * n / 100))


def shrugs(c, effect):
    """The first thing in a fight that'd stop them (law_first_cc)."""
    if not has(c, "first_cc") or _st(c).get("shrugged"):
        return False
    _st(c)["shrugged"] = True
    return True


def spare_share():
    """How much of a heal's spare becomes a shield, for whoever's healing."""
    return has(HEALER, "overheal_shield") / 100 if HEALER is not None else 0.0
