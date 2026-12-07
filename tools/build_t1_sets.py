#!/usr/bin/env python3
"""Build the thirty Tier 1 class sets into data/items/gear_sets.json (the t1_* sets only; T0 is left alone).

    python3 tools/build_t1_sets.py [--dry-run]

Kyle, 5 Dec 2026, all of which this file is (claude/t1_set_bonuses_DRAFT.md):

  * "6 pieces to avoid a headache of art prompts": head, shoulders, chest, hands, legs, feet;
  * "hybrid classes, or classes with multiple roles, get unique sets": one set per class, a VERSION per way the
    class plays (78), swapped free at an Artifact Keeper the way T0's are;
  * "Cryotherapy and enhancement tanking continue"; "Farstrider can get a separate one"; Inspiration is "a ranged
    kind of magic dps style with buffs"; "Grovekeeper, fleshweaver, and cryotherapist are all kind of dps healers";
  * "bonuses at 2/4/6 where 4 and 6 are more specialized. I don't want each bonus to just be raw stats": the
    2-piece is the role's, the 4-piece makes one named ability better, the 6-piece is the signature proc;
  * "anything that resets a CD ... actually targets a skill with a CD" (checked here against data/abilities),
    "Serpent fang should already heal", "Kill bonuses shouldn't be a thing as these are for Dungeons or raids";
  * "For stats it could be pretty standard for specs": T0's per-spec profiles (tools/build_t0_sets.PROFILES);
  * names approved ("They're good"); item level 68, the T1 raid ladder (docs/backlog_nov17_onwards.md 3a); 75 since 7 Dec 2026.

No drop source yet: T1 tokens are in data/items/set_tokens.json for the Artifact Keepers, and the raids come later.

WHERE THE NUMBERS COME FROM. As T0: each piece's primary-stat total and armour are the loot generator's own for an
epic of that slot, armour type and item level (the median of 40 rolls), so a set piece is as big as a good epic of
its level and is worth wearing for its bonuses. Only the split is authored, per version.
"""
import contextlib
import io
import json
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
OUT = ROOT / "data" / "items" / "gear_sets.json"

SLOTS = ["head", "shoulder", "chest", "hands", "legs", "feet"]
#: Kyle, 7 Dec 2026, asked whether the raid or the Horn's 75 should move: "Move it to 75....crafting reward should be
#: hard earned and slow". T1 is item level 75, level with the Horn's Exalted and the Crafters' Guild's tokens.
ITEM_LEVEL, REQUIRED = 75, 60

SETS = {
    "Warrior": ("Bastion of the Broken Gate", "Broken Gate"),
    "Paladin": ("Oathsworn Radiance", "Oathsworn"),
    "Knight of Xoroth": ("Brimstone Dominion", "Brimstone"),
    "Guardian": ("Bulwark of the Last Stand", "Last Stand"),
    "Cultist": ("Raiment of the Black Empire", "Black Empire"),
    "Starcaller": ("Moonforged Aegis", "Moonforged"),
    "Sun Cleric": ("Zenith Regalia", "Zenith"),
    "Primalist": ("Thunderhoof Warplate", "Thunderhoof"),
    "Shaman": ("Earthfury's Mantle", "Earthfury"),
    "Hunter": ("Trueflight Battlegear", "Trueflight"),
    "Witch Hunter": ("Ashen Inquisitor's Mail", "Ashen Inquisitor's"),
    "Tinker": ("Overclocked Exo-Rig", "Overclocked"),
    "Venomancer": ("Broodmother's Embrace", "Broodmother's"),
    "Reaper": ("Soulreaver's Shroud", "Soulreaver's"),
    "Rogue": ("Nightstalker's Garb", "Nightstalker's"),
    "Druid": ("Heartwood Vestments", "Heartwood"),
    "Barbarian": ("Warchief's Ancestral Hide", "Ancestral"),
    "Witch Doctor": ("Loa-Blessed Regalia", "Loa-Blessed"),
    "Felsworn": ("Felbound Harness", "Felbound"),
    "Templar": ("Argent Vigil", "Argent Vigil"),
    "Bloodmage": ("Sanguine Covenant", "Covenant"),
    "Ranger": ("Windrunner's Pursuit", "Windrunner's"),
    "Runemaster": ("Runecarver's Battlegarb", "Runecarver's"),
    "Priest": ("Vestments of the High Choir", "High Choir"),
    "Mage": ("Arcanist's Ascendancy", "Arcanist's"),
    "Warlock": ("Doomcaller's Attire", "Doomcaller's"),
    "Necromancer": ("Lichbound Shroud", "Lichbound"),
    "Pyromancer": ("Phoenixfire Robes", "Phoenixfire"),
    "Chronomancer": ("Regalia of the Endless Hour", "Endless Hour"),
    "Stormbringer": ("Tempestcaller's Raiment", "Tempestcaller's"),
}

#: six piece words per kind, in SLOTS order
WORDS = {
    "melee": ["Helm", "Pauldrons", "Breastplate", "Gauntlets", "Legplates", "Sabatons"],
    "ranged": ["Coif", "Spaulders", "Hauberk", "Grips", "Leggings", "Boots"],
    "tank": ["Greathelm", "Shoulderguards", "Chestguard", "Handguards", "Legguards", "Warboots"],
    "caster": ["Crown", "Mantle", "Robes", "Gloves", "Trousers", "Slippers"],
    "healer": ["Halo", "Shoulderpads", "Vestments", "Handwraps", "Legwraps", "Sandals"],
    "bard": ["Crest", "Mantle", "Tabard", "Grips", "Greaves", "Boots"],
    "horn": ["Hood", "Shoulders", "Jerkin", "Gloves", "Breeches", "Treads"],
    "hybrid": ["Headguard", "Epaulets", "Harness", "Fists", "Tassets", "Treads"],
    "frost": ["Hood", "Shawl", "Raiment", "Mitts", "Skirt", "Footwraps"],
}

# ------------------------------------------------------------------------------------------------- bonus helpers
def eff(text, **effects):
    return {"text": text, "effects": effects}


def proc(trigger, chance=1.0, icd=0, **kw):
    """chance is written here as a fraction (0.25) and stored in percent, the unit the proc engine reads."""
    p = {"trigger": trigger, "chance": int(round(chance * 100)), "icd": icd}
    p.update(kw)
    return p


