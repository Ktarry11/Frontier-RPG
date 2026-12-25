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
from collections import OrderedDict
from functools import lru_cache

import numpy as np
from scipy import ndimage as ndi

from tools import ashenvale_engine as E

R = 4                                       # cells to a tile
PAD = 24                                    # tiles of margin, so a shape can run off the map

#: The game builds every zone in one go, so what a shape has worked out is only kept while there's room for it (the ones used
#: longest ago go first) and it's worked out again if it's wanted. The shape itself is kept as bits.
KEEP_BYTES = 260 * 1024 * 1024
_KEPT = OrderedDict()


def _keep(key, make):
    if key in _KEPT:
        _KEPT.move_to_end(key)
        return _KEPT[key]
    a = _KEPT[key] = make()
    _keep.size += a.nbytes
    while _keep.size > KEEP_BYTES and len(_KEPT) > 1:
        _keep.size -= _KEPT.popitem(last=False)[1].nbytes
    return a


_keep.size = 0
_keep.serial = 0


class Shape:
    """Nothing's worked out until somebody asks: the game only ever asks about the land you can bump into, never the paint."""

    def __init__(self, S, mask, rough=0.0, seed=1):
        _keep.serial += 1
        self.S, self.rough, self.seed, self.key, self._how, self._bits, self._hard, self.set = S, rough, seed, _keep.serial, None, None, None, False
        if callable(mask):
            self._how = mask
        else:
            self.mask = mask

    @property
    def mask(self):
        if self._bits is None:
            self.mask = self._how()
            self._how = None
        return np.unpackbits(self._bits, count=self._dim[0] * self._dim[1]).reshape(self._dim).astype(bool)

    @mask.setter
    def mask(self, m):
        m = np.asarray(m, bool)
        self._dim, self._bits = m.shape, np.packbits(m)

    def __add__(self, o):
        return self._with(o, lambda a, b: a | b)

    def __sub__(self, o):
        return self._with(o, lambda a, b: a & ~b)

    def __and__(self, o):
        return self._with(o, lambda a, b: a & b)

    def _with(self, o, how):
        self.set = o.set = True
        return Shape(self.S, lambda: how(self.solid(), o.solid()))

    def grow(self, t):
        """The same shape, t tiles bigger all round (or smaller, for a minus)."""
        was = self.set
        return Shape(self.S, lambda: self._field(was) > -t)

    def solid(self):
        """The mask with its rough edge worked in, so shapes can be added and taken away."""
        m = self.mask
        if not self.rough:
            return m
        if self._hard is None:
            # only the part of the map it's in: the edge can't wander further than the roughness lets it
            ys, xs = np.flatnonzero(m.any(axis=1)), np.flatnonzero(m.any(axis=0))
            if len(ys):
                g = int((2.2 * self.rough + 2.5) * R)
                y0, y1, x0, x1 = max(0, ys[0] - g), ys[-1] + g + 1, max(0, xs[0] - g), xs[-1] + g + 1
                part = self._work_out(m[y0:y1, x0:x1], self.S._noise(self.seed, y0, y1, x0, x1)) > 0
                m = np.zeros_like(m)
                m[y0:y1, x0:x1] = part
            self._hard = np.packbits(m)
        return np.unpackbits(self._hard, count=m.size).reshape(m.shape).astype(bool)

    def _field(self, was_set=None):
        """How far inside it every cell is. Once a shape's been added to another its edge is set, and it's measured from that."""
        if (self.set if was_set is None else was_set) or not self.rough:
            return _keep((self.key, 1), lambda: self._work_out(self.solid(), None))
        return _keep((self.key, 0), lambda: self._work_out(self.mask, self.S.noise(self.seed)))

    def _work_out(self, m, n):
        sd = (ndi.distance_transform_edt(m) - ndi.distance_transform_edt(~m)).astype(np.float32) / R
        if n is not None:
            sd = sd + self.rough * n
        return ndi.gaussian_filter(sd, 1.2).astype(np.float32)

    def __call__(self, gx, gy):
        gx, gy = np.asarray(gx, float), np.asarray(gy, float)
        if gx.ndim == 2:
            from tools.terrain_painter import between
            return between(self._field(), (gy + PAD) * R, (gx + PAD) * R)
        return ndi.map_coordinates(self._field(), [(gy.ravel() + PAD) * R, (gx.ravel() + PAD) * R], order=1,
                                   mode="nearest").reshape(gx.shape)


