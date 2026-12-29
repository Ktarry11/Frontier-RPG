#!/usr/bin/env python3
"""
Callboards: level 60 dailies (world/callboard.py has Kyle's rules). Idempotent.

    SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python3 tools/build_callboard.py [--check]

Builds, from tools/callboard_content.py and the game's own data:
  * the ZONE dailies, written by hand, set by set (one group quest and four others per set of five);
  * the CRAFTING dailies, two low and two high recipes for each crafting trade, off the recipe books;
  * the DUNGEON dailies, one per dungeon with a heroic: its last boss down on a heroic run (world/atlas catalogue);
  * the boards in every 55-60 town, the capitals and the 50-54 hubs, each in its own people's style once its art is in;
  * the Callboard Mark (a material, like the Frontier Mark) and its icons;
  * a Callboard Quartermaster in Orgrimmar, the Undercity and Aurelion, trading marks for heirlooms, mounts, forms,
    titles and tomes from the Collection, and the upgrade kits research and rework spend. No endgame gear.
Writes data/quests/callboard.json, the fetch items' drops (data/creatures/quest_drops.json, marked "callboard"), the
boards (data/npcs/ambient_npcs.json, marked "callboard"), the quartermasters (data/npcs/vendors.json) and the mark
(data/gathering/materials.json).
"""
import collections
import json
import os
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import build_recruit_quests as B                      # noqa: E402
from tools import callboard_content as C              # noqa: E402
from world.zone_keys import zone_key                  # noqa: E402

OUT = ROOT / "data/quests/callboard.json"
DROPS = ROOT / "data/creatures/quest_drops.json"
AMBIENT = ROOT / "data/npcs/ambient_npcs.json"
VENDORS = ROOT / "data/npcs/vendors.json"
MATS = ROOT / "data/gathering/materials.json"
LEVEL = 60
MARK = "callboard_mark"
#: boards other builders place, left alone here (tools/build_mulgore_bounties.py)
OTHER_BOARDS = {"callboard_bloodhoof"}
#: THE WAYMARK (Kyle, 3 Dec 2026: "We also need to name the marks related to Frontier. We currently have frontier marks
#: from heroics, so we need a better name" - he chose Waymark). The id stays callboard_mark, so saves keep their marks.
MARK_DEF = {"name": "Waymark", "material_type": "reagent", "profession": "trade_goods", "tier": "endgame",
            "description": ("A stamped tin trail-marker, warm from a quartermaster's hands, paid out at every callboard "
                            "for a day's work done along the frontier's roads. The Callboard Quartermasters in "
                            "Orgrimmar, the Undercity and Aurelion trade for nothing else, and nothing bought with "
                            "Waymarks can be sold on or sent."),
            "stack_limit": 1000, "vendor_price": 0, "sell_price": 0, "icon_id": MARK}
#: marks a daily pays
MARKS = {"zone": 2, "group": 5, "craft": 3, "pair": 5, "gather": 3, "dungeon": 6, "timewalk": 8,
         # the bundles: one a day on each of the Crafting and Gathering tabs, worth a lot more
         "master_craft": 15, "jack": 18, "mixed": 15, "master_gather": 12, "provisioner": 15}
#: every 55-60 town, and the three capitals (Kyle: "every 55-60 town"; never Eclipsed Taurajo)
BOARD_TOWNS = {
    "Orgrimmar": "org_innkeeper", "Undercity": None, "Aurelion": "au_innkeeper", "Moonglade": "mg_innkeeper",
    "The Pale Watch": "wpln_pf_innkeeper", "Talrendis Landing": "tl_innkeeper", "Timbermaw Hold": "th_innkeeper",
    "Ariden's Watch": "dw_innkeeper", "Cinderwharf": "cw_innkeeper", "Light's Hope Chapel": "epl_lh_innkeeper",
    "Lastlight": "ll_innkeeper", "Everlook": "ev_innkeeper",
    # Kyle, 3 Dec 2026: "we can have the callboard in some spots so we can keep variety....same notice, yes":
    # the 50-54 hubs get one too
    "The Bulwark": "wpl_bulwark_innkeeper", "Onyxhollow": "oh_innkeeper", "Halcyon Rest": "hr_innkeeper",
    "Keelstone": "kl_innkeeper", "Dawnspear Wreck": "dw_steward",
    # Kyle, 9 Dec 2026: "we have callboard at lvl 60 but they can send to zones 52+": the Burning Steppes' town
    "Flame Crest": "fc_innkeeper",
    # Kyle, 11 Dec 2026, on the sea: "Callboard quests" - every sea town, the surface's and the three below
    "Pearlwatch": "pw_innkeeper", "Bellmoor": "kb_bell_cook", "Tidelight": "td_guest_keeper",
    "Lastglow": "lg_guest_keeper",
    # Un'Goro's town (21 Dec 2026), for the crater's two maps at 52 and up
    "Marshal's Refuge": "rfg_innkeeper",
    # Silithus's hub (22 Dec 2026)
    "Cenarion Hold": "chd_innkeeper",
    # the Unwound Hours (24 Dec 2026): the Long Lodge and the three towns on the way down
    "The Long Lodge": "cvl_innkeeper", "First Fire": "cft_innkeeper", "Lanternwake": "cln_innkeeper",
    "The Last Open Shop": "cos_innkeeper",
    # Thunvald (28 Dec 2026): the capital, and a town in each of its fifteen countries
    "Stenhald": "stn_innkeeper", "Skarhavn": "skv_innkeeper", "Vidmark": "vdm_innkeeper", "Sunnavang": "snv_innkeeper", "Kvernfoss": "kvf_innkeeper",
    "Barskog": "bsk_innkeeper", "Haugland": "hgl_innkeeper", "Regndal": "rgn_innkeeper", "Holmgang": "hlm_innkeeper", "Stenmel": "stm_innkeeper",
    "Tordenvik": "trd_innkeeper", "Myrvann": "myr_innkeeper", "Glodmark": "glo_innkeeper", "Nordglim": "nor_innkeeper", "Isbrodd": "isb_innkeeper",
    "Dypnatt": "dyp_innkeeper", "Sotviken": "sot_innkeeper", "Hjarteslag": "hja_innkeeper", "Kongsfall": "kon_innkeeper",
}
#: each board's own look, by its people (the prompts: claude/callboard_art_prompts.md in the project). Until a board's picture
#: is in assets/buildings/, it stands as the Talrendis notice board.
BOARD_ART = {
    "Orgrimmar": "orc", "Undercity": "forsaken", "Aurelion": "aetherian", "Moonglade": "druid",
    "The Pale Watch": "frontier", "Talrendis Landing": "goblin", "Timbermaw Hold": "furbolg",
    "Ariden's Watch": "liquidator", "Cinderwharf": "dwarf", "Light's Hope Chapel": "argent", "Lastlight": "lastlight", "Everlook": "goblin",
    "The Bulwark": "forsaken", "Onyxhollow": "dwarf", "Halcyon Rest": "aetherian", "Keelstone": "warden",
    "Dawnspear Wreck": "wreck", "Flame Crest": "orc",
    "Pearlwatch": "goblin", "Bellmoor": "goblin", "Tidelight": "oaren", "Lastglow": "oaren",
    "Marshal's Refuge": "frontier",
    "Cenarion Hold": "druid",
    "The Long Lodge": "warden", "First Fire": "furbolg", "Lanternwake": "druid", "The Last Open Shop": "orc",
    "Stenhald": "dwarf", "Skarhavn": "wreck", "Vidmark": "frontier", "Sunnavang": "frontier", "Kvernfoss": "wreck", "Barskog": "lastlight", "Haugland": "field",
    "Regndal": "druid", "Holmgang": "warden", "Stenmel": "argent", "Tordenvik": "liquidator", "Myrvann": "furbolg", "Glodmark": "dwarf", "Nordglim": "furbolg",
    "Isbrodd": "frontier", "Dypnatt": "wreck", "Sotviken": "goblin", "Hjarteslag": "liquidator", "Kongsfall": "warden",
}
BOARD_PROP = "assets/buildings/tl_notice_board.png"
#: each board's own last line, so no two boards read the same
BOARD_LOCAL = {
    "Orgrimmar": "Someone's carved a grunt's rude opinion of the Alliance into the frame.",
    "Undercity": "The paper's gone a little damp down here, and the ink's run on the oldest notices.",
    "Aurelion": "The frame is gilded, because of course it is, and the pins are silver.",
    "Moonglade": "A druid has asked, on a small card, that nobody pin anything to the tree behind it.",
    "The Pale Watch": "Frost has crept in under the notices, and they crackle when the wind gets at them.",
    "Talrendis Landing": "A goblin's price list has been nailed over the top corner, and nobody's moved it.",
    "Timbermaw Hold": "The furbolgs have tied a knotted cord to the frame for every notice they've posted.",
    "Ariden's Watch": "The wood's scorched along one side, and somebody's patched it with a scrap of tabard.",
    "Cinderwharf": "Ash settles on the notices as fast as anyone brushes it off.",
    "Light's Hope Chapel": "A chaplain has blessed the board, and pinned a note saying so.",
    "Lastlight": "A lamp hangs over it so the night shift can read the notices too.",
    "Everlook": "A goblin has stapled a price list for snow shovels to the corner, and the price goes up daily.",
    "The Bulwark": "Someone's scratched a tally of the Bulwark's dead down one post, and kept it going.",
    "Onyxhollow": "The frame's iron, bolted to the rock, and the pins are old nails.",
    "Halcyon Rest": "A skiff's broken oar has been nailed across the top to hold the roof on.",
    "Keelstone": "A length of old anchor chain hangs off one corner, polished by everyone who touches it.",
    "Dawnspear Wreck": "It's a hatch cover off the ship, propped up on two spars and covered in notices.",
    "Flame Crest": "Half the notices are in orc and half in Kazakh, and somebody's pinned a cup of tea to the corner.",
    "Pearlwatch": "It's nailed to a piling over the lagoon, and the notices at the bottom are always a little wet.",
    "Bellmoor": "Fizzik has bolted it to the bell's own frame, and a hose hisses gently behind it.",
    "Tidelight": "An Oaren has framed it in light-posts, so the notices glow faintly at night.",
    "Cenarion Hold": "The druids grew it out of a stump, and it puts out a new leaf every time somebody takes a notice down.",
    "Marshal's Refuge": "Something with a very large mouth has taken a bite out of one corner, and nobody's mended it.",
    "The Long Lodge": "Half of these are dated next year, and one of them's thanking you for doing it so quickly.",
    "First Fire": "It's a flat stone and some pegs, and somebody's drawn a small dog in every space that was left.",
    "Lanternwake": "There's a paper lantern on each corner, and the notices are pinned between the invitations.",
    "The Last Open Shop": "It used to be the sign over a barracks, and beans have been trained up both of its legs.",
    "Lastglow": "It stands by the Watchfire, and the notices are weighted with small pale stones.",
}
BOARD_LOCAL.update({
    "Stenhald": "It's bolted to the bottom of a much bigger board, and that one's got a much bigger notice on it, about hats.",
    "Skarhavn": "It's a cod crate, and it's been scrubbed, and it's still a cod crate.",
    "Vidmark": "It's on a pair of wheels, with a wedge under each, and there's a line on the ground for where it goes at six.",
    "Sunnavang": "A mouse has eaten the bottom row, and somebody's left her a biscuit so that she'll stop.",
    "Kvernfoss": "There's a slate on a string for anybody who'd like to argue with it.",
    "Barskog": "There's a candle on the top, and it's the first thing that they light.",
    "Haugland": "About half of the names at the bottom have got a little cross next to them, and the ink's quite fresh.",
    "Regndal": "There's a roof on it, and a gutter on the roof, and a bucket under the gutter.",
    "Holmgang": "Somebody's drawn a line down the middle, with 'mine' on both sides of it.",
    "Stenmel": "It's one slab of marble, and the notices are held on with somebody's old fingers.",
    "Tordenvik": "It's all wooden pegs, and there's a mat in front of it that you're meant to stand on.",
    "Myrvann": "It says 'NO NOTICES' across the top, and it's covered in them.",
    "Glodmark": "The corners are all brown, and somebody's hung a wet cloth beside it, in case.",
    "Nordglim": "It's lashed to a sledge, and nobody's undone the knots.",
    "Isbrodd": "It's got a rope round it, and the other end's tied to the innkeeper.",
    "Dypnatt": "It's hung by the one nail, and it turns round, so you've got to wait for the notice that you want.",
    "Sotviken": "There's a red crystal lamp on a bracket over the top of it, and somebody's dusted the frame.",
    "Kongsfall": "There's a line for it. It's only a short one, and everybody in it's being very patient with the man who can't find his spectacles.",
    "Hjarteslag": "It hums when the chain does, so all of the pins have worked a little loose.",
})
BOARD_GREETING = ("The callboard: notices pinned three deep, from every town that's still standing. Today's work is "
                  "on the front, and every board in the world shows the same.")
