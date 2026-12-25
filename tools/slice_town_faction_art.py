#!/usr/bin/env python3
"""Cut the faction sheets of 25 Dec 2026 (Kyle: "Which means faction background and mount and tabbard").

    python3 tools/slice_town_faction_art.py FA1.png FA2.png FA3.png FA4.png

FA1 and FA2: four card backgrounds each -> assets/ui/factions/bg_<id>.png. FA3: four mounts turned four ways -> assets/mounts. FA4: tabards, reins and standing banners.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
from tools.slice_underdark_expansion import cells  # noqa: E402

NEW = ["the_revantusk", "the_long_table", "the_kept_flame", "the_fold"]
OLD = ["unbroken_horn", "the_unclaimed", "the_unjoined", "the_long_hunt"]
MOUNTS = ["revantusk_old_boat_back", "long_table_excused_boar", "kept_flame_candle_badger", "fold_bellwether"]


def backgrounds(path, ids):
    im = Image.open(path).convert("RGB")
    W, H = im.size
    for i, fid in enumerate(ids):
        c, r = i % 2, i // 2
        im.crop((c * W // 2 + 3 * c, r * H // 2 + 3 * r, (c + 1) * W // 2 - 3 * (1 - c), (r + 1) * H // 2 - 3 * (1 - r))).resize((1024, 768), Image.LANCZOS).quantize(256, dither=Image.FLOYDSTEINBERG).save(ROOT / f"assets/ui/factions/bg_{fid}.png")


def square(im, size):
    k = (size * 0.94) / max(im.size)
    im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
    o = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    o.alpha_composite(im, ((size - im.width) // 2, (size - im.height) // 2))
    return o


def main(f1, f2, f3, f4):
    backgrounds(f1, NEW)
    backgrounds(f2, OLD)
    for name, im in cells(f3, [f"{m}_{d}" for d in ("down", "left", "right", "up") for m in MOUNTS], 4, 4):
        im.save(ROOT / f"assets/mounts/{name}.png")
    tab = Image.open(ROOT / "assets/icons/gear/tabard_everlook.png").width
    rein = Image.open(ROOT / "assets/icons/collection/col_reins_unjoined_own_camel.png").width
    for name, im in cells(f4, [f"tabard_{f}" for f in NEW] + [f"col_reins_{m}" for m in MOUNTS] + [f"fb_{f}" for f in NEW], 4, 3):
        if name.startswith("tabard"):
            square(im, tab).save(ROOT / f"assets/icons/gear/{name}.png")
        elif name.startswith("col"):
            square(im, rein).save(ROOT / f"assets/icons/collection/{name}.png")
        else:
            im.save(ROOT / f"assets/buildings/{name}.png")


if __name__ == "__main__":
    main(*sys.argv[1:5])
