"""The festival games played at a table or the butts (world/town/games.py has the rules and the prizes).

ArcheryGame (the Midsummer Bonfire): five arrows at a target. The sight sways, and each arrow has its own wind. A red
dot shows where the arrow will land, wind included (Kyle, 12 Dec 2026: the first instructions were "weird as shit"), so
it's a game of timing: loose with Space or a click when the dot crosses the gold.

CookingGame (the Harvest Feast): pick a dish from your bags, then three steps at the table, each a needle swinging
across a bar. Stop it in the bright window: season it, cook it through, plate it. The window narrows each step.
The judges eat the dish (one comes out of your bags) and say what they think.

Both take the whole screen while they're up, like build mode, and return "exit" when you're done.
"""
import math
import random

import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT
from world.town import games as G

BOX_W, BOX_H = 760, 560


def _box():
    return pygame.Rect((SCREEN_WIDTH - BOX_W) // 2, (SCREEN_HEIGHT - BOX_H) // 2, BOX_W, BOX_H)


def _frame(r, screen, title, sub):
    shade = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    shade.fill((0, 0, 0, 170))
    screen.blit(shade, (0, 0))
    box = _box()
    r.draw_rect(screen, box, (22, 24, 30))
    r.draw_rect(screen, box, (200, 170, 100), fill=False)
    r.draw_text(screen, title, (box.x + 24, box.y + 14), color=(240, 215, 160), size="large")
    for j, part in enumerate(r.wrap_text(sub, BOX_W - 48, size="small")[:2]):
        r.draw_text(screen, part, (box.x + 24, box.y + 54 + j * 18), color=(180, 180, 185), size="small")
    return box


class ArcheryGame:
    def __init__(self, renderer, hero=None):
        self.r = renderer
        self.hero = hero
        self.t = 0.0
        self.rng = random.Random()
        self.shots = []                # [(dx, dy, points)] in target radii
        self.wind = self._new_wind()
        self.flight = None             # (dx, dy, points, time left) while an arrow's in the air
        self.result = None

    def _new_wind(self):
        a = self.rng.uniform(0, 2 * math.pi)
        s = self.rng.uniform(0.05, 0.32)
        return (math.cos(a) * s, math.sin(a) * s)

    def sight(self):
        """Where the sight is now, in target radii from the centre."""
        t = self.t
        return (0.55 * math.sin(1.3 * t) + 0.22 * math.sin(3.1 * t + 1.1),
                0.45 * math.sin(1.7 * t + 0.6) + 0.18 * math.sin(2.6 * t + 2.0))

    def handle_event(self, event):
        shoot = ((event.type == pygame.KEYDOWN and event.key in (pygame.K_SPACE, pygame.K_RETURN))
                 or (event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1))
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if self.result is not None or not self.shots:
                return "exit"
            return None
        if shoot:
            if self.result is not None:
                return "exit"
            if self.flight is None and len(self.shots) < G.ARCHERY_ARROWS:
                sx, sy = self.sight()
                dx, dy = sx + self.wind[0], sy + self.wind[1]
                self.flight = (dx, dy, G.archery_score(dx, dy), 0.35)
        return None

    def update(self, dt):
        self.t += dt
        if self.flight is not None:
            dx, dy, pts, left = self.flight
            left -= dt
            if left > 0:
                self.flight = (dx, dy, pts, left)
            else:
                self.flight = None
                self.shots.append((dx, dy, pts))
                if len(self.shots) >= G.ARCHERY_ARROWS:
                    total = sum(s[2] for s in self.shots)
                    self.result = G.finish("archery", total, total) + f" You scored {total} out of 50."
                else:
                    self.wind = self._new_wind()

    def render(self, screen):
        r = self.r
        box = _frame(r, screen, "Archery at the Midsummer Bonfire",
                     "You get five arrows. The red dot shows where your arrow will land, with the wind already "
                     "counted in. Press Space or click when the dot is over the gold.")
        cx, cy, rad = box.x + 280, box.y + 300, 190
        colours = [(240, 240, 235), (240, 240, 235), (40, 40, 44), (40, 40, 44), (70, 120, 210), (70, 120, 210),
                   (210, 70, 60), (210, 70, 60), (240, 210, 90), (240, 210, 90)]
        for i in range(10, 0, -1):
            pygame.draw.circle(screen, colours[10 - i], (cx, cy), int(rad * i / 10))
            pygame.draw.circle(screen, (25, 25, 25), (cx, cy), int(rad * i / 10), 1)
        for dx, dy, pts in self.shots:
            px, py = int(cx + dx * rad), int(cy + dy * rad)
            pygame.draw.line(screen, (90, 60, 30), (px, py), (px + 9, py - 9), 3)
            pygame.draw.circle(screen, (20, 20, 20), (px, py), 3)
        if self.result is None:
            sx, sy = self.sight()
            px, py = int(cx + sx * rad), int(cy + sy * rad)
            pygame.draw.circle(screen, (255, 255, 255), (px, py), 14, 2)
            pygame.draw.line(screen, (255, 255, 255), (px - 20, py), (px + 20, py), 1)
            pygame.draw.line(screen, (255, 255, 255), (px, py - 20), (px, py + 20), 1)
            # where the arrow will land: the sight carried by this arrow's wind
            lx, ly = int(cx + (sx + self.wind[0]) * rad), int(cy + (sy + self.wind[1]) * rad)
            pygame.draw.circle(screen, (20, 20, 20), (lx, ly), 8)
            pygame.draw.circle(screen, (235, 60, 60), (lx, ly), 6)
            # the wind, under the target
            wx, wy = box.x + 280, box.bottom - 40
            ex, ey = wx + self.wind[0] * 220, wy + self.wind[1] * 220 * 0.4
            pygame.draw.line(screen, (120, 190, 255), (wx, wy), (int(ex), int(ey)), 4)
            pygame.draw.circle(screen, (120, 190, 255), (int(ex), int(ey)), 6)
            strength = (self.wind[0] ** 2 + self.wind[1] ** 2) ** 0.5
            r.draw_text(screen, "A strong wind" if strength > 0.22 else ("A breeze" if strength > 0.12 else
                        "Barely a breath of wind"), (wx + 120, wy - 10), color=(150, 200, 250), size="small")
        if self.flight is not None:
            dx, dy, _pts, left = self.flight
            f = 1.0 - left / 0.35
            px, py = int(cx + dx * rad * f), int(cy + dy * rad * f + (1 - f) * 220)
            pygame.draw.line(screen, (120, 80, 40), (px, py), (px, py + 18), 3)
        # the card on the right
        x = box.x + 520
        r.draw_text(screen, "Your arrows", (x, box.y + 110), color=(236, 214, 158))
        for i in range(G.ARCHERY_ARROWS):
            got = self.shots[i][2] if i < len(self.shots) else None
            r.draw_text(screen, f"Arrow {i + 1}:  {got if got is not None else '...'}", (x, box.y + 140 + i * 24),
                        color=(225, 220, 210) if got is not None else (140, 140, 150))
        r.draw_text(screen, f"Total:  {sum(s[2] for s in self.shots)}", (x, box.y + 270), color=(240, 215, 160))
        r.draw_text(screen, "The town's best", (x, box.y + 310), color=(236, 214, 158))
        for i, (who, score) in enumerate(sorted(G.entrants("archery", int(G._day())), key=lambda w: -w[1])[:5]):
            r.draw_text(screen, f"{who.split()[0]}: {score}", (x, box.y + 336 + i * 20), color=(190, 190, 195),
                        size="small")
        if self.result:
            for j, part in enumerate(r.wrap_text(self.result + " Press Space to go back to the party.",
                                                 BOX_W - 48, size="small")[:3]):
                r.draw_text(screen, part, (box.x + 24, box.bottom - 70 + j * 18), color=(140, 220, 160), size="small")


class CookingGame:
    def __init__(self, renderer, hero=None):
        self.r = renderer
        self.hero = hero
        self.level = int(getattr(hero, "level", 25) or 25)
        self.choices = G.dishes(hero)[:10]
        self.dish = None
        self.step = 0
        self.points = []
        self.needle = 0.0
        self.t = 0.0
        self.pause = 0.0
        self.result = None
        self.rects = []
        self.judges = [w for w, _s in G.entrants("cooking", int(G._day()), n=8)[-3:]]

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if self.dish is None or self.result is not None:
                return "exit"
            return None
        if self.result is not None:
            if (event.type == pygame.KEYDOWN and event.key in (pygame.K_SPACE, pygame.K_RETURN)) or \
                    (event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1):
                return "exit"
            return None
        if self.dish is None:
            if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
                for rect, c in self.rects:
                    if rect.collidepoint(event.pos):
                        self._pick(c)
            if event.type == pygame.KEYDOWN and pygame.K_1 <= event.key <= pygame.K_9:
                i = event.key - pygame.K_1
                if i < len(self.choices):
                    self._pick(self.choices[i])
            return None
        stop = ((event.type == pygame.KEYDOWN and event.key in (pygame.K_SPACE, pygame.K_RETURN))
                or (event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1))
        if stop and self.pause <= 0:
            window = G.COOK_STEPS[self.step][1]
            self.points.append(G.cook_step_points(self.needle, window))
            self.step += 1
            self.pause = 0.6
            if self.step >= len(G.COOK_STEPS):
                self._judge()
        return None

    def _pick(self, c):
        self.dish = c
        # the judges eat it: one comes out of your bags
        c.quantity = int(c.quantity) - 1
        pool = getattr(self.hero, "consumables", None)
        if pool is not None and c.quantity <= 0:
            pool[:] = [x for x in pool if x is not c]

    def _judge(self):
        base = G.dish_points(self.dish, self.level)
        total = base + sum(self.points)
        line = G.finish("cooking", total, total, extra={"dish": getattr(self.dish, "name", "a dish")})
        says = G.judge_line(total, self.judges[0].split()[0]) if self.judges else ""
        self.result = f"{says} {line} The judges gave you {total} out of 50.".strip()

    def update(self, dt):
        self.t += dt
        if self.pause > 0:
            self.pause -= dt
        speed = 0.9 + 0.35 * self.step
        self.needle = 0.5 + 0.5 * math.sin(self.t * speed * math.pi)

    def render(self, screen):
        r = self.r
        box = _frame(r, screen, "The cooking contest at the Harvest Feast",
                     "Put a dish in front of the judges, then season it, cook it through and plate it. Stop the "
                     "needle in the bright window each time with Space or a click. The window gets narrower.")
        self.rects = []
        if self.dish is None:
            if not self.choices:
                r.draw_text(screen, "You haven't got any food in your bags to put forward. Anything you've cooked or "
                                    "bought will do.", (box.x + 24, box.y + 120), color=(240, 190, 140), size="small")
                r.draw_text(screen, "Press Esc to go back to the party.", (box.x + 24, box.y + 150),
                            color=(180, 180, 185), size="small")
                return
            r.draw_text(screen, "Which dish goes before the judges? (It's eaten, so one comes out of your bags.)",
                        (box.x + 24, box.y + 110), color=(236, 214, 158), size="small")
            for i, c in enumerate(self.choices):
                rect = pygame.Rect(box.x + 24, box.y + 140 + i * 36, BOX_W - 48, 30)
                r.draw_rect(screen, rect, (40, 40, 50))
                r.draw_rect(screen, rect, (120, 110, 80), fill=False)
                r.draw_text(screen, f"{i + 1}.  {c.name}  (level {getattr(c, 'required_level', 1)}, you have "
                                    f"{c.quantity})", (rect.x + 10, rect.y + 6), color=(225, 220, 210), size="small")
                self.rects.append((rect, c))
            return
        r.draw_text(screen, f"Your dish: {self.dish.name}", (box.x + 24, box.y + 110), color=(236, 214, 158))
        for i, (name, window) in enumerate(G.COOK_STEPS):
            y = box.y + 160 + i * 90
            done = i < len(self.points)
            r.draw_text(screen, name + (f":  {self.points[i]} of 10" if done else ""), (box.x + 24, y),
                        color=(225, 220, 210) if (done or i == self.step) else (130, 130, 140))
            bar = pygame.Rect(box.x + 24, y + 28, BOX_W - 48, 22)
            r.draw_rect(screen, bar, (45, 40, 36))
            win = pygame.Rect(0, 0, int(bar.w * window), bar.h)
            win.center = bar.center
            r.draw_rect(screen, win, (230, 190, 90) if i == self.step else (120, 100, 60))
            r.draw_rect(screen, bar, (150, 130, 90), fill=False)
            if i == self.step and self.result is None:
                nx = bar.x + int(self.needle * bar.w)
                pygame.draw.line(screen, (255, 255, 255), (nx, bar.y - 6), (nx, bar.bottom + 6), 3)
        if self.result:
            for j, part in enumerate(r.wrap_text(self.result + " Press Space to go back to the party.",
                                                 BOX_W - 48, size="small")[:5]):
                r.draw_text(screen, part, (box.x + 24, box.bottom - 110 + j * 18), color=(140, 220, 160),
                            size="small")
