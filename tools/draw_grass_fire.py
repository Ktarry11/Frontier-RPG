"""Burning grass for the Steppes' fire lines: the flames off two painted bonfires, set in a ragged row along the ground (23 Dec 2026).

    PYTHONPATH=. python3 tools/draw_grass_fire.py
"""
import glob

import numpy as np
from PIL import Image

OUT = "assets/tiles/burning_steppes/props/"


def flame(name, cut):
    a = Image.open(glob.glob(f"assets/**/{name}.png", recursive=True)[0]).convert("RGBA")
    a = a.crop(a.getbbox())
    h = int(a.height * cut)
    p = np.asarray(a.crop((0, 0, a.width, h)), np.float32).copy()
    r, g, b = p[..., 0], p[..., 1], p[..., 2]
    hot = np.clip((r - b - 70) / 60, 0, 1) * np.clip((r - 130) / 60, 0, 1)      # only what's burning, not the logs or the smoke
    y = np.linspace(0, 1, h)[:, None]
    p[..., 3] *= hot * np.clip((1.02 - y) / 0.16, 0, 1)
    im = Image.fromarray(p.astype(np.uint8), "RGBA")
    return im.crop(im.getbbox())


def row(seed, name):
    rng = np.random.default_rng(seed)
    F = [flame("moj_spirit_fire", 0.66), flame("fe_ogre_bonfire", 0.62), flame("campfire_ring", 0.66)]
    W, H = 640, 300
    S = Image.new("RGBA", (W, H))
    for i, x in enumerate(np.linspace(46, W - 46, 9)):
        f = F[rng.integers(len(F))]
        h = int(rng.uniform(90, 232) * (1 - 0.35 * abs(x - W / 2) / (W / 2)))
        f = f.resize((max(8, int(f.width * h / f.height * rng.uniform(0.8, 1.1))), h), Image.LANCZOS)
        if rng.random() < 0.5:
            f = f.transpose(Image.FLIP_LEFT_RIGHT)
        S.alpha_composite(f, (int(max(0, min(W - f.width, x - f.width / 2))), int(H - 14 - h + rng.uniform(-8, 8))))
    S = S.crop(S.getbbox())
    S.save(OUT + name)
    print(name, S.size)


if __name__ == "__main__":
    for i, n in enumerate("abc"):
        row(20 + i, f"bs_grass_fire_{n}.png")
