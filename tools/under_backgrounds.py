"""The World Below the World's battle backgrounds: the Barrens' own, turned round to the other side of the wheel, with the ground full of lights (27 Dec 2026). Run once: PYTHONPATH=. python3 tools/under_backgrounds.py"""
import cv2
import numpy as np
from PIL import Image

from tools import bone_backgrounds as B
from tools.colorless_backgrounds import load, save, tint
from tools.under_art import other

B.GROUND = "assets/tiles/under/ground/un_"


def turned(px, val=.62, sat=.9):
    im = Image.fromarray((np.clip(px, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
    return np.asarray(other(im, 196, sat, val).convert("RGB"), np.float32) / 255


def lit(px, top, power=.55, color=(1.0, .62, .28)):
    """A glow coming up off the ground, where it meets the dark."""
    h, w = px.shape[:2]
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    x = np.linspace(-1, 1, w, dtype=np.float32)[None, :, None]
    g = np.exp(-((y - top) / .10) ** 2) * np.exp(-(x / .75) ** 2) * power
    return np.clip(px + g * np.array(color, np.float32), 0, 1)


if __name__ == "__main__":
    sky = load("savanna")
    sky = np.clip(cv2.resize(sky[:, 4:-4], None, fx=2.4, fy=2.4, interpolation=cv2.INTER_CUBIC), 0, 1)
    base = turned(sky, .5)
    save("un_plain", lit(B.floor(base, "stars", .53, (2.6, 2.6, 2.9), soft=.05), .55, .30))
    save("un_dark", B.floor(base * .45, "cold", .53, (2.2, 2.2, 2.6), soft=.06))
    oasis = turned(load("savanna_oasis"), .72)
    save("un_window", oasis)
    hole = load("crystal")
    save("un_embers", lit(B.floor(tint(hole, (.20, .24, .52), .8), "blaze", .6, (2.4, 2.2, 2.2), soft=.08), .62, .6))
    save("un_well", B.floor(tint(hole, (.16, .30, .62), .85), "glass", .6, (2.8, 2.8, 3.2), soft=.08))
