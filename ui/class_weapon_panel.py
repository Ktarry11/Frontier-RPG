"""A class weapon's own panel (world/class_weapons.py): what it can be, side by side, with a button to change it; how strong it is and what the next step asks; and another one
for somebody else of the same class. Right-click the weapon in the bags or on the character to open it."""
import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH
from ui import kit

GREEN, RED, GREY, BLUE = (140, 226, 140), (255, 150, 130), (150, 158, 184), (120, 190, 255)


def _wrap(font, text, width):
    lines, cur = [], ""
    for w in str(text).split():
        t = f"{cur} {w}".strip()
        if font.size(t)[0] <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur] if cur else lines


class ClassWeaponPanel:
    def __init__(self, renderer, sm, item, wearer, bag):
        self.r, self.sm, self.item, self.wearer, self.bag = renderer, sm, item, wearer, bag
        self.note, self.good = "", True
        self.buttons = {}
        from world import class_weapons as CW
        self.CW = CW
        n = len(CW.forms(item))
        self.box = pygame.Rect(0, 0, min(SCREEN_WIDTH - 24, max(900, 110 + n * 288)), 640)
        self.box.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

    def _player(self):
        return self.sm.player

    # ------------------------------------------------------------------------------------------ what's pressed
    def handle_event(self, event):
        """-> "close" when it's done with."""
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_i, pygame.K_b):
            return "close"
        if event.type != pygame.MOUSEBUTTONDOWN or getattr(event, "button", 1) != 1:
            return None
        if not self.box.collidepoint(event.pos):
            return "close"
        for what, rect in self.buttons.items():
            if rect.collidepoint(event.pos):
                if what == "close":
                    return "close"
                if what == "stronger":
                    self.good, self.note = self.CW.strengthen(self._player(), self.item, self.wearer)
                elif what == "another":
                    self.good, self.note = self.CW.another(self._player(), self.item)
                else:
                    self.good, self.note = self.CW.turn(self.wearer, self.item, what, self.bag)
                return None
        return None

    # ------------------------------------------------------------------------------------------ what's drawn
    def _button(self, screen, key, rect, words, on=True):
        kit.button(screen, rect, ("btn_green" if key != "close" else "btn") if on else "btn_off")
        self.r.draw_text_shadow(screen, words, rect.center, self.r.bold(15), color=kit.CREAM if on else GREY, center=True)
        if on:
            self.buttons[key] = rect

    def render(self, screen):
        veil = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        veil.fill((4, 6, 14, 170))
        screen.blit(veil, (0, 0))
        r, b, CW = self.r, self.box, self.CW
        self.buttons = {}
        kit.panel(screen, b, "case", .42, clasp=False)
        c = CW.of(self.item)
        row = CW.everything()[c["id"]]
        kit.heading(r, screen, f"{row['class']} Weapon", (b.x + 36, b.y + 26), size=26, wide=b.w - 200)
        r.draw_text(screen, f"Item level {self.item.item_level}. Change it whenever you aren't fighting. Each form keeps its own enchantment and gems.", (b.x + 36, b.y + 64), font_size=14, color=kit.CREAM_DIM)
        self._button(screen, "close", pygame.Rect(b.right - 128, b.y + 26, 96, 32), "Close")
        forms = row["forms"]
        gap, left = 14, b.x + 34
        w = (b.w - 68 - gap * (len(forms) - 1)) // len(forms)
        for i, f in enumerate(forms):
            self._form(screen, pygame.Rect(left + i * (w + gap), b.y + 92, w, 412), f, f["key"] == c["form"], c["rank"])
        self._ladder(screen, pygame.Rect(left, b.y + 514, b.w - 68, 100), c["rank"])
        if self.note:
            r.draw_text(screen, r.truncate(self.note, b.w - 80, font_size=15), (b.x + 38, b.bottom - 52), font_size=15, color=GREEN if self.good else RED)

    def _form(self, screen, at, form, now, rank):
        from combat.weapon_damage import card_damage
        from entities.power_scale import item_stat_line
        from ui.item_kind import item_kind
        from ui.market_widgets import draw_icon
        from combat.proc_text import describe as _proc_text
        r, item = self.r, self.CW.make(self.CW.of(self.item)["id"], form["key"], rank)
        kit.plate(screen, at, (30, 40, 78) if now else (16, 20, 40), (226, 190, 104) if now else (74, 82, 116))
        x, y, w = at.x + 14, at.y + 12, at.w - 28
        pocket = pygame.Rect(x, y, 56, 56)
        kit.slot(screen, pocket)
        draw_icon(screen, getattr(self.sm, "icon_ui_helper", None), item, pocket.inflate(-10, -10), "epic")
        kit.rarity_edge(screen, pocket, (163, 53, 238))
        for k, line in enumerate(_wrap(r.bold(17), item.name, w - 68)[:2]):
            r.draw_text_shadow(screen, line, (x + 68, y + 2 + k * 20), r.bold(17), color=(201, 120, 255))
        r.draw_text(screen, form["label"], (x + 68, y + 44), font_size=14, color=kit.GILT)
        y += 70
        line = lambda t, col, size=14, step=18: (r.draw_text(screen, t, (x, line.y), font_size=size, color=col), setattr(line, "y", line.y + step))      # noqa: E731
        line.y = y
        line(item_kind(item) or "", kit.CREAM_DIM)
        if item.weapon_type == "shield":
            line(f"{int(item.armor_value)} Armor, {int(item.block_value)} Block", kit.CREAM)
        else:
            lo, hi = card_damage(item)
            line(f"{lo} to {hi} damage, speed {item.attack_speed:g}", kit.CREAM)
        for k, v in item.primary_stats.items():
            line(f"+{int(v)} {k.title()}", kit.CREAM)
        for k, v in item.secondary_stats.items():
            line(item_stat_line(k, v), kit.CREAM)
        line.y += 4
        font = r._get_font(None, 13)
        for t in _wrap(font, _proc_text(item.proc, self.wearer.level, self.wearer), w):
            line(t, GREEN, 13, 16)
        line.y += 4
        room = (at.bottom - 50 - line.y) // 16
        said = _wrap(font, f"\"{item.flavor_text}\"" if '"' not in item.flavor_text else item.flavor_text, w)
        if len(said) <= room:
            for t in said:
                line(t, (222, 190, 120), 13, 16)
        go = pygame.Rect(at.x + 14, at.bottom - 44, w, 32)
        if now:
            r.draw_text_shadow(screen, "This is what it is now", go.center, r.bold(15), color=kit.GILT, center=True)
        else:
            self._button(screen, form["key"], go, "Change to this")

    def _ladder(self, screen, at, rank):
        r, CW, p = self.r, self.CW, self._player()
        kit.plate(screen, at, (16, 20, 40), (74, 82, 116))
        x = at.x + 16
        r.draw_text_shadow(screen, "Strength", (x, at.y + 10), r.bold(16), color=kit.GILT)
        for i, (il, *_rest) in enumerate(CW.ranks()):
            cell = pygame.Rect(x + i * 62, at.y + 36, 54, 28)
            kit.plate(screen, cell, (52, 66, 120) if i < rank else (22, 26, 46), (226, 190, 104) if i == rank - 1 else (74, 82, 116))
            r.draw_text_shadow(screen, str(il), cell.center, r.bold(15), color=kit.CREAM if i < rank else GREY, center=True)
        ask = CW.next_rank(p, self.item)
        tx, have = x + len(CW.ranks()) * 62 + 14, CW.paid(p)
        if ask is None:
            r.draw_text(screen, "It's as strong as it gets, for now.", (tx, at.y + 41), font_size=15, color=kit.CREAM)
        else:
            kit.tick(screen, pygame.Rect(tx, at.y + 28, 18, 18), ask["met"])
            r.draw_text(screen, ask["needs"], (tx + 26, at.y + 29), font_size=15, color=GREEN if ask["met"] else kit.CREAM)
            enough = have >= ask["cost"]
            kit.tick(screen, pygame.Rect(tx, at.y + 54, 18, 18), enough)
            r.draw_text(screen, f"{ask['cost']} raid materials ({have} in your bags)", (tx + 26, at.y + 55), font_size=15, color=GREEN if enough else kit.CREAM)
            self._button(screen, "stronger", pygame.Rect(at.right - 226, at.y + 14, 210, 32), f"Raise it to {ask['item_level']}", on=ask["met"] and enough)
        self._button(screen, "another", pygame.Rect(at.right - 226, at.y + 54, 210, 32), f"Forge another ({CW.ANOTHER})", on=have >= CW.ANOTHER)
        r.draw_text(screen, "Raid materials are Zero-Glass, Stormtide Pearls, Storm-Forged Ingots and Eclipse Embers.", (x, at.bottom - 22), font_size=12, color=GREY)
