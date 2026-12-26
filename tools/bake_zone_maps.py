#!/usr/bin/env python3
"""Paint the map screen's picture of every zone (ui/zone_map_art.py). Idempotent, and only repaints what's changed.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/bake_zone_maps.py [zone ...] [--all] [--check]

Each picture is the zone's own baked ground at PX pixels a tile, with the buildings, big trees and doors that stand on it.
Left off on purpose: anything standing on a secret's ground, and anything by a door to a hidden place, so the picture never
shows what the map isn't allowed to. A mark for each map (its walls, its ground and what stands on it) is kept in
data/world/zone_map_art.json, so a map that's been changed is repainted and --check can say which ones have gone stale.
"""
import contextlib
import hashlib
import io
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

MARKS = ROOT / "data/world/zone_map_art.json"
#: a thing has to be this many tiles tall to be on the map
TALL = 4
#: what shows where the ground has none: the sky under the islands
SKY = (58, 78, 112)


def _world():
    from world.portal_manager import PortalManager
    from world.zone_manager import ZoneManager
    with contextlib.redirect_stdout(io.StringIO()):
        zm = ZoneManager()
        pm = PortalManager()
    return zm, pm


def _doors(pm):
    from world.zone_keys import zone_key
    hidden = {zone_key(n) for n in json.loads((ROOT / "data/world/hidden_zones.json").read_text(encoding="utf-8"))["zones"]}
    out = {}
    for (z, x, y), (dest, _a, _b) in pm._lookup.items():
        if zone_key(dest) in hidden and zone_key(z) not in hidden:
            out.setdefault(zone_key(z), []).append((x, y))
    return out


def job(name, t, doors):
    """Everything one picture needs, plain enough to hand to another process, and its mark."""
    mask = set(getattr(t, "map_mask", None) or {})
    chunks = [(c["sprite_key"], c["anchor_x"], c["anchor_y"], c["width_tiles"], c["height_tiles"]) for c in t.ground_chunks]
    things = []
    for lm in t.landmarks:
        x, y, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        if h < TALL or lm.get("rotation"):
            continue
        if any((a, b) in mask for a in range(int(x), int(x + w)) for b in range(int(y), int(y + h))):
            continue
        if any(x - 3 <= dx <= x + w + 3 and y - 3 <= dy <= y + h + 3 for dx, dy in doors):
            continue
        things.append((str(lm["sprite_key"]), x, y, w, h))
    things.sort(key=lambda r: r[2] + r[4])
    lies = {}
    for (x, y), lie in (getattr(t, "map_mask", None) or {}).items():
        if lie and 0 <= x < t.width and 0 <= y < t.height:
            lies[(x, y)] = lie
    kinds = [[t.collision_layer[y][x] or t.base_layer[y][x] for x in range(t.width)] for y in range(t.height)] if lies else None
    h = hashlib.sha1()
    h.update(repr(sorted(lies.items())).encode())
    for layer in (t.base_layer, t.collision_layer):
        h.update(repr(layer).encode())
    h.update(repr(things).encode())
    for c in chunks:
        p = ROOT / c[0]
        h.update(f"{c}{p.stat().st_size if p.exists() else 0}".encode())
    return (name, t.width, t.height, chunks, things, lies, kinds), h.hexdigest()[:12]


