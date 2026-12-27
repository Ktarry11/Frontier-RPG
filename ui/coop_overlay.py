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
#: linked gear, recipes and professions in the lines drawn this frame, for clicking: [(rect, link, who)]
LINK_HITS = []


def _riding(rider, mount, ts, moving):
    """A friend on their mount, as one picture: the rider sits at the saddle with the legs hidden, as on your own map
    (ui/tilemap_renderer)."""
    import math
    art, seat, across = mount
    show = max(1, int(rider.get_height() * 0.74))
    saddle = art.get_height() - int(art.get_height() * seat)          # down from the top of the mount
    left = int(art.get_width() * across) - rider.get_width() // 2
    x0, y0 = min(0, left), min(0, saddle - show)
    bob = int(round(abs(math.sin(time.monotonic() * 9)) * ts * 0.08)) if moving else 0
    # as wide on both sides of the middle, so the tile's middle stays the mount's middle
    half = max(art.get_width() / 2, art.get_width() / 2 - x0, left + rider.get_width() - art.get_width() / 2)
    out = pygame.Surface((int(2 * half) + 2, art.get_height() - y0 + bob), pygame.SRCALPHA)
    ox = out.get_width() // 2 - art.get_width() // 2
    out.blit(art, (ox, -y0))
    out.blit(rider, (ox + left, saddle - show - y0), pygame.Rect(0, 0, rider.get_width(), show))
    return out


