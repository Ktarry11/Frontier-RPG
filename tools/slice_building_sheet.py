#!/usr/bin/env python3
"""Slice the 6x5 magenta-background BUILDING sheet into 30 transparent PNGs in assets/buildings/.

    python3 tools/slice_building_sheet.py tools/building_sheets/eastern_kingdoms_buildings.png
    python3 tools/slice_building_sheet.py <sheet.png> --preview /tmp/ek_buildings.png

Same magenta key as the icon sheets (tools/slice_icon_sheet.key_magenta: soft alpha ramp plus a despill pass so
dark eaves and timber edges don't come back with a pink fringe). Prompts and the cell order live in
claude/eastern_kingdoms_building_prompts.md - NAMES below is that table, and the two must stay in step.

Two things differ from slice_icon_sheet, both because these are buildings and not inventory icons:

  * no square padding and no fixed output size. An icon is a 96x96 square by contract; a building is a sprite
    placed by its bottom-centre with a declared height in tiles, so it keeps its own aspect.
  * RELATIVE SCALE IS PRESERVED. Every sprite is cropped to its own bounding box but NOT normalised, so a
    cottage stays smaller than a barn exactly as drawn. Normalising per-cell is right for a sheet of unrelated
    objects (a feather and a strongbox) and wrong here, where a cottage drawn at a cottage's size is the
    information. Same reasoning as the potion sheet's PRESERVE_SCALE.

The generated sheets are never on a perfect pixel grid - rows drift - so sprites are found as connected blobs
and assigned to whichever cell holds their centre, rather than cut on arithmetic cell boundaries.
"""
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from slice_icon_sheet import key_magenta  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

#: set name -> (cols, rows, output dir, names in grid order left-to-right then top-to-bottom)
SETS = {}


def _set(key, cols, rows, out, names):
    names = names.split()
    assert len(names) == cols * rows, (key, len(names), cols * rows)
    SETS[key] = (cols, rows, out, names)


#: DESOLACE (claude/desolace_art_prompts.md DS2, Kyle 20 Dec 2026): the graft's plants, the Kodo Graveyard, the clan camps.
_set("desolace_ds2", 6, 5, "assets/tiles/desolace/props", """
    ds_joshua_tall ds_joshua_short ds_joshua_stand ds_creosote ds_desert_holly ds_dead_mesquite
    ds_badland_hoodoo ds_salt_pinnacles ds_desert_gold ds_phacelia ds_joshua_buried ds_badland_boulder
    ds_kodo_skull_giant ds_kodo_ribcage ds_kodo_spine ds_burial_marker ds_horn_ring ds_spirit_cairn
    ds_gelkis_totem ds_gelkis_stones ds_gelkis_drum ds_magram_banner ds_magram_trophies ds_magram_stakes
    ds_unclaimed_tent ds_earthmother_shrine ds_water_trough ds_jars_baskets ds_watch_post ds_desert_spring""")
#: LOST PROPERTY (docs/archive/lost_property_props_prompt.md LP1, Kyle 21 Dec 2026): Earth's things, in one hidden place only
_set("lost_property_lp1", 6, 5, "assets/tiles/lost_property/props", """
    lp_phone_box lp_city_bus lp_taxi lp_traffic_light lp_bus_shelter lp_street_lamp
    lp_bicycle lp_bicycle_heap lp_shopping_trolley lp_pram lp_motor_scooter lp_exercise_bike
    lp_suitcase_wall lp_suitcase_open lp_umbrella_rack lp_umbrella_heap lp_coat_rail lp_shoe_heap
    lp_piano lp_guitar_case lp_rocking_horse lp_teddy_shelf lp_dolls_house lp_gumball
    lp_vending_machine lp_rotary_phone lp_television lp_washing_machine lp_grandfather_clock lp_counter""")

#: DIRE MAUL (docs/dire_maul_art_prompts.md DM2, Kyle 21 Dec 2026): ruined (_r) and whole (_w) pairs
_set("dire_maul_dm2", 6, 5, "assets/tiles/dire_maul/props", """
    dm_column_r dm_column_w dm_lamp_r dm_lamp_w dm_fountain_r dm_fountain_w
    dm_glasshouse_r dm_glasshouse_w dm_planter_r dm_planter_w dm_bench_r dm_bench_w
    dm_pylon_live dm_pylon_dead dm_bookcase dm_reading_desk dm_orrery dm_stopped_clock
    dm_banquet_w dm_banquet_r dm_chair dm_candelabrum dm_harp dm_throne
    dm_ogre_throne dm_ogre_keg dm_ogre_rack dm_ogre_cookpot dm_ogre_barricade dm_tribute_chest""")
#: THE PLAGUELANDS (docs/archive/plaguelands_art_prompts.md sheets 2 and 3, Kyle 16 Nov 2026).
_set("plaguelands_buildings", 6, 6, "assets/buildings", """
    pl_bulwark_gate pl_bulwark_apothecary pl_bulwark_palisade pl_bulwark_barracks pl_bulwark_bat_roost pl_bulwark_wagon_shed
    pf_keep pf_chapel pf_training_yard pf_hall pf_gate pf_stable
    lh_chapel lh_command_tent lh_flight_perch crown_guard_tower cg_palisade_tent lh_field_hospital
    sc_town_house sc_chapel sc_barracks hearthglen_gatehouse mardenholde_tower sc_bell_tower
    tyr_town_hall tyr_abbey tyr_dock_warehouse tyr_harbour_tower sc_courtyard_gate sc_stable
    sm_facade strat_gates scholo_entrance hearthglen_keep_gate scourge_ziggurat scourge_spire""")
_set("plaguelands_props", 6, 6, "assets/tiles/plaguelands/props", """
    pl_cauldron_live pl_cauldron_dead pl_cauldron_platform pl_corpse_sacks pl_meat_wagon pl_runoff_pool
    pl_farmhouse_burned pl_barn_plagued pl_pumpkin_rot pl_windmill_broken pl_fence_broken pl_wheat_stook
    pl_ruin_wall pl_clock_stump pl_ruin_arch pl_stall_burned pl_darrowshire_doll pl_knight_statue
    pl_scourge_banner pl_bone_barricade pl_necro_obelisk pl_ghoul_pit pl_butcher_block pl_skull_pile
    sc_war_tent sc_pyre sc_supply_cart pf_banner pf_field_tent pf_weapon_rack
    pl_plaguewood_tree pl_dead_oak pl_blight_pine ql_lantern_post zm_ruin_block pl_plague_mushrooms""")

#: sheets 4, 6, 7 and 8 (Kyle 16 Nov 2026): the dungeons' furniture, and the Plaguelands' creatures and bosses.
_set("plaguelands_dungeon_props", 6, 6, "assets/tiles/plaguelands/dungeon_props", """
    sm_pew sm_candelabra sm_bookshelf sm_lectern sm_weapon_rack sm_altar
    sm_sarcophagus sm_interrogation_chair sm_training_dummy sm_glass_window sm_saint_statue sm_supply_crates
    scholo_alchemy_table scholo_desk scholo_golem_table scholo_ritual_stone scholo_specimen_jars scholo_iron_cage
    strat_stall_burned strat_fountain strat_ziggurat_brazier strat_rubble strat_grain_cart strat_wall
    hg_throne hg_war_table hg_banner hg_organ hg_choir_stall hg_kennel
    sc_treasure_chest scourge_bone_chest hg_reliquary dg_wall_torch dg_chandelier silver_hand_symbol""")
_set("plaguelands_creatures", 6, 6, "assets/creatures/_src/plaguelands", """
    pl_plague_eruptor pl_flesh_golem pl_gargoyle pl_crypt_fiend pl_death_knight pl_skeletal_warhorse
    pl_plaguebat pl_plaguehound pl_carrion_grub pl_frenzied_ghoul pl_skeletal_mage pl_wailing_spirit
    pl_cult_neophyte pl_cult_plaguebringer pl_necrolyte pl_cauldron_tender pl_dark_caster pl_cult_lieutenant
    pl_diseased_bear pl_plagued_wolf pl_carrion_vulture pl_blighted_stag pl_plague_slime pl_plaguewood_spider
    pl_forsaken_apothecary pl_deathguard ad_crusader ad_priestess pl_darrowshire_ghost zm_troll_warrior
    pl_boss_abomination_farmer pl_boss_lich_magistrate pl_boss_brood_queen pl_boss_bone_colossus pl_rare_plague_rider pl_rare_arch_necromancer""")
_set("plaguelands_scarlet", 6, 6, "assets/creatures/_src/plaguelands", """
    sc_monk sc_zealot sc_adept sc_chaplain sc_myrmidon sc_centurion
    sc_knight sc_inquisitor sc_judicator sc_arcanist sc_war_hound sc_cavalier
    sc_tp_crusader sc_tp_sniper sc_tp_drill_sergeant sc_tp_inquisitor sc_tp_champion sc_tp_cleric
    pf_rory_callahan pf_knight pf_chaplain pf_scout pf_sentry pf_quartermaster
    hg_boss_gatewarden hg_boss_quartermaster hg_boss_pyre_sisters hg_boss_drillmaster hg_boss_high_inquisitor hg_boss_kennelmaster
    hg_boss_arcanist hg_boss_lady_marden hg_boss_crimson_choir hg_boss_volkov hg_boss_victor_hale hg_scarlet_charger""")
_set("plaguelands_dungeon_bosses", 6, 6, "assets/creatures/_src/plaguelands", """
    sm_boss_interrogator sm_boss_bloodmage sm_boss_houndmaster sm_boss_arcanist sm_boss_champion sm_boss_commander
    sm_boss_high_inquisitor scholo_boss_gargoyle scholo_boss_ghost_lady scholo_boss_bone_construct scholo_boss_frost_lich scholo_boss_alchemist
    scholo_boss_librarian scholo_boss_instructor scholo_boss_noble_lady scholo_boss_noble_lord scholo_boss_headmaster scholo_ghost_servant
    strat_boss_ghoul_runt strat_boss_cannon_master strat_boss_archivist strat_boss_grand_crusader strat_boss_dreadlord strat_boss_magistrate
    strat_boss_crypt_lord strat_boss_baroness strat_boss_lich strat_boss_flesh_golem strat_boss_baron strat_deathcharger
    pl_boss_cult_necromancer pl_silver_hand_ghost pl_boss_gate_guardian pl_boss_eye_construct pl_boss_chorus_leader pl_boss_abom_butcher""")

_set("ek_buildings", 6, 5, "assets/buildings", """
    ek_watermill ek_mill_sluice ek_granary ek_millstone_shelter ek_apothecarium ek_plague_vat_platform
    ek_forsaken_field_tent ek_forsaken_watchtower ek_cottage_small ek_cottage_medium ek_townhouse ek_village_inn
    ek_village_chapel ek_smithy_forge ek_stable_block ek_barn ek_trading_post ek_fishery_shed
    ek_boathouse ek_sawmill_shed ek_tannery ek_apiary_shelter ek_border_watchtower ek_gatehouse
    ek_barracks_hall ek_command_tent ek_ruined_gatehouse ek_burnt_cottage ek_syndicate_house ek_wayshrine""")

#: Generic high-elven architecture in the classic crimson and gold. Deliberately NOT Underdark-specific:
#: Kael's Bastion gets its look by hue-shifting these, and Silvermoon/Ghostlands/Eversong reuse the originals.
_set("blood_elf", 6, 5, "assets/buildings", """
    be_house_small be_house_medium be_manor be_townhouse be_inn be_shop
    be_market_stall be_smithy be_alchemist be_sanctum be_spire be_grand_spire
    be_great_hall be_library be_temple be_barracks be_guard_post be_gatehouse
    be_wall_arch be_arcane_well be_portal_frame be_stable be_storehouse be_treasury
    be_observatory be_pavilion be_command_tent be_ruined_house be_ruined_tower be_obelisk""")

#: The giant mushrooms are the Underdark's TREES - cells 1-4 are scattered by the forest pass, so their
#: relative scale against the camp gear and rubble is load-bearing, not cosmetic.
_set("underdark_props", 6, 6, "assets/tiles/underdark/props", """
    ud_shroom_tall_violet ud_shroom_squat_ochre ud_shroom_cluster_blue ud_shroom_canopy ud_shroom_small ud_shelf_fungus
    ud_crystal_violet ud_crystal_cyan ud_lattice_growth ud_crystal_spire ud_geode_open ud_crystal_float
    ud_glow_pool ud_lichen_boulder ud_moss_curtain ud_spore_vent ud_ice_stalagmites ud_frozen_crate
    ud_survey_tripod ud_arcane_brazier ud_field_desk ud_codex_crates ud_specimen_rack ud_codex_banner
    ud_dig_scaffold ud_codex_tent ud_broken_column ud_fallen_arch ud_statue_armless ud_masonry_rubble
    ud_floating_stone ud_rune_stone ud_fungal_shelf ud_fungal_node ud_cocooned_shape ud_stalagmites""")

#: BANDIT / OUTLAW buildings (claude/bandit_building_prompts.md). Kyle, 2026-11-01: "not caveman or
#: archaic or anything" - these are tradesmen and dispossessed gentry who turned, so the sheet is
#: competent human architecture that has been seized and barricaded. Cell 23 is the one deliberately
#: crude building on it.
_set("bandit", 6, 5, "assets/buildings", """
    bd_brigand_hall bd_counting_house bd_captains_quarters bd_barricaded_townhouse bd_seized_chapel bd_strongroom
    bd_seized_watermill bd_powder_store bd_arms_workshop bd_carpenter_shop bd_mason_shed bd_warehouse
    bd_seized_farmhouse bd_commandeered_barn bd_grain_store bd_cart_shed bd_stock_pen bd_well_house
    bd_gate_barricade bd_lookout_tower bd_guard_post bd_palisade_section bd_sentry_leanto bd_winch_house
    bd_dock_house bd_boat_shed bd_hideout_entrance bd_interrogation_house bd_fence_shop bd_burnt_house""")

#: ORC GARRISON buildings (claude/orc_building_prompts.md). The eleven orc buildings already in the
#: library are Valley-of-Trials starter architecture - huts, tents, hide. Kyle: "actual buildings and not
#: just huts and shacks." Cells 28-30 are orc construction with Forsaken tenants, for Hammerfall.
_set("orc", 6, 5, "assets/buildings", """
    orc_war_hall orc_warchief_lodge orc_barracks_longhouse orc_officers_house orc_great_gatehouse orc_stockade_section
    orc_war_forge orc_armoury orc_siege_workshop orc_tannery_hall orc_butchery orc_supply_store
    orc_spirit_lodge orc_totem_court orc_great_totem orc_warbeast_stable orc_kennel_block orc_pyre_platform
    orc_mess_hall orc_brew_house orc_warlock_tower orc_healer_house orc_quartermaster_post orc_smokehouse
    orc_watch_tower orc_guard_post orc_signal_beacon orc_forsaken_apothecary orc_deathguard_post orc_bone_yard_shed""")

