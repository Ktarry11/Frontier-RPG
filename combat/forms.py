"""
Persistent shapeshift forms - Druid Bear/Cat/Dire Bear/Moonkin/Tree of
Life, Priest Shadowform. Distinct from temporary combat-cooldown "forms"
like Warlock Metamorphosis, which are just a buff with a duration (see
combat/abilities.py's existing is_instant/buff mechanism - Metamorphosis
doesn't need anything from this module).

THE KEY MECHANIC THIS MODULE ADDS: forms change which resource pool a
character draws from. Real WOTLK - confirmed via Warcraft Tavern/Wowhead
Druid guides - Bear/Dire Bear use Rage, Cat uses Energy, every other form
(including base Humanoid) uses Mana. "Shifting resets your current
resource unless talented otherwise" is also real and implemented here:
switching forms clears whatever pool you're leaving, matching that.

Per Kyle: these are meant to be PERSISTENT - toggled on and staying on
across multiple fights, not re-entered every combat like Warrior stances
effectively reset to Battle by nothing enforcing otherwise. current_form
lives on Character exactly like current_stance, but nothing auto-resets it
between fights.
"""
from combat.abilities import ResourceType

#: ARMOUR MULTIPLIERS ON THE TANK FORMS, and why they are percentages rather than bigger flat
#: numbers. Kyle, 2026-10-28: "bear form should increase armor from leather, and venomancer
#: increases from mail to balance no shield."
#:
#: A bear and a beetle tank without a shield, and their armour class is below plate - leather gear
#: carries 838 armour at level 60 and mail 1342, against plate's 2040. With only the flat +90/+150
#: these forms used to give, a dire bear sat at 37% physical reduction while the plate tanks sat at
#: 52-55%, so the druid was the worst tank in the game at the one thing a bear is for. Classic
#: solved this the same way - Bear Form multiplied the armour contribution of items rather than
#: adding to it - which is why these are armor_pct and not a larger flat bonus: a flat number that
#: works at 60 is enormous at 15 and irrelevant at 60 once gear moves on.
#:
#: REFITTED 12 Nov 2026, on the player armour curve (Character.PLAYER_MITIGATION_PER_LEVEL).
#: Kyle: "most tanks get DR from abilities and avoidance (block, dodge, parry). The only things
#: that should have high armor (even reaching cap) would be druid bears, venomancer beetles, and
#: bloodmage eternal form (as none of these forms can block OR parry) so they need high armor."
#:
#: So these no longer aim to MATCH a plate tank's armour - they aim well past it, because armour
#: is the only layer they have. Measured on recruits at 56-60 in the gear the game gives them:
#:
#:     plate + shield tank        52%   and blocks, parries and dodges on top
#:     beetle (mail)              66%
#:     eternal curse (Bloodmage)  60%   a real form since 26 Nov (the "eternal" entry below)
#:     dire bear (leather)        68%   before any Feral armour talents; the cap is 75%
#:
#: Dire Bear's multiplier is the largest because leather starts lowest; Beetle's the smallest
#: because mail starts closest and Fortitude's own talents already add to it.
# HEALTH IS BAKED INTO THE SHAPESHIFTS, AND A BEAR DODGES (Kyle, 27 Nov 2026: "Bears should be high armor dodge
# tanks. Also there should be hp baked into forms as well as armor boosts (bear, beetle, cursed etc)", with WotLK's
# Dire Bear Form: "armor contribution from items by 360%, and health by 1240"). max_health_pct is a FRACTION of max
# health, so it scales with level where a flat 1240 would be enormous at 40 and small at 80. Tank forms: Bear +25%,
# Dire Bear +30% (1240 is about 27% of a level-60 druid), Beetle and Void Monstrosity +20%, Eternal Curse +10% on top
# of its +25% Stamina. The Bloodmage's two melee curses +10%. Bears add dodge (+8, Dire +12): armour is their wall
# and dodge their avoidance, since they cannot block or parry.
FORMS = {
    "bear": {
        "no_parry": True,          # an armour form: no parry, no block (entities/character.py)
        # agility buys dodge 1.2x as fast in this form (entities/character.py, the dodge formula)
        "agility_dodge_mult": 1.2,
        "name": "Bear Form",
        "class": "Druid",
        "level_req": 10,
        "resource_type": ResourceType.RAGE,
        "description": (
            "Shifts into a bear, trading your normal Mana pool for Rage. "
            "Increases Armor and Stamina."
        ),
        "stat_mods": {"armor": 90, "stamina": 25, "armor_pct": 250, "max_health_pct": 0.25, "dodge": 8.0},
    },
    "dire_bear": {
        "no_parry": True,          # an armour form: no parry, no block (entities/character.py)
        # agility buys dodge 1.3x as fast in this form (entities/character.py, the dodge formula)
        "agility_dodge_mult": 1.3,
        "name": "Dire Bear Form",
        "class": "Druid",
        "level_req": 40,
        "resource_type": ResourceType.RAGE,
        "description": (
            "An improved Bear Form - more Armor, Stamina, and Attack "
            "Power than the base form."
        ),
        "stat_mods": {"armor": 150, "stamina": 40, "attack_power": 60, "armor_pct": 400, "max_health_pct": 0.30, "dodge": 12.0},
    },
    "cat": {
        "name": "Cat Form",
        "class": "Druid",
        "level_req": 20,
        "resource_type": ResourceType.ENERGY,
        "description": (
            "Shifts into a cat, trading your normal Mana pool for Energy. "
            "Increases Agility, attack power and critical strike chance."
        ),
        # +25% attack power (15 Nov 2026, class pass): Classic's cat form WAS the Feral's attack power (full Agility plus a
        # level-scaled bonus); here it gave a flat 20 Agility that never grew, and Feral sat at the damage aura's clamp
        "stat_mods": {"agility": 20, "crit_chance_physical": 5.0, "attack_power_pct": 25},
    },
    "moonkin": {
        "name": "Moonkin Form",
        "class": "Druid",
        "level_req": 40,  # talent-gated in real WOTLK; matches the Balance tree's Moonkin Form talent already in this engine
        "resource_type": ResourceType.MANA,
        "description": "Increases Armor and spell critical strike chance.",
        "stat_mods": {"armor": 74, "crit_chance_spell": 5.0},
    },
    "tree_of_life": {
        "name": "Tree of Life",
        "class": "Druid",
        "level_req": 50,  # talent-gated capstone in real WOTLK
        "resource_type": ResourceType.MANA,
        "description": "Increases healing done by 6% and reduces the Mana cost of your heal-over-time spells by 20%.",
        "stat_mods": {"healing_done": 0.06, "hot_cost_pct": 0.20},
    },
    # A STANCE, NOT A SHAPE (Kyle, 3 Dec 2026: "frostbolt needs to cost way way way more when it gets cryotherapy ...
    # give cryotherapist a 'stance' that causes reduced frostbolt / icelance damage, increased frostbolt / icelance
    # cost, and allows it to do the healing....so that way theres a tradeoff. Like a T0 talent"). Cryobolt and Cryolance
    # only turn the nukes into heals while the mage is in it (Character._sync_cryo_converted_abilities); in it they hit
    # for 30% less and cost 90% more. No art: the mage walks as himself.
    "cryotherapy": {
        "name": "Cryotherapy",
        "class": "Mage",
        "no_art": True,   # a stance: world/collection.class_form_path finds no picture and the mage walks as himself
        "level_req": 10,
        "resource_type": ResourceType.MANA,
        "description": ("A healer's stance. Your Frostbolt (and Ice Lance, with Cryolance) heals your neediest ally, "
                        "but deals 30% less damage and costs 90% more Mana."),
        "stat_mods": {"ability_mage_frostbolt_damage": -0.30, "ability_mage_ice_lance_damage": -0.30,
                      "ability_mage_frostbolt_cost_pct": -0.90, "ability_mage_ice_lance_cost_pct": -0.90},
    },
    "shadowform": {
        "name": "Shadowform",
        "class": "Priest",
        "level_req": 40,  # talent-gated in real WOTLK
        "resource_type": ResourceType.MANA,
        "description": "Increases Spell Power against Shadow damage.",
        "stat_mods": {"spell_power": 30},
    },
    # Cultist's Dreadnought capstone, Strength of the Black Empire: "Shed
    # your mortal form into a void monstrosity, reducing damage taken." It
    # was authored as unlock_mechanic: "void_monstrosity_form", a key no
    # engine code read, so the class's only transform did nothing - and
    # Cultist was the one form-flavoured class with no entry here at all,
    # which is why require_form was dead for it.
    #
    # A tank transform, so it keeps Mana (Insanity remains the secondary
    # resource) and trades damage for durability. damage_taken_pct is a
    # FRACTION in a stat_mods dict read through the status path, matching
    # every other ability that uses it.
    "void_monstrosity": {
        "name": "Void Monstrosity",
        "class": "Cultist",
        "level_req": 40,  # talent-gated capstone
        "resource_type": ResourceType.MANA,
        "description": (
            "Sheds your mortal shape for something from the deep. Greatly "
            "increases Armor and Stamina and reduces damage taken."
        ),
        "stat_mods": {"armor": 160, "stamina": 35, "damage_taken_pct": -0.10, "max_health_pct": 0.20},
    },
    # Venomancer - Druid-equivalent form system per Kyle ("basically a
    # Druid... Spider is energy, beetle is rage, Rot and Vizier are caster
    # dps and healer... think of it like Cat / Bear / Moonkin / Tree of
    # Life"). Same persistent-shapeshift-swaps-your-resource-pool mechanic,
    # just re-skinned: Stalking spec -> Spider (Cat-equivalent, Energy),
    # Fortitude spec -> Beetle (Bear-equivalent, Rage), Venom/Rot spec ->
    # Weaver (Moonkin-equivalent, Mana caster), Vizier spec -> Vizier Form
    # (Tree of Life-equivalent, Mana healer). CoA screenshot confirmed both
    # Weaver Form and Vizier Form as real "Ability | Shapeshift"-tagged
    # entries; Spider/Beetle aren't explicitly named as forms in the CoA
    # data but are Kyle's direct design instruction, so treated with the
    # same authority as a confirmed screenshot.
    "spider": {
        "name": "Spider Form",
        "class": "Venomancer",
        "level_req": 6,
        "resource_type": ResourceType.ENERGY,
        "description": (
            "Shifts into a spider, trading your normal Mana pool for "
            "Energy. Increases Agility and critical strike chance."
        ),
        "stat_mods": {"agility": 20, "crit_chance_physical": 5.0},
    },
    "beetle": {
        "no_parry": True,          # an armour form: no parry, no block (entities/character.py)
        "name": "Beetle Form",
        "class": "Venomancer",
        "level_req": 10,
        "resource_type": ResourceType.RAGE,
        "description": (
            "Shifts into an armored beetle, trading your normal Mana pool "
            "for Rage. Increases Armor and Stamina."
        ),
        "stat_mods": {"armor": 90, "stamina": 25, "armor_pct": 140, "max_health_pct": 0.20},
    },
    # TIDEWEAVER - LEVIATHAN FORM, the tank's shapeshift (Kyle, 20 Dec 2026: "So tank will naturally get boosts to
    # armor to offset low cloth armor", and on forms: "No caster forms. Tank is fine"). A cloth tank, so its armour
    # multiplier is the largest of the armour forms: cloth starts lowest of all. It keeps Mana (the Tide is its second
    # resource) and doubles Leviathan's Blood's health per turn (combat/tide.HP5_FORM_BONUS). Out of combat the
    # Leviathan walks the map as the sea giant (assets/forms/leviathan_<facing>.png, sheet F11).
    "leviathan": {
        "no_parry": True,          # an armour form: no parry, no block (entities/character.py)
        "name": "Leviathan Form",
        "class": "Tideweaver",
        "level_req": 10,
        "resource_type": ResourceType.MANA,
        "keeps_resource": True,
        "description": (
            "Wakes the leviathan in your blood. Greatly increases the Armor from your gear, increases Stamina, turns "
            "your Spirit into Dodge and doubles the health you regain each turn from Spirit."
        ),
        # Cloth carries no tank stats, so the form turns spirit into the avoidance a tank needs (Kyle, 21 Dec 2026:
        # "Or defense from spirit. Since no cloth has tank stats bro"). Measured at 60, the Leviathan had 7% dodge
        # against 22 to 58% avoidance for every other tank; the other armour-form tanks sit at 22 to 26% dodge
        # (Bloodmage Eternal, Venomancer Fortitude). Dodge, not defense rating, because defense splits half into
        # parry and this form has none. Armour trimmed 500% to 420% to pay for it: it sits near the armour cap, where more barely helps (measured beside them at 40 and 60).
        # 200% of Spirit since 21 Dec 2026: it was being counted twice at 100%, and a point of it buys less now.
        "stat_mods": {"armor": 120, "stamina": 30, "armor_pct": 420, "max_health_pct": 0.25,
                      "dodge_from_spirit_pct": 2.0},
    },
    "weaver": {
        "name": "Weaver Form",
        "class": "Venomancer",
        "level_req": 30,
        "resource_type": ResourceType.MANA,
        "description": (
            "Reduces spell pushback suffered from damaging attacks by "
            "70%, and periodic damage has a chance to restore mana."
        ),
        "stat_mods": {"crit_chance_spell": 5.0},
        "_source": "CoA tooltip: 'reducing spell pushback suffered from damaging attacks by 70%, and giving periodic damage dealt a 15% chance to restore 5% of your base mana. Allows periodic effects to benefit from spell haste and makes you immune to polymorph effects.' Pushback/haste-on-DoTs/polymorph-immunity have no equivalent mechanic in this engine yet (no cast-pushback, no polymorph CC type) - approximated as a spell crit bonus, matching Moonkin Form's role as this class's caster-form stat boost.",
    },
    "vizier_form": {
        "name": "Vizier Form",
        "class": "Venomancer",
        "level_req": 40,
        "resource_type": ResourceType.MANA,
        "description": "Increases healing done and reduces healing ability Mana costs.",
        "stat_mods": {"healing_done": 0.06},
    },
    # BLOODMAGE: MORTAL AND CURSED (Kyle, 26 Nov 2026: "bloodmage doesnt have it's worgen form... theyre supposed to
    # have 'mortal' and 'cursed' forms... mortal is casting and cursed is shapeshifted (like druid bear)"). Mortal is
    # no form at all, where the Shadow bolts and heals live (requires_form ["mortal"]); the three curses are the
    # worgen, where the claws and bites live (CURSED_FORMS). Blood Curse is every Bloodmage's baseline worgen;
    # Accursed Form is the Accursed spec's improved one (the melee bruiser) and Eternal Curse the Eternal spec's tank.
    # Rage is the class's own pool in either shape, so a curse keeps it (keeps_resource) rather than zeroing it the
    # way Bear Form zeroes a druid's.
    "cursed": {
        "name": "Blood Curse",
        "class": "Bloodmage",
        "level_req": 10,
        "resource_type": ResourceType.RAGE,
        "keeps_resource": True,
        "description": "Gives in to the worgen curse. Increases attack power and haste; Shadow spells need your mortal form.",
        "stat_mods": {"attack_power_pct": 10.0, "haste": 4.0, "max_health_pct": 0.10},
    },
    "accursed": {
        "name": "Accursed Form",
        "class": "Bloodmage",
        "level_req": 20,
        "resource_type": ResourceType.RAGE,
        "keeps_resource": True,
        "description": "The improved curse of the Accursed. A melee bruiser: more attack power, crit and armor.",
        "stat_mods": {"attack_power_pct": 22.0, "crit_chance_physical": 4.0, "armor_pct": 10.0, "max_health_pct": 0.10},
    },
    # CoA's Eternal Curse: "+25% total Stamina and +200% armor-from-items, so Stamina is doubly amplified" (Kyle
    # quoting it, 26 Nov 2026). Threat up and damage down, as the spec text has it. armor_pct multiplies armour,
    # which on a Bloodmage is all from items; it cannot block or parry, so armour is its whole defence.
    "eternal": {
        "no_parry": True,          # an armour form: no parry, no block (entities/character.py)
        "name": "Eternal Curse",
        "class": "Bloodmage",
        "level_req": 10,
        "resource_type": ResourceType.RAGE,
        "keeps_resource": True,
        "description": "The Eternal's tank curse. Stamina +25%, armor from items +200%, more armor and threat, for less damage.",
        "stat_mods": {"stamina_pct": 25.0, "armor_pct": 200.0, "armor": 300, "max_health_pct": 0.10},
    },
}

