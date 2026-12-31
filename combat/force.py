"""FORCE: the Legionnaire's one resource (class 32; Kyle and a friend of his, 28 Dec 2026).

    "It would work best as a tank since I would want to get hit. Retaliation" ... "Ability to change it to elemental" ... "the dps would have to have a way to unleash or manipulate it"
    Kyle: "All plate yes. They'll still be 'physical' in the core", "tank should get a constant retaliation though still. It should be most of the dps but not all"

The design is claude/legionnaire_design.md. Force is a bar from 0 to 100 (it sits on the same pool as Rage: Character.current_rage) and this module is the one place its rules are:
  REQUITAL (tank)    being hit fills it. In Payback Stance every blow is answered at once, always, and harder the more Force he's holding. A temper decides what the answer turns into.
  RAVAGER (melee)    hitting fills it. A finisher spends all of it and leaves a follow-through: his next swings carry on into a second enemy and cost nothing.
  CATACLYSM (ranged) drawing back fills it, and how long he drew decides how far the throw reaches. What a throw leaves on the ground sets up the next one.

What's going on is kept in status effects wherever it can be (a temper, a draw, what's on the ground, a follow-through), so the player can see it and hover over it.
"""
import random

REQUITAL, RAVAGER, CATACLYSM = "legionnaire_requital", "legionnaire_ravager", "legionnaire_cataclysm"
SPECS = (REQUITAL, RAVAGER, CATACLYSM)
P = "legionnaire_"

# ---------------------------------------------------------------- the numbers (tuned with tools/sim_legionnaire.py)
#: Weight of Two Worlds: this much of the armor on his gear is Attack Power too (Character._recalculate_derived_stats)
ARMOR_TO_AP = 0.02
#: REQUITAL. One answer, as a share of a Shield Rap, with one enemy up. With more, each one's worth 1 / (1 + THINNER for every other enemy): two of them get 56% each, four get 29%
ANSWER = 1.75
#: and his own strikes are worth this much of what they'd be on somebody who doesn't hit back
OWN = 0.44
THINNER = 0.80
#: Riposte (William, 31 Dec 2026): one he dodges or parries gets this much of a Retaliation, and builds this much Force
RIPOSTE, RIPOSTE_FORCE = 0.5, 4
#: and how many a turn build Force
BUILDING = 5
#: Stone Temper's all Physical, so it has armor to get through
STONE_WORTH = 1.95
#: up to this much harder at a full bar
HELD_ANSWER = 0.30
#: the talent Overflowing Force: from how much Force, how hard next to an answer, what it uses, and how many of his turns apart
SPILL_AT, SPILL, SPILL_USES, SPILL_EVERY = 75, 1.25, 60, 4
#: the talent Still Standing: under how much health, and how many of his turns apart
STILL_BELOW, STILL_EVERY = 0.35, 8
#: Force for a blow, and for one that takes more than 15% of his health
STRUCK, STRUCK_HARD, HARD_BLOW = 8, 14, 0.15
#: over this much Force he takes this much more
OVERFULL, OVERFULL_TAKES = 75, 0.05
#: how much of the answer the temper turns to begin with
TURNED = 0.5
SCORCH_SHARE, SCORCH_TURNS = 0.10, 3
JUMP_SHARE, JUMPS = 0.20, 2
FROST_PUSH = 8.0
#: the threat an answer is worth
ANSWER_THREAT = 1.5
#: Soak It Up keeps this much of what he's hit for, up to this share of his health
KEPT, KEPT_CAP = 0.5, 0.40
#: a spend-everything skill's strength at 0 Force, and what 100 adds (needs at least MIN_SPEND to use)
SPEND_BASE, SPEND_PER, MIN_SPEND = 0.40, 1.00, 40
#: RAVAGER. A swing's Force with a two-hander, and with a weapon in each hand
SWING_2H, SWING_DW, SWING_1H = 26, 20, 20
#: his swings cost nothing and build the bar, so they're worth less than somebody else's; and a finisher, at full
SWING_WORTH, FINISH_WORTH = 0.63, 0.62
HELD_SWING = 0.15
DRAIN = 10
FOLLOW_TURNS = 2
FINISH_BELOW, FINISH_MORE = 0.20, 0.30
#: CATACLYSM. A throw's strength for each draw, and how much of it the others take
DRAW_POWER = 0.50
#: what a throw's worth before he's drawn, and a Force Bolt
THROW_WORTH, BOLT_WORTH = 0.88, 0.85
REACH_SHARE = 0.20
GROUND_TURNS = 4
KNOCKED = 10
SPREAD_SHARE, SECOND_STONE = 0.50, 0.50
SKY_PER_GROUND, SKY_WORTH = 0.20, 0.62