#: THE ASPEN WILDERNESS props. Cells 1-10 are the zone's TREES - aspen and lodgepole - so like the
#: Underdark's giant mushrooms they get scattered by the forest pass and their relative scale against the
#: brush and camp gear is load-bearing. Nothing from Earth is on this sheet (Kyle, 2026-10-27: "we dont
#: want anything from our world yet"); the burn and the seam row is the range's own violence instead.
#: SOUTHERN THOUSAND NEEDLES props. Row 4 is the whole Freewind idea in six objects - rope, aspen timber
#: and the gear to span a gap between mesas. Nothing on this sheet is Earth-made; the aspen is the only
#: imported thing on it and it arrived as trees.
_set("southern_needles_props", 6, 6, "assets/tiles/southern_needles/props", """
    sn_rock_spire sn_boulder_red sn_layered_stack sn_split_stone sn_rock_arch sn_toppled_column
    sn_barrel_cactus sn_saguaro sn_thornbush sn_desert_sage sn_dead_shrub sn_grass_tuft
    sn_kodo_skull sn_rib_bones sn_hide_frame sn_driftwood_salt sn_clay_vessel sn_stone_pile
    sn_rope_coil sn_anchor_post sn_plank_stack sn_scaffold sn_pulley_hoist sn_bridge_upright
    sn_hide_tent sn_totem_aspen sn_cook_fire sn_drying_rack sn_water_trough sn_hide_banner
    sn_windsock sn_streamers sn_lookout_platform sn_cairn sn_rope_railing sn_spear_bundle""")

_set("aspen_props", 6, 6, "assets/tiles/aspen/props", """
    asp_aspen_tall asp_aspen_bare asp_aspen_young asp_aspen_clump asp_aspen_fallen asp_aspen_stump
    asp_pine_tall asp_pine_bent asp_pine_krummholz asp_pine_young asp_snag_standing asp_deadfall_pile
    asp_willow_thicket asp_fireweed asp_huckleberry asp_ferns asp_grass_tussock asp_wildflowers
    asp_boulder asp_boulder_lichen asp_boulder_split asp_talus_pile asp_beaver_dam asp_beaver_lodge
    tau_timber_stack tau_hide_tent_small tau_totem_carved tau_drying_rack tau_hitching_post tau_cook_fire
    asp_snag_charred asp_stump_burned asp_trunk_snapped asp_dead_scrub asp_red_drift asp_elk_skull""")

#: TAUREN BUILDINGS, general purpose (Kyle: "keep them general enough to reuse as needed"). Camp Taurajo,
#: Freewind Post and anything tauren later all draw from this one set. Traditional hide-and-pole
#: architecture; Freewind's aspen-timber rebuild is a recolour experiment first, not a second sheet.
_set("tauren", 6, 5, "assets/buildings", """
    tau_tent_small tau_tent_medium tau_tent_large tau_longhouse tau_elder_lodge tau_yurt
    tau_great_lodge tau_spirit_lodge tau_hearth_lodge tau_meeting_shelter tau_bonfire_pavilion tau_trading_post
    tau_smithy tau_tannery tau_carver_shop tau_herb_hut tau_bowyer tau_kiln
    tau_storehouse tau_food_cache tau_kodo_pen tau_stable tau_water_trough tau_watchtower
    tau_gate_arch tau_palisade tau_totem_pole tau_footbridge tau_tent_burned tau_lodge_collapsed""")

#: ENTRANCE ART, sheet 2 (claude/entrance_art_prompts_2.md): the way OUT seen from inside, road
#: gates by region, and entrances for the newer zones' dungeons. The ent_ prefix is what lets a
#: sprite stand over a portal tile (world/portal_art.py).
_set("entrances_2", 6, 4, "assets/tiles/cave_entrances", """
    ent_exit_cave_daylight ent_exit_stone_stairs ent_exit_mine_adit ent_exit_ice_tunnel ent_exit_crystal ent_exit_flooded_stairs
    ent_exit_ship_hatch ent_exit_gangplank ent_gate_kodo_tusks ent_gate_lychgate ent_gate_tollgate ent_gate_standing_stones
    ent_gate_sand_pylons ent_gate_rope_bridge ent_gate_snow_logs ent_gate_basalt_storm ent_gate_goblin_port ent_gate_crystal_arch
    ent_ogre_mound ent_kobold_dig ent_shipwreck_hull ent_dwarven_vault ent_salt_sinkhole ent_sunken_belltower""")

#: ENTRANCE ART, sheet 3 (claude/entrance_art_prompts_3_4.md): town gates, boat landings, and
#: six more road gates. Row 4 was ASKED for side-on and came back facing the camera, so those
#: six are filed as plain front-facing gates; the side-on piece is still missing.
_set("entrances_3", 6, 4, "assets/tiles/cave_entrances", """
    ent_town_tauren_totems ent_town_nightelf_bridge ent_town_forsaken_gate ent_town_troll_gate ent_town_wheel_arch ent_town_highelf_gate
    ent_town_headframe_gate ent_town_charred_gate ent_town_whalerib_gate ent_town_pirate_gate ent_gate_wall_breach ent_gate_pass_cairns
    ent_dock_pier ent_dock_troll ent_dock_goblin ent_dock_forsaken ent_dock_nightelf ent_dock_slipway
    ent_gate_logs ent_gate_stone_pillars ent_gate_tusk_banners ent_gate_sandstone ent_gate_bamboo ent_gate_snowpine""")

#: Sheet 4: the way OUT by dungeon flavour, and doors that lead deeper. Kyle generated it twice
#: and kept both ("i downloaded both"), so the second take is the same list with _b - a second
#: look for each, which matters where one dungeon has several exits.
_set("entrances_4a", 6, 4, "assets/tiles/cave_entrances", """
    ent_exit_crypt_stairs ent_exit_spider_web ent_exit_troll_temple ent_exit_lava_fissure ent_exit_ogre_hall ent_exit_kobold_tunnel
    ent_exit_dwarven_vault ent_exit_keep_gate ent_exit_tower_door ent_exit_root_hollow ent_exit_sewer_grate ent_exit_salt_shaft
    ent_exit_bramble ent_exit_wreck_hull ent_exit_bell_window ent_exit_slot_canyon ent_exit_fern_cavern ent_exit_coral_arch
    ent_door_ship_cabin ent_door_ship_hatch_down ent_door_stairs_down ent_door_bronze_pipe ent_door_ice_steps ent_door_crystal_rift""")
_set("entrances_4b", 6, 4, "assets/tiles/cave_entrances", """
    ent_exit_crypt_stairs_b ent_exit_spider_web_b ent_exit_troll_temple_b ent_exit_lava_fissure_b ent_exit_ogre_hall_b ent_exit_kobold_tunnel_b ent_exit_dwarven_vault_b ent_exit_keep_gate_b ent_exit_tower_door_b ent_exit_root_hollow_b ent_exit_sewer_grate_b ent_exit_salt_shaft_b ent_exit_bramble_b ent_exit_wreck_hull_b ent_exit_bell_window_b ent_exit_slot_canyon_b ent_exit_fern_cavern_b ent_exit_coral_arch_b ent_door_ship_cabin_b ent_door_ship_hatch_down_b ent_door_stairs_down_b ent_door_bronze_pipe_b ent_door_ice_steps_b ent_door_crystal_rift_b""")

#: DARK IRON buildings (assets/buildings/_src/tempest_dark_iron_buildings_sheet_30.png). Drawn for
#: Tempest Isle and first used for Onyxhollow, the Dark Iron town under the Abyssal Sands (Kyle, 13
#: Nov 2026: "We have all the art"). Rows: the works, the heavy plant, the town and its ruins, forge
#: gear, street furniture.
#: ORC TOWN buildings, sheet 2 (claude/orc_building_prompts_2.md). Sheet 1 was a garrison: nobody lived
#: anywhere, the inn/bank/auction/flight master had no orc building, and the watch tower stood in every
#: town 26 times. Homes, services, and second versions of the most used pieces.
_set("orc_town", 6, 5, "assets/buildings", """
    orc_inn orc_bank orc_auction_hall orc_wyvern_roost orc_general_store orc_market_stalls
    orc_training_hall orc_hunters_lodge orc_shadow_den orc_earth_lodge orc_herbalist_house orc_engineer_shop
    orc_house_large orc_house_medium orc_house_small orc_townhouse orc_house_row orc_crafter_house
    orc_house_small_b orc_house_medium_b orc_town_well orc_covered_market orc_fighting_pit orc_elder_house
    orc_stone_watch_tower orc_wall_tower orc_town_gate orc_granary orc_trading_post orc_storehouse""")

#: the sea's ways through, sheet SE1 (docs/sea_entrance_art_prompt.md, 14 Dec 2026: "Same with sea zone, we need this")
_set("sea_ent1", 6, 4, "assets/tiles/cave_entrances", """
    ent_sea_dive_platform ent_sea_anchor_line ent_sea_lagoon_mouth ent_sea_reef_gap ent_sea_drop_off ent_sea_canopy_arch
    ent_sea_kelp_tunnel ent_sea_bell_post ent_sea_kelp_hall_door ent_sea_holdfast_way ent_sea_holdfast_arch ent_sea_cliff_foot
    ent_sea_ledge_crack ent_sea_coral_window ent_sea_brine_crevice ent_sea_brine_gate ent_sea_pillar_corals ent_sea_lantern_coral
    ent_sea_dimming_gate ent_sea_glow_ring ent_sea_vigil_marker ent_sea_trench_edge ent_sea_lastglow_gate ent_sea_deep_arch""")

#: SIDE-ON ROAD GATES (claude/side_gate_prompts.md): single gateposts, A and B of each style. A road
#: leaving east or west gets one post either side of it (world/exit_frames.py), because an image model
#: draws a whole gate face-on whatever it is asked.
_set("side_gateposts", 6, 4, "assets/tiles/cave_entrances", """
    ent_side_standing_stones_a ent_side_standing_stones_b ent_side_wall_breach_a ent_side_wall_breach_b ent_side_lychgate_a ent_side_lychgate_b
    ent_side_moonlit_a ent_side_moonlit_b ent_side_kodo_tusks_a ent_side_kodo_tusks_b ent_side_goblin_port_a ent_side_goblin_port_b
    ent_side_whalerib_a ent_side_whalerib_b ent_side_sand_pylons_a ent_side_sand_pylons_b ent_side_tollgate_a ent_side_tollgate_b
    ent_side_stone_pillars_a ent_side_stone_pillars_b ent_side_charred_a ent_side_charred_b ent_side_bamboo_a ent_side_logs_a""")

#: CAELORA'S GATES AND DOORS (docs/archive/caelora_gate_art_prompts.md, sheet CG1, Kyle 22 Nov 2026): road gates, side posts,
#: the five Caelora towns' gates, skiff landings, and cave doors in and out.
_set("caelora_gates", 6, 6, "assets/tiles/cave_entrances", """
    ent_gate_ae_marble_arch ent_gate_ae_marble_arch_b ent_gate_ae_crystal_pylons ent_gate_ascendancy ent_gate_firmament ent_gate_kharad
    ent_side_ae_marble_a ent_side_ae_marble_b ent_side_ascendancy_a ent_side_ascendancy_b ent_side_firmament_a ent_side_firmament_b
    ent_town_halcyon_gate ent_town_keelstone_gate ent_town_dawnspear_gate ent_town_lastlight_gate ent_town_lenswatch_gate ent_town_ae_ceremonial_gate
    ent_dock_ae_landing ent_dock_ae_gangway ent_dock_ascendancy ent_dock_firmament ent_dock_kharad ent_dock_ae_skiff_platform
    ent_door_kharad_vault ent_door_ae_stair_down ent_door_foundry ent_door_engine_hatch ent_door_forge_flue ent_door_wellstone
    ent_exit_kharad_stair ent_exit_ae_stair_up ent_exit_foundry ent_exit_engine_hatch ent_exit_forge_flue ent_exit_wellstone""")

#: MULGORE'S WAR CAMP (claude/mulgore_warcamp_art_prompts.md, sheet MW1, 30 Nov 2026): Eclipsed Taurajo's
#: delegation tents, its wall and gates, the five allies' kit, the dead and the Sunreach portal. Buildings and props
#: go to assets/buildings/; the two ent_ road gates go to the gate art (see _dest).
_set("mulgore_warcamp", 6, 4, "assets/buildings", """
    mw_liquidator_tent mw_pale_flame_tent mw_wakened_tent mw_argent_tent mw_emerald_tent mw_braves_war_tent
    ent_gate_mulgore_eclipse ent_gate_mulgore_waystone mw_palisade_platform mw_palisade_tower mw_palisade_breach mw_log_barricade
    mw_siege_engine_frame mw_engineer_bench mw_rift_instruments mw_sandbag_wall mw_argent_altar mw_letter_bedroll
    mw_shrouded_bier mw_mourning_totem mw_eclipse_brazier mw_risen_pyre mw_sunreach_portal_unlit mw_sunreach_portal_lit""")

#: THE UNMAPPED OUTPOST'S DECOR (claude/unmapped_curios_art_prompts.md sheet UM4, Kyle 13 Dec 2026): curios bought with
#: Charted Fragments. world/unmapped/curios.py sells each one once its picture is here.
_set("town_um4", 6, 2, "assets/props/town", """
    um_decor_gate_glass_lamp um_decor_floating_stones um_decor_torn_map_table um_decor_compass_stone um_decor_stitched_banner um_decor_door_in_nothing
    um_decor_seam_shard um_decor_mile_marker um_decor_kettle_chimney um_decor_lost_lights um_decor_upside_tree um_decor_two_sky_window""")

#: sheets full of violet and pink close to the key colour: sliced with the tight key (see slice_sheet)
TIGHT = {"town_trees1", "town_water1", "town_rl2", "um_seams", "raid_gz1", "raid_gzp1", "raid_sc1", "raid_sc2", "raid_scp1",
         "raid_uf1", "raid_uf2", "raid_ufp1"}

