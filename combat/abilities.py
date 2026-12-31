"""
Ability system. Defines abilities with costs, cooldowns, and effects.

RANK SYSTEM (added post-Phase-6):
Abilities now rank up like classic WoW - Rank 1/2/3/etc, learned at fixed
even-numbered levels (see combat/rank_generator.py for the spacing rules),
rather than continuously auto-scaling with character level. Each rank has
its own cost and effect_value. Mana-costing abilities have cost increase
per rank (matching WoW); Rage/Energy/other non-Mana resources keep a FLAT
cost across all ranks (also matching WoW - Rage/Energy abilities never got
more expensive as they ranked up, only their damage grew).

Ability.cost / Ability.effect_value / Ability.name / Ability.description
remain simple properties for backward compatibility with UI code
(combat_screen.py, character_sheet_screen.py) - they now read from
whichever rank is currently unlocked for the owning character, rather than
being fixed at construction time.
"""
import re
from enum import Enum
from combat.rank_generator import generate_ranks
from combat.status_effects import StatusEffect, EffectType, _UNSET, DamageSchool
from combat import laws as _laws


# ----------------------------------------------------------------------
# LEVEL-DIFFERENCE DAMAGE SCALING
# ----------------------------------------------------------------------
# Without this, a party could out-level content by 10+ levels and still
# trade damage roughly evenly with it (armor/resist alone doesn't scale
# fast enough to matter) - Kyle's level-3 full party was taking down
# level-16 bosses. WoW handles this with to-hit/crit/avoidance tables tied
# to level delta; for this game a single symmetric multiplier on the
# ATTACKER's side of take_damage is simpler to reason about and tune, and
# it works identically whether the player is over- or under-leveled.
#
# +8% damage dealt per level the attacker is ABOVE the defender, and the
# same curve going the other way (an under-leveled attacker deals less),
# clamped so it never fully trivializes or wipes a fight in one hit.
LEVEL_DIFF_PER_LEVEL = 0.08
LEVEL_DIFF_MIN_MULT = 0.15
LEVEL_DIFF_MAX_MULT = 4.0



def _scaling_coef(ability, kind, caster=None):
    """How much of the caster's power this ability adds per point, at its current rank and the caster's level
    (combat/ability_scaling.py: low ranks and outlevelled ranks take less, as in Classic)."""
    from combat.ability_scaling import coefficient
    return coefficient(ability, kind, caster)


def _heal_power(caster):
    """Healing power on the scale heals were tuned for. A character's is on the item scale and says so
    (entities/power_scale.py); a pet's or a monster's never moved."""
    v = getattr(caster, "combat_healing_power", None)
    return v if v is not None else (getattr(caster, "healing_power", 0) or 0)


def _spell_power(caster):
    """Generic spell power on the scale combat was tuned for (see _heal_power)."""
    v = getattr(caster, "combat_spell_power", None)
    return v if v is not None else (getattr(caster, "spell_power", 0) or 0)

def _hit_vs(caster, target, kind, default):
    """The caster's hit chance for an attack of `kind` against THIS target (Character.hit_chance_vs: Classic's
    table by level gap, spell vs physical, dual-wield white swings). Anything without the method (a Monster, a
    pet template) keeps the chance it carried."""
    fn = getattr(caster, "hit_chance_vs", None)
    if fn is None or target is None:
        return default
    try:
        return fn(kind, target)
    except Exception:                                          # noqa: BLE001
        return default


def level_diff_multiplier(attacker_level, defender_level):
    """Symmetric damage multiplier from attacker/defender level gap.

    Positive level_diff (attacker higher) -> multiplier > 1 (more damage).
    Negative level_diff (attacker lower)   -> multiplier < 1 (less damage).
    Applies identically to player-attacks-monster and monster-attacks-player,
    so a level 25 player one-shots a level 5 boar AND a level 25 mob
    steamrolls a level 5 player - the same rule both directions.
    """
    if attacker_level is None or defender_level is None:
        return 1.0
    diff = attacker_level - defender_level
    mult = 1.0 + diff * LEVEL_DIFF_PER_LEVEL
    return max(LEVEL_DIFF_MIN_MULT, min(LEVEL_DIFF_MAX_MULT, mult))



def _landed_note(target):
    """" (as Frost)" when a rune's conversion turned the hit into another school (Monster.take_damage sets
    landed_as), so the log says why a fire-immune target just took a Fireball. Empty when it landed as cast."""
    school = getattr(target, "landed_as", None)
    if not school:
        return ""
    name = getattr(school, "value", school)
    return f" (as {str(name).replace('_', ' ').title()})"

class ResourceType(Enum):
    RAGE = "rage"
    ENERGY = "energy"
    MANA = "mana"
    HEALTH = "health"
    STATIC = "static"              # Stormbringer: stacks 0-100, risk of Discharge at max
    INSANITY = "insanity"           # Cultist: 0-100, more dmg at high stacks, risk at max
    COMBO = "combo"                 # Templar: Opener -> Followup -> Combo Breaker chain
    LIFE_FORCE = "life_force"       # Necromancer: pool for summoning/maintaining undead
    ROUNDS = "rounds"               # Unused - Tinker actually uses Mana; "Rounds"
                                     # are ammo-loadout self-buffs (see
                                     # data/abilities/tinker.json), not a
                                     # spendable resource. Kept in the enum in
                                     # case a future class wants a real
                                     # ammo-count resource.
    RUNES = "runes"                 # Runemaster: up to 4 stored, cycles Frost/Fire/Arcane
    SOULS = "souls"                 # Reaper: harvested from kills, spent on burst
    FOCUS = "focus"                 # Witch Hunter
    DEATHFIRE = "deathfire"         # Knight of Xoroth: combo-point-style finisher currency
    FELFURY = "felfury"             # Felsworn: passive charges + toggleable Demon Form
    ARCHERY_POINTS = "archery_points"  # Ranger: banks toward a payoff
    SOLAR_POWER = "solar_power"     # Sun Cleric: builds from spells, unleashed at threshold
    VITALITY = "vitality"           # Bloodmage: HP spent as a resource alongside Rage
    FORCE = "force"                 # Legionnaire: 0-100, filled a different way by each spec (combat/force.py)
    TIDE = "tide"                   # Tideweaver: 0-5, rises a different way for each spec, back to 0 after a fight
    SCRAP = "scrap"                 # Tinker: salvage banked by Makeshift Dynamite and
                                     # friends, spent to enter and sustain Mechsuit
                                     # form. CoA is explicit that this is a real
                                     # resource, not an ability name: five of its
                                     # talents generate a NUMBERED quantity of it
                                     # parallel to mana ("grant you 5 Scrap and 2% of
                                     # your maximum mana", "gaining 10 Scrap and 25
                                     # mana every 1 sec", "Generates 10 Scrap"), and
                                     # the Mechanics spec page calls the spec
                                     # "a Scrap-fueled ranged/pet hybrid" where you
                                     # "dump Scrap into Build: Mechsuit" and "running
                                     # Scrap to zero mid-transformation ejects you
                                     # from the Mechsuit" - likening it to
                                     # "Soul Shards -> Metamorphosis". Without an
                                     # enum member, resource_type "scrap" fell
                                     # through _RESOURCE_BY_NAME to MANA, so a
                                     # scrap-costed ability was castable at 0 scrap
                                     # and spent none.


# Single source of truth for "what resource(s) does this class use".
# UI screens (combat_screen.py, character_sheet_screen.py) and Character's
# stat recalculation both read this instead of hardcoding per-class name
# checks in three different places - that duplication is exactly what let
# Warrior/Rogue/Hunter end up with a computed-but-unused Mana pool, and let
# Hunter/Mage/Warlock/Druid/Paladin's real Mana bars silently fail to render
# after the roster expanded past the original 4 launch classes.
#
# Each entry is (primary_resource, secondary_resource_or_None). The primary
# is what drives the main resource bar and what abilities are assumed to
# cost by default (matches the single-resource model the original 9 classes
# use). The secondary is a class-defining mechanic layered on top (Insanity,
# Deathfire, Solar Power, etc.) - these are DATA ONLY for now, matching
# Kyle's direction that skills/abilities for the CoA roster come in a later
# pass. No combat logic consumes secondary resources yet; Character just
# tracks a pool for each so the UI and future ability system have something
# real to read from instead of needing another rework.
#: ONE COMBO POINT on the 100-point bar (Kyle, 27 Nov 2026: "Combo points should only go to 5"). A Rogue's or a cat
#: Druid's generators grant 20 and the pool caps at 100, so it always held 0-5 points; it now SAYS 0-5 everywhere
#: instead of 0-100. A Templar's combo is its own chain currency (costs of 30 and 48), so it keeps the bar.
COMBO_POINT = 20
COMBO_POINTS_MAX = 5


def shows_combo_points(char_class, rtype):
    """True when this pool should read as 0-5 combo points rather than a 0-100 bar."""
    return getattr(rtype, "value", rtype) == "combo" and char_class != "Templar"


def combo_points(value):
    """Whole combo points in a combo pool value."""
    return max(0, min(COMBO_POINTS_MAX, int(round((value or 0) / COMBO_POINT))))


CLASS_RESOURCE_MAP = {
    # Original 9
    "Warrior": (ResourceType.RAGE, None),
    # Class 32 (Kyle and a friend, 28 Dec 2026): one bar, Force, for all three specs (combat/force.py)
    "Legionnaire": (ResourceType.FORCE, None),
    # Combo points added 5 Nov 2026 on Kyle's call. They were missing
    # entirely - the Rogue was Energy-only - and 13 of the 83 real WotLK
    # Rogue talents are written in terms of them (Relentless Strikes, Seal
    # Fate, Setup, Initiative, Premeditation, Honor Among Thieves, Cut to
    # the Chase, Lethality, Ruthlessness, Riposte, ...). COMBO already
    # existed as a ResourceType because Templar uses it as a PRIMARY; the
    # Rogue is the first class to carry it as a second pool, which is what
    # needed Ability.secondary_cost - a finisher pays Energy AND combo,
    # and one cost field cannot do both.
    #
    # Scaled to the 100-point bar the engine gives every resource, exactly
    # as Templar does it: a generator grants 20 (one "combo point") and a
    # finisher costs 20/40/60, so the familiar 1-5 points read as 20-100.
    "Rogue": (ResourceType.ENERGY, ResourceType.COMBO),
    "Hunter": (ResourceType.MANA, None),
    "Mage": (ResourceType.MANA, None),
    "Warlock": (ResourceType.MANA, None),
    "Priest": (ResourceType.MANA, None),
    "Druid": (ResourceType.MANA, None),
    "Shaman": (ResourceType.MANA, None),
    "Paladin": (ResourceType.MANA, None),

    # 21 CoA classes (resources only - no abilities yet, see class docstring above)
    "Necromancer": (ResourceType.LIFE_FORCE, None),
    "Pyromancer": (ResourceType.MANA, None),
    "Cultist": (ResourceType.MANA, ResourceType.INSANITY),
    "Starcaller": (ResourceType.MANA, ResourceType.ENERGY),  # confirmed via screenshots (Celestial Strike costs Energy) - was wrongly Mana-only
    "Sun Cleric": (ResourceType.MANA, ResourceType.SOLAR_POWER),  # confirmed via handoff doc: pure Mana + Solar Power sub-resource, no Rage in any spec (was wrongly noted "also uses Rage")
    "Tinker": (ResourceType.MANA, ResourceType.SCRAP),  # "Rounds" are NOT a
    # resource - they're a swappable ammo-loadout buff (Armor-Piercing/
    # Overcharged/Medic Rounds, ~1hr duration, one active at a time via
    # exclusive_group) implemented as ordinary self-buff abilities. SCRAP is,
    # though - see ResourceType.SCRAP. Makeshift Dynamite already generated it
    # and nothing could receive or spend it.
    "Runemaster": (ResourceType.MANA, ResourceType.RUNES),
    "Primalist": (ResourceType.MANA, ResourceType.RAGE),  # dual-resource builder/
    # spender, same shape as Stormbringer's Mana->Static: Mana-cost spells
    # (Geode Barrage) generate Rage, Rage-cost abilities (Wildclaw, Hand of
    # the Earthmother) spend it on payoffs. Confirmed via CoA screenshot
    # tooltips - NOT pure Rage-from-melee like a Warrior.
    "Reaper": (ResourceType.MANA, ResourceType.SOULS),
    "Venomancer": (ResourceType.MANA, None),  # spec-dependent (Mana OR Rage) - defaulted to Mana, see reference doc
    "Chronomancer": (ResourceType.MANA, None),
    "Bloodmage": (ResourceType.RAGE, ResourceType.VITALITY),  # spends own HP (Vitality) alongside Rage
    "Guardian": (ResourceType.ENERGY, None),
    # Mana is the primary pool; Static is BANKED by spending Mana on builders
    # and then spent on payoff abilities. Static is the class-defining
    # mechanic but Mana is what actually gates the rotation, which is why
    # Mana is primary here.
    "Stormbringer": (ResourceType.MANA, ResourceType.STATIC),
    "Felsworn": (ResourceType.FELFURY, None),
    "Barbarian": (ResourceType.ENERGY, None),
    "Witch Doctor": (ResourceType.MANA, None),
    "Witch Hunter": (ResourceType.FOCUS, None),
    "Knight of Xoroth": (ResourceType.RAGE, ResourceType.DEATHFIRE),
    "Templar": (ResourceType.COMBO, None),
    "Ranger": (ResourceType.ARCHERY_POINTS, None),
    # Class 31 (Kyle, 20 Dec 2026: "they use mana and tide"). Mana pays for almost everything; the Tide is 0-5 and
    # rises a different way for each spec (combat/tide.py). Design: claude/tideweaver_design.md.
    "Tideweaver": (ResourceType.MANA, ResourceType.TIDE),
}


#: effect_types that may be cast OUT OF COMBAT, on yourself or a companion.
#:
#: Kyle, 2026-10-31: "for some reason i can attack my own party on the 'cast' outside
#: thing....this should only be for things that buff or heal. Why am i able to cleave my party
#: members."
#:
#: The out-of-combat panel used to filter on target_type != "enemy", which sounds right and is
#: not: target_type is None on 251 abilities and "enemy_aoe" on 199, and neither string equals
#: "enemy". So every Cleave, every untyped Fireball and every DoT in the game sailed through the
#: filter and was offered up with the party as the target list.
#:
#: An ALLOWLIST, not a denylist, and keyed on what the ability DOES rather than who it claims to
#: point at. The failure mode being fixed is a damaging ability leaking through, so a new
#: effect_type added later must default to "not castable out here" rather than to "fine".
OUT_OF_COMBAT_EFFECTS = frozenset({
    "heal", "hot", "buff", "dispel", "restore_resource", "shapeshift", "tank_stance",
    "summon_pet", "revive", "reset_cooldowns", "enable_instant_cast", "totem_loadout",
})


#: What may be cast WITHOUT ending your turn. Kyle, 15 Nov 2026: "I meant only to have buffs like
#: icy veins, or power infusion etc. Or natures swiftness." Throughput and defensive cooldowns, the
#: "next cast is instant" effects, cooldown resets and cooldown resource bursts (Innervate, Life Tap).
#: Attacks, crowd control, heals, dispels, summons and forms always cost the turn.
FREE_ACTION_EFFECTS = frozenset({"buff", "enable_instant_cast", "reset_cooldowns", "restore_resource",
                                 "totem_loadout"})

#: A free action must be a real cooldown. A no-cooldown buff (a Seal, a Blessing, a weapon imbue) is
#: set-up, and costs the turn like any other cast.
FREE_ACTION_MIN_COOLDOWN = 3


def is_free_action(effect_type, target_type, cooldown):
    """True if an ability marked instant really is allowed to skip the end of the turn."""
    return (effect_type in FREE_ACTION_EFFECTS
            and target_type not in ("enemy", "enemy_aoe")
            and (cooldown or 0) >= FREE_ACTION_MIN_COOLDOWN)


def is_castable_out_of_combat(ability):
    """True if this ability is something you would cast on your own party in a field.

    Deliberately excludes damage_and_heal: there is no enemy out here for the damage half to
    land on, so what is left is a heal with a missing limb rather than a heal.
    """
    if getattr(ability, "effect_type", None) not in OUT_OF_COMBAT_EFFECTS:
        return False
    # A belt-and-braces check on the other axis: nothing aimed at an enemy, whatever its
    # effect_type says. A "buff" that targets an enemy is a debuff wearing a hat.
    return getattr(ability, "target_type", None) not in ("enemy", "enemy_aoe")


def get_class_resource(char_class, character=None):
    """Return the PRIMARY ResourceType this class uses, defaulting to Mana
    for any unrecognized class rather than raising. This is what the main
    resource bar (combat_screen.py, character_sheet_screen.py) displays.

    character (optional): when given and currently shapeshifted (see
    combat/forms.py), the form's resource type overrides the class
    default - real WOTLK Bear/Dire Bear Form use Rage and Cat Form uses
    Energy regardless of the Druid's normal Mana pool. Callers that only
    have a bare char_class string (not a live Character) keep working
    exactly as before; this parameter is additive, not a breaking change
    to the 13 existing call sites that don't pass it.
    """
    if character is not None:
        form_id = getattr(character, "current_form", None)
        if form_id:
            from combat.forms import resource_for_form
            form_resource = resource_for_form(form_id)
            if form_resource is not None:
                return form_resource
    primary, _ = _lookup_class_resource(char_class)
    return primary


def _lookup_class_resource(char_class):
    """Case-insensitive lookup into CLASS_RESOURCE_MAP.

    Real bug found: the map's keys are title-cased ("Rogue", "Warrior")
    and the old direct .get() silently fell back to (Mana, None) for ANY
    casing mismatch or typo, with no warning. Every real data file uses
    correct title-case so this hasn't bitten actual gameplay yet, but a
    resource lookup that fails silently instead of loudly is exactly the
    kind of landmine that shows up later as "why is this class's bar
    wrong" with no error to point at. Now case-insensitive, and warns
    once per unrecognized class instead of pretending Mana is correct.
    """
    if char_class in CLASS_RESOURCE_MAP:
        return CLASS_RESOURCE_MAP[char_class]
    # Lowercasing alone was not enough: the map is keyed by display name, so the four two-word
    # classes (Sun Cleric, Witch Doctor, Witch Hunter, Knight of Xoroth) never matched their id
    # and every one of them silently reported Mana. class_key collapses the space too.
    from core.class_names import class_key
    want = class_key(char_class)
    for key, value in CLASS_RESOURCE_MAP.items():
        if class_key(key) == want:
            return value
    if char_class not in _WARNED_UNKNOWN_CLASSES:
        _WARNED_UNKNOWN_CLASSES.add(char_class)
        print(f"[get_class_resource] WARNING: unrecognized char_class {char_class!r}, defaulting to Mana")
    return (ResourceType.MANA, None)


_WARNED_UNKNOWN_CLASSES = set()


def get_class_secondary_resource(char_class):
    """Return the SECONDARY ResourceType this class uses, or None if it only
    has one resource. Data-only for now (see CLASS_RESOURCE_MAP docstring) -
    no combat logic spends from this yet."""
    _, secondary = _lookup_class_resource(char_class)
    return secondary


# Resource types whose ability cost is allowed to increase per rank, matching
# WoW: only Mana-costing abilities got more expensive as they ranked up.
_SCALES_COST_WITH_RANK = {ResourceType.MANA}


class _Bare:
    """A caster with nothing on, to read a skill's base off: no attack, spell or healing power, and fists. Everything else about them (level, spec, talents) is as it is."""

    attack_power = ranged_attack_power = spell_power = healing_power = combat_spell_power = combat_healing_power = 0

    class equipment:                                           # noqa: N801  (it's asked what's in his hands, and there's nothing)
        slots = {}
        get_main_hand_weapon = get_ranged_weapon = staticmethod(lambda: None)

    def __init__(self, who):
        self.__dict__["_who"] = who

    def __getattr__(self, name):
        return getattr(self.__dict__["_who"], name)

    def get_effective_spell_power(self, *_a, **_k):
        return 0

    def _offhand_weapon(self):
        return None

    def get_weapon_damage_roll(self, *_a, **_k):
        return 0


class Ability:
    """An ability that a character can use. Supports multiple ranks."""

    #: Who an ability is aimed at when the data doesn't say. Buffs default
    #: to SELF (the conservative choice - a personal cooldown wrongly cast on
    #: someone else is worse than a raid buff you have to target manually),
    #: heals to a friendly target, everything else to the enemy.
    DEFAULT_TARGET_TYPE = {
        "heal": "ally",
        "hot": "ally",
        "buff": "self",
        "damage": "enemy",
        "spell_damage": "enemy",
        "dot": "enemy",
        "spell_dot": "enemy",
        "debuff": "enemy",
        "damage_and_heal": "enemy",
    }

    #: Valid target_type values.
    #:   self       - always the caster, ignores the passed target
    #:   ally       - one friendly target (falls back to the caster)
    #:   party      - every living party member at once
    #:   enemy      - a single hostile target
    #:   enemy_aoe  - every living enemy at once (Arcane Explosion, Chain
    #:                Lightning, Consecration, Multi-Shot, ...). Per-target
    #:                damage is reduced by AOE_DAMAGE_MULTIPLIER so an AoE
    #:                nuke doesn't out-damage a single-target one against a
    #:                lone target while still being clearly worth using
    #:                against a pack - matches the standard MMO convention
    #:                rather than dealing full single-target damage to
    #:                every enemy in the fight for the same resource cost.
    #:   all_enemies - every living enemy, with NO max_targets cap. That
    #:                uncapped-ness is the whole difference from enemy_aoe,
    #:                which is a limited cleave.
    #:
    #: all_enemies was MISSING from this tuple while eleven abilities in
    #: data/ authored it, and an unrecognised value falls back to
    #: DEFAULT_TARGET_TYPE - plain "enemy" - a few lines below. So every one
    #: of them silently hit a single target: nine personal-kit abilities and
    #: the two racials that are AoE by definition in the game they come
    #: from, War Stomp and Arcane Torrent. Nothing disagreed anywhere; the
    #: ability fired, named itself and landed on one enemy.
    TARGET_TYPES = ("self", "ally", "party", "enemy", "enemy_aoe",
                    "all_enemies", "pet")

    #: Fraction of an ability's normal single-target damage/DoT tick each
    #: target takes when the ability is enemy_aoe. Tunable in one place
    #: rather than scattered through every AoE ability's data.
    AOE_DAMAGE_MULTIPLIER = 0.6

    def __init__(self, ability_id, name, resource_type, ranks,
                 cooldown=0, effect_type="damage", description="",
                 duration=0, stat_mods=None, generates=None,
                 secondary_cost=0,
                 target_type=None, buff_scope=None, requires_talent=False,
                 is_instant=False, consumes_hot=False, consumable_hot_ids=None,
                 dispel_type=None, requires_form=None, heal_scope="lowest_ally",
                 exclusive_group=None, heal_in_form=None, applies_dot_pct=None,
                 shapeshift_form_id=None, consumes_seal=False, proc=None,
                 execute_threshold_pct=None, damage_school=None,
                 requires_ranged_weapon=None, is_stun=False, icon_id=None,
                 dispel_count=1, consumes_stacks_of=None, duration_per_stack=0,
                 scaling=None, damage_share=None, death_prevent=None,
                 reflect=None, on_low_health=None,
                 turn_meter_boost=0,
                 damage_to_shield=None,
                 damage_to_heal=None, dot_immune=False, on_damage_hot=None,
                 max_stacks=1, stack_on=None,
                 dynamic_resist=None,
                 same_kind_only=False,
                 wipes_threat=False,
                 reach=None,
                 health_cost_pct=0, spares_bosses=False, taunts_all=False, sheds_threat_pct=0,
                 immediate=None,
                 variance_mode=None, reveals_intent=None, mark=None, bonus_vs_debuffers_pct=0,
                 breaks_on_attack=False, idle_charge=None, counter_on_miss=False,
                 trap=None, anticipate_resist=0, crit_then_miss=None,
                 variance=None,
                 is_aoe=False, consumes_target_stacks_of=None, damage_per_stack_pct=0.0,
                 cooldown_per_stack=0.0, scales_with_target_stacks_of=None,
                 restore_resource_type=None, absorb=0, absorb_pct_max_health=0.0,
                 max_targets=None, force_proc_group=None, summon_pet_template=None,
                 additional_pet=False):
        """
        ranks: list of dicts, each with at least "rank", "level_req", "cost",
            and "effect_value" keys (from combat/rank_generator.py's
            generate_ranks(), or hand-authored in the same shape).
        """
        self.ability_id = ability_id
        self.name = name
        # Real per-ability icon art is named after ability_id 1:1 by
        # convention (see icon_migration_and_ui.py's
        # get_ability_icon_surface) - icon_id only needs to be set
        # explicitly in JSON when an ability intentionally shares another
        # ability's art (e.g. every class's basic melee Attack sharing
        # one generic sword via "ability_melee", or universal Shoot/Wand
        # using their own dedicated weapon-type icons). This field was
        # accepted by _ability_from_data's JSON parsing and set in every
        # ability JSON file, but the Ability class itself never had a
        # place to put it - it was silently dropped at construction time,
        # so EVERY ability's icon_id was always None regardless of what
        # the JSON said, and every icon lookup fell through to whatever
        # ability_id-named file happened to exist (never anything for
        # "ability_melee"/"ability_ranged"/"ability_wand", which don't
        # match any real ability_id) - a real "looks done but never
        # executed" case: the icon pipeline, the JSON data, and the UI
        # lookup code all existed and were individually correct, but
        # nothing carried the value between them.
        self.icon_id = icon_id
        self.resource_type = resource_type  # ResourceType enum
        # Optional secondary-resource generation, e.g. a Stormbringer builder
        # that costs Mana but banks Static: {"resource": "static", "amount": 20}
        self.generates = generates or None
        #: Flat amount of the CASTER'S secondary resource this ability
        #: spends on top of its ordinary cost. 0/absent means none, so
        #: every ability written before this field keeps its old behaviour.
        #: The ability names the amount; the caster's class names the pool.
        self.secondary_cost = int(secondary_cost or 0)
        # Tinker's Rounds (and any future ammo/loadout-style ability): the
        # exclusive_group tag passed straight through to the StatusEffect
        # this ability creates, so applying a new Round replaces whichever
        # other Round was active. None for every other ability, which keeps
        # the normal same-id-refresh/different-id-stack buff behavior.
        self.exclusive_group = exclusive_group
        # (form_id, target_type) pair, or None. When set and caster.current_form
        # matches form_id, _apply_effect reroutes this cast to the heal branch
        # instead of its normal effect_type - see Venomancer's Serpent's Fang.
        self.heal_in_form = heal_in_form
        # % of a spell_damage hit's damage also applied as a 1-turn DoT on
        # the same target(s) - e.g. Stormbringer's Shock (10%). None/0 for
        # every ability that doesn't do this (the vast majority).
        self.applies_dot_pct = applies_dot_pct or 0
        # Real form_id this ability shifts the caster into, for
        # effect_type="shapeshift" (e.g. "bear", "spider"). None for every
        # other ability.
        self.shapeshift_form_id = shapeshift_form_id
        # Pet template id (combat/pet_templates.py) this ability summons,
        # for effect_type="summon_pet" (e.g. "wolf", "imp", "ziggi_6k").
        # Same shapeshift_form_id-style pattern: the real mechanic
        # (Character.summon_pet) already existed before this field did -
        # Hunter taming, Warlock demon summons, and Primalist/Stormbringer/
        # Tinker's companion pets were ALL stubbed as plain self-buffs with
        # no way to actually call it from a cast (Kyle, Oct 2026: "We need
        # the pet system up and running"). None for every other ability.
        #: Read ONLY by CombatEngine.execute_pet_action, to hand a pet's AoE
        #: the full enemy list. A player ability's AoE comes from target_type
        #: "enemy_aoe" instead and execute_ability never looks at this - see
        #: the validator check that errors when a PLAYER ability sets it.
        #: Accepting it here is what makes pet AoE expressible at all.
        self.is_aoe = bool(is_aoe)
        self.summon_pet_template = summon_pet_template
        #: True for a summon that coexists with the caster's primary pet
        #: rather than replacing it. See the summon_pet branch below.
        self.additional_pet = bool(additional_pet)
        self.ranks = ranks  # list of rank dicts, ascending by level_req
        self.cooldown = cooldown  # Turns between uses (NOT seconds!)
        self.turns_remaining = 0  # Turns remaining on cooldown
        # "damage", "spell_damage", "heal", "dot", "spell_dot", "hot",
        # "buff", "debuff", "damage_and_heal" (Cryotherapist: one cast
        # damages the enemy target AND smart-heals the caster's lowest-HP%
        # ally in the same action - see _apply_effect and _lowest_hp_ally)
        self.effect_type = effect_type
        self.description = description
        # Duration in turns for dot/hot/buff/debuff effect types (ignored by
        # instant types). stat_mods is the base buff/debuff magnitude, scaled
        # per rank by effect_value as a percentage.
        self.duration = duration
        self.stat_mods = stat_mods or {}

        # Reactive proc payload this ability's resulting BUFF/DEBUFF
        # carries (see combat/status_effects.py's ProcTrigger and
        # StatusEffectMixin.fire_proc_trigger for the full schema:
        # trigger/chance/icd + one of grant_resource/bonus_pct/
        # apply_effect/extra_attack). None (the default, and every
        # ability authored before this system existed) means the
        # resulting buff/debuff is purely passive stat_mods, exactly as
        # before. Only meaningful for effect_type="buff"/"debuff" - other
        # effect_types don't produce a StatusEffect for this to attach to.
        self.proc = proc or None

        # Real "execute-style" HP gate: this ability can only target an
        # enemy at or below this % of their max health (e.g. Warrior
        # Execute's real 20%, Stormbringer Electrocute's real 35% - the
        # exact field name/convention already existed as dead data on
        # Electrocute's JSON before this, documented but never actually
        # enforced anywhere in use()/_apply_effect - see the "bypass"
        # check below for how Sudden Death/an equivalent talent removes
        # this gate temporarily). None (the default) means no gate at
        # all - every ability that doesn't set this is completely
        # unaffected, including the many abilities that were silently
        # castable on any-HP targets before this existed (that's not a
        # new restriction on them, just this one flag staying opt-in).
        self.execute_threshold_pct = execute_threshold_pct

        # Real spell school this ability's damage belongs to (Fire/Frost/
        # Nature/Shadow/Arcane/Holy - see DamageSchool in combat/
        # status_effects.py), or a tuple of two for a combined/hybrid
        # school (e.g. ("shadow", "frost") for a Shadowfrost-style
        # ability). Read by _apply_effect's damage/spell_damage/dot
        # branches to pick WHICH string/tuple gets passed to take_damage,
        # replacing the old hardcoded "magic" literal every direct-damage
        # branch used unconditionally before this existed. None (the
        # default) means this ability still uses the legacy "magic"
        # damage_type - see DamageSchool.MAGIC's docstring for why that's
        # a deliberate compatibility fallback, not a bug: abilities not
        # yet migrated to a real school keep working exactly as before,
        # they just don't interact with any of the new per-school
        # resistance stats until deliberately assigned one.
        self.damage_school = damage_school

        # Gates this ability to a specific Ranged-slot weapon_type - the
        # universal Shoot ("thrown") and Wand ("wand") actions (data/
        # abilities/_universal.json) are the only abilities that set
        # this. None (the default, every other ability) means no ranged-
        # weapon requirement at all. Checked in is_ranged_weapon_ready /
        # is_usable_by so Shoot doesn't appear usable with a Wand
        # equipped (or nothing) in the Ranged slot, and vice versa.
        self.requires_ranged_weapon = requires_ranged_weapon

        # Turn-based translation of WoW's real-time "instant cast" concept.
        # A normal ability ends the caster's turn on use (see
        # CombatEngine.execute_ability -> _end_turn). is_instant=True skips
        # that turn-consumption specifically, so casting it lets the same
        # actor act again immediately - the correct analogue for spells
        # like Swiftmend (instant by its own nature) in a turn-based
        # engine. See CombatEngine.execute_ability for where this is
        # actually read.
        self.is_instant = bool(is_instant)

        # Swiftmend's real mechanic: it doesn't just heal, it CONSUMES an
        # active Rejuvenation/Regrowth-style HoT on the target and heals
        # for an amount based on that HoT (12 sec worth of Rejuv or 18 sec
        # of Regrowth, per real WOTLK tooltips) rather than having its own
        # independent heal amount. consumes_hot=True marks an ability as
        # this special case; Ability.use()'s heal branch checks for it and
        # requires + removes a qualifying HoT rather than just healing a
        # flat/ranked amount. False means "ordinary heal", unaffected.
        self.consumes_hot = bool(consumes_hot)

        # Judgement-style detonation: this ability finds the caster's
        # currently active Seal (a BUFF StatusEffect whose `proc` payload
        # includes an "on_judgement" sub-payload - see Seal of
        # Righteousness's data), consumes it (removes the Seal buff
        # entirely - matches real WoW, Judgement always consumes the
        # Seal, even Seals with no on-hit component), and detonates that
        # payload against the target as a single instant effect. If no
        # Seal is active, the cast fails and refunds, same all-or-nothing
        # pattern as consumes_hot above. This does NOT go through
        # fire_proc_trigger's chance/ICD gate - Judgement's detonation is
        # a deliberate, guaranteed consume-on-cast, not a reactive proc.
        self.consumes_seal = bool(consumes_seal)
        # Which HoT ability_ids this ability is allowed to consume, when
        # consumes_hot=True (e.g. ["druid_rejuvenation", "druid_regrowth"]
        # for Swiftmend). Ignored when consumes_hot=False. A list rather
        # than a hardcoded Druid-only check, since other classes could
        # reuse the same "consume a HoT for a burst heal" pattern later.
        self.consumable_hot_ids = consumable_hot_ids or []

        # For effect_type="dispel" abilities (Cleanse Spirit, Remove
        # Curse, Purify, etc): which DispelType (see status_effects.py)
        # this ability removes from the target. A real dispel targets one
        # specific school - Cleanse Spirit only removes Curse effects, not
        # Poison or Disease - matching WoW's actual dispel-school system
        # rather than a generic "remove all debuffs" button.
        self.dispel_type = dispel_type

        # How many matching effects one cast removes - almost always 1 (a
        # real single-target cleanse), but Venomancer's Blight Antidote is
        # authored as "Cull 2 curse effects from an ally" - a genuine
        # mechanical distinction (a double-dispel) from every other
        # single-removal cleanse in the game, not just a bigger number.
        self.dispel_count = max(1, int(dispel_count))
        #: Dynamic scaling spec passed straight to the StatusEffect this
        #: ability applies - see StatusEffect.scaling_multiplier. Lets an
        #: ability author "6% less damage for each ally still alive" as a
        #: per-unit stat_mod plus a count, instead of a flat value that
        #: delivers a fraction of what the tooltip promises.
        self.scaling = dict(scaling) if scaling else None
        #: Damage-sharing spec: {"pct": 30, "reduction_pct": 0,
        #: "heal_pct": 0, "uses": None}. The buff is applied to each
        #: RECIPIENT and points back at the caster, because take_damage runs
        #: on the victim and a victim cannot reach their guardian.
        self.damage_share = dict(damage_share) if damage_share else None
        #: Death-prevention spec: {"pct": 15} or {"hp": 1}, optionally
        #: {"lethal_only": false} for a floor that catches any crossing
        #: blow rather than only a killing one, and {"uses": 1}.
        self.death_prevent = dict(death_prevent) if death_prevent else None
        #: Reflect spec: {"pct": 40, "school": "nature", "melee_only": true}
        self.reflect = dict(reflect) if reflect else None
        #: Low-health trigger: {"pct": 35, "heal_pct": 30} or
        #: {"pct": 30, "shield_pct": 25}, optionally {"uses": 1}.
        self.on_low_health = dict(on_low_health) if on_low_health else None
        #: Immediate turn-meter grant, as a FRACTION of TURN_THRESHOLD, given
        #: to every recipient on cast. 1.0 fills the meter, which in this
        #: engine's meter-based order means "acts next" - and because
        #: TurnMeter.consume_turn carries the overflow past the threshold
        #: forward rather than resetting to zero, the same grant is also how
        #: an EXTRA ACTION is expressed. That is not an interpretation: the
        #: consume_turn docstring says carrying the remainder is "the real
        #: translation of 'extra actions' into this meter-based turn system".
        self.turn_meter_boost = float(turn_meter_boost or 0)
        #: {"pct": 40, "school": "magic"} - see
        #: Character._convert_damage_to_shield.
        self.damage_to_shield = dict(damage_to_shield) if damage_to_shield else None
        #: {"pct": 30, "school": "fire"} - heals back a share of a landed hit.
        self.damage_to_heal = dict(damage_to_heal) if damage_to_heal else None
        #: True suppresses DOT ticks on the recipient for the duration.
        self.dot_immune = bool(dot_immune)
        #: {"potency": 30, "duration": 3} - a HoT armed on taking any damage.
        self.on_damage_hot = dict(on_damage_hot) if on_damage_hot else None
        #: How many times the buff/debuff this ability applies may stack.
        #: StatusEffect has supported stacking all along and Ability had no
        #: way to ask for it, so a kit ability saying "stacking to 40%" had
        #: no route to express the cap.
        self.max_stacks = max(1, int(max_stacks or 1))
        #: What earns a stack: "repeat" (the holder casts the same ability
        #: twice running) or "attack" (the holder lands a damaging one).
        self.stack_on = stack_on or None
        #: Resolve a resistance debuff against the TARGET'S OWN resistances
        #: at cast time, rather than naming a school up front. Three kit
        #: abilities pick their school at runtime and had no way to say so:
        #:   "highest_to_zero"   Ryan,  "the target's highest resistance is
        #:                              reduced to zero"
        #:   "lowest_by"         Marta, "the target's lowest resistance is
        #:                              reduced by 30"
        #:   "flatten_to_lowest" Silas, "damage against this target is dealt
        #:                              as whichever school it resists least"
        #: Spec: {"mode": "...", "amount": 30}
        self.dynamic_resist = dict(dynamic_resist) if dynamic_resist else None
        #: An all-enemies effect that lands only on the commonest KIND of creature among them
        #: (world/creature_types.py) - Kesten's "Catalogue the Enemy": name a kind, and everything
        #: of that kind is easier to hurt.
        self.same_kind_only = bool(same_kind_only)
        #: The caster drops off every enemy's threat table - except a boss's. Applied by the
        #: engine after the cast (CombatEngine.execute_ability), which is where the tables live.
        self.wipes_threat = bool(wipes_threat)
        #: "melee" or "ranged", when the effect type alone gives the wrong answer (combat/rows.py
        #: reads it): a strike that reaches the back row past whatever stands in front.
        self.reach = reach
        #: Extra price paid in the caster's own health, as a percentage of maximum, on top of
        #: the normal resource. Never fatal: it stops at 1. ("Kesten spends 15% of his health.")
        self.health_cost_pct = float(health_cost_pct or 0)
        #: "Does not work on bosses." A boss is not affected at all - no debuff, no taunt -
        #: and a cast aimed only at a boss is refused before it is paid for.
        self.spares_bosses = bool(spares_bosses)
        #: Every enemy is pulled onto the caster, whatever the ability's own target is (a party
        #: buff that also makes enemies "target him first"). Applied by the engine after the
        #: cast, which is where the threat tables live.
        self.taunts_all = bool(taunts_all)
        #: On every enemy, whoever has the most threat and isn't tanking sheds this percent of it (Rafa's "Read the
        #: Room", Kyle 5 Dec 2026: "Crit + threat drop"). Applied by the engine after the cast.
        self.sheds_threat_pct = float(sheds_threat_pct or 0)
        #: An action taken on state that ALREADY EXISTS, rather than an
        #: effect applied. Five kit abilities rearrange rather than add:
        #:   {"action": "extend_buffs", "turns": 2}
        #:   {"action": "steal_buff", "turns": 4}
        #:   {"action": "swap_state"}
        #:   {"action": "repeat_last"}
        #: See Ability._run_immediate.
        self.immediate = dict(immediate) if immediate else None
        #: "max" or "average" - see StatusEffect.variance_mode.
        self.variance_mode = variance_mode or None
        #: "all" or "strongest" - see StatusEffect.reveals_intent.
        self.reveals_intent = reveals_intent or None
        #: See the StatusEffect attributes of the same names.
        self.mark = dict(mark) if mark else None
        self.bonus_vs_debuffers_pct = bonus_vs_debuffers_pct or 0
        self.breaks_on_attack = bool(breaks_on_attack)
        self.idle_charge = dict(idle_charge) if idle_charge else None
        self.counter_on_miss = bool(counter_on_miss)
        #: {"school": "nature"} - a debuff that is a trap; see StatusEffect.trap_damage.
        self.trap = dict(trap) if trap else None
        #: A party buff that picks its own resistance: the magic school the living enemies'
        #: kits lean on most gets this many points. See _anticipated_school.
        self.anticipate_resist = anticipate_resist or 0
        #: {"crits": 3, "misses": 1} - see StatusEffect.sure_crits.
        self.crit_then_miss = dict(crit_then_miss) if crit_then_miss else None
        #: PER-ABILITY damage/heal spread, as a fraction, overriding
        #: SPELL_VARIANCE. Kyle, 8 Nov 2026: "So you can just....fix up each
        #: spell by adding +/-12% to what it does?" - a fair challenge, and
        #: no: real Classic spells each carry their OWN range and the widths
        #: differ a lot. Fireball 596-757 is about +/-12%, Frostbolt 515-555
        #: only +/-3.7%. A single global number is a simplification, so any
        #: ability can state its own and the global is just the default for
        #: the ones nobody has tuned.
        self.variance = variance

        # consumes_stacks_of / duration_per_stack: Venomancer's Expulsion
        # ("Clear your Exposed Flesh stacks to poison nearby enemies for
        # 5 sec plus 1 sec per cleared stack") - the ONLY ability in the
        # game whose DoT duration scales off a stacking buff/debuff the
        # CASTER is carrying, consumed on cast. consumes_stacks_of names
        # the effect_id to look for and remove from the caster (None, the
        # default, means this ability doesn't touch any stacks - every
        # other DoT-type ability is completely unaffected).
        # duration_per_stack is the EXTRA seconds/turns added per stack
        # consumed, on top of this ability's own base `duration` - see the
        # "dot"/"spell_dot" branch of _apply_effect, which reads the
        # caster's current stack count before building the DoT's duration.
        self.consumes_stacks_of = consumes_stacks_of

        # consumes_target_stacks_of / damage_per_stack_pct: the same idea
        # pointed the other way - stacks sitting on the TARGET, eaten on
        # cast, scaling this ability's damage by how many were eaten.
        #
        # consumes_stacks_of above reads the CASTER's own stacks and only
        # extends a DoT's duration, which is right for Venomancer's
        # Expulsion but cannot express Starcaller, whose whole class is
        # built on a debuff it puts ON enemies and then spends. CoA has
        # fourteen-plus nodes keyed to it across the class tree and all four
        # specs - "Consumes Scattered Stars", "Increases the effectiveness
        # of consuming Scattered Stars by 50%", "Every Scattered Star
        # consumed reduces the cooldown", "consuming Scattered Stars now
        # has a 15% chance to transform Celestial Strike" - and Frontier
        # had the debuff but no way to spend it, so every one of those
        # nodes had nothing to attach to.
        #
        # Unlike consumes_hot (Swiftmend), a cast with nothing to consume
        # DOES NOT FAIL. It just gets no bonus. Starsweep and Moonflow are
        # rotational damage and healing that happen to be better with
        # stacks banked; refunding them on an empty target would make the
        # specs unplayable between applications, and no CoA tooltip says
        # the spell requires a stack to cast.
        self.consumes_target_stacks_of = consumes_target_stacks_of
        #: Fraction added per stack consumed - 0.2 is +20% per stack.
        #: A FRACTION, matching applies_dot_pct and the other _pct
        #: ability keys, not the percent-points convention talent effects
        #: use for armor_pct and friends.
        self.damage_per_stack_pct = damage_per_stack_pct
        #: Turns knocked off this ability's own cooldown per stack consumed.
        #: See the cooldown_per_stack block in use().
        self.cooldown_per_stack = cooldown_per_stack
        #: Read-only twin of consumes_target_stacks_of: scale off the
        #: target's stacks WITHOUT removing them. Pairs with
        #: damage_per_stack_pct the same way.
        self.scales_with_target_stacks_of = scales_with_target_stacks_of
        #: Per-cast scratch, same lifecycle as _last_crit: set at the top of
        #: every _apply_effect, read by _damage_multiplier.
        self._stack_bonus = 0.0
        self._last_stacks_consumed = 0
        #: Pool named by a restore_resource ability, overriding the
        #: caster's primary one. See the restore_resource branch.
        self.restore_resource_type = restore_resource_type
        #: Shield payloads for a buff ability - a flat absorb, or one
        #: sized as a fraction of the RECIPIENT's max health so a
        #: party shield scales per ally. See the buff branch.
        self.absorb = absorb
        self.absorb_pct_max_health = absorb_pct_max_health
        self.duration_per_stack = duration_per_stack

        # True marks this ability's DEBUFF as a real stun/incapacitate -
        # threaded straight to StatusEffect.is_stun when the debuff is
        # applied (see the "debuff" branch of _apply_effect below).
        # False (default) for every ordinary debuff. Kyle, 2026-09-06:
        # "we will need stuns built" - replaces the flat Haste-debuff
        # placeholder pattern several talents used to stand in for a
        # missing stun mechanic (Concussion Blow, Shockwave, Shadowfury,
        # Wyvern Sting, Repentance, Silence, and others).
        self.is_stun = is_stun

        # Which persistent shapeshift form(s) (see combat/forms.py) this
        # ability requires to be cast, or None if it's usable in any form
        # (which covers most abilities). A list rather than a single form
        # since some real WoW abilities work in more than one shape (e.g.
        # a Feral ability usable in both Cat and Bear). Real WOTLK: Mangle
        # literally cannot be cast outside Bear/Cat Form at all - it's not
        # that it costs a different resource depending on form, the
        # ability itself doesn't exist to you otherwise (per Kyle: "Mangle
        # should cost rage or energy as a regular druid can't mangle").
        # Checked by is_form_ready(), NOT folded into is_learned - level/
        # talent gating happens once at refresh_rank_for_level() time, but
        # a character's form changes live during play far more often than
        # their level does, so this needs to be evaluated fresh on every
        # check rather than cached.
        #
        # Normalized to always be a list: JSON data (see _ability_from_data)
        # naturally writes a single form_id as a plain string ("spider"),
        # not a 1-element list - passing that straight through left
        # is_form_ready() doing `current in "spider"` (substring/character
        # membership on a string) instead of `current in ["spider"]` (list
        # membership), which crashed outright when current was None and
        # would have silently mismatched for any other value too.
        if isinstance(requires_form, str):
            requires_form = [requires_form]
        self.requires_form = requires_form or []

        # Some abilities aren't known from level alone - WOTLK-style
        # talent-granted spells (Wild Growth, Nourish, Chimera Shot) don't
        # exist in a character's book until the specific talent that
        # grants them has at least 1 point spent. requires_talent is a
        # simple boolean flag marking "this ability is talent-gated, do
        # not auto-learn it from level_req alone" - the actual matching
        # against which talent grants it happens by ability_id: the
        # granting talent's data declares {"unlock_ability": "<this
        # ability's ability_id>"} in its effects (see TalentNode), and
        # Character.get_talent_unlocked_abilities() aggregates those into
        # a flat list of ability_ids. Character._sync_talent_unlocked_
        # abilities() is what actually checks self.ability_id against
        # that list and sets talent_unlocked below - this class doesn't
        # reach back into Character itself.
        # False (the default) means "no talent gate" - level_req alone
        # decides is_learned, same as every ability before this existed.
        self.requires_talent = bool(requires_talent)
        self.rune_element = None          # Runemaster builders: the element of rune made (combat/rune_elements.py)
        self._cast_rune_school = None

        # buff_scope distinguishes WoW's two buff archetypes, per Kyle:
        # a raid buff (Power Word: Fortitude, Mark of the Wild, Blessing of
        # Might/Kings, Battle Shout, Arcane Intellect, Demon Armor) is cast
        # once and just sits there for 30 real minutes, castable in or out
        # of combat, surviving between fights - vs a short combat cooldown
        # (Icy Veins, Divine Shield, Ice Barrier, Power Word: Shield,
        # Evasion, Adrenaline Rush, Lightning Shield, Aspect of the Hawk)
        # that's turn-based and expires within the same fight it was cast
        # in. Same is true for enemy debuffs, and for monster self-buffs
        # like Frenzy - those always default to "combat" (see below), since
        # a monster's cooldown has no business outliving the pull.
        #   "raid"    -> real_time_seconds = BUFF_DURATION_SECONDS (until you log out)
        #   "combat"  -> real_time_seconds = None (turn-based via `duration`)
        # Defaults to "raid" for buffs (matches most player buffs authored
        # so far) and "combat" for debuffs (a weakening effect outlasting
        # the fight it was cast in has never been the intent here).
        if buff_scope not in ("raid", "combat"):
            buff_scope = "raid" if effect_type == "buff" else "combat"
            # A BUFF THAT SAYS HOW MANY TURNS IT LASTS LASTS THAT MANY TURNS. The default
            # above is right for Mark of the Wild and wrong for "For 3 turns, damage dealt
            # to the chosen ally is redirected to Marco": with no scope written, all 89
            # companion-kit buffs, the three racial ones and 13 class buffs were thirty-
            # MINUTE buffs. They did not count down in a fight and they outlived it, so a
            # three-turn redirect, a four-turn "cannot be stunned" and a two-turn "the next
            # hit lands for 40% less" were all effectively permanent. Found 12 Nov when a
            # test's "end of combat" failed to remove one.
            #   - a companion's or a race's own buff with a duration is always a turn count;
            #   - any buff whose text says "for N turns" means it.
            if effect_type == "buff" and self.duration:
                own = str(ability_id).startswith(("personal_", "racial_"))
                says = re.search(r"\bfor (?:\d+|a|one|two|three|four|five|six) turns?\b",
                                 str(description or ""), re.IGNORECASE)
                if own or says:
                    buff_scope = "combat"
        self.buff_scope = buff_scope

        # Who this ability is aimed at. Previously there was no such concept:
        # `buff` and `hot` were hardcoded to apply to the CASTER and silently
        # discarded whatever target they were handed. That made every buff in
        # the game self-only (a Priest could not put Fortitude or a shield on
        # anyone) and quietly broke the "smart heal" targeting for HoTs -
        # combat carefully picked the most wounded ally, then Renew landed on
        # the healer regardless.
        if target_type not in self.TARGET_TYPES:
            target_type = self.DEFAULT_TARGET_TYPE.get(effect_type, "enemy")
        self.target_type = target_type

        # AN ATTACK YOU CAN USE EVERY TURN IS NOT A FREE ACTION. "Instant" means the cast does
        # not end your turn, which is right for Swiftmend or a cooldown you weave in. Fourteen
        # ATTACKS were marked instant with no cooldown - Maul, Claw, Shred, Sunder Armor,
        # Devastate, Mutilate, Curse of Agony - because that is what "instant" means in WoW.
        # Here it meant a bear could Maul until the rage ran out without the enemy ever
        # getting a turn (playtest, 12 Nov: "can chain multiple maul attacks and just keep
        # going until my rage is empty"). Something that hurts the enemy and has no real
        # cooldown always costs the turn.
        #
        # THEN IT LEAKED AGAIN, because the list above named three effect types and the game has
        # more (playtest, 15 Nov: "His searing pain is instant and I can just rapid fire him to oom").
        # Searing Pain is "spell_damage", so it walked past; so did Polymorph, Fear, Charge, every
        # instant heal and every pet summon. Kyle: "I meant only to have buffs like icy veins, or
        # power infusion etc. Or natures swiftness." So it is an ALLOWLIST now, same as
        # OUT_OF_COMBAT_EFFECTS: a free action is a cooldown you weave in before your real action,
        # and nothing else. A new effect_type defaults to costing the turn.
        # RACIALS ARE THE EXCEPTION. Kyle, 18 Nov 2026, asked whether War Stomp and Arcane Torrent should cost the
        # turn under the rule above: "Racials stay instant". They're 12-turn trump cards, one per race.
        racial = str(ability_id).startswith("racial_") and (self.cooldown or 0) >= FREE_ACTION_MIN_COOLDOWN
        if self.is_instant and not racial and not is_free_action(self.effect_type, self.target_type, self.cooldown):
            self.is_instant = False

        # max_targets: caps an "enemy_aoe" hit to N targets instead of
        # every living enemy in the fight - a real, distinct mechanic from
        # the flat AOE_DAMAGE_MULTIPLIER penalty. Several abilities are
        # tooltip-explicit about a SPECIFIC target count rather than true
        # unlimited AoE (Runemaster's Fist of the Ancients: "your target
        # and A nearby enemy" = 2; Stormbringer's Forked Lightning: "arcs
        # to strike up to 3 enemies"), which target_type="enemy_aoe" alone
        # can't express - before this field existed, authoring one of
        # these as enemy_aoe silently over-hit every enemy in the fight,
        # the exact bug this fixes for Fist of the Ancients. None (the
        # default) means genuinely unlimited, matching every enemy_aoe
        # ability authored before this field existed. Only meaningful
        # when target_type == "enemy_aoe"; ignored otherwise.
        self.max_targets = max_targets
        # force_proc_group: Venomancer's Barbed Stinger - a taunt that
        # "forces" whichever single Venom buff (Debilitating/Rejuvenating/
        # Nullifying/Blight, all sharing exclusive_group=
        # "venomancer_venom_slot_a") is currently active to fire its proc
        # immediately on this cast, bypassing that Venom's normal ~20-30%
        # chance roll entirely (Kyle, Oct 2026: "the venom barb forces
        # both venoms to proc... usually in the form of a dot on the
        # enemy when used by tank" - "both" referred to real WoW's 2-slot
        # Venom system; Kyle separately decided to keep this engine at
        # 1-Venom-at-a-time, so here it forces the one active Venom).
        # None (the default) means no forcing - every ability authored
        # before this field existed is unaffected. See the debuff branch
        # of use() for where this actually looks up and fires the active
        # Venom's proc; a value is only acted on when effect_type ==
        # "debuff", since Barbed Stinger's own effect is the taunt itself.
        self.force_proc_group = force_proc_group

        self.current_rank_index = 0  # index into self.ranks; refreshed by refresh_rank_for_level()
        # Set properly by refresh_rank_for_level(); defaults True so any
        # ability constructed and used without a level refresh still works.
        self.is_learned = True
        # Class trainers (Oct 2026): a trainable ability is only KNOWN, and only at the rank bought, once the player has
        # paid a class trainer (Character.trained_ranks).  Talent abilities, the universal Shoot/Wand and every companion's
        # book are not trainable - they keep the old "known from level" behaviour.
        self.trainable = False

        # Only meaningful when requires_talent is set. Character sets this
        # directly (see _sync_talent_unlocked_abilities) rather than
        # Ability reaching back into Character - defaults True so an
        # ability with no talent gate is never accidentally blocked here.
        self.talent_unlocked = True

        # Cryotherapist (Mage/Frost): once the Cryobolt/Cryolance talent is
        # spent, Frostbolt/Ice Lance THEMSELVES start also smart-healing the
        # lowest-HP% ally on every cast - no new hotbar button, per Kyle
        # ("the actual Frostbolt/Ice Lance just also heals"). Character sets
        # this directly, mirroring talent_unlocked above, rather than
        # mutating effect_type in place - effect_type also drives
        # DEFAULT_TARGET_TYPE and other lookups at construction time, so
        # flipping it live would be one more hidden state transition to
        # reason about. _apply_effect's spell_damage branch checks this flag
        # and runs the damage_and_heal path instead when it's set. False for
        # every ability by default - only Character ever sets it True, only
        # ever on mage_frostbolt/mage_ice_lance.
        self.cryo_converted = False

        # Only meaningful for effect_type="damage_and_heal". Controls how
        # many allies get smart-healed (lowest HP% first) and whether it's
        # "everyone" vs "the N neediest":
        #   "lowest_ally" (default) - smart-heals exactly 1 ally.
        #     Cryobolt/Cryolance's per-cast proc.
        #   "party" - heals every living ally for the same amount each.
        #     Frostfall's capstone - its damage is already AoE, so the heal
        #     matches that scope instead of singling anyone out.
        #   int N - smart-heals the N neediest living allies (lowest HP%
        #     first), same targeting priority as "lowest_ally" just widened.
        #     Icy Penance heals 3 allies this way per Kyle.
        self.heal_scope = heal_scope if heal_scope in ("lowest_ally", "party") or isinstance(heal_scope, int) else "lowest_ally"

    def refresh_rank_for_level(self, level, trained_rank=None):
        """Update current_rank_index to the highest rank this level qualifies
        for. Called by Character whenever level changes (level-up, load from
        save, prestige reset).

        trained_rank: None = ordinary level-based learning.  An int (0 = never trained, n = rank n bought from a class
        trainer) only matters for `trainable` abilities: the ability is unknown at 0, and the rank in use is capped at
        the trained one even when the level would allow more.  Training a higher rank later raises the cap."""
        best = 0
        for i, r in enumerate(self.ranks):
            if level >= r["level_req"]:
                best = i
            else:
                break
        trained_gate = True
        if trained_rank is not None and self.trainable:
            if trained_rank < 1:
                trained_gate = False
            else:
                best = min(best, trained_rank - 1)
        self.current_rank_index = best

        # An ability is only KNOWN once the character reaches rank 1's level
        # requirement. Previously this method clamped to rank 0 regardless,
        # so every ability in a class's book was castable from level 1 - a
        # level 1 Warrior could open with Mortal Strike (learned at 30) at
        # full rank-1 power. Now unlearned abilities report is_learned()
        # False, and the UI/hotbar filter on it.
        #
        # A talent-granted ability (requires_talent=True) also needs its
        # talent_unlocked flag True - level alone isn't enough for Wild
        # Growth-style spells that only exist once their talent point is
        # spent. talent_unlocked defaults True for ordinary abilities
        # (requires_talent=False), so this AND has no effect on them.
        level_met = level >= self.ranks[0]["level_req"]
        # A SPEC'S OWN SPELL (combat/spec_kits.py, Kyle 27 Nov 2026: "there's no real split between coa specs"): only a
        # character in that spec knows it. spec_ok is set by the character before this runs; True for everything else.
        if not getattr(self, "spec_ok", True):
            self.is_learned = False
            return
        if self.requires_talent:
            # A talent-granted ability is known the moment its talent has a point in it: the talent IS the lesson.  (It
            # used to also demand rank 1's level, so a level-12 Warrior who took Mortal Strike - rank 1 at level 30 -
            # never actually got it.)  Higher ranks still come from level via current_rank_index.
            self.is_learned = bool(self.talent_unlocked)
        else:
            self.is_learned = level_met and self.talent_unlocked and trained_gate

    def is_form_ready(self, character):
        """True if this ability's form/stance requirement (if any) is
        currently satisfied. Abilities with no requires_form are always
        ready (returns True regardless of character).

        requires_form values can be either shapeshift form_ids (combat/
        forms.py - "bear", "cat", ...) or Warrior stance_ids (combat/
        stances.py - "battle", "berserker", ...). One list rather than
        two separate mechanisms since both are the same underlying
        concept for gating purposes: "character must currently be in
        state X". Checked against BOTH current_form and current_stance so
        a single requires_form list works regardless of which system the
        character actually has active - a Warrior's current_form is
        always None (Warriors don't shapeshift) so the form check simply
        never matches for them, and vice versa for Druids/Priests and
        current_stance.
        """
        if not self.requires_form:
            return True
        # "mortal" (a Bloodmage's spells, combat/forms.py): castable out of form, and from a curse too, the way a
        # druid casts from Bear Form - the combat engine drops the caster out of the curse first (execute_ability)
        if "mortal" in self.requires_form:
            return True
        current = getattr(character, "current_form", None) or getattr(character, "current_stance", None)
        if current in self.requires_form:
            return True
        # Real Tinker Mechsuit check - current_mechsuit is a bool, not a
        # form_id string, so it can't be compared against requires_form's
        # list of real ids the way current_form/current_stance are. The
        # real "form id" this checks against is the literal string
        # "mechsuit" - an ability that should only be usable while
        # Mechsuit is active sets requires_form=["mechsuit"] in its JSON.
        if getattr(character, "current_mechsuit", False) and "mechsuit" in self.requires_form:
            return True
        # the Shaman's Earthen Guardian is a toggle too (guardian_stance_active), gated the same way: Stone Summons,
        # the shaman taunt, only works while it's up, so a damage-dealing shaman can't pull by accident
        if getattr(character, "guardian_stance_active", False) and "earthen_guardian" in self.requires_form:
            return True
        return False

    def is_ranged_weapon_ready(self, character):
        """True if this ability's requires_ranged_weapon (if any) matches
        the character's currently-equipped Ranged-slot weapon_type.
        Abilities with no requirement are always ready. A missing/None
        Ranged item, or one of the wrong weapon_type (e.g. Wand equipped
        while checking Shoot's requirement), returns False - this is what
        keeps Shoot and Wand mutually exclusive based on what's actually
        equipped, rather than both always showing up.

        requires_ranged_weapon accepts EITHER a single weapon_type string
        (backward compatible with the original "wand"-only Wand gate) OR
        a list/tuple/set of weapon_types - Shoot needs this because real
        ranged-physical weapons now span 4 distinct types (thrown/bow/
        gun/crossbow, added this session per Kyle's ask to keep them
        genuinely separate rather than one generic "ranged" catch-all),
        any of which should make Shoot usable."""
        if not self.requires_ranged_weapon:
            return True
        ranged_item = character.equipment.get_ranged_weapon() if hasattr(character, "equipment") else None
        if not ranged_item:
            return False
        equipped_type = getattr(ranged_item, "weapon_type", None)
        if isinstance(self.requires_ranged_weapon, (list, tuple, set)):
            return equipped_type in self.requires_ranged_weapon
        return equipped_type == self.requires_ranged_weapon

    def is_usable_by(self, character):
        """True if the character has learned this ability, it's off
        cooldown, they can currently AFFORD its resource cost, AND (for
        form-gated abilities like Mangle) they're currently in a form
        that allows it. Cheaper for callers than checking all these
        separately.

        The resource-affordability check was missing here until now -
        is_usable_by only ever checked learned/cooldown/form/ranged-
        weapon, never whether the caster could actually PAY for the
        ability. That made the hotbar button render bright green
        ("ready") for an ability the caster had 0 chance of successfully
        casting - worst case, a Static/Insanity/Runes-style secondary-
        resource spender (Stormbringer's Torrential Wrath, Cultist's
        Wrath of the Black Empire, ...) that's NEVER affordable until a
        separate builder ability has been cast first. A player sees a
        green "ready" button, clicks it, gets a text-log failure message
        with no visual warning beforehand - exactly the "my skills don't
        work" confusion this exists to fix. Uses the real
        talented_cost()/_has_resource() pair use() itself calls, so this
        can never disagree with what an actual cast would do.
        """
        return (getattr(self, "is_learned", True)
                and self.is_available()
                and self.is_form_ready(character)
                and self.is_ranged_weapon_ready(character)
                and self._has_resource(character, self.talented_cost(character))
                and self._tide_ready(character))

    def _tide_ready(self, character):
        """The Tideweaver's tide gates (combat/tide.gate): low-tide spells, crest breaks and Ebbs."""
        if not getattr(self, "tide", None) or getattr(character, "char_class", None) != "Tideweaver":
            return True
        from combat.tide import gate
        return gate(character, self)[0]

    @property
    def stat_mods(self):
        """The buff/debuff's stat mods: the CURRENT RANK's own, when a rank carries them, else the ability's.

        Per-rank mods (15 Nov 2026, the rank-depth pass): a rank's effect_value scales EVERY mod at once, which is
        right for a pure stat buff but wrong for a mixed one - ranking "+80 armour, -4% physical damage taken" by
        effect_value would also triple the -4%. A rank that carries its own stat_mods sets exactly what changes
        (the armour) and leaves the rest as written."""
        try:
            rank = self.ranks[self.current_rank_index] if self.ranks else None
        except (AttributeError, IndexError, TypeError):
            rank = None
        if isinstance(rank, dict) and isinstance(rank.get("stat_mods"), dict):
            return rank["stat_mods"]
        return self._stat_mods

    @stat_mods.setter
    def stat_mods(self, value):
        self._stat_mods = value or {}

    @property
    def current_rank(self):
        return self.ranks[self.current_rank_index]

    @property
    def active_proc(self):
        """The proc payload this ability's buff/debuff carries at its CURRENT rank.

        A rank dict may hold a partial "proc" override (e.g. {"bonus_pct": 0.18} or {"chance": 24}) that is merged
        over the ability's base proc, so weapon imbues, seals and shields grow with rank instead of staying flat.
        Nested payloads (grant_resource, on_judgement, apply_effect) are replaced whole, so give the full dict.
        """
        if not self.proc:
            return None
        override = self.current_rank.get("proc")
        if not override:
            return self.proc
        merged = dict(self.proc)
        merged.update(override)
        return merged

    @property
    def rank_number(self):
        return self.current_rank["rank"]

    @property
    def max_rank_number(self):
        return self.ranks[-1]["rank"]

    @property
    def cost(self):
        return self.current_rank["cost"]

    @property
    def effect_value(self):
        # power_scale exists for PET abilities and is 1.0 for everything
        # else. Every one of the 57 pet abilities in pet_templates is
        # authored with a SINGLE rank, so a wolf's Bite was effect_value
        # 45 at level 1 and still 45 at level 60, while the player
        # abilities it is standing next to rank up nine times (Starsunder
        # goes 44 -> 472). A pet therefore stopped contributing almost
        # entirely past the twenties, no matter how its stats scaled.
        #
        # Scaled here rather than by mutating the rank dicts, because
        # those dicts are module-level template state shared by every pet
        # ever built from that template - writing to them would have each
        # new pet re-scale the previous one's numbers.
        scale = getattr(self, "power_scale", 1.0)
        base = self.current_rank["effect_value"]
        return int(base * scale) if scale != 1.0 else base

    @property
    def heal_value(self):
        """Secondary heal magnitude for effect_type="damage_and_heal"
        (Cryotherapist). A separate key from effect_value (which carries the
        damage side for this effect_type) so damage and healing can be
        ranked/balanced independently, same as how a real Cryotherapist
        rank might buff one without the other. Defaults to 0 so every
        existing ability's rank data - none of which has this key - keeps
        working unchanged.
        """
        return self.current_rank.get("heal_value", 0)

    @property
    def mana_restore_pct(self):
        """% of max Mana restored for effect_type="damage_and_restore_mana"
        (Stormbringer's Discharge). Same pattern as heal_value - a separate
        rank key so the mana-return and damage sides can be tuned
        independently. Defaults to 0 so every other ability's rank data
        keeps working unchanged.
        """
        return self.current_rank.get("mana_restore_pct", 0)

    @property
    def next_rank_level_req(self):
        """Level at which the next rank unlocks, or None if already max rank."""
        if self.current_rank_index + 1 < len(self.ranks):
            return self.ranks[self.current_rank_index + 1]["level_req"]
        return None

    def reach_text(self):
        """Who this lands on and how far it reaches, for the tooltip: "Ranged, one enemy", "Melee, the front row".
        Kyle, 15 Nov 2026, for the battle screen's icons: hovering shows "the name, the damage, healing or potency
        range, cast speed, cost and cooldown"; range here is the row rule (combat/rows.py), the one thing the old
        tooltip never said. Worded from rows.reach_of and the target type, so it can't drift from what the engine
        does."""
        from combat.rows import reach_of, RANGED
        tt = self.target_type
        if tt == "self":
            return "Yourself"
        if tt == "pet":
            return "Your pet"
        if tt == "ally":
            return "One ally"
        if tt == "party":
            n = getattr(self, "max_recipients", 0) or 0
            return f"The {n} most hurt in your party" if n else "Your whole party"
        ranged = reach_of(self) == RANGED
        kind = "Ranged" if ranged else "Melee"
        if tt == "all_enemies":
            return f"{kind}, every enemy"
        if tt == "enemy_aoe":
            cap = f", up to {self.max_targets}" if getattr(self, "max_targets", None) else ""
            return f"{kind}, a row of your choice{cap}" if ranged else f"{kind}, the front row{cap}"
        return f"{kind}, any one enemy" if ranged else f"{kind}, one enemy in the front row"

    def get_tooltip_lines(self, caster=None):
        """The tooltip (see _tooltip_lines), and whose ability it is when it's been borrowed from another class."""
        lines = self._tooltip_lines(caster)
        if self.borrowed_from and lines:
            lines.insert(1, f"Borrowed from the {self.borrowed_from}")
        return lines

    def _tooltip_lines(self, caster=None):
        """Real hover-tooltip content for this ability, at its CURRENT rank.

        EFFECT VALUES stay RAW - straight off current_rank, before Spell
        Power/talents/crit - matching Kyle's real WoW reference screenshots:
        Lightning Bolt's tooltip shows "429 to 478 Nature damage" as a flat
        rank-defined number, not the caster's computed damage.

        COST AND COOLDOWN are different, and used to be wrong. WoW shows the
        TALENTED cost: a Paladin with Benediction sees Crusader Strike's
        reduced mana cost in the tooltip, not the base. Showing the base here
        made every cost-reduction talent in the game look broken - Kyle,
        2026-10-26: "crusader strike mana reduction with ret paladin doesnt
        reduce mana cost". The reduction was real and the spend path was
        already correct (use() passes talented_cost to both _has_resource and
        _consume_resource); only the number on screen lied about it.

        caster is optional. Without one this behaves exactly as before, so
        any caller that has no character in hand still works - it just shows
        the untalented cost, which is the best that can be said without
        knowing whose tooltip it is.

        Returns a list of plain strings, one per line, in a fixed real
        order: name+rank, cost+cast time, base value line(s) by
        effect_type, then the description. Callers (cast_screen.py,
        combat_screen.py, skills_screen.py, talent_tree_screen.py) render
        these into whatever tooltip box each screen already draws -
        this method only builds the TEXT, not any pygame Rect/positioning,
        so one real implementation serves every screen rather than
        duplicating the wording logic four times.
        """
        lines = []
        rank_suffix = f" (Rank {self.rank_number})" if len(self.ranks) > 1 else ""
        lines.append(f"{self.name}{rank_suffix}")
        # THE FORM IT NEEDS, RIGHT UNDER THE NAME (Kyle, 27 Nov 2026: "display the required form directly underneath
        # the skill name ... without requiring players to read the entire tooltip")
        req = self.form_requirement_text()
        if req:
            lines.append(req)
        reach = self.reach_text()
        if reach:
            lines.append(reach)

        cost_bits = []
        if self.cost:
            # Real resource name (Mana/Rage/Energy/Static/Insanity/...)
            # instead of a bare "Cost: N" - the old generic wording made
            # a secondary-resource spender (Stormbringer's Torrential
            # Wrath costing Static, Cultist's Wrath of the Black Empire
            # costing Insanity, ...) look exactly like an ordinary Mana
            # ability in its own tooltip, with nothing telling the player
            # WHICH pool to watch or that it's a different pool from the
            # class's main bar. self.resource_type is always a real
            # ResourceType on every ability (set at construction), so
            # this never needs a caster in hand the way the old comment
            # claimed - "Cost: 40 Static" reads the same whether or not
            # the player has 40 Static banked right now.
            resource_label = self.resource_type.value.replace("_", " ").title()
            shown_cost = self.talented_cost(caster) if caster is not None else int(self.cost)
            if self.resource_type.value == "runes" and shown_cost == 1:
                resource_label = "Rune"
            if self.spends_all:
                cost_bits.append(f"Cost: all your {resource_label} (at least 1)")
            else:
                cost_bits.append(f"Cost: {shown_cost} {resource_label}")
        # cast speed (CAST_SPEEDS): when your next turn comes. A free action (instant with a cooldown of 2 or more)
        # doesn't end the turn at all, so it says that instead.
        if self.is_instant and (self.cooldown or 0) >= 2:
            cost_bits.append("Free action")
        else:
            _sp = getattr(self, "cast_speed", MEDIUM_SPEED) or MEDIUM_SPEED
            # how much of the turn bar it uses, so "Short" means something you can compare (27 Nov 2026)
            cost_bits.append(f"{cast_speed_label(_sp)} ({int(round(_sp * 100))}% of a turn)")
        if self.cooldown:
            shown_cd = self.talented_cooldown(caster) if caster is not None else self.cooldown
            if shown_cd:
                cost_bits.append(f"{shown_cd} turn cooldown")
        if cost_bits:
            lines.append("  |  ".join(cost_bits))

        # Builder/spender callout (Stormbringer Shock->Static,
        # Cultist's Insanity builders, ...): without this line, nothing
        # in the ability's OWN tooltip tells a player it's quietly
        # banking a second resource their payoff ability needs - the
        # secondary resource bar (combat_screen._draw_secondary_resource)
        # shows the pool exists, but not which button fills it. This is
        # the single biggest real fix for "my best ability is never
        # castable" confusion on every builder/spender CoA class.
        if self.generates:
            gen_resource = self.generates.get("resource")
            gen_amount = self.generates.get("amount", 0)
            if gen_resource and gen_amount:
                gen_label = str(gen_resource).replace("_", " ").title()
                if gen_resource == "combo" and not str(self.ability_id).startswith("templar_"):
                    n = combo_points(gen_amount)
                    lines.append(f"Generates {n} combo point{'s' if n != 1 else ''}")
                else:
                    if gen_resource == "runes":                     # "1 Fire Rune", "3 Arcane Runes"
                        from combat.rune_elements import own_element, engraving_element, LABELS
                        el = self.rune_element or (own_element(caster) or engraving_element(caster)
                                                   if caster is not None else None)
                        word = "Rune" if int(gen_amount) == 1 else "Runes"
                        gen_label = f"{LABELS[el]} {word}" if el in LABELS else f"{word} (your Weapon Engraving's element)"
                    lines.append(f"Generates {int(gen_amount)} {gen_label}")
        if self.resource_type == ResourceType.RUNES and self.target_type in ("enemy", "enemy_aoe", "row"):
            lines.append("Hits as the element of the runes it spends")
        # a finisher's combo cost, in points (Kyle, 27 Nov 2026: "Combo points should only go to 5")
        if self.secondary_cost and not str(self.ability_id).startswith("templar_"):
            from combat.abilities import get_class_secondary_resource as _sec
            _cls = getattr(caster, "char_class", None)
            if _cls is None or getattr(_sec(_cls), "value", None) == "combo" \
                    or getattr(caster, "current_form", None) == "cat":
                n = combo_points(self.secondary_cost)
                lines.append(f"Spends {n} combo point{'s' if n != 1 else ''}")

        # Real base-value line(s), phrased per effect_type - the actual
        # "before modifiers" numbers Kyle asked for.
        # ranged_damage was missing from this list, so every Shoot/Javelin Toss/Multi-Shot in
        # the game showed no damage number at all in its own tooltip.
        if self.effect_type in ("damage", "spell_damage", "ranged_damage"):
            # effect_value 0 means the ability deals WEAPON damage rather than a flat amount
            # (the basic Attack, and anything else that just swings). "Base damage: 0" is a
            # lie about that, so it says nothing and _shape_line says "with your weapon".
            if self.effect_value:
                # A spell is rolled around its listed value, so it shows the range it rolls in
                # ("91 to 109"), the way the real tooltip does. Weapon strikes show the flat
                # amount: their spread is the weapon's.
                shown = (self._range_text(self.effect_value)
                         if self.effect_type in self.ROLLED_EFFECT_TYPES else self.effect_value)
                lines.append(f"Base damage: {shown}")
        elif self.effect_type in ("dot", "spell_dot"):
            _d, _v = self._ticked(caster)
            lines.append(f"Base damage: {_v} over {_d} turns")
        elif self.effect_type == "heal":
            lines.append(f"Base healing: {self._range_text(self.effect_value)}")
        elif self.effect_type == "hot":
            _d, _v = self._ticked(caster)
            if self.heal_value:
                lines.append(f"Base healing: {self.heal_value} now, plus {_v} over {_d} turns")
            else:
                lines.append(f"Base healing: {_v} over {_d} turns")
        elif self.effect_type == "damage_and_heal":
            # both halves roll (the strike in _apply_effect, the heal in _apply_smart_heal), so both show it
            lines.append(f"Base damage: {self._range_text(self.effect_value)}  |  "
                         f"Base healing: {self._range_text(self.heal_value or 0)}")
        elif self.effect_type == "damage_and_restore_mana":
            lines.append(f"Base damage: {self._range_text(self.effect_value)}  |  Restores {self.mana_restore_pct}% mana")
        # WHAT A FORM OR STANCE GIVES (Kyle, 27 Nov 2026: "a lot of these forms just say you shape-shifting but they
        # don't say what they add"): its stats, its resource and its threat, from the same tables that apply them
        lines.extend(self.posture_lines())
        if self.ability_id == "legionnaire_payback_stance" and caster is not None and hasattr(caster, "attack_power"):
            from combat import force as _force
            back = _force.shown(caster)
            if back >= 1:
                lines.append(f"Your Retaliation deals about {int(back):,} damage with your gear")
        # what it will roughly do for THIS caster (estimate_line)
        if self.effect_type not in ("buff", "debuff") or self.absorb or self.absorb_pct_max_health:
            est = self.estimate_line(caster)
            if est:
                # THE BASE IS WHAT IT DOES WITH NOTHING ON (Kyle, 31 Dec 2026: "Things should never be below baseline ever"). The number off the rank table left out what the cast
                # takes off it (an area's share, a spec's own factor) and took a good weapon for granted, so gear looked as if it made a skill weaker.
                base = self.base_line(caster)
                at = next((i for i, x in enumerate(lines) if x.startswith("Base ")), None)
                if base and at is not None:
                    tail = lines[at].partition("  |  Restores ")
                    lines[at] = base + tail[1] + tail[2]
                lines.append(est)
        # A PROC THAT HEALS SAYS FOR HOW MUCH (Kyle, 3 Dec 2026: "Earth shield should state what it heals for and it
        # has charges"): the heal at this caster's level and healing power, its charges and how often it can fire.
        _pp = self.active_proc if isinstance(self.active_proc, dict) else None
        if _pp and _pp.get("heal_flat") and self.effect_type == "buff":
            each = self.proc_heal_each(caster) if caster is not None else _pp["heal_flat"]
            when = {"on_damage_taken": "whenever they take damage"}.get(_pp.get("trigger"), "when it triggers")
            bits = f"Heals for about {each} {when}"
            if _pp.get("icd") == 1:
                bits += ", once a turn"
            if _pp.get("charges"):
                bits += f". {_pp['charges']} charges"
            lines.append(bits + ".")
        elif _pp and self.effect_type in ("buff", "debuff"):
            from combat.talent_words import proc_sentence
            _ptxt = proc_sentence(self.proc_summary(caster), self.name)
            if _ptxt:
                lines.append(_ptxt)
        if self.effect_type in ("buff", "debuff") and self.stat_mods:
            # WHAT THIS RANK GIVES, not what was written down. The authored mods are scaled by the rank
            # (effect_value) and by potency talents when cast, so Flametongue Rank 8 printed "+12 Spell Power"
            # and gave 29 (Kyle, 16 Nov 2026: "It says 12 but it gives 29 spell power").
            lines.append(", ".join(self._stat_mod_text(k, v) for k, v in self.scaled_stat_mods(caster).items()))

        # WHAT IT DOES, generated from the ability's own data.
        #
        # Kyle, 2026-10-31: "a lot of the skills dont need these odd AI flavor texts. theyre
        # strange. all skills and spells should simply say WHAT they do."
        #
        # He is describing two thirds of the game. Of 1274 abilities, 437 have a description
        # that states a mechanic, 824 are pure flavour that states nothing ("Nothing
        # complicated. You are angry and it is useful.", "Less now, more over the next while."),
        # and 13 are leaked design notes ("Real dynamic school: ... matching Runemaster's actual
        # identity as a rune-cycling caster - not a fixed school").
        #
        # Rewriting 824 strings by hand would be 824 chances to drift from the numbers the
        # moment anything is retuned. This is GENERATED from effect_type, target_type, duration
        # and the rest, so it cannot disagree with what the ability actually does - and it says
        # the things the "Base damage: 44" line above does not: who it hits, how many, for how
        # long, whether it stuns.
        # Suppressed when it would only restate the obvious. "Damages one enemy" under a
        # "Base damage: 44" line is noise; "Damages all enemies", "Heals your whole party",
        # "stuns", "lasts 3 turns", "requires defensive form" are not. The test is whether the
        # ability is aimed anywhere other than its effect_type's default and whether it has
        # anything extra to say - see _shape_line.
        shape = self._shape_line(caster)
        shielded = (self.absorb or self.absorb_pct_max_health) and caster is not None \
            and hasattr(caster, "attack_power")      # "Absorbs about N ... for N turns" already says it all
        if shape and not shielded and not self._shape_is_obvious() and not self._shape_said_by_description(shape):
            lines.append(shape)

        # Who it works on, for crowd control that cares what the target IS.
        from world.creature_types import rule_text
        works_on = rule_text(self.ability_id)
        if works_on:
            lines.append(works_on)

        # EVERY description is kept. A first version of this dropped any description with no
        # digit and no rule-word in it, and measuring that showed it throwing away 683 of 881 -
        # including "Hurls a bolt of lightning at the target" and "A wave of restorative energy
        # heals your wounds", which are precisely the wording Kyle held up as the GOOD example.
        # His complaint is the odd ones ("Nothing complicated. You are angry and it is useful.")
        # and the leaked design notes, not short plain English. Those are a small enough set to
        # fix by hand in the data, which is where they belong - a classifier that cannot tell
        # "Hurls a bolt of lightning" from "Less now, more over the next while" has no business
        # deciding what the player gets to read.
        desc = self._tooltip_description()
        if desc:
            lines.append(desc)

        return self._without_repeats(lines)

    _REPEAT_FILLER = frozenset({"your", "whole", "the", "a", "an", "one", "you", "and", "for", "of", "with", "to",
                                "about", "gear", "lasts", "turn", "turns"})

    def _without_repeats(self, lines):
        """NO SENTENCE SAYS THE SAME THING TWICE (Kyle, 27 Nov 2026: "Audit ability descriptions for duplicated or
        repetitive wording"). Measured over every class's book: 105 tooltips repeated a generated line in their
        authored description - "Generates 20 Rage" then "Generates 20 Rage.", "Requires Cat Form" twice, "Heals your
        whole party" then "Heals your party." The first, more exact line stays; a later sentence whose words are
        three-quarters the same as one already shown is dropped (a line that becomes empty goes with it)."""
        import re
        def words(t):
            ws = {w[:5] for w in re.findall(r"[a-z0-9]+", t.lower())}
            return ws - {w[:5] for w in self._REPEAT_FILLER}
        kept, seen = lines[:1], []
        for line in lines[1:]:
            parts = [p for p in re.split(r"(?<=[.!?])\s+|;\s+", str(line)) if p.strip()]
            out = []
            for part in parts:
                w = words(part)
                dup = len(w) >= 1 and any(len(w | s) and len(w & s) / len(w | s) >= 0.75 for s in seen)
                if not dup:
                    out.append(part)
                    if w:
                        seen.append(w)
            if out:
                kept.append(line if len(out) == len(parts) else " ".join(out))
        return kept

    def _avg_weapon(self, caster, use_ranged=False, both=False):
        """The caster's average weapon roll, sampled without disturbing the game's dice or the caster."""
        if not hasattr(caster, "get_weapon_damage_roll"):
            return 0
        import random
        state = random.getstate()
        saved = {k: getattr(caster, k) for k in ("_last_offhand_part", "_last_offhand_missed") if hasattr(caster, k)}
        try:
            rolls = [caster.get_weapon_damage_roll(use_ranged=use_ranged, include_offhand=both,
                                                   offhand_hit_chance=100.0) for _ in range(24)]
        except Exception:
            rolls = [0]
        finally:
            random.setstate(state)
            for k, v in saved.items():
                setattr(caster, k, v)
        return sum(rolls) / max(1, len(rolls))

    def shield_amount(self, caster, recipient=None):
        """How much this shield absorbs, cast by `caster` on `recipient` - the cast and the tooltip both ask here, so
        they can't disagree (Kyle, 27 Nov 2026: "Abilities that say 'absorbs damage' must display an actual
        numerical absorption value", "scale appropriately with level, gear, spell power and talents").

        EVERY CHARACTER'S SHIELD IS HEALING-SHAPED (combat/heal_formula.py): a share of a same-level tank's health at
        the level its rank is learned, by its cast speed, area and cooldown, plus power - healing power for a shield
        on someone else, the better of spell and healing power for one on yourself - times SHIELD_FACTOR. Its
        authored size (absorb_pct_max_health) keeps its character against a 25% reference, within 0.6-1.4x. Healing
        talents and ability_<id>_potency on top. Self-shields used to be a share of the caster's OWN health, so a
        naked level-60 Mage's Ice Barrier held ~220 and nothing but Stamina moved it.

        A monster's or a pet's shield keeps the share-of-health rule; a flat absorb is its rank's number."""
        recipient = recipient if recipient is not None else caster
        amt = int(self.current_rank.get("absorb", self.absorb) or 0)
        if not self.absorb_pct_max_health:
            return amt
        pot = self._talent(caster, f"ability_{self.ability_id}_potency") if caster is not None else 0.0
        from combat import heal_formula as _hf
        from combat import ability_scaling as _as
        if not (caster is not None and hasattr(caster, "talent_trees") and _as.USE_HEAL_FORMULA and _hf.enabled()):
            return max(1, int(getattr(recipient, "health", 0) * self.absorb_pct_max_health * (1.0 + (pot or 0.0))))
        lv = self.current_rank.get("level_req", 1) or 1
        entry = {"cast_speed": getattr(self, "cast_speed", None), "target_type": self.target_type,
                 "heal_scope": getattr(self, "heal_scope", None), "max_targets": getattr(self, "max_targets", None),
                 "cooldown": getattr(self, "cooldown", 0)}
        base = _hf.BARE_SHARE * (_hf.tank(lv) or 0) * _hf.shape(entry)
        power = _heal_power(caster)
        if self.target_type not in ("ally", "party"):
            power = max(power, _spell_power(caster))
        identity = max(0.6, min(1.4, self.absorb_pct_max_health / 0.25)) if self.target_type not in ("ally", "party") \
            else 1.0
        spec = self._damage_multiplier(caster, "healing", recipient=recipient)
        size = (base + power * _scaling_coef(self, "heal", caster)) * _hf.SHIELD_FACTOR * identity * spec
        return max(1, int(size * (1.0 + (pot or 0.0))))

    def base_line(self, caster):
        """The estimate again for the same caster with no gear and no power (_Bare), in the words of a Base line. Never above the estimate, because they're one formula."""
        import re
        t = self.estimate_line(_Bare(caster)) or ""
        t = t.split(", plus an off-hand")[0].replace(" with your gear", "").replace(" each", "")
        t = re.sub(r" \(\d+ a turn\)", "", t)
        for old, new in (("Hits for about ", "Base damage: "), ("Deals about ", "Base damage: "), ("Heals for about ", "Base healing: "), ("Heals ally about ", "Base healing: "),
                         ("Heals about ", "Base healing: ")):
            if t.startswith(old):
                return (new + t[len(old):]).replace(", heals about ", "  |  Base healing: ").replace(" now, then ", " now, plus ")
        return ""

    def estimate_line(self, caster):
        """WHAT IT WILL ROUGHLY DO for this caster, with their gear, talents and buffs right now (Kyle, 26 Nov 2026:
        "i get a lot of attacks but i dont know what one hits the hardest"). The same formula each effect branch of
        _apply_effect uses, at the average roll, before the target's armour or resistance and without a crit."""
        if caster is None or not hasattr(caster, "attack_power"):
            return None
        et = self.effect_type
        aoe = self.AOE_DAMAGE_MULTIPLIER if self.target_type in ("enemy_aoe", "all_enemies") else 1.0
        had_stack = hasattr(self, "_stack_bonus")
        old_stack = getattr(self, "_stack_bonus", None)
        self._stack_bonus = 0
        try:
            each = " each" if aoe != 1.0 else ""
            if self.absorb or self.absorb_pct_max_health:
                who = " on an ally" if self.target_type == "ally" else (" on each ally" if self.target_type == "party" else "")
                return f"Absorbs about {self.shield_amount(caster)} damage{who} for {(_t := max(1, self.talented_duration(caster)))} turn{'s' if _t != 1 else ''} with your gear"
            if et in ("damage", "ranged_damage"):
                # the same pipeline the strike uses (combat/weapon_damage.py), at the weapon's average roll
                from combat import weapon_damage as _WD
                ranged = et == "ranged_damage" or _WD.uses_ranged_weapon(self, caster)
                mode = "ranged" if ranged else ("both" if (self.is_basic_attack(caster)
                                                          or getattr(self, "strikes_both_weapons", False)) else "main")
                avg = _WD.average_roll(caster, mode)
                oh = (_WD.average_roll(caster, "both") - _WD.average_roll(caster, "main")) if not ranged else 0.0
                note = ""
                if oh > 0 and self.is_basic_attack(caster):
                    # a white swing's off hand rolls its own (dual-wield) hit chance
                    avg -= oh * (1.0 - max(0.0, min(100.0, getattr(caster, "hit_chance_off_hand", 100.0))) / 100.0)
                v = _WD.strike(self, caster, avg * _WD.special_ratio(self, caster, ranged), ranged=ranged)
                if self.is_basic_attack(caster):
                    v *= _WD.swing_ratio(caster, ranged)        # weapon speed: a slow weapon's swing lands harder
                mult = self._damage_multiplier(caster, "physical")
                v *= mult * aoe
                if oh > 0 and mode == "main" and et == "damage":
                    from combat.ability_scaling import AP_BASE
                    swing = (oh / max(1e-9, _WD.OFFHAND_PENALTY)) + (caster.attack_power or 0) * AP_BASE
                    swing *= _WD.OFFHAND_PENALTY * (caster._offhand_bonus() if hasattr(caster, "_offhand_bonus") else 1.0)
                    swing *= getattr(caster, "hit_chance_off_hand", 100.0) / 100.0
                    note = f", plus an off-hand swing of about {int(swing)}"
                return f"Hits for about {int(v)}{each} with your gear{note}"
            if et in ("spell_damage", "damage_and_heal", "damage_and_restore_mana"):
                school = self._resolve_damage_school(caster) or "magic"
                if et == "spell_damage":
                    v = (self.effect_value + caster.get_effective_spell_power(school) * _scaling_coef(self, "sp", caster)
                         + self._avg_weapon(caster, use_ranged=True) * self.ranged_roll_mult)
                else:
                    v = self.effect_value + _spell_power(caster) * _scaling_coef(self, "sp", caster)
                v *= self._damage_multiplier(caster, "spell") * aoe
                low, high = self.roll_range(int(v))
                text = f"Hits for about {low} to {high}{each} with your gear"
                if et == "damage_and_heal" and self.heal_value:
                    h = (self.heal_value + _heal_power(caster) * _scaling_coef(self, "heal", caster)) \
                        * self._damage_multiplier(caster, "healing")
                    text += f", heals about {int(h)}"
                return text
            if et in ("dot", "spell_dot"):
                school = self._resolve_damage_school(caster) if self.damage_school is not None else (
                    "magic" if et == "spell_dot" else "physical")
                magic = school != "physical"
                power = (caster.get_effective_spell_power(school) * _scaling_coef(self, "dot_sp", caster) if magic
                         else caster.attack_power * _scaling_coef(self, "dot_ap", caster))
                v = (self.effect_value + power) * self._damage_multiplier(caster, "spell" if magic else "physical") * aoe
                turns = max(1, self.talented_duration(caster))
                # ticks are sized off the base duration, so a talent that lengthens it adds ticks (the cast does the same)
                per = int(v / max(1, self.duration or 1))
                return f"Deals about {per * turns}{each} over {turns} turns ({per} a turn) with your gear"
            if et == "heal":
                v = (self.effect_value + _heal_power(caster) * _scaling_coef(self, "heal", caster)) \
                    * self._damage_multiplier(caster, "healing")
                low, high = self.roll_range(int(v))
                return f"Heals for about {low} to {high} with your gear"
            if et == "hot":
                v = (self.effect_value + _heal_power(caster) * _scaling_coef(self, "hot", caster)) \
                    * self._damage_multiplier(caster, "healing")
                turns = max(1, self.talented_duration(caster))
                per = int(v / max(1, self.duration or 1))
                party = self.target_type in ("party", "all_allies") or getattr(self, "heal_scope", None) == "party"
                if party:
                    per = int(per * self.AOE_DAMAGE_MULTIPLIER)      # the cast takes the same share per ally
                up = ""
                if self.heal_value:
                    share = self.heal_value / max(1.0, self.heal_value + (self.effect_value or 0))
                    d = (self.heal_value + _heal_power(caster) * _scaling_coef(self, "heal", caster) * share) \
                        * self._damage_multiplier(caster, "healing") * (self.AOE_DAMAGE_MULTIPLIER if party else 1.0)
                    up = f"{int(d)} now, then "
                return (f"Heals {'each ally ' if party else ''}about {up}{per * turns} over {turns} turns "
                        f"({per} a turn) with your gear")
        except Exception:
            return None
        finally:
            if had_stack:
                self._stack_bonus = old_stack
            else:
                del self._stack_bonus
        return None

    def _tooltip_description(self):
        """The authored description as the tooltip shows it, minus what has gone stale (the support pass, 16 Nov
        2026; Kyle: "It says 12 but it gives 29 spell power"):
          - a buff or debuff whose description lists its own stats as numbers ("Grants an ally: Armor +80, Physical
            damage taken -4% for 4 turns.") is dropped: the stat line above it is computed from the rank and the
            caster (scaled_stat_mods), and a number written once can't keep up with ranks and the support formula
          - a long buff's "for N turns" goes: it lasts thirty minutes, which the line above already says"""
        import re
        desc = self.description or ""
        if self.effect_type == "summon_pet" and self.summon_pet_template:
            from combat.pet_templates import summon_says
            desc = summon_says(self.summon_pet_template) or desc
        if not desc:
            return ""
        if self.effect_type in ("buff", "debuff") and self.stat_mods and re.search(r"[+-]\d", desc):
            return ""
        if self.effect_type in ("restore_resource", "revive"):       # the line above says it with the number
            desc = re.sub(r"^(Restores [\w ]+ to you|Revives a fallen ally)\.\s*", "", desc)
        if self.effect_type == "buff" and self.buff_scope in ("raid", "party"):
            desc = re.sub(r"\s*for \d+ turns?", "", desc)
        return desc

    #: Words that mean an authored description is saying something the generated line cannot.
    _SHAPE_FILLER = frozenset({"your", "whole", "the", "a", "an", "one", "you", "and", "for", "of"})

    def _shape_said_by_description(self, shape):
        """True when the authored description already says everything the shape line would (Kyle, 27 Nov 2026:
        Correct the Mistake read "Heals your whole party" then "Heals your party."). Every word that matters in the
        shape line - its verb stem, its target, its turns - must appear in the description."""
        import re
        desc = (self._tooltip_description() or "").lower()
        if not desc:
            return False
        words = lambda t: {w[:5] for w in re.findall(r"[a-z0-9]+", t.lower())} - {w[:5] for w in self._SHAPE_FILLER}
        need = words(shape)
        return bool(need) and need <= words(desc)

    def _shape_is_obvious(self):
        """True when _shape_line would only repeat what the lines above already said."""
        if self.is_aoe or self.is_stun or self.absorb or self.absorb_pct_max_health or self.effect_type in ("restore_resource", "revive"):
            return False
        if self.requires_form or self.requires_ranged_weapon or self.execute_threshold_pct:
            return False
        if self.max_targets:
            return False
        if self.duration and self.effect_type in ("buff", "debuff", "dot", "spell_dot", "hot"):
            return False
        if self.effect_type in ("damage", "ranged_damage") and not self.effect_value:
            # "with your weapon" is the only place that is said, but the plain Attack's own words say it already
            return self.name == "Attack"
        # Aimed somewhere other than where this kind of ability normally points? Worth saying.
        default = self.DEFAULT_TARGET_TYPE.get(self.effect_type)
        return default is not None and self.target_type == default

    def _shape_line(self, caster=None):
        """One sentence describing the ability's shape, built from its own fields.

        VERB FIRST. The first version named the subject first ("Yourself is strengthened",
        "All enemies burns") and had to agree with it, which it did not. Leading with the verb
        sidesteps agreement entirely and reads like a tooltip rather than a lab report.
        """
        if self.effect_type in ("shapeshift", "tank_stance"):
            return ""        # posture_lines says what it does; "Changes the form of you" said nothing
        who = {
            "self": "you",
            "ally": "one ally",
            "party": "your whole party",
            "enemy": "one enemy",
            # one row since the row rule (Kyle, 6 Nov; CombatEngine.execute_ability's enemy_aoe branch). This said
            # "all enemies" two lines under a reach line saying "a row of your choice" (18 Nov 2026).
            "enemy_aoe": "every enemy in one row",
            "all_enemies": "every enemy",
        }.get(self.target_type, "the target")
        if self.is_aoe and self.target_type not in ("party", "enemy_aoe"):
            who = "all enemies"
        if self.max_targets:
            who = f"up to {self.max_targets} targets"

        verb = {
            "damage": "Damages", "spell_damage": "Damages", "ranged_damage": "Damages",
            "dot": "Afflicts", "spell_dot": "Afflicts",
            "heal": "Heals", "hot": "Heals",
            "buff": "Strengthens", "debuff": "Weakens",
            "dispel": "Removes an effect from", "revive": "Revives",
            "restore_resource": "Restores resource to",
            "shapeshift": "Changes the form of",
            "tank_stance": "Changes the stance of",
            "damage_and_heal": "Damages", "damage_and_restore_mana": "Damages",
            "reset_cooldowns": "Resets cooldowns for",
            "totem_loadout": "Sets the totems of",
        }.get(self.effect_type)
        # A buff's stats are on the line above and who it's for is under the name, so all that's left to say is how long it lasts. "Strengthens you; lasts 3 turns"
        # said nothing twice (31 Dec 2026). A dispel's own words say what it takes off.
        if self.effect_type in ("buff", "debuff") or (self.description and self.effect_type in (
                "dispel", "damage", "spell_damage", "ranged_damage", "dot", "spell_dot", "heal", "hot", "damage_and_heal", "damage_and_restore_mana")):
            verb = None
        line = f"{verb} {who}" if verb else ""
        # HOW MUCH (Kyle, 23 Dec 2026: "Also values. Like what % increase?"): "Restores resource to you" and "Revives one ally" said neither
        if self.effect_type == "restore_resource":
            pool = self.restore_resource_type or (getattr(caster, "resource_type", None) or "mana" if caster is not None else "mana")
            share = self.mana_restore_pct * (1.0 + (self._talent(caster, f"ability_{self.ability_id}_potency") if caster is not None else 0.0))
            word = str(pool).replace("_", " ").title()
            whose = {"party": "each ally's", "ally": "one ally's"}.get(self.target_type, "your")
            line = ""       # a small share is one the skill's own words explain (Surface, for each point of tide)
            if share >= 5:
                line = f"Restores {share:.0f}% of {whose} maximum {word}"
                if whose == "your" and caster is not None and hasattr(caster, "get_resource_max"):
                    line += f" ({int((caster.get_resource_max(pool) or 0) * share / 100.0)})"
        elif self.effect_type == "revive" and self.effect_value:
            line += f" with {self.effect_value:.0f}% health"
        if verb and self.effect_type in ("damage", "ranged_damage") and not self.effect_value:
            line += " with your weapon"
        if verb and self.effect_type == "hot":
            line += " over time"
        if not verb:
            pass
        elif self.effect_type == "damage_and_heal":
            line += " and heals you"
        elif self.effect_type == "damage_and_restore_mana":
            line += " and restores your mana"

        extras = []
        if self.effect_type == "buff" and self.buff_scope == "raid":
            # a long buff carries between fights and never runs down (see buff_scope in __init__); its `duration` is never
            # counted, so "lasts 5 turns" on Flametongue was simply wrong
            extras.append("lasts until you log out")
        elif self.duration and (self.effect_type in ("buff", "debuff") or verb and self.effect_type in ("dot", "spell_dot", "hot")):
            # the talented length, the same one the cast and the estimate use (Kyle, 3 Dec 2026: Accelerated
            # Recovery said "over 5 turns" and "over 8 turns" in one tooltip)
            _d = self.talented_duration(caster) if caster is not None else self.duration
            if isinstance(self.proc, dict) and self.proc.get("charges"):
                extras.append("lasts until its charges are spent")
            elif _d < 1000:
                extras.append(f"lasts {_d} turn{'s' if _d != 1 else ''}")
        if getattr(self, "unique_target", False):
            extras.append("one ally at a time")
        if self.is_stun:
            _d = self.talented_duration(caster) if caster is not None else self.duration
            if self.effect_type in ("buff", "debuff"):
                extras = [x for x in extras if not x.startswith("lasts ")]
                line = f"Stuns {who}" + (f" for {_d} turn{'s' if _d != 1 else ''}" if _d and _d < 1000 else "")
            else:
                extras.append("stuns")
        if self.absorb or self.absorb_pct_max_health:
            extras.append("absorbs damage")
        # (the form it needs has its own line under the name now: form_requirement_text)
        if self.requires_ranged_weapon:
            extras.append("requires a ranged weapon")
        if self.execute_threshold_pct:
            extras.append(f"can only be used on enemies below {self.execute_threshold_pct}% health")
        if extras:
            line = (line + "; " if line else "") + ", ".join(extras)
        return line[0].upper() + line[1:] if line else ""

    def posture_lines(self):
        """'While in this form: +250% Armor, +25% Max Health ...' for a shapeshift or tank stance, else []."""
        data, extra = None, []
        if self.effect_type == "shapeshift" and self.shapeshift_form_id:
            from combat.forms import get_form
            data = get_form(self.shapeshift_form_id) or {}
            rt = getattr(data.get("resource_type"), "value", None)
            if rt and rt != "mana":
                extra.append(f"Uses {rt.title()} instead of Mana")
            if data.get("no_parry"):
                extra.append("Can't parry or block")
            from combat.tank_stance import TANK_FORMS, TANK_THREAT_PCT
            if self.shapeshift_form_id in TANK_FORMS:
                extra.append(f"Threat generated x{int(1 + TANK_THREAT_PCT / 100)}")
        elif self.effect_type == "tank_stance":
            if str(self.ability_id) == "shaman_earthen_guardian":
                from combat.guardian_stance import get_guardian_stance
                data = get_guardian_stance()
                extra.append(f"Threat generated x{int(data.get('threat_multiplier', 3))}")
            else:
                from combat.tank_stance import TANK_STANCES, TANK_THREAT_PCT
                data = next((v for v in TANK_STANCES.values()
                             if str(self.ability_id).endswith(v["id"])), None) or {}
                extra.append(f"Threat generated x{int(1 + TANK_THREAT_PCT / 100)}")
        if data is None:
            return []
        bits = []
        from combat.form_buff import describe_mods
        bits = describe_mods(data.get("stat_mods"))
        out = []
        if bits or extra:
            out.append("While active: " + ", ".join(bits + extra))
        out.append("Stays on until you cast it again")
        return out

    #: what a requires_form id is called on a card
    FORM_WORDS = {"mortal": "Mortal Form", "cursed": "Blood Curse", "accursed": "Accursed Form",
                  "eternal": "Eternal Curse", "mechsuit": "Mechsuit", "battle": "Battle Stance",
                  "defensive": "Defensive Stance", "berserker": "Berserker Stance"}

    def form_requirement_text(self):
        """'Requires Bear Form or Dire Bear Form', or '' when the ability needs no form."""
        forms = self.requires_form
        if not forms:
            return ""
        if not isinstance(forms, (list, tuple, set)):
            forms = [forms]
        names = []
        for f in forms:
            word = self.FORM_WORDS.get(str(f))
            if word is None:
                try:
                    from combat.forms import get_form
                    word = (get_form(str(f)) or {}).get("name")
                except Exception:                                   # noqa: BLE001
                    word = None
            word = word or str(f).replace("_", " ").title() + " Form"
            if word not in names:
                names.append(word)
        if "Mortal Form" in names and len(names) == 1:
            return "Requires Mortal Form (cast from a curse, you return to Mortal Form)"
        return "Requires " + (", ".join(names[:-1]) + " or " + names[-1] if len(names) > 1 else names[0])

    def _own_stacks(self, caster):
        """How many of its own stacks the caster carries (self_stack: Arcane Blast)."""
        if not self.self_stack or caster is None or not hasattr(caster, "_effects"):
            return 0
        for e in caster._effects():
            if e.effect_id == f"{self.ability_id}_stack":
                return int(getattr(e, "stacks", 1) or 1)
        return 0

    def _add_own_stack(self, caster):
        """A cast of a self_stack spell adds one of its stacks to the caster (refreshing the rest), up to its max."""
        from combat.status_effects import StatusEffect, EffectType
        ss = self.self_stack
        caster.apply_status_effect(StatusEffect(
            f"{self.ability_id}_stack", self.name, EffectType.BUFF, int(ss.get("turns", 3)),
            source_name=caster.name, real_time_seconds=None, max_stacks=int(ss.get("max", 4))))

    def _rider_mods(self):
        """hit_debuff's stats: the authored mods sized at this rank's level as a debuff would be."""
        from combat import support_formula as _sf
        try:
            level = self.current_rank.get("level_req", 1) or 1
        except Exception:                                   # noqa: BLE001
            level = 1
        sized = _sf.sized_mods("debuff", "enemy", "combat", self.stat_mods or {}, level) or {}
        out = {}
        for k, v in (self.stat_mods or {}).items():
            s = sized.get(k, v)
            if abs(s) < abs(v):
                s = v
            out[k] = s if k.endswith("_pct") else int(s)
        return out

    def scaled_stat_mods(self, caster=None):
        """The stat mods this rank actually applies: the authored mods times the rank's scalar and, with a
        caster, their potency talents. The same arithmetic the buff branch of use() does, so the tooltip and
        the buff can't disagree."""
        potency = self._talent(caster, f"ability_{self.ability_id}_potency") if caster is not None else 0.0
        if caster is not None and self.exclusive_group == "shaman_imbue":
            potency += self._talent(caster, "imbue_potency")       # Elemental Weapons (3 Dec 2026)
        scalar = self._stat_mod_scalar()
        # FLAT STATS ARE A SHARE OF WHAT A CHARACTER OF THE RANK'S LEVEL HAS (combat/support_formula.py, Kyle 16 Nov
        # 2026: support skills "not actually benefiting from ranking up and being obsolete"). The rank's own level
        # sizes them, so the scalar (33% -> 100% across the old ranks) no longer applies to them.
        from combat import support_formula as _sf
        sized = _sf.ability_mods(self)
        out = {}
        for k, v in (self.stat_mods or {}).items():
            scaled = (sized[k] if k in sized else v * scalar) * (1.0 + potency)
            out[k] = scaled if k.endswith("_pct") else int(scaled)
        return out

    @staticmethod
    def _stat_mod_text(key, value):
        """One stat modifier, in words a player can act on.

        The raw line read "Damage Taken Pct -0.4" and "Cc Immune +1". The first is a fraction
        the player has to know to multiply by 100; the second is an internal flag. Keys ending
        _pct carry BOTH conventions in this game's data (a fraction below 1, a whole percentage
        at or above it), so the magnitude decides which - the same test used elsewhere.
        """
        from combat.stat_text import stat_text
        return stat_text(key, value)

    # ------------------------------------------------------------------
    # TALENT INTEGRATION (Phase 4.5b)
    # ------------------------------------------------------------------
    # Talents modify abilities through three effect keys, all resolved
    # against this ability's ability_id:
    #   ability_<id>_damage   -> multiplier on effect_value  (0.10 = +10%)
    #   ability_<id>_cost     -> flat resource cost reduction (5 = -5 cost)
    #   ability_<id>_cooldown -> flat cooldown turn reduction
    # Plus the global keys all_damage / physical_damage / spell_damage /
    # healing_done which stack multiplicatively on top per school.
    #
    # Monsters have no talent_trees attribute, so every lookup degrades to
    # the neutral value for them - no branching needed at the call sites.

    def _empower(self, caster):
        """The empower buff (T1 sets, status_effects "empower") waiting for this ability, or None."""
        for e in (getattr(caster, "active_effects", None) or []):
            emp = getattr(e, "empower", None)
            if emp and self.ability_id in (emp.get("abilities") or []):
                return e
        return None

    def _talent(self, caster, key, default=0.0):
        getter = getattr(caster, "get_talent_effect", None)
        if getter is None:
            return default
        try:
            return getter(key, default)
        except Exception:
            return default

    def talented_cost(self, caster):
        """Resource cost after talent reductions (never below 0).

        Two kinds stack, flat first then percentage:
          ability_<id>_cost      flat reduction, e.g. 8 -> 8 less Mana
          ability_<id>_cost_pct  fractional reduction, e.g. 0.05 -> 5% cheaper
          all_ability_cost_pct   the same, applied to everything
          heal_cost_pct          the same, healing abilities only
          healing_spell_cost_pct alias of heal_cost_pct

        Only the flat form was ever read. Twenty-nine talents across every
        homebrew class were authored as a percentage ("Reduces the Mana cost
        of your Shock spells by 3%") and did nothing at all, because a
        percentage cost reduction is the natural way to word this and nothing
        implemented it.
        """
        reduction = self._talent(caster, f"ability_{self.ability_id}_cost")
        cost = max(0, int(round(self.cost - reduction)))
        if self.self_stack and cost > 0:
            # each stack you carry makes the next cast dearer (Arcane Blast: +100% a stack, WoW's 175% softened)
            cost = int(round(cost * (1.0 + self.self_stack.get("cost_per_stack", 1.0) * self._own_stacks(caster))))
        if cost <= 0:
            return 0
        pct = self._talent(caster, f"ability_{self.ability_id}_cost_pct")
        pct += self._talent(caster, "all_ability_cost_pct")
        _emp = self._empower(caster) if caster is not None else None
        if _emp is not None:
            if float(_emp.empower.get("cost_pct", 0) or 0) >= 1.0:
                return 0                                    # "your next X is free": the 90% cap below isn't for this
            pct += float(_emp.empower.get("cost_pct", 0) or 0)
        # BUFF-SOURCED COST REDUCTION TOO, not just talents. This read the
        # talent channel only, so an ABILITY that buffs "reduce ability
        # costs" was silently dropped - Primalist's Boon of the Hawk
        # ("Increase your spell haste, reduce ability costs, and regenerate
        # health over time") delivered the haste and nothing else. Read as a
        # FRACTION, the same unit the same key already uses on the talent
        # side: one key, one meaning, whichever channel it arrives through.
        if hasattr(caster, "get_status_stat_mod"):
            pct += caster.get_status_stat_mod("all_ability_cost_pct")
        if self.effect_type in ("heal", "hot"):
            pct += self._talent(caster, "heal_cost_pct")
            pct += self._talent(caster, "healing_spell_cost_pct")
        if self.effect_type == "hot":
            # Tree of Life's "reduces HoT Mana costs" (27 Nov 2026: the form said it and nothing did it)
            pct += self._talent(caster, "hot_cost_pct")
        # Clamped so a stack of reductions discounts rather than inverts.
        pct = min(0.90, max(-0.90, pct))
        cost = cost * (1.0 - pct)
        # SEA-PRESSURE (the Unmapped, combat/encounters/unmapped.py): your most expensive ability costs more in this fight
        _up = getattr(caster, "_unmapped_cost_up", None)
        if _up and self.ability_id in _up:
            cost = cost * (1.0 + float(_up[self.ability_id]))
        # THE SPEC'S OWN MANA FACTOR (combat/mana_economy.spec_factor, 27 Nov 2026): the cost table is per class, so a
        # spec whose rotation spends much more or less than its class-mates (Fire against Arcane Mage) is evened here
        if getattr(getattr(self, "resource_type", None), "value", None) == "mana" and caster is not None:
            from combat.mana_economy import spec_factor
            cost *= spec_factor(caster, self.effect_type)
        if getattr(getattr(self, "resource_type", None), "value", None) == "mana":
            from combat.mana_economy import damage_speed_factor
            cost *= damage_speed_factor(self)
        # repeat_discount: cheaper for each cast in a row (Jun-seo, Osvaldo), down to a floor.
        deal = self.repeat_discount
        if deal and getattr(caster, "_last_ability_id", None) == self.ability_id:
            run = getattr(self, "_repeat_run", 0)
            cost *= max(float(deal.get("floor", 20)) / 100.0, 1.0 - float(deal.get("pct", 0)) / 100.0 * run)
        if caster is not None:
            cost = _laws.cost(self, caster, cost)
        return max(0, int(round(cost)))

    #: proc numbers Elemental Weapons grows: a share of the swing, a flat hit or heal, a HoT's size
    _IMBUE_KEYS = ("bonus_pct", "damage_flat", "heal_flat", "heal_total", "heal_power_coef", "grant_amount")

    def _proc_with_imbue_potency(self, caster, proc):
        """An imbue's proc grown by Elemental Weapons (imbue_potency, a fraction per talent point). Kyle, 3 Dec 2026:
        "elemental weapons should increase effect of weapons, including sp on flametongue"."""
        if not proc or caster is None or self.exclusive_group != "shaman_imbue":
            return proc
        k = self._talent(caster, "imbue_potency")
        if not k:
            return proc

        def grow(d):
            d = dict(d)
            for key in self._IMBUE_KEYS:
                if isinstance(d.get(key), (int, float)) and not isinstance(d.get(key), bool):
                    d[key] = d[key] * (1.0 + k)
            if isinstance(d.get("apply_effect"), dict):
                d["apply_effect"] = grow(d["apply_effect"])
            return d
        return grow(proc)

    def _proc_with_heal_power(self, caster, proc):
        """A proc that heals for part of the CASTER's healing power carries it as a fixed bonus from the moment it's
        cast (heal_power_coef -> heal_bonus), since the carrier who fires it later isn't the one who cast it."""
        if not isinstance(proc, dict) or not proc.get("heal_power_coef") or caster is None:
            return proc
        out = dict(proc)
        out["heal_bonus"] = int(_heal_power(caster) * float(proc["heal_power_coef"])
                                * self._damage_multiplier(caster, "healing"))
        return out

    _PROC_WHEN = {
        "on_cast": "when you cast", "on_damage_cast": "when you deal damage",
        "on_weapon_swing": "on each weapon swing", "on_heal_cast": "when you heal",
        "on_damage_or_heal_cast": "when you deal damage or heal", "on_crit": "on a critical strike",
        "on_damage_taken": "when struck", "on_kill": "on a killing blow", "on_dodge": "on a dodge",
        "on_parry": "on a parry", "on_avoid": "when you avoid an attack", "on_block": "on a block",
    }

    def proc_summary(self, caster, proc=None):
        """THE NUMBERS BEHIND A PROC (Kyle, 3 Dec 2026: "we should always have numbers on these skills"): its chance,
        what sets it off, and what it does, sized the way it fires (world curve at the caster's level)."""
        # `proc` given: a talent's, which has no ability of its own (combat.proc_text.talent_lines, 23 Dec 2026)
        proc = proc if proc is not None else self._proc_with_imbue_potency(caster, self.active_proc)
        if not isinstance(proc, dict):
            return ""

        def power(heal=False):
            from combat.status_effects import proc_power
            return proc_power(caster, proc, heal=heal) if caster is not None else 0

        def names(ids, word="and"):
            from combat.abilities import get_class_abilities
            book = get_class_abilities(getattr(caster, "char_class", "")).abilities if caster is not None else {}
            out = [book[i].name if i in book else str(i).split("_", 1)[-1].replace("_", " ").title().replace(" Of ", " of ").replace(" The ", " the ") for i in ids]
            out = list(dict.fromkeys(out))
            return out[0] if len(out) == 1 else ", ".join(out[:-1]) + f" {word} " + out[-1]
        try:
            from combat.world_curve import world_scale
            ws = world_scale(getattr(caster, "level", 1) if caster is not None else 1)
        except Exception:                                      # noqa: BLE001
            ws = 1.0
        chance = proc.get("chance", 100)
        when = self._PROC_WHEN.get(proc.get("trigger"), "when it triggers")
        only = proc.get("ability_filter")
        if only and len(only) <= 8 and proc.get("trigger") in ("on_cast", "on_damage_cast", "on_heal_cast", "on_crit", "on_damage_or_heal_cast"):
            when = {"on_crit": "on a critical strike with ", "on_damage_cast": "when you deal damage with ",
                    "on_heal_cast": "when you heal with "}.get(proc["trigger"], "when you cast ") + names(only, "or")
        if proc.get("crit_only"):
            when = when.replace("when you heal", "when you critically heal").replace("when you deal damage", "when you strike critically")
        form = proc.get("require_form")
        if form:
            when += " in " + " or ".join(dict.fromkeys(str(f).replace("dire_bear", "bear").replace("_", " ").title() + " Form" for f in (form if isinstance(form, list) else [form])))
        if proc.get("require_mechsuit"):
            when += " in your Mechsuit"
        head = (f"{int(chance)}% chance {when}" if chance < 100 else when[0].upper() + when[1:])
        if proc.get("crit_chance_mult"):
            head += f" (x{proc['crit_chance_mult']:g} on a crit)"
        bits = []
        if proc.get("damage_flat"):
            school = (proc.get("school") or "").capitalize()
            bits.append(f"deals {int(round(proc['damage_flat'] * ws)) + int(power())} {school} damage".replace("  ", " "))
        if proc.get("heal_flat"):
            bits.append(f"heals you for {int(round(proc['heal_flat'] * ws)) + int(proc.get('heal_bonus') or 0) + int(power(heal=True))}")
        if proc.get("bonus_pct"):
            bits.append(f"adds {int(round(proc['bonus_pct'] * 100))}% of the hit as extra damage")
        if proc.get("extra_attack"):
            bits.append("you strike an extra time")
        gr = proc.get("grant_resource")
        if isinstance(gr, dict) and gr.get("amount"):
            what = str(gr.get("resource", "")).replace("_", " ").title()
            bits.append(f"restores {gr['amount']} {what[:-1] if gr['amount'] == 1 and what in ('Runes', 'Souls') else what}")
        if isinstance(gr, dict) and gr.get("pct_max"):
            bits.append(f"restores {round(gr['pct_max'] * 100, 1):g}% of your maximum {str(gr.get('resource', '')).replace('_', ' ').title()}")
        if proc.get("smart_heal_pct"):
            bits.append(f"heals the most wounded ally for {int(round(proc['smart_heal_pct']))}% of the amount")
        if proc.get("shield_pct"):
            sp = proc["shield_pct"]
            sp = sp if isinstance(sp, dict) else {"pct": sp}
            bits.append(f"gives a shield for {int(round(sp.get('pct', 0) * 100))}% of the amount"
                        + (f" for {sp['duration']} turns" if sp.get("duration") else ""))
        rc = proc.get("reset_cooldown")
        if rc:
            ids = rc if isinstance(rc, list) else [rc] if isinstance(rc, str) else rc.get("abilities") or [rc.get("ability")]
            turns = rc.get("turns") if isinstance(rc, dict) else None
            ids = [i for i in ids if i]
            if ids:
                bits.append(f"takes {turns} turn{'s' if turns != 1 else ''} off the cooldown of {names(ids)}" if turns
                            else f"resets the cooldown of {names(ids)}")
        if proc.get("cast_ability"):
            ca = proc["cast_ability"]
            bits.append(f"casts {names(ca if isinstance(ca, list) else [ca])} for free")
        if proc.get("leech_pct"):
            lp = proc["leech_pct"]
            pct = lp.get("pct", 0) if isinstance(lp, dict) else lp
            bits.append(f"heals you for {int(round(pct * 100))}% of the damage")
        for key, what, who in (("splash_heal", "healing", "allies"), ("splash_damage", "damage", "enemies")):
            sp = proc.get(key)
            if sp:
                sp = sp if isinstance(sp, dict) else {"pct": sp}
                most = sp.get("max_targets", 3)
                bits.append(f"splashes {int(round(sp.get('pct', 0) * 100))}% of the {what} to "
                            + (f"1 other {who[:-3] + 'y'}" if most == 1 else f"up to {most} other {who}"))
        if proc.get("smart_heal"):
            bits.append(f"heals the most wounded ally for {int(round(proc['smart_heal'] * ws))}")
        spec = proc.get("apply_effect")
        for e in ([] if not spec else spec if isinstance(spec, list) else [spec]):
            name = e.get("name") or "an effect"
            dur = e.get("duration")
            tail = f" for {dur} turn{'s' if dur != 1 else ''}" if dur else ""
            et = e.get("effect_type")
            if et in ("dot", "hot") and (e.get("potency") or e.get("heal_total")):
                if e.get("heal_total") or e.get("heal_power_coef"):
                    total = (e.get("heal_total") or 0) * ws
                    if caster is not None and e.get("heal_power_coef"):
                        total += _heal_power(caster) * e["heal_power_coef"]
                    each = int(total / max(1, dur or 1))
                else:
                    each = int(round(e["potency"] * ws))
                verb = "damage" if et == "dot" else "healing"
                school = (e.get("damage_school") or "").capitalize()
                txt = f"{name}: {each} {school + ' ' if et == 'dot' and school else ''}{verb} a turn{tail}"
                if (e.get("max_stacks") or 1) > 1:
                    txt += f", stacking up to {e['max_stacks']} times"
                bits.append(txt)
            elif e.get("stat_mods"):
                from combat.talent_words import feels
                whose = "that ally" if e.get("on_healed") else "the target" if e.get("on_target", True) and proc.get("trigger") not in ("on_damage_taken", "on_dodge", "on_parry", "on_avoid", "on_block") else "the attacker" if e.get("on_target", True) else "you"
                txt = f"{name}: {feels(e['stat_mods'], whose)}{tail}"
                if (e.get("max_stacks") or 1) > 1:
                    txt += f", stacking up to {e['max_stacks']} times"
                bits.append(txt)
            elif e.get("absorb_pct_max_health") or e.get("absorb"):
                much = (f"{round(e['absorb_pct_max_health'] * 100, 1):g}% of your maximum health" if e.get("absorb_pct_max_health")
                        else f"{int(e['absorb'])} damage")
                bits.append(f"{name}: absorbs {much}{tail}")
            elif e.get("is_stun"):
                bits.append(f"stuns the target{tail}")
            else:
                bits.append(f"applies {name}{tail}")
        if not bits:
            return ""
        out = head + ": " + "; ".join(bits)
        if proc.get("icd"):
            out += " (once a turn at most)" if proc["icd"] == 1 else f" (at most once every {proc['icd']} turns)"
        return out + "."

    def proc_heal_each(self, caster):
        """What one firing of this ability's heal_flat proc heals for, for the tooltip."""
        proc = self._proc_with_heal_power(caster, self.active_proc) or {}
        base = proc.get("heal_flat") or 0
        try:
            from combat.world_curve import world_scale
            base = int(round(base * world_scale(getattr(caster, "level", 1))))
        except Exception:                                      # noqa: BLE001
            pass
        return base + int(proc.get("heal_bonus") or 0)

    def _ticked(self, caster):
        """(turns, base total) for a DoT or HoT as THIS caster casts it: a talent that lengthens it adds ticks of the
        same size, so the base total grows with the turns (the cast does the same)."""
        base = self.duration or 1
        turns = self.talented_duration(caster) if caster is not None else base
        return turns, int(self.effect_value / max(1, base)) * turns if turns != base else self.effect_value

    def talented_duration(self, caster):
        """Effect duration in turns after talent extensions.

        Completes the talented_cost/talented_cooldown pair. Authored as
        ability_<id>_duration and never read until now, so a talent extending
        a buff - Tinker's Fuel Injection on Mechsuit Form - did nothing.
        Positive values EXTEND, matching how those talents are worded
        ("increases the duration of X by N").

        An ability with NO duration stays at 0. The floor used to be an
        unconditional max(1, ...), which handed a phantom 1-turn duration to
        every instant ability in the game - Wrath, Shred and Swiftmend all
        reported "1 turn" where they have no duration at all. Only an
        ability that genuinely has a duration keeps a minimum of 1.
        """
        if not self.duration:
            return 0
        bonus = self._talent(caster, f"ability_{self.ability_id}_duration")
        return max(1, int(round(self.duration + bonus)))

    def talented_cooldown(self, caster):
        """Cooldown in turns after talent reductions.

        An ability that HAS a cooldown keeps at least 1 turn of it. The old
        floor was 0, which let stacked talents delete a cooldown outright and
        turn the ability into a spammable one - tools/check_talent_balance.py
        found eight abilities doing exactly that at max talents (Warrior's
        Rend via Intensify Rage, Paladin's Judgement, Hunter's Arcane Shot and
        Multi-Shot, Rogue's Backstab and Eviscerate, Priest's Heal, Shaman's
        Earth Shock). Several were -1/rank over 3 ranks against a 2-turn base,
        so they went negative before the clamp.

        Flooring here rather than in each talent's data keeps the guarantee
        global: no future talent can reduce a cooldown past this, and the
        reduction stays worth taking (2 -> 1 is still a doubled cast rate).
        Abilities with no cooldown to begin with stay at 0.
        """
        if not self.cooldown:
            return 0
        reduction = self._talent(caster, f"ability_{self.ability_id}_cooldown")
        cd = self.cooldown - reduction
        # ability_<id>_cooldown_pct is the percentage companion to the flat
        # key, and was authored by seven talents without ever being read.
        # Applied after the flat reduction, same order as talented_cost.
        pct = min(0.90, max(-0.90, self._talent(
            caster, f"ability_{self.ability_id}_cooldown_pct")))
        cd *= (1.0 - pct)
        return max(1, int(round(cd)))

    #: Real WoW-classic-style: a critical strike deals double damage.
    CRIT_DAMAGE_MULTIPLIER = 2.0

    def _roll_crit(self, caster, target, school):
        """Roll whether this hit crits. Returns (is_crit, multiplier) -
        multiplier is CRIT_DAMAGE_MULTIPLIER on a crit, 1.0 otherwise, so
        callers can just do `base_damage * multiplier` without an if/else.

        school is "physical" or "spell" - selects crit_chance_physical vs
        crit_chance_spell on the attacker. Casters/monsters without a crit
        stat (e.g. Monster) are treated as having 0% crit chance, same
        convention as hit_chance_physical's fallback elsewhere in this
        file - existing monster damage doesn't suddenly start critting
        just because this system now exists.

        Defender-side crit avoidance (Shield Specialization: "reduces the
        chance you'll be critically hit by melee attacks by 6%") is read
        from target.get_talent_effect("crit_taken_reduction") if present,
        and subtracted from the attacker's roll chance before rolling -
        mirrors how Character.take_damage's block roll already lets
        defender-side talents subtract from an attacker-favorable stat.
        Characters/Pets have get_talent_effect; Monsters don't, so
        getattr(...) defaults to 0 reduction for them same as everywhere
        else defender-side talent lookups happen in this file.
        """
        import random

        # Guaranteed-crit consumption (Fingers of Frost-style: "your next
        # spell is a guaranteed critical strike"). Checked BEFORE the
        # normal chance roll and consumes the granting effect on use,
        # same one-shot pattern as execute_threshold_pct's bypass check
        # in use() above - a guaranteed-crit proc is a single spent
        # charge, not a permanent 100% crit chance. Only consumed on a
        # REAL roll (this method being called at all means a real
        # hit/heal is resolving), so a guaranteed-crit buff sitting
        # unused when combat ends simply expires normally via its own
        # duration instead of being silently eaten by an unrelated roll.
        if hasattr(caster, "_effects"):
            guaranteed_effect = next(
                (e for e in caster._effects()
                 if getattr(e, "proc", None) and e.proc.get("guarantee_next_crit")),
                None,
            )
            if guaranteed_effect is not None:
                caster.active_effects = [e for e in caster._effects() if e is not guaranteed_effect]
                return True, self.CRIT_DAMAGE_MULTIPLIER

        if getattr(caster, "stars", None) and _laws.has(caster, "heal_no_crit" if school == "healing" else "no_crit"):
            return False, 1.0
        key = "crit_chance_physical" if school == "physical" else "crit_chance_spell"
        crit_chance = getattr(caster, key, 0.0) or 0.0

        # Per-ability crit bonus from talents ("Increases the critical strike
        # chance of X by N%"). Authored as ability_<id>_crit but never read,
        # so any talent using it did nothing. Stored as percentage points, the
        # same unit as crit_chance_physical/_spell above.
        crit_chance += self._talent(caster, f"ability_{self.ability_id}_crit")
        if (getattr(self, "_empower_active", None) or {}).get("crit"):
            crit_chance += 100.0

        if getattr(caster, "char_class", None) == "Legionnaire" and school != "healing":
            from combat import force as _force
            crit_chance += _force.crit_bonus(caster, self, target)

        weaver = getattr(caster, "char_class", None) == "Tideweaver" and school != "healing"
        if weaver:
            from combat import tide as _tide
            crit_chance += _tide.crit_bonus(caster, self)

        crit_taken_reduction = 0.0
        if hasattr(target, "get_talent_effect"):
            crit_taken_reduction = target.get_talent_effect("crit_taken_reduction", 0.0) or 0.0
        crit_chance = max(0.0, crit_chance - crit_taken_reduction)

        # always_crits: "an attack that always critically strikes" (Esteban Ruiz).
        # crits_if_target_has: a certain crit on a target carrying that effect - Lava Burst on a target burning with
        # Flame Shock (Kyle, 30 Nov 2026: "we need to fix lava burst to be proper").
        _needs = getattr(self, "crits_if_target_has", None)
        _primed = bool(_needs) and target is not None and hasattr(target, "has_status_effect") and any(
            target.has_status_effect(e) for e in ([_needs] if isinstance(_needs, str) else _needs))
        is_crit = getattr(self, "always_crits", False) or _primed or random.uniform(0, 100) < crit_chance
        if not is_crit:
            return False, 1.0
        if weaver:
            _tide.note_crit(caster, target)
        if school == "healing":
            # A HEAL CRITS FOR 1.5x, as Classic's do (the healing formula, combat/heal_formula.py). Damage keeps 2.0x and
            # its crit-damage talents; on a heal those stacked outside the +25% spec cap (a Restoration Shaman's
            # Healing Wave crit for 1.9x a normal one).
            from combat import heal_formula as _hf
            from combat import ability_scaling as _as
            if _as.USE_HEAL_FORMULA and _hf.enabled():
                return True, _hf.HEAL_CRIT_MULTIPLIER
        return True, self.CRIT_DAMAGE_MULTIPLIER + self._crit_damage_bonus(caster, school)

    def _school_damage_bonus(self, caster):
        """School-specific spell damage, e.g. nature_spell_damage.

        Seven talents word their bonus by school rather than globally
        ("increases your Nature spell damage by 4%") and the keys were read by
        nothing. Both <school>_spell_damage and <school>_damage_pct are
        accepted, and so are COMBINED keys like nature_fire_spell_damage,
        which match if the ability's real school is any named component.
        Resolved against the school the ability actually deals this cast, so
        Runemaster's live attunement cycle is respected.
        """
        # An ability's damage_school may be a LIST of schools - Sun Cleric's
        # Radiant Flame and Hammer of Kings are ["holy", "fire"]. Bailing out
        # on those meant a combined-school ability could never receive ANY
        # school damage bonus, not even a combined key naming both of its own
        # schools. Each component is considered instead, which is the same
        # any-component rule the combined KEYS already use below.
        real = self._resolve_damage_school(caster)
        schools = ([real] if isinstance(real, str)
                   else [s for s in (real or []) if isinstance(s, str)])
        if not schools:
            return 0.0
        bonus = 0.0
        for real in schools:
            bonus += (self._talent(caster, f"{real}_spell_damage")
                      + self._talent(caster, f"{real}_damage_pct"))
        effects = (caster.get_talent_effects()
                   if hasattr(caster, "get_talent_effects") else {}) or {}
        for key, val in effects.items():
            if not isinstance(key, str) or not isinstance(val, (int, float)):
                continue
            for suffix in ("_spell_damage", "_damage_pct"):
                if key.endswith(suffix):
                    parts = key[:-len(suffix)].split("_")
                    # Only COMBINED keys here; the single-school case is
                    # already counted above and must not be double-added.
                    # Matched against any of the ability's own schools, so a
                    # combined-school ability is covered too.
                    if len(parts) > 1 and any(s in parts for s in schools):
                        bonus += val
                    break
        return bonus

    def _conditional_healing_bonus(self, caster):
        """Healing bonuses conditional on the caster's own mana.

        low_mana_healing_pct and high_mana_healing_pct are the "desperate" and
        "well-supplied" halves of a real healer mechanic, authored by eight
        homebrew talents and read by nothing. The threshold reuses
        low_health_threshold_pct's default of 35% so it matches every other
        conditional in this engine rather than inventing a second number.

        low_health_healing_pct is deliberately NOT handled here: it keys off
        the RECIPIENT's health, and _damage_multiplier has no recipient. It
        stays dead until the heal path threads a target through, and the audit
        keeps flagging it rather than it being quietly dropped.
        """
        # NOTE the naming trap: on Character, `mana` is the MAXIMUM and
        # `current_mana` is the live pool - exactly like `health` vs
        # `current_health`. Reading "max_mana" (which does not exist) or
        # treating `mana` as current both silently yield a wrong fraction;
        # the first attempt at this used getattr(caster, "max_mana", 0) and
        # the whole feature was dead because that default is 0.
        max_mana = getattr(caster, "mana", 0) or 0
        if not max_mana:
            return 0.0
        frac = (getattr(caster, "current_mana", 0) or 0) / max_mana
        threshold = 0.35
        if hasattr(caster, "get_talent_effect"):
            threshold = caster.get_talent_effect("low_health_threshold_pct", 0.35) or 0.35
        if frac <= threshold:
            return self._talent(caster, "low_mana_healing_pct")
        if frac >= 1.0 - threshold:
            return self._talent(caster, "high_mana_healing_pct")
        return 0.0

    def _crit_damage_bonus(self, caster, school):
        """Extra crit multiplier from talents, added to CRIT_DAMAGE_MULTIPLIER.

        "Increases the critical strike DAMAGE of your spells by 30%" is a
        different mechanic from increasing crit chance, and eleven talents
        across Cultist, Runemaster, Starcaller and Mage were authored for it
        under crit_damage_spell, crit_damage_physical, crit_damage_pct,
        <school>_crit_damage_pct and ability_<id>_crit_damage. None of those
        keys were read by anything, so every one of those talents did nothing.

        All are FRACTIONS of the base hit (0.30 = crits hit for 2.3x instead
        of 2.0x), which is how the data already authors them, and they stack
        additively with each other the same way every other talent bonus in
        this engine does.
        """
        bonus = self._talent(caster, "crit_damage_pct")
        if hasattr(caster, "get_status_stat_mod"):
            bonus += caster.get_status_stat_mod("um_crit_damage") or 0.0      # Keen Edge (the Unmapped)
        bonus += self._talent(
            caster, "crit_damage_physical" if school == "physical" else "crit_damage_spell")
        bonus += self._talent(caster, f"ability_{self.ability_id}_crit_damage")
        # Per-school flavour (fire_crit_damage_pct and friends), resolved
        # against the school this ability actually deals this cast.
        real_school = self._resolve_damage_school(caster)
        if isinstance(real_school, str):
            bonus += self._talent(caster, f"{real_school}_crit_damage_pct")
        return bonus

    def is_basic_attack(self, caster):
        """Is this cast the caster's own white swing rather than a special?

        "<class_prefix>_attack" is the real convention - extra_attack and
        the ON_WEAPON_SWING imbue procs already relied on it, written out
        inline in both places. It is the line between a swing and a special
        for the dual-wield rule too (see
        Character.get_weapon_damage_roll's offhand_hit_chance), so it is
        one method now rather than the same string comparison typed three
        times, which is how the three would eventually disagree.
        """
        char_class = getattr(caster, "char_class", None)
        if not char_class:
            return False
        return self.ability_id == f"{_class_file_prefix(char_class)}_attack"

    def _resolve_damage_school(self, caster):
        """Real school this ability deals THIS cast, resolving
        DamageSchool.ATTUNEMENT (Runemaster's live Frost/Fire/Arcane
        cycle - see StatusEffectMixin._tick_attunement) to whatever the
        caster is actually attuned to right now. Every other
        self.damage_school value (a fixed school, a combined-school
        list/tuple, or None) passes through unchanged - this is purely
        the attunement substitution point, not a general damage_school
        accessor, which is why every take_damage call site still reads
        `self.damage_school` directly for everything except going through
        here first when attunement matters.

        Falls back to "arcane" if the caster has no live
        current_attunement yet (matches DamageSchool.ATTUNEMENT's
        documented fallback - see its docstring).
        """
        # RUNES DECIDE IT NOW (3 Dec 2026, replacing the timed Frost/Fire/Arcane cycle): a rune spender deals the
        # element of the runes it ate, an "attunement" builder the element of the rune it made (combat/rune_elements)
        cast_el = getattr(self, "_cast_rune_school", None)
        if cast_el and (self.resource_type == ResourceType.RUNES or self.damage_school == DamageSchool.ATTUNEMENT):
            return cast_el
        if self.damage_school != DamageSchool.ATTUNEMENT:
            return self.damage_school
        from combat.rune_elements import own_element
        held = list(getattr(caster, "rune_elements", None) or [])
        return own_element(caster) or (held[-1] if held else None) or DamageSchool.ARCANE

    @staticmethod
    def _anticipated_school(engine):
        """The magic school the living enemies' kits lean on most, or None if they have none."""
        if engine is None:
            return None
        from collections import Counter
        from combat.status_effects import DamageSchool
        count = Counter()
        for foe in engine.living_enemies():
            for a in getattr(foe, "abilities", None) or []:
                school = getattr(a, "school", None)
                if school in DamageSchool.ALL_SCHOOLS and getattr(a, "kind", "") in ("damage", "dot"):
                    count[school] += 1
        return count.most_common(1)[0][0] if count else None

    def _run_immediate(self, caster, target, party):
        """Act on state that already exists. Returns a log line, or None.

        These five abilities apply nothing - they rearrange. Run INSTEAD of
        building a StatusEffect, so an ability that is purely an action
        does not also leave an empty buff sitting on the caster.

        repeat_last re-runs the caster's previous DELIBERATE ability for
        free. It reads _last_ability_id, which note_ability_used already
        maintains for the event-stacking triggers and which deliberately
        ignores proc-fired casts - so "repeats Haruto's LAST ability" means
        the last one he chose, not whatever a proc happened to fire.

        The recursion guard matters: a repeat that re-ran itself would loop
        forever, and both of these are abilities the caster can use twice.
        """
        spec = self.immediate or {}
        action = spec.get("action")
        if action == "extend_buffs":
            turns = spec.get("turns", 2)
            recipients = self._recipients(caster, target if target is not None
                                          else party)
            total = sum(r.extend_buffs(turns) for r in recipients
                        if hasattr(r, "extend_buffs"))
            if not total:
                return f"{caster.name} uses {self.name}, but nothing is running."
            return (f"{caster.name} uses {self.name}, extending {total} effect"
                    f"{'s' if total != 1 else ''} by {turns} turns!")
        if action == "even_out":
            # SHARED OUT EVENLY (Wave 4, Elie): every living ally ends at the party's average share of
            # health, then everyone gets `bonus` percent of their maximum on top.
            living = [m for m in (getattr(party, "members", party) or []) if m is not None and m.is_alive()]
            if not living:
                return f"{caster.name} uses {self.name}, but nobody is standing."
            share = sum(m.current_health for m in living) / max(1, sum(m.health for m in living))
            bonus = float(spec.get("bonus", 0)) / 100.0
            for m in living:
                m.current_health = max(1, min(m.health, int(m.health * (share + bonus))))
            return f"{caster.name} uses {self.name}: the party's health is shared out evenly."
        if action == "rewind":
            everyone = self._recipients(caster, target if target is not None else party)
            turns = int(spec.get("turns", 2))
            if self.target_type == "party":
                # THE WHOLE PARTY AT ONCE (Wave 4, Minh's Sworn skill).
                gained = sum(m.rewind(turns, bool(spec.get("resource"))) for m in everyone
                             if hasattr(m, "rewind") and m.is_alive())
                if not gained:
                    return f"{caster.name} uses {self.name}, but nobody was better off {turns} turns ago."
                return f"{caster.name} uses {self.name}: the party is as it was {turns} turns ago (+{gained} health)."
            who = everyone[0]
            gained = who.rewind(turns, bool(spec.get("resource"))) if hasattr(who, "rewind") else 0
            if not gained:
                return f"{caster.name} uses {self.name}, but {who.name} was no better off {turns} turns ago."
            return f"{caster.name} uses {self.name}: {who.name} is as they were {turns} turns ago (+{gained} health)."
        if action == "blood_heal":
            spent = min(int(caster.health * float(spec.get("cost_pct", 25)) / 100.0), max(0, int(caster.current_health) - 1))
            others = [m for m in (getattr(party, 'members', party) or []) if m is not None and m is not caster and m.is_alive()]
            if spent <= 0 or not others:
                return f"{caster.name} uses {self.name}, but there is nobody to give it to."
            caster.current_health -= spent
            each = spent * float(spec.get("mult", 2)) / len(others)
            for m in others:
                m.heal(each)
            return f"{caster.name} spends {spent} health with {self.name}: {int(each)} to each of the others."
        if action == "hot_to_damage":
            from combat.status_effects import EffectType
            foes = self._hostile_recipients(target)
            for ally in [m for m in (getattr(party, 'members', party) or [caster]) if m is not None]:
                for e in list(ally._effects()):
                    if e.effect_type == EffectType.HOT and e.source_name == caster.name and foes:
                        left = int(e.tick_potency() * max(1, e.duration))
                        ally._discard_effect(e)
                        dealt = foes[0].take_damage(left, "nature", attacker_level=getattr(caster, "level", None),
                                                    attacker=caster)
                        self._last_threat_events = [(foes[0], dealt, True)]
                        return (f"{caster.name} ends {e.name} on {ally.name} with {self.name}: "
                                f"{dealt} nature damage to {foes[0].name}!")
            return f"{caster.name} uses {self.name}, but has no healing running to turn."
        if action == "restore_expired":
            turns = spec.get("turns", 3)
            total = 0
            for ally in self._recipients(caster, target if target is not None else party):
                if hasattr(ally, "restore_expired_buffs"):
                    total += ally.restore_expired_buffs(turns)
            if not total:
                return f"{caster.name} uses {self.name}, but nothing has lapsed."
            return f"{caster.name} uses {self.name}, bringing back {total} effect{'s' if total != 1 else ''}!"
        if action == "steal_buff":
            victims = self._hostile_recipients(target)
            for v in victims:
                name = caster.steal_buff_from(v, spec.get("turns"))
                if name:
                    return (f"{caster.name} copies {name} from {v.name} "
                            f"with {self.name}!")
            return f"{caster.name} finds nothing worth copying."
        if action == "swap_state":
            allies = self._recipients(caster, target)
            other = next((a for a in allies if a is not caster), None)
            if other is None:
                return f"{caster.name} has nobody to trade with."
            buffs, cds = caster.swap_state_with(other)
            return (f"{caster.name} trades places with {other.name}: "
                    f"{buffs} effect(s) across, {cds} cooldown(s) taken on!")
        if action == "repeat_last":
            last_id = getattr(caster, "_last_ability_id", None)
            book = getattr(caster, "ability_book", None)
            if not last_id or book is None:
                return f"{caster.name} has nothing to repeat."
            if last_id == self.ability_id:
                return f"{caster.name} cannot repeat {self.name} with itself."
            twin = next((a for a in book.get_all_abilities()
                         if a.ability_id == last_id), None)
            if twin is None:
                return f"{caster.name} has nothing to repeat."
            was = twin.turns_remaining
            twin.turns_remaining = 0
            try:
                ok, msg = twin.use(caster, target, party=party,
                                   in_combat=True, free=True)
            finally:
                # The repeat is free, but it must not CLEAR a cooldown the
                # ability was already on - that would make this a reset as
                # well as a recast.
                twin.turns_remaining = max(twin.turns_remaining, was)
            return f"{caster.name} repeats it: {msg}" if ok else \
                   f"{caster.name} cannot repeat {twin.name}."
        return None

    #: Spread either side of a spell's or heal's listed value, WoW-style.
    #: Kyle, 8 Nov 2026: "Wow style has spell variance....."
    #:
    #: He is right and this engine had none. Measured before adding it:
    #: Fireball dealt exactly 154 ten casts running, Heal exactly 200, and
    #: the ONLY spread on either was a crit. Weapon damage has always
    #: rolled (character.py:1757, randint(weapon_damage_min, max)), so
    #: physical attacks varied and nothing else did.
    #:
    #: Kyle's call, 8 Nov 2026: "Do a default +/- 9% for heals and damage
    #: spells". Real Classic ranges vary per spell - Fireball 596-757 is
    #: about +/-12%, Frostbolt 515-555 only +/-3.7% - so this is the house
    #: default and any ability can override it with its own `variance`.
    #: Applied to SPELLS AND HEALS ONLY: a physical hit already
    #: gets its spread from the weapon roll, and rolling again on top would
    #: compound two ranges into one much wider than either.
    SPELL_VARIANCE = 0.09

    #: Cryobolt / Cryolance: the share of a converted Frostbolt's or Ice Lance's damage that heals the neediest ally
    #: 0.30 until the healing formula's every-healer pass (16 Nov 2026): it put the Cryotherapist at 1.5x the 75% of a
    #: dedicated healer it's held to (tools/sim_heal_parity.HYBRID_HEALERS), with the healers' heals sized down
    CRYO_HEAL_SHARE = 0.18
    # 28 Nov 2026, the healer pass: a Cryotherapist's Frostbolt is small at 10 and a healer's heals aren't, so the share
    # starts at half and settles to about a fifth by 20; measured to Kyle's "around 75%" of a healer at 10, 20, 40 and 60.
    CRYO_HEAL_SHARE_LOW = 0.50

    #: The ability types whose amount is rolled by _roll_variance. Physical "damage" rolls on
    #: the weapon's own min-max instead, and a DoT/HoT ticks for a fixed amount.
    ROLLED_EFFECT_TYPES = ("spell_damage", "heal")

    def roll_range(self, amount):
        """(low, high) that _roll_variance can return for `amount` - for the tooltip.

        Kyle, 10 Nov: "range for spells (+/- 9% of base) can we show this?" From the same
        spread the roll uses, an ability's own `variance` included, so the two cannot disagree.
        """
        spread = (self.variance if isinstance(self.variance, (int, float))
                  else self.SPELL_VARIANCE)
        if amount <= 0 or not spread:
            return int(amount), int(amount)
        return max(1, int(amount * (1.0 - spread))), max(1, int(amount * (1.0 + spread)))

    def _range_text(self, amount):
        low, high = self.roll_range(amount)
        return f"{low} to {high}" if low != high else f"{low}"

    def _rune_echo(self, caster, target, base_damage, school, hit_lines):
        """THE ECHO (a Capstone rune, world/runes.py). Kyle, 14 Nov 2026: "You deal 25% less damage
        but crits will cast the same spell a second time. This spell can not critically hit.
        (Obviously doesn't work with dots)." A direct hit that crits lands again at its plain,
        uncritted size, against the same target and the same school. Only direct hits call this,
        so DoT ticks never echo."""
        from world.runes import echo as _echo
        if not _echo(caster) or not getattr(target, "is_alive", lambda: True)():
            return 0
        dealt = target.take_damage(max(1, int(base_damage)), school,
                                   attacker_level=getattr(caster, "level", None), attacker=caster)
        if dealt:
            hit_lines.append(f"echo {dealt} to {target.name}" + _landed_note(target))
            self._last_threat_events.append((target, dealt, True))
        return dealt

    @staticmethod
    def _echo_text(hit_lines):
        echoes = [h for h in hit_lines if h.startswith("echo ")]
        return (" Echo: " + ", ".join(h[5:] for h in echoes) + ".") if echoes else ""

    def _roll_variance(self, amount, caster, heal=False):
        """Spread a spell or heal around its listed value.

        Honours two caster-side flags, which is what makes
        "always deals its maximum" and "deals exactly their average"
        expressible at all - before this there was no variance for either
        to act on:

            variance_mode "max"      roll the top of the range
            variance_mode "average"  no roll, the midpoint exactly
        """
        if amount <= 0:
            return amount
        mode = ""
        if hasattr(caster, "_effects"):
            for effect in caster._effects():
                mode = getattr(effect, "variance_mode", "") or mode
        if mode == "average":
            return int(amount)
        if mode == "max":
            top = (self.variance if isinstance(self.variance, (int, float))
                   else self.SPELL_VARIANCE)
            return int(amount * (1.0 + top))
        import random as _random
        if not heal:
            # THE GAMBLER (a roulette Capstone, world/runes.py) replaces the usual spread on damage
            from world.runes import capstone as _cap, gamble as _gamble
            if (_cap(caster) or {}).get("kind") == "gamble":
                return _gamble(caster, int(amount))
        spread = (self.variance if isinstance(self.variance, (int, float))
                  else self.SPELL_VARIANCE)
        return max(1, int(amount * _random.uniform(1.0 - spread, 1.0 + spread)))

    def _resolve_dynamic_resist(self, target):
        """Resistance stat_mods chosen from THIS target's own resistances.

        Returns a dict to merge into the debuff's stat_mods.

        Reads get_resistance per school, which is the single place a real
        resistance value lives for both Characters and Monsters - including
        anything already debuffed onto the target, so two casts of Marta's
        do not both pick the same school if the first one changed which is
        lowest.

        Modes:
          highest_to_zero   strip the target's best defence entirely
          lowest_by         widen the hole it already has, by `amount`
          flatten_to_lowest bring every school DOWN to its weakest, which
                            is what "damage dealt as whichever school it
                            resists least" amounts to arithmetically - the
                            attacker stops caring which school they use.

        Never RAISES a resistance: every value produced is zero or negative,
        so a dynamic debuff cannot accidentally armour the thing it is cast
        on if a target's resistances are already negative (a vulnerability).
        """
        spec = self.dynamic_resist or {}
        mode = spec.get("mode")
        amount = spec.get("amount", 0)
        getter = getattr(target, "get_resistance", None)
        if getter is None or not mode:
            return {}
        current = {}
        for school in DamageSchool.ALL_SCHOOLS:
            try:
                current[school] = getter(school)
            except Exception:
                continue
        if not current:
            return {}
        if mode == "highest_to_zero":
            school = max(current, key=lambda s: current[s])
            value = current[school]
            return {f"{school}_resistance": -value} if value > 0 else {}
        if mode == "lowest_by":
            school = min(current, key=lambda s: current[s])
            return {f"{school}_resistance": -abs(amount)}
        if mode == "flatten_to_lowest":
            floor = min(current.values())
            out = {}
            for school, value in current.items():
                if value > floor:
                    out[f"{school}_resistance"] = -(value - floor)
            return out
        return {}

    def _stat_mod_scalar(self):
        """How much of this ability's authored stat_mods to actually apply.

        effect_value is a PERCENTAGE of the authored mods, so 100 means "as
        written" - that is what the nine original classes use (74 of their
        buff/debuff ranks are exactly 100, the rest scale a buff up by rank:
        33, 56, 78, 100).

        BUT effect_value 0 CANNOT MEAN "APPLY NOTHING". 113 buff and debuff
        abilities across Bloodmage, Ranger, Guardian, Felsworn, Reaper, Witch
        Hunter and Necromancer shipped with non-empty stat_mods and
        effect_value 0 in every rank, so every one of them multiplied its own
        mods by zero and did nothing at all. Guardian's Brace authored
        {"block": 25.0} and applied {"block": 0} - block chance never moved.
        Bloodmage's Blood Pact authored 15 dodge and 5 parry and granted
        neither.

        The cause is in the generators, not here: their `one()` helper is
        documented "single-rank table, for cooldowns and stances that do not
        scale" and defaults effect_value to 0. For an ability whose entire
        effect IS its stat_mods, that reads as "no damage number", which is
        true and also happens to zero the mods.

        Fixed here rather than only in the generators because six of the
        affected classes' data has no generator at all, and because an
        ability that carries mods and applies none of them is never what
        anyone meant - there is no ability in the game for which "apply 0% of
        my own stat_mods" is the intent. A zero scalar with mods present is
        read as "as written".
        """
        if self.effect_value or not (self.stat_mods or {}):
            return (self.effect_value or 0) / 100.0
        return 1.0

    def _consume_target_stacks(self, caster, target):
        """Eat consumes_target_stacks_of off the target(s); return the bonus.

        Returns a fraction to add to this ability's damage/healing
        multiplier - damage_per_stack_pct times the number of stacks
        actually removed, summed across every enemy the cast touches
        ("consuming Scattered Stars from enemies", for an AoE).

        Returns 0.0 and removes nothing when the ability has no consume
        configured, which is every ability but a handful, or when no target
        is carrying the effect. A cast with nothing to consume is NOT
        refunded - see the field's docstring in __init__.
        """
        wanted = self.consumes_target_stacks_of or self.scales_with_target_stacks_of
        if not wanted:
            return 0.0
        # Consuming removes the effect; scaling reads it and leaves it alone.
        # Tinker's Drone Striker is the read-only case - CoA: "Firepot Drone
        # and Scrap Shot now deal 2% increased damage for each stack of
        # Napalm on the enemy" - where eating the stacks would break the very
        # debuff the rotation is built on maintaining.
        destructive = bool(self.consumes_target_stacks_of)
        victims = target if isinstance(target, list) else [target]
        counted = 0
        for victim in victims:
            if victim is None or not hasattr(victim, "_effects"):
                continue
            for effect in list(victim._effects()):
                if effect.effect_id != wanted:
                    continue
                counted += max(1, getattr(effect, "stacks", 1))
                if destructive:
                    victim._effects().remove(effect)
                    if hasattr(victim, "_on_status_effects_changed"):
                        victim._on_status_effects_changed()
                break
        # Only a consume reports stacks for the cooldown payload; a read-only
        # scale must not also refund cooldown off stacks it did not spend.
        self._last_stacks_consumed = counted if destructive else 0
        from combat.class_riders import star_worth
        return counted * self.damage_per_stack_pct * star_worth(self, caster)

    def _damage_multiplier(self, caster, school, recipient=None):
        """Combined talent multiplier for this ability in a given school.

        school is "physical", "spell" or "healing" - selects which global
        key stacks alongside the per-ability one.

        Includes _stack_bonus, the payout from any target-side stacks this
        cast consumed (see _consume_target_stacks). It is computed once per
        _apply_effect and read here, so it applies to every recipient of an
        AoE without being charged more than once.
        """
        per_ability = self._talent(caster, f"ability_{self.ability_id}_damage")
        per_ability += getattr(self, "_stack_bonus", 0.0)
        per_ability += float((getattr(self, "_empower_active", None) or {}).get("damage_pct", 0) or 0)
        if school == "healing":
            # A heal's per-ability talent key reads more naturally as
            # ability_<id>_healing, and 18 talents across Cultist,
            # Venomancer, Starcaller and Stormbringer were authored that way
            # - but only _damage was ever looked up, so every one of them
            # silently did nothing. Both are accepted now: _healing is the
            # name that belongs on a heal, _damage keeps working for anything
            # already using it.
            per_ability += self._talent(caster, f"ability_{self.ability_id}_healing")
            global_key = self._talent(caster, "healing_done")
            global_key += self._conditional_healing_bonus(caster)
            # low_health_healing_pct: "your heals are N% stronger on targets
            # below X% health" - four homebrew talents, previously dead
            # because this method had no idea who was being healed. The heal
            # call sites now pass the recipient. Falls back to no bonus when
            # the recipient is unknown (a smart heal has not picked one yet).
            if recipient is not None:
                bonus = self._talent(caster, "low_health_healing_pct")
                if bonus:
                    max_hp = getattr(recipient, "health", 0) or 0
                    cur_hp = getattr(recipient, "current_health", None)
                    if max_hp and cur_hp is not None:
                        threshold = 0.35
                        if hasattr(caster, "get_talent_effect"):
                            threshold = caster.get_talent_effect(
                                "low_health_threshold_pct", 0.35) or 0.35
                        if cur_hp / max_hp <= threshold:
                            global_key += bonus
        elif school == "spell":
            global_key = (self._talent(caster, "spell_damage")
                          + self._talent(caster, "all_damage")
                          + self._school_damage_bonus(caster))
        else:
            global_key = (self._talent(caster, "physical_damage")
                          + self._talent(caster, "all_damage"))

        # Damage-type multipliers, independent of school: an AoE bonus and the
        # per-type DoT bonuses (bleed_dot_damage, poison_dot_damage,
        # nature_dot_damage, aoe_damage). Five talents were authored on these
        # and none were read.
        if school != "healing":
            # low_health_damage_pct: "your damage is N% higher against
            # enemies below X% health" - the offensive mirror of
            # low_health_healing_pct above, added 6 Nov 2026.
            #
            # THIS IS THE MOST-WANTED MISSING CONDITIONAL IN THE WHOLE CoA
            # DATA SET: 48 talents across 18 of the 21 classes are worded
            # exactly this way (reaper 7, bloodmage 6, witch_hunter 5,
            # barbarian 4, ranger 4, ...). Without it every one of them has
            # to be repriced as a flat scalar, which is precisely what this
            # rebuild exists to stop doing. execute_threshold_pct already
            # gates whether an ABILITY may be used on a wounded target
            # (Slaughter, Execute); this is the damage side of the same
            # idea, and it keys off the TARGET, not the caster.
            #
            # Shares low_health_threshold_pct with every other conditional
            # in this engine (default 35%) rather than inventing a second
            # number. Note that key SUMS across talents - two at 0.35 give
            # "below 70%" - so a tree should carry at most one.
            #
            # In AoE this is approximate: the multiplier is computed once
            # per cast, so the bonus applies to the whole swing based on the
            # primary target. The healing path has the same shape, and
            # threading it per-recipient would mean recomputing the
            # multiplier inside every recipient loop in this file.
            if recipient is not None:
                bonus = self._talent(caster, "low_health_damage_pct")
                if bonus:
                    max_hp = getattr(recipient, "health", 0) or 0
                    cur_hp = getattr(recipient, "current_health", None)
                    if max_hp and cur_hp is not None:
                        threshold = 0.35
                        if hasattr(caster, "get_talent_effect"):
                            threshold = caster.get_talent_effect(
                                "low_health_threshold_pct", 0.35) or 0.35
                        if cur_hp / max_hp <= threshold:
                            global_key += bonus
            # Recruit mechanics that live on an effect rather than a talent key: a mark the
            # caster left on this target, a grudge against whoever has hurt the party, and
            # a charge built by waiting. See the StatusEffect attributes.
            for held in (getattr(caster, "active_effects", None) or []):
                global_key += (getattr(held, "charge", 0) or 0) / 100.0
                grudge = getattr(held, "bonus_vs_debuffers_pct", 0) or 0
                if grudge and recipient is not None:
                    from combat.status_effects import EffectType
                    name = getattr(recipient, "name", None)
                    if any(e.source_name == name and e.effect_type in (EffectType.DEBUFF, EffectType.DOT)
                           for ally in (getattr(held, "watch_party", None) or [])
                           for e in (getattr(ally, "active_effects", None) or [])):
                        global_key += grudge / 100.0
            if recipient is not None:
                for mark in (getattr(recipient, "active_effects", None) or []):
                    if getattr(mark, "marked_pct", 0) and getattr(mark, "marked_by", "") == getattr(caster, "name", None):
                        global_key += mark.marked_pct / 100.0
            # <type>_damage_pct: more damage to one kind of creature (Rosa Hunter's year of
            # hunting pigs: beast_damage_pct). Keys off the target's creature type.
            if recipient is not None:
                try:
                    from world.creature_types import creature_type_of
                    kind = creature_type_of(recipient)
                except Exception:
                    kind = None
                if kind:
                    global_key += self._talent(caster, f"{kind}_damage_pct")
                    # the ability's own "more against these kinds" (Wave 4, Bashir's chalk line)
                    bonus = self.creature_bonus or {}
                    if kind in (bonus.get("types") or ()):
                        global_key += float(bonus.get("pct", 0)) / 100.0
            if self.target_type in ("enemy_aoe", "all_enemies"):
                global_key += self._talent(caster, "aoe_damage")
            if self.effect_type in ("dot", "spell_dot"):
                global_key += self._talent(caster, "dot_damage")
                real = self._resolve_damage_school(caster)
                if isinstance(real, str):
                    global_key += self._talent(caster, f"{real}_dot_damage")
                # bleed_dot_damage / poison_dot_damage name a flavour rather
                # than a school, so they key off the ability id instead.
                for flavour in ("bleed", "poison"):
                    if flavour in self.ability_id:
                        global_key += self._talent(caster, f"{flavour}_dot_damage")

        # Temporary BUFF-granted damage/healing-done cooldowns (CoA's
        # damage_dealt_pct / healing_done_pct - Voidborne, Blessing of
        # Triumph, March of the Valkyr, Runic Power, Champion of the Sun,
        # Visions, ...) stack on top of the talent-based multiplier the
        # same way the threat_generation_pct buff fix stacks on top of
        # Earthen Guardian's talent - sourced from an active status effect
        # instead of a spent talent point, same +N% MORE convention.
        # damage_dealt_pct is school-agnostic here (one generic "your
        # outgoing damage" buff, not separate physical/spell pools) -
        # several CoA abilities originally used school-specific names
        # (magic_damage_pct, spell_damage_pct, shadow_damage_pct,
        # holy_damage_bonus_pct) that got folded into this single key
        # during the stat-vocabulary cleanup, since this engine has no
        # separate physical-dealt-% buff distinct from the generic one.
        buff_key = "healing_done_pct" if school == "healing" else "damage_dealt_pct"
        buff_pct = 0.0
        if hasattr(caster, "get_status_stat_mod"):
            buff_pct = caster.get_status_stat_mod(buff_key) or 0.0

        # THE SPEC AURA (combat/ability_scaling.spec_aura): a hidden per-spec multiplier, calibrated by
        # tools/calibrate_spec_auras.py so every spec's sustained output sits near the others' (Kyle, 15 Nov:
        # damage specs "within ~10%" - WoW keeps its specs in line the same way).
        from combat.ability_scaling import spec_aura
        aura = spec_aura(caster, "healing" if school == "healing" else "damage")
        if school == "healing":
            # SPEC AND TALENTS TOGETHER ARE CAPPED (the healing formula, combat/heal_formula.py; Kyle 16 Nov 2026:
            # "2 is fine with 40 and 25%"). Measured before: talents and the aura multiplied a heal by x1.04 to x4.6
            # (Tinker's Zap x4.6), so a specced heal was anything from a bare one to five of them. Every healing
            # talent, the low-health bonuses and the spec aura now add up to at most +25%. A temporary buff
            # (healing_done_pct: a cooldown, a blessing) sits outside the cap, as a cooldown should, and so does the
            # spec aura, which balances one healer's kit against another's rather than adding power.
            from combat import heal_formula as _hf
            from combat import ability_scaling as _as
            spec = (1.0 + per_ability) * (1.0 + global_key)
            if _as.USE_HEAL_FORMULA and _hf.enabled():
                spec = min(_hf.SPEC_CAP, spec)
            self._last_heal_spec = spec           # the echo room reads it (open_echo_room)
            # WHO NEEDS IT (Wave 4, Ama's Sworn passive): her heals land harder on an ally below
            # half health and softer on one above 80%, "because she's finally letting herself
            # rest". A Sworn skill is a trump card, stronger than a trait, so like a cooldown it
            # sits outside the +25% cap rather than being swallowed by it.
            need = 0.0
            max_hp = getattr(recipient, "health", 0) or 0 if recipient is not None else 0
            cur_hp = getattr(recipient, "current_health", None) if recipient is not None else None
            if max_hp and cur_hp is not None:
                if cur_hp / max_hp < 0.5:
                    need = self._talent(caster, "heal_wounded_target_pct")
                elif cur_hp / max_hp > 0.8:
                    need = self._talent(caster, "heal_healthy_target_pct")
            # the aura balances healers' kits against each other, so it sits outside the cap (ability_scaling)
            # and so are the constellation's stars (combat/laws.py): a prestige is power on top, not a share of the same +25%
            return (spec * aura * (1.0 + buff_pct / 100.0) * (1.0 + need) * _tide_power(self, caster, school, recipient)
                    * _laws.power(self, caster, school, recipient))
        # stacks a spend-all spender used multiply the whole hit, so +20% a stack is +20% a stack (1.0 otherwise)
        spent = self._spend_all_factor() if school != "healing" else 1.0
        return ((1.0 + per_ability) * (1.0 + global_key) * (1.0 + buff_pct / 100.0) * aura * spent * _crew_bonus(caster)
                * _tide_power(self, caster, school, recipient) * _laws.power(self, caster, school, recipient))

    def is_available(self):
        """Check if ability is off cooldown."""
        return self.turns_remaining <= 0
    
    def _group_for(self, caster, off_hand=False):
        """The buff's one-at-a-time group as it lands. exclusive_per_caster keeps it per caster: each Paladin holds
        one blessing on a person, and a second Paladin's blessing sits beside it (Kyle, 30 Nov 2026). An off-hand
        imbue gets its own group, so each hand holds one."""
        group = self.exclusive_group
        if not group:
            return group
        if off_hand:
            group = f"{group}_oh"
        if getattr(self, "exclusive_per_caster", False):
            group = f"{group}:{getattr(caster, 'name', '')}"
        return group

    def use(self, caster, target=None, party=None, in_combat=True, free=False, engine=None):
        """Use the ability (see _use_core). A totem that lands also takes its element's place on the caster's totem
        bar (combat/totems.py), whether it was cast on its own or by Call of the Ancestors."""
        _was, _laws.HEALER = _laws.HEALER, caster if getattr(caster, "stars", None) else None
        _own = _laws.lend_power(self, caster) if self.borrowed_from else None
        try:
            result = self._use_core(caster, target, party=party, in_combat=in_combat, free=free, engine=engine)
        finally:
            _laws.HEALER = _was
            if _own:
                _laws.take_power_back(caster, _own)
        try:
            ok = result[0] if isinstance(result, tuple) else bool(result)
        except Exception:                                       # noqa: BLE001
            ok = False
        if ok and in_combat:
            from combat import totems
            if totems.element_of(self.ability_id):
                replaced = totems.record_cast(caster, self, engine=engine, party=party)
                if replaced and isinstance(result, tuple) and len(result) == 2 and isinstance(result[1], str):
                    result = (result[0], f"{result[1]} ({replaced} is replaced.)")
        return result

    def _use_core(self, caster, target=None, party=None, in_combat=True, free=False,
                  engine=None):
        """Use the ability. Returns success and message.

        `party` is an optional list of the caster's living allies, supplied
        by the call site (cast_panel/cast_screen/combat_engine already have
        this on hand). It's only consulted by effect_type="damage_and_heal"
        abilities (Cryotherapist) to find the lowest-HP ally to heal; every
        other effect_type ignores it, so passing None is always safe for
        abilities that don't need it.

        `in_combat` gates whether this cast sets/consumes cooldowns. Real
        WoW/CoA cooldowns are meant to throttle repeated fight-power (burst
        heals, nukes) turn-to-turn, not punish someone for topping the party
        off between fights - so out-of-combat casts (cast_panel.py, the only
        caller that ever passes False) still check is_available() to respect
        a cooldown already running FROM a fight, but never SET one of their
        own. Defaults True so every combat/monster call site (combat_engine,
        totem summon-through-use, etc) is untouched by this change.

        `free` (new): True skips the resource check/consume AND cooldown-
        check/set entirely - a genuine "no Mana cost" proc-triggered cast
        (Tinker's Build: Scrapmaw: "...your basic attacks have a 10%
        chance to fire an additional Scrap Shot at no Mana cost"), not a
        player action. Defaults False so every existing caller (which all
        want real resource/cooldown rules enforced) is completely
        unaffected. Still respects is_learned and the stun/execute-
        threshold gates just above - "free" means the resource is waived,
        not that every other cast requirement is skipped too.
        """
        # Refuse unlearned abilities outright - a hotbar left over from a
        # prestige reset (level 60 -> 1) would otherwise still fire them.
        if not getattr(self, "is_learned", True):
            return False, f"{self.name} has not been learned yet."

        # SILENCED PLAYERS (29 Nov 2026, combat/encounters): a silence stops spells (anything paid in mana); a
        # weapon, rage or energy still works. Monsters have their own silence rule in Monster.choose_action.
        if (in_combat and not getattr(caster, "is_monster", False) and hasattr(caster, "get_status_stat_mod")
                and (caster.get_status_stat_mod("silenced") or 0) > 0
                and getattr(getattr(self, "resource_type", None), "value", None) == "mana"):
            return False, f"{caster.name} is silenced and can't cast {self.name}."

        # Check cooldown - still respected out of combat (a heal cast mid-
        # fight and still ticking down shouldn't be free to spam the second
        # you step out of combat), just never SET by an out-of-combat cast.
        # A free=True proc cast skips this check entirely (Scrap Shot has
        # its own cooldown of 0 anyway, but a future free-proc ability
        # with a real cooldown shouldn't be blocked by its own cooldown
        # clock just because this specific cast didn't start it).
        if not free and not self.is_available():
            return False, f"{self.name} is on cooldown ({self.turns_remaining} turns remaining)"

        # THE TIDE (Tideweaver): a low-tide spell, a crest break or an Ebb asks for the tide to be right
        if in_combat and getattr(self, "tide", None) and getattr(caster, "char_class", None) == "Tideweaver":
            from combat.tide import gate as _tide_gate
            _ok, _why = _tide_gate(caster, self)
            if not _ok:
                return False, _why

        # FORCE (Legionnaire): what spends all of it needs some of it (combat/force.py)
        if in_combat and getattr(caster, "char_class", None) == "Legionnaire":
            from combat.force import gate as _force_gate
            _ok, _why = _force_gate(caster, self)
            if not _ok:
                return False, _why

        # AIMED AT A PET. "pet" was authored as a target and nothing read it, so the cast fell
        # through to the caster: Ryan's "his demon deals 30% more" buffed Ryan. It lands on the
        # caster's own living pets (every pet in the party with party_pets), and with none out
        # it is refused before it costs anything.
        if self.target_type == "pet":
            owners = [m for m in (party or []) if m is not None] if self.party_pets else []
            if caster not in owners:
                owners.append(caster)
            self._pet_targets = [pet for owner in owners
                                 for pet in (getattr(owner, "all_pets", None) or [])
                                 if pet is not None and pet.is_alive()]
            if not self._pet_targets:
                return False, f"{caster.name} has no pet out for {self.name}."
            target = list(self._pet_targets)

        # WRONG KIND OF CREATURE. Kyle, 10 Nov: "why can i BANISH a naga?" Refused here, before
        # the cost and the cooldown, so pointing Banish at a naga costs nothing and says why.
        # (An area effect is not refused as a whole; each target it cannot affect shrugs it off
        # in apply_status_effect.)
        if (target is not None and target is not caster
                and not isinstance(target, (list, tuple)) and (self.max_targets or 1) <= 1):
            from world.creature_types import blocked_reason
            reason = blocked_reason(self.ability_id, self.name, target)
            if reason:
                return False, reason
            # A BOSS SHRUGS OFF STUNS (see StatusEffectMixin.apply_status_effect): a spell that is nothing but a
            # stun is refused before it's paid for, the same courtesy as the wrong creature type. A hit with a
            # stun rider still lands its damage.
            from combat.windup import winding as _winding
            # EXCEPT WHILE IT'S WINDING UP (combat/windup.py, 29 Nov 2026): Kick, Pummel, Gouge, Hammer of Justice and
            # the rest are exactly what breaks a boss's gathered cast. It still shrugs off the stun itself.
            if (self.is_stun and getattr(target, "is_boss", False)
                    and self.effect_type in ("debuff", "stun") and not _winding(target)
                    and not getattr(target, "_interruptible", False)):
                return False, f"{getattr(target, 'name', 'The boss')} is immune to stuns."

        # Execute-style HP gate (Warrior Execute's real 20%, Stormbringer
        # Electrocute's real 35%, ...). Checked BEFORE resource consumption
        # - a failed "target isn't low enough" cast shouldn't cost Rage/
        # Mana, matching how the resource check itself already fails
        # before spending anything. Bypassed if the caster carries a
        # status effect with proc["bypass_execute_threshold"] set (e.g.
        # Sudden Death/Fingers of Frost-style "your next X ignores its
        # normal restriction" talents) - checked via the same _effects()
        # a real proc reads, not a special-cased talent lookup, so any
        # future ability/talent can grant this bypass the same way.
        if self.requires_fallen_enemy and in_combat and engine is not None:
            if not any(not e.is_alive() for e in (getattr(engine, "enemies", None) or [])):
                return False, f"{self.name} needs a fallen enemy. None has fallen yet."
        if self.requires_fallen_ally and in_combat and engine is not None:
            if not any(not m.is_alive() for m in (getattr(caster, "_fight_party", None) or [])):
                return False, f"{self.name} is for when somebody has fallen. Nobody has."
        # WHICH ENEMY, WHOEVER WAS CLICKED (Wave 4): "next" is the one about to act (Rhys's hawk),
        # "largest" the one with the most maximum health (Eino), "dangerous" a boss first, then the
        # highest level, then the hardest hitter (Khalid's bird).
        if self.auto_enemy and engine is not None and hasattr(engine, "living_enemies"):
            foes = engine.living_enemies()
            if foes:
                pick = {
                    "next": lambda m: getattr(m, "turn_meter", 0.0),
                    "largest": lambda m: getattr(m, "max_health", 0) or getattr(m, "health", 0),
                    "dangerous": lambda m: (bool(getattr(m, "is_boss", False)), getattr(m, "level", 0),
                                            getattr(m, "attack_power", 0) or 0),
                }.get(self.auto_enemy)
                if pick is not None:
                    target = max(foes, key=pick)
        if self.auto_weakest_enemy and engine is not None and hasattr(engine, "living_enemies"):
            foes = engine.living_enemies()
            if foes:
                target = min(foes, key=lambda m: m.current_health / max(1, m.health))
        # Three things a recruit's heal can say about WHO it lands on.
        if self.auto_lowest_ally and party:
            living = [m for m in getattr(party, "members", party) if m is not None and m.is_alive()]
            # A skill that takes a hit FOR someone (Hugo's "Diving Save": damage_share) never picks its own
            # caster: with the whole party unhurt, the first name in the list won the tie, and that was Hugo, so he
            # dove in front of himself. A tie now goes to whoever was clicked.
            if getattr(self, "damage_share", None):
                living = [m for m in living if m is not caster] or living
            if living:
                clicked = target
                target = min(living, key=lambda m: (m.current_health / max(1, m.health), m is not clicked))
        if self.max_recipients and isinstance(target, (list, tuple)):
            living = sorted((m for m in target if m is not None and m.is_alive()),
                            key=lambda m: m.current_health / max(1, m.health))
            target = living[:self.max_recipients] or list(target)
        if self.requires_target_below_pct and target is not None and not isinstance(target, (list, tuple)):
            top = getattr(target, "health", 0) or 0
            if top and target.current_health / top * 100.0 >= self.requires_target_below_pct:
                return False, (f"{target.name} is not below {self.requires_target_below_pct:g}% health - "
                               f"{self.name} is for the badly hurt.")

        if self.execute_threshold_pct is not None and target is not None:
            bypassed = any(
                getattr(e, "proc", None) and e.proc.get("bypass_execute_threshold")
                for e in caster._effects()
            ) if hasattr(caster, "_effects") else False
            if not bypassed:
                target_pct = (target.current_health / target.health * 100.0) if getattr(target, "health", 0) else 100.0
                if target_pct > self.execute_threshold_pct:
                    return False, f"{target.name} is above {self.execute_threshold_pct}% health - {self.name} requires a wounded target."
            elif hasattr(caster, "_effects"):
                # Consume the bypass - Sudden Death-style procs are a
                # single guaranteed-usable window, not a permanent
                # "ignore HP requirement forever" state. Removes every
                # effect that granted a bypass (normally just one) so the
                # next Execute/Electrocute goes back to needing a real
                # wounded target.
                caster.active_effects = [
                    e for e in caster._effects()
                    if not (getattr(e, "proc", None) and e.proc.get("bypass_execute_threshold"))
                ]

        # Check resource (talent-reduced cost) - entirely skipped for a
        # free=True proc cast ("at no Mana cost" is the literal tooltip
        # wording, not "at a discounted cost"), cost reported as 0 to
        # _apply_effect/the return message rather than this ability's
        # real cost, since nothing was actually spent.
        # Shapeshifting while already shapeshifted is free (and shifting back to
        # Normal by recasting your current form costs nothing): shifting wipes the
        # mana pool, so a charge here would trap a Bear-form Druid in Bear Form.
        if self.effect_type == "shapeshift" and getattr(caster, "current_form", None):
            free = True
        # "Does not work on bosses": refused, free, when a boss is all it was aimed at.
        if self.spares_bosses and target is not None and target is not caster:
            aimed = list(target) if isinstance(target, (list, tuple)) else [target]
            if aimed and all(getattr(t, "is_boss", False) for t in aimed):
                return False, f"{self.name} does not work on {aimed[0].name}."

        if free:
            cost = 0
            # a free cast of a spend-all spender (a proc) hits as a normal spend and takes nothing
            self._spent_stacks = self.per_stack_norm
        else:
            cost = self.talented_cost(caster)
            if self.spends_all and hasattr(caster, "get_resource"):
                banked = int(caster.get_resource(self._effective_resource_type(caster)))
                cost = max(1, banked)
                self._spent_stacks = banked
            if not self._has_resource(caster, cost):
                # say WHICH pool is short: a finisher with energy but no combo points said "Not enough energy"
                if self.secondary_cost and not self._has_secondary_resource(caster):
                    sec = self._secondary_resource_type(caster)
                    name = getattr(sec, "value", "combo").replace("_", " ")
                    if name == "combo" and getattr(caster, "char_class", None) != "Templar":
                        n = combo_points(self.secondary_cost)
                        return False, f"Not enough combo points (need {n})"
                    return False, f"Not enough {name} (need {self.secondary_cost})"
                return False, f"Not enough {self.resource_type.value} (need {cost})"

            # Consume resource
            self._consume_resource(caster, cost)
        # AN EMPOWERED CAST (T1 sets): the waiting buff is spent here and powers this one cast's damage, crit and
        # taunt (read in _damage_multiplier, the crit roll and CombatEngine)
        self._empower_active = None
        _emp = self._empower(caster) if caster is not None else None
        if _emp is not None:
            self._empower_active = dict(_emp.empower)
            try:
                caster.active_effects = [e for e in caster.active_effects if e is not _emp]
            except Exception:                                       # noqa: BLE001
                pass

        # The price in blood, if the ability has one. Charged even on a `free` cast: it is
        # the point of the ability, not a resource a proc can waive.
        if self.health_cost_pct > 0 and hasattr(caster, "current_health"):
            price = int(getattr(caster, "health", 0) * self.health_cost_pct / 100.0)
            caster.current_health = max(1, caster.current_health - price)
            # health_buys_mana: the blood paid comes back as mana (Ryan Murphy, "Blood Payment").
            if getattr(self, "health_buys_mana", False) and getattr(caster, "mana", 0) > 0:
                caster.current_mana = min(caster.mana, caster.current_mana + price)
                self._health_turned_to_mana = price

        # Apply cooldown (in turns, not seconds; talent-reduced).
        #
        # THIS USED TO BE `if in_combat and not free`. The reasoning was that
        # a heal used to top the party off before a pull should not lock the
        # button for the fight about to start - but the real constraint was
        # mechanical: nothing ticked cooldowns outside combat, so a cooldown
        # set out there would have frozen until the next fight. The result
        # was that mana became the only throttle on an out-of-combat cast,
        # and mana regenerates while standing still, so Kyle, 7 Nov: "i can
        # just spam temple guardian outside of combat....it seems like
        # cooldown skills that heal shouldnt be spamable."
        #
        # Overworld cooldown ticking now exists (Ability.tick_cooldown_
        # seconds, driven from overworld_screen's update), so the cooldown
        # is set either way and drains in real time out of combat. free=True
        # still skips it - a proc firing an ability is not the player
        # choosing to spend their own cooldown-gated action.
        # Out of combat a one-turn cooldown isn't set at all: it exists to stop a spell being cast twice in a row in a
        # fight, and outside one it only stopped you healing up (Kyle, 21 Nov 2026). Longer cooldowns still apply out
        # here and drain in real time, so the big cooldown heals stay unspammable (his 7 Nov ask).
        if not free:
            cd = self.talented_cooldown(caster)
            self.turns_remaining = cd if (in_combat or cd > 1) else 0
        
        # Apply effect
        if self.delayed and not free and engine is not None and hasattr(engine, "queue_delayed"):
            # Paid for now, lands later - see CombatEngine.queue_delayed and fire_delayed.
            engine.queue_delayed(caster, self, target, party)
            self._last_threat_events = []
            turns = int(self.delayed.get("turns", 1))
            result_msg = (f"{caster.name} begins {self.name}. It lands in "
                          f"{turns} turn{'s' if turns != 1 else ''}.")
        else:
            undo = self._cast_riders(caster, target, party)
            self._refunded = False
            try:
                result_msg = self._apply_effect(caster, target, cost=cost, party=party,
                                                engine=engine)
                # A FLURRY (Wave 4, Bruno): the same strike lands again on the same target, free.
                hits = int(self.repeat_hits or 1)
                if hits > 1 and not getattr(self, "_refunded", False) \
                        and target is not None and not isinstance(target, (list, tuple)):
                    events, lines = list(self._last_threat_events), [result_msg]
                    for _ in range(hits - 1):
                        if not target.is_alive():
                            break
                        lines.append(self._apply_effect(caster, target, cost=0, party=party, engine=engine))
                        events += self._last_threat_events
                    self._last_threat_events = events
                    result_msg = " ".join(lines)
            finally:
                undo()
            # A CAST THAT WAS REFUNDED DID NOTHING, so it is not a success: Judgement with no Seal and Swiftmend
            # with no HoT gave the cost back but still reported success, and the engine ended the turn - a
            # Retribution Paladin whose Seal had dropped spent turn after turn on nothing (15 Nov 2026: the parity
            # sim's Ret did 6 damage a turn at level 30). Refused now, so the turn is still the player's.
            if getattr(self, "_refunded", False):
                self._refunded = False
                return False, result_msg
            self._tally_damage(caster)
            result_msg = self._after_cast_riders(caster, party, result_msg, target, engine=engine)

        # EVENT STACKING. Feeds any effect on the caster that gains a stack
        # from repeating an ability or from landing an attack - and, for a
        # debuff sitting on an enemy, from that enemy doing the same. See
        # StatusEffectMixin.note_ability_used.
        # ONLY THE ABILITY THE ACTOR CHOSE. A proc fires its own ability
        # through this same path, and letting it record itself breaks the
        # repeat chain: Nizar cast Attack six times running and a
        # proc-fired Anomaly Spike in the middle made casts five and six
        # look like two DIFFERENT abilities, so his stacks stalled - and
        # differently on every run, because procs are random. The guard is
        # re-entrancy rather than a proc flag, so any nested cast behaves.
        # ONLY A DELIBERATE CAST COUNTS, and `free` is what distinguishes
        # one. A proc fires its own ability through this same method with
        # free=True (status_effects.py:2157), so without this a random proc
        # lands between two casts of the same spell and breaks the repeat
        # chain - Nizar's stacks came out differently on every single run.
        #
        # A re-entrancy guard was tried first and did not work: the proc
        # fires from inside _apply_effect, and moving the guard around that
        # call still left the proc's own note landing first. `free` is the
        # real signal rather than an ordering trick.
        if not free:
            try:
                caster.note_ability_used(
                    self.ability_id,
                    self.effect_type in ("damage", "spell_damage", "dot",
                                         "spell_dot", "damage_and_heal",
                                         "ranged_damage"))
            except Exception:
                pass

        # cooldown_per_stack: the OTHER payout a target-side stack consume
        # can buy. Starcaller's Starsweep is the real case - CoA's tooltip
        # is "Consumes Scattered Stars ... Every Scattered Star consumed
        # reduces the cooldown of this spell by 3 sec", so the stars buy
        # cooldown, not damage, and an ability can use either payload (or
        # both) off the one consume. Applied after _apply_effect, because
        # that is what counts the stacks, and after the assignment above,
        # which has already put the full cooldown on.
        consumed = getattr(self, "_last_stacks_consumed", 0)
        if consumed and self.cooldown_per_stack and in_combat and not free:
            self.turns_remaining = max(
                0, int(round(self.turns_remaining - consumed * self.cooldown_per_stack)))
        self._last_stacks_consumed = 0

        # STUN RIDER ON A DAMAGE ABILITY. is_stun is threaded into the
        # StatusEffect built by the "debuff" branch of _apply_effect, and
        # nowhere else - so twelve abilities flagged is_stun with a DAMAGE
        # effect_type never stunned anything. Verified before fixing:
        # Guardian's Advance, Barbarian's Crush, Pyromancer's Meteor,
        # Templar's Divine Force and Stormbringer's Arm of Thorim all cast
        # successfully and left the target's is_stunned False - including Arm
        # of Thorim, which carries a duration, so a duration was not the
        # missing piece either.
        #
        # These are knockdowns and crushes whose whole point is the stun -
        # CoA calls Crush "a frontal-cone knockdown and stun". Fixed here, in
        # one place, rather than by converting twelve abilities to effect_type
        # "debuff", which would have taken their damage away.
        #
        # effect_type "debuff" is excluded because that branch already does
        # it; this would double-apply. Duration floors at 1 turn, since most
        # of the twelve carry duration 0 - a stun flagged on an ability is an
        # intent to stun, and zero turns of stun is not one.
        # HEAL-AND-CLEANSE HYBRIDS COULD NOT CLEANSE. The dispel only runs
        # under effect_type "dispel", so an ability that heals AND cleanses -
        # a standard WoW shape - silently did only the healing. Starcaller's
        # Prayer of Elune ("heal up to several allies and dispel harmful magic
        # from them") and Tinker's Med Pack ("healing for 354 over 6 sec and
        # cleanses all bleed, poison and disease effects") both carried a
        # dispel_type that nothing read.
        #
        # Excludes "debuff", where dispel_type means something different and
        # correct: it tags the debuff being APPLIED as dispellable by the
        # enemy, which the debuff branch already threads (Warlock's Curse of
        # Weakness is a Curse others can remove, not an ability that removes
        # Curses). Excludes "dispel" itself, which already does this.
        if (self.dispel_type and target is not None
                and self.effect_type in ("heal", "hot")):
            for patient in self._recipients(caster, target):
                if patient is not None and hasattr(patient, "dispel_effect"):
                    for _ in range(max(1, self.dispel_count)):
                        if not patient.dispel_effect(self.dispel_type):
                            break

        if self.is_stun and self.effect_type != "debuff" and target is not None:
            from combat.status_effects import StatusEffect
            for victim in (target if isinstance(target, list) else [target]):
                if victim is None or not hasattr(victim, "_effects"):
                    continue
                if hasattr(victim, "is_alive") and not victim.is_alive():
                    continue
                # real_time_seconds=None: a stun counts in TURNS. Left out, StatusEffect falls back
                # to the 30-minute real-time clock meant for long player buffs, so every one of these
                # stuns lasted half an hour and the target never acted again (Kyle, 14 Nov 2026:
                # "arm of thorin stun is a 30min debuff bro").
                stun = StatusEffect(
                    f"{self.ability_id}_stun", self.name, "debuff",
                    max(1, self.duration), is_stun=True, source_name=self.name,
                    real_time_seconds=None)
                # THROUGH apply_status_effect, so a stun rider diminishes like any other stun (20 Nov 2026): appended
                # straight onto the effects list it skipped the boss rule (one turn, then immune for four) and the
                # half-then-immune window, so a damage-and-stun ability could hold a rare or a boss down.
                if hasattr(victim, "apply_status_effect"):
                    victim.apply_status_effect(stun)
                else:
                    victim._effects().append(stun)
                    if hasattr(victim, "_on_status_effects_changed"):
                        victim._on_status_effects_changed()

        # "taunt" in stat_mods (CoA tank cooldowns: Dreadfall Tank, Test of
        # Pride, Command, Injunction, Nature's Call, Vile Sting, Locust
        # Swarm, ...) is a flag, not a real stat - no engine code ever read
        # it as a stat_mod, so these abilities cast, applied a cosmetic
        # effect, and never actually pulled threat (confirmed:
        # CombatEngine.default_target_for only ever redirects off real
        # threat-table entries). Handled here rather than inside
        # _apply_effect's individual effect_type branches since "taunt" can
        # appear on a damage-type ability (Dreadfall Tank) just as easily as
        # a debuff (Test of Pride) - one place covers every effect_type.
        # Appends to the SAME self._last_threat_events list _apply_effect
        # just populated (see CombatEngine._generate_threat_from_ability,
        # which consumes it right after use() returns), so a taunt stacks
        # on top of whatever real damage/heal threat this same cast already
        # generated rather than replacing it.
        #
        # Deliberately NOT scaled by effect_value - several of these (Test
        # of Pride, Injunction) author effect_value=0 since they had no
        # real numeric payload before this fix, and a taunt's whole job is
        # "unconditionally top the threat table", not "deal a rank-scaled
        # amount of threat". Scaled off the target's own level instead, so
        # a taunt reliably overrides whatever threat a high-level pull has
        # already built up rather than going stale as content level rises.
        if (self.stat_mods or {}).get("taunt") and hasattr(self, "_hostile_recipients"):
            TAUNT_THREAT_PER_LEVEL = 500
            taunt_targets = self._hostile_recipients(target)
            for t in taunt_targets:
                taunt_amount = max(500, getattr(t, "level", 1) * TAUNT_THREAT_PER_LEVEL)
                self._last_threat_events.append((t, taunt_amount, True))

        self._apply_stat_rider(caster, target)

        # Proc triggers - fired off the SAME _last_threat_events data
        # _apply_effect just populated (real damage/heal amounts per
        # recipient, already distinguishing damage from healing), so a
        # proc reacts to what actually happened this cast, not a guess.
        # ON_CAST always fires (any successful use, buff/heal/nuke alike);
        # ON_DAMAGE_CAST/ON_HEAL_CAST/ON_CRIT only fire when this cast
        # genuinely dealt damage or landed a heal. See
        # StatusEffectMixin.fire_proc_trigger and ProcTrigger for the
        # full trigger contract.
        if hasattr(caster, "fire_proc_trigger"):
            from combat.status_effects import ProcTrigger
            # Every trigger fired from this cast carries ability_id, not just
            # ON_DAMAGE_CAST/ON_HEAL_CAST. A proc's ability_filter is matched
            # against it (see fire_proc_trigger), and because only those two
            # triggers used to supply it, a filter on ON_CAST, ON_CRIT,
            # ON_WEAPON_SWING or ON_KILL silently never matched - the proc
            # could never fire at all. The ability is right here in scope, so
            # there was never a reason for it to be missing; four Druid
            # talents (Mangle, Infected Wounds, King of the Jungle, Eclipse)
            # were dead on exactly this.
            # ON_CAST also carries the TARGET of the cast. Without it, a proc
            # whose apply_effect sets on_target: true fell back to the carrier,
            # so an enemy debuff authored on ON_CAST silently landed on the
            # PLAYER - and when that debuff is a damage-taken increase, the
            # talent actively hurt its owner. Druid's Mangle demonstrated it
            # exactly: "Mangle triggers Mangle on D", giving the Druid +10%
            # physical damage taken. Ten talents were authored this way.
            #
            # Fired before damage resolves, so this is the intended target of
            # the cast rather than a confirmed hit; for a self-buff or a heal
            # it is the caster or the ally, which is the correct recipient
            # there too.
            # A HEAL'S ECHOES SHARE ITS +25% (combat/heal_formula.open_echo_room): what this cast healed, and how
            # much room its talents have left under the cap, before any proc it sets off
            from combat import heal_formula as _hf
            from combat import ability_scaling as _as
            _healed = sum(a for _r, a, dmg in (getattr(self, "_last_threat_events", None) or []) if not dmg and a > 0)
            if (_healed and self.effect_type in ("heal", "hot") and _as.USE_HEAL_FORMULA and _hf.enabled()):
                _hf.open_echo_room(caster, _healed, getattr(self, "_last_heal_spec", 1.0))
            else:
                _hf.close_echo_room(caster)
            proc_msgs = caster.fire_proc_trigger(
                ProcTrigger.ON_CAST,
                {"amount": 0, "target": target, "ability_id": self.ability_id},
                engine=engine)

            events = getattr(self, "_last_threat_events", None) or []
            # WEAPON PROCS FIRE OFF EVERY MELEE WEAPON STRIKE, ONCE A CAST (Kyle, 27 Nov 2026: "Windfury should be
            # able to interact with appropriate abilities, including Stormstrike"; "Ensure abilities do not
            # incorrectly trigger multiple procs"). It was the basic Attack only, and per recipient.
            from combat import weapon_damage as _WDp
            _weapon_strike = _WDp.is_melee_weapon_strike(self, caster)
            _swing_fired = False
            for recipient, evt_amount, is_damage in events:
                if evt_amount <= 0:
                    continue
                trigger = ProcTrigger.ON_DAMAGE_CAST if is_damage else ProcTrigger.ON_HEAL_CAST
                evt_target = recipient if is_damage else caster
                proc_msgs += caster.fire_proc_trigger(
                    trigger, {"amount": evt_amount, "target": evt_target,
                              "healed": None if is_damage else (recipient or target),
                              "ability_id": self.ability_id,
                              "is_crit": bool(getattr(self, "_last_crit", False))}, engine=engine)

                # ON_WEAPON_SWING: fired ONLY when this specific cast was
                # the caster's own basic attack ("<class_prefix>_attack",
                # same real convention extra_attack already relies on -
                # see fire_proc_trigger's docstring). Real WoW weapon
                # imbues (Windfury/Flametongue/Rockbiter/Frostbrand) only
                # ever proc off a genuine weapon swing, never off spells -
                # this is the fix for a real bug where Rockbiter (built
                # listening for the broader ON_DAMAGE_CAST) was proccing
                # off Healing Wave and every other spell cast, since
                # ON_DAMAGE_CAST doesn't distinguish "basic attack" from
                # "any damage source." Fired as its own separate trigger
                # (not folded into ON_DAMAGE_CAST's matching) so imbue
                # procs can listen for exactly this and nothing broader.
                if is_damage and _weapon_strike and not _swing_fired:
                    _swing_fired = True
                    proc_msgs += caster.fire_proc_trigger(
                        ProcTrigger.ON_WEAPON_SWING,
                        {"amount": evt_amount, "target": evt_target,
                         "ability_id": self.ability_id, "hand": "main"}, engine=engine)
                    # THE OFF HAND'S OWN SWING: only off-hand imbues listen (proc "hand": "off"), sized off what
                    # the off hand dealt, so nothing that answered one swing a cast now answers two.
                    _oh = getattr(self, "_oh_landed", None)
                    self._oh_landed = None
                    if _oh:
                        proc_msgs += caster.fire_proc_trigger(
                            ProcTrigger.ON_WEAPON_SWING,
                            {"amount": _oh[1], "target": _oh[0],
                             "ability_id": self.ability_id, "hand": "off"}, engine=engine)

                if self._last_crit:
                    proc_msgs += caster.fire_proc_trigger(
                        ProcTrigger.ON_CRIT,
                        {"amount": evt_amount, "target": evt_target,
                         "is_crit": True, "ability_id": self.ability_id},
                        engine=engine)

                # ON_KILL: this specific damage event's recipient is a real
                # enemy (not None - heals route evt_target=caster above,
                # which is never "killed" by its own heal) and is no longer
                # alive AFTER take_damage() already ran inside _apply_effect.
                # Checked per-recipient rather than once for the whole cast,
                # so an AoE that kills 2 of 3 enemies fires ON_KILL exactly
                # twice, off the actual kills, not a guess based on whether
                # ANY target in the group died.
                if is_damage and recipient is not None and hasattr(recipient, "is_alive") and not recipient.is_alive():
                    proc_msgs += caster.fire_proc_trigger(
                        ProcTrigger.ON_KILL,
                        {"amount": evt_amount, "target": recipient,
                         "ability_id": self.ability_id}, engine=engine)

            _hf.close_echo_room(caster)
            if in_combat and not free:
                proc_msgs += _laws.after(self, caster, events, cost, engine)        # the constellation's rules (combat/laws.py)

            # Drain any ON_DAMAGE_TAKEN proc messages the recipient(s)
            # queued during take_damage() above (Character has no direct
            # combat_log access - see Character.take_damage's comment on
            # _pending_proc_messages). One caster action can hit multiple
            # recipients (AoE), so drain every recipient that was actually
            # hit this cast, not just the first.
            for recipient, _amt, is_damage in events:
                if is_damage and hasattr(recipient, "_pending_proc_messages") and recipient._pending_proc_messages:
                    proc_msgs += recipient._pending_proc_messages
                    recipient._pending_proc_messages = []

            for msg in proc_msgs:
                result_msg += f" {msg}"

        # force_proc_group restore (Barbed Stinger): the debuff branch of
        # _apply_effect above left the active Venom's proc dict mutated
        # to guaranteed-fire values so the taunt-threat-driven
        # ON_DAMAGE_CAST firing just above would hit it for real exactly
        # once. Restore the Venom's actual stored proc (its real chance/
        # icd) now that firing is done, so the Venomancer's normal
        # passive chance-based proccing on every future cast is
        # completely unaffected by this one forced cast.
        forced_effect = getattr(self, "_forced_proc_effect", None)
        if forced_effect is not None:
            forced_effect.proc = self._forced_proc_original
            self._forced_proc_effect = None
            self._forced_proc_original = None

        return True, result_msg
    
    #: Effect types whose stat_mods are a RIDER on something else the ability does.
    _RIDER_DAMAGE_TYPES = ("damage", "ranged_damage", "spell_damage", "dot", "spell_dot")
    #: Rider keys that describe the CASTER, whatever the ability hits.
    _RIDER_CASTER_KEYS = ("threat_generation_pct",)
    RIDER_MIN_TURNS = 2

    # ------------------------------------------------------------------
    # Riders that bend ONE cast
    # ------------------------------------------------------------------
    #: Share of the target's armour this attack ignores, in points (Tomas Havel, "Heavy
    #: Things Through Small Gaps": 60).
    armor_ignore_pct = 0.0
    #: Extra effect, in points, against a target at NO health, scaling in a straight line
    #: from nothing at full health. 100 on a heal is "up to double at critical" (Ama Boateng,
    #: "Worst First"); 80 on an attack is "20% more for every 25% missing" (Bashir Khalidi).
    missing_health_bonus_pct = 0.0
    #: Share of the damage this cast deals that is given, as healing, to the most wounded
    #: living ally (Imelda Salonga, "Healing Punch": 80).
    heals_lowest_ally_pct = 0.0
    #: Share of the damage this cast deals that heals the CASTER, in points: a drain (Drain Life: 100).
    drains_pct = 0.0
    #: Flat extra effect on this cast, in points: 200 is "triple damage" (Silas Vance).
    cast_bonus_pct = 0.0
    #: {"below": 50, "bonus": 30} - 30% more against a target under half health (Marisol).
    low_health_bonus = None
    #: {"above": 60, "bonus": 100} - the mirror of low_health_bonus.
    high_health_bonus = None
    #: More damage the healthier the target: this many percent at full health, none at empty.
    target_health_bonus_pct = 0.0
    #: More damage to an enemy this caster has already hit this fight.
    struck_before_bonus_pct = 0.0
    #: More damage to an enemy that attacked on its last turn.
    punish_attacker_bonus_pct = 0.0
    #: {"pct": 25, "cap": 100} - per consecutive attack on the same target.
    consecutive_target_bonus = None
    #: {"pct": 12, "cap": 60} - per earlier use of this ability this fight.
    per_use_bonus = None
    #: Cannot miss, be dodged or be parried.
    cannot_miss = False
    # ---- the rest of the recruit kits, 13 Nov ----
    #: {"turns": 2, "mult": 3} - the effect resolves that many of the caster's turns later, at
    #: mult times its size. "mode": "accumulate" deals instead everything the caster dealt
    #: in between. See CombatEngine.queue_delayed.
    delayed = None
    #: Heal bonuses read at cast time.
    fight_turn_bonus = None            # {"pct": 10, "cap": 100} per turn the fight has run
    wounded_allies_bonus_pct = 0.0     # per living ally below half health
    fallen_allies_bonus_pct = 0.0      # per ally who has fallen
    target_low_turns_bonus = None      # {"pct": 30, "cap": 200} per turn the target has been below half
    #: After the cast.
    self_damage_pct_of_heal = 0.0      # the caster pays this share of what was healed
    self_debuff = None                 # {"mods": {...}, "turns": 3} on the caster
    overheal_shared = False            # what the target did not need goes to the others
    party_resource_pct = 0.0           # every ally gets this share of their mana back
    restore_buff_each = False          # every ally gets one lapsed buff back
    on_kill_repeat_pct = 0.0           # a kill makes the survivors take this share again
    #: Before the cast.
    auto_lowest_ally = False           # lands on whoever is lowest, whoever was clicked
    requires_target_below_pct = 0.0    # usable only on a target this hurt
    max_recipients = 0                 # a party heal that reaches only this many, most hurt first
    repeat_discount = None             # {"pct": 20, "floor": 20} cheaper each cast in a row
    #: Carried onto the heal-over-time it applies - see StatusEffect.
    tick_growth_pct = 0.0
    final_burst_mult = 0.0
    idle_bonus_pct = 0.0
    cleanses_each_tick = False
    #: Carried onto the debuff / buff it applies.
    sure_target = False
    second_try_lands = False
    refuses_ally_buffs = False
    turn_on_kill = False
    absorb_refreshes = False           # the shield is renewed each turn
    auto_weakest_enemy = False         # lands on whichever enemy is closest to dying
    requires_fallen_ally = False       # usable only once an ally is down
    restore_max_frac = 0.0             # a party restore skips anyone above this share
    unique_target = False              # one copy per caster: a new cast moves it (Earth Shield)
    ranged_roll_mult = 1.0             # the Wand ability doubles its wand's own roll (Kyle, 3 Dec 2026)
    spends_stacks = None               # Arcane Barrage: {"of": ability_id, "damage_per_stack"}: spends another spell's stacks
    self_stack = None                  # Arcane Blast: {"max", "damage_per_stack", "cost_per_stack", "turns"} (3 Dec 2026)
    hit_debuff = False                 # size a damage spell's stat rider by rank level, as a debuff's (Frost Shock)
    dispel_each = False                # one effect per listed dispel school (Blight Antidote: a curse and a poison)
    heals_dispelled_damage = False     # a removed poison heals for what it would have dealt
    damage_per_dispel = False          # each buff stripped from an enemy hurts it
    #: After the cast, every living ally is healed for this share of their own maximum health
    #: (Marco Rossi, "Quick Fixes": the small heal that comes with the cleanse).
    heals_party_pct_max = 0.0
    #: The target takes their next turn at once (Berat Yilmaz, "Back on Your Feet").
    grants_turn = False
    always_crits = False
    crits_if_target_has = None
    exclusive_per_caster = False
    health_buys_mana = False
    #: The caster is stunned for this many of their own turns after the cast (Sondre Haugen,
    #: "Uncontrolled Surge").
    self_stun_turns = 0
    #: A heal that brings the target up by exactly this share of their maximum health, however
    #: little the base heal did (Hana Tamihana: "heals them for 60% of their maximum").
    #: from the Prestige constellation (world/constellation.py): the class that lent it, and the level that class learns it at
    borrowed_from, borrowed_level = None, 0
    heals_pct_max = 0.0
    drains_party_pct = 0.0             # Esteban's Sworn heal: every other ally gives this share of max health
    pet_mods = None                    # stat mods put on the caster's pets as well (Ryan's demon)
    enemy_mods = None                  # stat mods put on every living enemy as well (Giorgi's bell)
    cleanses = None                    # {"types": [...], "count": n} taken off each recipient (Callum)
    self_turn = False                  # the caster acts again at once (Camille)
    auto_enemy = None                  # "next" / "largest" / "dangerous": lands on that enemy
    target_mods = None                 # stat mods left on the one enemy a hostile cast hit (Eino)
    riposte = None                     # {"uses", "pct"}: the next enemy hit goes back on its owner (Enzo)
    self_buff = None                   # {"turns", "mods"}: a buff on the caster after the cast (Ziad)
    creature_bonus = None              # {"types": [...], "pct": n}: more against those kinds (Bashir)
    requires_fallen_enemy = False      # usable only once an enemy is down (Stelios)
    pet_lifespan = 0                   # a summoned pet is laid to rest after this many of its turns
    repeat_hits = 0                    # the strike lands this many times on its one target (Bruno)
    heals_party_pct_of_damage = 0.0    # every living ally is healed this share of what the cast dealt
    dot_heals_party_pct = 0.0          # each tick of this DoT heals the caster's party this share of it (Graham)
    applies_dot_turns = 0              # how long applies_dot_pct's lingering burn lasts (default 1)
    party_rider = None                 # {"turns", "mods", "riposte_uses"}: a buff on every ally after the cast
    #: THE CLASSIC TALENT SPELLS (Kyle, 3 Dec 2026 audit: "We should ensure talents that should unlock things are
    #: proper. I'm seeing a lot of placeholders.")
    consumes_dot = None                # {"ids": [...], "pct"}: eats one of these DoTs on the target for pct of what was left (Conflagrate)
    refresh_dot = None                 # {"ids": [...], "burst_pct"}: renews one of these DoTs and deals burst_pct of its total now (Chimera Shot)
    #: A CLASS'S OWN MARKS (combat/class_riders.py, 23 Dec 2026): the Starcaller's Scattered Stars, left and spent
    leaves_stack = None                # {"id", "name", "max", "turns", "mods"} on every enemy hit
    mana_per_stack = 0.0               # share of the caster's Mana back for each mark spent
    mana_per_enemy = 0.0               # share of the caster's Mana back for each enemy hit
    #: Caster and target trade rows for the rest of the fight (Dan Okafor, "Shift Change").
    swaps_rows = False
    #: A dispel that deals what was LEFT of the effect it removed to whoever put it there
    #: (Esteban's "Ask First, Then Cut").
    returns_dispelled_damage = False
    #: A "pet"-targeted ability that reaches every pet in the party, not only the caster's.
    party_pets = False

    #: a heal also lands on whoever carries one of these from the healer (Beacon of Light)
    BEACON_EFFECTS = ("paladin_beacon_of_light",)

    def _classic_talent_riders(self, caster, party, message, single, target=None):
        """Conflagrate eating Immolate, Chimera Shot renewing Serpent Sting, and Beacon of Light (3 Dec 2026)."""
        def remaining(e):
            return int((getattr(e, "potency", 0) or 0) * max(0, getattr(e, "duration", 0) or 0)
                       * max(1, getattr(e, "stacks", 1) or 1))

        def hit(foe, amount, school):
            if amount <= 0 or foe is None or not foe.is_alive():
                return 0
            before = foe.current_health
            foe.take_damage(int(amount), school or "physical", attacker_level=getattr(caster, "level", None),
                            attacker=caster)
            return max(0, before - foe.current_health)

        hostile = single is not None and getattr(single, "is_monster", False) and single.is_alive()
        if self.consumes_dot and hostile:
            ids = self.consumes_dot.get("ids") or []
            eff = next((e for e in single._effects() if getattr(e, "effect_id", None) in ids), None)
            if eff is not None:
                bonus = int(remaining(eff) * float(self.consumes_dot.get("pct", 0.6)))
                single._effects().remove(eff)
                if hasattr(single, "_on_status_effects_changed"):
                    single._on_status_effects_changed()
                dealt = hit(single, bonus, getattr(eff, "damage_school", None))
                if dealt:
                    message = f"{message} It consumes {eff.name} for {dealt} more."
        if self.refresh_dot and hostile:
            ids = self.refresh_dot.get("ids") or []
            eff = next((e for e in single._effects() if getattr(e, "effect_id", None) in ids), None)
            if eff is not None:
                full = int(getattr(eff, "max_duration", 0) or getattr(eff, "initial_duration", 0) or eff.duration)
                total = int((getattr(eff, "potency", 0) or 0) * max(1, full) * max(1, getattr(eff, "stacks", 1) or 1))
                eff.duration = max(eff.duration, full)
                dealt = hit(single, int(total * float(self.refresh_dot.get("burst_pct", 0.4))),
                            getattr(eff, "damage_school", None))
                message = f"{message} {eff.name} is renewed" + (f" and bites for {dealt}." if dealt else ".")
        # BEACON OF LIGHT: every heal this caster lands also heals the ally carrying their Beacon, for the same amount
        # a heal event carries no recipient (it's None), so the ones healed are this cast's own targets
        amount = sum(ev[1] for ev in (getattr(self, "_last_threat_events", None) or [])
                     if len(ev) >= 3 and not ev[2] and ev[1])
        if amount and party is not None and self.effect_type in ("heal", "hot"):
            if isinstance(target, (list, tuple)):
                healed_now = list(target)
            elif self.target_type == "self":
                healed_now = [caster]
            else:
                healed_now = [target]
            got = {id(r) for r in healed_now if r is not None}
            for m in [m for m in (getattr(party, "members", party) or []) if m is not None and m.is_alive()]:
                if id(m) in got or not hasattr(m, "_effects"):
                    continue
                if any(getattr(e, "effect_id", None) in self.BEACON_EFFECTS
                       and getattr(e, "source_name", None) == getattr(caster, "name", None) for e in m._effects()):
                    before = m.current_health
                    m.heal(int(amount))
                    if m.current_health > before:
                        message = f"{message} The Beacon heals {m.name} for {m.current_health - before}."
        return message

    def _send_back(self, removed, engine, caster):
        """The damage a removed effect still had to deal, dealt to the enemy that applied it.
        The effect remembers a name, not a creature, so it is matched by name among the living
        and falls to the first enemy standing when the name is the spell's rather than theirs."""
        if not self.returns_dispelled_damage or engine is None or not hasattr(engine, "living_enemies"):
            return 0
        owed = int((getattr(removed, "potency", 0) or 0) * max(0, getattr(removed, "duration", 0) or 0))
        enemies = engine.living_enemies()
        if owed <= 0 or not enemies:
            return 0
        culprit = next((e for e in enemies if getattr(e, "name", None) == getattr(removed, "source_name", "")),
                       enemies[0])
        before = culprit.current_health
        culprit.take_damage(owed, getattr(removed, "damage_school", "shadow") or "shadow",
                            attacker_level=getattr(caster, "level", None), attacker=caster)
        return max(0, before - culprit.current_health)

    def _tally_damage(self, caster):
        """Add what this cast dealt to the caster's running total for the fight."""
        dealt = sum(ev[1] for ev in (getattr(self, "_last_threat_events", None) or [])
                    if len(ev) >= 3 and ev[2] and ev[0] is not None and ev[1])
        if dealt:
            try:
                caster._damage_tally = getattr(caster, "_damage_tally", 0) + dealt
            except Exception:
                pass

    def fire_delayed(self, caster, target, party, engine, snapshot=0):
        """The landing of a delayed ability. Returns the log line."""
        spec = self.delayed or {}
        foes = [t for t in (target if isinstance(target, (list, tuple)) else [target])
                if t is not None and t.is_alive()]
        hostile = self.target_type in ("enemy", "enemy_aoe", "all_enemies")
        if hostile and not foes:
            fallback = engine.default_target_for(caster) if engine is not None else None
            if fallback is None:
                return f"{caster.name}'s {self.name} finds nothing left to land on."
            foes = [fallback]
        if spec.get("mode") == "accumulate":
            total = max(0, int(getattr(caster, "_damage_tally", 0) - snapshot))
            if total <= 0:
                return f"{caster.name}'s {self.name} comes due, and there is nothing in it."
            school = self.damage_school if isinstance(self.damage_school, str) else "arcane"
            dealt = foes[0].take_damage(total, school, attacker_level=getattr(caster, "level", None),
                                        attacker=caster)
            return f"{caster.name}'s {self.name} comes due: {dealt} {school} damage to {foes[0].name}!"
        aim = (foes if isinstance(target, (list, tuple)) else foes[0]) if hostile else target
        bonus = (float(spec.get("mult", 1.0)) - 1.0) * 100.0
        before = self.cast_bonus_pct
        self.cast_bonus_pct = before + bonus
        undo = self._cast_riders(caster, aim, party)
        try:
            msg = self._apply_effect(caster, aim, cost=0, party=party, engine=engine)
        finally:
            undo()
            self.cast_bonus_pct = before
        self._tally_damage(caster)
        return self._after_cast_riders(caster, party, msg, aim, engine=engine)

    def _cast_riders(self, caster, target, party=None):
        """Set up whatever bends this one cast, and return the function that puts it back.

        Both riders work by leaning on a number the damage and heal code ALREADY reads - the
        caster's armour penetration, and their damage-dealt / healing-done percentage - so
        neither needs a new branch in any of the dozen places damage is rolled.
        """
        undo = []
        single = target if (target is not None and not isinstance(target, (list, tuple))) else None
        self._target_health_before = getattr(single, "current_health", None)
        if self.armor_ignore_pct and hasattr(caster, "armor_penetration_pct"):
            before = caster.armor_penetration_pct
            caster.armor_penetration_pct = min(1.0, before + self.armor_ignore_pct / 100.0)
            undo.append(lambda: setattr(caster, "armor_penetration_pct", before))
        points = float(self.cast_bonus_pct or 0)
        if single is not None and getattr(single, "health", 0):
            frac = max(0.0, min(1.0, single.current_health / single.health))
            if self.missing_health_bonus_pct:
                points += self.missing_health_bonus_pct * (1.0 - frac)
            low = self.low_health_bonus
            if low and frac * 100 < float(low.get("below", 0)):
                points += float(low.get("bonus", 0))
            # --- seven more, 13 Nov: each was a plain attack whose text promised a condition ---
            high = self.high_health_bonus
            if high and frac * 100 >= float(high.get("above", 100)):
                points += float(high.get("bonus", 0))
            if self.target_health_bonus_pct:
                points += self.target_health_bonus_pct * frac
            if self.struck_before_bonus_pct and getattr(caster, "name", None) in (getattr(single, "_struck_by", None) or ()):
                points += self.struck_before_bonus_pct
            if self.punish_attacker_bonus_pct and getattr(single, "_attacked_last_turn", False):
                points += self.punish_attacker_bonus_pct
            streak = self.consecutive_target_bonus
            if streak:
                last, run = getattr(caster, "_attack_streak", (None, 0))
                if last is single:
                    points += min(float(streak.get("cap", 100)), float(streak.get("pct", 0)) * run)
        bonus = self.fight_turn_bonus
        if bonus:
            points += min(float(bonus.get("cap", 100)), float(bonus.get("pct", 0)) * getattr(caster, "_fight_turns", 0))
        allies = [m for m in (getattr(party, "members", party) or []) if m is not None]
        if self.wounded_allies_bonus_pct:
            points += self.wounded_allies_bonus_pct * sum(
                1 for m in allies if m.is_alive() and m.current_health < m.health * 0.5)
        if self.fallen_allies_bonus_pct:
            # the party list a cast is handed holds only the living, so ask the fight itself
            everyone = getattr(caster, "_fight_party", None) or allies
            points += self.fallen_allies_bonus_pct * sum(1 for m in everyone if not m.is_alive())
        bonus = self.target_low_turns_bonus
        if bonus and single is not None:
            points += min(float(bonus.get("cap", 200)),
                          float(bonus.get("pct", 0)) * getattr(single, "_turns_below_half", 0))
        # cheaper each cast in a row: count the run here, where the previous ability is still known
        if self.repeat_discount:
            self._repeat_run = (getattr(self, "_repeat_run", 0) + 1
                                if getattr(caster, "_last_ability_id", None) == self.ability_id else 1)
        sure = self.cannot_miss
        # THE PARTY'S ATTACKS, not only the marker's: Rhys's and Ratih's marks say "nobody's attacks on it
        # can miss", and this matched the marker's own name only. Anyone on the marker's side counts.
        if single is not None and not getattr(caster, "is_monster", False) and any(
                getattr(e, "sure_hit_by", "") for e in (getattr(single, "active_effects", None) or [])):
            sure = True
        if getattr(caster, "_next_cast_sure", False) and self.effect_type in (
                "spell_damage", "spell_dot", "debuff", "dot", "damage"):
            if any(getattr(e, "second_try_lands", False) for e in (getattr(caster, "active_effects", None) or [])):
                sure = True
            caster._next_cast_sure = False
        per_use = self.per_use_bonus
        if per_use:
            uses = getattr(caster, "_fight_uses", None) or {}
            # "any": every attack or damaging spell this fight counts, not only this one - so
            # the bonus is worth having on an ability with a long cooldown.
            used = sum(uses.values()) if per_use.get("any") else uses.get(self.ability_id, 0)
            points += min(float(per_use.get("cap", 100)), float(per_use.get("pct", 0)) * used)
        if sure and hasattr(caster, "apply_status_effect"):
            # hit_rating and expertise in percent points: 100 of each leaves no miss, dodge or
            # parry. A block is a reduction rather than avoidance, so the blow still lands.
            from combat.status_effects import StatusEffect, EffectType
            caster.apply_status_effect(StatusEffect(
                "_cast_sure", self.name, EffectType.BUFF, 1,
                stat_mods={"hit_rating": 100, "spell_hit_rating": 100, "expertise": 100}, source_name=caster.name,
                real_time_seconds=None))

            def unsure():
                effects = caster._effects()
                effects[:] = [e for e in effects if e.effect_id != "_cast_sure"]
                if hasattr(caster, "_recalculate_derived_stats"):
                    caster._recalculate_derived_stats()
            undo.append(unsure)
        # A run of certain crits and then a certain miss, counted in casts (Kourosh).
        if self.effect_type in ("damage", "spell_damage", "ranged_damage", "damage_and_heal"):
            run = next((e for e in (getattr(caster, "active_effects", None) or [])
                        if getattr(e, "sure_crits", 0) or getattr(e, "forced_misses", 0)), None)
            if run is not None and run.sure_crits > 0:
                run.sure_crits -= 1
                was = self.__dict__.get("always_crits", None)
                self.always_crits = True

                def uncrit():
                    if was is None:
                        self.__dict__.pop("always_crits", None)
                    else:
                        self.always_crits = was
                undo.append(uncrit)
                # "WILL crit" means it lands: a certain crit that can miss is not certain.
                from combat.status_effects import StatusEffect, EffectType
                caster.apply_status_effect(StatusEffect(
                    "_cast_fumble", run.name, EffectType.BUFF, 1,
                    stat_mods={"hit_rating": 100, "spell_hit_rating": 100}, source_name=caster.name, real_time_seconds=None))

                def unsure_crit():
                    effects = caster._effects()
                    effects[:] = [e for e in effects if e.effect_id != "_cast_fumble"]
                    if hasattr(caster, "_recalculate_derived_stats"):
                        caster._recalculate_derived_stats()
                undo.append(unsure_crit)
            elif run is not None and run.forced_misses > 0:
                run.forced_misses -= 1
                from combat.status_effects import StatusEffect, EffectType
                caster.apply_status_effect(StatusEffect(
                    "_cast_fumble", run.name, EffectType.BUFF, 1,
                    stat_mods={"hit_rating": -1000, "spell_hit_rating": -1000}, source_name=caster.name, real_time_seconds=None))

                def unfumble():
                    effects = caster._effects()
                    effects[:] = [e for e in effects if e.effect_id != "_cast_fumble"]
                    if hasattr(caster, "_recalculate_derived_stats"):
                        caster._recalculate_derived_stats()
                undo.append(unfumble)
            if run is not None and run.sure_crits <= 0 and run.forced_misses <= 0:
                caster._discard_effect(run)
        # what this cast will be remembered as, for the conditions above on later casts
        if self.effect_type in ("damage", "spell_damage", "ranged_damage", "dot", "spell_dot", "damage_and_heal"):
            uses = getattr(caster, "_fight_uses", None)
            if uses is None:
                uses = {}
                try:
                    caster._fight_uses = uses
                except Exception:
                    pass
            uses[self.ability_id] = uses.get(self.ability_id, 0) + 1
            if single is not None:
                last, run = getattr(caster, "_attack_streak", (None, 0))
                try:
                    caster._attack_streak = (single, run + 1 if last is single else 1)
                    struck = getattr(single, "_struck_by", None)
                    if struck is None:
                        struck = single._struck_by = set()
                    struck.add(getattr(caster, "name", None))
                except Exception:
                    pass
        if points:
            # As a one-cast buff on the caster, NOT by scaling effect_value: most of a hit or a
            # heal is the caster's attack or spell power, so doubling the ability's own base
            # number moved the total by a fifth. damage_dealt_pct and healing_done_pct multiply
            # the finished amount, which is what "up to double" means. (Below one point the
            # game reads these keys as fractions, so a sliver is skipped rather than misread.)
            if points >= 1 and hasattr(caster, "apply_status_effect"):
                from combat.status_effects import StatusEffect, EffectType
                key = "healing_done_pct" if self.effect_type in ("heal", "hot") else "damage_dealt_pct"
                rider = StatusEffect("_cast_rider", self.name, EffectType.BUFF, 1,
                                     stat_mods={key: points}, source_name=caster.name,
                                     real_time_seconds=None)
                caster.apply_status_effect(rider)

                def lift():
                    effects = caster._effects()
                    effects[:] = [e for e in effects if e.effect_id != "_cast_rider"]
                    if hasattr(caster, "_recalculate_derived_stats"):
                        caster._recalculate_derived_stats()
                undo.append(lift)

        def restore():
            for fn in undo:
                fn()
        return restore

    def _after_cast_riders(self, caster, party, message, target=None, engine=None):
        """Riders that act on what the cast DID. Returns the message, with a line added."""
        single = target if (target is not None and not isinstance(target, (list, tuple))) else None
        from combat.status_effects import StatusEffect, EffectType
        # THE ENEMY FEELS IT TOO (Wave 4, Giorgi's bell): stat mods on every living enemy, as a
        # debuff for the ability's duration, from a cast aimed at the party.
        if self.enemy_mods and engine is not None and hasattr(engine, "living_enemies"):
            foes = [e for e in engine.living_enemies() if e.is_alive()]
            for foe in foes:
                foe.apply_status_effect(StatusEffect(
                    effect_id=f"{self.ability_id}_foes", name=self.name, effect_type=EffectType.DEBUFF,
                    duration=max(1, self.duration or 1), stat_mods=dict(self.enemy_mods),
                    source_name=caster.name, real_time_seconds=None))
            if foes:
                message = f"{message} Every enemy feels it."
        # THE PARTY GETS SOMETHING TOO (Wave 4, Valentina's stars): a buff on every living ally
        # from a cast aimed elsewhere; riposte_uses at 0% means "the next hit is turned aside".
        if self.party_rider:
            spec = self.party_rider
            for m in [m for m in (getattr(party, "members", party) or []) if m is not None and m.is_alive()]:
                eff = StatusEffect(
                    effect_id=f"{self.ability_id}_party", name=self.name, effect_type=EffectType.BUFF,
                    duration=int(spec.get("turns", 3)), stat_mods=dict(spec.get("mods") or {}),
                    source_name=caster.name, real_time_seconds=None)
                if spec.get("riposte_uses"):
                    eff.riposte_uses, eff.riposte_pct = int(spec["riposte_uses"]), 0.0
                m.apply_status_effect(eff)
        message = self._classic_talent_riders(caster, party, message, single, target)
        if self.leaves_stack or self.mana_per_stack or self.mana_per_enemy or self.consumes_target_stacks_of:
            from combat import class_riders
            message = class_riders.after_cast(self, caster, party, target, message)
        # EVERY HIT HEALS THE PARTY (Wave 4, Bruno's flurry): a share of all this cast dealt.
        if self.heals_party_pct_of_damage:
            dealt = sum(ev[1] for ev in (getattr(self, "_last_threat_events", None) or [])
                        if len(ev) >= 3 and ev[2] and ev[0] is not None and ev[1])
            if dealt > 0:
                for m in [m for m in (getattr(party, "members", party) or []) if m is not None and m.is_alive()]:
                    m.heal(dealt * self.heals_party_pct_of_damage / 100.0)
        # LEFT ON THE ONE IT HIT (Wave 4, Eino's felling blow): stat mods on the single enemy
        # a hostile cast landed on, as a debuff for the ability's duration.
        if self.target_mods and single is not None and getattr(single, "is_monster", False) and single.is_alive():
            single.apply_status_effect(StatusEffect(
                effect_id=f"{self.ability_id}_mark", name=self.name, effect_type=EffectType.DEBUFF,
                duration=max(1, self.duration or 1), stat_mods=dict(self.target_mods),
                source_name=caster.name, real_time_seconds=None))
        # A BUFF ON THE CASTER AFTER THE CAST (Wave 4, Ziad: the fel pays him back).
        if self.self_buff and caster.is_alive():
            caster.apply_status_effect(StatusEffect(
                effect_id=f"{self.ability_id}_after", name=self.name, effect_type=EffectType.BUFF,
                duration=int(self.self_buff.get("turns", 3)), stat_mods=dict(self.self_buff.get("mods") or {}),
                source_name=caster.name, real_time_seconds=None))
        # STRIPPED (Wave 4, Fiona): a hostile cast takes matching buffs off the enemy it hit.
        if self.cleanses and single is not None and getattr(single, "is_monster", False):
            kinds = self.cleanses.get("types") or ["magic"]
            kinds = tuple(kinds) if len(kinds) > 1 else kinds[0]
            gone = 0
            for _ in range(int(self.cleanses.get("count", 9))):
                if not hasattr(single, "dispel_effect") or single.dispel_effect(kinds) is None:
                    break
                gone += 1
            if gone:
                message = f"{message} {gone} protection{'s' if gone != 1 else ''} stripped."
        # CLEANSED ON THE WAY IN (Wave 4, Callum): every matching effect comes off each
        # recipient of a friendly cast, as part of the same cast.
        if self.cleanses and self.target_type in ("self", "ally", "party"):
            kinds = self.cleanses.get("types") or ["poison"]
            kinds = tuple(kinds) if len(kinds) > 1 else kinds[0]
            gone = 0
            for who in self._recipients(caster, target if target is not None else party):
                for _ in range(int(self.cleanses.get("count", 9))):
                    if not hasattr(who, "dispel_effect") or who.dispel_effect(kinds) is None:
                        break
                    gone += 1
            if gone:
                message = f"{message} {gone} effect{'s' if gone != 1 else ''} drawn off."
        # THE CASTER GOES AGAIN (Wave 4, Camille): their turn comes straight back.
        if self.self_turn and caster.is_alive():
            # ADDED, not max(): the cast's own turn is consumed after this, so a meter set to the
            # threshold would be spent straight back to zero.
            from config import TURN_THRESHOLD as _TT
            caster.turn_meter = getattr(caster, "turn_meter", 0.0) + _TT
            message = f"{message} {caster.name} is already moving again."
        # EVERYONE GIVES A LITTLE (Wave 4, Esteban): each other living ally, the caster too,
        # gives this share of their maximum health to the one being healed. Never below 1.
        if self.drains_party_pct and single is not None and single.is_alive():
            given = 0
            for ally in [m for m in (getattr(party, "members", party) or []) if m is not None]:
                if ally is single or not ally.is_alive():
                    continue
                take = min(int(ally.health * self.drains_party_pct / 100.0), max(0, ally.current_health - 1))
                ally.current_health -= take
                given += take
            if given:
                single.current_health = min(single.health, single.current_health + given)
                message = f"{message} The party gives {given} health to {single.name}."
        # THE CASTER'S PET GETS IT TOO (Wave 4, Ryan's demon): stat mods on every pet the
        # caster has out, for the ability's duration.
        if self.pet_mods and hasattr(caster, "all_pets"):
            from combat.status_effects import StatusEffect, EffectType
            for pet in [p for p in (caster.all_pets or []) if p is not None and p.is_alive()]:
                pet.apply_status_effect(StatusEffect(
                    effect_id=f"{self.ability_id}_pet", name=self.name, effect_type=EffectType.BUFF,
                    duration=max(1, self.duration or 1), stat_mods=dict(self.pet_mods),
                    source_name=caster.name, real_time_seconds=None))
        if self.heals_pct_max and single is not None and single.is_alive():
            before = getattr(self, "_target_health_before", None)
            if before is not None:
                want = min(single.health, before + single.health * self.heals_pct_max / 100.0)
                if single.current_health < want:
                    single.current_health = want
                message = (f"{caster.name} casts {self.name} on {single.name} for "
                           f"{int(single.current_health - before)} healing!")
        if self.heals_pct_max and self.target_type == "pet":
            pets = [p for p in (getattr(self, "_pet_targets", None) or []) if p.is_alive()]
            for pet in pets:
                pet.current_health = max(pet.current_health,
                                         min(pet.health, pet.current_health + pet.health * self.heals_pct_max / 100.0))
            if pets:
                message = f"{caster.name} uses {self.name}: {', '.join(p.name for p in pets)} repaired."
        events = getattr(self, "_last_threat_events", None) or []
        healed = sum(ev[1] for ev in events if len(ev) >= 3 and not ev[2] and ev[1])
        allies = [m for m in (getattr(party, "members", party) or []) if m is not None and m.is_alive()]
        if self.second_try_lands is False and " misses " in f" {message} " and any(
                getattr(e, "second_try_lands", False) for e in (getattr(caster, "active_effects", None) or [])):
            caster._next_cast_sure = True
            message = f"{message} The next one will not be refused."
        if any(len(ev) >= 3 and ev[2] and ev[0] is not None and not ev[0].is_alive() for ev in events) and any(
                getattr(e, "turn_on_kill", False) for e in (getattr(caster, "active_effects", None) or [])):
            # Added (as self_turn above): the killing blow's own turn is consumed after this.
            from config import TURN_THRESHOLD as _TT
            caster.turn_meter = getattr(caster, "turn_meter", 0.0) + _TT
            message = f"{message} {caster.name} is already moving again."
        # A HEAL THAT KEEPS GROWING (Wave 4, Anjali's Sworn passive): every direct heal she
        # casts leaves a slow heal over time on whoever it landed on, a share of the heal a turn.
        grow = caster.get_talent_effect("heal_leaves_hot_pct", 0.0) if hasattr(caster, "get_talent_effect") else 0.0
        if grow and healed > 0 and self.effect_type == "heal":
            # a heal's events name nobody, so the healing is shared out over who it was aimed at
            aimed = [single] if single is not None else (
                [m for m in (target if isinstance(target, (list, tuple)) else allies) if m is not None])
            aimed = [m for m in aimed if m.is_alive() and not getattr(m, "is_monster", False)]
            before = getattr(self, "_target_health_before", None)
            for who in aimed:
                amount = healed / len(aimed)
                if single is not None and before is not None:
                    amount = max(0, single.current_health - before)     # what landed, not the overheal
                if amount <= 0:
                    continue
                who.apply_status_effect(StatusEffect(
                    f"{self.ability_id}_growth", "Slow Growth", EffectType.HOT, 4,
                    potency=max(1, int(amount * grow)), source_name=caster.name, real_time_seconds=None))
        if self.self_damage_pct_of_heal and healed > 0:
            price = int(healed * self.self_damage_pct_of_heal / 100.0)
            if price > 0:
                caster.current_health = max(1, caster.current_health - price)
                message = f"{message} It costs {caster.name} {price} health."
        if self.self_debuff and hasattr(caster, "apply_status_effect"):
            from combat.status_effects import StatusEffect, EffectType
            caster.apply_status_effect(StatusEffect(
                f"{self.ability_id}_price", self.name, EffectType.DEBUFF,
                int(self.self_debuff.get("turns", 3)), stat_mods=dict(self.self_debuff.get("mods") or {}),
                source_name=caster.name, real_time_seconds=None))
        if self.overheal_shared and single is not None and healed > 0:
            before = getattr(self, "_target_health_before", None)
            if before is not None:
                spare = int(healed - max(0, single.current_health - before))
                others = [m for m in allies if m is not single and m.current_health < m.health]
                if spare > 0 and others:
                    each = spare / len(others)
                    for m in others:
                        m.heal(each)
                    message = f"{message} The {spare} {single.name} did not need is shared out."
        if self.party_resource_pct:
            for m in allies:
                # THE ALLY'S OWN RESOURCE: mana for a caster, rage or energy for the rest. It read mana
                # alone, so Iker's Whistle ("gives back 20% of their resource") gave a Warrior nothing.
                kind = None
                try:
                    kind = get_class_resource(m.char_class, m)
                except Exception:
                    pass
                if kind is not None and kind != ResourceType.MANA and hasattr(m, "gain_resource"):
                    top = m.get_resource_max(kind) or 0
                    if top:
                        m.gain_resource(kind, int(top * self.party_resource_pct / 100.0))
                    continue
                top = getattr(m, "mana", 0) or 0
                if top and hasattr(m, "current_mana"):
                    m.current_mana = min(top, m.current_mana + int(top * self.party_resource_pct / 100.0))
        if self.restore_buff_each:
            back = sum(m.restore_expired_buffs(99, limit=1) for m in allies if hasattr(m, "restore_expired_buffs"))
            if back:
                message = f"{message} {back} lapsed effect{'s' if back != 1 else ''} restored."
        if self.on_kill_repeat_pct:
            hits = [(ev[0], ev[1]) for ev in events if len(ev) >= 3 and ev[2] and ev[0] is not None and ev[1]]
            killed = [who for who, _ in hits if not who.is_alive()]
            if killed and hits:
                again = int(sum(a for _, a in hits) / len(hits) * self.on_kill_repeat_pct / 100.0)
                school = self._resolve_damage_school(caster)
                school = school if isinstance(school, str) else "fire"
                row = target if isinstance(target, (list, tuple)) else [target]
                burned = [t for t in row if t is not None and t.is_alive()]
                for t in burned:
                    t.take_damage(again, school, attacker_level=getattr(caster, "level", None), attacker=caster)
                if burned:
                    message = f"{message} {killed[0].name} falls and the row burns again for {again}."
        if self.self_stun_turns and hasattr(caster, "apply_status_effect"):
            from combat.status_effects import StatusEffect, EffectType
            caster.apply_status_effect(StatusEffect(
                f"{self.ability_id}_recoil", self.name, EffectType.DEBUFF, int(self.self_stun_turns),
                is_stun=True, source_name=caster.name, real_time_seconds=None))
            message = f"{message} {caster.name} is stunned by the effort."
        if self.swaps_rows and single is not None and single is not caster:
            from combat import rows as _rows
            from combat.status_effects import StatusEffect, EffectType
            mine, theirs = _rows.row_of(caster), _rows.row_of(single)
            if mine != theirs:
                for who, row in ((caster, theirs), (single, mine)):
                    effects = who._effects()
                    effects[:] = [e for e in effects if e.effect_id != "row_swap"]
                    who.apply_status_effect(StatusEffect(
                        "row_swap", self.name, EffectType.BUFF, 99,
                        stat_mods={"forced_front" if row == _rows.FRONT_ROW else "forced_back": 1},
                        source_name=caster.name, real_time_seconds=None))
                message = f"{message} {caster.name} and {single.name} trade places."
        bought = getattr(self, "_health_turned_to_mana", 0)
        if bought:
            self._health_turned_to_mana = 0
            message = f"{caster.name} pays {bought} health and takes {bought} mana for it."
        if self.heals_party_pct_max and party:
            for ally in party:
                if ally.is_alive():
                    ally.heal(ally.health * self.heals_party_pct_max / 100.0)
        if self.grants_turn and target is not None and not isinstance(target, (list, tuple)) \
                and target is not caster and getattr(target, "is_alive", lambda: False)():
            from config import TURN_THRESHOLD
            target.turn_meter = max(getattr(target, "turn_meter", 0.0), TURN_THRESHOLD)
            message = f"{message} {target.name} is ready to act."
        if self.drains_pct:
            # A DRAIN: the caster takes back a share of what this cast dealt (Warlock's Drain Life, 100). Kyle,
            # 15 Nov 2026, from a friend's playtest: "Drain life doesn't take life". It was plain Shadow damage.
            dealt = sum(amount for who, amount, is_damage in getattr(self, "_last_threat_events", [])
                        if is_damage and who is not None and who is not caster)
            if dealt > 0 and caster.is_alive():
                before = caster.current_health
                caster.heal(dealt * self.drains_pct / 100.0)
                got = int(caster.current_health - before)
                if got > 0:
                    message = f"{message} {caster.name} drains {got} health."
        if self.heals_lowest_ally_pct and party:
            dealt = sum(amount for who, amount, is_damage in getattr(self, "_last_threat_events", [])
                        if is_damage and who is not None)
            hurt = [m for m in party if m.is_alive() and m.current_health < m.health]
            if dealt > 0 and hurt:
                ally = min(hurt, key=lambda m: m.current_health / max(1, m.health))
                before = ally.current_health
                ally.heal(dealt * self.heals_lowest_ally_pct / 100.0)
                got = int(ally.current_health - before)
                if got > 0:
                    message = f"{message} {ally.name} is healed for {got}."
        return message

    def _apply_stat_rider(self, caster, target):
        """A damage or healing ability's stat_mods, applied as a short buff or debuff.

        Only "buff" and "debuff" abilities ever applied their stat_mods. Thirteen abilities
        that hit or heal AND carry mods - Widowmaker ("healing received -50%"), Terrasurge
        ("armor -50%"), Volt ("haste -40%"), Moonwater Blessing ("+30 armor") - did the damage
        or the heal and silently dropped the rest. Found 12 Nov by the dead-stat audit.

        Lands only on what the ability actually connected with (a miss carries no rider), for
        the ability's own duration and never less than RIDER_MIN_TURNS.
        """
        mods = {k: v for k, v in (self.stat_mods or {}).items() if k != "taunt"}
        if not mods:
            return
        if self.hit_debuff:
            # sized at the rank's level like a plain debuff's (Frost Shock, 3 Dec 2026), not the flat authored few
            mods = {k: v for k, v in self._rider_mods().items() if k != "taunt"}
        is_damage = self.effect_type in self._RIDER_DAMAGE_TYPES
        if self.effect_type == "dispel" and self.target_type in ("enemy", "enemy_aoe", "all_enemies"):
            # A strip that also weakens ("removes two buffs and reduces its armour by 30%"):
            # the mods go on whatever was targeted, as a debuff.
            from combat.status_effects import StatusEffect, EffectType
            for foe in self._hostile_recipients(target):
                if foe is not None and foe.is_alive():
                    foe.apply_status_effect(StatusEffect(
                        f"{self.ability_id}_rider", self.name, EffectType.DEBUFF,
                        max(self.RIDER_MIN_TURNS, int(self.duration or 0)), stat_mods=dict(mods),
                        source_name=getattr(caster, "name", ""), real_time_seconds=None))
            return
        if not is_damage and self.effect_type != "heal":
            return
        from combat.status_effects import StatusEffect, EffectType
        turns = max(self.RIDER_MIN_TURNS, int(self.duration or 0))

        def give(holder, kind, which):
            if holder is None or not which or not hasattr(holder, "apply_status_effect"):
                return
            if hasattr(holder, "is_alive") and not holder.is_alive():
                return
            holder.apply_status_effect(StatusEffect(
                f"{self.ability_id}_rider", self.name, kind, turns, stat_mods=dict(which),
                source_name=getattr(caster, "name", ""), real_time_seconds=None))

        own = {k: v for k, v in mods.items() if k in self._RIDER_CASTER_KEYS}
        rest = {k: v for k, v in mods.items() if k not in self._RIDER_CASTER_KEYS}
        give(caster, EffectType.BUFF, own)
        hit = [ev[0] for ev in (getattr(self, "_last_threat_events", None) or [])
               if len(ev) >= 2 and ev[0] is not None and ev[1] and ev[0] is not caster
               and (len(ev) < 3 or ev[2])]
        if self.effect_type in ("dot", "spell_dot") and not hit:
            # A pure DoT deals nothing on the cast itself, so there is no hit to read: it
            # rides on whoever is now carrying the DoT.
            hit = [t for t in self._hostile_recipients(target)
                   if any(e.effect_id == self.ability_id for e in t._effects())]
        if is_damage:
            for victim in dict.fromkeys(hit):
                give(victim, EffectType.DEBUFF, rest)
        else:
            recipients = [target] if target is not None and not isinstance(target, (list, tuple)) else list(target or [caster])
            for ally in recipients:
                give(ally, EffectType.BUFF, rest)

    def _effective_resource_type(self, caster):
        """The resource_type this cast should actually spend/check,
        resolving dynamically when the ability is gated to multiple
        forms with DIFFERENT resource pools (e.g. druid_swipe_cat -
        requires_form=["cat","bear","dire_bear"], but Cat draws Energy
        while Bear/Dire Bear draw Rage). Real bug found and fixed here
        (Kyle, 2026-09-06): swipe_cat's resource_type was hardcoded to
        "energy" in JSON, so a Bear-form Druid (current_energy=0 since
        shifting resets the pool they left) could never cast it at all -
        always "not enough energy" despite being in a form the ability
        explicitly allows.

        Falls back to self.resource_type unchanged for the overwhelming
        majority of abilities (single-form-gated or not form-gated at
        all), where the static JSON value is already correct and this
        is a no-op lookup."""
        if (isinstance(self.requires_form, list) and len(self.requires_form) > 1
                and hasattr(caster, "current_form") and caster.current_form):
            from combat.forms import resource_for_form
            form_resource = resource_for_form(caster.current_form)
            if form_resource is not None:
                return form_resource
        return self.resource_type

    spends_all = False
    per_stack_damage = 0.0
    per_stack_norm = 4
    _spent_stacks = 0

    def _spend_all_factor(self):
        """The damage factor from stacks this cast spent (1.0 for anything that isn't a spend-all spender)."""
        if not self.spends_all or not self.per_stack_damage:
            return 1.0
        n = self._spent_stacks
        return (1.0 + self.per_stack_damage * n) / (1.0 + self.per_stack_damage * self.per_stack_norm)

    def _has_resource(self, caster, cost=None):
        """Check if caster has enough of this ability's resource.

        Fully generic: routes through Character.get_resource(), which covers
        both the dedicated attributes (Rage/Energy/Mana/Health) and the
        dict-backed CoA resources (Static, Insanity, Deathfire, ...). Monsters
        and anything else without the generic API are treated as always able
        to pay, so enemy ability use never crashes on a missing pool.

        secondary_cost is checked here too, so a finisher that cannot be
        paid for is unaffordable everywhere at once - is_usable_by() calls
        this exact method, which is what keeps the hotbar from rendering a
        green "ready" button for an ability the caster cannot cast.
        """
        if cost is None:
            cost = self.cost
        if not hasattr(caster, "get_resource"):
            return True
        resource_type = self._effective_resource_type(caster)
        # Health is special: spending it must never be lethal.
        if resource_type == ResourceType.HEALTH:
            affordable = caster.current_health > cost
        else:
            affordable = caster.get_resource(resource_type) >= cost
        return affordable and self._has_secondary_resource(caster)

    def _secondary_resource_type(self, caster):
        """The caster's SECONDARY resource, or None if they have one pool.

        Read off the caster rather than the ability, because a finisher
        belongs to a class, and that class's second pool is what it spends -
        the ability data only says HOW MUCH.
        """
        getter = getattr(caster, "get_secondary_resource_type", None)
        return getter() if getter else None

    def _has_secondary_resource(self, caster):
        """True if the caster can pay this ability's secondary_cost.

        WHY THIS EXISTS. Until now an ability could cost exactly one
        resource, which is fine for every CoA builder/spender - a
        Stormbringer builder pays Mana and banks Static, and the payoff pays
        Static INSTEAD of Mana, so one cost field covers both. It does not
        cover a combo-point finisher, which pays in BOTH currencies at once:
        real WoW Eviscerate costs 35 Energy *and* consumes the combo points
        you built. With a single cost field, a Rogue finisher could charge
        Energy or Combo but not both, and charging Combo alone would make
        Energy irrelevant to the only buttons that matter.

        Kyle's call, 5 Nov 2026: the Rogue gets combo points, because 13 of
        the 83 real Rogue talents are written in terms of them (Relentless
        Strikes, Seal Fate, Setup, Initiative, Premeditation, Honor Among
        Thieves...) and a Rogue without them is not a Rogue.

        Absent or zero means no secondary cost, so every ability authored
        before this field existed behaves exactly as it did.
        """
        if not self.secondary_cost:
            return True
        if not hasattr(caster, "get_resource"):
            return True
        secondary = self._secondary_resource_type(caster)
        if secondary is None:
            # The ability asks for a second pool its caster does not have.
            # Treated as free rather than uncastable: a recruit or monster
            # borrowing a class's ability should not be bricked by it, and
            # tools/qa_secondary_costs.py reports the mismatch statically.
            return True
        return caster.get_resource(secondary) >= self.secondary_cost

    def _consume_resource(self, caster, cost=None):
        """Consume this ability's resource, then apply any generation."""
        if cost is None:
            cost = self.cost
        self._cast_rune_school = None
        if hasattr(caster, "spend_resource"):
            resource_type = self._effective_resource_type(caster)
            if resource_type == ResourceType.HEALTH:
                caster.current_health -= cost
            else:
                caster._last_spent_runes = []
                caster.spend_resource(resource_type, cost)
                if resource_type == ResourceType.RUNES:
                    # A SPENDER TAKES ITS RUNES' ELEMENT (Kyle, 3 Dec 2026)
                    from combat.rune_elements import school_of
                    self._cast_rune_school = school_of(getattr(caster, "_last_spent_runes", None))

            # Spend the secondary pool AFTER the primary, and only if the
            # caster actually has that pool - see _has_secondary_resource
            # for why a mismatch is free rather than fatal.
            if self.secondary_cost:
                secondary = self._secondary_resource_type(caster)
                if secondary is not None:
                    caster.spend_resource(secondary, self.secondary_cost)

        self._generate_resource(caster)

    def _refund_failed_cast(self, caster, cost=None, refuse=True):
        """Undo use()'s resource-spend and cooldown-set for a cast that
        ultimately did nothing (currently only Swiftmend-style
        consumes_hot abilities with no qualifying HoT present).

        use() deducts the cost and sets turns_remaining BEFORE calling
        _apply_effect() - by design, so a partially-resolved cast (e.g.
        one that hits some but not all AoE targets) still pays its cost.
        But a consumes_hot ability with nothing to consume affects
        nobody and nothing, so charging for it and starting its cooldown
        would punish the player for a button press that had zero effect.
        Not a general-purpose "cancel any ability" - only meant for this
        specific all-or-nothing failure case.
        """
        if cost is None:
            cost = self.cost
        if hasattr(caster, "gain_resource") and self.resource_type != ResourceType.HEALTH:
            caster.gain_resource(self.resource_type, cost)
        elif self.resource_type == ResourceType.HEALTH:
            caster.current_health += cost
        self.turns_remaining = 0
        # use() reports the cast as refused, so the turn is not spent - except where the cast still carries other
        # payloads that land (a dispel with nothing to remove can still shred armour and heal: refuse=False)
        self._refunded = bool(refuse)

    def _generate_resource(self, caster):
        """
        Award this ability's `generates` resource, if any.

        This is what makes CoA's builder/spender classes work. A Stormbringer
        spends Mana on a builder to bank Static, then spends Static on a
        payoff - so an ability needs to be able to pay in one currency and
        produce another. `generates` is {"resource": "static", "amount": 20}.
        """
        if not self.generates or not hasattr(caster, "gain_resource"):
            return 0
        resource = self.generates.get("resource")
        amount = self.generates.get("amount", 0)
        if not resource or amount <= 0:
            return 0
        if resource == "runes":
            # the rune's element: the caster's own, the ability's, their Weapon Engraving's, or the cycle
            from combat.rune_elements import builder_element
            element = builder_element(self, caster)
            caster._next_rune_element = element
            self._cast_rune_school = element          # an "attunement" builder hits as the rune it makes
            try:
                return caster.gain_resource(resource, amount)
            finally:
                caster._next_rune_element = None
        return caster.gain_resource(resource, amount)

    def _recipients(self, caster, target):
        """
        Resolve who a friendly effect actually lands on.

        Always returns a non-empty list, so callers never have to special-case
        a missing target. `target` may be a single combatant or a list (the
        combat screen passes a list for party-wide abilities).
        """
        if self.target_type == "self":
            return [caster]

        if self.target_type == "pet":
            return list(getattr(self, "_pet_targets", None) or []) or [caster]

        if self.target_type == "party":
            if isinstance(target, (list, tuple)) and target:
                return [t for t in target if t is not None] or [caster]
            # No party context supplied (e.g. a 1v1 engine or a direct unit
            # test) - degrade to the caster rather than silently no-op.
            return [caster]

        # "ally": a single friendly target, defaulting to the caster.
        if isinstance(target, (list, tuple)):
            return [target[0]] if target else [caster]
        return [target if target is not None else caster]

    def _hostile_recipients(self, target):
        """Who a hostile effect lands on - see _hostile_recipients_raw - minus bosses, for an
        ability that says it does not work on them."""
        out = self._hostile_recipients_raw(target)
        if self.spares_bosses:
            out = [t for t in out if not getattr(t, "is_boss", False)]
        return out

    def _hostile_recipients_raw(self, target):
        """
        Resolve who a HOSTILE effect (damage/dot/debuff) actually lands on.

        Mirrors _recipients() but for the enemy side: "enemy" hits exactly
        the single target passed in (or the first of a list, for callers
        that always pass a list); "enemy_aoe" hits every living enemy
        passed in. Previously there was no AoE concept at all here, so an
        ability like Arcane Explosion or Chain Lightning - unambiguously
        AoE by name and flavor - could only ever hit the one enemy handed
        to use(), identical to a single-target nuke.

        Always returns a list (possibly empty, if target is None/empty),
        so callers can loop over the result uniformly instead of branching
        on single-vs-list.
        """
        # all_enemies means ALL of them, with no max_targets cap - that is
        # the whole difference from enemy_aoe, which is a limited cleave.
        #
        # This fell through to the single-target branch below and hit only
        # target[0], so eleven abilities silently affected exactly one
        # enemy: nine personal-kit abilities and, worse, the two RACIALS
        # that are AoE by definition in the game they come from - War Stomp
        # stunned one target and Arcane Torrent silenced one. Nothing in a
        # log or a tooltip disagreed; the ability fired, named itself, and
        # landed on the first enemy in the list.
        if self.target_type in ("enemy_aoe", "all_enemies"):
            if isinstance(target, (list, tuple)):
                living = [t for t in target if t is not None and t.is_alive()]
            else:
                living = [target] if target is not None else []
            if self.target_type == "all_enemies":
                if self.same_kind_only and living:
                    from world.creature_types import creature_type_of
                    kinds = [creature_type_of(t) for t in living]
                    named = max(dict.fromkeys(kinds), key=kinds.count)   # ties: first seen
                    living = [t for t, k in zip(living, kinds) if k == named]
                    self.last_named_kind = named
                return living
            # max_targets (see Ability.__init__) caps a limited-cleave
            # ability to its real target count instead of hitting every
            # living enemy - the explicitly-targeted unit (whichever
            # element the caller put first, by convention "your target")
            # is always included, with the cap applied to the whole list
            # afterward so a 2-target cleave against a single remaining
            # enemy still just hits that one enemy rather than erroring.
            if self.max_targets and len(living) > self.max_targets:
                living = living[:self.max_targets]
            return living

        if isinstance(target, (list, tuple)):
            return [target[0]] if target else []
        return [target] if target is not None else []

    def _lowest_hp_allies(self, caster, party, count=1):
        """Pick the `count` neediest living allies, ranked by HP percentage
        (current/max) ascending - same priority _lowest_hp_ally uses for a
        single target, just returning a list of the N worst-off instead of
        just the worst. Backing implementation for both _lowest_hp_ally
        (count=1) and Icy Penance's 3-target smart-heal.
        """
        candidates = [caster]
        if party:
            candidates = [p for p in party if p is not None and getattr(p, "is_alive", lambda: True)()] or [caster]
        ranked = sorted(candidates, key=lambda c: getattr(c, "current_health", 0) / max(1, getattr(c, "health", 1)))
        return ranked[:max(1, count)]

    def _lowest_hp_ally(self, caster, party):
        """Pick the single neediest living ally. Thin wrapper around
        _lowest_hp_allies(count=1) kept as its own method since it's the
        common case and reads cleaner at call sites than indexing a list.
        """
        return self._lowest_hp_allies(caster, party, count=1)[0]

    def _apply_smart_heal(self, caster, party, heal_value):
        """Apply Cryotherapist's healing side effect and return a short
        " healing X for N!" clause to append to a combat log line.

        Scope depends on self.heal_scope:
          "lowest_ally" (default) - smart-heals the single neediest ally
              (by HP%), matching Cryobolt/Cryolance's per-cast proc.
          "party" - heals every living ally for the same amount each,
              matching Frostfall's capstone (its damage is already AoE, so
              the heal follows suit rather than singling one person out).

        Shared by effect_type="damage_and_heal" (Frostfall) and
        cryo_converted spell_damage abilities (Frostbolt/Ice Lance once the
        Cryobolt/Cryolance talent is spent) so every path computes healing
        power scaling identically instead of copies drifting apart.
        """
        heal_amt = self._roll_variance(
            int(heal_value + _heal_power(caster) * _scaling_coef(self, "heal", caster)), caster, heal=True)
        # recipient stays None here: _apply_smart_heal has not chosen its
        # target yet (it picks the most wounded ally below), so a
        # recipient-conditional healing talent cannot apply to a smart heal.
        heal_amt = int(heal_amt * self._damage_multiplier(caster, "healing"))

        # Smart heals crit too - same change as the direct-heal branch, see
        # the long note there. target is None at this point (the recipient
        # has not been chosen yet), which _roll_crit handles: it only reads
        # the TARGET for crit-avoidance, and None simply means no avoidance.
        is_crit, crit_mult = self._roll_crit(caster, None, "healing")
        if is_crit:
            heal_amt = int(heal_amt * crit_mult)
            self._last_crit = True

        if self.heal_scope == "party":
            recipients = party if party else [caster]
            recipients = [p for p in recipients if p is not None and getattr(p, "is_alive", lambda: True)()] or [caster]
            for r in recipients:
                r.heal(heal_amt)
                self._last_threat_events.append((None, heal_amt, False))
            names = ", ".join(r.name for r in recipients)
            return names, heal_amt, len(recipients)

        if isinstance(self.heal_scope, int):
            recipients = self._lowest_hp_allies(caster, party, count=self.heal_scope)
            for r in recipients:
                r.heal(heal_amt)
                self._last_threat_events.append((None, heal_amt, False))
            names = ", ".join(r.name for r in recipients)
            return names, heal_amt, len(recipients)

        heal_target = self._lowest_hp_ally(caster, party)
        heal_target.heal(heal_amt)
        self._last_threat_events.append((None, heal_amt, False))
        return heal_target.name, heal_amt, 1

    def _apply_earthen_attunement_shred(self, caster, target):
        """Earthen Attunement (Shaman Tank talent): while Earthen Guardian
        is active, dealing physical damage reduces the target's Attack
        Power. Only fires for casters that actually have ranks in it AND
        currently have the stance active - get_talent_effect naturally
        returns 0 for anyone without both (see Character.get_talent_effects'
        guardian_stance_active-gated fold of earthen_attunement_ap_shred),
        so this is a safe no-op call for every other class/caster in the
        game, not just Shaman.

        Applied as a genuine DEBUFF StatusEffect on the target (stacks by
        refreshing duration each hit like most debuffs here, doesn't stack
        multiple copies) rather than mutating target.attack_power directly -
        attack_power is a derived stat recomputed from the bonus pool on
        every _recalculate_derived_stats() call, so a direct mutation would
        just get silently overwritten the next time anything recalculates.
        """
        shred = 0.0
        if hasattr(caster, "get_talent_effect"):
            shred = caster.get_talent_effect("earthen_attunement_ap_shred", 0.0) or 0.0
        if shred <= 0 or not hasattr(target, "apply_status_effect"):
            return
        effect = StatusEffect(
            effect_id="earthen_attunement_shred", name="Earthen Attunement",
            effect_type=EffectType.DEBUFF, duration=3,
            stat_mods={"attack_power": -int(shred)}, source_name=caster.name,
            real_time_seconds=None,
        )
        target.apply_status_effect(effect)

    def _apply_heal_effect(self, caster, target, cost=None, party=None):
        """The actual heal logic, factored out of effect_type="heal" so a
        form-reactive ability (Venomancer's Serpent's Fang: damage
        unshifted, heal while Vizier-shifted - see the heal_in_form
        dispatch at the top of _apply_effect) can reuse it without
        duplicating the Swiftmend-consume/party-recipients logic.
        """
        if not target:
            return f"{caster.name} casts {self.name}!"

        if self.consumes_hot:
            # Swiftmend: find the first active HoT on the target whose
            # effect_id matches one of consumable_hot_ids, heal for
            # that HoT's remaining total (potency * duration - i.e.
            # "the rest of what it would have healed"), then remove
            # it. If no qualifying HoT is present, the cast fails
            # outright - Swiftmend has nothing to consume, matching
            # the real spell's requirement.
            consumable = None
            for effect in target._effects():
                if effect.effect_id in self.consumable_hot_ids:
                    consumable = effect
                    break
            if consumable is None:
                # Refund - use() already deducted the cost and set the
                # cooldown before calling _apply_effect, so a failed
                # consume must give both back rather than punishing
                # the player for a cast that did nothing.
                self._refund_failed_cast(caster, cost=cost)
                return (f"{self.name} requires an active Rejuvenation or "
                        f"Regrowth on {target.name} - nothing to consume!")

            # tick_potency(), not bare potency: "the rest of what it would
            # have healed" has to agree with what the HoT actually heals per
            # tick, and potency is stored per-stack. Consuming a 3-stack HoT
            # off a bare potency would pay out a third of what the player
            # watched it ticking for.
            remaining_total = max(1, consumable.tick_potency() * max(0, consumable.duration))
            heal_amt = int(remaining_total * self._damage_multiplier(caster, "healing", recipient=target))
            target.heal(heal_amt)
            self._last_threat_events.append((None, heal_amt, False))
            target._effects().remove(consumable)
            return (f"{caster.name} consumes {consumable.name} on {target.name}, "
                    f"instantly healing for {heal_amt}!")

        # Healing now scales with Healing Power (derived stat) instead
        # of raw Spirit directly - same principle as spell_damage
        # above. Healing Power = Spirit*2 + INT*0.2 (base) + gear rolls.
        heal_amt = self._roll_variance(
            int(self.effect_value + _heal_power(caster) * _scaling_coef(self, "heal", caster)), caster, heal=True)
        heal_amt = int(heal_amt * self._damage_multiplier(caster, "healing", recipient=target))

        # HEALS CRIT. Kyle, 5 Nov 2026: "spells should be able to crit!"
        #
        # Until now _roll_crit was called ONLY from the four damage branches
        # and never from the healing path, so healing crits did not exist -
        # which silently killed every talent that tried to buy healing crit
        # chance. tools/qa_ability_scoped_fields.py found 19 of them across
        # the project, including three in Druid Restoration alone (Nature's
        # Bounty and Improved Regrowth both wanted _crit on a heal).
        #
        # Uses school="healing", which _roll_crit resolves to
        # crit_chance_spell - the right stat for a healer, and the one
        # ability_<id>_crit already adds into at line ~1354. That means
        # per-ability healing crit talents now work with no further change.
        #
        # Sets self._last_crit like the damage branches do, so a crit heal
        # fires ProcTrigger.ON_CRIT. That is deliberate: Living Seed's real
        # WotLK text triggers off a critical HEAL, and it could not be built
        # before this existed.
        #
        # HOTS STILL DO NOT CRIT, matching dots - this is the direct-heal
        # branch only. A per-tick crit would need the same mechanism dots
        # lack, and Primal Gore/Pandemic are both still translated as flat
        # periodic damage for that reason.
        is_crit, crit_mult = self._roll_crit(caster, target, "healing")
        if is_crit:
            heal_amt = int(heal_amt * crit_mult)
            self._last_crit = True

        # target_type="party" (Circle of Healing, etc) passes a LIST of
        # combatants rather than one - the single-target path below
        # crashed on list.heal() not existing until this branch was
        # added. _recipients() already handles list-vs-single
        # normalization correctly for hot/buff; reuse it here instead
        # of hand-rolling a second copy of that logic.
        recipients = self._recipients(caster, target)

        # THE ACTUAL BUG THIS FIXES: every party-wide heal applied its
        # FULL effect_value to every recipient with zero reduction, unlike
        # AoE damage which has always had a real per-target penalty
        # (AOE_DAMAGE_MULTIPLIER, 0.6x) - so an AoE heal on a 5-person
        # party delivered 5x the total HP of a single-target heal for
        # roughly the same mana, a straight exploit confirmed by directly
        # comparing cost-per-point-healed across ST vs AoE heals of the
        # same class (Circle of Healing/Wild Growth/Mending Mist etc were
        # all at parity with their own class's ST heals, not a real
        # throughput tradeoff). Reuses the EXACT SAME multiplier AoE
        # damage already uses, applied only when this cast actually has
        # more than one recipient - a heal authored as "party" but cast
        # with a 1-person party (solo play, or only one person needs it)
        # still heals for full value, matching how enemy_aoe damage
        # against a single remaining enemy isn't penalized either.
        is_aoe_heal = len(recipients) > 1
        if is_aoe_heal:
            heal_amt = int(heal_amt * self.AOE_DAMAGE_MULTIPLIER)

        from world import runes as _runes
        renewed = []
        for r in recipients:
            # RENEWAL (a Capstone, world/runes.py): this heal becomes a HoT that heals more in all
            to_hot = _runes.heal_to_hot(caster)
            if to_hot:
                turns, mult = to_hot
                per = max(1, int(heal_amt * mult / turns))
                r.apply_status_effect(StatusEffect(
                    effect_id=f"rune_renewal_{self.ability_id}", name=f"{self.name} (Renewal)",
                    effect_type=EffectType.HOT, duration=turns, potency=per,
                    source_name=caster.name))
                renewed.append(f"{r.name} {per} a turn for {turns} turns")
                continue
            r.heal(heal_amt)
            self._last_threat_events.append((None, heal_amt, False))
        if renewed and len(renewed) == len(recipients):
            return f"{caster.name}'s {self.name} becomes a renewal: {', '.join(renewed)}!"

        # Real Stim Rounds splash (Kyle: confirmed from real playtime as
        # a Tinker healer - "augment the tinkerer to allow Repair shot
        # to heal the main target AND two of the lowest HP allies for
        # 30% of the heal shot spell"). Only fires for Repair Shot
        # itself while the caster has the real "tinker_stim_rounds"
        # buff active (loaded via the Stim Rounds ability, exclusive
        # with the other real Rounds) - every other heal ability
        # (Sanctify, Illumination, etc across other classes) also
        # routes through this same _apply_heal_effect method, so the
        # ability_id check keeps this Tinker-specific splash from
        # leaking onto every heal in the game.
        splash_names = []
        if (self.ability_id == "tinker_repair_shot"
                and hasattr(caster, "has_status_effect")
                and caster.has_status_effect("tinker_stim_rounds")):
            already_healed = set(recipients)
            splash_targets = [
                a for a in self._lowest_hp_allies(caster, party, count=3)
                if a not in already_healed
            ][:2]
            splash_amt = max(1, int(heal_amt * 0.30))
            for a in splash_targets:
                a.heal(splash_amt)
                self._last_threat_events.append((None, splash_amt, False))
                splash_names.append(a.name)

        if splash_names:
            names = ", ".join(r.name for r in recipients)
            splash_str = ", ".join(splash_names)
            return (f"{caster.name} casts {self.name} on {names} for {heal_amt} "
                    f"healing! Stim Rounds also heals {splash_str} for {splash_amt}!")
        if len(recipients) > 1:
            names = ", ".join(r.name for r in recipients)
            return f"{caster.name} casts {self.name}, healing {names} for {heal_amt} each!"
        return f"{caster.name} casts {self.name} on {recipients[0].name} for {heal_amt} healing!"

    def _apply_judgement_effect(self, caster, target, cost=None):
        """Judgement's real mechanic: consume the caster's active Seal
        (a BUFF StatusEffect on the caster whose `proc` dict includes an
        "on_judgement" sub-payload) and detonate that payload against the
        target as one guaranteed instant effect, then remove the Seal.

        A Seal with no on_judgement payload (or no active Seal at all)
        means nothing to detonate - the cast fails and refunds via
        _refund_failed_cast, same all-or-nothing pattern as Swiftmend
        with no qualifying HoT (see _apply_heal_effect's consumes_hot
        branch). This matches real WoW: Judgement without an active Seal
        simply cannot be cast.

        The on_judgement payload supports "damage" (flat bonus magic
        damage on top of Judgement's own effect_value, scaled by spell
        power the same way spell_damage already does) and "grant_resource"
        (e.g. a Seal that also banks a resource on Judgement) - deliberately
        a small, explicit set rather than routing through the full proc
        payload vocabulary (bonus_pct/extra_attack/apply_effect), since a
        Judgement detonation is a one-shot guaranteed effect, not a
        reactive trigger, and doesn't need chance/ICD semantics at all.
        """
        seal = None
        for effect in caster._effects():
            if effect.proc and effect.proc.get("on_judgement"):
                seal = effect
                break

        if seal is None:
            self._refund_failed_cast(caster, cost=cost)
            return f"{caster.name} has no Seal active to Judge!"

        recipients = self._hostile_recipients(target)
        if not recipients:
            self._refund_failed_cast(caster, cost=cost)
            return f"{caster.name} has no target to Judge!"
        t = recipients[0]

        on_judgement = seal.proc["on_judgement"]
        judge_school = self._resolve_damage_school(caster) or "magic"
        base_damage = self._roll_variance(
            int(self.effect_value + caster.get_effective_spell_power(judge_school) * 1.0),
            caster)
        seal_bonus = on_judgement.get("damage", 0)
        total_damage = int((base_damage + seal_bonus)
                           * self._damage_multiplier(caster, "spell", recipient=t))

        actual = t.take_damage(total_damage, judge_school, attacker_level=getattr(caster, "level", None), attacker=caster)
        self._last_threat_events.append((t, actual, True))

        grant = on_judgement.get("grant_resource")
        grant_msg = ""
        if grant and hasattr(caster, "gain_resource"):
            resource = grant.get("resource")
            grant_amt = grant.get("amount", 0)
            if resource and grant_amt > 0:
                gained = caster.gain_resource(resource, grant_amt)
                if gained:
                    grant_msg = f" {caster.name} gains {gained} {resource.replace('_', ' ').title()}!"

        caster._effects().remove(seal)
        return (f"{caster.name} judges {t.name} with {seal.name} for {actual} damage!"
                f"{grant_msg} {seal.name} is consumed.")

    def _apply_effect(self, caster, target, cost=None, party=None, engine=None):
        """Apply ability effect to target(s).

        `target` may be a single enemy (existing callers) or a list of all
        living enemies (new AoE-aware callers) - _hostile_recipients()
        normalizes either shape based on self.target_type, so single-target
        abilities keep working exactly as before even when a caller starts
        passing the full enemy list for every ability.

        Populates self._last_threat_events as a side effect: a list of
        (enemy_or_None, amount, is_damage) tuples for every point this call
        actually dealt damage or landed a heal, so use()/execute_ability can
        turn real numbers into threat afterward (see CombatEngine.
        gain_threat) without every effect_type branch needing to change its
        return signature. Reset at the top of every call - callers must
        read it immediately after use() returns, before the next cast
        overwrites it.
        """
        self._last_threat_events = []
        # Set True the moment ANY _roll_crit() call in this _apply_effect
        # invocation lands a crit (see the 4 call sites below) - read by
        # use()'s proc-firing block right after this method returns, to
        # decide whether to also fire ProcTrigger.ON_CRIT for this cast.
        # Reset here per-call for the same reason _last_threat_events is:
        # a stale True from a previous cast must never leak into this one.
        self._last_crit = False
        # Target-side stack consume (Starcaller's Scattered Stars). Done
        # ONCE here, at the top, with the resulting bonus parked on self for
        # the rest of this call - the same shape as _last_crit above and for
        # the same reason. Doing it inside _damage_multiplier instead would
        # re-consume for every recipient of an AoE, so a five-target
        # Starsweep would eat the stacks five times and pay the bonus only
        # on the first enemy.
        self._stack_bonus = self._consume_target_stacks(caster, target)
        # all_enemies is an AoE for every purpose this flag serves: the
        # per-target damage split, and the plural phrasing in the combat
        # log. Leaving it out meant War Stomp reported "incapacitates A"
        # while actually stunning the whole pack - the message naming one
        # target is exactly what made the single-target bug invisible for
        # so long.
        is_aoe = self.target_type in ("enemy_aoe", "all_enemies")
        aoe_mult = self.AOE_DAMAGE_MULTIPLIER if is_aoe else 1.0

        # Form-reactive dispatch (Venomancer's Serpent's Fang): a small set
        # of abilities behave as their normal effect_type unshifted, but
        # become a heal while the caster is in a specific form - confirmed
        # by Kyle as the SAME ability, not two separate spells (mirrors how
        # a real Druid's identity shifts by spec without needing two
        # different spell books). heal_in_form is a (form_id, target_type)
        # pair; when the caster's current_form matches, this call is
        # redirected to the "heal" branch below using the ability's own
        # effect_value/ranks for the heal amount, with `target` and
        # `target_type` swapped to the ally-facing shape for that one call.
        if self.heal_in_form and getattr(caster, "current_form", None) == self.heal_in_form[0]:
            original_target_type = self.target_type
            self.target_type = self.heal_in_form[1]
            try:
                return self._apply_heal_effect(caster, target, party=party)
            finally:
                self.target_type = original_target_type

        if self.consumes_seal:
            return self._apply_judgement_effect(caster, target, cost=cost)

        if self.effect_type in ("damage", "ranged_damage"):
            recipients = self._hostile_recipients(target)
            if recipients:
                import random
                hit_chance = getattr(caster, "hit_chance_physical", 100.0)
                # ranged_damage (the universal "Shoot" action - see
                # data/abilities/_universal.json) pulls its weapon roll
                # from the Ranged slot (bow/gun/thrown, weapon_type
                # "thrown") via get_weapon_damage_roll(use_ranged=True)
                # and scales off ranged_attack_power instead of the
                # main-hand attack_power - a real separate stat that
                # existed on Character since Phase 5c but had no
                # consumer anywhere until this action. Ordinary "damage"
                # abilities (every class's melee Attack, and everything
                # else that was already using this branch) are completely
                # unaffected - same main-hand roll + attack_power as
                # before.
                from combat import weapon_damage as _WD
                _ranged = self.effect_type == "ranged_damage" or _WD.uses_ranged_weapon(self, caster)
                if _ranged:
                    # The gun's own accuracy, not the main hand's borrowed
                    # name, and never the dual-wield penalty - Kyle, 6 Nov:
                    # "the gun should be impacted by hit chance associated
                    # with the gun and not with the fact it has two weapons."
                    # A SHOT ROLLS THE BOW (27 Nov 2026): Steady Shot, Aimed Shot and the other reach-"ranged"
                    # specials used to roll the melee weapon and melee attack power.
                    hit_chance = getattr(caster, "hit_chance_ranged", hit_chance)
                    weapon_dmg = caster.get_weapon_damage_roll(use_ranged=True) if hasattr(caster, "get_weapon_damage_roll") else 0
                    ap = getattr(caster, "ranged_attack_power", 0)
                    if hasattr(caster, "_last_offhand_part"):
                        caster._last_offhand_part = 0
                        caster._last_offhand_missed = False
                else:
                    # A SPECIAL DOES NOT PAY THE DUAL-WIELD PENALTY. One
                    # attack roll (the hit_chance above, which is the main
                    # hand's) decides the whole attack, and both weapons
                    # land with it. A white swing is the basic attack and
                    # keeps the off hand's own, much worse roll - see
                    # Character.get_weapon_damage_roll.
                    # (15 Nov 2026: a special's off hand lands whenever the attack lands - 100 - and a white swing's
                    # off hand rolls its own dual-wield chance against this target's level)
                    # BOTH WEAPONS ONLY WHEN THE ABILITY SAYS SO (Kyle, 15 Nov 2026: "are you accounting for proper
                    # abilities like stormstrike that hit for both weapons. Or a character with 2 weapons using
                    # attack and hitting twice ... Wildclaw with primalist is another example"). Every special used
                    # to add the off hand; in Classic a special is the main hand's (Sinister Strike, Heroic Strike)
                    # unless it strikes with both (Stormstrike, Mutilate, Wildclaw: strikes_both_weapons). The
                    # white swing always swings both hands, each rolling its own hit.
                    _both = self.is_basic_attack(caster) or bool(getattr(self, "strikes_both_weapons", False))
                    # a white swing's off hand rolls its own dual-wield chance against this target; a both-weapons
                    # special's off hand lands whenever the attack lands (one roll, Classic)
                    off_chance = (_hit_vs(caster, target, "white", None) if self.is_basic_attack(caster)
                                  else 100.0)
                    weapon_dmg = (caster.get_weapon_damage_roll(
                        include_offhand=_both, offhand_hit_chance=off_chance)
                        if hasattr(caster, "get_weapon_damage_roll") else 0)
                    ap = caster.attack_power
                # WEAPON SPEED ON SPECIALS (combat/weapon_damage.special_ratio): a slow weapon's Stormstrike rolls bigger
                # and its bar cost grows with it (CombatEngine), a fast one's smaller and sooner
                weapon_dmg = weapon_dmg * _WD.special_ratio(self, caster, _ranged)
                # THE PIPELINE (combat/weapon_damage.py): the weapon carries its share of the whole strike
                base_damage = int(_WD.strike(self, caster, weapon_dmg, ranged=_ranged))
                # WEAPON SPEED (combat/weapon_damage.py): a white swing lands as hard as its weapon is slow, and
                # spends the turn meter the same way (CombatEngine), so damage per bar spent doesn't move
                _swing = _WD.swing_ratio(caster, _ranged) if self.is_basic_attack(caster) else 1.0
                if _swing != 1.0:
                    base_damage = int(base_damage * _swing)
                    if hasattr(caster, "_last_offhand_part") and caster._last_offhand_part:
                        caster._last_offhand_part = int(caster._last_offhand_part * _swing)
                _phys_mult = self._damage_multiplier(caster, "physical", recipient=target) * aoe_mult
                base_damage = int(base_damage * _phys_mult)
                # the two hands, for the log and for a white swing whose main hand misses
                _oh_part = (getattr(caster, "_last_offhand_part", 0) or 0) if not _ranged else 0
                _oh_missed = bool(getattr(caster, "_last_offhand_missed", False)) if not _ranged else False
                _oh_note = (f" (off hand +{int(_oh_part * _phys_mult)})" if _oh_part
                            else (" (off hand misses)" if _oh_missed else ""))
                # THE OFF HAND KEEPS SWINGING (15 Nov 2026). A special is the main hand's (Classic), but in WoW the
                # off hand auto-attacks the whole time; here a swing costs a turn, so a dual-wielder's off hand
                # takes its own white swing beside every main-hand special - its own dual-wield miss roll, its own
                # crit, none of the special's bonus. Without it a dual-wielder was a two-hander with a smaller
                # weapon (Fury 734 a Cleave against Arms' 1,120 a Heroic Strike). Both-weapon strikes
                # (Stormstrike...) carry the off hand INSIDE the strike instead: it lands and crits with it.
                _oh_swing = None
                #: (target, damage) when the off hand lands this cast, for the off hand's own ON_WEAPON_SWING
                self._oh_landed = None
                if (self.effect_type == "damage" and not _ranged and not self.is_basic_attack(caster)
                        and not getattr(self, "strikes_both_weapons", False)
                        and hasattr(caster, "offhand_swing_roll")):
                    _oh_swing = caster.offhand_swing_roll(_hit_vs(caster, recipients[0], "white", 100.0))

                hit_lines = []
                any_hit = False
                first_hit_amount = None
                first_hit_crit = False
                for t in recipients:
                    # Hit Rating (Phase 5c): roll for a miss before computing damage.
                    # Casters/monsters without hit_chance_physical (e.g. Monster
                    # class) are treated as always hitting - only Character has
                    # a hit chance stat for now.
                    if random.uniform(0, 100) > _hit_vs(caster, t, "ranged" if _ranged else ("white" if self.is_basic_attack(caster) else "ability"), hit_chance):
                        # A WHITE SWING'S HANDS ARE INDEPENDENT: the main hand missed, the off hand may still land
                        if self.is_basic_attack(caster) and _oh_part and t is recipients[0]:
                            oh_damage = max(1, int(_oh_part * _phys_mult))
                            actual = t.take_damage(oh_damage, "physical", attacker_level=getattr(caster, "level", None),
                                                   attacker=caster)
                            if actual:
                                any_hit = True
                                if first_hit_amount is None:
                                    first_hit_amount = actual
                                self._last_threat_events.append((t, actual, True))
                                self._oh_landed = (t, actual)
                                hit_lines.append(f"{actual} to {t.name}" + _landed_note(t) + " (main hand misses, off hand lands)")
                                _oh_note = " (main hand misses, off hand lands)"
                                continue
                        hit_lines.append(f"misses {t.name}")
                    else:
                        is_crit, crit_mult = self._roll_crit(caster, t, "physical")
                        if is_crit:
                            self._last_crit = True
                        hit_damage = int(base_damage * crit_mult)
                        # the Gambler Capstone rolls weapon hits too (world/runes.py)
                        from world.runes import gamble as _gamble
                        hit_damage = _gamble(caster, hit_damage)
                        # a rune-spending weapon strike lands as its runes' element (Spellblades, Prismatic Blade)
                        _strike_school = (self._cast_rune_school if self.resource_type == ResourceType.RUNES
                                          and getattr(self, "_cast_rune_school", None) else "physical")
                        actual_damage = t.take_damage(hit_damage, _strike_school, attacker_level=getattr(caster, "level", None), attacker=caster)
                        if actual_damage == 0:
                            # Dodge/Parry (see Character.take_damage's
                            # avoidance roll) - the attack landed (passed
                            # the attacker's hit check above) but the
                            # defender fully avoided it. Every other damage
                            # path here floors at 1 via max(1, ...), so 0 is
                            # an unambiguous "avoided" signal, not a real
                            # zero-damage hit - must NOT count as any_hit or
                            # generate threat for a hit that didn't land.
                            hit_lines.append(f"is dodged/parried by {t.name}")
                        else:
                            hit_lines.append(f"{actual_damage} to {t.name}" + _landed_note(t) + (" (CRIT!)" if is_crit else ""))
                            any_hit = True
                            if first_hit_amount is None:
                                first_hit_amount = actual_damage
                                first_hit_crit = is_crit
                            self._last_threat_events.append((t, actual_damage, True))
                            self._apply_earthen_attunement_shred(caster, t)
                            if is_crit:
                                self._rune_echo(caster, t, base_damage, "physical", hit_lines)

                if _oh_swing is not None:
                    t0 = recipients[0]
                    if _oh_swing and t0.current_health > 0:
                        is_c, c_mult = self._roll_crit(caster, t0, "physical")
                        oh_dmg = max(1, int(_oh_swing * c_mult * (_phys_mult / max(aoe_mult, 1e-9))
                                            / max(1.0 + self._talent(caster, f"ability_{self.ability_id}_damage"), 1e-9)))
                        landed = t0.take_damage(oh_dmg, "physical", attacker_level=getattr(caster, "level", None),
                                                attacker=caster)
                        if landed:
                            self._last_threat_events.append((t0, landed, True))
                            self._oh_landed = (t0, landed)
                            _oh_note = f" (off hand swings +{landed}{', crit' if is_c else ''})"
                        else:
                            _oh_note = " (off hand dodged/parried)"
                    elif _oh_swing == 0:
                        _oh_note = " (off hand misses)"
                # a white swing or a both-weapons strike carries the off hand inside its hit: when that hit landed
                if self._oh_landed is None and _oh_part and any_hit:
                    self._oh_landed = (recipients[0], max(1, int(_oh_part * _phys_mult)))
                if is_aoe and len(recipients) > 1:
                    return f"{caster.name} uses {self.name} on {self._aoe_scope(recipients)} ({', '.join(hit_lines)}){_oh_note}!"
                if not any_hit:
                    return f"{caster.name}'s {self.name} misses {recipients[0].name}!{_oh_note}"
                _el = getattr(self, "_cast_rune_school", None) if self.resource_type == ResourceType.RUNES else None
                return (f"{caster.name} uses {self.name} on {recipients[0].name} for {first_hit_amount}"
                        f"{' ' + _el if _el else ''} damage!"
                        + (" (CRIT!)" if first_hit_crit else "") + _oh_note + self._echo_text(hit_lines))
            return f"{caster.name} uses {self.name}!"
        
        elif self.effect_type == "spell_damage":
            recipients = self._hostile_recipients(target)
            if recipients:
                import random
                hit_chance = getattr(caster, "hit_chance_spell", 100.0)

                # Spell damage now scales with Spell Power (derived stat), the
                # same way physical damage scales with Attack Power. Spell
                # Power itself comes from a small base-INT contribution
                # (0.2/point) plus gear's spell_power rolls - so a caster's
                # real damage growth is meant to come from gear at higher
                # levels, not from stacking INT alone. Wand damage (Phase 5b)
                # adds a small ranged-weapon component for casters with a
                # Wand equipped in the Ranged slot.
                wand_dmg = caster.get_weapon_damage_roll(use_ranged=True) if hasattr(caster, "get_weapon_damage_roll") else 0
                wand_dmg = int(wand_dmg * self.ranged_roll_mult)
                spell_damage_school = self._resolve_damage_school(caster) or "magic"
                sp_coef = _scaling_coef(self, "sp", caster)
                base_damage = self._roll_variance(
                    int(self.effect_value + caster.get_effective_spell_power(spell_damage_school) * sp_coef),
                    caster) + wand_dmg
                if self.self_stack:
                    base_damage = int(base_damage * (1.0 + self.self_stack.get("damage_per_stack", 0.15)
                                                     * self._own_stacks(caster)))
                    self._add_own_stack(caster)
                if self.spends_stacks and hasattr(caster, "_effects"):
                    # ARCANE BARRAGE SPENDS ARCANE BLAST'S CHARGES (3 Dec 2026): more damage for each, and they're gone
                    want = f"{self.spends_stacks.get('of')}_stack"
                    for _e in list(caster._effects()):
                        if _e.effect_id == want:
                            n = int(getattr(_e, "stacks", 1) or 1)
                            base_damage = int(base_damage * (1.0 + self.spends_stacks.get("damage_per_stack", 0.25) * n))
                            caster._discard_effect(_e)
                base_damage = int(base_damage * self._damage_multiplier(
                    caster, "spell", recipient=target) * aoe_mult)

                hit_lines = []
                any_hit = False
                first_hit_amount = None
                first_hit_crit = False
                for t in recipients:
                    if random.uniform(0, 100) > _hit_vs(caster, t, "spell", hit_chance):
                        hit_lines.append(f"misses {t.name}")
                    else:
                        is_crit, crit_mult = self._roll_crit(caster, t, "spell")
                        if is_crit:
                            self._last_crit = True
                        hit_damage = int(base_damage * crit_mult)
                        actual_damage = t.take_damage(hit_damage, spell_damage_school, attacker_level=getattr(caster, "level", None), attacker=caster)
                        hit_lines.append(f"{actual_damage} to {t.name}" + _landed_note(t) + (" (CRIT!)" if is_crit else ""))
                        any_hit = True
                        if first_hit_amount is None:
                            first_hit_amount = actual_damage
                            first_hit_crit = is_crit
                        self._last_threat_events.append((t, actual_damage, True))
                        if is_crit:
                            self._rune_echo(caster, t, base_damage, spell_damage_school, hit_lines)

                if is_aoe and len(recipients) > 1:
                    summary = f"{caster.name} casts {self.name} on {self._aoe_scope(recipients)} ({', '.join(hit_lines)})!"
                elif not any_hit:
                    summary = f"{caster.name}'s {self.name} misses {recipients[0].name}!"
                else:
                    # Real school name in the log (Fire/Frost/Nature/...)
                    # when this ability has been migrated to one, instead
                    # of the old generic "magic damage" wording that gave
                    # no hint why a Fireball got resisted differently than
                    # a Frostbolt would. Falls back to "magic" for
                    # abilities not yet assigned a real school - identical
                    # wording to before this existed.
                    resolved_school = self._resolve_damage_school(caster)
                    school_label = resolved_school if isinstance(resolved_school, str) else "magic"
                    summary = (f"{caster.name} casts {self.name} on {recipients[0].name} for {first_hit_amount} {school_label} damage!"
                               + (" (CRIT!)" if first_hit_crit else "") + self._echo_text(hit_lines))

                # Cryotherapist (Cryobolt/Cryolance talent): once converted,
                # Frostbolt/Ice Lance smart-heal the lowest-HP% ally on every
                # cast that connects, on top of their normal damage - see
                # Ability.cryo_converted and _apply_smart_heal. Guarded on
                # any_hit so a miss doesn't also grant a free heal.
                # THE HEAL IS PART OF THE DAMAGE DEALT, as both talents say ("Your Frostbolt also heals your
                # neediest ally for part of the damage it deals"). It used to be the cast's flat heal_value, which
                # Frostbolt never had - so a Cryotherapist's main spell healed for its healing-power share alone
                # and the spec measured 4-13x short of Kyle's "around 75%" of a healer (15 Nov 2026).
                if self.cryo_converted and any_hit:
                    _lv = getattr(caster, "level", 20) or 20
                    _share = self.CRYO_HEAL_SHARE + (self.CRYO_HEAL_SHARE_LOW - self.CRYO_HEAL_SHARE) * max(0, min(10, 20 - _lv)) / 10
                    cryo_base = (self.heal_value or 0) + int((first_hit_amount or 0) * _share)
                    heal_names, heal_amt, heal_count = self._apply_smart_heal(caster, party, cryo_base)
                    if heal_count > 1:
                        summary += f" Cryotherapist heals {heal_names} for {heal_amt} each!"
                    else:
                        summary += f" Cryotherapist heals {heal_names} for {heal_amt}!"

                # Stormbringer's Shock: also applies a 1-turn DoT worth a %
                # of the hit's damage (applies_dot_pct, e.g. 0.10 for 10%).
                # Bolted onto the base cast the same way cryo_converted
                # bolts a heal onto Frostbolt/Ice Lance above - Shock stays
                # ONE hotbar button, not two, matching Kyle's direction
                # (the earlier "Shock (Lingering Current)" as a separate
                # selectable ability was wrong and has been removed).
                if self.applies_dot_pct and any_hit and first_hit_amount:
                    dot_amount = max(1, int(first_hit_amount * self.applies_dot_pct))
                    dot_target = recipients[0] if not (is_aoe and len(recipients) > 1) else None
                    dot_recipients = recipients if (is_aoe and len(recipients) > 1) else ([dot_target] if dot_target else [])
                    for t in dot_recipients:
                        if hasattr(t, "apply_status_effect"):
                            dot_effect = StatusEffect(
                                effect_id=f"{self.ability_id}_dot", name=f"{self.name} (Lingering)",
                                # applies_dot_turns: burning ground that stays (Wave 4, Neil); Shock's is 1 turn
                                effect_type=EffectType.DOT, duration=int(self.applies_dot_turns or 1), potency=dot_amount,
                                damage_school=(self.damage_school if self.applies_dot_turns and isinstance(
                                    self.damage_school, str) else "magic"), source_name=caster.name,
                                real_time_seconds=None,
                            )
                            t.apply_status_effect(dot_effect)
                    _turns = int(self.applies_dot_turns or 1)
                    summary += (f" ({dot_amount} lingering damage over 1 turn)" if _turns == 1 else
                                f" (and it burns for {dot_amount} a turn for {_turns} turns)")

                return summary
            return f"{caster.name} casts {self.name}!"

        elif self.effect_type == "damage_and_heal":
            # Cryotherapist (Mage/Frost 4th tree): a single cast both damages
            # an enemy AND smart-heals the caster's lowest-HP ally, in one
            # action. Damage resolves exactly like spell_damage (same crit/
            # hit-chance/spell-power math); the heal is a flat effect_value
            # applied via Ability.heal_value so damage and healing scale off
            # separate numbers, mirroring how Cryotherapist's real design
            # (frost damage triggers a smaller, separate heal) works rather
            # than converting a fraction of the damage dealt.
            recipients = self._hostile_recipients(target)
            if recipients:
                import random
                hit_chance = getattr(caster, "hit_chance_spell", 100.0)
                wand_dmg = caster.get_weapon_damage_roll(use_ranged=True) if hasattr(caster, "get_weapon_damage_roll") else 0
                cryo_school = self._resolve_damage_school(caster) or "magic"
                base_damage = self._roll_variance(
                    int(self.effect_value + caster.get_effective_spell_power(cryo_school) * _scaling_coef(self, "sp", caster)),
                    caster) + wand_dmg
                base_damage = int(base_damage * self._damage_multiplier(
                    caster, "spell", recipient=target) * aoe_mult)

                hit_lines = []
                any_hit = False
                first_hit_amount = None
                first_hit_crit = False
                for t in recipients:
                    if random.uniform(0, 100) > _hit_vs(caster, t, "spell", hit_chance):
                        hit_lines.append(f"misses {t.name}")
                    else:
                        is_crit, crit_mult = self._roll_crit(caster, t, "spell")
                        if is_crit:
                            self._last_crit = True
                        hit_damage = int(base_damage * crit_mult)
                        actual_damage = t.take_damage(hit_damage, cryo_school, attacker_level=getattr(caster, "level", None), attacker=caster)
                        hit_lines.append(f"{actual_damage} to {t.name}" + _landed_note(t) + (" (CRIT!)" if is_crit else ""))
                        any_hit = True
                        if first_hit_amount is None:
                            first_hit_amount = actual_damage
                            first_hit_crit = is_crit
                        self._last_threat_events.append((t, actual_damage, True))

                heal_names, heal_amt, heal_count = self._apply_smart_heal(caster, party, self.heal_value)

                dmg_summary = ', '.join(hit_lines) if (is_aoe and len(recipients) > 1) else (
                    f"{first_hit_amount} damage to {recipients[0].name}" + (" (CRIT!)" if first_hit_crit else "") if any_hit else f"misses {recipients[0].name}"
                )
                heal_clause = f"healing {heal_names} for {heal_amt} each" if heal_count > 1 else f"healing {heal_names} for {heal_amt}"
                return f"{caster.name} casts {self.name}: {dmg_summary}, {heal_clause}!"
            return f"{caster.name} casts {self.name}!"

        elif self.effect_type == "damage_and_restore_mana":
            # Stormbringer's Discharge: spends Static (via normal cost/
            # resource_type, already deducted by use() before this runs) to
            # hit nearby enemies for Nature damage AND restore a % of the
            # caster's max Mana in one action. Distinct from damage_and_heal
            # (which heals an ALLY off a smart-heal pool) - this restores the
            # CASTER's own primary resource instead, which is Discharge's
            # whole identity as Stormbringer's "spend Static to keep casting"
            # relief valve. mana_restore_pct on the rank (0-100) drives the
            # restore amount; effect_value drives the damage as normal.
            recipients = self._hostile_recipients(target)
            mana_restored = 0
            if hasattr(caster, "gain_resource") and hasattr(caster, "get_resource_max"):
                max_mana = caster.get_resource_max(ResourceType.MANA)
                restore_amt = int(max_mana * (self.mana_restore_pct / 100.0))
                mana_restored = caster.gain_resource(ResourceType.MANA, restore_amt)

            if recipients:
                import random
                hit_chance = getattr(caster, "hit_chance_spell", 100.0)
                discharge_school = self._resolve_damage_school(caster) or "magic"
                base_damage = self._roll_variance(
                    int(self.effect_value + caster.get_effective_spell_power(discharge_school) * _scaling_coef(self, "sp", caster)),
                    caster)
                base_damage = int(base_damage * self._damage_multiplier(
                    caster, "spell", recipient=target) * aoe_mult)

                hit_lines = []
                for t in recipients:
                    if random.uniform(0, 100) > _hit_vs(caster, t, "spell", hit_chance):
                        hit_lines.append(f"misses {t.name}")
                    else:
                        is_crit, crit_mult = self._roll_crit(caster, t, "spell")
                        if is_crit:
                            self._last_crit = True
                        hit_damage = int(base_damage * crit_mult)
                        actual_damage = t.take_damage(hit_damage, discharge_school, attacker_level=getattr(caster, "level", None), attacker=caster)
                        hit_lines.append(f"{actual_damage} to {t.name}" + _landed_note(t) + (" (CRIT!)" if is_crit else ""))
                        self._last_threat_events.append((t, actual_damage, True))

                dmg_summary = ', '.join(hit_lines)
                return f"{caster.name} unleashes {self.name}: {dmg_summary}, restoring {mana_restored} mana!"
            return f"{caster.name} uses {self.name}, restoring {mana_restored} mana!"

        elif self.effect_type == "heal":
            return self._apply_heal_effect(caster, target, cost=cost, party=party)

        elif self.effect_type in ("dot", "spell_dot"):
            # Damage over time. The rank's effect_value is the TOTAL damage
            # across the whole duration; per-turn potency is that divided by
            # duration, so ranking up a DoT increases its damage without
            # silently also changing how long it lasts.
            recipients = self._hostile_recipients(target)
            if recipients:
                import random
                # Real school precedence: self.damage_school (a real
                # DamageSchool value, e.g. "shadow" for Curse of Agony)
                # wins when the ability was migrated to one; otherwise
                # fall back to the OLD "spell_dot"->magic / "dot"->physical
                # convention, so every DoT ability not yet given a real
                # school keeps behaving exactly as before this system
                # existed. school_for_stats controls which power stat
                # (spell power vs attack power) and hit-chance stat feeds
                # this DoT - a real school still counts as "magic-like"
                # for that purpose (Curse of Agony scales off Spell Power
                # like any other DoT, real school or not).
                #
                # ATTUNEMENT resolves ONCE here, at cast time - the
                # resulting DoT's school is then locked in for its whole
                # duration (see StatusEffect(damage_school=school) below),
                # matching real WoW: a DoT doesn't retroactively change
                # school if the caster's attunement cycles again mid-DoT.
                school = self._resolve_damage_school(caster) if self.damage_school is not None else (
                    "magic" if self.effect_type == "spell_dot" else "physical")
                school_for_stats = "physical" if school == "physical" else "magic"
                hit_stat = ("hit_chance_spell" if school_for_stats == "magic"
                            else "hit_chance_physical")
                hit_chance = getattr(caster, hit_stat, 100.0)

                power = (caster.get_effective_spell_power(school) * _scaling_coef(self, "dot_sp", caster)
                         if school_for_stats == "magic"
                         else caster.attack_power * _scaling_coef(self, "dot_ap", caster))
                total = (self.effect_value + power) * self._damage_multiplier(
                    caster, "spell" if school_for_stats == "magic" else "physical",
                    recipient=target) * aoe_mult

                # consumes_stacks_of (Venomancer's Expulsion: "...for 5 sec
                # PLUS 1 sec per cleared stack" - the ONLY DoT in the game
                # whose duration scales off a stacking effect the CASTER is
                # carrying, consumed on cast). Reads the current stack
                # count BEFORE removing the effect (there's nothing to read
                # once it's gone), extends this cast's duration by
                # duration_per_stack per stack, then clears the stacks -
                # "clear your Exposed Flesh stacks," not "lose one stack."
                # Every other dot/spell_dot ability has consumes_stacks_of
                # None and is completely unaffected by this block.
                consumed_stacks = 0
                if self.consumes_stacks_of:
                    consumed_effect = next(
                        (e for e in caster._effects() if e.effect_id == self.consumes_stacks_of),
                        None)
                    if consumed_effect is not None:
                        consumed_stacks = getattr(consumed_effect, "stacks", 1)
                        caster._effects().remove(consumed_effect)
                        caster._on_status_effects_changed()

                # talented_duration, not self.duration: the HoT branch below
                # already honoured talents here and this one did not, so
                # ability_<id>_duration was silently dead on every DoT in the
                # game while working fine on HoTs, buffs and debuffs. A
                # talent extending Rend, Corruption, Serpent Sting or Moonfire
                # did nothing at all, and nothing distinguished it from one
                # that worked.
                duration = max(1, self.talented_duration(caster)
                               + int(consumed_stacks * self.duration_per_stack))
                # dot_duration_pct lengthens every DoT this caster applies,
                # the global companion to the per-ability _duration key.
                # Authored by Venomancer's Patient Rot and read by nothing.
                # A fraction (0.20 = +20% duration). Applied after the flat
                # extensions so it scales the real final length.
                dot_pct = self._talent(caster, "dot_duration_pct")
                if dot_pct:
                    duration = max(1, int(round(duration * (1.0 + dot_pct))))

                # per_turn is derived from the ability's OWN base duration, not
                # the talented one, so extending a DoT adds TICKS rather than
                # thinning the same total across more turns.
                #
                # This was the bug that made duration talents pointless the
                # moment the dot branch started honouring them: total damage
                # was fixed, so `total / duration` meant a +2-turn talent
                # simply reduced each tick. The player paid points to make
                # their DoT slower. Now a 3-turn DoT extended to 5 deals its
                # normal per-turn damage for 5 turns, which is what every one
                # of those tooltips promises.
                base_duration = max(1, (self.duration or 1)
                                    + int(consumed_stacks * self.duration_per_stack))
                per_turn = max(1, int(total / base_duration))
                # Condensing / Lingering runes reshape it (world/runes.py)
                from world import runes as _runes
                duration, per_turn = _runes.shape_over_time(caster, duration, per_turn)

                hit_names = []
                miss_names = []
                detonations = []
                for t in recipients:
                    if random.uniform(0, 100) > _hit_vs(caster, t, "spell" if school_for_stats == "magic" else "ability", hit_chance):
                        miss_names.append(t.name)
                        continue
                    # DETONATION (a Capstone): the whole DoT lands now instead of over time
                    boom = _runes.dot_now(caster)
                    if boom:
                        dealt = t.take_damage(int(duration * per_turn * boom), school,
                                              attacker_level=getattr(caster, "level", None), attacker=caster)
                        self._last_threat_events.append((t, dealt, True))
                        detonations.append(f"{t.name} {dealt}")
                        hit_names.append(t.name)
                        continue
                    effect = StatusEffect(
                        effect_id=self.ability_id, name=self.name,
                        effect_type=EffectType.DOT, duration=duration,
                        # a conversion Capstone sets the school the ticks LAND as; the tick has no
                        # attacker to ask later, so it's decided once, here
                        potency=per_turn, damage_school=_runes.landing_school(caster, school),
                        source_name=caster.name,
                        dispel_type=self.dispel_type,
                        # exclusive_group was plumbed everywhere EXCEPT here.
                        # It is read off the ability JSON (:3502), stored on
                        # the Ability (:360) and passed through by the buff
                        # branch (:2976) and the debuff branch (:3020) - but
                        # a dot dropped it on the floor, so any dot carrying
                        # the tag silently stacked instead of replacing.
                        # Found by live-casting Searing Totem and Magma
                        # Totem back to back and watching both sit on the
                        # target: the two Fire-slot damage totems could not
                        # share a slot, because no dot could. An omission,
                        # not a design decision - a dot is as capable of
                        # occupying a one-at-a-time slot as a buff is.
                        exclusive_group=self.exclusive_group,
                    )
                    # WHO CAST IT, so each tick can feed the caster's own "your damage heals you" talents
                    # (Siphon Life on Corruption, Vampiric Embrace on Shadow Word: Pain). A tick had no way
                    # to ask; StatusEffect.tick fires them now. Not saved: a loaded DoT just ticks plainly.
                    effect.source_caster = caster
                    effect.source_ability_id = self.ability_id
                    effect.source_engine = engine
                    effect.party_heal_pct = self.dot_heals_party_pct
                    t.apply_status_effect(effect)
                    hit_names.append(t.name)

                if is_aoe and len(recipients) > 1:
                    parts = []
                    if hit_names:
                        parts.append(f"{', '.join(hit_names)} afflicted")
                    if miss_names:
                        parts.append(f"missed {', '.join(miss_names)}")
                    return (f"{caster.name} afflicts all enemies with {self.name} "
                            f"({per_turn} damage for {duration} turns) - {'; '.join(parts)}!")
                if not hit_names:
                    return f"{caster.name}'s {self.name} misses {recipients[0].name}!"
                if detonations and len(detonations) == len(hit_names):
                    return (f"{caster.name}'s {self.name} detonates: "
                            f"{', '.join(detonations)} damage at once!")
                return (f"{caster.name} afflicts {recipients[0].name} with {self.name} "
                        f"({per_turn} damage for {duration} turns)!"
                        + (f" Detonated: {', '.join(detonations)}." if detonations else ""))
            return f"{caster.name} uses {self.name}!"

        elif self.effect_type == "hot":
            # Heal over time. Same total-across-duration model as DoTs above.
            # Lands on the chosen friendly target, NOT unconditionally on the
            # caster - that bug made every HoT in the game a self-heal.
            total = (self.effect_value + _heal_power(caster) * _scaling_coef(self, "hot", caster)) * \
                self._damage_multiplier(caster, "healing", recipient=target)
            duration = self.talented_duration(caster)
            # hot_duration_pct lengthens every HoT this caster applies - the
            # healing companion to dot_duration_pct, added 6 Nov 2026
            # because the DoT side had a global key and the HoT side had
            # none, so a healer tree could only extend one ability at a
            # time. A fraction (0.20 = +20% duration), applied after the
            # flat per-ability extension so it scales the real final length.
            hot_pct = self._talent(caster, "hot_duration_pct")
            if hot_pct:
                duration = max(1, int(round(duration * (1.0 + hot_pct))))

            # per_turn is derived from the ability's OWN base duration, not
            # the talented one - the same fix the DoT branch above already
            # carries, applied here 6 Nov 2026 after measuring it.
            #
            # THIS WAS BACKWARDS AND MADE HEALER DURATION TALENTS HARMFUL.
            # Dividing the fixed total by the TALENTED duration meant a
            # +4-turn talent on Accelerated Recovery took it from 7 turns at
            # 29 per turn (203 total) to 11 turns at 18 (198 total) - less
            # healing, delivered more slowly, for points spent. A healer was
            # strictly worse off for taking it, and nothing in the data
            # distinguished such a talent from one that worked. Measured on
            # a live Chronomancer before the change and after.
            #
            # CoA leans on these heavily - Eternal ("Increases the duration
            # of your Accelerated Recovery by 6 sec"), Time Beacon, Mark of
            # Order, Chronicler - and Kyle has a whole dot/hot duration pass
            # planned, so every one of those would have shipped inverted.
            base_duration = max(1, self.duration or 1)
            per_turn = max(1, int(total / base_duration))

            recipients = self._recipients(caster, target)
            # Same per-target AoE reduction as the "heal" branch above and
            # as AoE damage has always had (AOE_DAMAGE_MULTIPLIER, 0.6x) -
            # a party-wide HoT (Wild Growth, Mending Mist, etc) was applying
            # its FULL per-turn potency to every recipient with zero
            # reduction, the same exploit just for heal-over-time instead of
            # direct heals. Only kicks in when this cast actually lands on
            # more than one recipient, so a "party" HoT cast while solo (or
            # with only one person needing it) still ticks for full value.
            if len(recipients) > 1:
                per_turn = max(1, int(per_turn * self.AOE_DAMAGE_MULTIPLIER))
            # Condensing / Lingering runes reshape it; Surge (a Capstone) lands it all now
            from world import runes as _runes
            duration, per_turn = _runes.shape_over_time(caster, duration, per_turn)
            # AN UP-FRONT HEAL (15 Nov 2026): heal_value on a HoT lands on cast, before the ticks - Regrowth's and
            # Shadra's Prayer's shape ("48 healing, plus 9 every 3 sec"). It takes its share of healing power by
            # its share of the whole spell, so the two halves never count the same power twice.
            upfront_text = ""
            hv = self.heal_value or 0
            if hv > 0:
                share = hv / max(1.0, hv + (self.effect_value or 0))
                direct = (hv + _heal_power(caster) * _scaling_coef(self, "heal", caster) * share) * \
                    self._damage_multiplier(caster, "healing", recipient=target)
                if len(recipients) > 1:
                    direct *= self.AOE_DAMAGE_MULTIPLIER
                landed_up = []
                for recipient in recipients:
                    amt = max(1, int(direct))
                    recipient.heal(amt)
                    self._last_threat_events.append((None, amt, False))
                    landed_up.append(amt)
                upfront_text = f" healing {landed_up[0]} now and"
            surged = []
            for recipient in recipients:
                burst = _runes.hot_now(caster)
                if burst:
                    amt = max(1, int(duration * per_turn * burst))
                    recipient.heal(amt)
                    self._last_threat_events.append((None, amt, False))
                    surged.append(f"{recipient.name} {amt}")
                    continue
                effect = StatusEffect(
                    effect_id=self.ability_id, name=self.name,
                    effect_type=EffectType.HOT, duration=duration,
                    potency=per_turn, source_name=caster.name,
                    # a HoT can carry stat mods while it runs (Wave 4, Carolina's river speeds
                    # everyone up); none authored before this had any, so nothing else changes
                    stat_mods=dict(self.stat_mods or {}),
                )
                # Amber's Sworn passive (Wave 4): every HoT she casts grows each turn it runs
                grow = (self.tick_growth_pct or 0) + self._talent(caster, "hot_tick_growth_pct") * 100.0
                if grow:
                    effect.tick_growth_pct = grow
                if self.final_burst_mult:
                    effect.final_burst_mult = self.final_burst_mult
                if self.idle_bonus_pct:
                    effect.idle_source = caster
                    effect.idle_bonus_pct = self.idle_bonus_pct
                if self.cleanses_each_tick:
                    effect.cleanses_each_tick = True
                # A HoT can carry DOT IMMUNITY too. Thiago's "takes no
                # damage-over-time and is healed each turn" is one ability
                # doing both, and re-categorising it from buff to hot moved
                # it out of the buff branch where this flag was attached -
                # so the immunity silently stopped being set and his ally
                # kept taking poison ticks while the healing worked. The
                # flag belongs wherever an effect is built, not on one
                # branch.
                if self.dot_immune:
                    effect.dot_immune = True
                # WHO CAST IT, as a DoT carries it: each tick feeds the healer's tick procs (Unwithering Bloom)
                effect.source_caster = caster
                effect.source_ability_id = self.ability_id
                effect.source_engine = engine
                recipient.apply_status_effect(effect)

            if len(recipients) > 1:
                who = "the party"
            else:
                who = "themselves" if recipients[0] is caster else recipients[0].name
            if surged and len(surged) == len(recipients):
                return f"{caster.name}'s {self.name} surges: {', '.join(surged)} healed at once!"
            return (f"{caster.name} casts {self.name} on {who} "
                    f"({upfront_text.strip() + ' ' if upfront_text else ''}healing {per_turn} per turn for {duration} turns)!"
                    + (f" Surged: {', '.join(surged)}." if surged else ""))

        elif self.effect_type == "buff":
            # An IMMEDIATE action runs instead of applying anything, so an
            # ability that is purely a rearrangement does not also leave an
            # empty buff on the caster.
            if self.immediate:
                done = self._run_immediate(caster, target, party)
                if done is not None:
                    return done
            # stat_mods scale with rank via effect_value acting as a
            # multiplier on the ability's declared base mods. Recipients come
            # from target_type: a personal cooldown lands on the caster, a
            # blessing lands on the chosen ally, a shout hits the whole party.
            #
            # ability_<id>_potency (Guardian Totems: "+10% Stoneskin Totem
            # Armor per rank") scales the whole mods dict multiplicatively on
            # top of the rank scaling above - same ability_<id>_* naming
            # convention as talented_cost/talented_cooldown, just for buff
            # MAGNITUDE rather than resource cost or cooldown, since nothing
            # existed to scale a buff's stat_mods by talent before this.
            # Percentage-shaped stat keys (the "_pct" convention -
            # damage_taken_pct, max_health_pct, etc. - see
            # Character._recalculate_derived_stats/take_damage, which read
            # these as fractional multipliers like -0.30, not flat
            # amounts) must NOT be int()-truncated: int(-0.30) is 0 in
            # Python, which silently zeroed every percentage-based buff
            # stat_mod (caught via Shamanistic Rage's real -30% damage
            # reduction landing as a real 0% - confirmed via a direct
            # headless test before this fix). Flat stats (agility, armor,
            # attack_power, ...) keep their existing int() scaling exactly
            # as before - only the _pct suffix changes behavior here.
            # one place sizes a buff's stats, the tooltip's and the cast's alike (scaled_stat_mods)
            mods = self.scaled_stat_mods(caster)
            if self.anticipate_resist:
                school = self._anticipated_school(engine)
                mods = dict(mods)
                if school:
                    mods[f"{school}_resistance"] = int(self.anticipate_resist)
                else:           # nothing out there casts: brace for the blows instead
                    mods["physical_damage_taken_pct"] = -10
            recipients = self._recipients(caster, target)
            # ONE AT A TIME (Kyle, 3 Dec 2026: Earth Shield "only works on one character, not all"): a new cast takes
            # this caster's copy off anyone else first.
            if self.unique_target:
                # a Party or a plain list of members (the cast screen hands in the Party itself)
                for other in list(getattr(party, "members", party) or []) + [caster]:
                    if other in recipients or not hasattr(other, "_effects"):
                        continue
                    for e in list(other._effects()):
                        if e.effect_id == self.ability_id and e.source_name == caster.name:
                            other._discard_effect(e)
            # "raid" buffs (Fortitude, Mark of the Wild, ...) last until you
            # log out and survive between fights; "combat"
            # buffs (Icy Veins-style cooldowns) are turn-based via `duration`
            # and expire within the same fight. See buff_scope in __init__.
            from combat.status_effects import BUFF_DURATION_SECONDS
            real_time = None if self.buff_scope == "combat" else BUFF_DURATION_SECONDS
            # absorb_pct_max_health / absorb: a buff ability can raise a real
            # damage-absorbing shield. The proc path has had this for a while
            # via apply_effect, but a cast buff had NO way to express a shield
            # at all, which is why half a dozen abilities whose entire purpose
            # is shielding - Cultist's Void Shield, Eldritch Bastion and
            # Forbidden Ritual, Starcaller's Moonlit Bulwark - were buffs with
            # empty stat_mods that did nothing when cast.
            #
            # Sized per RECIPIENT inside the loop below, so a party-wide shield
            # scales to each ally's own health rather than the caster's.
            for recipient in recipients:
                # a rank may carry its own shield size (recruit abilities grow at 15/30/45/60)
                shield_amt = self.shield_amount(caster, recipient)
                # AN IMBUE ON THE OFF HAND (Kyle, 30 Nov 2026: "Can we add shaman weapon buffs to offhands too"; a
                # dual-wielder picks the hand as they cast). Its own effect and its own one-at-a-time group, so each
                # hand holds one, and its proc answers only the off hand's own swings (fire_proc_trigger's "hand").
                _off = getattr(self, "_imbue_hand", None) == "off" and bool(self.exclusive_group)
                _proc = self.active_proc
                _proc = self._proc_with_heal_power(caster, _proc)
                _proc = self._proc_with_imbue_potency(caster, _proc)
                if _off and isinstance(_proc, dict):
                    _proc = dict(_proc, hand="off")
                effect = StatusEffect(
                    absorb=shield_amt,
                    effect_id=f"{self.ability_id}_oh" if _off else self.ability_id,
                    name=f"{self.name} (Off Hand)" if _off else self.name,
                    effect_type=EffectType.BUFF, duration=self.talented_duration(caster),
                    stat_mods=mods, source_name=caster.name,
                    real_time_seconds=real_time,
                    exclusive_group=self._group_for(caster, _off),
                    proc=_proc,
                    # a proc's bonus damage (weapon imbues) resolves through this school's resistance
                    damage_school=(self.damage_school if isinstance(self.damage_school, str)
                                   and self.damage_school in DamageSchool.ALL_SCHOOLS else "physical"),
                    scaling=self.scaling,
                )
                # A living_allies-scaled effect needs the party, and a
                # Character has no back-reference to one - it lives on
                # CombatEngine, which is not reachable from inside a stat
                # read. use() is handed the party, so the effect carries it.
                if self.scaling and (self.scaling.get("source") == "living_allies"):
                    effect.scaling_party = list(party or [caster])
                if self.damage_share:
                    # Points at the CASTER: this copy of the buff sits on an
                    # ally and tells their take_damage where to send a share.
                    # The caster's own copy (a party-scoped buff reaches them
                    # too) is skipped inside _share_damage_out, since a
                    # guardian cannot soak for themselves.
                    effect.damage_share_to = caster
                    effect.damage_share_pct = self.damage_share.get("pct", 0)
                    effect.damage_share_reduction_pct = self.damage_share.get(
                        "reduction_pct", 0)
                    effect.damage_share_heal_pct = self.damage_share.get(
                        "heal_pct", 0)
                    effect.damage_share_uses = self.damage_share.get("uses")
                    if self.damage_share.get("spread"):
                        # the holder spreads their own hits across the party instead
                        effect.damage_share_to = None
                        effect.damage_share_pct = 0
                        effect.damage_spread_pct = self.damage_share.get("pct", 0)
                        effect.damage_spread_party = list(party or [caster])
                        # "even": the holder keeps an equal share, so one hit is split across all of them
                        effect.damage_spread_even = bool(self.damage_share.get("even"))
                    if self.damage_share.get("schools"):
                        effect.damage_share_schools = tuple(self.damage_share["schools"])
                if self.riposte:
                    effect.riposte_uses = int(self.riposte.get("uses", 1))
                    effect.riposte_pct = float(self.riposte.get("pct", 100))
                if self.death_prevent:
                    effect.death_prevent_pct = self.death_prevent.get("pct", 0)
                    effect.death_prevent_hp = self.death_prevent.get("hp", 0)
                    effect.death_prevent_lethal_only = self.death_prevent.get(
                        "lethal_only", True)
                    effect.death_prevent_uses = self.death_prevent.get("uses", 1)
                    effect.death_prevent_holds = bool(self.death_prevent.get("holds"))
                if self.reflect:
                    effect.reflect_pct = self.reflect.get("pct", 0)
                    effect.reflect_school = self.reflect.get("school", "physical")
                    effect.reflect_melee_only = self.reflect.get("melee_only", False)
                    effect.reflect_spell_only = self.reflect.get("spell_only", False)
                if self.on_low_health:
                    effect.on_low_health_pct = self.on_low_health.get("pct", 0)
                    effect.on_low_health_heal_pct = self.on_low_health.get("heal_pct", 0)
                    effect.on_low_health_shield_pct = self.on_low_health.get("shield_pct", 0)
                    effect.on_low_health_uses = self.on_low_health.get("uses", 1)
                if self.damage_to_shield:
                    effect.damage_to_shield_pct = self.damage_to_shield.get("pct", 0)
                    effect.damage_to_shield_school = self.damage_to_shield.get("school", "")
                if self.variance_mode:
                    effect.variance_mode = self.variance_mode
                if self.reveals_intent:
                    effect.reveals_intent = self.reveals_intent
                if self.bonus_vs_debuffers_pct:
                    effect.bonus_vs_debuffers_pct = self.bonus_vs_debuffers_pct
                    effect.watch_party = list(party or [caster])
                if self.breaks_on_attack:
                    effect.breaks_on_attack = True
                if self.idle_charge:
                    effect.idle_charge_pct = self.idle_charge.get("pct", 0)
                    effect.idle_charge_cap = self.idle_charge.get("cap", 0)
                if self.counter_on_miss:
                    effect.counter_on_miss = True
                if self.second_try_lands:
                    effect.second_try_lands = True
                if self.refuses_ally_buffs:
                    effect.refuses_ally_buffs = True
                if self.turn_on_kill:
                    effect.turn_on_kill = True
                if self.absorb_refreshes and shield_amt:
                    effect.absorb_refresh = shield_amt
                if self.on_low_health and self.on_low_health.get("shared"):
                    if getattr(self, "_shared_pool_cast", None) is not recipients:
                        self._shared_pool_cast, self._shared_pool = recipients, {"left": 1}
                    effect.on_low_health_pool = self._shared_pool
                if self.crit_then_miss:
                    effect.sure_crits = int(self.crit_then_miss.get("crits", 0))
                    effect.forced_misses = int(self.crit_then_miss.get("misses", 0))
                if self.max_stacks > 1:
                    effect.max_stacks = self.max_stacks
                if self.stack_on == "repeat":
                    effect.stack_on_repeat = True
                elif self.stack_on == "attack":
                    effect.stack_on_attack = True
                elif self.stack_on == "reuse":
                    effect.stack_on_reuse = True
                if self.stack_on:
                    # earned from zero - see _status_mods_for
                    effect.stacks = 0
                if self.damage_to_heal:
                    effect.damage_to_heal_pct = self.damage_to_heal.get("pct", 0)
                    effect.damage_to_heal_school = self.damage_to_heal.get("school", "")
                if self.dot_immune:
                    effect.dot_immune = True
                if self.on_damage_hot:
                    effect.on_damage_hot_potency = self.current_rank.get(
                        "on_damage_hot_potency", self.on_damage_hot.get("potency", 0))
                    effect.on_damage_hot_duration = self.on_damage_hot.get("duration", 3)
                    effect.on_damage_hot_uses = self.on_damage_hot.get("uses", 1)
                recipient.apply_status_effect(effect)
                if self.turn_meter_boost:
                    # Added, not assigned, so a recipient already most of the
                    # way to their turn is not pushed BACKWARDS by a boost.
                    from config import TURN_THRESHOLD as _TT
                    recipient.turn_meter = (getattr(recipient, "turn_meter", 0.0)
                                            + _TT * self.turn_meter_boost)

            # THROUGH _stat_mod_text, same as the tooltip at line 1056. This
            # was its own hand-rolled formatter with an unconditional "+",
            # so the combat log read "damage dealt pct +-20.0, hit rating
            # +100" for the same buff the tooltip rendered as "Damage dealt
            # -20%, Hit Rating +100". One rule, two implementations, and the
            # log was the wrong one - it printed raw key names, lost the %
            # on every percentage, and sign-mangled every negative value a
            # buff carries. Negatives only started appearing here when the
            # personal kits began authoring real trade-off buffs.
            mod_text = ", ".join(self._stat_mod_text(k, v)
                                 for k, v in mods.items() if v)
            # THE SHIELD'S SIZE IN THE LOG TOO (27 Nov 2026): Power Word: Shield read "(Armor +366, Magic Resistance
            # +57)" and never said what it absorbed
            if self.absorb or self.absorb_pct_max_health:
                held = [getattr(e, "absorb", 0) for r in recipients for e in r._effects()
                        if getattr(e, "effect_id", None) == self.ability_id]
                if held:
                    sh = f"absorbs {max(held)} damage"
                    mod_text = f"{sh}, {mod_text}" if mod_text else sh
            if len(recipients) > 1:
                return (f"{caster.name} uses {self.name} on the party "
                        f"({mod_text})!")
            who = recipients[0]
            if who is caster:
                return f"{caster.name} gains {self.name} ({mod_text})!" if mod_text else f"{caster.name} gains {self.name}!"
            return f"{caster.name} grants {who.name} {self.name} ({mod_text})!" if mod_text else f"{caster.name} grants {who.name} {self.name}!"

        elif self.effect_type == "debuff":
            # Temporary enemy debuff. Values in stat_mods should be NEGATIVE.
            # AoE debuffs (e.g. a Frost Nova-style root/snare on the whole
            # pack) apply the same mods to every living enemy passed in.
            # Debuffs default to buff_scope="combat" (see __init__) - a
            # weakening effect has no business outlasting the fight it was
            # applied in unless explicitly authored as "raid" scope.
            recipients = self._hostile_recipients(target)
            if recipients:
                # Same _pct-suffix exemption as the buff branch above -
                # percentage-shaped debuff stat_mods must stay fractional,
                # not get int()-truncated to 0.
                mods = self.scaled_stat_mods(None)
                real_time = None if self.buff_scope == "combat" else _UNSET
                for t in recipients:
                    # DYNAMIC RESISTANCE SELECTION, resolved per TARGET from
                    # that target's own resistances. Three kit abilities
                    # name their school at runtime rather than up front -
                    # "the target's HIGHEST resistance is reduced to zero",
                    # "its LOWEST reduced by 30", "dealt as whichever school
                    # it resists LEAST".
                    #
                    # Computed here, inside the per-target loop, because two
                    # enemies in an AoE will not have the same weakest
                    # school; hoisting it out would apply the first target's
                    # answer to all of them.
                    #
                    # Needs no new engine mechanic: resistance debuffs
                    # already land on both Characters and Monsters through
                    # get_resistance, so once the school is CHOSEN this is
                    # an ordinary debuff.
                    effect_mods = dict(mods)
                    if self.dynamic_resist:
                        effect_mods.update(
                            self._resolve_dynamic_resist(t))
                    effect = StatusEffect(
                        effect_id=self.ability_id, name=self.name,
                        effect_type=EffectType.DEBUFF,
                        duration=self.talented_duration(caster),
                        stat_mods=effect_mods, source_name=caster.name,
                        real_time_seconds=real_time,
                        dispel_type=self.dispel_type,
                        exclusive_group=self.exclusive_group,
                        proc=self.active_proc,
                        is_stun=self.is_stun,
                        scaling=self.scaling,
                        max_stacks=self.max_stacks,
                    )
                    if self.stack_on == "repeat":
                        effect.stack_on_repeat = True
                    elif self.stack_on == "attack":
                        effect.stack_on_attack = True
                    elif self.stack_on == "reuse":
                        effect.stack_on_reuse = True
                    if self.stack_on:
                        effect.stacks = 0
                    if self.scaling and (self.scaling.get("source") == "living_allies"):
                        effect.scaling_party = list(party or [caster])
                    if self.reveals_intent:
                        effect.reveals_intent = self.reveals_intent
                    if self.mark:
                        effect.marked_by = caster.name
                        effect.marked_pct = self.mark.get("pct", 0)
                    if self.sure_target:
                        effect.sure_hit_by = caster.name
                    if self.trap:
                        power = max(getattr(caster, "attack_power", 0) or 0, _spell_power(caster))
                        effect.trap_damage = max(1, int((self.effect_value + power * 0.8)
                                                        * self._damage_multiplier(caster, "spell", recipient=t)))
                        effect.trap_school = self.trap.get("school", "nature")
                    t.apply_status_effect(effect)
                    # force_proc_group (Barbed Stinger): find whichever
                    # active effect on the CASTER shares this
                    # exclusive_group - i.e. the one Venom currently
                    # loaded - and guarantee its proc fires THIS cast,
                    # bypassing the Venom's own chance roll.
                    #
                    # Does NOT call fire_proc_trigger directly here - a
                    # taunt debuff already generates a synthetic threat
                    # "damage" event (see the taunt-threat block a few
                    # hundred lines down in use(), which runs AFTER
                    # _apply_effect returns) that independently fires a
                    # real ON_DAMAGE_CAST proc check via the engine's own
                    # normal cast-completion path. Calling
                    # fire_proc_trigger a second time here would double-
                    # fire the SAME Venom off the SAME cast (caught via a
                    # direct test: Debilitating/Nullifying Venom's forced
                    # message appeared twice - this ability's own taunt-
                    # threat roll independently also matched). Instead,
                    # this only mutates the live effect's proc dict to
                    # guaranteed-fire values (chance=100, icd=0) and
                    # leaves it set - use()'s own taunt-driven
                    # ON_DAMAGE_CAST firing (which matches
                    # ON_DAMAGE_OR_HEAL_CAST-declared procs, see
                    # _fire_proc_trigger_inner) does the actual firing
                    # exactly once, using its real message. Restored back
                    # to the stored real proc dict in use() right after
                    # that firing happens (see the restore block below the
                    # taunt-threat/proc-trigger section), so the
                    # Venomancer's normal passive chance-based proccing on
                    # every OTHER cast is completely unaffected.
                    if self.force_proc_group and hasattr(caster, "_effects"):
                        active = next(
                            (e for e in caster._effects()
                             if getattr(e, "exclusive_group", None) == self.force_proc_group
                             and getattr(e, "proc", None)),
                            None)
                        if active is not None:
                            self._forced_proc_effect = active
                            self._forced_proc_original = dict(active.proc)
                            active.proc = dict(active.proc)
                            active.proc["chance"] = 100
                            active.proc["icd"] = 0
                # Same single formatter as the buff branch and the tooltip.
                # taunt stays filtered out here on purpose - the message
                # branches below have their own taunt-flavoured phrasing.
                mod_text = ", ".join(self._stat_mod_text(k, v)
                                     for k, v in mods.items()
                                     if v and k != "taunt")
                # Stun/incapacitate/fear/sleep debuffs (is_stun=True) carry
                # no stat_mods at all - mod_text is empty for these, so the
                # old "(...)" suffix rendered as a bare, empty "()" in the
                # combat log. Use dedicated stun-flavored phrasing instead
                # of a generic "weakens" message with nothing to show.
                # force_proc_group abilities (Barbed Stinger) get dedicated
                # taunt-flavored phrasing instead of the generic "weakens"
                # line, same reasoning as the is_stun branch above: its
                # only stat_mods entry is taunt (filtered out of mod_text
                # on purpose), so the generic line would render as a bare,
                # contentless "weakens X with Barbed Stinger ()". The real
                # forced-proc message (e.g. "Debilitating Venom triggers
                # Debilitating Venom on Dummy!") is NOT appended here - it
                # arrives separately, appended to this whole return value
                # by use()'s own taunt-driven ON_DAMAGE_CAST proc firing
                # (see the proc_msgs loop and force_proc_group restore
                # block further down in use()), so it isn't duplicated.
                if self.is_stun:
                    if is_aoe and len(recipients) > 1:
                        return f"{caster.name} incapacitates all enemies with {self.name}!"
                    return f"{caster.name} incapacitates {recipients[0].name} with {self.name}!"
                if self.force_proc_group:
                    return f"{caster.name} taunts {recipients[0].name} with {self.name}!"
                # ANY taunt-only debuff, not just a force_proc_group one.
                # The branch above covered Barbed Stinger's shape and nothing
                # else, so a debuff whose only mod is taunt fell through to
                # the generic line and printed the same contentless
                # "weakens X with Y ()" that branch exists to prevent -
                # which is exactly what Fiona's "Unbearable Until Somebody
                # Checks" and Vuk's "Really Annoyed" did
                # the moment they were given a real taunt flag.
                if not mod_text and (mods or {}).get("taunt"):
                    if is_aoe and len(recipients) > 1:
                        return (f"{caster.name} taunts every enemy with "
                                f"{self.name}!")
                    return (f"{caster.name} taunts {recipients[0].name} with "
                            f"{self.name}!")
                # NO MODS TO NAME. A debuff whose whole effect lives
                # somewhere other than stat_mods - Arcane Torrent's silence,
                # for one - printed the parenthesis empty regardless:
                # "Hero weakens A with Arcane Torrent ()!". The taunt and
                # force_proc_group branches above each dodge this for their
                # own shape; this is the general case behind them.
                if not mod_text:
                    if is_aoe and len(recipients) > 1:
                        return f"{caster.name} hits all enemies with {self.name}!"
                    return (f"{caster.name} hits {recipients[0].name} with "
                            f"{self.name}!")
                if is_aoe and len(recipients) > 1:
                    return f"{caster.name} weakens all enemies with {self.name} ({mod_text})!"
                return f"{caster.name} weakens {recipients[0].name} with {self.name} ({mod_text})!"
            return f"{caster.name} uses {self.name}!"

        elif self.effect_type == "enable_instant_cast":
            # Nature's Swiftness: itself an instant self-buff (is_instant
            # should be True on abilities using this effect_type, so this
            # cast doesn't consume a turn either) that makes the caster's
            # VERY NEXT ability use instant too, regardless of what that
            # ability is. See CombatEngine.execute_ability for where
            # next_cast_instant is actually read and consumed - this
            # branch only sets the flag, since Ability has no reference to
            # the combat engine's turn-ending logic to skip a turn itself.
            caster.next_cast_instant = True
            return f"{caster.name}'s next spell will be instant!"

        elif self.effect_type == "dispel":
            # Cleanse Spirit / Remove Curse / Purify-style abilities:
            # removes up to self.dispel_count active debuffs/DoTs on the
            # target matching this ability's dispel_type (see
            # StatusEffect.dispel_type and StatusEffectMixin.dispel_effect -
            # dispel_type itself may be one DispelType or a tuple of them,
            # e.g. real Paladin Cleanse's "Poison, Disease, or Magic" in
            # one cast). If NOTHING was removed, the cast fails and
            # refunds - same all-or-nothing pattern as Swiftmend's
            # consumes_hot branch above, since a dispel that removes
            # nothing shouldn't cost a turn or mana. A multi-count dispel
            # that removes 1-of-2 still succeeds (partial credit, matching
            # how a real cast that finds fewer matching effects than its
            # max still goes off) - only a full zero refunds.
            if not target:
                return f"{caster.name} casts {self.name}!"
            # A PARTY-WIDE DISPEL GETS A LIST, like every other friendly
            # effect, and this branch was the one place that did not expect
            # one. Every other friendly branch normalises through
            # _recipients; this one called target.dispel_effect() straight
            # off the argument, so a dispel authored target_type "party"
            # raised AttributeError: 'list' object has no attribute
            # 'dispel_effect' and took the whole cast down with it.
            # Runemaster's Resonance Rune is the one shipped ability in
            # that shape - a crash, not a quiet no-op, and reachable by any
            # Runemaster who trains it.
            recipients = self._recipients(caster, target)
            removed_names = []
            sent_back = 0
            for recipient in recipients:
                if not hasattr(recipient, "dispel_effect"):
                    continue
                # ONE OF EACH (Kyle, 3 Dec 2026: "blight antidote can do 1 curse 1 poison"): dispel_each takes one
                # effect per listed school instead of dispel_count of any of them.
                # A plain list (Cleanse's "poison, disease or magic") goes to dispel_effect whole, which takes the
                # first effect of ANY listed school; taking only its first school had stopped every multi-school
                # dispel from ever touching a disease or a magic effect.
                _passes = (list(self.dispel_type)
                           if getattr(self, "dispel_each", False) and isinstance(self.dispel_type, (list, tuple))
                           else [self.dispel_type] * self.dispel_count)
                for _school in _passes:
                    removed = recipient.dispel_effect(_school)
                    if removed is None:
                        if getattr(self, "dispel_each", False):
                            continue
                        break
                    removed_names.append(removed.name)
                    sent_back += self._send_back(removed, engine, caster)
                    if self.heals_dispelled_damage and hasattr(recipient, "heal"):
                        recipient.heal(int((getattr(removed, "potency", 0) or 0)
                                           * max(0, getattr(removed, "duration", 0) or 0)))
            if self.damage_per_dispel and removed_names:
                power = max(getattr(caster, "attack_power", 0) or 0, _spell_power(caster))
                each = int((self.effect_value + power * 0.5) * self._damage_multiplier(caster, "spell"))
                for recipient in recipients:
                    if getattr(recipient, "is_monster", False) and recipient.is_alive():
                        dealt = recipient.take_damage(each * len(removed_names), "arcane",
                                                      attacker_level=getattr(caster, "level", None), attacker=caster)
                        self._last_threat_events.append((recipient, dealt, True))
                        sent_back += dealt
            target_label = getattr(target, "name", None) or ", ".join(
                getattr(r, "name", "?") for r in recipients)
            if not removed_names:
                self._refund_failed_cast(caster, cost=cost, refuse=False)
                dispel_label = (self.dispel_type or "effect")
                if isinstance(dispel_label, (tuple, list)):
                    dispel_label = "/".join(d.capitalize() for d in dispel_label if d)
                else:
                    dispel_label = dispel_label.capitalize()
                return f"{target_label} has no {dispel_label} effect to remove!"
            return (f"{caster.name} dispels {', '.join(removed_names)} "
                    f"from {target_label}!"
                    + (f" {sent_back} damage goes back where it came from." if sent_back else ""))

        elif self.effect_type == "revive":
            # Battle-resurrection-style ability: brings a DEAD ally back to
            # a percentage of their max HP. New effect_type - no engine
            # mechanism for reviving anyone existed before this (is_alive()
            # is purely current_health > 0, so "coming back" just means
            # setting current_health positive again; nothing else in the
            # engine caches a dead-list - turn_meter/combat_engine's
            # targeting/turn-order all re-check is_alive() live every time,
            # so a revived character is immediately eligible for turns and
            # targeting with no other state to untangle). Built specifically
            # so Venomancer's Unyielding Will ("reduces threat lost on
            # death by 5%/rank") has something real to apply to - see the
            # death_threat_retention_pct read below.
            #
            # target must be a SPECIFIC dead ally, not auto-picked - the
            # normal heal-target helpers (_lowest_hp_ally, etc) all filter
            # to LIVING allies by design and would never select a corpse,
            # so this intentionally bypasses them and requires the caller
            # (UI/AI) to have chosen a specific dead party member.
            if not target or not hasattr(target, "is_alive"):
                self._refund_failed_cast(caster, cost=cost)
                return f"{self.name} requires a fallen ally to target!"
            if target.is_alive():
                self._refund_failed_cast(caster, cost=cost)
                return f"{target.name} is not dead!"

            revive_pct = max(0.0, min(1.0, self.effect_value / 100.0))
            revive_hp = max(1, int(target.health * revive_pct))

            # death_threat_retention_pct (Venomancer's Unyielding Will) is
            # applied by CombatEngine right after this use() call returns,
            # not here - threat_tables live on the engine, not on Ability/
            # Character, and _apply_effect has no engine reference to read
            # them through (unlike fire_proc_trigger's proc payloads, which
            # DO thread one in from a different call site). See
            # CombatEngine's post-use revive handling for the actual
            # threat-table mutation; this branch only resolves the HP
            # change, which is all it has the context to do correctly.
            target.current_health = revive_hp
            target._reviving_this_cast = True  # one-shot flag CombatEngine reads and clears right after use()
            # A REVIVE THAT COMES WITH A SHIELD (Wave 4, Diego's "they get back up with a shield"):
            # a rank's absorb, held for the ability's duration
            shield = int(self.current_rank.get("absorb", self.absorb) or 0)
            if shield > 0:
                target.apply_status_effect(StatusEffect(
                    absorb=shield, effect_id=f"{self.ability_id}_shield", name=self.name,
                    effect_type=EffectType.BUFF, duration=max(1, self.duration or 3),
                    stat_mods={}, source_name=caster.name, real_time_seconds=None))
                return (f"{caster.name} revives {target.name}, restoring {revive_hp} health "
                        f"and a {shield} shield!")
            return f"{caster.name} revives {target.name}, restoring {revive_hp} health!"

        elif self.effect_type == "reset_cooldowns":
            # Cold Snap: instantly resets cooldowns. Real WOTLK only resets
            # Frost-school abilities specifically - this engine has no
            # per-ability school/damage-type tag to filter by (abilities
            # aren't categorized as Frost/Fire/Arcane etc, only by
            # effect_type), so this resets ALL of the caster's ability
            # cooldowns instead. Broader than the real spell, but still a
            # genuinely powerful and correctly-documented simplification
            # rather than an unbuilt no-op.
            if hasattr(caster, "ability_book"):
                for ability in caster.ability_book.get_all_abilities():
                    ability.turns_remaining = 0
            return f"{caster.name}'s ability cooldowns are reset!"

        elif self.effect_type == "shapeshift":
            # Real castable shapeshift ability (Bear/Cat/Moonkin/Tree of Life
            # for Druid, Spider/Beetle/Weaver/Vizier Form for Venomancer,
            # etc.) - calls the same Character.shift_form() the standalone
            # form_screen.py menu used to call directly. Kyle's direction:
            # shifting should be a real spell you cast from the hotbar/
            # spellbook like anything else, not a separate out-of-band menu
            # bound to its own keypress - form_screen.py and the H-keybind
            # are being retired in favor of this. self.shapeshift_form_id is
            # set from the JSON's "shapeshift_form" key at load time.
            if not self.shapeshift_form_id:
                return f"{caster.name} tries to shapeshift, but has no form to become!"
            if not hasattr(caster, "shift_form"):
                return f"{caster.name} cannot shapeshift."
            # Recasting the form you are already in drops it (WoW behaviour) -
            # this is the way back to Normal Form now the form screen is retired.
            if getattr(caster, "current_form", None) == self.shapeshift_form_id and hasattr(caster, "revert_form"):
                success, msg = caster.revert_form()
                return msg
            success, msg = caster.shift_form(self.shapeshift_form_id)
            if not success:
                self._refund_failed_cast(caster, cost=cost)
            return msg

        elif self.effect_type == "tank_stance":
            # A TANK POSTURE TOGGLE (combat/tank_stance.py; Kyle 27 Nov 2026: "all tank classes should get a
            # 'stance' which reduces damage but improving threat"). Persistent like a form: on until cast again.
            if not hasattr(caster, "toggle_tank_stance"):
                return f"{caster.name} cannot take a tank stance."
            success, msg = caster.toggle_tank_stance()
            if not success:
                self._refund_failed_cast(caster, cost=cost)
            return msg

        elif self.effect_type == "summon_pet":
            # Real castable pet summon (Hunter taming, Warlock demon
            # summons, Primalist's Spirit Beast Master companion,
            # Stormbringer Wind's Air Elemental, Tinker Invention's
            # ZIGGI-6K) - calls the same Character.summon_pet() the
            # standalone pet_screen.py menu already calls directly for
            # Hunter/Warlock. Kyle, Oct 2026: "We need the pet system up
            # and running" - the Pet engine itself (entities/pet.py,
            # combat turn integration, AI) already existed, and so did
            # real templates for Warlock's 4 demons and Hunter's Wolf, but
            # NOTHING anywhere actually called summon_pet() from a cast -
            # every pet-flavored ability for Primalist/Stormbringer/Tinker
            # was explicitly stubbed as a plain self-buff for exactly this
            # reason (see each one's own _implementation_note), and
            # Warlock had templates with no summon spell to use them.
            # self.summon_pet_template is set from the JSON's
            # "summon_pet_template" key at load time.
            #
            # Unlike shapeshift (which only ever fails on a missing
            # form_id/method), summon_pet's real Character.summon_pet()
            # can ALSO fail on a legitimate game-rule check (e.g. level
            # requirement) - its own (success, message_or_pet) return
            # already distinguishes this, so failure here refunds the
            # cast and surfaces that specific reason rather than a generic
            # "cannot summon" the way shapeshift's branch does, since
            # shapeshift has no equivalent rejection reason to show.
            if not self.summon_pet_template:
                return f"{caster.name} tries to summon a pet, but has nothing to summon!"
            if not hasattr(caster, "summon_pet"):
                return f"{caster.name} cannot summon pets."
            # additional_pet: park this one ALONGSIDE the primary instead
            # of replacing it, for the two specs CoA describes as fielding a
            # board at once - Tinker Mechanics ("your permanent Scrapmaw,
            # plus proc'd Clockwork Guardians") and Necromancer Animation
            # ("several bodies soaking and dealing damage at once"). The cap
            # and the no-duplicates rule live on Character.
            # A RECRUIT'S OWN ANIMAL COMES BY NAME (Kyle, 1 Dec 2026: "Im trying to summon Kashtan for Taras, cant see
            # him"): it arrived as "Wolf", the template's name. A kit summon may carry pet_name.
            success, result = caster.summon_pet(
                self.summon_pet_template, name=getattr(self, "pet_name", None) or None,
                additional=self.additional_pet, temporary=bool(self.pet_lifespan))
            if not success:
                self._refund_failed_cast(caster, cost=cost)
                return result
            # MORE THAN ONE (Feral Spirit's two wolves, Force of Nature's treants, 3 Dec 2026): each extra template is
            # summoned for the same time beside the first
            for extra in (getattr(self, "extra_summons", None) or []):
                ok2, more = caster.summon_pet(extra, temporary=bool(self.pet_lifespan))
                if ok2 and self.pet_lifespan:
                    more._lifespan = int(self.pet_lifespan)
            if self.pet_lifespan:
                # LAID TO REST AFTERWARDS (Wave 4, Stelios): the engine ends it after this many of its turns
                result._lifespan = int(self.pet_lifespan)
                verb = "raises" if getattr(result, "creature_type", "") == "undead" else "summons"
                return f"{caster.name} {verb} {result.name} for {int(self.pet_lifespan)} turns!"
            return f"{caster.name} summons {result.name}!"

        elif self.effect_type == "restore_resource":
            # Evocation-like self-only resource restore (Tinker Invention's
            # ZIGGI-6K, lvl 30: Kyle - "evocation like skill at 30"). Unlike
            # damage_and_restore_mana (Stormbringer's Discharge - restores
            # the CASTER's mana as a side effect of hitting an ENEMY), this
            # has no target at all: it's a pure self-buff that instantly
            # refills a % of whichever resource pool the caster actually
            # uses (mana/rage/energy - reads caster.resource_type generically
            # rather than hardcoding Mana, so this isn't ZIGGI-6K-specific
            # plumbing). Reuses mana_restore_pct's existing rank key rather
            # than inventing a second "restore percent" field - the name is
            # slightly stale for a non-mana resource, but the field already
            # exists, already means "% of max resource restored", and
            # adding a near-duplicate field just to rename it isn't worth
            # the churn for one ability.
            if not hasattr(caster, "gain_resource") or not hasattr(caster, "get_resource_max"):
                return f"{caster.name} has no resource pool to restore."
            # restore_resource_type lets an ability name the pool explicitly
            # instead of always using the caster's PRIMARY one. Needed for
            # secondary pools: Cultist's Sanity Tap restores Insanity, not
            # Mana, and reading caster.resource_type would have silently
            # refilled the wrong bar. Absent (the default, and every use
            # before this) keeps the primary-pool behaviour exactly.
            if self.target_type == "party":
                # EACH ALLY, their own pool. This branch was self-only by construction, so the
                # two recruit abilities that say "each ally's maximum resource" refilled the
                # caster and nobody else.
                got = []
                # a talent that grows this refill (Restorative Totems on Mana Tide, 7% a rank) grows the share it gives
                share = self.mana_restore_pct * (1.0 + self._talent(caster, f"ability_{self.ability_id}_potency"))
                for ally in self._recipients(caster, target if target is not None else party):
                    if not hasattr(ally, "gain_resource") or not ally.is_alive():
                        continue
                    # a named pool restores that pool only (Mana Tide fills mana, never a warrior's rage)
                    pool = self.restore_resource_type or getattr(ally, "resource_type", "mana")
                    top = ally.get_resource_max(pool) or 0
                    if not top:
                        continue
                    if self.restore_max_frac and ally.get_resource(pool) > top * self.restore_max_frac:
                        continue
                    if ally.gain_resource(pool, int(top * share / 100.0)) > 0:
                        got.append(ally.name)
                if not got:
                    return f"{caster.name} uses {self.name}, but nobody needed it."
                return f"{caster.name} uses {self.name}: {', '.join(got)} restored."
            # one cast on an ally fills THEIR pool (Body of Lightning said "restoring 15% of their maximum Mana" and filled the caster's)
            who = target if self.target_type == "ally" and hasattr(target, "gain_resource") and target.is_alive() else caster
            resource_type = (self.restore_resource_type or getattr(who, "resource_type", "mana"))
            max_resource = who.get_resource_max(resource_type) or 0
            share = self.mana_restore_pct * (1.0 + self._talent(caster, f"ability_{self.ability_id}_potency"))
            restore_amt = int(max_resource * (share / 100.0))
            restored = who.gain_resource(resource_type, restore_amt)
            return (f"{caster.name} channels {self.name}, restoring {restored} {str(resource_type).replace('_', ' ')}"
                    + (f" to {who.name}!" if who is not caster else "!"))

        elif self.effect_type == "totem_loadout":
            # Call of the Elements/Ancestors/Spirits: casts every totem
            # currently slotted in the caster's totem_loadout (see
            # Character.set_totem / combat/totems.py) as ONE action -
            # Kyle's original ask, confirmed real WOTLK mechanic. Each
            # slotted totem is cast through the exact same Ability.use()
            # path it would use standalone, so a party buff totem still
            # heals/buffs the party and a damage totem like Searing Totem
            # still needs an enemy target - this ability itself never
            # duplicates that logic, it just triggers each real ability
            # in sequence.
            loadout = getattr(caster, "totem_loadout", {})
            if not loadout:
                self._refund_failed_cast(caster, cost=cost)
                return f"{caster.name} has no totems slotted!"

            party = self._recipients(caster, target) if target else [caster]
            # A damage-type totem needs an ENEMY, and this is where it has to
            # come from. Call of the Ancestors is target_type="party", so the
            # caller's `target` kwarg IS the party - and the line below used
            # to hand that straight to a hostile totem. The comment here
            # claimed they "fall back to whatever the combat engine's default
            # enemy target is via the ability_book lookup below"; no such
            # fallback existed, so all three hostile totems fired at the
            # shaman's own side. Measured, with a loadout of Magma Totem and
            # Stoneskin Totem on a party of two:
            #
            #   Magma Totem     "afflicts all enemies ... - Testo, Buddy
            #                    afflicted!"   (the caster and his ally)
            #   Searing Totem   "afflicts Testo"            (the caster)
            #   Earthbind Totem "weakens all enemies (haste -50)" on the party
            #
            # The engine is the only thing that knows which side is which, and
            # the player's cast path already passes it
            # (CombatEngine.execute_player_action). With no engine - an
            # out-of-combat cast, a tool, a test - a hostile totem is SKIPPED
            # rather than pointed at the party, because dropping one totem is
            # a smaller wrong than DoTing your own healer.
            enemies = None
            if engine is not None and hasattr(engine, "living_enemies"):
                enemies = engine.living_enemies()
            cast_names, skipped = [], []
            book = caster.ability_book if hasattr(caster, "ability_book") else None
            for element, totem_id in loadout.items():
                totem_ability = book.get_ability(totem_id) if book else None
                if totem_ability is None:
                    continue
                friendly = totem_ability.target_type in ("party", "ally", "self")
                if friendly:
                    totem_target = party
                else:
                    if not enemies:
                        skipped.append(totem_ability.name)
                        continue
                    totem_target = enemies
                success_inner, _ = totem_ability.use(
                    caster, totem_target, party=party, engine=engine)
                if success_inner:
                    cast_names.append(totem_ability.name)
            if not cast_names:
                if skipped:
                    return (f"{caster.name} has no target for "
                            f"{', '.join(skipped)}!")
                return f"{caster.name}'s totems failed to activate!"
            msg = f"{caster.name} calls forth: {', '.join(cast_names)}!"
            if skipped:
                msg += f" ({', '.join(skipped)} had no enemy to target.)"
            return msg

        return f"{caster.name} uses {self.name}!"
    

    @staticmethod
    def _aoe_scope(recipients):
        """'the front row' / 'the back row' / 'all enemies'.

        An AoE hits ONE row now (Kyle's spec, wired up in
        CombatEngine.execute_ability's enemy_aoe branch), so a log line
        reading "on all enemies" while two of the four enemies took nothing
        is the log describing behaviour the game stopped having.
        """
        try:
            from combat.rows import row_of
            rows = {row_of(r) for r in recipients}
        except Exception:
            return "all enemies"
        if len(rows) == 1:
            return f"the {rows.pop()} row"
        return "all enemies"

    def decrement_cooldown(self):
        """Decrement cooldown by 1 turn (called after turn ends)."""
        if self.turns_remaining > 0:
            self.turns_remaining -= 1

    #: Real seconds one turn of cooldown is worth on the overworld.
    #: A combat turn is not a unit of wall-clock time, so out-of-combat
    #: cooldowns need a conversion or they cannot tick at all. 3 seconds is
    #: deliberately a little generous - the point is to stop a 4-turn party
    #: heal being a button you hold down, not to make walking around feel
    #: like waiting.
    OVERWORLD_SECONDS_PER_TURN = 3.0

    def tick_cooldown_seconds(self, dt):
        """Tick this cooldown down in real time, outside combat.

        Kyle, 7 Nov: "i can just spam temple guardian outside of combat....
        it seems like cooldown skills that heal shouldnt be spamable."

        He is right, and the reason it was spammable is a genuine dependency
        rather than an oversight: cooldowns were only ever decremented by
        CombatEngine at the end of a turn, so an out-of-combat cast that SET
        one would have frozen that ability until the next fight started. The
        documented decision in Ability.use was to skip setting them instead.
        That removed the freeze and removed the throttle with it, leaving
        mana as the only limit - and mana regenerates while you stand still.

        With a real-time tick there is no longer a reason to skip it, so
        use() sets cooldowns out of combat too and this drains them.
        """
        if self.turns_remaining <= 0:
            return
        self._cooldown_seconds = getattr(self, "_cooldown_seconds", 0.0) + float(dt)
        while self._cooldown_seconds >= self.OVERWORLD_SECONDS_PER_TURN and self.turns_remaining > 0:
            self._cooldown_seconds -= self.OVERWORLD_SECONDS_PER_TURN
            self.turns_remaining -= 1
        if self.turns_remaining <= 0:
            self._cooldown_seconds = 0.0


class AbilityBook:
    """Collection of abilities for a character."""
    
    def __init__(self):
        self.abilities = {}  # Dict of ability_id -> Ability
    
    def add_ability(self, ability):
        """Add an ability to the book."""
        self.abilities[ability.ability_id] = ability
    
    def get_ability(self, ability_id):
        """Get ability by ID. "id@3" is its rank 3, for a bar slot that holds a lower rank (combat/lower_rank.py)."""
        found = self.abilities.get(ability_id)
        if found is None and isinstance(ability_id, str) and "@" in ability_id:
            from combat.lower_rank import LowerRank, split
            aid, rank = split(ability_id)
            whole = self.abilities.get(aid) if rank else None
            if whole is not None and rank <= len(whole.ranks):
                kept = self.__dict__.setdefault("_lower", {})
                found = kept.get(ability_id)
                if found is None or found._whole is not whole:
                    found = kept[ability_id] = LowerRank(whole, rank)
        return found
    
    def get_all_abilities(self):
        """Get all abilities."""
        return list(self.abilities.values())
    
    def decrement_all_cooldowns(self):
        """Decrement all ability cooldowns by 1 turn (called at end of turn)."""
        for ability in self.abilities.values():
            ability.decrement_cooldown()

    def tick_all_cooldowns_seconds(self, dt):
        """Drain every cooldown in real time - the overworld's equivalent of
        decrement_all_cooldowns. See Ability.tick_cooldown_seconds."""
        for ability in self.abilities.values():
            ability.tick_cooldown_seconds(dt)


# ============================================================
# ABILITY LOADING (data-driven)
# ============================================================
# Ability kits used to be nine hardcoded create_<class>_abilities() factory
# functions right here. That made abilities the only major game system NOT
# data-driven - items, creatures, consumables and talents all load from JSON.
#
# They now load from data/abilities/<class>.json, regenerated by
# tools/generate_abilities.py. The get_class_abilities() signature is
# unchanged, so every existing caller (Character, combat_screen,
# character_sheet_screen) keeps working untouched.

# Every ResourceType, keyed by its JSON string. Built from the enum rather
# than hand-listed: the hand-listed version only covered rage/energy/mana/
# health, so a CoA ability declaring "static" silently fell back to MANA and
# charged the wrong pool - Aeroblast was castable at 0 Static and billed 50
# Mana instead. Deriving this from the enum means a new ResourceType can
# never be forgotten here again.
_RESOURCE_BY_NAME = {rt.value: rt for rt in ResourceType}

_ABILITY_CACHE = {}


def _abilities_dir():
    from pathlib import Path
    return Path(__file__).parent.parent / "data" / "abilities"


def _class_file_prefix(char_class):
    """Map a class display name to its JSON filename stem."""
    return char_class.lower().replace(" ", "_")


def _load_class_ability_data(char_class):
    """Read and cache the raw JSON for a class. Returns [] if absent, so a
    class with no authored kit yet (the 21 CoA classes) degrades to an empty
    ability book rather than crashing."""
    prefix = _class_file_prefix(char_class)
    if prefix in _ABILITY_CACHE:
        return _ABILITY_CACHE[prefix]

    import json
    path = _abilities_dir() / f"{prefix}.json"
    if not path.exists():
        _ABILITY_CACHE[prefix] = []
        return []

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        abilities = data.get("abilities", [])
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERROR: failed to load abilities for {char_class}: {e}")
        abilities = []

    # THE RES SPELL. Every class that can heal an ally owns one (Kyle, 12 Nov 2026), and it is
    # kept in its own file rather than in the class JSON - see data/resurrection_spells.json.
    # Folded in HERE, at the one loader, so the trainer, the spellbook and the ability book all
    # see the same list. A class that already has a revive of its own is left alone.
    res = _resurrection_spells().get(prefix)
    if res and not any(a.get("effect_type") == "revive" for a in abilities):
        abilities = list(abilities) + [res]

    _ABILITY_CACHE[prefix] = abilities
    return abilities


_RES_SPELLS = None


def _resurrection_spells():
    """{class file prefix: ability entry} from data/resurrection_spells.json. {} if unreadable."""
    global _RES_SPELLS
    if _RES_SPELLS is None:
        import json
        from pathlib import Path
        try:
            with open(Path(__file__).parent.parent / "data" / "resurrection_spells.json", encoding="utf-8") as f:
                _RES_SPELLS = json.load(f).get("spells", {})
        except (OSError, json.JSONDecodeError):
            _RES_SPELLS = {}
    return _RES_SPELLS


def _normalize_requires_form(raw):
    """requires_form comes from JSON as either a bare string (e.g.
    Venomancer's "beetle", "spider") or a list (e.g. Druid's
    ["bear","dire_bear"]) - both authored correctly by different
    sessions, neither wrong on its own, but is_form_ready's `current in
    self.requires_form` check relies on Python's `in` operator, which
    means CONTAINMENT for a list but SUBSTRING match for a bare string.
    That's a real latent hazard even though no two current form ids
    happen to be substrings of each other today (verified) - a future
    form named e.g. "cat" would incorrectly satisfy a requires_form of
    "beetlecat" via substring match. Normalizing every requires_form to
    a real list at load time removes the hazard entirely rather than
    relying on lucky naming to keep working. None stays None (no
    requirement) rather than becoming an empty list, since is_form_ready
    checks truthiness first."""
    if raw is None:
        return None
    if isinstance(raw, str):
        return [raw]
    return raw


#: CAST SPEED. Kyle, 15 Nov 2026: Classic's long-cast, cheap, big heal against the fast, expensive, small one
#: (Healing Wave vs Lesser Healing Wave) must each have a place - he picked "Speed sets next turn", for every caster.
#: A spell's speed is how long until its caster's NEXT turn comes round, in turns: a quick cast hands the turn back
#: early, a slow one holds it. Slow spells are bigger and cheaper per point, quick ones smaller and dearer per point
#: but they land when it matters; over a long fight they even out, so you choose by urgency and mana.
#: Untagged abilities are "normal": exactly the one turn every action cost before.
#: Kyle, 21 Nov 2026, for the turn timeline: "we have instant, short, medium, long". Instant is the snap actions
#: (shocks, stings, throws), short the 1.5-second casts (Lesser Healing Wave, Flash Heal), medium the ordinary turn and
#: long the big deliberate casts. The old words still read: quick is instant, normal medium, slow long.
#: And on the timeline (21 Nov 2026): "Instant should lift .25 of the bar max", and he picked the speeds on the
#: quarter marks, so the four sit on the bar's 0.25, 0.5, 0.75 and 1. Everything untagged, monsters included, acts at
#: medium, and config.AGI_TO_TURN_SPEED came down by the same 0.75 so a fight takes as long in seconds as before.
CAST_SPEEDS = {"instant": 0.25, "short": 0.5, "medium": 0.75, "long": 1.0,
               "quick": 0.25, "normal": 0.75, "slow": 1.0}
CAST_SPEED_NAMES = ("instant", "short", "medium", "long")
MEDIUM_SPEED = CAST_SPEEDS["medium"]


def cast_speed_label(speed):
    """The tooltip's and the timeline's word for a speed: Instant cast, Short cast, Medium cast or Long cast."""
    if speed < 0.375:
        return "Instant cast"
    if speed < 0.625:
        return "Short cast"
    if speed < 0.875:
        return "Medium cast"
    return "Long cast"


def cast_speed_value(v):
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return max(0.2, min(2.0, float(v)))
    return CAST_SPEEDS.get(str(v or "medium").lower(), MEDIUM_SPEED)


def _tide_power(ability, caster, school, recipient):
    """The Tideweaver's tide on this cast (combat/tide.power): a break's barnacles, Pressure or swell, High Water's
    height, Tempest's flood and ebb. 1.0 for everyone else."""
    if getattr(caster, "char_class", None) == "Legionnaire":
        try:
            from combat.force import power as _force_power
            return _force_power(caster, ability, school, recipient)
        except Exception:                                       # noqa: BLE001
            return 1.0
    if getattr(caster, "char_class", None) != "Tideweaver":
        return 1.0
    try:
        from combat.tide import power
        return power(caster, ability, school, recipient)
    except Exception:                                           # noqa: BLE001
        return 1.0


def _crew_bonus(caster):
    """Wave 4 crew perk (world/group_dynamics.py): +3% for a crew all in the party, +5% for a found family."""
    rid = getattr(caster, "recruit_id", None)
    if not rid:
        return 1.0
    try:
        from world.bond_manager import get_bond_manager
        bm = get_bond_manager()
        ids = [m.recruit_id for m in bm._members(bm.party)]
        return 1.0 + bm.rel.groups.crew_bonus(rid, ids)
    except Exception:
        return 1.0


def _ability_from_data(entry):
    """Build an Ability instance from one JSON entry."""
    from combat import ability_scaling as _scaling
    # Which creature types this crowd control works on - see world/creature_types.py.
    if entry.get("creature_types") or entry.get("immune_creature_types"):
        from world.creature_types import register_rule
        register_rule(entry["ability_id"], entry.get("creature_types"),
                      entry.get("immune_creature_types"))
    resource = _RESOURCE_BY_NAME.get(
        entry.get("resource_type", "mana"), ResourceType.MANA)
    ability = Ability(
        entry["ability_id"],
        entry["name"],
        resource,
        # the rank curve (combat/ability_scaling.py): ranks learned later hit harder than authored
        ranks=_scaling.curved_ranks(entry),
        cooldown=entry.get("cooldown", 0),
        effect_type=entry.get("effect_type", "damage"),
        description=entry.get("description", ""),
        duration=entry.get("duration", 0),
        stat_mods=entry.get("stat_mods", {}),
        generates=entry.get("generates"),
        # secondary_cost: a flat amount of the CASTER'S secondary resource
        # spent alongside the ordinary cost, for an ability that pays in two
        # currencies at once (a Rogue finisher: Energy AND combo points).
        # See Ability._has_secondary_resource.
        secondary_cost=entry.get("secondary_cost", 0),
        target_type=entry.get("target_type"),
        buff_scope=entry.get("buff_scope"),
        requires_talent=entry.get("requires_talent"),
        restore_resource_type=entry.get("restore_resource_type"),
        absorb=entry.get("absorb", 0),
        absorb_pct_max_health=entry.get("absorb_pct_max_health", 0.0),
        is_instant=entry.get("is_instant", False),
        consumes_hot=entry.get("consumes_hot", False),
        consumable_hot_ids=entry.get("consumable_hot_ids"),
        dispel_type=entry.get("dispel_type"),
        dispel_count=entry.get("dispel_count", 1),
        scaling=entry.get("scaling"),
        damage_share=entry.get("damage_share"),
        death_prevent=entry.get("death_prevent"),
        reflect=entry.get("reflect"),
        on_low_health=entry.get("on_low_health"),
        turn_meter_boost=entry.get("turn_meter_boost", 0),
        damage_to_shield=entry.get("damage_to_shield"),
        damage_to_heal=entry.get("damage_to_heal"),
        dot_immune=entry.get("dot_immune", False),
        on_damage_hot=entry.get("on_damage_hot"),
        max_stacks=entry.get("max_stacks", 1),
        stack_on=entry.get("stack_on"),
        dynamic_resist=entry.get("dynamic_resist"),
        same_kind_only=entry.get("same_kind_only", False),
        wipes_threat=entry.get("wipes_threat", False),
        reach=entry.get("reach"),
        health_cost_pct=entry.get("health_cost_pct", 0),
        spares_bosses=entry.get("spares_bosses", False),
        taunts_all=entry.get("taunts_all", False),
        sheds_threat_pct=entry.get("sheds_threat_pct", 0),
        immediate=entry.get("immediate"),
        variance_mode=entry.get("variance_mode"),
        reveals_intent=entry.get("reveals_intent"),
        mark=entry.get("mark"),
        bonus_vs_debuffers_pct=entry.get("bonus_vs_debuffers_pct", 0),
        breaks_on_attack=entry.get("breaks_on_attack", False),
        idle_charge=entry.get("idle_charge"),
        counter_on_miss=entry.get("counter_on_miss", False),
        trap=entry.get("trap"),
        anticipate_resist=entry.get("anticipate_resist", 0),
        crit_then_miss=entry.get("crit_then_miss"),
        variance=entry.get("variance"),
        consumes_stacks_of=entry.get("consumes_stacks_of"),
        consumes_target_stacks_of=entry.get("consumes_target_stacks_of"),
        damage_per_stack_pct=entry.get("damage_per_stack_pct", 0.0),
        cooldown_per_stack=entry.get("cooldown_per_stack", 0.0),
        scales_with_target_stacks_of=entry.get("scales_with_target_stacks_of"),
        duration_per_stack=entry.get("duration_per_stack", 0),
        max_targets=entry.get("max_targets"),
        force_proc_group=entry.get("force_proc_group"),
        is_aoe=entry.get("is_aoe", False),
        summon_pet_template=entry.get("summon_pet_template"),
        additional_pet=entry.get("additional_pet", False),
        requires_form=_normalize_requires_form(entry.get("requires_form")),
        heal_scope=entry.get("heal_scope", "lowest_ally"),
        exclusive_group=entry.get("exclusive_group"),
        heal_in_form=tuple(entry["heal_in_form"]) if entry.get("heal_in_form") else None,
        applies_dot_pct=entry.get("applies_dot_pct"),
        shapeshift_form_id=entry.get("shapeshift_form"),
        consumes_seal=entry.get("consumes_seal", False),
        proc=entry.get("proc"),
        execute_threshold_pct=entry.get("execute_threshold_pct"),
        damage_school=entry.get("damage_school"),
        requires_ranged_weapon=entry.get("requires_ranged_weapon"),
        is_stun=entry.get("is_stun", False),
        icon_id=entry.get("icon_id"),
    )
    # Riders that bend one cast (see Ability._cast_riders). Set here rather than threaded
    # through a constructor that already takes ninety arguments.
    for key in ("armor_ignore_pct", "missing_health_bonus_pct", "heals_lowest_ally_pct", "drains_pct",
                "cast_bonus_pct", "heals_party_pct_max", "target_health_bonus_pct",
                "struck_before_bonus_pct", "punish_attacker_bonus_pct"):
        if entry.get(key):
            setattr(ability, key, float(entry[key]))
    if entry.get("self_stun_turns"):
        ability.self_stun_turns = int(entry["self_stun_turns"])
    # How much spell, healing and attack power this ability adds per point: per ability, from its cooldown
    # and how many it hits (combat/ability_scaling.py). Data may name its own (the universal Wand's 0.3).
    _scaling.apply(ability, entry)
    if entry.get("heals_pct_max"):
        ability.heals_pct_max = float(entry["heals_pct_max"])
    if entry.get("drains_party_pct"):
        ability.drains_party_pct = float(entry["drains_party_pct"])
    if isinstance(entry.get("pet_mods"), dict):
        ability.pet_mods = dict(entry["pet_mods"])
    if entry.get("auto_enemy"):
        ability.auto_enemy = str(entry["auto_enemy"])
    if entry.get("applies_dot_turns"):
        ability.applies_dot_turns = int(entry["applies_dot_turns"])
    if isinstance(entry.get("party_rider"), dict):
        ability.party_rider = dict(entry["party_rider"])
    if entry.get("repeat_hits"):
        ability.repeat_hits = int(entry["repeat_hits"])
    for key in ("heals_party_pct_of_damage", "dot_heals_party_pct", "mana_per_stack", "mana_per_enemy"):
        if entry.get(key):
            setattr(ability, key, float(entry[key]))
    if entry.get("pet_lifespan"):
        ability.pet_lifespan = int(entry["pet_lifespan"])
    elif entry.get("effect_type") == "summon_pet" and int(entry.get("duration") or 0) > 0:
        # A SUMMON WITH A DURATION IS A SUMMON FOR THAT LONG (23 Nov 2026): Diego's beetle says "It fights for 5
        # turns and then stops working again" and carried duration 5, which nothing read, so it stayed for good.
        ability.pet_lifespan = int(entry["duration"])
    if entry.get("requires_fallen_enemy"):
        ability.requires_fallen_enemy = True
    for key in ("enemy_mods", "cleanses", "target_mods", "riposte", "self_buff", "creature_bonus", "consumes_dot",
                "refresh_dot", "leaves_stack"):
        if isinstance(entry.get(key), dict):
            setattr(ability, key, dict(entry[key]))
    for key in ("always_crits", "grants_turn", "health_buys_mana", "swaps_rows", "returns_dispelled_damage", "party_pets", "self_turn"):
        if entry.get(key):
            setattr(ability, key, True)
    if entry.get("exclusive_per_caster"):
        ability.exclusive_per_caster = True
    if entry.get("crits_if_target_has"):
        ability.crits_if_target_has = entry["crits_if_target_has"]
    if isinstance(entry.get("low_health_bonus"), dict):
        ability.low_health_bonus = dict(entry["low_health_bonus"])
    for key in ("high_health_bonus", "consecutive_target_bonus", "per_use_bonus"):
        if isinstance(entry.get(key), dict):
            setattr(ability, key, dict(entry[key]))
    if entry.get("cannot_miss"):
        ability.cannot_miss = True
    for key in ("delayed", "fight_turn_bonus", "target_low_turns_bonus", "self_debuff", "repeat_discount"):
        if isinstance(entry.get(key), dict):
            setattr(ability, key, dict(entry[key]))
    for key in ("wounded_allies_bonus_pct", "fallen_allies_bonus_pct", "self_damage_pct_of_heal",
                "party_resource_pct", "on_kill_repeat_pct", "requires_target_below_pct",
                "tick_growth_pct", "final_burst_mult", "idle_bonus_pct"):
        if entry.get(key):
            setattr(ability, key, float(entry[key]))
    if entry.get("restore_max_frac"):
        ability.restore_max_frac = float(entry["restore_max_frac"])
    # one copy per caster at a time (Earth Shield): casting it on someone takes it off whoever had it
    ability.unique_target = bool(entry.get("unique_target"))
    ability.dispel_each = bool(entry.get("dispel_each"))
    # THE TIDEWEAVER'S TIDE (combat/tide.py; tools/build_tideweaver.py says what each means)
    ability.tide = entry.get("tide")
    ability.tide_current = bool(entry.get("current"))
    ability.tide_wave = bool(entry.get("wave"))
    ability.tide_pressure = int(entry.get("pressure", 0) or 0)
    ability.tide_power = float(entry.get("tide_power", 0) or 0)
    ability.hit_debuff = bool(entry.get("hit_debuff"))
    ability.self_stack = dict(entry["self_stack"]) if isinstance(entry.get("self_stack"), dict) else None
    ability.spends_stacks = dict(entry["spends_stacks"]) if isinstance(entry.get("spends_stacks"), dict) else None
    ability.ranged_roll_mult = float(entry.get("ranged_roll_mult", 1.0))
    for key in ("overheal_shared", "restore_buff_each", "auto_lowest_ally", "cleanses_each_tick",
                "sure_target", "second_try_lands", "refuses_ally_buffs", "turn_on_kill",
                "absorb_refreshes", "auto_weakest_enemy", "requires_fallen_ally",
                "heals_dispelled_damage", "damage_per_dispel"):
        if entry.get(key):
            setattr(ability, key, True)
    if entry.get("max_recipients"):
        ability.max_recipients = int(entry["max_recipients"])
    # the specs that learn this ability (combat/spec_kits.py); absent = every spec of the class
    if isinstance(entry.get("specs"), list) and entry["specs"]:
        ability.specs = [str(x) for x in entry["specs"]]
    # the share of a physical strike that rides on the weapon (combat/weapon_damage.py); data may name its own
    if isinstance(entry.get("weapon_share"), (int, float)):
        ability.weapon_share = float(entry["weapon_share"])
    # CAST SPEED (Kyle, 15 Nov 2026: "Speed sets next turn"): quick / normal / slow, or a number of turns
    ability.cast_speed = cast_speed_value(entry.get("cast_speed"))
    ability.rune_element = entry.get("rune_element")      # the element of rune this builder makes, if fixed
    ability.extra_summons = list(entry.get("extra_summons") or [])     # more creatures from one summon
    # A SPECIAL THAT STRIKES WITH BOTH WEAPONS (Stormstrike, Mutilate, Wildclaw...); every other special is the
    # main hand's (15 Nov 2026)
    ability.strikes_both_weapons = bool(entry.get("strikes_both_weapons"))
    # SPEND EVERY STACK (Kyle, 26 Nov 2026, after the CoA reconstruction's Knight of Xoroth notes: "Eleven spender
    # families require at least one stack and reserve the current amount... Skulltaker and Warbringer gain 20% and 18%
    # damage per Demonfire"). spends_all: needs 1, takes everything banked. per_stack_damage: the bonus per stack spent,
    # normalised so per_stack_norm stacks hit exactly as the ability's numbers say (4 = what it used to cost).
    ability.spends_all = bool(entry.get("spends_all", False))
    ability.per_stack_damage = float(entry.get("per_stack_damage", 0.0) or 0.0)
    ability.per_stack_norm = int(entry.get("per_stack_norm", 4) or 4)
    if entry.get("pet_name"):
        ability.pet_name = entry["pet_name"]
    # a tank's high-threat strike (CombatEngine._generate_threat_from_ability)
    if entry.get("threat_mult"):
        ability.threat_mult = float(entry["threat_mult"])
    if entry.get("bonus_threat"):
        ability.bonus_threat = float(entry["bonus_threat"])
    return ability


_UNIVERSAL_ABILITY_CACHE = None


def _load_universal_ability_data():
    """Read and cache data/abilities/_universal.json - the small set of
    abilities every class gets regardless of kit (currently just Shoot
    and Wand, gated by requires_ranged_weapon so only one is ever usable
    at a time based on what's actually equipped). Returns [] if the file
    is missing/corrupt rather than crashing character creation - same
    fail-soft convention as _load_class_ability_data."""
    global _UNIVERSAL_ABILITY_CACHE
    if _UNIVERSAL_ABILITY_CACHE is not None:
        return _UNIVERSAL_ABILITY_CACHE

    import json
    path = _abilities_dir() / "_universal.json"
    if not path.exists():
        _UNIVERSAL_ABILITY_CACHE = []
        return []

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        abilities = data.get("abilities", [])
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERROR: failed to load universal abilities: {e}")
        abilities = []

    _UNIVERSAL_ABILITY_CACHE = abilities
    return abilities


def _can_ever_use(char_class, ability):
    """Shoot and Wand are only for a class that can hold something to shoot with: a level 1 druid had both on its bar and could never use either
    (26 Dec 2026)."""
    need = getattr(ability, "requires_ranged_weapon", None)
    if not need or need is True:
        return True
    kinds = [need] if isinstance(need, str) else list(need)
    try:
        from entities.proficiency import can_wear_weapon_type
        return any(can_wear_weapon_type(char_class, k) for k in kinds)
    except Exception:       # noqa: BLE001
        return True


def get_class_abilities(char_class):
    """Get the ability book for a class, loaded from data/abilities/.

    Returns an empty AbilityBook for any class without an authored kit
    (currently the 21 CoA classes), which is why every caller must tolerate
    an empty book rather than assuming at least one ability exists.

    Every class also gets the universal Shoot/Wand actions from
    _universal.json folded in - these aren't class-specific kit entries,
    so they're added on top rather than requiring every per-class JSON
    file to duplicate them.
    """
    book = AbilityBook()
    for entry in _load_class_ability_data(char_class):
        ability = _ability_from_data(entry)
        ability.trainable = not ability.requires_talent
        book.add_ability(ability)
    for entry in _load_universal_ability_data():
        ability = _ability_from_data(entry)
        if _can_ever_use(char_class, ability):
            book.add_ability(ability)
    # Flash Heal costs about what Heal does and heals less; Greater Heal costs more (combat/mana_economy.py)
    from combat.mana_economy import apply_heal_ladder
    apply_heal_ladder(book.get_all_abilities())
    return book
