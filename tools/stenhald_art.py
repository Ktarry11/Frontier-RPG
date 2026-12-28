"""Stenhald's creatures, made out of pictures we've already got (docs/stenhald_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/stenhald_art.py
"""
from tools.haugland_art import A, BONE, BRONZE, EARTH, GOLD, GRAVE, MOSS, PEWTER, made, pile

#: shadow, middle, light
SOOT, SNOW, CRUST, WINE, BIRCH = ((10, 10, 14), (58, 58, 66), (188, 190, 200)), ((40, 56, 84), (150, 178, 212), (250, 252, 255)), ((58, 26, 8), (188, 112, 46), (255, 224, 160)), ((36, 8, 18), (140, 42, 62), (246, 196, 180)), ((44, 38, 34), (170, 156, 138), (252, 246, 232))
ROWS = {
    # outside
    "th_stack_spider": ("wt_canopy_spider", BIRCH, .15, 1.0, True), "th_log_loose": ("wt_rot_treant", BIRCH, .15, 1.05, True), "th_eaves_drip": ("ps_boss_walking_glacier", SNOW, .30, 1.0, True), "th_snow_moth": ("ey_soot_moth", SNOW, .15, 1.10, True),
    "th_midden_gull": ("dn_gull", BONE, .45, 1.0, True), "th_midden_rat": ("gc_rat_king", EARTH, .20, 1.0, True), "th_walking_cinder": ("st_ash_elemental", CRUST, .45, 1.0, True), "th_clinker_boar": ("sk_crystal_boar", SOOT, .30, 1.10, True),
    "th_rare_yule_log": ("ud_treant", CRUST, .25, 1.0, True), "th_rare_icicle": ("ps_boss_walking_glacier", GRAVE, .20, 1.10, False), "th_rare_spoon_gull": ("cs_stormcrest_gull", PEWTER, .40, 1.05, True),
    # the feast
    "th_feast_guest": ("th_berserker", WINE, .35, 1.0, True), "th_cup_bearer": ("th_brewer", GOLD, .30, 1.0, True), "th_feast_hound": ("uf_thunderhall_hound", EARTH, .20, 1.05, True), "th_table_candle": ("th_grave_candle", WINE, .30, 1.10, True),
    "th_boss_spitboy": ("th_cook", CRUST, .40, 1.0, True), "th_boss_boar": ("tf_furrow_boar", CRUST, .20, 1.10, True), "th_boss_boar_morning": ("tf_furrow_boar", GRAVE, .15, 1.15, False), "th_boss_toast": ("th_skald", WINE, .35, 1.05, True),
    "th_boss_horncup": ("th_boss_horn", GOLD, .20, 1.05, True), "th_boss_eystein": ("sf_rare_kneeling_king", GOLD, .25, 1.0, False),
    # the caves
    "th_soot_swift": ("dw_rare_crow_king", SOOT, .15, 1.05, True), "th_boss_smoke": ("kw_smoke_stayed", SOOT, .20, 1.10, False), "th_boss_spoons": ("gc_rat_king", PEWTER, .15, 1.05, False),
}


def main():
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    # two of them, and one table, and neither of them's let go
    pile([(made("th_captain", BRONZE, .35, 1.0), 150, 508, 470, False), (made("th_captain", MOSS, .30, 1.0), 362, 508, 470, True)], (512, 512)).save(A + "th_boss_armwrestle.png")


if __name__ == "__main__":
    main()
