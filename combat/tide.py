"""THE TIDE: the Tideweaver's second resource (class 31, Kyle, 20 Dec 2026).

    "So two resources. Mana and Tide perhaps"
    "We should have 5 points and High tide and low tide. Each can activate different skills. Mana is used for most
     things and other abilities impact tide to be used. Upon exiting battle we revert to low tide (0/5)"
    "There's a danger that players will simply build to five, unleash their big spell, and immediately start building
     again ... so it needs to be a dance", then "But needs to dance for all 4 specs....but differently"

The full design, every rule and its reason, is claude/tideweaver_design.md (v6). This module is the one place the
Tide is moved, so every change carries a reason the player can read ("+1 Tide (struck)") and the last few are kept
for the gauge's hover (Kyle: "Make sure the player can always understand why their Tide increased or decreased").

THE RULES THAT HOLD FOR EVERY SPEC:
  - 0 to 5 (Character.SECONDARY_RESOURCE_MAX_OVERRIDE["tide"]). Nothing goes past 5: a rise at the crest is lost and
    logged as spilled, never banked.
  - Every fight starts at 0 and ends at 0 (reset() from Party.restore_after_combat).
  - A change happens AFTER the action that caused it resolves, never in the middle of it.
  - Only direct events move it: reflected damage, damage shields, gear procs and pets never do, unless a talent says.
"""

TIDE = "tide"
TIDE_MAX = 5

#: The four specs (talent tree ids). Before level 10 a Tideweaver has no spec, and the tide simply rises with each
#: spell cast, so a new character still feels it.
LEVIATHAN = "tideweaver_leviathan"
WELLSPRING = "tideweaver_wellspring"
ABYSS = "tideweaver_abyss"
TEMPEST = "tideweaver_tempest"
SPECS = (LEVIATHAN, WELLSPRING, ABYSS, TEMPEST)

#: How many recent changes the gauge's hover lists (Kyle: "Hovering the pips lists the last three changes").
HISTORY = 3


def _t(char, key):
    """A Tideweaver talent's total (its `tideweaver_*` keys live here; tools/build_tideweaver_talents.py)."""
    try:
        return float(char.get_talent_effect(key, 0) or 0)
    except Exception:                                           # noqa: BLE001
        return 0.0


def is_tideweaver(char):
    return getattr(char, "char_class", None) == "Tideweaver"


def spec_of(char):
    """The Tideweaver's spec tree id, or None before it has one."""
    try:
        from entities.proficiency import active_spec
        spec = active_spec(char)
    except Exception:                                           # noqa: BLE001
        return None
    return spec if spec in SPECS else None


def level(char):
    """Current Tide, 0-5."""
    try:
        return int(round(char.get_resource(TIDE)))
    except Exception:                                           # noqa: BLE001
        return 0


def at_crest(char):
    return level(char) >= TIDE_MAX


def _remember(char, delta, reason):
    hist = list(getattr(char, "tide_history", None) or [])
    hist.append((delta, reason))
    char.tide_history = hist[-HISTORY:]


def _log(engine, char, text):
    if engine is not None and hasattr(engine, "combat_log"):
        engine.combat_log.append(f"{getattr(char, 'name', 'Tideweaver')}: {text}")


def change(char, delta, reason, engine=None):
    """Move the Tide by `delta` for `reason` ("struck", "three currents", "Ebb"...). Returns how far it really moved.

    A rise that hits the cap is logged as spilled rather than silently lost, so the player can see the crest wasted
    a point."""
    if not is_tideweaver(char) or not delta:
        return 0
    before = level(char)
    after = max(0, min(TIDE_MAX, before + int(delta)))
    moved = after - before
    if moved:
        char.set_resource(TIDE, after)
        _remember(char, moved, reason)
        _mountain(char)
        sign = "+" if moved > 0 else ""
        _log(engine, char, f"{sign}{moved} Tide ({reason})")
        if after == TIDE_MAX and before < TIDE_MAX:
            _log(engine, char, "the tide is at its crest")
    elif delta > 0:
        _remember(char, 0, f"{reason}, spilled at the crest")
        _log(engine, char, f"Tide spilled at the crest ({reason})")
    return moved


def _mountain(char):
    """Mountain Under the Sea: less damage for as long as a Leviathan holds the crest, from the moment it gets there."""
    cut = _t(char, "tideweaver_crest_dr")
    if not cut:
        return
    from combat.status_effects import StatusEffect, EffectType
    for e in list(getattr(char, "active_effects", None) or []):
        if getattr(e, "effect_id", None) == "tideweaver_mountain_under_the_sea":
            char._discard_effect(e)
    if at_crest(char) and spec_of(char) == LEVIATHAN:
        char.apply_status_effect(StatusEffect("tideweaver_mountain_under_the_sea", "Mountain Under the Sea", EffectType.BUFF, 2,
                                              source_name=char.name, stat_mods={"damage_taken_pct": -cut}, real_time_seconds=None))


def rise(char, amount, reason, engine=None):
    return change(char, abs(int(amount)), reason, engine)


def fall(char, amount, reason, engine=None):
    return change(char, -abs(int(amount)), reason, engine)


def empty(char, reason, engine=None):
    """Let the whole tide go (Ebb, a break). Returns how many points were let go. The gauge swirls it away."""
    let_go = -change(char, -level(char), reason, engine)
    if let_go >= 2:
        import time
        char.tide_drain_until = time.time() + 0.9
    return let_go


def reset(char):
    """Low tide between fights (Kyle: "Upon exiting battle we revert to low tide (0/5)")."""
    if is_tideweaver(char):
        try:
            char.set_resource(TIDE, 0)
        except Exception:                                       # noqa: BLE001
            pass
        char.tide_history = []
        for attr in ("tide_crest_turns", "tide_barnacles", "tide_flooding", "tide_swell", "tide_turns",
                     "tide_top_pending", "tide_bottom_pending", "tide_crush_held", "tide_half", "tide_ocean_used"):
            if hasattr(char, attr):
                setattr(char, attr, 0 if attr != "tide_flooding" else True)


