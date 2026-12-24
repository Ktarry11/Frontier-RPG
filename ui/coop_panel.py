"""The Co-op window, from the in-game menu (coop/session.py, coop/friends.py), in the Frontier look
(ui/frontier_kit.py).

PLAY: host your game, or join a friend's by address (the last one is remembered, and every host you've joined is a
chip you can click); once connected, everyone playing, where they are and what they're doing, with Inspect and Add
Friend.
FRIENDS: your friends, online or when you last saw them, with Join for any friend who hosts, and a row to add one
by name (and their address, if you have it).
LEADERBOARD: you, everyone here and every friend whose numbers you've seen, ranked by level, achievement points,
collection, gold or deepest Unmapped depth (click a heading to rank by it), the top three with medals. Its
"Festival games" view sets your best at each festival game beside your group mates' (coop/festival.py).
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


def _fit(font, text, width):
    """The text, cut with an ellipsis if the font runs it past the width (a few wings have very long names)."""
    if font.size(text)[0] <= width:
        return text
    while text and font.size(text.rstrip() + "...")[0] > width:
        text = text[:-1]
    return text.rstrip() + "..."


class CoopPanel:
    W, H = 780, 560

    BOARD = (("level", "Level"), ("ach", "Achievements"), ("col", "Collection"), ("copper", "Gold"),
             ("depth", "Unmapped"))
    MEDALS = ((255, 214, 120), (205, 214, 226), (214, 150, 96))

    def __init__(self, renderer, sm=None):
        self.renderer = renderer
        self.sm = sm
        self.inspect = None
        self.rank_by = "level"
        self.board_view = "standings"     # or "festival": your group's festival game bests (coop/festival.py)
        self.fest_by = "archery"
        self.speed_run = None             # the run picked on the Speed runs view (world/speedruns.py)
        self.speed_by = "solo"
        self.speed_scroll = 0
        self.speed_list = None            # the run list's rect, for the wheel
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
        if self.inspect is not None:
            if self.inspect.handle_event(event) == "close":
                self.inspect = None
            return None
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
        if event.type == pygame.MOUSEWHEEL and self.tab == "board" and self.board_view == "speed" and \
                self.speed_list is not None and self.speed_list.collidepoint(pygame.mouse.get_pos()):
            self.speed_scroll = max(0, self.speed_scroll - event.y)
            return None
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
                elif action == "inspect":
                    p = co.peer_named(arg)
                    if p is not None:
                        from ui.coop_inspect import InspectWindow
                        self.inspect = InspectWindow(p, self.sm)
                elif action == "invite":
                    p = co.peer_named(arg)
                    if p is not None:
                        from coop.group import get_groups
                        self.note = get_groups().invite(p)
                elif action == "gleave":
                    from coop.group import get_groups
                    self.note = get_groups().leave()
                elif action == "rank":
                    self.rank_by = arg
                elif action == "bview":
                    self.board_view = arg
                elif action == "frank":
                    self.fest_by = arg
                elif action == "speedrun":
                    self.speed_run = arg
                elif action == "srank":
                    self.speed_by = arg
                elif action == "befriend":
                    get_friends().add(arg)
                    self.note = f"{arg} is on your friends list."
                elif action == "unfriend":
                    get_friends().remove(arg)
                elif action == "pullback":
                    from coop.crafting import get_crafts
                    self.note = get_crafts().pull_back(arg)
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
        for key, rect in K.tabs(r, screen, [("play", "Play"), ("friends", "Friends"), ("board", "Leaderboard")],
                                self.tab, body.x + 8, body.y):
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
        elif self.tab == "board":
            self._render_board(screen, co, area)
        else:
            self._render_friends(screen, co, area)
        if self.note:
            r.draw_text(screen, self.note, (body.x + 4, self.close_btn.rect.y + 12), size="small", color=theme.WARN)
        self.close_btn.draw(r, screen)
        if self.inspect is not None:
            self.inspect.render(screen, r, getattr(self.sm, "icon_ui_helper", None))

    def _render_start(self, screen, co, area):
        from coop.friends import get_friends
        from coop.session import MAX_PLAYERS, PORT, local_addresses
        r = self.renderer
        half = (area.width - 16) // 2
        host = pygame.Rect(area.x, area.y, half, area.height - 50)
        join = pygame.Rect(host.right + 16, area.y, half, area.height - 50)
        # host
        y = K.card(r, screen, host, title="Host your world")
        for line in r.wrap_text(f"Host your game and up to {MAX_PLAYERS - 1} friends can join. Everyone keeps their "
                                f"own world and save.",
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
        from coop.group import get_groups
        g = get_groups().mine()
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
                if g:
                    K.pill(r, screen, pygame.Rect(row.right - 130, row.y + 7, 120, 26),
                           "Leader" if g["leader"] == co.id else "Group")
                look = co._look or {}
                from world.town.visit import where_label
                zone = where_label((co._sent_pos or (None,))[0], co._name)
                me = f"Level {look.get('level', '')} {look.get('cls', '')}".strip()
                r.draw_text(screen, me + (f"  ·  {zone}" if zone else ""), (row.x + 12, row.y + 22), size="small",
                            color=theme.TEXT_DIM)
            else:
                where = f"Level {p.level} {p.cls}".strip() + "  ·  " + (p.where or "somewhere") + \
                    (f", {p.busy}" if p.busy else "")
                r.draw_text(screen, where, (row.x + 12, row.y + 22), size="small", color=theme.TEXT_DIM)
                if fr.is_friend(p.name):
                    K.pill(r, screen, pygame.Rect(row.right - 130, row.y + 7, 120, 26), "Friend")
                else:
                    self._button(screen, pygame.Rect(row.right - 140, row.y + 4, 130, 32), "Add friend",
                                 "befriend", p.name)
                self._button(screen, pygame.Rect(row.right - 254, row.y + 4, 106, 32), "Inspect", "inspect",
                             p.name)
                if g and p.id in g["members"]:
                    K.pill(r, screen, pygame.Rect(row.right - 362, row.y + 7, 100, 26),
                           "Leader" if p.id == g["leader"] else "Group")
                else:
                    self._button(screen, pygame.Rect(row.right - 368, row.y + 4, 106, 32), "Invite", "invite", p.name)
            y += 46
        self._button(screen, pygame.Rect(area.x, area.bottom - 46, 180, 42), "Leave co-op", "leave")
        if g:
            self._button(screen, pygame.Rect(area.right - 180, area.bottom - 46, 180, 42), "Leave group", "gleave")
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
        # craft requests you've sent that haven't come back, each with Pull back (coop/crafting.py)
        try:
            from coop.crafting import get_crafts
            sent = get_crafts().sent()
        except Exception:                       # noqa: BLE001
            sent = []
        if sent:
            shown = min(len(sent), 3)
            req_h = 44 + shown * 48 + (20 if len(sent) > shown else 0)
            box.height -= req_h + 8
            self._render_sent(screen, sent, pygame.Rect(box.x, box.bottom + 8, box.width, req_h), shown)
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
            state = "Online now" if on else (f"Last seen {ago(f['seen'])}" if f.get("seen") else "Not seen online yet")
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

    def _render_sent(self, screen, sent, box, shown):
        from coop.friends import ago
        r = self.renderer
        y = K.card(r, screen, box, title=f"Craft requests you've sent ({len(sent)})")
        from coop.session import get_session

        def online(name):
            return get_session().peer_named(name) is not None
        self.sent_layout = box                          # (tools/qa_coop_crafting.py checks the text fits)
        for c in sent[:shown]:
            row = pygame.Rect(box.x + 10, y, box.width - 20, 42)
            K.card(r, screen, row)
            r.draw_text(screen, c["name"], (row.x + 12, row.y + 4), color=theme.TEXT)
            when = ago(c.get("at"))
            if c["delivered"]:
                sub = f"Asked {c['to']} {when}. Waiting for {c['to']} to make it."
            elif online(c["to"]):
                sub = f"Asked {c['to']} {when}. It's on its way to {c['to']}."
            else:
                sub = f"Asked {c['to']} {when}. It goes to {c['to']} once you're both in the game."
            r.draw_text(screen, sub, (row.x + 12, row.y + 23), size="small", color=theme.TEXT_DIM)
            self._button(screen, pygame.Rect(row.right - 120, row.y + 5, 110, 32), "Pull back", "pullback", c["id"])
            y += 48
        if len(sent) > shown:
            more = len(sent) - shown
            r.draw_text(screen, f"And {more} more, which show as these are answered or pulled back." if more > 1 else
                        "And 1 more, which shows as these are answered or pulled back.", (box.x + 16, y),
                        size="small", color=theme.TEXT_DIM)

    FEST = (("race", "Footrace"), ("archery", "Archery"), ("cooking", "Cooking"), ("lanterns", "Lanterns"))

    def _render_festival(self, screen, co, area):
        """You and your group mates: your best ever at each festival game, wherever it was played. Click a heading to
        rank by it (the footrace by its pace against par, since every town's course is its own length)."""
        from coop.festival import get_festival, show, better
        r = self.renderer
        f = r._get_font("small")
        box = pygame.Rect(area.x, area.y, area.width, area.height - 8)
        K.card(r, screen, box)
        name_w = 210
        colw = (box.width - name_w - 30) // len(self.FEST)
        self.fest_layout = (box, name_w, colw)          # (tools/qa_coop_festival.py checks the text fits)
        y = box.y + 10
        for i, (key, label) in enumerate(self.FEST):
            head = pygame.Rect(box.x + name_w + i * colw, y - 4, colw - 6, 28)
            if key == self.fest_by:
                K.pill(r, screen, head, label)
            else:
                r.draw_text(screen, label, (head.centerx - f.size(label)[0] // 2, y + 2), size="small",
                            color=theme.TEXT_HEADING)
            self.hits.append((head, "frank", key))
        pygame.draw.line(screen, K.GOLD_DIM, (box.x + 10, y + 30), (box.right - 10, y + 30), 1)
        y += 40
        rows = get_festival().board(co._name or "You")
        g = self.fest_by
        import functools

        def order(a, b):
            sa, sb = (a[1].get(g) or {}).get("shown"), (b[1].get(g) or {}).get("shown")
            if sa is None and sb is None:
                return -1 if a[0].lower() < b[0].lower() else 1
            if sb is None or (sa is not None and better(g, sa, sb)):
                return -1
            if sa is None or better(g, sb, sa):
                return 1
            return -1 if a[0].lower() < b[0].lower() else 1
        rows = sorted(rows, key=functools.cmp_to_key(order))
        place = 0
        for n, (name, best, me) in enumerate(rows):
            row = pygame.Rect(box.x + 10, y, box.width - 20, 44)
            if row.bottom > box.bottom - 6:
                break
            K.card(r, screen, row, selected=me)
            has = (best.get(g) or {}).get("shown") is not None
            if n == 0 or (rows[n - 1][1].get(g) or {}).get("shown") != (best.get(g) or {}).get("shown"):
                place = n
            mc = (row.x + 26, row.centery)
            if place < 3 and has:
                pygame.draw.circle(screen, (20, 14, 6), mc, 14)
                pygame.draw.circle(screen, self.MEDALS[place], mc, 12)
                pygame.draw.circle(screen, (60, 40, 14), mc, 12, 1)
                num = K.title_font(r, 16).render(str(place + 1), True, (40, 24, 6))
                screen.blit(num, num.get_rect(center=(mc[0], mc[1] + 1)))
            r.draw_text(screen, name + ("  (you)" if me else ""), (row.x + 52, row.y + 13),
                        color=theme.OK if me else K.FRIEND)
            for i, (key, _label) in enumerate(self.FEST):
                hx = box.x + name_w + i * colw
                b = best.get(key) or {}
                text = show(key, b.get("shown"), b.get("seconds"))
                while f.size(text)[0] > colw - 10 and "," in text:
                    text = text.split(",")[0]          # a narrow column keeps the time and drops the pace
                cell = K.GOLD_TEXT if key == g else theme.TEXT
                r.draw_text(screen, text, (hx + (colw - 6) // 2 - f.size(text)[0] // 2, row.y + 13), size="small",
                            color=cell if b else theme.TEXT_DIM)
            y += 50
        if len(rows) <= 1:
            for line in r.wrap_text("Group up with friends to see their festival scores next to yours.",
                                    box.width - 40, size="small"):
                r.draw_text(screen, line, (box.x + 16, y + 8), size="small", color=theme.TEXT_DIM)
                y += 18

    SPEED = (("solo", "Solo"), ("group", "Group"))

    def speed_rows(self, co):
        """[(name, {key: {"solo", "group"}}, here, me)]: you, and every friend with known times (all friends, Kyle)."""
        from world.speedruns import bests
        rows = [(co._name or "You", {k: dict(v) for k, v in bests().items()}, True, True)]
        try:
            from coop.profile import get_profiles
            for name, st, here, me in get_profiles().board():
                if not me:
                    rows.append((name, st.get("speed") or {}, here, False))
        except Exception:                       # noqa: BLE001
            pass
        return rows

    @staticmethod
    def speed_order(keys):
        """Dungeons by level as the Atlas lists them, then the raids, then the Unmapped."""
        from world.atlas import catalogue
        from world.raid import raids
        runs = [d["run"] for d in catalogue()]
        rids = list(raids())
        diffs = ("normal", "heroic", "mythic", "timewalking")
        um = ("five", "25", "50", "100")

        def rank(k):
            kind, _, rest = k.partition("|")
            if kind == "dungeon":
                run, _, diff = rest.rpartition("|")
                return (0, runs.index(run) if run in runs else 999, diffs.index(diff) if diff in diffs else 9)
            if kind == "raid":
                return (1, rids.index(rest) if rest in rids else 99, 0)
            what, _, track = rest.partition("|")
            return (2, 0 if track == "levelling" else 1, um.index(what) if what in um else 9)
        return sorted(keys, key=rank)

    def _render_speed(self, screen, co, area):
        """Pick a run on the left; you and your friends' best times on it, solo and with a group, on the right."""
        from world.speedruns import label, clock
        r = self.renderer
        f = r._get_font("small")
        rows = self.speed_rows(co)
        keys = self.speed_order({k for _n, sp, _h, _m in rows for k in sp})
        list_box = pygame.Rect(area.x, area.y, 330, area.height - 8)
        box = pygame.Rect(list_box.right + 12, area.y, area.right - list_box.right - 12, area.height - 8)
        K.card(r, screen, list_box)
        K.card(r, screen, box)
        self.speed_list = list_box
        self.speed_layout = (list_box, box)             # (tools/qa_coop_speedruns.py checks the text fits)
        if not keys:
            y = box.y + 16
            for line in r.wrap_text("Clear a dungeon or a raid, or reach a checkpoint in the Unmapped, and your time "
                                    "shows up here. Your friends' times show up beside yours.", box.width - 40):
                r.draw_text(screen, line, (box.x + 20, y), color=theme.TEXT_DIM)
                y += 22
            for line in r.wrap_text("No times yet.", list_box.width - 30, size="small"):
                r.draw_text(screen, line, (list_box.x + 14, list_box.y + 14), size="small", color=theme.TEXT_DIM)
            return
        if self.speed_run not in keys:
            self.speed_run = keys[0]
        # the runs with a time on them
        row_h = 32
        fits = max(1, (list_box.height - 16) // row_h)
        if len(keys) > fits:
            fits = max(1, (list_box.height - 40) // row_h)      # room for the count line under the rows
        self.speed_scroll = max(0, min(self.speed_scroll, len(keys) - fits))
        y = list_box.y + 8
        for k in keys[self.speed_scroll:self.speed_scroll + fits]:
            chip = pygame.Rect(list_box.x + 8, y, list_box.width - 16, row_h - 4)
            text = _fit(f, label(k), chip.width - 20)
            if k == self.speed_run:
                K.pill(r, screen, chip, None)
                r.draw_text(screen, text, (chip.x + 12, chip.y + 5), size="small", color=(255, 246, 222))
            else:
                r.draw_text(screen, text, (chip.x + 12, chip.y + 5), size="small", color=theme.TEXT)
            self.hits.append((chip, "speedrun", k))
            y += row_h
        if len(keys) > fits:
            more = f"{self.speed_scroll + 1} to {min(len(keys), self.speed_scroll + fits)} of {len(keys)}"
            r.draw_text(screen, more, (list_box.right - 12 - f.size(more)[0], list_box.bottom - 22), size="small",
                        color=theme.TEXT_DIM)
        # the times on the picked run
        name_w = max(210, box.width - 2 * 150 - 30)
        colw = (box.width - name_w - 30) // len(self.SPEED)
        y = box.y + 10
        title = _fit(r._get_font("normal"), label(self.speed_run), box.width - 32)                       # the run, on a line of its own above the headings
        r.draw_text(screen, title, (box.x + 16, y), color=theme.TEXT_HEADING)
        y += 34
        for i, (key, head_label) in enumerate(self.SPEED):
            head = pygame.Rect(box.x + name_w + i * colw, y - 4, colw - 6, 28)
            if key == self.speed_by:
                K.pill(r, screen, head, head_label)
            else:
                r.draw_text(screen, head_label, (head.centerx - f.size(head_label)[0] // 2, y + 2), size="small",
                            color=theme.TEXT_HEADING)
            self.hits.append((head, "srank", key))
        pygame.draw.line(screen, K.GOLD_DIM, (box.x + 10, y + 30), (box.right - 10, y + 30), 1)
        y += 40
        g, k = self.speed_by, self.speed_run
        other = "group" if g == "solo" else "solo"

        def sort_key(row):
            t = (row[1].get(k) or {})
            a, b = t.get(g), t.get(other)
            return (a is None, a or 0, b is None, b or 0, row[0].lower())
        rows = sorted(rows, key=sort_key)
        place, last = 0, None
        for n, (name, sp, here, me) in enumerate(rows):
            row = pygame.Rect(box.x + 10, y, box.width - 20, 44)
            if row.bottom > box.bottom - 6:
                break
            K.card(r, screen, row, selected=me)
            t = sp.get(k) or {}
            val = t.get(g)
            if val != last:
                place, last = n, val
            mc = (row.x + 26, row.centery)
            if place < 3 and val is not None:
                pygame.draw.circle(screen, (20, 14, 6), mc, 14)
                pygame.draw.circle(screen, self.MEDALS[place], mc, 12)
                pygame.draw.circle(screen, tuple(min(255, c + 40) for c in self.MEDALS[place]), (mc[0] - 3, mc[1] - 4),
                                   4)
                pygame.draw.circle(screen, (60, 40, 14), mc, 12, 1)
                num = K.title_font(r, 16).render(str(place + 1), True, (40, 24, 6))
                screen.blit(num, num.get_rect(center=(mc[0], mc[1] + 1)))
            col = theme.OK if me else (K.FRIEND if here else theme.TEXT_DIM)
            r.draw_text(screen, name + ("  (you)" if me else ""), (row.x + 52, row.y + 4), color=col)
            sub = "" if me else ("here now" if here else "offline, last known times")
            if sub:
                r.draw_text(screen, sub, (row.x + 52, row.y + 24), size="small", color=theme.TEXT_DIM)
            for i, (slot, _lbl) in enumerate(self.SPEED):
                hx = box.x + name_w + i * colw
                v = t.get(slot)
                text = clock(v) if v is not None else "-"
                cell = K.GOLD_TEXT if slot == g else theme.TEXT
                r.draw_text(screen, text, (hx + (colw - 6) // 2 - f.size(text)[0] // 2, row.y + 13), size="small",
                            color=cell if v is not None else theme.TEXT_DIM)
            y += 50
        if len(rows) <= 1:
            for line in r.wrap_text("Friends you've played with show up here with their times.",
                                    box.width - 40, size="small"):
                r.draw_text(screen, line, (box.x + 16, y + 8), size="small", color=theme.TEXT_DIM)
                y += 18

    def _render_board(self, screen, co, area):
        r = self.renderer
        # two views: the standings, and the festival games against your group (Kyle, 20 Dec 2026)
        f = r._get_font("small")
        x = area.x
        for key, label in (("standings", "Standings"), ("festival", "Festival games"), ("speed", "Speed runs")):
            chip = pygame.Rect(x, area.y, f.size(label)[0] + 34, 28)
            if key == self.board_view:
                K.pill(r, screen, chip, label)
            else:
                K.card(r, screen, chip)
                r.draw_text(screen, label, (chip.centerx - f.size(label)[0] // 2, chip.y + 5), size="small",
                            color=theme.TEXT)
            self.hits.append((chip, "bview", key))
            x = chip.right + 8
        area = pygame.Rect(area.x, area.y + 36, area.width, area.height - 36)
        if self.board_view == "festival":
            self._render_festival(screen, co, area)
            return
        if self.board_view == "speed":
            self._render_speed(screen, co, area)
            return
        from coop.profile import get_profiles
        rows = get_profiles().board()
        box = pygame.Rect(area.x, area.y, area.width, area.height - 8)
        K.card(r, screen, box)
        name_w = 210
        colw = (box.width - name_w - 30) // len(self.BOARD)
        y = box.y + 10
        f = r._get_font("small")
        for i, (key, label) in enumerate(self.BOARD):
            hx = box.x + name_w + i * colw
            head = pygame.Rect(hx, y - 4, colw - 6, 28)
            on = key == self.rank_by
            if on:
                K.pill(r, screen, head, label)
            else:
                r.draw_text(screen, label, (head.centerx - f.size(label)[0] // 2, y + 2), size="small",
                            color=theme.TEXT_HEADING)
            self.hits.append((head, "rank", key))
        pygame.draw.line(screen, K.GOLD_DIM, (box.x + 10, y + 30), (box.right - 10, y + 30), 1)
        y += 40
        rows = sorted(rows, key=lambda row: (-int(row[1].get(self.rank_by, 0) or 0), row[0].lower()))
        place, last = 0, None
        for n, (name, st, here, me) in enumerate(rows):
            row = pygame.Rect(box.x + 10, y, box.width - 20, 44)
            if row.bottom > box.bottom - 6:
                break
            K.card(r, screen, row, selected=me)
            val = int(st.get(self.rank_by, 0) or 0)
            if val != last:
                place, last = n, val
            mc = (row.x + 26, row.centery)
            if place < 3 and val > 0:
                # a medal: gold, silver, bronze
                pygame.draw.circle(screen, (20, 14, 6), mc, 14)
                pygame.draw.circle(screen, self.MEDALS[place], mc, 12)
                pygame.draw.circle(screen, tuple(min(255, c + 40) for c in self.MEDALS[place]), (mc[0] - 3, mc[1] - 4),
                                   4)
                pygame.draw.circle(screen, (60, 40, 14), mc, 12, 1)
                num = K.title_font(r, 16).render(str(place + 1), True, (40, 24, 6))
                screen.blit(num, num.get_rect(center=(mc[0], mc[1] + 1)))
            else:
                r.draw_text(screen, str(place + 1), (mc[0] - f.size(str(place + 1))[0] // 2, mc[1] - 9),
                            size="small", color=theme.TEXT_DIM)
            col = theme.OK if me else (K.FRIEND if here else theme.TEXT_DIM)
            r.draw_text(screen, name + ("  (you)" if me else ""), (row.x + 52, row.y + 4), color=col)
            sub = st.get("cls") or ""
            if not me:
                sub = (sub + "  ·  " if sub else "") + ("here now" if here else "offline, last known numbers")
            r.draw_text(screen, sub, (row.x + 52, row.y + 24), size="small", color=theme.TEXT_DIM)
            for i, (key, _label) in enumerate(self.BOARD):
                hx = box.x + name_w + i * colw
                v = int(st.get(key, 0) or 0)
                cell_col = K.GOLD_TEXT if key == self.rank_by else theme.TEXT
                if key == "copper":
                    from ui.market_widgets import draw_coins
                    draw_coins(r, screen, v, (hx + 4, row.y + 14), size="small", icon=13, show_zero=True,
                               colour=cell_col)
                else:
                    text = f"{v:,}" if key != "depth" else (str(v) if v else "-")
                    r.draw_text(screen, text, (hx + (colw - 6) // 2 - f.size(text)[0] // 2, row.y + 13),
                                size="small", color=cell_col)
            y += 50
        if len(rows) <= 1:
            for line in r.wrap_text("Friends you've played with show up here.",
                                    box.width - 40, size="small"):
                r.draw_text(screen, line, (box.x + 16, y + 8), size="small", color=theme.TEXT_DIM)
                y += 18
