"""Draws the snake that's asleep under Northern Stranglethorn (tools/handbuilt_stranglethorn_north.py), as one picture laid over
the rock its body is. The line it lies along is the map's own (SNAKE, SNAKE_W), so the two can't come apart.

    PYTHONPATH=. python3 tools/draw_great_snake.py
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/tiles/stranglethorn/decals/stv_great_snake.png"
PX = 20                                        # pixels to a tile: it's laid down bigger


def main():
    from tools.handbuilt_stranglethorn_north import BODY, SNAKE, SNAKE_BOX, SNAKE_W
    from tools.terrain_painter import Painter
    x0, y0, w, h = SNAKE_BOX
    im = Image.new("RGBA", (w * PX, h * PX), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    line = Painter.spline(SNAKE)
    seg = np.hypot(*np.diff(line, axis=0).T)
    s = np.concatenate([[0], np.cumsum(seg)])
    near = np.maximum.accumulate([int(np.argmin(np.hypot(line[:, 0] - x, line[:, 1] - y))) for x, y in SNAKE])
    half = np.interp(np.arange(len(line)), near, SNAKE_W) / 2
    rng = np.random.default_rng(5)
    step, total = 0.62, s[-1]
    for k in range(int(total / step)):
        at = k * step
        i = int(np.clip(np.searchsorted(s, at), 1, len(line) - 1))
        a, b = line[max(0, i - 3)], line[min(len(line) - 1, i + 3)]
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        cx, cy, r = line[i][0], line[i][1], half[i] * 1.05
        n = max(3, int(r * 2 / 0.95))
        for j in range(n):
            v = (j + (0.5 if k % 2 else 0.0) + 0.25) / n * 2 - 1        # -1..1 across the back
            if abs(v) > 1:
                continue
            off = math.sin(v * math.pi / 2) * r
            px, py = cx - math.sin(ang) * off, cy + math.cos(ang) * off
            size = 0.86 * (0.55 + 0.45 * math.cos(v * math.pi / 2)) * (0.6 + 0.4 * r / 6.0)
            # lit from the top left, round like a barrel
            nx, ny = -math.sin(ang) * v, math.cos(ang) * v
            lit = 0.66 + 0.42 * math.sqrt(max(0.0, 1 - v * v)) - 0.34 * (nx * 0.7 + ny * 0.7)
            u = (at / 11.0) % 1.0
            diamond = abs(u - 0.5) * 2 + abs(v) * 1.15
            if diamond < 0.62:
                col = (58, 44, 26)
            elif diamond < 0.86:
                col = (212, 178, 84)
            else:
                col = (96, 118, 52) if abs(v) < 0.8 else (150, 150, 92)
            col = [int(np.clip(c * lit * rng.uniform(0.90, 1.08), 0, 255)) for c in col]
            c, sn, q = math.cos(ang), math.sin(ang), size * PX
            X, Y = (px - x0) * PX, (py - y0) * PX
            pts = [(X + (e * c - f * sn) * q, Y + (e * sn + f * c) * q) for e, f in ((0.95, 0), (0.1, 0.66), (-0.62, 0), (0.1, -0.66))]
            d.polygon(pts, fill=(*col, 255), outline=tuple(int(c_ * 0.55) for c_ in col) + (255,))
    # the head, asleep, on top of its own coil
    hx, hy = line[-1]
    a = line[-14]
    ang = math.atan2(hy - a[1], hx - a[0])
    c, sn = math.cos(ang), math.sin(ang)
    at = lambda e, f: ((hx - x0 + e * c - f * sn) * PX, (hy - y0 + e * sn + f * c) * PX)          # noqa: E731
    head = Image.new("RGBA", im.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)
    outline = [(-6, -5.0), (-2, -7.0), (3, -6.6), (7.5, -4.2), (10.0, -1.8), (10.4, 0), (10.0, 1.8), (7.5, 4.2), (3, 6.6), (-2, 7.0), (-6, 5.0)]
    pts = [tuple(q) for q in Painter.spline(outline + [outline[0]])]
    hd.polygon([at(*q) for q in pts], fill=(104, 122, 56, 255), outline=(40, 46, 22, 255))
    for _ in range(900):                                                                             # its scales
        e, f = rng.uniform(-6, 10), rng.uniform(-7, 7)
        if (e / 10.5) ** 2 + (f / 6.4) ** 2 > 0.92:
            continue
        lit = 0.92 - 0.045 * ((-sn * 0 + c) * f * 0.7 + sn * 0) + rng.uniform(-0.08, 0.08)
        base = (212, 178, 84) if abs(abs(f) - (3.2 - 0.18 * e)) < 0.55 else (58, 44, 26) if abs(f) < 1.2 and e < 4 else (108, 126, 58)
        X, Y = at(e, f)
        r = 0.42 * PX
        hd.polygon([(X + r * c, Y + r * sn), (X - r * 0.6 * sn, Y + r * 0.6 * c), (X - r * 0.7 * c, Y - r * 0.7 * sn), (X + r * 0.6 * sn, Y - r * 0.6 * c)],
                   fill=tuple(int(np.clip(b * lit, 0, 255)) for b in base) + (255,), outline=(44, 48, 24, 255))
    for side in (-1, 1):
        hd.line([at(2.2, side * 4.6), at(3.6, side * 5.1), at(5.0, side * 4.4)], fill=(24, 20, 10, 255), width=int(PX * 0.42))      # shut eyes
        hd.ellipse([at(8.8, side * 1.1)[0] - 4, at(8.8, side * 1.1)[1] - 4, at(8.8, side * 1.1)[0] + 4, at(8.8, side * 1.1)[1] + 4], fill=(24, 20, 10, 255))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.putalpha(head.getchannel("A").filter(ImageFilter.GaussianBlur(PX * 0.7)).point(lambda v: int(v * 0.6)))
    im.alpha_composite(sh, (int(PX * 0.6), int(PX * 0.6)))
    im.alpha_composite(head)
    # two hundred years of moss, and the odd bare patch where the monkeys sit
    A = np.asarray(im, np.float32).copy()
    g = rng.random((h // 3 + 2, w // 3 + 2)).astype(np.float32)
    moss = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((im.width, im.height), Image.BICUBIC), np.float32) / 255
    k = np.clip((moss - 0.60) * 5.0, 0, 0.80)[..., None] * (A[..., 3:] > 0)
    leaf = np.asarray(Image.open(ROOT / "assets/tiles/ashenvale/materials/av_forest_grass.png").convert("RGB").resize((256, 256)), np.float32)
    leaf = np.tile(leaf, (im.height // 256 + 1, im.width // 256 + 1, 1))[:im.height, :im.width] * np.array([0.95, 1.12, 0.62], np.float32)
    A[..., :3] = A[..., :3] * (1 - k) + np.clip(leaf, 0, 255) * k
    yy, xx = np.mgrid[0:h * 4, 0:w * 4] / 4.0 + 0.125                       # nothing where it's gone underground
    there = np.clip((BODY(xx + x0, yy + y0) + 0.9) / 0.7, 0, 1).astype(np.float32)
    A[..., 3] *= np.asarray(Image.fromarray((there * 255).astype(np.uint8)).resize((im.width, im.height), Image.BICUBIC), np.float32) / 255
    OUT.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)).save(OUT)
    print(OUT, im.size)


if __name__ == "__main__":
    main()
