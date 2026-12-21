#!/usr/bin/env python3
"""Build the Tideweaver's four talent trees (class 31): data/talents/tideweaver_<spec>.json.

    PYTHONPATH=. python3 tools/build_tideweaver_talents.py

Design: claude/tideweaver_design.md (v6). Kyle, 20 Dec 2026: "how many talents per spec? And we want to keep them
within standard strength", and on the casters "need critical hit bonuses (5 talents at 20/40/60/80/100%)".

28 talents a tree (the game's median), seven tiers opening every five points, four nodes a tier in the Classic
waterfall (tools/talent_builder.py). Every value is PER RANK, the way TalentNode counts them. Strength sits at the
game's medians measured on all 97 trees: +15% to one ability, +5% spell crit, +9% to a stat, 6% less damage taken,
+100% spell crit damage at most.

Keys are the engine's own (ability_<id>_damage, armor_pct, crit_damage_spell...) or a `tideweaver_*` key that
combat/tide.py reads, so no talent can be dead: tools/audit_talents.py counts a key live only if the game names it.
A talent marked "active" teaches the skill and shares its icon (Kyle: "Skills unlocked by talents share icons").
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from talent_builder import build_tree  # noqa: E402

OUT = ROOT / "data" / "talents"


def A(ability):
    """An active node: teaches a skill (requires_talent in data/abilities/tideweaver.json)."""
    return {"unlock_ability": f"tideweaver_{ability}"}


LEVIATHAN = [
    ("hide_like_stone", "Hide Like Stone", 0, 0, 3, {"armor_pct": 3}, "Increases your Armor by 3% per rank."),
    ("old_blood", "Old Blood", 0, 1, 3, {"tideweaver_blood_pct": 0.05},
     "Leviathan's Blood heals you 5% more each turn per rank."),
    ("brinebound", "Brinebound", 0, 2, 3, {"stamina_pct": 3}, "Increases your Stamina by 3% per rank."),
    ("salt_in_the_scars", "Salt in the Scars", 0, 3, 2, {"damage_taken_pct": -0.02},
     "Reduces all damage you take by 2% per rank."),
    ("barnacle_growth", "Barnacle Growth", 1, 0, 3, {"tideweaver_shell_pct": 0.05},
     "Barnacle Skin's shell absorbs 5% more per rank."),
    ("ponderous", "Ponderous", 1, 1, 3, {"threat_generation_pct": 0.05}, "Increases the threat you cause by 5% per rank."),
    ("undertow_strength", "Undertow Strength", 1, 2, 3,
     {"spell_power_from_spirit_pct": 0.05, "tideweaver_spirit_spell_pen": 0.03},
     # spell penetration baked in (Kyle, 21 Dec 2026: "bake it into spi to spellpower"), so the magic tank's frost
     # still lands on resistant enemies
     "The pull of the deep is in every blow: you gain spell power equal to 5% of your Spirit and spell penetration "
     "equal to 3% of your Spirit per rank."),
    ("deep_bellow", "Deep Bellow", 1, 3, 2, {"ability_tideweaver_bellow_of_the_deep_cooldown": 1},
     "Bellow of the Deep's cooldown is 1 turn shorter per rank."),
    ("overflowing_blood", "Overflowing Blood", 2, 0, 1, {"tideweaver_overflow": 0.10},
     "While you're at full health, the health you'd regain each turn becomes a shield instead, up to 10% of your "
     "maximum health."),
    ("coral_plating", "Coral Plating", 2, 1, 1, A("coral_plating"),
     "Teaches Coral Plating: grow coral over an ally's armor, raising it by 15% for three turns."),
    ("undertow_grip", "Undertow Grip", 2, 2, 3, {"ability_tideweaver_leviathans_grip_damage": 0.05},
     "Leviathan's Grip deals 5% more damage per rank, and with it more threat."),
    ("restless_hill", "Restless Hill", 2, 3, 2, {"tideweaver_restless_heal": 0.03},
     "When the restless tide rises twice, it also heals you for 3% of your maximum health per rank."),
    ("ironbarnacle", "Ironbarnacle", 3, 0, 3, {"tideweaver_swollen_armor": 2, "tideweaver_swollen_cut": 0.02},
     "Holding the crest, Sea-Swollen's Armor climbs 2% faster each turn per rank, and your regen falls 2% faster."),
    ("bloodied_waters", "Bloodied Waters", 3, 1, 1, {"tideweaver_bleed_taunts": 1},
     "Bleed the Tide also forces every enemy that hit you since your last turn to attack you."),
    ("patience_of_the_hill", "Patience of the Hill", 3, 2, 3, {"tideweaver_low_tide_dr": 0.01},
     "At low tide (2 or less) you take 1% less damage per rank."),
    ("hide_of_the_deep", "Hide of the Deep", 3, 3, 3, {"armor_from_spirit_pct": 0.5},
     "Your hide hardens with the blood in it: you gain armour equal to 50% of your Spirit per rank."),
    ("wake_of_the_hill", "Wake of the Hill", 4, 0, 1, A("wake_of_the_hill"),
     "Teaches Wake of the Hill: a great wake rolls out, giving you threat on every enemy in a row and making them "
     "hit 10% softer for two turns."),
    ("ancient_hide", "Ancient Hide", 4, 1, 3, {"ability_tideweaver_shed_the_hide_cooldown": 1},
     "Shed the Hide's cooldown is 1 turn shorter per rank."),
    ("groundshaker", "Groundshaker", 4, 2, 2, {"ability_tideweaver_brine_tremor_damage": 0.10},
     "Brine Tremor deals 10% more damage per rank, and with it more threat."),
    ("saltblood", "Saltblood", 4, 3, 3, {"magic_damage_taken_pct": -0.02}, "You take 2% less magic damage per rank."),
    ("second_skin", "Second Skin", 5, 0, 1, {"tideweaver_second_skin_heal": 0.08},
     "When Barnacle Skin forms, the old skin beneath it heals you for 8% of your maximum health."),
    ("breakwater_hide", "Breakwater Hide", 5, 1, 3, {"damage_taken_pct": -0.01},
     "Reduces all damage you take by 1% per rank."),
    ("long_weight_of_the_sea", "Long Weight of the Sea", 5, 2, 2,
     {"ability_tideweaver_call_of_the_leviathan_cooldown": 1},
     "Call of the Leviathan's cooldown is 1 turn shorter per rank."),
    ("deep_reservoir", "Deep Reservoir", 5, 3, 3, {"max_health_pct": 0.02},
     "Increases your maximum health by 2% per rank."),
    ("the_hill_rises", "The Hill Rises", 6, 0, 1, A("the_hill_rises"),
     "Teaches The Hill Rises: for three turns the tide can't fall, every blow on you rises it once more, and each "
     "crest breaks into a half-strength Barnacle Skin by itself."),
    ("unsinkable", "Unsinkable", 6, 1, 1, A("unsinkable"),
     "Teaches Unsinkable: for three turns, the next blow that would kill you leaves you at 1 health and fills the "
     "tide."),
    ("mountain_under_the_sea", "Mountain Under the Sea", 6, 2, 1, {"armor_pct": 5}, "Increases your Armor by 5%."),
    ("old_as_the_ocean", "Old as the Ocean", 6, 3, 1, {"tideweaver_blood_pct": 0.05},
     "Leviathan's Blood heals you 5% more each turn."),
]

WELLSPRING = [
    ("clear_water", "Clear Water", 0, 0, 3, {"healing_done": 0.02}, "Increases your healing by 2% per rank."),
    ("spring_fed", "Spring-Fed", 0, 1, 3, {"spirit_pct": 3}, "Increases your Spirit by 3% per rank."),
    ("long_current", "Long Current", 0, 2, 2, {"ability_tideweaver_current_duration": 1},
     "Current lasts 1 turn longer per rank."),
    ("gentle_flow", "Gentle Flow", 0, 3, 3, {"heal_threat_reduction_pct": 0.10},
     "Your heals cause 10% less threat per rank."),
    ("bell_song", "Bell-Song", 1, 0, 3, {"ability_tideweaver_spring_rain_healing": 0.05},
     "Spring Rain heals 5% more per rank."),
    ("deep_wells", "Deep Wells", 1, 1, 3, {"mp5": 6}, "You regain 6 more Mana each turn per rank."),
    ("high_water_mark", "High-Water Mark", 1, 2, 2, {"ability_tideweaver_high_water_crit": 2},
     "High Water's chance to heal critically is 2% higher per rank."),
    ("clean_blood", "Clean Blood", 1, 3, 1, {"ability_tideweaver_cleanse_the_blood_cost_pct": 0.5},
     "Cleanse the Blood costs half as much Mana."),
    ("two_rivers", "Two Rivers", 2, 0, 1, {"tideweaver_fewer_currents": 1},
     "The tide rises by itself each turn with your currents on two allies instead of three."),
    ("bell_of_the_deep", "Bell of the Deep", 2, 1, 1, A("bell_of_the_deep"),
     "Teaches Bell of the Deep: one magic effect is lifted off every member of the party."),
    ("still_waters_run_deep", "Still Waters Run Deep", 2, 2, 3, {"ability_tideweaver_still_pool_healing": 0.05},
     "Still Pool heals 5% more per rank."),
    ("brimming", "Brimming", 2, 3, 3, {"ability_tideweaver_over_the_banks_healing": 0.05},
     "Over the Banks heals 5% more per rank."),
    ("spring_shield", "Spring Shield", 3, 0, 2, {"tideweaver_spring_shield": 0.5},
     "The shield Spring Tide makes from washed-away currents is 50% larger per rank. The cap stays."),
    ("undercurrent", "Undercurrent", 3, 1, 3, {"ability_tideweaver_current_healing": 0.03},
     "Current heals 3% more per rank."),
    ("pooling", "Pooling", 3, 2, 2, {"ability_tideweaver_wellspring_duration": 1},
     "Wellspring lasts 1 turn longer per rank."),
    ("mercy_of_the_bell", "Mercy of the Bell", 3, 3, 2, {"ability_tideweaver_upwelling_cooldown": 1},
     "Upwelling's cooldown is 1 turn shorter per rank."),
    ("tidal_bloom", "Tidal Bloom", 4, 0, 1, A("tidal_bloom"),
     "Teaches Tidal Bloom: water flowers open round the whole party, laying a current on everyone."),
    ("brimming_spring", "Brimming Spring", 4, 1, 3, {"tideweaver_full_spring_growth": 3},
     "Holding Full Spring, your currents grow 3% more each turn per rank."),
    ("bells_gleam", "Bell's Gleam", 4, 2, 3, {"crit_chance_spell_from_spirit_pct": 0.05},
     "The Bell Mother's light catches in your healing: you gain spell critical strike rating equal to 5% of your Spirit per rank."),
    ("bells_echo", "Bell's Echo", 4, 3, 2, {"ability_tideweaver_leviathans_embrace_cooldown": 1},
     "Leviathan's Embrace's cooldown is 1 turn shorter per rank."),
    ("deep_mercy", "Deep Mercy", 5, 0, 3, {"low_health_healing_pct": 0.03},
     "Your heals are 3% stronger per rank on allies below 35% health."),
    ("spring_eternal", "Spring Eternal", 5, 1, 1, {"tideweaver_spring_eternal": 1},
     "Spring's Return no longer ends the currents it pays for, but gives back half as much."),
    ("sanctuary_deepened", "Sanctuary Deepened", 5, 2, 2, {"ability_tideweaver_sanctuary_of_water_cooldown": 1},
     "Sanctuary of Water's cooldown is 1 turn shorter per rank."),
    ("gift_of_the_bell_mother", "Gift of the Bell Mother", 5, 3, 3, {"healing_power_from_spirit_pct": 0.05},
     "The Bell Mother's pulse runs in your blood: you gain healing equal to 5% of your Spirit per rank."),
    ("the_bell_mothers_toll", "The Bell Mother's Toll", 6, 0, 1, A("the_bell_mothers_toll"),
     "Teaches The Bell Mother's Toll: the great bell tolls, healing the party, ticking every current you have "
     "running at once and rising the tide two."),
    ("endless_spring", "Endless Spring", 6, 1, 1, {"tideweaver_endless_spring": 1},
     "Currents washed away by Spring Tide come back, healing half as much."),
    ("golden_pulse", "Golden Pulse", 6, 2, 1, {"ability_tideweaver_current_healing": 0.05}, "Current heals 5% more."),
    ("mothers_patience", "Mother's Patience", 6, 3, 1, {"mp5": 8}, "You regain 8 more Mana each turn."),
]

ABYSS = [
    ("rimed_fingers", "Rimed Fingers", 0, 0, 3, {"frost_spell_damage": 0.02},
     "Increases your Frost damage by 2% per rank."),
    ("born_in_black_water", "Born in Black Water", 0, 1, 3, {"shadow_spell_damage": 0.02},
     "Increases your Shadow damage by 2% per rank."),
    ("fathom_weight", "Fathom-Weight", 0, 2, 3, {"ability_tideweaver_fathom_pressure_damage": 0.05},
     "Fathom Pressure deals 5% more damage per rank."),
    ("lightless", "Lightless", 0, 3, 2, {"spell_hit_rating": 10}, "Increases your spell hit rating by 10 per rank."),
    ("deep_lance", "Deep Lance", 1, 0, 3, {"ability_tideweaver_blackwater_lance_damage": 0.05},
     "Blackwater Lance deals 5% more damage per rank."),
    ("ghost_of_the_trench", "Ghost of the Trench", 1, 1, 3, {"crit_chance_spell": 1},
     "Increases your chance to strike critically with spells by 1% per rank."),
    ("black_ice", "Black Ice", 1, 2, 2, {"ability_tideweaver_fathom_spike_damage": 0.07},
     "Fathom Spike deals 7% more damage per rank."),
    ("sinking_fast", "Sinking Fast", 1, 3, 1, {"tideweaver_sinking_fast": 1},
     "Sinking Field lays a second stack of Pressure on the first enemy it hits."),
    ("abyssal_hunger", "Abyssal Hunger", 2, 0, 1, {"tideweaver_abyssal_hunger": 0.01},
     "Your Shadow spells deal 1% more damage for each stack of Pressure on their target."),
    ("surface_tension", "Surface Tension", 2, 1, 1, {"tideweaver_surface_push": 1},
     "Surface also pushes the enemy with the most Pressure back a quarter of a turn as you rise."),
    ("benthic_depths", "Benthic Depths", 2, 2, 2, {"ability_tideweaver_benthic_prison_cooldown": 1},
     "Benthic Prison's cooldown is 1 turn shorter per rank."),
    ("trench_cold", "Trench Cold", 2, 3, 3, {"ability_tideweaver_sinking_field_damage": 0.05},
     "Sinking Field deals 5% more damage per rank."),
    ("patient_crush", "Patient Crush", 3, 0, 3, {"tideweaver_crush_growth": 0.05},
     "The Crush hits 5% harder per rank for every turn you've held it."),
    ("hadal_echo", "Hadal Echo", 3, 1, 2, {"tideweaver_collapse_keeps_tide": 1},
     "Hadal Collapse leaves 1 point of tide behind per rank."),
    ("weight_of_fathoms", "Weight of Fathoms", 3, 2, 5, {"crit_damage_spell": 0.2},
     "Your spell critical strikes deal 20% more damage per rank."),
    ("darker_still", "Darker Still", 3, 3, 1, {"tideweaver_darker_still": 1},
     "Cold Dark also lays a stack of Pressure on your target."),
    ("the_ghost_moves", "The Ghost Moves", 4, 0, 1, A("the_ghost_moves"),
     "Teaches The Ghost Moves: sink out of sight for a turn, where almost nothing can touch you, and come back "
     "with two points of tide."),
    ("trench_sight", "Trench Sight", 4, 1, 3, {"crit_chance_spell_from_spirit_pct": 0.05},
     "You see the seams in the dark: you gain spell critical strike rating equal to 5% of your Spirit per rank."),
    ("weight_of_the_blood", "Weight of the Blood", 4, 2, 3, {"spell_power_from_spirit_pct": 0.05},
     "The deep presses through your spells: you gain spell power equal to 5% of your Spirit per rank."),
    ("black_glass_shell", "Black Glass Shell", 4, 3, 2, {"ability_tideweaver_abyssal_shell_cooldown": 1},
     "Abyssal Shell's cooldown is 1 turn shorter per rank."),
    ("ten_thousand_more", "Ten Thousand More", 5, 0, 1, {"ability_tideweaver_ten_thousand_fathoms_duration": 1},
     "Ten Thousand Fathoms lasts 1 turn longer."),
    ("hadal_patience", "Hadal Patience", 5, 1, 3, {"tideweaver_collapse_patience": 0.04},
     "Hadal Collapse deals 4% more damage per rank for every turn you held The Crush before it."),
    ("long_breath", "Long Breath", 5, 2, 1, {"tideweaver_surface_mana": 0.01},
     "Surface gives back 1% more of your maximum Mana for every point you let go."),
    ("rime_of_the_trench", "Rime of the Trench", 5, 3, 2, {"ability_tideweaver_blackwater_lance_crit": 2},
     "Blackwater Lance's chance to strike critically is 2% higher per rank."),
    ("call_of_the_trench_ghost", "Call of the Trench Ghost", 6, 0, 1, A("call_of_the_trench_ghost"),
     "Teaches Call of the Trench Ghost: for three turns the Trench Ghost rises behind you, pushing every enemy "
     "back a little each turn and rising the tide."),
    ("pressure_without_end", "Pressure Without End", 6, 1, 1, {"tideweaver_collapse_leaves": 1},
     "Hadal Collapse leaves a stack of Pressure on every enemy."),
    ("glass_heart", "Glass Heart", 6, 2, 1, {"crit_chance_spell": 2},
     "Increases your chance to strike critically with spells by 2%."),
    ("lamps_of_the_trench", "Lamps of the Trench", 6, 3, 1, {"tideweaver_push_pct": 0.10},
     "Pressure pushes enemies back 10% further, still inside the limits."),
]

TEMPEST = [
    ("salt_wind", "Salt Wind", 0, 0, 3, {"nature_spell_damage": 0.02}, "Increases your Nature damage by 2% per rank."),
    ("spindrift", "Spindrift", 0, 1, 3, {"frost_spell_damage": 0.02}, "Increases your Frost damage by 2% per rank."),
    ("rolling_swell", "Rolling Swell", 0, 2, 1, {"tideweaver_swell_step": 0.01},
     "Each step of Groundswell is worth 1% more damage."),
    ("rolling_deck", "Rolling Deck", 0, 3, 2, {"spell_hit_rating": 10},
     "Increases your spell hit rating by 10 per rank."),
    ("shore_pounder", "Shore Pounder", 1, 0, 3, {"ability_tideweaver_shorebreak_damage": 0.05},
     "Shorebreak deals 5% more damage per rank."),
    ("crosswind_wake", "Crosswind Wake", 1, 1, 2, {"ability_tideweaver_crosscurrent_damage": 0.07},
     "Crosscurrent deals 7% more damage per rank."),
    ("coils_patience", "Coil's Patience", 1, 2, 3, {"crit_chance_spell": 1},
     "Increases your chance to strike critically with spells by 1% per rank."),
    ("kelp_drag", "Kelp Drag", 1, 3, 1, {"ability_tideweaver_whirlpool_damage": 0.10}, "Whirlpool deals 10% more damage."),
    ("kept_swell", "Kept Swell", 2, 0, 2, {"tideweaver_kept_swell": 1},
     "When Groundswell breaks, it keeps 1 stack per rank."),
    ("flood_surge", "Flood Surge", 2, 1, 3, {"tideweaver_flood_bonus": 0.03},
     "Your single-target spells deal 3% more per rank while the tide is flooding."),
    ("breakers_falling", "Breakers Falling", 2, 2, 3, {"tideweaver_ebb_bonus": 0.03},
     "Your row spells deal 3% more per rank while the tide is ebbing."),
    ("coils_thrash", "Coil's Thrash", 2, 3, 1, A("coils_thrash"),
     "Teaches Coil's Thrash: the old serpent's tail thrashes through a row, dealing Nature damage to every enemy "
     "in it."),
    ("spring_tides", "Spring Tides", 3, 0, 1, {"tideweaver_top_actions": 1},
     "You get two actions at the top of the flood instead of one before the tide turns."),
    ("second_wake", "Second Wake", 3, 1, 2, {"ability_tideweaver_ebbing_wake_damage": 0.15},
     "Ebbing Wake deals 15% more damage per rank."),
    ("storm_glint", "Storm Glint", 3, 2, 3, {"crit_chance_spell_from_spirit_pct": 0.05},
     "Lightning on the water sharpens your aim: you gain spell critical strike rating equal to 5% of your Spirit per rank."),
    ("foam_and_fury", "Foam and Fury", 3, 3, 5, {"crit_damage_spell": 0.2},
     "Your spell critical strikes deal 20% more damage per rank."),
    ("kelp_snare", "Kelp Snare", 4, 0, 1, A("kelp_snare"),
     "Teaches Kelp Snare: kelp tangles a row, holding its enemies in the front row, where they take 5% more magic "
     "damage for three turns."),
    ("swell_rider", "Swell Rider", 4, 1, 2, {"ability_tideweaver_calm_before_cooldown": 1},
     "Calm Before's cooldown is 1 turn shorter per rank."),
    ("sea_quickened", "Sea-Quickened", 4, 2, 3, {"haste_from_spirit_pct": 0.05},
     "The sea quickens your casting: you gain haste rating equal to 5% of your Spirit per rank."),
    ("gathered_swell", "Gathered Swell", 4, 3, 2, {"tideweaver_rogue_per_swell": 0.02},
     "Rogue Wave deals 2% more per rank for each stack of Groundswell it spends."),
    ("slack_before_the_turn", "Slack Before the Turn", 5, 0, 3, {"tideweaver_slack": 0.05},
     "After you Turn the Tide, your next spell deals 5% more per rank."),
    ("front_breaker", "Front Breaker", 5, 1, 3, {"ability_tideweaver_rogue_wave_damage": 0.05},
     "Rogue Wave deals 5% more damage per rank."),
    ("swell_unbroken", "Swell Unbroken", 5, 2, 1, {"tideweaver_swell_unbroken": 1},
     "Once a fight, being stunned or silenced leaves a full Groundswell untouched."),
    ("storm_front_rising", "Storm Front Rising", 5, 3, 2, {"ability_tideweaver_storm_front_cooldown": 1},
     "Storm Front's cooldown is 1 turn shorter per rank."),
    ("grandmothers_coil", "Grandmother's Coil", 6, 0, 1, A("grandmothers_coil"),
     "Teaches Grandmother's Coil: for three turns every spell counts as both flood and ebb, and Groundswell can't "
     "break."),
    ("endless_wave", "Endless Wave", 6, 1, 1, {"tideweaver_endless_wave": 1},
     "Rogue Wave can also be cast at the bottom of the ebb, dealing half damage."),
    ("kelp_halls", "Kelp Halls", 6, 2, 1, {"aoe_damage": 0.05}, "Your row spells deal 5% more damage."),
    ("sea_serpents_hunger", "Sea Serpent's Hunger", 6, 3, 1, {"crit_chance_spell": 2},
     "Increases your chance to strike critically with spells by 2%."),
]

TREES = [
    ("tideweaver_leviathan", "Leviathan", LEVIATHAN,
     "The tank. Blood of the Walking Hill: a hide that won't break and a body that keeps knitting itself back "
     "together. The harder you're hit, the faster the tide rises."),
    ("tideweaver_wellspring", "Wellspring", WELLSPRING,
     "The healer. Blood of the Bell Mother: currents that keep flowing, and a great wave when the tide is high."),
    ("tideweaver_abyss", "Abyss", ABYSS,
     "Shadow and frost. Blood of the Trench Ghost: push enemies down the turn order, then crush them."),
    ("tideweaver_tempest", "Tempest", TEMPEST,
     "Nature and frost. Blood of Grandmother Coil: waves that break across rows on a tide that floods and ebbs."),
]


#: Kyle, 21 Dec 2026: "Branch it slightly, but not wildly", "So they all look different", and of the old CoA trees,
#: "before was an absolute mess of horizontal and zig zags". So each tree stays a waterfall (every line runs UP to the
#: row above, never sideways), on five columns with one slot empty in every row. Where the empty slot moves, a line
#: steps one column diagonally, and each tree moves its gap its own way, so the four have their own shapes:
#:   Leviathan, the Walking Hill: a broad shoulder that narrows to a spine and spreads again at the base
#:   Wellspring, the spring: one source at the top that splits into two streams and meets again
#:   Abyss, the trench: the gap sinks steadily from one side to the other, a slope into the dark
#:   Tempest, the waves: the gap rocks from side to side like a swell
#: Each list is the empty column (0 to 4) for tiers 0 to 6.
GAPS = {
    "tideweaver_leviathan": [2, 2, 0, 4, 0, 4, 2],
    "tideweaver_wellspring": [0, 4, 2, 2, 0, 4, 2],
    "tideweaver_abyss": [4, 4, 3, 2, 1, 0, 0],
    "tideweaver_tempest": [1, 3, 1, 3, 1, 3, 2],
}
#: the talent screen stretches every tree to the full width (with a fixed margin), so columns this close keep the
#: tree narrower and each one-column diagonal falls steeply instead of running nearly flat
COLS = [-0.8, -0.4, 0.0, 0.4, 0.8]


def _branch(tree_id, nodes):
    """Re-seat each row on five columns, skipping that row's gap and keeping its order, then hang every talent from
    the talent straight above it, or, if that slot is the gap, from the nearer neighbour above (one column over)."""
    gaps = GAPS[tree_id]
    by_tier = {}
    for n in nodes:
        by_tier.setdefault(n["tier"], []).append(n)
    col_of = {}
    for t, row in by_tier.items():
        row.sort(key=lambda n: n["hex_x"])
        cols = [c for c in range(5) if c != gaps[t]]
        assert len(cols) == len(row), (tree_id, t, len(row))
        for n, c in zip(row, cols):
            n["hex_x"] = COLS[c]
            col_of[n["talent_id"]] = (t, c)
    at = {v: k for k, v in col_of.items()}
    for n in nodes:
        t, c = col_of[n["talent_id"]]
        if t == 0:
            n["connected_to"] = []
            continue
        if (t - 1, c) in at:
            n["connected_to"] = [at[(t - 1, c)]]
            continue
        # the slot above is empty: step to a neighbour, the side the gap moved from first
        for dc in ((-1, 1) if gaps[t - 1] - gaps[t] >= 0 else (1, -1)):
            if (t - 1, c + dc) in at:
                n["connected_to"] = [at[(t - 1, c + dc)]]
                break


#: Kyle, 21 Dec 2026: "Do we have talents that convert spirit to buffs. They're critical", "How do we call it a spirit
#: class without things like that". One conversion a spec, each into its own stat, at the rates the game's other
#: conversions use (Arcane Fortitude's armour, Fiery Faith's crit), each in the slot of the narrowest talent the tree
#: had; they wear that talent's art.
ICON_REUSE = {
    "tideweaver_leviathan_hide_of_the_deep": "tideweaver_leviathan_briny_resolve",
    "tideweaver_wellspring_gift_of_the_bell_mother": "tideweaver_wellspring_riverbed",
    "tideweaver_abyss_trench_sight": "tideweaver_abyss_pressure_finds_the_seam",
    "tideweaver_tempest_sea_quickened": "tideweaver_tempest_storm_wise",
    # the second conversion a spec (Kyle, 21 Dec 2026: "Have about 2-3 conversions maybe")
    "tideweaver_leviathan_undertow_strength": "tideweaver_leviathan_heavy_fluke",
    "tideweaver_wellspring_bells_gleam": "tideweaver_wellspring_calm_waters",
    "tideweaver_abyss_weight_of_the_blood": "tideweaver_abyss_drowned_light",
    "tideweaver_tempest_storm_glint": "tideweaver_tempest_drenching",
}


def main():
    for tree_id, spec, nodes, desc in TREES:
        assert len(nodes) == 28, (tree_id, len(nodes))
        tree = build_tree(tree_id, spec, desc, nodes)
        # the Classic waterfall, straight lines down (Kyle, 30 Nov 2026: no zig-zags; entities/talent_layout.py)
        from entities.talent_layout import waterfall
        for n in tree["nodes"]:
            n["connected_to"] = [c for c in n["connected_to"]
                                 if next(m for m in tree["nodes"] if m["talent_id"] == c)["tier"] < n["tier"]]
        waterfall(tree["nodes"])
        _branch(tree_id, tree["nodes"])
        for node in tree["nodes"]:
            eff = node["effects"]
            if "unlock_ability" in eff:
                node["node_type"] = "active"
                node["icon_id"] = eff["unlock_ability"]
            else:
                node["icon_id"] = ICON_REUSE.get(node["talent_id"], node["talent_id"])
        tree["_source_note"] = ("Built by tools/build_tideweaver_talents.py from claude/tideweaver_design.md (v6). "
                                "Values are per rank, at the game's median talent strength.")
        path = OUT / f"{tree_id}.json"
        path.write_text(json.dumps(tree, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        pts = sum(n["max_points"] for n in tree["nodes"])
        print(f"wrote {path.relative_to(ROOT)}: {len(tree['nodes'])} talents, {pts} points to fill")


if __name__ == "__main__":
    main()
