#!/usr/bin/env python3
"""The snakes, ladders and the rest between the arms of the constellation, made of starlight (Kyle, 27 Dec 2026: "dont make the animals or links too cartoony").

    python3 tools/build_crossings_art.py            writes assets/ui/crossings/*.png

Each is painted as a lot of thin threads of light, smoke along them and stars in it, the way the class figures in the same sky look, and never as an outline that's filled in.
Lengthways it's 2,800 of the sky's units foot to top, whatever it's drawn at (ui/screens/constellation_screen._bridge turns it and stretches it to fit).
"""
import math
from pathlib import Path

import cv2
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "assets" / "ui" / "crossings"
PAD, L, H, S = 200, 2800, 1100, 0.5                             # sky units, and pictures at half of them
W_, H_ = int((L + 2 * PAD) * S), int(H * S)
rng = np.random.default_rng(27)


def noise(w, h, cell, octaves=5):
    out, amp, tot = np.zeros((h, w), np.float32), 1.0, 0.0
    for _ in range(octaves):
        g = rng.random((max(2, int(h / cell) + 2), max(2, int(w / cell) + 2))).astype(np.float32)
        out += amp * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
        tot, amp, cell = tot + amp, amp * 0.55, max(2, cell / 2)
    return np.clip(out / tot, 0, 1)


class Light:
    """Light laid on a dark sheet: threads, smoke and stars, each with a color of its own."""

    def __init__(self):
        self.rgb = np.zeros((H_, W_, 3), np.float32)

    def px(self, pts):
        p = np.asarray(pts, np.float32)
        return np.stack([(p[:, 0] + PAD) * S, (p[:, 1] + H / 2) * S], 1)

    def thread(self, pts, color, power=1.0, width=1, broken=0.0):
        """One hair of light, brighter in some places than others."""
        q = np.round(self.px(pts) * 16).astype(np.int32)
        mask = np.zeros((H_, W_), np.uint8)
        if not broken:
            cv2.polylines(mask, [q.reshape(-1, 1, 2)], False, 255, width, cv2.LINE_AA, 4)
            self.rgb += mask[..., None] / 255.0 * np.array(color, np.float32) * power
            return
        n, k = len(q), 0
        while k < n - 1:                                       # it comes and goes
            run = int(rng.integers(6, 26))
            if rng.random() > broken:
                cv2.polylines(mask, [q[k:k + run + 1].reshape(-1, 1, 2)], False, int(rng.integers(90, 255)), width, cv2.LINE_AA, 4)
            k += run
        self.rgb += mask[..., None] / 255.0 * np.array(color, np.float32) * power

    def smoke(self, mask, color, power, cell=60):
        n = noise(W_, H_, cell)
        self.rgb += (mask * np.clip((n - 0.28) * 1.9, 0, 1))[..., None] * np.array(color, np.float32) * power

    def star(self, p, color, r=1.0, power=1.0):
        (x, y), = self.px([p])
        R = int(r * 7) + 2
        x0, y0 = int(x) - R, int(y) - R
        if x0 < 0 or y0 < 0 or x0 + 2 * R + 1 > W_ or y0 + 2 * R + 1 > H_:
            return
        yy, xx = np.mgrid[y0:y0 + 2 * R + 1, x0:x0 + 2 * R + 1]
        d = np.hypot(xx - x, yy - y)
        self.rgb[y0:y0 + 2 * R + 1, x0:x0 + 2 * R + 1] += (np.exp(-(d / r) ** 2) + 0.22 * np.exp(-d / (r * 2)))[..., None] * np.array(color, np.float32) * power

    def save(self, name):
        glow = cv2.GaussianBlur(self.rgb, (0, 0), 3) * 0.55 + cv2.resize(cv2.GaussianBlur(cv2.resize(self.rgb, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), 4.5), (W_, H_)) * 0.6
        rgb = 1 - np.exp(-(self.rgb + glow) * 1.15)
        grey = rgb.mean(2, keepdims=True)
        rgb = grey * np.array([.92, .96, 1.1], np.float32) * 0.34 + rgb * 0.66        # moonlit, like everything else up there
        rgb = np.clip(rgb, 0, 1)
        a = rgb.max(2)
        col = rgb / np.maximum(a, 1e-4)[..., None]
        out = np.dstack([col[..., ::-1] * 255, np.clip(a * 1.02 - 0.02, 0, 1) * 255]).astype(np.uint8)
        OUT.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(OUT / f"{name}.png"), out, [cv2.IMWRITE_PNG_COMPRESSION, 9])
        dark = np.array([34, 14, 10], np.float32)
        return (out[..., :3] * (out[..., 3:] / 255.0) + dark * (1 - out[..., 3:] / 255.0)).astype(np.uint8)


