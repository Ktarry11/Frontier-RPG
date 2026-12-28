"""Nordglim's creatures, its antlers, its stone elk and its tents, made out of pictures we've already got (docs/nordglim_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/nordglim_art.py
"""
import glob

import numpy as np
from PIL import Image
from scipy.ndimage import label

from tools.haugland_art import A, made, turn

#: shadow, middle, light
SNOW, NIGHT, BONE, GLIM, VIOLET, PEWTER, DUSK, STONE = ((40, 56, 86), (166, 186, 214), (250, 253, 255)), ((8, 10, 24), (44, 54, 92), (150, 172, 224)), ((74, 60, 50), (204, 190, 162), (255, 250, 236)), ((8, 44, 44), (72, 190, 150), (226, 255, 236)), ((30, 14, 58), (136, 92, 200), (242, 226, 255)), ((22, 26, 34), (104, 114, 130), (226, 232, 240)), ((26, 20, 40), (112, 94, 134), (234, 220, 240)), ((38, 42, 50), (128, 134, 142), (224, 228, 230))
ROWS = {
    "th_glim_elk": ("ps_giant_elk", SNOW, .30, 1.05, True), "th_white_mammoth": ("ps_woolly_mammoth", SNOW, .20, 1.05, True), "th_line_wolf": ("ps_dire_wolf", PEWTER, .25, 1.05, True), "th_window_seal": ("rr_deep_salamander", NIGHT, .20, 1.15, True), "th_glim_moth": ("th_snow_moth", GLIM, .25, 1.12, True), "th_wind_walker": ("sk_storm_elemental", SNOW, .10, 1.10, True), "th_dark_got_out": ("db_the_shadow_of_the_forge", NIGHT, .30, 1.0, True),
    "th_rare_lastelk": ("cc_paled_stag", GLIM, .20, 1.12, True), "th_rare_mammoth": ("ps_boss_mammoth_matriarch", DUSK, .25, 1.08, True), "th_rare_greyowl": ("cc_grey_owl", VIOLET, .30, 1.10, True),
    # the Unlit
    "th_unlit": ("db_the_shadow_of_the_forge", NIGHT, .05, .95, False), "th_unlit_hound": ("ey_white_wolf", NIGHT, .10, .95, True), "th_cold_draft": ("vh_boss_titans_breath", NIGHT, .25, 1.05, True), "th_lost_lamp": ("wisp_1", PEWTER, .20, .95, True),
    "th_boss_footprints": ("th_boss_smoke", SNOW, .10, 1.12, True), "th_boss_underdoor": ("vh_boss_titans_breath", SNOW, .10, 1.10, False), "th_boss_candlemoth": ("kw_soot_moth", NIGHT, .35, 1.0, True), "th_boss_backwolf": ("dw_three_age_wolf", NIGHT, .30, 1.0, True), "th_boss_longnight": ("scholo_boss_frost_lich", NIGHT, .10, .98, True), "th_boss_darkafraid": ("sk_golden_stag", GLIM, .20, 1.15, True),
    # the caves
    "th_drum_mole": ("th_root_bear", DUSK, .20, 1.05, True), "th_boss_beat": ("mountain_giant_granite", BONE, .15, 1.05, True), "th_dream_cub": ("md_low_bear", SNOW, .20, 1.08, True), "th_boss_longsleep": ("ps_cave_bear", SNOW, .15, 1.08, True),
}


def _prop(src, out, stone, keep, gain):
    im = Image.open(glob.glob(f"assets/**/{src}.png", recursive=True)[0]).convert("RGBA")
    im = turn(im, stone, keep, gain)
    im = im if isinstance(im, Image.Image) else Image.fromarray(im)
    a = np.asarray(im).copy()
    lab, n = label(a[..., 3] > 20)
    if n > 1:        # only the one thing: the dead tree's picture has got a bit of its neighbor in it
        a[..., 3] *= (lab == 1 + np.argmax(np.bincount(lab.ravel())[1:])).astype(np.uint8)
    im = Image.fromarray(a)
    im.crop(im.getbbox()).save(f"assets/props/{out}.png")


def main():
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    _prop("dead_tree_bare", "nor_antler_tree", BONE, .0, 1.10)
    _prop("st_bull_elk", "nor_stone_elk", STONE, .0, 1.0)
    _prop("sc_street_lamp", "nor_dead_lamp", NIGHT, .10, .85)
    _prop("tau_yurt", "nor_sledge_tent", SNOW, .30, 1.0)


if __name__ == "__main__":
    main()
