#!/usr/bin/env python3
"""Writes data/items/quest_item_icons.json: quest item_id -> icon id.

Icons come from two sheets: qi_* (assets/icons/quest_items, claude/quest_item_icon_prompts.md) and vt_* (the vendor
trash sheet in assets/icons/vendor_trash).  LootItem looks this table up whenever a quest item is created without an
explicit icon_id (drops, quest grants and old saves all go through the same constructor).  Reusing one icon for many
items is intentional (hue shifts can come later).

    python3 tools/build_quest_item_icons.py      # rewrites the json and checks every icon file exists
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

GROUPS = {
    # Kyle's own art: Admiral Squawks' map (9 Dec 2026)
    "qi_squawks_map": "wc_tm_map",
    # documents
    "qi_letter": "keep_dispatch scarlet_dispatch sps_deserter_letter rennick_dispatch sep_dispatch uc_oswin_reply wc_count_halyna_letter wc_l7_letter wc_rts_letter wc_31_letter wc_ec_letter",
    "qi_scroll": "burning_blade_orders scarlet_battle_orders plaguemaster_formula uc_sennarath_scroll sp_rite_scroll wc_l7_orders wc_gt_writ",
    "qi_papers": "crusade_orders sps_scout_report cult_ledger_bundle uc_sable_report wc_post_packet wc_rts_bundle wc_gr_reviews wc_eb_receipt",
    "qi_page": "dig_ledger_page cult_ledger_page pd_surgeon_notes uc_groundskeeper_scrap sps_tome_page fen_logbook_page wc_rts_warning wc_tm_note wc_wed_song wc_dc_words",
    "qi_ledger": "highwayman_ledger pd_courtier_ledger sps_helbrim_ledger",
    "qi_journal": "pd_voss_codex sp_wl_journal wc_count_notebook wc_dc_logbook wc_rw_words",
    "qi_chart": "waterlogged_chart wc_post_table_item wc_rel_map wc_31_chart",
    "qi_ticket": "sps_ferry_ticket uc_muster_slip wc_fy_ticket wc_fy_bills",
    # keys, seals, tokens
    "qi_key_iron": "captured_farmer_shackle_key",
    "qi_key_brass": "sps_servitor_key",
    "qi_shackle": "fen_cur_collar",
    "qi_signet": "lordaeron_signet pd_noble_signet sp_crow_ring fen_noble_signet wc_wed_rings wc_wb_watch",
    "qi_ward_seal": "ward_seal_stone faols_seal_fragment sps_grave_token sps_gilnean_seal wc_l7_pass",
    "qi_dog_tag": "sps_deserter_tag wc_l7_tag",
    "qi_prayer_beads": "pilgrim_prayer_beads",
    "qi_coin_pouch": "cultist_hoarded_coin razormane_toll_pouch wc_wed_gold_ivory",
    # containers
    "qi_crate": "salvaged_caravan_crate salvaged_cargo_crate stolen_cargo sps_cargo_crate wc_l7_packet wc_rel_basket wc_eb_bells",
    "qi_strongbox": "waterlogged_strongbox wc_ec_violin wc_ec_mended",
    "qi_powder_keg": "bandit_powder_keg powder_charge",
    "qi_seed_sack": "trampled_grain_sack groldom_seed_sack sp_seed_sack",
    "qi_flask": "crude_sludge_sample pd_vat_tissue sps_marsh_sample wc_gr_bottle",
    "qi_vial": "pd_sump_vial uc_stray_vial sps_reagent_vial",
    "qi_clay_jar": "sep_spider_fat",
    "qi_egg": "sunscale_raptor_egg wc_re_egg wc_re_snap",
    # minerals and relics
    "qi_ore": "mesa_ore ragefire_ore_sample vein_core_sample wc_eb_filing",
    "qi_crystal": "spire_wind_crystal iceshard_fragment",
    "qi_amber": "hive_amber_shard sps_amber_resin",
    "qi_coral": "sturdy_reef_coral",
    "qi_tablet": "scourge_rune_shard sep_relic_shard wc_coal_runeplate",
    "qi_headstone": "weathered_grave_marker",
    "qi_heart_stone": "smouldering_imp_heart peat_heart",
    "qi_chalice": "grave_relic",
    # plants
    "qi_herbs": "sp_harrower_straw wc_31_chillies",
    "qi_petals": "sagewood_petal wc_wed_blossom",
    "qi_moss": "sp_grave_moss",
    "qi_pumpkin": "blighted_pumpkin sp_rotapple_core",
    "qi_seed_packet": "unburnt_seed_packet",
    "qi_wreath": "sep_wilted_wreath",
    "qi_dewleaf": "nightmare_dewdrop",
    "qi_root": "moonwell_root_sample",
    # tools and trophies
    "qi_horn": "sentinel_signal_horn hunters_horn_shard wc_dg_tooth wc_rw_horn",
    "qi_lantern": "sps_miner_lamp oil_pressure_gauge",
    "qi_harpoon": "fen_harpoon_head",
    "qi_pennant": "kolkar_warpennant wc_kt_kite",
    "qi_totem": "hexed_darkspear_totem kolkar_windseer_totem witchwing_hex_totem corrupted_furbolg_totem fang_totem_shard wc_ashpaw_totem wc_ashpaw_totem_wrapped",
    "qi_trophy_cord": "eel_hide_cord skinner_trophy_cord sps_alpha_tooth wc_l7_hardhat",
    "qi_gold_thread": "spun_gold_thread",
    # vendor-trash sheet icons that suit quest items
    "vt_feathers": "sunbaked_vulture_feather witchwing_feather razormane_quill_bundle thunderhawk_pinion harpy_roost_down",
    "vt_horn_chunk": "sunworn_horn",
    "vt_raw_hide": "quilboar_battle_hide sunscale_raptor_hide",
    "vt_tusk": "ceremonial_bristleback_tusk battleboar_tusk",
    "vt_chitin_plate": "hardened_silithid_chitin tunnel_guard_chitin",
    "vt_stinger": "silithid_stinger_barb sep_wasp_sting",
    "vt_silk_ball": "den_silk forest_spider_silk",
    "vt_shard": "fel_shard golem_core_shard ore_sprite_shard",
    "vt_pelt": "durotar_prowler_pelt sps_wolf_pelt",
    "vt_ash": "searing_ritual_ash",
    "vt_fish_scales": "tide_etched_scale",
    "vt_pearl": "tidecaller_pearl tide_touched_pearl naralex_dream_pearl oracle_pearl",
    "vt_bone": "hex_bone_shard giant_knucklebone sps_wight_bone sep_bone_marrow",
    "vt_thorn_vine": "tangle_vine_heart",
    "vt_shell": "snapper_shell_plate",
    "vt_geode": "rift_geode",
    "vt_seed_pod": "kraul_seed_pod",
    "vt_venom_gland": "slug_venom_gland venom_sac sp_venom_gland sp_wl_venomsac",
    "vt_broken_dagger": "dervish_curved_blade",
    "vt_spore_cap": "gloomcap_spore_sac",
    "vt_bark": "timberling_heartwood",
    "vt_ghost_vial": "wisp_light_essence",
    "vt_locket": "windrunner_family_locket tarnished_keepsake moldering_locket sep_cracked_locket sp_farmhand_locket",
    "vt_rags": "fel_imp_hoard_scrap stolen_village_scrap sps_quilt_scrap",
    "vt_sigil": "legion_brand_plate sps_cult_sigil",
    "vt_shroud": "tattered_burial_shroud",
    "vt_fang": "hydra_fang sp_slitherer_fang fen_moon_fang",
    "vt_egg_sac": "sp_skitter_sac",
    "vt_fur_tuft": "fen_banshee_lock",
    "hf_ticking_copper": "wc_hnatiuk_dosimeter",
    "cb_brass_tube": "wc_sky_canister",
    "cb_forge_slag": "wc_coal_hammerhead",
    "cb_cipher_letter": "wc_coal_letter",
}

# ---- Tanaris 2026-10-30: Glittervein, the Abyssal Sands and the Lashings. Thirty items that
# ---- shipped with no mapping at all, which LootItem resolves to nothing and the UI draws as a
# ---- coloured square. Reusing one icon across several items is the established pattern here.
TANARIS = {
    # --- documents and records. These three zones are full of people keeping books.
    "qi_ledger": "gv_drowned_ledger",
    "qi_papers": "ab_sealed_waybill lsh_chewed_articles",
    "qi_ticket": "lsh_prize_tag",
    "qi_dog_tag": "ab_drovers_tag gv_shift_token",
    # --- survey and dig kit
    "qi_tablet": "ab_second_peg_head gv_bench_marker",
    "qi_ore": "gv_salvaged_iron lsh_ships_nail ab_lifted_brass",
    "qi_powder_keg": "lsh_short_keg",
    "qi_crate": "ab_shrike_crop",
    # --- the seams: this is the zone that is made of crystal
    "qi_crystal": "gv_rough_seam_glass gv_spun_glass gv_struck_shard gv_tideglass_core",
    "vt_geode": "gv_lattice_core ab_fused_shard",
    "vt_shard": "gv_settled_light",
    # --- the water
    "qi_vial": "gv_sealed_deepwater ab_ooze_residue",
    "vt_fish_scales": "ab_wet_scale",
    # --- off things that were alive
    "vt_chitin_plate": "ab_crawler_plate",
    "vt_thorn_vine": "ab_lurker_spur",
    "vt_bone": "ab_salt_knuckle",
    "qi_herbs": "gv_shelf_blindweed",
    # --- rope, net and harness
    "qi_trophy_cord": "lsh_cut_net ab_kodo_harness",
    "qi_chart": "gv_scav_tally",
    # --- CARRIED ITEMS COUNT TOO. grant_items.on_accept creates a quest item through the same
    # --- constructor as a drop, so a letter the giver hands you needs a mapping exactly as much
    # --- as something you loot. Nine of these were missed by looking only at quest_drops.json.
    "qi_journal": "ab_collapse_log gv_tally_book",
    "qi_letter": "ab_ullas_reply gv_ullas_account gv_ullas_finding",
    "qi_page": "gv_copied_column lsh_closing_entry gv_works_order_paper",
    "qi_amber": "gv_cut_plate",
}
# Merge, not update: a plain update would replace a shared icon's whole list with Tanaris's, which is how the
# Barrens' and Lordaeron's mappings for qi_tablet, qi_ore, qi_crystal and the rest went missing (fixed 22 Nov 2026).
# ---- The sea (claude/underwater_zone_brief.md, 10 Dec 2026): every quest item from Pearlwatch to Lastglow, dropped
# ---- or carried. They shipped with no mapping (Kyle: every new item needs its icon), so they're all here at once.
# ---- Laid on AFTER the automatic pass, not merged into GROUPS: a hand pick counts as a use of its icon, and the
# ---- automatic pass hue-shifts by that count, so merging would re-tint a hundred other zones' items.
SEA = {
    # --- the Shallows and Pearlwatch
    "qi_letter": "pwq_salvage_letter",
    "cb_pearl": "pwq_chosen_pearl kfq_swallowed_pearl kcq_seed_pearl",
    "qi_trophy_cord": "pwq_divers_cord",
    "cb_scale_red": "pwq_crab_claw kfq_sweet_crab",
    "cb_hide_grey": "pwq_ray_wing",
    "cb_brass_fitting": "pwq_brass_fitting",
    "qi_scroll": "pwq_brine_order",
    # the Shallows' second tide (11 Dec 2026)
    "qi_harpoon": "pwq_nenek_knife",
    "qi_tablet": "pwq_lifeboat_plate pwq_names_board",
    "qi_egg": "pwq_odd_fish",
    "qi_chart": "pwq_old_drawing",
    # --- the Kelp
    "cb_resin_sac": "kfq_gas_sac",
    "qi_amber": "kfq_kelpheart_resin",
    "cb_songstone": "kfq_song_shell",
    "cb_silk_spool": "kfq_tangle_weave pwq_kelp_lashing",
    "cb_gear": "kfq_wreck_salvage kfq_bell_rivets",
    "cb_scale_pale": "pwq_spur_shell cradle_moon_shell kfq_crawler_plate",
    "qi_ledger": "kfq_stalker_tally",
    # --- the Coral and Tidelight
    "cb_ember_tin_dim": "kcq_bell_supplies",
    "cb_phantom_lace": "kcq_pallid_tissue",
    "cb_mote": "kcq_bleached_light",
    "qi_ward_seal": "kcq_sentinel_sigil",
    "qi_gold_thread": "kfq_jelly_filament kcq_stolen_silk",
    "cb_pearl_storm": "kcq_well_pearl kcq_lamp_pearl kcq_bleached_pearl",
    # --- the Abyss and Lastglow
    "cb_scale": "kdq_scalded_carapace",
    "hf_kelp_journal": "kdq_divers_log",
    "qi_prayer_beads": "kdq_ward_bead",
    "cb_wisp_jar": "kdq_stolen_light",
    "qi_journal": "kdq_sketchbook",
    "cb_mote_gold": "kdq_darklight_spark kdq_soft_light",
    "qi_signet": "ryugu_palace_seal kdq_engraved_ring",
    "cb_cut_crystal": "pwq_jelly_lens kcq_carved_chip kdq_carved_stone",
    # --- the sea's hidden maps (tools/build_hidden_content.py, step 7)
    "qi_coral": "kcq_lightless_coral whitereef_living_coral",
    "qi_heart_stone": "taniwha_stolen_pounamu",
    "cb_sealed_jar_pale": "challenger_held_breath",
}
for _icon, _ids in TANARIS.items():
    GROUPS[_icon] = (GROUPS.get(_icon, "") + " " + _ids).strip()

#: the sky's hand picks (29 Nov 2026), for the items the name rules got wrong (blankets drawn as a totem, a waybill as an
#: idol) and the items that start quests when they drop
SKY = {
    "qi_tablet": "weq_maker_plate",
    "vt_locket": "srq_family_portrait",
    "qi_signet": "gcq_grave_token",
    "qi_journal": "lzq_student_notebook",
    "qi_ticket": "crq_shipping_tag",
    "qi_crystal": "scq_signal_mirror scq_stolen_offcut scq_gnawed_crystal",
    "qi_letter": "cwq_servants_note",
    "qi_gold_thread": "cwq_blankets",
    "qi_seed_sack": "srq_loftwood_satchel",
    "qi_clay_jar": "scq_warden_supper",
    "qi_papers": "scq_waybill",
    "qi_heart_stone": "scq_grey_heart",
    "qi_chalice": "cwq_altar_plate",
    "qi_ore": "scq_spoil_core",
}
for _icon, _ids in SKY.items():
    GROUPS[_icon] = (GROUPS.get(_icon, "") + " " + _ids).strip()

ICON_DIRS = ["quest_items", "vendor_trash"]


def _quest_items():
    """Every quest item the game can hand you, {item_id: (name, explicit icon_id or None)}: creature drops
    (data/creatures/quest_drops.json) and the items givers hand over or give back (grant_items in data/quests)."""
    out = {}
    drops = json.loads((ROOT / "data" / "creatures" / "quest_drops.json").read_text(encoding="utf-8"))["drops"]
    for rows in drops.values():
        for it in rows:
            if it.get("category", "quest") == "quest":
                out.setdefault(it["item_id"], (it.get("name"), it.get("icon_id")))
    for f in sorted((ROOT / "data" / "quests").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for q in (d.get("quests") if isinstance(d, dict) else None) or []:
            for key in ("on_accept", "on_turn_in"):
                for it in (q.get("grant_items") or {}).get(key) or []:
                    out.setdefault(it["item_id"], (it.get("name"), it.get("icon_id")))
    return out


def _icon_path(icon):
    for d in ICON_DIRS:
        p = ROOT / "assets" / "icons" / d / f"{icon}.png"
        if p.exists():
            return p
    return None


_HUES = {}


def _dominant_hue(icon, how="h"):
    """The main colour on the HSV wheel (0-360) of the part of the icon that turns: the whole icon's strongly
    coloured pixels in "h" mode, only the seal-and-ribbon pixels in "s" mode. None when there's too little of it."""
    from quest_item_icon_rules import SAT_FLOOR
    key = (icon, how)
    if key not in _HUES:
        import numpy as np
        from PIL import Image
        img = Image.open(_icon_path(icon)).convert("RGBA")
        a = np.array(img)[..., 3] > 128
        hsv = np.array(img.convert("RGB").convert("HSV")).astype(float)
        m = a & (hsv[..., 1] > (SAT_FLOOR if how == "s" else 90)) & (hsv[..., 2] > 60)
        if m.sum() < (0.01 if how == "s" else 0.08) * max(1, a.sum()):
            _HUES[key] = None
        else:
            ang = hsv[..., 0][m] / 256 * 2 * np.pi
            _HUES[key] = float(np.degrees(np.arctan2(np.sin(ang).mean(), np.cos(ang).mean())) % 360)
    return _HUES[key]


