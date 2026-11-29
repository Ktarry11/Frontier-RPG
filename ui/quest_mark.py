"""The golden ! on an item that starts a quest (Kyle, 29 Nov 2026: "These items should also have a golden ! in the icon").

One mark, drawn the same everywhere an item's icon is: the gold of a quest giver's !, outlined dark so it reads on any
icon. icon_migration_and_ui.get_item_icon_surface stamps it onto the icon when the item dict carries starts_quest_id;
screens that draw a text box for an item with no icon art call stamp() on the slot instead.
"""
import pygame

_CACHE = {}
GOLD = (255, 210, 40)
DARK = (40, 24, 0)


def mark(height):
    """The ! as a surface about `height` pixels tall."""
    h = max(10, int(height))
    m = _CACHE.get(h)
    if m is None:
        if not pygame.font.get_init():
            pygame.font.init()
        font = pygame.font.Font(None, int(h * 1.45))
        gold = font.render("!", True, GOLD)
        dark = font.render("!", True, DARK)
        m = pygame.Surface((gold.get_width() + 4, gold.get_height() + 4), pygame.SRCALPHA)
        for dx, dy in ((0, 0), (4, 0), (0, 4), (4, 4), (2, 0), (0, 2), (4, 2), (2, 4)):
            m.blit(dark, (dx, dy))
        m.blit(gold, (2, 2))
        _CACHE[h] = m
    return m


def stamp(surface, rect=None):
    """Blit the ! into the top-right corner of rect (or of the whole surface)."""
    r = rect or surface.get_rect()
    m = mark(max(12, r.height * 0.45))
    surface.blit(m, (r.right - m.get_width(), r.y))


def on_icon(icon):
    """A copy of an icon surface with the ! stamped on it."""
    out = icon.copy()
    stamp(out)
    return out