def one(text, p, **effects):
    b = {"text": text, "proc": p}
    if effects:
        b["effects"] = effects
    return b


def many(text, procs, **effects):
    b = {"text": text, "procs": procs}
    if effects:
        b["effects"] = effects
    return b


def crit(abilities, **kw):
    """A crit of one of these abilities (damage or heal)."""
    return proc("on_damage_cast", crit_only=True, ability_filter=list(abilities), **kw)


def heal_crit(abilities, **kw):
    return proc("on_heal_cast", crit_only=True, ability_filter=list(abilities), **kw)


def buff(eid, name, turns, **mods):
    return {"effect_id": eid, "name": name, "effect_type": "buff", "duration": turns, "stat_mods": mods,
            "on_target": False}


def empower(abilities, label, **kw):
    return dict(abilities=list(abilities), label=label, **kw)


# the 2-piece, by role (one per role, the same for every version in it)
ROLE_TWO = {
    "damage": one("Your critical strikes have a 25% chance to refund 15% of that ability's cost.",
                  proc("on_damage_cast", 0.25, crit_only=True, refund_cost_pct=0.15)),
    "tank": many("Each time you block, dodge or parry, you take 2% less damage for 2 turns, stacking to 6%.",
                 [proc(t, apply_effect=dict(buff("t1_tank_steady", "Steadfast", 2, physical_damage_taken_pct=-2,
                                                   magic_damage_taken_pct=-2), max_stacks=3))
                  for t in ("on_block", "on_avoid")]),
    "healer": eff("Your heals on an ally below 35% health are 15% stronger.", low_health_healing_pct=0.15),
    "damage_healer": one("Your damage also heals your lowest ally for 5% of the damage dealt.",
                         proc("on_damage_cast", smart_heal_pct=5)),
}

# ------------------------------------------------------------------------------------------------- the versions
# (key, label, T0 stat profile, words, role, 4-piece, 6-piece). Ability ids are checked against data/abilities.
V = {}

