"""THE LOOT WINDOW: what you've found, opened up in front of you (Kyle, 24 Dec 2026: "we need a screen that opens up a loot screen", "Should also do that with
treasure chests").

    LootWindow(renderer, sm, title, words, items, take, leave=True, art=None, sender="A treasure chest")

`take(item)` puts one thing in the bags and returns (ok, words). With leave on, what isn't taken stays where it is (a Storied thing lying in the world). With it
off, the chest is open and it's now or never, so whatever there's no room for goes to the mailbox when the window shuts, if it's worth the stamp.
Drawn over the world, which waits (OverworldScreen.loot_window). Space or Enter takes it all, E wears a single piece, Esc closes.
"""
import math

import pygame

from ui import kit
from ui.market_widgets import draw_icon
from config import SCREEN_HEIGHT, SCREEN_WIDTH

W, PAD, ROW = 900, 40, 62
GREEN, RED = (120, 230, 130), (236, 130, 120)


def rarity_colour(item):
    if getattr(item, "storied", None):
        from world.storied import hue
        if hue(item.storied.get("chapter", 1)):
            return hue(item.storied["chapter"])
    fn = getattr(item, "get_rarity_color", None)
    if fn:
        return fn()
    return {"common": (236, 236, 236), "uncommon": (30, 255, 0), "rare": (90, 160, 255), "epic": (190, 90, 255)}.get(
        getattr(item, "rarity", None), (236, 236, 236))


def show_card(sm, screen, item, mouse):
    """The thing's own card beside the mouse, whatever kind of thing it is. -> the box it's in, or None."""
    from core.game_states import GameState
    inv = sm.states.get(GameState.INVENTORY)
    inv.last_tooltip_rect = None
    try:
        if getattr(item, "material_id", None):
            inv._draw_material_tooltip(screen, item, mouse)
        elif getattr(item, "consumable_id", None):
            inv._draw_consumable_tooltip(screen, item, mouse, sm.player)
        else:
            inv._draw_item_tooltip(screen, item, mouse, show_sell_price=True)
            from ui.gear_fit import under_card
            return under_card(sm, screen, item, inv.last_tooltip_rect)
    except Exception as exc:                                    # noqa: BLE001 - a card that won't draw doesn't lose the loot
        print(f"WARNING: loot card for {getattr(item, 'name', '?')}: {exc}")
    return inv.last_tooltip_rect