@lru_cache(maxsize=24)
def _between(n, size, k):
    """The smooth curve through n values k cells apart, as a matrix: one row for each of `size` cells."""
    at, j = np.meshgrid(np.arange(size, dtype=np.float64) / k, np.arange(n, dtype=np.float64), indexing="ij")
    return ndi.map_coordinates(np.eye(n), [at, j], order=3, mode="nearest").astype(np.float32)


class Shapes:
    def __init__(self, W, H, seed=11):
        self.W, self.H, self.seed = W, H, seed
        self.h, self.w = (H + 2 * PAD) * R, (W + 2 * PAD) * R

    def noise(self, seed):
        """About -1..1, in lumps of a few tiles and of a dozen."""
        return _keep(("noise", self.W, self.H, self.seed, seed), lambda: self._noise(seed))

    def _noise(self, seed, y0=0, y1=None, x0=0, x1=None):
        """The whole map's, or just the piece of it from row y0 to y1 and column x0 to x1 (the same numbers, in a fraction of the time)."""
        rng = np.random.default_rng(self.seed * 1000 + seed)
        out = 0.0
        for tiles, amp in ((9.0, 0.60), (3.6, 0.30), (1.5, 0.14)):
            k = int(tiles * R)
            g = rng.random((self.h // k + 4, self.w // k + 4)).astype(np.float32) * 2 - 1
            out = out + amp * (_between(g.shape[0], self.h, k)[y0:y1] @ g @ _between(g.shape[1], self.w, k)[x0:x1].T)
        return (out * np.float32(1.35)).astype(np.float32)

    def _img(self):
        from PIL import Image, ImageDraw
        im = Image.new("L", (self.w, self.h))
        return im, ImageDraw.Draw(im)

    @staticmethod
    def _c(p):
        return ((p[0] + PAD) * R, (p[1] + PAD) * R)

    def poly(self, pts, rough=0.0, smooth=False, seed=1):
        pts = [tuple(p) for p in pts]

        def draw():
            im, d = self._img()
            line = pts
            if smooth:
                from tools.terrain_painter import Painter
                line = [tuple(p) for p in Painter.spline(pts + [pts[0]])]
            d.polygon([self._c(p) for p in line], fill=255)
            return np.asarray(im) > 0

        return Shape(self, draw, rough, seed)

    def ell(self, cx, cy, rx, ry, rot=0.0, rough=0.0, seed=1):
        a = np.linspace(0, 2 * math.pi, 90, endpoint=False)
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        return self.poly([(cx + rx * math.cos(t) * c - ry * math.sin(t) * s, cy + rx * math.cos(t) * s + ry * math.sin(t) * c) for t in a],
                         rough, seed=seed)

    def rect(self, x0, y0, x1, y1, rough=0.0, seed=1):
        return self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], rough, seed=seed)

    def stroke(self, pts, width, rough=0.0, smooth=True, seed=1):
        """A line. width is one number, or one for each point (it changes evenly between them)."""
        ws = [width] * len(pts) if isinstance(width, (int, float)) else list(width)
        assert len(ws) == len(pts), "one width to a point"
        return Shape(self, lambda: self._line(list(pts), ws, smooth), rough, seed)

    def _line(self, pts, ws, smooth):
        from tools.terrain_painter import Painter
        im, d = self._img()
        line = Painter.spline(pts) if smooth and len(pts) > 2 else np.array(
            [(ax + (bx - ax) * i / n, ay + (by - ay) * i / n) for (ax, ay), (bx, by) in zip(pts, pts[1:])
             for n in [int(max(60, 5 * math.hypot(bx - ax, by - ay)))] for i in range(n + 1)])
        near = np.array([int(np.argmin(np.hypot(line[:, 0] - x, line[:, 1] - y))) for x, y in pts])
        near = np.maximum.accumulate(near)
        w = np.interp(np.arange(len(line)), near, ws)
        for (x, y), ww in zip(line, w):
            cx, cy = self._c((x, y))
            r = ww / 2 * R
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
        return np.asarray(im) > 0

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
        def draw():
            _i, edge = self.cells(seeds)
            yy, xx = np.mgrid[0:self.h, 0:self.w].astype(np.float32)
            w = width(xx / R - PAD, yy / R - PAD) if callable(width) else width
            return edge < w / 2 + (wander * 0.5 * self.noise(seed) if wander else 0)

        return Shape(self, draw)

    def scatter(self, x0, y0, x1, y1, gap, seed=1, jitter=0.36):
        """Points about `gap` apart, never in rows."""
        rng = np.random.default_rng(self.seed * 77 + seed)
        out = []
        for j, y in enumerate(np.arange(y0, y1, gap * 0.87)):
            for x in np.arange(x0 + (gap / 2 if j % 2 else 0), x1, gap):
                out.append((x + rng.uniform(-jitter, jitter) * gap, y + rng.uniform(-jitter, jitter) * gap))
        return out

    def boats(self, x0, y0, x1, y1, gap, angle, seed=1, size=(10, 22), clear=None, thick=0.27):
        """Rock the wind's been at for ten thousand years: long low hulls, blunt end to the wind, every one of them pointing the same way.
        clear(x, y) says where there mustn't be one."""
        rng = np.random.default_rng(self.seed * 31 + seed)
        a, out = math.radians(angle), []
        for (x, y) in self.scatter(x0, y0, x1, y1, gap, seed=seed, jitter=0.30):
            ln = rng.uniform(*size)
            if clear and clear(x, y, ln):
                continue
            w, b = ln * thick * rng.uniform(0.8, 1.2), a + rng.uniform(-0.05, 0.05)
            hull = [(-0.50, 0.0), (-0.44, 0.62), (-0.26, 0.98), (0.0, 0.92), (0.26, 0.55), (0.50, 0.0), (0.26, -0.5), (0.0, -0.86), (-0.26, -0.94), (-0.44, -0.6)]
            out.append(self.poly([(x + u * ln * math.cos(b) - v * w * math.sin(b), y + u * ln * math.sin(b) + v * w * math.cos(b)) for u, v in hull],
                                 0.35, smooth=True, seed=seed + len(out) % 7))
        return self.many(out)

    def outside(self, land):
        """Everything that isn't this."""
        land.set = True
        return Shape(self, lambda: ~land.solid())

    def many(self, shapes):
        shapes = list(shapes)
        for s in shapes:
            s.set = True

        def draw():
            m = np.zeros((self.h, self.w), bool)
            for s in shapes:
                m |= s.solid()
            return m

        return Shape(self, draw)


