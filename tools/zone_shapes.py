"""
Shapes for the open zones (Kyle, 22 Dec 2026: "Each zone should be memorable! ... Right now a lot of zones are almost similar shape").

The open zones are drawn from analytic fields by tools/ashenvale_engine.py and tools/bake_ashenvale.py. Those only had ovals, roads and
noise to draw with, so every zone came out as a square with specks on it. This adds land of any shape you like:

    S = Shapes(W, H)
    scar = S.stroke([(20, 10), (60, 50), (120, 60)], (6, 14, 8), rough=1.5)     # a line with a width that changes along it
    keep = S.poly([(10, 10), (40, 12), (38, 40)], rough=1)                      # any outline
    both = scar + keep;   left = keep - scar;   shared = keep & scar

A shape is a function of (gx, gy) in tiles: how far inside it you are (positive), or outside (negative). It goes to ZoneSpec:

    rock      stands up, and you go round it            chasm   goes down, dark at the bottom, and you go round it too
    water     lakes and seas of any outline             woods   thick wood, drawn as treetops
    sunk      a low place you CAN walk into: it's lit as one (the way down is wherever `ramps` crosses its edge)

and dress_module() gives the zone module the hooks the baker looks for: relief, light and glow, and ground of its own.
"""
import math

import numpy as np
from scipy import ndimage as ndi

from tools import ashenvale_engine as E

R = 4                                       # cells to a tile
PAD = 24                                    # tiles of margin, so a shape can run off the map


class Shape:
    def __init__(self, S, mask, rough=0.0, seed=1):
        self.S, self.mask, self._sd, self.rough, self.seed = S, mask, None, rough, seed

    def __add__(self, o):
        return Shape(self.S, self.solid() | o.solid())

    def __sub__(self, o):
        return Shape(self.S, self.solid() & ~o.solid())

    def __and__(self, o):
        return Shape(self.S, self.solid() & o.solid())

    def grow(self, t):
        """The same shape, t tiles bigger all round (or smaller, for a minus)."""
        return Shape(self.S, self._field() * 1.0 > -t)

    def solid(self):
        """The mask with its rough edge worked in, so shapes can be added and taken away."""
        if self.rough:
            self.mask, self.rough, self._sd = self._field() > 0, 0.0, None
        return self.mask

    def _field(self):
        if self._sd is None:
            m = self.mask
            sd = (ndi.distance_transform_edt(m) - ndi.distance_transform_edt(~m)).astype(np.float32) / R
            if self.rough:
                sd = sd + self.rough * self.S.noise(self.seed)
            self._sd = ndi.gaussian_filter(sd, 1.2)
        return self._sd

    def __call__(self, gx, gy):
        gx, gy = np.asarray(gx, float), np.asarray(gy, float)
        return ndi.map_coordinates(self._field(), [(gy.ravel() + PAD) * R, (gx.ravel() + PAD) * R], order=1,
                                   mode="nearest").reshape(gx.shape)


