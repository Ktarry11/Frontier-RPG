"""Barskog's creatures, made out of pictures we've already got (docs/barskog_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/barskog_art.py
"""
from PIL import Image

from tools.petrified_art import turn

A = "assets/creatures/"
#: shadow, middle, light
FROST, NIGHT, BARK, IVORY, GREEN, ICE = ((30, 44, 66), (140, 164, 190), (255, 255, 255)), ((6, 8, 20), (44, 54, 84), (170, 196, 236)), ((20, 14, 10), (92, 68, 48), (222, 200, 164)), ((62, 54, 50), (196, 184, 164), (255, 252, 240)), ((8, 22, 16), (52, 92, 62), (196, 230, 170)), ((14, 40, 70), (86, 156, 206), (232, 252, 255))
ROWS = {
    # name: (made from, stone, how much of its own color it keeps, light, mirrored)
    "th_night_wolf": ("th_steppe_wolf", NIGHT, .18, 1.10, True), "th_snow_lynx": ("th_moss_cat", IVORY, .22, 1.08, True), "th_window_moth": ("cs_honeywing_wasp", IVORY, .20, 1.10, True), "th_bark_beetle": ("cs_heartwood_beetle", BARK, .15, 1.10, True), "th_walking_birch": ("ud_treant", IVORY, .20, 1.10, True),
    "th_hunt_rider": ("th_hunter", ICE, .20, 1.10, False), "th_hunt_horn": ("th_skald", ICE, .16, 1.10, False), "th_hunt_guest": ("th_farmer", ICE, .16, 1.10, True),
    "th_rare_lynx": ("th_moss_cat", NIGHT, .10, 1.12, False), "th_rare_elk": ("th_birch_elk", FROST, .22, 1.08, True), "th_rare_oldwolf": ("th_steppe_wolf", IVORY, .20, 1.08, False),
    "th_boss_firsthound": ("th_steppe_wolf", ICE, .12, 1.16, True), "th_boss_horn": ("th_captain", ICE, .18, 1.10, False), "th_boss_whitestag": ("th_pale_stag", ICE, .45, 1.12, True), "th_boss_nobody": ("th_spare_counterpart", NIGHT, .15, 1.0, True),
    "th_boss_ringworm": ("si_boss_dune_worm", BARK, .18, 1.10, False), "th_boss_denbear": ("th_root_bear", IVORY, .15, 1.10, False),
}
if __name__ == "__main__":
    import os
    for out, (src, stone, keep, gain, flip) in ROWS.items():
        if not os.path.exists(A + src + ".png"):
            print("no picture called", src)
            continue
        im = turn(Image.open(A + src + ".png"), stone, keep, gain)
        im = im if isinstance(im, Image.Image) else Image.fromarray(im)
        (im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im).save(A + out + ".png")
