"""The giant in the Pestilent Scar (tools/handbuilt_epl_east.py, 22 Dec 2026): a pair of ribs off a length of backbone, seen from above,
at three angles so the ribcage can follow the gash; a skull; and a hand.

    PYTHONPATH=. python3 tools/draw_giant_bones.py
"""
import math

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

OUT = "assets/tiles/plaguelands/props/"
N = 640
RNG = np.random.default_rng(9)
GRAIN = ndi.gaussian_filter(RNG.random((N, N)), 1.2) * 0.5 + ndi.gaussian_filter(RNG.random((N, N)), 9) * 3.0
GRAIN = (GRAIN - GRAIN.min()) / (GRAIN.max() - GRAIN.min())


class Bones:
    def __init__(self, w=N, h=N):
        self.w, self.h = w, h
        self.z = np.full((h, w), -1e9, np.float32)                       # how high the bone stands here
        self.own = np.zeros((h, w), np.float32)

    def tube(self, pts, ws, lift=0.0, knob=False):
        """A bone along pts, thick as ws at each point, higher in the middle than at its sides."""
        pts, ws = np.array(pts, float), np.array(ws, float)
        t = np.linspace(0, len(pts) - 1, 160)
        i = np.arange(len(pts))
        from scipy.interpolate import CubicSpline
        xs, ys = CubicSpline(i, pts[:, 0])(t), CubicSpline(i, pts[:, 1])(t)
        w = np.interp(t, i, ws)
        if knob:
            w[:10] *= np.linspace(1.5, 1.0, 10)
            w[-10:] *= np.linspace(1.0, 1.5, 10)
        yy, xx = np.mgrid[0:self.h, 0:self.w].astype(np.float32)
        for x, y, r in zip(xs, ys, w):
            x0, x1 = (int(max(0, min(self.w, v))) for v in (x - r - 1, x + r + 2))
            y0, y1 = (int(max(0, min(self.h, v))) for v in (y - r - 1, y + r + 2))
            d2 = ((xx[y0:y1, x0:x1] - x) ** 2 + (yy[y0:y1, x0:x1] - y) ** 2) / (r * r)
            h = np.where(d2 < 1, np.sqrt(np.maximum(0, 1 - d2)) * r + lift, -1e9)
            self.z[y0:y1, x0:x1] = np.maximum(self.z[y0:y1, x0:x1], h)

    def hole(self, x, y, rx, ry, deep=60):
        yy, xx = np.mgrid[0:self.h, 0:self.w]
        d = ((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2
        k = np.clip(1.3 - d, 0, 1)
        self.own = np.maximum(self.own, k * (self.z > -1e8))

    def image(self, name, tone=(204, 190, 158), deep=False, out=OUT, mossy=0.55):
        solid = self.z > -1e8
        z = np.where(solid, self.z, self.z[solid].min() - 4)
        grain = np.tile(GRAIN, (self.h // N + 1, self.w // N + 1))[:self.h, :self.w]
        z = ndi.gaussian_filter(z, 1.1) + grain * 3.0
        gy, gx = np.gradient(z)
        lit = np.clip(0.62 + 0.26 * gx + 0.36 * gy, 0.12, 1.30)
        lit = lit * (0.78 + 0.34 * grain)
        rgb = np.array(tone, np.float32) * lit[..., None]
        moss = np.clip((ndi.gaussian_filter(grain, 6) - 0.52) * 6, 0, 1)[..., None] * mossy
        rgb = rgb * (1 - moss) + np.array([96, 112, 58], np.float32) * lit[..., None] * moss
        rgb = rgb * (1 - 0.90 * self.own)[..., None]
        edge = solid & ~ndi.binary_erosion(solid, iterations=2)
        rgb[edge] *= 0.35
        if deep:                                                          # lying down in the pit, so the dark's got hold of it
            yy = np.mgrid[0:self.h, 0:self.w][0] / self.h
            k = (0.40 + 0.30 * np.clip(self.z / max(self.z.max(), 1), 0, 1) ** 1.5 + 0.10 * (1 - yy))[..., None]
            rgb = rgb * k * np.array([0.92, 0.90, 1.12], np.float32) + np.array([12, 8, 26], np.float32) * (1 - k)
        al = ndi.gaussian_filter(solid.astype(np.float32), 0.7) * 255
        im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), al]).astype(np.uint8), "RGBA")
        im = im.crop(im.getbbox())
        im.save(out + name + ".png")
        print(name, im.size)


