"""THE END OF A FIGHT, in the same window as a treasure chest (Kyle, 24 Dec 2026: "should we have a loot screen upon combat victory? Similar style. Shows money, items etc.").

    w = VictoryWindow(renderer, state_manager);  w.render(screen, engine, "Victory!", colour, note);  w.handle_event(event) -> None | "used" | "close" | "log"

On the left, what the fight paid. On the right, everything that dropped: what's still on the ground first, with a button to take it, then what's in your bags already.
Along the bottom, your own rules for what gets picked up (world/loot_rules.py). With the bags full, "Make room" opens them here and you can throw things out.
`finish()` when it shuts: whatever's worth a stamp and had no room goes to the mailbox, as it always has.
"""
import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH
from entities.loot_item import held_stacks, stack_key
from ui import kit
from ui.coin_format import format_coins
from ui.loot_window import GREEN, RED, rarity_colour, show_card
from ui.market_widgets import draw_icon
from world import loot_rules as LR

W, H, PAD, ROW, LEFT_W, CELL = 1060, 600, 36, 46, 270, 64
DIM = (150, 152, 166)


class VictoryWindow:
    def __init__(self, renderer, sm):
        self.renderer, self.sm = renderer, sm
        self.engine = None

    def open(self, engine):
        if self.engine is engine:
            return
        self.engine, self.scroll, self.room, self.picked, self.message, self.message_ok = engine, 0, False, None, "", True
        self.rects, self.rows, self.cells, self.box = {}, [], [], pygame.Rect(0, 0, 0, 0)

    # ------------------------------------------------------------ what's here
    @property
    def left(self):
        return getattr(self.engine, "loot_left", None) or []

    def _wanted(self):
        """What's on the ground that you'd want: not what your own rules leave there."""
        return [x for x in self.left if x.why != "rule"]

    def _gained(self):
        eng = self.engine
        one = getattr(eng, "loot_dropped", None)
        return list(getattr(eng, "loot_gained", None) or ([one] if one else []))

    def _full(self):
        p = self.sm.player
        return p is not None and len(p.inventory) >= p.inventory_capacity

    # ------------------------------------------------------------ taking and leaving
    def _take(self, entry, quiet=False):
        if entry.take(self.sm.player):
            self.engine.loot_left.remove(entry)
            self.engine.loot_gained.append(entry.item)
            if entry.item.name in self.engine.loot_missed:
                self.engine.loot_missed.remove(entry.item.name)
            if not quiet:
                self.message, self.message_ok = f"You picked up {entry.item.name}.", True
            return True
        self.message, self.message_ok = "Your bags are full. You can make room, and throw something out.", False
        return False

    def _take_all(self):
        got = [self._take(e, quiet=True) for e in self._wanted()]
        if got and all(got):
            self.message, self.message_ok = "You picked it all up.", True
        return "used"

    def _on_with_it(self):
        """Space, Enter and the button: everything that you'd want comes with you, and it only shuts when there's nothing left to ask about."""
        if self.room:
            self.room = False
            return "used"
        wanted = self._wanted()
        if wanted and not getattr(self, "_warned", None) is self.engine:
            self._warned = self.engine
            self._take_all()
            if self._wanted():
                return "used"
        return "close"

    def finish(self):
        """What's still on the ground when it shuts: the post for what's worth the stamp, unless it's your own rule that left it."""
        eng = self.engine
        if eng is None:
            return
        from world.mail import post_left_behind
        for e in list(self.left):
            if e.why != "rule" and post_left_behind(self.sm.get_party(), e.sender, e.item, blue=True):
                eng.loot_posted.append(e.item.name)
        eng.loot_left = []

    def _rule(self, key, value):
        LR.set_rule(self.sm.player, key, value)
        if LR.rules_of(self.sm.player)["auto"]:                 # a kinder rule picks up what the last one left
            for e in [e for e in self.left if e.why in ("rule", "wait") and LR.passes(self.sm.player, e.item)]:
                self._take(e, quiet=True)
        return "used"

    # ------------------------------------------------------------ throwing things out
    def _keepsake(self, item):
        return getattr(item, "category", None) == "quest" or getattr(item, "starts_quest_id", None) or getattr(item, "is_quest_item", False)

    def _bag(self):
        """The bags, rubbish first: what you'd throw out is at the top."""
        def key(i):
            return (not LR.is_trash(i), bool(self._keepsake(i)), LR.rank(i), getattr(i, "item_level", 0) or 0)
        return sorted(self.sm.player.inventory, key=key)

    def _toss(self):
        item, bag = self.picked, self.sm.player.inventory
        if item is None or not any(i is item for i in bag):
            return "used"
        if self._keepsake(item):
            self.message, self.message_ok = "You might still need that one.", False
            return "used"
        bag[:] = [i for i in bag if i is not item]
        self.picked, self.message, self.message_ok = None, f"You threw out {item.name}.", True
        return "used"

    def _toss_trash(self):
        bag = self.sm.player.inventory
        n = sum(int(getattr(i, "quantity", 1) or 1) for i in bag if LR.is_trash(i))
        bag[:] = [i for i in bag if not LR.is_trash(i)]
        self.picked, self.message, self.message_ok = None, f"You threw out all of the vendor trash ({n}).", True
        return "used"

    # ------------------------------------------------------------ input
    def handle_event(self, event):
        if self.engine is None:
            return None
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                return self._on_with_it()
            if event.key == pygame.K_ESCAPE:
                if self.room:
                    self.room = False
                    return "used"
                return self._on_with_it()
            return None
        if event.type == pygame.MOUSEWHEEL:
            self.scroll = max(0, self.scroll - event.y)
            return "used"
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return "used" if event.type == pygame.MOUSEBUTTONDOWN else None
        for key, rect in self.rects.items():
            if rect.collidepoint(event.pos):
                return self._press(key)
        if self.room:
            for rect, item in self.cells:
                if rect.collidepoint(event.pos):
                    self.picked, self.message = item, ""
            return "used"
        for rect, entry in self.rows:
            if entry is not None and rect.collidepoint(event.pos):
                self._take(entry)
                return "used"
        return "used" if self.box.collidepoint(event.pos) else self._on_with_it()

    def _press(self, key):
        if key == "on":
            return self._on_with_it()
        if key == "all":
            return self._take_all()
        if key == "log":
            return "log"
        if key == "room":
            self.room, self.scroll, self.picked, self.message = not self.room, 0, None, ""
            return "used"
        if key == "toss":
            return self._toss()
        if key == "trash_out":
            return self._toss_trash()
        rules = LR.rules_of(self.sm.player)
        if key in ("auto", "trash"):
            return self._rule(key, not rules[key])
        return self._rule("floor", key)

    # ------------------------------------------------------------ drawing
    def render(self, screen, engine, result, colour, note=""):
        self.open(engine)
        r = self.renderer
        won = bool(getattr(engine, "victory", False))
        meter = getattr(engine, "fight_meter", None)
        h = H if won else 250 + (30 if note else 0) + (30 + 34 * min(6, len(meter.rows)) if meter is not None and len(meter.rows) > 1 else 0)
        w = W if won else 640
        self.box = box = pygame.Rect((SCREEN_WIDTH - w) // 2, (SCREEN_HEIGHT - h) // 2, w, h)
        kit.panel(screen, box, "case", .42, clasp=False)
        self.rects, self.rows, self.cells = {}, [], []
        kit.heading(r, screen, result.rstrip("!") if self.room is False else "Your Bags", (box.x + PAD, box.y + 28), size=30, wide=w - 2 * PAD)
        card = None
        if won and self.room:
            card = self._bags(screen, box)
        elif won:
            who = self._pay(screen, pygame.Rect(box.x + PAD, box.y + 80, LEFT_W, h - 80 - 128), note)
            card = self._loot(screen, pygame.Rect(box.x + PAD + LEFT_W + 22, box.y + 80, w - 2 * PAD - LEFT_W - 22, h - 80 - 128))
            card = who or card
            self._rules(screen, box)
        else:
            y = box.y + 90
            for line in r.wrap_text(note or ("You got away." if getattr(engine, "fled", False) else "The party's been beaten."), w - 2 * PAD, font_size=17):
                r.draw_text(screen, line, (box.x + PAD, y), font_size=17, color=kit.CREAM)
                y += 26
            card = self._who(screen, pygame.Rect(box.x + PAD, y + 8, w - 2 * PAD, box.bottom - 78 - y))
        self._buttons(screen, box, won)
        if isinstance(card, list):
            from ui.market_widgets import draw_tooltip
            draw_tooltip(r, screen, card, pygame.mouse.get_pos(), width=300)
        elif card is not None:
            show_card(self.sm, screen, card, pygame.mouse.get_pos())

    def _pay(self, screen, area, note):
        r, eng = self.renderer, self.engine
        kit.row(screen, area)
        y = area.y + 14
        r.draw_text_shadow(screen, f"+{getattr(eng, 'exp_earned', 0):,} EXP", (area.x + 16, y), r.bold(22), color=(255, 215, 110))
        y += 36
        coin = getattr(eng, "copper_earned", 0)
        if coin:
            r.draw_text_shadow(screen, format_coins(coin), (area.x + 16, y), r.bold(19), color=(236, 214, 150))
            y += 34
        lines = []
        try:
            from world.faction_manager import get_faction_manager
            fm = get_faction_manager()
            lines += [(f"+{n} with {fm.get(f).name}", (150, 196, 255)) for f, n in list((getattr(eng, "faction_gains", None) or {}).items())[:4]]
        except Exception:                                       # noqa: BLE001 - a line about standing isn't worth losing the window for
            pass
        lines += [(t, (255, 220, 130)) for t in (str(x) for x in getattr(eng, "combat_log", ())) if "leveled up!" in t or "Skinning skill up" in t][:4]
        if note:
            lines.append((note, (236, 140, 130)))
        for text, colour in lines:
            for part in r.wrap_text(text, area.w - 30, font_size=15):
                if y > area.bottom - 24:
                    return
                r.draw_text(screen, part, (area.x + 16, y), font_size=15, color=colour)
                y += 21
            y += 4
        return self._who(screen, pygame.Rect(area.x + 16, y + 6, area.w - 32, area.bottom - y - 14))

    def _who(self, screen, area):
        """Who did what (combat/fight_meter.py): a bar each, red for damage and green for healing. -> a card, if the mouse is on somebody."""
        meter = getattr(self.engine, "fight_meter", None)
        table = meter.table() if meter is not None else []
        fit = min(len(table), max(0, area.h - 24) // 34)
        if len(table) < 2 or not fit:                           # on your own, there's nobody to compare with
            return None
        r, card, y = self.renderer, None, area.y
        most = max(d + h for _n, d, h, _t in table) or 1
        head = "Who did what" if fit == len(table) else f"The best {fit} of {len(table)}"
        r.draw_text(screen, head, (area.x, y), font_size=13, color=DIM)
        pygame.draw.line(screen, (70, 78, 104), (area.x + r._get_font("normal", 13).size(head)[0] + 8, y + 9), (area.right, y + 9))
        y += 22
        for name, dealt, healed, taken in table[:fit]:
            row = pygame.Rect(area.x, y, area.w, 31)
            r.draw_text(screen, r.truncate(name, area.w - 80, font_size=14), (area.x, y), font_size=14, color=kit.CREAM)
            words = f"{dealt + healed:,}"
            r.draw_text(screen, words, (area.right - r._get_font("normal", 14).size(words)[0], y), font_size=14, color=(214, 208, 190))
            bar = pygame.Rect(area.x, y + 20, area.w, 6)
            pygame.draw.rect(screen, (16, 20, 34), bar, border_radius=3)
            a, b = bar.w * dealt // most, bar.w * healed // most
            if a:
                pygame.draw.rect(screen, (204, 84, 66), (bar.x, bar.y, a, bar.h), border_radius=3)
            if b:
                pygame.draw.rect(screen, (88, 186, 104), (bar.x + a, bar.y, b, bar.h), border_radius=3)
            if row.collidepoint(pygame.mouse.get_pos()):
                card = [(name, (255, 226, 160)), (f"Damage: {dealt:,}", (236, 140, 122)), (f"Healing: {healed:,}", (140, 222, 150)), (f"Damage taken: {taken:,}", (206, 202, 190))]
            y += 34
        return card

    def _entries(self):
        """[(item, the Left or None, what it says at the end, its colour)]: what's on the ground first, then the best of what you've got."""
        says = {"full": ("No room", RED), "rule": ("Left", DIM), "wait": ("Take", GREEN)}
        out = [(e.item, e, "Take" if e.why == "full" and not self._full() else says[e.why][0], GREEN if e.why == "full" and not self._full() else says[e.why][1])
               for e in sorted(self.left, key=lambda e: (e.why == "rule", -LR.rank(e.item)))]
        seen = set()
        for it in sorted(self._gained(), key=lambda i: -LR.rank(i)):
            what = stack_key(it) or id(it)
            if what not in seen:                                # a stack that grew twice is still the one stack
                seen.add(what)
                out.append((it, None, "", DIM))
        return out

    def _how_many(self, item):
        """(how many this fight gave you, what to say about the rest of them). Kyle, 27 Dec 2026, about a quest item that said x4: "this reads as me
        getting 4 quest items not as getting 1 and having 4"."""
        key, before = stack_key(item), getattr(self.engine, "held_before", None)
        if key is None or before is None:
            return 1, ""
        held = held_stacks(self.sm.player).get(key, 0)
        got = max(1, held - before.get(key, 0))
        if getattr(item, "category", None) == "quest":
            from world.quest_manager import get_quest_manager
            want = get_quest_manager().item_wanted(key[1])
            return got, f"{min(held, want)} of {want}" if want else ""
        return got, f"{held} in bags" if held > got else ""

    def _loot(self, screen, area):
        r, mouse, hovered = self.renderer, pygame.mouse.get_pos(), None
        entries = self._entries()
        trash = getattr(self.engine, "trash_gained", 0)
        fit = area.h // ROW
        rows = len(entries) + bool(trash)
        self.scroll = min(self.scroll, max(0, rows - fit))
        if not rows:
            r.draw_text(screen, "There was nothing on them.", (area.x + 10, area.y + 14), font_size=17, color=DIM)
            return None
        y = area.y
        for k in range(self.scroll, min(rows, self.scroll + fit)):
            row = pygame.Rect(area.x, y, area.w - 16, ROW - 4)
            if k >= len(entries):
                kit.row(screen, row, hot=row.collidepoint(mouse))
                if row.collidepoint(mouse):
                    hovered = self._trash_card()
                worth = getattr(self.engine, "trash_value", 0)
                bit = next((i for i in reversed(self.sm.player.inventory) if LR.is_trash(i)), None)
                if bit is not None:
                    pocket = pygame.Rect(row.x + 6, row.y + 2, 38, 38)
                    kit.slot(screen, pocket)
                    draw_icon(screen, getattr(self.sm, "icon_ui_helper", None), bit, pocket.inflate(-7, -7), "poor")
                r.draw_text(screen, f"Vendor trash x{trash}" + (f", worth {format_coins(worth)}" if worth else ""), (row.x + 58, row.centery - 10), font_size=16, color=(176, 176, 176))
                y += ROW
                continue
            item, entry, says, colour = entries[k]
            hot = row.collidepoint(mouse)
            kit.row(screen, row, on=entry is not None and entry.why != "rule", hot=hot)
            pocket = pygame.Rect(row.x + 6, row.y + 2, 38, 38)
            kit.slot(screen, pocket)
            draw_icon(screen, getattr(self.sm, "icon_ui_helper", None), item, pocket.inflate(-7, -7), getattr(item, "rarity", "common"))
            kit.rarity_edge(screen, pocket, rarity_colour(item))
            note = ""
            if entry is None:
                qty, note = self._how_many(item)
            else:
                qty = int(getattr(item, "quantity", 1) or 1) if not getattr(item, "is_gear", False) else 1
            name = r.truncate(item.name + (f" x{qty}" if qty > 1 else ""), row.w - 160, font_size=17)
            if note:
                wide = r._get_font(font_size=14).size(note)[0]
                r.draw_text(screen, note, (row.right - 12 - wide, row.centery - 9), font_size=14, color=GREEN if "of" in note.split() and note.split()[0] == note.split()[-1] else (200, 190, 160))
            r.draw_text_shadow(screen, name, (row.x + 58, row.centery - 11), r.bold(16), color=rarity_colour(item) if says != "Left" else DIM)
            if says:
                tag = pygame.Rect(row.right - 88, row.y + 7, 78, ROW - 18)
                if says != "No room":
                    kit.leather(r, screen, tag, "Take" if says == "Left" else says, on=says == "Take", size=13)
                else:
                    r.draw_text(screen, says, (tag.x + 6, row.centery - 9), font_size=14, color=colour)
            if hot:
                hovered = item
            self.rows.append((row, entry))
            y += ROW
        if rows > fit:
            track = pygame.Rect(area.right - 10, area.y, 10, fit * ROW - 4)
            tall = max(24, track.h * fit // rows)
            kit.thumb(screen, pygame.Rect(track.x, track.y + (track.h - tall) * self.scroll // (rows - fit), 10, tall))
        return hovered

    def _trash_card(self):
        """What the one line of vendor trash is made of."""
        count, price = {}, {}
        for name, each in getattr(self.engine, "trash_names", ()):
            count[name], price[name] = count.get(name, 0) + 1, each
        lines = [(name + (f" x{n}" if n > 1 else "") + f": {format_coins(price[name] * n)}", (190, 190, 190)) for name, n in sorted(count.items(), key=lambda kv: -price[kv[0]] * kv[1])[:12]]
        return [("Vendor trash", (255, 226, 160))] + lines + [("Any vendor will buy it.", DIM)]

    def _rules(self, screen, box):
        """Your own rules for what gets picked up, and they're for every fight after this one as well."""
        r, rules = self.renderer, LR.rules_of(self.sm.player)
        x, y = box.x + PAD, box.bottom - 112
        for key, words in (("auto", "Auto loot"), ("trash", "Vendor trash")):
            tick = pygame.Rect(x, y + 3, 20, 20)
            kit.tick(screen, tick, rules[key])
            wide = r._get_font("normal", 15).size(words)[0]
            r.draw_text(screen, words, (x + 30, y + 3), font_size=15, color=kit.CREAM)
            self.rects[key] = pygame.Rect(x - 2, y, wide + 40, 28)
            x += wide + 62
        r.draw_text(screen, "Pick up gear:", (x, y + 3), font_size=15, color=DIM)
        x += 108
        for key in LR.FLOORS:
            rect = pygame.Rect(x, y, 124, 27)
            kit.leather(r, screen, rect, LR.FLOOR_WORDS[key], on=rules["floor"] == key, size=13)
            self.rects[key] = rect
            x += 130

    def _bags(self, screen, box):
        r, mouse, hovered = self.renderer, pygame.mouse.get_pos(), None
        p, bag = self.sm.player, self._bag()
        r.draw_text(screen, "Pick something that you can do without. It's gone for good once you've thrown it out.", (box.x + PAD, box.y + 72), font_size=16, color=kit.CREAM)
        area = pygame.Rect(box.x + PAD, box.y + 104, box.w - 2 * PAD, box.h - 104 - 122)
        per = area.w // (CELL + 6)
        lines = (len(bag) + per - 1) // per
        fit = area.h // (CELL + 6)
        self.scroll = min(self.scroll, max(0, lines - fit))
        for k, item in enumerate(bag[self.scroll * per:(self.scroll + fit) * per]):
            cell = pygame.Rect(area.x + k % per * (CELL + 6), area.y + k // per * (CELL + 6), CELL, CELL)
            kit.slot(screen, cell, hot=cell.collidepoint(mouse))
            draw_icon(screen, getattr(self.sm, "icon_ui_helper", None), item, cell.inflate(-9, -9), getattr(item, "rarity", "common"))
            kit.rarity_edge(screen, cell, rarity_colour(item))
            qty = int(getattr(item, "quantity", 1) or 1)
            if qty > 1:
                r.draw_text_shadow(screen, str(qty), (cell.right - 8 - 8 * len(str(qty)), cell.bottom - 20), r.bold(13), color=(255, 255, 255))
            if item is self.picked:
                pygame.draw.rect(screen, (255, 220, 120), cell.inflate(4, 4), 3, border_radius=5)
            if cell.collidepoint(mouse):
                hovered = item
            self.cells.append((cell, item))
        r.draw_text(screen, f"{len(p.inventory)} of {p.inventory_capacity} full", (box.x + PAD, box.bottom - 108), font_size=15, color=RED if self._full() else DIM)
        return hovered

    def _buttons(self, screen, box, won):
        r, x, by = self.renderer, box.x + PAD, box.bottom - 66
        if self.message:
            words = r.truncate(self.message, box.w - 2 * PAD - 190, font_size=15)
            r.draw_text(screen, words, (box.x + PAD + (0 if not self.room else 160), box.bottom - 132 if not self.room else box.bottom - 108), font_size=15, color=GREEN if self.message_ok else RED)
        names = []
        if won and self.room:
            names = [("toss", "Throw it out", 150)] if self.picked is not None else []
            if any(LR.is_trash(i) for i in self.sm.player.inventory):
                names.append(("trash_out", "Throw out all the vendor trash", 270))
            names.append(("room", "Back to the loot", 170))
        elif won:
            if self._wanted():
                names.append(("all", "Take it all", 140))
            if self._full():
                names.append(("room", "Make room", 140))
        for key, label, wide in names:
            self.rects[key] = pygame.Rect(x, by, wide, 38)
            r.draw_button(screen, self.rects[key], label, color=(60, 100, 70) if key == "all" else (130, 50, 40) if key in ("toss", "trash_out") else None)
            x += wide + 10
        if not self.room:
            self.rects["on"] = pygame.Rect(box.right - PAD - 140, by, 140, 38)
            r.draw_button(screen, self.rects["on"], "Carry on", color=None if self._wanted() else (60, 100, 70))
            self.rects["log"] = pygame.Rect(self.rects["on"].x - 170, by, 160, 38)
            r.draw_button(screen, self.rects["log"], "Combat log (L)")
