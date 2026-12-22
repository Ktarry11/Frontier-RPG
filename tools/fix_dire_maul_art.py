#!/usr/bin/env python3
"""What Dire Maul's sheets needed after slicing (DM1 tiles, DM2 props). Re-run after re-slicing either sheet.

    python3 tools/fix_dire_maul_art.py

TILES: the carpets, the palace plaster and the teal floor came with a frame drawn round the cell, which would repeat as
stripes every eight tiles. Each is cut to its plain field (the teal floor to one whole panel) and mirrored, so it tiles.
THE UNSPENT HOUR: its glow bled into the sheet's magenta and came out pink; its light is gold again.
PROPS: things you can see through (the harp's strings, the glasshouses, the orrery, the bookcase's gap) kept the sheet's
magenta as a green or purple cast. Their holes are keyed softly from the sheet itself.
"""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TILE_SHEET = ROOT / "tools/building_sheets/dire_maul_dm1_tiles.png"
PROP_SHEET = ROOT / "tools/building_sheets/dire_maul_dm2_props.png"
G, P = ROOT / "assets/tiles/dire_maul/ground", ROOT / "assets/tiles/dire_maul/props"

#: tile -> (column, row, the plain field inside its cell as fractions x0, y0, x1, y1)
FIELD = {
    "dm_carpet_r": (4, 3, 0.24, 0.05, 0.94, 0.95), "dm_carpet_w": (5, 3, 0.20, 0.05, 0.82, 0.95),
    "dm_plaster": (5, 5, 0.26, 0.42, 0.76, 0.96),
    "dm_teal_w": (5, 0, 0.155, 0.27, 0.90, 0.86), "dm_teal_r": (4, 0, 0.13, 0.27, 0.90, 0.88),
}
#: a checkerboard only repeats if it holds an even number of squares: four by four, taken from its own lines
CHECKER = {"dm_checker_r": (2, 0), "dm_checker_w": (3, 0)}
SEE_THROUGH = {"dm_harp": (4, 3), "dm_glasshouse_r": (0, 1), "dm_glasshouse_w": (1, 1), "dm_orrery": (4, 2),
               "dm_bookcase": (2, 2), "dm_ogre_rack": (2, 4), "dm_ogre_barricade": (4, 4), "dm_ogre_cookpot": (3, 4),
               "dm_candelabrum": (3, 3)}


def tiles():
    sh = Image.open(TILE_SHEET).convert("RGB")
    c = sh.width / 6
    for n, (cx, cy, x0, y0, x1, y1) in FIELD.items():
        im = sh.crop([int((cx + x0) * c), int((cy + y0) * c), int((cx + x1) * c), int((cy + y1) * c)])
        im = im.resize((128, 128), Image.LANCZOS)
        out = Image.new("RGB", (256, 256))
        fx, fy = im.transpose(Image.FLIP_LEFT_RIGHT), im.transpose(Image.FLIP_TOP_BOTTOM)
        out.paste(im, (0, 0)); out.paste(fx, (128, 0)); out.paste(fy, (0, 128))
        out.paste(fx.transpose(Image.FLIP_TOP_BOTTOM), (128, 128))
        out.save(G / f"{n}.png")
    for n, (cx, cy) in CHECKER.items():
        # the squares are 1/5 of the cell across and start on its left edge
        x0, y0 = (cx + 0.0) * c, (cy + 0.02) * c
        q = c * 0.196
        im = sh.crop([int(x0 + 2), int(y0), int(x0 + 2 + 4 * q), int(y0 + 4 * q)]).resize((256, 256), Image.LANCZOS)
        im.save(G / f"{n}.png")


def props():
    sh = np.asarray(Image.open(PROP_SHEET).convert("RGB"), np.float32)
    H, W = sh.shape[:2]
    for n, (cx, cy) in SEE_THROUGH.items():
        cell = sh[int(cy * H / 5):int((cy + 1) * H / 5), int(cx * W / 6):int((cx + 1) * W / 6)]
        r, g, b = cell[..., 0], cell[..., 1], cell[..., 2]
        m = np.clip((np.minimum(r, b) - g - 14) / 205.0, 0, 1)
        a = 1 - m
        a[a < 0.16] = 0
        rgb = (cell - (1 - a)[..., None] * np.array([255, 0, 255], np.float32)) / np.maximum(a, 0.16)[..., None]
        out = np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8)
        im = Image.fromarray(out)
        # drop anything that's a neighbour's edge: keep to the sprite's own box
        from scipy import ndimage
        lab, k0 = ndimage.label(out[..., 3] > 60)
        big = 1 + int(np.argmax(ndimage.sum(np.ones_like(lab), lab, range(1, k0 + 1))))
        im = im.crop(Image.fromarray((lab == big).astype(np.uint8) * 255).getbbox())
        have = Image.open(P / f"{n}.png").size
        k = have[1] / im.height
        im.resize((max(1, round(im.width * k)), have[1]), Image.LANCZOS).save(P / f"{n}.png")


def hour():
    f = ROOT / "assets/creatures/dm_boss_unspent_hour.png"
    a = np.asarray(Image.open(f).convert("RGBA"), np.float32).copy()
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    pink = (b > g * 0.82) & (r > 120)
    a[..., 1] = np.where(pink, np.maximum(g, r * 0.74), g)
    a[..., 2] = np.where(pink, np.minimum(b, r * 0.45), b)
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(f)


if __name__ == "__main__":
    tiles()
    props()
    hour()
    print(f"{len(FIELD)} tiles and {len(SEE_THROUGH)} props fixed")
