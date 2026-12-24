#!/usr/bin/env python3
"""Kyle's menu art of 24 Dec 2026: UI1 six panels, UI2 the buttons, tabs, slots and small parts, UI3 a gold drawing for each
gear slot, UI4 the armour stand and the title banner. Cut to assets/ui/kit/, drawn by ui/kit.py.

    PYTHONPATH=. python3 tools/slice_ui_kit.py UI1.png UI2.png UI3.png UI4.png
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/ui/kit"
PANELS = "satchel vault letter counter stone case".split()
PARTS = ("btn btn_hot btn_down btn_off btn_red btn_green "
         "lea lea_hot lea_down lea_off lea_on paper_btn "
         "tab_leather tab_leather_on tab_oak tab_oak_on tab_steel tab_steel_on "
         "slot_leather slot_steel slot_oak slot_stone slot_velvet slot_brass "
         "seal seal_hot arrow_left arrow_right thumb purse "
         "rule_gold rule_ink box box_ticked plate scroll").split()
GEAR = ("head neck shoulder back chest shirt tabard wrist hands waist legs feet ring trinket main_hand off_hand ranged bag tools "
        "book").split()
BIG = "stand banner".split()


def keyed(rgb):
    """RGBA with the magenta gone, soft edges and all."""
    a = rgb.astype(float)
    s = np.clip((np.minimum(a[..., 0], a[..., 2]) - a[..., 1]) / 235.0, 0, 1)
    alpha = np.clip(1 - s * 1.05, 0, 1)
    alpha[s < 0.22] = 1                                     # blue velvet and purple steel aren't background
    col = np.where(alpha[..., None] > 0.02, (a - np.array([251, 2, 252]) * (1 - alpha[..., None])) / np.maximum(alpha[..., None], 0.02), 0)
    col = np.clip(col, 0, 255)
    edge = alpha < 1
    m = np.clip(np.minimum(col[..., 0], col[..., 2]) - col[..., 1], 0, 255) * edge
    col[..., 0] -= m
    col[..., 2] -= m
    return np.dstack([col, alpha * 255]).astype(np.uint8)


def cut(sheet, names, cols, least, solid=False):
    rgb = np.array(Image.open(sheet).convert("RGB"))
    r, g, b = (rgb[..., i].astype(int) for i in range(3))
    ink = ~((r > 190) & (b > 190) & (g < 110))
    lab, _n = ndimage.label(ndimage.binary_dilation(ink, iterations=least))
    boxes = [s for s in ndimage.find_objects(lab) if s and (s[0].stop - s[0].start) * (s[1].stop - s[1].start) > 1500]
    rows, H = [], rgb.shape[0]
    boxes.sort(key=lambda s: (s[0].start + s[0].stop) / 2)
    while boxes:
        rows.append(sorted(boxes[:cols], key=lambda s: s[1].start))
        boxes = boxes[cols:]
    flat = [s for row in rows for s in row]
    assert len(flat) == len(names), (sheet, len(flat), len(names))
    out = {}
    for name, s in zip(names, flat):
        pic = keyed(rgb[s])
        if solid:                                           # a panel's middle is all there, whatever colour it is
            hole = ndimage.binary_fill_holes(pic[..., 3] > 128)
            pic[..., 3] = np.where(hole, 255, pic[..., 3])
            whole = rgb[s]
            pic[..., :3] = np.where(hole[..., None] & (pic[..., 3:4] == 255), np.where(ndimage.binary_erosion(hole, iterations=3)[..., None], whole, pic[..., :3]), pic[..., :3])
        im = Image.fromarray(pic, "RGBA")
        out[name] = im.crop(im.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox())
    return out


#: NAVY AND GOLD (Kyle, 24 Dec 2026: "I still want to keep the theme of gold and navy though where possible"): the leather, wood, steel and
#: stone are dyed navy, and every bit of trim that catches the light is gold. The letter, the armour stand, the seal and the
#: drawings stay as they were painted.
NAVY = ("panel_satchel", "panel_vault", "panel_counter", "panel_stone", "panel_case", "tab_", "lea", "slot_leather", "slot_steel",
        "slot_oak", "slot_stone", "slot_brass")


def navy_and_gold(name, im):
    import cv2
    px = np.array(im.convert("RGBA"))
    rgb = px[..., :3]
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV).astype(np.float32)
    hue, sat, val = hsv[..., 0] * 2, hsv[..., 1] / 255, hsv[..., 2] / 255
    lum = (rgb @ np.array([.3, .59, .11])).astype(np.float32) / 255
    ramp = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1)                       # noqa: E731
    gold = np.maximum(ramp(hue, 27, 33) * ramp(sat, .40, .52) * (hue < 66) * ramp(val, .32, .5), ramp(lum, .56, .66))
    h, w = lum.shape
    if name == "panel_counter":                                                 # pale boards: their light isn't trim
        l, t, r, b = 44, 52, 44, 44
        gold[t:h - b, l:w - r] = 0
        cx0, cx1, cy = 150, 334, 84                                              # but the scales hanging over them are
        gold[t:cy, cx0:cx1] = (ramp(lum, .5, .62) * ramp(hue, 34, 40))[t:cy, cx0:cx1]
        lum[t:h - b, l:w - r] = .10 + lum[t:h - b, l:w - r] * .42
        for y0, y1 in ((0, 84), (h - 84, h)):                                    # and so are the four corner plates
            for x0, x1 in ((0, 68), (w - 68, w)):
                gold[y0:y1, x0:x1] = (ramp(lum, .14, .24) * ramp(-sat, -.36, -.24))[y0:y1, x0:x1]
                lum[y0:y1, x0:x1] += .16 * gold[y0:y1, x0:x1]
    if name == "lea_hot":
        gold[h // 7:h * 5 // 6, w // 6:w * 5 // 6] = 0
    gold = cv2.GaussianBlur(gold.astype(np.float32), (0, 0), .8)[..., None]
    lit = 1.0 if name in ("lea_on", "lea_hot", "tab_leather_on", "tab_oak_on", "tab_steel_on") else .74
    navy = np.stack([lum * .29 * lit + .004, lum * .45 * lit + .012, lum * .86 * lit + .034], -1)
    gilt = np.stack([lum * 1.30 + .04, lum * 1.00 + .01, lum * .44], -1)
    out = gilt * gold + navy * (1 - gold)
    blue = (ramp(hue, 190, 200) * (hue < 262) * ramp(sat, .3, .45))[..., None]    # velvet's navy already
    calm = rgb / 255 * np.array([1.0, .84, .74]) + lum[..., None] * np.array([.12, .08, .04])   # a deeper, quieter velvet
    out = calm * blue + out * (1 - blue)
    return Image.fromarray(np.dstack([np.clip(out * 255, 0, 255).astype(np.uint8), px[..., 3]]), "RGBA")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    got = {f"panel_{k}": v for k, v in cut(sys.argv[1], PANELS, 3, 3, True).items()}
    got.update(cut(sys.argv[2], PARTS, 6, 3))
    got.update({f"gear_{k}": v for k, v in cut(sys.argv[3], GEAR, 5, 9).items()})
    got.update(cut(sys.argv[4], BIG, 2, 3))
    for name, im in got.items():
        if name.startswith("gear_"):
            k = 128 / max(im.size)
            im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
            sq = Image.new("RGBA", (136, 136))
            sq.paste(im, ((136 - im.width) // 2, (136 - im.height) // 2))
            im = sq
        if name.startswith(NAVY):
            im = navy_and_gold(name, im)
        im.save(OUT / f"{name}.png")
    print(len(got), {k: v.size for k, v in got.items() if not k.startswith("gear_")})


if __name__ == "__main__":
    main()
