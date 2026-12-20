"""Inspect a friend (coop/profile.py): their characters, and their achievements and collection side by side with yours.

CHARACTER: the game's own Character Sheet and Gear screen showing their party, look only (ui/coop_view.py). Kyle,
19 Dec 2026: "same screens, same style...dont reinvent the wheel." The sheet's Compare button comes back to this window
on Achievements. A friend whose game sends no party data (too big to send) gets the old gear tab: a paper doll per
character with the card on hover and their average item level beside yours.
ACHIEVEMENTS: both point totals with a bar each, how many only they have, how many you share and how many only you
have, and the list of either side.
COLLECTION: each kind (mounts, forms, titles, heirlooms, keepsakes...) counted for both of you, and the list of
what they have that you don't, or the other way round.

A hidden feat or a secret collectable you haven't got yourself shows as a hidden one, never by name: seeing a
friend's tells you there is one, never what it is or where.
"""
import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH
from ui import frontier_kit as K
from ui import theme
from ui.market_widgets import RARITY_COLOUR, draw_icon, draw_tooltip, good_lines

LEFT = ("head", "neck", "shoulder", "back", "chest", "wrist", "tabard")
RIGHT = ("hands", "waist", "legs", "feet", "ring1", "ring2", "trinket1", "trinket2")
BOTTOM = ("main_hand", "off_hand", "ranged")
KINDS = (("mount", "Mounts"), ("form", "Forms"), ("title", "Titles"), ("heirloom", "Heirlooms"),
         ("keepsake", "Keepsakes"), ("travel", "Travel"), ("tome", "Tomes"), ("service", "Services"))
ROW = 28
SHORT = {"shoulder": "Shldr", "ring1": "Ring", "ring2": "Ring", "trinket1": "Trink", "trinket2": "Trink",
         "main_hand": "Main", "off_hand": "Off", "ranged": "Range", "tabard": "Tabrd", "wrist": "Wrist",
         "hands": "Hands", "waist": "Waist", "chest": "Chest", "head": "Head", "neck": "Neck", "back": "Back",
         "legs": "Legs", "feet": "Feet"}


def _ilvl(gear):
    lv = [int(g["data"].get("item_level") or 0) for g in gear.values() if g["data"].get("item_level")]
    return round(sum(lv) / len(lv)) if lv else 0


def _my_gear(player):
    from coop.profile import _gear_of
    return _gear_of(player)


def _my_ids():
    try:
        from entities.account_collection import get_collection
        learned = list(get_collection().learned)
    except Exception:                                        # noqa: BLE001
        learned = []
    return ([k[4:] for k in learned if k.startswith("ach:")], [k for k in learned if not k.startswith("ach:")])


