#!/usr/bin/env python3
"""Cut one magenta sheet of loose figures into named PNGs, each trimmed to itself and all of them at the size that they were drawn.

    python3 tools/slice_named_sheet.py <sheet.png> <columns> <rows> <folder> <name> <name> ...

A figure's whatever's biggest in its cell. Every loose bit (a spark, a coin, a page) goes with the figure that it's nearest to.
Purple that's *inside* a figure is paint and stays solid: only what the background can reach is keyed.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage


def key(rgb):
    """-> RGBA. Magenta's where red and blue are both high and green isn't, and the key's soft along the edge."""
    f = rgb.astype(np.float32)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    far = np.sqrt((r - 255) ** 2 + (g - 0) ** 2 + (b - 255) ** 2)
    alpha = np.clip((far - 60) / 110, 0, 1)
    pinkish = (np.minimum(r, b) - g > 95) & (abs(r - b) < 75)
    clear = alpha < 0.35
    lab, n = ndimage.label(clear)
    size = ndimage.sum(clear, lab, range(n + 1))
    back = np.isin(lab, np.where(size > 12)[0]) & clear
    edge = ndimage.binary_dilation(back, iterations=3)              # softness belongs to the rim (and to steam, which is pinkish all through)
    a = np.where(back, 0, np.where(edge | pinkish, alpha, 1))
    a = np.where(alpha < 0.12, 0, a)
    k = np.clip(a, 0.08, 1)[..., None]
    un = np.clip((f - (1 - k) * np.array([255, 0, 255], np.float32)) / k, 0, 255)
    spill = (edge | pinkish) & (np.minimum(un[..., 0], un[..., 2]) > un[..., 1])
    m = np.maximum(un[..., 1], np.minimum(un[..., 0], un[..., 2]) * 0.55)
    un[..., 0] = np.where(spill & (un[..., 0] > m) & (un[..., 0] < un[..., 2] * 1.35), np.minimum(un[..., 0], m * 1.15), un[..., 0])
    un[..., 2] = np.where(spill & (un[..., 2] > m) & (a < 1), np.minimum(un[..., 2], np.maximum(m * 1.15, un[..., 0])), un[..., 2])
    return np.dstack([un, a * 255]).round().clip(0, 255).astype(np.uint8)


def cut(sheet, cols, rows, names):
    im = key(np.asarray(Image.open(sheet).convert("RGB")))
    h, w = im.shape[:2]
    solid = im[..., 3] > 60
    lab, n = ndimage.label(solid, structure=np.ones((3, 3)))
    ids = np.arange(1, n + 1)
    size, mid = ndimage.sum(solid, lab, ids), ndimage.center_of_mass(solid, lab, ids)
    best = {}
    for i, s, (y, x) in zip(ids, size, mid):
        c = int(y / h * rows) * cols + int(x / w * cols)
        if s > best.get(c, (0, 0))[0]:
            best[c] = (s, i)
    assert len(best) == cols * rows == len(names), (len(best), len(names))
    seat = np.zeros(n + 1, int)
    for c, (_s, i) in best.items():
        seat[i] = c + 1
    big = seat[lab]
    near = ndimage.distance_transform_edt(big == 0, return_distances=False, return_indices=True)
    own = big[tuple(near)]
    for i, (y, x) in zip(ids, mid):                                 # a loose bit's never shared between two of them
        if seat[i] == 0:
            own[lab == i] = np.bincount(own[lab == i]).argmax()
    for c, name in enumerate(names):
        a = im.copy()
        a[..., 3] = np.where(own == c + 1, a[..., 3], 0)
        ys, xs = np.where(a[..., 3] > 20)
        yield name, Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


if __name__ == "__main__":
    folder = Path(sys.argv[4])
    for name, im in cut(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[5:]):
        im.save(folder / f"{name}.png")
        print(name, im.size)
