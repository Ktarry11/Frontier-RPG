"""The Emberdeep's ferry: a boat and a pier end the game already has, burnt. The boat's cut down to its waterline along a ragged edge that's still
glowing. Writes assets/tiles/emberdeep/props/em_*.png.

    PYTHONPATH=. python3 tools/char_emberdeep_ferry.py
"""
import random
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path("assets/tiles/emberdeep/props")


def char(im, dark):
    a = np.asarray(im.convert("RGBA"), np.float32).copy()
    g = a[..., :3].mean(-1, keepdims=True)
    a[..., :3] = np.clip((g * 0.85 + a[..., :3] * 0.15) * dark * np.array([1.08, 0.98, 0.92]), 0, 255)
    return a


def burn_down(a, at, seed):
    """Everything above a ragged line goes, and the line glows."""
    rnd, h, w = random.Random(seed), a.shape[0], a.shape[1]
    y = at * h
    for x in range(w):
        y = min(max(y + rnd.choice((-3, -1, 0, 0, 1, 3)), (at - 0.05) * h), (at + 0.05) * h)
        col = a[:, x]
        col[:int(y), 3] = 0
        for i in range(12):
            k = int(y) + i
            if k < h and col[k, 3] > 40:
                t = 1 - i / 12
                col[k, :3] = col[k, :3] * (1 - t) + np.array([255, 120 + 80 * t, 30]) * t
    return a


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    boat = Image.open("assets/buildings/fm_crossing_boat.png")
    boat = boat.crop(boat.getbbox())
    a = Image.fromarray(burn_down(char(boat, 0.50), 0.70, 5).astype(np.uint8))
    a.crop(a.getbbox()).save(OUT / "em_burnt_ferry.png")
    pier = Image.open("assets/buildings/fm_pier_end.png")
    Image.fromarray(char(pier, 0.62).astype(np.uint8)).save(OUT / "em_landing.png")
