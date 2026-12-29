"""Need/Greed roll windows (coop/rolls.py): one small gold-framed frame per item, stacked down the right.

Each shows the item's icon and name in its rarity colour, a bar running down the time left, and Need, Greed and
Pass. Hovering anywhere on the frame but the buttons shows the item's card, who in your party it would be an upgrade
for (or who could wear it, or nobody), and beside it the piece the best fit wears in that slot now. Once you've
chosen, the frame says what you chose; when the roll's done it says who won it for a few seconds, then goes.
"""
import time

import pygame

from config import SCREEN_WIDTH
from ui import frontier_kit as K
from ui import theme

W, H = 330, 96


class RollFrames:
    def __init__(self, party_of=None):
        self.hits = []              # (rect, rid, choice)
        self._hover = None
        #: party_of(player) -> the party's members, for "an upgrade for ..." (default: the player alone)
        self.party_of = party_of

    def draw(self, screen, renderer, icons, player, top=110, right=SCREEN_WIDTH - 20, rolls=None):
        from ui.market_widgets import RARITY_COLOUR, draw_icon
        if rolls is None:
            from coop.rolls import get_rolls
            rolls = get_rolls()
        self.hits = []
        self._hover = None
        now = time.monotonic()
        y = top
        mouse = pygame.mouse.get_pos()
        for rid, m in rolls.showing()[:4]:
            rect = pygame.Rect(right - W, y, W, H)
            K.toast_box(renderer, screen, rect)
            K.frame(screen, rect)
            icon = pygame.Rect(rect.x + 12, rect.y + 12, 44, 44)
            K.slot(screen, icon, lit=True)
            try:
                from world.market import goods as G
                draw_icon(screen, icons, G.unpack(m["good"]), icon, m["rarity"])
            except Exception:                                # noqa: BLE001
                pass
            buttons = pygame.Rect(icon.right + 6, rect.y + 32, W - 74, 34)
            if rect.collidepoint(mouse) and not (buttons.collidepoint(mouse) and not m["pick"] and not m["result"]):
                self._hover = m["good"]
                self._hover_at = rect
            name = m["name"]
            f = renderer._get_font("small")
            while f.size(name)[0] > W - 80 and len(name) > 4:
                name = name[:-2].rstrip() + "."
            renderer.draw_text_shadow(screen, name, (icon.right + 10, rect.y + 10), f,
                                      color=RARITY_COLOUR.get(m["rarity"], theme.TEXT))
            if m["result"]:
                for i, line in enumerate(renderer.wrap_text(m["result"], W - 80, size="small")[:2]):
                    renderer.draw_text(screen, line, (icon.right + 10, rect.y + 34 + i * 18), size="small",
                                       color=K.GOLD_TEXT)
            elif m["pick"]:
                renderer.draw_text(screen, f"You chose {m['pick'].title()}. Waiting for the others.",
                                   (icon.right + 10, rect.y + 34), size="small", color=theme.TEXT_DIM)
            else:
                bx = icon.right + 10
                for label, choice, gold in (("Need", "need", True), ("Greed", "greed", False), ("Pass", "pass", False)):
                    b = K.KitButton((bx, rect.y + 34, 80, 30), label, gold=gold)
                    b.draw(renderer, screen)
                    self.hits.append((b.rect, rid, choice))
                    bx += 84
            # the time left
            left = max(0.0, m["until"] - now) / max(1.0, m["secs"])
            bar = pygame.Rect(rect.x + 12, rect.bottom - 16, W - 24, 6)
            pygame.draw.rect(screen, (14, 16, 26), bar, border_radius=3)
            if not m["result"]:
                fill = bar.copy()
                fill.w = int(bar.w * left)
                pygame.draw.rect(screen, (230, 190, 90) if left > 0.25 else (230, 110, 80), fill, border_radius=3)
            pygame.draw.rect(screen, K.GOLD_DIM, bar, 1, border_radius=3)
            y += H + 8
        if self._hover is not None:
            # beside the frames, never over them: the card to their left, what's worn now to its left
            at = self._hover_at
            self._card(screen, renderer, self._hover, player, (at.x - 320 - 22, at.y - 12))

    def _card(self, screen, renderer, good, player, mouse):
        """The item's own card, who in your party could use it, and beside it what the best fit wears there now."""
        from ui.market_widgets import draw_tooltip, good_lines
        from world.market import goods as G
        lines = list(good_lines(good, player))
        worn = None
        try:
            from ui.gear_fit import sidegrades, who_wants
            item = G.unpack(good)
            party = player and getattr(self, "party_of", None)
            members = party(player) if party else [player]
            users, ups = who_wants(item, [m for m in members if m is not None])
            lines.append(("", theme.TEXT_DIM))
            if ups:
                for m, gain, w in ups[:3]:
                    lines.append((f"An upgrade for {m.name}: {gain} item level{'s' if gain != 1 else ''} over what "
                                  f"{'you wear' if m is player else 'they wear'} there.", (120, 230, 130)))
                worn = (ups[0][0], ups[0][2])
            elif sidegrades(item, users):
                sides = sidegrades(item, users)
                for m, why, _w in sides[:3]:
                    lines.append((f"A sidegrade for {m.name} ({why}).", (135, 190, 240)))
                worn = (sides[0][0], sides[0][2])
            elif users:
                names = ", ".join(m.name for m in users[:4])
                lines.append((f"{names} could wear it, but it isn't an upgrade.", (200, 200, 210)))
                eq = users[0].equipment
                slot = users[0].auto_equip_slot(item) or getattr(item, "slot", None)
                worn = (users[0], eq.get_equipped(slot) if slot else None)
            else:
                lines.append(("Nobody in your party can use it.", (235, 130, 110)))
        except Exception:                                    # noqa: BLE001
            pass
        box = draw_tooltip(renderer, screen, lines, mouse, width=320)
        if worn and worn[1] is not None and box is not None:
            who, piece = worn
            wl = [(f"{'You wear' if who is player else who.name + ' wears'} now:", theme.TEXT_DIM)] + \
                list(good_lines(G.pack(piece), player))
            draw_tooltip(renderer, screen, wl, (box.x - 320 - 6 - 16, box.y - 12), width=300)

    def handle_event(self, event, rolls=None):
        """True when a roll button took the click."""
        if event.type != pygame.MOUSEBUTTONDOWN or getattr(event, "button", 1) != 1:
            return False
        if rolls is None:
            from coop.rolls import get_rolls
            rolls = get_rolls()
        for rect, rid, choice in self.hits:
            if rect.collidepoint(event.pos):
                rolls.pick(rid, choice)
                return True
        return False