# ---------------------------------------------------------------- the numbers (tuned in tools/sim_tideweaver.py)

#: "Low tide" is the bottom half: a low-tide spell can be cast at 2 or less.
LOW_TIDE = 2
#: LEVIATHAN. A blow over this share of max health rises the tide two (so multi-hit bosses aren't behind packs).
BIG_BLOW_SHARE = 0.15
#: Sea-Swollen, each turn the crest is held: armour climbs, the Leviathan's own regen falls, for up to five turns.
SWOLLEN_ARMOR_PCT = 6.0
SWOLLEN_REGEN_CUT = 0.12
SWOLLEN_MAX_TURNS = 5
BARNACLES_MAX = 5
#: Barnacle Skin's shell grows this much for every barnacle it uses.
BARNACLE_SHELL_PER = 0.20
#: Bleed the Tide heals this share of max health for every point let go.
BLEED_PER_POINT = 0.04
#: WELLSPRING. Allies with a current on them that make the tide rise by itself.
CURRENTS_TO_RISE = 3
#: Full Spring: each turn the crest is held, every current grows this much more each tick.
FULL_SPRING_GROWTH = 5.0
#: Spring Tide: half of what the washed-away currents still had becomes a shield, capped at 15% of max health.
SPRING_TIDE_SHARE = 0.5
SPRING_TIDE_CAP = 0.15
#: Spring's Return: Mana back for each current it ends, as a share of max Mana.
RETURN_PER_CURRENT = 0.03
#: ABYSS. Pressure stacks, and the push each push gives, on the 0-100 turn meter (100 is a whole turn).
PRESSURE_MAX = 5
#: Old as the Ocean (Leviathan's bottom row) wakes when a blow leaves the tank under this share of its health
OCEAN_BELOW = 0.35
PUSH = 25.0
#: never more than one turn behind where it would act
PUSH_LIMIT = 100.0
#: a boss shrugs off pushes for two of its own turns after three
BOSS_PUSHES_BEFORE_SHRUG = 3
BOSS_SHRUG_TURNS = 2
#: Hadal Collapse: more damage for each stack (on average across the enemies), and the caster sinks
COLLAPSE_PER_STACK = 0.20
SINK = 15.0
#: Blackwater Lance: more for each stack on its target
LANCE_PER_STACK = 0.08
#: The Crush: each turn held, every enemy under Pressure takes this share of a Fathom Pressure hit per stack
CRUSH_SHARE = 0.12
#: Surface: the next turn comes this much sooner for every point let go, and this share of Mana back
SURFACE_LIFT = 12.0
SURFACE_MANA = 0.025
#: TEMPEST. Groundswell's bonus at each depth (the bonus AT that depth, not added up: five deep is +20%).
SWELL_STEP = 0.04
SWELL_MAX = 5
#: flood spells (single target) while it rises, ebb spells (rows) while it falls
FLOW_BONUS = 0.10
#: Rogue Wave: more for each stack of Groundswell it spends
ROGUE_PER_SWELL = 0.05


# ---------------------------------------------------------------- the gates

def gate(char, ability):
    """(ok, why) for a low-tide spell, a crest break, an Ebb or Turn the Tide. Everything else passes."""
    role = getattr(ability, "tide", None)
    lvl = level(char)
    name = getattr(ability, "name", "That")
    if role == "low" and lvl > LOW_TIDE:
        return False, f"{name} needs low tide (2 or less). The tide is at {lvl}."
    if role == "break":
        endless = (spec_of(char) == TEMPEST and lvl == 0 and getattr(char, "tide_bottom_pending", 0)
                   and _t(char, "tideweaver_endless_wave"))
        if endless:
            return True, ""
        if lvl < TIDE_MAX:
            return False, f"{name} needs the tide at its crest (5). It's at {lvl}."
        if spec_of(char) == TEMPEST and not getattr(char, "tide_top_pending", 0):
            return False, f"{name} needs the top of the flood, before the tide turns."
    if role == "ebb" and lvl < 1:
        return False, f"There's no tide to let go."
    if role == "turn" and not (1 <= lvl <= TIDE_MAX - 1):
        return False, f"{name} works between low and high tide (1 to 4). At {lvl} the tide turns by itself."
    return True, ""


# ---------------------------------------------------------------- Pressure (Abyss)

def pressure_on(enemy):
    for e in (getattr(enemy, "active_effects", None) or []):
        if getattr(e, "effect_id", None) == "tideweaver_pressure":
            return int(getattr(e, "stacks", 1) or 1)
    return 0


def _set_pressure(enemy, n, source=""):
    from combat.status_effects import StatusEffect, EffectType
    for e in list(getattr(enemy, "active_effects", None) or []):
        if getattr(e, "effect_id", None) == "tideweaver_pressure":
            if n <= 0:
                enemy._discard_effect(e)
            else:
                e.stacks = min(PRESSURE_MAX, n)
                e.duration = max(e.duration, 6)
            return
    if n > 0:
        eff = StatusEffect("tideweaver_pressure", "Pressure", EffectType.DEBUFF, 6, source_name=source,
                           stat_mods={}, max_stacks=PRESSURE_MAX, real_time_seconds=None)
        eff.stacks = min(PRESSURE_MAX, n)
        enemy.apply_status_effect(eff)
        for e in (getattr(enemy, "active_effects", None) or []):
            if getattr(e, "effect_id", None) == "tideweaver_pressure":
                e.stacks = min(PRESSURE_MAX, n)


