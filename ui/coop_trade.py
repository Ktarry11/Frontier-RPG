"""The co-op trade window, the request banner and the menu you get by clicking a friend (coop/exchange.py).

Click a friend standing near you in the world and pick Trade. They get a banner ("Kyle wants to trade") with
Accept and Decline. Then a window over the map: what you put up on the left, what they put up on the right, your
bags along the bottom (click to put something up, click it again to take it back), a box for gold, Accept and
Cancel. Any change to either side clears both accepts, so you always see what you're agreeing to.
"""
import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH
from ui import frontier_kit as K
from ui import theme
from ui.market_widgets import Button, TextBox, draw_coins, draw_icon, draw_tooltip, good_lines

W, H = 900, 560
WIN = pygame.Rect(SCREEN_WIDTH // 2 - W // 2, SCREEN_HEIGHT // 2 - H // 2, W, H)
SLOT = 58
BLUE = (120, 200, 255)


def _rarity(good):
    try:
        from world.market import catalog as C
        return C.rarity_of(good)
    except Exception:                                        # noqa: BLE001
        return "common"


def _good_icon(good):
    d = good.get("data", {})
    return (good["kind"], d.get("icon_id") or "", d.get("material_type") or "", d.get("consumable_id") or "")


class TradeWindow:
    def __init__(self):
        self.gold = TextBox((WIN.x + 110, WIN.y + 254, 170, 28), max_len=16, placeholder="e.g. 2g 50s")
        self.accept_btn = K.KitButton((WIN.right - 310, WIN.bottom - 60, 140, 42), "Accept", gold=True)
        self.cancel_btn = K.KitButton((WIN.right - 160, WIN.bottom - 60, 130, 42), "Cancel")
        self.scroll = 0
        self._hover = None
        self._said = ""

    # ------------------------------------------------------------------ layout
    @staticmethod
    def mine_rect(i):
        return pygame.Rect(WIN.x + 24 + (i % 3) * (SLOT + 10), WIN.y + 98 + (i // 3) * (SLOT + 10), SLOT, SLOT)

    @staticmethod
    def theirs_rect(i):
        return pygame.Rect(WIN.x + 474 + (i % 3) * (SLOT + 10), WIN.y + 98 + (i // 3) * (SLOT + 10), SLOT, SLOT)

    @staticmethod
    def bag_rect(i):
        return pygame.Rect(WIN.x + 24 + (i % 14) * 54, WIN.y + 330 + (i // 14) * 54, 48, 48)

    BAG_SLOTS = 14 * 3

    # ------------------------------------------------------------------ input
    def handle_event(self, event, ex, player):
        """True: the window took the event."""
        from world.market import goods as G
        if self.gold.handle(event):
            from coop.exchange import parse_money
            c = parse_money(self.gold.text)
            if c is not None:
                ex.set_copper(c)
            return True
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            ex.cancel()
            return True
        if self.cancel_btn.clicked(event):
            ex.cancel()
            return True
        if self.accept_btn.clicked(event):
            ex.accept()
            return True
        if event.type == pygame.MOUSEWHEEL:
            n = len(G.tradeable_goods(player))
            self.scroll = max(0, min(max(0, (n - 1) // 14 - 2), self.scroll - event.y))
            return True
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            t = ex.trade
            for i in range(len(t["mine"]) if t else 0):
                if self.mine_rect(i).collidepoint(event.pos):
                    ex.take_back(i)
                    return True
            goods = G.tradeable_goods(player)
            for i in range(self.BAG_SLOTS):
                j = i + self.scroll * 14
                if j < len(goods) and self.bag_rect(i).collidepoint(event.pos):
                    self._said = ex.put_up(goods[j]) or ""
                    return True
        return event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP, pygame.KEYDOWN, pygame.TEXTINPUT)

    # ------------------------------------------------------------------ drawing
    def render(self, screen, renderer, icons, ex, player, party):
        from world.market import goods as G
        t = ex.trade
        if t is None:
            return
        self._hover = None
        r = renderer
        K.scrim(screen, 140)
        K.window(r, screen, WIN, f"Trade with {t['name']}")
        if not t["open"]:
            r.draw_text(screen, ex.trade_note or f"Waiting for {t['name']}...", (WIN.centerx, WIN.centery),
                        color=theme.TEXT_DIM, center=True)
            self.cancel_btn.draw(r, screen)
            return
        mine_ok = bool(t["i_ok"]) and t["i_ok"] == (t["rev"], t["their_rev"])
        theirs_ok = bool(t["they_ok"]) and t["they_ok"] == (t["their_rev"], t["rev"])
        for side, title, goods, copper, ok, rect_of in (
                ("mine", "You offer", t["mine"], t["copper"], mine_ok, self.mine_rect),
                ("theirs", f"{t['name']} offers", t["theirs"], t["their_copper"], theirs_ok, self.theirs_rect)):
            box = pygame.Rect(rect_of(0).x - 12, WIN.y + 62, 410, 230)
            K.card(r, screen, box, selected=ok, title=title)
            if ok:
                K.pill(r, screen, pygame.Rect(box.right - 124, box.y + 4, 114, 22), "Accepted")
            for i in range(6):
                rr = rect_of(i)
                K.slot(screen, rr, lit=i < len(goods))
                if i < len(goods):
                    g = goods[i]
                    draw_icon(screen, icons, _good_icon(g), rr, _rarity(g))
                    q = G.quantity(g)
                    if q > 1:
                        from ui.screens.auction_screen import _qty
                        _qty(r, screen, q, rr)
                    if rr.collidepoint(pygame.mouse.get_pos()):
                        self._hover = g
            if side == "theirs":
                r.draw_text(screen, "Gold", (box.x + 12, WIN.y + 258), size="small", color=theme.TEXT_DIM)
                draw_coins(r, screen, copper, (box.x + 110, WIN.y + 260), size="normal", icon=16, show_zero=True)
        r.draw_text(screen, "Gold", (WIN.x + 36, WIN.y + 258), size="small", color=theme.TEXT_DIM)
        self.gold.draw(r, screen)
        draw_coins(r, screen, t["copper"], (WIN.x + 290, WIN.y + 260), size="small", icon=14, show_zero=True)
        # your bags
        r.draw_text(screen, "These are your bags. Click an item to offer it, and click it in your offer to take it back.",
                    (WIN.x + 24, WIN.y + 306), size="small", color=theme.TEXT_DIM)
        goods = G.tradeable_goods(player)
        for i in range(self.BAG_SLOTS):
            j = i + self.scroll * 14
            rr = self.bag_rect(i)
            K.slot(screen, rr)
            if j < len(goods):
                obj = goods[j]
                good = G.pack(obj)
                draw_icon(screen, icons, obj, rr, _rarity(good))
                q = G.quantity(good)
                if q > 1:
                    from ui.screens.auction_screen import _qty
                    _qty(r, screen, q, rr)
                if rr.collidepoint(pygame.mouse.get_pos()):
                    self._hover = good
        note = self._said or ex.trade_note
        if note:
            r.draw_text(screen, note, (WIN.x + 24, WIN.bottom - 62), size="small", color=(230, 200, 140))
        r.draw_text(screen, "Your gold:", (WIN.x + 24, WIN.bottom - 40), size="small", color=theme.TEXT_DIM)
        draw_coins(r, screen, getattr(party, "copper", 0), (WIN.x + 104, WIN.bottom - 38), size="small", icon=14)
        self.accept_btn.label = "Accepted" if mine_ok else "Accept"
        self.accept_btn.draw(r, screen)
        self.cancel_btn.draw(r, screen)
        if self._hover is not None:
            draw_tooltip(r, screen, good_lines(self._hover, player), pygame.mouse.get_pos())


class AskBanner:
    """"Kyle wants to trade." with Accept and Decline, over the top of the map."""

    def __init__(self):
        self.yes = K.KitButton((0, 0, 120, 38), "Accept", gold=True)
        self.no = K.KitButton((0, 0, 120, 38), "Decline")

    def place(self, viewport_rect):
        box = pygame.Rect(viewport_rect.centerx - 230, viewport_rect.y + 70, 460, 100)
        self.yes.rect.topleft = (box.centerx - 128, box.bottom - 50)
        self.no.rect.topleft = (box.centerx + 8, box.bottom - 50)
        return box

    def handle_event(self, event, ex, viewport_rect):
        self.place(viewport_rect)
        if self.yes.clicked(event):
            ex.answer(True)
            return True
        if self.no.clicked(event):
            ex.answer(False)
            return True
        return False

    def render(self, screen, renderer, ex, viewport_rect):
        if not ex.asked:
            return
        box = self.place(viewport_rect)
        K.toast_box(renderer, screen, box)
        K.frame(screen, box)
        renderer.draw_text_shadow(screen, f"{ex.asked[1]} wants to trade.", (box.centerx, box.y + 26),
                                  K.title_font(renderer, 19), color=K.GOLD_TEXT, center=True)
        self.yes.draw(renderer, screen)
        self.no.draw(renderer, screen)


class FriendMenu:
    """What you can do with a friend you clicked: trade, inspect, invite to your group, and add or drop them as a
    friend."""

    def __init__(self, peer, pos):
        from coop.friends import get_friends
        self.peer = peer
        x = min(pos[0], SCREEN_WIDTH - 210)
        from coop.group import get_groups
        y = min(pos[1], SCREEN_HEIGHT - 234)
        self.rect = pygame.Rect(x, y, 200, 226)
        self.trade = K.KitButton((x + 14, y + 50, 172, 36), "Trade", gold=True)
        self.inspect = K.KitButton((x + 14, y + 92, 172, 36), "Inspect")
        g = get_groups().mine()
        self.in_group = bool(g) and peer.id in g["members"]
        self.group = K.KitButton((x + 14, y + 134, 172, 36), "In your group" if self.in_group else "Invite to group",
                                 enabled=not self.in_group)
        friend = get_friends().is_friend(peer.name)
        self.friend = K.KitButton((x + 14, y + 176, 172, 36), "Remove friend" if friend else "Add friend")

    def handle_event(self, event, ex):
        """"close" when it should go; a line to show, or None."""
        from coop.friends import get_friends
        if self.trade.clicked(event):
            return ex.ask_trade(self.peer) or "close"
        if self.inspect.clicked(event):
            return ("inspect", self.peer)
        if self.group.clicked(event):
            from coop.group import get_groups
            return get_groups().invite(self.peer) or "close"
        if self.friend.clicked(event):
            fr = get_friends()
            if fr.is_friend(self.peer.name):
                fr.remove(self.peer.name)
                return f"{self.peer.name} is off your friends list."
            fr.add(self.peer.name)
            return f"{self.peer.name} is on your friends list."
        if event.type == pygame.MOUSEBUTTONDOWN or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            return "close"
        return None

    def render(self, screen, renderer):
        K.toast_box(renderer, screen, self.rect)
        K.frame(screen, self.rect)
        renderer.draw_text_shadow(screen, self.peer.name, (self.rect.centerx, self.rect.y + 17),
                                  K.title_font(renderer, 17), color=K.FRIEND, center=True)
        renderer.draw_text(screen, f"Level {self.peer.level} {self.peer.cls}".strip(),
                           (self.rect.centerx, self.rect.y + 30), size="small", color=theme.TEXT_DIM, center=True)
        self.trade.draw(renderer, screen)
        self.inspect.draw(renderer, screen)
        self.group.draw(renderer, screen)
        self.friend.draw(renderer, screen)
