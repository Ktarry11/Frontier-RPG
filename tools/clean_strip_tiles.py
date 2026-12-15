#!/usr/bin/env python3
"""Clean copies of ground tiles that came with a strip of some other texture across an edge.

    PYTHONPATH=. python3 tools/clean_strip_tiles.py [--check]

Found 15 Dec 2026: a handful of the sky and Kharad ground tiles have a band of a different texture baked into their top
or bottom edge (a starfield, gravel, a stone border), so they paint as stripes wherever they tile. This writes
<name>_clean.png next to each, the band cropped off and the rest scaled back to the tile's size (the painter makes
every tile seamless itself, tools/bake_ashenvale._seamless), and leaves the originals alone: older zones are baked
from them and would need rebaking. New bakes point at the _clean copies.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent

#: the tiles with a strip, by their path under assets/tiles
BROKEN = [
    "sky/ground/vy_rain_pool",
    "sky/ground/vy_lightning_glass",
    "sky/ground/vy_slate_gravel",
    "sky/ground/kh_temple_floor",
    "sky/ground/kh_frost_stone",
    "sky/ground/kh_citadel_wall",
    "sky/ground/kh_relief_wall",
    "sky/ground/kh_white_marble",
    "sky/ground/kh_gravity_paving",
    "sky/ground/vy_parade_ground",            # found 15 Dec building the Veyrward March: a stone border top and bottom
]


def _bounds(a, tol=1.6):
    """The first and last rows that belong to the tile, not to a strip: rows near an edge whose colour sits well off
    the middle's are cut."""
    h = a.shape[0]
    rows = a.reshape(h, -1, 3).mean(1)
    mid = rows[int(h * 0.25):int(h * 0.75)]
    mu, sd = mid.mean(0), mid.std(0) + 1.0
    off = (np.abs(rows - mu) / sd).max(1) > tol * 2.0
    top = 0
    while top < h * 0.2 and off[top:top + 3].mean() > 0.5:
        top += 1
    bot = h
    while bot > h * 0.8 and off[bot - 3:bot].mean() > 0.5:
        bot -= 1
    return top, bot


def clean(rel):
    src = ROOT / "assets/tiles" / f"{rel}.png"
    im = Image.open(src).convert("RGBA")
    a = np.asarray(im.convert("RGB")).astype(float)
    top, bot = _bounds(a)
    # a few rows more off whichever edge was cut, so no blend row from the strip survives
    top = top + 3 if top else 0
    bot = bot - 3 if bot < a.shape[0] else bot
    out = im.crop((0, top, im.width, bot)).resize(im.size, Image.LANCZOS)
    dst = src.with_name(src.stem + "_clean.png")
    out.save(dst)
    return dst, top, im.height - bot


def main():
    for rel in BROKEN:
        dst, top, bot = clean(rel)
        print(f"{rel}: cut {top} rows off the top, {bot} off the bottom -> {dst.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