class Shapes:
    def __init__(self, W, H, seed=11):
        self.W, self.H, self.seed = W, H, seed
        self.h, self.w = (H + 2 * PAD) * R, (W + 2 * PAD) * R
        self._n = {}

    def noise(self, seed):
        """About -1..1, in lumps of a few tiles and of a dozen."""
        if seed not in self._n:
            rng = np.random.default_rng(self.seed * 1000 + seed)
            out = np.zeros((self.h, self.w), np.float32)
            for tiles, amp in ((9.0, 0.60), (3.6, 0.30), (1.5, 0.14)):
                k = int(tiles * R)
                g = rng.random((self.h // k + 4, self.w // k + 4)).astype(np.float32) * 2 - 1
                yy, xx = np.mgrid[0:self.h, 0:self.w].astype(np.float32) / k
                out += amp * ndi.map_coordinates(g, [yy, xx], order=3, mode="nearest").astype(np.float32)
            self._n[seed] = out * 1.35
        return self._n[seed]

    def _img(self):
        from PIL import Image, ImageDraw
        im = Image.new("L", (self.w, self.h))
        return im, ImageDraw.Draw(im)

    @staticmethod
    def _c(p):
        return ((p[0] + PAD) * R, (p[1] + PAD) * R)

    def poly(self, pts, rough=0.0, smooth=False, seed=1):
        im, d = self._img()
        if smooth:
            from tools.terrain_painter import Painter
            pts = [tuple(p) for p in Painter.spline(list(pts) + [pts[0]])]
        d.polygon([self._c(p) for p in pts], fill=255)
        return Shape(self, np.asarray(im) > 0, rough, seed)

    def ell(self, cx, cy, rx, ry, rot=0.0, rough=0.0, seed=1):
        a = np.linspace(0, 2 * math.pi, 90, endpoint=False)
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        return self.poly([(cx + rx * math.cos(t) * c - ry * math.sin(t) * s, cy + rx * math.cos(t) * s + ry * math.sin(t) * c) for t in a],
                         rough, seed=seed)

    def rect(self, x0, y0, x1, y1, rough=0.0, seed=1):
        return self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], rough, seed=seed)

    def stroke(self, pts, width, rough=0.0, smooth=True, seed=1):
        """A line. width is one number, or one for each point (it changes evenly between them)."""
        from tools.terrain_painter import Painter
        im, d = self._img()
        ws = [width] * len(pts) if isinstance(width, (int, float)) else list(width)
        assert len(ws) == len(pts), "one width to a point"
        line = Painter.spline(pts) if smooth and len(pts) > 2 else np.array(
            [(ax + (bx - ax) * i / 60, ay + (by - ay) * i / 60) for (ax, ay), (bx, by) in zip(pts, pts[1:]) for i in range(61)])
        near = np.array([int(np.argmin(np.hypot(line[:, 0] - x, line[:, 1] - y))) for x, y in pts])
        near = np.maximum.accumulate(near)
        w = np.interp(np.arange(len(line)), near, ws)
        for (x, y), ww in zip(line, w):
            cx, cy = self._c((x, y))
            r = ww / 2 * R
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
        return Shape(self, np.asarray(im) > 0, rough, seed)

    def ring(self, cx, cy, r, width, rough=0.0, seed=1, squash=1.0):
        return self.ell(cx, cy, r + width / 2, (r + width / 2) * squash, 0, rough, seed) - \
            self.ell(cx, cy, r - width / 2, (r - width / 2) * squash, 0, rough, seed + 1)

    def cells(self, seeds):
        """Which seed each cell of the map is nearest, and how far it is from the line between that one and the next (tiles)."""
        from scipy.spatial import cKDTree
        seeds = np.asarray(seeds, float)
        yy, xx = np.mgrid[0:self.h, 0:self.w]
        q = np.stack([xx.ravel() / R - PAD, yy.ravel() / R - PAD], 1)
        d, i = cKDTree(seeds).query(q, k=2)
        gap = np.maximum(np.hypot(*(seeds[i[:, 0]] - seeds[i[:, 1]]).T), 1e-3)
        edge = (d[:, 1] ** 2 - d[:, 0] ** 2) / (2 * gap)
        return i[:, 0].reshape(self.h, self.w), edge.reshape(self.h, self.w).astype(np.float32)

    def cracked(self, seeds, width, wander=1.4, seed=1):
        """The lines between the seeds, the way mud dries or glass breaks: width is one number, or a function of (x, y)."""
        _i, edge = self.cells(seeds)
        yy, xx = np.mgrid[0:self.h, 0:self.w].astype(np.float32)
        w = width(xx / R - PAD, yy / R - PAD) if callable(width) else width
        return Shape(self, edge < w / 2 + (wander * 0.5 * self.noise(seed) if wander else 0))

    def scatter(self, x0, y0, x1, y1, gap, seed=1, jitter=0.36):
        """Points about `gap` apart, never in rows."""
        rng = np.random.default_rng(self.seed * 77 + seed)
        out = []
        for j, y in enumerate(np.arange(y0, y1, gap * 0.87)):
            for x in np.arange(x0 + (gap / 2 if j % 2 else 0), x1, gap):
                out.append((x + rng.uniform(-jitter, jitter) * gap, y + rng.uniform(-jitter, jitter) * gap))
        return out

    def outside(self, land):
        """Everything that isn't this."""
        return Shape(self, ~land.solid())

    def many(self, shapes):
        m = np.zeros((self.h, self.w), bool)
        for s in shapes:
            m |= s.solid()
        return Shape(self, m)