class InspectWindow:
    W, H = 860, 580

    def __init__(self, peer, sm):
        from coop.profile import get_profiles
        self.peer_name = peer.name
        self.peer = peer
        self.sm = sm
        self.rect = pygame.Rect(SCREEN_WIDTH // 2 - self.W // 2, SCREEN_HEIGHT // 2 - self.H // 2 + 12, self.W, self.H)
        self.tab = "sheet"
        self.view = None             # ui/coop_view.FriendView while their sheet is open
        self.who = 0                 # 0 = the friend, 1.. = their recruits
        self.side = "theirs"         # the list on the achievements / collection tabs
        self.scroll = 0
        self.hits = []
        self._hover = None
        self.close_btn = K.KitButton((self.rect.right - 146, self.rect.bottom - 58, 120, 40), "Close")
        self.note = get_profiles().ask(peer)
        self._mine = None

    def _card(self):
        from coop.profile import get_profiles
        return get_profiles().cards.get(self.peer_name)

    def _open_view(self):
        """Their own sheet: None, or the FriendView, built once per card."""
        card = self._card()
        if self.tab != "sheet" or not card or not card.get("sheet"):
            return None
        if self.view is None or self.view.card is not card:
            try:
                from ui.coop_view import FriendView
                self.view = FriendView(self.sm, card)
                self.view.card = card
            except Exception:                                # noqa: BLE001 - shown from the gear list instead
                card["sheet"] = None
                self.view = None
                return None
        if self.view.wants_compare:
            self.tab, self.scroll, self.view.wants_compare = "ach", 0, False
            return None
        return self.view

    def handle_event(self, event):
        """"close", or True when taken."""
        view = self._open_view()
        if view is not None:
            view.handle_event(event)
            if view.closed:
                return "close"
            if view.wants_compare:
                self._open_view()
            return True
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "close"
        if self.close_btn.clicked(event):
            return "close"
        if event.type == pygame.MOUSEWHEEL:
            self.scroll = max(0, self.scroll - event.y * 3)
            return True
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            for rect, action, arg in self.hits:
                if rect.collidepoint(event.pos):
                    if action == "tab":
                        self.tab, self.scroll = arg, 0
                        if arg == "sheet" and self.view is not None:
                            self.view.reopen()
                    elif action == "who":
                        self.who = arg
                    elif action == "side":
                        self.side, self.scroll = arg, 0
                    elif action == "refresh":
                        from coop.profile import get_profiles
                        self.note = get_profiles().ask(self.peer)
                    return True
        return event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP, pygame.KEYDOWN, pygame.TEXTINPUT)

    # ------------------------------------------------------------------ drawing
    def render(self, screen, renderer, icons):
        r = renderer
        self.hits = []
        self._hover = None
        view = self._open_view()
        if view is not None:
            view.render(screen)
            return
        K.scrim(screen, 130)
        card = self._card()
        sub = None
        if card:
            sub = f"Level {card['level']} {card.get('race', '').replace('_', ' ').title()} {card['cls']}".replace("  ", " ")
        body = K.window(r, screen, self.rect, f"Inspect {self.peer_name}", subtitle=sub)
        if card is None:
            r.draw_text(screen, self.note or f"Waiting for {self.peer_name}'s game to answer...", self.rect.center, color=theme.TEXT_DIM,
                        center=True)
            self.close_btn.draw(r, screen)
            return
        first = ("sheet", "Character") if card.get("sheet") else ("sheet", "Gear")
        for key, rect in K.tabs(r, screen, [first, ("ach", "Achievements"), ("col", "Collection")],
                                self.tab, body.x + 8, body.y):
            self.hits.append((rect, "tab", key))
        pygame.draw.line(screen, K.GOLD_DIM, (body.x, body.y + 34), (body.right, body.y + 34), 1)
        area = pygame.Rect(body.x, body.y + 46, body.width, self.close_btn.rect.y - body.y - 54)
        if self.tab == "sheet":
            self._render_gear(screen, r, icons, card, area)
        elif self.tab == "ach":
            self._render_ach(screen, r, card, area)
        else:
            self._render_col(screen, r, card, area)
        self.close_btn.draw(r, screen)
        if self._hover:
            draw_tooltip(r, screen, self._hover, pygame.mouse.get_pos())

    def _render_gear(self, screen, r, icons, card, area):
        people = [(card["name"], card["level"], card["cls"], card["gear"])] + \
                 [(m["name"], m["level"], m["cls"], m["gear"]) for m in card["recruits"]]
        self.who = min(self.who, len(people) - 1)
        # who: a column of plates down the left
        y = area.y
        for i, (name, lvl, cls, _g) in enumerate(people):
            row = pygame.Rect(area.x, y, 200, 44)
            K.card(r, screen, row, selected=i == self.who)
            r.draw_text(screen, name, (row.x + 10, row.y + 4), size="small",
                        color=K.FRIEND if i == 0 else theme.TEXT_HEADING)
            r.draw_text(screen, f"Level {lvl} {cls}", (row.x + 10, row.y + 22), size="small", color=theme.TEXT_DIM)
            self.hits.append((row, "who", i))
            y += 50
        name, _lvl, _cls, gear = people[self.who]
        doll = pygame.Rect(area.x + 220, area.y, area.right - area.x - 220, area.height)
        K.card(r, screen, doll)
        size, gap = 42, 6
        mouse = pygame.mouse.get_pos()
        viewer = getattr(self.sm, "player", None)

        def slot_at(slot, rect):
            K.slot(screen, rect, lit=slot in gear)
            good = gear.get(slot)
            if good is None:
                r.draw_text(screen, SHORT.get(slot, slot.title()), (rect.centerx, rect.centery - 8), size="small",
                            color=(70, 74, 92), center=True)
                return
            from world.market import goods as G
            try:
                draw_icon(screen, icons, G.unpack(good), rect, _rarity(good))
            except Exception:                                # noqa: BLE001
                pass
            if rect.collidepoint(mouse):
                self._hover = good_lines(good, viewer)

        lx = doll.x + 24
        rx = doll.right - 24 - size
        top = doll.y + (doll.h - len(RIGHT) * (size + gap) + gap) // 2
        for i, slot in enumerate(LEFT):
            slot_at(slot, pygame.Rect(lx, top + (size + gap) // 2 + i * (size + gap), size, size))
        for i, slot in enumerate(RIGHT):
            slot_at(slot, pygame.Rect(rx, top + i * (size + gap), size, size))
        bx = doll.centerx - (3 * size + 2 * gap) // 2
        for i, slot in enumerate(BOTTOM):
            slot_at(slot, pygame.Rect(bx + i * (size + gap), doll.bottom - size - 16, size, size))
        # the middle: their item level and yours
        mid = doll.centerx
        theirs = _ilvl(gear)
        r.draw_text_shadow(screen, name, (mid, doll.y + 40), K.title_font(r, 20), color=K.GOLD_TEXT, center=True)
        r.draw_text(screen, f"{len(gear)} slots filled", (mid, doll.y + 64), size="small", color=theme.TEXT_DIM,
                    center=True)
        r.draw_text(screen, "Average item level", (mid, doll.y + 130), size="small", color=theme.TEXT_DIM,
                    center=True)
        r.draw_text_shadow(screen, str(theirs or "-"), (mid, doll.y + 160), K.title_font(r, 30), color=K.FRIEND,
                           center=True)
        if viewer is not None and self.who == 0:
            mine = _ilvl(_my_gear(viewer))
            col = theme.OK if mine > theirs else (theme.WARN if mine < theirs else theme.TEXT)
            r.draw_text(screen, f"Yours: {mine or '-'}", (mid, doll.y + 186), size="small", color=col, center=True)

    def _ach_rows(self, ids, viewer_has):
        from world import achievements as A
        out = []
        for aid in ids:
            a = A.get(aid)
            if not a:
                continue
            secret = bool(a.get("hidden")) and aid not in viewer_has
            out.append(("A hidden feat" if secret else a["name"], A.points(a), a["rarity"], secret))
        out.sort(key=lambda x: (x[3], -x[1], x[0]))
        return out

    def _render_ach(self, screen, r, card, area):
        from coop.profile import compare
        from world import achievements as A
        mine, _col = _my_ids()
        only_t, both, only_m = compare(card["ach"], mine)
        pts_t = sum(A.points(A.get(a)) for a in card["ach"] if A.get(a))
        pts_m = sum(A.points(A.get(a)) for a in mine if A.get(a))
        top = pygame.Rect(area.x, area.y, area.width, 92)
        K.card(r, screen, top)
        most = max(1, pts_t, pts_m)
        for i, (label, pts, col) in enumerate(((self.peer_name, pts_t, K.FRIEND), ("You", pts_m, theme.OK))):
            y = top.y + 14 + i * 36
            r.draw_text(screen, label, (top.x + 14, y), color=col)
            bar = pygame.Rect(top.x + 120, y + 4, top.width - 280, 14)
            pygame.draw.rect(screen, (14, 16, 26), bar, border_radius=7)
            fill = bar.copy()
            fill.w = max(6, bar.w * pts // most)
            pygame.draw.rect(screen, col, fill, border_radius=7)
            pygame.draw.rect(screen, K.GOLD_DIM, bar, 1, border_radius=7)
            r.draw_text(screen, f"{pts:,} points", (bar.right + 14, y), color=col)
        self._side_pills(screen, r, area.x, top.bottom + 10, len(only_t), len(both), len(only_m))
        ids = {"theirs": only_t, "both": both, "mine": only_m}[self.side]
        rows = self._ach_rows(ids, set(mine))
        self._list(screen, r, pygame.Rect(area.x, top.bottom + 56, area.width, area.bottom - top.bottom - 56),
                   [(n, f"{p} pts", RARITY_COLOUR.get(rar, theme.TEXT) if not s else theme.TEXT_DIM)
                    for n, p, rar, s in rows])

    def _render_col(self, screen, r, card, area):
        from coop.profile import compare
        from world.collection import get_entry
        _ach, mine = _my_ids()
        theirs = card["col"]
        top = pygame.Rect(area.x, area.y, area.width, 92)
        K.card(r, screen, top)

        def count(ids):
            out = {}
            for cid in ids:
                e = get_entry(cid)
                if e:
                    out[e["kind"]] = out.get(e["kind"], 0) + 1
            return out
        ct, cm = count(theirs), count(mine)
        kinds = [(k, label) for k, label in KINDS if ct.get(k) or cm.get(k)]
        colw = max(80, (top.width - 130) // max(1, len(kinds)))
        r.draw_text(screen, self.peer_name, (top.x + 14, top.y + 36), size="small", color=K.FRIEND)
        r.draw_text(screen, "You", (top.x + 14, top.y + 62), size="small", color=theme.OK)
        for i, (k, label) in enumerate(kinds):
            x = top.x + 130 + i * colw
            r.draw_text(screen, label, (x, top.y + 10), size="small", color=theme.TEXT_HEADING)
            a, b = ct.get(k, 0), cm.get(k, 0)
            r.draw_text(screen, str(a), (x, top.y + 36), size="small", color=theme.WARN if a > b else K.FRIEND)
            r.draw_text(screen, str(b), (x, top.y + 62), size="small", color=theme.OK if b >= a else theme.TEXT)
        only_t, both, only_m = compare(theirs, mine)
        self._side_pills(screen, r, area.x, top.bottom + 10, len(only_t), len(both), len(only_m))
        ids = {"theirs": only_t, "both": both, "mine": only_m}[self.side]
        mine_set = set(mine)
        rows = []
        for cid in ids:
            e = get_entry(cid)
            if not e:
                continue
            secret = bool(e.get("secret")) and cid not in mine_set
            kind = dict(KINDS).get(e["kind"], e["kind"].title()).rstrip("s")
            rows.append(("A secret collectable" if secret else e["name"], kind,
                         theme.TEXT_DIM if secret else RARITY_COLOUR.get(e.get("rarity"), theme.TEXT), secret))
        rows.sort(key=lambda x: (x[3], x[1], x[0]))
        self._list(screen, r, pygame.Rect(area.x, top.bottom + 56, area.width, area.bottom - top.bottom - 56),
                   [(n, k, c) for n, k, c, _s in rows])

    def _side_pills(self, screen, r, x, y, n_t, n_b, n_m):
        for key, label in (("theirs", f"Only {self.peer_name} ({n_t})"), ("both", f"Both ({n_b})"),
                           ("mine", f"Only you ({n_m})")):
            w = r._get_font("small").size(label)[0] + 40
            rect = pygame.Rect(x, y, w, 34)
            b = K.KitButton(rect, label, gold=self.side == key)
            b.draw(r, screen)
            self.hits.append((rect, "side", key))
            x += w + 8

    def _list(self, screen, r, area, rows):
        per = max(1, area.height // ROW)
        self.scroll = min(self.scroll, max(0, len(rows) - per))
        if not rows:
            r.draw_text(screen, "There's nothing in this list.", (area.x + 6, area.y + 6), size="small", color=theme.TEXT_DIM)
            return
        for i, (name, right, col) in enumerate(rows[self.scroll:self.scroll + per]):
            row = pygame.Rect(area.x, area.y + i * ROW, area.width - 10, ROW - 3)
            K.card(r, screen, row)
            r.draw_text(screen, name, (row.x + 10, row.y + 4), size="small", color=col)
            w = r._get_font("small").size(right)[0]
            r.draw_text(screen, right, (row.right - 10 - w, row.y + 4), size="small", color=theme.TEXT_DIM)
        if len(rows) > per:
            bar = pygame.Rect(area.right - 5, area.y, 4, per * ROW - 3)
            pygame.draw.rect(screen, (20, 22, 34), bar, border_radius=2)
            h = max(16, bar.height * per // len(rows))
            t = bar.y + (bar.height - h) * self.scroll // max(1, len(rows) - per)
            pygame.draw.rect(screen, K.GOLD_DIM, (bar.x, t, bar.w, h), border_radius=2)


def _rarity(good):
    try:
        from world.market import catalog as C
        return C.rarity_of(good)
    except Exception:                                        # noqa: BLE001
        return "common"