class ZoneSpec(E.Spec):
    """E.Spec with land of any shape. Roads and GAPS still cut through rock and wood, the way they always have; a chasm is only crossed
    where `bridges` (a Shape) says so."""

    def __init__(self, *a, rock=None, chasm=None, water=None, water_deep=2.4, wood=None, bridges=None, clear=None, **kw):
        super().__init__(*a, **kw)
        self.rock, self.chasm, self.water, self.water_deep, self.wood, self.bridges = rock, chasm, water, water_deep, wood, bridges
        self.clear = clear                                      # no woods in here, whatever the thicket noise says

    def cliff_raw(self, gx, gy):
        out = super().cliff_raw(gx, gy)
        return np.maximum(out, self.rock(gx, gy)) if self.rock else out

    def woods_raw(self, gx, gy):
        out = super().woods_raw(gx, gy)
        out = np.maximum(out, self.wood(gx, gy)) if self.wood else out
        return np.minimum(out, -self.clear(gx, gy)) if self.clear else out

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
    path, val, sat, tint = (*t, *(1.0, 1.0, None)[len(t) - 1:])
    a = np.asarray(Image.open(root / path).convert("RGB"), np.float32)
    lum = a.mean(axis=2, keepdims=True)
    out = Path(tempfile.gettempdir()) / "zone_shapes" / f"{Path(path).stem}_{val}_{sat}_{'-'.join(map(str, tint or ()))}.png"
    out.parent.mkdir(exist_ok=True)
    Image.fromarray(np.clip((lum + (a - lum) * sat) * val * np.array(tint or (1, 1, 1), np.float32), 0, 255).astype(np.uint8)).save(out)
    return out