def frame(pts):
    """The way along a line at each of its points, and the way across it."""
    d = np.gradient(pts, axis=0)
    d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]
    return d, np.stack([-d[:, 1], d[:, 0]], 1)


def even(pts, n):
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])
    t = np.linspace(0, s[-1], n)
    return np.stack([np.interp(t, s, pts[:, 0]), np.interp(t, s, pts[:, 1])], 1), s[-1]


def body_mask(pts, w):
    """How far across the body each place is: 1 down the middle and 0 at the edge, and how far along."""
    m = np.zeros((H_, W_), np.float32)
    q = np.stack([(pts[:, 0] + PAD) * S, (pts[:, 1] + H / 2) * S], 1)
    for (x, y), r in zip(q, w * S):
        R = int(r) + 2
        x0, y0, x1, y1 = max(0, int(x) - R), max(0, int(y) - R), min(W_, int(x) + R + 1), min(H_, int(y) + R + 1)
        if x1 <= x0 or y1 <= y0:
            continue
        yy, xx = np.mgrid[y0:y1, x0:x1]
        m[y0:y1, x0:x1] = np.maximum(m[y0:y1, x0:x1], np.clip(1 - np.hypot(xx - x, yy - y) / max(r, 0.6), 0, 1))
    return m


def snake(name, path, wide, tint, head_len, bands=None, fins=None, horns=False):
    G = Light()
    N = 1400
    pts, long = even(path, N)
    t = np.linspace(0, 1, N)
    neck = np.where(t > 0.945, 0.74 + 0.0 * t, 1.0)
    neck = np.convolve(np.pad(neck, 30, mode="edge"), np.ones(61) / 61, "valid")
    w = wide * np.clip(t * 2.3, 0, 1) ** 0.72 * (0.86 + 0.14 * np.sin(np.pi * t)) * neck + 1.5
    d, a = frame(pts)
    tint = np.array(tint, np.float32)
    pale = tint * 0.45 + np.array([.55, .57, .62], np.float32)

    def along(off, k0=0, k1=N):
        return pts[k0:k1] + a[k0:k1] * (off if np.ndim(off) == 0 else off[k0:k1])[..., None] * w[k0:k1, None] if np.ndim(off) else pts[k0:k1] + a[k0:k1] * off * w[k0:k1, None]
    m = body_mask(pts, w)
    G.smoke(np.clip(m * 2.2, 0, 1) * (0.35 + 0.65 * (1 - m)), tint, 0.34, 70)
    G.smoke(np.clip(m * 3, 0, 1), pale, 0.10, 26)
    # its two sides: a few threads each, that wander a little
    for side in (-1, 1):
        for k in range(5):
            wob = 1 + 0.05 * k * np.sin(t * math.tau * (5 + 3 * k) + k) - 0.055 * k
            G.thread(along(side * wob), pale, 0.85 if k == 0 else 0.34, 1, 0 if k == 0 else 0.35)
    for off in np.linspace(-0.72, 0.72, 7):                    # and threads down it, lit from one side
        G.thread(along(off + 0.05 * np.sin(t * 40 + off * 9)), tint, 0.10 + 0.16 * (off < 0), 1, 0.45)
    # scales: two sets of threads that cross it slantwise
    step = max(7, int(wide * 0.36 / (long / N)))
    for k in range(int(N * 0.05), int(N * 0.95), step):
        for way in (-1, 1):
            u = np.linspace(-0.93, 0.93, 12)
            idx = np.clip(k + (way * u * wide * 1.0 / (long / N)).astype(int), 0, N - 1)
            bow = pts[idx] + a[idx] * (u * w[idx])[:, None]
            lit = 0.13 + 0.10 * math.sin(k * 0.021)
            G.thread(bow, tint, max(0.05, lit))
    if bands is not None:                                      # rings of a different light, not paint
        ring, other = bands
        n = int(long / (wide * 5.2))
        for j in range(1, n):
            mid = j / n
            k0, k1 = int((mid - 0.13 / n) * N), int((mid + 0.13 / n) * N)
            if k0 < 0.08 * N or k1 > 0.93 * N:
                continue
            q = body_mask(pts[k0:k1], w[k0:k1] * 0.96)
            G.rgb *= (1 - 0.82 * np.clip(q * 5, 0, 1))[..., None]
            G.smoke(np.clip(q * 2.4, 0, 1), np.array(other, np.float32), 0.30, 30)
            for k in (k0, k0 + 3, k1, k1 - 3):
                u = np.linspace(-0.97, 0.97, 14)
                G.thread(pts[k] + a[k] * (u * w[k])[:, None] + d[k] * ((1 - u ** 2) * wide * 0.16)[:, None], np.array(ring, np.float32), 0.6)
    if fins:                                                   # a crest of long hairs that stream back
        for k in range(int(N * 0.16), int(N * 0.93), 5):
            tall = w[k] * fins * (0.72 + 0.28 * math.sin(k * 0.115)) * (0.8 + 0.4 * rng.random())
            u = np.linspace(0, 1, 9)
            G.thread(pts[k] - a[k] * (w[k] * 0.96 + u * tall)[:, None] - d[k] * (u ** 1.7 * tall * 1.15)[:, None], pale, 0.20, 1, 0.12)
    # the head: long and flat, seen from above
    e, f, base = d[-30:].mean(0), a[-30:].mean(0), pts[-1]
    u = np.linspace(0, 1, 60)
    side = wide * (0.72 + 0.62 * np.sin(np.clip(u * 1.55, 0, 1) * np.pi * 0.62 + 0.2) - 0.2) * np.sqrt(np.clip(1 - u ** 3.2, 0, 1))
    shape = [base + e * (u * head_len)[:, None] + f * (s * side)[:, None] for s in (-1, 1)]
    hm = np.zeros((H_, W_), np.uint8)
    cv2.fillPoly(hm, [np.round(G.px(np.concatenate([shape[0], shape[1][::-1]]))).astype(np.int32)], 255)
    hm = cv2.GaussianBlur(hm.astype(np.float32) / 255, (0, 0), 2)
    G.rgb *= (1 - 0.6 * hm)[..., None]
    G.smoke(hm, tint, 0.42, 34)
    for k in range(4):
        for s, sh in zip((-1, 1), shape):
            G.thread(sh * (1 - 0.0) - f * s * k * wide * 0.09, pale, 0.9 if k == 0 else 0.3, 1, 0 if k == 0 else 0.3)
    for s in (-1, 1):
        G.thread([base + e * head_len * 0.30 + f * s * wide * 0.62, base + e * head_len * 0.62 + f * s * wide * 0.40, base + e * head_len * 0.92 + f * s * wide * 0.14], pale, 0.4)
        G.star(base + e * head_len * 0.52 + f * s * wide * 0.50, (1, .95, .8), 1.7, 1.3)
    if horns:
        for s in (-1, 1):
            for j in range(4):                                 # horns that sweep back, and a mane under them
                v = np.linspace(0, 1, 24)
                G.thread(base + e * (head_len * 0.25 - v ** 1.25 * wide * (3.3 - j * 0.12))[:, None] + f * (s * wide * (0.75 + 0.95 * np.sin(v * 1.9) + 0.06 * j))[:, None], pale, 0.75 - j * 0.13)
            for j in range(16):
                v = np.linspace(0, 1, 16)
                r1, r2 = rng.random(2)
                G.thread(base + e * (head_len * (0.2 - 0.3 * r1) - v * wide * (1.4 + 1.6 * r2))[:, None] + f * (s * wide * (0.9 + v * (0.5 + 0.9 * r1) + 0.10 * np.sin(v * 7 + r2 * 6)))[:, None], tint, 0.26, 1, 0.1)
            v = np.linspace(0, 1, 40)
            G.thread(base + e * (head_len * 0.86 + v * wide * 0.7 - v ** 2 * wide * 3.0)[:, None] + f * (s * wide * (0.3 + 2.3 * v + 0.22 * np.sin(v * 9)))[:, None], pale, 0.55)
    else:
        v = np.linspace(0, 1, 16)
        for s in (-1, 1):
            G.thread(base + e * (head_len * (1 + v * 0.62))[:, None] + f * (s * np.clip(v - 0.55, 0, 1) * wide * 0.7)[:, None], pale, 0.35)
    # stars down the back of it, and dust about
    for k in np.linspace(N * 0.05, N * 0.96, 24).astype(int):
        G.star(pts[k] + a[k] * w[k] * rng.uniform(-.3, .3), (1, .98, .92), rng.uniform(0.7, 1.5), rng.uniform(.5, 1.1))
    for _ in range(330):
        k = int(rng.integers(0, N))
        G.star(pts[k] + a[k] * (rng.choice([-1, 1]) * (w[k] + abs(rng.normal(0, wide * 0.8)))), pale, rng.uniform(.4, .75), rng.uniform(.12, .5))
    return G.save(name)


