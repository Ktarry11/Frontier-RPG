"""Take the pale rim and the bits of checkered background off the older walking figures (24 Dec 2026: the Gear screen draws them big, and
the leftovers showed). Works inwards from the outside: a pale grey pixel that touches nothing goes, until there are none.

    python3 tools/clean_look_edges.py assets/npcs/orc/orc_1 ...
"""
import glob
import sys

import numpy as np
from PIL import Image
from scipy import ndimage as nd


def clean(im):
    a = np.array(im.convert("RGBA"))
    before = (a[..., 3] > 40).sum()
    low = int(a.shape[0] * .93)
    for turn in range(40):
        al, rgb = a[..., 3], a[..., :3].astype(int)
        edge = (al > 0) & ~nd.binary_erosion(al > 40)
        lum, grey = rgb.mean(-1), rgb.max(-1) - rgb.min(-1)
        pale = (lum > 105) & (grey < 46)
        pale[low:] |= ((lum > 70) & (rgb[..., 2] >= rgb[..., 0]) & (grey < 90))[low:]          # the checks lie between the feet
        if turn > 1:
            pale[:low] = False                                  # two pixels in is a blade, not a rim
        gone = edge & pale
        if not gone.any():
            break
        al[gone] = 0
    lab, n = nd.label(a[..., 3] > 40, np.ones((3, 3)))
    if n > 1:
        size = nd.sum(a[..., 3] > 40, lab, range(1, n + 1))
        keep = np.isin(lab, 1 + np.where(size > size.max() * .012)[0])
        a[..., 3] = np.where(keep, a[..., 3], 0)
    after = (a[..., 3] > 40).sum()
    return Image.fromarray(a), 1 - after / max(1, before)


if __name__ == "__main__":
    for folder in sys.argv[1:]:
        for f in sorted(glob.glob(folder + "/*.png")):
            im, lost = clean(Image.open(f))
            if lost > .12:
                print("left alone", f, round(lost, 3))
            elif lost > 0:
                im.save(f, "WEBP", lossless=True, quality=90, method=6)
