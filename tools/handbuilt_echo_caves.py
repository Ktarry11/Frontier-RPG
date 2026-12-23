"""
Organic carving for caves: cavern, tube, disc, pol and wall_annulus. The Echo Isles' own two caves, the Sunken Temple Grotto and Zalazane's Hollow, are in
tools/handbuilt_first_caves.py (23 Dec 2026).
"""
from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import (CaveLayout, DP, _apply_pools,  # noqa: F401
                                       register_baked, pool_fields)


# ------------------------------------------------------------------ organic carving
import math


def _wob(a, ph, k=(0.10, 0.07, 0.04)):
    return 1 + k[0] * math.sin(2 * a + ph) + k[1] * math.sin(3 * a + ph * 1.7) + k[2] * math.sin(5 * a + ph * 0.3)


def cavern(b, cx, cy, rx, ry, rot=0.0, ph=0.0, base=None):
    """Irregular rotated cavern (integer-harmonic edge, so it never seams)."""
    c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    R = int(max(rx, ry) * 1.3) + 2
    for y in range(int(cy) - R, int(cy) + R + 1):
        for x in range(int(cx) - R, int(cx) + R + 1):
            dx, dy = x - cx, y - cy
            u, v = (c * dx + s_ * dy) / rx, (-s_ * dx + c * dy) / ry
            if math.hypot(u, v) <= _wob(math.atan2(v, u), ph):
                b._open(x, y, base)


def _catmull(pts, n=10):
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t
                                    + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(tuple(pts[-1]))
    return out


def tube(b, pts, w0=4, w1=None, ph=0.0, base=None):
    """Smooth spline tunnel whose width eases from w0 to w1 and breathes a little."""
    w1 = w0 if w1 is None else w1
    line = _catmull(pts) if len(pts) > 2 else [(pts[0][0] + (pts[1][0] - pts[0][0]) * i / 30,
                                                pts[0][1] + (pts[1][1] - pts[0][1]) * i / 30) for i in range(31)]
    n = len(line)
    for i, (x, y) in enumerate(line):
        w = (w0 + (w1 - w0) * i / max(n - 1, 1)) * (1 + 0.12 * math.sin(i * 0.37 + ph))
        r = max(w / 2, 1.2)
        for yy in range(int(y - r) - 1, int(y + r) + 2):
            for xx in range(int(x - r) - 1, int(x + r) + 2):
                if (xx - x) ** 2 + (yy - y) ** 2 <= r * r:
                    b._open(xx, yy, base)


def disc(b, cx, cy, r, ph=0.0, base=None):
    cavern(b, cx, cy, r, r, 0.0, ph, base)


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return (round(cx + r * math.cos(a)), round(cy + r * math.sin(a)))


def wall_annulus(zone, cx, cy, r0, r1, gates, gate_half_deg=11):
    """Rock ring r0..r1 with gaps ('gates') at the given angles (degrees, y down)."""
    for y in range(zone.height):
        for x in range(zone.width):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            r = math.hypot(dx, dy)
            if r0 <= r <= r1:
                a = math.degrees(math.atan2(dy, dx)) % 360
                if any(min(abs(a - g) % 360, 360 - abs(a - g) % 360) <= gate_half_deg for g in gates):
                    continue
                zone.set_tile(x, y, "rock", "collision")


