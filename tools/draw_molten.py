"""Molten rock for the open zones: bright, with plates of black crust riding on it. Joins to itself on every side (23 Dec 2026).

    PYTHONPATH=. python3 tools/draw_molten.py
"""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.spatial import cKDTree

N = 512


def noise(seed, s):
    a = ndi.gaussian_filter(np.random.default_rng(seed).random((N, N)), s, mode="wrap")
    return (a - a.min()) / (a.max() - a.min())


def molten(plates, seed, name):
    rng = np.random.default_rng(seed)
    pts = rng.random((plates, 2)) * N
    allp = np.concatenate([pts + (dx * N, dy * N) for dx in (-1, 0, 1) for dy in (-1, 0, 1)])
    yy, xx = np.mgrid[0:N, 0:N].astype(float)
    wx, wy = xx + (noise(seed + 1, 7) - .5) * 34, yy + (noise(seed + 2, 7) - .5) * 34
    d, _i = cKDTree(allp).query(np.stack([wx.ravel(), wy.ravel()], 1), k=2)
    edge = ((d[:, 1] - d[:, 0]) / 2).reshape(N, N)
    keep = noise(seed + 3, 26)                                              # where there's crust at all
    crust = np.clip((edge - 5 - 16 * np.clip(0.62 - keep, 0, 1) * 2) / 5, 0, 1)
    heat = np.clip(0.55 + 0.75 * (noise(seed + 4, 12) - .5) + 0.5 * (noise(seed + 5, 3.5) - .5), 0, 1)
    ramp = np.array([(196, 44, 6), (238, 88, 10), (255, 146, 26), (255, 206, 84)], float)
    k = heat * 3
    i = np.clip(k.astype(int), 0, 2)
    hot = ramp[i] + (ramp[i + 1] - ramp[i]) * (k - i)[..., None]
    g = noise(seed + 6, 1.4)
    rock = np.array((44, 26, 24), float) * (0.7 + 0.8 * g)[..., None]
    rim = np.clip(1 - np.abs(crust - 0.35) * 2.4, 0, 1)[..., None]
    rock = rock + np.array((170, 40, 0), float) * rim * 0.55
    a = hot * (1 - crust[..., None]) + rock * crust[..., None]
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(name)


if __name__ == "__main__":
    molten(46, 5, "assets/tiles/searing_gorge/materials/sg_molten.png")
    print("molten rock")
