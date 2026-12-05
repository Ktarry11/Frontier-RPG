#!/usr/bin/env python3
"""Re-encode every tracked PNG as lossless WebP, keeping its name. Same pixels, about a quarter smaller.

    python3 tools/convert_png_webp.py            # convert every tracked .png (idempotent: WebP files are skipped)
    python3 tools/convert_png_webp.py --dry      # sizes only

Kyle, 4 Dec 2026, asked how the download could shrink and chose "Yes, lossless WebP". Then: "If you want to do the
conversion go for it."

WHY THE NAMES STAY .png: about three hundred places in the game build a ".png" path, test it with os.path.exists or
glob it, and then load it. Renaming every file would mean finding and changing every one of them. Neither loader needs
the name: pygame (SDL_image) and Pillow both tell a WebP from a PNG by the first bytes of the file, not the extension.
So each file keeps its path and only what's inside changes, and nothing that reads them has to know.

WHAT'S LEFT AS PNG, because WebP can't hold it exactly or something may lean on it:
  * palette and greyscale images (a palette index or a colour key on one could matter to whoever loads it),
  * PNGs with a tRNS colour key (pygame gives those a colorkey; a WebP comes back with an alpha channel instead),
  * 16-bit images (WebP is 8 bits a channel),
  * anything the WebP wouldn't make smaller.
Every converted file is decoded again and compared with the original, pixel for pixel (colour under transparent
pixels included: exact=True), and kept only if they match.

A tool that writes a new .png through Pillow writes a real PNG, which is fine: run this again and it's converted.
"""
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
WEBP_MAGIC = b"RIFF"


def convert(rel, dry=False):
    path = ROOT / rel
    try:
        raw = path.read_bytes()
    except OSError:
        return rel, 0, 0, "missing"
    if raw[:4] == WEBP_MAGIC:
        return rel, len(raw), len(raw), "done"
    try:
        im = Image.open(path)
        im.load()
    except Exception:
        return rel, len(raw), len(raw), "unreadable"
    if im.mode not in ("RGB", "RGBA"):
        return rel, len(raw), len(raw), f"mode {im.mode}"
    if "transparency" in im.info:
        return rel, len(raw), len(raw), "colour key"
    if getattr(im, "n_frames", 1) > 1:
        return rel, len(raw), len(raw), "animated"
    import io
    out = io.BytesIO()
    im.save(out, "WEBP", lossless=True, quality=75, method=4, exact=True)   # effort 4: 76% of the PNG at 27 ms a file; effort 6 saves 2% more at 1.4 s a file
    data = out.getvalue()
    if len(data) >= len(raw):
        return rel, len(raw), len(raw), "no smaller"
    back = Image.open(io.BytesIO(data))
    back.load()
    want = im.convert("RGBA").tobytes()
    if back.convert("RGBA").tobytes() != want or back.size != im.size:
        return rel, len(raw), len(raw), "pixels differ"
    if not dry:
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_bytes(data)
        os.replace(tmp, path)
    return rel, len(raw), len(data), "converted"


def main():
    dry = "--dry" in sys.argv
    files = [f for f in subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
             if f.lower().endswith(".png")]
    before = after = 0
    why = {}
    with ProcessPoolExecutor(max_workers=max(1, (os.cpu_count() or 2))) as ex:
        for i, (rel, b, a, status) in enumerate(ex.map(convert, files, [dry] * len(files), chunksize=32), 1):
            before += b
            after += a
            why[status] = why.get(status, 0) + 1
            if i % 2000 == 0:
                print(f"  {i}/{len(files)}  {before / 1e6:.0f} MB -> {after / 1e6:.0f} MB", flush=True)
    print(f"{len(files)} PNGs: {before / 1e6:.0f} MB -> {after / 1e6:.0f} MB ({after / max(1, before):.0%})")
    for k, v in sorted(why.items(), key=lambda kv: -kv[1]):
        print(f"  {k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