class _Texture:
    """A texture's file, made when the baker opens it and not before (the game never does)."""

    def __init__(self, t):
        self._t, self._p = t, None

    def __fspath__(self):
        if self._p is None:
            self._p = _texture(self._t)
        return str(self._p)

    def __getattr__(self, name):
        from pathlib import Path
        return getattr(Path(self.__fspath__()), name)


def dress_module(M, spec, *, rock_h=2.2, chasm_d=5.0, sunk=(), ground=(), floor=(), glows=(), dark=0.80, deep_col=(10, 10, 16), haze=None, decals=(), shades=()):
    """Give a zone module (its globals()) the baker's hooks.

    sunk    [(Shape, how deep)]         low ground, or high ground for a minus: only the light on its edges changes
    a texture is a path under assets/tiles, or (path, how bright[, how much colour[, (r, g, b) to tint it]]) to lay it darker, lighter or duller than it was drawn
    ground  [(key, texture, Shape, how strong[, feather in tiles[, True to go over the roads as well]])]    ground of the zone's own
    floor   [(key, texture, Shape)]     what's at the bottom of a chasm, or on top of rock (slime, lava, ice): it covers the rock
    glows   [(Shape, (r, g, b), reach in tiles, strength)]             light coming off a shape
    shades  [(Shape, (r, g, b), feather in tiles)]                    a shadow lying on everything: each color's multiplied by this much inside it
    decals  [(picture under assets/tiles, x, y, w, h[, how much shadow])]     something lying flat on the ground, pressed into it with a shadow: you walk over it
    dark    how black the bottom of a chasm goes; deep_col what colour it goes to; haze (Shape, colour, amount) a mist lying on the land
    """
    from tools.terrain_painter import smoothstep
    pressed = []

    def press(path, x0, y0, w, h, *shade):                  # only the baker ever needs the picture
        from pathlib import Path

        from PIL import Image
        im = Image.open(Path(__file__).resolve().parent.parent / "assets/tiles" / path).convert("RGBA")
        a = np.asarray(im.resize((int(w * 32), int(h * 32)), Image.LANCZOS), np.float32)
        pressed.append((a, ndi.gaussian_filter(a[..., 3], 9) / 255.0 * (shade[0] if shade else 1.0), x0, y0, w, h))   # shade= how much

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

    def at(sh, gx, gy):
        """How far inside a shape every pixel is, worked out at eight to a tile and drawn smooth between."""
        from tools.terrain_painter import between
        if gx.ndim != 2 or gx.shape[0] < 16 or gx.shape[1] < 16 or not np.array_equal(gx[0], gx[-1]):
            return sh(gx, gy)
        st = 1 / 8
        x0, y0 = float(gx[0, 0]) - st, float(gy[0, 0]) - st
        xs, ys = np.meshgrid(x0 + st * np.arange(int((gx[0, -1] - x0) / st) + 3), y0 + st * np.arange(int((gy[-1, 0] - y0) / st) + 3))
        return between(np.asarray(sh(xs, ys), np.float32), (gy - y0) / st, (gx - x0) / st).astype(np.float32)

    def light(rgb, gx, gy):
        if len(pressed) < len(decals):
            for d in decals:
                press(*d)
        if haze:
            sh, col, amt = haze
            k = (amt * smoothstep(-6.0, 4.0, at(sh, gx, gy)))[..., None]
            rgb = rgb * (1 - k) + np.array(col, np.float32) * k
        if spec.chasm:
            c = at(spec.chasm_field, gx, gy)
            k = dark * smoothstep(0.6, 7.0, c)
            for g in floor:                                                      # what's lying down there is seen
                k = k * (1 - 0.85 * smoothstep(-0.6, 0.8, at(g[2], gx, gy)))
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
        for (sh, mul, fe) in shades:
            k = smoothstep(-fe, fe * 0.4, at(sh, gx, gy))[..., None]
            rgb = rgb * (1 - k + np.array(mul, np.float32) * k)
        for (sh, col, reach, amt) in glows:
            s = at(sh, gx, gy)
            k = np.where(s > 0, 1.0, np.clip(1 + s / reach, 0, 1) ** 2.0)[..., None] * amt
            c = np.array(col, np.float32)
            rgb = rgb + (255 - rgb) * (c / 255.0) * k * 0.75 + rgb * k * 0.12
        return np.clip(rgb, 0, 255)

    M["LIGHT"] = light
    before = M.get("extra_scores")                          # a zone's own ground, from before: this goes over it
    if ground or floor:
        M["EXTRA_MATERIALS"] = dict(M.get("EXTRA_MATERIALS") or {}, **{
            g[0]: ("zs_" + g[0], (_Texture(g[1]), 0.5, None, None)) for g in [*ground, *floor]})

        def extra_scores(P, S):
            out = dict(before(P, S)) if before else {}
            n = P.noise(3.0, "zs_edge", octaves=3)
            f = spec.fields(P.gx, P.gy)
            clear = 1 - np.maximum.reduce([smoothstep(-0.2, 0.3, f[k]) for k in ("cliff", "woods", "shallow")])
            for g in ground:
                key, _t, sh, amt = g[:4]
                feather = g[4] if len(g) > 4 else 2.0
                s = sh(P.gx, P.gy) + (n - 0.5) * feather
                out[key] = (0.02 + amt * smoothstep(-feather * 0.5, feather * 0.5, s) * clear - 14.0 * (1 - clear)
                            - (0.0 if len(g) > 5 and g[5] else 1.2) * amt * np.clip(S["road"] - 0.1, 0, 1)).astype(np.float32)
            for (key, _t, sh) in floor:
                s = sh(P.gx, P.gy) + (n - 0.5) * 1.2
                out[key] = np.where(s > -1.5, -4.0 + 130.0 * smoothstep(-0.7, 0.7, s), -14.0).astype(np.float32)
            return out

        M["extra_scores"] = extra_scores


