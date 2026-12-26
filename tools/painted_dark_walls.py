"""The paintings in the Painted Dark (26 Dec 2026): old creature pictures turned into cave paintings, a flat color and a black line, laid
on the stone of tools/handbuilt_hidden_layers.py's build_painted_dark. She ran out of wall, so she did the floor."""
import math
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ART = Path(__file__).resolve().parent.parent / "assets/creatures"
#: pigment -> (creature picture, middle x, middle y, height in tiles, facing the other way)
HERD = {
    "red": [("ps_steppe_bison", 32, 77, 7.0, 0), ("cs_mosshorn_elk", 29, 47, 8.0, 0), ("ps_steppe_bison", 56, 22, 7.0, 1), ("kw_lamp_miner", 104, 23, 6.0, 0), ("sk_sky_goat", 107, 52, 7.0, 0)],
    "ochre": [("kw_white_ram", 28, 62, 6.8, 0), ("ps_steppe_bison", 80, 22, 7.0, 0), ("kw_white_ram", 97, 32, 6.0, 1), ("kw_lamp_miner", 109, 23, 7.0, 1), ("kw_white_ram", 107, 77, 6.0, 1)],
    "blue": [("ps_reed_heron", 24, 24, 7.5, 0), ("ps_reed_heron", 31, 25, 6.0, 1), ("cv_moss_wolf", 38, 34, 6.0, 0), ("kw_lamp_miner", 113, 25, 5.0, 0)],
    "black": [],
}


def _load(name, flip):
    a = np.asarray(Image.open(ART / (name + ".png")).convert("RGBA")).astype(np.float32)
    if flip:
        a = a[:, ::-1]
    ys, xs = np.where(a[..., 3] > 90)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    lum = a[..., :3] @ np.array([.3, .59, .11], np.float32)
    inside = a[..., 3] > 90
    im = Image.fromarray(np.where(inside, lum, 255).astype(np.uint8))
    lum = np.asarray(im).astype(np.float32)
    line = inside & (lum < np.percentile(lum[inside], 24))
    return inside, line


def _stamp(v, mask, gx, gy, cx, cy, h):
    """Lay a mask down as signed distance in tiles, so the paint has a clean edge however coarsely the baker asks."""
    m = np.pad(mask, 12)
    H, W = m.shape
    k = h / mask.shape[0]
    sd = np.where(m, ndi.distance_transform_edt(m) - .5, .5 - ndi.distance_transform_edt(~m)) * k
    u, w = (gx - cx) / k + W / 2, (gy - cy) / k + H / 2
    return np.maximum(v, ndi.map_coordinates(ndi.gaussian_filter(sd, .8), [w, u], order=1, cval=-1.0).astype(np.float32) + .02)


def _hand(gx, gy, cx, cy, s, rot):
    """A hand held flat on the stone: a palm and five fingers, signed distance in tiles."""
    c, t = math.cos(rot), math.sin(rot)
    x, y = ((gx - cx) * c + (gy - cy) * t) / s, (-(gx - cx) * t + (gy - cy) * c) / s
    d = 0.52 - np.hypot(x, y * 0.85)
    for ang, ln in ((-62, .95), (-24, 1.25), (-4, 1.38), (15, 1.28), (36, 1.02)):
        a = math.radians(ang)
        ex, ey = math.sin(a) * ln, -math.cos(a) * ln
        k = np.clip((x * ex + y * ey) / (ln * ln), 0, 1)
        d = np.maximum(d, 0.135 - np.hypot(x - k * ex, y - k * ey))
    return d * s


HANDS = [(14, 86, 1.7, -.2), (18.5, 89, 1.4, .3), (13, 91, 1.2, .1), (21, 87, 1.2, -.4), (16, 83, 1.1, .5), (41, 104, 1.3, .4), (45, 99, 1.1, -.2)]
SPILLS = {"red": [(88, 95, 1.9), (90.5, 97, .7)], "ochre": [(95, 98, 2.2), (98, 96.6, .6)], "blue": [(101, 92, 1.8), (99, 90, .5)], "field": [(94, 90.5, 1.3)]}          # the pots she mixed in, spilled
LATE = [(119, 80, 1.3, .2), (122, 78, 1.1, -.3)]


def pigment(key):
    def shape(gx, gy):
        gx, gy = np.broadcast_arrays(np.asarray(gx, np.float32), np.asarray(gy, np.float32))
        v = np.full(gx.shape, -1.0, np.float32)
        for n, cx, cy, h, flip in HERD.get(key, ()):
            v = _stamp(v, _load(n, flip)[0], gx, gy, cx, cy, h)
        if key == "black":
            for col in ("red", "ochre", "blue"):
                for n, cx, cy, h, flip in HERD[col]:
                    v = _stamp(v, _load(n, flip)[1], gx, gy, cx, cy, h)
            m = _load("ps_steppe_bison", 0)[0]                                             # The Unfinished Wall: the outline, and no color yet
            edge = m & ~ndi.binary_erosion(m, iterations=max(2, m.shape[0] // 26))
            v = _stamp(v, edge | _load("ps_steppe_bison", 0)[1] & (np.arange(m.shape[1])[None] > m.shape[1] * .62), gx, gy, 120, 71, 8.5)
            for i in range(26):                                                           # the tally of nights by the way in
                x = 30 + (i % 13) * 0.9
                if (i % 13) not in (4, 9):
                    y = 115 + (i // 13) * 2.4
                    v = np.maximum(v, 0.1 - np.maximum(abs(gx - x), abs(gy - y) - 0.8))
        for sx, sy, sr in SPILLS.get(key, ()):
            r, a = np.hypot(gx - sx, gy - sy), np.arctan2(gy - sy, gx - sx)
            v = np.maximum(v, sr * (1 + .16 * np.sin(a * 3 + sx) + .1 * np.sin(a * 7 + sy)) - r)
        if key == "red":
            for hnd in HANDS + LATE:
                v = np.maximum(v, _hand(gx, gy, *hnd))
        if key == "ochre":                                                                # the Yellow Room: the sun
            r, a = np.hypot(gx - 13, gy - 60), np.arctan2(gy - 60, gx - 13)
            v = np.maximum(v, 2.0 - r)
            v = np.maximum(v, np.where((r > 2.5) & (r < 4.9), 0.33 * (5.2 - r) / 2 + 0.1 - abs(np.sin(a * 6)) * r / 6, -1))
        if key in ("sky", "field", "frame"):                                              # the Room With a Window
            x, y = abs(gx - 68), gy - 12
            pane = np.minimum(np.minimum(7.4 - x, x - 0.4), 3.9 - abs(y))
            hill = 0.4 + 0.9 * np.sin(gx * 0.45)
            if key == "sky":
                v = np.minimum(pane, hill - y)
            elif key == "field":
                v = np.maximum(v, np.minimum(pane, y - hill))
            else:
                v = np.where(pane > 0, -1, np.minimum(8.0 - x, 4.5 - abs(y)))
        return v.astype(np.float32)
    return shape