QUARTERMASTERS = {
    "Orgrimmar": ("cbq_orgrimmar", "Callboard Quartermaster Hrazka", "orc", "female", 4, "org_innkeeper",
                  "Waymarks for work done, and I'll trade them for anything on this shelf. Gear for your young ones, "
                  "patterns for your trade, a mount for yourself. Nothing that'd win a war, mind."),
    "Undercity": ("cbq_undercity", "Callboard Quartermaster Edwin Marrowby", "forsaken", "male", 2, None,
                  "The Dark Lady's clerks count the Waymarks, and I hand out what they buy. Heirlooms and patterns, "
                  "mostly, because the dead have a lot of nephews and a lot of spare time."),
    "Aurelion": ("cbq_aurelion", "Callboard Quartermaster Ilvane Sorrow", "aetherian", "female", 5, "au_innkeeper",
                 "The houses pay for the board's work in Waymarks, and the Waymarks buy from me. Collectors' things, "
                 "patterns, and kits for the workshops."),
}
#: what the quartermasters sell besides the Collection: the 58 and 62 band kits research and rework spend
KITS = {"upgrade_kit_imperial_silk": 8, "upgrade_kit_bloodtanned": 8, "upgrade_kit_ashen_steel": 8,
        "upgrade_kit_stormoak": 8, "upgrade_kit_voidweave": 12, "upgrade_kit_manticore": 12,
        "upgrade_kit_arcanite": 12, "upgrade_kit_voidwood": 12}
CRAFT_TRADES = ("blacksmithing", "leatherworking", "tailoring", "alchemy", "engineering", "woodworking",
                "jewelcrafting", "enchanting", "runecrafting", "cooking")


def _pay():
    gold = collections.defaultdict(list)
    exp = collections.defaultdict(list)
    from world.zone_gates import ZONE_NEEDS_RAID
    shut = {zone_key(z) for z in ZONE_NEEDS_RAID}              # a country that isn't open yet doesn't set the pay for everybody else
    for path in sorted((ROOT / "data/quests").glob("*.json")):
        if path.name in (OUT.name, "quest_fights.json") or path.stem in shut:
            continue
        try:
            qs = json.loads(path.read_text(encoding="utf-8")).get("quests", [])
        except (ValueError, AttributeError):
            continue
        for q in qs:
            if q.get("level_min") and q.get("reward_gold") and not q.get("repeatable"):
                gold[q["level_min"]].append(q["reward_gold"])
                exp[q["level_min"]].append(q.get("reward_exp", 0))
    return int(statistics.median(gold[60] or gold[59])), int(statistics.median(exp[60] or exp[59]))


def _encounter_index():
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"]
    where = collections.defaultdict(set)          # zone key -> creatures
    for zname, z in enc.items():
        for s in z.get("subzones", {}).values():
            for c in s.get("creatures", {}):
                where[zone_key(zname)].add(c)
        oz = z.get("open_zone")
        if isinstance(oz, dict):
            for c in oz.get("creatures", {}):
                where[zone_key(zname)].add(c)
    # rares placed from their own side ("rare_in", world/creature_manager._rares_in), e.g. the sea's second and third
    for n, c in json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"].items():
        for zname, _sub in c.get("rare_in") or ():
            where[zone_key(zname)].add(n)
    return where