TEMPERS = {"legionnaire_fire_temper": "fire", "legionnaire_frost_temper": "frost", "legionnaire_storm_temper": "nature", "legionnaire_stone_temper": "stone"}
STATUS = {"fire": "legionnaire_scorched", "frost": "legionnaire_frostbitten", "nature": "legionnaire_conductive", "stone": "legionnaire_crushed"}
THROWS = {"legionnaire_faultline": "legionnaire_broken_ground", "legionnaire_cinderfall": "legionnaire_scorched_ground", "legionnaire_chain_discharge": "legionnaire_live_air"}
GROUND = {"legionnaire_broken_ground": ("Broken Ground", "legionnaire_faultline"), "legionnaire_scorched_ground": ("Scorched Ground", "legionnaire_cinderfall"), "legionnaire_live_air": ("Live Air", "legionnaire_chain_discharge")}
SWINGS = ("legionnaire_stave_in", "legionnaire_one_after_the_other", "legionnaire_break_their_guard", "legionnaire_shield_rap")
FINISHERS = ("legionnaire_executioners_fall", "legionnaire_bring_it_down")
SPENDERS = FINISHERS + ("legionnaire_everything_you_gave_me", "legionnaire_drop_the_sky")


# ---------------------------------------------------------------- who, and how much
def _t(char, key):
    try:
        return float(char.get_talent_effect(key, 0) or 0)
    except Exception:                                           # noqa: BLE001
        return 0.0


def is_legionnaire(char):
    return getattr(char, "char_class", None) == "Legionnaire"


def spec_of(char):
    try:
        from entities.proficiency import active_spec
        spec = active_spec(char)
    except Exception:                                           # noqa: BLE001
        return None
    return spec if spec in SPECS and (getattr(char, "level", 1) or 1) >= 10 else None      # nobody has a spec before their first talent point


def level(char):
    return max(0, min(100, float(getattr(char, "current_rage", 0) or 0)))


def _log(engine, char, text):
    if engine is not None and hasattr(engine, "combat_log"):
        engine.combat_log.append(f"{getattr(char, 'name', 'Legionnaire')}: {text}")


def gain(char, amount, reason="", engine=None):
    """Move the bar. Returns how far it really went."""
    if not is_legionnaire(char) or not amount:
        return 0
    before = level(char)
    char.current_rage = max(0, min(100, before + amount))
    moved = int(round(char.current_rage - before))
    if moved and reason:
        _log(engine, char, f"{'+' if moved > 0 else ''}{moved} Force ({reason})")
    _overfull(char)
    return moved


def _has(who, effect_id):
    return next((e for e in (getattr(who, "active_effects", None) or []) if getattr(e, "effect_id", None) == effect_id), None)


def _drop(who, effect_id):
    e = _has(who, effect_id)
    if e is not None:
        who._discard_effect(e)
    return e


def _put(who, effect_id, name, turns, source, mods=None, debuff=False, stacks=1, most=1, icon=None, **attrs):
    from combat.status_effects import EffectType, StatusEffect
    _drop(who, effect_id)
    e = StatusEffect(effect_id, name, EffectType.DEBUFF if debuff else EffectType.BUFF, turns, source_name=getattr(source, "name", ""), stat_mods=dict(mods or {}), max_stacks=most, real_time_seconds=None)
    if icon:
        e.icon_id = icon
    for k, v in attrs.items():
        setattr(e, k, v)
    who.apply_status_effect(e)
    e = _has(who, effect_id)
    if e is not None and most > 1:
        e.stacks = stacks
    return e


def _overfull(char):
    """Over 75 Force a Requital takes a little more: holding it has to cost something."""
    if spec_of(char) != REQUITAL:
        return
    on = _has(char, "legionnaire_overfull")
    over = level(char) > OVERFULL and not _t(char, "legionnaire_deep_breath")
    if over and on is None:
        _put(char, "legionnaire_overfull", "Full to the Brim", 99, char, {"damage_taken_pct": OVERFULL_TAKES}, icon="legionnaire_status_full_to_the_brim")
    elif not over and on is not None:
        char._discard_effect(on)


