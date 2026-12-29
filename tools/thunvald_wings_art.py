"""The creatures of Thunvald's mythic wings, made out of pictures we've already got (docs/mythic_design.md, 28 Dec 2026; Kyle: not many more sprites are needed).

    PYTHONPATH=. python3 tools/thunvald_wings_art.py
"""
import os

from tools.haugland_art import A, made

#: shadow, middle, light
SALT, STORM, LINEN, COPPER, GOLD, PAPER, FLOUR, RUST, DAWN, INK = (((20, 40, 52), (130, 172, 180), (238, 252, 250)), ((14, 22, 52), (74, 108, 176), (214, 234, 255)), ((60, 58, 56), (176, 172, 164), (246, 244, 238)), ((52, 26, 14), (190, 112, 62), (255, 218, 176)),
    ((60, 40, 10), (216, 170, 70), (255, 244, 196)), ((78, 62, 44), (222, 206, 172), (255, 252, 240)), ((84, 78, 72), (214, 208, 196), (255, 255, 252)), ((46, 18, 12), (166, 74, 46), (248, 196, 160)), ((60, 36, 50), (214, 150, 140), (255, 238, 214)), ((12, 14, 26), (70, 76, 110), (206, 212, 236)))
FROST, OAK, EARTH, MOSS, ICE, BRONZE, TEAL, SILVER, RED, LILAC, INDIGO, CORK, VIOLET, MINT, KHAKI, CHALK, SUN, PINK, OLIVE, PAINT, GINGER, WOOL, IRON, NIGHT = (((24, 40, 66), (132, 166, 206), (242, 250, 255)), ((42, 20, 12), (142, 82, 50), (246, 206, 160)), ((34, 22, 14), (128, 94, 62), (240, 214, 174)), ((22, 38, 26), (104, 140, 92), (232, 244, 196)),
    ((30, 54, 70), (150, 196, 214), (248, 255, 255)), ((44, 30, 12), (164, 124, 62), (252, 228, 160)), ((8, 44, 48), (52, 142, 140), (204, 255, 240)), ((34, 38, 46), (146, 152, 164), (248, 250, 255)), ((56, 12, 14), (184, 58, 52), (255, 206, 186)), ((46, 34, 70), (164, 140, 204), (250, 240, 255)),
    ((18, 20, 58), (84, 88, 176), (222, 226, 255)), ((66, 44, 24), (190, 148, 96), (252, 232, 192)), ((40, 14, 76), (150, 92, 232), (252, 232, 255)), ((10, 58, 48), (90, 206, 166), (236, 255, 244)), ((44, 42, 24), (148, 142, 92), (240, 236, 196)), ((60, 62, 66), (192, 192, 188), (255, 255, 252)),
    ((86, 52, 8), (240, 190, 70), (255, 252, 214)), ((74, 30, 50), (224, 142, 168), (255, 238, 240)), ((26, 32, 18), (106, 118, 70), (224, 230, 188)), ((16, 48, 60), (92, 168, 110), (252, 240, 170)), ((66, 28, 8), (214, 122, 48), (255, 232, 190)), ((58, 40, 66), (178, 150, 190), (255, 246, 250)),
    ((26, 24, 28), (112, 104, 104), (240, 222, 206)), ((10, 14, 40), (70, 84, 146), (212, 222, 255)))