def ribs(angle, name):
    b = Bones()
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    r = lambda p: (N / 2 + p[0] * c - p[1] * s, N / 2 + p[0] * s + p[1] * c)       # noqa: E731
    for side in (-1, 1):
        b.tube([r((side * x, y)) for x, y in ((18, 0), (95, -52), (190, -48), (258, 6), (268, 66), (246, 100))], (17, 19, 18, 15, 10, 4), lift=14)
    for dy in (-62, 0, 62):                                              # three joints of the backbone
        b.tube([r((-20, dy)), r((0, dy - 5)), r((20, dy))], (23, 27, 23), lift=0)
        b.tube([r((0, dy + 10)), r((0, dy - 26))], (10, 7), lift=26)
    b.image(name)


def skull():
    b = Bones()
    b.tube([(320, 215), (320, 255), (320, 290)], (138, 150, 122), lift=0)
    b.tube([(320, 330), (320, 420)], (92, 74), lift=6)                   # the face and the top jaw
    for sd in (-1, 1):
        b.tube([(320 + sd * 128, 296), (320 + sd * 120, 346), (320 + sd * 74, 380)], (26, 26, 18), lift=70)
        b.tube([(320 + sd * 112, 286), (320 + sd * 64, 268), (320 + sd * 10, 292)], (13, 17, 13), lift=112)
        b.hole(320 + sd * 60, 326, 40, 32)
        b.hole(320 + sd * 60, 326, 34, 26)
        b.tube([(320 + sd * 124, 390), (320 + sd * 112, 470), (320 + sd * 40, 520)], (18, 22, 24), lift=0)      # the jaw, fallen open
    b.hole(320, 382, 15, 24)
    for i in range(-3, 4):
        b.tube([(320 + i * 19, 440), (320 + i * 18, 466)], (9, 7), lift=66)
        b.tube([(320 + i * 15, 506 - abs(i) * 3), (320 + i * 15, 490 - abs(i) * 3)], (7, 6), lift=40)
    b.image("pl_giant_skull", deep=True)


def hand():
    b = Bones()
    for i, (dx, n) in enumerate(((-150, 210), (-80, 270), (0, 290), (80, 262), (170, 170))):
        x0, y0 = 320 + dx * 0.45, 420
        ex, ey = 320 + dx * 1.25, 420 - n
        P = [(x0 + (ex - x0) * k, y0 + (ey - y0) * k) for k in (0.02, 0.36, 0.66, 0.98)]
        for a, c, w in zip(P, P[1:], (20, 17, 13)):
            b.tube([a, ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2 - 6), c], (w, w * 0.72, w * 0.9), lift=6 * i % 9, knob=True)
    b.tube([(250, 450), (320, 440), (390, 450)], (34, 42, 34))
    b.tube([(300, 480), (296, 610)], (24, 26), knob=True)
    b.tube([(346, 480), (350, 610)], (20, 22), knob=True)
    b.image("pl_giant_hand", deep=True)


def dragon():
    """The one in Badlands South's Scar, lying where it stopped: head to the east, one wing under it, its tail out behind down the furrow."""
    b = Bones(1500, 860)
    spine = [(40, 560), (170, 530), (300, 500), (420, 470), (540, 446), (660, 430), (780, 424), (900, 430), (1000, 420), (1080, 384), (1160, 340)]
    from scipy.interpolate import CubicSpline
    t = np.linspace(0, len(spine) - 1, 58)
    P = np.array(spine, float)
    X, Y = CubicSpline(np.arange(len(P)), P[:, 0]), CubicSpline(np.arange(len(P)), P[:, 1])
    for side, tips in ((-1, ((560, 40), (720, 16), (900, 60), (1040, 130))), (1, ((470, 780), (640, 830), (820, 820), (960, 740)))):
        el = (800, 424 + side * 170)
        b.tube([(850, 430 + side * 20), (840, 430 + side * 100), el], (22, 17, 19), lift=4, knob=True)          # the wing, and its long fingers
        wr = (760, 424 + side * 270)
        b.tube([el, wr], (17, 14), lift=4, knob=True)
        for i, tip in enumerate(tips):
            b.tube([wr, ((wr[0] + tip[0]) / 2 + 18, (wr[1] + tip[1]) / 2 - side * 26), tip], (12, 8, 3), lift=2)
    for k in range(11):                                                              # ribs, longest in the middle
        u = 5.15 + k * 0.29
        x, y, ln = float(X(u)), float(Y(u)), 128 - abs(k - 5.5) * 13
        for side in (-1, 1):
            b.tube([(x, y), (x - 14, y + side * ln * 0.55), (x - 42, y + side * ln)], (11, 10, 4), lift=8)
    for i, u in enumerate(t):                                                        # the backbone, tail to neck
        r = 5 + 17 * math.exp(-((u - 6.6) / 3.0) ** 2)
        x, y = float(X(u)), float(Y(u))
        b.tube([(x, y - r * 0.9), (x, y + r * 0.9)], (r * 0.72, r * 0.72), lift=16)
        b.tube([(x - 1, y), (x + 1, y)], (r * 0.55, r * 0.4), lift=34)
    for (hx, hy, side) in ((560, 446, 1), (575, 440, -1), (905, 436, 1)):              # legs folded where it slid
        b.tube([(hx, hy), (hx + 60, hy + side * 90)], (17, 14), lift=0, knob=True)
        b.tube([(hx + 60, hy + side * 90), (hx - 30, hy + side * 150)], (13, 10), lift=0, knob=True)
        for d in (-22, 0, 22):
            b.tube([(hx - 30, hy + side * 150), (hx - 70, hy + side * 160 + d)], (7, 3), lift=0)
    b.tube([(1150, 344), (1230, 318), (1300, 306)], (52, 58, 44), lift=22)               # the skull
    b.tube([(1290, 306), (1370, 306), (1440, 318)], (42, 31, 20), lift=16)
    for side in (-1, 1):
        b.tube([(1180, 330 + side * 40), (1110, 318 + side * 82), (1040, 330 + side * 92)], (17, 12, 4), lift=30)
        b.tube([(1215, 318 + side * 46), (1160, 300 + side * 104), (1120, 310 + side * 128)], (11, 8, 3), lift=26)
        b.hole(1262, 311 + side * 28, 21, 13)
        b.hole(1416, 314 + side * 9, 7, 5)
        for i in range(7):
            b.tube([(1310 + i * 19, 310 + side * (38 - i * 2.6)), (1312 + i * 19, 310 + side * (52 - i * 2.6))], (5, 2.4), lift=8)
    b.image("bl_dragon_skeleton", tone=(214, 198, 164), out="assets/tiles/badlands/decals/", mossy=0.10)