FIGHTS = ROOT / "data/quests/quest_fights.json"
#: the gather notices' items and their icons (tools/slice_callboard_art.py; several share one, recoloured)
ITEM_ICONS = {
    "cb_bs_scale": "scale", "cb_bs_lantern_cap": "lantern_cap", "cb_bs_resin_sac": "resin_sac",
    "cb_ts_brass": "brass_fitting", "cb_ts_pelt": "hide_dark", "cb_ar_pearl": "pearl", "cb_ar_vent_glass": "vent_glass",
    "cb_ar_scale": "scale_red", "cb_sf_lake_hide": "hide_green", "cb_sf_ichor": "vial_green",
    "cb_nf_ooze": "vial_green_dark", "cb_ws_bone_dust": "vial_dust", "cb_ws_reagent": "sealed_jar",
    "cb_ew_silk": "silk_spool", "cb_ee_badge": "ranger_badge", "cb_ee_bone_shard": "bone_shard",
    "cb_ew_spore": "sealed_jar_pale", "cb_ew_bone": "finger_bone", "cb_wn_sample": "sealed_jar_plague",
    "cb_ws_orders": "scarlet_letter", "cb_wn_plank": "plank", "cb_ee_seal": "scarlet_letter", "cb_wn_hide": "hide_grey",
    "cb_wa_pelt": "hide_russet", "cb_ca_scale": "scale_blue", "cb_ca_pearl": "pearl_storm",
    "cb_ea_brass": "brass_fitting", "cb_ea_silver": "highborne_silver", "cb_dw_ooze": "lead_jar_grey",
    "cb_dw_charm": "bone_charm", "cb_sf_wisp_light": "mote", "cb_ce_ward_crystal": "ward_crystal",
    "cb_ce_slag": "forge_slag", "cb_af_anchorlight": "mote_gold", "cb_af_salvage": "gear",
    "cb_ab_cinder_script": "cinder_script", "cb_ab_storm_cell": "storm_cell", "cb_ff_cinder": "ember_tin_dim",
    "cb_wa_brand": "fel_brand", "cb_wa_essence": "wisp_jar", "cb_ca_fel_ash": "ash_pouch", "cb_ea_core": "arcane_core",
    "cb_ce_songstone": "songstone", "cb_af_crystal": "cut_crystal", "cb_ts_ember": "ember_tin",
    "cb_nf_letters": "cipher_letter", "cb_nf_horn": "jadefire_horn", "cb_ab_drone_core": "drone_core",
    "cb_dw_glowsac": "lead_jar", "cb_de_shard": "time_shard", "cb_de_lace": "phantom_lace", "cb_de_scale": "scale_pale",
    "cb_ff_seed": "living_seed", "cb_ff_orders": "brass_tube",
    # Winterspring (tools/callboard_zones_f.py): the shared set, recoloured where it's shared
    "cb_wsw_pelt": "hide_grey", "cb_wsw_ward": "highborne_silver", "cb_wsw_fetish": "bone_charm",
    "cb_wse_rot": "sealed_jar_plague", "cb_wse_hide": "hide", "cb_wse_light": "wisp_jar",
    "cb_wsn_fur": "hide_russet", "cb_wsn_relic": "cut_crystal", "cb_wsn_sap": "lead_jar",
    "cb_wss_ichor": "vial_green", "cb_wss_scale": "scale_blue", "cb_wss_seed": "living_seed",
    # the Burning Steppes (tools/callboard_zones_g.py)
    "cb_es_mica": "cut_crystal", "cb_es_fetish": "bone_charm", "cb_es_pelt": "hide_grey",
    "cb_ws_plaque": "highborne_silver", "cb_ws_ember": "ember_tin", "cb_ws_ash": "ash_pouch",
    "cb_sc_glass": "vent_glass", "cb_sc_scale": "scale_red", "cb_sc_orders": "cipher_letter",
    # the sea (tools/callboard_zones_h.py, callboard_zones_i.py)
    "cb_pl_cheek_pearl": "pearl", "cb_pl_jelly_bell": "sealed_jar_pale", "cb_pl_crab_nacre": "pearl_storm",
    "cb_or_wreck_fitting": "brass_fitting", "cb_or_witch_charm": "bone_charm", "cb_or_serpent_scale": "scale_blue",
    "cb_sc_gas_sac": "resin_sac", "cb_sc_glow_thread": "silk_spool", "cb_sc_crab_claw": "scale_red",
    "cb_kh_hall_tooth": "bone_shard", "cb_kh_kelp_silk": "silk_spool", "cb_kh_wreck_coin": "highborne_silver",
    "cb_hf_crawler_plate": "scale_pale", "cb_hf_song_shell": "songstone", "cb_hf_court_scale": "scale",
    "cb_rw_supply_tin": "ember_tin_dim", "cb_rw_venom_sac": "vial_green", "cb_rw_shark_tooth": "bone_shard",
    "cb_cg_lamp_pearl": "pearl", "cb_cg_thorn_spine": "finger_bone", "cb_cg_bleached_coral": "bone_charm",
    "cb_bm_shell_order": "cipher_letter", "cb_bm_eel_crown": "highborne_silver", "cb_bm_carved_chip": "cut_crystal",
    "cb_gp_vent_metal": "forge_slag", "cb_gp_lantern_light": "mote", "cb_gp_diver_tag": "ranger_badge",
    # Silithus (tools/callboard_zones_k.py)
    "cb_sr_fine_salt": "ash_pouch", "cb_sr_whole_wing": "phantom_lace", "cb_sr_claw_tip": "bone_shard",
    "cb_dd_pocket_thing": "gear", "cb_dd_horn_tip": "finger_bone", "cb_dd_thin_shell": "scale",
    "cb_hl_fresh_seed": "cut_crystal", "cb_hl_resin_thread": "silk_spool", "cb_hl_bronze_rim": "brass_fitting",
    # Un'Goro Crater (tools/callboard_zones_j.py)
    "cb_fp_clean_slag": "forge_slag", "cb_fp_ash_ribs": "ash_pouch", "cb_fp_wasp_wing": "phantom_lace",
    "cb_us_bright_moss": "living_seed", "cb_us_name_plate": "brass_fitting", "cb_us_fresh_resin": "resin_sac",
    # the Unwound Hours (tools/callboard_zones_l.py, callboard_zones_m.py)
    "cb_fm_smooth_clay": "resin_sac", "cb_fm_peach_dust": "vial_dust", "cb_fm_claw_bowl": "scale_red",
    "cb_nb_moth_fringe": "silk_spool", "cb_nb_lamp_oil": "sealed_jar", "cb_nb_blue_offcut": "cut_crystal",
    "cb_qa_crab_meat": "scale_pale", "cb_qa_safe_letter": "order_slips", "cb_qa_longtail_gland": "resin_sac",
    "cb_ss_ticking_feather": "phantom_lace", "cb_ss_evening_chip": "vent_glass", "cb_ss_dry_wick": "ember_tin_dim",
    "cb_lb_flame_wax": "mote_gold", "cb_lb_page_scrap": "cinder_script", "cb_lb_red_cork": "scarlet_letter",
    "cb_oo_square_nails": "finger_bone", "cb_oo_red_tabard": "hide_russet", "cb_oo_good_blue": "living_seed",
    "cb_rc_glass_thorn": "jadefire_horn", "cb_rc_dance_card": "order_slips", "cb_rc_glass_tooth": "scale_red",
    "cb_lt_cold_light": "wisp_jar", "cb_lt_slime_jar": "lead_jar_grey", "cb_lt_old_buckle": "gear",
}
ITEM_ICONS.update({      # Thunvald (28 Dec 2026)
    "cb_kon_night_ink_it": "vial_dust", "cb_kon_beetle_shine_it": "brass_fitting", "cb_kon_sentry_gloves_it": "hide_grey",
    "cb_sot_clean_feather_it": "finger_bone", "cb_sot_tenter_claw_it": "scale_blue", "cb_sot_hook_ring_it": "brass_fitting", "cb_hja_ray_barb_it": "bone_shard", "cb_hja_jelly_water_it": "sealed_jar_pale", "cb_hja_thunder_flake_it": "storm_cell",
    "cb_skv_ram_wool_it": "silk_spool", "cb_skv_ray_skin_it": "scale_pale", "cb_skv_sorted_metal_it": "brass_fitting", "cb_vdm_vulture_quills_it": "finger_bone", "cb_vdm_shed_antler_it": "jadefire_horn", "cb_vdm_wolf_fur_it": "hide_russet", "cb_snv_beetle_wings_it": "scale", "cb_snv_mead_sacs_it": "vial_dust", "cb_snv_stook_twine_it": "silk_spool", "cb_kvf_moth_silk_it": "phantom_lace", "cb_kvf_eel_fat_it": "sealed_jar", "cb_kvf_heron_plumes_it": "phantom_lace", "cb_bsk_lynx_fur_it": "hide_grey", "cb_bsk_wolf_tallow_it": "pearl", "cb_bsk_bark_paper_it": "order_slips", "cb_hgl_candle_ends_it": "ember_tin_dim", "cb_hgl_owl_down_it": "phantom_lace", "cb_hgl_adder_skins_it": "hide_green", "cb_rgn_croc_ferns_it": "living_seed", "cb_rgn_frog_oil_it": "vial_green", "cb_rgn_ape_figs_it": "resin_sac", "cb_hlm_crab_plate_it": "scale_red", "cb_hlm_shield_rims_it": "gear", "cb_hlm_eagle_quills_it": "finger_bone", "cb_stm_scorpion_sting_it": "bone_shard", "cb_stm_jackal_powder_it": "hide_grey", "cb_stm_borrowed_face_it": "songstone", "cb_trd_ram_fleece_it": "storm_cell", "cb_trd_lizard_scales_it": "scale_red", "cb_trd_cat_whisker_it": "vent_glass", "cb_myr_owl_lamp_it": "wisp_jar", "cb_myr_midge_jars_it": "lead_jar", "cb_myr_hog_bristle_it": "hide_dark", "cb_glo_glass_shell_it": "vent_glass", "cb_glo_wasp_cider_it": "sealed_jar", "cb_glo_warm_embers_it": "ember_tin", "cb_nor_shed_antler_it": "jadefire_horn", "cb_nor_moth_dust_it": "vial_dust", "cb_nor_mammoth_wool_it": "hide", "cb_isb_cut_rope_it": "silk_spool", "cb_isb_badger_honey_it": "resin_sac", "cb_isb_goat_bells_it": "brass_fitting", "cb_dyp_bat_wool_it": "hide_grey", "cb_dyp_spider_line_it": "silk_spool", "cb_dyp_ceiling_cheese_it": "sealed_jar_pale"})


