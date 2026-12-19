"""Co-op on the map: friends walking about in your zone, and the chat (coop/session.py).

Friends are drawn the way you are (race, gender, look), walking when they move, with their name and level over
their head in co-op blue, and what they're busy with ("in battle", "shopping") under it. They're drawn after the
world, so a friend standing behind a building shows in front of it; that's how you'd want to spot them.

CHAT: Enter opens a line at the bottom of the map, Enter sends, Esc closes. While it's open the map takes no keys,
so typing doesn't walk you about. The last lines fade out after a while and come back whenever the box is open.
"""
import time

import pygame

from ui import theme

NAME_COLOUR = (120, 200, 255)
#: where each friend was drawn this frame, for clicking on them: [(rect, peer id)]
CLICKABLE = []
SYSTEM_COLOUR = (215, 200, 150)
SAY_COLOUR = (235, 235, 240)
SHOW_FOR = 14.0          # seconds a line stays on the map after it's said
LINES = 7


def draw_peers(screen, renderer, tile_renderer, camera, viewport_rect, zone_name):
    from coop.session import get_session
    co = get_session()
    CLICKABLE.clear()
    if not co.peers:
        return
    from ui.sprite_loader import get_npc_sprite, get_walk_sprite, walk_frame_count
    from world.race_registry import sprite_base_path
    ts = tile_renderer.tile_size
    th = int(ts * tile_renderer.npc_sprite_scale)
    font = renderer._get_font("small")
    old = screen.get_clip()
    screen.set_clip(viewport_rect)
    try:
        for p in sorted(co.peers_in(zone_name), key=lambda q: q.draw_y if q.draw_y is not None else q.y):
            if p.draw_x is None:
                continue
            sx, sy = camera.world_to_screen(p.draw_x, p.draw_y, ts)
            sx, sy = int(round(sx + viewport_rect.x)), int(round(sy + viewport_rect.y))
            if sx < viewport_rect.x - 2 * ts or sx > viewport_rect.right + ts or \
                    sy < viewport_rect.y - 3 * ts or sy > viewport_rect.bottom + 2 * ts:
                continue
            base = sprite_base_path(p.race, p.gender, p.variant)
            sprite = None
            if base:
                if p.moving:
                    frames = walk_frame_count(base)
                    if frames:
                        frame = 1 + int(time.monotonic() * 8) % frames
                        sprite = get_walk_sprite(base, p.facing, frame, th)
                if sprite is None:
                    sprite = get_npc_sprite(base, p.facing, tile_height=th)
            top = sy
            if sprite is not None:
                # a soft blue ring at their feet, so a friend never reads as one more townsperson
                ring = pygame.Surface((ts + 8, ts // 2), pygame.SRCALPHA)
                pygame.draw.ellipse(ring, (90, 170, 255, 110), ring.get_rect(), 2)
                screen.blit(ring, (sx - 4, sy + ts - ts // 3))
                bx = sx + (ts - sprite.get_width()) // 2
                by = sy + ts - sprite.get_height()
                screen.blit(sprite, (bx, by))
                top = by
                CLICKABLE.append((pygame.Rect(bx, by - 30, sprite.get_width(), sprite.get_height() + 30), p.id))
            else:
                pygame.draw.rect(screen, NAME_COLOUR, (sx + 4, sy + 4, ts - 8, ts - 8), border_radius=4)
                CLICKABLE.append((pygame.Rect(sx, sy - 30, ts, ts + 30), p.id))
            label = f"{p.name}  {p.level}"
            lw, lh = font.size(label)
            tag = pygame.Surface((lw + 12, lh + 4), pygame.SRCALPHA)
            tag.fill((10, 16, 30, 170))
            screen.blit(tag, (sx + ts // 2 - tag.get_width() // 2, top - lh - 8))
            renderer.draw_text(screen, label, (sx + ts // 2 - lw // 2, top - lh - 6), size="small", color=NAME_COLOUR)
            if p.busy:
                bw = font.size(p.busy)[0]
                renderer.draw_text(screen, p.busy, (sx + ts // 2 - bw // 2, top - 2 * lh - 8), size="small",
                                   color=(200, 200, 210))
    finally:
        screen.set_clip(old)


class ChatBox:
    """The chat line and the recent lines over the bottom of the map."""

    def __init__(self):
        self.open = False
        self.text = ""

    def handle_event(self, event):
        """True when the chat took the event (the map shouldn't see it)."""
        from coop.session import get_session
        co = get_session()
        if not self.open:
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and co.connected:
                self.open = True
                self.text = ""
                pygame.key.start_text_input()
                return True
            return False
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                co.say(self.text)
                self.close()
            elif event.key == pygame.K_ESCAPE:
                self.close()
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            return True
        if event.type == pygame.TEXTINPUT:
            self.text = (self.text + event.text)[:200]
            return True
        if event.type == pygame.KEYUP:
            return False            # let the map hear a key let go, so a key held when the box opened is released
        return event.type in (pygame.TEXTEDITING,)

    def close(self):
        self.open = False
        self.text = ""

    def draw(self, screen, renderer, viewport_rect):
        from coop.session import get_session
        co = get_session()
        now = time.monotonic()
        lines = co.chat[-LINES:] if self.open else [c for c in co.chat[-LINES:] if now - c[0] < SHOW_FOR]
        if not lines and not self.open and not co.connected:
            return
        font = renderer._get_font("small")
        lh = font.get_height() + 2
        x = viewport_rect.x + 10
        # the typing box, or the "Enter to chat" hint, has its own line under the log
        y = viewport_rect.bottom - 12 - (lh + 8 if self.open else (lh + 4 if co.connected else 0)) - lh * len(lines)
        if lines:
            w = max(font.size((f"{n}: " if n else "") + t)[0] for _w, n, t, _k in lines) + 16
            back = pygame.Surface((min(w, viewport_rect.width - 20), lh * len(lines) + 6), pygame.SRCALPHA)
            back.fill((8, 10, 20, 165))
            screen.blit(back, (x - 6, y - 3))
            from ui import frontier_kit as K
            pygame.draw.line(screen, K.GOLD_DIM, (x - 6, y - 3), (x - 7 + back.get_width(), y - 3), 1)
        for when, name, text, kind in lines:
            fade = 1.0 if self.open else max(0.0, min(1.0, (SHOW_FOR - (now - when)) / 3.0))
            if kind == "system":
                renderer.draw_text(screen, text, (x, y), size="small",
                                   color=tuple(int(c * (0.4 + 0.6 * fade)) for c in SYSTEM_COLOUR))
            else:
                renderer.draw_text(screen, f"{name}:", (x, y), size="small", color=NAME_COLOUR)
                nw = font.size(f"{name}: ")[0]
                renderer.draw_text(screen, text, (x + nw, y), size="small",
                                   color=tuple(int(c * (0.4 + 0.6 * fade)) for c in SAY_COLOUR))
            y += lh
        if self.open:
            box = pygame.Rect(x - 6, viewport_rect.bottom - 10 - lh - 6, viewport_rect.width - 20, lh + 8)
            from ui import frontier_kit as K
            K.field(renderer, screen, box, focused=True)
            caret = "|" if int(now * 2) % 2 == 0 else ""
            renderer.draw_text(screen, "Say:", (box.x + 8, box.y + 4), size="small", color=K.GOLD_TEXT)
            renderer.draw_text(screen, f"{self.text}{caret}", (box.x + 8 + font.size("Say: ")[0], box.y + 4),
                               size="small", color=SAY_COLOUR)
        elif co.connected:
            hint = f"Co-op: {co.count} playing   Enter to chat"
            back = pygame.Surface((font.size(hint)[0] + 16, lh + 4), pygame.SRCALPHA)
            back.fill((8, 10, 20, 165))
            screen.blit(back, (x - 6, viewport_rect.bottom - 12 - lh))
            from ui import frontier_kit as K
            pygame.draw.line(screen, K.GOLD_DIM, (x - 6, viewport_rect.bottom - 12 - lh),
                             (x - 7 + back.get_width(), viewport_rect.bottom - 12 - lh), 1)
            renderer.draw_text(screen, f"Co-op: {co.count} playing", (x, viewport_rect.bottom - 10 - lh), size="small",
                               color=K.GOLD_TEXT)
            renderer.draw_text(screen, "Enter to chat", (x + font.size(f"Co-op: {co.count} playing   ")[0],
                                                         viewport_rect.bottom - 10 - lh), size="small",
                               color=theme.TEXT_DIM)
