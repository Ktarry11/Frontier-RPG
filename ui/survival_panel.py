"""The Survival window over the map (Kyle, 31 Dec 2026): your tents on the left, and what you can track on the right. world/camp.py and world/tracking.py do the work."""
import pygame

from ui import kit

W, H, ROW = 860, 470, 58


def offered(hero, party):
    """Whether there's anything to open it for: somebody knows Survival, or there's a tent in the bags."""
    from world import tracking
    return bool(tents(hero)) or tracking.skill(hero, party) > 0


def tents(hero):
    return sorted((c for c in getattr(hero, "consumables", None) or [] if c.consumable_type == "tent" and c.quantity > 0), key=lambda c: -c.effect_value)


class SurvivalPanel:
    def __init__(self, sm, zm, renderer):
        self.sm, self.zm, self.renderer = sm, zm, renderer
        self.hero, self.party = sm.player, sm.get_party()
        self.top, self.rows, self.box = 0, [], None
        from world import tracking
        self.skill = tracking.skill(self.hero, self.party)
        on = tracking.following(zm.current_zone.name)
        self.tracks = sorted(tracking.here(zm), key=lambda r: r[0] != on) if self.skill else []          # the one you're tracking first

    def handle_event(self, event):
        """"close", ("say", line, good) or None."""
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_i):
            return "close"
        if event.type == pygame.MOUSEWHEEL:
            self.top = max(0, min(max(0, len(self.tracks) - self.fits()), self.top - event.y))
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for r, kind, what in self.rows:
                if r.collidepoint(event.pos):
                    return self._pitch(what) if kind == "tent" else self._follow(*what)
            if self.box is not None and not self.box.collidepoint(event.pos):
                return "close"
        return None

    def _pitch(self, tent):
        from world.camp import pitch
        if tent.required_level > self.hero.level:
            return ("say", f"{tent.name} requires level {tent.required_level}.", False)
        ok, line = pitch(tent, self.hero, self.party, self.zm)
        return ("say", line, ok)

    def _follow(self, name, rare, known):
        from world import tracking
        if rare and self.skill < tracking.RARE_AT:
            return ("say", f"It takes {tracking.RARE_AT} Survival to track something rare.", False)
        on = tracking.follow(name, self.zm.current_zone.name)
        shown = name if known else "something rare"
        return ("say", f"You're tracking {shown}." if on else "You stop tracking.", True)

    @staticmethod
    def fits():
        return (H - 128) // ROW

    def _words(self, screen, text, at, size, color, wide=None):
        if wide:
            f = self.renderer._get_font(font_size=size)
            while text and f.size(text)[0] > wide:
                text = text[:-2].rstrip() + "…" if not text.endswith("…") else text[:-2].rstrip() + "…"
        self.renderer.draw_text(screen, text, at, font_size=size, color=color)

    def _icon(self, cid):
        cache = self.__dict__.setdefault("_icons", {})
        if cid not in cache:
            from entities.consumable_icons import icon_for
            try:
                cache[cid] = pygame.transform.smoothscale(pygame.image.load(f"assets/icons/consumables/{icon_for(cid)}.png").convert_alpha(), (42, 42))
            except (pygame.error, OSError):
                cache[cid] = None
        return cache[cid]

    def render(self, screen):
        from ui.sprite_loader import get_creature_sprite
        from world import camp, tracking
        sw, sh = screen.get_size()
        self.box = box = pygame.Rect((sw - W) // 2, (sh - H) // 2, W, H)
        kit.panel(screen, box, "case", 0.4, clasp=False)
        kit.heading(self.renderer, screen, "Survival", (box.x + 28, box.y + 18))
        if self.skill:
            self._words(screen, f"Skill {self.skill}", (box.x + 170, box.y + 30), 15, kit.CREAM)
        self.rows, mouse = [], pygame.mouse.get_pos()
        half = (W - 84) // 2
        lx, rx, y0 = box.x + 28, box.x + 56 + half, box.y + 76
        # ---- camp
        self._words(screen, "Make camp", (lx, y0), 18, kit.GILT)
        mine = tents(self.hero)
        no = camp.why_not(self.hero, self.zm)
        y = y0 + 32
        for t in mine[:self.fits() - 1]:
            r = pygame.Rect(lx, y, half, ROW - 8)
            self.rows.append((r, "tent", t))
            hot = r.collidepoint(mouse) and not no
            kit.plate(screen, r, (40, 50, 84) if hot else (22, 28, 50), kit.GILT if hot else (70, 78, 108), 1)
            icon = self._icon(t.consumable_id)
            if icon:
                screen.blit(icon, (r.x + 6, r.y + 5))
            self._words(screen, t.name, (r.x + 56, r.y + 6), 16, kit.CREAM if not no else (150, 152, 165))
            n = int(t.effect_value // 5)
            self._words(screen, f"{n} Stamina and {n} Spirit for an hour" if self.hero.level >= 60 else "A full rest, and you wake rested", (r.x + 56, r.y + 28), 13, (160, 200, 165) if not no else (120, 124, 140), half - 66)
            y += ROW
        if not mine:
            self._words(screen, "You haven't got a tent yet.", (lx, y + 4), 15, (165, 168, 185))
            y += 30
        if no:
            for line in self.renderer.wrap_text(no, half, font_size=14):
                self._words(screen, line, (lx, y + 4), 14, (235, 170, 140))
                y += 20
        # ---- tracks
        self._words(screen, "Tracks here", (rx, y0), 18, kit.GILT)
        y = y0 + 32
        if not self.tracks:
            self._words(screen, "There's nothing to track here." if self.skill else "Learn Survival to read the ground.", (rx, y + 4), 15, (165, 168, 185))
        on = tracking.following(self.zm.current_zone.name)
        for name, rare, known in self.tracks[self.top:self.top + self.fits()]:
            r = pygame.Rect(rx, y, half, ROW - 8)
            self.rows.append((r, "track", (name, rare, known)))
            can, hot = not rare or self.skill >= tracking.RARE_AT, r.collidepoint(mouse)
            kit.plate(screen, r, (30, 58, 46) if name == on else (40, 50, 84) if hot and can else (22, 28, 50), (120, 210, 140) if name == on else kit.GILT if hot and can else (70, 78, 108), 2 if name == on else 1)
            c = self.zm.creature_manager.creatures.get(name) or {}
            art = get_creature_sprite(name, c.get("template"), 28) if known else None
            if art is not None:
                k = min(44 / art.get_width(), 44 / art.get_height(), 1.0)
                art = pygame.transform.smoothscale(art, (max(1, int(art.get_width() * k)), max(1, int(art.get_height() * k))))
                screen.blit(art, art.get_rect(center=(r.x + 30, r.centery)))
            else:
                self._words(screen, "?", (r.x + 25, r.y + 12), 22, kit.GILT)
            self._words(screen, name if known else "Something rare", (r.x + 60, r.y + 6), 16, kit.CREAM if can else (150, 152, 165), half - 70)
            line = "You're tracking it. Click to stop." if name == on else f"Needs {tracking.RARE_AT} Survival" if not can else "Rare" if rare else f"You'll meet it about {tracking.how_much(self.skill):g} times as often"
            self._words(screen, line, (r.x + 60, r.y + 28), 13, (150, 225, 165) if name == on else (160, 165, 190), half - 70)
            y += ROW
        if len(self.tracks) > self.fits():
            self._words(screen, "Scroll for more", (rx + half - 100, y0 + 4), 13, (150, 154, 175))
        self._words(screen, "Press I or Esc to close.", (lx, box.bottom - 32), 13, (150, 154, 175))
