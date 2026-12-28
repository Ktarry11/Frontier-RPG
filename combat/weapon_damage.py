"""THE PHYSICAL DAMAGE PIPELINE: how a weapon strike's damage is built, in one place.

Kyle, 27 Nov 2026 (the combat backlog): "Almost all physical abilities appear to scale primarily from Attack
Power while ignoring weapon damage and weapon statistics", "a naked Shaman's Lightning Bolt can scale better than
when equipped with a purple two-handed axe", "Review the underlying damage calculation system rather than
individually adjusting every affected ability."

MEASURED FIRST (level 60): a special was effect_value + AP x coefficient + ONE flat weapon roll. The rank curve
makes effect_value large (Stormstrike 2,243, Heroic Strike 1,110), so a rare one-hander added ~360 and an epic
two-hander ~630 to a 2,000-3,000 hit: going from naked to epic was worth ~25%. Ranged specials that are shots
(Steady Shot, Aimed Shot, Multi-Shot) rolled the MELEE weapon and melee attack power, so the bow did nothing for
them, and a naked hand rolled 0.

THE PIPELINE (Kyle's order):
  1. weapon damage    - the hand(s) the ability uses, rolled (fists when unarmed)
  2. attack power     - melee or ranged, times the ability's coefficient (combat/ability_scaling.py)
  3. hands            - main hand only, both weapons (strikes_both_weapons), or the ranged slot (reach "ranged",
                        ranged_damage). A main-hand special's off hand still takes its own white swing beside it
                        (combat/abilities.py).
  4. coefficients     - the ability's rank value is split into a fixed part and a WEAPON part:
                            strike = (rank value + E) x ((1 - W) + W x roll / E)
                        E is what a level-appropriate rare one-hander (ranged: a rare bow) rolls on average at
                        the caster's level, W the ability's weapon share. At E the strike is exactly what it was
                        before (rank value + one average weapon roll), so the balance passes still hold; the
                        weapon now moves W of the whole hit instead of a small flat add. Naked is ~58% of that,
                        an epic two-hander ~145%.
  5. talents/buffs    - Ability._damage_multiplier, unchanged
  6. hit and crit     - unchanged
  7. procs            - weapon procs fire off the strike (combat/abilities.py: proc eligibility)

WEAPON SHARE (W), unless the ability's data names one ("weapon_share"):
  single-target strikes and shots 0.6, area strikes 0.45, finishers that spend all their points 0.3, a strike in a
  magic school (Searing Blade, Purifier's Edge) 0.4. The basic Attack is pure weapon (W 1, no rank value).
"""

from combat.world_curve import world_scale

RARE_BUDGET = 1.7          # data/items/rarity.json, rare stat_budget_multiplier: the reference weapon
TIER_ONE_HAND = 1.0
TIER_RANGED = 0.85
UNARMED_BUDGET = 0.5       # fists roll like a poor weapon (Classic's unarmed is roughly a grey dagger)
OFFHAND_PENALTY = 0.5

SHARE_SINGLE = 0.6
SHARE_AOE = 0.45
SHARE_FINISHER = 0.3
SHARE_MAGIC_SCHOOL = 0.4


def _raw_avg(item_level, budget, tier):
    """The generator's average hit (entities/loot_generator.generate_weapon), before the world curve."""
    return (max(1, item_level) * 1.1 + 6.4) * budget * tier


def expected_roll(level, ranged=False):
    """E: what a level-appropriate rare weapon rolls on average at this level, after the world curve."""
    lv = max(1, int(level or 1))
    return _raw_avg(lv, RARE_BUDGET, TIER_RANGED if ranged else TIER_ONE_HAND) * world_scale(lv)


def unarmed_range(level):
    """Fists: (min, max) before the world curve."""
    avg = _raw_avg(max(1, int(level or 1)), UNARMED_BUDGET, TIER_ONE_HAND)
    return max(1, int(avg * 0.85)), max(2, int(avg * 1.15))


def _rng(item):
    return (getattr(item, "weapon_damage_min", 0) or 0, getattr(item, "weapon_damage_max", 0) or 0)