class ZoneSpec(E.Spec):
    """E.Spec with land of any shape. Roads and GAPS still cut through rock and wood, the way they always have; a chasm is only crossed
    where `bridges` (a Shape) says so."""

    def __init__(self, *a, rock=None, chasm=None, water=None, water_deep=2.4, wood=None, bridges=None, **kw):
        super().__init__(*a, **kw)
        self.rock, self.chasm, self.water, self.water_deep, self.wood, self.bridges = rock, chasm, water, water_deep, wood, bridges

    def cliff_raw(self, gx, gy):
        out = super().cliff_raw(gx, gy)
        return np.maximum(out, self.rock(gx, gy)) if self.rock else out

    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        return np.maximum(out, self.wood(gx, gy)) if self.wood else out

    def chasm_field(self, gx, gy):
        c = self.chasm(gx, gy)
        return np.minimum(c, -self.bridges(gx, gy)) if self.bridges else c

    def water_fields(self, gx, gy):
        sh, dp = super().water_fields(gx, gy)
        if self.water:
            w = self.water(gx, gy)
            near = np.zeros(np.shape(w))
            for (fx, fy, fr) in self.fords:
                near = np.maximum(near, np.clip(1 - np.hypot(np.asarray(gx, float) - fx, np.asarray(gy, float) - fy) / fr, 0, 1))
            sh, dp = np.maximum(sh, w), np.maximum(dp, w - self.water_deep - 9.0 * near)
        return sh, dp

    def fields(self, gx, gy):
        f = super().fields(np.asarray(gx, float), np.asarray(gy, float))
        if self.chasm:
            c = self.chasm_field(gx, gy)
            f["cliff"] = np.maximum(f["cliff"], c)
            for k in ("woods", "shallow", "deep"):
                f[k] = np.where(c > -0.4, np.minimum(f[k], -1.0), f[k])
        return f


def _texture(t):
    """The file the baker should read for a texture, made lighter, darker or duller on the way if it was asked for."""
    import tempfile
    from pathlib import Path

    from PIL import Image
    root = Path(__file__).resolve().parent.parent / "assets/tiles"
    if isinstance(t, str):
        return root / t
    path, val, sat = (*t, 1.0)[:3]
    a = np.asarray(Image.open(root / path).convert("RGB"), np.float32)
    lum = a.mean(axis=2, keepdims=True)
    out = Path(tempfile.gettempdir()) / "zone_shapes" / f"{Path(path).stem}_{val}_{sat}.png"
    out.parent.mkdir(exist_ok=True)
    Image.fromarray(np.clip((lum + (a - lum) * sat) * val, 0, 255).astype(np.uint8)).save(out)
    return out


