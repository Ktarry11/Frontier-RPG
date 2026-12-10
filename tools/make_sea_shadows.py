"""
The deep's passing shadows (Kyle, 10 Dec 2026: "A large shadow going overhead once in a while", "Where the screen
darkens a bit"; "Shadows get bigger the further down we go"). Soft top-down silhouettes, small fish and schools for
the Shallows, rays and turtles for the Kelp, and the sea's leviathans, seen from below as they pass over, written to
assets/effects/life/shadow_sea_<shape>.png for world/underwater_effects' "overhead" look and the renderer's
_draw_overhead. Every shape faces right; the renderer flips it for a pass going left.

    PYTHONPATH=. python3 tools/make_sea_shadows.py
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/effects/life"
W, H = 1024, 512
INK = (4, 10, 24)


def _finish(mask, blur=14):
    m = mask.filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(m).astype(np.float32) / 255.0
    rgba = np.zeros((H, W, 4), np.uint8)
    rgba[..., :3] = INK
    rgba[..., 3] = (np.clip(a, 0, 1) * 235).astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")


def _body(d, pts, widths):
    """A tapering body along a centre line: a polygon from both sides of it."""
    left, right = [], []
    for i, ((x, y), w) in enumerate(zip(pts, widths)):
        x2, y2 = pts[min(i + 1, len(pts) - 1)]
        x1, y1 = pts[max(i - 1, 0)]
        ang = math.atan2(y2 - y1, x2 - x1) + math.pi / 2
        left.append((x + math.cos(ang) * w, y + math.sin(ang) * w))
        right.append((x - math.cos(ang) * w, y - math.sin(ang) * w))
    d.polygon(left + right[::-1], fill=255)


def shark():
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    d.ellipse((330, 196, 900, 316), fill=255)                     # the torpedo body, the blunt snout at the right
    d.polygon([(380, 206), (190, 246), (190, 266), (380, 306)], fill=255)   # tapering to the tail
    d.polygon([(620, 236), (470, 90), (520, 92), (700, 236)], fill=255)     # pectoral fins, swept back
    d.polygon([(620, 276), (470, 422), (520, 420), (700, 276)], fill=255)
    d.polygon([(200, 256), (70, 150), (115, 150), (230, 248), (230, 264), (115, 362), (70, 362)], fill=255)  # tail
    return _finish(m)


def serpent(length=1.0, frills=False):
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    n = 90
    span = 880 * length
    pts = [(940 - i * span / n, 256 + math.sin(i / n * math.pi * 3.0) * 120 * (0.4 + 0.6 * i / n)) for i in range(n)]
    widths = [max(3, 38 * (1 - (i / n) ** 1.6) * (0.75 if i < 4 else 1.0)) for i in range(n)]
    _body(d, pts, widths)
    d.ellipse((900, 222, 990, 290), fill=255)                     # the head
    if frills:
        for i in range(6, n - 10, 7):
            x, y = pts[i]
            for s in (-1, 1):
                d.polygon([(x, y), (x - 26, y + s * 70), (x - 44, y + s * 58)], fill=255)
    return _finish(m, blur=12 if frills else 14)


def angler():
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    d.ellipse((380, 110, 780, 402), fill=255)                     # the great head
    _body(d, [(400, 256), (300, 256), (220, 256), (160, 256)], [120, 80, 40, 18])
    d.polygon([(170, 256), (70, 170), (110, 256), (70, 342)], fill=255)     # tail
    d.polygon([(520, 130), (430, 30), (470, 40), (580, 128)], fill=255)     # fins
    d.polygon([(520, 382), (430, 482), (470, 472), (580, 384)], fill=255)
    d.line([(740, 200), (860, 120), (930, 150)], fill=255, width=10)        # the lure's stalk
    d.ellipse((915, 135, 965, 185), fill=255)
    return _finish(m)


def _fish(d, cx, cy, L):
    """One small fish, facing right: a body, a forked tail."""
    d.ellipse((cx - L * 0.35, cy - L * 0.14, cx + L * 0.5, cy + L * 0.14), fill=255)
    d.polygon([(cx - L * 0.3, cy), (cx - L * 0.55, cy - L * 0.18), (cx - L * 0.48, cy),
               (cx - L * 0.55, cy + L * 0.18)], fill=255)


def fish():
    m = Image.new("L", (W, H), 0)
    _fish(ImageDraw.Draw(m), 560, 256, 760)
    return _finish(m, blur=10)


def school():
    import random
    rnd = random.Random(7)
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    for _ in range(26):
        cx, cy = rnd.uniform(140, 900), 256 + rnd.gauss(0, 70)
        _fish(d, cx, cy, rnd.uniform(70, 110))
    return _finish(m, blur=6)


def ray():
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    d.polygon([(860, 256), (620, 40), (420, 200), (300, 256), (420, 312), (620, 472)], fill=255)   # the wings
    d.ellipse((560, 200, 880, 312), fill=255)
    d.line([(310, 256), (60, 262)], fill=255, width=12)                                           # the long tail
    return _finish(m, blur=12)


def turtle():
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    d.ellipse((330, 120, 730, 392), fill=255)                     # the shell
    d.ellipse((720, 210, 840, 302), fill=255)                     # the head
    d.polygon([(620, 160), (700, 30), (760, 50), (680, 190)], fill=255)     # the front flippers, swept
    d.polygon([(620, 352), (700, 482), (760, 462), (680, 322)], fill=255)
    d.polygon([(400, 170), (300, 120), (320, 190)], fill=255)    # the back flippers
    d.polygon([(400, 342), (300, 392), (320, 322)], fill=255)
    return _finish(m, blur=12)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    made = {"shadow_sea_shark": shark(), "shadow_sea_serpent": serpent(),
            "shadow_sea_angler": angler(), "shadow_sea_ghost": serpent(1.0, frills=True),
            # Kyle, 10 Dec 2026: "small fish shadows in the shallows and medium size in kelp. Shadows get bigger the
            # further down we go."
            "shadow_sea_fish": fish(), "shadow_sea_school": school(), "shadow_sea_ray": ray(),
            "shadow_sea_turtle": turtle()}
    for n, im in made.items():
        im.save(OUT / f"{n}.png")
    print("wrote", ", ".join(made))


if __name__ == "__main__":
    main()
