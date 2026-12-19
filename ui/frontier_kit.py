"""The Frontier look, in one place: the ornate kit (assets/ui/ornate, Kyle's sheet of 18 Dec 2026) on top of the
Frontier Dark panel (Renderer.draw_panel). Kyle, 19 Dec 2026, on co-op: "It doesn't just need to work, it needs to
look nice too. The Frontier aesthetic."

    window(...)    a navy gradient body, gold rails, filigree corners, a header plate with the title, and the crest
    KitButton      a navy plate button with a gold rim, warm text, a glow on hover, dimmed when disabled
    tabs(...)      the gold and silver tab plates
    pill(...)      the gold pill, for a chip of text or money
    slot(...)      an item slot, dark with a gold keyline
    rows / cards   inset panels for lists

Every piece falls back to the plain Frontier Dark look if a piece of art is missing, so nothing ever draws blank.
"""
import pygame

from ui import theme

_CACHE = {}
GOLD = (214, 180, 96)
GOLD_DIM = (150, 118, 56)
GOLD_TEXT = (255, 222, 140)
NAVY_TEXT = (226, 228, 238)
FRIEND = (132, 196, 240)          # a co-op friend's name: the steel blue of the kit's gems


def orn(name, w=None, h=None, flip=(False, False)):
    """A piece of the ornate kit, scaled and cached; None if the art is missing."""
    key = (name, w, h, flip)
    if key not in _CACHE:
        try:
            img = pygame.image.load(f"assets/ui/ornate/{name}.png").convert_alpha()
            if w or h:
                sw, sh = img.get_size()
                w2 = w or int(sw * h / sh)
                h2 = h or int(sh * w / sw)
                img = pygame.transform.smoothscale(img, (max(1, w2), max(1, h2)))
            if any(flip):
                img = pygame.transform.flip(img, *flip)
            _CACHE[key] = img
        except Exception:                                   # noqa: BLE001
            _CACHE[key] = None
    return _CACHE[key]


