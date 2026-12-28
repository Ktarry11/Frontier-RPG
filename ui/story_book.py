"""THE STORY BOOK: a Storied thing's five chapters, what each asks for, and the Storykeeper who awakens the next one.

Kyle, 24 Dec 2026: "We need a new npc that awakens stories too. They're the one who you see. Also it'd be good to be able to click on an item and see the chapter
upgrade path and unlock conditions and costs."

    StoryBook(renderer, sm, pick=None, keeper=None)

Opened from the Collection by clicking a Storied thing (read only), and by a Storykeeper (keeper is the NPC, and the button awakens). The left page is what this
character has found, the right page the one that's picked: every chapter with its item level, its colour, what has to be cleared and how many Waymarks. The mouse
on a chapter shows the card as it'd be then. handle_event returns "close" when it's done (the same shape as ui/loot_window.py).
"""
import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH
from ui import kit
from ui.loot_window import rarity_colour, show_card
from ui.market_widgets import draw_coins, draw_icon

BOX = pygame.Rect(40, 24, 1200, 672)
LEFT_W, ROW, CH = 392, 50, 78
GREEN, RED, GREY = (120, 230, 130), (236, 130, 120), (150, 164, 196)
RARITY = {"common": (236, 236, 236), "uncommon": (30, 255, 0), "rare": (90, 160, 255), "epic": (190, 90, 255), "legendary": (255, 150, 40)}
WHERE = "The Storykeeper awakens the next chapter. He's in Orgrimmar, the Undercity and Aurelion."


