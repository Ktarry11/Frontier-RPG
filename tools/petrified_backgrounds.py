"""The Petrified Sea's battle backgrounds, made out of ones we've already got (26 Dec 2026). Run once: PYTHONPATH=. python3 tools/petrified_backgrounds.py"""
import numpy as np
from PIL import Image

from tools.colorless_backgrounds import load, save, tint


def turned(px, deg, sat=1.0, val=1.0):
    h = np.asarray(Image.fromarray((np.clip(px, 0, 1) * 255).astype(np.uint8)).convert("HSV")).astype(np.float32)
    h[..., 0] = (h[..., 0] + deg / 360 * 256) % 256
    h[..., 1], h[..., 2] = np.clip(h[..., 1] * sat, 0, 255), np.clip(h[..., 2] * val, 0, 255)
    return np.asarray(Image.fromarray(h.astype(np.uint8), "HSV").convert("RGB")).astype(np.float32) / 255


if __name__ == "__main__":
    sea = load("cv_stopped_sea")
    warm = np.clip((sea[..., 0] - sea[..., 2]) * 3.2 + .1, 0, 1)[..., None]          # the sunset goes, and it's an ordinary bright day
    save("pt_swell", sea * (1 - warm) + tint(sea, (.62, .78, .86), 1.12) * warm)
    rock = load("crystal")
    save("pt_reef", turned(rock, 150, .85, 1.12))
    save("pt_deep", tint(rock, (.16, .42, .70), 1.0) * .55 + rock * .45)