def zone_dailies(bad, gold, exp, fights):
    quests, drops = [], {}
    creatures = set(json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"])
    where = _encounter_index()
    names = {}
    for zkey, z in C.ZONES.items():
        names[zkey] = z["name"]
        if len(z["sets"]) < 3:
            bad.append(f"{zkey}: three sets at least (Kyle: about fifteen a zone)")
        for si, st in enumerate(z["sets"]):
            if len(st) != 5:
                bad.append(f"{zkey} set {si}: a set is five dailies")
            if sum(1 for d in st if d.get("group")) != 1:
                bad.append(f"{zkey} set {si}: one group quest to a set")
            # Kyle, 3 Dec 2026: "1 elite (rare), 2 kill quests, 1 gather (like...loot from body quests) and 1 other"
            def _kind(d):
                ts = {o["type"] for o in d["objectives"]}
                return "elite" if d.get("group") else "gather" if "fetch" in ts else "kill" if ts == {"kill"} else "other"
            mix = sorted(_kind(d) for d in st)
            if mix != ["elite", "gather", "kill", "kill", "other"]:
                bad.append(f"{zkey} set {si}: the set is {mix}, not one elite, two kills, one gather and one other")
            for slot, d in enumerate(st):
                w = f"{zkey}/{d['id']}"
                bad += B._text_problems(f"{w} desc", d["desc"])
                if len(B._sentences(d["desc"])) < 4:
                    bad.append(f"{w}: a notice wants four sentences at least")
                for k in ("accept", "done"):
                    bad += B._text_problems(f"{w} {k}", d[k])
                kills = [o for o in d["objectives"] if o["type"] == "kill"]
                if kills and not d.get("group") and len(kills) < 4:
                    bad.append(f"{w}: a kill notice covers four or five kinds (Kyle)")
                objs = []
                for o in d["objectives"]:
                    o = dict(o)
                    if not o.get("label"):
                        bad.append(f"{w}: every objective carries a label")
                    if o["type"] == "explore":
                        zm, _pm = _world_once()
                        t = B._tilemap(zm, o["target"])
                        mid = B._sub_spot(t, o.pop("sub")) if t is not None else None
                        if mid is None:
                            bad.append(f"{w}: no such place in {o['target']}")
                        else:
                            o["target_x"], o["target_y"] = mid
                        o["target"] = zone_key(o["target"])
                    if o["type"] in ("kill", "kill_boss"):
                        for t in [o["target"]] + o.get("alt_targets", []):
                            if t not in creatures:
                                bad.append(f"{w}: no creature {t}")
                            elif t not in where.get(zone_key(o["zone"]), set()):
                                bad.append(f"{w}: {t} doesn't live in {o['zone']}")
                        o["zone"] = zone_key(o["zone"])
                    objs.append(o)
                f = d.get("fight")
                if f:
                    zm, _pm = _world_once()
                    t = B._tilemap(zm, f["zone"])
                    at = B._sub_spot(t, f["sub"]) if t is not None else None
                    if at is None:
                        bad.append(f"{w}: no spot for the fight in {f['sub']}")
                    else:
                        for wave in f["waves"]:
                            for c in wave:
                                if c not in creatures:
                                    bad.append(f"{w}: fight wave has no creature {c}")
                        for k in ("intro", "won", "where"):
                            bad += B._text_problems(f"{w} fight {k}", f[k])
                        for j, b in enumerate(f["between"]):
                            bad += B._text_problems(f"{w} fight between {j}", b)
                        if len(f["between"]) != len(f["waves"]) - 1:
                            bad.append(f"{w}: one line between each pair of waves")
                        fights[f["id"]] = {"zone": f["zone"], "at": list(at), "radius": 3, "level": f["level"],
                                           "scales": False, "waves": f["waves"], "intro": f["intro"],
                                           "between": f["between"], "won": f["won"], "objective": f["id"],
                                           "where": f["where"], "callboard": True}
                for iid, (nm, desc, sources) in d.get("items", {}).items():
                    bad += B._text_problems(f"{w} item {iid}", desc)
                    icon = "cb_" + ITEM_ICONS.get(iid, "")
                    if iid not in ITEM_ICONS or not (ROOT / "assets/icons/quest_items" / f"{icon}.png").exists():
                        bad.append(f"{w}: {iid} has no icon (ITEM_ICONS)")
                    for c in sources:
                        if c not in creatures:
                            bad.append(f"{w}: {c} can't drop {iid}, it doesn't exist")
                        drops.setdefault(c, []).append({"item_id": iid, "name": nm, "category": "quest", "icon_id": icon,
                                                        "description": desc, "chance": 0.75, "callboard": True})
                first_zone = next((o.get("zone") or o.get("target") for o in objs
                                   if o["type"] in ("kill", "kill_boss", "explore")), zkey)
                kind = "group" if d.get("group") else "zone"
                quests.append(dict(
                    quest_id=d["id"], title=d["title"], giver_npc_id="callboard", turn_in_npc_id="callboard",
                    zone=zone_key(first_zone), level_min=LEVEL, level_max=LEVEL, description=d["desc"],
                    objectives=objs, accept_text=d["accept"], turn_in_text=d["done"], repeatable=True,
                    reward_gold=int(gold * (0.8 if kind == "group" else 0.5)), reward_exp=0,
                    callboard={"tab": "zone", "zone": zkey, "set": si, "slot": slot, "group": bool(d.get("group")),
                               "marks": MARKS[kind]}))
    return quests, drops, names


def _craft_pools():
    """Each crafting trade's trainer recipes, low (skill 25-125) and high (225 and up), as (rid, recipe, target)."""
    from world.recipe_manager import _load_all_recipes
    recipes = _load_all_recipes()
    pools = {}
    for trade in CRAFT_TRADES:
        mine = []
        for rid, (p, r) in sorted(recipes.items()):
            out = r.get("output") or {}
            kind = out.get("kind")
            if p != trade or r.get("source", "trainer") != "trainer" or rid.startswith("_") or "kit" in rid:
                continue
            if kind in ("armor", "weapon", "fixed"):
                target = "gear:" + ((out.get("item") or {}).get("name") or r.get("name"))
            elif kind == "consumable" and out.get("consumable_id"):
                target = "con:" + out["consumable_id"]
            elif kind == "material" and out.get("material_id") and "upgrade" not in out["material_id"]:
                target = "mat:" + out["material_id"]
            else:
                continue
            mine.append((rid, r, target))
        # one target, one recipe: two recipes making the same thing would make one order look like two
        seen, uniq = set(), []
        for row in mine:
            if row[2] not in seen:
                seen.add(row[2])
                uniq.append(row)

        def sk(row):
            return int(row[1].get("skill_required", 0))
        pools[trade] = {"low": [x for x in uniq if 25 <= sk(x) <= 125], "high": [x for x in uniq if sk(x) >= 225]}
    return pools


def _how_many(rng, recipe, band):
    """Kyle, 3 Dec 2026: "1 turn in will be anywhere between 2 to 8"."""
    gear = (recipe.get("output") or {}).get("kind") in ("armor", "weapon", "fixed")
    if band == "low":
        return rng.randint(4, 8) if gear else rng.randint(6, 8)
    return rng.randint(2, 4) if gear else rng.randint(3, 6)


def _item_name(recipe):
    out = recipe.get("output") or {}
    return (out.get("item") or {}).get("name") or recipe["name"]


def _goods_line(rows):
    """'6 Linen Tunic, 4 Heavy Mithril Gauntlet and 20 Thorium Ore'."""
    bits = [f"{n} {name}" for name, n in rows]
    return bits[0] if len(bits) == 1 else ", ".join(bits[:-1]) + " and " + bits[-1]


FILL = ("Make them or buy them, then hand them in at any board. The board takes them out of your bags when you do, so "
        "keep the ones you're wearing out of it.")


def craft_dailies(bad, gold, exp, pools):
    """Every crafting trade: five low orders and five high, and a two-thing order in each band. Anyone can take any of
    them (Kyle: "no crafting is hidden even if you don't own it"): an order is filled with the goods, made or bought."""
    quests = []
    rng = random.Random(1203)
    gear_recipes = {}
    for trade in CRAFT_TRADES:
        low, high = pools[trade]["low"], pools[trade]["high"]
        if len(low) < 7 or len(high) < 7:
            bad.append(f"crafting: {trade} hasn't seven recipes in each band ({len(low)} low, {len(high)} high)")
            continue
        for rid, r, target in low + high:
            if target.startswith("gear:"):
                gear_recipes[target[5:]] = rid
        # Kyle, 3 Dec 2026: "don't hold back with professions": five low orders and five high for every trade
        for band, pool in (("low", low), ("high", high)):
            picks = rng.sample(pool, 7)
            for rid, r, target in picks[:5]:
                count = _how_many(rng, r, band)
                item = _item_name(r)
                title_p, notice_p = rng.choice(C.CRAFT_NOTICES)
                desc = notice_p.format(n=count, item=item, who=rng.choice(C.CRAFT_POSTERS[trade]))
                bad += B._text_problems(f"craft {rid} desc", desc)
                quests.append(dict(
                    quest_id=f"cbc_{trade}_{rid}", title=title_p.format(item=item), giver_npc_id="callboard",
                    turn_in_npc_id="callboard", zone="orgrimmar", level_min=LEVEL, level_max=LEVEL, description=desc,
                    objectives=[{"type": "fetch", "target": target, "count": count,
                                 "label": f"{item} ({trade.capitalize()})"}],
                    accept_text=f"{FILL} The recipe takes {trade} at {r.get('skill_required', 0)}.",
                    turn_in_text=rng.choice(C.CRAFT_DONE), repeatable=True, reward_gold=int(gold * 0.5),
                    reward_exp=0,
                    callboard={"tab": "craft", "trade": trade, "band": band, "marks": MARKS["craft"]}))
            # and one order a band that wants two things made
            parts = [(rid, r, target, _how_many(rng, r, band)) for rid, r, target in picks[5:7]]
            title_p, notice_p = rng.choice(C.CRAFT_PAIR_NOTICES)
            desc = notice_p.format(a=f"{parts[0][3]} {_item_name(parts[0][1])}",
                                   b=f"{parts[1][3]} {_item_name(parts[1][1])}",
                                   who=rng.choice(C.CRAFT_POSTERS[trade]))
            bad += B._text_problems(f"craft pair {trade} {band} desc", desc)
            quests.append(dict(
                quest_id=f"cbc_{trade}_pair_{band}", title=title_p.format(short=_item_name(parts[0][1])),
                giver_npc_id="callboard", turn_in_npc_id="callboard", zone="orgrimmar", level_min=LEVEL,
                level_max=LEVEL, description=desc,
                objectives=[{"type": "fetch", "target": t, "count": c,
                             "label": f"{_item_name(r)} ({trade.capitalize()})"} for rid, r, t, c in parts],
                accept_text=FILL, turn_in_text=rng.choice(C.CRAFT_DONE), repeatable=True,
                reward_gold=int(gold * 0.8), reward_exp=0,
                callboard={"tab": "craft", "trade": trade, "band": band, "pair": True, "marks": MARKS["pair"]}))
    return quests, gear_recipes


def _bundle(bad, rng, kind, qid, tab, rows, gold, exp, marks, trade=None):
    """rows: [(target, count, name, trade)]."""
    title_p, notice_p = rng.choice(C.BUNDLE_NOTICES[kind])
    who = rng.choice(C.BUNDLE_POSTERS)
    short = who
    for lead in ("the ", "an ", "a "):
        if short.startswith(lead):
            short = short[len(lead):]
    fields = dict(list=_goods_line([(n, c) for _t, c, n, _tr in rows]), who=who,
                  who_short=short.split("'")[0].title(), trade=trade or "", Trade=(trade or "").capitalize())
    desc = notice_p.format(**fields)
    bad += B._text_problems(f"bundle {qid} desc", desc)
    return dict(
        quest_id=qid, title=title_p.format(**fields), giver_npc_id="callboard", turn_in_npc_id="callboard",
        zone="orgrimmar", level_min=LEVEL, level_max=LEVEL, description=desc,
        objectives=[{"type": "fetch", "target": t, "count": c, "label": f"{n} ({tr.capitalize()})"}
                    for t, c, n, tr in rows],
        accept_text=FILL + " A bundle goes in whole or not at all.", turn_in_text=rng.choice(C.BUNDLE_DONE),
        repeatable=True, reward_gold=int(gold * 2.0), reward_exp=0,
        callboard={"tab": tab, "bundle": kind, "band": "bundle", "trade": trade, "marks": marks})


def bundles(bad, gold, exp, craft_pools, gather_pools):
    """The big ones: Master Crafter (three high orders in one trade), Jack of All Trades (three trades in one bundle),
    the Mixed Bundle (made and gathered together), Master Gatherer and the Provisioner's Bundle."""
    rng = random.Random(1205)
    out = []
    trades = [t for t in CRAFT_TRADES if len(craft_pools[t]["high"]) >= 3]
    for trade in trades:
        rows = [(t, _how_many(rng, r, "high"), _item_name(r), trade) for _rid, r, t in
                rng.sample(craft_pools[trade]["high"], 3)]
        out.append(_bundle(bad, rng, "master_craft", f"cbb_master_{trade}", "craft", rows, gold, exp,
                           MARKS["master_craft"], trade))
    for i in range(8):
        rows = []
        for trade in rng.sample(trades, 3):
            band = "high" if rng.random() < 0.6 else "low"
            _rid, r, t = rng.choice(craft_pools[trade][band])
            rows.append((t, _how_many(rng, r, band), _item_name(r), trade))
        out.append(_bundle(bad, rng, "jack", f"cbb_jack_{i + 1}", "craft", rows, gold, exp, MARKS["jack"]))
    gtrades = [t for t in GATHER_TRADES if gather_pools[t]["high"]]
    for i in range(6):
        rows = []
        for trade in rng.sample(trades, 2):
            _rid, r, t = rng.choice(craft_pools[trade]["high"])
            rows.append((t, _how_many(rng, r, "high"), _item_name(r), trade))
        for trade in rng.sample(gtrades, 2):
            mid, name = rng.choice(gather_pools[trade]["high"])
            rows.append(("mat:" + mid, GATHER_COUNTS[trade][1], name, trade))
        out.append(_bundle(bad, rng, "mixed", f"cbb_mixed_{i + 1}", "craft", rows, gold, exp, MARKS["mixed"]))
    for trade in gtrades:
        pool = gather_pools[trade]["high"]
        if len(pool) < 2:
            continue
        rows = [("mat:" + mid, GATHER_COUNTS[trade][1] + rng.randint(2, 8), name, trade)
                for mid, name in rng.sample(pool, min(3, len(pool)))]
        out.append(_bundle(bad, rng, "master_gather", f"cbb_gmaster_{trade}", "gather", rows, gold, exp,
                           MARKS["master_gather"], trade))
    for i in range(6):
        rows = []
        for trade in rng.sample(gtrades, min(4, len(gtrades))):
            mid, name = rng.choice(gather_pools[trade]["high"])
            rows.append(("mat:" + mid, GATHER_COUNTS[trade][1], name, trade))
        out.append(_bundle(bad, rng, "provisioner", f"cbb_provisioner_{i + 1}", "gather", rows, gold, exp,
                           MARKS["provisioner"]))
    return out


#: gathering orders: how many of a thing, by trade and band
GATHER_COUNTS = {"mining": (20, 12), "herbalism": (20, 12), "woodcutting": (20, 12), "fishing": (15, 10),
                 "skinning": (12, 10)}
#: leathers off beasts (entities/skinning_drops.py), the classic backbone, which drops everywhere at those levels
SKIN = {"low": ["leather_light", "leather_medium", "leather_heavy"], "high": ["leather_thick", "leather_rugged"]}


GATHER_TRADES = ("mining", "herbalism", "skinning", "fishing", "woodcutting")


def _gather_pools():
    """Raw goods by gathering trade: low ones from the 1-35 zones and high ones from the 50-60 zones, each found in
    at least two zones' node pools so nobody's sent to a single corner of the world. [(material_id, name)]."""
    from world.zone_keys import zone_key as zk
    mats = json.loads(MATS.read_text(encoding="utf-8"))["materials"]
    pools = json.loads((ROOT / "data/gathering/node_pools.json").read_text(encoding="utf-8"))["zones"]
    raw = json.loads((ROOT / "data/zones/zone_levels.json").read_text(encoding="utf-8"))["zones"]
    levels = {zk(k): v for k, v in raw.items()}
    from world.hidden_zones import is_hidden
    hidden = {zk(n) for n in raw if is_hidden(n)}       # never send anyone to a hidden zone, even for ore
    where = collections.defaultdict(lambda: {"low": set(), "high": set()})
    for z, p in pools.items():
        lv = levels.get(z)
        if not lv or z in hidden:
            continue
        band = "low" if lv[1] <= 35 else ("high" if lv[0] >= 50 else None)
        if band is None:
            continue
        for m in (p.get("table") or {}):
            where[m][band].add(z)
        for m in ((p.get("fishing") or {}).get("table") or {}):
            where[m][band].add(z)
    prefix = {"mining": "ore_", "herbalism": "herb_", "woodcutting": "wood_", "fishing": "fish_"}
    out = {}
    for trade in GATHER_TRADES:
        out[trade] = {}
        for band in ("low", "high"):
            if trade == "skinning":
                ids = SKIN[band]
            else:
                ids = sorted(m for m, w in where.items() if m.startswith(prefix[trade]) and m in mats
                             and len(w[band]) >= 2 and not (band == "low" and w["high"]))
            out[trade][band] = [(m, mats[m]["name"]) for m in ids if m in mats]
    return out


def gather_dailies(bad, gold, exp, pools):
    rng = random.Random(1204)
    quests = []
    for trade in GATHER_TRADES:
        for band in ("low", "high"):
            pool = pools[trade][band]
            if len(pool) < 2:
                bad.append(f"gathering: {trade} {band} has only {len(pool)} goods found in two zones")
                continue
            base = GATHER_COUNTS[trade][0 if band == "low" else 1]
            for mid, item in rng.sample(pool, min(4, len(pool))):
                n = base + rng.choice((-2, 0, 0, 2, 4))
                title_p, notice_p = rng.choice(C.GATHER_NOTICES)
                desc = notice_p.format(n=n, item=item, who=rng.choice(C.GATHER_POSTERS[trade]))
                bad += B._text_problems(f"gather {mid} desc", desc)
                quests.append(dict(
                    quest_id=f"cbg_{trade}_{mid}", title=title_p.format(item=item), giver_npc_id="callboard",
                    turn_in_npc_id="callboard", zone="orgrimmar", level_min=LEVEL, level_max=LEVEL,
                    description=desc,
                    objectives=[{"type": "fetch", "target": "mat:" + mid, "count": n,
                                 "label": f"{item} ({trade.capitalize()})"}],
                    accept_text=("Gather them wherever they grow, swim or lie, or buy them, then hand the load in at "
                                 "any board. The board takes them out of your bags when you do."),
                    turn_in_text=rng.choice(C.GATHER_DONE), repeatable=True, reward_gold=int(gold * 0.5),
                    reward_exp=0,
                    callboard={"tab": "gather", "trade": trade, "band": band, "marks": MARKS["gather"]}))
    return quests


def dungeon_dailies(bad, gold, exp):
    from world.atlas import build_catalogue
    from world import heroic
    quests = []
    rng = random.Random(2026)
    cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    for run in build_catalogue():
        if run.get("hidden") or not run.get("bosses") or not heroic.is_heroic_dungeon(run["run"]):
            continue
        # the last boss the run always has: a heroic-only boss is listed after it and isn't the end of the run
        ends = [b for b in run["bosses"] if (cre.get(b) or {}).get("is_boss") and not (cre.get(b) or {}).get("heroic_only")]
        if not ends:
            continue
        boss = ends[-1]
        dname = run["run"]
        title_p, notice_p, done_p = rng.choice(C.DUNGEON_NOTICES)
        desc = notice_p.format(dungeon=dname, boss=boss)
        bad += B._text_problems(f"dungeon {dname} desc", desc)
        qid = "cbd_" + zone_key(dname)
        quests.append(dict(
            quest_id=qid, title=title_p.format(dungeon=dname), giver_npc_id="callboard", turn_in_npc_id="callboard",
            zone=zone_key(dname), level_min=LEVEL, level_max=LEVEL, description=desc,
            objectives=[{"type": "kill_boss", "target": boss, "count": 1, "heroic": True,
                         "label": f"Defeat {boss} on a heroic run of {dname}"}],
            accept_text=(f"Choose Heroic at the door of {dname}. Only a heroic run counts, and only {boss}, at the "
                         f"end of it."),
            turn_in_text=done_p.format(dungeon=dname, boss=boss), repeatable=True, reward_gold=int(gold * 1.5),
            reward_exp=0, callboard={"tab": "dungeon", "dungeon": dname, "marks": MARKS["dungeon"]}))
    if len(quests) < 4:
        bad.append(f"dungeons: only {len(quests)} heroic dungeons found")
    return quests


def timewalk_dailies(bad, gold, exp):
    """One per dungeon in the timewalking pool: its last boss down on a timewalking run (world/timewalking.py). The
    board shows the day's two or three (world/callboard.today)."""
    from world.atlas import build_catalogue
    from world import timewalking
    quests = []
    rng = random.Random(4122026)
    cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    by_run = {r["run"]: r for r in build_catalogue()}
    for dname, level in sorted(timewalking.pool().items()):
        run = by_run.get(dname) or {}
        bosses = [b for b in (run.get("bosses") or [])
                  if (cre.get(b) or {}).get("is_boss") and not (cre.get(b) or {}).get("heroic_only")]   # never on a timewalk
        if not bosses:
            bad.append(f"timewalking {dname}: no boss to end on")
            continue
        boss = bosses[-1]
        title_p, notice_p, done_p = rng.choice(C.TIMEWALK_NOTICES)
        desc = notice_p.format(dungeon=dname, boss=boss, level=level)
        bad += B._text_problems(f"timewalking {dname} desc", desc)
        done = done_p.format(dungeon=dname, boss=boss, level=level)
        bad += B._text_problems(f"timewalking {dname} done", done)
        quests.append(dict(
            quest_id="cbt_" + zone_key(dname), title=title_p.format(dungeon=dname, boss=boss, level=level),
            giver_npc_id="callboard", turn_in_npc_id="callboard", zone=zone_key(dname), level_min=LEVEL,
            level_max=LEVEL, description=desc,
            objectives=[{"type": "kill_boss", "target": boss, "count": 1, "timewalk": True,
                         "label": f"Defeat {boss} on a timewalking run of {dname}"}],
            accept_text=(f"Choose Timewalking at the door of {dname}. Only a timewalking run counts, and every boss "
                         f"on it pays Waymarks as well."),
            turn_in_text=done, repeatable=True, reward_gold=int(gold * 1.5), reward_exp=0,
            callboard={"tab": "timewalk", "dungeon": dname, "level": level, "marks": MARKS["timewalk"]}))
    if len(quests) < 20:
        bad.append(f"timewalking: only {len(quests)} dungeons in the pool")
    return quests


_WORLD = []


def _world_once():
    if not _WORLD:
        _WORLD.append(B._world())
    return _WORLD[0]


def _board_art(town):
    art = f"assets/buildings/cb_board_{BOARD_ART.get(town, '')}.png"
    return art if (ROOT / art).exists() else BOARD_PROP


def _under_buildings(t):
    """The tiles a building's picture covers: nothing of ours stands there (tools/qa_npcs_clear_of_props.py)."""
    from world import npc_clearance as NC
    return {(x, y) for lm in t.landmarks if NC.is_building(lm)
            for x in range(lm["anchor_x"], lm["anchor_x"] + lm["width_tiles"])
            for y in range(lm["anchor_y"], lm["anchor_y"] + lm["height_tiles"]) if NC.covered(lm, x, y) >= 0.3}


def _keeps(t, at, taken):
    """Where it already stands is still good: open ground with nobody else on it and no building over it."""
    return at[0] is not None and t.is_walkable(*at) and at not in taken


def boards(bad):
    zm, pm = _world_once()
    amb = json.loads(AMBIENT.read_text(encoding="utf-8"))
    vendors = json.loads(VENDORS.read_text(encoding="utf-8"))["vendors"]
    by_id = {r["npc_id"]: r for r in amb["npcs"]}
    for v in vendors:
        by_id.setdefault(v.get("vendor_id"), v)
    placed = []
    for town, anchor in BOARD_TOWNS.items():
        t = B._tilemap(zm, town)
        if t is None:
            bad.append(f"board: no town {town}")
            continue
        k = zone_key(town)
        nid = "callboard_" + k
        a = by_id.get(anchor) if anchor else None
        x, y = (a["x"] + 3, a["y"] + 2) if a else (t.width // 2, t.height // 2)
        occ = {(r["x"], r["y"]) for r in amb["npcs"] if zone_key(str(r.get("zone", ""))) == k and r["npc_id"] != nid}
        occ |= {(v["x"], v["y"]) for v in vendors if zone_key(str(v.get("zone", ""))) == k}
        portals = {(px, py) for (z, px, py) in pm._lookup if zone_key(z) == k}
        occ |= _under_buildings(t)
        if nid in by_id and _keeps(t, (by_id[nid]["x"], by_id[nid]["y"]), occ):
            spot = (by_id[nid]["x"], by_id[nid]["y"])
        else:
            spot = B._near_free(t, x, y, occ, portals)
        if spot is None:
            bad.append(f"board: no free tile in {town}")
            continue
        placed.append({"npc_id": nid, "name": "Callboard", "zone": k, "x": spot[0], "y": spot[1],
                       "greeting": BOARD_GREETING + " " + BOARD_LOCAL[town], "prop": _board_art(town), "facing": "down", "is_callboard": True,
                       "callboard": True})
    qms = []
    for town, (vid, name, race, gender, var, anchor, greet) in QUARTERMASTERS.items():
        t = B._tilemap(zm, town)
        k = zone_key(town)
        a = by_id.get(anchor) if anchor else None
        board = next((p for p in placed if p["zone"] == k), None)
        x, y = (board["x"] + 2, board["y"]) if board else ((a["x"] + 5, a["y"]) if a else (t.width // 2, t.height // 2))
        occ = {(r["x"], r["y"]) for r in amb["npcs"] if zone_key(str(r.get("zone", ""))) == k}
        occ |= {(v["x"], v["y"]) for v in vendors if zone_key(str(v.get("zone", ""))) == k and v["vendor_id"] != vid}
        occ |= {(p["x"], p["y"]) for p in placed if p["zone"] == k}
        portals = {(px, py) for (z, px, py) in pm._lookup if zone_key(z) == k}
        occ |= _under_buildings(t)
        now = by_id.get(vid)
        spot = (now["x"], now["y"]) if now and _keeps(t, (now["x"], now["y"]), occ) else B._near_free(t, x, y, occ, portals)
        if spot is None:
            bad.append(f"quartermaster: no free tile in {town}")
            continue
        bad += B._text_problems(f"{vid} greeting", greet)
        qms.append((vid, name, race, gender, var, k, spot, greet))
    return placed, qms, amb


#: THE PACE (Kyle, 3 Dec 2026: "It should take time to buy things, logically"; he chose: a heirloom piece in about two or
#: three days of dailies, a Codex in about a week, the best mounts in one to two weeks). A player working three or
#: four zones' boards earns about 120 Waymarks a day; the Collection's own gold price sets the order within a kind.
PACE = {"heirloom": 3.5, "mount": 4.0, "form": 3.0, "title": 3.0, "tome": 3.0, "travel": 3.0, "service": 3.0}
KIT_PACE = 2.5
MOUNT_FLOOR = 250
#: the shelf's tabs (vendor_screen: a tabbed shelf, each thing's tab from tab_by_id)
TABS = [["heirlooms", "Heirlooms"], ["recipes", "Recipes"], ["mounts", "Mounts & Pets"], ["looks", "Looks & Titles"],
        ["travel", "Travel & Tomes"], ["recruits", "Recruits"], ["workshop", "Workshop"]]
TAB_OF_KIND = {"heirloom": "heirlooms", "mount": "mounts", "form": "looks", "title": "looks", "tome": "travel",
               "travel": "travel", "service": "travel"}
#: the Waymark goods (world/waymark_goods.py) and what they cost
GOODS = {"shared_feast": ("recruits", 40), "bundle_of_letters": ("recruits", 120),
         "story_by_the_fire": ("recruits", 30), "craftsman_codex_waymark": ("workshop", 500)}


def _recipe_price(skill):
    """Waymarks for a pattern by the skill it wants: a day of dailies for a mid one, about three for the top."""
    return 60 if skill < 200 else 120 if skill < 250 else 200 if skill < 300 else 300


def waymark_recipes():
    """THE RECIPES (Kyle: "it'll be mostly crafting recipes"): every pattern that drops from a rare creature, skill 100
    and up, never epic. Not the exclusive finds or the caches' patterns (world/recipe_finds: found, never bought),
    nor secret sellers', reputation, specialisation, heroic or Pathfinder patterns. A copy bought here is bound
    (Item.waymark_bound); the creature's own copy still trades."""
    from world.recipe_manager import _load_all_recipes
    finds = json.loads((ROOT / "data/professions/recipe_finds.json").read_text(encoding="utf-8"))
    keep_out = set(finds.get("exclusive", [])) | set(finds.get("caches", {}).values())
    out = []
    for rid, (prof, r) in sorted(_load_all_recipes().items()):
        if r.get("source") != "drop" or rid in keep_out:
            continue
        if rid.startswith(("secret_", "rep_", "spc_", "heroic_", "path_")):
            continue
        skill = r.get("skill_required") or 0
        outp = r.get("output") if isinstance(r.get("output"), dict) else {}
        if skill < 100 or outp.get("rarity") == "epic":
            continue
        out.append((rid, _recipe_price(skill)))
    return out


def shelf():
    col = json.loads((ROOT / "data/collection/collectables.json").read_text(encoding="utf-8"))["collectables"]
    sells, prices, tabs = [], {}, {}

    def marks_for(copper, kind):
        base = max(10, min(400, int(round(copper / 20000 / 5.0)) * 5))
        n = int(round(base * PACE.get(kind, 3.0) / 5.0)) * 5
        # a mount is never pocket change, even a recoloured wolf: about two days for the cheapest
        return max(n, MOUNT_FLOOR) if kind == "mount" else n
    picks = [e for e in col if e["kind"] == "heirloom"]
    picks += [e for e in col if e["kind"] == "mount" and not e.get("found_only") and not e.get("source")][:12]
    picks += [e for e in col if e["kind"] == "form" and e.get("rarity") in ("rare", "epic")
              and not e.get("found_only") and not e.get("source")][:16]
    picks += [e for e in col if e["kind"] == "title" and not e.get("found_only") and not e.get("source")][:24]
    picks += [e for e in col if e["kind"] in ("tome", "travel", "service")]
    for e in picks:
        sid = "collection:" + e["id"]
        sells.append(sid)
        prices[sid] = marks_for(e.get("price") or 0, e["kind"])
        tabs[sid] = TAB_OF_KIND.get(e["kind"], "mounts")
    for rid, n in waymark_recipes():
        sells.append(rid)
        prices[rid] = n
        tabs[rid] = "recipes"
    for gid, (tab, n) in GOODS.items():
        sells.append(gid)
        prices[gid] = n
        tabs[gid] = tab
    # (no upgrade kits since 4 Dec 2026, Kyle: "no upgrade kits" - crafters make them, and marks shouldn't buy gold)
    return sells, prices, tabs


def write_mark():
    raw = MATS.read_text(encoding="utf-8")
    if json.loads(raw)["materials"].get(MARK) == MARK_DEF:
        return
    if f'"{MARK}"' in raw:
        # renamed or reworded (the Waymark, 3 Dec 2026): replace the entry where it stands
        old = json.loads(raw)["materials"][MARK]
        old_block = json.dumps({MARK: old}, indent=2, ensure_ascii=False)[1:-1].strip("\n")
        new_block = json.dumps({MARK: MARK_DEF}, indent=2, ensure_ascii=False)[1:-1].strip("\n")
        old_block = "\n".join("  " + line for line in old_block.splitlines())
        new_block = "\n".join("  " + line for line in new_block.splitlines())
        if old_block not in raw:
            raise SystemExit(f"{MARK} is in materials.json in an unexpected shape; edit it there")
        MATS.write_text(raw.replace(old_block, new_block, 1), encoding="utf-8")
        json.loads(MATS.read_text(encoding="utf-8"))
        return
    block = json.dumps({MARK: MARK_DEF}, indent=2, ensure_ascii=False)[1:-1].strip("\n")
    block = "\n".join("  " + line for line in block.splitlines())
    anchor = '  "materials": {\n'
    assert anchor in raw
    MATS.write_text(raw.replace(anchor, anchor + block + ",\n", 1), encoding="utf-8")
    json.loads(MATS.read_text(encoding="utf-8"))


def write_icons():
    """The mark's two pictures: the Frontier Mark's, struck in tin (a cool silver-blue) so the two never mix."""
    from PIL import Image, ImageEnhance
    for src, dst in (("assets/gathering_nodes/reagents/frontier_mark.png", f"assets/gathering_nodes/reagents/{MARK}.png"),
                     ("assets/icons/ui/frontier_mark.png", f"assets/icons/ui/{MARK}.png")):
        im = Image.open(ROOT / src).convert("RGBA")
        r, g, b, a = im.split()
        grey = Image.merge("RGB", (r, g, b)).convert("L")
        tin = Image.merge("RGB", (grey.point(lambda v: int(v * 0.82)), grey.point(lambda v: int(v * 0.9)),
                                  grey.point(lambda v: min(255, int(v * 1.08) + 8))))
        tin = ImageEnhance.Contrast(tin).enhance(1.15)
        out = Image.merge("RGBA", (*tin.split(), a))
        out.save(ROOT / dst)


def main():
    check = "--check" in sys.argv
    bad = []
    gold, exp = _pay()
    fights = {}
    zq, drops, names = zone_dailies(bad, gold, exp, fights)
    cpools, gpools = _craft_pools(), _gather_pools()
    cq, gear_recipes = craft_dailies(bad, gold, exp, cpools)
    gq = gather_dailies(bad, gold, exp, gpools)
    bq = bundles(bad, gold, exp, cpools, gpools)
    dq = dungeon_dailies(bad, gold, exp)
    tq = timewalk_dailies(bad, gold, exp)
    placed, qms, amb = boards(bad)
    ids = collections.Counter(q["quest_id"] for q in zq + cq + gq + bq + dq + tq)
    bad += [f"{i}: the id is used twice" for i, n in ids.items() if n > 1]
    if bad:
        print(f"FAILED ({len(bad)}) - fix the dailies, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    print(f"callboard: {len(zq)} zone dailies over {len(C.ZONES)} zones, {len(cq)} crafting, {len(gq)} gathering, {len(bq)} bundles, {len(dq)} dungeon, {len(tq)} timewalking, "
          f"{len(placed)} boards, {len(qms)} quartermasters")
    if check:
        return 0
    OUT.write_text(json.dumps({
        "_about": "Callboard dailies (world/callboard.py). Built by tools/build_callboard.py from "
                  "tools/callboard_content.py and the recipe books and the Atlas; edit those, not this.",
        "zones": names, "gear_recipes": gear_recipes, "quests": zq + cq + gq + bq + dq + tq}, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    dd = json.loads(DROPS.read_text(encoding="utf-8"))
    for c in list(dd["drops"]):
        dd["drops"][c] = [x for x in dd["drops"][c] if not x.get("callboard")]
        if not dd["drops"][c]:
            del dd["drops"][c]
    for c, rows in drops.items():
        dd["drops"].setdefault(c, []).extend(rows)
    DROPS.write_text(json.dumps(dd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    fd = json.loads(FIGHTS.read_text(encoding="utf-8"))
    fd["fights"] = {k: v for k, v in fd["fights"].items() if not v.get("callboard")}
    fd["fights"].update(fights)
    FIGHTS.write_text(json.dumps(fd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # only the town boards this script places: another system's board (the Horn's Bounty Board in Bloodhoof, built by
    # tools/build_mulgore_bounties.py) is a board too, and this line used to delete it (restored 11 and 17 Dec 2026)
    keep = [r for r in amb["npcs"] if not r.get("callboard") or r.get("npc_id") in OTHER_BOARDS]
    amb["npcs"] = keep + placed
    AMBIENT.write_text(json.dumps(amb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    vd = json.loads(VENDORS.read_text(encoding="utf-8"))
    sells, prices, tab_by_id = shelf()
    vd["vendors"] = [v for v in vd["vendors"] if not v["vendor_id"].startswith("cbq_")]
    for (vid, name, race, gender, var, k, spot, greet) in qms:
        vd["vendors"].append(dict(
            vendor_id=vid, name=name, zone=k, x=spot[0], y=spot[1], tile_sprite="npc", sells=sells,
            buys_from_player=False, faction="neutral", gear_level=60, sells_gear=False, race=race, gender=gender,
            appearance_variant=var, facing="down", greeting=greet,
            tabs=TABS, tab_by_id=tab_by_id,
            barter={"currency": MARK, "name": "Waymarks", "icon": MARK, "default": 20, "prices": prices}))
    VENDORS.write_text(json.dumps(vd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_mark()
    write_icons()
    print("written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
