#!/usr/bin/env python3
"""Add the sheet-8 companions (the Caelora start route) as each is placed: records in data/npcs/recruits.json, kits in
data/npcs/personal_kits.json. Idempotent. Runs on tools/build_sheet6_recruits.py's builder with this sheet's roster.

    PYTHONPATH=. python3 tools/build_sheet8_recruits.py            # dry run
    PYTHONPATH=. python3 tools/build_sheet8_recruits.py --write

WHO is tools/writing/sheet8_recruits.py, from the profiles in docs/recruits/. WHERE: the posts the maps already keep for
them (RECRUIT_SPOTS in tools/handbuilt_caelora_lumen_reach.py and tools/handbuilt_caelora_white_expanse.py): Pedro
Alves (healer, 3) at his dispensary in Lumen Reach's Earthborn Lodge, Marcelo Ibanez (melee, 5) at his tent below the
White Expanse's Fallen Arches. The other six were placed when their zones were built (29 Nov 2026). Their bonds, banter, relationships, Sworn skills and
keepsakes are in the usual places (tools/wave2/, tools/wave3/, tools/wave4/, data/npcs/keepsakes.json). Kits: one named
passive and three abilities, every one quoting his story and built only from mechanics other kits use, 10 to 15 turn
cooldowns.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)

import build_sheet6_recruits as S6  # noqa: E402
from build_sheet4_recruits import A, P  # noqa: E402
from writing.sheet8_recruits import BATCH  # noqa: E402

#: id -> (name, spec, class, level, zone, gender, colour, row)
ROSTER = {
    "pedro_witchdoctor": ("Pedro Alves", "witch_doctor_brewing", "Witch Doctor", 3, "Lumen Reach", "male",
                          "#6F8F3A", "back"),
    "marcelo_barbarian": ("Marcelo Ibanez", "barbarian_brutality", "Barbarian", 5, "The White Expanse", "male",
                          "#8A6A4A", "front"),
    # the rest of the route (29 Nov 2026), each where his or her story is
    "hugo_guardian": ("Hugo Lindqvist", "guardian_vanguard", "Guardian", 8, "Anchorhold", "male", "#C8A24A", "front"),
    "matthias_necromancer": ("Matthias Kruger", "necromancer_death", "Necromancer", 10, "The Shattered Reaches", "male",
                             "#7A8A6E", "back"),
    "andres_felsworn": ("Andres Villalobos", "felsworn_tyrant", "Felsworn", 13, "The Gilded Canopy", "male", "#3E7A3A",
                        "front"),
    "nadim_pyromancer": ("Nadim Saab", "pyromancer_flameweaving", "Pyromancer", 15, "Loftwood", "male", "#D8642A", "back"),
    "florian_runemaster": ("Florian Weber", "runemaster_riftblade", "Runemaster", 18, "Lowstair", "male", "#4A8AD8",
                           "front"),
    "valeria_cultist": ("Valeria Sanz", "cultist_corruption", "Cultist", 22, "The Crownlands", "female", "#6A3A8A",
                        "back"),
    # Sheet 6's four for the start route (29 Nov 2026), placed now the route is built
    "ines_druid": ("Ines Calderon", "druid_restoration", "Druid", 11, "The Gilded Canopy", "female", "#5A9A4A", "back"),
    "lukas_starcaller": ("Lukas Brenner", "starcaller_moon_guard", "Starcaller", 11, "The North Shardcut", "male",
                         "#A8B8D8", "front"),
    "rafael_tinker": ("Rafael Mendes", "tinker_mechanics", "Tinker", 17, "Lowstair", "male", "#C88A3A", "front"),
    "samir_stormbringer": ("Samir Haddadin", "stormbringer_wind", "Stormbringer", 22, "The Coffer Ring", "male",
                           "#8AB8D8", "back"),
}
PINNED = {"pedro_witchdoctor": (26, 68),     # at his dispensary in the Earthborn Lodge
          "marcelo_barbarian": (94, 103),    # by his tent below the Fallen Arches
          "hugo_guardian": (37, 50),        # on the bridges round Anchorhold
          "andres_felsworn": (140, 126),     # his post on the walkways above Loftwood
          "nadim_pyromancer": (18, 60),      # the Infirmary in Loftwood
          "florian_runemaster": (30, 76),    # by the reading room in Lowstair, among the sealed doors
          "valeria_cultist": (96, 244),      # by the estates' gatehouses near Aurelion's north gate
          "ines_druid": (26, 66),            # her garden on the Canopy's west side
          }

KITS = {
    "pedro_witchdoctor": (P("Third Generation Behind the Counter", "'the third generation behind the same counter'",
                            healing_done=8, mp5=6), [
        A("pedro_witchdoctor", "One More Cup", "'always makes one more cup than there are people'",
          "live: wounded_allies_bonus_pct", "heal", "party", 10, 0, 50,
          "Heals the party, 20% more for each wounded ally.", wounded_allies_bonus_pct=20),
        A("pedro_witchdoctor", "Sit Down When You're Hurt", "'people who won't sit down when they're hurt'",
          "live: missing_health_bonus_pct 100 - the heal grows in a straight line to double on a target at no health",
          "heal", "ally", 10, 0, 70,
          "Heals an ally for more the lower their health is, up to double at critical.",
          missing_health_bonus_pct=100),
        A("pedro_witchdoctor", "Rest and a Good Tea", "'most things get better with rest, a good tea and someone "
          "listening'", "live: tick_growth_pct - each tick heals 40% more than the last", "hot", "ally", 12, 5, 30,
          "Heals an ally each turn for 5 turns, healing 40% more with each turn it continues.", tick_growth_pct=40),
    ]),
    "marcelo_barbarian": (P("The Only Thing He Was Best At", "'the only thing he's ever been the best at'",
                            crit_chance_physical=5, armor_penetration_pct=5), [
        A("marcelo_barbarian", "Knocks to Hear What's Inside", "'knocks on walls to hear what's inside'",
          "live: armor_ignore_pct", "damage", "enemy", 10, 0, 90,
          "He finds where it gives. An attack that ignores 50% of the target's armour.", armor_ignore_pct=50),
        A("marcelo_barbarian", "That One's Coming Down", "'Okay, that one's coming down.'",
          "existing (damage on an enemy row)", "damage", "enemy_aoe", 12, 0, 70,
          "One wide swing of the hammer through every enemy in one row."),
        A("marcelo_barbarian", "Too Tired to Think", "'he likes hard work because it leaves him too tired to think'",
          "existing (self buff stat_mods)", "buff", "self", 12, 4, 100,
          "For 4 turns, Marcelo deals 20% more damage and acts 15% faster.",
          stat_mods={"damage_dealt_pct": 20, "haste": 15}),
    ]),
    "hugo_guardian": (P("Eleven Years in Goal", "'He kept goal for a third-division club for eleven years'",
                        armor_pct=8, dodge=4), [
        A("hugo_guardian", "Mine!", "'Calls instructions in a fight like he's organising a back line: \"Mine!\"'",
          "existing (debuff enemy: taunt)", "debuff", "enemy", 10, 3, 0,
          "He calls the ball. For 3 turns the target must attack Hugo, and it deals 20% less damage.",
          stat_mods={"taunt": 1, "damage_dealt_pct": -20}),
        A("hugo_guardian", "Organising the Back Four", "'He shouts instructions at people because that's what a keeper does'",
          "existing (party buff: damage_taken_pct)", "buff", "party", 12, 3, 100,
          "He shouts the party into shape. For 3 turns every ally takes 15% less damage.",
          stat_mods={"damage_taken_pct": -0.15}),
        A("hugo_guardian", "Rolls His Shoulders", "'rolls his shoulders before a fight, claps his hands twice'",
          "existing (self buff stat_mods)", "buff", "self", 12, 3, 100,
          "For 3 turns Hugo's armour is 30% higher.", stat_mods={"armor_pct": 30}),
    ]),
    "matthias_necromancer": (P("Fifteen Years With the Collection", "'fifteen years at the museum in Leipzig rebuilding the skeletons'",
                               crit_chance_spell=4, shadow_resistance=10), [
        A("matthias_necromancer", "Asks First", "'He has very firm rules about when he asks.'",
          "live: summon_pet", "summon_pet", "self", 15, 5, 60,
          "He asks the bones under the ground, politely, and something long dead gets up to fight beside him.",
          summon_pet_template="ghoul"),
        A("matthias_necromancer", "A Skeleton Is a Story", "'To him a skeleton is a story: how someone walked, what they ate'",
          "live: reveals_intent and sure_target", "debuff", "enemy", 12, 3, 0,
          "He reads how it moves. For 3 turns, shows what the target will do next, and the party's attacks on it cannot miss.",
          reveals_intent="all", sure_target=True),
        A("matthias_necromancer", "Speaks Up for the Living", "'He's started to speak up for the living, too'",
          "live: heals_lowest_ally_pct", "spell_damage", "enemy", 10, 0, 80,
          "A bolt of grave-cold that also heals the most hurt ally for 60% of the damage dealt.",
          damage_school="shadow", heals_lowest_ally_pct=60),
    ]),
    "andres_felsworn": (P("Twelve Years on the Wing", "'twelve years, on the wing for the men nobody else wanted to deal with'",
                          armor_pct=8, max_health_pct=6), [
        A("andres_felsworn", "Not Up for Debate", "'short, calm and not up for debate'",
          "existing (debuff enemy: taunt)", "debuff", "enemy", 10, 3, 0,
          "For 3 turns the target must attack Andres, and it deals 15% less damage.",
          stat_mods={"taunt": 1, "damage_dealt_pct": -15}),
        A("andres_felsworn", "Held the Stairwell", "'Andres held the stairwell for forty minutes until help came.'",
          "live: death_prevent", "buff", "self", 14, 3, 100,
          "For 3 turns Andres can't be brought below 20% health.", death_prevent={"pct": 20, "lethal_only": False}),
        A("andres_felsworn", "Off the Leash, Just Enough", "'he lets it off just enough'",
          "existing (spell_dot on an enemy row)", "spell_dot", "enemy_aoe", 12, 4, 40,
          "He lets the demon out a little. Fel fire burns one enemy row for 4 turns.", damage_school="fire"),
    ]),
    "nadim_pyromancer": (P("Six Years on the Burns Unit", "'Nadim spent six years treating the worst injuries fire can do'",
                           healing_done=7, fire_resistance=10), [
        A("nadim_pyromancer", "Triage", "'He gives medical instructions in a fight like he's running a crash team.'",
          "live: low_health_bonus", "heal", "ally", 10, 0, 60,
          "A fast heal on one ally, 40% stronger if they're below half health.", low_health_bonus={"below": 50, "bonus": 40}),
        A("nadim_pyromancer", "Mends Instead of Burns", "'a fire that mends instead of burns'",
          "live: damage_to_heal (fire)", "buff", "party", 12, 4, 100,
          "For 4 turns, 30% of the fire damage each ally takes heals them instead.",
          damage_to_heal={"pct": 30, "school": "fire"}),
        A("nadim_pyromancer", "Finishing the Dressing", "'whether the dressing was finished'",
          "live: final_burst_mult", "hot", "ally", 12, 4, 30,
          "Heals an ally each turn for 4 turns, and a much bigger heal lands as it finishes.", final_burst_mult=3),
    ]),
    "florian_runemaster": (P("The Click When the Last Pin Sets", "'the click when the last pin sets'",
                             crit_chance_physical=5, haste=6), [
        A("florian_runemaster", "Finds the Weak Pin", "'Show him something closed and he has to open it.'",
          "live: armor_ignore_pct", "damage", "enemy", 10, 0, 80,
          "He finds where it gives. An attack that ignores 60% of the target's armour.", armor_ignore_pct=60),
        A("florian_runemaster", "Half a Second Through Space", "'cut through space itself for half a second at a time'",
          "live: turn_meter_boost", "buff", "self", 12, 0, 100,
          "He steps through the gap between here and there, and his next turn comes at once.", turn_meter_boost=1.0),
        A("florian_runemaster", "Narrating the Lock", "'He narrates locks out loud like a sports commentator.'",
          "live: stacking debuff (physical and magic damage taken)", "debuff", "enemy", 10, 4, 0,
          "Talks it open, pin by pin. For 4 turns the target takes 15% more damage, stacking up to 3 times.",
          stat_mods={"physical_damage_taken_pct": 15, "magic_damage_taken_pct": 15}, max_stacks=3, stack_on="repeat"),
    ]),
    "valeria_cultist": (P("Midnight to Three", "'a paranormal call-in show on a small Madrid radio station, midnight to three'",
                          crit_chance_spell=4, shadow_resistance=12), [
        A("valeria_cultist", "Keeping Them Company", "'She thought her job was to keep lonely people company until the sun came up.'",
          "existing (debuff all enemies: miss_chance_pct)", "debuff", "all_enemies", 12, 3, 0,
          "She talks low and steady. For 3 turns every enemy misses 25% more often.", stat_mods={"miss_chance_pct": 25}),
        A("valeria_cultist", "The Whispers, Turned Outward", "'She fights by turning the whispers outward into the minds of her enemies'",
          "existing (spell_dot on an enemy row)", "spell_dot", "enemy_aoe", 12, 4, 40,
          "The whispers burrow into one enemy row, dealing shadow damage for 4 turns.", damage_school="shadow"),
        A("valeria_cultist", "Until the Caller Laughs", "'the moment a scared caller laughs for the first time'",
          "live: heals_lowest_ally_pct", "spell_damage", "enemy", 10, 0, 80,
          "A cutting word in the dark that also heals the most hurt ally for 70% of the damage dealt.",
          damage_school="shadow", heals_lowest_ally_pct=70),
    ]),
    "ines_druid": (P("Five Years in the Cathedral Courtyard", "'For five years she looked after the orange trees in the courtyard of the cathedral'",
                     healing_done=6, nature_resistance=10), [
        A("ines_druid", "Something Grows Out of Every One", "'something grew out of every one of them'",
          "live: tick_growth_pct", "hot", "ally", 10, 5, 28,
          "Heals an ally each turn for 5 turns, healing 40% more with each turn it continues.", tick_growth_pct=40),
        A("ines_druid", "Cutting Back", "'Gardening is cutting back as much as it is growing'",
          "existing (party dispel)", "dispel", "party", 10, 0, 0,
          "She prunes away what's hurting them. Removes one harmful effect from every ally.",
          dispel_type=["magic", "curse", "poison", "disease"], dispel_count=1),
        A("ines_druid", "Orange Blossom in April", "'the smell of orange blossom in Seville in spring'",
          "live: wounded_allies_bonus_pct", "heal", "party", 12, 0, 45,
          "Heals the party, 25% more for each wounded ally.", wounded_allies_bonus_pct=25),
    ]),
    "lukas_starcaller": (P("Nine Years of Night Shifts", "'a night-shift ski patroller above Innsbruck for nine years'",
                           armor_pct=8, arcane_resistance=10), [
        A("lukas_starcaller", "Closed Slope", "'He's used to standing between people and something coming down a mountain.'",
          "existing (debuff enemy: taunt)", "debuff", "enemy", 10, 3, 0,
          "He plants himself in its path. For 3 turns the target must attack Lukas, and it deals 15% less damage.",
          stat_mods={"taunt": 1, "damage_dealt_pct": -15}),
        A("lukas_starcaller", "Moonlight on the Snow", "'the moon lit the snow for him on a thousand night shifts'",
          "live: party dodge and reveals_intent", "buff", "party", 12, 3, 0,
          "Moonlight shows every danger coming. For 3 turns the party dodges 10% more and sees what each enemy will do.",
          stat_mods={"dodge": 10}, reveals_intent="all"),
        A("lukas_starcaller", "Fetching People Off the Mountain", "'fetching people off the mountain in the dark'",
          "live: on_low_health", "buff", "ally", 12, 4, 100,
          "For 4 turns, if the ally drops below 35% health, Lukas pulls them clear and they heal for 30%.",
          on_low_health={"pct": 35, "heal_pct": 30}),
    ]),
    "rafael_tinker": (P("Built in His Mother's Garage", "'built racing drones in his mother's garage at night'",
                        haste=8, crit_chance_physical=4), [
        A("rafael_tinker", "Made of Scrap", "'a regional cup with one made out of scrap'",
          "live: summon_pet", "summon_pet", "self", 15, 5, 60,
          "Launches a racing drone he built from salvage, which fights beside him for 5 turns.",
          summon_pet_template="clockwork_assistant"),
        A("rafael_tinker", "Lap After Lap", "'Every drone he ever built crashed, and he rebuilt every one of them'",
          "live: consecutive_target_bonus", "damage", "enemy", 10, 0, 70,
          "A fast strike that hits 25% harder each time he hits the same target, up to double.",
          consecutive_target_bonus={"pct": 25, "cap": 100}),
        A("rafael_tinker", "Full Throttle", "'the whine of a drone at full throttle'",
          "live: immediate repeat_last", "buff", "self", 12, 0, 100,
          "He opens it right up and does the last thing he did all over again.", immediate={"action": "repeat_last"}),
    ]),
    "samir_stormbringer": (P("Twelve Years in the Tower", "'twelve years as an air-traffic controller in the tower'",
                             nature_damage_pct=8, crit_chance_spell=4), [
        A("samir_stormbringer", "Holding Pattern", "'keeping planes apart in the sky'",
          "existing (debuff enemy row: damage_dealt_pct)", "debuff", "enemy_aoe", 12, 3, 0,
          "He stacks one enemy row up in the wind. For 3 turns they deal 30% less damage.",
          stat_mods={"damage_dealt_pct": -30}),
        A("samir_stormbringer", "Crosswind", "'the wind does what he tells it'",
          "existing (spell damage on an enemy row)", "spell_damage", "enemy_aoe", 12, 0, 70,
          "A hard crosswind slams into one enemy row.", damage_school="nature"),
        A("samir_stormbringer", "Cleared for Approach", "'talking the supply skiffs in through the storms'",
          "live: party haste and turn_meter_boost", "buff", "party", 15, 3, 100,
          "He clears the way. Every ally acts sooner, and 15% faster for 3 turns.",
          stat_mods={"haste": 15}, turn_meter_boost=1.0),
    ]),
}

if __name__ == "__main__":
    S6.ROSTER, S6.KITS, S6.PINNED, S6.BATCH = ROSTER, KITS, PINNED, BATCH
    sys.exit(S6.main())
