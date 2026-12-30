"""The pictures for the thirty-two T2 sets: each class's own T1 art (Kyle's sheets), turned to the T2 set's color, deepened, and with a thin bright edge so that it's never taken for the T1 piece. (Kyle, 19 Dec 2026: colour-tinting existing icons is fine.)

    PYTHONPATH=.:tools python3 tools/t2_set_icons.py [--sheet out.png]
"""
import sys

import numpy as np
from PIL import Image, ImageFilter

from tools.build_t2_sets import SETS, SLOTS

DIR = "assets/icons/gear/"


def recolor(im, turn, strength):
    a = np.asarray(im.convert("RGBA")).astype(np.float32) / 255
    hsv = np.asarray(Image.fromarray((a[..., :3] * 255).astype(np.uint8)).convert("HSV")).astype(np.float32)
    hsv[..., 0] = (hsv[..., 0] + turn / 360 * 255) % 255
    hsv[..., 1] = np.clip(hsv[..., 1] * strength + 14, 0, 255)
    rgb = np.asarray(Image.fromarray(hsv.astype(np.uint8), "HSV").convert("RGB")).astype(np.float32) / 255
    v = rgb.max(axis=2, keepdims=True)
    rgb = np.clip(rgb * (0.86 + 0.42 * v), 0, 1)                                   # darker in the darks, brighter on the metal
    out = Image.fromarray((np.dstack([rgb, a[..., 3:]]) * 255).astype(np.uint8), "RGBA")
    if a[..., 3].min() < .1:                                                       # cut out: a bright edge round it
        al = out.getchannel("A")
        ring = Image.new("RGBA", out.size, (255, 226, 150, 0))
        ring.putalpha(al.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.6)).point(lambda p: int(p * .55)))
        ring.alpha_composite(out)
        return ring
    return out


def main():
    rows = []
    for cls, (_n, _w, turn, strength) in SETS.items():
        slug = cls.lower().replace(" ", "_")
        for s in SLOTS:
            im = recolor(Image.open(f"{DIR}t1_{slug}_{s}.png"), turn, strength)
            im.save(f"{DIR}t2_{slug}_{s}.png")
            rows.append((Image.open(f"{DIR}t1_{slug}_{s}.png").convert("RGBA"), im))
    if "--sheet" in sys.argv:
        S = Image.new("RGB", (4 * 6 * 66, 8 * 140), (30, 32, 40))
        for i, (old, new) in enumerate(rows):
            c, s = divmod(i, 6)
            x, y = (c % 4) * 396 + s * 66, (c // 4) * 140
            S.paste(old.resize((62, 62)), (x, y), old.resize((62, 62)))
            S.paste(new.resize((62, 62)), (x, y + 66), new.resize((62, 62)))
        S.save(sys.argv[sys.argv.index("--sheet") + 1])
    print(f"{len(rows)} pictures")


if __name__ == "__main__":
    main()
