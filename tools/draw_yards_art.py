#!/usr/bin/env python3
"""Two pieces for the Admiralty's dungeons, made from the game's own art: chalk on the mould loft's boards, and the war airship
redrawn four times the size, because she stands twelve tiles and more tall in the slips and the small picture went to blocks.

    PYTHONPATH=. python3 tools/draw_yards_art.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

A = Path(__file__).resolve().parent.parent / "assets"


def chalk():
    a = np.asarray(Image.open(A / "tiles/caelora/ground/cs_plank_walk.png").convert("RGB")).astype(float)
    n = a.shape[0]
    rng = np.random.default_rng(7)
    f = np.fft.fft2(rng.normal(size=(n, n)))
    k = np.hypot(*np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n * .35))      # rubbed along the grain
    k[0, 0] = 1
    g = np.real(np.fft.ifft2(f / k ** .55))
    g = (g - g.min()) / (g.max() - g.min())
    m = np.clip((g - .36) * 4.2, 0, .88)[..., None]
    m = m * (a.mean(2, keepdims=True) > 70)                                             # it misses the gaps between the boards
    out = a * .62 * (1 - m) + np.array((226, 230, 228.0)) * m
    Image.fromarray(out.clip(0, 255).astype("uint8")).save(A / "tiles/caelora/ground/cs_loft_chalk.png")


def ship():
    im = Image.open(A / "buildings/ae_airship_war.png").convert("RGBA")
    big = im.resize((im.width * 4, im.height * 4), Image.LANCZOS).filter(ImageFilter.UnsharpMask(4, 35, 2))
    al = np.asarray(im.getchannel("A").resize(big.size, Image.BICUBIC)).astype(float)
    big.putalpha(Image.fromarray(np.clip((al - 90) * 3, 0, 255).astype("uint8")))
    big.save(A / "tiles/sky/props/ab_warship_great.png")


if __name__ == "__main__":
    chalk()
    ship()
