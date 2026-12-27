"""The card of an item from a harder raid (world/raid_tiers.py), in that difficulty's own finish. Kyle, 26 Dec 2026: "for the item card we should have 'Uncharted / Untamed / Unbound' with different
colours to inflate the ego. Unbound should look the most visually appealing and even Uncharted should look sexy."

    Uncharted   a sea chart: contour lines and a compass rose, in ice blue and silver
    Untamed     claw marks with the fire showing through them, in ember and bronze, with thorns at the corners
    Unbound     a night sky, a border that runs from gold to rose to violet, a star at each corner, and light going round it

Each card's still part is painted once for its size and kept. What moves is a few small lights.
"""
import math

import numpy as np
import pygame

#: what each one's words are drawn in: the ribbon's text, and the item's name as (top, bottom)
LOOK = {
    "uncharted": dict(text=(196, 244, 255), name=((236, 252, 255), (92, 206, 240)), glow=(70, 200, 245), band=(26, 118, 156)),
    "untamed": dict(text=(255, 226, 170), name=((255, 240, 196), (255, 138, 44)), glow=(255, 122, 30), band=(158, 62, 14)),
    "unbound": dict(text=(255, 246, 214), name=((255, 244, 190), (255, 128, 214)), glow=(206, 104, 255), band=(150, 52, 178)),
}
PAD = 22                                                # how far the glow goes past the card
_KEPT = {}


def _keep(key, make):
    if key not in _KEPT:
        if len(_KEPT) > 48:
            _KEPT.clear()
        _KEPT[key] = make()
    return _KEPT[key]


def _mix(a, b, k):
    k = np.asarray(k)[..., None]
    return np.asarray(a, float) * (1 - k) + np.asarray(b, float) * k


def _field(w, h, scale, seed):
    """Smooth hills between 0 and 1."""
    r = np.random.default_rng(seed)
    y, x = np.mgrid[0:h, 0:w] / float(scale)
    f = sum(np.sin(x * math.cos(a) * k + y * math.sin(a) * k + p) / k for a, k, p in zip(r.uniform(0, 6.3, 7), (1, 1.4, 1.9, 2.3, 3.1, 3.7, 5.2), r.uniform(0, 6.3, 7)))
    return (f - f.min()) / (f.max() - f.min())


def _surface(rgb, alpha):
    h, w = alpha.shape
    s = pygame.Surface((w, h), pygame.SRCALPHA)
    px = pygame.surfarray.pixels3d(s)
    px[:] = np.clip(rgb, 0, 255).astype(np.uint8).swapaxes(0, 1)
    del px
    pa = pygame.surfarray.pixels_alpha(s)
    pa[:] = np.clip(alpha, 0, 255).astype(np.uint8).swapaxes(0, 1)
    del pa
    return s


def _box(w, h, inset, radius):
    """The distance from every pixel to a rounded box's edge: under 0 inside it."""
    y, x = np.mgrid[0:h, 0:w] + 0.5
    qx, qy = np.abs(x - w / 2) - (w / 2 - inset - radius), np.abs(y - h / 2) - (h / 2 - inset - radius)
    return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - radius


def _line(d, at, wide):
    """How much of a line `wide` thick, `at` in from the edge, covers each pixel."""
    return np.clip(wide / 2 + 0.5 - np.abs(d + at), 0, 1)