def thin(L, shape, keep=0.0, seed=5, tall=0):
    """Keep the scatter off a shape (a glade, a clear-cut, a frozen lake), or let a little of it through. Call it after E.build_free_mask.
    tall: how high the zone's trees are drawn, so one rooted just below the shape doesn't stand in front of it."""
    h, w = L.free_mask.shape
    yy, xx = np.mgrid[0:h, 0:w]
    off = shape(xx + 0.5, yy + 0.5) > 0
    for k in range(3, tall + 1, 3):
        off |= shape(xx + 0.5, yy + 0.5 - k) > 0
    if keep:
        off &= np.random.default_rng(seed).random((h, w)) > keep
    L.free_mask &= ~off


def hook_baker(M, P, scores, materials, mat_dir, post):
    """For a baker that isn't tools/bake_ashenvale.py: put a zone's own ground, relief and light (dress_module's hooks) through it.
    Hands back the materials and the finishing pass to bake with; the scores are added to in place. A zone without the hooks comes
    back as it was."""
    from pathlib import Path

    from tools import bake_ashenvale as A
    extra = getattr(M, "EXTRA_MATERIALS", None)
    if extra:
        materials = dict(materials)
        for key, (stem, entry) in extra.items():
            A.synth(stem, sheet={stem: entry}).save(Path(mat_dir) / f"{stem}.png")
            materials[key] = (stem, None, 1.0)
        scores.update(M.extra_scores(P, scores))
    P.relief = A._relief(M, P.gx, P.gy) if getattr(M, "elevation", None) else None
    light = getattr(M, "LIGHT", None)

    def finish(rgb, X, Y, P_):
        rgb = post(rgb, X, Y, P_)
        if P_.relief is not None:
            rgb = A._light_relief(rgb, X, Y, P_)
        return light(rgb, X / A.TILE_PX, Y / A.TILE_PX) if light else rgb

    return materials, finish