#: PLACEABLE TREES AND WATER (Kyle's own sheets, 13 Dec 2026: "I'd also like some outdoor tree options that players
#: can place", "And some pre-built water placements. These ones (trees and water) can be larger"). world/town/catalog.py
#: NATURE_EXTRA says how big each one stands.
_set("town_trees1", 4, 3, "assets/props/town", """
    tn_glass_willow tn_golden_oak tn_crimson_elder tn_azure_crystal_oak
    tn_blue_willow tn_lilac_storm_tree tn_crimson_maple tn_violet_rune_oak
    tn_olive_oak tn_silverleaf_pine tn_lantern_maple tn_plum_willow""")
_set("town_water1", 4, 3, "assets/props/town", """
    tw_crystal_lily_pond tw_waterfall_pond tw_gate_glass_spring tw_stepped_falls
    tw_willow_dock_pond tw_blossom_island_pond tw_reed_marsh tw_cliff_falls
    tw_hot_spring tw_frozen_pond tw_twilight_bridge_pond tw_starfall_pool""")

#: MORE OUTPOST DECOR (sheet UM5, Kyle's own extra sheet, 13 Dec 2026: "I took the liberty to add more curios")
_set("town_um5", 6, 2, "assets/props/town", """
    um_decor_armillary um_decor_broken_ring um_decor_hooded_statue um_decor_violet_hourglass um_decor_bound_shard um_decor_night_globe
    um_decor_telescope um_decor_caged_glass um_decor_glass_strongbox um_decor_wellspring um_decor_glass_bonsai um_decor_hanging_lantern""")

#: FESTIVAL PRIZES AND DECOR (claude/achievement_mounts_festival_prizes_prompts.md sheet FP1, Kyle 12 Dec 2026: "give me
#: art for 1 and 2"): gold, silver and bronze for each festival game, a monument for five wins, and festival decor.
#: world/town/prizes.py says what earns each one.
_set("town_fp1", 6, 4, "assets/props/town", """
    fp_footrace_gold fp_footrace_silver fp_footrace_bronze fp_footrace_monument fp_blossom_arch fp_mask_stand
    fp_archery_gold fp_archery_silver fp_archery_bronze fp_archery_monument fp_bonfire_ring fp_crown_stand
    fp_cooking_gold fp_cooking_silver fp_cooking_bronze fp_cooking_monument fp_feast_table fp_harvest_display
    fp_lantern_gold fp_lantern_silver fp_lantern_bronze fp_lantern_monument fp_champion_statue fp_firework_rack""")

#: TOWN INTERIORS (claude/town_interiors_art_prompts.md, Kyle 12 Dec 2026: "Bigger building bigger space. Free build
#: for our homes"): six furniture sheets IP1 to IP6, and the two wall kits IW1 and IW2 (back wall x3, side wall top,
#: front wall top, doorway per style row; the floors IF1 are seamless and go through tools/slice_town_roads.py if1)
_set("town_ip1", 6, 5, "assets/props/interiors", """
    ip_bed_single ip_bed_double ip_bed_canopy ip_bed_bunk ip_bed_fur ip_hammock
    ip_table_round ip_table_dining ip_table_kitchen ip_chair ip_armchair ip_settee
    ip_stool ip_bench ip_wardrobe ip_drawers ip_chest ip_nightstand
    ip_fireplace ip_cook_hearth ip_dresser ip_washstand ip_bathtub ip_desk
    ip_bookcase ip_pantry ip_rug_round ip_rug_long ip_plant ip_candelabra""")
_set("town_ip2", 6, 5, "assets/props/interiors", """
    ip_bar_left ip_bar_mid ip_bar_right ip_back_bar ip_keg_rack ip_tap
    ip_tavern_table ip_bar_stool ip_trestle ip_booth ip_card_table ip_dice_barrel
    ip_great_hearth ip_bard_stage ip_lute_stand ip_notice_board ip_lantern_post ip_coat_rack
    ip_inn_desk ip_guest_bed ip_guest_wash ip_trunk ip_stairs_up ip_stairs_down
    ip_barrel_stack ip_crates_sacks ip_boar_head ip_antlers ip_chandelier ip_spittoon""")
_set("town_ip3", 6, 5, "assets/props/interiors", """
    ip_shop_counter ip_display_case ip_goods_shelf ip_goods_barrel ip_grain_sacks ip_spice_table
    ip_weapon_rack ip_armour_stand ip_shield_wall ip_tailor_dummy ip_cloth_bolts ip_sewing_table
    ip_potion_shelf ip_herb_rack ip_apothecary ip_book_stall ip_map_table ip_mail_wall
    ip_teller ip_vault_door ip_strongbox ip_gold_table ip_ledger ip_deposit_chest
    ip_feed_trough ip_saddle_stand ip_barber_chair ip_cot ip_healer_cabinet ip_school_desk""")
_set("town_ip4", 6, 5, "assets/props/interiors", """
    ip_forge ip_anvil ip_grindstone ip_alchemy_table ip_cauldron ip_herb_press
    ip_loom ip_spinning_wheel ip_tanning_frame ip_leather_bench ip_carpenter_bench ip_lathe
    ip_engineer_bench ip_contraption ip_jeweller_bench ip_gem_display ip_enchant_table ip_enchant_crystal
    ip_rune_altar ip_rune_stones ip_cook_range ip_butcher_block ip_smoke_rack ip_fishing_gear
    ip_skinning_table ip_pelt_rack ip_ore_cart ip_smelter ip_woodpile ip_potting_bench""")
_set("town_ip5", 6, 5, "assets/props/interiors", """
    ip_dragon_skull ip_weapon_mount ip_armour_display ip_trophy_cabinet ip_pelt_rug ip_mounted_fish
    ip_bank_chest ip_wardrobe_grand ip_arrow_barrel ip_jar_shelf ip_crates ip_chest_small
    ip_reading_nook ip_rocking_chair ip_footstool ip_tea_table ip_chess_table ip_music_box
    ip_sconce_stand ip_hanging_plant ip_vase ip_crystal_lamp ip_brazier ip_window_box
    ip_painting ip_statue ip_globe ip_tapestry ip_shard_case ip_pet_basket""")
_set("town_ip6", 6, 5, "assets/props/interiors", " ".join(
    f"ip_{s}_{p}" for s in ("adobe", "stilted", "frost", "orcish", "elven")
    for p in ("bed", "table", "chair", "wardrobe", "hearth", "rug")))
_set("town_iw1", 6, 6, "assets/tiles/frontier_town/interiors", " ".join(
    f"wall_{s}_{p}" for s in ("timber", "stone", "adobe", "stilted", "frost", "orcish")
    for p in ("back", "window", "beam", "side", "front", "door")))
_set("town_iw2", 6, 6, "assets/tiles/frontier_town/interiors", " ".join(
    f"wall_{s}_{p}" for s in ("elven", "unmapped", "tavern", "hall", "shop", "shrine")
    for p in ("back", "window", "beam", "side", "front", "door")))


def _md_names(doc, sheet_key):
    """A prompt doc's slice table for one sheet, row by row (the doc and the slicer can't drift)."""
    text = (ROOT / doc).read_text(encoding="utf-8")
    i = text.index(f"## SHEET {sheet_key}:")
    j = text.index("### Slice order", i)
    out = []
    for line in text[j:].splitlines()[3:]:
        if not line.startswith("|") or line.startswith(("|---", "| row")):
            if out:
                break
            continue
        out += [c.strip() for c in line.strip("|").split("|")[1:]]
    return " ".join(out)


#: MULGORE'S QUILLBOAR GROUND (docs/mulgore_art_prompts.md MG3 to MG7, Kyle 30 Nov 2026): 20 props a sheet, 5x4.
for _k in ("MG3", "MG4", "MG5", "MG6", "MG7"):
    _set(f"mulgore_{_k.lower()}", 5, 4, "assets/tiles/mulgore/props", _md_names("docs/mulgore_art_prompts.md", _k))
_set("mulgore_mg8", 3, 3, "assets/tiles/mulgore/landmarks", _md_names("docs/mulgore_art_prompts.md", "MG8"))

#: FELWOOD (claude/felwood_art_prompts.md, sheets 1 and 2). The creatures cut to a staging folder and are
#: filed into assets/creatures/ by tools/file_felwood_art.py; the buildings and props likewise, split
#: between assets/buildings/ and assets/tiles/felwood/props/.
_set("felwood_creatures", 6, 6, "assets/creatures/_src/felwood", """
    fw_deadwood_warrior fw_deadwood_watcher fw_deadwood_pathfinder fw_deadwood_shaman fw_deadwood_gardener fw_deadwood_alpha
    fw_satyr_rogue fw_satyr_trickster fw_satyr_shadowstalker fw_satyr_felsworn fw_satyr_hellcaller fw_satyr_lord
    fw_felguard fw_infernal fw_imp fw_felhound fw_doomguard fw_eredar_warlock
    fw_council_acolyte fw_council_summoner fw_council_warlock fw_bound_voidwalker fw_hound_handler fw_council_high_warlock
    fw_fel_bear fw_blighted_wolf fw_toxic_ooze fw_warpwood_treant fw_entropic_horror fw_jadefire_stag
    fw_boss_hold_warden fw_boss_twin_warlocks fw_boss_corrupted_ancient fw_boss_doom_lord fw_boss_master_summoner fw_boss_demon_lord""")

_set("felwood", 6, 6, "assets/tiles/felwood/_src", """
    fw_moonwell_shrine fw_sentinel_hall fw_druid_treehouse fw_inn fw_hippogryph_roost fw_supply_house
    fw_timbermaw_lodge fw_timbermaw_totem fw_purified_moonwell fw_sentinel_tower fw_stake_barricade fw_sentinel_tent
    fw_jaedenar_gatehouse fw_taken_hall fw_summoning_dais fw_cult_tent fw_fel_obelisk fw_shard_cage
    fw_corrupted_tree fw_dead_ironwood fw_fel_crystals fw_fel_pool fw_fel_mushrooms fw_corrupted_log
    fw_infernal_crater fw_fel_brazier fw_demon_portal fw_deadwood_hut fw_deadwood_totem fw_demon_bones
    fw_ashenvale_tree fw_half_cleansed_tree fw_highborne_column fw_fallen_statue fw_highborne_arch fw_moonflowers""")

#: STONETALON (docs/archive/stonetalon_art_prompts.md sheets 2 and 3, Kyle 15 Nov 2026). Both cut straight to the props
#: folder; the two buildings (the bunkhouse and the lookout tower) are copied on to assets/buildings by
#: tools/file_stonetalon_art.py.
_set("stonetalon_creatures", 6, 6, "assets/creatures/_src/stonetalon", """
    st_grim_warrior st_grim_shaman st_grim_hunter st_grim_brute st_grim_mystic st_grim_elder
    st_venture_logger st_venture_sawyer st_venture_demolitionist st_venture_foreman st_venture_rigger st_venture_shredder
    st_windshear_harpy st_windshear_witch st_cougar st_bull_elk st_bald_eagle st_black_bear
    st_ash_elemental st_pumice_golem st_steam_elemental st_basalt_elemental st_bark_beetle st_redwood_ancient
    st_beetle_mother st_sap_ooze st_canopy_owl st_sky_serpent st_risen_tauren st_risen_stalker
    st_boss_rigboss_gazzle st_boss_heartrot_queen st_boss_ambermaw st_boss_old_talonwing st_boss_topper_kezzik st_boss_the_eldest""")

_set("stonetalon_trees", 4, 4, "assets/tiles/stonetalon/props", """
    st_redwood_giant st_redwood_twin st_redwood_young st_redwood_ring
    st_sequoia_great st_sequoia_mature st_sequoia_scarred st_sequoia_young
    st_log_redwood st_sequoia_rootplate st_giant_snag st_logged_stump
    st_redwood_hollow st_nurse_log st_redwood_burl st_canopy_overlay""")

_set("stonetalon", 6, 6, "assets/tiles/stonetalon/props", """
    st_log_deck st_saw_rig st_steam_winch st_venture_bunkhouse st_shredder_wreck st_sawdust_burner
    st_log_sled st_sawdust_pile st_venture_sign st_powder_kegs st_venture_tower st_climbing_rig
    st_fumarole st_steam_vents st_obsidian_boulder st_lava_tube_mouth st_pumice_pile st_cinder_cone
    st_grim_war_totem st_grim_tent st_grim_drum st_grim_palisade st_grim_stone_circle st_grim_hide_rack
    st_harpy_nest st_wind_spire st_wind_arch st_mine_entrance st_ore_cart st_scout_camp
    st_rim_thorn_fence st_burial_platform st_rim_cairn st_ferns_big st_sorrel_patch st_moss_boulder""")

_set("dark_iron", 6, 5, "assets/buildings", """
    di_smeltery di_great_hall di_gatehouse di_barracks di_watchtower di_wall_section
    di_blast_furnace di_boiler_works di_mine_head di_crane_warehouse di_smithy di_vault
    di_inn di_shop di_shrine di_ruined_hall di_ruined_tower di_ruined_gate
    di_forge_anvil di_bellows di_crucible di_ore_cart di_steam_pipes di_slag_heap
    di_brazier di_crane_hook di_cage di_rune_obelisk di_dwarf_statue di_rubble""")

#: DARK IRON DWARVES (assets/creatures/_src/tempest_dark_iron_dwarves_sheet_30.png). People, not
#: buildings, but the same magenta sheet and the same need to keep relative scale. Cut to a staging
#: folder; tools/slice_dark_iron_dwarves.py files each one as an Onyxhollow NPC or a creature.
#: Rows: the guard, the trades, the casters, the castouts, the lords.
_set("dark_iron_dwarves", 6, 5, "assets/creatures/_src/dark_iron_dwarves", """
    did_guard_axe did_guard_spear did_crossbow did_captain did_cleaver did_sapper
    did_smith did_stoker did_miner did_engineer did_cooper did_scholar
    did_pyromancer did_censer did_runesmith did_shadowcaller did_geomancer did_alchemist
    did_chained did_ragged did_iron_mask did_crawler did_ash_cultist did_molten_brute
    did_thane did_warlord did_dark_seer did_gilded_engineer did_flame_lord did_elder""")

