"""The founding choice, shown the first time you use a waystone with the deed (claude/unmapped_town_design.md, 2).

Ten biomes in two rows: the eight you can found on, and the two strange ones, greyed until the Unmapped opens them.
Click one, then Found to confirm; Esc to think about it. Each card shows a piece of that biome's real baked ground,
so you choose by what it'll look like.
"""
import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT
from world.town import biomes as B

CARD_W, CARD_H, GAP = 210, 150, 12


NAME_MAX = 28


class BiomePicker:
    def __init__(self, renderer, best_depth_60=0, town_rank=0, exclude=None):
        self.renderer = renderer
        self.best = best_depth_60
        self.rank = town_rank            # rank-gated biomes (world/town/biomes.open_to)
        self.exclude = exclude           # re-founding: the land you're already on can't be picked again
        self.chosen = None
        self.card_rects = []
        self.found_rect = None
        self.cancel_rect = None
        self._thumbs = {}
        #: the town's name, typed at founding (not when moving: the overview renames)
        self.name = "" if exclude is None else None
        self.name_rect = None

    def _thumb(self, biome_id):
        if biome_id not in self._thumbs:
            try:
                img = pygame.image.load(f"{B.baked_dir(biome_id)}/ground_0_0.webp")
                img = pygame.transform.smoothscale(img, (CARD_W - 20, 64))
            except (pygame.error, FileNotFoundError):
                img = None
            self._thumbs[biome_id] = img
        return self._thumbs[biome_id]

    def _open(self, bid):
        return bid != self.exclude and B.open_to(bid, self.best, self.rank)

    def handle_event(self, event):
        """None while open; "cancel" to close; a biome id to found there."""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return "cancel"
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and self.chosen:
                return self.chosen
            if self.name is not None:           # typing names the town
                if event.key == pygame.K_BACKSPACE:
                    self.name = self.name[:-1]
                elif event.unicode and event.unicode.isprintable() and len(self.name) < NAME_MAX:
                    self.name += event.unicode
                return None
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            for rect, bid in self.card_rects:
                if rect.collidepoint(event.pos) and self._open(bid):
                    self.chosen = bid
                    return None
            if self.found_rect and self.found_rect.collidepoint(event.pos) and self.chosen:
                return self.chosen
            if self.cancel_rect and self.cancel_rect.collidepoint(event.pos):
                return "cancel"
        return None

    def render(self, screen):
        r = self.renderer
        shade = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 200))
        screen.blit(shade, (0, 0))
        cols = 5
        rows = (len(B.ORDER) + cols - 1) // cols
        box_w = cols * CARD_W + (cols + 1) * GAP
        box_h = rows * CARD_H + (rows + 1) * GAP + 140
        box = pygame.Rect((SCREEN_WIDTH - box_w) // 2, (SCREEN_HEIGHT - box_h) // 2, box_w, box_h)
        r.draw_rect(screen, box, (24, 24, 28))
        r.draw_rect(screen, box, (200, 170, 100), fill=False)
        title = "Where will you move your town?" if self.exclude else "Where will you build?"
        sub = ("Everything you've built and everyone who lives there comes with you. Only the land changes."
               if self.exclude else
               "The land sets the ground and what grows wild. You choose how every building looks later.")
        r.draw_text(screen, title, (box.x + 24, box.y + 14), color=(240, 215, 160), size="large")
        r.draw_text(screen, sub, (box.x + 24, box.y + 52), color=(190, 190, 190))
        self.card_rects = []
        for i, bid in enumerate(B.ORDER):
            b = B.BIOMES[bid]
            rect = pygame.Rect(box.x + GAP + (i % cols) * (CARD_W + GAP),
                               box.y + 80 + (i // cols) * (CARD_H + GAP), CARD_W, CARD_H)
            is_open = self._open(bid)
            picked = bid == self.chosen
            r.draw_rect(screen, rect, (55, 50, 35) if picked else (34, 34, 40))
            r.draw_rect(screen, rect, (240, 200, 110) if picked else (90, 90, 100), fill=False)
            thumb = self._thumb(bid)
            if thumb is not None:
                t = thumb.copy()
                if not is_open:
                    t.fill((70, 70, 70), special_flags=pygame.BLEND_RGB_MULT)
                screen.blit(t, (rect.x + 10, rect.y + 8))
            r.draw_text(screen, b["name"], (rect.x + 10, rect.y + 76),
                        color=(235, 225, 200) if is_open else (130, 130, 130))
            line = b["blurb"] if is_open else ("Your town stands here now." if bid == self.exclude
                                               else B.unlock_line(bid))
            for j, part in enumerate(r.wrap_text(line, CARD_W - 20, size="small")[:2]):
                r.draw_text(screen, part, (rect.x + 10, rect.y + 100 + j * 20),
                            color=(170, 170, 170) if is_open else (110, 110, 110), size="small")
            self.card_rects.append((rect, bid))
        self.found_rect = pygame.Rect(0, 0, 220, 40)
        self.found_rect.bottomright = (box.right - 24, box.bottom - 16)
        self.cancel_rect = pygame.Rect(0, 0, 160, 40)
        self.cancel_rect.bottomleft = (box.x + 24, box.bottom - 16)
        verb = "Move here" if self.exclude else "Found it here"
        label = f"{verb} ({B.BIOMES[self.chosen]['name']})" if self.chosen else "Pick a place first"
        r.draw_button(screen, self.found_rect, label, color=(90, 70, 30) if self.chosen else (50, 50, 55))
        r.draw_button(screen, self.cancel_rect, "Not yet (Esc)")
        if self.name is not None:
            self.name_rect = pygame.Rect(self.cancel_rect.right + 24, self.cancel_rect.y, 360, 40)
            r.draw_rect(screen, self.name_rect, (40, 40, 48))
            r.draw_rect(screen, self.name_rect, (200, 170, 90), fill=False)
            shown = self.name + ("|" if (pygame.time.get_ticks() // 500) % 2 else "")
            r.draw_text(screen, shown if self.name else "Type a name for your town",
                        (self.name_rect.x + 10, self.name_rect.y + 9),
                        color=(240, 225, 190) if self.name else (130, 130, 130))
            r.draw_text(screen, "You can rename it any time from the Town panel.",
                        (self.name_rect.x, self.name_rect.y - 22), color=(150, 150, 150), size="small")

    def town_name(self):
        """The typed name, tidied, or None to keep the default."""
        name = " ".join((self.name or "").split())
        return name or None
