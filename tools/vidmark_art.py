"""Vidmark's rares and bosses, made out of pictures we've already got (docs/vidmark_brief.md, 27 Dec 2026). No new paintings: size matters, and there's plenty here already.

    PYTHONPATH=. python3 tools/vidmark_art.py
"""
from PIL import Image

from tools.petrified_art import turn

A = "assets/creatures/"
#: shadow, middle, light
GOLD, RUST, PALE, GRANITE, BARK, ASH = ((40, 24, 6), (190, 130, 40), (255, 236, 170)), ((36, 14, 8), (150, 74, 40), (248, 206, 160)), ((60, 70, 92), (170, 190, 208), (255, 255, 255)), ((44, 8, 10), (164, 42, 34), (255, 176, 138)), ((20, 12, 8), (96, 60, 34), (228, 190, 140)), ((26, 26, 30), (126, 120, 112), (240, 232, 214))
ROWS = {
    # name: (made from, stone, how much of its own color it keeps, light, mirrored)
    "th_rare_ox": ("th_grass_ox", RUST, .40, 1.06, True), "th_rare_hare": ("th_antler_hare", GOLD, .30, 1.06, True), "th_draft": ("elemental_air_2", PALE, .25, 1.05, False), "th_boss_draft": ("cv_last_wind", PALE, .45, 1.05, False),
    "th_boss_heart": ("mar_deepstone_behemoth", GRANITE, .12, 1.10, False), "th_boss_eagle": ("th_storm_eagle", PALE, .55, 1.08, True), "th_rare_bear": ("th_root_bear", BARK, .30, 1.10, True), "th_boss_chisel": ("mountain_giant_sandstone", ASH, .25, 1.05, False),
}
if __name__ == "__main__":
    for out, (src, stone, keep, gain, flip) in ROWS.items():
        im = turn(Image.open(A + src + ".png"), stone, keep, gain)
        im = im if isinstance(im, Image.Image) else Image.fromarray(im)
        (im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im).save(A + out + ".png")