#: THE EASTERN KINGDOMS MIDDLE (Kyle, 8 Dec 2026, tools/icon_sheets/ek_middle_creatures.png): the Wetlands' Dragonmaw
#: and the red dragonflight, the bayou's beasts, the Burning Steppes' Blackrock orcs and black dragonflight, and the
#: Badlands' titan keeper and petrified wanderer. Creature sprites, cut straight into place.
_set("ek_middle_creatures", 6, 5, "assets/creatures", """
    dm_grunt dm_bonecrusher dm_chain_handler dm_shaman dm_whelp_rider dm_warlord
    red_drake_loose red_dragon_maddened red_whelp_feral red_dragonspawn red_broodguard_drake red_dragon_matriarch
    bayou_alligator bayou_bull_gator swamp_cottonmouth swamp_mosquito_swarm swamp_snapping_turtle bog_heron_stalker
    br_grunt br_warlock br_outrunner br_worg_rider br_warcaller br_overlord
    black_whelp black_drake black_dragonspawn black_flamecaller titan_stone_keeper petrified_wanderer""")

#: Kyle's market sheets, 15 Nov 2026 (docs/archive/market_town_art_prompts.md). The Forsaken had three buildings and the
#: goblin ports fourteen; the props are the mailboxes by every inn and the market dressing.
_set("forsaken_town", 6, 5, "assets/buildings", """
    forsaken_inn forsaken_bank forsaken_auction_house forsaken_post_office forsaken_apothecary forsaken_general_store
    forsaken_blacksmith forsaken_tailor forsaken_mage_tower forsaken_shadow_chapel forsaken_bat_roost forsaken_barracks
    forsaken_house_large forsaken_house_medium_b forsaken_house_small_b forsaken_townhouse forsaken_house_row forsaken_crafter_house
    forsaken_mausoleum forsaken_crypt_entrance forsaken_well forsaken_cauldron_yard forsaken_gallows_square forsaken_town_hall_b
    forsaken_granary forsaken_storehouse forsaken_windmill forsaken_watch_tower forsaken_town_gate forsaken_stable""")

_set("goblin_town", 6, 5, "assets/buildings", """
    gob_auction_house gob_bank gob_post_office gob_inn gob_emporium gob_counting_house_b
    gob_engineering_workshop gob_alchemy_lab gob_shipwright gob_tavern_shack gob_fish_market gob_zeppelin_tower
    gob_house_large gob_house_medium gob_house_small gob_stacked_houses gob_houseboat gob_boarding_house
    gob_warehouse_b gob_cargo_crane gob_dock_office gob_lighthouse gob_customs_house gob_barracks
    gob_racing_garage gob_salvage_yard gob_shredder_hangar gob_water_tower gob_fireworks_shop gob_town_gate""")

#: AZSHARA (docs/archive/azshara_art_prompts.md sheets 2 to 6, Kyle 17 Nov 2026). The Landing's and the Hold's sheets go
#: whole to assets/buildings (tl_ and tm_); sheet 6 goes whole to the Azshara creature folder and its 24 set pieces
#: (the fr_ and vz_ props, not the bosses or the elite guard) are moved on by hand to assets/tiles/dungeon_props.
_set("azshara_props", 6, 6, "assets/tiles/azshara/props", """
    az_autumn_tree az_gold_tree az_birch_trio az_autumn_log az_crimson_bush az_lichen_boulder
    az_broken_spire az_toppled_column az_moon_arch az_noble_statue az_ruin_wall az_dry_fountain
    az_drowned_spire az_barnacle_statue az_coral_arch az_drowned_obelisk az_coral_cluster az_giant_clam
    az_dig_scaffold az_relic_crate az_containment_pylon az_dig_cart az_survey_stakes az_covered_find
    az_arcane_crystal az_leyline_node az_crystal_tree az_scale_pile az_mana_tower az_glow_shrooms
    az_satyr_totem az_fel_bonfire az_cursed_tree az_wreck_prow az_naga_banner az_tide_altar""")
_set("talrendis", 6, 6, "assets/buildings", """
    tl_command_hall tl_inn tl_gatehouse tl_wind_rider_roost tl_quartermaster tl_dock
    tl_orc_barracks tl_orc_forge tl_war_tent tl_lumber_stack tl_stone_crane tl_log_watchtower
    tl_magister_pavilion tl_research_tent tl_ward_pylon tl_field_spire tl_scribes_canopy tl_mana_cell_rack
    tl_sorting_shed tl_relic_cage tl_rail_cart tl_stone_sledge tl_column_pile tl_vault_crate
    tl_split_wall tl_notice_board tl_shared_fire tl_sparring_ring tl_mess_table tl_signpost
    tl_orc_longboat tl_elf_skiff tl_dig_entrance tl_survey_tower tl_sandbags tl_cairn""")
_set("timbermaw_hold", 6, 6, "assets/buildings", """
    tm_elders_great_lodge tm_inn tm_long_hall tm_cliff_lodge tm_round_den tm_carvers_hall
    tm_cliff_terrace tm_stair_ramp tm_rope_bridge tm_cave_lodge tm_lookout tm_totem_gate
    tm_hive_tree tm_skep_row tm_honey_store tm_honey_press tm_candle_stand tm_smoke_pot
    tm_great_totem tm_ancestor_shrine tm_sacred_spring tm_bonfire_pit tm_paw_stone tm_drum_circle
    tm_smithy tm_tannery tm_market_stall tm_woodpile tm_herb_rack tm_supply_cache
    tm_deep_gate tm_gate_guard_post tm_warning_totem tm_rockfall tm_fel_crack tm_war_banner""")
_set("azshara_creatures", 6, 6, "assets/creatures/_src/azshara", """
    az_naga_siren az_naga_tidehunter az_naga_sea_witch az_naga_royal_guard az_naga_brute az_serpent_hatchling
    az_ghost_noble az_ghost_arcanist az_ghost_guard az_ghost_handmaiden az_ghost_hound az_ghost_tormented
    az_satyr_cursed az_satyr_sorcerer az_satyr_houndmaster az_felhound az_eredar_warlock az_doomguard_sentinel
    az_blue_drake az_blue_dragonspawn az_blue_whelp az_mana_wyrm_leader az_arcane_construct az_ley_beast
    az_rot_furbolg az_rot_shaman az_rot_beast az_spore_cloud az_root_horror az_rot_tender
    az_timber_wolf az_thunder_lizard az_shore_crab az_cliff_hippogryph az_autumn_treant az_russet_boar""")
_set("azshara_dungeons", 6, 6, "assets/creatures/_src/azshara", """
    fr_burial_niche fr_fel_mushrooms fr_rotten_beam fr_crystal_vein fr_corrupt_totem fr_ooze_pool
    fr_ritual_circle fr_root_wall fr_fungus_gate fr_root_cage fr_spore_vent fr_root_throne
    vz_drowned_colonnade vz_flooded_stair vz_coral_throne vz_fallen_chandelier vz_naga_shrine vz_drowned_shelf
    vz_vault_door vz_artifact_pedestal vz_water_mirror vz_treasure_pile vz_ancient_well vz_queens_throne
    fr_boss_mossjaw fr_boss_sporeheart fr_boss_kazthul fr_boss_thornblight fr_boss_xavras fr_elite_guard
    vz_boss_ssiriss vz_boss_vashjren vz_boss_chamberlain vz_boss_elaria vz_boss_revenant vz_boss_echo_queen""")
#: DEADWIND PASS (docs/archive/deadwind_art_prompts.md sheets 2-5, 7 and 8, Kyle 18 Nov 2026). Sheet 7's 24 set pieces (the fz_
#: props, not the bosses) move on to assets/tiles/dungeon_props when the Exclusion Zone is built.
_set("deadwind_props", 6, 6, "assets/tiles/deadwind/props", """
    dw_dead_tree dw_tumour_tree dw_dead_birches dw_fungus_log dw_thornbush dw_seep_boulder
    dw_gravestone dw_graves dw_crypt dw_iron_fence dw_open_grave dw_rotted_angel
    dw_ogre_hut dw_skull_totem dw_ogre_cookpot dw_ogre_palisade dw_ogre_banner dw_bone_heap
    dw_wagon_wreck dw_horse_skeleton dw_rotted_signpost dw_stable_ruin dw_iron_lamp dw_black_well
    dw_crow_perch dw_web_mass dw_web_cocoon dw_egg_sacs dw_bone_nest dw_split_tree
    dw_quarantine_stake dw_warning_cairn dw_pyre_unlit dw_pyre_burned dw_sample_crate dw_rope_barrier""")
_set("deadwind_anomalies", 6, 6, "assets/tiles/deadwind/props", """
    dw_stopped_rockslide dw_stopped_crow dw_stopped_waterfall dw_stopped_fire dw_aged_tree dw_frozen_leaves
    dw_echo_wagon dw_time_doorway dw_false_reflection dw_sundial dw_echo_fence dw_echo_cottage
    dw_seep_pool dw_slag_crystals dw_fume_vent dw_ember_ash dw_dissolved_deer dw_ooze_cauldron
    dw_tumour_growth dw_eye_mushrooms dw_flesh_pods dw_flesh_mass dw_teeth_flower dw_hand_roots
    dw_rift_crack dw_floating_rock dw_glass_spire dw_broken_stones dw_bone_rock dw_air_tear
    dw_carcass_heap dw_many_ribs dw_fused_ogre_tree dw_ogre_cocoon dw_glow_crater dw_shed_skin""")
_set("deadwind_outpost", 6, 6, "assets/buildings", """
    dw_inn dw_infirmary dw_command_house dw_laboratory dw_bat_roost dw_gatehouse
    dw_barracks dw_quartermaster dw_sealed_store dw_watchtower dw_smithy dw_canvas_tent
    dw_wash_trough dw_scrub_station dw_mask_rack dw_salt_barrel dw_burn_bin dw_sample_coffer
    dw_great_pyre dw_body_cart dw_stretchers dw_body_sacks dw_ossuary dw_exam_table
    dw_vial_rack dw_copper_still dw_map_table dw_names_board dw_quarantine_fence dw_fence_gate
    dw_mess_table dw_lean_to dw_supply_stack dw_water_tank dw_signpost dw_candle_shrine""")
_set("deadwind_creatures", 6, 6, "assets/creatures/_src/deadwind", """
    dw_tumour_wolf dw_three_age_wolf dw_many_eyed_crow dw_pustule_boar dw_fused_bat dw_cage_deer
    dw_ogre_brute dw_two_faced_ogre dw_sore_shaman dw_twice_ogre dw_chained_mauler dw_leaking_ogre
    dw_echo dw_aged_walker dw_shard_wraith dw_many_moments dw_flicker_hound dw_stopped_soldier
    dw_spectral_servant dw_spectral_stablehand dw_violet_armour dw_book_flock dw_arcane_anomaly dw_dancing_ghost
    dw_slag_crawler dw_bloated_walker dw_fused_abomination dw_bone_ooze dw_many_arms dw_seep_wyrm
    dw_widow dw_widow_hatchlings dw_broodmother dw_cave_burrower dw_cave_leech dw_mud_horror""")
_set("deadwind_dungeon", 6, 6, "assets/creatures/_src/deadwind", """
    fz_down_stair fz_barricade fz_dead_kit fz_crystal_pillar fz_collapsed_support fz_rune_stone
    fz_slag_pool fz_fume_vent fz_slag_cluster fz_ooze_fall fz_carcass_heap fz_hanging_cage
    fz_flesh_pillar fz_flesh_sac fz_eye_cluster fz_rib_arch fz_open_pod fz_bone_altar
    fz_stopped_blast fz_glass_shard fz_floating_ring fz_air_tear fz_heart_mass fz_wound_pit
    fz_boss_gristlemaw fz_boss_stopped_man fz_boss_vexis fz_boss_glow_eater fz_boss_archivist fz_boss_wound_heart
    dw_boss_silk_mother dw_boss_drowned_thing dw_rare_three_heads dw_rare_wagon_driver dw_rare_moggrak dw_rare_crow_king""")
_set("deadwind_landmarks", 3, 3, "assets/buildings", """
    dw_ferris_wheel dw_dark_tower dw_stopped_avalanche
    dw_broken_bridge dw_ogre_gate dw_great_crypt
    dw_elder_tree dw_containment_spire dw_tunnel_mouth""")

#: THE FALLEN BLUFF, the Thunder Bluff raid (docs/archive/mulgore_raid_boss_prompt.md, Kyle 18 Nov 2026). Sliced 19 Nov, kept
#: in _src until the raid is built. Sheet C v2's fourth cell is the phase 4 Kyle sent back ("less like a giant
#: armored Cairne"), so it's cut and discarded; phase 4 is its own image.
_set("mulgore_raid_a", 4, 2, "assets/creatures/_src/mulgore", """
    fb_boss_lift_warden fb_boss_mother_of_hooks fb_boss_totem_of_mouths fb_boss_butcher_of_the_bluff
    fb_boss_huntress_who_rises fb_boss_tanner fb_boss_hungering_pack fb_risen_brave""")
_set("mulgore_raid_b", 3, 2, "assets/creatures/_src/mulgore", """
    fb_boss_vision_drinker fb_boss_ancestor_engine fb_boss_pain_shaman
    fb_boss_rootflesh_elder fb_boss_choir_of_elders fb_boss_mourning_mother""")
_set("mulgore_raid_c_v2", 2, 2, "assets/creatures/_src/mulgore", """
    fb_boss_cairne_chained fb_boss_cairne_splitting
    fb_boss_cairne_two_of_him _discard_cairne_p4_v2""")
_set("mulgore_raid_c_phase4", 1, 1, "assets/creatures/_src/mulgore", """
    fb_boss_cairne_unmade""")

#: MOONGLADE (docs/archive/moonglade_art_prompts.md sheets 2 and 3, Kyle 18 Nov 2026): the glade's nature, and Nighthaven's and
#: the Wakened's buildings.
_set("moonglade_nature", 6, 6, "assets/tiles/moonglade/props", """
    mg_ancient_oak mg_violet_tree mg_willow mg_silver_birch mg_pine mg_twisted_tree
    mg_sapling mg_blossom_tree mg_berry_bush mg_fern mg_flower_hedge mg_mossy_log
    mg_star_flowers mg_lupins mg_glow_mushroom_ring mg_silver_mushrooms mg_moon_lilies mg_nightbloom
    mg_reed_bed mg_lily_cluster mg_shore_boulders mg_stepping_stones mg_cascade mg_sunken_stone
    mg_moonstone mg_moonstone_ring mg_cup_boulder mg_moon_crystals mg_elven_pillar mg_rock_outcrop
    mg_gold_flowers mg_dream_motes mg_bramble mg_antlers mg_owl_stump mg_white_rabbits""")
