"""
Cut Silithus's three sheets (docs/silithus_art_prompts.md): SI1 creatures, SI2 buildings and props, SI3 people.
Each is 6 x 4 on magenta. A sprite is every piece of paint whose middle sits in its cell, so one that leans over a line
isn't cut in half.

    python3 tools/slice_silithus_sheets.py SI1.png SI2.png SI3.png OUT_DIR
"""
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

SI1 = ["si_scuttler", "si_digger", "si_spitter", "si_wasp", "si_shieldhead", "si_longleg", "si_listener", "si_caller",
       "si_unjoined_small", "si_unjoined_worker", "si_unjoined_speaker", "si_unjoined_guard", "si_borrowed_man",
       "si_borrowed_guard", "si_camel", "si_viper", "si_addax", "si_haboob", "si_boss_throat", "si_boss_teacher",
       "si_boss_crystal", "si_boss_mayor", "si_boss_well", "si_boss_dune_worm"]
SI2 = ["si_tent_large", "si_tent_small", "si_tent_market", "si_mud_house", "si_mud_house_tall", "si_mud_tower",
       "si_buried_roof", "si_buried_tower", "si_desert_well", "si_salt_stack", "si_salt_sledge", "si_camel_saddle",
       "si_camel_resting", "si_water_skins", "si_tea_fire", "si_rug_cushions", "si_date_palm", "si_acacia",
       "si_hive_crystal", "si_hive_crystal_large", "si_hive_chimney", "si_word_wall", "si_unjoined_mound", "si_shut_gate"]
SI3 = [f"si_npc_{i:02d}" for i in range(1, 25)]


def key(im):
    """Magenta out. Its edge is unmixed only near the background, so real purple cloth keeps its colour."""
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    m = np.clip((np.minimum(a[..., 0], a[..., 2]) - a[..., 1]) / 255.0, 0, 1)
    bg = m > 0.72
    # The sheet's magenta also bled into gaps (between fingers, under fronds) and smeared the drifts' edges. Bleed is
    # pink, as red as it is blue; the art's own purples and indigos are bluer than they're red.
    pink = (m > 0.10) & (a[..., 2] - a[..., 0] < 22) & (a[..., 2] > a[..., 1] * 1.25)
    near = ndi.binary_dilation(bg, iterations=4)
    near |= ndi.binary_propagation(near & pink, mask=pink) | ndi.binary_dilation(pink & (m > 0.3), iterations=2)
    m = np.where(near | (pink & (m > 0.16)), m, 0.0)
    m[m < 0.06] = 0
    al = np.clip(1.0 - m * 1.12, 0, 1)
    al[bg] = 0
    keep = np.maximum(1.0 - m, 0.05)[..., None]
    rgb = np.clip((a - m[..., None] * np.array([255, 0, 255], np.float32)) / keep, 0, 255)
    return np.dstack([rgb, al * 255]).round().astype(np.uint8)


def sand(im, name):
    """The drifts came off the sheet with pink in their loose edge and square sides: back to sand, and faded out."""
    a = np.asarray(im).astype(np.float32).copy()
    H, W = a.shape[:2]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    yy, xx = np.mgrid[0:H, 0:W]
    loose = (r > 110) & (r > b - 10) & ((b > 0.62 * r) | (g < 0.62 * r))
    if name != "si_haboob":
        loose &= yy > H * (0.80 if name == "si_boss_dune_worm" else 0.30)
    a[..., 1] = np.where(loose, np.maximum(g, 0.70 * r), g)
    a[..., 2] = np.where(loose, 0.44 * r, b)
    if name.startswith("si_buried"):
        d = ndi.distance_transform_edt(np.pad(a[..., 3] > 40, 1))[1:-1, 1:-1]
        fade = np.clip(d / 16.0, 0, 1)
        a[..., :3] *= np.array([1.0, 0.92, 0.66], np.float32)         # the sheet's sand is pinker than the Dunes'
        a[..., 3] *= np.where(yy > H * (0.34 if name == "si_buried_roof" else 0.62), fade, 1.0)
    return Image.fromarray(a.round().astype(np.uint8), "RGBA")


SANDY = ("si_buried_roof", "si_buried_tower", "si_haboob", "si_boss_dune_worm")


def cut(path, names, out, cols=6, rows=4):
    px = key(Image.open(path))
    H, W = px.shape[:2]
    lab, n = ndi.label(px[..., 3] > 24, np.ones((3, 3)))
    sizes = ndi.sum(np.ones_like(lab), lab, range(1, n + 1))
    mids = ndi.center_of_mass(np.ones_like(lab), lab, range(1, n + 1))
    os.makedirs(out, exist_ok=True)
    for i, name in enumerate(names):
        r, c = divmod(i, cols)
        ids = [k + 1 for k in range(n) if sizes[k] >= 12 and int(mids[k][0] * rows / H) == r and int(mids[k][1] * cols / W) == c]
        mask = ndi.binary_dilation(np.isin(lab, ids), iterations=1)
        cell = px.copy()
        cell[~mask] = 0
        im = Image.fromarray(cell, "RGBA")
        im = im.crop(im.getbbox())
        if name in SANDY:
            im = sand(im, name)
        im.save(f"{out}/{name}.png")
        print(name, im.size, len(ids))


if __name__ == "__main__":
    a, b, c, o = sys.argv[1:5]
    cut(a, SI1, o + "/creatures")
    cut(b, SI2, o + "/props")
    cut(c, SI3, o + "/npcs")
