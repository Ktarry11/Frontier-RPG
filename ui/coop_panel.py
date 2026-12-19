"""The Co-op window, from the in-game menu (coop/session.py, coop/friends.py), in the Frontier look
(ui/frontier_kit.py).

PLAY: host your game, or join a friend's by address (the last one is remembered, and every host you've joined is a
chip you can click); once connected, everyone playing, where they are and what they're doing, with Add Friend.
FRIENDS: your friends, online or when you last saw them, with Join for any friend who hosts, and a row to add one
by name (and their address, if you have it).
"""
import json
from pathlib import Path

import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH
from ui import frontier_kit as K
from ui import theme
from ui.market_widgets import TextBox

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
    W, H = 780, 560

    def __init__(self, renderer):
        self.renderer = renderer
        self.rect = pygame.Rect(SCREEN_WIDTH // 2 - self.W // 2, SCREEN_HEIGHT // 2 - self.H // 2 + 14, self.W, self.H)
        self.tab = "play"
        self.note = None
        self.address = TextBox((0, 0, 300, 32), text=_load_last(), max_len=80, placeholder="for example 100.101.42.7",
                               on_enter=self._join_typed)
        self.add_name = TextBox((0, 0, 200, 30), max_len=40, placeholder="Their character's name")
        self.add_addr = TextBox((0, 0, 220, 30), max_len=80, placeholder="Their address (if they host)")
        self.close_btn = K.KitButton((self.rect.right - 150, self.rect.bottom - 62, 120, 40), "Close")
        self.hits = []                 # (rect, action, arg), rebuilt each frame

    # ------------------------------------------------------------------ actions
    def _join_typed(self):
        self._join(self.address.text)

    def _join(self, address):
        from coop.session import get_session
        err = get_session().join(address)
        self.note = err
        if not err:
            _save_last(address.strip())
            self.address.set(address.strip())
            self.tab = "play"

    def handle_event(self, event):
        """"close" when the window should go."""
        from coop.friends import get_friends
        from coop.session import get_session
        co = get_session()
        boxes = (self.address,) if self.tab == "play" and co.mode in ("off", "joining") else \
            (self.add_name, self.add_addr) if self.tab == "friends" else ()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if any(b.focus for b in boxes):
                for b in boxes:
                    b.focus = False
                return None
            return "close"
        for box in boxes:
            if box.handle(event):
                return None
        if self.close_btn.clicked(event):
            return "close"
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            for rect, action, arg in self.hits:
                if not rect.collidepoint(event.pos):
                    continue
                if action == "tab":
                    self.tab = arg
                elif action == "host":
                    self.note = co.host()
                elif action == "join":
                    self._join(arg)
                elif action == "join_typed":
                    self._join(self.address.text)
                elif action == "leave":
                    co.stop()
                    self.note = None
                elif action == "befriend":
                    get_friends().add(arg)
                    self.note = f"{arg} is on your friends list."
                elif action == "unfriend":
                    get_friends().remove(arg)
                elif action == "add":
                    if get_friends().add(self.add_name.text, self.add_addr.text):
                        self.note = f"{self.add_name.text.strip()} is on your friends list."
                        self.add_name.set("")
                        self.add_addr.set("")
                    else:
                        self.note = "Type their character's name first."
                return None
        return None

    # ------------------------------------------------------------------ drawing
    def _button(self, screen, rect, label, action, arg=None, enabled=True, gold=False):
        b = K.KitButton(rect, label, enabled=enabled, gold=gold)
        b.draw(self.renderer, screen)
        if enabled:
            self.hits.append((b.rect, action, arg))
        return b.rect

    def render(self, screen):
        from coop.session import get_session
        co = get_session()
        r = self.renderer
        self.hits = []
        K.scrim(screen, 120)
        body = K.window(r, screen, self.rect, "Co-op")
        for key, rect in K.tabs(r, screen, [("play", "Play"), ("friends", "Friends")], self.tab, body.x + 8, body.y):
            self.hits.append((rect, "tab", key))
        pygame.draw.line(screen, K.GOLD_DIM, (body.x, body.y + 34), (body.right, body.y + 34), 1)
        status_col = theme.OK if co.connected else (theme.WARN if co.mode == "joining" else theme.TEXT_DIM)
        r.draw_text(screen, co.status, (body.right - 4 - r._get_font("small").size(co.status)[0], body.y + 8),
                    size="small", color=status_col)
        area = pygame.Rect(body.x, body.y + 46, body.width, self.close_btn.rect.y - body.y - 56)
        if self.tab == "play":
            if co.connected:
                self._render_playing(screen, co, area)
            else:
                self._render_start(screen, co, area)
        else:
            self._render_friends(screen, co, area)
        if self.note:
            r.draw_text(screen, self.note, (body.x + 4, self.close_btn.rect.y + 12), size="small", color=theme.WARN)
        self.close_btn.draw(r, screen)

    def _render_start(self, screen, co, area):
        from coop.friends import get_friends
        from coop.session import MAX_PLAYERS, PORT, local_addresses
        r = self.renderer
        half = (area.width - 16) // 2
        host = pygame.Rect(area.x, area.y, half, area.height - 50)
        join = pygame.Rect(host.right + 16, area.y, half, area.height - 50)
        # host
        y = K.card(r, screen, host, title="Host your world")
        for line in r.wrap_text(f"Open your game and up to {MAX_PLAYERS - 1} friends can join. Everyone keeps their "
                                f"own world and save; you'll see each other, talk, trade and group up.",
                                host.width - 28, size="small"):
            r.draw_text(screen, line, (host.x + 14, y), size="small", color=theme.TEXT)
            y += 18
        self._button(screen, pygame.Rect(host.centerx - 90, y + 14, 180, 44), "Host a game", "host",
                     enabled=co.mode == "off", gold=True)
        y += 74
        r.draw_text(screen, "Friends join you at:", (host.x + 14, y), size="small", color=theme.TEXT_DIM)
        y += 22
        f = r._get_font("small")
        for ip in local_addresses()[:3]:
            K.pill(r, screen, pygame.Rect(host.x + 14, y, f.size(ip)[0] + 34, 26), ip)
            y += 32
        # join
        y = K.card(r, screen, join, title="Join a friend")
        r.draw_text(screen, "Their address (or address:port):", (join.x + 14, y), size="small", color=theme.TEXT_DIM)
        self.address.rect = pygame.Rect(join.x + 14, y + 22, join.width - 130, 32)
        self.address.draw(r, screen)
        self._button(screen, pygame.Rect(self.address.rect.right + 8, y + 18, 96, 40),
                     "Joining" if co.mode == "joining" else "Join", "join_typed", enabled=co.mode == "off")
        y += 70
        fr = get_friends()
        hosts = [(x["name"], x["address"]) for x in fr.listing() if x.get("address")]
        known = {n.lower() for n, _a in hosts}
        hosts += [(n.title(), a) for n, a in fr.hosts.items() if n not in known]
        if hosts:
            r.draw_text(screen, "Games you've joined before:", (join.x + 14, y), size="small", color=theme.TEXT_DIM)
            y += 24
            x = join.x + 14
            for name, addr in hosts[:6]:
                label = f"{name}'s game"
                w = f.size(label)[0] + 40
                if x + w > join.right - 10:
                    x, y = join.x + 14, y + 34
                chip = pygame.Rect(x, y, w, 28)
                K.pill(r, screen, chip, label)
                if co.mode == "off":
                    self.hits.append((chip, "join", addr))
                x += w + 8
        tips = ("Over the internet: you both install Tailscale (free), and you join the host's 100.x address.",
                f"On the same Wi-Fi the local address works. The game uses port {PORT}.")
        ty = area.bottom - 40
        for t in tips:
            r.draw_text(screen, t, (area.x + 4, ty), size="small", color=theme.TEXT_DIM)
            ty += 20

    def _render_playing(self, screen, co, area):
        from coop.friends import get_friends
        from coop.session import MAX_PLAYERS, local_addresses
        r = self.renderer
        fr = get_friends()
        box = pygame.Rect(area.x, area.y, area.width, area.height - 56)
        y = K.card(r, screen, box, title=f"Playing now: {co.count} of {MAX_PLAYERS}")
        rows = [("You", None)] + [(p.name, p) for p in sorted(co.peers.values(), key=lambda q: q.name.lower())]
        for name, p in rows:
            row = pygame.Rect(box.x + 10, y, box.width - 20, 40)
            if row.bottom > box.bottom - 6:
                break
            K.card(r, screen, row)
            host = (p is None and co.mode == "host") or (p is not None and p.name == co.host_name)
            r.draw_text(screen, name + ("  (host)" if host else ""), (row.x + 12, row.y + 4),
                        color=theme.OK if p is None else K.FRIEND)
            if p is None:
                look = co._look or {}
                zone = (co._sent_pos or (None,))[0]
                me = f"Level {look.get('level', '')} {look.get('cls', '')}".strip()
                r.draw_text(screen, me + (f"  ·  {zone}" if zone else ""), (row.x + 12, row.y + 22), size="small",
                            color=theme.TEXT_DIM)
            else:
                where = f"Level {p.level} {p.cls}".strip() + "  ·  " + (p.zone or "somewhere") + \
                    (f", {p.busy}" if p.busy else "")
                r.draw_text(screen, where, (row.x + 12, row.y + 22), size="small", color=theme.TEXT_DIM)
                if fr.is_friend(p.name):
                    K.pill(r, screen, pygame.Rect(row.right - 130, row.y + 7, 120, 26), "Friend")
                else:
                    self._button(screen, pygame.Rect(row.right - 140, row.y + 4, 130, 32), "Add friend",
                                 "befriend", p.name)
            y += 46
        self._button(screen, pygame.Rect(area.x, area.bottom - 46, 180, 42), "Leave co-op", "leave")
        if co.mode == "host":
            ips = local_addresses()
            if ips:
                r.draw_text(screen, "Friends join you at: " + ", ".join(ips[:3]), (area.x + 196, area.bottom - 34),
                            size="small", color=theme.OK)

    def _render_friends(self, screen, co, area):
        from coop.friends import ago, get_friends
        r = self.renderer
        fr = get_friends()
        box = pygame.Rect(area.x, area.y, area.width, area.height - 62)
        listing = fr.listing()
        y = K.card(r, screen, box, title=f"Friends ({len(listing)})")
        if not listing:
            for line in r.wrap_text("No friends saved yet. Add someone who's playing with you from the Play tab, or "
                                    "add them below by their character's name.", box.width - 40, size="small"):
                r.draw_text(screen, line, (box.x + 16, y + 6), size="small", color=theme.TEXT_DIM)
                y += 18
        online = {p.name.lower() for p in co.peers.values()}
        for f in listing:
            row = pygame.Rect(box.x + 10, y, box.width - 20, 42)
            if row.bottom > box.bottom - 6:
                break
            K.card(r, screen, row)
            on = f["name"].lower() in online
            r.draw_text(screen, f["name"], (row.x + 12, row.y + 4), color=K.FRIEND)
            state = "Online now" if on else f"Last seen {ago(f.get('seen'))}"
            if f.get("address"):
                state += f"  ·  hosts at {f['address']}"
            r.draw_text(screen, state, (row.x + 12, row.y + 23), size="small", color=theme.OK if on else theme.TEXT_DIM)
            rm = pygame.Rect(row.right - 110, row.y + 5, 100, 32)
            self._button(screen, rm, "Remove", "unfriend", f["name"])
            if f.get("address") and not on and co.mode == "off":
                self._button(screen, pygame.Rect(rm.x - 108, row.y + 5, 100, 32), "Join", "join", f["address"], gold=True)
            y += 48
        add = pygame.Rect(area.x, area.bottom - 54, area.width, 50)
        K.card(r, screen, add)
        r.draw_text(screen, "Add a friend", (add.x + 12, add.y + 16), size="small", color=theme.TEXT_HEADING)
        self.add_name.rect = pygame.Rect(add.x + 110, add.y + 10, 210, 30)
        self.add_addr.rect = pygame.Rect(self.add_name.rect.right + 10, add.y + 10, 230, 30)
        self.add_name.draw(r, screen)
        self.add_addr.draw(r, screen)
        self._button(screen, pygame.Rect(add.right - 110, add.y + 7, 100, 36), "Add", "add")
