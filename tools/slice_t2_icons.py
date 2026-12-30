#!/usr/bin/env python3
"""Cuts Kyle's thirteen T2 icon sheets (30 Dec 2026) into the game. The sheets themselves aren't kept in the repo.

    PYTHONPATH=.:tools python3 tools/slice_t2_icons.py DIR        DIR holds 1.png to 13.png

1 to 6 are the class sets, six to a sheet, then four rows of raid armor; 7 and 8 are raid armor; 9 to 13 are the weapons, and sixteen cloaks. Which weapon's which is data/items/t2_weapon_icons.json, in the sheets' own order."""
import json
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/icons/gear"
CLASSES = ("warrior", "paladin", "knight_of_xoroth", "guardian", "legionnaire", "sun_cleric", "starcaller", "primalist", "shaman", "hunter", "witch_hunter", "tinker", "venomancer", "reaper", "rogue", "druid", "barbarian", "witch_doctor",
           "felsworn", "templar", "bloodmage", "ranger", "runemaster", "priest", "mage", "warlock", "necromancer", "pyromancer", "chronomancer", "stormbringer", "cultist", "tideweaver")
SIX = ("head", "shoulder", "chest", "hands", "legs", "feet")
EIGHT = ("head", "shoulder", "chest", "wrist", "hands", "waist", "legs", "feet")
KINDS = ("cloth", "leather", "mail", "plate")


def runs(line, least):
    """Where a row or a column has something on it that isn't the backdrop."""
    out, start = [], None
    for i, on in enumerate(list(line) + [False]):
        if on and start is None:
            start = i
        elif not on and start is not None:
            if i - start >= least:
                out.append((start, i))
            start = None
    return out


def cells(path, cols, rows):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(int)
    on = ~((a[..., 0] > 190) & (a[..., 1] < 95) & (a[..., 2] > 190))
    ys = runs(on.mean(axis=1) > .25, 40)
    if len(ys) != rows:
        raise SystemExit(f"{path}: {len(ys)} rows, not {rows}")
    for y0, y1 in ys:
        xs = runs(on[y0:y1].mean(axis=0) > .4, 40)
        if len(xs) != cols:
            raise SystemExit(f"{path}: {len(xs)} columns, not {cols}")
        for x0, x1 in xs:
            yield im.crop((x0, y0, x1, y1))


def icon(im, size=64):
    """One square picture: a wide cell loses a bit off its two ends and not off the middle, and the corners outside its frame are cut away."""
    w, h = im.size
    d = max(2, round(min(w, h) * .018))                  # the backdrop bleeds into the first pixel or two
    im = im.crop((d, d, w - d, h - d))
    w, h = im.size
    if w > h * 1.06:                                     # the weapons came in cells wider than they're tall: put the whole thing on a square of its own dark gray, a little squeezed
        side = round((w + h) / 2)
        im = im.resize((side, side), Image.LANCZOS)
    im = im.resize((size, size), Image.LANCZOS)
    a = np.asarray(im.convert("RGBA")).copy()
    pink = (a[..., 0].astype(int) > 110) & (a[..., 1] < 70) & (a[..., 2].astype(int) > 110) & (abs(a[..., 0].astype(int) - a[..., 2]) < 60)
    edge = np.zeros(pink.shape, bool)
    edge[:4] = edge[-4:] = True
    edge[:, :4] = edge[:, -4:] = True
    a[pink & edge] = 0
    return Image.fromarray(a, "RGBA")


def slug(name):
    return re.sub(r"[^a-z0-9]+", "_", name.lower().replace("'", "")).strip("_")


def main(folder):
    src, n = Path(folder), 0
    for s in range(6):
        for i, c in enumerate(cells(src / f"{s + 1}.png", 6, 6)):
            row, col = divmod(i, 6)
            k = s * 6 + row
            name = f"t2_{CLASSES[k]}_{SIX[col]}" if k < 32 else f"gear_t2a_wild_{KINDS[k - 32]}_{SIX[col]}"
            icon(c).save(OUT / f"{name}.png")
            n += 1
    for s, look in ((7, "sky"), (8, "deep")):
        for i, c in enumerate(cells(src / f"{s}.png", 8, 4)):
            row, col = divmod(i, 8)
            icon(c).save(OUT / f"gear_t2a_{look}_{KINDS[row]}_{EIGHT[col]}.png")
            n += 1
    names = json.loads((ROOT / "data/items/t2_weapon_icons.json").read_text(encoding="utf-8"))["order"]
    every = [c for s in range(9, 14) for c in cells(src / f"{s}.png", 6, 6)]
    for i, c in enumerate(every):
        icon(c).save(OUT / (f"gear_t2w_{slug(names[i])}.png" if i < len(names) else f"gear_t2a_cloak_{i - len(names) + 1:02d}.png"))
        n += 1
    print(n, "pictures")


if __name__ == "__main__":
    main(sys.argv[1])
