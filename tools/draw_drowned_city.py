"""Kel'Theril, the way you see it through the ice: the streets, the roofs and a few windows with a light still on (tools/
handbuilt_winterspring_west.py, 23 Dec 2026). It's laid under the lake's surface by the kit in tools/zone_shapes.py.

    PYTHONPATH=. python3 tools/draw_drowned_city.py
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H, T = 74, 54, 32                                      # tiles, and pixels to a tile
OUT = "assets/tiles/winterspring/decals/ws_drowned_city.png"


def main():
    rng = np.random.default_rng(12)
    w, h = W * T, H * T
    cx, cy, q = w * 0.50, h * 0.47, 0.72
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    at = lambda a, r: (cx + r * math.cos(a), cy + r * q * math.sin(a))               # noqa: E731
    street, roof, ridge, dark = (150, 196, 214, 150), (96, 140, 168, 205), (176, 220, 236, 220), (12, 34, 58, 150)
    d.ellipse([cx - 1090, cy - 1090 * q, cx + 1090, cy + 1090 * q], fill=(16, 44, 74, 110))
    gaps = [0.0, 0.9, 1.75, 2.5, 3.3, 4.1, 5.0, 5.7]                                 # the avenues
    for r, ww in ((250, 30), (470, 24), (700, 22), (930, 18)):
        d.ellipse([cx - r - ww, cy - (r + ww) * q, cx + r + ww, cy + (r + ww) * q], outline=street, width=ww)
    for a in gaps:
        d.line([at(a, 190), at(a, 1080)], fill=street, width=34)
    for i, r in enumerate((362, 585, 815, 1010)):                                    # the houses, along every street, each with its shadow
        n = int(2 * math.pi * r / (128 + i * 10))
        for k in range(n):
            a = 2 * math.pi * (k + rng.uniform(-0.1, 0.1)) / n
            if min(abs((a - g + math.pi) % (2 * math.pi) - math.pi) * r for g in gaps) < 62 or rng.random() < 0.12 + 0.07 * i:
                continue
            x, y = at(a, r)
            L, B, t = rng.uniform(38, 56), rng.uniform(26, 40), math.atan2(q * math.cos(a), -math.sin(a))
            if rng.random() < 0.13:                                                  # a tower or a dome
                R = rng.uniform(26, 42)
                d.ellipse([x - R + 12, y - R + 14, x + R + 12, y + R + 14], fill=dark)
                d.ellipse([x - R, y - R, x + R, y + R], fill=roof)
                d.ellipse([x - R * .55, y - R * .6, x + R * .25, y + R * .15], fill=ridge)
            else:
                box = [(-L, -B), (L, -B), (L, B), (-L, B)]
                rot = [(x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)) for u, v in box]
                d.polygon([(u + 12, v + 14) for u, v in rot], fill=dark)
                d.polygon(rot, fill=roof)
                d.line([(x - L * math.cos(t), y - L * math.sin(t)), (x + L * math.cos(t), y + L * math.sin(t))], fill=ridge, width=6)
    for R, c in ((196, dark), (180, roof), (118, ridge), (100, roof), (30, ridge)):   # the great hall in the middle
        d.ellipse([cx - R, cy - R * 0.86, cx + R, cy + R * 0.86], fill=c)
    for k in range(12):
        a = k * math.pi / 6
        d.line([(cx + 100 * math.cos(a), cy + 86 * math.sin(a)), (cx + 178 * math.cos(a), cy + 153 * math.sin(a))], fill=ridge, width=7)
    im = im.filter(ImageFilter.GaussianBlur(3.2))
    lit = Image.new("RGBA", (w, h))
    dl = ImageDraw.Draw(lit)
    for _ in range(46):                                                              # somebody left the lights on
        a, r = rng.uniform(0, 2 * math.pi), rng.choice([362, 585, 815, 1010]) + rng.uniform(-24, 24)
        x, y = at(a, r)
        dl.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(255, 226, 150, 255))
    halo = lit.filter(ImageFilter.GaussianBlur(20))
    halo = Image.fromarray(np.clip(np.asarray(halo, np.float32) * np.array([1, 1, 1, 3.4]), 0, 255).astype(np.uint8), "RGBA")
    im.alpha_composite(halo)
    im.alpha_composite(lit.filter(ImageFilter.GaussianBlur(3)))
    a = np.asarray(im, np.float32).copy()
    yy, xx = np.mgrid[0:h, 0:w]
    edge = 1 - np.clip((np.hypot((xx - cx) / 1150, (yy - cy) / (1150 * q)) - 0.78) / 0.22, 0, 1)
    a[..., 3] *= edge * 0.80
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    Image.fromarray(a.astype(np.uint8), "RGBA").save(OUT)
    print(OUT, (w, h))


if __name__ == "__main__":
    main()