def _still(size, tier):
    w, h = size[0] + 2 * PAD, size[1] + 2 * PAD
    d = _box(w, h, PAD, 9)
    inside = np.clip(0.5 - d, 0, 1)
    y, x = np.mgrid[0:h, 0:w].astype(float)
    down = np.clip((y - PAD) / max(1, size[1]), 0, 1)
    look = LOOK[tier]
    edge = np.clip(-d / 60.0, 0, 1)                     # 0 at the border and 1 well inside
    if tier == "uncharted":
        rgb = _mix((14, 44, 66), (5, 13, 28), down)
        f = _field(w, h, 78, 7) * 15
        lines = np.clip(1.25 - np.abs(f - np.round(f)) * 15, 0, 1) * (0.32 - 0.17 * edge)
        rgb = rgb + lines[..., None] * np.array((92, 190, 220))
        turn = 0.5 + 0.5 * np.sin((x + y) / 46.0)
        metal, inner = _mix((58, 154, 196), (226, 250, 255), turn ** 2), np.array((70, 176, 214))
    elif tier == "untamed":
        rgb = _mix((52, 23, 10), (13, 17, 10), down ** 0.8)
        f = _field(w, h, 40, 5)
        rgb = rgb + ((f - 0.5) * 16)[..., None] * np.array((1.2, 0.8, 0.4))
        heat = np.zeros((h, w))
        for i in range(4):                              # four claws, down across the right-hand side
            t = np.clip((y - PAD - 26 - i * 9) / (size[1] * (0.52 + 0.06 * (i % 3))), 0, 1)
            mid = PAD + size[0] * (0.60 + i * 0.115) - t * size[0] * 0.34 + np.sin(t * 7 + i) * 2.5
            wide = 4.8 * np.sin(np.pi * t) ** 0.7
            live = (t > 0) & (t < 1)
            gap = np.abs(x - mid)
            heat = np.maximum(heat, live * np.exp(-(gap / (wide + 6)) ** 2) * 0.42)
            heat = np.maximum(heat, live * np.clip(wide - gap, 0, 1) * 0.62)
        rgb = rgb + heat[..., None] * np.array((206, 84, 18)) * 0.5
        rgb = rgb + (np.clip((down - 0.72) / 0.28, 0, 1) ** 2 * 0.55)[..., None] * np.array((150, 50, 8))
        turn = 0.5 + 0.5 * np.sin((x - y) / 30.0)
        metal, inner = _mix((146, 58, 14), (255, 208, 118), turn ** 2), np.array((226, 104, 28))
    else:
        rgb = _mix((42, 13, 66), (9, 7, 27), down)
        a, b = _field(w, h, 66, 11), _field(w, h, 52, 23)
        rgb = rgb + (np.clip(a - 0.46, 0, 1) * 1.15)[..., None] * np.array((190, 46, 150)) * 0.62 + (np.clip(b - 0.52, 0, 1) * 1.1)[..., None] * np.array((46, 92, 220)) * 0.6
        r = np.random.default_rng(3)
        for _ in range(int(size[0] * size[1] / 900)):
            sx, sy, k = r.integers(PAD, w - PAD), r.integers(PAD, h - PAD), r.uniform(0.2, 1) ** 2
            rgb[sy, sx] += np.array((210, 200, 255)) * k
            if k > 0.62 and 1 < sx < w - 2 and 1 < sy < h - 2:
                for ox, oy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    rgb[sy + oy, sx + ox] += np.array((150, 130, 230)) * k * 0.4
        ang = (np.arctan2((y - h / 2) / size[1], (x - w / 2) / size[0]) / (2 * np.pi)) % 1.0
        stops = np.array(((255, 214, 104), (255, 130, 150), (214, 92, 255), (112, 140, 255), (255, 150, 190), (255, 214, 104)), float)
        metal = np.stack([np.interp(ang * 5, range(6), stops[:, c]) for c in range(3)], -1)
        inner = np.array((255, 206, 120))
    # the border: a bright one, a dark one inside it, and a fine one inside that
    wide = {"uncharted": 2.4, "untamed": 3.0, "unbound": 3.8}[tier]
    rim, dark, fine = _line(d, wide / 2, wide), _line(d, wide + 1.2, 2.4), _line(d, wide + 4.2, 1.1)
    shine = np.clip(1.25 - np.abs(d + wide * 0.4), 0, 1) * 70
    rgb = rgb * (1 - dark[..., None] * 0.75)
    rgb = rgb * (1 - fine[..., None] * 0.8) + inner * (fine[..., None] * 0.8)
    rgb = rgb * (1 - rim[..., None]) + (metal + shine[..., None]) * rim[..., None]
    halo = np.exp(-np.maximum(d, 0) / {"uncharted": 5.0, "untamed": 6.0, "unbound": 8.0}[tier]) * {"uncharted": 96, "untamed": 120, "unbound": 172}[tier] * np.clip((PAD - d) / 6, 0, 1)
    glow = metal if tier == "unbound" else np.array(look["glow"], float)
    out = _surface(rgb * inside[..., None] + glow * (1 - inside[..., None]), np.maximum(inside * 250, halo * (1 - inside)))
    _trim(out, pygame.Rect(PAD, PAD, *size), tier)
    return out


