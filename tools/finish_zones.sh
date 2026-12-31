#!/usr/bin/env bash
# Everything that has to be run after new zones go in, in this order, and then every check that covers them. (28 Dec 2026:
# a shorter list missed locked drops on the marks shelf, sixteen smiths with no unique, and a named place that covered a country.)
#
#     bash tools/finish_zones.sh            # about half an hour; it prints FAILED and the check's name for each one that isn't clean
#
# It leaves the icons that a builder redraws as they were in the last commit, so commit any NEW gear icons first.
cd "$(dirname "$0")/.." || exit 1
export PYTHONPATH=. SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy
log=$(mktemp -d); bad=0
run() { if ! python3 "tools/$1.py" "${@:2}" >"$log/$1.txt" 2>&1; then echo "FAILED $1 ($log/$1.txt)"; bad=1; fi; }
run build_road_sets --write; run build_mythic; run plain_attacks; run build_heroic_rewards; run build_item_effects; run spread_boss_loot --write; run drip_stats --fix; run build_late_gem_patterns
run vary_clones --write; run build_shop_uniques --write; run curve_pass; run t2_loot_icons; run build_collection --write
git checkout -q -- assets/icons/gear
run build_atlas_abilities; run bake_zone_maps; run bake_world_maps; run ship_maps
python3 tools/build_threads.py --check | tail -3
for t in qa_human_names qa_inn_food qa_mana_curve qa_ship_maps qa_base_and_gear qa_atlas qa_every_slot_fits qa_callboard qa_boss_loot qa_boss_loot_spread qa_road_sets qa_small_sets qa_achievements qa_retaliation qa_whos_around qa_party_trades qa_first_aid qa_survival qa_signatures qa_party_feasts qa_fallen_bluff_lock tour_thunvald qa_boss_phases qa_collection qa_combat_backgrounds qa_coop_worn qa_creature_sprites \
         qa_dialogue_layout qa_drip_stats qa_dungeon_boss_turns qa_dungeon_fast_exits qa_dungeon_finder qa_encounter_tables qa_every_shop_opens \
         qa_exits_framed qa_faction_rewards qa_heroic qa_heroic_rewards qa_item_effects qa_map_next_door qa_mythic qa_mythic_keys qa_npc_appearance qa_npc_tiles \
         qa_npcs_clear_of_props qa_portals qa_prop_overlap qa_quest_givers qa_quest_lore qa_quest_target_levels qa_rating_stats qa_secrets \
         qa_shops qa_storied qa_thunvald_gate qa_town_safe qa_townsfolk qa_vendor_stock qa_vendors qa_whole_number_gear qa_worn_words \
         qa_quest_overhaul qa_exp_to_gold qa_proc_fit qa_gear_fit qa_builds qa_class_weapons qa_raid_loot_for_everybody qa_trinket_procs qa_xp_rate qa_short_ends qa_door_looks qa_daylight qa_talent_words qa_talent_numbers qa_capstones qa_factions qa_faction_lore qa_faction_enchants qa_rep_weapon_variety qa_collection qa_jewelcrafting qa_recipe_sources; do run "$t"; done
[ $bad = 0 ] && echo "ALL CLEAN"
exit $bad