def reset(char):
    """Nothing's carried out of a fight but the temper."""
    if not is_legionnaire(char):
        return
    char.current_rage = 0
    char._force_answers = 0
    char._force_kept = 0
    char._force_last_blow = 0
    char._force_struck = True
    char._force_spent = 0
    char._force_spill_wait = char._force_still_wait = 0
    for eid in ("legionnaire_overfull", "legionnaire_draw", "legionnaire_follow_through", "legionnaire_waiting", *GROUND):
        _drop(char, eid)


# ---------------------------------------------------------------- hits that aren't casts: answers, jumps, spreads
def _rap(char):
    """What a Shield Rap would do right now, on average, before armor: the yardstick for every answer."""
    from combat import weapon_damage as WD
    book = getattr(char, "ability_book", None)
    rap = book.get_ability("legionnaire_shield_rap") if book is not None else None
    if rap is None:
        return 0.0
    ratio = WD.special_ratio(rap, char, False) if hasattr(WD, "special_ratio") else 1.0
    mult = rap._damage_multiplier(char, "physical")
    if spec_of(char) == REQUITAL:
        mult /= OWN
    elif spec_of(char) == RAVAGER:
        mult /= SWING_WORTH
    return WD.strike(rap, char, WD.average_roll(char, "main") * ratio) * mult


def _land(engine, char, foe, amount, school, what, threat=1.0):
    """One blow that isn't a cast. It goes through armor or resistance like any other, and it makes threat."""
    if foe is None or not foe.is_alive() or amount < 1:
        return 0
    dealt = foe.take_damage(int(max(1, amount * random.uniform(.92, 1.08))), school, attacker_level=getattr(char, "level", None), attacker=char)
    dealt = int(dealt or 0)
    if dealt > 0:
        _log(engine, foe, f"takes {dealt} {'' if school == 'physical' else school.title() + ' '}damage from {what}")
        if engine is not None and hasattr(engine, "credit_tick_threat"):
            engine.credit_tick_threat(char, foe, dealt * threat, True)
        if not foe.is_alive() and hasattr(engine, "combat_log"):
            engine.combat_log.append(f"{foe.name} is defeated!")
    return dealt


def _foes(engine):
    try:
        return list(engine.living_enemies())
    except Exception:                                           # noqa: BLE001
        return []


# ---------------------------------------------------------------- Requital: the answer
def tempers_on(char):
    """The tempers he's in: one, or all four while Four Tempers lasts."""
    if _has(char, "legionnaire_four_tempers"):
        return ["fire", "frost", "nature", "stone"]
    return [school for eid, school in TEMPERS.items() if _has(char, eid)]


def in_payback(char):
    return getattr(char, "tank_stance", None) == "payback_stance"


def _mark(engine, char, foe, temper, hit):
    """What a temper leaves on whoever it lands on."""
    if temper == "fire":
        per = max(1, int(hit * SCORCH_SHARE * (1.0 + _t(char, "legionnaire_scorch_pct"))))
        from combat.status_effects import EffectType, StatusEffect
        old = _has(foe, STATUS["fire"])
        per = max(per, int(getattr(old, "potency", 0) or 0)) if old is not None else per
        if old is not None:
            foe._discard_effect(old)
        turns = SCORCH_TURNS + int(_t(char, "legionnaire_scorch_turns"))
        e = StatusEffect(STATUS["fire"], "Scorched", EffectType.DOT, turns, potency=per, source_name=char.name, stat_mods={}, real_time_seconds=None)
        e.damage_school, e.icon_id = "fire", "legionnaire_status_scorched"
        foe.apply_status_effect(e)
    elif temper == "frost":
        _put(foe, STATUS["frost"], "Frostbitten", 2, char, {"damage_dealt_pct": -(8.0 + _t(char, "legionnaire_frost_weaken"))}, debuff=True, icon="legionnaire_status_frostbitten")
        from combat.tide import _push
        _push(engine, foe, FROST_PUSH, char)
    elif temper == "nature":
        _put(foe, STATUS["nature"], "Conductive", 3, char, {"nature_damage_taken_pct": 5.0}, debuff=True, icon="legionnaire_status_conductive")
    elif temper == "stone":
        _put(foe, STATUS["stone"], "Crushed", 4, char, {"armor_pct": -(10.0 + _t(char, "legionnaire_crush_armor"))}, debuff=True, icon="legionnaire_status_crushed")


def worth(char):
    """What one Retaliation comes to right now, with one enemy up and before its armor."""
    from combat.retaliation import more
    base = _rap(char) * ANSWER * (1.0 + _t(char, "legionnaire_answer_pct")) * (1.0 + more(char)) * (1.0 + (HELD_ANSWER + _t(char, "legionnaire_held_answer")) * level(char) / 100.0)
    grudge = _t(char, "rune_grudge")                                # the Capstone Rune of the Grudge weakens everything but this
    if grudge:
        base *= 1.0 + grudge / max(0.1, 1.0 + _t(char, "all_damage"))
    return base