def average_roll(caster, mode):
    """The caster's AVERAGE weapon roll for `mode` ("main", "both", "ranged"), after the world curve - what a
    tooltip shows. Mirrors Character.get_weapon_damage_roll without touching the dice."""
    eq = getattr(caster, "equipment", None)
    if eq is None:
        return 0.0
    ws = world_scale(getattr(caster, "level", 1))
    if mode == "ranged":
        w = eq.get_ranged_weapon()
        lo, hi = _rng(w) if w else (0, 0)
        return (lo + hi) / 2.0 * ws if hi > 0 else 0.0
    mh = eq.get_main_hand_weapon()
    lo, hi = _rng(mh) if mh else (0, 0)
    if hi <= 0:
        lo, hi = unarmed_range(getattr(caster, "level", 1))
    total = (lo + hi) / 2.0
    if mode == "both":
        oh = caster._offhand_weapon() if hasattr(caster, "_offhand_weapon") else None
        if oh is not None:
            olo, ohi = _rng(oh)
            bonus = caster._offhand_bonus() if hasattr(caster, "_offhand_bonus") else 1.0
            total += (olo + ohi) / 2.0 * OFFHAND_PENALTY * bonus
    return total * ws


def mode_for(ability, caster):
    """Which hand(s) this physical ability uses: "ranged", "both" or "main"."""
    if getattr(caster, "char_class", None) == "Legionnaire":
        return "both" if ability.is_basic_attack(caster) or getattr(ability, "strikes_both_weapons", False) else "main"    # he throws it off his weapon and shield, not out of the ranged slot
    if ability.effect_type == "ranged_damage" or getattr(ability, "reach", None) == "ranged" \
            or getattr(ability, "requires_ranged_weapon", None):
        return "ranged"
    if ability.is_basic_attack(caster) or getattr(ability, "strikes_both_weapons", False):
        return "both"
    return "main"


def uses_ranged_weapon(ability, caster):
    """A shot rolls the ranged slot - but only if one is equipped; a hunter with no bow still throws a punch's
    worth via the melee roll rather than nothing (Shoot itself is gated on the weapon elsewhere)."""
    if mode_for(ability, caster) != "ranged":
        return False
    eq = getattr(caster, "equipment", None)
    w = eq.get_ranged_weapon() if eq is not None else None
    return bool(w and (getattr(w, "weapon_damage_max", 0) or 0) > 0)


def weapon_share(ability):
    explicit = getattr(ability, "weapon_share", None)
    if isinstance(explicit, (int, float)):
        return max(0.0, min(1.0, float(explicit)))
    if getattr(ability, "spends_all", False) or getattr(ability, "secondary_cost", None):
        return SHARE_FINISHER      # Eviscerate, Envenom...: a finisher spends points, not the blade
    school = getattr(ability, "damage_school", None)
    if school not in (None, "physical") and not isinstance(school, (list, tuple)) and str(school) != "physical":
        return SHARE_MAGIC_SCHOOL
    if isinstance(school, (list, tuple)) and any(str(s) != "physical" for s in school):
        return SHARE_MAGIC_SCHOOL
    if ability.target_type in ("enemy_aoe", "all_enemies") or getattr(ability, "is_aoe", False):
        return SHARE_AOE
    return SHARE_SINGLE


def strike(ability, caster, roll, ranged=False):
    """Steps 1, 2 and 4: the strike before talents, buffs, armour and crit, from a weapon roll.

    The basic Attack is the weapon itself plus attack power. Every other physical ability splits its rank value
    into a fixed part and a weapon part (see the module note)."""
    from combat.abilities import _scaling_coef
    ap = (getattr(caster, "ranged_attack_power", 0) if ranged else getattr(caster, "attack_power", 0)) or 0
    ap_part = ap * _scaling_coef(ability, "ap", caster)
    if ability.is_basic_attack(caster) or not ability.effect_value:
        return ability.effect_value + ap_part + roll
    E = expected_roll(getattr(caster, "level", 1), ranged=ranged)
    if E <= 0:
        return ability.effect_value + ap_part + roll
    W = weapon_share(ability)
    return ap_part + (ability.effect_value + E) * ((1.0 - W) + W * (roll / E))


def is_melee_weapon_strike(ability, caster):
    """Step 7's eligibility: weapon procs (Windfury, Flametongue, Rockbiter, crusader-style enchants) fire off any
    melee strike that uses the weapon - the basic Attack and every physical special - and never off a spell, a
    DoT tick, a heal or a shot."""
    if ability.effect_type != "damage":
        return False
    if ability.is_basic_attack(caster):
        return True
    if mode_for(ability, caster) == "ranged":
        return False
    return weapon_share(ability) > 0


