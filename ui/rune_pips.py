"""Runemaster's runes as pips, each in its element's colour, oldest on the left (combat/rune_elements.py)."""
import pygame


def draw_rune_pips(screen, char, rect):
    from combat.rune_elements import COLOURS
    els = list(getattr(char, "rune_elements", None) or [])
    try:
        n_max = int(char.get_resource_max("runes"))
        held = int(char.get_resource("runes"))
    except Exception:                                          # noqa: BLE001
        n_max, held = 4, len(els)
    n_max = max(1, n_max)
    gap = 4
    w = (rect.width - gap * (n_max - 1)) // n_max
    for k in range(n_max):
        r = pygame.Rect(rect.x + k * (w + gap), rect.y, w, rect.height)
        if k < held:
            col = COLOURS.get(els[k] if k < len(els) else None, (170, 150, 220))
            pygame.draw.rect(screen, col, r, border_radius=3)
        else:
            pygame.draw.rect(screen, (34, 30, 40), r, border_radius=3)
        pygame.draw.rect(screen, (90, 80, 100), r, 1, border_radius=3)