def shown(char):
    """What his Retaliation hits for, for the sheet and Payback Stance: 0 if he hasn't got it. The stance takes 15% off, and it's in the number already once he's in it."""
    book = getattr(char, "ability_book", None)
    if not is_legionnaire(char) or spec_of(char) not in (REQUITAL, None) or book is None or not any(a.ability_id == P + "payback_stance" for a in char.get_learned_abilities()):
        return 0
    return int(worth(char) * (1.0 if in_payback(char) else .85))


def answer(engine, char, foe, share=1.0, what="Retaliation"):
    """He gives a blow back. Half of it's turned by his temper to begin with; talents turn the rest."""
    base = worth(char) * share
    base /= 1.0 + max(0.0, THINNER - _t(char, "legionnaire_less_thin")) * max(0, len(_foes(engine)) - 1)
    if _has(char, "legionnaire_trying_it"):
        base *= 1.25
    on = tempers_on(char)
    main = next((t for t in on if t != "stone"), None) if on else None
    turned = min(1.0, TURNED + _t(char, "legionnaire_turned")) if main else 0.0
    total = 0
    if base * (1.0 - turned) >= 1:
        total += _land(engine, char, foe, base * (1.0 - turned) * ((STONE_WORTH + _t(char, "legionnaire_stone_pct")) if on == ["stone"] else 1.0), "physical", what, ANSWER_THREAT)
    if turned:
        total += _land(engine, char, foe, base * turned * (1.0 + _t(char, main_key(main))), main, what, ANSWER_THREAT)
    for t in on:
        if foe.is_alive():
            _mark(engine, char, foe, t, total)
    if "nature" in on:
        others = [e for e in _foes(engine) if e is not foe]
        random.shuffle(others)
        for e in others[:JUMPS + int(_t(char, "legionnaire_more_jumps"))]:
            _land(engine, char, e, base * JUMP_SHARE, "nature", "the spark that jumped", ANSWER_THREAT)
    return total


def main_key(school):
    return {"fire": "legionnaire_fire_pct", "frost": "legionnaire_frost_pct", "nature": "legionnaire_storm_pct"}.get(school, "legionnaire_none")


# ---------------------------------------------------------------- an enemy has acted
def snapshot(members):
    snap = {}
    for m in members or []:
        if is_legionnaire(m):
            m._turned_aside = False
            snap[id(m)] = (m, int(getattr(m, "current_health", 0) or 0), sum(int(getattr(e, "absorb", 0) or 0) for e in (getattr(m, "active_effects", None) or [])))
    return snap


def after_enemy_action(engine, enemy, snap):
    """Whoever was struck answers, or loses hold of some of it. Blocked and absorbed blows count. One he dodges or parries gets a riposte."""
    for m, hp, shield in (snap or {}).values():
        if not m.is_alive():
            continue
        now = sum(int(getattr(e, "absorb", 0) or 0) for e in (getattr(m, "active_effects", None) or []))
        lost = max(0, hp - int(m.current_health)) + max(0, shield - now)
        if lost <= 0:
            if getattr(m, "_turned_aside", False) and in_payback(m) and enemy is not None and enemy.is_alive():
                gain(m, RIPOSTE_FORCE, "turned it aside", engine)
                answer(engine, m, enemy, RIPOSTE, "Riposte")
            continue
        m._force_last_blow = lost
        spec = spec_of(m)
        if spec == REQUITAL or (spec is None and in_payback(m)):
            m._force_struck = True
            n = m._force_answers = int(getattr(m, "_force_answers", 0) or 0) + 1
            if n <= BUILDING:
                hard = lost >= HARD_BLOW * max(1, m.health)
                gain(m, (STRUCK_HARD if hard else STRUCK) + _t(m, "legionnaire_struck_force"), "a heavy blow" if hard else "struck", engine)
            if _has(m, "legionnaire_take_it_all"):
                m._force_kept = min(KEPT_CAP * m.health, (getattr(m, "_force_kept", 0) or 0) + lost * KEPT)
            if _t(m, "legionnaire_still_here") and m.is_alive() and m.current_health < STILL_BELOW * m.health and not getattr(m, "_force_still_wait", 0):
                m._force_still_wait = STILL_EVERY
                back = m.heal(int(m.health * _t(m, "legionnaire_still_here")))
                _log(engine, m, f"is still here, and heals {int(back or 0)}")
                gain(m, 50, "still here", engine)
            if in_payback(m) and enemy is not None and enemy.is_alive():
                fresh = _t(m, "legionnaire_fresh_temper") if getattr(m, "_force_fresh", False) else 0.0
                m._force_fresh = False
                answer(engine, m, enemy, 1.0 + fresh)
                if random.random() < _t(m, "legionnaire_answer_twice"):
                    answer(engine, m, enemy, what="a second Retaliation")
                if level(m) >= SPILL_AT and _t(m, "legionnaire_spills_over") and not getattr(m, "_force_spill_wait", 0):
                    m._force_spill_wait = SPILL_EVERY
                    for e in _foes(engine):
                        answer(engine, m, e, SPILL, "Retaliation on every enemy")
                    gain(m, -SPILL_USES, "spilled over", engine)
        elif spec == RAVAGER:
            if _drop(m, "legionnaire_waiting") is not None and enemy is not None and enemy.is_alive():
                _land(engine, m, enemy, _rap(m) * 1.6 * (1.0 + _t(m, "legionnaire_counter_pct")), "physical", "Counterstroke")
                gain(m, 25, "Counterstroke", engine)
        elif spec == CATACLYSM and _has(m, "legionnaire_draw") and not _has(m, "legionnaire_behind_the_rim"):
            gain(m, -max(0, KNOCKED - _t(m, "legionnaire_steady")), "knocked", engine)


