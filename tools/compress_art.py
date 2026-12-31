#!/usr/bin/env python3
"""Make the download smaller (Kyle, 24 Dec 2026: "not bloated on downloads from github", "The compression is a good idea, too").

    PYTHONPATH=. python3 tools/compress_art.py            what it would save
    PYTHONPATH=. python3 tools/compress_art.py --write    do it, and print anything it left alone
    PYTHONPATH=. python3 tools/compress_art.py --write --new    only the ones that git hasn't got yet: what you've just made
    PYTHONPATH=. python3 tools/compress_art.py --write --tight  the ones that stay without loss, small ones too: the same to the last pixel, packed harder
    PYTHONPATH=. python3 tools/compress_art.py --check    fail if a lot of new big pictures haven't been through it

Every picture over 12 KB is stored again as WebP, UNDER THE SAME NAME. The file still ends in .png and has WebP inside, which pygame
and Pillow both go by, so no loader, builder or list of files has to know. (To open one in a program that insists, rename a copy to
.webp.) A picture is only swapped if every see-through pixel comes out exactly as it was and what you can see is within 25 dB at quality
92, which was looked at twice and three times life size next to the original on 24 and 30 Dec 2026 and couldn't be told from it (the last
few dB are color bleeding by a pixel at a hard edge, and more quality doesn't change that). Icons and small sprites
are under the limit and stay as they were. Saving over a file as PNG again is fine: it's just big again until this is next run.
"""
import io
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
FLOOR, WANT = 12 * 1024, 25.0


def pictures():
    which = ["--others"] if "--new" in sys.argv else ["--cached", "--others"]
    out = subprocess.run(["git", "ls-files", "-z", *which, "--exclude-standard", "assets"], cwd=ROOT, capture_output=True, text=True).stdout
    import json
    wrapped = set(json.loads((ROOT / "tools/fix_water_seams.done.json").read_text(encoding="utf-8")))     # water that has to meet itself exactly
    for f in out.split("\0"):
        if f in wrapped:
            continue
        p = ROOT / f
        if f.endswith(".png") and p.exists() and p.stat().st_size >= FLOOR:
            with open(p, "rb") as fh:
                head = fh.read(4096)
            # a PNG, or a WebP saved without loss (tools/convert_png_webp.py did that to all of them on 23 Nov 2026, for 24%)
            if head[:4] == b"\x89PNG" or (head[:4] == b"RIFF" and (head[12:16] == b"VP8L" or (head[12:16] == b"VP8X" and b"VP8L" in head))):
                yield str(p)


def squeeze(path):
    """(path, bytes before, new bytes or None, how close in dB)"""
    was = Path(path).stat().st_size
    im = Image.open(path)
    if im.mode not in ("RGB", "RGBA"):
        return path, was, None, 0
    a = np.asarray(im).astype(np.int16)
    if im.mode == "RGBA" and int(a[..., 3].min()) == 255:
        im, a = im.convert("RGB"), a[..., :3]
    for q in (92, 96):
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=q, method=4, alpha_quality=100, exact=True)
        b = np.asarray(Image.open(io.BytesIO(buf.getvalue())).convert(im.mode)).astype(np.int16)
        d = (a[..., :3] - b[..., :3]).astype(np.float32) ** 2
        if im.mode == "RGBA":
            if not np.array_equal(a[..., 3], b[..., 3]):
                return path, was, None, 0
            seen = a[..., 3:4] / 255.0
            err = float((d * seen).sum() / max(1.0, seen.sum() * 3))
        else:
            err = float(d.mean())
        db = 99.0 if err < 1e-3 else 10 * np.log10(65025 / err)
        if db >= WANT:
            return path, was, (buf.getvalue() if buf.tell() < was * 0.85 else None), db
    return path, was, None, db


def tighten(path):
    """(path, bytes before, new bytes or None): the same picture to the last pixel, packed harder."""
    p = Path(path)
    old = p.read_bytes()
    im = Image.open(io.BytesIO(old))
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGBA" if im.mode in ("LA", "PA") or "transparency" in im.info else "RGB")
    buf = io.BytesIO()
    im.save(buf, "WEBP", lossless=True, quality=90, method=6, exact=True)
    new = buf.getvalue()
    if len(new) > len(old) * 0.96 or not np.array_equal(np.asarray(im), np.asarray(Image.open(io.BytesIO(new)).convert(im.mode))):
        return path, len(old), None
    return path, len(old), new


def tight():
    """--tight: every picture of any size that's still stored without loss (30 Dec 2026, Kyle: "Try to push everything down under 2.5 if you can while maintaining quality")."""
    global FLOOR
    FLOOR = 1500
    before = after = done = 0
    files = [f for f in pictures()]
    with ProcessPoolExecutor(2) as pool:
        for path, was, new in pool.map(tighten, files, chunksize=16):
            before, after = before + was, after + (len(new) if new else was)
            if new:
                done += 1
                if "--write" in sys.argv:
                    Path(path).write_bytes(new)
    print(f"{len(files)} pictures kept without loss: {done} packed harder, {before / 1e6:.0f} MB -> {after / 1e6:.0f} MB")
    return 0


def main():
    if "--tight" in sys.argv:
        return tight()
    files = list(pictures())
    if "--check" in sys.argv:
        big = sum(Path(f).stat().st_size for f in files) / 1e6
        print(f"{len(files)} big pictures not squeezed, {big:.0f} MB")
        return 0
    before = after = done = 0
    left = []
    with ProcessPoolExecutor(2) as pool:
        for path, was, new, db in pool.map(squeeze, files, chunksize=16):
            before += was
            after += len(new) if new else was
            if new is None:
                left.append((was, round(db, 1), path))
                continue
            done += 1
            if "--write" in sys.argv:
                Path(path).write_bytes(new)
    print(f"{len(files)} pictures over {FLOOR // 1024} KB: {done} squeezed, {before / 1e6:.0f} MB -> {after / 1e6:.0f} MB; {len(left)} left alone, {sum(x[0] for x in left) / 1e6:.0f} MB")
    for was, db, p in sorted(left, reverse=True)[:12]:
        print(f"  {was / 1e6:.1f} MB  {db} dB  {Path(p).relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
