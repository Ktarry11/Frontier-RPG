"""The Constellation: the whole sky, to look round and light (world/constellation.py), and Atlas's "Begin Again" (world/prestige.py).

Kyle, 25 Dec 2026: "very PoE like..so absolutely monstrous in size. For you and recruits. Everyone will start different zones." His own notes on
the first drawing: "the classes need to be way more seperated, and there needs to be WAY more nodes."

YOUR SKY'S THE RIGHT WAY UP. The ring's turned so that whoever you're looking at has their own picture at the top.
  drag, or the arrows       look round            wheel     nearer and further
  click a star              buy it, and whatever's missing on the way to it. The way lights up before you do
  click a choice            both halves, and you pick. Click one you've got to change your mind, for nothing
  right click one of yours  give it back, a gold a point (twice, if others hang on it)
  type                      find every star that says that
Nothing's drawn that isn't on the screen, and a view that hasn't moved is kept as one picture.
"""
import math
import random

import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH
from core.game_states import GameState
from ui import kit, sky_art
from ui.screens.base_screen import BaseScreen
from ui.market_widgets import TextBox
from world import constellation as C

SIDE = pygame.Rect(0, 0, 268, SCREEN_HEIGHT)
VIEW = pygame.Rect(268, 0, SCREEN_WIDTH - 268, SCREEN_HEIGHT)
NEAR, FAR = 1.15, 0.052
GOLD, WHITE, GREY, GREEN, RED, BLUE = (240, 208, 130), (232, 236, 246), (150, 164, 196), (130, 226, 150), (238, 140, 126), (140, 184, 255)
SMALL = ("small", "belt", "deep")
SIZE = {"small": 9, "belt": 9, "deep": 10, "notable": 19, "road": 17, "choice": 22, "great": 27, "corridor": 21, "crossing": 24, "comet": 19, "keystone": 27, "herald": 24,
        "legend": 34, "centre": 42}
WHAT = {"small": "Star", "belt": "Star", "deep": "Star", "notable": "Notable", "road": "Notable", "choice": "Choice", "great": "Great Choice", "corridor": "Notable",
        "crossing": "Crossing", "comet": "Comet", "keystone": "Keystone", "herald": "Herald", "legend": "Legend", "centre": "The First Star"}
TINT = {"small": (150, 178, 236), "belt": (120, 212, 204), "deep": (206, 156, 236), "notable": (250, 214, 130), "road": (250, 214, 130), "choice": (255, 176, 96), "great": (255, 140, 92),
        "corridor": (120, 236, 206), "crossing": (120, 236, 206), "comet": (190, 220, 255), "keystone": (236, 120, 120), "herald": (214, 140, 255), "legend": (255, 224, 150), "centre": (255, 255, 255)}