# ---------------------------------------------------------------- his own turn
def on_turn_start(engine, char):
    if not is_legionnaire(char):
        return
    spec = spec_of(char)
    char._force_enemies = _foes(engine)
    if spec == REQUITAL:
        char._force_restless = not getattr(char, "_force_struck", True)
        if char._force_restless and _t(char, "legionnaire_restless_force"):
            gain(char, _t(char, "legionnaire_restless_force"), "nobody's hitting him", engine)
        char._force_struck = False
        char._force_answers = 0
        char._force_still_wait = max(0, int(getattr(char, "_force_still_wait", 0) or 0) - 1)
        char._force_spill_wait = max(0, int(getattr(char, "_force_spill_wait", 0) or 0) - 1)
        _overfull(char)
    elif spec == RAVAGER:
        if _drop(char, "legionnaire_waiting") is not None:
            gain(char, 20, "nobody came", engine)
        if level(char) > OVERFULL and not _t(char, "legionnaire_never_cools"):
            gain(char, -DRAIN, "it won't be held", engine)


def on_forced_skip(engine, char):
    """Stunned: the draw's lost a step."""
    if is_legionnaire(char):
        d = _has(char, "legionnaire_draw")
        if d is not None and not _t(char, "legionnaire_steady"):
            if (d.stacks or 1) <= 1:
                char._discard_effect(d)
            else:
                d.stacks -= 1


# ---------------------------------------------------------------- the gates and the power
def draws(char):
    d = _has(char, "legionnaire_draw")
    n = 0 if d is None else int(getattr(d, "stacks", 1) or 1)
    return max(1, n) if _has(char, "legionnaire_eye_of_it") else n          # in the Eye of It every throw's drawn back once already


def gate(char, ability):
    aid = getattr(ability, "ability_id", "")
    name = getattr(ability, "name", "That")
    if aid in SPENDERS or aid == "legionnaire_let_it_settle":
        need = MIN_SPEND if aid in SPENDERS else 20
        if level(char) < need:
            return False, f"{name} needs at least {need} Force. You have {int(level(char))}."
    if aid == "legionnaire_draw_back" and draws(char) >= 2:
        return False, "You can't draw back any farther. Let it go."
    if aid == "legionnaire_draw_back" and _has(char, "legionnaire_shield_gone"):
        return False, "Your shield hasn't come back yet."
    if aid == "legionnaire_settle_up" and not any(_has(e, s) for e in (getattr(char, "_force_enemies", None) or []) for s in STATUS.values()):
        return False, "Nobody's Scorched, Frostbitten, Conductive or Crushed."
    return True, ""


def crit_bonus(char, ability, target=None):
    """Storm always strikes critically over Scorched Ground."""
    if getattr(ability, "ability_id", "") == "legionnaire_chain_discharge" and _has(char, "legionnaire_scorched_ground"):
        return 100.0
    return 0.0