class KitSpec:
    """What dress_module needs to know about a zone built on tools/tirisfal_kit.py (Silverpine, Hillsbrad, Arathi, Tirisfal)."""

    chasm = mesas = ridges = rock_rim = None
    rock = True

    def __init__(self, fields):
        self._f = fields

    def fields(self, gx, gy):
        f = dict(self._f(gx, gy))
        f.setdefault("woods", np.full(np.shape(f["cliff"]), -9.0))
        return f

    def cliff_raw(self, gx, gy):
        return self._f(gx, gy)["cliff"]

    def gap_extent(self, gx, gy):
        return np.full(np.shape(gx), -99.0)


def kit_zone(M, *, rock=None, cut=None, water=None, water_deep=2.4, dry=None, **dress):
    """Put land of any shape into a zone built on tools/tirisfal_kit.py. Call it after the module's fields() and tile_kind().

    rock, water   Shapes added to what's there. The roads always cut through both.
    cut, dry      where there's to be no rock, and no water, whatever the old plan says
    the rest      goes to dress_module
    """
    base, road = M["fields"], M["road_dist"]

    def fields(gx, gy):
        f = dict(base(gx, gy))
        if not (rock or water or cut or dry):
            return f
        r = np.asarray(road(gx, gy))
        c, sh, dp = f["cliff"], f["shallow"], f["deep"]
        if cut:
            c = np.minimum(c, -cut(gx, gy))
        if dry:
            d = dry(gx, gy)
            sh, dp = np.minimum(sh, -d), np.minimum(dp, -d)
        if water:
            w = np.minimum(water(gx, gy), -(r + 0.5))
            sh, dp = np.maximum(sh, w), np.maximum(dp, w - water_deep)
            c = np.where(w > -0.6, np.minimum(c, -0.5), c)
        if rock:
            k = np.minimum(rock(gx, gy), -(r + 0.6))
            c = np.maximum(c, k)
            sh, dp = np.where(k > -0.3, np.minimum(sh, -0.5), sh), np.where(k > -0.3, np.minimum(dp, -0.5), dp)
        f.update(cliff=c, shallow=sh, deep=dp)
        return f

    M["fields"] = fields
    spec = M["SPEC"] = KitSpec(fields)
    dress_module(M, spec, **dress)
    return spec


def tex_dir(M, base):
    """The folder a baker should read its textures from: the baker's own, or a copy of it with the zone's extras put in."""
    if not getattr(M, "EXTRA_MATERIALS", None):
        return base
    import tempfile
    from pathlib import Path
    tmp = Path(tempfile.mkdtemp(prefix="zs_mat_"))
    for f in Path(base).iterdir():
        if f.is_file():
            (tmp / f.name).symlink_to(f.resolve())
    return tmp


def carve(zone, land, base):
    """Open every tile of a rock-filled map whose middle is on the land (for the few towns built straight onto a Tilemap)."""
    ys, xs = np.mgrid[0:zone.height, 0:zone.width]
    on = land(xs + 0.5, ys + 0.5) > 0
    for y, x in zip(*np.nonzero(on)):
        if 0 < x < zone.width - 1 and 0 < y < zone.height - 1:
            zone.collision_layer[int(y)][int(x)] = None
            zone.set_tile(int(x), int(y), base, "base")
