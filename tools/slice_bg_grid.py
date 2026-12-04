#!/usr/bin/env python3
"""Cut a background sheet with no gutters into one folder per picture (the flat-pack layout the Stonetalon and Caelora
sets use: assets/backgrounds/<name>/<name>.jpg).

    PYTHONPATH=. python3 tools/slice_bg_grid.py SHEET.png COLS ROWS name1 name2 ...

Names go left to right, top to bottom. Kyle's Winterspring sheets (4 Dec 2026) came back 2x4 with the art running to
each cell edge, so every cell is trimmed by a few pixels to lose any seam. tools/slice_background_sheets.py stays the
tool for the old 2x2 sheets with gutters and captions.
"""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TRIM = 3


def main(argv):
    sheet, cols, rows, *names = argv
    cols, rows = int(cols), int(rows)
    if len(names) != cols * rows:
        print(f"{len(names)} names for {cols * rows} cells")
        return 1
    im = Image.open(sheet).convert("RGB")
    w, h = im.size
    for i, name in enumerate(names):
        c, r = i % cols, i // cols
        box = (round(c * w / cols) + TRIM, round(r * h / rows) + TRIM,
               round((c + 1) * w / cols) - TRIM, round((r + 1) * h / rows) - TRIM)
        out = ROOT / "assets/backgrounds" / name / f"{name}.jpg"
        out.parent.mkdir(parents=True, exist_ok=True)
        im.crop(box).save(out, quality=92)
        print(f"  {out.relative_to(ROOT)}  {box[2] - box[0]}x{box[3] - box[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