def power(char, ability, school, recipient):
    if school == "healing":
        return 1.0
    aid, m, f = getattr(ability, "ability_id", ""), 1.0, level(char)
    if aid in SPENDERS:
        m *= SPEND_BASE + SPEND_PER * f / 100.0
    if aid == "legionnaire_borrowed_blow":
        m *= 1.0 + 0.5 * min(1.0, (getattr(char, "_force_last_blow", 0) or 0) / max(1.0, 0.20 * char.health))
    spec = spec_of(char)
    if spec == RAVAGER:
        if aid in SWINGS:
            m *= SWING_WORTH * (1.0 + HELD_SWING * f / 100.0)
        if aid == "legionnaire_executioners_fall" and recipient is not None and recipient.current_health < (FINISH_BELOW + _t(char, "legionnaire_finish_below")) * max(1, recipient.health):
            m *= 1.0 + FINISH_MORE
        if aid in FINISHERS:
            m *= FINISH_WORTH * (1.0 + _t(char, "legionnaire_finisher_pct"))
    elif spec == CATACLYSM:
        if aid in THROWS or aid == "legionnaire_the_long_throw":
            m *= THROW_WORTH * (1.0 + (DRAW_POWER + _t(char, "legionnaire_draw_power")) * draws(char))
        elif aid == "legionnaire_force_bolt":
            m *= BOLT_WORTH
        if aid == "legionnaire_drop_the_sky":
            m *= SKY_WORTH * (1.0 + (SKY_PER_GROUND + _t(char, "legionnaire_sky_per_ground")) * sum(1 for g in GROUND if _has(char, g)))
    elif spec == REQUITAL:
        m *= OWN
        if aid == "legionnaire_drum_the_shield" and getattr(char, "_force_restless", False):
            m *= 1.5
    return m


# ---------------------------------------------------------------- a cast has landed
def _same_row(foe, foes):
    from combat.rows import row_of
    return [e for e in foes if e is not foe and row_of(e) == row_of(foe)]


def swing_force(char):
    """What a swing is worth, by what's in his hands."""
    eq = getattr(char, "equipment", None)
    mh = eq.get_main_hand_weapon() if eq is not None else None
    if mh is not None and eq._is_two_handed(mh):
        return SWING_2H
    if hasattr(char, "_offhand_weapon") and char._offhand_weapon() is not None:
        return SWING_DW
    return SWING_1H


