"""The Frozen Deep's great chains, a link at a time: lying flat and stood on edge, for each diagonal. Writes assets/tiles/sky/props/vg_link_*.png,
and the Hollow Below's, rusted, along and up: assets/tiles/desolace/props/hb_link_*.png (all five tiles square).

    PYTHONPATH=. python3 tools/draw_vorgrun_chain.py
"""
import numpy as np
from PIL import Image

N = 192


def link(kind, turn, old=False):
    """A forged iron link by its distance from the middle of its bar: lit from the top left, frost along the top."""
    y, x = np.mgrid[0:N, 0:N].astype(np.float32)
    x, y = x - N / 2, y - N / 2
    a = np.radians({"l": 45, "r": -45, "h": 0, "v": 90}[turn])
    u, v = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a)
    half, r, bar = 44.0, (34.0 if kind == "flat" else 0.0), 15.0
    du = np.maximum(np.abs(u) - half, 0)
    run = np.hypot(du, v)
    d = np.abs(run - r) if r else run
    cover = np.clip(bar - d + 0.5, 0, 1)
    h = np.sqrt(np.clip(1 - (d / bar) ** 2, 0, 1))                       # how high the bar stands here
    gy, gx = np.gradient(h * bar)
    lit = np.clip(0.55 - (gx * 0.55 + gy * 0.75) * 0.55, 0.12, 1.25)
    rng = np.random.default_rng(7)
    grain = np.asarray(Image.fromarray((rng.random((24, 24)) * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC), np.float32) / 255
    col = np.stack([lit * (96 + 26 * grain), lit * (104 + 26 * grain), lit * (124 + 24 * grain)], -1)
    if old:                                                               # black iron, rusted, with no frost on it
        col = col * np.array([1.62, 1.34, 1.06]) + 70 * np.clip(lit - 0.62, 0, 1)[..., None]
    frost = (0.0 if old else 1.0) * np.clip((lit - 0.72) * 2.4, 0, 1)[..., None] * (0.45 + 0.55 * grain[..., None])
    col = col * (1 - frost) + np.array([214, 234, 250]) * frost
    edge = np.clip((d - bar + 3.5) / 3.5, 0, 1)[..., None]
    col = col * (1 - edge * 0.8)
    im = Image.fromarray(np.dstack([np.clip(col, 0, 255), cover * 255]).astype(np.uint8), "RGBA")
    return im if old else im.crop(im.getbbox())


if __name__ == "__main__":
    for k in ("flat", "edge"):
        for t in ("l", "r"):
            link(k, t).save(f"assets/tiles/sky/props/vg_link_{k}_{t}.png")
        for t in ("h", "v"):
            link(k, t, old=True).save(f"assets/tiles/desolace/props/hb_link_{k}_{t}.png")