def _drawn(size, draw, times=4):
    """Something small, drawn large and brought down, so its edges are smooth."""
    big = pygame.Surface((size[0] * times, size[1] * times), pygame.SRCALPHA)
    draw(big, times)
    return pygame.transform.smoothscale(big, size)


def _trim(out, r, tier):
    corners = ((r.left, r.top, 1, 1), (r.right, r.top, -1, 1), (r.left, r.bottom, 1, -1), (r.right, r.bottom, -1, -1))
    if tier == "uncharted":
        def rose(s, k):
            c = s.get_width() // 2
            for n, (long, wide, col) in enumerate(((0.62, 0.10, (110, 196, 222, 46)), (0.98, 0.13, (170, 232, 250, 70)))):
                for i in range(4):
                    a = math.pi / 2 * i + (0 if n else math.pi / 4)
                    tip = (c + math.cos(a) * c * long, c + math.sin(a) * c * long)
                    for sgn, dim in ((1, 1.0), (-1, 0.5)):
                        side = (c + math.cos(a + sgn * math.pi / 4) * c * wide * 1.5, c + math.sin(a + sgn * math.pi / 4) * c * wide * 1.5)
                        pygame.draw.polygon(s, (*col[:3], int(col[3] * dim)), ((c, c), tip, side))
            for rad in (0.5, 0.54, 0.8):
                pygame.draw.circle(s, (130, 210, 236, 52), (c, c), int(c * rad), k)
        if r.h > 180:                                    # not on a door's short strip
            out.blit(_drawn((118, 118), rose), (r.right - 128, r.top + 50))      # up beside the short lines, clear of what's written at the foot

        def gem(s, k):
            n = s.get_width()
            pygame.draw.polygon(s, (12, 46, 66), ((n / 2, 0), (n, n / 2), (n / 2, n), (0, n / 2)))
            pygame.draw.polygon(s, (190, 240, 252), ((n / 2, k * 1.5), (n - k * 1.5, n / 2), (n / 2, n - k * 1.5), (k * 1.5, n / 2)))
            pygame.draw.polygon(s, (54, 160, 206), ((n / 2, n / 2), (n - k * 3.5, n / 2), (n / 2, n - k * 3.5)))
            pygame.draw.polygon(s, (110, 206, 238), ((n / 2, n / 2), (n / 2, n - k * 3.5), (k * 3.5, n / 2)))
        for x, y, sx, sy in corners:
            g = _drawn((15, 15), gem)
            out.blit(g, g.get_rect(center=(x + sx * 2, y + sy * 2)))
    elif tier == "untamed":
        def thorns(s, k):
            for a, b, c in (((2, 2), (17, 6), (30, 1)), ((2, 2), (6, 17), (1, 30)), ((0, 0), (15, 9), (9, 15))):
                pygame.draw.polygon(s, (52, 18, 6), [((x + 4) * k, (y + 4) * k) for x, y in ((a[0] - 3, a[1] - 3), (b[0] + 2, b[1] + 2), c)])
            for a, b, c, col in (((0, 0), (14, 5), (31, 0), (240, 150, 58)), ((0, 0), (5, 14), (0, 31), (214, 112, 34)), ((-3, -3), (13, 7), (7, 13), (255, 206, 120))):
                pygame.draw.polygon(s, col, [((x + 4) * k, (y + 4) * k) for x, y in (a, b, c)])
        for x, y, sx, sy in corners:
            t = pygame.transform.flip(_drawn((38, 38), thorns), sx < 0, sy < 0)
            out.blit(t, (x - 5 if sx > 0 else x - 33, y - 5 if sy > 0 else y - 33))
    else:
        def star(s, k):
            c = s.get_width() / 2
            for long, wide, col in ((1.0, 0.17, (255, 176, 92)), (0.8, 0.10, (255, 250, 222))):
                for turn, cut in ((0, 1), (math.pi / 4, 0.55)):
                    pts = [(c + math.cos(math.pi / 4 * i + turn) * c * (long * cut if i % 2 == 0 else wide), c + math.sin(math.pi / 4 * i + turn) * c * (long * cut if i % 2 == 0 else wide)) for i in range(8)]
                    pygame.draw.polygon(s, col, pts)
            pygame.draw.circle(s, (255, 255, 246), (c, c), c * 0.2)
        for x, y, sx, sy in corners:
            g = _drawn((36, 36), star)
            out.blit(g, g.get_rect(center=(x + sx * 2, y + sy * 2)))


