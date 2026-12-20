"""Need/Greed roll windows (coop/rolls.py): one small gold-framed frame per item, stacked down the right.

Each shows the item's icon and name in its rarity colour (its card on hover), a bar running down the time left,
and Need, Greed and Pass. Once you've chosen it says what you chose; when the roll's done it says who won it, for
a few seconds, then goes.
"""
import time

import pygame

from config import SCREEN_WIDTH
from ui import frontier_kit as K
from ui import theme

W, H = 330, 96


class RollFrames:
    def __init__(self):
        self.hits = []              # (rect, rid, choice)
        self._hover = None

    def draw(self, screen, renderer, icons, player, top=110, right=SCREEN_WIDTH - 20, rolls=None):
        from ui.market_widgets import RARITY_COLOUR, draw_icon, draw_tooltip, good_lines
        if rolls is None:
            from coop.rolls import get_rolls
            rolls = get_rolls()
        self.hits = []
        self._hover = None
        now = time.monotonic()
        y = top
        mouse = pygame.mouse.get_pos()
        for rid, m in rolls.showing()[:4]:
            rect = pygame.Rect(right - W, y, W, H)
            K.toast_box(renderer, screen, rect)
            K.frame(screen, rect)
            icon = pygame.Rect(rect.x + 12, rect.y + 12, 44, 44)
            K.slot(screen, icon, lit=True)
            try:
                from world.market import goods as G
                draw_icon(screen, icons, G.unpack(m["good"]), icon, m["rarity"])
            except Exception:                                # noqa: BLE001
                pass
            if icon.collidepoint(mouse):
                self._hover = good_lines(m["good"], player)
            name = m["name"]
            f = renderer._get_font("small")
            while f.size(name)[0] > W - 80 and len(name) > 4:
                name = name[:-2].rstrip() + "."
            renderer.draw_text_shadow(screen, name, (icon.right + 10, rect.y + 10), f,
                                      color=RARITY_COLOUR.get(m["rarity"], theme.TEXT))
            if m["result"]:
                for i, line in enumerate(renderer.wrap_text(m["result"], W - 80, size="small")[:2]):
                    renderer.draw_text(screen, line, (icon.right + 10, rect.y + 34 + i * 18), size="small",
                                       color=K.GOLD_TEXT)
            elif m["pick"]:
                renderer.draw_text(screen, f"You chose {m['pick'].title()}. Waiting for the others.",
                                   (icon.right + 10, rect.y + 34), size="small", color=theme.TEXT_DIM)
            else:
                bx = icon.right + 10
                for label, choice, gold in (("Need", "need", True), ("Greed", "greed", False), ("Pass", "pass", False)):
                    b = K.KitButton((bx, rect.y + 34, 80, 30), label, gold=gold)
                    b.draw(renderer, screen)
                    self.hits.append((b.rect, rid, choice))
                    bx += 84
            # the time left
            left = max(0.0, m["until"] - now) / max(1.0, m["secs"])
            bar = pygame.Rect(rect.x + 12, rect.bottom - 16, W - 24, 6)
            pygame.draw.rect(screen, (14, 16, 26), bar, border_radius=3)
            if not m["result"]:
                fill = bar.copy()
                fill.w = int(bar.w * left)
                pygame.draw.rect(screen, (230, 190, 90) if left > 0.25 else (230, 110, 80), fill, border_radius=3)
            pygame.draw.rect(screen, K.GOLD_DIM, bar, 1, border_radius=3)
            y += H + 8
        if self._hover:
            draw_tooltip(renderer, screen, self._hover, mouse)

    def handle_event(self, event, rolls=None):
        """True when a roll button took the click."""
        if event.type != pygame.MOUSEBUTTONDOWN or getattr(event, "button", 1) != 1:
            return False
        if rolls is None:
            from coop.rolls import get_rolls
            rolls = get_rolls()
        for rect, rid, choice in self.hits:
            if rect.collidepoint(event.pos):
                rolls.pick(rid, choice)
                return True
        return False
