#!/usr/bin/env python3
"""Cut a sheet of full-bleed ability icons into assets/icons/abilities/<id>.png, 64x64.

    PYTHONPATH=. python3 tools/asset_pipeline/slice_ability_icons.py SHEET.png --cols=6 --rows=6 --ids=a,b,c,...

For the trait and Sworn skill sheets (docs/archive/trait_and_sworn_icon_prompts.md). Those icons fill their square edge to
edge, the way every ability icon in the game does (the quest-item slicer keys a magenta background out instead, which
would eat these). Each cell is cut on an even grid, the black gutter round the art is trimmed off by finding where the
picture starts, and what's left is squared and scaled to 64x64. Ids past the end of the list are skipped, so a sheet
with spare cells needs nothing special.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "icons" / "abilities"
SIZE = 64


def _longest_run(mask):
    """Start and end (exclusive) of the longest unbroken True run."""
    best, start, cur = (0, 0), None, 0
    for i, v in enumerate(list(mask) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            if i - start > best[1] - best[0]:
                best = (start, i)
            start = None
    return best


INSET = 6     # trims the card's rounded bevel, so no dark corner shows in a 64px icon


def art_box(cell):
    """The picture's bounds inside a cell. The longest unbroken run of lit rows and columns, not the first and last
    lit ones: a grid that isn't perfectly even leaves a sliver of the next card in the crop, and that read as black
    lines down the icon's edge (Kyle, CX1, 29 Nov 2026)."""
    a = np.asarray(cell.convert("RGB"), dtype=np.int16)
    lit = a.sum(axis=2) > 40
    r0, r1 = _longest_run(lit.mean(axis=1) > 0.35)
    c0, c1 = _longest_run(lit.mean(axis=0) > 0.35)
    if r1 - r0 < 8 or c1 - c0 < 8:
        return None
    return c0 + INSET, r0 + INSET, c1 - INSET, r1 - INSET


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opt = {a.split("=", 1)[0][2:]: a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--") and "=" in a}
    sheet = Image.open(args[0]).convert("RGB")
    cols, rows = int(opt.get("cols", 6)), int(opt.get("rows", 6))
    ids = [i for i in opt["ids"].split(",") if i]
    cw, ch = sheet.width / cols, sheet.height / rows
    OUT.mkdir(parents=True, exist_ok=True)
    made = 0
    for n, icon_id in enumerate(ids):
        if n >= cols * rows:
            break
        c, r = n % cols, n // cols
        cell = sheet.crop((int(c * cw), int(r * ch), int((c + 1) * cw), int((r + 1) * ch)))
        box = art_box(cell)
        if box:
            x0, y0, x1, y1 = box
            side = max(x1 - x0, y1 - y0)
            cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
            cell = cell.crop((cx - side // 2, cy - side // 2, cx - side // 2 + side, cy - side // 2 + side))
        cell.resize((SIZE, SIZE), Image.LANCZOS).save(OUT / f"{icon_id}.png")
        made += 1
    print(f"  {made} icons written to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