V["Warrior"] = [
    ("arms_fury", "Arms / Fury", "melee_str", "melee", "damage",
     eff("Mortal Strike and Bloodthirst deal 15% more.", ability_warrior_mortal_strike_damage=0.15,
         ability_warrior_bloodthirst_damage=0.15),
     one("Overpower and Whirlwind crits give 10 Rage.",
         crit(["warrior_overpower", "warrior_whirlwind"], grant_resource={"resource": "rage", "amount": 10}))),
    ("protection", "Protection", "tank_str", "tank", "tank",
     eff("Shield Wall lasts 1 turn longer.", ability_warrior_shield_wall_duration=1),
     one("Each block has a 25% chance to make your next Devastate free and deal 30% more.",
         proc("on_block", 0.25, icd=1, empower=empower(["warrior_devastate"], "Devastate", cost_pct=1.0,
                                                      damage_pct=0.3)))),
]
V["Paladin"] = [
    ("holy", "Holy", "healer_int", "healer", "healer",
     eff("Holy Shock heals 15% more and crits 10% more often.", ability_paladin_holy_shock_healing=0.15,
         ability_paladin_holy_shock_crit=10),
     one("Holy Light crits splash 30% of the heal onto the lowest other ally.",
         heal_crit(["paladin_holy_light"], splash_heal={"pct": 0.3, "max_targets": 1, "lowest": True}))),
    ("protection", "Protection", "tank_hybrid", "tank", "tank",
     eff("Avenger's Shield deals 20% more and hits one more target.", ability_paladin_avengers_shield_damage=0.2,
         ability_paladin_avengers_shield_extra_targets=1),
     one("Each block has a 20% chance to reset Avenger's Shield.",
         proc("on_block", 0.2, icd=1, reset_cooldown="paladin_avengers_shield"))),
    ("retribution", "Retribution", "hybrid_str", "melee", "damage",
     eff("Crusader Strike costs 25% less.", ability_paladin_crusader_strike_cost_pct=0.25),
     one("Crusader Strike crits have a 25% chance to cast a free Exorcism.",
         crit(["paladin_crusader_strike"], chance=0.25, icd=1, cast_ability="paladin_exorcism"))),
]
V["Knight of Xoroth"] = [
    ("hellfire_war", "Hellfire / War", "hybrid_str", "melee", "damage",
     eff("Skulltaker deals 15% more.", ability_knight_of_xoroth_skulltaker_damage=0.15),
     one("Sever and Gore crits have a 30% chance to cast a free Infernal Strike.",
         crit(["knight_of_xoroth_sever", "knight_of_xoroth_gore"], chance=0.3, icd=1,
              cast_ability="knight_of_xoroth_infernal_strike"))),
    ("defiance", "Defiance", "tank_hybrid", "tank", "tank",
     eff("Shieldgore deals 20% more.", ability_knight_of_xoroth_shieldgore_damage=0.2),
     one("When you're hit, 15% chance to summon a burst of imps that deals shadowflame damage to the attacker.",
         proc("on_damage_taken", 0.15, icd=1, damage_flat=70, school="shadow"))),
]
V["Guardian"] = [
    ("gladiator", "Gladiator", "melee_str", "melee", "damage",
     eff("Centurion Strike deals 15% more.", ability_guardian_centurion_strike_damage=0.15),
     one("Reprisal crits give you a shield worth 10% of your maximum health.",
         crit(["guardian_reprisal"], apply_effect={"effect_id": "t1_gladiator_shield", "name": "Gladiator's Guard",
                                                   "effect_type": "buff", "duration": 3, "absorb_pct_max_health": 0.1,
                                                   "on_target": False}))),
    ("inspiration", "Inspiration", "hybrid_str", "bard", "damage",
     eff("Ballad of Steel and Sound of War deal 15% more.", ability_guardian_ballad_of_steel_damage=0.15,
         ability_guardian_sound_of_war_damage=0.15),
     one("Ballad of Steel crits add 1 turn to every song you have running on the party.",
         crit(["guardian_ballad_of_steel"], extend_buffs={
             "abilities": ["guardian_song_of_steel", "guardian_inspiring_presence", "guardian_standard_of_valiance",
                           "guardian_song_of_battle"], "turns": 1}))),
    ("vanguard", "Vanguard", "tank_str", "tank", "tank",
     eff("Pulverize deals 20% more damage and threat.", ability_guardian_pulverize_damage=0.2),
     one("Each block has a 20% chance to make your next Shield Challenge taunt every enemy.",
         proc("on_block", 0.2, icd=1, empower=empower(["guardian_shield_challenge"], "Shield Challenge",
                                                      taunts_all=True)))),
]
V["Cultist"] = [
    ("corruption", "Corruption", "hybrid_str", "caster", "damage",
     one("Horrorbolt builds 10 more Insanity.",
         proc("on_damage_cast", ability_filter=["cultist_horrorbolt"], grant_resource={"resource": "insanity",
                                                                                     "amount": 10})),
     one("Obliteration Beam crits give back 30 Insanity.",
         crit(["cultist_obliteration_beam"], grant_resource={"resource": "insanity", "amount": 30}))),
    ("dreadnought", "Dreadnought", "tank_hybrid", "tank", "tank",
     eff("Void Strikes deal 15% more.", ability_cultist_void_strikes_damage=0.15),
     many("Each block builds 10 Insanity and has a 15% chance to make your next Void Strikes free.",
          [proc("on_block", grant_resource={"resource": "insanity", "amount": 10}),
           proc("on_block", 0.15, icd=1, empower=empower(["cultist_void_strikes"], "Void Strikes", cost_pct=1.0))])),
    ("godblade", "Godblade", "hybrid_str", "melee", "damage",
     eff("Netherstrike deals 15% more.", ability_cultist_netherstrike_damage=0.15),
     one("Entropic Strike crits reset Blade of the Empire.",
         crit(["cultist_entropic_strike"], reset_cooldown="cultist_blade_of_the_empire"))),
    ("heretic", "Heretic", "healer_int", "healer", "damage_healer",
     eff("Malevolence's healing is 15% stronger.", ability_cultist_malevolence_healing=0.15),
     one("Eldritch Shock crits on an enemy also heal your lowest ally for 50% of the damage.",
         crit(["cultist_eldritch_shock"], smart_heal_pct=50))),
]
V["Starcaller"] = [
    ("moon_guard", "Moon Guard", "tank_hybrid", "tank", "tank",
     eff("Starburst deals 15% more.", ability_starcaller_starburst_damage=0.15),
     one("Each dodge has a 20% chance to make your next Starsweep free.",
         proc("on_dodge", 0.2, icd=1, empower=empower(["starcaller_starsweep"], "Starsweep", cost_pct=1.0)))),
    ("moon_priest", "Moon Priest", "healer", "healer", "healer",
     eff("Hand of Elune heals 15% more.", ability_starcaller_hand_of_elune_healing=0.15),
     one("Huntress Shot crits make your next Hand of Elune free.",
         crit(["starcaller_huntress_shot"], icd=1, empower=empower(["starcaller_hand_of_elune"], "Hand of Elune",
                                                                    cost_pct=1.0)))),
    ("sentinel", "Sentinel", "caster", "ranged", "damage",
     eff("Moon Arrow deals 15% more.", ability_starcaller_moon_arrow_damage=0.15),
     one("Huntress Shot crits have a 25% chance to make your next Starfire Shot free and 30% stronger.",
         crit(["starcaller_huntress_shot"], chance=0.25, icd=1,
              empower=empower(["starcaller_starfire_shot"], "Starfire Shot", cost_pct=1.0, damage_pct=0.3)))),
    ("warden", "Warden", "hybrid_str", "melee", "damage",
     eff("Astral Blade costs 20% less.", ability_starcaller_astral_blade_cost_pct=0.2),
     one("Starsunder crits give back 15% of your mana.",
         crit(["starcaller_starsunder"], grant_resource={"resource": "mana", "pct_max": 0.15}))),
]
V["Sun Cleric"] = [
    ("blessings", "Blessings", "healer_intspi", "healer", "healer",
     eff("Bless lasts 1 turn longer.", ability_sun_cleric_bless_duration=1),
     one("Your heals have a 25% chance to splash 25% onto two more allies.",
         proc("on_heal_cast", 0.25, splash_heal={"pct": 0.25, "max_targets": 2, "lowest": True}))),
    ("piety", "Piety", "caster", "caster", "damage",
     eff("Dawnsear and Sunflare deal 15% more.", ability_sun_cleric_dawnsear_damage=0.15,
         ability_sun_cleric_sunflare_damage=0.15),
     one("Dawnsear and Sunflare crits make your next Radiant Flame free and 30% stronger.",
         crit(["sun_cleric_dawnsear", "sun_cleric_sunflare"], icd=1,
              empower=empower(["sun_cleric_radiant_flame"], "Radiant Flame", cost_pct=1.0, damage_pct=0.3)))),
    ("valkyrie", "Valkyrie", "hybrid_str", "melee", "damage",
     eff("Justice deals 15% more.", ability_sun_cleric_justice_damage=0.15),
     one("Glorious Execution crits heal up to four allies for half the damage dealt.",
         crit(["sun_cleric_glorious_execution"], icd=1,
              splash_heal={"pct": 0.5, "max_targets": 4}))),
    ("seraphim", "Seraphim", "tank_hybrid", "tank", "tank",
     eff("Gavel of Light's cooldown is 1 turn shorter.", ability_sun_cleric_gavel_of_light_cooldown=1),
     one("Each block shields you for 5% of your maximum health.",
         proc("on_block", icd=1, apply_effect={"effect_id": "t1_seraphim_ward", "name": "Seraph's Ward",
                                               "effect_type": "buff", "duration": 2, "absorb_pct_max_health": 0.05,
                                               "on_target": False}))),
]
V["Primalist"] = [
    ("geomancy", "Geomancy", "hybrid_str", "caster", "damage",
     eff("Stoneshard deals 15% more.", ability_primalist_stoneshard_damage=0.15),
     one("Seismic Crash crits give 15 Rage.",
         crit(["primalist_seismic_crash"], grant_resource={"resource": "rage", "amount": 15}))),
    ("wildwalker", "Wildwalker", "hybrid_str", "melee", "damage",
     eff("Rylak's Bite deals 15% more, and your pet deals 10% more.", ability_primalist_rylaks_bite_damage=0.15,
         pet_damage=0.1),
     one("Bleed ticks have a 15% chance to give 5 Rage.",
         proc("on_damage_cast", 0.15, ticks_only=True, school_filter=["physical"],
              grant_resource={"resource": "rage", "amount": 5}))),
    ("grovekeeper", "Grovekeeper", "hybrid_str", "hybrid", "damage_healer",
     eff("Hand of the Earthmother heals 15% more.", ability_primalist_hand_of_the_earthmother_healing=0.15),
     many("Every hit heals your lowest ally for 10% of the damage, and every heal makes your next hit deal 10% more.",
          [proc("on_damage_cast", smart_heal_pct=10),
           proc("on_heal_cast", apply_effect=buff("t1_grove_surge", "Grove Surge", 1, damage_dealt_pct=10))])),
    ("mountain_king", "Mountain King", "tank_hybrid", "tank", "tank",
     eff("Mountain Hammer deals 20% more.", ability_primalist_mountain_hammer_damage=0.2),
     many("Each dodge gives 5 Rage and has a 15% chance to reset Mountain Hammer.",
          [proc("on_dodge", grant_resource={"resource": "rage", "amount": 5}),
           proc("on_dodge", 0.15, icd=1, reset_cooldown="primalist_mountain_hammer")])),
]
V["Shaman"] = [
    ("elemental", "Elemental", "caster", "caster", "damage",
     eff("Lava Burst deals 15% more.", ability_shaman_lava_burst_damage=0.15),
     one("Flame Shock ticks have a 20% chance to reset Lava Burst.",
         proc("on_damage_cast", 0.2, ticks_only=True, ability_filter=["shaman_flame_shock"],
              reset_cooldown="shaman_lava_burst"))),
    ("enhancement", "Enhancement", "melee_agi", "melee", "damage",
     eff("Stormstrike and your melee attacks deal 10% more.", physical_damage_pct=0.1),
     one("Melee crits have a 20% chance to make your next Lightning Bolt free and 30% stronger.",
         proc("on_damage_cast", 0.2, crit_only=True, icd=1, school_filter=["physical"],
              empower=empower(["shaman_lightning_bolt"], "Lightning Bolt", cost_pct=1.0, damage_pct=0.3)))),
    ("restoration", "Restoration", "healer_intspi", "healer", "healer",
     eff("Riptide's cooldown is 1 turn shorter.", ability_shaman_riptide_cooldown=1),
     one("Riptide has a 20% chance to splash 30% of its heal onto one more ally.",
         proc("on_heal_cast", 0.2, ability_filter=["shaman_riptide"],
              splash_heal={"pct": 0.3, "max_targets": 1, "lowest": True}))),
    ("enhancement_tank", "Enhancement Tank", "tank_agi", "tank", "tank",
     eff("You take 5% less physical damage.", physical_damage_taken_pct=-0.05),
     one("Each dodge or parry has a 20% chance to cast a free Earth Shock on the attacker.",
         proc("on_avoid", 0.2, icd=1, cast_ability="shaman_earth_shock"))),
]
V["Hunter"] = [
    ("hunter", "Beast Mastery / Marksmanship / Survival", "ranged_agi", "ranged", "damage",
     eff("Aimed Shot and Explosive Shot deal 15% more, and your pet deals 10% more.",
         ability_hunter_aimed_shot_damage=0.15, ability_hunter_explosive_shot_damage=0.15, pet_damage=0.1),
     one("Steady Shot crits have a 25% chance to reset Aimed Shot.",
         crit(["hunter_steady_shot"], chance=0.25, icd=1, reset_cooldown="hunter_aimed_shot"))),
]
V["Witch Hunter"] = [
    ("black_knight", "Black Knight", "tank_agi", "tank", "tank",
     eff("Witchblight's self-heal is 15% stronger.", ability_witch_hunter_witchblight_healing=0.15),
     many("Each parry brands the attacker, and your next Dawn Blade heals you for 30% of its damage.",
          [proc("on_parry", icd=1, apply_effect=buff("t1_black_knight_brand", "Brand of the Black Knight", 3)),
           proc("on_damage_cast", ability_filter=["witch_hunter_dawn_blade"], require_effect="t1_black_knight_brand",
                leech_pct=0.3)])),
    ("ranged", "Boltslinger / Houndmaster", "ranged_agi", "ranged", "damage",
     eff("Heartseeking Bolt and Shadowblast deal 15% more.", ability_witch_hunter_heartseeking_bolt_damage=0.15,
         ability_witch_hunter_shadowblast_damage=0.15),
     one("Heartseeking Bolt crits reset Quickdraw and give 15 Focus.",
         crit(["witch_hunter_heartseeking_bolt"], reset_cooldown="witch_hunter_quickdraw",
              grant_resource={"resource": "focus", "amount": 15}))),
    ("inquisition", "Inquisition", "melee_agi", "melee", "damage",
     eff("Purifier's Edge deals 15% more.", ability_witch_hunter_purifiers_edge_damage=0.15),
     one("Purifier's Edge crits reset Fiery Judgement.",
         crit(["witch_hunter_purifiers_edge"], reset_cooldown="witch_hunter_fiery_judgement"))),
]
V["Tinker"] = [
    ("demolition", "Demolition", "ranged_agi", "ranged", "damage",
     eff("Sticky Bomb deals 15% more.", ability_tinker_sticky_bomb_damage=0.15),
     one("Rocket Launcher crits reset Sticky Bomb.",
         crit(["tinker_rocket_launcher"], reset_cooldown="tinker_sticky_bomb"))),
    ("invention", "Invention", "healer_int", "healer", "healer",
     eff("Emergency Heal heals 15% more.", ability_tinker_emergency_heal_healing=0.15),
     one("Repair Shot crits splash 30% of the heal onto the lowest other ally.",
         heal_crit(["tinker_repair_shot"], splash_heal={"pct": 0.3, "max_targets": 1, "lowest": True}))),
    ("mechanics", "Mechanics", "hybrid_agi", "melee", "damage",
     eff("Mechsuit: Laser Beam deals 15% more.", ability_tinker_mechsuit_laser_beam_damage=0.15),
     one("Mechsuit: Combustion crits reset Mechsuit: Laser Beam.",
         crit(["tinker_mechsuit_combustion"], reset_cooldown="tinker_mechsuit_laser_beam"))),
]
V["Venomancer"] = [
    ("fortitude", "Fortitude", "tank_agi", "tank", "tank",
     eff("Carapace Crash deals 20% more.", ability_venomancer_carapace_crash_damage=0.2),
     one("Each time you're hit, 15% chance to make your next Chitin Rush free.",
         proc("on_damage_taken", 0.15, icd=1, empower=empower(["venomancer_chitin_rush"], "Chitin Rush",
                                                              cost_pct=1.0)))),
    ("stalking", "Stalking", "hybrid_agi", "melee", "damage",
     eff("Widowmaker deals 15% more.", ability_venomancer_widowmaker_damage=0.15),
     one("Venom Fang crits have a 25% chance to reset Widowmaker.",
         crit(["venomancer_venom_fang"], chance=0.25, icd=1, reset_cooldown="venomancer_widowmaker"))),
    ("venom", "Venom", "caster", "caster", "damage",
     eff("Venom Bolt deals 15% more.", ability_venomancer_venom_bolt_damage=0.15),
     one("Spore ticks have a 15% chance to reset Mycosis.",
         proc("on_damage_cast", 0.15, ticks_only=True, ability_filter=["venomancer_spore"],
              reset_cooldown="venomancer_mycosis"))),
    ("vizier", "Vizier", "healer", "healer", "healer",
     eff("Green Salve heals 15% more.", ability_venomancer_green_salve_healing=0.15),
     one("Green Salve crits cast a free Serpent's Fang at the nearest enemy.",
         proc("on_heal_cast", crit_only=True, ability_filter=["venomancer_green_salve"], icd=1,
              cast_ability="venomancer_serpents_fang"))),
]
V["Reaper"] = [
    ("harvest_soul", "Harvest / Soul", "melee_agi", "melee", "damage",
     eff("Reap and Deathchaser deal 15% more.", ability_reaper_reap_damage=0.15,
         ability_reaper_deathchaser_damage=0.15),
     one("Reap crits give 10 extra Souls and reset Wraithblade.",
         crit(["reaper_reap"], reset_cooldown="reaper_wraithblade", grant_resource={"resource": "souls",
                                                                                   "amount": 10}))),
    ("domination", "Domination", "tank_agi", "tank", "tank",
     eff("Soul Strike deals 20% more.", ability_reaper_soul_strike_damage=0.2),
     many("Each parry gives 5 Souls, and a third of parries make your next Spectral Scythe free.",
          [proc("on_parry", grant_resource={"resource": "souls", "amount": 5}),
           proc("on_parry", 0.33, icd=1, empower=empower(["reaper_spectral_scythe"], "Spectral Scythe",
                                                         cost_pct=1.0))])),
]
V["Rogue"] = [
    ("rogue", "Assassination / Combat / Subtlety", "melee_agi", "melee", "damage",
     eff("Finishing moves cost 15% less Energy.", **{f"ability_rogue_{f}_cost_pct": 0.15 for f in (
         "eviscerate", "envenom", "rupture", "slice_and_dice", "kidney_shot", "expose_armor")}),
     one("Finishing moves have a 20% chance to give back 2 combo points.",
         proc("on_damage_cast", 0.2, icd=1, ability_filter=["rogue_eviscerate", "rogue_envenom", "rogue_rupture",
                                                            "rogue_kidney_shot", "rogue_expose_armor"],
              grant_resource={"resource": "combo", "amount": 40}))),
]
V["Druid"] = [
    ("balance", "Balance", "caster", "caster", "damage",
     eff("Starfire deals 15% more.", ability_druid_starfire_damage=0.15),
     one("Moonfire and Insect Swarm ticks have a 15% chance to reset Starfire.",
         proc("on_damage_cast", 0.15, ticks_only=True, ability_filter=["druid_moonfire", "druid_insect_swarm"],
              reset_cooldown="druid_starfire"))),
    ("cat", "Feral (Cat)", "melee_agi", "melee", "damage",
     eff("Shred and Mangle deal 15% more.", ability_druid_shred_damage=0.15, ability_druid_mangle_damage=0.15),
     one("Rake ticks have a 20% chance to give a combo point.",
         proc("on_damage_cast", 0.2, ticks_only=True, ability_filter=["druid_rake"],
              grant_resource={"resource": "combo", "amount": 20}))),
    ("tank", "Feral (Bear)", "tank_druid", "tank", "tank",
     eff("Maul deals 20% more damage and threat.", ability_druid_maul_damage=0.2),
     many("Each dodge gives 5 Rage and has a 20% chance to make your next Swipe free.",
          [proc("on_dodge", grant_resource={"resource": "rage", "amount": 5}),
           proc("on_dodge", 0.2, icd=1, empower=empower(["druid_swipe_bear"], "Swipe", cost_pct=1.0))])),
    ("restoration", "Restoration", "healer_intspi", "healer", "healer",
     eff("Rejuvenation lasts 1 turn longer.", ability_druid_rejuvenation_duration=1),
     one("Wild Growth has a 25% chance to also heal your lowest ally for 30% of its healing.",
         proc("on_heal_cast", 0.25, ability_filter=["druid_wild_growth"], icd=1,
              smart_heal_pct=30))),
]
V["Barbarian"] = [
    ("ancestry_brutality", "Ancestry / Brutality", "melee_str", "melee", "damage",
     eff("Smash and Barbaric Whirl deal 15% more.", ability_barbarian_smash_damage=0.15,
         ability_barbarian_barbaric_whirl_damage=0.15),
     one("Crits have a 10% chance to reset Killing Spree and Ancestral Roar.",
         proc("on_damage_cast", 0.1, crit_only=True, icd=2,
              reset_cooldown={"abilities": ["barbarian_killing_spree", "barbarian_ancestral_roar"]}))),
    ("headhunting", "Headhunting", "ranged_agi", "ranged", "damage",
     eff("Javelin Toss deals 15% more, and Throw Weapon 10% more.", ability_barbarian_javelin_toss_damage=0.15,
         ability_barbarian_throw_weapon_damage=0.1),
     one("Throw Weapon has a 25% chance to come back and hit a second time.",
         proc("on_damage_cast", 0.25, icd=1, ability_filter=["barbarian_throw_weapon"],
              cast_ability="barbarian_throw_weapon"))),
]
V["Witch Doctor"] = [
    ("brewing", "Brewing", "healer_intspi", "healer", "healer",
     eff("Potion Toss heals 15% more.", ability_witch_doctor_potion_toss_healing=0.15),
     one("Splash Potion has a 20% chance to reset Voodoo Cauldron.",
         proc("on_heal_cast", 0.2, ability_filter=["witch_doctor_splash_potion"], icd=1,
              reset_cooldown="witch_doctor_voodoo_cauldron"))),
    ("voodoo", "Voodoo", "caster", "caster", "damage",
     eff("Hexfire deals 15% more.", ability_witch_doctor_hexfire_damage=0.15),
     one("Hex of Malice ticks have a 15% chance to reset Shadowflare.",
         proc("on_damage_cast", 0.15, ticks_only=True, ability_filter=["witch_doctor_hex_of_malice"],
              reset_cooldown="witch_doctor_shadowflare"))),
    ("shadowhunting", "Shadowhunting", "ranged_agi", "ranged", "damage",
     eff("Malefic Arrow deals 15% more.", ability_witch_doctor_malefic_arrow_damage=0.15),
     one("Spirit Glaive crits reset Hex of Malice.",
         crit(["witch_doctor_spirit_glaive"], reset_cooldown="witch_doctor_hex_of_malice"))),
]
V["Felsworn"] = [
    ("infernal", "Infernal", "hybrid_agi", "caster", "damage",
     eff("Fel Fireball deals 15% more.", ability_felsworn_fel_fireball_damage=0.15),
     one("Your crits give 10 Felfury.",
         proc("on_damage_cast", crit_only=True, grant_resource={"resource": "felfury", "amount": 10}))),
    ("slayer", "Slayer", "hybrid_agi", "melee", "damage",
     eff("Chaos Rush deals 15% more.", ability_felsworn_chaos_rush_damage=0.15),
     one("Annihilan Strike crits reset Fury Unleashed.",
         crit(["felsworn_annihilan_strike"], reset_cooldown="felsworn_fury_unleashed"))),
    ("tyrant", "Tyrant", "tank_agi", "tank", "tank",
     eff("Felrend deals 20% more.", ability_felsworn_felrend_damage=0.2),
     many("Each dodge or parry gives 10 Felfury and has a 20% chance to make your next Tyrant's Gaze free.",
          [proc("on_avoid", grant_resource={"resource": "felfury", "amount": 10}),
           proc("on_avoid", 0.2, icd=1, empower=empower(["felsworn_tyrants_gaze"], "Tyrant's Gaze",
                                                        cost_pct=1.0))])),
]
V["Templar"] = [
    ("crusader_zealot", "Crusader / Zealot", "melee_agi", "melee", "damage",
     eff("Righteous Lunge deals 15% more.", ability_templar_righteous_lunge_damage=0.15),
     one("Holy Cleave crits cast a free Vindication.",
         crit(["templar_holy_cleave"], icd=1, cast_ability="templar_vindication"))),
    ("oathkeeper", "Oathkeeper", "tank_agi", "tank", "tank",
     eff("Barrier of Light lasts 1 turn longer.", ability_templar_barrier_of_light_duration=1),
     many("Each dodge has a 20% chance to shield you for 5% of your maximum health and make your next Righteous Lunge free.",
          [proc("on_dodge", 0.2, icd=1, apply_effect={"effect_id": "t1_oath_mend", "name": "Oath Ward",
                                                       "effect_type": "buff", "duration": 2,
                                                       "absorb_pct_max_health": 0.05, "on_target": False},
                empower=empower(["templar_righteous_lunge"], "Righteous Lunge", cost_pct=1.0))])),
]
V["Bloodmage"] = [
    ("accursed", "Accursed", "melee_agi", "melee", "damage",
     eff("Veinburst deals 15% more.", ability_bloodmage_veinburst_damage=0.15),
     one("Your bleeds heal you for 10% of their damage.",
         proc("on_damage_cast", ticks_only=True, school_filter=["physical", "shadow"], leech_pct=0.1))),
    ("eternal", "Eternal", "tank_agi", "tank", "tank",
     eff("Bloodfang Bite deals 20% more damage and threat.", ability_bloodmage_bloodfang_bite_damage=0.2),
     one("Bloodfang Bite crits shield you for 8% of your maximum health.",
         crit(["bloodmage_bloodfang_bite"], apply_effect={"effect_id": "t1_eternal_feed", "name": "Feeding",
                                                          "effect_type": "buff", "duration": 2,
                                                          "absorb_pct_max_health": 0.08, "on_target": False}))),
    ("sanguine", "Sanguine", "caster", "caster", "damage",
     eff("Bloodbolt deals 15% more.", ability_bloodmage_bloodbolt_damage=0.15),
     one("Your spell crits heal you for 25% of the damage.",
         proc("on_damage_cast", crit_only=True, school_filter=["shadow"], leech_pct=0.25))),
    ("fleshweaver", "Fleshweaver", "healer_flesh", "healer", "damage_healer",
     eff("Hemoglobe heals 15% more.", ability_bloodmage_hemoglobe_healing=0.15),
     one("Crimson Tide crits heal the whole party for 30% of the damage dealt.",
         proc("on_damage_cast", crit_only=True, ability_filter=["bloodmage_crimson_tide"], include_ticks=True,
              splash_heal={"pct": 0.3, "max_targets": 4}))),
]
V["Ranger"] = [
    ("archery", "Archery", "ranged_agi", "ranged", "damage",
     eff("Precision Shot and Skullpiercer deal 15% more.", ability_ranger_precision_shot_damage=0.15,
         ability_ranger_skullpiercer_damage=0.15),
     one("Precision Shot crits reset Skullpiercer.",
         crit(["ranger_precision_shot"], reset_cooldown="ranger_skullpiercer"))),
    ("farstrider", "Farstrider", "ranged_agi", "horn", "damage",
     eff("Horn of War, Horn of Alacrity and Battle Screech last 1 turn longer.", ability_ranger_horn_of_war_duration=1,
         ability_ranger_horn_of_alacrity_duration=1, ability_ranger_battle_screech_duration=1),
     one("Woodland Arrow hits have a 15% chance to reset whichever horn is waiting.",
         proc("on_damage_cast", 0.15, icd=2, ability_filter=["ranger_woodland_arrow"],
              reset_cooldown={"abilities": ["ranger_horn_of_war", "ranger_horn_of_alacrity",
                                            "ranger_battle_screech"]}))),
    ("brigand", "Brigand", "melee_agi", "melee", "damage",
     eff("Ravage deals 15% more.", ability_ranger_ravage_damage=0.15),
     one("When an enemy misses you, your next Flank crits.",
         proc("on_avoid", icd=1, empower=empower(["ranger_flank"], "Flank", crit=True)))),
]
V["Runemaster"] = [
    ("melee", "Engravement / Riftblade", "hybrid_int", "hybrid", "damage",
     eff("Runeblade deals 15% more.", ability_runemaster_runeblade_damage=0.15),
     one("Melee crits have a 20% chance to cast a free Runic Brand.",
         proc("on_damage_cast", 0.2, crit_only=True, icd=2, school_filter=["physical"],
              cast_ability="runemaster_runic_brand"))),
    ("glyphic", "Glyphic", "caster", "caster", "damage",
     eff("Elemental Burst deals 15% more.", ability_runemaster_elemental_burst_damage=0.15),
     one("Elemental Burst crits reset Glyphic Ruin.",
         crit(["runemaster_elemental_burst"], reset_cooldown="runemaster_glyphic_ruin"))),
]
V["Priest"] = [
    ("holy_disc", "Discipline / Holy", "healer", "healer", "healer",
     eff("Power Word: Shield absorbs 15% more, and Renew lasts 1 turn longer.",
         ability_priest_power_word_shield_potency=0.15, ability_priest_renew_duration=1),
     one("Greater Heal crits leave a shield on the target worth 5% of their maximum health.",
         heal_crit(["priest_greater_heal"], apply_effect={"effect_id": "t1_choir_ward", "name": "Choir's Ward",
                                                          "effect_type": "buff", "duration": 3,
                                                          "absorb_pct_max_health": 0.05, "on_healed": True}))),
    ("shadow", "Shadow", "caster", "caster", "damage",
     eff("Mind Blast deals 15% more.", ability_priest_mind_blast_damage=0.15),
     one("Shadow Word: Pain ticks have a 15% chance to reset Mind Blast.",
         proc("on_damage_cast", 0.15, ticks_only=True, ability_filter=["priest_shadow_word_pain"],
              reset_cooldown="priest_mind_blast"))),
]
V["Mage"] = [
    ("damage", "Arcane / Fire / Frost", "caster", "caster", "damage",
     eff("Arcane Missiles, Fireball and Frostbolt deal 10% more.", ability_mage_arcane_missiles_damage=0.1,
         ability_mage_fireball_damage=0.1, ability_mage_frostbolt_damage=0.1),
     one("Crits have a 15% chance to make your next Arcane Missiles, Fireball or Frostbolt free.",
         proc("on_damage_cast", 0.15, crit_only=True, icd=1,
              empower=empower(["mage_arcane_missiles", "mage_fireball", "mage_frostbolt"], "spell",
                              cost_pct=1.0)))),
    ("cryotherapist", "Cryotherapist", "cryomancer", "frost", "damage_healer",
     eff("Frostbolt costs 25% less mana.", ability_mage_frostbolt_cost_pct=0.25),
     one("Frostbolt crits in Cryotherapy also heal your lowest ally for 30% of the damage.",
         proc("on_damage_cast", crit_only=True, ability_filter=["mage_frostbolt"], require_form="cryotherapy",
              smart_heal_pct=30))),
]
V["Warlock"] = [
    ("warlock", "Affliction / Demonology / Destruction", "caster", "caster", "damage",
     eff("Corruption and Immolate last 1 turn longer.", ability_warlock_corruption_duration=1,
         ability_warlock_immolate_duration=1),
     one("Damage-over-time ticks have a 10% chance to reset Chaos Bolt.",
         proc("on_damage_cast", 0.1, ticks_only=True, icd=1, reset_cooldown="warlock_chaos_bolt"))),
]
V["Necromancer"] = [
    ("necromancer", "Animation / Death / Rime", "caster", "caster", "damage",
     eff("Your minions and diseases deal 10% more.", pet_damage=0.1, dot_damage=0.1),
     one("Disease ticks have a 10% chance to give back 5% of your Life Force.",
         proc("on_damage_cast", 0.1, ticks_only=True, grant_resource={"resource": "life_force", "pct_max": 0.05}))),
]
V["Stormbringer"] = [
    ("stormbringer", "Lightning / Maelstrom / Wind", "caster", "caster", "damage",
     eff("Shock deals 15% more.", ability_stormbringer_shock_damage=0.15),
     one("Shock crits give 20 extra Static.",
         crit(["stormbringer_shock"], grant_resource={"resource": "static", "amount": 20}))),
]
V["Pyromancer"] = [
    ("damage", "Draconic / Incineration", "caster", "caster", "damage",
     eff("Lava Shard and Flare Bolt deal 15% more.", ability_pyromancer_lava_shard_damage=0.15,
         ability_pyromancer_flare_bolt_damage=0.15),
     one("Explode crits reset Lava Shard.",
         crit(["pyromancer_explode"], reset_cooldown="pyromancer_lava_shard"))),
    ("flameweaving", "Flameweaving", "healer", "healer", "healer",
     eff("Kindle heals 15% more.", ability_pyromancer_kindle_healing=0.15),
     one("Phoenix Dive resets Phoenix Egg.",
         proc("on_cast", ability_filter=["pyromancer_phoenix_dive"], reset_cooldown="pyromancer_phoenix_egg"))),
]
V["Chronomancer"] = [
    ("damage", "Artificer / Infinite", "caster_spi", "caster", "damage",
     eff("Wand of Time and Anomaly Spike deal 15% more.", ability_chronomancer_wand_of_time_damage=0.15,
         ability_chronomancer_anomaly_spike_damage=0.15),
     one("Decomposition ticks have a 15% chance to make your next Anomaly Spike crit.",
         proc("on_damage_cast", 0.15, ticks_only=True, icd=1, ability_filter=["chronomancer_decomposition"],
              empower=empower(["chronomancer_anomaly_spike"], "Anomaly Spike", crit=True)))),
    ("time", "Time", "healer", "healer", "healer",
     eff("Reverse Wound heals 15% more.", ability_chronomancer_reverse_wound_healing=0.15),
     one("Reverse Wound crits also cast a free Accelerated Recovery.",
         heal_crit(["chronomancer_reverse_wound"], icd=1, cast_ability="chronomancer_accelerated_recovery"))),
]


