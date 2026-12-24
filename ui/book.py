"""An open book: leather boards, two parchment leaves, ribbon markers down the side. Painted here, no art file.

Kyle, 23 Dec 2026: "I want skill spellbook to actually look like a spellbook." The spellbook (ui/screens/skills_screen.py)
is the first thing kept in one. Everything's painted once a size and kept.

    book = Book(pygame.Rect(24, 8, 1112, 548), leather=(92, 44, 30))
    book.draw(screen)                      # boards, leaves, gutter
    book.left, book.right                  # the two writing areas
    book.ribbon(screen, rect, "Fire", active, renderer)
    book.turn(screen, p, forward)          # a leaf on its way over, p 0..1
"""
import math
import os
import random

import pygame

INK = (52, 34, 22)
INK_SOFT = (104, 78, 54)
INK_FAINT = (150, 124, 94)
INK_BLUE = (38, 62, 112)
INK_RED = (140, 34, 26)
INK_GREEN = (52, 92, 42)
PAPER = (227, 208, 171)
GILT = (196, 156, 78)
GILT_LIGHT = (236, 206, 130)

_KEPT = {}


def _noise(size, cells, seed):
    """Soft grey cloud: a few random dots, blown up."""
    rnd = random.Random(seed)
    small = pygame.Surface((max(2, cells), max(2, cells * size[1] // max(1, size[0]))))
    for y in range(small.get_height()):
        for x in range(small.get_width()):
            v = rnd.randrange(256)
            small.set_at((x, y), (v, v, v))
    return pygame.transform.smoothscale(small, size)


def _blend(base, noise, low, high):
    """Multiply `noise` into `base`, its black landing on `low` and its white on `high` (0..255)."""
    n = noise.copy()
    span = high - low
    n.fill((span, span, span), special_flags=pygame.BLEND_RGB_MULT)
    n.fill((low, low, low), special_flags=pygame.BLEND_RGB_ADD)
    base.blit(n, (0, 0), special_flags=pygame.BLEND_RGB_MULT)


def paper(size, seed=1):
    """A sheet of old parchment: mottled, a few stains, browner at the edges."""
    key = ("paper", size, seed)
    if key in _KEPT:
        return _KEPT[key]
    w, h = size
    s = pygame.Surface(size)
    s.fill(PAPER)
    for cells, low in ((5, 232), (16, 238), (70, 240), (260, 244)):
        _blend(s, _noise(size, cells, seed * 31 + cells), low, 255)
    rnd = random.Random(seed * 7)
    stain = pygame.Surface(size, pygame.SRCALPHA)
    for _ in range(3):                                    # a cup stood here once
        x, y, r = rnd.randrange(w), rnd.randrange(h), rnd.randrange(24, 60)
        pygame.draw.circle(stain, (120, 84, 44, 13), (x, y), r)
        pygame.draw.circle(stain, (110, 74, 36, 22), (x, y), r, 2)
    for _ in range(70):                                   # foxing
        pygame.draw.circle(stain, (126, 84, 40, rnd.randrange(18, 60)), (rnd.randrange(w), rnd.randrange(h)), rnd.choice((1, 1, 1, 2)))
    s.blit(pygame.transform.smoothscale(pygame.transform.smoothscale(stain, (w // 2, h // 2)), size), (0, 0))
    edge = pygame.Surface(size)                           # the edges have been handled
    edge.fill((255, 255, 255))
    for i in range(26):
        k = 214 + int(41 * (i / 25) ** 0.6)
        pygame.draw.rect(edge, (k, int(k * .985), int(k * .95)), (i, i, w - 2 * i, h - 2 * i), 1)
    s.blit(edge, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
    _KEPT[key] = s
    return s


def art(name, size=None):
    """One of Kyle's spellbook pieces (24 Dec 2026, assets/ui/spellbook), scaled once and kept; None when it isn't on disk."""
    k = ("art", name, size)
    if k not in _KEPT:
        path = os.path.join("assets", "ui", "spellbook", name + ".png")
        s = pygame.image.load(path).convert_alpha() if os.path.exists(path) else None
        _KEPT[k] = pygame.transform.smoothscale(s, size) if s is not None and size else s
    return _KEPT[k]


class Book:
    BOARD, LIP, GUTTER = 19, 6, 34

    def __init__(self, rect, leather=(92, 44, 30)):
        self.rect, self.leather = pygame.Rect(rect), leather
        inner = self.rect.inflate(-2 * self.BOARD, -2 * self.BOARD)
        half = inner.width // 2
        self.leaf_l = pygame.Rect(inner.x, inner.y, half, inner.height)
        self.leaf_r = pygame.Rect(inner.x + half, inner.y, inner.width - half, inner.height)
        self.left = pygame.Rect(inner.x + 24, inner.y + 14, half - 24 - self.GUTTER, inner.height - 28)
        self.right = pygame.Rect(inner.x + half + self.GUTTER, inner.y + 14, half - 24 - self.GUTTER, inner.height - 28)
        self.drawn = art("book") is not None and art("book").get_width() == self.rect.width and self.rect.height >= 500
        if self.drawn:                                    # where the paper is on Kyle's painting of it
            x, y = self.rect.topleft
            more = self.rect.height - art("book").get_height()        # a taller book has longer leaves (_tall)
            self.leaf_l, self.leaf_r = pygame.Rect(x + 40, y + 26, 514, 484 + more), pygame.Rect(x + 554, y + 26, 512, 484 + more)
            self.left, self.right = pygame.Rect(x + 60, y + 40, 470, 462 + more), pygame.Rect(x + 580, y + 40, 466, 462 + more)

    def _tall(self, pic):
        """The painting at this book's height: the corners as they are, and the plain middle of it drawn out."""
        w, h = pic.get_size()
        if h == self.rect.height:
            return pic.copy()
        keep = 130
        out = pygame.Surface((w, self.rect.height), pygame.SRCALPHA)
        out.blit(pic, (0, 0), (0, 0, w, keep))
        out.blit(pic, (0, self.rect.height - keep), (0, h - keep, w, keep))
        mid = pygame.transform.smoothscale(pic.subsurface((0, keep, w, h - 2 * keep)), (w, self.rect.height - 2 * keep))
        out.blit(mid, (0, keep))
        return out

    def _painted(self):
        key = ("book", tuple(self.rect), self.leather)
        if key in _KEPT:
            return _KEPT[key]
        w, h = self.rect.size
        if self.drawn:
            s = self._tall(art("book"))
            cover = self._tall(art("leather"))
            cover.fill((*(min(255, int(c * 1.32)) for c in self.leather), 255), special_flags=pygame.BLEND_RGBA_MULT)
            s.blit(cover, (0, 0))
            _KEPT[key] = s
            return s
        s = pygame.Surface((w, h), pygame.SRCALPHA)
        # the boards
        board = pygame.Surface((w, h))
        board.fill(self.leather)
        _blend(board, _noise((w, h), 160, 9), 176, 255)
        _blend(board, _noise((w, h), 12, 4), 200, 255)
        mask = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(mask, (255, 255, 255, 255), mask.get_rect(), border_radius=14)
        s.blit(board, (0, 0))
        s.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        dark = tuple(int(c * .45) for c in self.leather)
        pygame.draw.rect(s, dark, s.get_rect(), 2, border_radius=14)
        pygame.draw.rect(s, GILT, s.get_rect().inflate(-8, -8), 1, border_radius=10)
        # the stack of leaves under the open pair
        ox, oy = self.rect.topleft
        L, R = self.leaf_l.move(-ox, -oy), self.leaf_r.move(-ox, -oy)
        for i in range(self.LIP, 0, -1):
            c = tuple(int(v * (.62 + .05 * (self.LIP - i))) for v in PAPER)
            pygame.draw.rect(s, c, (L.x - i, L.y + 2, L.w, L.h + i - 1), border_radius=3)
            pygame.draw.rect(s, c, (R.x + i, R.y + 2, R.w, R.h + i - 1), border_radius=3)
        s.blit(paper(L.size, 1), L)
        s.blit(paper(R.size, 2), R)
        # the leaves dip into the gutter
        dip = 58
        shade = pygame.Surface((dip, h), pygame.SRCALPHA)
        for x in range(dip):
            a = int(120 * (1 - x / dip) ** 2.1)
            pygame.draw.line(shade, (58, 34, 14, a), (x, 0), (x, h))
        clip = pygame.Rect(0, 0, dip, L.h)
        s.blit(shade, (R.x, R.y), clip)
        s.blit(pygame.transform.flip(shade, True, False), (L.right - dip, L.y), clip)
        pygame.draw.line(s, (70, 42, 20), (R.x, R.y), (R.x, R.bottom - 1))
        # a ruled border on each leaf, and brass at the corners of the boards
        for leaf in (L, R):
            r = leaf.inflate(-20, -16)
            line = pygame.Surface(r.size, pygame.SRCALPHA)
            pygame.draw.rect(line, (120, 78, 40, 70), line.get_rect(), 1)
            s.blit(line, r)
        for cx, cy, sx, sy in ((0, 0, 1, 1), (w, 0, -1, 1), (0, h, 1, -1), (w, h, -1, -1)):
            pts = [(cx + sx * 3, cy + sy * 3), (cx + sx * 46, cy + sy * 3), (cx + sx * 32, cy + sy * 12), (cx + sx * 20, cy + sy * 20),
                   (cx + sx * 12, cy + sy * 32), (cx + sx * 3, cy + sy * 46)]
            pygame.draw.polygon(s, (142, 104, 44), pts)
            pygame.draw.polygon(s, GILT_LIGHT, pts, 1)
            pygame.draw.circle(s, GILT_LIGHT, (cx + sx * 14, cy + sy * 14), 4)
            pygame.draw.circle(s, (120, 84, 34), (cx + sx * 14, cy + sy * 14), 4, 1)
        s.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        _KEPT[key] = s
        return s

    def draw(self, screen):
        shadow = _KEPT.get(("shadow", self.rect.size))
        if shadow is None:
            w, h = self.rect.size
            small = pygame.Surface(((w + 60) // 6, (h + 60) // 6), pygame.SRCALPHA)
            pygame.draw.rect(small, (0, 0, 0, 170), (5, 5, w // 6, h // 6), border_radius=4)
            shadow = _KEPT[("shadow", self.rect.size)] = pygame.transform.smoothscale(small, (w + 60, h + 60))
        screen.blit(shadow, (self.rect.x - 26, self.rect.y - 18))
        screen.blit(self._painted(), self.rect)

    def ribbon(self, screen, rect, text, active, font, hover=False):
        """A marker sticking out of the side of the book. The open one's longer and bright."""
        r = pygame.Rect(rect)
        pic = art("tab_open" if active else "tab_hover" if hover else "tab", (r.w if active else r.w - 12, r.h)) if self.drawn else None
        if pic is not None:
            screen.blit(pic, r)
            word = text
            while font.size(word)[0] > pic.get_width() - 44 and len(word) > 3:
                word = word[:-2].rstrip() + "."
            for dx, dy, c in ((1, 1, (30, 8, 6)), (0, 0, (255, 238, 200) if active else (232, 206, 172))):
                t = font.render(word, True, c)
                screen.blit(t, (r.x + 26 + dx, r.centery - t.get_height() // 2 + dy))
            return
        col = (150, 40, 34) if active else ((116, 62, 48) if hover else (88, 48, 40))
        lit = tuple(min(255, c + 34) for c in col)
        end = r.right if active else r.right - 12
        pts = [(r.x, r.y), (end, r.y), (end - 9, r.centery), (end, r.bottom - 1), (r.x, r.bottom - 1)]
        pygame.draw.polygon(screen, (0, 0, 0), [(x + 2, y + 3) for x, y in pts])
        pygame.draw.polygon(screen, col, pts)
        pygame.draw.line(screen, lit, (r.x, r.y + 2), (end - 3, r.y + 2))
        pygame.draw.lines(screen, GILT if active else (140, 104, 66), False, pts[:5], 1)
        word = text
        while font.size(word)[0] > end - r.x - 32 and len(word) > 3:
            word = word[:-2].rstrip() + "."
        t = font.render(word, True, (255, 236, 196) if active else (222, 196, 160))
        screen.blit(t, (r.x + 18, r.centery - t.get_height() // 2))

    def turn(self, screen, p, forward=True):
        """The leaf on its way across: p 0..1. forward turns right to left."""
        if not 0 < p < 1:
            return
        a = p * math.pi if forward else (1 - p) * math.pi
        k = math.cos(a)
        leaf = self.leaf_r if k > 0 else self.leaf_l
        w = max(2, int(leaf.width * abs(k)))
        page = self._painted().subsurface(self.leaf_r.move(-self.rect.x, -self.rect.y)) if self.drawn else paper(leaf.size, 3)
        if self.drawn and k <= 0:
            page = pygame.transform.flip(page, True, False)
        sheet = pygame.transform.scale(page, (w, leaf.height))
        d = int(255 - 70 * (1 - abs(k)))
        sheet.fill((d, d, d), special_flags=pygame.BLEND_RGB_MULT)
        x = leaf.x if k > 0 else leaf.right - w
        screen.blit(sheet, (x, leaf.y))
        fall = pygame.Surface((26, leaf.height), pygame.SRCALPHA)
        for i in range(26):
            pygame.draw.line(fall, (40, 24, 10, int(70 * (1 - i / 26))), (i, 0), (i, leaf.height))
        if k > 0:
            screen.blit(fall, (x + w, leaf.y), pygame.Rect(0, 0, max(0, min(26, self.leaf_r.right - x - w)), leaf.height))
        else:
            screen.blit(pygame.transform.flip(fall, True, False), (x - 26, leaf.y))


def rule(screen, x1, x2, y, color=(120, 78, 40)):
    """A pen flourish: a line that thins at both ends, with a diamond in the middle."""
    mid = (x1 + x2) // 2
    pygame.draw.line(screen, color, (x1 + 12, y), (x2 - 12, y))
    pygame.draw.polygon(screen, color, [(mid - 5, y), (mid, y - 4), (mid + 5, y), (mid, y + 4)])
    for x, s in ((x1 + 12, -1), (x2 - 12, 1)):
        pygame.draw.circle(screen, color, (x + 3 * s, y), 2)


def pen(renderer, screen, text, pos, size=14, colour=INK, bold=False, right=False, wide=None, center=False):
    """Words in ink. `wide` cuts them short with "..." when they don't fit. -> the rect they took."""
    font = renderer.bold(size) if bold else renderer._get_font(None, size)
    text = str(text)
    if wide and font.size(text)[0] > wide:
        while font.size(text + "...")[0] > wide and len(text) > 3:
            text = text[:-1].rstrip(" ,.")
        text += "..."
    w, h = font.size(text)
    x = pos[0] - w if right else (pos[0] - w // 2 if center else pos[0])
    from ui.renderer import words
    screen.blit(words(font, text, colour), (x, pos[1]))
    return pygame.Rect(x, pos[1], w, h)


class Leaves:
    """What a screen kept in a book needs (the quest journal, professions, the Dungeon Atlas): ink, scrolling leaves, buttons.
    A leaf that scrolls is measured as it's drawn: body(y) draws from y and returns where it ended."""

    def _pen(self, screen, text, pos, **k):
        return pen(self.renderer, screen, text, pos, **k)

    def _para(self, screen, text, x, y, wide, size=14, colour=INK, step=None, bold=False):
        """Wrapped ink, blank lines kept as gaps. -> the y under the last line."""
        step = step or size + 5
        for part in str(text or "").split("\n"):
            for line in (self.renderer.wrap_text(part, wide, font_size=size) if part.strip() else [""]):
                if line and y < 1200:
                    pen(self.renderer, screen, line, (x, y), size=size, colour=colour, bold=bold)
                y += step
        return y

    def _wash(self, screen, r, a=30, edge=False):
        w = pygame.Surface(r.size, pygame.SRCALPHA)
        pygame.draw.rect(w, (140, 84, 30, a), w.get_rect(), border_radius=5)
        screen.blit(w, r)
        if edge:
            pygame.draw.rect(screen, (150, 98, 44), r, 1, border_radius=5)

    def _ink_button(self, screen, r, text, colour=INK, on=True, size=14):
        hot = on and r.collidepoint(pygame.mouse.get_pos())
        w = pygame.Surface(r.size, pygame.SRCALPHA)
        pygame.draw.rect(w, (*colour, 52 if hot else 24), w.get_rect(), border_radius=6)
        pygame.draw.rect(w, (*colour, 210 if on else 80), w.get_rect(), 1, border_radius=6)
        pygame.draw.rect(w, (*colour, 90 if on else 40), w.get_rect().inflate(-6, -6), 1, border_radius=4)
        screen.blit(w, r)
        pen(self.renderer, screen, text, (r.centerx, r.centery - size // 2 - 3), size=size, bold=True, center=True,
            colour=colour if on else INK_FAINT, wide=r.width - 14)

    def _leaf_scroll(self, screen, key, view, body):
        """Draw body(y) inside `view`, scrolled by self.leaf_at[key]. Keeps how tall it was for the wheel and the bar."""
        if not hasattr(self, "leaf_at"):
            self.leaf_at, self.leaf_room, self.leaf_view = {}, {}, {}
        at = max(0, min(self.leaf_at.get(key, 0), self.leaf_room.get(key, 0)))
        was = screen.get_clip()
        screen.set_clip(view)
        end = body(view.y - at)
        tall = end - (view.y - at)
        room = max(0, tall - view.height)
        screen.set_clip(was)
        self.leaf_at[key], self.leaf_room[key], self.leaf_view[key] = min(at, room), room, pygame.Rect(view)
        if room:
            x = view.right + 6
            pygame.draw.line(screen, (176, 148, 110), (x, view.y), (x, view.bottom - 1))
            h = max(26, view.height * view.height // max(1, tall))
            y = view.y + (view.height - h) * at // room
            pygame.draw.rect(screen, (112, 72, 38), (x - 2, y, 5, h), border_radius=2)
        return at

    def _wheel_leaf(self, event):
        """The wheel turns whichever leaf the pointer's over."""
        dy = getattr(event, "precise_y", 0) or event.y
        pos = pygame.mouse.get_pos()
        for key, view in getattr(self, "leaf_view", {}).items():
            if view.inflate(30, 20).collidepoint(pos):
                self.leaf_at[key] = max(0, min(self.leaf_room.get(key, 0), self.leaf_at.get(key, 0) - int(dy * 48)))
                return key
        return None
