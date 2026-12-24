#!/usr/bin/env python3
"""Kyle's three sheets of 24 Dec 2026 (docs/raid_mount_art_prompts.md): RM1 and RM2, twelve mounts in four facings, and
RM3, six tabards and twelve sets of reins.

    PYTHONPATH=. python3 tools/slice_raid_mounts.py RM1.png RM2.png RM3.png

Three of the animals were drawn facing left in the row for facing right; theirs is the left one mirrored.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageOps
from scipy import ndimage

ROOT = Path(__file__).resolve().parent.parent
MOUNTS = ROOT / "assets/mounts"
RM1 = "unhinged shade_of_the_hush caged_thunder eclipse_kodo least_coil red_glass_destrier".split()
RM2 = "wolf_that_fell_upward long_hunt_smoke_stag unjoined_own_camel freewater_oryx festival_fox moon_drowned_moth".split()
MIRROR = ("shade_of_the_hush", "red_glass_destrier", "long_hunt_smoke_stag")
TABARDS = "everlook nine_banners the_long_hunt the_unclaimed the_unjoined thorium_brotherhood".split()


def despill(im):
    """Take the last of the magenta out of the soft edges (smoke, fire, fur)."""
    a = np.array(im.convert("RGBA")).astype(np.int16)
    m = np.clip(np.minimum(a[..., 0], a[..., 2]) - a[..., 1], 0, 255)
    a[..., 0] -= m
    a[..., 2] -= m
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def key(cell):
    a = np.array(cell.convert("RGB")).astype(float)
    level = np.minimum(a[..., 0], a[..., 2])
    s = np.clip((level - a[..., 1]) / 235.0, 0, 1)
    alpha = np.clip(1 - s * 1.05, 0, 1)
    alpha[s < 0.12] = 1
    col = np.where(alpha[..., None] > 0.02, (a - np.array([251, 2, 252]) * (1 - alpha[..., None])) /
                   np.maximum(alpha[..., None], 0.02), 0)
    out = np.dstack([np.clip(col, 0, 255), alpha * 255]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def icons(sheet):
    im = Image.open(sheet)
    rgb = np.array(im.convert("RGB")).astype(int)
    ink = ~((rgb[..., 0] > 200) & (rgb[..., 2] > 200) & (rgb[..., 1] < 90))
    lab, n = ndimage.label(ndimage.binary_dilation(ink, iterations=5))
    boxes = [(sl, int((lab[sl] == i + 1).sum())) for i, sl in enumerate(ndimage.find_objects(lab))]
    big = sorted([sl for sl, size in boxes if size > 4000], key=lambda s: (s[0].start + s[0].stop) // 2)
    assert len(big) == 18, len(big)
    order = [sl for k in range(0, 18, 6) for sl in sorted(big[k:k + 6], key=lambda s: s[1].start)]
    names = [f"assets/icons/gear/tabard_{t}.png" for t in TABARDS] + \
            [f"assets/icons/collection/col_reins_{m}.png" for m in RM1 + RM2]
    for sl, name in zip(order, names):
        pic = despill(key(im.crop((sl[1].start, sl[0].start, sl[1].stop, sl[0].stop))))
        pic = pic.crop(pic.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox())
        side = int(max(pic.size) * 1.06)
        sq = Image.new("RGBA", (side, side))
        sq.paste(pic, ((side - pic.width) // 2, (side - pic.height) // 2))
        sq.resize((96, 96), Image.LANCZOS).save(ROOT / name)


def main():
    for sheet, ids in ((sys.argv[1], RM1), (sys.argv[2], RM2)):
        subprocess.run([sys.executable, str(ROOT / "tools/asset_pipeline/slice_mount_sheet.py"), sheet, *ids, "--grid"],
                       check=True, stdout=subprocess.DEVNULL)
        for m in ids:
            for f in ("down", "left", "right", "up"):
                p = MOUNTS / f"{m}_{f}.png"
                im = despill(Image.open(p))
                if m == "wolf_that_fell_upward":        # gold all through: no blue left in the flames
                    r, g, b, a = im.split()
                    im = Image.merge("RGBA", (r, g, ImageChops.darker(b, g.point(lambda v: int(v * 0.72))), a))
                im.save(p)
            if m in MIRROR:
                ImageOps.mirror(Image.open(MOUNTS / f"{m}_left.png")).save(MOUNTS / f"{m}_right.png")
    icons(sys.argv[3])


if __name__ == "__main__":
    main()