def _push(engine, enemy, amount, char=None):
    """Push an enemy back in the turn order, inside the limits (design v6). Returns how far it went."""
    if amount <= 0 or not hasattr(enemy, "turn_meter"):
        return 0.0
    boss = bool(getattr(enemy, "is_boss", False))
    if boss and getattr(enemy, "_tide_shrug", 0) > 0:
        return 0.0
    pushed = getattr(enemy, "_tide_pushed", 0.0) or 0.0
    if pushed > 0:
        amount *= 0.5                                       # every push after the first in its round is halved
    if boss:
        amount *= 0.5
    amount = min(amount, max(0.0, PUSH_LIMIT - pushed))
    if amount <= 0:
        return 0.0
    enemy.turn_meter = (enemy.turn_meter or 0.0) - amount
    enemy._tide_pushed = pushed + amount
    if boss:
        enemy._tide_boss_pushes = (getattr(enemy, "_tide_boss_pushes", 0) or 0) + 1
        if enemy._tide_boss_pushes >= BOSS_PUSHES_BEFORE_SHRUG:
            enemy._tide_boss_pushes = 0
            enemy._tide_shrug = BOSS_SHRUG_TURNS
            _log(engine, enemy, "shrugs off the deep's pressure for now")
    return amount


def _abyss_pressure(engine, char, ability, hit):
    """Lay the ability's Pressure on the enemies it hit; push them; rise the tide once if any push landed, at
    half rate (a point for every two stacks) if none could."""
    n = int(getattr(ability, "tide_pressure", 0) or 0)
    if n <= 0 or not hit:
        return
    if getattr(ability, "ability_id", "") == "tideweaver_sinking_field" and _t(char, "tideweaver_sinking_fast"):
        first = hit[0]
        _set_pressure(first, pressure_on(first) + 1, getattr(char, "name", ""))
    if _has_effect(char, "tideweaver_ten_thousand_fathoms"):
        n *= 2
    pushed_any = False
    laid = 0
    for e in hit:
        before = pressure_on(e)
        _set_pressure(e, before + n, getattr(char, "name", ""))
        laid += min(PRESSURE_MAX, before + n) - before
        if _push(engine, e, PUSH, char) > 0:
            pushed_any = True
    if getattr(char, "_tide_no_rise", False):
        char._tide_no_rise = False
        return
    if pushed_any:
        rise(char, 1, "pushed", engine)
    elif laid:
        char.tide_half = (getattr(char, "tide_half", 0) or 0) + laid
        if char.tide_half >= 2:
            rise(char, char.tide_half // 2, "pressure that couldn't push", engine)
            char.tide_half %= 2


# ---------------------------------------------------------------- helpers

def _has_effect(char, effect_id):
    return any(getattr(e, "effect_id", None) == effect_id for e in (getattr(char, "active_effects", None) or []))


def _currents_from(char, ally):
    """The caster's currents running on one ally (Current, Spring Rain, Mending Current, Over the Banks...)."""
    name = getattr(char, "name", None)
    return [e for e in (getattr(ally, "active_effects", None) or [])
            if getattr(e, "source_name", None) == name and str(getattr(e, "effect_id", "")).startswith("tideweaver_")
            and getattr(e, "_is_current", False)]


def _party(engine, char):
    try:
        return [m for m in engine.living_allies()]
    except Exception:                                           # noqa: BLE001
        return [char]


def _enemies(engine):
    try:
        return list(engine.living_enemies())
    except Exception:                                           # noqa: BLE001
        return []


def snapshot(members):
    """Each Tideweaver's health and shields before an enemy acts, so after_enemy_action can tell a blow landed."""
    snap = {}
    for m in members or []:
        if is_tideweaver(m):
            shield = sum(int(getattr(e, "absorb", 0) or 0) for e in (getattr(m, "active_effects", None) or []))
            snap[id(m)] = (m, int(getattr(m, "current_health", 0) or 0), shield)
    return snap


def snapshot_enemies(engine):
    return {id(e): (e, int(getattr(e, "current_health", 0) or 0)) for e in _enemies(engine)}


# ---------------------------------------------------------------- the Leviathan is struck

def after_enemy_action(engine, enemy, snap):
    """A Leviathan rises once for each enemy turn that landed a blow on it, twice for a heavy blow (design v6).
    Absorbed blows count; dodged and missed ones don't. Its own round's pushes are cleared when the enemy acts."""
    if enemy is not None:
        enemy._tide_pushed = 0.0
        if getattr(enemy, "_tide_shrug", 0):
            enemy._tide_shrug -= 1
    for m, hp, shield in (snap or {}).values():
        if spec_of(m) != LEVIATHAN or not m.is_alive():
            continue
        now_shield = sum(int(getattr(e, "absorb", 0) or 0) for e in (getattr(m, "active_effects", None) or []))
        lost = max(0, hp - int(m.current_health)) + max(0, shield - now_shield)
        if lost <= 0:
            continue
        old = _t(m, "tideweaver_old_as_the_ocean")
        if old and not getattr(m, "tide_ocean_used", 0) and m.current_health < OCEAN_BELOW * max(1, m.health):
            m.tide_ocean_used = 1
            before = int(m.current_health)
            m.heal(int(old * max(1, m.health)))
            _log(engine, m, f"Old as the Ocean heals {int(m.current_health) - before}")
        m.tide_struck = True
        hb = list(getattr(m, "_tide_hit_by", None) or [])
        if enemy is not None and enemy not in hb:
            hb.append(enemy)
        m._tide_hit_by = hb
        if _has_effect(m, "tideweaver_the_hill_rises"):
            rise(m, 1, "struck, the hill rising", engine)
        heavy = lost >= BIG_BLOW_SHARE * max(1, getattr(m, "health", 1) or 1)
        rise(m, 2 if heavy else 1, "a heavy blow" if heavy else "struck", engine)
        if at_crest(m) and _has_effect(m, "tideweaver_the_hill_rises"):
            _barnacle_shell(engine, m, half=True)


def _barnacle_shell(engine, char, half=False):
    """Barnacle Skin's shell: bigger for every barnacle grown. Spends the barnacles."""
    n = int(getattr(char, "tide_barnacles", 0) or 0)
    factor = (1.0 + BARNACLE_SHELL_PER * n) * (1.0 + _t(char, "tideweaver_shell_pct"))
    skin = _t(char, "tideweaver_second_skin_heal")
    if skin and hasattr(char, "heal"):
        char.heal(int(skin * max(1, getattr(char, "health", 1))))
    for e in (getattr(char, "active_effects", None) or []):
        if getattr(e, "effect_id", None) == "tideweaver_barnacle_skin" and getattr(e, "absorb", 0):
            e.absorb = int(e.absorb * factor * (0.5 if half else 1.0))
    char.tide_barnacles = 0
    if half:
        empty(char, "the hill's crest broke into a shell", engine)


# ---------------------------------------------------------------- a Tideweaver's own cast

def after_cast(engine, char, ability, target, enemies_before=None):
    """Everything the tide does once a Tideweaver's spell has resolved."""
    if ability is None:
        return
    role = getattr(ability, "tide", None) or "none"
    spec = spec_of(char)
    keep = 0
    aid = str(getattr(ability, "ability_id", ""))
    lvl = level(char)
    crits = char.__dict__.pop("_tide_crits", [])
    hit = []
    if enemies_before:
        for e, hp in enemies_before.values():
            if int(getattr(e, "current_health", 0) or 0) < hp:
                hit.append(e)
    # mark currents as currents, so the Wellspring can count them
    if getattr(ability, "tide_current", False):
        for ally in _party(engine, char):
            for e in (getattr(ally, "active_effects", None) or []):
                if getattr(e, "effect_id", None) == aid and getattr(e, "source_name", None) == char.name:
                    e._is_current = True

    if aid == "tideweaver_brinebreak":
        _brinebreak(engine, target)

    # ---- breaks
    if role == "break":
        if spec == LEVIATHAN:
            _barnacle_shell(engine, char)
        elif spec == WELLSPRING:
            _spring_tide(engine, char)
        elif spec == ABYSS:
            _hadal_collapse(engine, char, hit)
            keep = int(_t(char, "tideweaver_collapse_keeps_tide"))
        elif spec == TEMPEST:
            gathered = bool(getattr(char, "tide_gathered", False))
            char.tide_swell = 2 if gathered else 0
            char.tide_gathered = False
            char.tide_top_pending = 0
            char.tide_bottom_pending = 0
            char.tide_flooding = True                       # the wave has broken: the tide starts again from low
        empty(char, f"{ability.name} breaks the crest", engine)
        char.tide_crest_turns = 0
        char.tide_crush_held = 0
        if spec == ABYSS and keep:
            rise(char, keep, "Hadal Echo", engine)
        return

    # ---- Ebbs
    if role == "ebb":
        let_go = empty(char, "Ebb", engine)
        if spec == LEVIATHAN:
            heal = int(BLEED_PER_POINT * let_go * max(1, getattr(char, "health", 1))
                       * (1.0 + _t(char, "tideweaver_bleed_pct")))
            if heal > 0 and hasattr(char, "heal"):
                char.heal(heal)
                _log(engine, char, f"Bleed the Tide heals {heal}")
            if _t(char, "tideweaver_bleed_taunts") and hasattr(engine, "gain_threat"):
                for e in getattr(char, "_tide_hit_by_last", []) or []:
                    if e.is_alive():
                        top = max(engine.threat_tables.get(e, {}).values(), default=0)
                        engine.gain_threat(char, e, top * 1.1 + 1)
                _log(engine, char, "the bloodied water draws them in")
        elif spec == WELLSPRING:
            _over_the_banks(engine, char, ability, target, let_go)
        elif spec == ABYSS:
            mana = int((SURFACE_MANA + _t(char, "tideweaver_surface_mana")) * let_go
                       * max(1, getattr(char, "mana", 0) or 0))
            if _t(char, "tideweaver_surface_push"):
                foes = sorted(_enemies(engine), key=pressure_on, reverse=True)
                if foes:
                    _push(engine, foes[0], PUSH, char)
            if mana and hasattr(char, "gain_resource"):
                char.gain_resource("mana", mana)
            char.turn_meter = (getattr(char, "turn_meter", 0.0) or 0.0) + SURFACE_LIFT * let_go
            _log(engine, char, f"surfaces: {mana} Mana back, and the next turn comes sooner")
        char.tide_crest_turns = 0
        return

    if role == "turn":
        char._tide_slack = _t(char, "tideweaver_slack")
        char.tide_flooding = not getattr(char, "tide_flooding", True)
        char.tide_top_pending = 0
        char.tide_bottom_pending = 0
        _remember(char, 0, "Turn the Tide: now " + ("flooding" if char.tide_flooding else "ebbing"))
        _log(engine, char, "turns the tide, now " + ("flooding" if char.tide_flooding else "ebbing"))
        return

    # ---- low-tide rewards
    if role == "low":
        if spec == LEVIATHAN:
            char.tide_barnacles = min(BARNACLES_MAX, (getattr(char, "tide_barnacles", 0) or 0) + 1)
            _remember(char, 0, f"a barnacle grows ({char.tide_barnacles})")
        elif spec == WELLSPRING:
            char.tide_spring_fed = True
            if aid == "tideweaver_springs_return":
                _springs_return(engine, char)
        elif spec == ABYSS:
            if isinstance(target, list):
                tgts = target
            else:
                tgts = [target] if target is not None else []
            for t in tgts:
                if t is not None and not getattr(t, "is_ally", False):
                    t._tide_marked_by = char.name
        elif spec == TEMPEST:
            if lvl == 0 or getattr(char, "tide_bottom_pending", 0):
                char.tide_gathered = True
                _remember(char, 0, "the swell is gathered")
        if aid == "tideweaver_drag_of_the_deep":
            char._tide_no_rise = True
        if aid == "tideweaver_cold_dark":
            char._tide_no_rise = True
            if _t(char, "tideweaver_darker_still"):
                tgt = target[0] if isinstance(target, list) and target else target
                foes = _enemies(engine)
                tgt = tgt if tgt in foes else (foes[0] if foes else None)
                if tgt is not None:
                    _set_pressure(tgt, pressure_on(tgt) + 1, char.name)
        if spec == TEMPEST and aid == "tideweaver_calm_before":
            return                                          # the calm doesn't move the tide
        if spec != TEMPEST:
            return

    # ---- Abyss: pushes and Pressure
    if spec == ABYSS:
        if aid == "tideweaver_fathom_pressure" and hit and enemies_before:
            dealt = [enemies_before[id(e)][1] - int(e.current_health) for e in hit if id(e) in enemies_before]
            if dealt:
                char._tide_pressure_hit = sum(dealt) / len(dealt)
        _abyss_pressure(engine, char, ability, hit)
        if _t(char, "tideweaver_glass_heart"):
            for e in hit:
                if any(e is c for c in crits) and pressure_on(e) < PRESSURE_MAX:
                    _set_pressure(e, pressure_on(e) + 1, char.name)
        if aid == "tideweaver_the_ghost_moves":
            rise(char, 2, "the ghost returns", engine)
        return

    # ---- Wellspring: casting a new current while holding Full Spring costs a point; the Toll rises two
    if spec == WELLSPRING:
        if getattr(ability, "tide_current", False) and at_crest(char) and (getattr(char, "tide_crest_turns", 0) or 0):
            fall(char, 1, "a new current while holding the spring", engine)
            char.tide_crest_turns = 0
        if aid == "tideweaver_high_water" and _t(char, "tideweaver_golden_pulse"):
            for ally in (target if isinstance(target, list) else [target]):
                if ally is not None and hasattr(ally, "heal"):
                    _pulse(char, ally)
        if aid == "tideweaver_the_bell_mothers_toll":
            _toll(engine, char)
            rise(char, 2, "the bell tolls", engine)
        return

    # ---- Tempest: every spell moves the tide, flooding or ebbing
    if spec == TEMPEST:
        char._tide_slack = 0.0
        _tempest_move(engine, char, ability)
        return

    # ---- Leviathan, and every Tideweaver before a spec: a building spell rises it
    if role == "rises":
        if getattr(char, "_tide_no_rise", False):
            char._tide_no_rise = False
            return
        n = 1
        if spec == LEVIATHAN and getattr(char, "tide_restless", False):
            n = 2
            char.tide_restless = False
        rise(char, n, "restless tide" if n == 2 else ("threat" if spec == LEVIATHAN else "casting"), engine)
        if n == 2 and _t(char, "tideweaver_restless_heal") and hasattr(char, "heal"):
            char.heal(int(_t(char, "tideweaver_restless_heal") * max(1, getattr(char, "health", 1))))


def _tempest_move(engine, char, ability):
    aid = str(getattr(ability, "ability_id", ""))
    wave = bool(getattr(ability, "tide_wave", False))
    unbreakable = _has_effect(char, "tideweaver_storm_front") or _has_effect(char, "tideweaver_grandmothers_coil")
    # Groundswell: a wave grows it; anything else holds it where it is
    if wave:
        char.tide_swell = min(SWELL_MAX, (getattr(char, "tide_swell", 0) or 0) + 1)
    if getattr(char, "_tide_no_rise", False):
        char._tide_no_rise = False
        return
    # the guaranteed action at the top or the bottom: this cast was it, so the tide turns now
    if getattr(char, "tide_top_pending", 0):
        char.tide_top_pending -= 1
        if char.tide_top_pending <= 0:
            char.tide_flooding = False
            _remember(char, 0, "the tide turns, ebbing")
        return
    if getattr(char, "tide_bottom_pending", 0):
        char.tide_bottom_pending = 0
        char.tide_flooding = True
        _remember(char, 0, "the tide turns, flooding")
        return
    flooding = getattr(char, "tide_flooding", True)
    steps = 1
    if _has_effect(char, "tideweaver_storm_front") and not getattr(char, "_tide_front_used", False):
        steps = 2
        char._tide_front_used = True
    for _ in range(steps):
        lvl = level(char)
        if flooding and lvl < TIDE_MAX:
            rise(char, 1, "the flood", engine)
            if level(char) >= TIDE_MAX:
                char.tide_top_pending = 1 + int(char.get_talent_effect("tideweaver_top_actions", 0)
                                                 if hasattr(char, "get_talent_effect") else 0)
                break                                       # Storm Front never skips the top
        elif not flooding and lvl > 0:
            fall(char, 1, "the ebb", engine)
            if level(char) <= 0:
                char.tide_bottom_pending = 1
                break
    _ = unbreakable


def _brinebreak(engine, target):
    tgts = target if isinstance(target, list) else [target]
    for t in tgts:
        if t is None:
            continue
        for e in list(getattr(t, "active_effects", None) or []):
            if getattr(e, "absorb", 0) and getattr(e, "effect_type", None) == "buff":
                t._discard_effect(e)
                _log(engine, t, f"salt strips away {e.name}")


def halve_new_shield(holder, effect):
    """Brinebreak: a new shield on a salted enemy is half as strong (StatusEffectMixin.apply_status_effect)."""
    if getattr(effect, "absorb", 0) and _has_effect(holder, "tideweaver_brinebreak"):
        effect.absorb = int(effect.absorb * 0.5)


def _spring_tide(engine, char):
    """Spring Tide washes the currents away; what they still had becomes a short shield (capped)."""
    from combat.status_effects import StatusEffect, EffectType
    share = SPRING_TIDE_SHARE * (1.0 + (char.get_talent_effect("tideweaver_spring_shield", 0)
                                        if hasattr(char, "get_talent_effect") else 0))
    endless = bool(_t(char, "tideweaver_endless_spring"))
    import copy as _copy
    for ally in _party(engine, char):
        left = 0
        washed = []
        for e in _currents_from(char, ally):
            left += int((getattr(e, "potency", 0) or 0) * max(0, getattr(e, "duration", 0) or 0))
            ally._discard_effect(e)
            washed.append(e)
        if endless:
            for e in washed:
                back = _copy.copy(e)
                back.potency = max(1, int((getattr(e, "potency", 0) or 0) * 0.5))
                back._is_current = True
                ally.apply_status_effect(back)
        if left <= 0:
            continue
        shield = int(min(left * share, SPRING_TIDE_CAP * max(1, getattr(ally, "health", 1))))
        if shield > 0:
            eff = StatusEffect("tideweaver_spring_shield", "Spring Shield", EffectType.BUFF, 2,
                               source_name=char.name, stat_mods={}, absorb=shield, real_time_seconds=None)
            ally.apply_status_effect(eff)


def _over_the_banks(engine, char, ability, target, points):
    """Over the Banks: one short current for every point let go, most injured first, one each before seconds.
    The spell itself has laid the first on its target; the rest copy it."""
    if points <= 1:
        return
    src = None
    tgt = target[0] if isinstance(target, list) and target else target
    for e in (getattr(tgt, "active_effects", None) or []):
        if getattr(e, "effect_id", None) == "tideweaver_over_the_banks" and e.source_name == char.name:
            src = e
    if src is None:
        return
    allies = sorted(_party(engine, char), key=lambda a: (a.current_health / max(1, a.health)))
    order = [a for a in allies if a is not tgt]
    import copy as _copy
    for i in range(points - 1):
        if not order:
            break
        a = order[i % len(order)]
        eff = _copy.copy(src)
        eff._is_current = True
        a.apply_status_effect(eff)


def _springs_return(engine, char):
    ended = 0
    eternal = bool(_t(char, "tideweaver_spring_eternal"))
    for ally in _party(engine, char):
        if ally.current_health >= 0.8 * max(1, ally.health):
            for e in _currents_from(char, ally):
                if not eternal:
                    ally._discard_effect(e)
                ended += 1
    if ended:
        mana = int(RETURN_PER_CURRENT * ended * (0.5 if eternal else 1.0) * max(1, getattr(char, "mana", 0) or 0))
        char.gain_resource("mana", mana)
        _log(engine, char, f"{ended} currents run back as {mana} Mana")


def _pulse(char, ally):
    """Every current this Tideweaver has on one ally heals right away, and keeps the turns it had left."""
    for e in _currents_from(char, ally):
        amt = int(getattr(e, "potency", 0) or 0)
        if amt > 0:
            ally.heal(amt)


def _toll(engine, char):
    for ally in _party(engine, char):
        _pulse(char, ally)


def crit_bonus(char, ability):
    """Percent points on a cast's chance to strike critically. Sea Serpent's Hunger: Rogue Wave out of a full Groundswell can't miss it."""
    if (getattr(ability, "ability_id", None) == "tideweaver_rogue_wave" and _t(char, "tideweaver_rogue_crits")
            and int(getattr(char, "tide_swell", 0) or 0) >= SWELL_MAX):
        return 100.0
    return 0.0


def note_crit(char, target):
    """A Tideweaver's spell struck critically (Glass Heart reads it once the cast is done)."""
    char.__dict__.setdefault("_tide_crits", []).append(target)


def _hadal_collapse(engine, char, hit):
    """Every stack collapses: Pressure is spent, the enemies are pushed, and the caster sinks with them."""
    for e in _enemies(engine):
        if pressure_on(e):
            _set_pressure(e, 0)
            _push(engine, e, PUSH)
    keep = int(char.get_talent_effect("tideweaver_collapse_leaves", 0) if hasattr(char, "get_talent_effect") else 0)
    if keep:
        for e in _enemies(engine):
            _set_pressure(e, keep, char.name)
    char.turn_meter = (getattr(char, "turn_meter", 0.0) or 0.0) - SINK


# ---------------------------------------------------------------- the cast's power

def _in_reach(char, ability, recipient):
    """How many living enemies this row spell is hitting: the ones standing in the same row, or all of them for one that takes everybody."""
    foes = [e for e in (getattr(char, "_tide_engine_enemies", None) or []) if e.is_alive()]
    if getattr(ability, "target_type", None) == "all_enemies" or recipient is None:
        return len(foes)
    from combat.rows import row_of
    return sum(1 for e in foes if row_of(e) == row_of(recipient)) or 1


def power(char, ability, school, recipient):
    """Multiplier the tide puts on a Tideweaver's hit or heal (Ability._damage_multiplier)."""
    spec = spec_of(char)
    aid = str(getattr(ability, "ability_id", ""))
    lvl = level(char)
    m = 1.0
    tp = float(getattr(ability, "tide_power", 0) or 0)
    if tp:
        m *= 1.0 + tp * lvl
    if spec == ABYSS:
        hunger = _t(char, "tideweaver_abyssal_hunger")
        if hunger and recipient is not None and getattr(ability, "damage_school", None) == "shadow":
            m *= 1.0 + hunger * pressure_on(recipient)
        lamps = _t(char, "tideweaver_lamps")
        if lamps and recipient is not None and pressure_on(recipient) >= PRESSURE_MAX:
            m *= 1.0 + lamps
        if aid == "tideweaver_blackwater_lance" and recipient is not None:
            m *= 1.0 + LANCE_PER_STACK * pressure_on(recipient)
        if aid == "tideweaver_hadal_collapse":
            foes = [e for e in getattr(char, "_tide_engine_enemies", []) or []]
            stacks = []
            for e in foes:
                n = pressure_on(e)
                if n:
                    stacks.append(n * (2 if getattr(e, "_tide_marked_by", None) == char.name else 1))
            avg = (sum(stacks) / len(stacks)) if stacks else 0
            if _has_effect(char, "tideweaver_ten_thousand_fathoms"):
                avg *= 2
            m *= 1.0 + COLLAPSE_PER_STACK * avg
            m *= 1.0 + _t(char, "tideweaver_collapse_patience") * (getattr(char, "tide_crush_held", 0) or 0)
    if spec == TEMPEST and school != "healing":
        swell = int(getattr(char, "tide_swell", 0) or 0)
        if getattr(ability, "tide_wave", False) and swell:
            m *= 1.0 + (SWELL_STEP + _t(char, "tideweaver_swell_step")) * swell
        if aid == "tideweaver_rogue_wave":
            m *= 1.0 + (ROGUE_PER_SWELL + _t(char, "tideweaver_rogue_per_swell")) * swell
            if level(char) <= 0:
                m *= 0.5                                    # Endless Wave: at the bottom, half strength
        slack = getattr(char, "_tide_slack", 0.0) or 0.0
        if slack:
            m *= 1.0 + slack
        coil = _has_effect(char, "tideweaver_grandmothers_coil")
        aoe = getattr(ability, "target_type", None) in ("enemy_aoe", "all_enemies")
        halls = _t(char, "tideweaver_kelp_halls") if aoe else 0.0
        if halls:
            m *= 1.0 + min(_t(char, "tideweaver_kelp_halls_most"), halls * max(1, _in_reach(char, ability, recipient)))
        flooding = getattr(char, "tide_flooding", True)
        if coil or (flooding and not aoe) or (not flooding and aoe):
            m *= 1.0 + FLOW_BONUS
            if flooding and not aoe:
                m *= 1.0 + _t(char, "tideweaver_flood_bonus")
            if (not flooding) and aoe:
                m *= 1.0 + _t(char, "tideweaver_ebb_bonus")
    return m


# ---------------------------------------------------------------- the Tideweaver's own turn starts

def on_turn_start(engine, char):
    """Holding the crest (each spec's own), the Wellspring's currents rising it, the Leviathan's restlessness."""
    if not is_tideweaver(char):
        return
    spec = spec_of(char)
    char._tide_front_used = False
    char._tide_engine_enemies = _enemies(engine)
    crest = at_crest(char)
    if crest:
        char.tide_crest_turns = (getattr(char, "tide_crest_turns", 0) or 0) + 1
    else:
        char.tide_crest_turns = 0
    char.tide_turns = (getattr(char, "tide_turns", 0) or 0) + 1
    _mountain(char)
    if spec == LEVIATHAN:
        # restless only after a real turn of its own went by unhit, not on the fight's first turn
        if char.tide_turns > 1 and not getattr(char, "tide_struck", False) and not crest:
            char.tide_restless = True
        char.tide_struck = False
        char._tide_hit_by_last = list(getattr(char, "_tide_hit_by", None) or [])
        char._tide_hit_by = []
        _sea_swollen(char)
        _leviathan_talents(char)
    elif spec == WELLSPRING:
        if crest and _t(char, "tideweaver_patience_mana"):
            mana = int(_t(char, "tideweaver_patience_mana") * max(1, getattr(char, "mana", 0) or 0))
            char.gain_resource("mana", mana)
            _log(engine, char, f"Mother's Patience gives back {mana} Mana")
        if crest:
            for ally in _party(engine, char):
                for e in _currents_from(char, ally):
                    e.tick_growth_pct = ((getattr(e, "tick_growth_pct", 0) or 0) + FULL_SPRING_GROWTH
                                         + _t(char, "tideweaver_full_spring_growth"))
        else:
            need = CURRENTS_TO_RISE - int(char.get_talent_effect("tideweaver_fewer_currents", 0)
                                          if hasattr(char, "get_talent_effect") else 0)
            party = _party(engine, char)
            # three allies, or the whole party when it's smaller: a Wellspring levelling alone still has a tide
            need = max(1, min(need, len(party)))
            with_currents = sum(1 for a in party if _currents_from(char, a))
            if getattr(char, "tide_spring_fed", False):
                with_currents += 1
                char.tide_spring_fed = False
            if with_currents >= need:
                rise(char, 1, "three currents" if need == 3 else "the currents", engine)
    elif spec == ABYSS:
        if crest and char.tide_crest_turns >= 2:
            char.tide_crush_held = (getattr(char, "tide_crush_held", 0) or 0) + 1
            _crush(engine, char)
        if _has_effect(char, "tideweaver_call_of_the_trench_ghost"):
            pushed = False
            for e in _enemies(engine):
                if _push(engine, e, PUSH * 0.5) > 0:
                    pushed = True
            rise(char, 1, "the Trench Ghost", engine)
            _ = pushed


def _sea_swollen(char):
    """Holding the Leviathan's crest: armour climbs each turn, up to five (the regen cut is in hp5_factor)."""
    from combat.status_effects import StatusEffect, EffectType
    turns = min(SWOLLEN_MAX_TURNS, max(0, (getattr(char, "tide_crest_turns", 0) or 0) - 1))
    for e in list(getattr(char, "active_effects", None) or []):
        if getattr(e, "effect_id", None) == "tideweaver_sea_swollen":
            char._discard_effect(e)
    if turns > 0:
        per = SWOLLEN_ARMOR_PCT + _t(char, "tideweaver_swollen_armor")
        eff = StatusEffect("tideweaver_sea_swollen", "Sea-Swollen", EffectType.BUFF, 1, source_name=char.name,
                           stat_mods={"armor_pct": per * turns}, real_time_seconds=None)
        eff.duration = 2
        char.apply_status_effect(eff)
    if hasattr(char, "_recalculate_derived_stats"):
        char._recalculate_derived_stats()


def _leviathan_talents(char):
    """Overflowing Blood (regen past full health becomes a shield) and Patience of the Hill (less damage at low
    tide), refreshed at the start of each turn."""
    from combat.status_effects import StatusEffect, EffectType
    if _t(char, "tideweaver_overflow") and char.current_health >= char.health:
        try:
            from combat.world_curve import world_scale
            per_turn = char.hp5_total() * world_scale(char.level)
        except Exception:                                       # noqa: BLE001
            per_turn = 0
        cap = int(_t(char, "tideweaver_overflow") * char.health)
        have = 0
        for e in list(char.active_effects or []):
            if getattr(e, "effect_id", None) == "tideweaver_overflowing_blood":
                have = int(getattr(e, "absorb", 0) or 0)
                char._discard_effect(e)
        amount = min(cap, have + int(per_turn))
        if amount > 0:
            char.apply_status_effect(StatusEffect("tideweaver_overflowing_blood", "Overflowing Blood",
                                                  EffectType.BUFF, 3, source_name=char.name, stat_mods={},
                                                  absorb=amount, real_time_seconds=None))
    dr = _t(char, "tideweaver_low_tide_dr")
    for e in list(char.active_effects or []):
        if getattr(e, "effect_id", None) == "tideweaver_patience_of_the_hill":
            char._discard_effect(e)
    if dr and level(char) <= LOW_TIDE:
        char.apply_status_effect(StatusEffect("tideweaver_patience_of_the_hill", "Patience of the Hill",
                                              EffectType.BUFF, 2, source_name=char.name,
                                              stat_mods={"damage_taken_pct": -dr}, real_time_seconds=None))


def _crush(engine, char):
    """The Crush: holding the Abyss's crest, every enemy under Pressure takes a pulse, and the caster sinks too."""
    base = float(getattr(char, "_tide_pressure_hit", 0) or 0)
    if base <= 0:
        return
    for e in _enemies(engine):
        n = pressure_on(e)
        if n <= 0:
            continue
        dmg = max(1, int(base * CRUSH_SHARE * n * (1.0 + _t(char, "tideweaver_crush_growth")
                                                      * (getattr(char, "tide_crush_held", 1) or 1))))
        e.current_health = max(0, e.current_health - dmg)
        _log(engine, e, f"is crushed by the deep for {dmg}")
        if not e.is_alive() and hasattr(engine, "combat_log"):
            engine.combat_log.append(f"{e.name} is defeated!")
    char.turn_meter = (getattr(char, "turn_meter", 0.0) or 0.0) - SINK


def on_forced_skip(engine, char):
    """Stunned, silenced or feared: the tide holds its place, Groundswell drops to one stack."""
    if not is_tideweaver(char):
        return
    if spec_of(char) == TEMPEST:
        if getattr(char, "tide_swell", 0) and not (getattr(char, "_tide_unbroken_used", False)
                                                   or _has_effect(char, "tideweaver_storm_front")):
            if (hasattr(char, "get_talent_effect") and char.get_talent_effect("tideweaver_swell_unbroken", 0)
                    and char.tide_swell >= SWELL_MAX):
                char._tide_unbroken_used = True
            else:
                char.tide_swell = min(char.tide_swell, 1)


def on_pass(engine, char):
    """A turn spent casting nothing breaks Groundswell to nothing (the tide still holds)."""
    if is_tideweaver(char) and spec_of(char) == TEMPEST and not _has_effect(char, "tideweaver_storm_front"):
        keep = int(char.get_talent_effect("tideweaver_kept_swell", 0) if hasattr(char, "get_talent_effect") else 0)
        char.tide_swell = min(getattr(char, "tide_swell", 0) or 0, keep)


def hp5_factor(char):
    """The Leviathan's own regen while it plays the tide: Old Hide adds, Sea-Swollen cuts, Barnacle Skin stops it."""
    if not is_tideweaver(char):
        return 1.0
    if _has_effect(char, "tideweaver_barnacle_skin"):
        return 0.0
    f = 1.0
    if _has_effect(char, "tideweaver_old_hide"):
        f += 1.0 / (1.0 + (HP5_FORM_BONUS if getattr(char, "current_form", None) == "leviathan" else 0.0))
    swollen = min(SWOLLEN_MAX_TURNS, max(0, (getattr(char, "tide_crest_turns", 0) or 0) - 1)) if at_crest(char) else 0
    f *= max(0.0, 1.0 - (SWOLLEN_REGEN_CUT + _t(char, "tideweaver_swollen_cut")) * swollen)
    return f


# ---------------------------------------------------------------- Leviathan's Blood

#: Health per turn from each point of spirit, every Tideweaver (Leviathan's Blood). On the OLD straight line: the
#: per-turn regen multiplies hp5 by combat.world_curve.world_scale, so this stays a plain per-point number.
HP5_PER_SPIRIT = 0.12
#: Leviathan Form doubles it ("spirit's health per turn doubled"). All health-per-turn bonuses ADD and apply once
#: (design v6: Leviathan Form +100% and Old Hide +100% make three times the base, not four).
HP5_FORM_BONUS = 1.0
#: THE SOFT CAP (design v6, "High spirit"): past 3% of max health a turn, more spirit gives half the regen, so a
#: well-geared Leviathan can't become unkillable on regen alone.
SOFT_CAP_SHARE = 0.03


def leviathans_blood_hp5(char, eff_spirit):
    """hp5 the class passive adds, on the old-line scale Character.hp5 lives on."""
    bonus = 0.0
    if getattr(char, "current_form", None) == "leviathan":
        bonus += HP5_FORM_BONUS
    raw = max(0.0, eff_spirit) * HP5_PER_SPIRIT * (1.0 + bonus) * (1.0 + _t(char, "tideweaver_blood_pct"))
    try:
        from combat.world_curve import world_scale
        ws = max(1e-9, world_scale(getattr(char, "level", 1)))
    except Exception:                                           # noqa: BLE001
        ws = 1.0
    cap = SOFT_CAP_SHARE * max(1, getattr(char, "health", 0) or 0) / ws
    if raw > cap:
        raw = cap + (raw - cap) * 0.5
    return raw