class StoryBook:
    def __init__(self, renderer, sm, pick=None, keeper=None):
        self.renderer, self.sm, self.keeper = renderer, sm, keeper
        self.scroll, self.said, self.message, self.message_ok = 0, "", "", True
        self.rows, self.steps, self.turns, self._made = [], [], {}, {}
        self.go = pygame.Rect(0, 0, 0, 0)
        self._seal = pygame.Rect(BOX.right - 50, BOX.y + 4, 46, 46)
        self._read()
        self.part = None                # which five chapters are open; None is the five that the next one's in
        self.to = None                  # the chapter picked to wake up to; None is the next one
        self.pick = pick or (self.list[0]["id"] if self.list else None)

    # ------------------------------------------------------------ what's in it
    def _bank(self):
        return getattr(self.sm.get_party(), "bank", None)

    def _read(self):
        from world import storied as S
        rows = S.page(self.sm.player, self.sm.get_party(), self._bank())
        self.list = [r for r in rows if r["have"]] + [r for r in rows if not r["have"]]

    def _row(self):
        return next((r for r in self.list if r["id"] == self.pick), None)

    def _at(self, sid, chapter):
        """The thing as it is, or will be, at a chapter."""
        from world import storied as S
        if (sid, chapter) not in self._made:
            self._made[(sid, chapter)] = S.make(sid, chapter)
        return self._made[(sid, chapter)]

    def _target(self, row):
        """The chapter the button is for: the one clicked, else the next."""
        return self.to if self.to and self.to > row["chapter"] else row["chapter"] + 1

    def _awaken(self):
        from world import storied as S
        row = self._row()
        if row is None:
            return
        if not row["have"]:
            item, self.message = S.buy_back(self.sm.player, self.sm.get_party(), row["id"], self._bank())
            self.message_ok = item is not None
        elif self.keeper is not None:
            self.message_ok, self.message = S.write_chapter(self.sm.player, row["item"], self._target(row))
            self.to = None
            if self.message_ok:
                for m in self.sm.get_party().members:           # it may be on somebody's back right now
                    if hasattr(m, "_recalculate_derived_stats"):
                        m._recalculate_derived_stats()
        self._read()

    def shut(self):
        pass

    # ------------------------------------------------------------ input
    def _most(self):
        return max(0, len(self.list) - (BOX.h - 150) // ROW)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_SPACE):
            return "close"
        if event.type == pygame.MOUSEWHEEL and pygame.mouse.get_pos()[0] > BOX.x + 36 + LEFT_W + 14:
            self._turn(-event.y)
        elif event.type == pygame.MOUSEWHEEL:
            self.scroll = max(0, min(self._most(), self.scroll - event.y))
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self._seal.collidepoint(event.pos):
                return "close"
            if self.go.collidepoint(event.pos):
                self._awaken()
                return None
            for rect, sid in self.rows:
                if rect.collidepoint(event.pos):
                    self.pick, self.message, self.to, self.part = sid, "", None, None
            for way, rect in self.turns.items():
                if rect.collidepoint(event.pos):
                    self._turn(way)
                    return None
            for n, (rect, _item) in enumerate(self.steps, 1 + 5 * self._part()):       # click a chapter further on to wake everything up to it
                if rect.collidepoint(event.pos):
                    self.to, self.message = n, ""
        return None

    def _part(self):
        """Which five chapters are open, counting from nothing."""
        from world import storied as S
        last, row = len(S.CHAPTERS) // S.FIVE, self._row()
        k = self.part if self.part is not None else (min(row["chapter"] + 1, 1 + len(S.CHAPTERS)) - 1) // S.FIVE if row else 0
        return max(0, min(last, k))

    def _turn(self, way):
        from world import storied as S
        self.part = max(0, min(len(S.CHAPTERS) // S.FIVE, self._part() + (1 if way > 0 else -1)))

    # ------------------------------------------------------------ drawing
    def render(self, screen):
        r = self.renderer
        veil = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        veil.fill((5, 7, 16, 175))
        screen.blit(veil, (0, 0))
        kit.panel(screen, BOX, "case", .42, clasp=False)
        name = getattr(self.keeper, "name", None)
        kit.heading(r, screen, name or "Storied", (BOX.x + 36, BOX.y + 26), size=26, wide=LEFT_W - 10)
        self._list(screen)
        pygame.draw.line(screen, (104, 90, 62), (BOX.x + 36 + LEFT_W + 14, BOX.y + 34), (BOX.x + 36 + LEFT_W + 14, BOX.bottom - 36))
        self._path(screen, pygame.Rect(BOX.x + 36 + LEFT_W + 34, BOX.y + 28, BOX.w - LEFT_W - 106, BOX.h - 56))
        kit.seal(screen, self._seal)
        for rect, item in self.steps:
            if rect.collidepoint(pygame.mouse.get_pos()):
                box = show_card(self.sm, pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT)), item, (0, 0))
                if box:                                         # over the left page, so the path it belongs to stays in view
                    show_card(self.sm, screen, item, (BOX.x + 36 + LEFT_W - box.w - 16, max(20, min(rect.y, SCREEN_HEIGHT - box.h - 30)) - 16))

    def _list(self, screen):
        r, x, y = self.renderer, BOX.x + 30, BOX.y + 78
        self.rows = []
        if not self.list:
            for line in r.wrap_text("You haven't found anything with a story yet. Now and then one catches the light where somebody left it.", LEFT_W - 10, font_size=16):
                r.draw_text(screen, line, (x + 6, y), font_size=16, color=GREY)
                y += 24
            return
        shown = (BOX.h - 150) // ROW
        self.scroll = max(0, min(self._most(), self.scroll))
        for row in self.list[self.scroll:self.scroll + shown]:
            rect = pygame.Rect(x, y, LEFT_W, ROW - 5)
            kit.row(screen, rect, on=row["id"] == self.pick, hot=rect.collidepoint(pygame.mouse.get_pos()))
            draw_icon(screen, getattr(self.sm, "icon_ui_helper", None), row["item"], pygame.Rect(x + 5, y + 5, 35, 35), row["item"].rarity)
            r.draw_text(screen, r.truncate(row["name"], LEFT_W - 60, font_size=15), (x + 48, y + 4), font_size=15,
                        color=rarity_colour(row["item"]) if row["have"] else GREY)
            r.draw_text(screen, f"Chapter {row['chapter']}" + ("" if row["have"] or row["away"] else ", and you let it go"), (x + 48, y + 23), font_size=13, color=GREY)
            self.rows.append((rect, row["id"]))
            y += ROW
        if self._most():
            r.draw_text(screen, f"{self.scroll + 1} to {min(len(self.list), self.scroll + shown)} of {len(self.list)}", (x + 6, y + 4), font_size=13, color=GREY)

    def _path(self, screen, at):
        from world import storied as S
        r, row = self.renderer, self._row()
        self.steps, self.go = [], pygame.Rect(0, 0, 0, 0)
        if row is None:
            return
        item, sid, here, player = row["item"], row["id"], row["chapter"], self.sm.player
        pocket = pygame.Rect(at.x, at.y, 76, 76)
        kit.slot(screen, pocket)
        draw_icon(screen, getattr(self.sm, "icon_ui_helper", None), item, pocket.inflate(-14, -14), item.rarity)
        kit.rarity_edge(screen, pocket, rarity_colour(item))
        kit_w = at.w - 150
        r.draw_text_shadow(screen, r.truncate(item.name, kit_w), (pocket.right + 16, at.y + 2), r.bold(20), color=rarity_colour(item))
        r.draw_text(screen, f"Found in {row['zone']}", (pocket.right + 16, at.y + 30), font_size=14, color=GREY)
        for i, line in enumerate(r.wrap_text(f'"{S.everything()[sid]["flavor_text"]}"', kit_w + 40, font_size=15)[:2]):
            r.draw_text(screen, line, (pocket.right + 16, at.y + 50 + 19 * i), font_size=15, color=(255, 209, 0))
        y = at.y + 98
        marks = player.get_material_quantity(S.WAYMARK)
        steps = [(None, None, "Found lying in the world", 0)] + list(S.CHAPTERS)
        first = 1 + S.FIVE * self._part()
        self.turns = {}
        for n, (_il, deed, words, cost) in list(enumerate(steps, 1))[first - 1:first - 1 + S.FIVE]:
            rect = pygame.Rect(at.x - 4, y, at.w + 4, CH - 8)
            made = item if n == here and row["have"] else self._at(sid, n)
            done, following = n <= here, n == (self._target(row) if self.keeper is not None else here + 1)
            if n > here and row["have"]:
                cost = S.chapter_to(player, item, n)["cost"]       # from where it is now, so it adds up as you look down the page
            kit.row(screen, rect, on=n == here or (following and self.keeper is not None), hot=rect.collidepoint(pygame.mouse.get_pos()))
            ink = S.hue(n) or RARITY.get(S.rarity_of(sid, n), RARITY["common"])
            r.draw_text_shadow(screen, f"Chapter {n}", (rect.x + 16, y + 11), r.bold(17), color=(S.hue(n) or kit.GILT) if done or following else GREY)
            r.draw_text(screen, f"Item level {S.level_of(sid, n)}", (rect.x + 16, y + 38), font_size=15, color=ink)
            tx = rect.x + 160
            if n == 1:
                r.draw_text(screen, words, (tx, y + 25), font_size=15, color=GREEN)
            else:
                met = player.level >= 60 and (deed is None or S.has_done(player, deed))
                kit.tick(screen, pygame.Rect(tx, y + 12, 18, 18), met or done)
                r.draw_text(screen, r.truncate(words, rect.right - tx - 130, font_size=15), (tx + 28, y + 12), font_size=15, color=GREEN if met or done else kit.CREAM)
                kit.tick(screen, pygame.Rect(tx, y + 38, 18, 18), done)
                enough = done or marks >= cost
                r.draw_text(screen, f"{cost} Waymarks" + (f" (you have {marks})" if following else ""), (tx + 28, y + 38), font_size=15,
                            color=GREEN if done else kit.CREAM if enough or not following else RED)
            tag = "It's here now" if n == here else "Awakened" if done else ""
            if tag:
                r.draw_text(screen, tag, (rect.right - 16 - r._get_font(font_size=14).size(tag)[0], y + 26), font_size=14, color=kit.GILT if n == here else GREY)
            self.steps.append((rect, made))
            y += CH
        y = at.y + 98 + CH * S.FIVE                                 # the foot stays where it is, however many are on the page
        if len(steps) > S.FIVE:                                     # the other fives
            for way, x, on in ((-1, at.right - 74, first > 1), (1, at.right - 34, first + S.FIVE <= len(steps))):
                c = pygame.Rect(x, at.y + 60, 32, 30)
                kit.plate(screen, c, (34, 44, 82) if on else (16, 20, 40), (150, 126, 70) if on else (60, 66, 90))
                cx, cy = c.center
                pygame.draw.polygon(screen, kit.CREAM if on else (80, 88, 112), [(cx - 5 * way, cy - 7), (cx - 5 * way, cy + 7), (cx + 6 * way, cy)])
                if on:
                    self.turns[way] = c
        self._foot(screen, at, row, y + 4)

    def _foot(self, screen, at, row, y):
        from world import storied as S
        r = self.renderer
        ask = S.chapter_to(self.sm.player, row["item"], self._target(row)) if row["have"] else None
        if row["away"]:                                         # somebody of yours has it, so there's nothing to buy
            r.draw_text(screen, r.truncate(row["away"], at.w, font_size=16), (at.x, y + 10), font_size=16, color=kit.CREAM)
            return
        if not row["have"]:
            self.go = pygame.Rect(at.x, y, 190, 40)
            r.draw_button(screen, self.go, "Buy it back", color=(60, 100, 70))
            draw_coins(r, screen, row["price"], (self.go.right + 16, y + 11), size="normal")
        elif ask is None:
            r.draw_text(screen, "That's all of its story so far.", (at.x, y + 10), font_size=16, color=GREEN)
        elif self.keeper is not None:
            ok = ask["met"] and ask["have"] >= ask["cost"]
            if ok:
                self.go = pygame.Rect(at.x, y, 330, 40)
                r.draw_button(screen, self.go, f"Awaken Chapter {ask['chapter']} for {ask['cost']} Waymarks", color=(60, 100, 70))
            elif not self.message:
                why = f"{ask['needs']} first." if not ask["met"] else f"You need {ask['cost'] - ask['have']} more Waymarks. Callboards pay them."
                r.draw_text(screen, why, (at.x, y + 10), font_size=16, color=kit.CREAM)
        elif not self.message:
            for i, line in enumerate(r.wrap_text(WHERE, at.w, font_size=15)[:2]):
                r.draw_text(screen, line, (at.x, y + 2 + 20 * i), font_size=15, color=GREY)
        if self.message:
            x = self.go.right + 16 if self.go.w else at.x
            if not (not row["have"] and self.go.w):
                r.draw_text(screen, r.truncate(self.message, at.right - x, font_size=15), (x, y + 11), font_size=15, color=GREEN if self.message_ok else RED)