if __name__ == "__main__":
    import os
    os.makedirs("assets/tiles/badlands/decals", exist_ok=True)
    dragon()
    for a, n in ((0, "a"), (18, "b"), (-20, "c")):
        ribs(a, "pl_giant_ribs_" + n)
    skull()
    hand()


def kodo(k):
    """A kodo that lay down on the salt, seen from above, facing down the map (tools/handbuilt_desolace_middle.py)."""
    rng = np.random.default_rng(40 + k)
    j = lambda a=7: float(rng.uniform(-a, a))                                          # noqa: E731
    b = Bones(520, 600)
    sp = [(262 + j(14), 40), (258 + j(10), 110), (258 + j(), 200), (262 + j(), 300), (264 + j(), 390), (262 + j(10), 452)]
    from scipy.interpolate import CubicSpline
    P = np.array(sp)
    X, Y = CubicSpline(np.arange(6), P[:, 0]), CubicSpline(np.arange(6), P[:, 1])
    for i in range(9):
        u = 1.5 + i * 0.28
        x, y, ln = float(X(u)), float(Y(u)), 118 - abs(i - 4.2) * 11
        for s in (-1, 1):
            if rng.random() > 0.08:
                b.tube([(x, y), (x + s * ln * 0.62, y - 14 + j(4)), (x + s * ln + j(5), y + 26 + j(5))], (11, 10, 4), lift=6)
    for u in np.linspace(0, 5, 27):
        r = 6 + 12 * math.exp(-((u - 2.9) / 1.5) ** 2)
        x, y = float(X(u)), float(Y(u))
        b.tube([(x - r, y), (x + r, y)], (r * 0.66, r * 0.66), lift=14)
    for (yy, reach) in ((190, 1.0), (372, 0.9)):                                        # legs, folded anyhow
        for s in (-1, 1):
            kx, ky = 262 + s * (112 + j()) * reach, yy + 40 + j(12)
            b.tube([(262 + s * 26, yy), (kx, ky)], (19, 15), lift=0, knob=True)
            b.tube([(kx, ky), (kx + s * j(26), ky + 74 + j())], (14, 12), lift=0, knob=True)
    b.tube([(262, 462), (264, 505), (264, 566)], (44, 46, 26), lift=22)                  # the skull, the horn on its nose and the two behind
    b.tube([(264, 540), (264, 572), (266, 592)], (13, 10, 4), lift=60)
    for s in (-1, 1):
        b.tube([(264 + s * 38, 482), (264 + s * 92, 486), (264 + s * 118, 530)], (15, 12, 4), lift=26)
        b.hole(264 + s * 24, 512, 10, 13)
    b.image(f"ds_kodo_bones_{k}", tone=(226, 214, 188), out="assets/tiles/desolace/decals/", mossy=0.0)


if __name__ == "__main__":
    os.makedirs("assets/tiles/desolace/decals", exist_ok=True)
    for _k in range(3):
        kodo(_k)