_set("moonglade_town", 6, 6, "assets/buildings", """
    mg_elf_house mg_elf_cottage mg_circle_house mg_elf_inn mg_druid_treehouse mg_moon_lantern
    mg_tauren_lodge mg_tauren_tent mg_tauren_totem mg_tauren_cookfire mg_hide_rack mg_tauren_memorial
    mg_herb_stall mg_alchemy_table mg_hide_frame mg_pier mg_market_stall mg_stable_pen
    mg_longhouse mg_cabin mg_infirmary mg_memory_wall mg_garden_beds mg_wash_house
    mg_bench_shelter mg_footbridge mg_woodpile mg_rain_barrel mg_dream_cot mg_meeting_house
    mg_circle_banner mg_wakened_banner mg_moonwell mg_druid_altar mg_thorn_barrier mg_warden_post""")
_set("moonglade_landmarks", 3, 3, "assets/buildings", """
    mg_shrine_of_remulos mg_great_moonwell mg_flight_roost
    mg_barrow_door mg_dreaming_arch mg_island
    mg_circle_hall mg_wakened_longhouse mg_falls""")

#: THE BANKS AND AUCTION HOUSES (docs/archive/bank_auction_art_prompts.md, Kyle 17 Nov 2026): one grand bank (MerchantTusk's
#: tusk-coin sign) and one grand auction house (the gavel and scales) in each of six styles.
_set("bank_auction", 4, 3, "assets/buildings", """
    bank_orc ah_orc bank_forsaken ah_forsaken
    bank_tauren ah_tauren bank_blood_elf ah_blood_elf
    bank_goblin ah_goblin bank_human ah_human""")
_set("market_props", 6, 5, "assets/tiles/market/props", """
    mailbox_orc mailbox_orc_b mailbox_troll mailbox_forsaken mailbox_forsaken_b mailbox_tauren
    mailbox_tauren_b mailbox_goblin mail_tube_goblin parcel_cart mail_sacks notice_board
    podium_orc podium_goblin auction_block_forsaken trading_rock_tauren goods_table price_board
    crate_stack barrel_group ore_bar_pile cloth_rack herb_rack hide_frame
    strongbox merchant_scales counting_machine coin_chest auction_gong market_stall_small""")


#: SMOKE DRAWN OVER A MAGENTA KEY COMES BACK PURPLE. A generator asked for a lodge with a smoke hole
#: draws the plume semi-transparent, and whatever is behind it - the key - bleeds through. Keying then
#: gives a correctly-shaped wisp in the wrong colour, which is invisible against dark ground and obvious
#: against snow or pale grass.
#:
#: This cannot be a blanket despill: tauren decoration is full of legitimate violet beadwork and the
#: Aspen set has fireweed, which really is magenta. So it is opt-in per sprite and confined to the top
#: fraction of that sprite, where a plume lives and hanging beads do not.
#: {sprite: fraction of height treated, measured from the top}
DESPILL_TOP = {"tau_great_lodge": 0.22, "di_smeltery": 0.30, "di_boiler_works": 0.30,
               "di_steam_pipes": 0.30, "fw_infernal_crater": 0.45,
               "gob_alchemy_lab": 0.25, "forsaken_apothecary": 0.25, "gob_auction_house": 0.12}


def _despill_plume(cut, frac):
    """Neutralise magenta-cast pixels in the top `frac` of a sprite, keeping luminance and alpha."""
    out = cut.copy()
    h = out.shape[0]
    band = out[:max(1, int(h * frac))]
    rgb = band[..., :3]
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    # Any strong colour cast on a SEMI-TRANSPARENT pixel in this band, not just magenta. Over-subtracting
    # the key leaves a green edge exactly where it removed a magenta one, so testing only for magenta
    # trades a purple wisp for a green one. Smoke is achromatic; the opaque roof ring below it is not
    # touched, which is what the alpha test protects.
    chroma = rgb.max(axis=-1) - rgb.min(axis=-1)
    a = band[..., 3]
    # Two cases, and it needs both. Restricting to semi-transparent pixels alone leaves the opaque magenta
    # smudge where the plume meets the smoke hole; testing only for magenta leaves the green edge the key
    # over-subtracted. Magenta is safe to treat at ANY alpha here because the structure underneath is brown
    # and orange - warm colours have b well BELOW g, so the roof ring never matches.
    magenta = (r - g > 22) & (b - g > 22) & (a > 8)
    cast = (chroma > 22) & (a > 8) & (a < 205)
    bad = magenta | cast
    if bad.any():
        lum = (0.299 * r + 0.587 * g + 0.114 * b)[bad]
        for ch in range(3):
            rgb[..., ch][bad] = lum
    return out


#: THE SAME SPILL AT THE FOOT. Kyle's Desolace props (DS2) were drawn standing on a soft ground smudge, and the
#: key bled pink into that smudge's semi-transparent edge: a pink halo under every bone and stake in game. The
#: fix is _despill_plume's, applied to the bottom fraction instead of the top. Opt-in per sprite for the same
#: reason: ds_phacelia's flowers really are purple, so it isn't on this list. {sprite: fraction from the foot}
DESPILL_BASE = {n: 0.4 for n in (
    "ds_burial_marker", "ds_creosote", "ds_dead_mesquite", "ds_desert_gold", "ds_desert_spring",
    "ds_earthmother_shrine", "ds_gelkis_drum", "ds_gelkis_stones", "ds_gelkis_totem", "ds_horn_ring",
    "ds_jars_baskets", "ds_joshua_buried", "ds_joshua_short", "ds_joshua_stand", "ds_joshua_tall",
    "ds_kodo_ribcage", "ds_kodo_skull_giant", "ds_kodo_spine", "ds_magram_banner", "ds_magram_stakes",
    "ds_magram_trophies", "ds_salt_pinnacles", "ds_spirit_cairn", "ds_unclaimed_tent", "ds_watch_post",
    "ds_water_trough", "ds_badland_boulder", "ds_badland_hoodoo")}
#: bone, salt, stone and the plants have no real purple anywhere in them, so the whole sprite is treated
DESPILL_BASE.update({n: 1.0 for n in (
    "ds_kodo_ribcage", "ds_kodo_skull_giant", "ds_kodo_spine", "ds_salt_pinnacles", "ds_horn_ring",
    "ds_spirit_cairn", "ds_joshua_buried", "ds_joshua_short", "ds_joshua_stand", "ds_joshua_tall",
    "ds_creosote", "ds_dead_mesquite", "ds_badland_boulder", "ds_badland_hoodoo", "ds_water_trough")})


def _despill_base(cut, frac):
    """_despill_plume on the bottom `frac` of a sprite, then a gentler pass for the weak pink the smudge keeps
    (red over green with blue up near green: pink, where the bone and wood browns have blue well under green)."""
    out = _despill_plume(cut[::-1].copy(), frac)[::-1].copy()
    h = out.shape[0]
    band = out[int(h * (1 - frac)):]
    rgb = band[..., :3]
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    a = band[..., 3]
    pinkish = (r - g > 10) & (b - g > 0) & (a > 8)          # b over g: pink, not red cloth (b level with g)
    if pinkish.any():
        lum = (0.299 * r + 0.587 * g + 0.114 * b)[pinkish]
        for ch in range(3):
            rgb[..., ch][pinkish] = lum
    return out


def _settles(name):
    """Entrance art that is a MASS - a cave mouth, a mound, a hull, a stair cut out of its wall -
    rather than something standing on posts. Kyle, 12 Nov, of the kobold dig on a riverbank and
    a ship's stair on a deck: "try to blend these better". A mass cut out with a hard edge reads
    as a sticker; a gate on two posts does not, and softening it would only eat the posts."""
    if not name.startswith("ent_"):
        return False
    return not name.startswith(("ent_gate_", "ent_town_", "ent_dock_"))


def _settle_into_ground(cut):
    """Fade a sprite's silhouette edge to nothing, a little at the top and a lot at the foot.

    The foot is where a prop meets the ground it was not painted on, so that is where the hard
    cut-out line shows; the top is sky-side and only needs the stair-step taken off. The fade is
    by distance from the silhouette's own edge, so holes in the art (the gap in a railing) fade
    too and nothing is blurred - colour is untouched, only alpha.
    """
    from scipy import ndimage
    out = cut.copy()
    a = out[..., 3]
    h = a.shape[0]
    dist = ndimage.distance_transform_edt(a > 40)
    width = 3.0 + 13.0 * (np.arange(h) / max(1, h - 1)) ** 1.5         # px: 3 at the top, 16 at the foot
    out[..., 3] = a * np.clip(dist / width[:, None], 0.0, 1.0) ** 0.8
    return out


#: A blob this big ANCHORS a cell - it is the building body. Buildings are far larger than icons, so the icon
#: slicer's 60px floor would let keying dirt anchor a cell on its own.
MIN_BLOB = 1500
#: ...but a detached chimney, banner, lantern, weathervane or wheel paddle is far SMALLER than that and must
#: still be merged into its building, so anything above plain keying noise is kept as long as its cell already
#: has an anchor. Found by testing: a 20x22 chimney left 10px clear of its roof is 440px and was being
#: silently dropped, which cost the sprite its whole top.
MIN_PART = 60


#: SOFT SPRITES: cloud, mist, foam and spray drawn half see-through over the magenta. The key above measures distance
#: from pure #FF00FF, so a cloud that came out pinkish-white reads as solid and keeps its pink (the sky's cloud bank and
#: wisp, 19 Nov 2026). These are re-keyed on the assumption that the thing itself is neutral (white, grey, foam): any
#: magenta left in a pixel is background showing through, and comes out as transparency instead of colour.
SOFT = {"sk_cloud_bank", "sk_cloud_wisp", "sk_mist_fountain", "sk_float_falls", "sk_edge_falls", "sk_cascade",
        "sk_sky_lilies", "sk_broken_channel", "sk_tree_crown", "vy_talon_arch", "kh_first_temple", "ae_great_forge",
        "sk_wellspring", "vy_thunder_peak", "kh_ancestor_vault", "kh_chained_stone", "sk_lighthouse",
        "sk_observatory_ruin", "ae_city_falls", "ae_aqueduct", "ae_cooling_tower", "sk_cloud_elemental",
        "sk_gust_sprite", "sk_gale_elemental", "sk_fading_wisp", "wt_branch_falls", "wt_cloud_way", "gs_heart_palace",
        "wt_gust_elemental", "gs_waterfall_shrine", "wt_storm_wisp", "wt_spore_swarm"}
#: Light beams to cut away: name -> (fraction of the width from the left, fraction of the height from the top).
DROP_BEAM = {"sk_lighthouse": (0.38, 0.19)}
#: Drawn as squares filling their cells (no magenta round them), so two neighbours touch and weld into one blob: cut
#: these on their cell's arithmetic bounds instead (SK3's two waterfalls).
CELL_CUT = {"sk_edge_falls", "sk_cascade"}
#: Mixed sheets: an `ent_` road gate cut from a buildings sheet still belongs with the other gate art, where
#: world/exit_frames.py looks for it (Mulgore's war-camp sheet MW1 carries two, 30 Nov 2026).
GATE_DIR = "assets/tiles/cave_entrances"
MIXED_GATE_SETS = {"mulgore_warcamp"}


#: Sheets whose props came with a ground shadow tinted violet by the magenta key (MW1, 30 Nov 2026). The shadow is
#: taken off the bottom quarter of each sprite; the props whose purple is meant (cloth, smoke) are left alone.
GROUND_SHADOW_FIX = {"mulgore_warcamp": {"mw_emerald_tent", "mw_risen_pyre", "mw_eclipse_brazier"}}


def _strip_violet_shadow(which, out_dir):
    keep = GROUND_SHADOW_FIX[which]
    for name in SETS[which][3]:
        if name in keep:
            continue
        path = _dest(which, out_dir, name)
        im = Image.open(path).convert("RGBA")
        a = np.asarray(im).astype(np.int32)
        hsv = np.asarray(im.convert("RGB").convert("HSV")).astype(np.int32)
        hue = hsv[..., 0] * 360 // 255
        sat = hsv[..., 1]
        rows = np.arange(a.shape[0])[:, None] >= int(a.shape[0] * 0.75)
        violet = rows & (a[..., 3] > 0) & (hue >= 265) & (hue <= 335) & (sat > 60)
        if violet.any():
            a[violet, 3] = 0
            Image.fromarray(a.astype(np.uint8), "RGBA").save(path)


def _violet_unspill(path):
    """The key's despill turns a violet glow next to the magenta green (MG8's chasm lip, 30 Nov 2026): put it back."""
    a = np.asarray(Image.open(path).convert("RGBA")).astype(np.int32)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    m = (al > 0) & (g > r + 15) & (g > b + 5)
    gm = g[m]
    a[m, 0], a[m, 1], a[m, 2] = np.clip(gm * 0.9, 0, 255), np.clip(gm * 0.45, 0, 255), np.clip(gm * 1.1, 0, 255)
    Image.fromarray(a.astype(np.uint8), "RGBA").save(path)


