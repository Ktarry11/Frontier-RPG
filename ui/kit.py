"""The menu kit: Kyle's painted panels, buttons, tabs, slots and gear drawings (24 Dec 2026, assets/ui/kit, cut by
tools/slice_ui_kit.py). Kyle: "polishing UI..mostly menu screens to be in line with how nice the spellbook is."

    kit.panel(screen, rect, "satchel")            a painted panel at any size: the corners and the clasp keep their shape
    kit.inside("satchel", rect)                   the calm middle of it, where things go
    kit.button(screen, rect, "btn")               any wide button or plate, at any size
    kit.slot(screen, rect, "leather", hot)        an item slot
    kit.gear(slot, size, alpha)                   the gold drawing for an empty gear slot, or None
    kit.piece(name, size)                         anything else, scaled once and kept

Every one returns False or None when its picture isn't on disk, so a screen can fall back.
"""
import os

import pygame

_RAW, _KEPT = {}, {}

#: panel -> (corner width and height, the clasp's left and right along the top, the frame's thickness l t r b, is the middle
#: mirrored to fill a big panel or drawn out)
PANELS = {
    "satchel": ((88, 92), (212, 282), (42, 44, 42, 38), True),
    "vault": ((84, 88), (186, 294), (42, 50, 42, 42), True),
    "letter": ((78, 76), (196, 286), (30, 34, 30, 24), False),
    "counter": ((68, 84), (112, 372), (44, 52, 44, 44), True),
    "stone": ((92, 92), None, (46, 48, 46, 44), True),
    "case": ((66, 64), (174, 308), (44, 48, 44, 44), False),
}
SLOTS = {"head": "head", "neck": "neck", "shoulder": "shoulder", "back": "back", "chest": "chest", "shirt": "shirt", "tabard": "tabard",
         "wrist": "wrist", "hands": "hands", "waist": "waist", "legs": "legs", "feet": "feet", "ring": "ring", "ring_1": "ring",
         "ring_2": "ring", "trinket": "trinket", "trinket_1": "trinket", "trinket_2": "trinket", "main_hand": "main_hand",
         "off_hand": "off_hand", "ranged": "ranged", "relic": "book", "bag": "bag"}


def raw(name):
    if name not in _RAW:
        path = os.path.join("assets", "ui", "kit", name + ".png")
        _RAW[name] = pygame.image.load(path).convert_alpha() if os.path.exists(path) else None
    return _RAW[name]


def _keep(key, make):
    s = _KEPT.get(key)
    if s is None:
        if len(_KEPT) > 420:
            _KEPT.clear()
        s = _KEPT[key] = make()
    return s


def piece(name, size):
    pic = raw(name)
    if pic is None:
        return None
    size = (max(1, int(size[0])), max(1, int(size[1])))
    return _keep((name, size), lambda: pygame.transform.smoothscale(pic, size))


def _run(src, w, h, along_x):
    """A stretch of border `w` by `h`: the pattern repeated, every other one turned over so that they always meet."""
    out = pygame.Surface((max(1, w), max(1, h)), pygame.SRCALPHA)
    if w <= 0 or h <= 0:
        return out
    k = h / src.get_height() if along_x else w / src.get_width()
    one = (src.get_width() if along_x else src.get_height()) * k
    n = max(1, round((w if along_x else h) / one))
    edge = [round((w if along_x else h) * i / n) for i in range(n + 1)]
    for i, (a, b) in enumerate(zip(edge, edge[1:])):
        size = (b - a, h) if along_x else (w, b - a)
        if min(size) > 0:
            bit = pygame.transform.smoothscale(src, size)
            if i % 2:
                bit = pygame.transform.flip(bit, along_x, not along_x)
            out.blit(bit, (a, 0) if along_x else (0, a))
    return out


