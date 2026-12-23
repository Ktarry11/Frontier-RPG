#!/usr/bin/env python3
"""Two grounds for Maraudon: Foulspore Cavern, made here from the game's own art: the poison (the Caelora well's water,
turned violet) and the flesh of the mushroom caps you cross it on. Both repeat with no seam.

    PYTHONPATH=. python3 tools/draw_foulspore_ground.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/tiles/desolace/ground"


def _noise(n, rng, power):
    f = np.fft.fft2(rng.normal(size=(n, n)))
    k = np.hypot(*np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n))
    k[0, 0] = 1
    a = np.real(np.fft.ifft2(f / k ** power))
    return (a - a.min()) / (a.max() - a.min())


def poison():
    a = np.asarray(Image.open(ROOT / "assets/tiles/caelora/ground/cs_wellstone_dim.png").convert("RGB")).astype(float)
    v = a.mean(2) / 255
    v = np.clip((v - v.min()) / (np.percentile(v, 99) - v.min()), 0, 1)[..., None]
    lo, mid, hi = (np.array(c, float) for c in ((52, 20, 86), (126, 58, 168), (226, 170, 246)))
    out = np.where(v < .6, lo + (mid - lo) * v / .6, mid + (hi - mid) * (v - .6) / .4)
    Image.fromarray(out.clip(0, 255).astype("uint8")).save(OUT / "ds_foulspore_poison.png")
    return a.shape[0]


def cap(n):
    rng = np.random.default_rng(47)
    big, fine = _noise(n, rng, 1.6), _noise(n, rng, .8)
    base = np.array((176, 138, 150.0)) * (0.74 + .36 * big + .22 * (fine - .5))[..., None]
    yy, xx = np.mgrid[0:n, 0:n]
    spots = []
    while len(spots) < 26:
        x, y, r = rng.uniform(0, n), rng.uniform(0, n), n * rng.uniform(.014, .045)
        gap = [np.hypot(min(abs(x - a), n - abs(x - a)), min(abs(y - b), n - abs(y - b))) - r - c for a, b, c in spots]
        if all(g > n * .02 for g in gap):
            spots.append((x, y, r))
    for x, y, r in spots:
        dx, dy = (xx - x + n / 2) % n - n / 2, (yy - y + n / 2) % n - n / 2
        d = np.hypot(dx, dy * 1.15) + (fine - .5) * r * .9
        m = np.clip((r - d) / (r * .22) + .5, 0, 1)[..., None]
        rim = np.clip(1 - abs(d - r * 1.12) / (r * .28), 0, 1)[..., None]
        base = base * (1 - .30 * rim)
        lit = (1.0 + .10 * (-(dx + dy) / r)).clip(.82, 1.14)[..., None]
        base = base * (1 - m) + np.array((228, 210, 206.0)) * (.9 + .16 * (fine - .5))[..., None] * lit * m
    Image.fromarray(base.clip(0, 255).astype("uint8")).save(OUT / "ds_foulspore_cap.png")


if __name__ == "__main__":
    cap(poison())
