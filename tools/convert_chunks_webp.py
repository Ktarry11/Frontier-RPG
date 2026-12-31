#!/usr/bin/env python3
"""Convert every baked JPEG map chunk to WebP. Idempotent.

    python3 tools/convert_chunks_webp.py              # convert all of assets/tiles
    python3 tools/convert_chunks_webp.py DIR [DIR...] # just these folders
    python3 tools/convert_chunks_webp.py --dry        # sizes only, nothing written
    python3 tools/convert_chunks_webp.py --again [--part 1/2]   # the WebP ones too, at quality 66 (30 Dec 2026; it was 80 on the 26th)

--again is for the download's size (Kyle, 26 Dec 2026: "we also need to ensure small github download"): about a third off, and you can't
see it at the size the game draws. A chunk's only swapped if it comes out at least 12% smaller, so a second run changes nothing, and
only if it's still close to what it was all over (WHOLE, PATCH); one that isn't gets quality 70, and if that shows too it's left alone.

30 Dec 2026, "Try to push everything down under 2.5 if you can while maintaining quality": 66 was looked at next to what it came from at twice life size, and can't be told from it. 62 can: it goes soft in the leaves.

Kyle, 20 Nov 2026: "how is this 2.4gb....can we clean up some old useless bloat", then "Let's work on webP
conversion?". The sky maps already bake WebP (with alpha); this does the same for every opaque chunk, at the same
quality the bakers now write (tools/terrain_painter.py, quality 88). Each ground_<cx>_<cy>.jpg becomes
ground_<cx>_<cy>.webp and the JPEG is deleted. Nothing needs to know: every zone module registers and checks its
chunks through world/chunk_paths.py, which finds whichever extension is on disk.
"""
import io
import math
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
QUALITY = 88


def convert(path):
    path = Path(path)
    out = path.with_suffix(".webp")
    before = path.stat().st_size
    with Image.open(path) as im:
        im.convert("RGB").save(out, "WEBP", quality=QUALITY, method=6)
    after = out.stat().st_size
    path.unlink()
    return before, after


#: how close a chunk has to stay to what it was (dB, and for its worst 80x80 patch). Kyle, 26 Dec 2026: "Ensure quality even with compressions they look good"
WHOLE, PATCH = 34.0, 30.0


_SQ = np.arange(256, dtype=np.int32) ** 2


def close(a, b):
    """(dB over the whole chunk, dB in its worst patch), on what you can see."""
    a, b = a.convert("RGBA"), b.convert("RGBA")
    e = _SQ[np.asarray(ImageChops.difference(a.convert("RGB"), b.convert("RGB")))]
    if a.getextrema()[3][0] < 255:
        e = e * (np.asarray(a.getchannel("A")) > 0)[..., None]
    h, w = (n // 80 * 80 for n in e.shape[:2])
    worst = np.add.reduceat(np.add.reduceat(e[:h, :w].sum(-1, dtype=np.int32), range(0, h, 80), 0), range(0, w, 80), 1).max() / 19200 if h and w else e.mean()
    e = np.asarray(e.mean())
    return tuple(10 * math.log10(65025 / max(float(v), 1e-4)) for v in (e, worst))


def again(path):
    path = Path(path)
    data = path.read_bytes()
    with Image.open(io.BytesIO(data)) as im:
        im.load()
        for q in (66, 70):
            out = io.BytesIO()
            im.save(out, "WEBP", quality=q, method=6, **({"alpha_quality": 90} if im.mode == "RGBA" else {}))
            new = out.getvalue()
            if len(new) > len(data) * 0.88:
                return len(data), len(data), 0
            whole, patch = close(im, Image.open(out))
            if whole >= WHOLE and patch >= PATCH:
                break
        else:
            return len(data), len(data), 0                       # it'd show, so it stays as it is
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(new)
    tmp.replace(path)
    return len(data), len(new), q


def main():
    if "--again" in sys.argv:
        k, n = (int(v) for v in (sys.argv[sys.argv.index("--part") + 1] if "--part" in sys.argv else "1/1").split("/"))
        files = sorted((ROOT / "assets/tiles").rglob("ground_*.webp"))[k - 1::n]
        before = after = 0
        used = {}
        for i, p in enumerate(files, 1):
            b, a, q = again(p)
            used[q] = used.get(q, 0) + 1
            before, after = before + b, after + a
            if i % 1000 == 0:
                print(f"  {i}/{len(files)}  {before / 1e6:.0f} -> {after / 1e6:.0f} MB  {used}", flush=True)
        print(f"done {len(files)}: {before / 1e6:.0f} MB -> {after / 1e6:.0f} MB, at each quality {used} (0: left alone)")
        return 0
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry" in sys.argv
    roots = [Path(a) for a in args] or [ROOT / "assets/tiles"]
    files = sorted(p for r in roots for p in r.rglob("ground_*.jpg"))
    total = sum(p.stat().st_size for p in files)
    print(f"{len(files)} JPEG chunks, {total / 1e6:.0f} MB")
    if dry or not files:
        return 0
    before = after = 0
    with ProcessPoolExecutor(max_workers=max(1, (os.cpu_count() or 2) - 1)) as ex:
        for i, (b, a) in enumerate(ex.map(convert, files, chunksize=16), 1):
            before += b
            after += a
            if i % 1000 == 0:
                print(f"  {i}/{len(files)}")
    print(f"converted {len(files)}: {before / 1e6:.0f} MB -> {after / 1e6:.0f} MB ({after / before:.0%})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
