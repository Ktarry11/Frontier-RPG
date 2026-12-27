"""Sunnavang's creatures, made out of pictures we've already got (docs/sunnavang_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/sunnavang_art.py
"""
from PIL import Image

from tools.petrified_art import turn

A = "assets/creatures/"
#: shadow, middle, light
STRAW, SOOT, CREAM, RED, UMBER, TURNIP, DUN = ((52, 32, 8), (196, 144, 52), (255, 238, 176)), ((8, 8, 14), (44, 44, 56), (176, 180, 196)), ((70, 50, 34), (206, 178, 140), (255, 250, 232)), ((50, 6, 8), (172, 36, 30), (255, 172, 116)), ((24, 14, 10), (112, 72, 44), (232, 196, 150)), ((58, 20, 62), (188, 116, 178), (255, 244, 246)), ((40, 28, 18), (150, 112, 74), (242, 220, 184))
ROWS = {
    # name: (made from, stone, how much of its own color it keeps, light, mirrored)
    "th_barley_mouse": ("dn_gutter_rat", DUN, .12, 1.10, True), "th_harvest_beetle": ("cs_heartwood_beetle", UMBER, .35, 1.10, True), "th_cabbage_grub": ("tf_seedgrub", ((18, 40, 20), (112, 164, 84), (240, 255, 206)), .25, 1.08, True), "th_red_stalk": ("ud_treant", RED, .15, 1.10, False), "th_stook": ("scarecrow_golem", STRAW, .45, 1.10, False),
    "th_rare_whiskers": ("dn_gutter_rat", CREAM, .10, 1.12, False), "th_rare_raven": ("dw_rare_crow_king", SOOT, .25, 1.08, False), "th_rare_pond": ("th_fern_croc", ((12, 34, 34), (60, 124, 112), (214, 246, 214)), .30, 1.05, True),
    "th_boss_longtail": ("gc_rat_king", DUN, .20, 1.10, False), "th_boss_weevil": ("tf_grain_weevil", UMBER, .30, 1.12, True), "th_boss_haydevil": ("elemental_air_3", STRAW, .10, 1.06, False), "th_boss_flail": ("cs_hauling_golem", STRAW, .30, 1.06, False), "th_boss_lastsheaf": ("tf_bolted_scarecrow", RED, .22, 1.10, False), "th_boss_barncat": ("th_moss_cat", SOOT, .08, 1.10, True),
    "th_boss_velvet": ("ud_boss_mole", SOOT, .18, 1.10, True), "th_boss_turnip": ("cs_grove_treant", TURNIP, .12, 1.08, False), "th_cellar_slug": ("kw_tallow_slug", RED, .35, 1.05, True), "th_moles_cousin": ("ud_boss_mole", UMBER, .25, 1.08, False), "th_blind_worm": ("bn_grub", CREAM, .30, 1.08, True), "th_chaff": ("elemental_air_3", CREAM, .20, 1.05, True),
}
if __name__ == "__main__":
    for out, (src, stone, keep, gain, flip) in ROWS.items():
        im = turn(Image.open(A + src + ".png"), stone, keep, gain)
        im = im if isinstance(im, Image.Image) else Image.fromarray(im)
        (im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im).save(A + out + ".png")
