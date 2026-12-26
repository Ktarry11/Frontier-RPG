#!/usr/bin/env python3
"""Kyle's two sheets of 26 Dec 2026 (docs/prestige_art_prompts.md): AS1, Asher at three points on his road with a portrait for each (its prompt is in the Project), and PM1, six
mounts in four facings that only prestige and the challenges give.

    PYTHONPATH=. python3 tools/slice_prestige_sheets.py MOUNTS.png ASHER.png [ASHER_4.png]

The magenta only comes off the outside edge of each figure: the night horse and the sunrise cat are partly purple, and that has to stay. The ram was
drawn facing left in the row for facing right, so its right is its left one mirrored.
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage

ROOT = Path(__file__).resolve().parent.parent
MOUNTS = "night_sky_courser cruel_road_ram walked_alone_elk never_fell_lion long_climb_ox last_light_cat".split()
MIRROR = ("cruel_road_ram",)


def key(path):
    """The sheet as RGBA, and the box of every figure on it."""
    rgb = np.array(Image.open(path).convert("RGB")).astype(np.int16)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    pink = np.minimum(r, b) - g
    bg = (r > 190) & (b > 190) & (g < 100) & (pink > 130)
    rim = cv2.dilate(bg.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=3).astype(bool) & ~bg
    alpha = np.where(bg, 0, 255).astype(np.float32)
    s = np.clip(pink / 250.0, 0, 1)
    soft = rim & (s > 0.10)
    alpha[soft] = 255 * (1 - s[soft])
    out = rgb.astype(np.float32)
    a = np.maximum(alpha / 255.0, 0.05)
    for c, m in enumerate((251, 2, 252)):
        out[..., c][soft] = (out[..., c][soft] - m * (1 - a[soft])) / a[soft]
    rgba = np.dstack([np.clip(out, 0, 255), alpha]).astype(np.uint8)
    lab, _n = ndimage.label(alpha > 60)
    size = np.bincount(lab.ravel())
    boxes = [(sl, i + 1) for i, sl in enumerate(ndimage.find_objects(lab)) if size[i + 1] > 3000]
    return rgba, lab, boxes


def cut(rgba, lab, sl, i, purple=False):
    y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
    pic = rgba[y0:y1, x0:x1].copy()
    keep = cv2.dilate((lab[y0:y1, x0:x1] == i).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2).astype(bool)
    pic[..., 3][~keep] = 0
    if not purple:                                                                 # nothing else on these two sheets has any pink in it
        a = pic[..., :3].astype(np.int16)
        spill = np.clip(np.minimum(a[..., 0], a[..., 2]) - a[..., 1], 0, 255)
        pic[..., 0] = a[..., 0] - spill
        pic[..., 2] = a[..., 2] - spill
    return Image.fromarray(pic, "RGBA")


def tall(pic, height):
    return pic.resize((round(pic.width * height / pic.height), height), Image.LANCZOS)


def rows(boxes, across):
    boxes = sorted(boxes, key=lambda b: b[0][0].start + b[0][0].stop)
    return [sorted(boxes[k:k + across], key=lambda b: b[0][1].start) for k in range(0, len(boxes), across)]


#: the cut over the third portrait's right eye, in fifths of a pixel from (190, 50): above the eye, then below it
CUT = (((482, 158), (455, 205), (428, 252), (410, 300), (402, 345), (396, 386)), ((386, 452), (376, 492), (360, 536), (340, 578), (322, 610)))


def scar(pic):
    """Kyle, 26 Dec 2026: "Can you give Asher a more noticeable cut on his third portrait? Across the eye". Old and healed: a pale raised line with
    a darker edge, a gap through the brow, and the eye itself untouched."""
    k, (ox, oy) = 5, (190, 50)
    box = (ox, oy, ox + 200, oy + 200)
    face = cv2.resize(np.array(pic.crop(box)), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC).astype(np.float32)

    def line(width, dx=0, dy=0, soft=3):
        m = np.zeros(face.shape[:2], np.uint8)
        for part in CUT:
            pts = np.array(part, float) + (dx, dy)
            t = np.linspace(0, len(pts) - 1, 120)
            xs, ys = (np.interp(t, range(len(pts)), pts[:, c]) for c in (0, 1))
            xs, ys = cv2.GaussianBlur(xs[None], (31, 1), 0)[0], cv2.GaussianBlur(ys[None], (31, 1), 0)[0]
            xs = xs + 2.2 * np.sin(np.arange(120) * 0.21) + 1.2 * np.sin(np.arange(120) * 0.47)
            for j, (x, y) in enumerate(zip(xs, ys)):
                far = j / 119 if part is CUT[1] else 1 - j / 119                 # thin at the two far ends, widest beside the eye
                w = width * (0.08 + 0.92 * min(1, (1 - far) * 1.5)) * (1 + 0.30 * np.sin(j * 0.31 + 1) * np.sin(j * 0.13))
                cv2.circle(m, (int(x * 8), int(y * 8)), int(w * 4), 255, -1, cv2.LINE_AA, 3)
        return cv2.GaussianBlur(m, (0, 0), soft).astype(np.float32)[..., None] / 255

    for width, dx, dy, soft, colour, much in ((46, 1, 0, 11, (176, 80, 54), 0.58), (17, 4, 1, 2.6, (112, 46, 30), 0.78), (15, -1, 0, 2.2, (222, 150, 112), 0.80),
                                              (5, -2, -1, 1.6, (248, 206, 170), 0.75)):
        m = line(width, dx, dy, soft) * much
        face[..., :3] = face[..., :3] * (1 - m) + np.array(colour, np.float32) * m
    out = cv2.resize(np.clip(face, 0, 255).astype(np.uint8), (200, 200), interpolation=cv2.INTER_AREA)
    pic = pic.copy()
    pic.paste(Image.fromarray(out, "RGBA"), box[:2])
    return pic


def main():
    rgba, lab, boxes = key(sys.argv[1])
    assert len(boxes) == 24, len(boxes)
    for facing, row in zip(("down", "left", "right", "up"), rows(boxes, 6)):
        for m, (sl, i) in zip(MOUNTS, row):
            cut(rgba, lab, sl, i, m in ("night_sky_courser", "last_light_cat")).save(ROOT / f"assets/mounts/{m}_{facing}.png")
    for m in MIRROR:
        ImageOps.mirror(Image.open(ROOT / f"assets/mounts/{m}_left.png")).save(ROOT / f"assets/mounts/{m}_right.png")
    rgba, lab, boxes = key(sys.argv[2])
    assert len(boxes) == 6, len(boxes)
    stand, faces = rows(boxes, 3)
    for n, (sl, i) in enumerate(stand, 1):
        d = ROOT / f"assets/npcs/recruits/asher_{n}"
        d.mkdir(exist_ok=True)
        tall(cut(rgba, lab, sl, i), 400).save(d / "down.png")
        if n == 1:
            tall(cut(rgba, lab, sl, i), 400).save(ROOT / "assets/npcs/recruits/asher/down.png")
    for n, (sl, i) in enumerate(faces, 1):
        pic = cut(rgba, lab, sl, i)
        pic = pic.crop((3, 0, pic.width - 3, pic.height - 4))                    # the thin line the sheet's own edge left
        if n == 3:
            pic = scar(pic)
        pic = tall(pic, 420)
        pic.save(ROOT / f"assets/ui/portraits/asher_{n}.png")
        if n == 1:
            pic.save(ROOT / "assets/ui/portraits/asher.png")
    if len(sys.argv) > 3:                                                            # the fourth, on a sheet of his own
        rgba, lab, boxes = key(sys.argv[3])
        assert len(boxes) == 2, len(boxes)
        (sl, i), (sl2, i2) = rows(boxes, 2)[0]
        d = ROOT / "assets/npcs/recruits/asher_4"
        d.mkdir(exist_ok=True)
        tall(cut(rgba, lab, sl, i), 400).save(d / "down.png")
        tall(cut(rgba, lab, sl2, i2), 420).save(ROOT / "assets/ui/portraits/asher_4.png")


if __name__ == "__main__":
    main()