def _split_waystones():
    """MW1's waystone gate faces the camera, and every road it stands on runs east-west (world/exit_frames.SIDE). Its
    two stones are separate, so each is cut out as a side post: A the west stone, B the east one, with whatever comes
    loose at the cut (the rope's middle, its skulls) dropped."""
    from scipy import ndimage
    d = ROOT / GATE_DIR
    a = np.asarray(Image.open(d / "ent_gate_mulgore_waystone.png").convert("RGBA")).copy()
    cols = (a[..., 3] > 24).sum(0)
    w = a.shape[1]
    gap = [x for x in range(w // 3, 2 * w // 3) if cols[x] <= 12]       # the rope alone, between the stones
    for name, (x0, x1) in (("a", (0, min(gap) - 1)), ("b", (max(gap) + 1, w - 1))):
        p = a[:, x0:x1 + 1].copy()
        lab, n = ndimage.label(p[..., 3] > 24)
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        p[lab != 1 + int(np.argmax(sizes))] = 0
        ys, xs = np.where(p[..., 3] > 24)
        Image.fromarray(p[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA").save(
            d / f"ent_side_mulgore_waystone_{name}.png")


def _dest(which, out_dir, name):
    if which in MIXED_GATE_SETS and name.startswith("ent_"):
        d = ROOT / GATE_DIR
        d.mkdir(parents=True, exist_ok=True)
        return d / f"{name}.png"
    return out_dir / f"{name}.png"


def _soft_key(rgb, alpha):
    """Neutral-subject un-mix: alpha from how much magenta is left in the pixel, colour with the magenta taken out."""
    spill = np.clip(np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1], 0, 255)
    a = np.clip(1.0 - spill / 255.0, 0.0, 1.0)
    a = np.where(a < 0.08, 0.0, a)
    a = np.minimum(a, alpha / 255.0) if alpha is not None else a
    mag = np.array([255.0, 0.0, 255.0])
    safe = np.maximum(a, 1e-3)[..., None]
    clean = np.clip((rgb - (1.0 - a[..., None]) * mag) / safe, 0, 255)
    # the generator's anti-aliasing leaves a green rim against magenta; a neutral subject has no green cast
    soft_edge = a < 0.98
    clean[..., 1] = np.where(soft_edge, np.minimum(clean[..., 1], np.maximum(clean[..., 0], clean[..., 2])),
                             clean[..., 1])
    return np.dstack([np.where(a[..., None] > 0, clean, 0.0), a * 255.0])


#: sheets drawn so tightly that even two pixels of dilation welds one row's base to the next row's finial (FB1's
#: banners, 12 Dec 2026): label them as drawn, and let loose tassels rejoin by cell instead
DILATE = {"town_fb1": 0, "town_iw1": 0, "town_iw2": 0}


def _unmix_shadows(rgb, rgba):
    """With the tight key, a contact shadow or a wisp of smoke painted over the magenta stays as a magenta smear.
    Near the background, a pixel whose red and blue match and sit above its green is grey mixed with magenta: keep the
    grey and make the magenta share see-through (a shadow comes out dark and half clear, smoke comes out grey)."""
    from scipy import ndimage
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mag = np.minimum(r, b) - g
    lo = np.minimum(r, b)
    # a shadow over the key has almost no green; light smoke over it is pale. A purple cloth or a violet glow is
    # neither, and keeps its colour.
    hued = (mag > 12) & (((np.abs(r - b) < 45) & (g < 0.25 * lo)) | ((np.abs(r - b) < 30) & (lo > 150)))
    near = ndimage.binary_dilation(rgba[..., 3] < 10, iterations=80)
    m = hued & near
    out = rgba.copy()
    a = np.clip(1.0 - mag / 255.0, 0.0, 1.0)
    out[..., 0] = np.where(m, g, out[..., 0])
    out[..., 1] = np.where(m, g, out[..., 1])
    out[..., 2] = np.where(m, g, out[..., 2])
    out[..., 3] = np.where(m, a * 255.0 * (mag < 200), out[..., 3])
    return out


def slice_sheet(which, sheet_path, out_dir=None, preview=None):
    COLS, ROWS, default_out, NAMES = SETS[which]
    from scipy import ndimage
    out_dir = Path(out_dir) if out_dir else ROOT / default_out
    out_dir.mkdir(parents=True, exist_ok=True)

    im = Image.open(sheet_path).convert("RGB")
    W, H = im.size
    # the Unmapped's violet glass sits close to the key colour: a tight ramp keeps it solid and violet
    tight = which.startswith("town_um") or which in TIGHT
    rgba = key_magenta(np.asarray(im).astype(np.float64), *((35.0, 40.0) if tight else ()))
    if tight:
        rgba = _unmix_shadows(np.asarray(im).astype(np.float64), rgba)
    cw, ch = W / COLS, H / ROWS

    solid = rgba[..., 3] > 24
    solid[:4, :] = solid[-4:, :] = False          # a sheet edge that is not quite magenta is not a building
    solid[:, :4] = solid[:, -4:] = False
    # Dilation bridges a detached chimney or banner back onto its building. Too much of it welds NEIGHBOURING
    # buildings together instead: a tall sprite overflows its cell, touches the one in the next row, the merged
    # blob's centre lands in one cell and the other comes up empty. Found with the blood elf sheet, where the
    # grand spire (449px in a 250px row) swallowed the shop above it. Two is enough to catch a loose chimney
    # and not enough to cross the gap between two drawn buildings.
    grow = DILATE.get(which, 2)
    labels, n = ndimage.label(ndimage.binary_dilation(solid, iterations=grow) if grow else solid)

    cells, parts = {}, {}
    for lab in range(1, n + 1):
        m = (labels == lab) & solid
        area = m.sum()
        if area < MIN_PART:
            continue
        ys, xs = np.where(m)
        key = (int(ys.mean() // ch), int(xs.mean() // cw))
        (cells if area >= MIN_BLOB else parts).setdefault(key, []).append(m)

    problems, written = [], []
    for idx, name in enumerate(NAMES):
        r, c = divmod(idx, COLS)
        if name in CELL_CUT:
            y0, y1 = int(r * ch) + 2, int((r + 1) * ch) - 2
            x0, x1 = int(c * cw) + 2, int((c + 1) * cw) - 2
            raw = np.asarray(im).astype(np.float64)[y0:y1, x0:x1]
            cut = _soft_key(raw, rgba[y0:y1, x0:x1, 3]) if name in SOFT else rgba[y0:y1, x0:x1].copy()
            ys, xs = np.where(cut[..., 3] > 24)
            cut = cut[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
            img = Image.fromarray(cut.astype(np.uint8), "RGBA")
            img.save(_dest(which, out_dir, name))
            written.append((name, img.size))
            continue
        blobs = cells.get((r, c))
        if not blobs:
            problems.append(f"{name}: no building found in cell r{r} c{c}")
            continue
        # A building is one object, but chimneys, banners and wheel paddles can key as their own blobs, so
        # everything whose centre lands in the cell is merged rather than taking only the largest.
        mask = np.logical_or.reduce(blobs + parts.get((r, c), []))
        ys, xs = np.where(mask)
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        cut = rgba[y0:y1, x0:x1].copy()
        if name in SOFT:
            cut = _soft_key(np.asarray(im).astype(np.float64)[y0:y1, x0:x1], cut[..., 3])
        if name in DROP_BEAM:
            # a light beam drawn fading into the magenta can't be keyed clean (it comes out pink and green): drop it,
            # the game draws the lamp's light itself
            fx, fy = DROP_BEAM[name]
            cut[: int(cut.shape[0] * fy), : int(cut.shape[1] * fx), 3] = 0
        cut[..., 3] *= mask[y0:y1, x0:x1]         # drop a neighbour bleeding into this bounding box
        if name in DESPILL_TOP:
            cut = _despill_plume(cut, DESPILL_TOP[name])
        if name in DESPILL_BASE:
            cut = _despill_base(cut, DESPILL_BASE[name])
        if _settles(name):
            cut = _settle_into_ground(cut)
        img = Image.fromarray(cut.astype(np.uint8), "RGBA")
        img.save(_dest(which, out_dir, name))
        written.append((name, img.size))
        n_extra = len(blobs) - 1 + len(parts.get((r, c), []))
        if n_extra:
            problems.append(f"{name}: {n_extra} detached part(s) merged in (chimney/banner?) - eyeball it")

    for (name, size) in written:
        print(f"  {name:28} {size[0]:4}x{size[1]:<4}")
    print(f"\n{len(written)}/{len(NAMES)} sliced -> {out_dir}")
    if written:
        tall = max(written, key=lambda w: w[1][1])
        short = min(written, key=lambda w: w[1][1])
        print(f"relative scale kept: tallest {tall[0]} {tall[1][1]}px, shortest {short[0]} {short[1][1]}px")
    for p in problems:
        print(f"  !! {p}")

    if preview:
        _preview(written, out_dir, preview)
    if which in GROUND_SHADOW_FIX:
        _strip_violet_shadow(which, out_dir)
    if which == "mulgore_warcamp":
        _split_waystones()
    if which == "mulgore_mg8":
        _violet_unspill(out_dir / "mu_chasm_lip.png")
    return written, problems


def _preview(written, out_dir, path):
    """One contact sheet of everything that was cut, on a mid grey so alpha fringing shows up."""
    cols = 6
    cells = [Image.open(out_dir / f"{n}.png") for (n, _) in written]
    cw = max(c.width for c in cells) + 16
    rh = max(c.height for c in cells) + 16
    rows = (len(cells) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * cw, rows * rh), (110, 110, 115, 255))
    for i, c in enumerate(cells):
        r, k = divmod(i, cols)
        sheet.alpha_composite(c, (k * cw + (cw - c.width) // 2, r * rh + (rh - c.height) - 8))
    sheet.convert("RGB").save(path)
    print(f"preview -> {path}")


#: FERALAS (docs/archive/feralas_art_prompts.md sheets 2 to 7 and 9, Kyle 19 Nov 2026). Sheet 9 came twice; the first is used
#: (tools/building_sheets/feralas_hive_props.png, the other kept as _alt).
_set("feralas_nature", 6, 6, "assets/tiles/feralas/props", """
    fe_giant_tree fe_giant_tree_hollow fe_vine_giant fe_root_bridge_tree fe_moss_curtain_tree fe_fallen_giant
    fe_coast_redwood fe_sitka_spruce fe_red_cedar fe_bigleaf_maple fe_swordferns fe_nurse_log
    fe_tree_fern fe_bigleaf_bush fe_vine_tangle fe_giant_mushrooms fe_moss_boulder fe_flower_shrub
    fe_reeds fe_river_boulders fe_small_falls fe_driftwood fe_sea_stack fe_tide_pool
    fe_granite_outcrop fe_highland_flowers fe_dead_snag fe_hippogryph_nest fe_fern_rocks fe_shelf_stump
    fe_dig_mound fe_resin_tree fe_dark_sand_drift fe_dream_flowers fe_dream_sapling fe_elk_skull""")
_set("feralas_mojache", 6, 6, "assets/buildings", """
    moj_inn moj_chief_lodge moj_tent_lodge moj_tent_medium moj_tent_small moj_lean_to
    moj_windrider_roost moj_trader_stall moj_forge moj_leather_frame moj_herbalist_tent moj_trainer_shelter
    moj_great_totem moj_totem_pair moj_memorial_pole moj_spirit_fire moj_drum_circle moj_kodo_pen
    moj_bedrolls moj_cookfire moj_packs moj_travois moj_water_skins moj_baskets
    moj_palisade moj_palisade_corner moj_gate moj_watchtower moj_stakes moj_trophy_rack
    moj_mailbox moj_well moj_firewood moj_hide_frame moj_lantern_pole moj_wind_chimes""")
_set("feralas_feathermoon", 6, 6, "assets/buildings", """
    fm_great_hall fm_sentinel_tower fm_wall fm_wall_tower fm_gate fm_barracks
    fm_inn fm_hippogryph_roost fm_moonwell fm_armoury fm_bowyer fm_quartermaster
    fm_pier fm_pier_end fm_small_boat fm_crossing_boat fm_cargo fm_boathouse
    fm_moon_lantern fm_tree_house fm_moon_garden fm_huntress_statue fm_owl_pillar fm_archery_range
    fm_glaive_rack fm_bow_rack fm_nightsaber_stable fm_field_tent fm_silver_brazier fm_banner
    fm_mailbox fm_bench fm_well fm_vine_arch fm_tree_lookout fm_arrow_supplies""")
_set("feralas_camps", 6, 6, "assets/tiles/feralas/props", """
    fe_ogre_hut fe_ogre_tent fe_ogre_bonfire fe_ogre_spit fe_ogre_skull_totem fe_ogre_gate
    fe_gnoll_hut fe_gnoll_tent fe_gnoll_totem fe_bone_pile fe_gnoll_snare fe_gnoll_lookout
    fe_naga_shrine fe_naga_tent fe_clam_basin fe_coral_totem fe_dug_relics fe_coral_brazier
    fe_highborne_arch fe_fallen_column fe_ivy_column fe_statue_head fe_broken_stair fe_ruin_window
    fe_cabin fe_small_cabin fe_rail_fence fe_woodpile fe_garden_bed fe_smokehouse
    fe_hive_mound fe_resin_spire fe_egg_cluster fe_trench_edge fe_sinking_tree fe_shed_husk""")
_set("feralas_landmarks", 3, 3, "assets/buildings", """
    fe_twin_colossal fe_dire_maul_gate fe_writhing_deep_mouth
    fe_dream_bough fe_aspen_pass fe_feathermoon_landing
    fe_rage_scar_mouth fe_dread_tower fe_isildien_dome""")
_set("feralas_creatures", 6, 6, "assets/creatures/_src/feralas", """
    fe_gordunni_brute fe_gordunni_mage fe_gordunni_shaman fe_gordunni_warlord fe_gordunni_mauler fe_gordunni_lord
    fe_woodpaw_reaver fe_woodpaw_trapper fe_woodpaw_mystic fe_woodpaw_alpha fe_woodpaw_brute fe_hyena
    fe_naga_raider fe_naga_digger fe_naga_priestess fe_coast_hydra fe_makrura fe_naga_guardian
    fe_forest_giant fe_sea_giant fe_chimaera fe_chimaera_matriarch fe_skystalker fe_windwing
    fe_rage_scar_yeti fe_rage_scar_matriarch fe_longtooth_wolf fe_ironfur_bear fe_feralas_stalker fe_roosevelt_elk
    fe_silithid_tunneler fe_silithid_warrior fe_silithid_swarmer fe_silithid_ravager fe_resin_spitter fe_boss_deep_mother""")
_set("feralas_hive_props", 6, 6, "assets/tiles/feralas/writhing_deep_props", """
    wd_wall_root wd_root_curtain wd_dirt_heap wd_dug_boulder wd_trickle_stone wd_collapsed_burrow
    wd_resin_pillar wd_resin_column wd_egg_cluster wd_glow_egg wd_cocoon wd_chitin_pile
    wd_resin_mound wd_larva_basin wd_bone_heap wd_web_strands wd_resin_node wd_broken_resin_wall
    wd_egg_throne wd_spire_ring wd_old_carapace wd_gold_pool wd_cracked_eggs wd_chitin_totem
    wd_tunnel_support wd_sand_drift wd_blue_mushrooms wd_violet_mushrooms wd_buried_block wd_scored_boulder
    wd_tunnel_mouth wd_sealed_passage wd_fungus_sand_mound wd_digging_limb wd_black_basin wd_fungus_bones""")

#: THE ASCENDANT BASTIONS (docs/archive/bastions_art_prompts.md, Kyle's sheets AB1 to AB5, 21 Nov 2026). AB1 is the citadel and
#: its two gates laid out free on the sheet, so it's cut as 3x2 and the empty cells are named _none.
_set("bastions_ab1", 3, 2, "assets/buildings", """
    _none ab_citadel _none
    ab_foundry_gate _none ab_spire_gate""")
_set("bastions_ab2", 6, 3, "assets/creatures/_src/bastions", """
    ab_intake_warden ab_slag_colossus ab_pourmaster_ilka ab_pourmaster_dov ab_prototype_nine ab_foundry_master
    ab_gantry_chief ab_coreless ab_gravity_wright ab_warheart ab_drillmaster ab_lance_commander
    ab_storm_choir ab_high_inquisitor ab_archivist_censor ab_aegis_engine ab_warmarshal ab_exarch""")
_set("bastions_ab3", 6, 6, "assets/tiles/sky/props", """
    ab_crucible ab_casting_mould ab_conveyor ab_assembly_cradle ab_limb_rack ab_quench_tank
    ab_furnace ab_ore_cart ab_crane ab_workbench ab_ship_ribs ab_test_core
    ab_gantry_pillar ab_chain_coil ab_slag_heap ab_crystal_lathe ab_rivet_bin ab_broken_construct
    ab_war_table ab_lance_rack ab_standard ab_officer_chair ab_armour_rack ab_training_dummy
    ab_interrogation_chair ab_scroll_brazier ab_cage ab_lectern ab_plate_shelves ab_vault_door
    ab_storm_pillar ab_shield_dome ab_sky_window ab_knight_statue ab_banquet_table ab_command_seat""")
#: AB5: row 2 came back with all four pieces running down to the right, so they're four 36r pieces and the 36l ones are
#: their mirrors (tools/slice_building_sheet.mirror_bastion_walls).
_set("bastions_ab5", 4, 4, "assets/buildings", """
    ab_wall_flat_1 ab_wall_flat_2 ab_wall_deep_1 ab_wall_deep_2
    ab_wall_36r_1 ab_wall_36r_2 ab_wall_36r_3 ab_wall_36r_4
    ab_wall_72r_1 ab_wall_72r_2 ab_wall_72l_1 ab_wall_72l_2
    ab_corner_tower ab_corner_tower_lit ab_gate_flat ab_gate_36""")


#: LK1 (docs/archive/caelora_link_art_prompts.md, 21 Nov 2026): Caelora's links. The diagonal ribbons run down to the right; their
#: down-left twins are mirrored by mirror_link_ribbons().
_set("caelora_lk1", 6, 4, "assets/tiles/sky/props", """
    lk_skipstone lk_skipstone_failing lk_skipstone_grand lk_skipstone_overgrown lk_skipstone_ascendancy lk_skipstone_marker
    lk_updraft lk_wind_landing lk_wind_h lk_wind_v lk_wind_d lk_dusk_wind_h
    lk_storm_wind_h lk_wind_chime_post lk_gravity_lift lk_gravity_landing lk_lightbridge_pylon lk_lightbridge_h
    lk_lightbridge_v lk_chain_dock lk_chain_h lk_cloud_steps lk_tether_post lk_skipstone_dead""")
SOFT |= {"lk_updraft", "lk_wind_landing", "lk_wind_h", "lk_wind_v", "lk_wind_d", "lk_dusk_wind_h", "lk_storm_wind_h",
         "lk_gravity_lift", "lk_gravity_landing", "lk_lightbridge_pylon", "lk_lightbridge_h", "lk_lightbridge_v",
         "lk_skipstone_marker", "lk_cloud_steps"}



# DAWNHAVEN (docs/dawnhaven_art_prompts.md, Kyle's DH2 to DH4, 21 Nov 2026). Names from the doc's slice lists, so the
# two can't drift. DH2 and DH4 are props, DH3 the town's buildings.
def _dawnhaven_sets():
    import re
    doc = (ROOT / "docs/dawnhaven_art_prompts.md").read_text(encoding="utf-8")

    def names(sheet):
        i = doc.index(f"## SHEET {sheet}:")
        j = doc.index("Slices:", i)
        return " ".join(re.findall(r"`(dh_[a-z_]+)`", doc[j:doc.index("\n\n", j)]))
    _set("dawnhaven_dh2", 6, 4, "assets/tiles/dawnhaven/props", names("DH2"))
    _set("dawnhaven_dh3", 4, 3, "assets/buildings", names("DH3"))
    _set("dawnhaven_dh4", 6, 4, "assets/tiles/dawnhaven/props", names("DH4"))


_dawnhaven_sets()
SOFT |= {"dh_lightwell_lit", "dh_boat_stair", "dh_fountain"}


# FG1 (docs/archive/sky_and_dawnhaven_figures_art_prompts.md, 21 Nov 2026): fourteen figures that wore borrowed art.
_set("fg1", 7, 2, "assets/creatures", """
    ae_guard_corvo ae_guard_lysse npc_ilaren_vey npc_leandro_arrieta dh_tidecaller_sszelith dh_seawitch_ilthessa
    dh_warden_isilien dh_archivist_lorethas dh_starved_light dh_old_saltspine dh_old_barnacle dh_goldmane dh_hollow_king
    dh_grieving_lady""")

#: violet and storm-blue currents sit too close to the magenta key: the soft key keeps their alpha right but turns their
#: colour toward teal, so the teal is turned back: hues between these (degrees) move round by the shift
VIOLET_FIX = {"lk_dusk_wind_h": (110, 225, 105), "lk_storm_wind_h": (100, 200, 90)}


def _violet_fix():
    for name, (lo, hi, shift) in VIOLET_FIX.items():
        path = ROOT / "assets/tiles/sky/props" / f"{name}.png"
        im = Image.open(path).convert("RGBA")
        hsv = np.asarray(im.convert("RGB").convert("HSV")).astype(np.int32)
        h = hsv[..., 0] * 360 // 255
        m = (h >= lo) & (h <= hi)
        h = np.where(m, (h + shift) % 360, h)
        hsv[..., 0] = h * 255 // 360
        rgb = Image.fromarray(hsv.astype(np.uint8), "HSV").convert("RGB")
        out = rgb.convert("RGBA")
        out.putalpha(im.getchannel("A"))
        out.save(path)


def mirror_link_ribbons(sheet_path=None):
    _violet_fix()
    src = ROOT / "assets/tiles/sky/props/lk_wind_d.png"
    Image.open(src).transpose(Image.FLIP_LEFT_RIGHT).save(ROOT / "assets/tiles/sky/props/lk_wind_d_left.png")
    # the currents laid at any angle across a gap (world/links.py): each horizontal ribbon turned in 30-degree steps,
    # named by the angle it runs at, measured counter-clockwise from pointing right
    for name in ("lk_wind_h", "lk_dusk_wind_h", "lk_storm_wind_h"):
        im = Image.open(ROOT / f"assets/tiles/sky/props/{name}.png").convert("RGBA")
        for ang in (30, 60, 90, 120, 150):
            r = im.rotate(ang, resample=Image.BICUBIC, expand=True)
            r = r.crop(r.getbbox())
            r.save(ROOT / f"assets/tiles/sky/props/{name[:-2]}_{ang}.png")


def mirror_bastion_walls():
    for i in (1, 2, 3, 4):
        src = ROOT / f"assets/buildings/ab_wall_36r_{i}.png"
        Image.open(src).transpose(Image.FLIP_LEFT_RIGHT).save(ROOT / f"assets/buildings/ab_wall_36l_{i}.png")


# THE SKY (docs/sky_art_prompts.md, written by tools/write_sky_art_prompts.py; Kyle's sheets from 19 Nov 2026 on).
# Every non-tile sheet is a set named sky_sk<N>, its names taken from the prompt script so the two can't drift.
def _sky_sets():
    sys.path.insert(0, str(ROOT / "tools"))
    import write_sky_art_prompts as SKY
    for s in SKY.SHEETS:
        if s["kind"] != "tiles":
            ids = " ".join(i for _t, items in s["rows"] for _x, i in items)
            n = len(s["rows"])
            _set(f"sky_{s['key'].lower()}", n, n, s["out"].rstrip("/"), ids)


_sky_sets()


# THE WORLD TREE (docs/worldtree_art_prompts.md, Kyle's sheets W2 to W6, 19 Nov 2026). Names from the doc's slice tables.
def _worldtree_sets():
    text = (ROOT / "docs/worldtree_art_prompts.md").read_text(encoding="utf-8")
    outs = {"W2": "assets/tiles/worldtree/props", "W3": "assets/buildings", "W4": "assets/tiles/worldtree/props",
            "W5": "assets/buildings", "W6": "assets/creatures"}
    for key, out in outs.items():
        i = text.index(f"## SHEET {key}:")
        j = text.index("### Slice order", i)
        names = []
        for line in text[j:].splitlines()[3:]:
            if not line.startswith("|") or line.startswith(("|---", "| row")):
                if names:
                    break
                continue
            names += [c.strip() for c in line.strip("|").split("|")[1:]]
        n = 3 if key == "W5" else 6
        _set(f"worldtree_{key.lower()}", n, n, out, " ".join(names))


_worldtree_sets()




# THE CAELORA START ROUTE (docs/caelora_start_art_prompts.md, Kyle's sheets CS1 to CS11, 28 Nov 2026). Names from the
# doc's "Slices" lines, so the slice can't drift from what was asked for.
def caelora_slice_names(key):
    text = "".join((ROOT / f"docs/{d}.md").read_text(encoding="utf-8")
                   for d in ("caelora_start_art_prompts", "caelora_canopy_art_prompts"))
    i = text.index(f"## SHEET {key}:")
    j = text.index("Slices", text.index("```", text.index("```", i) + 3))
    k = text.find("\n\n", j)
    k = len(text) if k < 0 else k
    return re.findall(r"`(cs_[a-z0-9_]+)`", text[j:k])


#: EVERLOOK (docs/everlook_art_prompts.md, Kyle's EV1 and EV2, 4 Dec 2026): 24 homes, and the town's 9 big buildings
_set("everlook_ev1", 6, 4, "assets/buildings", """
    ev_home_iron_cottage ev_home_overhang ev_home_dome_hut ev_home_cog_shack ev_home_log_cabin ev_home_boiler
    ev_home_townhouse ev_home_porch ev_home_tall_crooked ev_home_porthole ev_home_greenhouse ev_home_workshop
    ev_home_stacked_flats ev_home_round_tower ev_home_stilts ev_home_row_of_four ev_home_half_built ev_home_leaning
    ev_home_trader_dome ev_home_balcony ev_home_fur_trader ev_home_engineer ev_home_boarding ev_home_baron_mansion""")
_set("everlook_ev2", 3, 3, "assets/buildings", """
    ev_bank ev_auction_house ev_counting_house ev_inn ev_west_gate ev_east_gate ev_zeppelin_tower ev_barracks
    ev_water_tower""")

for _k, _c, _r, _o in [("CS3", 6, 5, "assets/tiles/caelora/props"), ("CS4", 6, 5, "assets/tiles/caelora/props"),
                       ("CS5", 6, 5, "assets/tiles/caelora/props"), ("CS6", 6, 5, "assets/tiles/caelora/props"),
                       ("CS7", 6, 5, "assets/tiles/caelora/props"), ("CS8", 4, 6, "assets/buildings"),
                       ("CS9", 4, 6, "assets/buildings"),
                       # part two (docs/caelora_canopy_art_prompts.md, 28 Nov 2026): the Canopy's props, and tree
                       # crowns from above for the forest drop (tools/make_canopy_backdrop.py)
                       ("CS15", 6, 5, "assets/tiles/caelora/props"), ("CS16", 6, 6, "assets/tiles/caelora/crowns")]:
    _set(f"caelora_{_k.lower()}", _c, _r, _o, " ".join(caelora_slice_names(_k)))

#: MULGORE ACT 6, the west (docs/mulgore_act6_art_prompts.md, Kyle's WM1 to WM4 and WK1, 6 Dec 2026). The pit at
#: Bael'dun is land (elevation), never a prop, so nothing here draws it.
_set("mulgore_wm1", 4, 4, "assets/tiles/mulgore/props", """
    wm_mine_entrance wm_scrap_shack wm_ore_cart wm_drill_rig wm_dig_scaffold wm_broken_winch wm_dig_tent wm_spoil_heap
    wm_wildmane_well wm_hide_lean_to wm_kodo_pen wm_ravaged_wagon wm_harpy_aerie wm_kodo_rock wm_door_burning
    wm_seal_stake""")
_set("mulgore_wm2", 2, 2, "assets/tiles/mulgore/props", "wm_bunks wm_gazziks_desk wm_miners_corner wm_iron_door")
_set("mulgore_wm3", 1, 1, "assets/creatures", "wm_boss_windfury_matriarch")
_set("mulgore_wm4", 1, 1, "assets/creatures", "wm_boss_the_thing_under_baeldun")
_set("mulgore_wk1", 3, 1, "/tmp/wk1", "eclipse_scrap gazziks_ledger col_keepsake_miners_lamp")

#: MULGORE ACT 7, the road north (docs/mulgore_act7_art_prompts.md, Kyle's AD1, AD2, AP1 and AK1, 6 Dec 2026)
_set("mulgore_ad1", 2, 2, "assets/creatures",
     "ft_hunter_rise_stalker ft_spirit_rise_wailer ft_rootflesh_creeper ft_bluff_fallen_brave")
_set("mulgore_ad2", 1, 1, "assets/creatures", "ft_boss_hornbreaker")
_set("mulgore_ap1", 4, 2, "assets/tiles/mulgore/props", """
    ft_fallen_lift ft_lift_pad_sealed ft_counterweight ft_winch_house ft_torn_horn_banner ft_cold_lean_to ft_empty_rack
    ft_broken_horns""")
_set("mulgore_ak1", 2, 1, "/tmp/ak1", "col_keepsake_grennas_badge the_unbroken_horn")

#: YOUR TOWN, round 2 (claude/town_buildings_tb2_tb4_prompts.md, Kyle 12 Dec 2026): settler homes in six styles and
#: four sizes, a hall for every profession and the working buildings, then the civic buildings and the first
#: Unmapped-style pieces.
_set("town_tb2", 6, 4, "assets/buildings", """
    tb_home_stone_1 tb_home_adobe_1 tb_home_stilted_1 tb_home_frost_1 tb_home_orcish_1 tb_home_elven_1
    tb_home_stone_2 tb_home_adobe_2 tb_home_stilted_2 tb_home_frost_2 tb_home_orcish_2 tb_home_elven_2
    tb_home_stone_3 tb_home_adobe_3 tb_home_stilted_3 tb_home_frost_3 tb_home_orcish_3 tb_home_elven_3
    tb_home_stone_4 tb_home_adobe_4 tb_home_stilted_4 tb_home_frost_4 tb_home_orcish_4 tb_home_elven_4""")
_set("town_tb3", 6, 4, "assets/buildings", """
    tb_alchemist_lab tb_tailor_loft tb_tannery tb_carpenter tb_engineer_shop tb_jeweller
    tb_enchanter_tower tb_rune_yard tb_cookhouse tb_smokehouse tb_hunting_lodge tb_herb_garden
    tb_apiary tb_windmill tb_granary tb_bakery tb_brewery tb_stable
    tb_mine tb_woodcutter tb_home_timber_1 tb_home_timber_3 tb_home_timber_4 tb_watermill""")
_set("town_tb4", 6, 4, "assets/buildings", """
    tb_town_hall tb_watchtower tb_barracks tb_gatehouse tb_bathhouse tb_shrine
    tb_schoolhouse tb_healer_house tb_stage tb_bandstand tb_warehouse tb_strongroom
    tb_lighthouse tb_sparring_ring tb_festival_pavilion tb_gazebo tb_unmapped_outpost tb_wall_of_runs
    tb_um_cottage tb_um_house tb_um_hall tb_seam_tower tb_floating_shrine tb_um_inn""")

#: the same three sheets lit for night (Kyle, 12 Dec 2026: windows glow at night). Same cells, "_night" names; the
#: town draws them over the day art as the evening comes on (world/town/night.py).
for _k in ("town_tb2", "town_tb3", "town_tb4"):
    _c, _r, _o, _n = SETS[_k]
    SETS[_k + "_night"] = (_c, _r, _o, [n + "_night" for n in _n])
_set("town_tb1_night", 4, 3, "assets/buildings", """
    tb_first_tent_night tb_cabin_night tb_house_night tb_manor_night
    tb_waystone_night tb_unmapped_gate_night tb_workshop_night tb_mailbox_night
    tb_town_board_night tb_scaffold_small_night tb_scaffold_large_night tb_cleared_marker_night""")

#: the town's raid leaders (claude/town_raid_leaders_rl1_prompt.md): two for each of twelve kinds of raider
_set("town_rl1", 6, 4, "assets/creatures", """
    rl_mara_coldhand rl_old_dace_fennick rl_tuskmother_grukka rl_bristlechief_oggar rl_old_greyjaw rl_hollowmother
    rl_skraeva_stormshriek rl_widow_kessra rl_gorvul rl_mother_mogga rl_glurrga rl_tide_mother_sshalva
    rl_ssarvok_riptide rl_kolrah_sunscorch rl_hagga_dustmane rl_old_hoarmaw rl_rime_king rl_horned_vessir
    rl_lady_of_thorns rl_grubnash rl_maw_of_stone rl_raggah_one_ear rl_packmaster rl_stitched_captain""")

#: THE UNMAPPED'S RAID LEADERS (claude/town_raid_leaders_rl2_prompt.md, Kyle 13 Dec 2026: "another 16 unmapped raid
#: leaders"): they lead the things that follow you out of the Unmapped, alongside the Stitched Captain
_set("town_rl2", 4, 4, "assets/creatures", """
    rl_gatekeeper_of_nowhere rl_mirelle_two_tides rl_compass_eater rl_old_stitchwife
    rl_borrowed_bear rl_empty_helm rl_lamplighter rl_wandering_isle
    rl_seam_hound rl_tollkeeper rl_bramble_and_bone rl_hourglass_warden
    rl_king_of_no_kingdom rl_gilded_golem rl_weathervane rl_first_who_followed""")

#: faction banners for your town (claude/town_faction_banners_fb1_prompt.md): the envoys' gifts
_set("town_fb1", 5, 4, "assets/buildings", """
    fb_argent_dawn fb_booty_bay_authority fb_crimson_codex fb_darkspear_tribe fb_deepcallers
    fb_emerald_reclamation fb_everlook fb_highbough_tribes fb_nine_banners fb_oaren
    fb_orgrimmar fb_pale_flame fb_steamwheedle_cartel fb_sunreach_conclave fb_the_ashclaim
    fb_the_forsaken fb_the_liquidators fb_thorium_brotherhood fb_thunder_bluff fb_unbroken_horn""")

#: THE SEAMS of the deep Unmapped (world/unmapped/weird.py; Kyle's sheet, 13 Dec 2026): faint violet cracks laid over
#: the ground from depth 25. Violet on magenta, so the tight key.
_set("um_seams", 3, 2, "assets/effects/ground", """
    um_seam_1 um_seam_2 um_seam_3
    um_seam_4 um_seam_5 um_seam_6""")

#: GALLERY ZERO, the Underdark raid (claude/raid_gallery_zero_creatures_prompt.md; Kyle's sheet GZ1, 13 Dec 2026):
#: its three bosses, the Doorwatch Colossus and twelve kinds of trash. Violet on magenta, so the tight key.
_set("raid_gz1", 4, 4, "assets/creatures", """
    gz_sannoreth gz_counterpart gz_hinge gz_doorwatch_colossus
    gz_hollowed_digger gz_survey_golem gz_shaft_crawler gz_foreman_remnant
    gz_lattice_warden gz_echo_shard gz_mosaic_sentinel gz_glass_flutter
    gz_antechamber_keeper gz_door_kept gz_unfinished_thing gz_breach_hound""")

#: THE SUNLESS CALL, the Tempest raid (claude/raid_sunless_call_creatures_prompts.md; Kyle's sheets SC1 and SC2,
#: 13 Dec 2026): its four great bosses, then the Chorus of Nine's three voices and fifteen kinds of trash. "sun_", since
#: "sc_" is already the Stonetalon caves'. Blue and violet on magenta, so the tight key.
_set("raid_sc1", 2, 2, "assets/creatures", """
    sun_shadow_of_tethys sun_drowning_hand
    sun_ysandra sun_ssarath""")
_set("raid_sc2", 6, 3, "assets/creatures", """
    sun_siren_low sun_siren_high sun_siren_broken sun_myrmidon sun_wavecaller sun_tide_hound
    sun_breakwater_golem sun_deckhand sun_spume_elemental sun_deepwater_lurker sun_glassfin_shoal sun_angler
    sun_crushed_wraith sun_wreck_crab sun_acolyte sun_pearl_warden sun_spawn_of_shadow sun_hushed_drowner""")

#: THE UNDERFORGE OF THE FIRST HOUSE (claude/raid_underforge_creatures_prompts.md; Kyle's sheets UF1 and UF2, 13 Dec
#: 2026): the ten bosses and the fifteen trash. Blue light on magenta, so the tight key.
_set("raid_uf1", 5, 2, "assets/creatures", """
    uf_skarnvald uf_veythrar uf_foundry_sentinel uf_calyx uf_kaedris
    uf_corvane uf_isselt uf_brannoc uf_ilvane uf_thrundvar""")
_set("raid_uf2", 5, 3, "assets/creatures", """
    uf_seal_warden uf_rune_sentry uf_thunderhall_hound uf_choir_singer uf_gale_wisp
    uf_bombardier uf_forge_golem uf_slag_crawler uf_grafted_apprentice uf_molten_shard
    uf_first_house_ghost uf_first_house_lancer uf_conduit uf_living_lightning uf_hunger_wrought""")

#: THE UNDERFORGE'S OWN PROPS (claude/raid_underforge_props_prompt.md; Kyle's sheet UFP1, 13 Dec 2026): ten for the
#: Thanes' Watch, ten for the Foundry, ten for the Storm Heart. Tight key.
_set("raid_ufp1", 6, 5, "assets/tiles/underforge/props", """
    uf_thane_pillar uf_thane_throne uf_shield_rack uf_chained_stormstone uf_skald_drum uf_horn_stand
    uf_longhall_hearth uf_warden_statue uf_runestone uf_seal_banner uf_great_crucible uf_pour_channel
    uf_ingot_rack uf_smith_bench uf_lancer_frame uf_hammer_press uf_crystal_cart uf_quench_trough
    uf_grafted_anvil uf_mould_rack uf_ilvane_anvil uf_blueprint_lectern uf_storm_cage uf_chain_anchor
    uf_dead_conduit uf_engine_cradle uf_lightning_rod uf_first_house_door uf_defaced_banner uf_forge_lantern""")

#: THE SUNLESS CALL'S OWN PROPS (claude/raid_sunless_call_props_prompt.md; Kyle's sheet SCP1, 13 Dec 2026): the naga's
#: ritual pieces for the rim, their temple to their wrong god, and what the Shadow leaves. Tight key.
_set("raid_scp1", 6, 4, "assets/tiles/sunless_call/props", """
    sun_summoning_pylon sun_pearl_totem sun_chained_offering sun_chorus_dais sun_war_standard sun_tide_drum
    sun_offering_cage sun_shell_brazier sun_wrong_idol sun_wrong_idol_broken sun_altar sun_crown_mould
    sun_temple_column sun_temple_column_fallen sun_reliquary sun_scale_banner sun_summoning_circle sun_black_pool
    sun_crushed_statue sun_silenced_bell sun_shell_husk sun_black_column sun_vault_stone sun_dead_lantern""")

#: GALLERY ZERO'S OWN PROPS (claude/raid_gallery_zero_props_prompt.md; Kyle's sheet GZP1, 13 Dec 2026): the Codex's dead
#: dig, the Breach Seal, and the ancient antechamber. Violet on magenta, so the tight key.
_set("raid_gzp1", 6, 4, "assets/tiles/gallery_zero/props", """
    gz_shaft_winch gz_ore_cart gz_pit_props gz_cave_in_rubble gz_crystal_crewman gz_dig_lamp
    gz_tool_rack gz_buckets_rope gz_breach_seal gz_broken_floor gz_fallen_lintel gz_mosaic_pillar
    gz_mosaic_pillar_broken gz_bronze_brazier gz_guardian_statue gz_mosaic_fragment gz_lattice_obelisk gz_mirror_monolith
    gz_bronze_urn gz_offering_basin gz_kept_slab gz_inner_door gz_hinge_pin gz_floor_seam""")

#: the town's style-variant buildings lit for night (claude/town_variant_night_vn1_prompt.md): they reuse zone art, so
#: their night art is a relit copy of a reference sheet laid out from the day pictures, in this order
VN1_DAY = ["ek_village_inn", "forsaken_inn", "orc_inn", "mg_elf_inn", "gob_inn", "dw_inn", "gs_inn",
           "cs_farmhouse", "cs_walled_farmhouse", "bd_seized_farmhouse", "ek_sawmill_shed", "kh_quarry_blocks",
           "ek_smithy_forge", "di_smithy", "be_smithy", "dw_smithy", "moj_forge", "bd_dock_house", "gob_dock_office",
           "bazaar_stall_row", "orc_market_stalls", "mg_market_stall", "gs_stall_spice", "cs_wellhouse",
           "forsaken_well", "orc_town_well", "fm_well", "moj_well"]
SETS["town_vn1"] = (7, 4, "assets/buildings", [n + "_night" for n in VN1_DAY])


def fit_night_to_day(names, out_dir="assets/buildings"):
    """A relit picture fades in over its day picture at the same size: make each _night file exactly its day file's
    size, so the windows land on the windows."""
    for n in names:
        day, night = ROOT / out_dir / f"{n}.png", ROOT / out_dir / f"{n}_night.png"
        if day.exists() and night.exists():
            d = Image.open(day)
            Image.open(night).convert("RGBA").resize(d.size, Image.LANCZOS).save(night)

def echo_ghost(sheet, out_path="assets/creatures/gz_echo_shard.png", cell=(1, 2), cols=4, rows=4):
    """GALLERY ZERO's Echo Shard trails see-through copies of itself, violet over magenta, so the key throws them
    away with the background. Rebuild them as their own pale lilac layer, the transparency read from how far each
    pixel sits from pure magenta, strip the stray violet splinters the key left on them, and lay the clean shard
    back on top."""
    import numpy as np
    from scipy import ndimage
    shard = Image.open(ROOT / out_path).convert("RGBA")
    sl = np.asarray(shard).copy()
    r, g, b, al = [sl[..., i].astype(int) for i in range(4)]
    solid = al > 200
    lab, n = ndimage.label(solid)
    if n:
        sizes = ndimage.sum(solid, lab, range(1, n + 1))
        main = lab == (1 + int(np.argmax(sizes)))
        main = ndimage.binary_dilation(ndimage.binary_fill_holes(ndimage.binary_closing(main, iterations=4)),
                                       iterations=2)
        sl[(r > 120) & (b > 180) & (g < 70) & (r > b * 0.55) & ~main, 3] = 0
    src = Image.open(sheet).convert("RGB")
    w, h = src.size
    cx, cy = cell
    box = (cx * w // cols, cy * h // rows, (cx + 1) * w // cols, (cy + 1) * h // rows)
    c = np.asarray(src.crop(box)).astype(float)
    mag, lilac = np.array([255, 0, 255.]), np.array([205, 185, 245.])
    v = lilac - mag
    a = np.clip(((c - mag) @ v) / (v @ v), 0, 1)
    a[a < 0.08] = 0
    col = np.clip(lilac[None, None, :] * (0.75 + 0.35 * (c.mean(-1) / 255.0)[..., None]), 0, 255)
    ghost = Image.fromarray(np.dstack([col.astype(np.uint8), (a * 200).astype(np.uint8)]), "RGBA")
    # where the clean shard sits in the cell: line up the centres of the solid part and the non-magenta part
    ys, xs = np.nonzero(solid)
    nm = ~((c[..., 0] > 200) & (c[..., 2] > 200) & (c[..., 1] < 120))
    ys2, xs2 = np.nonzero(nm)
    off = (int(round(xs2.mean() - xs.mean())), int(round(ys2.mean() - ys.mean())))
    ghost.alpha_composite(Image.fromarray(sl, "RGBA"), off)
    ghost.crop(ghost.getbbox()).save(ROOT / out_path)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2 or args[0] not in SETS:
        raise SystemExit(f"usage: slice_building_sheet.py <{'|'.join(SETS)}> <sheet.png> [--preview OUT]")
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    slice_sheet(args[0], args[1], preview=pv)
    if args[0] == "town_vn1":
        fit_night_to_day(VN1_DAY)
    if args[0] == "caelora_lk1":
        mirror_link_ribbons(args[1])
    if args[0] == "raid_gz1":
        echo_ghost(args[1])
