#!/usr/bin/env python3
"""
Kyle's sea backdrop sheets -> the renderer's depth layers (claude/underwater_backdrop_prompts.md).

    PYTHONPATH=. python3 tools/slice_sea_backdrops.py [--preview OUT_DIR]

Each sheet (assets/source_art/sea/sea_<tier>_sheet.png) is three squares side by side: far (opaque floor) | mid
(clumps on magenta) | near (big pieces on magenta). This cuts them apart and writes
assets/tiles/sky/backdrop/sea_<tier>_far/mid/near.png at 1024 px:

  far   trimmed of its magenta frame, then made seamless: an offset copy is cross-faded in at the edges, so the
        tile's left edge meets its right and its top meets its bottom without a line.
  mid,  magenta keyed out by "magenta-ness" (min(R, B) - G), NOT plain colour distance: the abyss's anemones are hot
  near  pink, (253, 73, 218) sits 78 from the key (246, 2, 251), and a distance key would eat them. The fringe is
        un-mixed from the magenta it was blended with, and the alpha fades out a few px from the tile's edges so a
        piece that touches one doesn't leave a hard cut where the tile repeats.

A standalone far (assets/source_art/sea/sea_<tier>_far.png) wins over the sheet's far: Kyle's sunlit Shallows floor.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets/source_art/sea"
OUT = ROOT / "assets/tiles/sky/backdrop"
SIZE = 1024
TIERS = ("shallows", "kelp", "coral", "abyss")
#: how hard to pull magenta fringe out (red/blue capped at green + this); None where the tier's own art is pink/violet
DESPILL = {"kelp": 30, "shallows": None, "coral": None, "abyss": None}
KEY = np.array((246, 2, 251), np.float32)


def magentaness(a):
    return np.minimum(a[..., 0], a[..., 2]) - a[..., 1]


def trim_frame(im):
    """Crop away rows and columns that are mostly magenta (the sheet's frame and gaps), plus a few px for safety."""
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    bg = magentaness(a) > 170
    rows = np.nonzero(bg.mean(1) < 0.5)[0]
    cols = np.nonzero(bg.mean(0) < 0.5)[0]
    pad = 6
    return im.crop((int(cols[0]) + pad, int(rows[0]) + pad, int(cols[-1]) - pad + 1, int(rows[-1]) - pad + 1))


def seamless(im, band=0.22):
    """Cross-fade an offset copy in at the edges so the tile wraps: the offset copy's edges are the original's middle,
    so the result's left edge continues into its right."""
    a = np.asarray(im).astype(np.float32)
    h, w = a.shape[:2]
    o = np.roll(np.roll(a, h // 2, 0), w // 2, 1)
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.minimum.reduce([xs, w - 1 - xs, ys, h - 1 - ys]) / (band * min(w, h))
    wgt = np.clip(d, 0, 1)
    wgt = (wgt * wgt * (3 - 2 * wgt))[..., None]
    return Image.fromarray(np.clip(a * wgt + o * (1 - wgt), 0, 255).astype(np.uint8), "RGB")


def key_out(im, feather=10, despill=None):
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    m = magentaness(a)
    al = np.clip((232.0 - m) / 70.0, 0, 1)
    # un-mix the fringe from the magenta behind it
    safe = np.maximum(al, 0.05)[..., None]
    rgb = np.clip((a - (1 - al[..., None]) * KEY) / safe, 0, 255)
    # what's left of a pinkish cast on the soft edge: pull green up toward the pixel's own level
    edge = ((al > 0) & (al < 0.97))[..., None]
    rgb = np.where(edge, rgb * np.array((0.92, 1.0, 0.92)), rgb)
    if despill:
        # tiers with no magenta of their own (the kelp, the shallows' reef): any pixel the key half-ate, and any whose
        # red and blue both stand well over its green, is fringe, so red and blue come down toward the green
        g = rgb[..., 1:2]
        lim = g + despill
        hit = (edge | ((np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1]) > 90)[..., None])
        rgb = np.where(hit, np.concatenate([np.minimum(rgb[..., :1], lim), g, np.minimum(rgb[..., 2:], lim)], -1), rgb)
        # and the bleed painted INTO the art (the generator shaded leaves with the background): anywhere blue stands
        # over green, the pixel is pink or violet, which kelp never is, so blue drops under green and red follows it
        r, g1, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
        over = np.clip((b - g1) / 40.0, 0, 1)
        rgb = np.stack([r * (1 - over) + np.minimum(r, g1 * 1.15) * over, g1,
                        b * (1 - over) + (g1 * 0.45) * over], -1)
    h, w = al.shape
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.minimum.reduce([xs, w - 1 - xs, ys, h - 1 - ys]) / feather
    al = al * np.clip(d, 0, 1)
    al[al < 0.04] = 0
    return Image.fromarray(np.concatenate([rgb, al[..., None] * 255], -1).astype(np.uint8), "RGBA")


def slice_tier(tier):
    sheet = Image.open(SRC / f"sea_{tier}_sheet.png").convert("RGB")
    w3 = sheet.width // 3
    cells = [sheet.crop((i * w3, 0, (i + 1) * w3 if i < 2 else sheet.width, sheet.height)) for i in range(3)]
    own_far = SRC / f"sea_{tier}_far.png"
    far = Image.open(own_far).convert("RGB") if own_far.exists() else trim_frame(cells[0])
    side = min(far.size)
    far = far.crop((0, 0, side, side)).resize((SIZE, SIZE), Image.LANCZOS)
    out = {"far": seamless(far)}
    for name, cell in (("mid", cells[1]), ("near", cells[2])):
        # the separator line sits at a cell's edge: trim 4 px each side, then key
        cell = cell.crop((4, 4, cell.width - 4, cell.height - 4)).resize((SIZE, SIZE), Image.LANCZOS)
        out[name] = key_out(cell, despill=DESPILL[tier])
    for name, im in out.items():
        im.save(OUT / f"sea_{tier}_{name}.png")
    return out


def main(preview=None):
    made = {t: slice_tier(t) for t in TIERS if (SRC / f"sea_{t}_sheet.png").exists()}
    for t in made:
        print("wrote sea_" + t + "_{far,mid,near}")
    if preview:
        pd = Path(preview)
        pd.mkdir(parents=True, exist_ok=True)
        for t, ims in made.items():
            # the renderer, still: far 2x2, mid and near over it at offsets as if the camera had moved
            pv = Image.new("RGBA", (SIZE * 2, SIZE * 2))
            for name, off in (("far", 0), ("mid", 300), ("near", 640)):
                im = ims[name].convert("RGBA")
                for i in range(-1, 3):
                    for j in range(-1, 3):
                        x, y = i * SIZE + off, j * SIZE + off // 2
                        if -SIZE < x < SIZE * 2 and -SIZE < y < SIZE * 2:
                            pv.alpha_composite(im, (x, y))
            pv.convert("RGB").resize((SIZE, SIZE)).save(pd / f"sea_{t}_stack.png")
            # the keyed layers alone on grey, to check the key
            chk = Image.new("RGBA", (SIZE * 2, SIZE), (60, 60, 70, 255))
            chk.alpha_composite(ims["mid"], (0, 0))
            chk.alpha_composite(ims["near"], (SIZE, 0))
            chk.convert("RGB").resize((SIZE, SIZE // 2)).save(pd / f"sea_{t}_keyed.png")
        print("previews in", pd)


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None)