def cover(pic, W, H, lies, kinds):
    """Paint each secret over with a whole piece of what it's pretending to be, lifted from the same map: the piece whose
    shape fits, as deep in the rock (or as far out in the water) as the secret is and sits next to the same colours, with a soft edge so
    no join shows."""
    import cv2
    import numpy as np
    from PIL import Image
    from scipy import ndimage as ndi
    from ui.zone_map_art import PX
    real = np.asarray(pic).copy()
    out = real.astype(np.float32)
    kind = np.array(kinds, dtype=object)
    lie = np.zeros((H, W), bool)
    want = np.full((H, W), None, dtype=object)
    for (x, y), v in lies.items():
        lie[y, x] = True
        want[y, x] = v
    near_lie = ndi.binary_dilation(lie, iterations=2)
    tone = cv2.resize(real, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)
    for v in sorted({w for w in lies.values()}):
        same = np.vectorize(lambda k: k == v)(kind) & ~lie
        shown = same | (lie & (want == v))                  # what the map says is this
        depth_shown = np.minimum(ndi.distance_transform_edt(shown), 6)
        honest = same & ~near_lie
        depth_true = np.minimum(ndi.distance_transform_edt(same & ~near_lie), 6)
        # the lie, and the same stuff two tiles round it, where the real ground's edge shows
        todo = ndi.binary_dilation(lie & (want == v), iterations=2) & shown
        lab, n = ndi.label(todo, structure=np.ones((3, 3)))
        for i in range(1, n + 1):
            ys, xs = np.nonzero(lab == i)
            # a long passage is covered a stretch at a time, so each stretch can find a piece that fits
            for y0 in range(ys.min(), ys.max() + 1, 9):
                for x0 in range(xs.min(), xs.max() + 1, 9):
                    m = (ys >= y0) & (ys < y0 + 9) & (xs >= x0) & (xs < x0 + 9)
                    if not m.any():
                        continue
                    py, px = ys[m], xs[m]
                    # what it has to sit next to: the honest tiles round it, which the piece's own neighbours should match
                    patch = np.zeros((H, W), bool)
                    patch[py, px] = True
                    ry, rx = np.nonzero(ndi.binary_dilation(patch, iterations=2) & ~todo & ~lie)
                    beside = tone[ry, rx]
                    best, off = -1e9, None
                    for dy in range(-py.min(), H - py.max()):
                        for dx in range(-px.min(), W - px.max()):
                            far = abs(dx) + abs(dy)
                            if far < 3:
                                continue
                            ok = honest[py + dy, px + dx]
                            score = ok.mean() * 10 - np.abs(depth_true[py + dy, px + dx] - depth_shown[py, px]).mean() * 0.6 - far * 0.004
                            if score <= best:
                                continue
                            if len(ry):
                                a, b = ry + dy, rx + dx
                                on = (a >= 0) & (a < H) & (b >= 0) & (b < W)
                                if on.mean() < 0.6:
                                    score -= 2
                                if on.any():
                                    score -= np.abs(tone[a[on], b[on]] - beside[on]).mean() * 0.09
                            if score > best:
                                best, off = score, (dy, dx)
                    blot = np.zeros((H, W), np.uint8)
                    blot[py, px] = 1
                    soft = cv2.GaussianBlur(cv2.resize(blot, (W * PX, H * PX), interpolation=cv2.INTER_NEAREST).astype(np.float32),
                                            (0, 0), PX * 0.6)
                    soft = np.clip(soft * 1.8, 0, 1)
                    soft[cv2.resize(blot, (W * PX, H * PX), interpolation=cv2.INTER_NEAREST) > 0] = 1
                    # never bleed the rock out over honest open ground
                    soft *= cv2.resize((shown).astype(np.uint8), (W * PX, H * PX), interpolation=cv2.INTER_NEAREST)
                    if off is None:
                        out = out * (1 - soft[..., None]) + np.array([52, 47, 43], np.float32) * soft[..., None]
                        continue
                    dy, dx = off
                    moved = cv2.warpAffine(real, np.float32([[1, 0, -dx * PX], [0, 1, -dy * PX]]), (W * PX, H * PX),
                                           borderMode=cv2.BORDER_REFLECT).astype(np.float32)
                    out = out * (1 - soft[..., None]) + moved * soft[..., None]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def paint(j):
    from PIL import Image
    from ui.zone_map_art import PX, path_for
    name, W, H, chunks, things, lies, kinds = j
    pic = Image.new("RGB", (W * PX, H * PX), (24, 22, 26))
    for key, x, y, w, h in chunks:
        p = ROOT / key
        if p.exists():
            im = Image.open(p)
            if im.mode in ("RGBA", "LA", "P"):              # the open sky round an island: clear, with rubbish under it
                im = im.convert("RGBA").convert("RGBa").resize((w * PX, h * PX), Image.BOX).convert("RGBA")
                pic.paste(SKY, (x * PX, y * PX, (x + w) * PX, (y + h) * PX))
                pic.paste(im, (x * PX, y * PX), im)
            else:
                pic.paste(im.convert("RGB").resize((w * PX, h * PX), Image.BOX), (x * PX, y * PX))
    if lies:                                                # the ground is covered first, and what stands near it goes on top
        pic = cover(pic, W, H, lies, kinds)
    for key, x, y, w, h in things:
        p = ROOT / key
        if p.exists():
            im = Image.open(p).convert("RGBA").convert("RGBa").resize((max(1, int(w * PX)), max(1, int(h * PX))), Image.BOX).convert("RGBA")
            pic.paste(im, (int(x * PX), int(y * PX)), im)
    out = path_for(name)
    out.parent.mkdir(parents=True, exist_ok=True)
    pic.save(out, "WEBP", quality=74, method=4)
    return name


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    from ui.zone_map_art import path_for
    from world.zone_keys import zone_key
    zm, pm = _world()
    doors = _doors(pm)
    marks = json.loads(MARKS.read_text(encoding="utf-8")) if MARKS.exists() else {}
    jobs, now = [], {}
    for name in zm.zones:
        with contextlib.redirect_stdout(io.StringIO()):
            z = zm.get_zone_by_name(name)
        t = getattr(z, "tilemap", z)
        if t is None or not getattr(t, "ground_chunks", None) or getattr(t, "is_unmapped", False):
            continue
        j, mark = job(t.name, t, doors.get(zone_key(name), []))
        now[t.name] = mark
        if (args and name in args) or (not args and ("--all" in sys.argv or marks.get(t.name) != mark
                                                     or not path_for(t.name).exists())):
            jobs.append(j)
    if "--check" in sys.argv:
        for j in jobs:
            print(f"  - {j[0]}: its map picture is out of date (tools/bake_zone_maps.py)")
        print("zone maps OK" if not jobs else f"FAILED ({len(jobs)})")
        return 1 if jobs else 0
    if "--remark" in sys.argv:                  # only after tools/convert_chunks_webp.py --again: the same ground in smaller files, so the same picture
        for j in jobs:
            marks[j[0]] = now[j[0]]
        jobs = []
    with ProcessPoolExecutor(2) as ex:
        for n in ex.map(paint, jobs):
            marks[n] = now[n]
    marks = {n: marks[n] for n in sorted(now) if n in marks}
    MARKS.write_text(json.dumps(marks, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(jobs)} zone maps painted, {len(marks)} in all")
    return 0


if __name__ == "__main__":
    sys.exit(main())
