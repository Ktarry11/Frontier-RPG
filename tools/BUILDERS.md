# Builders: which are safe to re-run (audit of 5 Dec 2026)

Kyle, 5 Dec 2026: "this shows that we NEED to clean up old notes" (after a builder header said "BUILT by build_t0_sets.py - edit that, not this", and re-running it would have cut T0's stats by 40%, because a later one-shot tool changed T0 after it).

Every `tools/build_*.py` was run ALONE on a clean copy of the repo (`tools/dev/builder_drift.sh`, scratch git worktrees, nothing in the real checkout touched) and its effect on the committed data recorded.

**THE RULE:** a builder under DRIFTED or BROKEN is **not re-run** until `bash tools/dev/builder_drift.sh <builder>` has been run and its diff read. Drift means a later pass (a one-shot rescale, a curve pass, a hand fix, another builder) changed that data after this builder wrote it; re-running throws that work away. When a drifted builder has to change, bring it in step first (make it reproduce the committed data), then make the change. A builder under SAFE reproduces the committed data exactly.

**AFTER ANY BUILDER THAT WRITES `data/npcs/vendors.json`** (there are about seventy), run `PYTHONPATH=. python3 tools/fix_vendor_levels.py`. Most town builders hand their vendors the same old shelf (Major potions, Spiced Haunch, Honeyed Mead), and on 14 Dec 2026 that had put 98 under-levelled listings on 30 level-60 vendors again. The fixer is idempotent and only touches tier chains.

**AFTER A FACTION BUILDER** (anything made on `build_faction_rewards.py`, which writes rep patterns on stand-in inputs), run `PYTHONPATH=. python3 tools/fix_rep_stand_ins.py` so the Revered and Exalted patterns get their level-60 materials.

**AFTER ANY QUEST BUILDER**, run `PYTHONPATH=. python3 tools/set_quest_drop_rates.py`: quest builders write their drops at 40 to 60%, and Kyle's rule is 75% for any item a quest wants more than one of (114 had slipped under again by 14 Dec 2026).

Totals: 73 safe, 276 drifted, 45 broken (of 394).

## DRIFTED (276): re-running changes committed data

Biggest first. Lines are what a re-run would add and remove.

| Builder | + | - | Files it would change |
|---|---|---|---|
| `build_secrets.py` | 23188 | 32429 | `assets/icons/consumables/secret_zenji_0.png` `assets/icons/consumables/secret_zenji_1.png` `assets/icons/consumables/secret_zenji_2.png` `data/blacksmithing/recipes.json` `data/consumables/consumable_types.json` `data/crafting/recipes.json` ... |
| `build_crafting_professions.py` | 1071 | 44361 | `data/consumables/consumable_types.json` `data/crafting/recipes.json` `data/gathering/materials.json` `data/gathering/node_pools.json` `data/professions/professions.json` |
| `build_enchanting.py` | 8186 | 8619 | `data/blacksmithing/recipes.json` `data/consumables/consumable_types.json` `data/enchanting/enchants.json` `data/enchanting/recipes.json` `data/gathering/materials.json` `data/training/trainers.json` |
| `build_crafting_path_dec02.py` | 8148 | 8233 | `data/blacksmithing/recipes.json` `data/crafting/recipes.json` `data/items/crafted_icons.json` `data/jewelcrafting/recipes.json` `data/leatherworking/recipes.json` |
| `build_t0_sets.py` | 2199 | 12408 | `data/items/gear_sets.json` |
| `build_jewelcrafting.py` | 5525 | 8884 | `data/blacksmithing/recipes.json` `data/gathering/materials.json` `data/jewelcrafting/gems.json` `data/jewelcrafting/recipes.json` `data/npcs/ambient_npcs.json` `data/training/trainers.json` |
| `build_gems.py` | 7114 | 7114 | `data/gathering/materials.json` |
| `build_runecrafting.py` | 6881 | 6949 | `data/gathering/materials.json` `data/runecrafting/recipes.json` `data/runecrafting/runes.json` |
| `build_crafting_expansion_nov16.py` | 4816 | 4826 | `data/consumables/consumable_types.json` `data/crafting/recipes.json` |
| `build_recipe_expansion.py` | 818 | 6757 | `data/blacksmithing/recipes.json` `data/crafting/recipes.json` `data/leatherworking/recipes.json` |
| `build_cooking_expansion.py` | 3318 | 3300 | `assets/icons/consumables/meal_cooked_ale_boiled_strips.png` `assets/icons/consumables/meal_cooked_arcanist_s_plate.png` `assets/icons/consumables/meal_cooked_baked_apples.png` `assets/icons/consumables/meal_cooked_black_ale_roast.png` `assets/icons/consumables/meal_cooked_bloodspice_steak.png` `assets/icons/consumables/meal_cooked_brewer_s_brisket.png` ... |
| `build_faction_rewards.py` | 435 | 3518 | `assets/icons/gear/gear_epic_crafted_spire_warden_s_staff.png` `data/blacksmithing/recipes.json` `data/crafting/recipes.json` `data/factions/factions.json` `data/items/faction_rewards.json` `data/jewelcrafting/recipes.json` ... |
| `build_cooking.py` | 12 | 2984 | `data/consumables/consumable_types.json` `data/crafting/recipes.json` `data/gathering/materials.json` `data/professions/professions.json` |
| `build_silverpine_quests.py` | 1631 | 1353 | `data/creatures/quest_drops.json` `data/quests/sepulcher.json` `data/quests/silverpine_north.json` `data/quests/silverpine_south.json` |
| `build_specialisation_recipes.py` | 1328 | 1324 | `data/blacksmithing/recipes.json` `data/crafting/recipes.json` `data/items/crafted_icons.json` `data/jewelcrafting/recipes.json` `data/leatherworking/recipes.json` |
| `build_woodworking_expansion.py` | 114 | 2358 | `assets/gathering_nodes/parts/limbs_bloodroot.png` `assets/gathering_nodes/parts/limbs_stormoak.png` `assets/gathering_nodes/parts/nock_starleaf.png` `assets/gathering_nodes/parts/pin_moonpetal.png` `assets/gathering_nodes/parts/scope_arcanite.png` `assets/gathering_nodes/parts/scope_mithril.png` ... |
| `build_arathi_quests.py` | 842 | 1456 | `data/creatures/quest_drops.json` `data/quests/arathi.json` `data/quests/hillsbrad.json` `data/quests/orgrimmar.json` |
| `build_hillsbrad_quests.py` | 1097 | 1146 | `data/creatures/quest_drops.json` `data/quests/hillsbrad.json` `data/quests/hillsbrad_dungeons.json` `data/quests/silverpine_dungeons.json` `data/quests/silverpine_north.json` `data/quests/silverpine_south.json` ... |
| `build_ek_travel.py` | 1108 | 1108 | `data/npcs/ambient_npcs.json` `data/travel/travel_data.json` |
| `build_tirisfal_quests.py` | 1203 | 963 | `data/creatures/quest_drops.json` `data/npcs/ambient_npcs.json` `data/quests/deathknell.json` `data/quests/tirisfal.json` |
| `build_crafting_expansion_nov29.py` | 1057 | 1057 | `data/blacksmithing/recipes.json` `data/consumables/consumable_types.json` `data/crafting/recipes.json` `data/jewelcrafting/recipes.json` `data/leatherworking/recipes.json` |
| `build_boss_aoe.py` | 1492 | 459 | `data/balance/boss_aoe.json` |
| `build_return_voyage_content.py` | 1264 | 662 | `data/creatures/ability_kits.json` `data/loot/return_voyage_boss_loot.json` |
| `build_abyssal_quests.py` | 528 | 1119 | `data/creatures/quest_drops.json` `data/quests/abyssal_sands.json` |
| `build_underdark_quests.py` | 898 | 746 | `data/creatures/quest_drops.json` `data/quests/hillsbrad.json` `data/quests/tirisfal.json` `data/quests/underdark.json` `data/quests/underdark_dungeons.json` |
| `build_recipe_expansion_pass2.py` | 135 | 1330 | `data/crafting/recipes.json` |
| `build_hidden_content.py` | 722 | 722 | `data/gathering/node_pools.json` `data/npcs/ambient_npcs.json` |
| `build_feralas_quests.py` | 622 | 622 | `data/factions/factions.json` `data/quests/feralas.json` |
| `build_southern_barrens_quests.py` | 582 | 596 | `data/quests/southern_barrens_hub.json` |
| `build_felwood_openworld.py` | 666 | 452 | `data/creatures/ability_kits.json` `data/loot/felwood_rare_loot.json` |
| `build_central_barrens_quests.py` | 630 | 427 | `data/quests/central_barrens_hub.json` |
| `build_aspen_quests.py` | 525 | 520 | `data/creatures/quest_drops.json` `data/quests/aspen.json` `data/quests/hillsbrad.json` `data/quests/orgrimmar.json` `data/quests/southern_barrens_hub.json` |
| `build_epl_openworld.py` | 608 | 422 | `data/creatures/ability_kits.json` `data/loot/plaguelands_east_rare_loot.json` |
| `build_northern_barrens_quests.py` | 616 | 403 | `data/quests/northern_barrens_hub.json` |
| `build_tempest_quests.py` | 475 | 492 | `data/quests/ashen_reach.json` `data/quests/tempest_shallows.json` |
| `build_food_and_drink.py` | 696 | 226 | `data/consumables/consumable_types.json` `data/npcs/vendors.json` |
| `build_deadwind_quests.py` | 457 | 457 | `data/factions/factions.json` `data/quests/deadwind.json` |
| `build_wpl_openworld.py` | 521 | 392 | `data/creatures/ability_kits.json` `data/loot/plaguelands_rare_loot.json` |
| `build_tempest_openworld.py` | 678 | 222 | `data/creatures/ability_kits.json` `data/loot/tempest_isle_rare_loot.json` |
| `build_stonetalon_quests.py` | 444 | 444 | `data/factions/factions.json` `data/quests/stonetalon.json` |
| `build_heroic_rewards.py` | 448 | 439 | `data/items/heroic_rewards.json` |
| `build_undercity_quests.py` | 484 | 402 | `data/quests/undercity.json` |
| `build_glittervein_quests.py` | 488 | 378 | `data/creatures/quest_drops.json` `data/quests/glittervein.json` |
| `build_shimmering_flats_quests.py` | 502 | 361 | `data/creatures/quest_drops.json` `data/quests/shimmering_flats.json` |
| `build_black_strand_content.py` | 604 | 219 | `data/creatures/ability_kits.json` `data/creatures/encounters.json` `data/loot/black_strand_rare_loot.json` |
| `build_felwood_quests.py` | 404 | 384 | `data/quests/felwood.json` |
| `build_deathknell_quests.py` | 385 | 396 | `data/creatures/quest_drops.json` `data/quests/deathknell.json` |
| `build_stonetalon_openworld.py` | 294 | 482 | `data/creatures/ability_kits.json` `data/loot/stonetalon_boss_loot.json` `data/loot/stonetalon_rare_loot.json` |
| `build_tanaris_quests.py` | 425 | 330 | `data/creatures/quest_drops.json` `data/quests/tanaris.json` |
| `build_stranglethorn_south_quests.py` | 414 | 319 | `data/quests/stranglethorn_south.json` |
| `build_stranglethorn_central_quests.py` | 414 | 305 | `data/quests/stranglethorn_central.json` |
| `build_material_sink_recipes.py` | 71 | 648 | `data/blacksmithing/recipes.json` `data/crafting/recipes.json` |
| `build_southern_needles_quests.py` | 372 | 316 | `data/creatures/quest_drops.json` `data/quests/aspen.json` `data/quests/orgrimmar.json` `data/quests/southern_barrens_hub.json` `data/quests/southern_needles.json` |
| `build_plaguelands_dungeons_content.py` | 337 | 346 | `data/creatures/ability_kits.json` `data/loot/plaguelands_dungeons_boss_loot.json` |
| `build_rocky_pass_content.py` | 439 | 240 | `data/creatures/ability_kits.json` `data/loot/rocky_pass_boss_loot.json` |
| `build_stranglethorn_north_quests.py` | 391 | 266 | `data/quests/stranglethorn_north.json` |
| `build_ascendant_bastions_quests.py` | 321 | 321 | `data/factions/factions.json` `data/quests/ascendant_bastions.json` |
| `build_celestial_expanse_quests.py` | 309 | 309 | `data/factions/factions.json` `data/quests/celestial_expanse.json` |
| `build_fading_firmament_quests.py` | 303 | 303 | `data/factions/factions.json` `data/quests/fading_firmament.json` |
| `build_tirisfal_content.py` | 311 | 280 | `data/creatures/encounters.json` `data/loot/tirisfal_boss_loot.json` |
| `build_echo_isles_quests.py` | 343 | 241 | `data/quests/echo_isles.json` |
| `build_durotar_quests.py` | 347 | 224 | `data/creatures/quest_drops.json` `data/quests/durotar.json` |
| `build_sunward_crown_quests.py` | 280 | 280 | `data/factions/factions.json` `data/quests/sunward_crown.json` |
| `build_anchorfields_quests.py` | 268 | 268 | `data/factions/factions.json` `data/quests/anchorfields.json` |
| `build_undercrust_content.py` | 333 | 189 | `data/creatures/ability_kits.json` `data/loot/undercrust_boss_loot.json` |
| `build_plaguelands_rewards.py` | 253 | 257 | `data/blacksmithing/recipes.json` `data/crafting/recipes.json` `data/creatures/quest_drops.json` `data/factions/factions.json` `data/gathering/materials.json` `data/items/faction_rewards.json` ... |
| `build_arathi_boss_loot.py` | 302 | 202 | `data/loot/arathi_boss_loot.json` |
| `build_black_strand_quests.py` | 256 | 240 | `data/quests/black_strand.json` |
| `build_underdark_content.py` | 245 | 248 | `data/creatures/encounters.json` `data/loot/underdark_boss_loot.json` |
| `build_shardcut_quests.py` | 246 | 246 | `data/factions/factions.json` `data/quests/shardcut.json` |
| `build_specialisation_consumables.py` | 241 | 241 | `data/consumables/consumable_types.json` `data/crafting/recipes.json` `data/gathering/materials.json` `data/jewelcrafting/recipes.json` |
| `build_middle_boughs_quests.py` | 240 | 240 | `data/factions/factions.json` `data/quests/middle_boughs.json` |
| `build_moonglade_quests.py` | 239 | 239 | `data/factions/factions.json` `data/quests/moonglade.json` |
| `build_lower_boughs_quests.py` | 234 | 234 | `data/factions/factions.json` `data/quests/lower_boughs.json` |
| `build_hillsbrad_content.py` | 254 | 204 | `data/creatures/encounters.json` `data/loot/hillsbrad_boss_loot.json` |
| `build_witch_doctor_brewing.py` | 124 | 334 | `data/talents/witch_doctor_brewing.json` |
| `build_rootwater_quests.py` | 227 | 227 | `data/factions/factions.json` `data/quests/rootwater_isle.json` |
| `build_orgrimmar_quests.py` | 124 | 322 | `data/quests/orgrimmar.json` |
| `build_lenswold_quests.py` | 210 | 210 | `data/factions/factions.json` `data/quests/lenswold.json` |
| `build_sheet4_recruits.py` | 203 | 209 | `data/npcs/personal_kits.json` `data/npcs/recruits.json` |
| `build_moonglade.py` | 206 | 205 | `data/blacksmithing/recipes.json` `data/consumables/consumable_types.json` `data/crafting/recipes.json` `data/factions/factions.json` `data/items/faction_rewards.json` `data/leatherworking/recipes.json` |
| `build_silverpine_content.py` | 230 | 172 | `data/creatures/creatures.json` `data/creatures/encounters.json` `data/loot/silverpine_boss_loot.json` |
| `build_crownlands_quests.py` | 201 | 201 | `data/factions/factions.json` `data/quests/crownlands.json` |
| `build_isle_dungeon_kits.py` | 70 | 323 | `data/creatures/ability_kits.json` |
| `build_citadel_dungeons_content.py` | 193 | 196 | `data/factions/factions.json` `data/loot/citadel_dungeons_boss_loot.json` |
| `build_gilded_canopy_quests.py` | 190 | 190 | `data/factions/factions.json` `data/quests/gilded_canopy.json` |
| `build_bag_sources.py` | 301 | 67 | `data/crafting/recipes.json` `data/npcs/vendors.json` |
| `build_witch_hunter_inquisition.py` | 123 | 245 | `data/talents/witch_hunter_inquisition.json` |
| `build_quest_item_icons.py` | 229 | 129 | `data/items/quest_item_icons.json` |
| `build_scarlet_monastery_quests.py` | 179 | 179 | `data/factions/factions.json` `data/npcs/ambient_npcs.json` `data/quests/scarlet_monastery.json` |
| `build_central_barrens_content.py` | 218 | 134 | `data/creatures/encounters.json` `data/creatures/quest_drops.json` `data/loot/central_barrens_boss_loot.json` |
| `build_upper_boughs_quests.py` | 174 | 174 | `data/quests/upper_boughs.json` |
| `build_witch_hunter_houndmaster.py` | 106 | 233 | `data/talents/witch_hunter_houndmaster.json` |
| `build_bloodmage_fleshweaver.py` | 101 | 237 | `data/talents/bloodmage_fleshweaver.json` |
| `build_witch_hunter_boltslinger.py` | 125 | 204 | `data/talents/witch_hunter_boltslinger.json` |
| `build_coffer_ring_quests.py` | 157 | 157 | `data/factions/factions.json` `data/quests/coffer_ring.json` |
| `build_venomancer_vizier.py` | 93 | 217 | `data/talents/venomancer_vizier.json` |
| `build_pyromancer_incineration.py` | 100 | 209 | `data/talents/pyromancer_incineration.json` |
| `build_necromancer_animation.py` | 90 | 219 | `data/talents/necromancer_animation.json` |
| `build_guardian_vanguard.py` | 99 | 209 | `data/talents/guardian_vanguard.json` |
| `build_bloodmage_sanguine.py` | 113 | 194 | `data/talents/bloodmage_sanguine.json` |
| `build_necromancer_rime.py` | 92 | 215 | `data/talents/necromancer_rime.json` |
| `build_silverpine_dungeon_content.py` | 170 | 135 | `data/creatures/creatures.json` `data/loot/silverpine_dungeon_loot.json` |
| `build_witch_hunter_black_knight.py` | 95 | 205 | `data/talents/witch_hunter_black_knight.json` |
| `build_gem_sellers.py` | 154 | 145 | `data/npcs/vendors.json` `tools/handbuilt_onyxhollow.py` `tools/handbuilt_steamwheedle_port.py` `tools/onyxhollow_npc_roster.py` `tools/steamwheedle_npc_roster.py` |
| `build_lashings_quests.py` | 169 | 129 | `data/creatures/quest_drops.json` `data/quests/lashings.json` |
| `build_venomancer_fortitude.py` | 95 | 202 | `data/talents/venomancer_fortitude.json` |
| `build_reaper_domination.py` | 83 | 212 | `data/talents/reaper_domination.json` |
| `build_knight_of_xoroth_defiance.py` | 101 | 193 | `data/talents/knight_of_xoroth_defiance.json` |
| `build_echo_isles_content.py` | 169 | 123 | `data/creatures/encounters.json` `data/creatures/quest_drops.json` `data/loot/echo_isles_boss_loot.json` |
| `build_mob_materials.py` | 145 | 145 | `assets/gathering_nodes/mob_reagents/mob_fel_seepage.png` `assets/gathering_nodes/mob_reagents/mob_forge_slag_core.png` `assets/gathering_nodes/mob_reagents/mob_imp_brimstone.png` `assets/gathering_nodes/mob_reagents/mob_moonwisp_essence.png` `assets/gathering_nodes/mob_reagents/mob_naiad_tear.png` `assets/gathering_nodes/mob_reagents/mob_resonant_seam_crystal.png` ... |
| `build_barbarian_brutality.py` | 80 | 207 | `data/talents/barbarian_brutality.json` |
| `build_northern_barrens_content.py` | 161 | 123 | `data/creatures/quest_drops.json` `data/loot/northern_barrens_boss_loot.json` |
| `build_shattered_reaches_quests.py` | 142 | 142 | `data/factions/factions.json` `data/quests/shattered_reaches.json` |
| `build_witch_doctor_shadowhunting.py` | 95 | 188 | `data/talents/witch_doctor_shadowhunting.json` |
| `build_unnamed_faction.py` | 141 | 141 | `data/items/unnamed_rewards.json` |
| `build_witch_doctor_voodoo.py` | 101 | 178 | `data/talents/witch_doctor_voodoo.json` |
| `build_durotar_cave_content.py` | 144 | 134 | `data/loot/durotar_cave_boss_loot.json` |
| `build_venomancer_venom.py` | 92 | 185 | `data/talents/venomancer_venom.json` |
| `build_pyromancer_draconic.py` | 85 | 192 | `data/talents/pyromancer_draconic.json` |
| `build_stormbringer_wind.py` | 101 | 174 | `data/talents/stormbringer_wind.json` |
| `build_chronomancer_infinite.py` | 92 | 180 | `data/talents/chronomancer_infinite.json` |
| `build_necromancer_death.py` | 88 | 184 | `data/talents/necromancer_death.json` |
| `build_venomancer_stalking.py` | 105 | 162 | `data/talents/venomancer_stalking.json` |
| `build_guardian_inspiration.py` | 97 | 170 | `data/talents/guardian_inspiration.json` |
| `build_sheet5_recruits.py` | 131 | 135 | `data/npcs/personal_kits.json` `data/npcs/recruits.json` |
| `build_reaper_harvest.py` | 79 | 186 | `data/talents/reaper_harvest.json` |
| `build_ranger_archery.py` | 86 | 178 | `data/talents/ranger_archery.json` |
| `build_knight_of_xoroth_hellfire.py` | 98 | 156 | `data/talents/knight_of_xoroth_hellfire.json` |
| `build_templar_crusader.py` | 99 | 154 | `data/talents/templar_crusader.json` |
| `build_ranger_brigand.py` | 82 | 171 | `data/talents/ranger_brigand.json` |
| `build_tinker_mechanics.py` | 101 | 151 | `data/talents/tinker_mechanics.json` |
| `build_stormbringer_lightning.py` | 91 | 161 | `data/talents/stormbringer_lightning.json` |
| `build_pyromancer_flameweaving.py` | 82 | 168 | `data/talents/pyromancer_flameweaving.json` |
| `build_reaper_soul.py` | 80 | 170 | `data/talents/reaper_soul.json` |
| `build_felsworn_tyrant.py` | 87 | 162 | `data/talents/felsworn_tyrant.json` |
| `build_templar_zealot.py` | 95 | 152 | `data/talents/templar_zealot.json` |
| `build_chronomancer_time.py` | 84 | 163 | `data/talents/chronomancer_time.json` |
| `build_glittervein_content.py` | 140 | 105 | `data/loot/glittervein_dungeon_boss_loot.json` `data/loot/glittervein_rare_loot.json` |
| `build_vot_quests.py` | 127 | 117 | `data/creatures/quest_drops.json` `data/quests/valley_of_trials.json` |
| `build_southern_barrens_content.py` | 145 | 98 | `data/creatures/quest_drops.json` `data/loot/southern_barrens_boss_loot.json` |
| `build_timbermaw_hold.py` | 96 | 143 | `data/crafting/recipes.json` `data/creatures/quest_drops.json` `data/factions/factions.json` `data/items/faction_rewards.json` `data/leatherworking/recipes.json` `data/quests/timbermaw_tunnel.json` |
| `build_razorfen_content.py` | 113 | 124 | `data/creatures/quest_drops.json` `data/loot/razorfen_kraul_boss_loot.json` |
| `build_aurelion_quests.py` | 118 | 118 | `data/factions/factions.json` `data/quests/aurelion.json` |
| `build_liquidators.py` | 117 | 117 | `data/consumables/consumable_types.json` `data/crafting/recipes.json` `data/factions/factions.json` `data/items/faction_rewards.json` `data/leatherworking/recipes.json` |
| `build_felsworn_slayer.py` | 69 | 161 | `data/talents/felsworn_slayer.json` |
| `build_primalist_grovekeeper.py` | 80 | 149 | `data/talents/primalist_grovekeeper.json` |
| `build_recipe_finds.py` | 138 | 89 | `data/professions/recipe_finds.json` |
| `build_sheet6_recruits.py` | 111 | 116 | `data/npcs/personal_kits.json` `data/npcs/recruits.json` |
| `build_guardian_gladiator.py` | 88 | 138 | `data/talents/guardian_gladiator.json` |
| `build_bloodmage_eternal.py` | 105 | 117 | `data/talents/bloodmage_eternal.json` |
| `build_primalist_wildwalker.py` | 83 | 138 | `data/talents/primalist_wildwalker.json` |
| `build_ashenvale_dungeon_content.py` | 111 | 109 | `data/creatures/creatures.json` `data/creatures/quest_drops.json` `data/loot/groms_rest_boss_loot.json` `data/loot/howling_barrows_boss_loot.json` `data/loot/moonwell_hollow_boss_loot.json` |
| `build_felsworn_infernal.py` | 75 | 144 | `data/talents/felsworn_infernal.json` |
| `build_stormbringer_maelstrom.py` | 89 | 127 | `data/talents/stormbringer_maelstrom.json` |
| `build_silverpine_fenris_content.py` | 114 | 101 | `data/creatures/encounters.json` `data/loot/fenris_boss_loot.json` |
| `build_deathknell_content.py` | 128 | 82 | `data/loot/deathknell_boss_loot.json` |
| `build_bloodmage_accursed.py` | 97 | 113 | `data/talents/bloodmage_accursed.json` |
| `build_templar_oathkeeper.py` | 96 | 112 | `data/talents/templar_oathkeeper.json` |
| `build_tinker_invention.py` | 77 | 125 | `data/talents/tinker_invention.json` |
| `build_tinker_demolition.py` | 91 | 110 | `data/talents/tinker_demolition.json` |
| `build_dawnhaven_quests.py` | 100 | 100 | `data/factions/factions.json` `data/quests/dawnhaven.json` |
| `build_enchanters.py` | 54 | 143 | `data/npcs/ambient_npcs.json` `data/npcs/vendors.json` |
| `build_durotar_content.py` | 126 | 70 | `data/creatures/encounters.json` `data/loot/durotar_boss_loot.json` |
| `build_great_settlement_quests.py` | 97 | 97 | `data/factions/factions.json` `data/quests/great_settlement.json` |
| `build_recruit_backgrounds.py` | 96 | 96 | `data/npcs/recruits.json` |
| `build_ragefire_content.py` | 100 | 91 | `data/creatures/quest_drops.json` `data/loot/ragefire_chasm_boss_loot.json` |
| `build_white_expanse_quests.py` | 91 | 91 | `data/factions/factions.json` `data/quests/white_expanse.json` |
| `build_broodspiral_content.py` | 91 | 91 | `data/creatures/quest_drops.json` `data/loot/broodspiral_boss_loot.json` |
| `build_knight_of_xoroth_war.py` | 85 | 97 | `data/talents/knight_of_xoroth_war.json` |
| `build_primalist_geomancy.py` | 73 | 109 | `data/talents/primalist_geomancy.json` |
| `build_stranglethorn_content.py` | 87 | 93 | `data/creatures/encounters.json` `data/loot/stranglethorn_openworld_loot.json` |
| `build_primalist_mountain_king.py` | 81 | 98 | `data/talents/primalist_mountain_king.json` |
| `build_winterspring_dungeons_content.py` | 86 | 86 | `data/loot/winterspring_dungeons_boss_loot.json` |
| `build_tanaris_content.py` | 93 | 75 | `data/creatures/encounters.json` `data/loot/tanaris_rare_loot.json` |
| `build_chronomancer_artificer.py` | 77 | 91 | `data/talents/chronomancer_artificer.json` |
| `build_stranglethorn_cave_content.py` | 100 | 67 | `data/creatures/encounters.json` `data/loot/stranglethorn_cave_boss_loot.json` |
| `build_drowned_palace_content.py` | 80 | 80 | `data/loot/drowned_palace_boss_loot.json` |
| `build_stranglethorn_shops.py` | 66 | 94 | `data/npcs/vendors.json` |
| `build_plague_depths_content.py` | 72 | 83 | `data/creatures/creatures.json` `data/creatures/quest_drops.json` `data/loot/plague_depths_boss_loot.json` |
| `build_winterspring_quests.py` | 76 | 76 | `data/quests/winterspring.json` |
| `build_deadwind_content.py` | 73 | 74 | `data/gathering/node_pools.json` `data/loot/deadwind_loot.json` `data/zones/zone_levels.json` |
| `build_aspen_content.py` | 69 | 76 | `data/creatures/encounters.json` `data/loot/aspen_boss_loot.json` |
| `build_winterspring_openworld.py` | 72 | 72 | `data/gathering/node_pools.json` `data/loot/winterspring_rare_loot.json` |
| `build_scarlet_monastery_content.py` | 60 | 69 | `data/creatures/ability_kits.json` `data/loot/scarlet_monastery_boss_loot.json` `data/zones/zone_levels.json` |
| `build_azshara_openworld.py` | 60 | 66 | `data/gathering/node_pools.json` `data/loot/azshara_rare_loot.json` |
| `build_mage_arcane.py` | 41 | 78 | `data/talents/mage_arcane.json` |
| `build_gurbashi_content.py` | 77 | 40 | `data/creatures/encounters.json` `data/loot/gurbashi_boss_loot.json` |
| `build_drowning_floor_content.py` | 35 | 78 | `data/loot/drowning_floor_boss_loot.json` |
| `build_priest_holy.py` | 35 | 75 | `data/talents/priest_holy.json` |
| `build_lashings_content.py` | 58 | 47 | `data/loot/lashings_boss_loot.json` |
| `build_highlevel_shelves.py` | 83 | 21 | `data/npcs/vendors.json` |
| `build_shimmering_flats_content.py` | 62 | 41 | `data/loot/shimmering_flats_rare_loot.json` |
| `build_southern_needles_content.py` | 45 | 58 | `data/creatures/encounters.json` `data/loot/southern_needles_boss_loot.json` |
| `build_sunreach_conclave.py` | 50 | 51 | `data/crafting/recipes.json` `data/factions/factions.json` `data/items/faction_rewards.json` `data/jewelcrafting/recipes.json` |
| `build_crossroads_quests.py` | 51 | 48 | `data/quests/crossroads.json` `data/quests/text/zz_overhaul_crossroads.json` `world/quest_dialogue_crossroads.py` |
| `build_priest_discipline.py` | 29 | 69 | `data/talents/priest_discipline.json` |
| `build_rogue_subtlety.py` | 63 | 30 | `data/talents/rogue_subtlety.json` |
| `build_paladin_holy.py` | 23 | 70 | `data/talents/paladin_holy.json` |
| `build_ashenvale_rare_loot.py` | 48 | 39 | `data/loot/ashenvale_rare_loot.json` |
| `build_mulgore_act2_quests.py` | 43 | 43 | `data/factions/factions.json` `data/quests/quest_fights.json` |
| `build_spec_gear.py` | 42 | 43 | `data/items/spec_gear.json` |
| `build_royal_hive_quests.py` | 38 | 43 | `data/quests/royal_hive.json` |
| `build_mage_frost.py` | 31 | 50 | `data/talents/mage_frost.json` |
| `build_warlock_affliction.py` | 26 | 55 | `data/talents/warlock_affliction.json` |
| `build_blackfathom_loot.py` | 40 | 38 | `data/loot/blackfathom_deeps_boss_loot.json` |
| `build_hunter_marksmanship.py` | 10 | 65 | `data/talents/hunter_marksmanship.json` |
| `build_winterspring_caves_content.py` | 36 | 36 | `data/loot/winterspring_caves_boss_loot.json` |
| `build_plaguelands_caves_content.py` | 36 | 36 | `data/loot/plaguelands_caves_boss_loot.json` |
| `build_vot_content.py` | 46 | 21 | `data/loot/valley_of_trials_boss_loot.json` |
| `build_azshara_recruit.py` | 32 | 32 | `data/npcs/personal_kits.json` `data/npcs/recruits.json` |
| `build_epic_drops.py` | 29 | 34 | `data/loot/epic_drops.json` |
| `build_paladin_protection.py` | 21 | 42 | `data/talents/paladin_protection.json` |
| `build_warlock_demonology.py` | 10 | 52 | `data/talents/warlock_demonology.json` |
| `build_shaman_enhancement.py` | 10 | 51 | `data/talents/shaman_enhancement.json` |
| `build_booty_bay_faction.py` | 8 | 48 | `data/factions/factions.json` |
| `build_shardcut_content.py` | 26 | 26 | `data/gathering/node_pools.json` `data/loot/shardcut_cave_boss_loot.json` `data/loot/shardcut_rare_loot.json` |
| `build_feralas_openworld.py` | 25 | 25 | `data/loot/feralas_rare_loot.json` |
| `build_shaman_imbues.py` | 20 | 30 | `data/abilities/shaman.json` |
| `build_dawnhaven_content.py` | 24 | 25 | `data/loot/dawnhaven_caves_boss_loot.json` `data/loot/dawnhaven_rare_loot.json` |
| `build_shattered_reaches_content.py` | 24 | 24 | `data/loot/hanging_deep_boss_loot.json` `data/loot/severed_vein_boss_loot.json` `data/loot/shattered_reaches_rare_loot.json` |
| `build_priest_shadow.py` | 20 | 27 | `data/talents/priest_shadow.json` |
| `build_everlook.py` | 22 | 22 | `data/blacksmithing/recipes.json` `data/items/faction_rewards.json` `data/leatherworking/recipes.json` |
| `build_druid_restoration.py` | 11 | 33 | `data/talents/druid_restoration.json` |
| `build_rotroot_deeps_content.py` | 20 | 20 | `data/loot/rotroot_deeps_boss_loot.json` |
| `build_crownlands_content.py` | 20 | 20 | `data/gathering/node_pools.json` `data/loot/crownlands_cave_boss_loot.json` `data/loot/crownlands_rare_loot.json` |
| `build_meridian_athenaeum_content.py` | 19 | 19 | `data/loot/meridian_athenaeum_boss_loot.json` |
| `build_warrior_fury.py` | 24 | 13 | `data/talents/warrior_fury.json` |
| `build_hunter_beast_mastery.py` | 2 | 35 | `data/talents/hunter_beast_mastery.json` |
| `build_rogue_combat.py` | 18 | 18 | `data/talents/rogue_combat.json` |
| `build_mage_fire.py` | 8 | 28 | `data/talents/mage_fire.json` |
| `build_coffer_ring_content.py` | 17 | 17 | `data/gathering/node_pools.json` `data/loot/coffer_ring_cave_boss_loot.json` `data/loot/coffer_ring_rare_loot.json` |
| `build_ascendant_bastions_content.py` | 16 | 16 | `data/loot/ascendant_bastions_rare_loot.json` |
| `build_shaman_restoration.py` | 12 | 20 | `data/talents/shaman_restoration.json` |
| `build_aetherians_faction.py` | 8 | 24 | `data/factions/factions.json` |
| `build_rogue_assassination.py` | 22 | 8 | `data/talents/rogue_assassination.json` |
| `build_middle_boughs_content.py` | 15 | 15 | `data/loot/middle_boughs_rare_loot.json` `data/loot/shriekhollow_boss_loot.json` |
| `build_white_expanse_content.py` | 14 | 15 | `data/loot/white_expanse_caves_boss_loot.json` `data/loot/white_expanse_rare_loot.json` |
| `build_druid_balance.py` | 5 | 24 | `data/talents/druid_balance.json` |
| `build_hunter_survival.py` | 4 | 25 | `data/talents/hunter_survival.json` |
| `build_lower_boughs_content.py` | 14 | 14 | `data/loot/knothollow_boss_loot.json` `data/loot/lower_boughs_rare_loot.json` |
| `build_druid_feral.py` | 3 | 22 | `data/talents/druid_feral.json` |
| `build_item_effects.py` | 8 | 16 | `data/items/item_effects.json` |
| `build_shaman_elemental.py` | 7 | 16 | `data/talents/shaman_elemental.json` |
| `build_gilded_canopy_content.py` | 11 | 11 | `data/gathering/node_pools.json` `data/loot/gilded_canopy_cave_boss_loot.json` `data/loot/gilded_canopy_rare_loot.json` |
| `build_upper_boughs_content.py` | 10 | 10 | `data/loot/stormsplit_boss_loot.json` `data/loot/upper_boughs_rare_loot.json` |
| `build_lenswold_content.py` | 10 | 10 | `data/gathering/node_pools.json` `data/loot/lenswold_cave_boss_loot.json` `data/loot/lenswold_rare_loot.json` |
| `build_warrior_protection.py` | 7 | 12 | `data/talents/warrior_protection.json` |
| `build_azshara_caves_content.py` | 9 | 9 | `data/loot/azshara_caves_boss_loot.json` |
| `build_recruit_voice.py` | 7 | 7 | `data/npcs/bonds.json` `data/npcs/recruits.json` |
| `build_zukkash_hive_content.py` | 6 | 6 | `data/loot/zukkash_hive_boss_loot.json` |
| `build_cut_gem_icons.py` | 6 | 6 | `assets/gathering_nodes/gems/cut_balanced_amethyst.png` `assets/gathering_nodes/gems/cut_balanced_deepearth_geode.png` `assets/gathering_nodes/gems/cut_balanced_ebon_spinel.png` `assets/gathering_nodes/gems/cut_balanced_jet.png` `assets/gathering_nodes/gems/cut_balanced_nightshard_onyx.png` `assets/gathering_nodes/gems/cut_balanced_shadowgem.png` ... |
| `build_arathi_voice.py` | 6 | 6 | `data/creatures/quest_drops.json` |
| `build_warlock_destruction.py` | 5 | 6 | `data/talents/warlock_destruction.json` |
| `build_rootwater_isle_content.py` | 5 | 5 | `data/loot/rootwater_isle_rare_loot.json` |
| `build_warrior_arms.py` | 4 | 6 | `data/talents/warrior_arms.json` |
| `build_plaguelands_factions.py` | 2 | 6 | `data/factions/factions.json` |
| `build_rootwater_isle_people.py` | 3 | 4 | `data/factions/factions.json` |
| `build_secrets_pass3.py` | 3 | 3 | `data/npcs/vendors.json` `data/world/secrets.json` |
| `build_paladin_retribution.py` | 2 | 3 | `data/talents/paladin_retribution.json` |
| `build_recruit_bonds.py` | 2 | 2 | `data/npcs/bonds.json` |
| `build_long_party_buffs.py` | 2 | 2 | `data/abilities/paladin.json` `data/abilities/shaman.json` |
| `build_easter_eggs.py` | 2 | 2 | `data/npcs/vendors.json` |
| `build_arathi_content.py` | 2 | 2 | `data/creatures/creatures.json` `data/creatures/encounters.json` |
| `build_white_expanse_secrets.py` | 1 | 1 | `data/world/secrets.json` |
| `build_shattered_reaches_secrets.py` | 1 | 1 | `data/world/secrets.json` |
| `build_shardcut_secrets.py` | 1 | 1 | `data/world/secrets.json` |
| `build_lenswold_secrets.py` | 1 | 1 | `data/world/secrets.json` |
| `build_gilded_canopy_secrets.py` | 1 | 1 | `data/world/secrets.json` |
| `build_crownlands_secrets.py` | 1 | 1 | `data/world/secrets.json` |
| `build_coffer_ring_secrets.py` | 1 | 1 | `data/world/secrets.json` |
| `build_fading_firmament_people.py` | 0 | 2 | `data/npcs/vendors.json` |
| `build_trash_element_icons.py` | 0 | 0 | `assets/icons/vendor_trash/vt_ash_fire.png` `assets/icons/vendor_trash/vt_ash_shadow.png` `assets/icons/vendor_trash/vt_core_air.png` `assets/icons/vendor_trash/vt_core_arcane.png` `assets/icons/vendor_trash/vt_core_earth.png` `assets/icons/vendor_trash/vt_core_fire.png` ... |
| `build_reclamation_npc_art.py` | 0 | 0 | `assets/npcs/furbolg/furbolg_1/down.png` `assets/npcs/furbolg/furbolg_1/left.png` `assets/npcs/furbolg/furbolg_1/right.png` `assets/npcs/furbolg/furbolg_1/up.png` `assets/npcs/furbolg/furbolg_2/down.png` `assets/npcs/furbolg/furbolg_2/left.png` ... |
| `build_hillsbrad_palette.py` | 0 | 0 | `assets/tiles/hillsbrad/materials/hb_forest2.png` `assets/tiles/hillsbrad/materials/hb_grass2.png` `assets/tiles/hillsbrad/materials/hb_grass3.png` `assets/tiles/hillsbrad/materials/hb_meadow2.png` `assets/tiles/hillsbrad/materials/hb_pool_shallow.png` `assets/tiles/hillsbrad/materials/hb_river_shallow.png` |
| `build_collection_art.py` | 0 | 0 | `assets/collection/forms/shade_of_the_drowned_court.png` `assets/collection/forms/spirit_wolf.png` |

## BROKEN (45): crashes or doesn't finish

Timed-out runs marked *inconclusive* are probably fine: they spent the 240 s cap building the world cache.

| Builder | Result | Last error |
|---|---|---|
| `build_abyssal_content.py` | rc=1 | FAILED: subzones disagree with the zone module: ['Fourth Peg', 'Fourth Peg Flat'] |
| `build_aetherians_shelf.py` | rc=1 | subprocess.CalledProcessError: Command '['/usr/local/bin/python3', '/tmp/drift/wt1/tools/build_tabards.py', '--write']' returned non-zero ex |
| `build_anchorfields_content.py` | rc=1 | subzones disagree with the map: ['Tiltside'] |
| `build_artifact_keepers.py` | inconclusive | the scratch copy had to build the world cache first (several minutes) and hit the 240 s cap; re-test with a longer timeout |
| `build_azshara_quests.py` | rc=1 | FAILED (1) - fix the quests, not the check: |
| `build_background_assignments.py` | inconclusive | the scratch copy had to build the world cache first (several minutes) and hit the 240 s cap; re-test with a longer timeout |
| `build_barbarian_ancestry.py` | rc=1 | AssertionError: barbarian_ancestry_unified_rage authors ability_barbarian_ancestral_combat_potency, but 'barbarian_ancestral_combat' is not  |
| `build_barbarian_headhunting.py` | rc=1 | AssertionError: barbarian_headhunting_strong_arm authors ability_barbarian_barbed_spear_damage, but 'barbarian_barbed_spear' is not a Barbar |
| `build_callboard.py` | inconclusive | the scratch copy had to build the world cache first (several minutes) and hit the 240 s cap; re-test with a longer timeout |
| `build_celestial_expanse_content.py` | rc=1 | subzones disagree with the map: ['Tethertown'] |
| `build_class_trainers.py` | killed (time or memory) | wrote 16 trainer NPCs |
| `build_coa_spellbook_tabs.py` | rc=1 | IndexError: list index out of range |
| `build_coa_talent_reference.py` | rc=2 | build_coa_talent_reference.py: error: the following arguments are required: scrape_dir |
| `build_crafted_gear.py` | rc=1 | FAILED (94): |
| `build_dungeon_pulls.py` | inconclusive | the scratch copy had to build the world cache first (several minutes) and hit the 240 s cap; re-test with a longer timeout |
| `build_fading_firmament_content.py` | rc=1 | subzones disagree with the map: ['Forgewatch'] |
| `build_fast_exits.py` | inconclusive | the scratch copy had to build the world cache first (several minutes) and hit the 240 s cap; re-test with a longer timeout |
| `build_feathermoon_sentinels.py` | rc=1 | subprocess.CalledProcessError: Command '['/usr/local/bin/python3', '/tmp/drift/wt2/tools/build_tabards.py', '--write']' returned non-zero ex |
| `build_fishing.py` | inconclusive | the scratch copy had to build the world cache first (several minutes) and hit the 240 s cap; re-test with a longer timeout |
| `build_giver_split.py` | rc=1 |   REFUSING TO WRITE |
| `build_harvest_finds.py` | inconclusive | the scratch copy had to build the world cache first (several minutes) and hit the 240 s cap; re-test with a longer timeout |
| `build_highbough_tribes.py` | rc=1 | subprocess.CalledProcessError: Command '['/usr/local/bin/python3', '/tmp/drift/wt2/tools/build_tabards.py', '--write']' returned non-zero ex |
| `build_master_crafting.py` | rc=1 |     m60_lightbringer_chestguard (Frostforged Lightbringer Chestguard): +4 mp5 is a dribble |
| `build_plaguelands_quests.py` | rc=1 | FAILED: givers with more than 5 quests across the game: {'wpl_pf_chaplain': 8, 'wpl_pf_scout': 7, 'wpln_pf_scout': 7, 'wpln_pf_sister': 8, ' |
| `build_profession_trainers.py` | killed (time or memory) | KeyError: 'runes' |
| `build_quest_text.py` | rc=1 | KeyError: 'quests' |
| `build_rafa_recruit.py` | timed out (240 s) |  |
| `build_ranger_farstrider.py` | rc=1 | AssertionError: ranger_battle_prowess is gone from the ability data |
| `build_recruit_quests.py` | inconclusive | the scratch copy had to build the world cache first (several minutes) and hit the 240 s cap; re-test with a longer timeout |
| `build_runecrafting_trainers.py` | inconclusive | the scratch copy had to build the world cache first (several minutes) and hit the 240 s cap; re-test with a longer timeout |
| `build_sheet3_recruits.py` | rc=1 |   REFUSING TO WRITE while there are problems |
| `build_silverpine_dungeon_quests.py` | rc=1 | KeyError: 'quests' |
| `build_silverpine_npcs.py` | rc=1 | KeyError: 'fenris_keep_scout' |
| `build_specialisation_quests.py` | inconclusive | the scratch copy had to build the world cache first (several minutes) and hit the 240 s cap; re-test with a longer timeout |
| `build_spellbook_tabs_from_refs.py` | rc=1 | overwrites them. |
| `build_stv_voice.py` | rc=1 |   REFUSING TO WRITE while there are problems |
| `build_sunward_crown_content.py` | rc=1 | subzones disagree with the map: ['The Annex'] |
| `build_tabards.py` | rc=1 | unbroken_horn has no quartermaster to sell its tabard |
| `build_tempest_loot.py` | rc=1 | FAILED - fix the pools, not the check: |
| `build_townsfolk.py` | timed out (240 s) |  |
| `build_wailing_content.py` | rc=1 | KeyError: 'Nightmare Ectoplasm' |
| `build_wave_two_recruits.py` | rc=1 | spec already has a recruit: ['Tarek Mansour', 'Fiona Strachan', 'Pavlo Hryn', 'Jun-seo Park', 'Minh Tran', 'Alonso Vega', 'Delroy Beckford', |
| `build_world_chains.py` | inconclusive | the scratch copy had to build the world cache first (several minutes) and hit the 240 s cap; re-test with a longer timeout |
| `build_wotlk_reference.py` | rc=2 | build_wotlk_reference.py: error: the following arguments are required: --repo |
| `build_zone_levels.py` | inconclusive | the scratch copy had to build the world cache first (several minutes) and hit the 240 s cap; re-test with a longer timeout |

## SAFE (73): re-running reproduces the committed data

`build_alchemy_300.py`, `build_anchorfields_people.py`, `build_ascendant_bastions_people.py`, `build_ashenvale_dungeon_quests.py`, `build_ashenvale_openworld_quests.py`, `build_atlas_abilities.py`, `build_aurelion.py`, `build_banter_lines.py`, `build_barbarian.py`, `build_blacksmithing_300.py`, `build_bloodmage.py`, `build_cast_speeds.py`, `build_celestial_expanse_people.py`, `build_chronomancer.py`, `build_coffer_ring_people.py`, `build_collection.py`, `build_cooking_engineering_300.py`, `build_crownlands_people.py`, `build_dawnhaven_people.py`, `build_deadwind.py`, `build_dry_deep_content.py`, `build_dry_deep_quests.py`, `build_felsworn.py`, `build_feralas_towns.py`, `build_gilded_canopy_people.py`, `build_great_settlement.py`, `build_group_lines.py`, `build_guardian.py`, `build_heroic_tricks.py`, `build_knight_of_xoroth.py`, `build_lenswold_people.py`, `build_loot_gap_items.py`, `build_lower_boughs_people.py`, `build_material_sinks.py`, `build_middle_boughs_people.py`, `build_missing_kits.py`, `build_mulgore_creatures.py`, `build_mulgore_people.py`, `build_mulgore_quests.py`, `build_necromancer.py`, `build_new_zone_secrets.py`, `build_ore_wood_ladders.py`, `build_profession_quests.py`, `build_professions_300.py`, `build_pyromancer.py`, `build_quest_recipe_rewards.py`, `build_ranger.py`, `build_reaper.py`, `build_recipe_vendors.py`, `build_relationships.py`, `build_secret_rotation.py`, `build_shardcut_people.py`, `build_shattered_reaches_people.py`, `build_sheet7_recruits.py`, `build_sheet8_recruits.py`, `build_stranglethorn_central_npcs.py`, `build_stranglethorn_npcs.py`, `build_sunward_crown_people.py`, `build_sworn_skills.py`, `build_t1_sets.py`, `build_talrendis_landing.py`, `build_templar.py`, `build_town_services.py`, `build_undead_templates.py`, `build_undercity_npcs.py`, `build_upper_boughs_people.py`, `build_white_expanse_people.py`, `build_winterspring_people.py`, `build_winterspring_secrets.py`, `build_witch_doctor.py`, `build_witch_hunter.py`, `build_woodworking_300.py`, `build_zone_voice.py`
