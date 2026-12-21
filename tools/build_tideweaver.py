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
                                             description="Strike the target with your weapon, dealing physical damage.")),
    # ---------------------------------------------------------------- shared, every spec
    ("saltlash", "Saltlash", "mage_frostbolt", dict(
        damage_school="frost", tide="rises", wave=True,
        description="Lash an enemy with freezing brine, dealing Frost damage.")),
    ("mending_current", "Mending Current", "priest_renew", dict(
        tide="rises", current=True, first=4,
        description="Wrap an ally in a small current that heals them each turn.")),
    ("ward_of_brine", "Ward of Brine", "priest_power_word_shield", dict(
        tide="rises", stat_mods={}, first=8,
        description="Cover an ally in a skin of brine that absorbs damage.")),
    ("cleanse_the_blood", "Cleanse the Blood", "starcaller_elunes_purification", dict(
        tide="none", first=12,
        description="Wash the blood clean, removing a poison and a disease from an ally.")),
    ("still_water", "Still Water", "mage_counterspell", dict(
        tide="none", first=14,
        description="Still the water round an enemy caster, interrupting them. They can't cast for a turn.")),
    ("drag_of_the_deep", "Drag of the Deep", "druid_entangling_roots", dict(
        tide="low", first=16, is_stun=True, duration=1, stat_mods={}, cooldown=5,
        description="Low tide only. The deep pulls at one enemy and it loses its next turn. The current holds you "
                    "too, so the next spell you cast can't rise the tide.")),
    ("deep_breath", "Deep Breath", "priest_dispersion", dict(
        tide="none", requires_talent=False, self_buff=None, first=20,
        description="Breathe in the sea. You recover a large share of your Mana.")),
    ("tidebond", "Tidebond", "priest_power_word_fortitude", dict(
        tide="none", stat_mods={"hp5": 1}, first=6,
        description="Bind the party to your tide. Everyone regains a little health every turn.")),
    ("brinebreak", "Brinebreak", "warrior_sunder_armor", dict(
        tide="none", resource_type="mana", effect_type="debuff", duration=3, cooldown=4, first=18,
        stat_mods={"spell_damage_taken_pct": 3},
        description="Salt eats through an enemy's protection. Its magic shields are stripped away, any new one "
                    "it gains for three turns is only half as strong, and it takes 3% more spell damage.")),
    ("tidewater_shroud", "Tidewater Shroud", "priest_fade", dict(
        tide="none", first=22,
        description="Slip beneath the surface. You take less damage this turn and enemies lose interest in you.")),

    # ---------------------------------------------------------------- Leviathan (tank)
    ("leviathan_form", "Leviathan Form", "druid_bear_form", dict(
        specs=[LEV], tide="none", shapeshift_form="leviathan", resource_type="mana",
        description="Wake the leviathan in your blood. Your armor from gear is greatly increased, you take on more "
                    "Stamina, and the health you regain each turn from Spirit is doubled. Your threat is tripled "
                    "and your damage is lower while you hold this shape.")),
    ("bellow_of_the_deep", "Bellow of the Deep", "druid_growl", dict(
        specs=[LEV], tide="none", resource_type="mana", requires_form=["leviathan"], first=10,
        description="Taunt. A bellow from the deep forces an enemy to attack you.")),
    ("leviathans_grip", "Leviathan's Grip", "paladin_judgement", dict(
        specs=[LEV], tide="rises", damage_school="frost", threat_mult=2.0, first=10,
        description="Crush an enemy in the leviathan's grip, dealing Frost damage and a great deal of threat.")),
    ("fluke_sweep", "Fluke Sweep", "starcaller_celestial_cleave", dict(
        specs=[LEV], tide="rises", damage_school="frost", max_targets=3,
        description="Sweep the great tail through an enemy and up to two beside it, dealing Frost damage.")),
    ("brine_tremor", "Brine Tremor", "mage_arcane_explosion", dict(
        specs=[LEV], tide="rises", damage_school="frost", first=12, threat_mult=1.5,
        description="Strike the seabed. Brine bursts up under every enemy in a row, dealing a little Frost damage "
                    "and plenty of threat.")),
    ("rime_lash", "Rime Lash", "warrior_rend", dict(
        specs=[LEV], tide="rises", resource_type="mana", damage_school="frost", bonus_threat=8, first=13,
        # Rend's ranks, with its 10 rage turned into mana on Leviathan's Grip's line (about 14 + 1.55 a level)
        ranks=[{"rank": 1, "level_req": 13, "cost": 34, "effect_value": 109}, {"rank": 2, "level_req": 22, "cost": 48, "effect_value": 148}, {"rank": 3, "level_req": 29, "cost": 59, "effect_value": 176}, {"rank": 4, "level_req": 36, "cost": 70, "effect_value": 205}, {"rank": 5, "level_req": 43, "cost": 81, "effect_value": 237}, {"rank": 6, "level_req": 50, "cost": 92, "effect_value": 269}, {"rank": 7, "level_req": 58, "cost": 104, "effect_value": 301}],
        description="Lash an enemy with the leviathan's frozen tail. The cold bites into it as Frost damage every "
                    "turn for three turns, and the lash itself draws its attention to you.")),
    ("bloodtide", "Bloodtide", "priest_desperate_prayer", dict(
        specs=[LEV], tide="rises", requires_talent=False, first=14,
        description="Draw on the leviathan's blood to heal yourself.")),
    ("barnacle_skin", "Barnacle Skin", "mage_ice_barrier", dict(
        specs=[LEV], tide="break", requires_talent=False, duration=3, first=16,
        stat_mods={"damage_taken_pct": -0.10},
        description="At the crest. Every barnacle you've grown hardens into a shell that absorbs damage, more for "
                    "each one, and you take less damage for three turns. Your health per turn stops while it holds.")),
    ("old_hide", "Old Hide", "mage_icy_veins", dict(
        specs=[LEV], tide="low", requires_talent=False, duration=2, cooldown=5, first=16,
        stat_mods={"threat_generation_pct": -30},
        description="Low tide only. Settle into your old hide. Your health per turn is doubled for two turns, but "
                    "your threat drops while it lasts.")),
    ("call_of_the_leviathan", "Call of the Leviathan", "starcaller_chosen_of_the_moon", dict(
        specs=[LEV], tide="none", stat_mods={"taunt": 1}, first=24,
        description="Call out with the leviathan's voice. Every enemy in a row turns to attack you.")),
    ("shed_the_hide", "Shed the Hide", "warrior_last_stand", dict(
        specs=[LEV], tide="none", resource_type="mana", requires_talent=False, duration=4, first=28,
        description="Tear off the old hide. Your maximum health rises by 30% for four turns.")),
    ("abyssal_endurance", "Abyssal Endurance", "warrior_shield_wall", dict(
        specs=[LEV], tide="none", resource_type="mana", requires_form=None, first=32,
        stat_mods={"damage_taken_pct": -0.5},
        description="Endure like the deep endures. You take half damage for two turns.")),
    ("bleed_the_tide", "Bleed the Tide", "priest_desperate_prayer", dict(
        specs=[LEV], tide="ebb", requires_talent=False, cooldown=2, first=10,
        description="Ebb. Let the tide bleed out of you and heal yourself, more for every point you let go.")),

    # ---------------------------------------------------------------- Wellspring (healer)
    # 4 turns, not Rejuvenation's 3 (21 Dec 2026 smoke test): the tide rises with three allies under currents, and
    # before Spring Rain (40) a 3-turn Current on a 1-turn cooldown kept only about two covered, so a party
    # Wellspring took nine turns to rise once. effect_value is the TOTAL, so a cast heals the same, spread wider.
    ("current", "Current", "druid_rejuvenation", dict(
        specs=[WELL], tide="none", current=True, cleanses_each_tick=True, first=10, duration=4,
        description="Lay a strong current on an ally. It heals them each turn and washes out a poison or a disease "
                    "as it runs.")),
    ("spring_rain", "Spring Rain", "druid_wild_growth", dict(
        specs=[WELL], tide="none", current=True, requires_talent=False, first=14,
        description="Gentle rain on the whole party, healing everyone a little each turn.")),
    ("high_water", "High Water", "shaman_healing_wave", dict(
        specs=[WELL], tide="none", tide_power=0.08, first=10,
        description="A heal that rises with the water: the higher the tide, the more it heals.")),
    ("spring_tide", "Spring Tide", "priest_circle_of_healing", dict(
        specs=[WELL], tide="break", requires_talent=False, first=18,
        description="At the crest. A great wave heals the whole party. It washes away every current you have "
                    "running, but the healing they still had left becomes a short shield on whoever they were on.")),
    ("still_pool", "Still Pool", "priest_heal", dict(
        specs=[WELL], tide="low", delayed={"turns": 1}, first=12,
        description="Low tide only. A cheap, gentle heal that settles on an ally at the start of your next turn.")),
    ("wellspring", "Wellspring", "starcaller_pond", dict(
        specs=[WELL], tide="none", requires_talent=False, first=26,
        description="Call up a spring beneath the party that heals everyone each turn.")),
    ("springs_return", "Spring's Return", "priest_dispersion", dict(
        specs=[WELL], tide="low", requires_talent=False, self_buff=None, cooldown=5,
        ranks=[{"rank": 1, "level_req": 18, "cost": 0, "effect_value": 0, "mana_restore_pct": 1}],
        description="Low tide only. Your currents on allies who are already well run back to you as Mana. The "
                    "currents it pays for end.")),
    ("grace_of_the_leviathan", "Grace of the Leviathan", "paladin_divine_sacrifice", dict(
        specs=[WELL], tide="none", requires_talent=False, duration=3, stat_mods={"hp5": 8, "mp5": 6}, first=30,
        description="The Bell Mother's grace. The whole party regains health and Mana each turn for three turns.")),
    ("upwelling", "Upwelling", "priest_greater_heal", dict(
        specs=[WELL], tide="none", cooldown=6, cast_speed="instant", is_instant=True, first=22,
        description="Emergency. Water surges up under an ally and heals them for a great deal at once.")),
    ("leviathans_embrace", "Leviathan's Embrace", "priest_guardian_spirit", dict(
        specs=[WELL], tide="none", requires_talent=False, duration=2, stat_mods={},
        death_prevent={"hp": 1, "uses": 99}, first=36,
        description="Emergency. The leviathan holds an ally. For two turns they can't fall below 1 health.")),
    ("sanctuary_of_water", "Sanctuary of Water", "paladin_divine_sacrifice", dict(
        specs=[WELL], tide="none", requires_talent=False, stat_mods={"damage_taken_pct": -0.20}, first=40,
        description="Emergency. A dome of water over the whole party. Everyone takes 20% less damage for two turns.")),
    ("over_the_banks", "Over the Banks", "druid_rejuvenation", dict(
        specs=[WELL], tide="ebb", current=True, cooldown=2, first=10,
        description="Ebb. The spring spills over its banks. Every point you let go becomes a short healing current, "
                    "most injured ally first, one each before anyone gets a second.")),

    # ---------------------------------------------------------------- Abyss (shadow and frost)
    ("fathom_pressure", "Fathom Pressure", "warlock_shadow_bolt", dict(
        specs=[ABY], tide="none", damage_school="shadow", pressure=1, first=10,
        description="Crush an enemy with the weight of the deep, dealing Shadow damage and laying a stack of "
                    "Pressure that pushes it back in the turn order.")),
    ("blackwater_lance", "Blackwater Lance", "priest_mind_blast", dict(
        specs=[ABY], tide="none", damage_school="frost", first=12,
        description="A lance of black water and ice. It deals Frost damage, more for each stack of Pressure on "
                    "the target.")),
    ("fathom_spike", "Fathom Spike", "mage_ice_lance", dict(
        specs=[ABY], tide="none", damage_school="frost", target_type="enemy_aoe", max_targets=2, first=14,
        description="A spike of black ice through an enemy and the one beside it, dealing Frost damage.")),
    ("sinking_field", "Sinking Field", "mage_arcane_explosion", dict(
        specs=[ABY], tide="none", damage_school="shadow", pressure=1, first=18,
        description="Drag a whole row down into the dark. Every enemy in it takes Shadow damage and a stack of "
                    "Pressure.")),
    # Three damage-over-time spells (Kyle, 21 Dec 2026: "I'd like a few dots if possible... not just another
    # affliction Warlock"). Each one is tied to the deep: Black Brine lays Pressure, Leech of the Deep grows heavier,
    # Silt Plume hangs over a whole row. Cloned from Corruption, Curse of Agony and Blizzard.
    ("black_brine", "Black Brine", "warlock_corruption", dict(
        specs=[ABY], tide="none", damage_school="frost", pressure=1, first=11,
        description="Soak an enemy in black brine from the trench floor. It takes Frost damage every turn for four "
                    "turns and a stack of Pressure that pushes it back in the turn order.")),
    ("leech_of_the_deep", "Leech of the Deep", "warlock_curse_of_agony", dict(
        specs=[ABY], tide="none", damage_school="shadow", first=20,
        description="Something pale fastens on an enemy from far below. It takes Shadow damage every turn, and the "
                    "bite grows heavier the longer it holds.")),
    ("silt_plume", "Silt Plume", "mage_blizzard", dict(
        specs=[ABY], tide="none", damage_school="shadow", target_type="enemy_aoe", first=28,
        description="Stir up a choking cloud of silt over a whole row. Every enemy in it takes Shadow damage each "
                    "turn for three turns.")),
    ("hadal_collapse", "Hadal Collapse", "warlock_chaos_bolt", dict(
        specs=[ABY], tide="break", damage_school="shadow", target_type="enemy_aoe", requires_talent=False,
        first=16,
        description="At the crest. Every stack of Pressure on every enemy in a row collapses at once, dealing "
                    "Shadow damage for each stack and pushing them back. You sink with them, so your own next turn "
                    "comes later.")),
    ("cold_dark", "Cold Dark", "mage_icy_veins", dict(
        specs=[ABY], tide="low", requires_talent=False, duration=1, cooldown=4, stat_mods={"crit_chance_spell": 100},
        first=16,
        description="Low tide only. The cold of the trench settles in. Your next Abyss spell is certain to strike "
                    "critically, but it can't rise the tide.")),
    ("benthic_prison", "Benthic Prison", "mage_polymorph", dict(
        specs=[ABY], tide="low", creature_types=None, first=24,
        description="Low tide only. Seal an enemy in a bubble of black water for two turns. Damage breaks it, and "
                    "it acts the moment it's free.")),
    ("hadal_gaze", "Hadal Gaze", "shaman_purge", dict(
        specs=[ABY], tide="none", first=26,
        description="The Trench Ghost's stare removes a magic effect from an enemy.")),
    ("anchor", "Anchor", "warlock_curse_of_weakness", dict(
        specs=[ABY], tide="none", duration=4, stat_mods={"magic_damage_taken_pct": 5}, first=22,
        description="Chain an enemy to the seabed. It takes 5% more magic damage for four turns.")),
    ("abyssal_shell", "Abyssal Shell", "mage_ice_barrier", dict(
        specs=[ABY], tide="none", requires_talent=False, first=20,
        description="Wrap yourself in a shell of black ice that absorbs damage.")),
    ("ten_thousand_fathoms", "Ten Thousand Fathoms", "mage_icy_veins", dict(
        specs=[ABY], tide="none", requires_talent=False, first=40,
        description="For three turns every stack of Pressure you lay counts twice, and you cast faster.")),
    ("surface", "Surface", "priest_dispersion", dict(
        specs=[ABY], tide="ebb", requires_talent=False, self_buff=None, cooldown=2,
        ranks=[{"rank": 1, "level_req": 10, "cost": 0, "effect_value": 0, "mana_restore_pct": 2}],
        description="Ebb. Gasp for air. You recover Mana, and your next turn comes sooner, more for every point "
                    "you let go.")),

    # ---------------------------------------------------------------- Tempest (nature and frost)
    ("salt_spray", "Salt Spray", "mage_frostbolt", dict(
        specs=[TEM], tide="rises", damage_school="nature", wave=True, first=10,
        description="A quick burst of stinging spray, dealing Nature damage.")),
    ("shorebreak", "Shorebreak", "starcaller_celestial_cleave", dict(
        specs=[TEM], tide="rises", damage_school="frost", wave=True, max_targets=None, first=12,
        description="A wave breaks across a whole row, dealing Frost damage to every enemy in it.")),
    ("crosscurrent", "Crosscurrent", "priest_mind_blast", dict(
        specs=[TEM], tide="rises", damage_school="nature", wave=True, target_type="enemy_aoe", max_targets=2,
        first=14,
        description="Two currents cross, striking two different enemies for Nature damage.")),
    ("sleet_squall", "Sleet Squall", "priest_shadow_word_pain", dict(
        specs=[TEM], tide="rises", damage_school="frost", first=22,
        description="A squall of freezing sleet settles over an enemy and won't blow out. It takes Frost damage "
                    "every turn for four turns.")),
    ("whirlpool", "Whirlpool", "mage_blast_wave", dict(
        specs=[TEM], tide="rises", damage_school="frost", wave=True, first=18, stat_mods={"forced_front": 1},
        duration=2,
        description="A whirlpool churns through a row, dealing Frost damage and dragging its enemies into the front "
                    "row for two turns.")),
    ("rogue_wave", "Rogue Wave", "mage_pyroblast", dict(
        specs=[TEM], tide="break", damage_school="frost", requires_talent=False, first=14,
        description="At the top of the flood. A towering wave crashes into one enemy for massive Frost damage, "
                    "more for every stack of Groundswell it spends.")),
    ("calm_before", "Calm Before", "mage_presence_of_mind", dict(
        specs=[TEM], tide="low", requires_talent=False, first=16,
        description="Low tide only. The calm before the storm. Your next spell is instant, but this one doesn't "
                    "move the tide.")),
    ("ebbing_wake", "Ebbing Wake", "mage_frost_nova", dict(
        specs=[TEM], tide="low", damage_school="nature", target_type="enemy", stat_mods={"forced_back": 1},
        duration=2, is_stun=False, first=22,
        description="Low tide only. The wake shoves an enemy into the back row for two turns. The backwash pulls "
                    "one from the back row forward to take its place.")),
    ("sea_spray", "Sea Spray", "warlock_curse_of_weakness", dict(
        specs=[TEM], tide="none", duration=4, stat_mods={"nature_damage_taken_pct": 5, "frost_damage_taken_pct": 5},
        first=24,
        description="Drench an enemy in freezing spray. It takes 5% more Nature and Frost damage from everyone for "
                    "four turns.")),
    ("stormwall", "Stormwall", "mage_ice_barrier", dict(
        specs=[TEM], tide="none", requires_talent=False, first=20,
        description="A wall of storm water circles you, absorbing damage.")),
    ("storm_front", "Storm Front", "mage_icy_veins", dict(
        specs=[TEM], tide="none", requires_talent=False, first=40,
        description="For three turns one spell a turn moves the tide an extra step, Groundswell can't break, and "
                    "you cast faster.")),
    ("turn_the_tide", "Turn the Tide", "mage_icy_veins", dict(
        specs=[TEM], tide="turn", requires_talent=False, duration=2, cooldown=2, stat_mods={"haste": 10},
        ranks=[{"rank": 1, "level_req": 10, "cost": 0, "effect_value": 100}],
        description="Ebb. Turn the tide early, from any height between low and high. You cast a little faster for "
                    "two turns as it swings.")),

    # ---------------------------------------------------------------- taught by talents (requires_talent)
    ("coral_plating", "Coral Plating", "priest_power_word_shield", dict(
        specs=[LEV], tide="none", requires_talent=True, stat_mods={"armor_pct": 15}, absorb_pct_max_health=None,
        duration=3, cooldown=5, first=20,
        description="Grow coral over an ally's armor, raising it by 15% for three turns.")),
    ("wake_of_the_hill", "Wake of the Hill", "starcaller_eclipse_of_fury", dict(
        specs=[LEV], tide="rises", requires_talent=True, stat_mods={"damage_dealt_pct": -10}, duration=2, first=30,
        threat_mult=1.5,
        description="A great wake rolls out from you. Every enemy in a row gives you threat and hits 10% softer "
                    "for two turns.")),
    ("the_hill_rises", "The Hill Rises", "mage_icy_veins", dict(
        specs=[LEV], tide="none", requires_talent=True, cooldown=10, duration=3, stat_mods={"armor_pct": 10},
        first=50,
        description="The Walking Hill rises in you. For three turns the tide can't fall, every blow on you rises "
                    "it, and every crest breaks into a half-strength Barnacle Skin by itself.")),
    ("unsinkable", "Unsinkable", "priest_guardian_spirit", dict(
        specs=[LEV], tide="none", requires_talent=True, target_type="self", duration=3, cooldown=15,
        stat_mods={}, death_prevent={"hp": 1, "uses": 1}, first=50,
        description="For three turns, the next blow that would kill you leaves you at 1 health and fills the "
                    "tide.")),
    ("bell_of_the_deep", "Bell of the Deep", "priest_dispel_magic", dict(
        specs=[WELL], tide="none", requires_talent=True, target_type="party", dispel_each=True, first=20,
        description="A bell rings under the water, removing one magic effect from every member of the party.")),
    ("tidal_bloom", "Tidal Bloom", "druid_wild_growth", dict(
        specs=[WELL], tide="none", current=True, requires_talent=True, cooldown=4, first=30,
        description="Water flowers open round the whole party, laying a healing current on everyone.")),
    ("the_bell_mothers_toll", "The Bell Mother's Toll", "priest_circle_of_healing", dict(
        specs=[WELL], tide="none", requires_talent=True, cooldown=8, first=50,
        description="The great bell tolls. The whole party is healed, every current you have running ticks at "
                    "once, and the tide rises two.")),
    ("the_ghost_moves", "The Ghost Moves", "priest_fade", dict(
        specs=[ABY], tide="none", requires_talent=True, cooldown=10, stat_mods={"damage_taken_pct": -0.8},
        first=30,
        description="Sink out of sight. For a turn almost nothing can touch you, and you come back with two points "
                    "of tide.")),
    ("call_of_the_trench_ghost", "Call of the Trench Ghost", "mage_icy_veins", dict(
        specs=[ABY], tide="none", requires_talent=True, cooldown=10, duration=3, stat_mods={"haste": 10}, first=50,
        description="The Trench Ghost rises behind you for three turns, pushing every enemy back a little each "
                    "turn and rising the tide.")),
    ("coils_thrash", "Coil's Thrash", "mage_arcane_explosion", dict(
        specs=[TEM], tide="rises", wave=True, requires_talent=True, damage_school="nature", first=20,
        description="The old serpent's tail thrashes through a row, dealing Nature damage to every enemy in it.")),
    ("kelp_snare", "Kelp Snare", "warlock_curse_of_weakness", dict(
        specs=[TEM], tide="none", requires_talent=True, target_type="enemy_aoe", duration=3, cooldown=5,
        stat_mods={"forced_front": 1, "magic_damage_taken_pct": 5}, first=30,
        description="Kelp tangles a row. Its enemies are held in the front row and take 5% more magic damage for "
                    "three turns.")),
    ("grandmothers_coil", "Grandmother's Coil", "mage_icy_veins", dict(
        specs=[TEM], tide="none", requires_talent=True, cooldown=10, duration=3, first=50,
        description="Grandmother Coil wraps round you. For three turns every spell counts as both flood and ebb, "
                    "and Groundswell can't break.")),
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
                                            (a["specs"][0] if a.get("specs") else "class")) for a in out}
    tabs_path.write_text(json.dumps(tabs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.exit(build())