def _middle(src, w, h, mirror, k):
    if not mirror:
        return pygame.transform.smoothscale(src, (w, h))
    one = pygame.transform.smoothscale(src, (max(1, round(src.get_width() * k * 1.9)), max(1, round(src.get_height() * k * 1.9))))
    out = pygame.Surface((w, h), pygame.SRCALPHA)
    ow, oh = one.get_size()
    for j in range(h // oh + 1):
        for i in range(w // ow + 1):
            out.blit(pygame.transform.flip(one, i % 2 == 1, j % 2 == 1), (i * ow, j * oh))
    return out


def _soft(pic, left=0, top=0, right=0, bottom=0):
    """Fade the sides that lie on the middle of the panel, so no seam shows where they meet it."""
    w, h = pic.get_size()
    out = pic.copy()
    for size, line in ((left, lambda i: ((i, 0), (i, h))), (right, lambda i: ((w - 1 - i, 0), (w - 1 - i, h))),
                       (top, lambda i: ((0, i), (w, i))), (bottom, lambda i: ((0, h - 1 - i), (w, h - 1 - i)))):
        if size:
            veil = pygame.Surface((w, h), pygame.SRCALPHA)
            veil.fill((255, 255, 255, 255))
            for i in range(size):
                pygame.draw.line(veil, (255, 255, 255, int(255 * (i + .5) / size)), *line(i))
            out.blit(veil, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    return out


def _nine(pic, w, h, corner, clasp, edge, mirror, k):
    """The picture at w by h: the middle first, then the borders repeated round it, then the corners and the clasp."""
    pw, ph = pic.get_size()
    cx, cy = corner
    kx, ky = min(round(cx * k), w // 2), min(round(cy * k), h // 2)
    more, fade = 8, max(3, round(7 * k))
    el, et, er, eb = (v + more for v in edge)                               # the frame, and a little of what's in it to fade
    kl, kt, kr, kb = (round(v * k) for v in (el, et, er, eb))
    out = pygame.Surface((w, h), pygame.SRCALPHA)
    sub = lambda x, y, a, b: pic.subsurface((x, y, a, b))                     # noqa: E731
    scale = pygame.transform.smoothscale
    il, it, ir, ib = (round(v * k) for v in edge)
    out.blit(_middle(sub(cx, cy, pw - 2 * cx, ph - 2 * cy), w - il - ir, h - it - ib, mirror, k), (il, it))
    out.blit(_soft(_run(sub(0, cy, el, ph - 2 * cy), kl, h - 2 * ky, False), right=fade), (0, ky))
    out.blit(_soft(_run(sub(pw - er, cy, er, ph - 2 * cy), kr, h - 2 * ky, False), left=fade), (w - kr, ky))
    out.blit(_soft(_run(sub(cx, ph - eb, pw - 2 * cx, eb), w - 2 * kx, kb, True), top=fade), (kx, h - kb))
    if isinstance(clasp, int):
        out.blit(_soft(_run(sub(cx, 0, -clasp - cx, et), w - 2 * kx, kt, True), bottom=fade), (kx, 0))
    elif clasp:
        a, b = clasp
        cw = round((b - a) * k)
        left = (w - cw) // 2
        out.blit(_soft(_run(sub(cx, 0, a - cx, et), left - kx, kt, True), bottom=fade), (kx, 0))
        out.blit(_soft(_run(sub(b, 0, pw - cx - b, et), w - kx - left - cw, kt, True), bottom=fade), (left + cw, 0))
        out.blit(_soft(scale(sub(a, 0, b - a, cy), (cw, ky)), bottom=fade), (left, 0))
    else:
        out.blit(_soft(_run(sub(cx, 0, pw - 2 * cx, et), w - 2 * kx, kt, True), bottom=fade), (kx, 0))
    f = round(fade * 1.9)
    for sx, sy, dx, dy, side in ((0, 0, 0, 0, (0, 0, 1, 1)), (pw - cx, 0, w - kx, 0, (1, 0, 0, 1)), (0, ph - cy, 0, h - ky, (0, 1, 1, 0)),
                                 (pw - cx, ph - cy, w - kx, h - ky, (1, 1, 0, 0))):
        patch = scale(sub(sx, sy, cx, cy), (kx, ky))
        out.blit(_corner(patch, side, f, fade, (kl, kt, kr, kb)), (dx, dy))
    return out


def _corner(patch, side, wide, fade, frame):
    """A corner whose inner edges fade into the middle, but not where the border carries on out of it."""
    w, h = patch.get_size()
    left, top, right, bottom = side
    soft = _soft(patch, left * wide, top * wide, right * wide, bottom * wide)
    kl, kt, kr, kb = frame
    bar_y = pygame.Rect(0, 0, w, kt - fade) if bottom else pygame.Rect(0, h - kb + fade, w, kb - fade)      # the top or bottom border
    bar_x = pygame.Rect(0, 0, kl - fade, h) if right else pygame.Rect(w - kr + fade, 0, kr - fade, h)
    for bar in (bar_y, bar_x):
        soft.fill((0, 0, 0, 0), bar)
        soft.blit(patch, bar, bar)
    return soft


def panel(screen, rect, name, k=0.72, shadow=True, clasp=True, sheer=0):
    """`clasp`: the lock, plaque or scales in the middle of the top. Off, the border just carries on. `sheer`: how much
    of what's behind shows through the middle (0 to 255)."""
    pic, rect = raw("panel_" + name), pygame.Rect(rect)
    if pic is None or rect.width < 40 or rect.height < 40:
        return False
    corner, mid, edge, mirror = PANELS[name]
    mid = mid if clasp or mid is None else -mid[0]
    if shadow:
        def fall():
            s = pygame.Surface(((rect.w + 48) // 6, (rect.h + 48) // 6), pygame.SRCALPHA)
            pygame.draw.rect(s, (0, 0, 0, 165), (4, 4, rect.w // 6, rect.h // 6), border_radius=3)
            return pygame.transform.smoothscale(s, (rect.w + 48, rect.h + 48))
        screen.blit(_keep(("fall", rect.size), fall), (rect.x - 18, rect.y - 12))
    def make():
        out = _nine(pic, rect.w, rect.h, corner, mid, edge, mirror, k)
        if sheer:
            l, t, r, b = (round(v * k) for v in edge)
            veil = pygame.Surface(rect.size, pygame.SRCALPHA)
            veil.fill((255, 255, 255, 255))
            pygame.draw.rect(veil, (255, 255, 255, 255 - sheer), (l, t, rect.w - l - r, rect.h - t - b))
            c = round(26 * k / .5)
            for x, y in ((l, t), (rect.w - r - c, t), (l, rect.h - b - c), (rect.w - r - c, rect.h - b - c)):
                pygame.draw.rect(veil, (255, 255, 255, 255), (x, y, c, c), border_radius=c // 2)
            out.blit(veil, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        return out
    screen.blit(_keep(("panel", name, rect.size, k, clasp, sheer), make), rect)
    return True


def inside(name, rect, k=0.72, pad=4):
    left, top, right, bottom = (round(v * k) + pad for v in PANELS[name][2])
    return pygame.Rect(rect.x + left, rect.y + top, rect.w - left - right, rect.h - top - bottom)


def button(screen, rect, name="btn", alpha=255):
    """A wide button, tab or plate: its ends keep their shape at any width."""
    pic, rect = raw(name), pygame.Rect(rect)
    if pic is None or rect.w < 6 or rect.h < 6:
        return False
    k = rect.h / pic.get_height()

    def make():
        pw, ph = pic.get_size()
        end = min(30, pw // 2 - 2)
        ex = min(round(end * k), rect.w // 2)
        out = pygame.Surface(rect.size, pygame.SRCALPHA)
        out.blit(pygame.transform.smoothscale(pic.subsurface((end, 0, pw - 2 * end, ph)), (max(1, rect.w - 2 * ex), rect.h)), (ex, 0))
        out.blit(pygame.transform.smoothscale(pic.subsurface((0, 0, end, ph)), (ex, rect.h)), (0, 0))
        out.blit(pygame.transform.smoothscale(pic.subsurface((pw - end, 0, end, ph)), (ex, rect.h)), (rect.w - ex, 0))
        return out
    pic = _keep(("button", name, rect.size), make)
    if alpha < 255:
        pic = pic.copy()
        pic.fill((255, 255, 255, alpha), special_flags=pygame.BLEND_RGBA_MULT)
    screen.blit(pic, rect)
    return True


def tab(screen, rect, name, on=False):
    """A tab with a rounded head: the arch stays round however wide the words are."""
    pic, rect = raw(f"tab_{name}{'_on' if on else ''}"), pygame.Rect(rect)
    if pic is None:
        return False
    screen.blit(_keep(("tab", name, on, rect.size), lambda: pygame.transform.smoothscale(pic, rect.size)), rect)
    return True


def slot(screen, rect, name="brass", hot=False):
    rect = pygame.Rect(rect)
    pic = piece("slot_" + name, rect.size)
    if pic is None:
        return False
    screen.blit(pic, rect)
    if hot:
        glow = pygame.Surface(rect.size, pygame.SRCALPHA)
        glow.fill((255, 226, 150, 38))
        screen.blit(glow, rect)
    return True


def gear(slot_name, size, alpha=120):
    """The gold drawing of what goes in a gear slot, faint enough to read as empty."""
    name = SLOTS.get(slot_name)
    if name is None or raw("gear_" + name) is None:
        return None

    def make():
        s = pygame.transform.smoothscale(raw("gear_" + name), (size, size))
        s.fill((255, 255, 255, alpha), special_flags=pygame.BLEND_RGBA_MULT)
        return s
    return _keep(("gear", name, size, alpha), make)


def thumb(screen, rect, hot=False):
    """The brass handle of a scroll bar, any length: its caps keep their shape."""
    pic, rect = raw("thumb"), pygame.Rect(rect)
    if pic is None or rect.h < 16:
        return False

    def make():
        pw, ph = pic.get_size()
        cap = 46
        k = rect.w / pw
        c = min(max(2, round(cap * k)), rect.h // 2)
        out = pygame.Surface(rect.size, pygame.SRCALPHA)
        for sy, sh, dy, dh in ((cap, ph - 2 * cap, c, rect.h - 2 * c), (0, cap, 0, c), (ph - cap, cap, rect.h - c, c)):
            if dh > 0:
                out.blit(pygame.transform.smoothscale(pic.subsurface((0, sy, pw, sh)), (rect.w, dh)), (0, dy))
        if hot:
            out.fill((40, 36, 20, 0), special_flags=pygame.BLEND_RGBA_ADD)
        return out
    screen.blit(_keep(("thumb", rect.size, hot), make), rect)
    return True


def seal(screen, rect):
    """The red wax seal that closes a window."""
    pic = piece("seal_hot" if rect.collidepoint(pygame.mouse.get_pos()) else "seal", rect.size)
    if pic is None:
        return False
    screen.blit(pic, rect)
    return True


def button_for(colour):
    """Which button a caller's colour means: green says yes, red says careful, grey says not now (Renderer.draw_button)."""
    if not colour:
        return "btn"
    r, g, b = colour[:3]
    if g > r * 1.25 and g > b * 1.15:
        return "btn_green"
    if r > g * 1.35 and r > b * 1.35:
        return "btn_red"
    if max(r, g, b) - min(r, g, b) < 14:
        return "btn_down" if max(r, g, b) <= 55 else "btn_off"      # config.COLOR_DARK_GRAY is what a plain button has always passed
    if b >= r and b >= g:
        return "btn_hot" if b > 110 else "btn_down"
    return "btn"


CREAM, CREAM_DIM, GILT, WARN = (244, 230, 200), (190, 170, 138), (238, 204, 124), (255, 150, 130)


def subtabs(renderer, screen, tabs, counts, open_key, x, y, wide=None):
    """A row of little leather buttons: the open kind bright, one with nothing in it dull. -> {key: rect}. With `wide`, it goes on
    to another row when it runs out of room."""
    rects = {}
    font, x0 = renderer.bold(12), x
    for key, label in tabs:
        n = counts.get(key, 0)
        text = f"{label} {n}" if n else label
        w = font.size(text)[0] + 24
        if wide and x + w > x0 + wide:
            x, y = x0, y + 29
        r = pygame.Rect(x, y, w, 26)
        on = key == open_key
        hot = r.collidepoint(pygame.mouse.get_pos())
        button(screen, r, "lea_on" if on else "lea_hot" if hot and n else "lea" if n else "lea_off")
        renderer.draw_text_shadow(screen, text, (r.centerx, r.centery - 1), font,
                                  color=(255, 246, 220) if on else CREAM if n else (150, 138, 122), center=True)
        rects[key] = r
        x = r.right + 4
    return rects


def rarity_edge(screen, rect, colour):
    """A thing's quality, as a coloured edge just inside its pocket."""
    pygame.draw.rect(screen, colour, rect.inflate(-round(rect.width * .19), -round(rect.height * .19)), 2, border_radius=3)


def heading(renderer, screen, text, pos, size=27, wide=None):
    """A screen's name, in gold with a shadow; a long one steps down a size before anything is cut."""
    while wide and size > 15 and renderer.bold(size).size(text)[0] > wide:
        size -= 2
    while wide and renderer.bold(size).size(text)[0] > wide and len(text) > 6:
        text = text[:-4].rstrip(" -.,") + "..."
    return renderer.draw_text_shadow(screen, text, pos, renderer.bold(size), color=GILT)


_PLATES = {}


def row(screen, rect, on=False, hot=False, edge=None, dark=160):
    """A line of a list, lying on wood or stone or leather: a dark plate, gold-edged when it's picked."""
    key = (rect.size, on, hot, edge, dark)
    plate = _PLATES.get(key)
    if plate is None:
        if len(_PLATES) > 300:
            _PLATES.clear()
        plate = _PLATES[key] = pygame.Surface(rect.size, pygame.SRCALPHA)
        inner = plate.get_rect()
        pygame.draw.rect(plate, (52, 58, 84, 240) if on else (30, 38, 62, min(255, dark + 50)) if hot else (10, 13, 24, dark), inner, border_radius=5)
        pygame.draw.rect(plate, (244, 206, 118, 255) if on else edge or ((190, 154, 88, 230) if hot else (104, 90, 62, 170)), inner,
                         2 if on else 1, border_radius=5)
    screen.blit(plate, rect.topleft)


def tick(screen, rect, on):
    """A little wooden tick box."""
    pic = piece("box_ticked" if on else "box", rect.inflate(6, 6).size)
    if pic is None:
        pygame.draw.rect(screen, GILT if on else (150, 150, 160), rect, 0 if on else 2)
        return
    screen.blit(pic, pic.get_rect(center=rect.center))


def field(screen, rect, on=False):
    """Somewhere to type."""
    pygame.draw.rect(screen, (8, 10, 20), rect, border_radius=4)
    pygame.draw.rect(screen, GILT if on else (150, 112, 62), rect, 1, border_radius=4)


def leather(renderer, screen, rect, text, on=False, dull=False, size=12):
    """One small leather button, for tabs and filters."""
    hot = rect.collidepoint(pygame.mouse.get_pos())
    button(screen, rect, "lea_on" if on else "lea_off" if dull else "lea_hot" if hot else "lea")
    renderer.draw_text_shadow(screen, text, (rect.centerx, rect.centery - 1), renderer.bold(size),
                              color=(255, 246, 220) if on else (160, 146, 128) if dull else CREAM, center=True)


def tip(renderer, screen, rect):
    """The box behind words that follow the mouse."""
    pygame.draw.rect(screen, (12, 15, 28), rect, border_radius=5)
    pygame.draw.rect(screen, (184, 142, 78), rect, 1, border_radius=5)


def plate(screen, rect, fill, edge, wide=1):
    """What used to be a flat box with a line round it: a dark navy plate with a quiet gold edge. What its two colours meant is kept: a
    bright or thick edge is the picked one, a strong colour (a rarity, a fits or doesn't) stays the edge's colour, and a body
    with a colour of its own keeps a touch of it."""
    rect = pygame.Rect(rect)
    fill, edge = tuple(fill)[:3], tuple(edge)[:3]
    strong = max(edge) - min(edge) > 70
    gold = strong and edge[0] >= edge[1] > edge[2] and edge[0] > 170 and edge[1] > 120
    key = ("plate", rect.size, fill, edge, wide)
    pic = _PLATES.get(key)
    if pic is None:
        if len(_PLATES) > 300:
            _PLATES.clear()
        pic = _PLATES[key] = pygame.Surface(rect.size, pygame.SRCALPHA)
        inner, lum = pic.get_rect(), sum(fill) / 3
        base = (52, 58, 84) if gold else (32, 40, 64) if lum > 40 or (strong and wide > 1) else (11, 14, 26)
        if max(fill) - min(fill) > 26:
            base = tuple((a + b) // 2 for a, b in zip(base, fill))
        round_ = 5 if min(rect.size) > 20 else 3
        pygame.draw.rect(pic, (*base, 228), inner, border_radius=round_)
        line = (244, 206, 118) if gold else edge if strong else (190, 154, 88) if sum(edge) > 420 else (104, 90, 62)
        pygame.draw.rect(pic, line, inner, 2 if gold or (strong and wide > 1) else 1, border_radius=round_)
    screen.blit(pic, rect.topleft)


def gilt(screen, rect):
    """A gold picture frame round something that's already drawn (a map)."""
    r = pygame.Rect(rect)
    for grow, colour, wide in ((16, (8, 10, 20), 3), (12, (104, 74, 28), 5), (10, (214, 172, 88), 2), (4, (150, 112, 52), 2), (2, (12, 14, 26), 2)):
        pygame.draw.rect(screen, colour, r.inflate(grow, grow), wide, border_radius=3)
    for x, y in ((r.x - 4, r.y - 4), (r.right + 3, r.y - 4), (r.x - 4, r.bottom + 3), (r.right + 3, r.bottom + 3)):
        pygame.draw.circle(screen, (96, 66, 24), (x, y), 8)
        pygame.draw.circle(screen, (232, 194, 108), (x, y), 6)
        pygame.draw.circle(screen, (255, 236, 176), (x - 2, y - 2), 2)


def card(screen, rect, colour):
    """An item's card: deep navy, a fine gold line round it, and its quality inside that."""
    rect = pygame.Rect(rect)

    def make():
        out = pygame.Surface(rect.size, pygame.SRCALPHA)
        for y in range(rect.h):
            k = y / max(1, rect.h)
            pygame.draw.line(out, (int(20 - 9 * k), int(26 - 12 * k), int(46 - 20 * k), 246), (0, y), (rect.w, y))
        mask = pygame.Surface(rect.size, pygame.SRCALPHA)
        pygame.draw.rect(mask, (255, 255, 255, 255), mask.get_rect(), border_radius=6)
        out.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        pygame.draw.rect(out, (176, 138, 74), out.get_rect(), 1, border_radius=6)
        pygame.draw.rect(out, colour, out.get_rect().inflate(-4, -4), 1, border_radius=5)
        return out
    screen.blit(_keep(("card", rect.size, tuple(colour)[:3]), make), rect)
