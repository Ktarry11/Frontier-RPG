"""
The whole combat log of a fight, full screen, scrollable: on the result screen and at the spirit healer after a wipe.

Kyle, 5 Dec 2026, after a playtest wipe in Wailing Caverns ("why was it the second the druid died everyone did"):
"If I had combat log...that'd help. Does it not allow you to see it on a wipe". The result screen had an L toggle,
but it only showed the fight's 3-8 line panel, and once the result was dismissed the log was gone. Now the last fight's
log is kept (GameStateManager.last_combat, stored by CombatScreen as a fight ends) and this viewer reads it anywhere.

Same colours as the live log (ui/combat_log_format.py). Opens at the end of the fight, where a wipe's answer is.
"""
import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH
from ui import theme

LINE_H = 22
MARGIN_X, MARGIN_Y = 70, 46


def snapshot(lines, allies, enemies, title):
    """What a fight leaves behind for the viewer: its log lines and who was on which side (for the colours)."""
    return {"lines": [m for m in lines if isinstance(m, str)], "allies": list(allies), "enemies": list(enemies),
            "title": title}


class CombatLogViewer:
    def __init__(self, renderer):
        self.renderer = renderer
        self.is_open = False
        self._rows = []          # (text, palette, message index, is_continuation)
        self.scroll = 0          # lines up from the end; 0 shows the last lines
        self.title = ""
        self._panel = None

    # ------------------------------------------------------------ open / close
    def open(self, log):
        """log: a snapshot() dict. Wraps once, opens at the end."""
        from ui.combat_log_format import format_message
        log = log or {}
        self.title = log.get("title") or "Combat Log"
        width = SCREEN_WIDTH - 2 * MARGIN_X - 2 * theme.PANEL_PAD - 30
        rows = []
        for i, msg in enumerate(log.get("lines") or []):
            if msg.strip() == "---":
                continue
            palette, lines = format_message(msg, log.get("allies") or (), log.get("enemies") or ())
            first = True
            for raw in lines:
                indent = raw.startswith("    ")
                for k, line in enumerate(self.renderer.wrap_text(raw.strip(), width - (24 if indent else 0)
                                                                 - (18 if not first else 0))):
                    rows.append((line, palette, i, not first or indent or k > 0))
                    first = False
        self._rows = rows
        self.scroll = 0
        self.is_open = True

    def close(self):
        self.is_open = False

    # ------------------------------------------------------------ input
    def _visible(self):
        return max(5, (SCREEN_HEIGHT - 2 * MARGIN_Y - 110) // LINE_H)

    def _max_scroll(self):
        return max(0, len(self._rows) - self._visible())

    def handle_event(self, event):
        """True if the viewer used the event. L or Escape closes it; everything else that scrolls, scrolls."""
        if not self.is_open:
            return False
        page = self._visible() - 2
        if event.type == pygame.MOUSEWHEEL:
            self.scroll += 3 * event.y
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button in (4, 5):
            return True                      # the old-style wheel event: MOUSEWHEEL already scrolled
        elif event.type == pygame.KEYDOWN:
            k = event.key
            if k in (pygame.K_ESCAPE, pygame.K_l):
                self.close()
                return True
            moves = {pygame.K_UP: 1, pygame.K_w: 1, pygame.K_DOWN: -1, pygame.K_s: -1,
                     pygame.K_PAGEUP: page, pygame.K_PAGEDOWN: -page}
            if k in moves:
                self.scroll += moves[k]
            elif k == pygame.K_HOME:
                self.scroll = self._max_scroll()
            elif k == pygame.K_END:
                self.scroll = 0
            else:
                return False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return bool(self._panel and self._panel.collidepoint(event.pos))
        else:
            return False
        self.scroll = max(0, min(self._max_scroll(), self.scroll))
        return True

    # ------------------------------------------------------------ drawing
    def render(self, screen):
        if not self.is_open:
            return
        from ui.combat_log_format import segments
        r = self.renderer
        veil = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        veil.fill((6, 8, 16, 200))
        screen.blit(veil, (0, 0))
        panel = pygame.Rect(MARGIN_X, MARGIN_Y, SCREEN_WIDTH - 2 * MARGIN_X, SCREEN_HEIGHT - 2 * MARGIN_Y)
        self._panel = panel
        r.draw_panel(screen, panel)
        pad = theme.PANEL_PAD
        r.draw_text(screen, self.title, (panel.x + pad + 6, panel.y + pad), size="large", color=theme.TEXT_HEADING)
        n = len({row[2] for row in self._rows})
        count = f"{n} lines"
        r.draw_text(screen, count, (panel.right - pad - 6 - r.font_small.size(count)[0], panel.y + pad + 12),
                    size="small", color=theme.TEXT_DIM)

        vis = self._visible()
        self.scroll = max(0, min(self._max_scroll(), self.scroll))
        start = max(0, len(self._rows) - vis - self.scroll)
        shown = self._rows[start:start + vis]
        x0, y = panel.x + pad + 10, panel.y + pad + 52
        width = panel.width - 2 * pad - 30
        font = r._get_font("normal")
        if not shown:
            r.draw_text(screen, "Nothing was written down for this fight.", (x0, y), color=theme.TEXT_DIM)
        for line, palette, idx, cont in shown:
            if idx % 2 == 0:
                band = pygame.Surface((width, LINE_H), pygame.SRCALPHA)
                band.fill((255, 255, 255, 12))
                screen.blit(band, (x0 - 4, y - 2))
            x = x0 + (18 if cont else 0)
            for text, color in segments(line, palette):
                if text:
                    r.draw_text(screen, text, (x, y), size="normal", color=color)
                    x += font.size(text)[0]
            y += LINE_H

        # the scrollbar: where this window sits in the whole fight
        track = pygame.Rect(panel.right - pad - 10, panel.y + pad + 50, 6, vis * LINE_H)
        pygame.draw.rect(screen, (40, 46, 66), track, border_radius=3)
        if len(self._rows) > vis:
            h = max(24, int(track.height * vis / len(self._rows)))
            top = track.y + int((track.height - h) * (start / max(1, len(self._rows) - vis)))
            pygame.draw.rect(screen, theme.FRAME, (track.x, top, track.width, h), border_radius=3)

        hint = "Mouse wheel, Up/Down or Page Up/Down to scroll.  Home: the start.  End: the last lines.  L or Esc: close"
        r.draw_text(screen, hint, (panel.centerx, panel.bottom - pad - 22), size="small", color=theme.TEXT_DIM,
                    center=True)