# ---------------------------------------------------------------------------------------------------------------------
# WEAPON SPEED (Kyle, 8 Dec 2026: "could we actually implement a speed in this game?", then "lets start to build these
# systems"). Every weapon always had an attack speed (data/items/weapon_types.json base_attack_speed: a dagger 1.7, a
# one-hander 2.4-2.6, a greataxe 3.6) and nothing read it. Now the WHITE SWING (the basic Attack) runs on it:
#   * how long until your next turn: a swing spends MEDIUM x speed / REF_SPEED of the turn meter, so a dagger's comes
#     back at about a short cast (0.49 of the bar) and a greataxe's at about a long one (1.04);
#   * how hard it lands: the swing's damage is scaled by the same ratio, so a slow weapon hits bigger and a fast one
#     lands more often, and damage per bar spent is what it always was. Nobody's weapon got better or worse, only
#     faster or slower.
# Specials keep their own cast speed and roll the weapon unscaled (Classic's normalised weapon damage), so a slow
# two-hander doesn't sneak a bonus into every Mortal Strike.
REF_SPEED = 2.6               # a one-hander's speed: the swing that costs exactly a medium turn
SPEED_RATIO_MIN, SPEED_RATIO_MAX = 0.6, 1.45


def speed_of(item):
    """A weapon's attack speed: its own, or its type's (data/items/weapon_types.json). 0 for no weapon."""
    if item is None:
        return 0.0
    get = item.get if isinstance(item, dict) else (lambda k, d=None: getattr(item, k, d))
    s = get("attack_speed", 0) or 0
    if s:
        return float(s)
    wt = get("weapon_type", None)
    if not wt:
        return 0.0
    return float(_base_speeds().get(wt, 0.0))


_BASE = None


def _base_speeds():
    global _BASE
    if _BASE is None:
        import json
        from pathlib import Path
        try:
            wt = json.loads((Path(__file__).resolve().parent.parent / "data/items/weapon_types.json")
                            .read_text(encoding="utf-8"))["weapon_types"]
            _BASE = {k: v.get("base_attack_speed", 0.0) or 0.0 for k, v in wt.items()}
        except (OSError, ValueError, KeyError):
            _BASE = {}
    return _BASE


def speed_ratio(speed):
    if not speed:
        return 1.0
    return max(SPEED_RATIO_MIN, min(SPEED_RATIO_MAX, float(speed) / REF_SPEED))


def swing_weapon(caster, ranged=False):
    eq = getattr(caster, "equipment", None)
    if eq is None:
        return None
    w = eq.get_ranged_weapon() if ranged else eq.get_main_hand_weapon()
    if w is None or not (getattr(w, "weapon_damage_max", 0) or 0):
        return None
    return w


def hand_ratio(caster, both=True, ranged=False):
    """The speed ratio of what the caster swings: the ranged weapon, the main hand, or (dual-wielding, `both`) the
    two hands weighed by how much of the swing each one carries.

    DUAL WIELDING (Kyle, 8 Dec 2026: "We also need to ensure we deal with dual wielding properly"). A white swing (and a
    both-weapons special like Stormstrike) swings both hands at once. Each hand's part is its average roll (the off
    hand's at the off-hand penalty and its talents), and the swing's ratio is those parts' speeds weighed by size, so a
    slow main hand with a fast off hand lands and comes back in between, and damage per bar still holds."""
    if ranged:
        return speed_ratio(speed_of(swing_weapon(caster, True)))
    mh = swing_weapon(caster, False)
    r_mh = speed_ratio(speed_of(mh))
    oh = caster._offhand_weapon() if (both and hasattr(caster, "_offhand_weapon")) else None
    if oh is None:
        return r_mh
    lo, hi = _rng(mh) if mh else unarmed_range(getattr(caster, "level", 1))
    olo, ohi = _rng(oh)
    bonus = caster._offhand_bonus() if hasattr(caster, "_offhand_bonus") else 1.0
    p_mh = (lo + hi) / 2.0
    p_oh = (olo + ohi) / 2.0 * OFFHAND_PENALTY * bonus
    if p_mh + p_oh <= 0:
        return r_mh
    return (p_mh * r_mh + p_oh * speed_ratio(speed_of(oh))) / (p_mh + p_oh)


def swing_ratio(caster, ranged=False):
    """How much of a medium turn the caster's white swing spends, and how much harder (or softer) it lands: both
    hands, if dual-wielding (hand_ratio)."""
    return hand_ratio(caster, both=True, ranged=ranged)


def swing_cost(caster, ranged=False):
    from combat.abilities import MEDIUM_SPEED
    return MEDIUM_SPEED * swing_ratio(caster, ranged)


