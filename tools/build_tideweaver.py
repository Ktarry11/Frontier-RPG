#!/usr/bin/env python3
"""Build data/abilities/tideweaver.json: the Tideweaver's kit (class 31, Kyle, 20 Dec 2026).

    PYTHONPATH=. python3 tools/build_tideweaver.py

Design: claude/tideweaver_design.md (v6). Kyle: "Keep them in line with other classes. If they're a bit stronger
that's OK. But not a hero class."

HOW EACH SKILL STAYS IN LINE. Every skill is cloned from a real skill of an existing class that does the same job
(TEMPLATE below): its ranks, the levels they come at, their values, their costs, its cooldown and its cast speed are
taken whole, and only what makes it a Tideweaver skill is changed - its name, its school, its target, and its `tide`
role. So a Tideweaver's filler is a Frostbolt's size, its tank strike a Judgement's, its big heal a Greater Heal's.
The class's own power on top (the tide's breaks and holds) is in combat/tide.py and is what the sims tune.

THE `tide` FIELD (read by combat/tide.py):
    rises   a spell that builds: the Leviathan's threat spells rise it, Tempest's every spell moves it, and before a
            spec (level 10) any of these rises it. Wellspring and Abyss rise by other means (currents, pushes).
    low     usable only at low tide (2 or less), and gives the spec's low-tide reward
    break   usable only at the crest (5): spends the whole tide on the spec's big spell
    ebb     the spec's Ebb: needs at least one point, lets it all go, scaled by how much
    turn    Tempest's Turn the Tide: flips the tide's direction, 1 to 4
    none    doesn't touch the tide
`pressure` (Abyss): stacks of Pressure each target takes, and the push down the turn order that comes with them.
`wave` (Tempest): a damaging spell that grows Groundswell.
"""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "abilities" / "tideweaver.json"

LEV, WELL, ABY, TEM = ("tideweaver_leviathan", "tideweaver_wellspring", "tideweaver_abyss", "tideweaver_tempest")


def _index():
    idx = {}
    for p in sorted((ROOT / "data" / "abilities").glob("*.json")):
        if p.name == "tideweaver.json":
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        ab = d.get("abilities", [])
        for a in (ab.values() if isinstance(ab, dict) else ab):
            idx[a["ability_id"]] = a
    return idx


def _shift(ranks, first_level):
    """Move a template's ranks so the first comes at `first_level`, keeping the last where it was. A skill that
    starts at or after the template's last rank (a capstone) is just that last rank, learned at `first_level`."""
    ranks = copy.deepcopy(ranks)
    lo, hi = ranks[0]["level_req"], ranks[-1]["level_req"]
    if first_level >= hi:
        top = ranks[-1]
        top["rank"] = 1
        top["level_req"] = first_level
        return [top]
    if len(ranks) == 1:
        ranks[0]["level_req"] = first_level
        return ranks
    # A template learned LATER than asked is pulled earlier the same way (21 Dec 2026). It used to keep the
    # template's own levels, so Spring Tide stayed at Circle of Healing's 29 though it asked for 20, and Hadal
    # Collapse at Chaos Bolt's 34: each spec's crest break arrived after level 20 (Kyle: "A class that only gets
    # its signature after 30 is trash").
    span = max(1, hi - lo)
    for r in ranks:
        r["level_req"] = int(round(first_level + (r["level_req"] - lo) * (hi - first_level) / span))
    return ranks