def _spark(size, colour):
    def make():
        y, x = np.mgrid[0:size, 0:size] - (size - 1) / 2
        k = np.exp(-(np.hypot(x, y) / (size * 0.2)) ** 2) + 0.9 * np.exp(-np.abs(x) * 1.6 - np.abs(y) * 9 / size) + 0.9 * np.exp(-np.abs(y) * 1.6 - np.abs(x) * 9 / size)
        k = np.clip(k * np.clip(1.15 - np.hypot(x, y) / (size / 2), 0, 1), 0, 1)
        return _surface(k[..., None] * np.array(colour, float), np.full((size, size), 255))
    return _keep(("spark", size, colour), make)


def _add(screen, img, centre, k):
    if k <= 0.03:
        return
    if k < 0.97:
        img = img.copy()
        img.fill((int(255 * k),) * 3, special_flags=pygame.BLEND_RGB_MULT)
    screen.blit(img, img.get_rect(center=centre), special_flags=pygame.BLEND_RGB_ADD)


def _round(r, k):
    """The point a k-th of the way round a box."""
    d = (k % 1.0) * 2 * (r.w + r.h)
    for side, at in ((r.w, lambda n: (r.x + n, r.y)), (r.h, lambda n: (r.right, r.y + n)), (r.w, lambda n: (r.right - n, r.bottom)), (r.h, lambda n: (r.x, r.bottom - n))):
        if d <= side:
            return at(d)
        d -= side
    return r.topleft


def frame(screen, rect, tier, now=None):
    """The card itself, with nothing written on it."""
    rect = pygame.Rect(rect)
    now = pygame.time.get_ticks() / 1000.0 if now is None else now
    screen.blit(_keep((rect.size, tier), lambda: _still(rect.size, tier)), (rect.x - PAD, rect.y - PAD))
    b = rect.inflate(-2, -2)
    if tier == "uncharted":
        _add(screen, _spark(46, (120, 210, 240)), _round(b, now / 9), 0.9)
    elif tier == "untamed":
        for i in range(9):                              # embers going up
            k = (now * (0.10 + 0.013 * (i % 4)) + i * 0.137) % 1.0
            _add(screen, _spark(13 + 4 * (i % 3), (255, 140, 44)), (rect.x + rect.w * ((i * 0.381 + 0.06) % 1.0) + math.sin(now * 1.3 + i) * 5, rect.bottom - 8 - k * rect.h * 0.8), math.sin(math.pi * k) * 0.72)
    else:
        for i, col in enumerate(((255, 224, 150), (255, 150, 220), (170, 160, 255))):
            for tail in range(5):
                _add(screen, _spark(64 - tail * 9, col), _round(b, now / 7 + i / 3 - tail * 0.007), 0.95 - tail * 0.17)
        for i in range(7):                              # stars that come and go
            k = (now * 0.35 + i * 0.29) % 1.0
            n = int(now * 0.35 + i * 0.29) * 7 + i
            _add(screen, _spark(23 + 6 * (i % 3), (240, 214, 255)), (rect.x + 14 + (n * 97 + i * 53) % max(1, rect.w - 28), rect.y + 10 + (n * 61 + i * 131) % max(1, rect.h - 20)), math.sin(math.pi * k) ** 2 * 0.75)