def draw_peers(screen, renderer, tile_renderer, camera, viewport_rect, zone_name):
    from coop.session import get_session
    co = get_session()
    CLICKABLE.clear()
    if not co.peers:
        return
    from ui.sprite_loader import get_form_sprite, get_mount_sprite, get_npc_sprite, get_walk_sprite, walk_frame_count
    from world.collection import worn_picture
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
            # Kyle, 27 Dec 2026: a druid in Bear Form can wear a creature skin, and a friend ought to see it too
            mount = get_mount_sprite(p.worn["mount"], p.facing, ts) if p.worn.get("mount") else None
            worn = worn_picture(p.worn, p.facing)
            if worn:
                sprite = get_form_sprite(*worn, th)
            if base and sprite is None:
                if p.moving and mount is None:
                    frames = walk_frame_count(base)
                    if frames:
                        frame = 1 + int(time.monotonic() * 8) % frames
                        sprite = get_walk_sprite(base, p.facing, frame, th)
                if sprite is None:
                    sprite = get_npc_sprite(base, p.facing, tile_height=th)
            if sprite is not None and mount is not None:
                sprite = _riding(sprite, mount, ts, p.moving)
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
        self.links = []              # links put in the line being typed (coop/links.py)
        self.picker = None           # ui/coop_links.LinkPicker, from the Link button
        self.card = None             # ui/coop_links.LinkCard, from clicking a link in a line
        self.link_btn = None
        self.note = None
        self.sm = None               # the state manager (the overworld sets it), for the player and the icons

    def _player(self):
        return getattr(self.sm, "player", None)

    def _put(self, link):
        from coop.links import MAX_LINKS
        if len(self.links) >= MAX_LINKS:
            self.note = f"A line holds {MAX_LINKS} links at most."
            return
        tag = f"[{link['label']}]"
        if self.text and not self.text.endswith(" "):
            self.text += " "
        self.text = (self.text + tag + " ")[:200]
        if tag in self.text:
            self.links.append(link)

    def _link_event(self, event):
        """Clicks and keys for the picker, a card, the Link button and links in lines. True when taken."""
        if self.card is not None:
            res = self.card.handle_event(event)
            if res == "close":
                self.card = None
                return True
            return bool(res)
        if self.picker is not None:
            res = self.picker.handle_event(event)
            if isinstance(res, tuple):
                self._put(res[1])
                self.picker = None
                return True
            if res == "close":
                self.picker = None
                return True
            return bool(res)
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            if self.open and self.link_btn is not None and self.link_btn.collidepoint(event.pos):
                player = self._player()
                if player is not None:
                    from ui.coop_links import LinkPicker
                    self.picker = LinkPicker(player, (640, 330))
                return True
            for rect, link, who in LINK_HITS:
                if rect.collidepoint(event.pos):
                    from ui.coop_links import LinkCard
                    self.card = LinkCard(link, who, self._player(), event.pos, sm=self.sm)
                    return True
        return False

    def handle_event(self, event):
        """True when the chat took the event (the map shouldn't see it)."""
        from coop.session import get_session
        co = get_session()
        if self._link_event(event):
            return True
        if not self.open:
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and co.connected:
                self.open = True
                self.text = ""
                pygame.key.start_text_input()
                return True
            return False
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                co.say(self.text, self.links)
                self.close()
            elif event.key == pygame.K_ESCAPE:
                self.close()
            elif event.key == pygame.K_BACKSPACE:
                self._backspace()
            return True
        if event.type == pygame.TEXTINPUT:
            self.text = (self.text + event.text)[:200]
            return True
        if event.type == pygame.KEYUP:
            return False            # let the map hear a key let go, so a key held when the box opened is released
        return event.type in (pygame.TEXTEDITING,)

    def _backspace(self):
        """A link goes in one press: backspace at the end of "[name]" (or "[name] ") takes the whole tag."""
        stripped = self.text.rstrip(" ")
        for link in reversed(self.links):
            tag = f"[{link['label']}]"
            if stripped.endswith(tag):
                self.text = stripped[:-len(tag)]
                self.links.remove(link)
                return
        self.text = self.text[:-1]
        self.links = [ln for ln in self.links if f"[{ln['label']}]" in self.text]

    @staticmethod
    def _draw_spans(screen, renderer, font, text, links, x, y, fade, who):
        """Text with its links in their colours; who: the sender, so the links can be clicked (None: not).
        Returns where the text ends."""
        from coop.links import colour, spans
        dim = 0.4 + 0.6 * fade
        for piece, link in spans(text, links):
            col = tuple(int(c * dim) for c in (colour(link) if link else SAY_COLOUR))
            if link is not None:
                renderer.draw_text_shadow(screen, piece, (x, y), font, color=col)
            else:
                renderer.draw_text(screen, piece, (x, y), size="small", color=col)
            w = font.size(piece)[0]
            if link is not None and who is not None:
                LINK_HITS.append((pygame.Rect(x, y - 1, w, font.get_height() + 2), link, who))
            x += w
        return x

    def draw_overlays(self, screen, renderer):
        """The picker and a link's card, over everything else on the map."""
        icons = getattr(self.sm, "icon_ui_helper", None)
        if self.picker is not None:
            self.picker.render(screen, renderer, icons)
        if self.card is not None:
            self.card.render(screen, renderer)

    def close(self):
        self.open = False
        self.text = ""
        self.links = []
        self.note = None

    def draw(self, screen, renderer, viewport_rect):
        from coop.session import get_session
        co = get_session()
        now = time.monotonic()
        LINK_HITS.clear()
        self.link_btn = None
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
        for line in lines:
            when, name, text, kind = line
            fade = 1.0 if self.open else max(0.0, min(1.0, (SHOW_FOR - (now - when)) / 3.0))
            if kind == "system":
                renderer.draw_text(screen, text, (x, y), size="small",
                                   color=tuple(int(c * (0.4 + 0.6 * fade)) for c in SYSTEM_COLOUR))
            else:
                renderer.draw_text(screen, f"{name}:", (x, y), size="small", color=NAME_COLOUR)
                who = "You" if name == co._name else name
                self._draw_spans(screen, renderer, font, text, getattr(line, "links", ()), x + font.size(f"{name}: ")[0],
                                 y, fade, who)
            y += lh
        if self.open:
            box = pygame.Rect(x - 6, viewport_rect.bottom - 10 - lh - 6, viewport_rect.width - 20, lh + 8)
            from ui import frontier_kit as K
            self.link_btn = pygame.Rect(box.right - 74, box.y - 1, 74, box.height + 2)
            box.width -= 80
            K.field(renderer, screen, box, focused=True)
            renderer.draw_text(screen, "Say:", (box.x + 8, box.y + 4), size="small", color=K.GOLD_TEXT)
            end = self._draw_spans(screen, renderer, font, self.text, self.links,
                                   box.x + 8 + font.size("Say: ")[0], box.y + 4, 1.0, None)
            if int(now * 2) % 2 == 0:
                renderer.draw_text(screen, "|", (end, box.y + 4), size="small", color=SAY_COLOUR)
            K.KitButton(self.link_btn, "Link").draw(renderer, screen)
            if self.note:
                renderer.draw_text(screen, self.note, (box.x, box.y - lh - 2), size="small", color=theme.WARN)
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