# ------------------------------------------------------------------------------------------------- build
def _ability_ids():
    ids = {}
    for f in (ROOT / "data" / "abilities").glob("*.json"):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue

        def walk(o):
            if isinstance(o, dict):
                if "ability_id" in o:
                    ids[o["ability_id"]] = o
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(d)
    return ids


def check(bad):
    """Every ability named exists; every reset lands on an ability with a cooldown of 2 or more; nobody kills."""
    known = _ability_ids()
    for cls, versions in V.items():
        for key, label, prof, words, role, four, six in versions:
            for bonus in (four, six):
                blobs = [bonus.get("proc")] + list(bonus.get("procs") or [])
                for k in (bonus.get("effects") or {}):
                    if k.startswith("ability_"):
                        aid = next((a for a in known if k.startswith(f"ability_{a}_")
                                    and k[len(a) + 9:] in ("damage", "healing", "crit", "cooldown", "duration",
                                                           "cost_pct", "extra_targets", "potency")), None)
                        if aid is None:
                            bad.append(f"{cls} {label}: no ability behind {k}")
                        elif k.endswith("_cooldown") and int(known[aid].get("cooldown") or 0) < 2:
                            bad.append(f"{cls} {label}: {k} cuts a cooldown of {known[aid].get('cooldown')}")
                for p in [b for b in blobs if b]:
                    if p.get("trigger") == "on_kill":
                        bad.append(f"{cls} {label}: a kill bonus")
                    for a in p.get("ability_filter") or []:
                        if a not in known:
                            bad.append(f"{cls} {label}: no ability {a}")
                    r = p.get("reset_cooldown")
                    rs = ([r] if isinstance(r, str) else (r or {}).get("abilities") or []) if r else []
                    for a in rs + [x for x in [p.get("cast_ability")] if x] + list((p.get("empower") or {}).get(
                            "abilities") or []):
                        if a not in known:
                            bad.append(f"{cls} {label}: no ability {a}")
                    for a in rs:
                        if a in known and int(known[a].get("cooldown") or 0) < 2:
                            bad.append(f"{cls} {label}: resets {a}, whose cooldown is {known[a].get('cooldown')}")
    return bad