def lights(name, build):
    G = Light()
    build(G)
    G.rgb *= 1.7                                               # all threads and no body, so they need more of it
    return G.save(name)


def strand(G, fn, color, power, n=3, spread=5, m=240, broken=0.3):
    """A bundle of hairs that make one line: fn(t) -> (n, 2)."""
    t = np.linspace(0, 1, m)
    p = fn(t)
    _d, a = frame(p)
    for k in range(n):
        ph = rng.uniform(0, 6)
        G.thread(p + a * ((k - (n - 1) / 2) * spread + spread * 0.5 * np.sin(t * 30 + ph))[:, None], color, power * (1 if k == n // 2 else 0.5), 1, 0 if k == n // 2 else broken)


def dust(G, fn, color, n, wide):
    t = rng.random(n)
    p = fn(np.sort(t))
    for q in p:
        G.star(q + rng.normal(0, wide, 2), color, rng.uniform(.4, .8), rng.uniform(.12, .5))


def xy(x, y):
    return np.stack([x, np.broadcast_to(y, np.shape(x))], 1).astype(np.float64)


GOLD, SILVER, WARM = np.array([1, .80, .50]), np.array([.72, .78, .95]), np.array([1, .88, .66])


def ladder(G):
    for s in (-1, 1):
        strand(G, lambda t, s=s: xy(t * L, s * (62 - 8 * t)), GOLD, 0.62, 4, 6)
    for x in np.linspace(60, L - 60, 34):
        j, k = rng.normal(0, 7), rng.normal(0, 5)
        strand(G, lambda t: xy(x + j * t * 1.0, 0) * 1.0 + np.stack([0 * t, -62 + 124 * t + k * np.sin(t * 3)], 1), WARM, 0.4, 2, 5, 14)
        for s in (-1, 1):
            G.star((x, s * 60), WARM, 1.0, .6)
    dust(G, lambda t: xy(t * L, 0), GOLD, 260, 70)


def rope(G):
    mid = lambda t: np.sin(t * math.pi) * 190 + np.sin(t * math.tau * 2.5) * 30
    for s in (-1, 1):
        for ph in (0, math.pi):                                # two cords, twisted round each other
            strand(G, lambda t, s=s, ph=ph: xy(t * L, 0) + np.stack([0 * t, mid(t) + s * 46 + 7 * np.sin(t * 260 + ph)], 1), SILVER, 0.5, 1, 1, 900)
    for t0 in np.linspace(.02, .98, 30):
        x, y, tilt = t0 * L, mid(np.array([t0]))[0], rng.normal(0, 9)
        strand(G, lambda t: np.stack([x + tilt * (t - .5), y - 58 + 116 * t], 1), GOLD, 0.5, 3, 5, 12)
        for s in (-1, 1):
            G.star((x, y + s * 47), WARM, 0.9, .55)
    dust(G, lambda t: np.stack([t * L, mid(t)], 1), SILVER, 260, 70)


def railway(G):
    mid = lambda t: np.sin(t * math.tau) * 170
    way = lambda t: np.stack([t * L, mid(t)], 1)

    def side(off):
        def f(t):
            p = way(t)
            return p + frame(p)[1] * off
        return f
    tt = np.linspace(0, 1, 400)
    p = way(tt)
    d, a = frame(p)
    for k in range(4, 398, 7):
        o = np.linspace(-66, 66, 8)
        strand(G, lambda t, k=k: p[k] + a[k] * np.interp(t, np.linspace(0, 1, 8), o)[:, None] + d[k] * rng.normal(0, 2), GOLD * .8, 0.20, 3, 6, 10)
    for off in (-36, 36):
        strand(G, side(off), SILVER, 0.6, 3, 4, 500)
    # the train is lit windows and a lamp, with its steam behind it
    k0 = 262
    for car in range(5):
        k = k0 - car * 15
        for s in (-1, 1):
            strand(G, lambda t, s=s, k=k: p[k] + a[k] * s * 27 + d[k] * ((t - .5) * 92)[:, None], WARM, 0.55, 2, 4, 12)
        for e in (-46, 46):
            strand(G, lambda t, e=e, k=k: p[k] + d[k] * e + a[k] * ((t - .5) * 54)[:, None], WARM, 0.4, 2, 4, 10)
        for q in (-28, 0, 28):
            G.star(p[k] + d[k] * q, (1, .80, .45), 1.9 if car else 1.2, 1.0)
    G.star(p[k0] + d[k0] * 66, (1, .95, .8), 3.2, 1.5)
    for s in (-1, 1):                                          # what its lamp lights
        for j in range(9):
            G.thread([p[k0] + d[k0] * 66, p[k0] + d[k0] * 420 + a[k0] * s * j * 13], (1, .9, .7), 0.055)
    plume = np.zeros((H_, W_), np.float32)
    for j in range(60):
        q = p[max(0, k0 - 2 * j)] - a[max(0, k0 - 2 * j)] * (30 + j * 2.6)
        x, y = G.px([q])[0]
        cv2.circle(plume, (int(x), int(y)), int(6 + j * 0.55), (1 - j / 60) * .9, -1, cv2.LINE_AA)
    G.smoke(cv2.GaussianBlur(plume, (0, 0), 6), SILVER, 0.55, 26)
    dust(G, way, SILVER, 260, 80)


def bridge(G):
    deck = lambda t: -np.sin(t * math.pi) * 170 + 60
    for off, n, pw in ((0, 5, .55), (22, 3, .3), (-46, 2, .45)):
        strand(G, lambda t, off=off: np.stack([t * L, deck(t) + off], 1), SILVER, pw, n, 5, 400)
    piers = 9
    stone = np.zeros((H_, W_), np.uint8)
    for j in range(piers):
        t0, t1 = j / piers, (j + 1) / piers
        arch = lambda t, t0=t0, t1=t1: np.stack([(t0 + (t1 - t0) * (0.07 + .86 * t)) * L, deck(t0 + (t1 - t0) * t) + 205 - 160 * np.sin(t * math.pi) ** .7], 1)
        strand(G, arch, SILVER, 0.5, 4, 6, 60)
        for q in np.linspace(.08, .92, 13):                    # the stones round it
            v = arch(np.array([q - .01, q, q + .01]))
            G.thread([v[1], v[1] - frame(v)[1][1] * 26 * (1 if frame(v)[1][1][1] > 0 else -1)], SILVER, 0.3)
        poly = np.concatenate([arch(np.linspace(0, 1, 30)), np.stack([np.linspace(t1, t0, 30) * L, deck(np.linspace(t1, t0, 30))], 1)])
        cv2.fillPoly(stone, [np.round(G.px(poly)).astype(np.int32)], 255)
        if j:
            x, y = t0 * L, deck(t0)
            for o in (-22, 22):
                strand(G, lambda t, o=o: np.stack([x + o * (1 + t * .3) + 0 * t, y + 20 + t * 330], 1), SILVER, 0.34, 3, 6, 30)
    G.smoke(cv2.GaussianBlur(stone.astype(np.float32) / 255, (0, 0), 2), SILVER, 0.24, 40)
    for j in range(piers + 1):
        t0 = j / piers
        x, y = t0 * L, float(deck(t0)) - 46
        strand(G, lambda t: np.stack([x + 0 * t, y - 70 * t], 1), SILVER, 0.5, 2, 4, 10)
        if j != piers // 2 + 1:
            G.star((x, y - 84), (1, .78, .42), 4.2, 1.3)
            G.star((x, y - 84), (1, .95, .8), 1.7, 1.5)
        else:
            G.star((x, y - 84), SILVER, 1.2, .35)
    dust(G, lambda t: np.stack([t * L, deck(t) + 60], 1), SILVER, 260, 90)


def kite(G):
    line = lambda t: np.stack([t * L * .9, np.sin(t * math.pi * 1.5) * 230 * (1 - t * .4)], 1)
    strand(G, line, SILVER, 0.5, 2, 3, 500)
    p = line(np.linspace(0, 1, 400))
    d, a = frame(p)
    h, e, f = p[-1], d[-1], a[-1]
    tip, tail, left, right, mid = h + e * 290, h - e * 110, h + e * 135 + f * 150, h + e * 135 - f * 150, h + e * 135
    for c, x, y in (((.98, .52, .55), tip, left), ((1, .82, .50), tip, right), ((.50, .72, 1), tail, left), ((.56, .92, .78), tail, right)):
        m = np.zeros((H_, W_), np.uint8)
        cv2.fillPoly(m, [np.round(G.px([mid, x, y])).astype(np.int32)], 255)
        G.smoke(cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.5), np.array(c), 0.6, 30)
        for k in np.linspace(.12, .95, 11):                    # the weave of the cloth
            G.thread([mid + (x - mid) * k, mid + (y - mid) * k], c, 0.22)
    for x, y in ((tip, left), (left, tail), (tail, right), (right, tip), (tip, tail), (left, right)):
        strand(G, lambda t: x + (y - x) * t[:, None], WARM, 0.55, 2, 4, 30)
    for j in range(7):
        q, o = p[-22 - 17 * j], a[-22 - 17 * j]
        c = [(.98, .52, .55), (1, .82, .50), (.50, .72, 1), (.56, .92, .78)][j % 4]
        g = d[-22 - 17 * j]
        for s in (-1, 1):
            for v in np.linspace(-.5, .5, 6):
                G.thread([q, q + o * s * 52 + g * v * 44], c, 0.4)
    dust(G, line, SILVER, 200, 60)


def main():
    t = np.linspace(0, 1, 900)
    calm = np.clip(t * 5, 0, 1) * np.clip((1 - t) * 6, 0, 1)
    look = []
    body = L - 150
    look.append(snake("grass snake", np.stack([t * body, np.sin(t * math.tau * 3.5) * 200 * calm], 1), 40, (.42, .86, .62), 120))
    q = np.clip((t - .32) / .36, 0, 1)
    on = np.where(t < .32, t / .32 * .45, np.where(q < 1, .45 + .1 * q, .55 + (t - .68) / .32 * .45))
    bend = np.where(on < .45, np.sin(on / .45 * math.tau) * 120, np.where(on > .55, -np.sin((on - .55) / .45 * math.tau) * 120, 0))
    look.append(snake("coral snake", np.stack([on * body + 270 * np.sin(q * math.tau), bend + (1 - np.cos(q * math.tau)) * 215 - 215 * (q > 0) * (q < 1) * 0], 1), 56, (.96, .42, .38), 135, bands=((1, .84, .52), (.34, .30, .52))))
    look.append(snake("sea serpent", np.stack([t * (L - 260), np.sin(t * math.tau * 2) * 300 * calm], 1), 84, (.40, .66, 1.0), 235, fins=1.5, horns=True))
    for name, fn in (("ladder", ladder), ("rope ladder", rope), ("railway", railway), ("bridge", bridge), ("kite", kite)):
        look.append(lights(name, fn))
    sheet = np.zeros((4 * H_, 2 * W_, 3), np.uint8)
    for i, im in enumerate(look):
        sheet[(i // 2) * H_:(i // 2 + 1) * H_, (i % 2) * W_:(i % 2 + 1) * W_] = im
    cv2.imwrite("/tmp/crossings.png", cv2.resize(sheet, None, fx=.55, fy=.55, interpolation=cv2.INTER_AREA))
    print(sum(f.stat().st_size for f in OUT.glob("*.png")) // 1024, "KB")


if __name__ == "__main__":
    main()
