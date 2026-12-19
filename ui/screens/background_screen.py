"""
Background Screen - full-screen 4-tab companion lore view.

Per Kyle: a real "Background" button opening a sub-menu with tabs for a
companion's life Before the integration, their Adjustment immediately
after (how they got used to the world shifting), how they are Now, and
what they want moving Forward - since companions are meant to read as
real fleshed-out people, not flavor-text NPCs.

Data lives on Character.background_sections (see entities/character.py's
get_background_section - "now" falls back to the existing flat
self.backstory when not explicitly written, so every companion authored
before this screen existed already has real content under the "Now" tab
on day one).
"""
import pygame
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui.renderer import Renderer
from config import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_GOLD, COLOR_DARK_GRAY


class BackgroundScreen(BaseScreen):
    """Full-screen 4-tab lore reader for one companion at a time."""

    PANEL_X = 80
    PANEL_Y = 140
    PANEL_WIDTH = SCREEN_WIDTH - 160
    PANEL_HEIGHT = SCREEN_HEIGHT - 260

    TAB_WIDTH = 180
    TAB_HEIGHT = 44
    TAB_GAP = 8

    def __init__(self, state_manager):
        super().__init__(state_manager)
        self.renderer = Renderer()
        self.character = None
        self.return_state = GameState.PARTY
        self.active_tab = "before"
        self._tab_rects = []
        self.scroll = 0            # pixels scrolled down the tab's text (layered backgrounds run long at Sworn)
        self._max_scroll = 0

    def set_subject(self, character, return_state=None):
        self.character = character
        self.active_tab = "before"
        self.scroll = 0
        if return_state is not None:
            self.return_state = return_state

    def _close(self):
        self.state_manager.transition_to(self.return_state or GameState.PARTY)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self._close()
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            close_rect = pygame.Rect(SCREEN_WIDTH - 120, 20, 100, 40)
            if close_rect.collidepoint(event.pos):
                self._close()
                return
            for key, rect in self._tab_rects:
                if rect.collidepoint(event.pos):
                    self.active_tab = key
                    self.scroll = 0
                    return
        if event.type == pygame.MOUSEWHEEL:
            self.scroll = max(0, min(self._max_scroll, self.scroll - event.y * 40))
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_DOWN, pygame.K_UP):
            step = 40 if event.key == pygame.K_DOWN else -40
            self.scroll = max(0, min(self._max_scroll, self.scroll + step))

    def update(self, dt):
        pass

    def render(self, screen):
        # a painted room behind it and their portrait beside the words (Kyle, 11 Dec 2026: the screen felt empty)
        from ui import backdrops as _bd
        _bd.fill(screen, _bd.talk_for(self), (18, 18, 24))

        if self.character is None:
            msg = "No companion selected."
            self.renderer.draw_text(screen, msg,
                (SCREEN_WIDTH // 2 - self.renderer.font_normal.size(msg)[0] // 2, SCREEN_HEIGHT // 2),
                color=COLOR_DARK_GRAY)
            return

        title = f"{self.character.name}'s Background"
        self.renderer.draw_text(
            screen, title,
            (SCREEN_WIDTH // 2 - self.renderer.font_large.size(title)[0] // 2, 30),
            color=(200, 200, 100), size="large")

        close_rect = pygame.Rect(SCREEN_WIDTH - 120, 20, 100, 40)
        self.renderer.draw_button(screen, close_rect, "Close (Esc)")

        self._render_tabs(screen)
        self._render_content(screen)

    def _render_tabs(self, screen):
        self._tab_rects = []
        from entities.character import Character
        keys = Character.BACKGROUND_SECTION_KEYS
        labels = Character.BACKGROUND_SECTION_LABELS

        total_w = len(keys) * self.TAB_WIDTH + (len(keys) - 1) * self.TAB_GAP
        start_x = SCREEN_WIDTH // 2 - total_w // 2
        y = self.PANEL_Y - self.TAB_HEIGHT - 12

        for i, key in enumerate(keys):
            rect = pygame.Rect(start_x + i * (self.TAB_WIDTH + self.TAB_GAP), y,
                               self.TAB_WIDTH, self.TAB_HEIGHT)
            is_active = key == self.active_tab
            has_content = bool(self.character.get_background_section(key))
            color = (40, 60, 90) if is_active else (32, 32, 40)
            text_color = COLOR_GOLD if is_active else (COLOR_WHITE if has_content else COLOR_DARK_GRAY)
            self.renderer.draw_button(screen, rect, labels[key], color=color, text_color=text_color)
            self._tab_rects.append((key, rect))

    def _render_content(self, screen):
        panel = pygame.Rect(self.PANEL_X, self.PANEL_Y, self.PANEL_WIDTH, self.PANEL_HEIGHT)
        shade = pygame.Surface(panel.size, pygame.SRCALPHA)
        shade.fill((16, 17, 26, 215))
        screen.blit(shade, panel.topleft)
        pygame.draw.rect(screen, (130, 112, 72), panel, 2)
        text_x = panel.x + 24
        rid = getattr(self.character, "recruit_id", None)
        portrait = None
        if rid:
            from ui.recruit_portrait import get_recruit_portrait
            portrait = get_recruit_portrait(rid, 260)
        if portrait is not None:
            px, py = panel.x + 20, panel.y + 20
            screen.blit(portrait, (px, py))
            pygame.draw.rect(screen, (130, 112, 72), (px - 2, py - 2, portrait.get_width() + 4,
                                                       portrait.get_height() + 4), 2)
            text_x = px + portrait.get_width() + 28

        text = self.character.get_background_section(self.active_tab)
        if not text:
            placeholder = "Not yet written."
            self.renderer.draw_text(screen, placeholder,
                                    (text_x, panel.y + 24),
                                    font_size=16, color=COLOR_DARK_GRAY)
            return

        # what's still to learn about them (Kyle, 19 Dec 2026: more opens up the better you know them)
        nxt = self.character.background_next_stage(self.active_tab)
        hint = None
        if nxt:
            from world.bond_manager import STAGE_NAMES
            hint = f"There's more to hear once you reach {STAGE_NAMES.get(nxt, nxt.title())}."
        width = panel.right - 24 - text_x
        clip = pygame.Rect(text_x, panel.y + 12, panel.right - 12 - text_x, panel.height - 24)
        old_clip = screen.get_clip()
        screen.set_clip(clip)
        top = panel.y + 24 - self.scroll
        end = self._draw_wrapped(screen, text, text_x, top, width)
        if hint:
            end = self._draw_wrapped(screen, hint, text_x, end + 4, width, font_size=15, color=(150, 140, 110))
        screen.set_clip(old_clip)
        self._max_scroll = max(0, (end + self.scroll) - (panel.bottom - 12))
        if self._max_scroll:
            # a thin bar on the right so it's plain the text goes on
            frac = clip.height / (clip.height + self._max_scroll)
            bar_h = max(30, int(clip.height * frac))
            bar_y = clip.y + int((clip.height - bar_h) * (self.scroll / self._max_scroll))
            pygame.draw.rect(screen, (90, 84, 64), (panel.right - 10, clip.y, 4, clip.height))
            pygame.draw.rect(screen, (200, 180, 120), (panel.right - 10, bar_y, 4, bar_h))

    def _draw_wrapped(self, screen, text, x, y, max_width, font_size=17, line_height=26, color=COLOR_WHITE):
        """Real word wrap, measured and drawn with the SAME font (the
        exact bug this screen exists partly to avoid repeating - see
        party_screen.py's _draw_wrapped fix from this same session, where
        measuring against one font and drawing with another silently
        resolved to the wrong font entirely and ran text off the panel).
        Paragraphs (blank-line-separated in the source text) get extra
        vertical space between them so longer background pieces don't
        read as one dense wall of text.
        """
        font = self.renderer._get_font(font_size=font_size)
        paragraphs = text.split("\n\n") if "\n\n" in text else [text]
        for para in paragraphs:
            words = para.split()
            line = ""
            for word in words:
                candidate = f"{line} {word}".strip()
                if font.size(candidate)[0] > max_width and line:
                    self.renderer.draw_text(screen, line, (x, y), font_size=font_size, color=color)
                    y += line_height
                    line = word
                else:
                    line = candidate
            if line:
                self.renderer.draw_text(screen, line, (x, y), font_size=font_size, color=color)
                y += line_height
            y += 14  # paragraph gap
        return y
