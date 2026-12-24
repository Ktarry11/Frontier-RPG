#!/usr/bin/env python3
"""The Long Hunt's art out of ours: the stag the colour of smoke (the Lumen Stag's figure), its reins and the town banner.

    PYTHONPATH=. python3 tools/make_long_hunt_art.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

A = Path(__file__).resolve().parent.parent / "assets"


def smoke(src, dst, tint, light=0.8):
    im = np.asarray(Image.open(src).convert("RGBA")).astype(float)
    lum = (im[..., :3] * (0.3, 0.55, 0.15)).sum(-1, keepdims=True) / 255
    out = im.copy()
    out[..., :3] = np.clip((lum ** 1.15) * np.array(tint) * light, 0, 255)
    Image.fromarray(out.round().astype("uint8")).save(dst)


def main():
    for d in ("down", "left", "right", "up"):
        smoke(A / f"mounts/aetherian_lumen_stag_{d}.png", A / f"mounts/long_hunt_smoke_stag_{d}.png", (196, 204, 222))
    smoke(A / "icons/collection/col_reins_aetherian_lumen_stag.png", A / "icons/collection/col_reins_long_hunt_smoke_stag.png", (200, 206, 222), 1.0)
    smoke(A / "buildings/fb_the_unjoined.png", A / "buildings/fb_the_long_hunt.png", (236, 176, 116), 1.05)
    print("the smoke stag, its reins and the banner")


if __name__ == "__main__":
    main()
