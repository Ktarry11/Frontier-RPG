#!/usr/bin/env python3
"""Cut the sheet of the Kharad's ordinary people (TV1, docs/thunvald_art_prompts.md) into assets/creatures/th_<who>.png.

    python3 tools/slice_kharad_people.py <sheet.png>
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from slice_icon_sheet import key_magenta      # noqa: E402

NAMES = ("shieldmaiden jarl berserker hunter captain gate_guard skald seer smith farmer brewer herder "
         "fisherman shipwright carver miner healer cook chain_warden flenser drummer thunder_striker gatherer high_keeper").split()


def main(sheet):
    rgb = np.asarray(Image.open(sheet).convert("RGB"))
    im = np.clip(np.asarray(key_magenta(rgb.astype(float))), 0, 255).astype(np.uint8)
    thin = im[..., 3] < 245                         # the key turns pink steam green where it's thin
    im[..., 1] = np.where(thin, np.minimum(im[..., 1], im[..., :3:2].max(-1)), im[..., 1])
    h, w = im.shape[:2]
    lab, n = ndimage.label(im[..., 3] > 60, structure=np.ones((3, 3)))
    size = ndimage.sum(im[..., 3] > 60, lab, range(1, n + 1))
    big = {i + 1: ndimage.center_of_mass(lab == i + 1) for i in np.argsort(size)[-len(NAMES):]}
    cell = {i: int(y / h * 4) * 6 + int(x / w * 6) for i, (y, x) in big.items()}
    assert sorted(cell.values()) == list(range(24)), cell
    near = ndimage.distance_transform_edt(~np.isin(lab, list(big)), return_distances=False, return_indices=True)
    owner = np.isin(lab, list(big)) * lab
    owner = owner[tuple(near)]                      # a loose spark or a bit of steam goes with whoever's nearest
    for i, c in cell.items():
        a = im.copy()
        a[..., 3] = np.where(owner == i, a[..., 3], 0)
        ys, xs = np.where(a[..., 3] > 20)
        Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA").save(ROOT / "assets/creatures" / f"th_{NAMES[c]}.png")
    print(len(cell), "cut")


if __name__ == "__main__":
    main(sys.argv[1])
