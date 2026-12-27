"""The Colorless Country's battle backgrounds, made out of ones we've already got with the color let out of them (26 Dec 2026). Run once: PYTHONPATH=. python3 tools/colorless_backgrounds.py"""
import glob
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path("assets/backgrounds")


def load(name):
    return np.asarray(Image.open(sorted(glob.glob(f"assets/backgrounds/{name}/*.*"))[0]).convert("RGB"), np.float32) / 255


def grey(px, keep=0.05, gain=1.06):
    g = (px @ np.array([.3, .59, .11], np.float32))[..., None]
    return np.clip((g + (px - g) * keep) * gain, 0, 1)


def tint(px, rgb, gain=1.0):
    g = (px @ np.array([.3, .59, .11], np.float32))[..., None]
    c = np.array(rgb, np.float32)
    return np.clip(np.where(g < .5, 2 * g * c, 1 - 2 * (1 - g) * (1 - c)) * gain, 0, 1)


def save(name, px):
    (OUT / name).mkdir(exist_ok=True)
    Image.fromarray((np.clip(px, 0, 1) * 255).astype(np.uint8)).save(OUT / name / f"{name}.jpg", quality=84, optimize=True)


if __name__ == "__main__":
    land = load("hb_undelivered")
    flat = grey(land)
    save("cc_country", flat)
    r, g, b = land[..., 0], land[..., 1], land[..., 2]
    low = np.linspace(0, 1, land.shape[0])[:, None] > .42
    flowers = np.clip((np.minimum(r, b) - g) * 9, 0, 1) * low                       # the purple in the picture
    grass = np.clip((g - np.maximum(b, r * .98)) * 7, 0, 1) * np.clip((np.linspace(0, 1, land.shape[0])[:, None] - .5) * 5, 0, 1)
    for name, c in (("cc_madder", (.80, .16, .15)), ("cc_weld", (.92, .74, .12)), ("cc_woad", (.16, .36, .80))):
        t = tint(land, c, 1.08)
        m = np.maximum(flowers, grass * .55)[..., None]
        save(name, flat * (1 - m) + t * m)
    save("cc_vats", grey(load("keep"), .12, 1.25))
    cave = load("hb_dark_quarter")
    save("cc_warren", np.clip(grey(cave, .03, 1.0) * .75 + .3, 0, 1))
    save("cc_ochre", tint(cave, (.74, .42, .17), 1.05))