# (id, name, template, overrides). Overrides replace the template's fields; "first" moves the ranks.
# Each spec's crest break comes between 14 and 18 (Kyle, 21 Dec 2026: "Move them to about 14-18"): Rogue Wave 14,
# Barnacle Skin and Hadal Collapse 16, Spring Tide 18 (after Spring Rain at 14, which gets the tide there).
SKILLS = [
    ("attack", "Attack", "mage_attack", dict(tide="none", icon_id="ability_attack",
                                             description="Swings your weapon at an enemy.")),
    # ---------------------------------------------------------------- shared, every spec
    ("saltlash", "Saltlash", "mage_frostbolt", dict(
        damage_school="frost", tide="rises", wave=True,
        description="Deals Frost damage.")),
    # THE FIRST TEN LEVELS (23 Dec 2026, a player: "up to level 8 and having either auto attack and one spell is kinda meh"). Something new
    # every even level: Salt in the Wound at 2 and Undertow at 4 are a pair, one setting the other up, then the ward at 6 and an interrupt
    # at 8. Undertow's always a critical strike on a salted enemy, so its ranks are three quarters of Saltlash's and it's a slower cast:
    # both together come out level with a spec's own filler at 60.
    ("salt_in_the_wound", "Salt in the Wound", "shaman_flame_shock", dict(
        damage_school="nature", tide="rises", first=2,
        description="Deals Nature damage each turn for 3 turns.")),
    ("undertow", "Undertow", "mage_frostbolt", dict(
        damage_school="frost", tide="rises", wave=True, cooldown=2, cast_speed="medium", crits_if_target_has="tideweaver_salt_in_the_wound",
        ranks=[{"rank": i + 1, "level_req": l, "cost": c, "effect_value": v} for i, (l, c, v) in enumerate((
            (4, 20, 32), (10, 24, 37), (16, 29, 42), (22, 34, 46), (30, 40, 52), (38, 45, 58), (46, 51, 64), (54, 57, 70)))],
        description="Deals Frost damage. Always a critical strike on an enemy with Salt in the Wound.")),
    ("mending_current", "Mending Current", "priest_renew", dict(
        tide="rises", current=True, first=4,
        description="Heals an ally each turn. Counts as one of your currents.")),
    ("ward_of_brine", "Ward of Brine", "priest_power_word_shield", dict(
        tide="rises", stat_mods={}, first=6,
        description="Shields an ally, absorbing damage.")),
    ("cleanse_the_blood", "Cleanse the Blood", "starcaller_elunes_purification", dict(
        tide="none", first=12,
        description="Removes one poison and one disease from an ally.")),
    ("still_water", "Still Water", "mage_counterspell", dict(
        tide="none", first=8,
        description="Interrupts an enemy caster and stops them casting for 1 turn.")),
    ("drag_of_the_deep", "Drag of the Deep", "druid_entangling_roots", dict(
        tide="low", first=16, is_stun=True, duration=1, stat_mods={}, cooldown=5,
        description="Only at low tide (2 or less). An enemy loses its next turn. The next spell you cast doesn't "
                    "raise the tide.")),
    ("deep_breath", "Deep Breath", "priest_dispersion", dict(
        tide="none", requires_talent=False, self_buff=None, first=20,
        description="Restores Mana to you.")),
    ("tidebond", "Tidebond", "priest_power_word_fortitude", dict(
        tide="none", stat_mods={"hp5": 1, "mp5": 4}, first=6,
        description="The party regains health and Mana every turn.")),
    ("brinebreak", "Brinebreak", "warrior_sunder_armor", dict(
        tide="none", resource_type="mana", effect_type="debuff", duration=3, cooldown=4, first=18,
        stat_mods={"spell_damage_taken_pct": 3},
        description="Removes an enemy's magic shields. For 3 turns, new shields it gains are 50% weaker.")),
    ("tidewater_shroud", "Tidewater Shroud", "priest_fade", dict(
        tide="none", first=22,
        description="You take 40% less damage for 1 turn, and enemies lose interest in you.")),

    # ---------------------------------------------------------------- Leviathan (tank)
    ("leviathan_form", "Leviathan Form", "druid_bear_form", dict(
        specs=[LEV], tide="none", shapeshift_form="leviathan", resource_type="mana",
        description="Tank form. Dodge rises with your Spirit, and Leviathan's Blood heals you for twice as much.")),
    ("bellow_of_the_deep", "Bellow of the Deep", "druid_growl", dict(
        specs=[LEV], tide="none", resource_type="mana", requires_form=["leviathan"], first=10,
        description="Taunt. Forces an enemy to attack you.")),
    ("leviathans_grip", "Leviathan's Grip", "paladin_judgement", dict(
        specs=[LEV], tide="rises", damage_school="frost", threat_mult=2.0, first=10,
        description="Deals Frost damage and causes twice the usual threat.")),
    ("fluke_sweep", "Fluke Sweep", "starcaller_celestial_cleave", dict(
        specs=[LEV], tide="rises", damage_school="frost", max_targets=3,
        description="Deals Frost damage to an enemy and up to 2 beside it.")),
    ("brine_tremor", "Brine Tremor", "mage_arcane_explosion", dict(
        specs=[LEV], tide="rises", damage_school="frost", first=12, threat_mult=1.5,
        description="Deals Frost damage to every enemy in a row, with extra threat.")),
    ("rime_lash", "Rime Lash", "warrior_rend", dict(
        specs=[LEV], tide="rises", resource_type="mana", damage_school="frost", bonus_threat=8, first=13,
        # Rend's ranks, with its 10 rage turned into mana on Leviathan's Grip's line (about 14 + 1.55 a level)
        ranks=[{"rank": 1, "level_req": 13, "cost": 34, "effect_value": 109}, {"rank": 2, "level_req": 22, "cost": 48, "effect_value": 148}, {"rank": 3, "level_req": 29, "cost": 59, "effect_value": 176}, {"rank": 4, "level_req": 36, "cost": 70, "effect_value": 205}, {"rank": 5, "level_req": 43, "cost": 81, "effect_value": 237}, {"rank": 6, "level_req": 50, "cost": 92, "effect_value": 269}, {"rank": 7, "level_req": 58, "cost": 104, "effect_value": 301}],
        description="Deals Frost damage each turn for 3 turns, with extra threat.")),
    ("bloodtide", "Bloodtide", "priest_desperate_prayer", dict(
        specs=[LEV], tide="rises", requires_talent=False, first=14,
        description="Heals you.")),
    ("barnacle_skin", "Barnacle Skin", "mage_ice_barrier", dict(
        specs=[LEV], tide="break", requires_talent=False, duration=3, first=16,
        stat_mods={"damage_taken_pct": -0.10},
        description="Only at the crest (5 tide). Shields you, absorbing damage, 20% more for each barnacle it "
                    "spends. You take 10% less damage for 3 turns, and your health per turn stops while it lasts.")),
    ("old_hide", "Old Hide", "mage_icy_veins", dict(
        specs=[LEV], tide="low", requires_talent=False, duration=2, cooldown=5, first=16,
        stat_mods={"threat_generation_pct": -30},
        description="Only at low tide (2 or less). Doubles your health per turn for 2 turns. Your threat is 30% "
                    "lower while it lasts.")),
    ("call_of_the_leviathan", "Call of the Leviathan", "starcaller_chosen_of_the_moon", dict(
        specs=[LEV], tide="none", stat_mods={"taunt": 1}, first=24,
        description="Taunt. Forces every enemy in a row to attack you.")),
    ("shed_the_hide", "Shed the Hide", "warrior_last_stand", dict(
        specs=[LEV], tide="none", resource_type="mana", requires_talent=False, duration=4, first=28,
        description="Increases your maximum health by 30% for 4 turns.")),
    ("abyssal_endurance", "Abyssal Endurance", "warrior_shield_wall", dict(
        specs=[LEV], tide="none", resource_type="mana", requires_form=None, first=32,
        stat_mods={"damage_taken_pct": -0.5},
        description="You take 50% less damage for 2 turns.")),
    ("bleed_the_tide", "Bleed the Tide", "priest_desperate_prayer", dict(
        specs=[LEV], tide="ebb", requires_talent=False, cooldown=2, first=10,
        description="Uses all your tide. Heals you, plus 4% of your maximum health for each point used.")),

    # ---------------------------------------------------------------- Wellspring (healer)
    # 4 turns, not Rejuvenation's 3 (21 Dec 2026 smoke test): the tide rises with three allies under currents, and
    # before Spring Rain (40) a 3-turn Current on a 1-turn cooldown kept only about two covered, so a party
    # Wellspring took nine turns to rise once. effect_value is the TOTAL, so a cast heals the same, spread wider.
    ("current", "Cleansing Current", "druid_rejuvenation", dict(
        specs=[WELL], tide="none", current=True, cleanses_each_tick=True, first=10, duration=4,
        description="Heals an ally each turn, and removes a poison or a disease each time it heals. Counts as one of your currents.")),
    ("spring_rain", "Spring Rain", "druid_wild_growth", dict(
        specs=[WELL], tide="none", current=True, requires_talent=False, first=14,
        description="Heals the whole party each turn. Counts as one of your currents.")),
    ("high_water", "High Water", "shaman_healing_wave", dict(
        specs=[WELL], tide="none", tide_power=0.08, first=10,
        description="Heals an ally, 8% more for each point of tide you have.")),
    ("spring_tide", "Spring Tide", "priest_circle_of_healing", dict(
        specs=[WELL], tide="break", requires_talent=False, first=18,
        description="Only at the crest (5 tide). Heals the whole party and ends all your currents. Each ally "
                    "gets a shield worth half the healing their current had left, up to 15% of their maximum "
                    "health, for 2 turns.")),
    ("still_pool", "Still Pool", "priest_heal", dict(
        specs=[WELL], tide="low", delayed={"turns": 1}, first=12,
        description="Only at low tide (2 or less). Heals an ally at the start of your next turn.")),
    ("wellspring", "Wellspring", "starcaller_pond", dict(
        specs=[WELL], tide="none", requires_talent=False, first=26,
        description="Heals the whole party each turn.")),
    ("springs_return", "Spring's Return", "priest_dispersion", dict(
        specs=[WELL], tide="low", requires_talent=False, self_buff=None, cooldown=5,
        ranks=[{"rank": 1, "level_req": 18, "cost": 0, "effect_value": 0, "mana_restore_pct": 1}],
        description="Only at low tide (2 or less). Ends your currents on allies above 80% health. You get back "
                    "3% of your maximum Mana for each one.")),
    ("grace_of_the_leviathan", "Grace of the Leviathan", "paladin_divine_sacrifice", dict(
        specs=[WELL], tide="none", requires_talent=False, duration=3, stat_mods={"hp5": 8, "mp5": 6}, first=30,
        description="The whole party regains health and Mana each turn for 3 turns.")),
    ("upwelling", "Upwelling", "priest_greater_heal", dict(
        specs=[WELL], tide="none", cooldown=6, cast_speed="instant", is_instant=True, first=22,
        description="Emergency heal for one ally.")),
    ("leviathans_embrace", "Leviathan's Embrace", "priest_guardian_spirit", dict(
        specs=[WELL], tide="none", requires_talent=False, duration=2, stat_mods={},
        death_prevent={"hp": 1, "uses": 99}, first=36,
        description="An ally can't fall below 1 health for 2 turns.")),
    ("sanctuary_of_water", "Sanctuary of Water", "paladin_divine_sacrifice", dict(
        specs=[WELL], tide="none", requires_talent=False, stat_mods={"damage_taken_pct": -0.20}, first=40,
        description="The whole party takes 20% less damage for 2 turns.")),
    ("over_the_banks", "Over the Banks", "druid_rejuvenation", dict(
        specs=[WELL], tide="ebb", current=True, cooldown=2, first=10,
        description="Uses all your tide. Each point becomes a short healing current on an ally, the most injured "
                    "first.")),

    # ---------------------------------------------------------------- Abyss (shadow and frost)
    ("fathom_pressure", "Fathom Pressure", "warlock_shadow_bolt", dict(
        specs=[ABY], tide="none", damage_school="shadow", pressure=1, first=10,
        description="Deals Shadow damage and lays 1 stack of Pressure, which pushes the enemy's next turn back.")),
    ("blackwater_lance", "Blackwater Lance", "priest_mind_blast", dict(
        specs=[ABY], tide="none", damage_school="frost", first=12,
        description="Deals Frost damage, 8% more for each stack of Pressure on the target.")),
    ("fathom_spike", "Fathom Spike", "mage_ice_lance", dict(
        specs=[ABY], tide="none", damage_school="frost", target_type="enemy_aoe", max_targets=2, first=14,
        description="Deals Frost damage to an enemy and the one beside it.")),
    ("sinking_field", "Sinking Field", "mage_arcane_explosion", dict(
        specs=[ABY], tide="none", damage_school="shadow", pressure=1, first=18,
        description="Deals Shadow damage to every enemy in a row and lays 1 stack of Pressure on each.")),
    # Three damage-over-time spells (Kyle, 21 Dec 2026: "I'd like a few dots if possible... not just another
    # affliction Warlock"). Each one is tied to the deep: Black Brine lays Pressure, Leech of the Deep grows heavier,
    # Silt Plume hangs over a whole row. Cloned from Corruption, Curse of Agony and Blizzard.
    ("black_brine", "Black Brine", "warlock_corruption", dict(
        specs=[ABY], tide="none", damage_school="frost", pressure=1, first=11,
        description="Deals Frost damage each turn for 4 turns and lays 1 stack of Pressure.")),
    ("leech_of_the_deep", "Leech of the Deep", "warlock_curse_of_agony", dict(
        specs=[ABY], tide="none", damage_school="shadow", first=20,
        description="Deals Shadow damage each turn.")),
    ("silt_plume", "Silt Plume", "mage_blizzard", dict(
        specs=[ABY], tide="none", damage_school="shadow", target_type="enemy_aoe", first=28,
        description="Deals Shadow damage to every enemy in a row each turn for 3 turns.")),
    ("hadal_collapse", "Hadal Collapse", "warlock_chaos_bolt", dict(
        specs=[ABY], tide="break", damage_school="shadow", target_type="enemy_aoe", requires_talent=False,
        first=16,
        description="Only at the crest (5 tide). Spends all Pressure on a row of enemies. Deals Shadow damage, "
                    "20% more for each stack, and pushes their next turns back 25%. Your own next turn is pushed "
                    "back 15%.")),
    ("cold_dark", "Cold Dark", "mage_icy_veins", dict(
        specs=[ABY], tide="low", requires_talent=False, duration=1, cooldown=4, stat_mods={"crit_chance_spell": 100},
        first=16,
        description="Only at low tide (2 or less). Your next Abyss spell is a critical strike. It doesn't raise "
                    "the tide.")),
    ("benthic_prison", "Benthic Prison", "mage_polymorph", dict(
        specs=[ABY], tide="low", creature_types=None, first=24,
        description="Only at low tide (2 or less). Traps an enemy for 2 turns. Damage breaks it, and the enemy "
                    "acts as soon as it's free.")),
    ("hadal_gaze", "Hadal Gaze", "shaman_purge", dict(
        specs=[ABY], tide="none", first=26,
        description="Removes one magic effect from an enemy.")),
    ("anchor", "Anchor", "warlock_curse_of_weakness", dict(
        specs=[ABY], tide="none", duration=4, stat_mods={"magic_damage_taken_pct": 5}, first=22,
        description="The enemy takes 5% more magic damage for 4 turns.")),
    ("abyssal_shell", "Abyssal Shell", "mage_ice_barrier", dict(
        specs=[ABY], tide="none", requires_talent=False, first=20,
        description="Shields you, absorbing damage.")),
    ("ten_thousand_fathoms", "Ten Thousand Fathoms", "mage_icy_veins", dict(
        specs=[ABY], tide="none", requires_talent=False, first=40,
        description="For 3 turns, you lay twice as many stacks of Pressure and have more haste.")),
    ("surface", "Surface", "priest_dispersion", dict(
        specs=[ABY], tide="ebb", requires_talent=False, self_buff=None, cooldown=2,
        ranks=[{"rank": 1, "level_req": 10, "cost": 0, "effect_value": 0, "mana_restore_pct": 2}],
        description="Uses all your tide. Each point gives back 2.5% of your maximum Mana and brings your next "
                    "turn 12% sooner.")),

    # ---------------------------------------------------------------- Tempest (nature and frost)
    ("salt_spray", "Salt Spray", "mage_frostbolt", dict(
        specs=[TEM], tide="rises", damage_school="nature", wave=True, first=10,
        description="Deals Nature damage.")),
    ("shorebreak", "Shorebreak", "starcaller_celestial_cleave", dict(
        specs=[TEM], tide="rises", damage_school="frost", wave=True, max_targets=None, first=12,
        description="Deals Frost damage to every enemy in a row.")),
    ("crosscurrent", "Crosscurrent", "priest_mind_blast", dict(
        specs=[TEM], tide="rises", damage_school="nature", wave=True, target_type="enemy_aoe", max_targets=2,
        first=14,
        description="Deals Nature damage to 2 enemies.")),
    ("sleet_squall", "Sleet Squall", "priest_shadow_word_pain", dict(
        specs=[TEM], tide="rises", damage_school="frost", first=22,
        description="Deals Frost damage each turn for 4 turns.")),
    ("whirlpool", "Whirlpool", "mage_blast_wave", dict(
        specs=[TEM], tide="rises", damage_school="frost", wave=True, first=18, stat_mods={"forced_front": 1},
        duration=2,
        description="Deals Frost damage to every enemy in a row and drags them into the front row for 2 turns.")),
    ("rogue_wave", "Rogue Wave", "mage_pyroblast", dict(
        specs=[TEM], tide="break", damage_school="frost", requires_talent=False, first=14,
        description="Only at the top of the flood (5 tide). Deals Frost damage, 5% more for each stack of "
                    "Groundswell it spends.")),
    ("calm_before", "Calm Before", "mage_presence_of_mind", dict(
        specs=[TEM], tide="low", requires_talent=False, first=16,
        description="Only at low tide (2 or less). Your next spell is instant. This one doesn't move the tide.")),
    ("ebbing_wake", "Ebbing Wake", "mage_frost_nova", dict(
        specs=[TEM], tide="low", damage_school="nature", target_type="enemy", stat_mods={"forced_back": 1},
        duration=2, is_stun=False, first=22,
        description="Only at low tide (2 or less). Moves an enemy into the back row for 2 turns and pulls one "
                    "from the back row to the front.")),
    ("sea_spray", "Sea Spray", "warlock_curse_of_weakness", dict(
        specs=[TEM], tide="none", duration=4, stat_mods={"nature_damage_taken_pct": 5, "frost_damage_taken_pct": 5},
        first=24,
        description="The enemy takes 5% more Nature and Frost damage from everyone for 4 turns.")),
    ("stormwall", "Stormwall", "mage_ice_barrier", dict(
        specs=[TEM], tide="none", requires_talent=False, first=20,
        description="Shields you, absorbing damage.")),
    ("storm_front", "Storm Front", "mage_icy_veins", dict(
        specs=[TEM], tide="none", requires_talent=False, first=40,
        description="For 3 turns, one spell each turn moves the tide 1 extra step, Groundswell can't reset, and "
                    "you have more haste.")),
    ("turn_the_tide", "Turn the Tide", "mage_icy_veins", dict(
        specs=[TEM], tide="turn", requires_talent=False, duration=2, cooldown=2, stat_mods={"haste": 10},
        ranks=[{"rank": 1, "level_req": 10, "cost": 0, "effect_value": 100}],
        description="Changes the tide's direction. Needs between 1 and 4 tide. You have more haste for 2 turns.")),

    # ---------------------------------------------------------------- taught by talents (requires_talent)
    ("coral_plating", "Coral Plating", "priest_power_word_shield", dict(
        specs=[LEV], tide="none", requires_talent=True, stat_mods={"armor_pct": 15}, absorb_pct_max_health=None,
        duration=3, cooldown=5, first=20,
        description="Increases an ally's armor by 15% for 3 turns.")),
    ("wake_of_the_hill", "Wake of the Hill", "starcaller_eclipse_of_fury", dict(
        specs=[LEV], tide="rises", requires_talent=True, stat_mods={"damage_dealt_pct": -10}, duration=2, first=30,
        threat_mult=1.5,
        description="Gives you threat on every enemy in a row, and they deal 10% less damage for 2 turns.")),
    ("the_hill_rises", "The Hill Rises", "mage_icy_veins", dict(
        specs=[LEV], tide="none", requires_talent=True, cooldown=10, duration=3, stat_mods={"armor_pct": 10},
        first=50,
        description="For 3 turns, your tide can't fall, every hit you take raises it by 1, and reaching the "
                    "crest casts a Barnacle Skin at half strength.")),
    ("unsinkable", "Unsinkable", "priest_guardian_spirit", dict(
        specs=[LEV], tide="none", requires_talent=True, target_type="self", duration=3, cooldown=15,
        stat_mods={}, death_prevent={"hp": 1, "uses": 1}, first=50,
        description="For 3 turns, the next hit that would kill you leaves you at 1 health and fills your tide.")),
    ("bell_of_the_deep", "Bell of the Deep", "priest_dispel_magic", dict(
        specs=[WELL], tide="none", requires_talent=True, target_type="party", dispel_each=True, first=20,
        description="Removes one magic effect from every member of the party.")),
    ("tidal_bloom", "Tidal Bloom", "druid_wild_growth", dict(
        specs=[WELL], tide="none", current=True, requires_talent=True, cooldown=4, first=30,
        description="Puts a current on everyone in the party, healing them each turn.")),
    ("the_bell_mothers_toll", "The Bell Mother's Toll", "priest_circle_of_healing", dict(
        specs=[WELL], tide="none", requires_talent=True, cooldown=8, first=50,
        description="Heals the whole party, makes every current you have running heal right away, and raises "
                    "the tide by 2.")),
    ("the_ghost_moves", "The Ghost Moves", "priest_fade", dict(
        specs=[ABY], tide="none", requires_talent=True, cooldown=10, stat_mods={"damage_taken_pct": -0.8},
        first=30,
        description="You take 80% less damage for 1 turn, and the tide rises by 2.")),
    ("call_of_the_trench_ghost", "Call of the Trench Ghost", "mage_icy_veins", dict(
        specs=[ABY], tide="none", requires_talent=True, cooldown=10, duration=3, stat_mods={"haste": 10}, first=50,
        description="For 3 turns, every enemy's next turn is pushed back 12% each turn and the tide rises by 1.")),
    ("coils_thrash", "Coil's Thrash", "mage_arcane_explosion", dict(
        specs=[TEM], tide="rises", wave=True, requires_talent=True, damage_school="nature", first=20,
        description="Deals Nature damage to every enemy in a row.")),
    ("kelp_snare", "Kelp Snare", "warlock_curse_of_weakness", dict(
        specs=[TEM], tide="none", requires_talent=True, target_type="enemy_aoe", duration=3, cooldown=5,
        stat_mods={"forced_front": 1, "magic_damage_taken_pct": 5}, first=30,
        description="Holds a row of enemies in the front row for 3 turns. They take 5% more magic damage.")),
    ("grandmothers_coil", "Grandmother's Coil", "mage_icy_veins", dict(
        specs=[TEM], tide="none", requires_talent=True, cooldown=10, duration=3, first=50,
        description="For 3 turns, every spell gets both the flood and ebb bonuses, and Groundswell can't reset.")),
]

