#!/usr/bin/env python3
"""Slice the Tideweaver recruits' three art sheets (TW-A to TW-C, project doc claude/recruit_tideweaver_route.md).

    PYTHONPATH=. python3 tools/asset_pipeline/slice_tideweaver_recruits.py SPRITES.png PORTRAITS.png ICONS.png

All three sit on flat magenta. Sprites and portraits are 3 x 2 grids keyed with the recruit slicer's own key and
extractor. TW-C holds the 24 ability icons (four rows of six: three traits a recruit in roster order, then the six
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

IDS = ["djeni_tideweaver", "nuwan_tideweaver", "jogvan_tideweaver", "sione_tideweaver", "kit_tideweaver",
       "mizan_tideweaver"]
FIRST = ["djeni", "nuwan", "jogvan", "sione", "kit", "mizan"]
TRAITS = [
    "djeni_trade_wind", "djeni_jump_the_swell", "djeni_quick_release",
    "nuwan_red_flag", "nuwan_rescue_tube", "nuwan_rip_current",
    "jogvan_haul_the_line", "jogvan_chain_dance", "jogvan_ballast",
    "sione_scrum_down", "sione_mother_and_calf", "sione_sunday_choir",
    "kit_sonar_ping", "kit_tether", "kit_bioluminescence",
    "mizan_signal_flags", "mizan_megaphone", "mizan_cyclone_shelter",
]
SWORN = ["djeni_sodade", "nuwan_nobody_drowns_on_my_beach", "jogvan_every_hook_comes_up",
         "sione_the_whole_village_sings", "kit_bring_her_up_slow", "mizan_every_village_warned"]
ICON_IDS = [f"personal_{t}" for t in TRAITS] + [f"personal_sworn_{s}" for s in SWORN]


def sprites(path, out=ROOT / "assets/npcs/recruits"):
    RS.COLS, RS.ROWS, RS.IDS = 3, 2, IDS
    RS.main(str(path), str(out))


def portraits(path, out=ROOT / "assets/ui/portraits"):
    RS.COLS, RS.ROWS, RS.IDS = 3, 2, IDS
    for cid, im in zip(IDS, RS.extract(str(path))):
        im.save(out / f"{cid}.png")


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
    rgb = np.asarray(Image.open(path).convert("RGB"))[top + 4:]
    alpha = RS.key(rgb)
    W = alpha.shape[1]
    cw = W // len(FIRST)
    for n, first in enumerate(FIRST):
        sub = rgb[:, n * cw:(n + 1) * cw]
        a = alpha[:, n * cw:(n + 1) * cw].copy()
        a[a < 40] = 0
        ys, xs = np.where(a > 128)
        crop = np.dstack([sub, a])[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy()
        rr, gg, bb = (crop[..., k].astype(int) for k in range(3))
        edge = (crop[..., 3] < 255) & (np.minimum(rr, bb) > gg + 20)
        crop[..., 0] = np.where(edge, np.minimum(rr, gg + 20), rr)
        crop[..., 2] = np.where(edge, np.minimum(bb, gg + 20), bb)
        im = Image.fromarray(crop, "RGBA")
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