def quiet(screen, rect):
    """A dark, soft-edged place on the card, so that what's written there has nothing behind it."""
    def make():
        w, h = rect.size
        y, x = np.mgrid[0:h, 0:w].astype(float)
        k = np.clip(np.minimum(x, w - 1 - x) / 14, 0, 1) * np.clip((np.minimum(y, h - 1 - y) + 1) / 4, 0, 1)
        return _surface(np.zeros((h, w, 3)) + np.array((8, 7, 15)), k * 205)
    screen.blit(_keep(("quiet", rect.size), make), rect.topleft)


def title(screen, font, text, pos, tier, now=None):
    """An item's name in its difficulty's metal, with a light that goes across it now and then."""
    now = pygame.time.get_ticks() / 1000.0 if now is None else now
    top, foot = LOOK[tier]["name"]

    def make():
        face = font.render(text, True, (255, 255, 255)).convert_alpha()
        w, h = face.get_size()
        a = pygame.surfarray.array_alpha(face).T.astype(float)
        k = np.clip((np.arange(h) - h * 0.22) / (h * 0.5), 0, 1)[:, None] * np.ones((1, w))
        return _surface(_mix(top, foot, k), a)
    face = _keep(("title", text, tier, font.get_height()), make)
    dark = _keep(("title dark", text, font.get_height()), lambda: font.render(text, True, (6, 5, 12)).convert_alpha())
    for ox, oy in ((1, 1), (2, 2), (0, 2)):
        screen.blit(dark, (pos[0] + ox, pos[1] + oy))
    screen.blit(face, pos)
    at = (now * 0.42) % 1.9
    if at < 1.0:                                        # the light
        w, h = face.get_size()
        x = int(at * (w + 40)) - 20
        y, xs = np.mgrid[0:h, 0:w]
        gleam = np.exp(-((xs - x + y * 0.5) / 9.0) ** 2) * (pygame.surfarray.array_alpha(face).T / 255.0)
        screen.blit(_surface(gleam[..., None] * np.array((130, 130, 120), float), np.full((h, w), 255)), pos, special_flags=pygame.BLEND_RGB_ADD)
    return face.get_rect(topleft=pos)


def ribbon(screen, font, rect, y, tier):
    """The difficulty's name, on a band across the card under the item's."""
    from world.raid_tiers import name
    look, h = LOOK[tier], 19

    def make():
        w = rect.w - 14
        x = np.linspace(0, 1, w)[None, :] * np.ones((h, 1))
        k = np.clip(1.15 - x, 0, 1) ** 0.8
        edge = np.ones((h, w))
        edge[[0, -1], :] = 1.9
        return _surface(np.array(look["band"], float) * edge[..., None], k * 225)
    screen.blit(_keep(("ribbon", rect.w, tier), make), (rect.x + 7, y))
    x = rect.x + 18
    for ch in name(tier).upper():                       # set wide, as a title is
        dark, face = font.render(ch, True, (8, 6, 14)), font.render(ch, True, look["text"])
        screen.blit(dark, (x + 1, y + 1))
        screen.blit(face, (x, y))
        x += face.get_width() + 3