def auto_icons(table, skip=()):
    """Icons for every quest item GROUPS doesn't name (Kyle, 22 Nov 2026: "For quest icons we can just use existing
    icons and reuse, hue shift etc."). tools/quest_item_icon_rules.py picks the base icon by name; an icon's second
    and later items are hue shifted round the wheel, and a colour in the name turns it to that colour."""
    from quest_item_icon_rules import OFFSETS, colour_target, mode, pick
    uses = {}
    for icon in table.values():
        uses[icon] = uses.get(icon, 0) + 1
    auto = {}
    for item_id, (name, explicit) in sorted(_quest_items().items()):
        if item_id in table or explicit or item_id in skip:
            continue
        base, _ = pick(item_id, name)
        n = uses.get(base, 0)
        uses[base] = n + 1
        how = mode(base)
        if how is None:
            auto[item_id] = base
            continue
        shift = OFFSETS[n % len(OFFSETS)]
        target = colour_target(name)
        if target is not None and _dominant_hue(base, how) is not None:
            shift = round(target - _dominant_hue(base, how)) % 360
            if shift < 12 or shift > 348:
                shift = 0
        auto[item_id] = base if not shift else f"{base}~{how}{shift}"
    return auto


def main():
    table = {}
    for icon, ids in GROUPS.items():
        for item_id in ids.split():
            if item_id in table and table[item_id] != icon:
                raise SystemExit(f"{item_id} mapped twice: {table[item_id]} and {icon}")
            table[item_id] = icon
    sea_ids = {i for ids in SEA.values() for i in ids.split()}
    auto = auto_icons(table, skip=sea_ids)
    table.update(auto)
    for icon, ids in SEA.items():
        for item_id in ids.split():
            if item_id in table and table[item_id] != icon:
                raise SystemExit(f"{item_id} mapped twice: {table[item_id]} and {icon}")
            table[item_id] = icon
    missing = sorted({i for i in table.values() if _icon_path(i.split("~")[0]) is None})
    if missing:
        raise SystemExit(f"missing icon files: {missing}")
    out = {"_notes": "quest item_id -> icon id. Built by tools/build_quest_item_icons.py. Used by entities/loot_item.py "
                     "when a quest item has no explicit icon_id.", "icons": dict(sorted(table.items()))}
    (ROOT / "data" / "items" / "quest_item_icons.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(len(table), "quest items mapped to", len({i.split("~")[0] for i in table.values()}), "icons,",
          len(auto), "of them by name,", sum(1 for i in table.values() if "~" in i), "hue shifted")


if __name__ == "__main__":
    main()