def after_cast(engine, char, ability, target, before=None):
    """Everything Force does once one of his skills has resolved."""
    if ability is None:
        return
    aid, spec = getattr(ability, "ability_id", ""), spec_of(char)
    char._force_enemies = _foes(engine)
    hit = []
    for e, hp in (before or {}).values():
        d = hp - int(getattr(e, "current_health", 0) or 0)
        if d > 0:
            hit.append((e, d))
    first = hit[0] if hit else (None, 0)

    # ---- everybody's
    if aid == "legionnaire_shield_rap" or aid.endswith("_attack"):
        gain(char, (swing_force(char) if spec == RAVAGER else 14) if aid.startswith("legionnaire_shield") else 8, "", engine)
    elif aid == "legionnaire_let_it_settle":
        f = level(char)
        e = _has(char, aid)
        if e is not None and getattr(e, "absorb", 0):
            e.absorb = max(1, int(e.absorb * f / 100.0))
        gain(char, -f, "settled", engine)
        return
    elif aid == "legionnaire_up_you_come":
        for a in (target if isinstance(target, (list, tuple)) else [target]):
            for e in list(getattr(a, "active_effects", None) or []):
                if getattr(e, "is_stun", False) or getattr(e, "stun", False):
                    a._discard_effect(e)
        return

    # ---- Requital
    if aid in TEMPERS:
        for other in TEMPERS:
            if other != aid:
                _drop(char, other)
        char._force_fresh = True
        return
    if aid in ("legionnaire_edge_of_the_shield", "legionnaire_wide_of_the_shield") and _t(char, "legionnaire_both_ways") and in_payback(char):
        for e, _d in hit:
            if e.is_alive():
                answer(engine, char, e, _t(char, "legionnaire_both_ways"), "Retaliation")
    if aid == "legionnaire_drum_the_shield":
        gain(char, 20 * (2 if getattr(char, "_force_restless", False) else 1), "drumming", engine)
        char._force_restless = False
    elif aid == "legionnaire_come_and_try_it":
        _put(char, "legionnaire_trying_it", "Come and Get Me", 3, char, icon=aid)
    elif aid == "legionnaire_everything_you_gave_me":
        kept = float(getattr(char, "_force_kept", 0) or 0)
        on = tempers_on(char)
        school = next((t for t in on if t != "stone"), "physical")
        for e, d in hit:
            if kept:
                _land(engine, char, e, kept / max(1, len(hit)), school, "all of it, coming back", ANSWER_THREAT)
            for t in on:
                if e.is_alive():
                    _mark(engine, char, e, t, d)
        char._force_kept = 0
        gain(char, -level(char), "all of it", engine)
    elif aid == "legionnaire_settle_up" and first[0] is not None:
        _settle(engine, char, first[0], first[1])

    # ---- Ravager
    if spec == RAVAGER:
        if aid in ("legionnaire_stave_in", "legionnaire_break_their_guard", "legionnaire_one_after_the_other"):
            gain(char, swing_force(char), "", engine)
        elif aid == "legionnaire_headfirst":
            gain(char, 40, "", engine)
        elif aid == "legionnaire_counterstroke":
            _put(char, "legionnaire_waiting", "Waiting for It", 2, char, icon=aid)
        follow = _has(char, "legionnaire_follow_through") or _has(char, "legionnaire_nothing_held_back")
        if follow is not None and first[0] is not None and aid in SWINGS:
            others = [e for e in _foes(engine) if e is not first[0]]
            near = _same_row(first[0], others) or others
            if near:
                _land(engine, char, near[0], first[1] * (0.6 + _t(char, "legionnaire_carry_pct")), "physical", "the follow-through")
            elif first[0].is_alive():
                _land(engine, char, first[0], first[1] * (0.25 + _t(char, "legionnaire_carry_pct") * .5), "physical", "the follow-through")
        if aid in FINISHERS:
            had = level(char)
            gain(char, -had + _t(char, "legionnaire_finisher_keeps"), "", engine)
            if _t(char, "legionnaire_kill_refund") and first[0] is not None and not first[0].is_alive():
                gain(char, had - level(char), "and the next one", engine)
            turns = FOLLOW_TURNS + (1 if swing_force(char) == SWING_DW and char._offhand_weapon() is not None else 0) + int(_t(char, "legionnaire_longer_follow"))
            _put(char, "legionnaire_follow_through", "Follow-Through", turns + 1, char, {"all_ability_cost_pct": 1.0}, icon="legionnaire_status_follow_through")

    # ---- Cataclysm
    if aid == "legionnaire_hurl_the_shield":
        if not _t(char, "legionnaire_comes_back"):
            _put(char, "legionnaire_shield_gone", "Shield's Gone", 2, char, icon=aid)
    elif aid == "legionnaire_draw_back":
        gain(char, 35 + _t(char, "legionnaire_draw_force"), "", engine)
        _put(char, "legionnaire_draw", "Drawn Back", 4, char, {"damage_taken_pct": -0.10}, stacks=min(2, draws(char) + 1), most=2, icon=aid)
    elif aid == "legionnaire_second_draw":
        gain(char, 35, "", engine)
        _put(char, "legionnaire_draw", "Drawn Back", 4, char, {"damage_taken_pct": -0.10}, stacks=2, most=2, icon=aid)
    elif aid in THROWS and first[0] is not None:
        _throw(engine, char, aid, first[0], first[1])
        if getattr(ability, "_last_crit", False) and random.random() < _t(char, "legionnaire_rolls_on"):
            _put(char, "legionnaire_draw", "Drawn Back", 4, char, {"damage_taken_pct": -0.10}, stacks=1, most=2, icon="legionnaire_draw_back")
            gain(char, 20, "it keeps rolling", engine)
    elif aid == "legionnaire_the_long_throw":
        _drop(char, "legionnaire_draw")
    elif aid == "legionnaire_drop_the_sky":
        for g in list(GROUND):
            if not _t(char, "legionnaire_ground_stays"):
                _drop(char, g)
        _drop(char, "legionnaire_draw")
        gain(char, -level(char), "all of it", engine)
    elif aid == "legionnaire_glass_the_field":
        _put(char, "legionnaire_scorched_ground", "Scorched Ground", GROUND_TURNS, char, icon="legionnaire_cinderfall")
    elif aid == "legionnaire_force_bolt":
        gain(char, 12 + _t(char, "legionnaire_bolt_force"), "", engine)