#: fields that only make sense on the template's own class, dropped from every clone
DROP = ("_source", "_tuning", "_spec_source", "_design_note", "_over_time_lifted", "_implementation_note",
        "_resized", "_level_note", "_trim", "_spell_fix", "_rank_note", "_fix", "_balance", "_balance_2",
        "_feral_rework", "_design", "_regrowth_split", "_stormstrike_fix", "_static_source", "_spend_all_source",
        "_drain_note", "_source2", "specs", "requires_form", "requires_talent", "exclusive_group", "icon_id",
        "formula_identity")


def build():
    idx = _index()
    out = []
    missing = []
    for sid, name, tpl, ov in SKILLS:
        if tpl not in idx:
            missing.append(tpl)
            continue
        a = copy.deepcopy(idx[tpl])
        for k in DROP:
            a.pop(k, None)
        ov = dict(ov)
        first = ov.pop("first", None)
        a["ability_id"] = f"tideweaver_{sid}"
        a["name"] = name
        a["icon_id"] = f"tideweaver_{sid}"
        if a.get("resource_type") not in ("mana",):
            a["resource_type"] = "mana"
        if first is not None and "ranks" not in ov:
            a["ranks"] = _shift(a["ranks"], first)
        for k, v in ov.items():
            if v is None:
                a.pop(k, None)
            else:
                a[k] = v
        a["_source"] = (f"Tideweaver (claude/tideweaver_design.md v6), cloned from {tpl}: its ranks, values, costs, "
                        f"cooldown and speed, so the skill sits where the game's own does (tools/build_tideweaver.py)")
        out.append(a)
    if missing:
        raise SystemExit(f"templates not found: {missing}")
    data = {
        "class": "Tideweaver",
        "_source_note": ("Class 31 (Kyle, 20 Dec 2026). Built by tools/build_tideweaver.py from claude/"
                         "tideweaver_design.md: every skill is a clone of an existing class's skill that does the "
                         "same job, so its numbers are the game's own; combat/tide.py adds the Tide."),
        "abilities": out,
    }
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(out)} skills")
    # the spellbook's tabs (data/spellbook_tabs_coa.json): the shared skills on the class tab, each spec's on its own
    tabs_path = ROOT / "data" / "spellbook_tabs_coa.json"
    tabs = json.loads(tabs_path.read_text(encoding="utf-8"))
    tabs["Tideweaver"] = {a["ability_id"]: ("core" if a["ability_id"] == "tideweaver_attack" else
                                            (a["specs"][0] if a.get("specs") else SHARED_TABS.get(a["ability_id"][11:], "class"))) for a in out}
    tabs_path.write_text(json.dumps(tabs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


#: which ribbon a shared skill goes under, by the spec it's nearest to (Kyle, 27 Dec 2026: "my sweet tideweaver doesnt split spells up? :(")
SHARED_TABS = {k: "tideweaver_" + v for k, v in {
    "saltlash": "tempest", "undertow": "tempest", "salt_in_the_wound": "abyss", "still_water": "abyss", "brinebreak": "abyss", "mending_current": "wellspring",
    "ward_of_brine": "wellspring", "cleanse_the_blood": "wellspring", "drag_of_the_deep": "leviathan", "tidewater_shroud": "leviathan"}.items()}


if __name__ == "__main__":
    sys.exit(build())
