#!/usr/bin/env python3
"""The tabards of the island's eleven factions: a painted tabard with its emblem taken off, in each faction's colors, with an emblem of its own.

    PYTHONPATH=.:tools python3 tools/thunvald_tabards.py [--write]     # without --write it only draws /tmp/th_tabards.png
"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from thunvald_factions_data import ROWS

GEAR = Path(__file__).resolve().parent.parent / "assets" / "icons" / "gear"
K = 10                                             # drawn ten times the size
LIGHT, GOLD, DARK, WOOD, STEEL = (240, 230, 206), (226, 172, 58), (40, 34, 40), (134, 88, 48), (196, 206, 216)


def blank():
    """(how bright each spot is, where the trim is, the outline's alpha) of the Fold's tabard without its bell."""
    im = Image.open(GEAR / "tabard_the_fold.png").convert("RGBA")
    a = np.asarray(im).astype(float)
    rgb, alpha = a[..., :3], a[..., 3]
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    trim = (b - r > 14).astype(float)
    trim[22:62, 28:68] = 0
    lum = rgb @ np.array([.3, .59, .11])
    hole = np.zeros(lum.shape, bool)
    yy, xx = np.mgrid[0:96, 0:96]
    hole[(yy > 21) & (yy < 63) & (xx > 27) & (xx < 68) & ((r - b > 40))] = True
    hole = np.asarray(Image.fromarray((hole * 255).astype("uint8")).filter(ImageFilter.MaxFilter(5))) > 0
    hole &= trim == 0
    fill = lum.copy()
    fill[hole] = np.median(lum[(~hole) & (yy > 21) & (yy < 63) & (xx > 27) & (xx < 68)])
    for _ in range(400):                           # the cloth's own light runs in from round the edge
        n = (np.roll(fill, 1, 0) + np.roll(fill, -1, 0) + np.roll(fill, 1, 1) + np.roll(fill, -1, 1)) / 4
        fill[hole] = n[hole]
    trim = np.asarray(Image.fromarray((trim * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(.6))) / 255.0
    return fill, trim, alpha


def cloth(main, edge):
    lum, trim, alpha = blank()
    body = np.clip(lum / 205.0, 0, 1.18)[..., None] * np.array(main, float)
    rim = np.clip(lum / 122.0, 0, 1.3)[..., None] * np.array(edge, float) * .92
    out = body * (1 - trim[..., None]) + rim * trim[..., None]
    return Image.fromarray(np.dstack([np.clip(out, 0, 255), alpha]).astype("uint8"), "RGBA")


class Pen:
    """Shapes on a 40 by 40 square, y down, with the middle at (20, 20)."""

    def __init__(self):
        self.im = Image.new("RGBA", (40 * K, 40 * K))
        self.d = ImageDraw.Draw(self.im)

    def poly(self, pts, c):
        self.d.polygon([(x * K, y * K) for x, y in pts], fill=c)

    def line(self, pts, w, c):
        self.d.line([(x * K, y * K) for x, y in pts], fill=c, width=int(w * K), joint="curve")
        for x, y in (pts[0], pts[-1]):
            self.dot(x, y, w / 2, c)

    def dot(self, x, y, r, c):
        self.d.ellipse([(x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K], fill=c)

    def arc(self, x, y, r, a0, a1, w, c):
        self.line([(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, 60)], w, c)

    def grain(self, x, y, ang, long, wide, c):
        e = Image.new("RGBA", (int(long * 2 * K), int(long * 2 * K)))
        m = long * K
        ImageDraw.Draw(e).ellipse([m - long * K / 2, m - wide * K / 2, m + long * K / 2, m + wide * K / 2], fill=c)
        e = e.rotate(-ang, resample=Image.BICUBIC)
        self.im.alpha_composite(e, (int(x * K - m), int(y * K - m)))

    def done(self):
        """A dark line round it, light from the upper left, the way that the painted ones are."""
        a = self.im.getchannel("A")
        ink = Image.new("RGBA", self.im.size, (26, 18, 16, 255))
        ink.putalpha(a.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(3)))
        p = np.asarray(self.im).astype(float)
        soft = np.asarray(a.filter(ImageFilter.GaussianBlur(9))).astype(float)
        lit = (np.roll(soft, (-9, -9), (0, 1)) - np.roll(soft, (9, 9), (0, 1))) / 255.0
        yy = np.linspace(1.10, .84, p.shape[0])[:, None]
        p[..., :3] = np.clip(p[..., :3] * (yy + lit * .55)[..., None], 0, 255)
        ink.alpha_composite(Image.fromarray(p.astype("uint8"), "RGBA"))
        return ink


def ship(p):
    p.line([(20, 5), (20, 27)], 1.6, WOOD)
    p.poly([(9, 8), (31, 8), (32.5, 21), (20, 23), (7.5, 21)], LIGHT)
    for x in (12.4, 20.0, 27.6):
        p.poly([(x - 1.8, 8), (x + 1.8, 8), (x + 2, 21.8), (x - 2, 21.8)], (170, 54, 44))
    p.poly([(5, 25), (35, 25), (30, 32), (10, 32)], WOOD)
    p.line([(6, 27), (3.4, 22), (5.4, 18.6)], 2.4, WOOD)
    p.line([(34, 27), (36.6, 22), (34.6, 18.6)], 2.4, WOOD)
    for x in (11, 17, 23, 29):
        p.dot(x, 26, 1.9, GOLD)


def barley(p):
    for x, lean in ((20, 0), (12, -16), (28, 16)):
        top, foot = 7 if not lean else 10, (20, 36)
        p.line([(x, top + 14), foot], 1.4, (112, 84, 30))
        ux, uy = math.sin(math.radians(lean)), -math.cos(math.radians(lean))
        for i in range(5):
            cx, cy = x - ux * (i * 3.3 - 6), top + 6 + i * 3.3
            for s in (-1, 1):
                p.line([(cx + s * 1.6, cy), (cx + s * 4.6 + ux * 5, cy - 5.6)], .5, (120, 88, 30))
                p.grain(cx + s * 1.8, cy, lean - 90 + s * 30, 4.6, 2.5, (250, 226, 142))
        p.grain(x + ux * 9, top + 1, lean - 90, 4.6, 2.5, (250, 226, 142))


def chair(p):
    p.line([(12, 5), (12, 35)], 2.4, LIGHT)
    p.line([(28, 5), (28, 35)], 2.4, LIGHT)
    for y in (8, 12.6, 17.2):
        p.line([(12, y), (28, y)], 2, LIGHT)
    p.poly([(9.5, 21), (30.5, 21), (32.5, 25.5), (7.5, 25.5)], GOLD)
    p.line([(9, 25), (8.4, 36)], 2.4, LIGHT)
    p.line([(31, 25), (31.6, 36)], 2.4, LIGHT)
    p.line([(9, 31), (31, 31)], 1.4, LIGHT)


def house(p):
    p.poly([(4, 21), (36, 21), (38, 25), (2, 25)], WOOD)
    p.poly([(4, 25), (36, 25), (36, 28), (32, 31), (28, 28), (24, 31), (20, 28), (16, 31), (12, 28), (8, 31), (4, 28)], LIGHT)
    p.line([(7, 30), (7, 37)], 2.6, WOOD)
    p.line([(33, 30), (33, 37)], 2.6, WOOD)
    p.poly([(12.5, 12.5), (27.5, 12.5), (27.5, 21), (12.5, 21)], LIGHT)
    p.poly([(10, 13), (20, 4), (30, 13)], GOLD)
    p.poly([(18, 15), (22, 15), (22, 21), (18, 21)], DARK)


def ring(p):
    for a in range(0, 360, 30):
        x, y = 20 + 14.5 * math.cos(math.radians(a)), 20 + 14.5 * math.sin(math.radians(a))
        p.grain(x, y, a + 66, 9.4, 4.6, (112, 152, 74) if a % 60 else (146, 182, 92))
    for s in (-1, 1):
        def at(u, v):
            return 20 + s * (u * .707 + v * .707), 20 + (v * .707 - u * .707)
        p.poly([at(-7, -1.5), at(11, -1.5), at(14, 0), at(11, 1.5), at(-7, 1.5)], STEEL)
        p.line([at(-6.4, -3.6), at(-6.4, 3.6)], 1.8, GOLD)
        p.line([at(-7, 0), at(-11.4, 0)], 1.8, WOOD)


def bolt(p):
    p.poly([(24, 2), (9, 21), (18, 21), (13, 38), (31, 16.5), (21.5, 16.5), (28, 2)], (252, 218, 96))
    for x, y, a in ((7, 11, 215), (33, 28, 35), (6, 30, 150), (34, 9, -40)):
        p.line([(x, y), (x + 3.2 * math.cos(math.radians(a)), y + 3.2 * math.sin(math.radians(a)))], 1.5, LIGHT)


def net(p):
    c = (232, 220, 180)
    for i in range(5):
        p.line([(6 + i * 7, 22), (13.2 + i * 3.4, 35 if i in (1, 2, 3) else 32)], 1.0, c)
    for y, half in ((26.4, 12.2), (30.8, 9.4)):
        p.arc(20, y - 3, half, 18, 162, 1.0, c)
    p.arc(20, 21, 14.6, 4, 176, 1.8, c)
    p.line([(4, 21.6), (36, 21.6)], 2.2, WOOD)
    pts = [(20 + (8.4 if k % 2 == 0 else 3.5) * math.sin(k * math.pi / 5), 10.4 - (8.4 if k % 2 == 0 else 3.5) * math.cos(k * math.pi / 5)) for k in range(10)]
    p.poly(pts, GOLD)


def peak(p):
    p.poly([(8, 28), (17, 11), (21, 17), (25, 13), (32, 28)], (92, 112, 140))
    p.poly([(17, 11), (13.4, 18), (16, 17), (18, 19.4), (20.2, 15.8)], (250, 252, 255))
    p.poly([(25, 13), (22.4, 17.4), (25, 17), (27.4, 18.4)], (250, 252, 255))
    for a in range(0, 360, 15):
        x, y = 20 + 15.6 * math.cos(math.radians(a)), 20 + 15.6 * math.sin(math.radians(a))
        p.grain(x, y, a + 122, 5.6, 3.1, (196, 60, 48) if a % 30 else (222, 92, 72))
    p.line([(17.5, 35), (13.4, 39)], 2.2, (196, 60, 48))
    p.line([(22.5, 35), (26.6, 39)], 2.2, (196, 60, 48))


def lamp(p):
    p.arc(20, 8, 4, 180, 360, 1.5, GOLD)
    p.poly([(13, 13), (16, 8.6), (24, 8.6), (27, 13)], GOLD)
    p.poly([(13.4, 13), (26.6, 13), (28.4, 30), (11.6, 30)], (255, 236, 160))
    p.poly([(20, 16), (23.6, 23.6), (20, 28.4), (16.4, 23.6)], (240, 128, 36))
    p.line([(13.6, 13.4), (11.8, 30)], 1.6, GOLD)
    p.line([(26.4, 13.4), (28.2, 30)], 1.6, GOLD)
    p.poly([(10, 30), (30, 30), (31.4, 34), (8.6, 34)], GOLD)
    for a in (-25, 5, 155 + 50, 175):
        x, y = 20 + 13.4 * math.cos(math.radians(a)), 21 + 13.4 * math.sin(math.radians(a))
        p.line([(x, y), (x + 3.4 * math.cos(math.radians(a)), y + 3.4 * math.sin(math.radians(a)))], 1.4, GOLD)


def tent(p):
    moon = Pen()
    moon.dot(20, 8.4, 6.2, LIGHT)
    cut = Image.new("L", moon.im.size, 0)
    ImageDraw.Draw(cut).ellipse([(23 - 5.4) * K, (6.6 - 5.4) * K, (23 + 5.4) * K, (6.6 + 5.4) * K], fill=255)
    moon.im.paste((0, 0, 0, 0), (0, 0), cut)
    p.im.alpha_composite(moon.im)
    p.line([(18, 13.6), (20, 17), (22, 13.6)], 1.4, WOOD)
    p.poly([(20, 16), (36, 35), (4, 35)], (72, 96, 128))
    p.poly([(20, 16), (27, 35), (13, 35)], (246, 240, 222))
    p.poly([(20, 21), (23.4, 35), (16.6, 35)], (58, 46, 52))


def crown(p):
    p.poly([(7, 6), (13.6, 12), (20, 3.4), (26.4, 12), (33, 6), (30.4, 20), (9.6, 20)], GOLD)
    p.line([(9.8, 19.4), (30.2, 19.4)], 2.4, (246, 206, 100))
    for x, y in ((7, 5.6), (20, 3.4), (33, 5.6)):
        p.dot(x, y, 1.9, (246, 206, 100))
    p.dot(20, 13.4, 2.2, (178, 44, 52))
    for x0, x1, y in ((13, 27, 25.4), (9.4, 30.6, 30.2), (6, 34, 35)):          # the steps that they're waiting on
        p.line([(x0, y), (x1, y)], 3, LIGHT)


EMBLEMS = {"seaward_bench": ship, "barley_bench": barley, "elder_bench": chair, "small_table": house, "hazel_ring": ring, "the_struck": bolt, "the_catchers": net,
           "the_one_rope": peak, "the_lamplighters": lamp, "the_quiet_camp": tent, "the_waiting": crown}


def tabard(fid):
    out = cloth(*ROWS[fid]["colours"])
    p = Pen()
    EMBLEMS[fid](p)
    out.alpha_composite(p.done().resize((42, 42), Image.LANCZOS), (27, 24))
    return out


def main():
    if set(EMBLEMS) != set(ROWS):
        sys.exit(f"no emblem for {set(ROWS) - set(EMBLEMS)}")
    sheet = Image.new("RGB", (6 * 200, 400), (44, 44, 44))
    for i, fid in enumerate(ROWS):
        im = tabard(fid)
        big = im.resize((192, 192), Image.LANCZOS)
        sheet.paste(big, (i % 6 * 200, i // 6 * 200), big)
        if "--write" in sys.argv:
            im.save(GEAR / f"tabard_{fid}.png", optimize=True)
    sheet.save("/tmp/th_tabards.png")


if __name__ == "__main__":
    main()
