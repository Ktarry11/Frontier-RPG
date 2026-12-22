"""Mazthoril's clutch: a cluster of eggs the game already has, frozen solid. Writes assets/tiles/winterspring/props/mz_frozen_eggs.png.

    PYTHONPATH=. python3 tools/freeze_mazthoril_eggs.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path("assets/tiles/winterspring/props/mz_frozen_eggs.png")

if __name__ == "__main__":
    a = np.asarray(Image.open("assets/tiles/feralas/writhing_deep_props/wd_egg_cluster.png").convert("RGBA"), np.float32).copy()
    g = a[..., :3].mean(-1, keepdims=True) / 255
    cold = np.array([70, 128, 190]) * (1 - g) * g * 2.2 + np.array([214, 240, 255]) * g ** 1.15
    a[..., :3] = np.clip(cold * 0.88 + a[..., :3] * 0.12, 0, 255)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(a.astype(np.uint8)).save(OUT)
