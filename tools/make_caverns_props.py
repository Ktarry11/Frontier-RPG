#!/usr/bin/env python3
"""The Caverns of Time's props made out of ours: the Red Court's houses, trees and fountains in its own colours (Kyle: tinting old
art is fine). Kyle's sheets CP3 and CB1 take their places when they're cut. Writes assets/tiles/caverns/props/cv_*.png.

    PYTHONPATH=. python3 tools/make_caverns_props.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

from tools import caverns_kit as K

OUT = Path(__file__).resolve().parent.parent / K.CV
#: new name -> (ours, dark colour, light colour, how much of the old colour's kept)
MADE = {
    "cv_red_manor": ("cs_noble_manor", (26, 8, 12), (214, 150, 140), 0.12), "cv_red_fountain": ("dm_fountain_w", (24, 6, 10), (236, 120, 124), 0.08), "cv_red_door": ("dc_throne_door", (20, 4, 8), (240, 96, 104), 0.06),
    "cv_red_sapling": ("cs_rose_sapling", (52, 4, 12), (255, 92, 104), 0.25), "cv_red_throne": ("uc_throne", (20, 6, 10), (226, 130, 126), 0.10), "cv_red_mirror": ("gz_mirror_monolith", (16, 6, 10), (244, 150, 150), 0.06),
    "cv_red_column": ("dm_column_w", (30, 10, 14), (220, 160, 156), 0.05), "cv_red_statue": ("az_noble_statue", (22, 8, 12), (210, 168, 164), 0.05), "cv_red_kneeler": ("kh_kneeling_statue", (20, 8, 12), (204, 164, 162), 0.05),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (src, lo, hi, keep) in MADE.items():
        im = np.asarray(Image.open(Path(K.ROOT) / K.where(src) / f"{src}.png").convert("RGBA")).astype(float)
        lum = (im[..., :3] * (0.32, 0.5, 0.18)).sum(-1, keepdims=True) / 255
        mix = np.array(lo) + (np.array(hi) - np.array(lo)) * np.clip(lum * 1.08, 0, 1) ** 1.12
        im[..., :3] = np.clip(mix * (1 - keep) + im[..., :3] * keep, 0, 255)
        Image.fromarray(im.round().astype("uint8")).save(OUT / f"{name}.png")
    print(f"{len(MADE)} props in the Red Court's colours")


if __name__ == "__main__":
    main()