ROWS = {
    "tw_topsail_hand": ("th_fisherman", SALT, .30, 1.10, False), "tw_full_sail": ("um_bottled_storm", LINEN, .15, 1.12, True), "tw_gull": ("th_storm_gull", SALT, .35, 1.12, True), "tw_lookout": ("th_boss_horn", SALT, .30, 1.12, True), "tw_what_he_saw": ("th_rare_ray", STORM, .30, 1.10, True),
    "tw_coin": ("th_loose_buckler", COPPER, .15, 1.15, True), "tw_lining_moth": ("th_flour_moth", INK, .20, 1.15, True), "tw_crumb": ("th_cabbage_grub", GOLD, .20, 1.10, True), "tw_lint": ("th_boss_caughtcloud", LINEN, .10, .98, True), "tw_letter": ("cs_inkwyrm", PAPER, .30, 1.10, True),
    "tw_tenth_man": ("th_farmer", PAPER, .30, 1.05, True), "tw_tenth_sheep": ("sk_cloud_sheep", DAWN, .30, 1.02, True), "tw_tenth_weather": ("th_still_rain", STORM, .30, 1.10, True), "tw_tithe_man": ("th_boss_teller", INK, .35, 1.12, True), "tw_everybodys": ("th_boss_thrown", GOLD, .35, 1.08, True),
    "tw_mill_pick": ("th_loose_sword", FLOUR, .20, 1.05, True), "tw_grit": ("th_reject_chip", RUST, .20, 1.10, True), "tw_works_crab": ("th_pit_crab", FLOUR, .35, 1.05, True), "tw_dresser": ("th_loose_mason", FLOUR, .35, 1.05, True), "tw_old_pair": ("th_boss_quern", RUST, .35, 1.08, True),
    # the old road's and the capital's
    "tw_window": ("th_table_candle", SUN, .15, 1.10, True), "tw_stray": ("th_unlit_hound", FROST, .20, 1.15, True), "tw_step_cold": ("th_draft", FROST, .20, 1.02, True), "tw_knocker": ("th_cold_draft", INK, .25, 1.20, True), "tw_door": ("th_boss_doorkeeper", OAK, .12, 1.05, True),
    "tw_bearer": ("th_pallbearer", MOSS, .15, 1.05, True), "tw_ringstone": ("th_kerbstone", SILVER, .10, .98, True), "tw_first_owl": ("th_mound_owl", ICE, .15, 1.08, True), "tw_grave_dog": ("th_wire_hound", EARTH, .15, 1.08, True), "tw_first_in": ("th_boss_barrow_king", MOSS, .25, 1.10, True),
    "tw_drumstick": ("kw_batch_wax", GINGER, .15, 1.02, True), "tw_boot": ("th_plaster_cast", OAK, .08, .95, True), "tw_napkin_rat": ("th_midden_rat", CHALK, .25, 1.10, True), "tw_bone_hound": ("th_boss_firsthound", GINGER, .10, 1.02, True), "tw_ankles": ("sr_boss_stone_hand", NIGHT, .12, 1.08, True),
    # the five behind the North Door
    "tw_drop": ("th_still_rain", LILAC, .15, 1.08, True), "tw_ladle": ("th_loose_sword", BRONZE, .10, 1.10, False), "tw_bowl_frog": ("th_choir_frog", TEAL, .20, 1.05, True), "tw_full_bowl": ("th_drip", MINT, .15, 1.05, True), "tw_her_rain": ("th_boss_unheard", INDIGO, .20, 1.12, True),
    "tw_second": ("th_duel_sworn", SILVER, .15, 1.08, True), "tw_lidded_cup": ("th_boss_shield", SUN, .10, 1.02, True), "tw_bunting_moth": ("th_net_moth", RED, .15, 1.10, True), "tw_cup_man": ("th_boss_horncup", CHALK, .25, 1.02, True), "tw_was_right": ("th_boss_high_king", GOLD, .20, 1.10, True),
    "tw_half_tune": ("th_boss_echo", LILAC, .15, 1.08, True), "tw_no_name": ("th_said_thing", PAPER, .10, 1.05, True), "tw_stair_idea": ("th_hot_rivet", LILAC, .20, 1.08, True), "tw_nearly_name": ("th_lost_word", PINK, .15, 1.10, True), "tw_came_in_for": ("th_boss_opinion", INDIGO, .12, 1.10, True),
    "tw_tingle": ("th_shelf_spark", MINT, .10, 1.10, True), "tw_fingerprint": ("th_loose_hand", CHALK, .10, 1.02, True), "tw_loose_label": ("cs_bookswarm", PAPER, .15, 1.08, True), "tw_cork": ("th_boss_foreman", CORK, .05, .98, True), "tw_best_bolt": ("th_boss_crackle", VIOLET, .10, 1.12, True),
    "tw_uniform": ("th_old_second", KHAKI, .10, 1.05, True), "tw_boots": ("th_chain_golem", OAK, .10, 1.05, True), "tw_weevil": ("th_boss_weevil", OLIVE, .10, 1.12, True), "tw_quartermaster": ("th_labeler", KHAKI, .30, 1.10, True), "tw_no_army": ("th_boss_nobody", OLIVE, .10, 1.20, True),
    # and the four far countries'
    "tw_compass": ("kw_table_for_eight", BRONZE, .10, 1.05, True), "tw_offcut": ("th_slag_drop", IRON, .35, 1.12, True), "tw_apprentice": ("th_smith", LINEN, .30, 1.10, True), "tw_pattern_maker": ("th_boss_works", CHALK, .25, 1.02, True), "tw_cracked_link": ("th_boss_letgo", RUST, .15, 1.15, True),
    "tw_dream_bee": ("th_alp_bee", PINK, .20, 1.05, True), "tw_haycock": ("th_stook", SUN, .15, 1.05, True), "tw_field_bull": ("th_boss_skycow", GINGER, .10, 1.0, True), "tw_counted_sheep": ("sk_cloud_sheep", NIGHT, .15, 1.10, True), "tw_summer": ("th_boss_haydevil", SUN, .10, 1.0, True),
    "tw_break_warden": ("th_hut_warden", NIGHT, .30, 1.10, True), "tw_smudge": ("th_flue_soot", INK, .15, 1.10, True), "tw_drawn_goat": ("th_ledge_goat", CHALK, .0, .92, True), "tw_kept_one": ("th_boss_warden", OLIVE, .20, 1.12, True), "tw_finished_drawing": ("th_boss_view", PAINT, .15, 1.12, True),
    "tw_loose_end": ("th_loose_thread", RED, .10, 1.08, True), "tw_needle": ("th_loose_sword", SILVER, .05, 1.15, True), "tw_wool_moth": ("th_snow_moth", PINK, .15, 1.08, True), "tw_wool_cat": ("th_boss_barncat", GINGER, .10, 1.20, True), "tw_wool_ball": ("th_boss_wheel", WOOL, .10, 1.12, True),
    # and the far north's
    "tw_open_tin": ("th_loose_buckler", RED, .10, 1.25, True), "tw_labels": ("cs_bookswarm", RED, .10, 1.10, True), "tw_packer": ("th_store_hand", LINEN, .20, 1.10, True), "tw_label_painter": ("th_carver", PINK, .60, 1.05, True), "tw_label_whale": ("sk_last_whale_rare", PINK, .15, 1.15, True),
    "tw_chair": ("../tiles/sky/props/ae_golden_throne", GOLD, .20, 1.05, True), "tw_minute": ("cv_boss_stuck_hour", GOLD, .20, 1.05, True), "tw_pause": ("dw_spectral_servant", INDIGO, .15, 1.05, True), "tw_number_two": ("cv_fever_noble", PAPER, .45, 1.05, True), "tw_number_three": ("rl_hourglass_warden", SUN, .20, 1.05, True),
    "tw_low_note": ("th_mutter", INDIGO, .10, 1.05, True), "tw_high_note": ("th_lost_word", SUN, .10, 1.15, True), "tw_bellows_man": ("th_shift_hauler", OAK, .20, 1.05, True), "tw_organist": ("th_skald", VIOLET, .60, 1.05, True), "tw_lullaby": ("dn_choir_boss", LILAC, .10, 1.15, True),
}


def main():
    for out, row in ROWS.items():
        if not os.path.exists(A + row[0] + ".png"):
            raise SystemExit(f"there's no {row[0]}")
        made(*row).save(A + out + ".png")
    print(len(ROWS), "made")


if __name__ == "__main__":
    main()