#: every worgen shape; a Bloodmage claw or bite requires any of them
CURSED_FORMS = ["cursed", "accursed", "eternal"]
#: the pseudo-form for "not shapeshifted": a Bloodmage's spells require it
MORTAL = "mortal"


# THE TANK FORMS ARE TANK POSTURES (combat/tank_stance.py, Kyle 27 Nov 2026): threat x3 and 15% less damage dealt,
# the same trade every tank class makes. The threat is read from tank_stance.posture_threat_pct, never from these
# stat_mods; the damage is an all_damage fraction folded in here.
from combat.tank_stance import TANK_FORMS as _TANK_FORMS, TANK_DAMAGE as _TANK_DAMAGE
for _fid in _TANK_FORMS:
    if _fid in FORMS:
        FORMS[_fid]["stat_mods"]["all_damage"] = FORMS[_fid]["stat_mods"].get("all_damage", 0) + _TANK_DAMAGE
        FORMS[_fid]["tank_posture"] = True


def get_form(form_id):
    return FORMS.get(form_id)


def available_forms(char_class, level):
    """Every form this class/level already qualifies for, in a stable
    order - used by the form-selection UI."""
    return [fid for fid, f in FORMS.items() if f["class"] == char_class and level >= f["level_req"]]


def resource_for_form(form_id):
    """The ResourceType a character in this form should draw from, or
    None if form_id doesn't exist (caller should fall back to the
    class's normal resource in that case)."""
    form = FORMS.get(form_id)
    return form["resource_type"] if form else None
