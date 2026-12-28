#!/usr/bin/env python3
"""Slice the Legionnaire recruits' three art sheets (LR-A to LR-C, docs/legionnaire_recruit_art_prompts.md).

    PYTHONPATH=. python3 tools/asset_pipeline/slice_legionnaire_recruits.py SPRITES.png PORTRAITS.png ICONS.png

All three sit on flat magenta. Sprites and portraits are 3 x 2 grids keyed with the recruit slicer's own key and
extractor. LR-C holds the 24 ability icons (four rows of six: three traits a recruit in roster order, then the six
Sworn skills) as bevelled cards, with the six keepsakes loose underneath. Each card is found as its own block of
non-magenta, trimmed past the bevel, squared and scaled to 64; the keepsakes are keyed out and centred at 96 x 96.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "asset_pipeline"))
import slice_recruit_sheet as RS  # noqa: E402

IDS = ["davit_legionnaire", "brody_legionnaire", "amadou_legionnaire", "adnan_legionnaire", "vikram_legionnaire",
       "itzel_legionnaire"]
FIRST = ["davit", "brody", "amadou", "adnan", "vikram", "itzel"]
TRAITS = [
    "davit_one_square_meter", "davit_marked_in_red", "davit_flat_on_your_belly",
    "brody_drop_the_gloves", "brody_you_want_him_you_get_me", "brody_ice_pack",
    "amadou_sabar_drums", "amadou_put_him_on_the_sand", "amadou_gris_gris",
    "adnan_beat_it_flat", "adnan_red_hot", "adnan_coffee_slowly",
    "vikram_run_up", "vikram_ninety_meters", "vikram_wind_at_your_back",
    "itzel_lava_bomb", "itzel_hot_chocolate_at_the_top", "itzel_read_the_smoke",
]
SWORN = ["davit_the_whole_valley_walks_home", "brody_empty_the_bench", "amadou_the_whole_arena_stands",
         "adnan_every_hammer_on_the_street", "vikram_the_one_that_keeps_going", "itzel_when_fuego_wakes"]
ICON_IDS = [f"personal_{t}" for t in TRAITS] + [f"personal_sworn_{s}" for s in SWORN]


def clean(im, rings=5):
    """Take the sheet's magenta out of the outline: hair and dark edges pick up a purple glow a few pixels deep."""
    from scipy import ndimage
    a = np.asarray(im.convert("RGBA")).copy()
    solid = a[..., 3] > 0
    near = solid & ~ndimage.binary_erosion(solid, iterations=rings)
    r, g, b = (a[..., k].astype(int) for k in range(3))
    lab, n = ndimage.label(solid)                       # sparks and glows that float free of the body are tinted all through
    if n > 1:
        near |= solid & (lab != 1 + int(np.argmax(ndimage.sum(solid, lab, range(1, n + 1)))))
    tint = near & (np.minimum(r, b) > g + 6)
    a[..., 0] = np.where(tint, np.minimum(r, g + 6 + np.maximum(r - b, 0)), r)
    a[..., 2] = np.where(tint, np.minimum(b, g + 6), b)
    return Image.fromarray(a, "RGBA")


def sprites(path, out=ROOT / "assets/npcs/recruits"):
    RS.COLS, RS.ROWS, RS.IDS = 3, 2, IDS
    RS.main(str(path), str(out))
    for cid in IDS:
        f = Path(out) / cid / "down.png"
        clean(Image.open(f)).save(f)


def portraits(path, out=ROOT / "assets/ui/portraits"):
    RS.COLS, RS.ROWS, RS.IDS = 3, 2, IDS
    for cid, im in zip(IDS, RS.extract(str(path))):
        clean(im).save(out / f"{cid}.png")


def _magenta(a):
    r, g, b = a[..., 0].astype(int), a[..., 1].astype(int), a[..., 2].astype(int)
    return (np.minimum(r, b) - g) > 120


def _blocks(sheet):
    from scipy import ndimage
    art = ~_magenta(np.asarray(sheet))
    lab, _ = ndimage.label(ndimage.binary_opening(art, iterations=3))
    boxes = []
    for sl in ndimage.find_objects(lab):
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if h > 100 and w > 100:
            boxes.append((sl[1].start, sl[0].start, sl[1].stop, sl[0].stop))
    return boxes


def icons(path, out=ROOT / "assets/icons/abilities", inset=7):
    """The cards are the squarish blocks of the top four rows; the keepsakes below them are loose art."""
    sheet = Image.open(path).convert("RGB")
    boxes = sorted(_blocks(sheet), key=lambda b: b[1])
    cards = boxes[:len(ICON_IDS)]
    rows = [sorted(cards[i:i + 6]) for i in range(0, len(cards), 6)]
    ordered = [b for row in rows for b in row]
    assert len(ordered) == len(ICON_IDS), len(ordered)
    for icon_id, (x0, y0, x1, y1) in zip(ICON_IDS, ordered):
        x0, y0, x1, y1 = x0 + inset, y0 + inset, x1 - inset, y1 - inset
        side = min(x1 - x0, y1 - y0)
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        sq = sheet.crop((cx - side // 2, cy - side // 2, cx - side // 2 + side, cy - side // 2 + side))
        sq.resize((64, 64), Image.LANCZOS).save(out / f"{icon_id}.png")
    print(f"{len(ICON_IDS)} icons")
    return max(b[3] for b in ordered)


def keepsakes(path, top, out=ROOT / "assets/icons/collection", size=96):
    """The six biggest loose pieces under the cards, left to right. They reach over the cells, so they're found whole."""
    from scipy import ndimage
    rgb = np.asarray(Image.open(path).convert("RGB"))[top + 4:]
    alpha = RS.key(rgb).copy()
    alpha[alpha < 40] = 0
    lab, n = ndimage.label(alpha > 0)
    big = np.argsort(ndimage.sum(alpha > 0, lab, range(1, n + 1)))[-len(FIRST):] + 1
    spots = ndimage.find_objects(lab)
    for first, k in zip(FIRST, sorted(big, key=lambda k: spots[k - 1][1].start)):
        sl = spots[k - 1]
        im = clean(Image.fromarray(np.dstack([rgb[sl], np.where(lab[sl] == k, alpha[sl], 0)]).astype(np.uint8), "RGBA"), 3)
        im.thumbnail((size - 6, size - 6), Image.LANCZOS)
        canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        canvas.paste(im, ((size - im.width) // 2, (size - im.height) // 2), im)
        canvas.save(out / f"col_keepsake_{first}.png")
    print(f"{len(FIRST)} keepsakes")


if __name__ == "__main__":
    a = sys.argv[1:]
    sprites(a[0])
    portraits(a[1])
    keepsakes(a[2], icons(a[2]))
