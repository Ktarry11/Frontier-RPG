"""Kongsfall's creatures, made out of pictures we've already got (docs/kongsfall_brief.md, 28 Dec 2026). The six bosses of the Long Audience, the two in the caves and four of
the others are only standing in: Kyle's sheet KB3 has their own pictures on it (claude/t2_boss_art_prompts.md in the Project), and they go in under these same names.

    PYTHONPATH=. python3 tools/kongsfall_art.py
"""
from tools.haugland_art import A, made

#: shadow, middle, light
NIGHT, GOLD, MOON, GLASS, PAPER, STAR, DUSK = (((8, 10, 34), (54, 62, 128), (214, 224, 255)), ((60, 34, 6), (216, 162, 50), (255, 244, 190)), ((46, 54, 84), (176, 190, 222), (255, 255, 255)), ((6, 6, 12), (48, 50, 66), (236, 240, 255)), ((82, 66, 44), (226, 210, 172), (255, 252, 238)), ((20, 26, 84), (108, 140, 236), (244, 250, 255)), ((70, 22, 30), (226, 124, 78), (255, 226, 160)))
ROWS = {
    # out on the crown
    "th_hollow_sentry": ("vh_shard_knight", GOLD, .15, 1.04, True), "th_court_herald": ("cv_fever_noble", GOLD, .30, 1.04, True), "th_moon_hound": ("cw_marble_hound", MOON, .25, 1.05, True), "th_nightbell": ("dn_jelly", STAR, .20, 1.05, True), "th_gilt_crab": ("cs_glasswater_crab", GOLD, .20, 1.04, True), "th_crown_beetle": ("bn_beetle", GOLD, .15, 1.06, True), "th_glass_raven": ("dn_crow", GLASS, .10, 1.10, True),
    "th_rare_comethound": ("cs_royal_skyhound", STAR, .35, 1.08, True), "th_rare_glassqueen": ("dw_rare_crow_king", GLASS, .20, 1.12, True), "th_rare_lastsentry": ("um_sand_held_knight", GOLD, .45, 1.02, True),
    # the Long Audience
    "th_under_usher": ("cv_palace_guard", NIGHT, .35, 1.04, True), "th_gilded_halberd": ("kw_poured_guard", GOLD, .20, 1.04, True), "th_loose_petition": ("cs_bookswarm", PAPER, .30, 1.04, True), "th_stair_candle": ("sk_gold_wisp", GOLD, .60, 1.02, True), "th_hung_hail": ("th_draft", STAR, .20, 1.05, True),
    "th_boss_usher": ("scholo_boss_noble_lord", GOLD, .55, 1.02, True), "th_boss_petitions": ("cs_page_golem", PAPER, .55, 1.03, True), "th_boss_regent": ("rl_king_of_no_kingdom", MOON, .50, 1.02, True), "th_boss_coats": ("ps_boss_walking_glacier", DUSK, .45, 1.03, True), "th_boss_nextinline": ("kh_king", GOLD, .60, 1.02, True), "th_boss_stardragon": ("cs_golden_drakeling", NIGHT, .20, 1.12, True),
    # the caves
    "th_gold_grub": ("th_cabbage_grub", GOLD, .15, 1.06, True), "th_boss_hollowshell": ("pt_rare_crab", GOLD, .20, 1.06, True), "th_starfry": ("th_stray_spark", STAR, .25, 1.06, True), "th_boss_noctiluca": ("sk_cloud_jelly", NIGHT, .30, 1.10, True),
}


def main():
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    print(len(ROWS), "made")


if __name__ == "__main__":
    main()