def plate(screen, name, rect, edge=24):
    """Stretch a plate to any width without squashing its ends."""
    src = orn(name, h=rect.height)
    if src is None:
        return False
    sw = src.get_width()
    e = min(edge, sw // 3, rect.width // 2)
    screen.blit(src, rect.topleft, pygame.Rect(0, 0, e, rect.height))
    mid = src.subsurface(pygame.Rect(e, 0, max(1, sw - 2 * e), rect.height))
    screen.blit(pygame.transform.smoothscale(mid, (max(1, rect.width - 2 * e), rect.height)), (rect.x + e, rect.y))
    screen.blit(src, (rect.right - e, rect.y), pygame.Rect(sw - e, 0, e, rect.height))
    return True


def scrim(screen, alpha=165):
    s = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
    s.fill((6, 6, 12, alpha))
    screen.blit(s, (0, 0))


def frame(screen, rect, corner=None):
    """Gold rails and a filigree corner at each corner."""
    corner = corner or max(30, min(64, rect.width // 6, rect.height // 4))
    inner = rect.inflate(-6, -6)
    pygame.draw.rect(screen, (96, 72, 32), inner, 3, border_radius=4)
    pygame.draw.rect(screen, (196, 156, 72), inner, 1, border_radius=4)
    for fx, fy, pos in ((False, False, rect.topleft), (True, False, (rect.right - corner, rect.y)),
                        (False, True, (rect.x, rect.bottom - corner)),
                        (True, True, (rect.right - corner, rect.bottom - corner))):
        img = orn("corner", corner, corner, (fx, fy))
        if img is not None:
            screen.blit(img, pos)


def title_font(renderer, size=22):
    return renderer.bold(size) if hasattr(renderer, "bold") else renderer._get_font(font_size=size)


def window(renderer, screen, rect, title=None, crest=True, subtitle=None):
    """A Frontier window. Returns the rect content should go in (below the header)."""
    renderer.draw_panel(screen, rect, studs=False)
    frame(screen, rect)
    top = rect.y + 18
    if title:
        f = title_font(renderer, 22)
        tw = f.size(title)[0]
        hp = pygame.Rect(0, 0, max(260, tw + 110), 46)
        hp.midtop = (rect.centerx, rect.y - 14)
        if crest:
            c = orn("crest", h=40)
            if c is not None:
                screen.blit(c, c.get_rect(midbottom=(rect.centerx, hp.y + 12)))
        if not plate(screen, "header_plate", hp, edge=40):
            renderer.draw_panel(screen, hp)
        renderer.draw_text_shadow(screen, title, hp.center, f, color=GOLD_TEXT, center=True)
        top = hp.bottom + 8
    if subtitle:
        renderer.draw_text(screen, subtitle, (rect.centerx, top), size="small", color=theme.TEXT_DIM, center=True)
        top += 22
    return pygame.Rect(rect.x + 22, top, rect.width - 44, rect.bottom - top - 18)


def card(renderer, screen, rect, selected=False, title=None):
    """An inset card inside a window (a list row, a section)."""
    renderer.draw_panel(screen, rect, inset=True, selected=selected, studs=False)
    if title:
        renderer.draw_text(screen, title, (rect.x + 12, rect.y + 8), size="small", color=theme.TEXT_HEADING)
        pygame.draw.line(screen, GOLD_DIM, (rect.x + 10, rect.y + 28), (rect.right - 10, rect.y + 28), 1)
        return rect.y + 34
    return rect.y + 8


def slot(screen, rect, lit=False):
    pygame.draw.rect(screen, (12, 14, 24), rect, border_radius=4)
    pygame.draw.rect(screen, GOLD if lit else theme.FRAME_INNER, rect, 1, border_radius=4)


def pill(renderer, screen, rect, label=None, colour=None):
    """The gold pill; returns the rect."""
    if not plate(screen, "pill", rect, edge=30):
        pygame.draw.rect(screen, (120, 86, 30), rect, border_radius=rect.height // 2)
        pygame.draw.rect(screen, GOLD, rect, 1, border_radius=rect.height // 2)
    if label:
        renderer.draw_text_shadow(screen, label, rect.center, renderer._get_font("small"),
                                  color=colour or (255, 246, 222), center=True)
    return rect


def tabs(renderer, screen, items, active, x, y, h=32):
    """[(key, label)] as tab plates; returns [(key, rect)]."""
    f = renderer._get_font(font_size=15)
    out = []
    for key, label in items:
        w = f.size(label)[0] + 44
        r = pygame.Rect(x, y, w, h)
        on = key == active
        if not plate(screen, "tab_active" if on else "tab_inactive", r, edge=26):
            renderer.draw_panel(screen, r, selected=on, studs=False)
        renderer.draw_text_shadow(screen, label, r.center, f, color=GOLD_TEXT if on else (190, 192, 205),
                                  center=True)
        out.append((key, r))
        x += w + 4
    return out


class KitButton:
    """A plate button (same API as ui.market_widgets.Button)."""

    def __init__(self, rect, label, enabled=True, gold=False):
        self.rect = pygame.Rect(rect)
        self.label = label
        self.enabled = enabled
        self.gold = gold                    # the gold pill instead of the navy plate (the one action that matters)

    def clicked(self, event):
        return (self.enabled and event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1
                and self.rect.collidepoint(event.pos))

    def draw(self, renderer, screen):
        hover = self.enabled and self.rect.collidepoint(pygame.mouse.get_pos())
        drawn = plate(screen, "pill" if self.gold else "button", self.rect, edge=26 if self.gold else 22)
        if not drawn:
            renderer.draw_button(screen, self.rect, self.label)
            return
        if hover:
            glow = pygame.Surface(self.rect.size, pygame.SRCALPHA)
            glow.fill((255, 230, 160, 28))
            screen.blit(glow, self.rect.topleft, special_flags=pygame.BLEND_RGBA_ADD)
        if not self.enabled:
            shade = pygame.Surface(self.rect.size, pygame.SRCALPHA)
            shade.fill((0, 0, 0, 120))
            screen.blit(shade, self.rect.topleft)
        f = renderer._get_font(font_size=15)
        col = (255, 246, 222) if self.gold else (GOLD_TEXT if hover else NAVY_TEXT)
        if not self.enabled:
            col = theme.TEXT_DISABLED
        renderer.draw_text_shadow(screen, self.label, (self.rect.centerx, self.rect.centery + 1), f, color=col,
                                  center=True)


def field(renderer, screen, rect, focused=False):
    """The well a text box sits in."""
    pygame.draw.rect(screen, (8, 10, 18), rect, border_radius=5)
    pygame.draw.rect(screen, GOLD if focused else theme.FRAME_INNER, rect, 1, border_radius=5)


def toast_box(renderer, screen, rect):
    """A small floating box (a menu, a banner): Frontier Dark with the gold keyline and no corners."""
    renderer.draw_panel(screen, rect, studs=True)
