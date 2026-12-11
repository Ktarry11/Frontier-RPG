"""Who pays which of the sea's two factions (tools/build_sea_factions.py; Kyle, 9 Dec 2026: the Deepcallers,
Pearlwatch's divers, goblins, trolls and castaways together, and the Oaren, met deeper).

The rule is the giver's people: an Oaren giver pays the Oaren, everyone else down there pays the Deepcallers. The
four sea quest modules read FACTION_BY_GIVER and FACTION_BY_STARTER from here, so a rerun of any quest builder keeps
the rep links."""
DEEPCALLERS, OAREN = "deepcallers", "oaren"

_OAREN_GIVERS = ("bm_weaver", "bm_well_keeper", "oa_light_speaker", "td_council_pearl", "td_first_light",
                 "td_light_mage", "td_war_leader", "td_warden_captain", "lg_deep_hunter", "lg_door_keeper",
                 "lg_guest_keeper", "lg_mourner", "lg_scout", "lg_vigil_warden", "lg_ward_keeper",
                 "bm_tf_oaren_child", "bm_tf_oaren_light_singer", "bm_tf_oaren_mourner", "bm_tf_oaren_strand_warden",
                 "td_council_indigo", "td_council_tablet", "td_guest_keeper", "td_tf_oaren_recruit", "td_tf_oaren_veteran",
                 "td_tf_oaren_silk_weaver", "td_tf_oaren_clam_singer", "lg_tf_oaren_wounded_warden", "lg_tf_oaren_counter",
                 "lg_tf_oaren_stone_reader", "lg_tf_oaren_lamp_bearer")
_DEEPCALLER_GIVERS = ("pw_castaway_captain", "pw_castaway_cook", "pw_dockmaster", "pw_elder_diver", "pw_net_mender",
                      "pw_pearl_reader", "pw_salvage_boss", "pw_shipwright", "pw_troll_elder", "pw_troll_hunter",
                      "pw_young_diver", "pt_pw_trade", "pt_pw_fish", "kb_bellwright", "kb_bosun", "kb_diver_rangi",
                      "kb_shadow_hunter", "cw_bell_rigger", "cw_diver_malia", "cw_light_reader", "cw_witch_doctor",
                      "db_ama_hana", "db_bone_seer", "db_surgeon_ines",
                      "bm_tf_earth_chef", "bm_tf_earth_navigator", "bm_tf_earth_welder", "bm_tf_goblin_riveter",
                      "td_tf_earth_linguist", "td_tf_goblin_pearl_broker", "td_tf_troll_seer",
                      "lg_tf_earth_photographer", "lg_tf_goblin_listener")

FACTION_BY_GIVER = {**{g: DEEPCALLERS for g in _DEEPCALLER_GIVERS}, **{g: OAREN for g in _OAREN_GIVERS}}
#: quests started by an item, by quest id
FACTION_BY_STARTER = {"pw_a_berth_east": DEEPCALLERS, "pwq_the_crowned_eel": DEEPCALLERS,
                      "kfq_the_queens_voice": DEEPCALLERS, "kcq_older_than_the_court": OAREN,
                      "kdq_the_last_entry": DEEPCALLERS, "pwq_drawn_before": DEEPCALLERS,
                      "kfq_counted": DEEPCALLERS, "kcq_a_pearl_gone_white": OAREN,
                      "kdq_come_home": DEEPCALLERS}
