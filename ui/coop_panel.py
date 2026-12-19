"""The Co-op panel, from the in-game menu (coop/session.py).

Host a game, or type a friend's address and join theirs; who's playing and where; Leave. The last address you joined
is remembered (data/saves/coop.json) so the next time it's already in the box.
"""
import json
from pathlib import Path

import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT

REMEMBER = Path("data") / "saves" / "coop.json"


def _load_last():
    try:
        return json.loads(REMEMBER.read_text(encoding="utf-8")).get("last_join", "")
    except (OSError, ValueError):
        return ""


def _save_last(address):
    try:
        REMEMBER.parent.mkdir(parents=True, exist_ok=True)
        REMEMBER.write_text(json.dumps({"last_join": address}), encoding="utf-8")
    except OSError:
        pass


class CoopPanel:
    W, H = 640, 470

    def __init__(self, renderer):
        self.renderer = renderer
        self.address = _load_last()
        self.typing = False
        self.note = None
        x = SCREEN_WIDTH // 2 - self.W // 2
        y = SCREEN_HEIGHT // 2 - self.H // 2
        self.rect = pygame.Rect(x, y, self.W, self.H)
        self.close_btn = pygame.Rect(self.rect.right - 110, self.rect.bottom - 56, 90, 40)
        self.host_btn = pygame.Rect(x + 30, y + 104, 220, 46)
        self.field = pygame.Rect(x + 30, y + 236, 400, 40)
        self.join_btn = pygame.Rect(x + 444, y + 233, 166, 46)
        self.leave_btn = pygame.Rect(x + 30, self.rect.bottom - 56, 200, 40)

    # ------------------------------------------------------------------ input
    def handle_event(self, event):
        """"close" when the panel should go."""
        from coop.session import get_session
        co = get_session()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.typing:
                    self.typing = False
                    return None
                return "close"
            if self.typing:
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    self._join(co)
                elif event.key == pygame.K_BACKSPACE:
                    self.address = self.address[:-1]
                elif event.key == pygame.K_v and pygame.key.get_mods() & (pygame.KMOD_CTRL | pygame.KMOD_META):
                    try:
                        pasted = pygame.scrap.get_text() if hasattr(pygame.scrap, "get_text") else ""
                    except Exception:                       # noqa: BLE001
                        pasted = ""
                    self.address = (self.address + (pasted or "").strip())[:120]
                return None
        if event.type == pygame.TEXTINPUT and self.typing:
            self.address = (self.address + event.text)[:120]
            return None
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            pos = event.pos
            if self.close_btn.collidepoint(pos):
                return "close"
            if co.mode == "off":
                if self.host_btn.collidepoint(pos):
                    err = co.host()
                    self.note = err
                elif self.field.collidepoint(pos):
                    self.typing = True
                    pygame.key.start_text_input()
                elif self.join_btn.collidepoint(pos):
                    self._join(co)
                else:
                    self.typing = False
            elif self.leave_btn.collidepoint(pos):
                co.stop()
                self.note = None
        return None

    def _join(self, co):
        self.typing = False
        err = co.join(self.address)
        self.note = err
        if not err:
            _save_last(self.address.strip())

    # ------------------------------------------------------------------ drawing
    def render(self, screen):
        from coop.session import get_session, local_addresses, MAX_PLAYERS, PORT
        co = get_session()
        r = self.renderer
        pygame.draw.rect(screen, (14, 18, 32), self.rect, border_radius=10)
        pygame.draw.rect(screen, (120, 180, 240), self.rect, 2, border_radius=10)
        r.draw_text(screen, "Co-op", (self.rect.centerx, self.rect.y + 32), size="large",
                    color=(200, 225, 255), center=True)
        r.draw_text(screen, co.status, (self.rect.centerx, self.rect.y + 74), size="small", color=(190, 200, 215),
                    center=True)
        x = self.rect.x + 30
        if co.mode in ("off", "joining"):
            r.draw_button(screen, self.host_btn, "Host a game")
            r.draw_text(screen, f"Up to {MAX_PLAYERS} of you, each in your own world, seeing each other and chatting.",
                        (x, self.host_btn.bottom + 10), size="small", color=(160, 170, 190))
            ips = local_addresses()
            if ips:
                r.draw_text(screen, "Friends join you at: " + ", ".join(ips[:3]), (x, self.host_btn.bottom + 32),
                            size="small", color=(150, 210, 160))
            r.draw_text(screen, "Join a friend's game (their address, or address:port):", (x, self.field.y - 26),
                        size="small", color=(210, 210, 220))
            pygame.draw.rect(screen, (8, 10, 20), self.field, border_radius=6)
            pygame.draw.rect(screen, (120, 180, 240) if self.typing else (80, 90, 110), self.field, 2, border_radius=6)
            caret = "|" if self.typing and pygame.time.get_ticks() // 500 % 2 == 0 else ""
            shown = self.address or ("" if self.typing else "for example 100.101.42.7")
            r.draw_text(screen, shown + caret, (self.field.x + 10, self.field.y + 10), size="small",
                        color=(235, 235, 240) if self.address else (110, 115, 130))
            r.draw_button(screen, self.join_btn, "Joining..." if co.mode == "joining" else "Join")
            tips = ("Over the internet: both install Tailscale (free) and sign in, then join the host's 100.x address.",
                    f"On the same Wi-Fi the local address works. The game uses port {PORT}.")
            for i, t in enumerate(tips):
                r.draw_text(screen, t, (x, self.field.bottom + 22 + i * 22), size="small", color=(150, 160, 180))
        else:
            r.draw_text(screen, f"Playing: {co.count} of {MAX_PLAYERS}", (x, self.rect.y + 104), size="normal",
                        color=(220, 230, 245))
            y = self.rect.y + 140
            me = "You" + (" (host)" if co.mode == "host" else "")
            r.draw_text(screen, me, (x, y), size="small", color=(150, 210, 160))
            y += 26
            for p in sorted(co.peers.values(), key=lambda q: q.name.lower()):
                where = p.zone or "somewhere"
                line = f"{p.name}, level {p.level} {p.cls}".strip() + f"  -  {where}" + (f", {p.busy}" if p.busy else "")
                r.draw_text(screen, line, (x, y), size="small", color=(120, 200, 255))
                y += 24
                if y > self.leave_btn.y - 30:
                    break
            if co.mode == "host":
                ips = local_addresses()
                if ips:
                    r.draw_text(screen, "Friends join you at: " + ", ".join(ips[:3]),
                                (x, self.leave_btn.y - 28), size="small", color=(150, 210, 160))
            r.draw_button(screen, self.leave_btn, "Leave co-op")
        if self.note:
            r.draw_text(screen, self.note, (x, self.close_btn.y - 28), size="small", color=(240, 150, 120))
        r.draw_button(screen, self.close_btn, "Close")