class ConstellationScreen(BaseScreen):
    def __init__(self, state_manager, icon_ui_helper=None):
        super().__init__(state_manager)
        self.who = None                     # whose sky it is
        self.cx, self.cy, self.zoom, self.turn = 0.0, 0.0, 0.5, 0.0
        self.said, self.said_ok = "", True
        self.hover, self._way, self._drag, self._moved = None, None, None, False
        self.pick = None                    # a choice that's open: {"id", "own", "rects"}
        self.rite = None                    # Atlas's panel: {"who", "start", "rects", "sure"}
        self.teacher = False
        self.sure = None                    # a star you've right clicked once
        self.find = TextBox((14, SCREEN_HEIGHT - 104, 240, 28), max_len=24, placeholder="Find a star...")
        self._found, self._found_for = set(), None
        self._kept, self._stars_art, self._back = (None, None), {}, None
        self._mist, self._puffs = None, {}
        self._faces, self._buttons, self._at = [], [], {}
        self.back_to = GameState.OVERWORLD

    # ------------------------------------------------------------ opening it
    def open(self, who=None, teacher=False, back_to=GameState.OVERWORLD):
        party = self.state_manager.get_party()
        self.teacher, self.back_to = teacher, back_to
        self.pick = self.rite = self.sure = None
        self.said, self.find.text = "", ""
        self._look_at(who or party.player)

    def _people(self):
        party = self.state_manager.get_party()
        return [m for m in party.members + party.bench if not getattr(m, "finder_guest", None)]

    def _look_at(self, who):
        self.who, self.hover, self.pick = who, None, None
        h = C.star(C.home(who)) or C.star("warrior.start")
        self.turn = -math.atan2(h["x"], -h["y"])
        x, y = self._spin(h["x"], h["y"])
        self.cx, self.cy, self.zoom = x, y - 60, 0.56
        self._place()

    def _spin(self, x, y):
        c, s = math.cos(self.turn), math.sin(self.turn)
        return x * c - y * s, x * s + y * c

    def _place(self):
        """Where every star is with this sky the right way up."""
        self._at = {i: self._spin(s["x"], s["y"]) for i, s in C.sky()["stars"].items()}

    def to_screen(self, p):
        return (p[0] - self.cx) * self.zoom + VIEW.centerx, (p[1] - self.cy) * self.zoom + VIEW.centery

    def _to_sky(self, pos):
        return (pos[0] - VIEW.centerx) / self.zoom + self.cx, (pos[1] - VIEW.centery) / self.zoom + self.cy

    # ------------------------------------------------------------ input
    def handle_event(self, event):
        if self.who is None:
            self.open()
        if self.rite is not None:
            return self._rite_event(event)
        if self.pick is not None:
            return self._pick_event(event)
        if self.find.handle(event):
            return None
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.find.text:
                    self.find.text = ""
                else:
                    self._leave()
            elif event.key == pygame.K_HOME:
                self._look_at(self.who)
        elif event.type == pygame.MOUSEWHEEL:
            pos = pygame.mouse.get_pos()
            if VIEW.collidepoint(pos):
                self._zoom(1.18 ** event.y, pos)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if SIDE.collidepoint(event.pos):
                self._side_click(event.pos)
            else:
                self._drag, self._moved = event.pos, False
        elif event.type == pygame.MOUSEMOTION:
            if self._drag:
                dx, dy = event.pos[0] - self._drag[0], event.pos[1] - self._drag[1]
                if self._moved or abs(dx) + abs(dy) > 5:
                    self._moved = True
                    self.cx, self.cy = self.cx - dx / self.zoom, self.cy - dy / self.zoom
                    self._bound()
                    self._drag = event.pos
            else:
                self._hover_at(event.pos)
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            was, self._drag = self._drag, None
            if was and not self._moved:
                self._hover_at(event.pos)
                if self.hover:
                    self._click(self.hover)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3 and VIEW.collidepoint(event.pos):
            self._hover_at(event.pos)
            if self.hover:
                self._let_go(self.hover)
        return None

    def _zoom(self, k, pos):
        a = self._to_sky(pos)
        self.zoom = max(FAR, min(NEAR, self.zoom * k))
        b = self._to_sky(pos)
        self.cx, self.cy = self.cx + a[0] - b[0], self.cy + a[1] - b[1]
        self._bound()

    def _bound(self):
        self.cx, self.cy = max(-6000, min(6000, self.cx)), max(-6000, min(6000, self.cy))

    def _leave(self):
        self.state_manager.transition_to(self.back_to)

    def _hover_at(self, pos):
        old, self.hover = self.hover, None
        if VIEW.collidepoint(pos) and self.zoom > 0.11:
            x, y = self._to_sky(pos)
            best, st = max(14, 20 / self.zoom if self.zoom < 0.5 else 26), C.sky()["stars"]
            for i, p in self._at.items():
                if abs(p[0] - x) < best and abs(p[1] - y) < best:
                    d = math.hypot(p[0] - x, p[1] - y) - (6 if st[i]["kind"] not in SMALL else 0)
                    if d < best:
                        best, self.hover = d, i
        if self.hover != old:
            self._way = C.path(self.who, self.hover) if self.hover and self.hover not in C.owned(self.who) else None
            self.sure = None

    def _say(self, text, ok=True):
        self.said, self.said_ok = text, ok

    def _click(self, sid):
        s = C.star(sid)
        have = sid in C.owned(self.who)
        if s.get("options"):
            no = None if have else C.why_not(self.who, sid)
            self.pick = {"id": sid, "own": have, "no": no, "rects": []}
            return
        if have or s.get("start"):
            return
        ok, line = C.take(self.who, sid)
        self._say(line, ok)
        self._way = None

    def _let_go(self, sid):
        if sid not in C.owned(self.who):
            return
        from entities.coins import coins
        cut = C.hangs_on(self.who, sid)
        price = sum(C.star(s)["cost"] for s in [sid, *cut]) * C.REFUND_COPPER
        if self.sure != sid:
            self.sure = sid
            more = f", and the {len(cut)} that hang on it" if cut else ""
            self._say(f"Right click again to give it back{more}, for {coins(price)}.", True)
            return
        ok, line = C.give_back(self.who, sid, self.state_manager.get_party())
        self._say(line, ok)
        self.sure = None

    def _side_click(self, pos):
        for r, who in self._faces:
            if r.collidepoint(pos):
                self._look_at(who)
                return
        for r, what in self._buttons:
            if not r.collidepoint(pos):
                continue
            if what == "close":
                self._leave()
            elif what == "home":
                self._look_at(self.who)
            elif what == "whole":
                self.cx = self.cy = 0.0
                self.zoom = 0.056
            elif what == "spend":
                n = C.suggest(self.who)
                self._say(f"{n} star{'s' if n != 1 else ''} lit." if n else "There's nothing to spend, or nowhere near enough to spend it on.", bool(n))
            elif what == "reset":
                from entities.coins import coins
                if self.sure != "all":
                    self.sure = "all"
                    p = C.reset_price(self.who)
                    self._say(f"Click again to put out every star, for {coins(p) if p else 'nothing'}.")
                    return
                ok, line = C.reset(self.who, self.state_manager.get_party())
                self._say(line, ok)
            elif what == "rite":
                self._open_rite()
            self.sure = None
            return

    # ------------------------------------------------------------ a choice
    def _pick_event(self, event):
        p = self.pick
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.pick = None
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for r, i in p["rects"]:
                if r.collidepoint(event.pos):
                    if p["own"]:
                        C.choose(self.who, p["id"], i)
                        self._say(C.star(p["id"])["options"][i]["name"] + ".")
                    else:
                        ok, line = C.take(self.who, p["id"], pick=i)
                        self._say(line if not ok else C.star(p["id"])["options"][i]["name"] + ".", ok)
                    self.pick = None
                    return
            self.pick = None
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            self.pick = None

    def _render_pick(self, screen):
        p, s = self.pick, C.star(self.pick["id"])
        n = len(s["options"])
        self._scrim(screen)
        w = 300
        box = pygame.Rect(0, 0, n * w + (n + 1) * 22, 300)
        box.center = VIEW.center
        kit.panel(screen, box, "case", 0.36, shadow=True, clasp=False, sheer=64)
        r = self.renderer
        way, cost = ([], 0) if p["own"] else C.path(self.who, p["id"])
        r.draw_text(screen, "Change your mind" if p["own"] else WHAT[s["kind"]], (box.centerx, box.y + 24), size="large", color=GOLD, center=True)
        sub = "It's free, and it's for as long as you like." if p["own"] else p["no"] or (f"{cost} point{'s' if cost != 1 else ''}" + (f", with the {len(way) - 1} stars on the way" if way and len(way) > 1 else "")
                                                                                       + f". You've {C.left(self.who)}." if way is not None else "There's no way here yet.")
        r.draw_text(screen, sub, (box.centerx, box.y + 58), color=RED if p["no"] else GREY, center=True)
        p["rects"] = []
        for i, o in enumerate(s["options"]):
            c = pygame.Rect(box.x + 22 + i * (w + 22), box.y + 80, w, 196)
            on = p["own"] and C.picks(self.who).get(p["id"], 0) == i
            hot = c.collidepoint(pygame.mouse.get_pos()) and not p["no"]
            kit.plate(screen, c, (34, 44, 82) if on else (28, 36, 66) if hot else (16, 20, 40), GOLD if on or hot else (70, 84, 130))
            r.draw_text(screen, o["name"], (c.centerx, c.y + 20), color=GOLD, center=True)
            y = c.y + 46
            for line in r.wrap_text(o["text"], w - 28, size="normal"):
                r.draw_text(screen, line, (c.x + 14, y), color=WHITE)
                y += 21
            if on:
                r.draw_text(screen, "Yours", (c.centerx, c.bottom - 18), size="small", color=GREEN, center=True)
            if not p["no"]:
                p["rects"].append((c, i))

    # ------------------------------------------------------------ Atlas's part
    def _open_rite(self):
        from world.start_zones import get_available_starts
        starts = get_available_starts()
        tm_id = getattr(self.state_manager._live_zone_manager(), "start_id", None)
        now = next((k for k, s in enumerate(starts) if s.start_id == tm_id), 0)
        self.rite = {"who": self.who, "start": now, "starts": starts, "rects": [], "sure": False}

    def _rite_event(self, event):
        from world import prestige as P
        q = self.rite
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.rite = None
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            what = next((w for r, w in q["rects"] if r.collidepoint(event.pos)), None)
            if what == "no":
                self.rite = None
            elif isinstance(what, tuple) and what[0] == "who":
                q["who"], q["sure"] = what[1], False
            elif isinstance(what, tuple) and what[0] == "start":
                q["start"], q["sure"] = what[1], False
            elif what == "go":
                if not q["sure"]:
                    q["sure"] = True
                    return
                who, me = q["who"], q["who"] is self.state_manager.get_party().player
                ok, line = P.prestige(self.state_manager, who, q["starts"][q["start"]].start_id if me else None)
                self.rite = None
                self._say(line, ok)
                if ok:
                    self._look_at(who)
                    if me:
                        self.teacher = False
                        self.back_to = GameState.OVERWORLD

    def _render_rite(self, screen):
        from world import prestige as P
        q, r = self.rite, self.renderer
        self._scrim(screen)
        box = pygame.Rect(0, 0, 760, 540)
        box.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        kit.panel(screen, box, "case", 0.36, shadow=True, clasp=False, sheer=64)
        r.draw_text(screen, "Begin Again", (box.centerx, box.y + 28), size="large", color=GOLD, center=True)
        q["rects"] = []
        y = box.y + 72
        for m in self._people():
            c = pygame.Rect(box.x + 30, y, 262, 40)
            on, no = m is q["who"], P.why_not(m, self.state_manager)
            kit.plate(screen, c, (40, 52, 96) if on else (16, 20, 40), GOLD if on else (70, 84, 130))
            r.draw_text(screen, r.truncate(m.name, 170), (c.x + 12, c.y + 4), color=WHITE if not no else GREY)
            lv = f"Level {m.level}" + (f", prestige {m.prestige_level}" if m.prestige_level else "")
            r.draw_text(screen, lv, (c.x + 12, c.y + 22), size="small", color=GREEN if not no else GREY)
            q["rects"].append((c, ("who", m)))
            y += 45
            if y > box.bottom - 80:
                break
        who, me = q["who"], q["who"] is self.state_manager.get_party().player
        no = P.why_not(who, self.state_manager)
        x, w, y = box.x + 322, box.right - 30 - (box.x + 322), box.y + 72
        r.draw_text(screen, f"{who.name}, prestige {who.prestige_level + 1}", (x, y), color=GOLD)
        y += 30
        pts = f"{C.POINTS_A_PRESTIGE} points"
        text = [(f"Back to level 1. {pts} to spend in the sky, and {min(P.XP_MOST, P.XP_A_PRESTIGE * (who.prestige_level + 1))}% more experience from then on.", WHITE),
                ("Gold, bags, mounts, trades, reputation, skills you've paid for and stars are all kept. What's being worn goes in Atlas's chest and comes back as it can be worn.", WHITE)]
        if me:
            text += [("The world's quests can be done again. Mulgore's story and your companions' own quests stay done.", WHITE),
                     ("Companions who are far above you go home. They'll be there when you're near them again. Anybody here at 60 can begin again too, before you do.", GREY)]
        else:
            text += [(f"{who.name} climbs it again at your side, and can't be caught up by asking them back.", GREY)]
        for t, col in text:
            for line in r.wrap_text(t, w, size="normal"):
                r.draw_text(screen, line, (x, y), color=col)
                y += 21
            y += 8
        if me and not no:
            r.draw_text(screen, "Where will you wake up?", (x, y), color=GOLD)
            y += 26
            for k, s in enumerate(q["starts"]):
                c = pygame.Rect(x + (k % 2) * (w // 2 + 2), y + (k // 2) * 38, w // 2 - 6, 32)
                r.draw_button(screen, c, s.label, color=(70, 90, 130) if k == q["start"] else (36, 40, 56))
                q["rects"].append((c, ("start", k)))
        if no:
            r.draw_text(screen, no, (box.centerx, box.bottom - 78), color=RED, center=True)
        elif q["sure"]:
            r.draw_text(screen, "There's no undoing this one. Click again if you're sure.", (box.centerx, box.bottom - 78), color=GOLD, center=True)
        go, back = pygame.Rect(box.centerx - 178, box.bottom - 58, 170, 42), pygame.Rect(box.centerx + 8, box.bottom - 58, 170, 42)
        if not no:
            r.draw_button(screen, go, "I'm sure" if q["sure"] else "Begin again", color=(58, 92, 66))
            q["rects"].append((go, "go"))
        r.draw_button(screen, back, "Not today")
        q["rects"].append((back, "no"))

    # ------------------------------------------------------------ drawing
    def _scrim(self, screen):
        s = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        s.fill((4, 6, 16, 170))
        screen.blit(s, (0, 0))

    def _night(self):
        """The dark behind it all: painted once."""
        if self._back is None and sky_art.picture("night.jpg") is not None:
            self._back = pygame.transform.smoothscale(sky_art.picture("night.jpg"), (round(VIEW.h * 16 / 9), VIEW.h)).subsurface(
                ((round(VIEW.h * 16 / 9) - VIEW.w) // 2, 0, VIEW.w, VIEW.h)).copy()
            self._back.fill((205, 205, 212), special_flags=pygame.BLEND_RGB_MULT)       # the stars you can light have to be the brightest thing on it
        if self._back is None:
            rnd, W, H = random.Random(11), VIEW.w, VIEW.h
            small = pygame.Surface((W // 8, H // 8))
            small.fill((7, 10, 28))
            for _ in range(46):
                x, y, rad = rnd.randrange(W // 8), rnd.randrange(H // 8), rnd.randrange(14, 40)
                col = rnd.choice(((10, 16, 46), (18, 14, 44), (8, 22, 48), (22, 16, 38)))
                g = pygame.Surface((rad * 2, rad * 2))
                for k in range(rad, 0, -2):
                    f = (1 - k / rad) ** 2 * 0.5
                    pygame.draw.circle(g, tuple(int(c * f) for c in col), (rad, rad), k)
                small.blit(g, (x - rad, y - rad), special_flags=pygame.BLEND_RGB_ADD)
            b = pygame.transform.smoothscale(small, (W, H))
            for _ in range(520):
                v = rnd.randrange(40, 130)
                b.set_at((rnd.randrange(W), rnd.randrange(H)), (v, v, min(255, v + 34)))
            for _ in range(60):
                x, y, v = rnd.randrange(W), rnd.randrange(H), rnd.randrange(90, 170)
                pygame.draw.circle(b, (v, v, min(255, v + 40)), (x, y), 1)
            self._back = b
        return self._back

    def _art(self, kind, state, px):
        """One star's picture: `state` is lit, near (it could be bought from here), dark or shut."""
        key = (kind, state, px)
        if key not in self._stars_art:
            R = px * 3 if state in ("lit", "near") else px * 2
            S = 3
            s = pygame.Surface((R * 2 * S, R * 2 * S), pygame.SRCALPHA)
            c, m, t = R * S, px * S, TINT[kind]
            dim = {"lit": 1.0, "near": 0.82, "dark": 0.66, "shut": 0.36}[state]
            col = tuple(int(v * dim) for v in t)
            if state in ("lit", "near"):
                top = 0.5 if state == "lit" else 0.18
                for k in range(26, 0, -1):
                    f = k / 26
                    a = int(255 * top * (1 - f) ** 2)
                    pygame.draw.circle(s, (*t, a), (c, c), int(m + (R * S - m) * f))
            if kind in SMALL:
                pygame.draw.circle(s, col, (c, c), int(m * (0.62 if state != "lit" else 0.74)))
                if state == "lit":
                    pygame.draw.circle(s, (255, 252, 236), (c, c), int(m * 0.46))
            else:
                pts = {"notable": 4, "road": 4, "corridor": 4, "comet": 4, "choice": 6, "crossing": 6, "great": 8, "keystone": 5, "herald": 6, "legend": 8, "centre": 12}[kind]
                pygame.draw.circle(s, (10, 14, 34), (c, c), int(m * 0.98))
                pygame.draw.circle(s, col, (c, c), int(m * 0.98), max(2, int(m * 0.11)))
                shape = []
                for i in range(pts * 2):
                    rad, ang = m * (0.80 if i % 2 == 0 else 0.34 if pts < 8 else 0.5), math.pi * i / pts - math.pi / 2
                    shape.append((c + rad * math.cos(ang), c + rad * math.sin(ang)))
                pygame.draw.polygon(s, (255, 248, 224) if state == "lit" else col, shape)
                if kind in ("choice", "great", "crossing", "legend"):
                    pygame.draw.circle(s, col, (c, c), int(m * 0.72), max(1, int(m * 0.05)))
            self._stars_art[key] = pygame.transform.smoothscale(s, (R * 2, R * 2))
        return self._stars_art[key]

    def _sky(self, screen):
        have = set(C.owned(self.who))
        key = (round(self.cx, 1), round(self.cy, 1), round(self.zoom, 4), id(self.who), len(have), tuple(sorted(C.picks(self.who).items())), C.depth())
        if self._kept[0] != key:
            pic = self._night().copy()
            self._draw_sky(pic, have)
            self._kept = (key, pic)
        screen.blit(self._kept[1], VIEW)

    def _draw_sky(self, pic, have):
        sky, z, deep = C.sky(), self.zoom, C.depth()
        st, at, near = sky["stars"], self._at, sky["near"]
        ox, oy = VIEW.w / 2 - self.cx * z, VIEW.h / 2 - self.cy * z
        have = have | {C.home(self.who)}
        W, H = VIEW.w, VIEW.h
        pos = {}
        for i, (x, y) in at.items():
            sx, sy = x * z + ox, y * z + oy
            if -90 < sx < W + 90 and -90 < sy < H + 90:
                pos[i] = (sx, sy)
        for (gx, gy), wide, col in self._clouds():
            x, y = self._spin(gx, gy)
            r = int(wide * z)
            sx, sy = x * z + ox, y * z + oy
            if r > 5 and -r < sx < W + r and -r < sy < H + r:
                im = self._cloud(col, r)
                pic.blit(im, (sx - r, sy - r), special_flags=pygame.BLEND_RGB_ADD)
        mine = C.home(self.who).split(".")[0]
        for k, (gx, gy, wide, round_) in sky_art.figures(st, sky["ring"]).items():
            x, y = self._spin(gx, gy)
            sx, sy, r = x * z + ox, y * z + oy, wide * z * 0.72
            if -r < sx < W + r and -r < sy < H + r:
                im = sky_art.figure(k, wide * z, round_ + self.turn, (0.62 if k == mine else 0.40) * (1.0 if z < 0.7 else 0.8))
                if im is not None:
                    pic.blit(im, (sx - im.get_width() / 2, sy - im.get_height() / 2), special_flags=pygame.BLEND_RGB_ADD)
        im = sky_art.figure("heart", 760 * z, 0, 0.5 if deep >= 6 else 0.3)
        if im is not None:
            pic.blit(im, (ox - im.get_width() / 2, oy - im.get_height() / 2), special_flags=pygame.BLEND_RGB_ADD)
        if z > 0.14:
            f = "small" if z < 0.3 else "normal"
            for cls in sky["ring"]:
                g = st[f"{cls.lower().replace(' ', '_')}.gate"]
                x, y = self._spin(g["x"] * 0.965, g["y"] * 0.965)
                self._label(pic, cls, x * z + ox, y * z + oy, f)
            for cor in sky["corridors"]:
                x, y = at[cor["id"] + ".cross"]
                self._label(pic, cor["name"], x * z + ox, (y + 78) * z + oy, f)
            for d in sky["districts"]:
                x, y = at[d["id"] + ".legend"]
                self._label(pic, d["name"], x * z + ox, (y + 92) * z + oy, f)
        wide = z > 0.32
        for a, b in sky["lines"]:
            if a not in pos and b not in pos:
                continue
            pa = pos.get(a) or (at[a][0] * z + ox, at[a][1] * z + oy)
            pb = pos.get(b) or (at[b][0] * z + ox, at[b][1] * z + oy)
            comet = st[a].get("comet") and st[b].get("comet")
            if a in have and b in have:
                if wide:
                    pygame.draw.line(pic, (120, 92, 40), pa, pb, 6)
                pygame.draw.line(pic, (255, 224, 146), pa, pb, 2)
            elif comet:
                n = 26
                for i in range(0, n, 2):
                    t0, t1 = i / n, (i + 1) / n
                    pygame.draw.line(pic, (58, 74, 116), (pa[0] + (pb[0] - pa[0]) * t0, pa[1] + (pb[1] - pa[1]) * t0), (pa[0] + (pb[0] - pa[0]) * t1, pa[1] + (pb[1] - pa[1]) * t1))
            else:
                shut = max(st[a]["gate"], st[b]["gate"]) > deep
                col = (92, 116, 178) if a in have or b in have else (38, 46, 80) if shut else (74, 92, 150)
                pygame.draw.aaline(pic, col, pa, pb)
        for i, (sx, sy) in pos.items():
            s = st[i]
            state = "lit" if i in have else "shut" if s["gate"] > deep else "near" if any(b in have for b in near.get(i, ())) else "dark"
            px = max(2, int(round(SIZE[s["kind"]] * (z ** 0.8) * 0.98)))
            if z < 0.16 and s["kind"] in SMALL:
                v = TINT[s["kind"]]
                k = {"lit": 1, "near": 0.9, "dark": 0.55, "shut": 0.3}[state]
                pygame.draw.circle(pic, (255, 236, 180) if state == "lit" else tuple(int(c * k) for c in v), (sx, sy), 2 if state == "lit" else 1)
                continue
            medal = sky_art.medal(i, state, round(px * 1.3)) if px > 5 else None
            if medal is None or state in ("lit", "near"):
                im = self._art(s["kind"], state, px)
                pic.blit(im, (sx - im.get_width() / 2, sy - im.get_height() / 2))
            if medal is not None:
                pic.blit(medal, (sx - medal.get_width() / 2, sy - medal.get_height() / 2))

    def _clouds(self):
        """[(where, how wide, color)]: a cloud behind every class's part of the sky, in the color of its icon, and one behind each corridor and the heart."""
        if self._mist is None:
            sky, self._mist = C.sky(), []
            st = sky["stars"]
            for cls in sky["ring"]:
                k = cls.lower().replace(" ", "_")
                col = self._color_of(cls)
                for end, wide in ((".star", 560), (".gate", 640)):
                    s = st[k + end]
                    self._mist.append(((s["x"] * 0.95, s["y"] * 0.95), wide, col))
            for cor in sky["corridors"]:
                s = st[cor["id"] + ".cross"]
                self._mist.append(((s["x"], s["y"]), 700, (14, 44, 40)))
            for d in sky["districts"]:
                s = st[d["id"] + ".legend"]
                self._mist.append(((s["x"], s["y"]), 620, (44, 18, 34)))
        return self._mist

    @staticmethod
    def _color_of(cls):
        import colorsys
        from ui.class_portrait import get_class_icon
        im = get_class_icon(cls, 16)
        x = y = 0.0
        if im is not None:
            for i in range(256):
                r, g, b = im.get_at((i % 16, i // 16))[:3]
                h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
                x, y = x + math.cos(h * math.tau) * s * v, y + math.sin(h * math.tau) * s * v
        return tuple(int(c * 58) for c in colorsys.hsv_to_rgb((math.atan2(y, x) / math.tau) % 1, 0.72, 1))

    def _cloud(self, col, r):
        """One soft cloud, made small and stretched; the last few sizes are kept."""
        key = (col, r)
        if key not in self._puffs:
            if len(self._puffs) > 90:
                self._puffs.clear()
            s = pygame.Surface((48, 48))
            for k in range(24, 0, -1):
                f = (1 - k / 24) ** 1.6
                pygame.draw.circle(s, tuple(int(c * f) for c in col), (24, 24), k)
            self._puffs[key] = pygame.transform.smoothscale(s, (r * 2, r * 2))
        return self._puffs[key]

    def _label(self, pic, text, x, y, size):
        if -120 < x < VIEW.w + 120 and -30 < y < VIEW.h + 30:
            self.renderer.draw_text(pic, text, (int(x), int(y)), size=size, color=(128, 146, 196), center=True)

    def render(self, screen):
        if self.who is None or self.who not in self._people():
            self.open()
        self._hold_keys()
        self._sky(screen)
        self._over(screen)
        self._side(screen)
        if self.rite is not None:
            self._render_rite(screen)
        elif self.pick is not None:
            self._render_pick(screen)
        elif self.hover:
            self._card(screen, self.hover)

    def _hold_keys(self):
        if self.find.focus or self.pick or self.rite:
            return
        k, step = pygame.key.get_pressed(), 9 / self.zoom
        dx = (k[pygame.K_RIGHT] - k[pygame.K_LEFT]) * step
        dy = (k[pygame.K_DOWN] - k[pygame.K_UP]) * step
        if dx or dy:
            self.cx, self.cy = self.cx + dx, self.cy + dy
            self._bound()

    def _over(self, screen):
        """What changes from one moment to the next: the way you'd go, what you're looking for, and the star under the mouse."""
        clip = screen.get_clip()
        screen.set_clip(VIEW)
        t = pygame.time.get_ticks() / 1000
        if self._way and self._way[0]:
            ids, cost = self._way
            enough = cost <= C.left(self.who)
            col = (150, 240, 170) if enough else (240, 150, 130)
            have = set(C.owned(self.who)) | {C.home(self.who)}
            start = next((b for b in C.sky()["near"][ids[0]] if b in have), ids[0])
            pts = [self.to_screen(self._at[i]) for i in [start, *ids]]
            pygame.draw.lines(screen, col, False, pts, 3)
            for i, p in zip(ids, pts[1:]):
                pygame.draw.circle(screen, col, p, max(3, int(SIZE[C.star(i)["kind"]] * self.zoom ** 0.8 + 3)), 2)
        if self.find.text != self._found_for:
            self._found_for, q = self.find.text, self.find.text.strip().lower()
            self._found = set() if len(q) < 3 else {i for i, s in C.sky()["stars"].items()
                                                   if q in (s["name"] + " " + s["text"] + " " + " ".join(o["name"] + " " + o["text"] for o in s.get("options", ()))).lower()}
        for i in self._found:
            x, y = self.to_screen(self._at[i])
            if VIEW.left - 9 < x < VIEW.right + 9 and -9 < y < VIEW.bottom + 9:
                pygame.draw.circle(screen, (255, 250, 200), (x, y), max(5, int(SIZE[C.star(i)["kind"]] * self.zoom ** 0.8 + 6 + 2 * math.sin(t * 5))), 2)
        if self.hover:
            x, y = self.to_screen(self._at[self.hover])
            pygame.draw.circle(screen, WHITE, (x, y), int(SIZE[C.star(self.hover)["kind"]] * self.zoom ** 0.8 + 5), 2)
        screen.set_clip(clip)

    def _card(self, screen, sid):
        s, r, have = C.star(sid), self.renderer, sid in C.owned(self.who)
        lines = [("Pick one" if s.get("options") and not have else s["name"] if not s.get("options") else "Your choice", GOLD, "normal")]
        lines.append((f"{WHAT[s['kind']]}, {s['region']}" + ("" if s.get("start") else f"   {s['cost']} point{'s' if s['cost'] != 1 else ''}"), GREY, "small"))
        w = 330
        if s.get("options"):
            on = C.picks(self.who).get(sid, 0) if have else None
            for i, o in enumerate(s["options"]):
                lines.append((o["name"] + ("   (yours)" if i == on else ""), GREEN if i == on else BLUE, "normal"))
                lines += [(x, WHITE, "small") for x in r.wrap_text(o["text"], w - 24, size="small")]
        else:
            lines += [(x, WHITE, "normal") for x in r.wrap_text(s["text"], w - 24, size="normal")]
        no = None if have else C.why_not(self.who, sid)
        if have:
            lines.append(("Right click to give it back." if not s.get("options") else "Click to change your mind. Right click to give it back.", GREY, "small"))
        elif s.get("start"):
            pass
        elif no:
            lines.append((no, RED, "small"))
        elif self._way and self._way[0]:
            n, cost = len(self._way[0]), self._way[1]
            left = C.left(self.who)
            lines.append((f"{cost} point{'s' if cost != 1 else ''}" + (f" with the {n - 1} on the way." if n > 1 else ".") + f" You've {left}.", GREEN if cost <= left else RED, "small"))
        else:
            lines.append(("There's no way here yet from what you've lit.", RED, "small"))
        h = 20 + sum(22 if z != "small" else 18 for _t, _c, z in lines)
        x, y = pygame.mouse.get_pos()
        box = pygame.Rect(x + 22, y + 14, w, h)
        if box.right > SCREEN_WIDTH - 6:
            box.right = x - 18
        box.bottom = min(box.bottom, SCREEN_HEIGHT - 6)
        box.top = max(6, box.top)
        kit.plate(screen, box, (10, 13, 30), (150, 126, 70))
        yy = box.y + 10
        for text, col, size in lines:
            r.draw_text(screen, text, (box.x + 12, yy), size=size, color=col)
            yy += 22 if size != "small" else 18

    # ------------------------------------------------------------ the side
    def _side(self, screen):
        from ui.class_portrait import get_class_icon as class_icon
        r, who = self.renderer, self.who
        kit.panel(screen, SIDE, "case", 0.36, shadow=False, clasp=False, sheer=64)
        r.draw_text(screen, "The Constellation", (18, 14), color=GOLD)
        self._faces, self._buttons = [], []
        y = 44
        people = self._people()
        for k, m in enumerate(people[:12]):
            c = pygame.Rect(16 + (k % 6) * 40, y + (k // 6) * 40, 36, 36)
            kit.plate(screen, c, (40, 52, 96) if m is who else (16, 20, 40), GOLD if m is who else (70, 84, 130))
            ic = class_icon(m.char_class, 28)
            if ic is not None:
                screen.blit(ic, ic.get_rect(center=c.center))
            if C.left(m) > 0:
                pygame.draw.circle(screen, GREEN, (c.right - 5, c.y + 5), 4)
            self._faces.append((c, m))
        y += 40 * ((min(12, len(people)) + 5) // 6) + 8
        r.draw_text(screen, r.truncate(who.name, 230), (18, y), color=WHITE)
        r.draw_text(screen, f"Level {who.level} {who.char_class}" + (f", prestige {who.prestige_level}" if who.prestige_level else ""), (18, y + 21), size="small", color=GREY)
        y += 46
        total, used = C.points(who), C.spent(who)
        r.draw_text(screen, f"{total - used}", (18, y), size="large", color=GREEN if total > used else GREY)
        r.draw_text(screen, f"to spend, of {total}", (62, y + 7), color=GREY)
        y += 40
        if not C.is_open(who):
            for line in r.wrap_text("Clear a dungeon on heroic, and watch your mail." if not getattr(who, "recruit_id", None) else f"{who.name} has to prestige once before any of it lights.", 232, size="small"):
                r.draw_text(screen, line, (18, y), size="small", color=RED)
                y += 17
            y += 6
        r.draw_text(screen, "How deep you can go", (18, y), color=GOLD)
        y += 24
        deep = C.depth()
        for g, (what, short) in C.GATES.items():
            on = g <= deep
            pygame.draw.circle(screen, GREEN if on else (70, 84, 130), (25, y + 8), 5, 0 if on else 1)
            r.draw_text(screen, short, (38, y), size="small", color=WHITE if on else GREY)
            r.draw_text(screen, "open" if on else {1: "a heroic", 2: "a mythic", 3: "a raid", 4: "Fallen Bluffs", 5: "not yet", 6: "not yet"}[g], (150, y), size="small", color=GREEN if on else (104, 118, 156))
            y += 19
        y += 8
        got = C.cleared_points()
        if got and C.is_open(who):
            r.draw_text(screen, "From what you've cleared", (18, y), color=GOLD)
            y += 23
            for what, n in got[:5 if self.teacher else 7]:
                r.draw_text(screen, r.truncate(what, 190, size="small"), (18, y), size="small", color=GREY)
                r.draw_text(screen, f"+{n}", (222, y), size="small", color=GREEN)
                y += 17
        by = SCREEN_HEIGHT - 212
        rows = [[("home", "My Stars"), ("whole", "Whole Sky")], [("spend", "Spend for Me"), ("reset", "Start Over")]]
        for row in rows:
            for k, (what, label) in enumerate(row):
                c = pygame.Rect(14 + k * 122, by, 118, 34)
                r.draw_button(screen, c, label)
                self._buttons.append((c, what))
            by += 40
        if self.teacher:
            c = pygame.Rect(14, by - 126, 240, 40)
            r.draw_button(screen, c, "Begin Again", color=(58, 92, 66))
            self._buttons.append((c, "rite"))
        self.find.rect.y = by - 2 + 4
        self.find.draw(r, screen)
        c = pygame.Rect(14, SCREEN_HEIGHT - 48, 240, 36)
        r.draw_button(screen, c, "Close")
        self._buttons.append((c, "close"))
        if self.said:
            box = pygame.Rect(VIEW.centerx - 330, SCREEN_HEIGHT - 48, 660, 32)
            kit.plate(screen, box, (10, 13, 30), (90, 104, 150))
            r.draw_text(screen, r.truncate(self.said, 640), (box.centerx, box.centery - 1), color=GREEN if self.said_ok else RED, center=True)