def _settle(engine, char, foe, dealt):
    """Uses up what a temper left: Scorched bursts, Frostbitten costs a turn, Conductive arcs, Crushed stuns. A boss only loses some time."""
    extra = 1.0 + _t(char, "legionnaire_settle_pct")
    if (e := _drop(foe, STATUS["fire"])) is not None:
        _land(engine, char, foe, (e.potency or 0) * max(1, e.duration or 1) * 1.25 * extra, "fire", "the fire going up", ANSWER_THREAT)
    boss = bool(getattr(foe, "is_boss", False))
    if _drop(foe, STATUS["frost"]) is not None and foe.is_alive():
        from combat.tide import _push
        _push(engine, foe, 30.0 if boss else 60.0, char)
    if _drop(foe, STATUS["nature"]) is not None:
        for o in [x for x in _foes(engine) if x is not foe][:4]:
            _land(engine, char, o, dealt * 0.5 * extra, "nature", "the arc", ANSWER_THREAT)
    if _drop(foe, STATUS["stone"]) is not None and foe.is_alive():
        if boss:
            _land(engine, char, foe, dealt * 0.4 * extra, "physical", "the crack in it", ANSWER_THREAT)
        else:
            _put(foe, "legionnaire_floored", "Floored", 1, char, debuff=True, icon="legionnaire_stone_temper", is_stun=True)


def _throw(engine, char, aid, foe, dealt):
    """How far it reaches, what the ground does to it, and what it leaves behind."""
    n = draws(char)
    school = {"legionnaire_cinderfall": "fire", "legionnaire_chain_discharge": "nature"}.get(aid, "physical")
    others = [e for e in _foes(engine) if e is not foe]
    reach = [] if n == 0 else (_same_row(foe, others) if n == 1 else others)
    share = REACH_SHARE + _t(char, "legionnaire_reach_pct")
    for e in reach:
        _land(engine, char, e, dealt * share, school, "the same throw")
    if aid == "legionnaire_cinderfall" and _has(char, "legionnaire_broken_ground"):
        beside = [e for e in _same_row(foe, others) if e not in reach][:2]
        for e in beside:
            _land(engine, char, e, dealt * SPREAD_SHARE, "fire", "fire running along the broken ground")
        if not beside and foe.is_alive():
            _land(engine, char, foe, dealt * 0.30, "fire", "fire coming up through the broken ground")
        _drop(char, "legionnaire_broken_ground")
    elif aid == "legionnaire_chain_discharge" and _has(char, "legionnaire_scorched_ground"):
        _drop(char, "legionnaire_scorched_ground")
    elif aid == "legionnaire_faultline" and _has(char, "legionnaire_live_air"):
        if foe.is_alive():
            _land(engine, char, foe, dealt * (SECOND_STONE + _t(char, "legionnaire_second_stone")), "physical", "the stone coming down again")
        _drop(char, "legionnaire_live_air")
    if n >= 1 or _t(char, "legionnaire_quick_ground"):
        g = THROWS[aid]
        name, icon = GROUND[g]
        _put(char, g, name, GROUND_TURNS, char, icon=icon)
    _drop(char, "legionnaire_draw")


# ---------------------------------------------------------------- somebody who plays their own turns (combat/autoplay.py)
def next_moves(char, foes):
    """What he'd reach for next, best first, as ability ids: spend a full bar, use what the last throw left, draw before a throw. Auto-Battle tries these before its usual attacks."""
    from entities.proficiency import active_spec
    spec, out = active_spec(char), []
    if spec == REQUITAL:
        if not any(_has(char, t) for t in TEMPERS):
            out += ["stone_temper", "fire_temper"] if any(getattr(f, "is_boss", False) for f in foes) else ["storm_temper", "fire_temper"]
        if any(_has(f, s) for f in foes for s in STATUS.values()):
            out.append("settle_up")
        if level(char) >= 70:
            out.append("everything_you_gave_me")
        if len(foes) > 1:
            out.append("wide_of_the_shield")
        out += ["borrowed_blow", "edge_of_the_shield"]
    elif spec == RAVAGER:
        if level(char) >= 85 and not _has(char, "legionnaire_follow_through"):
            out.append("bring_it_down" if len(foes) > 2 else "executioners_fall")
        out += ["one_after_the_other", "break_their_guard", "stave_in"]
    elif spec == CATACLYSM:
        ground = [g for g in GROUND if _has(char, g)]
        if ground and level(char) >= 80:
            out.append("drop_the_sky")
        if draws(char) < (2 if len(foes) > 2 else 1):
            out.append("draw_back")
        out += (["cinderfall", "chain_discharge", "faultline"] if "legionnaire_broken_ground" in ground
                else ["chain_discharge", "faultline"] if "legionnaire_scorched_ground" in ground else ["faultline", "cinderfall", "chain_discharge"])
    return [P + i for i in out]