class LootWindow:
    def __init__(self, renderer, sm, title, words, items, take, leave=True, sender="A treasure chest", sparkle=False):
        self.renderer, self.sm, self.title, self.words = renderer, sm, title, words
        self.items, self.take, self.leave, self.sender, self.sparkle = [i for i in items if i is not None], take, leave, sender, sparkle
        self.picked, self.message, self.message_ok = 0, "", True
        self.rects, self.rows, self._card_size, self._seal = {}, [], None, pygame.Rect(0, 0, 46, 46)
        self.said = ""                  # what the world says once it's shut

    # ------------------------------------------------------------ taking things
    def _gear(self):
        return self.items[0] if len(self.items) == 1 and getattr(self.items[0], "is_gear", False) and not getattr(self.items[0], "bag_capacity", 0) else None

    def _can_wear(self):
        item = self._gear()
        p = self.sm.player
        if item is None or p is None or p.level < (getattr(item, "required_level", 1) or 1):
            return False
        from entities.proficiency import can_equip
        return bool(can_equip(p, item)[0])

    def _take(self, item):
        ok, words = self.take(item)
        if ok:
            self.items.remove(item)
            self.picked = 0
        else:
            self.message, self.message_ok = words, False
        return ok

    def _take_all(self):
        for item in list(self.items):
            self._take(item)
        return "close" if not self.items else None

    def _wear(self):
        item = self._gear()
        if item is None or not self._can_wear():
            return None
        held = set(map(id, self.sm.player.inventory))
        if not self._take(item):
            return None
        mine = next((i for i in self.sm.player.inventory if id(i) not in held and i.name == item.name), None)
        if mine is not None and self.sm.player.equip_item(mine):
            self.said = f"You put on {mine.name}."
        return "close"

    def shut(self):
        """Closing it. What's left in an open chest goes by post, or is left behind."""
        if self.leave or not self.items:
            return
        from world.mail import post_left_behind
        sent = [i.name for i in self.items if post_left_behind(self.sm.get_party(), self.sender, i)]
        lost = [i.name for i in self.items if i.name not in sent]
        self.said = " ".join(filter(None, (f"Your bags are full, so this went to your mailbox: {', '.join(sent)}." if sent else "",
                                           f"You left behind: {', '.join(lost)}." if lost else "")))

    # ------------------------------------------------------------ input
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                return self._take_all()
            if event.key == pygame.K_e:
                return self._wear()
            if event.key == pygame.K_ESCAPE:
                return self._escape()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self._seal.collidepoint(event.pos):
                return self._escape()
            for key, rect in self.rects.items():
                if rect.collidepoint(event.pos):
                    return {"all": self._take_all, "wear": self._wear, "leave": lambda: "close"}[key]()
            for rect, item in self.rows:
                if rect.collidepoint(event.pos):
                    if len(self.items) > 1:
                        self._take(item)
                        return "close" if not self.items else None
        return None

    def _escape(self):
        """An open chest isn't lost to a slipped key: everything that fits is taken first."""
        if not self.leave and not self.message:
            return self._take_all()
        return "close"

    # ------------------------------------------------------------ drawing
    def _show(self, screen, item, pos):
        return show_card(self.sm, screen, item, (pos[0] - 16, pos[1] - 16))

    def render(self, screen):
        r, now = self.renderer, pygame.time.get_ticks()
        veil = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        veil.fill((5, 7, 16, 165))
        screen.blit(veil, (0, 0))
        if not self.items:
            return
        self.picked = min(self.picked, len(self.items) - 1)
        shown = self.items[self.picked]
        if self._card_size is None or self._card_size[0] is not shown:
            got = self._show(pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT)), shown, (0, 0))
            self._card_size = (shown, got.size if got else (0, 0))
        cw, ch = self._card_size[1]
        left = W - 2 * PAD - (cw + 34 if cw else 0)
        words = r.wrap_text(self.words, left, font_size=17)
        one = len(self.items) == 1
        need = 74 + 24 * len(words) + 18 + (112 if one else ROW * len(self.items)) + 74
        h = min(SCREEN_HEIGHT - 20, max(need, ch + 2 * PAD + 12) + 18)
        box = pygame.Rect((SCREEN_WIDTH - W) // 2, (SCREEN_HEIGHT - h) // 2, W, h)
        kit.panel(screen, box, "case", .42, clasp=False)
        x, y = box.x + PAD, box.y + 30
        kit.heading(r, screen, self.title, (x, y), size=26, wide=left)
        y += 44
        for line in words:
            r.draw_text(screen, line, (x, y), font_size=17, color=kit.CREAM)
            y += 24
        y += 16
        self.rows, mouse = [], pygame.mouse.get_pos()
        for k, item in enumerate(self.items):
            row = pygame.Rect(x - 6, y, left + 6, ROW - 6)
            if row.collidepoint(mouse) and self.picked != k:
                self.picked = k
            if len(self.items) > 1:
                kit.row(screen, row, on=k == self.picked, hot=row.collidepoint(mouse))
            pocket = pygame.Rect(x, y + 2, 96, 96) if one else pygame.Rect(x, y + 2, 52, 52)
            kit.slot(screen, pocket)
            draw_icon(screen, getattr(self.sm, "icon_ui_helper", None), item, pocket.inflate(-pocket.w * .19, -pocket.w * .19), getattr(item, "rarity", "common"))
            kit.rarity_edge(screen, pocket, rarity_colour(item))
            qty = int(getattr(item, "quantity", 1) or 1)
            name = r.truncate(item.name + (f" x{qty}" if qty > 1 else ""), left - pocket.w - 18)
            r.draw_text_shadow(screen, name, (pocket.right + 14, pocket.centery - 12), r.bold(20 if one else 17), color=rarity_colour(item))
            self.rows.append((row, item))
            y += ROW
        if self.sparkle:
            self._twinkle(screen, self.rows[0][0], now)
        if cw:
            self._show(screen, shown, (box.right - PAD - cw, box.y + (h - ch) // 2))
        self._buttons(screen, box, x)
        self._seal.topright = (box.right - 6, box.y + 4)
        kit.seal(screen, self._seal)

    def _buttons(self, screen, box, x):
        r, by = self.renderer, box.bottom - 68
        self.rects = {}
        if self.message:
            r.draw_text(screen, self.message, (x, by - 26), font_size=15, color=GREEN if self.message_ok else RED)
        names = [("all", "Take it" if len(self.items) == 1 else "Take it all", 130)]
        if self._can_wear():
            names.append(("wear", "Wear it now", 130))
        if self.leave or self.message:
            names.append(("leave", "Leave it", 110))
        for key, label, wide in names:
            self.rects[key] = pygame.Rect(x, by, wide, 38)
            r.draw_button(screen, self.rects[key], label, color=(60, 100, 70) if key == "all" else None)
            x += wide + 10

    def _twinkle(self, screen, row, now):
        art = self.__dict__.setdefault("_art", {})
        for i, (dx, dy, n) in enumerate(((14, 14, 3), (92, 28, 7), (60, 90, 5))):
            t = ((now + i * 620) % 1900) / 900
            if t > 1:
                continue
            if n not in art:
                try:
                    art[n] = pygame.image.load(f"assets/effects/find_sparkle_{n}.png").convert_alpha()
                except (pygame.error, FileNotFoundError):
                    art[n] = None
            if art[n] is None:
                continue
            k = math.sin(math.pi * t)
            side = max(6, int(34 * k))
            pic = pygame.transform.smoothscale(art[n], (side, side))
            pic.set_alpha(int(240 * k))
            screen.blit(pic, pic.get_rect(center=(row.x + dx, row.y + dy)))
