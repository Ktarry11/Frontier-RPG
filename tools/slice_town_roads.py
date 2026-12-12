#!/usr/bin/env python3
"""Slice the town's road surfaces sheet (RD1, claude/town_buildings_tb2_tb4_prompts.md) into seamless textures.

    python3 tools/slice_town_roads.py tools/tile_sheets/town_rd1.png

A 4 x 2 grid of cells, left to right then top to bottom, named NAMES. Generated "seamless" textures rarely are, so
each cell is made to tile here: the cell is laid over a copy of itself rolled by half in each direction, the copy
showing only near the edges (a smooth weight that is 1 in the middle and 0 at the border). The edges then come from
the middle of the picture, which continues into itself, and the seams vanish. Output: assets/tiles/frontier_town/roads/.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/tiles/frontier_town/roads"
NAMES = ["road_brick", "road_boardwalk", "road_gravel", "road_sand",
         "road_snow", "road_terracotta", "road_elven", "road_seamglass"]
INSET = 6


def seamless(a):
    h, w = a.shape[:2]
    rolled = np.roll(np.roll(a, h // 2, axis=0), w // 2, axis=1)
    ys = np.minimum(np.arange(h), h - 1 - np.arange(h)) / (h / 2)
    xs = np.minimum(np.arange(w), w - 1 - np.arange(w)) / (w / 2)
    wgt = np.clip(np.minimum(ys[:, None], xs[None, :]) * 3.0, 0, 1)[..., None]
    return a * wgt + rolled * (1 - wgt)


def main(sheet):
    im = Image.open(sheet).convert("RGB")
    W, H = im.size
    cw, ch = W / 4, H / 2
    OUT.mkdir(parents=True, exist_ok=True)
    for i, name in enumerate(NAMES):
        x0, y0 = int((i % 4) * cw) + INSET, int((i // 4) * ch) + INSET
        cell = im.crop((x0, y0, int(x0 + cw) - 2 * INSET, int(y0 + ch) - 2 * INSET))
        a = seamless(np.asarray(cell, np.float32))
        Image.fromarray(np.clip(a, 0, 255).astype("uint8")).save(OUT / f"{name}.png")
        print(name, cell.size)


if __name__ == "__main__":
    main(sys.argv[1])
