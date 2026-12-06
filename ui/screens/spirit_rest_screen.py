"""
The screen after a party wipe: the spirit healer's graveyard, where the party wakes and what it cost.

Kyle, 3 Dec 2026, on the spirit healer painting with no screen to sit behind: "Sure." (to a short "you wake at"
screen on the graveyard painting). Before this a wipe was only a toast on the overworld, easy to miss with the
experience it took.

The numbers come from GameStateManager.resolve_wipe (core/game_state.py), which has already charged the price and
moved the party by the time this screen is up; this only shows it. Space, Enter, Escape or the button go back out.

The fight that did it can be read back here (L, or the Combat log button): GameStateManager.last_combat, kept by the
combat screen as the fight ended, shown by ui/combat_log_viewer.py (Kyle, 5 Dec 2026: "Does it not allow you to see it
on a wipe").
"""
import math
import random

import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH
from core.game_states import GameState
from ui import backdrops as _bd
from ui import theme
from ui.screens.base_screen import BaseScreen

#: lighter than the menus' veil: this painting is the screen, not something behind a window
VEIL_ALPHA = 70
#: a moment before input counts, so the click that closed the fight doesn't close this too
INPUT_DELAY = 0.6
PANEL_W = 600


class SpiritRestScreen(BaseScreen):
    def __init__(self, state_manager):
        super().__init__(state_manager)
        self.t = 0.0
        self.button = pygame.Rect(0, 0, 160, 40)
        self.log_button = pygame.Rect(0, 0, 160, 40)
        self._viewer = None
        self._wisps = []
        self._veil = None

    # the screen is built once and reused, so each wipe starts it fresh
    def _fresh(self):
        self.t = 0.0
        self._wisps = [[random.uniform(SCREEN_WIDTH * 0.45, SCREEN_WIDTH), random.uniform(0, SCREEN_HEIGHT),
                        random.uniform(-4, 4), random.uniform(-16, -6), random.uniform(1.5, 3.5),
                        random.uniform(0, 6.28)] for _ in range(36)]

    def _log_viewer(self):
        if self._viewer is None:
            from ui.combat_log_viewer import CombatLogViewer
            self._viewer = CombatLogViewer(self.renderer)
        return self._viewer

    def _open_log(self):
        self._log_viewer().open(getattr(self.state_manager, "last_combat", None))

    def handle_event(self, event):
        if self.t < INPUT_DELAY:
            return
        if self._viewer is not None and self._viewer.is_open:
            self._viewer.handle_event(event)       # L / Escape close it; nothing else leaves while reading
            return
        if event.type == pygame.KEYDOWN and event.key == pygame.K_l:
            self._open_log()
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.log_button.collidepoint(event.pos):
            self._open_log()
            return
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER,
                                                          pygame.K_ESCAPE):
            self._leave()
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.button.collidepoint(event.pos):
            self._leave()

    def _leave(self):
        if self._viewer is not None:
            self._viewer.close()
        self.state_manager.last_wipe = None
        self.state_manager.transition_to(GameState.OVERWORLD)

    def update(self, dt):
        if not self._wisps or getattr(self, "_shown_for", None) is not getattr(self.state_manager, "last_wipe", None):
            self._shown_for = getattr(self.state_manager, "last_wipe", None)
            self._fresh()
        self.t += dt
        for w in self._wisps:
            w[0] += w[2] * dt
            w[1] += w[3] * dt
            if w[1] < -10:
                w[0], w[1] = random.uniform(SCREEN_WIDTH * 0.45, SCREEN_WIDTH), SCREEN_HEIGHT + 10

    # ------------------------------------------------------------ drawing
    def render(self, screen):
        pic = _bd.picture("spirit_rest")
        if pic is None:
            screen.fill(theme.SCREEN_BG)
        else:
            screen.blit(pic, (0, 0))
            if self._veil is None:
                self._veil = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                self._veil.fill((8, 10, 20, VEIL_ALPHA))
            screen.blit(self._veil, (0, 0))
        self._draw_wisps(screen)

        info = getattr(self.state_manager, "last_wipe", None) or {}
        where = info.get("where") or "safety"
        lost = info.get("members") or []
        total = info.get("xp_lost", 0)
        pct = info.get("pct", 15)

        # fade the panel in over the first half second
        fade = min(1.0, self.t / 0.5)
        rows = (len(lost) + 1) // 2
        h = 168 + rows * 22
        panel = pygame.Rect((SCREEN_WIDTH - PANEL_W) // 2, SCREEN_HEIGHT - h - 60, PANEL_W, h)
        layer = pygame.Surface(panel.size, pygame.SRCALPHA)
        local = layer.get_rect()
        self.renderer.draw_panel(layer, local)
        r = self.renderer
        cx = local.centerx
        r.draw_text(layer, "The Party Has Fallen", (cx, 14), color=theme.TEXT_HEADING, size="large", center=True)
        r.draw_text(layer, f"You wake at {where}.", (cx, 58), color=theme.TEXT, center=True)
        r.draw_text(layer, f"Everyone lost {pct}% of their experience this level ({total} in all).", (cx, 82),
                    color=theme.TEXT_DIM, size="small", center=True)
        col_w = (PANEL_W - 60) // 2
        for i, (name, n) in enumerate(lost):
            x = 30 + (i % 2) * col_w
            y = 112 + (i // 2) * 22
            r.draw_text(layer, name, (x, y), color=theme.TEXT, size="small")
            r.draw_text(layer, f"-{n} xp", (x + col_w - 70, y), color=theme.BAD, size="small")
        self.button.size = (160, 40)
        self.log_button.size = (160, 40)
        self.button.center = (cx - 90, h - 34)
        self.log_button.center = (cx + 90, h - 34)
        r.draw_button(layer, self.button, "Rise")
        r.draw_button(layer, self.log_button, "Combat log (L)")
        layer.set_alpha(int(255 * fade))
        screen.blit(layer, panel.topleft)
        # the button's rect in screen space, for clicks
        self.button = self.button.move(panel.x, panel.y)
        self.log_button = self.log_button.move(panel.x, panel.y)
        reading = self._viewer is not None and self._viewer.is_open
        if self.t >= INPUT_DELAY and not reading:
            r.draw_text(screen, "Space to rise.  L to read the fight back.", (SCREEN_WIDTH // 2, panel.bottom + 10),
                        color=theme.TEXT_DIM, size="small", center=True)
        if self._viewer is not None and self._viewer.is_open:
            self._viewer.render(screen)

    def _draw_wisps(self, screen):
        dot = pygame.Surface((14, 14), pygame.SRCALPHA)
        for x, y, _vx, _vy, size, phase in self._wisps:
            a = int(120 + 90 * math.sin(self.t * 1.4 + phase))
            dot.fill((0, 0, 0, 0))
            pygame.draw.circle(dot, (150, 200, 255, max(0, a) // 3), (7, 7), int(size * 2))
            pygame.draw.circle(dot, (210, 235, 255, max(0, a)), (7, 7), int(size))
            screen.blit(dot, (int(x) - 7, int(y) - 7))