def speed_lines(item):
    """The item card's speed and damage-per-second lines for a weapon, or []."""
    lo = (item.get("weapon_damage_min") if isinstance(item, dict) else getattr(item, "weapon_damage_min", 0)) or 0
    hi = (item.get("weapon_damage_max") if isinstance(item, dict) else getattr(item, "weapon_damage_max", 0)) or 0
    s = speed_of(item)
    if not hi or not s:
        return []
    from combat.abilities import MEDIUM_SPEED, cast_speed_label
    word = cast_speed_label(MEDIUM_SPEED * speed_ratio(s)).replace(" cast", " swing")
    clo, chi = card_damage(item)
    return [f"Speed {s:.2f}  ({word})", f"({(clo + chi) / 2.0 / s:.1f} damage per second)"]


# SPECIALS FEEL THE WEAPON TOO (Kyle, 8 Dec 2026: "we need to ensure weapon speed impacts attacks too etc. For
# example....a 2H swing with stormstrike that is a fast weapon vs a slow weapon should be different"). A weapon special
# (any physical strike that rolls the weapon, the basic Attack aside) now rolls its weapon scaled by the weapon's speed,
# and spends the bar scaled by the same amount on the weapon's SHARE of the strike (weapon_share above):
#     damage factor  ~  (1 - W) + W x ratio        bar factor  =  (1 - W) + W x ratio
# so a Stormstrike with a slow two-hander lands a bigger hit and your next turn comes later, a fast one hits lighter
# and comes back sooner, and damage per bar spent doesn't move. A free action (is_instant: shocks, stings, throws
# that don't end your turn) stays normalised, or a slow weapon would be a free bonus on them.
def special_ratio(ability, caster, ranged=False):
    """How much a special's weapon roll is scaled by its weapon's speed (1.0 for the basic Attack and free actions)."""
    if getattr(ability, "is_instant", False):
        return 1.0
    if hasattr(ability, "is_basic_attack") and ability.is_basic_attack(caster):
        return 1.0
    return hand_ratio(caster, both=bool(getattr(ability, "strikes_both_weapons", False)), ranged=ranged)


def special_cost_factor(ability, caster):
    """How much a weapon special's bar cost is scaled by its weapon's speed."""
    if getattr(ability, "effect_type", None) not in ("damage", "ranged_damage"):
        return 1.0
    ranged = mode_for(ability, caster) == "ranged"
    r = special_ratio(ability, caster, ranged)
    if r == 1.0:
        return 1.0
    w = weapon_share(ability)
    return (1.0 - w) + w * r



def card_damage(item):
    """What one swing of this weapon really lands for (its roll at its speed): the item card's Damage line. A weapon's
    stored range is its roll at the reference speed; combat scales a swing by the weapon's speed (above), so the card
    says what the hit is."""
    get = item.get if isinstance(item, dict) else (lambda k, d=None: getattr(item, k, d))
    lo, hi = get("weapon_damage_min", 0) or 0, get("weapon_damage_max", 0) or 0
    s = speed_of(item)
    if not s or not hi:
        return lo, hi
    r = speed_ratio(s)
    return max(1, int(round(lo * r))), max(1, int(round(hi * r)))


#: SPEEDS WITHIN A TYPE (Kyle, 8 Dec 2026: "Since i know we want variety"): every weapon type swings across a band, so
#: two greataxes can be a 3.3 and a 3.8. (low, high), in tenths; inside the bands combat reads (REF_SPEED x the
#: SPEED_RATIO clamp), and each type stays in its own swing word: daggers short, two-handers long.
SPEED_BANDS = {"dagger": (1.6, 1.9), "fist_weapon": (1.7, 2.1), "sword_1h": (2.2, 2.8), "axe_1h": (2.4, 2.9),
               "mace_1h": (2.4, 2.9), "sword_2h": (3.1, 3.6), "axe_2h": (3.3, 3.8), "mace_2h": (3.3, 3.8),
               "polearm": (3.0, 3.6), "staff": (2.9, 3.4), "bow": (2.5, 3.0), "gun": (2.4, 2.9),
               "crossbow": (2.6, 3.2), "wand": (1.6, 2.1), "thrown": (1.6, 2.0)}


def banded_speed(weapon_type, seed):
    """A weapon's own speed in its type's band, seeded (a name) so it never moves."""
    import zlib
    band = SPEED_BANDS.get(weapon_type)
    if not band:
        return 0.0
    lo, hi = band
    steps = int(round((hi - lo) * 10))
    return round(lo + (zlib.crc32(str(seed).encode("utf-8")) % (steps + 1)) / 10.0, 1)