def split_whole(total, shares):
    out = {k: int(total * v) for k, v in shares.items()}
    first = next(iter(shares))
    out[first] += total - sum(out.values())
    return {k: v for k, v in out.items() if v > 0}


def budgets(gen, char_class):
    out = {}
    for slot in SLOTS:
        prim, armor, kind = [], [], None
        for seed in range(40):
            random.seed(seed * 7919 + ITEM_LEVEL)
            it = gen.generate_item_for_class(char_class, ITEM_LEVEL, slot=slot, rarity="epic")
            prim.append(sum(it.primary_stats.values()))
            armor.append(it.armor_value)
            kind = it.armor_type
        out[slot] = (int(statistics.median(prim)), int(statistics.median(armor)), kind)
    return out


def _sec(stat, raw):
    """One secondary on the item scale: ratings in rating points (never under 5), spell power and healing lifted."""
    from entities.power_scale import lift, lift_rating, RATING_KEYS
    from entities.item_budget import MIN_RATING
    if stat in RATING_KEYS:
        return max(MIN_RATING, int(lift_rating(stat, raw)))
    return max(1, int(round(lift(stat, raw))))


def build():
    from build_t0_sets import PROFILES
    with contextlib.redirect_stdout(io.StringIO()):
        from entities.loot_generator import LootGenerator
    gen = LootGenerator()
    sets = {}
    for char_class, (set_name, word) in SETS.items():
        slug = char_class.lower().replace(" ", "_")
        budget = budgets(gen, char_class)
        chest = budget["chest"][0]
        variants = {}
        for key, label, prof, words, role, four, six in V[char_class]:
            p = PROFILES[prof]
            pieces = {}
            for i, slot in enumerate(SLOTS):
                total = budget[slot][0]
                pieces[slot] = {
                    "name": f"{word} {WORDS[words][i]}",
                    "primary_stats": split_whole(total, p["split"]),
                    # T1 secondaries a notch above T0's, as an epic's are. T0's profiles are on the OLD scale (whole
                    # percents of a rating, pre-lift spell power): T0's own pieces were lifted afterwards by
                    # tools/rescale_power_stats.py, so T1 lifts them here (5 Dec 2026: "+1 Hit Rating (0.1%)" on a T1
                    # chest), and no rating ever lands under Kyle's 5-point floor
                    "secondary_stats": {k: _sec(k, v * 1.4 * total / chest) for k, v in p["sec"].items()},
                }
            variants[key] = {"label": label, "profile": prof, "role": role, "pieces": pieces,
                             "bonuses": {"2": ROLE_TWO[role], "4": four, "6": six}}
        sets[f"t1_{slug}"] = {
            "name": set_name, "class": char_class, "tier": "T1", "rarity": "epic",
            "armor_type": budget["chest"][2],
            "slots": {slot: {"item_level": ITEM_LEVEL, "required_level": REQUIRED, "armor": budget[slot][1]}
                      for slot in SLOTS},
            "variants": variants,
        }
    return sets


def main():
    bad = check([])
    if bad:
        print("T1 sets: refusing to build -")
        for b in bad:
            print("  -", b)
        return 1
    sets = build()
    raw = OUT.read_text(encoding="utf-8")
    doc = json.loads(raw)
    doc["sets"] = {k: v for k, v in doc["sets"].items() if not k.startswith("t1_")}
    doc["sets"].update(sets)
    versions = sum(len(s["variants"]) for s in sets.values())
    print(f"T1: {len(sets)} sets, {versions} versions, {versions * len(SLOTS)} pieces")
    if "--dry-run" in sys.argv:
        return 0
    OUT.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
