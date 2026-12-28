"""The creatures of Thunvald's mythic wings, made out of pictures we've already got (docs/mythic_design.md, 28 Dec 2026; Kyle: not many more sprites are needed).

    PYTHONPATH=. python3 tools/thunvald_wings_art.py
"""
import os

from tools.haugland_art import A, made

#: shadow, middle, light
SALT, STORM, LINEN, COPPER, GOLD, PAPER, FLOUR, RUST, DAWN, INK = (((20, 40, 52), (130, 172, 180), (238, 252, 250)), ((14, 22, 52), (74, 108, 176), (214, 234, 255)), ((60, 58, 56), (176, 172, 164), (246, 244, 238)), ((52, 26, 14), (190, 112, 62), (255, 218, 176)),
    ((60, 40, 10), (216, 170, 70), (255, 244, 196)), ((78, 62, 44), (222, 206, 172), (255, 252, 240)), ((84, 78, 72), (214, 208, 196), (255, 255, 252)), ((46, 18, 12), (166, 74, 46), (248, 196, 160)), ((60, 36, 50), (214, 150, 140), (255, 238, 214)), ((12, 14, 26), (70, 76, 110), (206, 212, 236)))
ROWS = {
    "tw_topsail_hand": ("th_fisherman", SALT, .30, 1.10, False), "tw_full_sail": ("um_bottled_storm", LINEN, .15, 1.12, True), "tw_gull": ("th_storm_gull", SALT, .35, 1.12, True), "tw_lookout": ("th_boss_horn", SALT, .30, 1.12, True), "tw_what_he_saw": ("th_rare_ray", STORM, .30, 1.10, True),
    "tw_coin": ("th_loose_buckler", COPPER, .15, 1.15, True), "tw_lining_moth": ("th_flour_moth", INK, .20, 1.15, True), "tw_crumb": ("th_cabbage_grub", GOLD, .20, 1.10, True), "tw_lint": ("th_boss_caughtcloud", LINEN, .10, .98, True), "tw_letter": ("cs_inkwyrm", PAPER, .30, 1.10, True),
    "tw_tenth_man": ("th_farmer", PAPER, .30, 1.05, True), "tw_tenth_sheep": ("sk_cloud_sheep", DAWN, .30, 1.02, True), "tw_tenth_weather": ("th_still_rain", STORM, .30, 1.10, True), "tw_tithe_man": ("th_boss_teller", INK, .35, 1.12, True), "tw_everybodys": ("th_boss_thrown", GOLD, .35, 1.08, True),
    "tw_mill_pick": ("th_loose_sword", FLOUR, .20, 1.05, True), "tw_grit": ("th_reject_chip", RUST, .20, 1.10, True), "tw_works_crab": ("th_pit_crab", FLOUR, .35, 1.05, True), "tw_dresser": ("th_loose_mason", FLOUR, .35, 1.05, True), "tw_old_pair": ("th_boss_quern", RUST, .35, 1.08, True),
}


def main():
    for out, row in ROWS.items():
        if not os.path.exists(A + row[0] + ".png"):
            raise SystemExit(f"there's no {row[0]}")
        made(*row).save(A + out + ".png")
    print(len(ROWS), "made")


if __name__ == "__main__":
    main()
