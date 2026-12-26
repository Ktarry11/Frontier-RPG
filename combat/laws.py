"""The constellation's rules that a number in the talent pool can't say (tools/build_constellation.py LAWS has the words for each).

A star carries "law_<name>": n in its effects (world/constellation.py), so it's read out of the same pool as a talent. What a rule has to
remember lives in char._law, new for every fight (`begin`), and nothing here changes anything unless the character has stars.

  power    what the rules do to a hit or a heal (Ability._damage_multiplier). Only looks: it's asked for tooltips too.
  cost     what they do to a price (Ability.talented_cost)
  after    an ability's been used: count it, take the blood, heal for the kill (Ability._use_core)
  taken    a hit on its way in (Character.take_damage)
  turn     somebody's turn is over (Character.restore_resources_between_turns)
"""
AREA = ("enemy_aoe", "all_enemies")
#: the most hits, turns or deaths that a growing rule counts
FIVE, FOUR = 5, 4
BLOOD = 0.02
HEALER = None                       # whoever's healing right now, so that a full ally knows whose spare healing it is


def begin(allies, engine=None):
    for c in allies or ():
        if getattr(c, "stars", None):
            c._law = {"engine": engine}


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
    if not getattr(caster, "stars", None):
        return 1.0
    from world.constellation import effects
    e, s, m = effects(caster), _st(caster), 1.0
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
    if not events:
        return out
    s["uses"] = s.get("uses", 0) + 1
    hurt = [r for r, n, dmg in events if dmg and r is not None and n > 0]
    if hurt:
        s["hit"] = True
        if ability.target_type not in AREA:
            s["in_a_row"] = s.get("in_a_row", 0) + 1 if s.get("on") == id(hurt[0]) else 1
            s["on"] = id(hurt[0])
        s.setdefault("struck", set()).update(id(r) for r in hurt)
    k = has(caster, "kill_heal")
    dead = sum(1 for r in hurt if not r.is_alive()) if k else 0
    if dead and caster.is_alive():
        caster.heal(caster.health * k / 100 * dead)
        out.append(f"{caster.name} takes heart from it.")
    return out


def turn(c):
    if getattr(c, "stars", None):
        s = _st(c)
        s["run"] = s.get("run", 0) + 1 if s.pop("hit", False) else 0
        s["hits"] = 0


def taken(c, amount):
    """What's left of a hit: law_fresh, and law_hardening once the hits before it have counted."""
    if amount <= 0 or not getattr(c, "stars", None):
        return amount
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