def dress_module(M, spec, *, rock_h=2.2, chasm_d=5.0, sunk=(), ground=(), floor=(), glows=(), dark=0.80, deep_col=(10, 10, 16), haze=None, decals=()):
    """Give a zone module (its globals()) the baker's hooks.

    sunk    [(Shape, how deep)]         low ground, or high ground for a minus: only the light on its edges changes
    a texture is a path under assets/tiles, or (path, how bright[, how much colour]) to lay it darker, lighter or duller than it was drawn
    ground  [(key, texture, Shape, how strong[, feather in tiles])]    ground of the zone's own, laid where the shape is
    floor   [(key, texture, Shape)]     what's at the bottom of a chasm, or on top of rock (slime, lava, ice): it covers the rock
    glows   [(Shape, (r, g, b), reach in tiles, strength)]             light coming off a shape
    decals  [(picture under assets/tiles, x, y, w, h)]     something lying flat on the ground, pressed into it with a shadow: you walk over it
    dark    how black the bottom of a chasm goes; deep_col what colour it goes to; haze (Shape, colour, amount) a mist lying on the land
    """
    from tools.terrain_painter import smoothstep
    pressed = []
    for (path, x0, y0, w, h) in decals:
        from pathlib import Path

        from PIL import Image
        im = Image.open(Path(__file__).resolve().parent.parent / "assets/tiles" / path).convert("RGBA")
        a = np.asarray(im.resize((int(w * 32), int(h * 32)), Image.LANCZOS), np.float32)
        pressed.append((a, ndi.gaussian_filter(a[..., 3], 9) / 255.0, x0, y0, w, h))

    def elevation(gx, gy):
        z = np.zeros(np.shape(gx), np.float32)
        if spec.rock or spec.mesas or spec.ridges or spec.rock_rim:
            rk = np.minimum(E.Spec.cliff_raw(spec, gx, gy) if not spec.rock else spec.cliff_raw(gx, gy), -spec.gap_extent(gx, gy))
            z = z + rock_h * smoothstep(-0.4, 1.6, rk)
        for (sh, d) in sunk:
            z = z - d * smoothstep(-0.8, 1.6, sh(gx, gy))
        if spec.chasm:
            z = z - chasm_d * smoothstep(-0.5, 5.0, spec.chasm_field(gx, gy))
        return z.astype(np.float32)

    M["elevation"] = elevation

    def light(rgb, gx, gy):
        if haze:
            sh, col, amt = haze
            k = (amt * smoothstep(-6.0, 4.0, sh(gx, gy)))[..., None]
            rgb = rgb * (1 - k) + np.array(col, np.float32) * k
        if spec.chasm:
            c = spec.chasm_field(gx, gy)
            k = dark * smoothstep(0.6, 7.0, c)
            for g in floor:                                                      # what's lying down there is seen
                k = k * (1 - 0.85 * smoothstep(-0.6, 0.8, g[2](gx, gy)))
            k = k[..., None]
            rgb = rgb * (1 - k) + np.array(deep_col, np.float32) * k
            lip = smoothstep(-1.3, -0.5, c) * (1 - smoothstep(-0.5, 0.1, c))
            rgb = rgb + (22.0 * lip)[..., None]                                  # the lip catches the light, so the edge reads
        for (a, shadow, x0, y0, w, h) in pressed:
            if not (gx.max() >= x0 - 1 and gx.min() <= x0 + w + 1 and gy.max() >= y0 - 1 and gy.min() <= y0 + h + 1):
                continue
            px, py = (gx - x0) * 32 - 0.5, (gy - y0) * 32 - 0.5
            sm = ndi.map_coordinates(shadow, [py - 9, px - 9], order=1, mode="constant")[..., None]
            rgb = rgb * (1 - 0.62 * sm)
            al = ndi.map_coordinates(a[..., 3], [py, px], order=1, mode="constant")[..., None] / 255.0
            pic = np.stack([ndi.map_coordinates(a[..., c], [py, px], order=1, mode="nearest") for c in range(3)], -1)
            rgb = rgb * (1 - al) + pic * al
        for (sh, col, reach, amt) in glows:
            s = sh(gx, gy)
            k = np.where(s > 0, 1.0, np.clip(1 + s / reach, 0, 1) ** 2.0)[..., None] * amt
            c = np.array(col, np.float32)
            rgb = rgb + (255 - rgb) * (c / 255.0) * k * 0.75 + rgb * k * 0.12
        return np.clip(rgb, 0, 255)

    M["LIGHT"] = light
    if ground or floor:
        M["EXTRA_MATERIALS"] = dict(M.get("EXTRA_MATERIALS") or {}, **{
            g[0]: ("zs_" + g[0], (_texture(g[1]), 0.5, None, None)) for g in [*ground, *floor]})

        def extra_scores(P, S):
            out = {}
            n = P.noise(3.0, "zs_edge", octaves=3)
            f = spec.fields(P.gx, P.gy)
            clear = 1 - np.maximum.reduce([smoothstep(-0.2, 0.3, f[k]) for k in ("cliff", "woods", "shallow")])
            for g in ground:
                key, _t, sh, amt = g[:4]
                feather = g[4] if len(g) > 4 else 2.0
                s = sh(P.gx, P.gy) + (n - 0.5) * feather
                out[key] = (0.02 + amt * smoothstep(-feather * 0.5, feather * 0.5, s) * clear - 14.0 * (1 - clear)
                            - 1.2 * amt * np.clip(S["road"] - 0.1, 0, 1)).astype(np.float32)
            for (key, _t, sh) in floor:
                s = sh(P.gx, P.gy) + (n - 0.5) * 1.2
                out[key] = np.where(s > -1.5, -4.0 + 130.0 * smoothstep(-0.7, 0.7, s), -14.0).astype(np.float32)
            return out

        M["extra_scores"] = extra_scores
