"""What the Nine of Thunvald's fights put up, made out of pictures we've already got (30 Dec 2026). The nine themselves are Kyle's own sheets.

    PYTHONPATH=.:tools python3 tools/t2_hunts_art.py
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from tools.haugland_art import A, made, pile
from tools.himmelhval_art import _fit, _glow, _outline, _prop
from tools.three_nights_art import _arr, _img

MOSS, GOLD, INK = ((20, 26, 20), (104, 112, 92), (222, 230, 196)), ((60, 34, 6), (214, 150, 40), (255, 240, 170)), ((30, 8, 16), (142, 40, 48), (250, 190, 170))


def steingrund():
    _fit(_prop("th_stone_legs", MOSS, .60, 1.0)).save(A + "hu_leg.png")
    _fit(_prop("th_stone_hand", MOSS, .60, 1.0)).save(A + "hu_arm.png")


def amberis():
    made("th_cider_wasp", GOLD, .45, 1.05, True).save(A + "hu_drone.png")
    _glow(_fit(_prop("wd_egg_cluster", GOLD, .20, 1.05), 220), (255, 190, 60), 10, 70).save(A + "hu_egg.png")


def cindrak():
    """A piece of the sky, on its way down."""
    im = Image.new("RGBA", (420, 420))
    d = ImageDraw.Draw(im)
    for k, c in ((1.0, (255, 120, 40, 90)), (.74, (255, 170, 80, 140)), (.46, (255, 230, 170, 200))):
        d.polygon(((150 - 74 * k, 270), (270 + 10 * (1 - k), 20 + 90 * (1 - k)), (400, 10 + 60 * (1 - k)), (150 + 80 * k, 330)), fill=c)
    im = im.filter(ImageFilter.GaussianBlur(9))
    rock = _fit(_prop("ab_vent_rock"), 230, 240, 235)
    im.alpha_composite(_glow(rock, (255, 130, 50), 16, 130), (30, 170))
    _fit(im.crop(im.getbbox())).save(A + "hu_star.png")


def mahagan():
    """The castle off his back, cut out of Kyle's picture of him."""
    src = Image.open(A + "t2_boss_war_elephant.png").convert("RGBA")
    w, h = src.size
    top = src.crop((int(w * .43), 0, int(w * .90), int(h * .33)))
    out = Image.new("RGBA", (top.width + 20, top.height + 34))
    out.alpha_composite(top, (10, 0))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle((8, top.height - 8, top.width + 12, top.height + 16), 6, fill=(120, 26, 30, 255), outline=(36, 12, 14, 255), width=4)
    for x in range(20, top.width, 26):
        d.polygon(((x - 8, top.height + 14), (x + 8, top.height + 14), (x, top.height + 32)), fill=(214, 164, 62, 255), outline=(60, 34, 12, 255))
    _fit(out.crop(out.getbbox())).save(A + "hu_howdah.png")


def azhar():
    made("bandit_human_3", ((26, 18, 34), (92, 66, 118), (246, 214, 140)), .45, 1.0).save(A + "hu_blade.png")


def skagrath():
    """One arm, up over the rail."""
    s = 520
    im = Image.new("RGBA", (s, s))
    d = ImageDraw.Draw(im)
    pts = []
    for i in range(121):
        t = i / 120
        x = 210 + 120 * math.sin(t * 4.3 + .2) * (.35 + t * .75)
        y = 500 - 430 * t
        if t > .72:                                                         # the end of it curls over
            u = (t - .72) / .28
            cx, cy = 210 + 120 * math.sin(.72 * 4.3 + .2) * .89 + 64, 500 - 430 * .72
            a = math.pi + u * 4.6
            r = 64 * (1 - .62 * u)
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        pts.append((x, y, 50 * (1 - .84 * t) + 5))
    for grow, color in ((6, (34, 8, 14, 255)), (0, (132, 36, 44, 255))):
        for x, y, r in pts:
            d.ellipse((x - r - grow, y - r - grow, x + r + grow, y + r + grow), fill=color)
    for x, y, r in pts:                                                     # lit down the one side
        d.ellipse((x - r * .78, y - r * .62, x + r * .10, y + r * .44), fill=(184, 66, 62, 255))
    for i in range(6, 112, 8):
        x, y, r = pts[i]
        nx, ny, _ = pts[i + 1]
        k = math.hypot(nx - x, ny - y) or 1
        ox, oy = -(ny - y) / k, (nx - x) / k
        q = r * .34
        sx, sy = x + ox * r * .62, y + oy * r * .62
        d.ellipse((sx - q, sy - q, sx + q, sy + q), fill=(238, 184, 160, 255), outline=(92, 26, 32, 255), width=3)
        d.ellipse((sx - q * .4, sy - q * .4, sx + q * .4, sy + q * .4), fill=(152, 70, 66, 255))
    im.alpha_composite(_fit(_prop("bs_crate_stack"), 170, 180, 176), (300, 330))
    _fit(im.crop(im.getbbox()), 236).save(A + "hu_tentacle.png")


def main():
    for f in (steingrund, amberis, cindrak, mahagan, azhar, skagrath):
        f()


if __name__ == "__main__":
    main()
