"""The Constellation: the whole sky, to look round and light (world/constellation.py), and Atlas's "Begin Again" (world/prestige.py).

Kyle, 25 Dec 2026: "very PoE like..so absolutely monstrous in size. For you and recruits. Everyone will start different zones." His own notes on
the first drawing: "the classes need to be way more seperated, and there needs to be WAY more nodes."

YOUR SKY'S THE RIGHT WAY UP. The ring's turned so that whoever you're looking at has their own picture at the top.
  drag, or the arrows       look round            wheel     nearer and further
  click a star              buy it, and whatever's missing on the way to it. The way lights up before you do
  click a choice            both halves, and you pick. Click one you've got to change your mind, for nothing
  right click one of yours  give it back, a gold a point (twice, if others hang on it)
  type                      find every star that says that
  Plan                      the same clicks, but nothing's bought: the way's drawn in blue, the side adds it up, and it's kept until it can be paid for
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
NEAR, FAR = 1.15, 0.0248
REACH = 13500                       # how far out the sky goes
WHOLE = 0.0262
#: a path's color: what isn't open yet, what is, what you could take next, what you've planned and what's lit. PATH_EDGE is the dark that goes under all of them
PATHS = {"shut": (146, 152, 196), "open": (150, 176, 240), "next": (226, 236, 255), "plan": (90, 176, 255), "lit": (255, 224, 146)}
PATH_ORDER = tuple(PATHS)
PATH_EDGE = (5, 8, 24)
#: the color of the glow down each arm of the spiral
ARM_GLOW = [(26, 40, 84), (62, 30, 74), (18, 60, 66), (78, 44, 30), (44, 34, 90), (24, 66, 48)]
GOLD, WHITE, GREY, GREEN, RED, BLUE = (240, 208, 130), (232, 236, 246), (150, 164, 196), (130, 226, 150), (238, 140, 126), (140, 184, 255)
SMALL = ("small", "belt", "deep")
SIZE = {"small": 9, "belt": 9, "deep": 10, "notable": 19, "road": 17, "choice": 22, "great": 27, "corridor": 21, "crossing": 24, "comet": 19, "keystone": 27, "herald": 24,
        "legend": 34, "centre": 42, "borrow": 23, "landing": 18, "discipline": 24, "beyond": 30}
WHAT = {"small": "Star", "belt": "Star", "deep": "Star", "notable": "Notable", "road": "Notable", "choice": "Choice", "great": "Great Choice", "corridor": "Notable",
        "crossing": "Crossing", "comet": "Comet", "keystone": "Keystone", "herald": "Herald", "legend": "Legend", "centre": "The First Star", "borrow": "Borrowed Ability", "landing": "Landing",
        "discipline": "Discipline", "beyond": "Discipline"}
TINT = {"small": (150, 178, 236), "belt": (120, 212, 204), "deep": (206, 156, 236), "notable": (250, 214, 130), "road": (250, 214, 130), "choice": (255, 176, 96), "great": (255, 140, 92),
        "corridor": (120, 236, 206), "crossing": (120, 236, 206), "comet": (190, 220, 255), "keystone": (236, 120, 120), "herald": (214, 140, 255), "legend": (255, 224, 150), "centre": (255, 255, 255), "borrow": (130, 240, 160),
        "landing": (190, 220, 255), "discipline": (150, 190, 255), "beyond": (226, 150, 255)}


class ConstellationScreen(BaseScreen):
    def __init__(self, state_manager, icon_ui_helper=None):
        super().__init__(state_manager)
        self.icon_ui_helper, self._icons = icon_ui_helper, {}
        self.who = None                     # whose sky it is
        self.cx, self.cy, self.zoom, self.turn = 0.0, 0.0, 0.5, 0.0
        self.said, self.said_ok = "", True
        self.hover, self._way, self._drag, self._moved = None, None, None, False
        self.pick = None                    # a choice that's open: {"id", "own", "rects"}
        self.rite = None                    # Atlas's panel: {"who", "start", "rects", "sure"}
        self.teacher = False
        self.planning = False               # clicks make a plan instead of buying (C.plan)
        self.wardrobe = None                # the saved builds, when they're open: {"rects", "sure"}
        self.build_name = TextBox((0, 0, 260, 30), max_len=24, placeholder="Name this build...")
        self.sure = None                    # a star you've right clicked once
        self.find = TextBox((14, SCREEN_HEIGHT - 104, 240, 28), max_len=24, placeholder="Find a star...")
        self._found, self._found_for = set(), None
        self._kept, self._stars_art, self._back = (None, None), {}, None
        self._mist, self._puffs, self._specks = None, {}, None
        self.sums = None                        # what everything adds up to, while it's open
        self._faces, self._buttons, self._at = [], [], {}
        self.back_to = GameState.OVERWORLD

    # ------------------------------------------------------------ opening it
    def open(self, who=None, teacher=False, back_to=GameState.OVERWORLD):
        party = self.state_manager.get_party()
        self.teacher, self.back_to = teacher, back_to
        self.pick = self.rite = self.sure = self.wardrobe = None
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
        if self.wardrobe is not None:
            return self._builds_event(event)
        if self.sums is not None:
            return self._totals_event(event)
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
        self.cx, self.cy = max(-REACH, min(REACH, self.cx)), max(-REACH, min(REACH, self.cy))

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
            self._way = None
            if self.hover and self.hover not in C.owned(self.who):
                extra = C.plan(self.who)["stars"] if self.planning else ()
                self._way = C.path(self.who, self.hover, extra)
                if self._way[0] is None or self.planning:           # shut for now, but it's still so many points away
                    self._way = C.path(self.who, self.hover, extra, any_depth=True)
            self.sure = None

    def _say(self, text, ok=True):
        self.said, self.said_ok = text, ok

    def _click(self, sid):
        s = C.star(sid)
        have = sid in C.owned(self.who)
        if self.planning and not have:
            if s.get("options"):
                self.pick = {"id": sid, "own": False, "no": None, "rects": [], "plan": True}
            elif sid in C.plan(self.who)["stars"]:
                C.unplan(self.who, sid)
                self._say("Taken out of the plan.")
            else:
                ok, line = C.plan_to(self.who, sid)
                self._say(line, ok)
            self._way = None
            return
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
            if self.planning and sid in C.plan(self.who)["stars"]:
                C.unplan(self.who, sid)
                self._say("Taken out of the plan, along with any stars that needed it.")
            return
        from entities.coins import coins
        cut = C.hangs_on(self.who, sid)
        price = C.give_back_price(self.who, sid)
        if self.sure != sid:
            self.sure = sid
            more = f" and the {len(cut)} that need it" if cut else ""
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
                self.zoom = WHOLE
            elif what == "totals":
                self.sums = {"rects": [], "at": 0, "most": 0}
            elif what == "builds":
                self.wardrobe, self.build_name.text = {"rects": [], "sure": None}, ""
            elif what == "plan":
                self.planning = not self.planning
                self._say("Click stars to plan a build. Nothing is spent until you click Light It." if self.planning else "Clicking a star buys it again.")
            elif what == "follow":
                n = C.follow_plan(self.who)
                self._say(f"{n} star{'s' if n != 1 else ''} of the plan lit." if n else "You can't afford or reach the next star in your plan yet.", bool(n))
            elif what == "unplan":
                self.who.star_plan = {"stars": [], "picks": {}}
                self._say("The plan's cleared.")
            elif what == "spend":
                n = C.suggest(self.who)
                self._say(f"{n} star{'s' if n != 1 else ''} lit." if n else "You don't have enough points for another star.", bool(n))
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
            for r, i, both in sorted(p["rects"], key=lambda q: not q[2]):
                if r.collidepoint(event.pos):
                    sid, name = p["id"], C.star(p["id"])["options"][i]["name"]
                    if p.get("plan"):
                        ok, line = C.plan_to(self.who, sid, i)
                        self._say(f"{name}: planned." if ok else line, ok)
                    elif both == "also":
                        ok, line = C.also(self.who, sid, i)
                        self._say(line, ok)
                    elif both == "drop":
                        ok, line = C.drop_second(self.who, sid, self.state_manager.get_party())
                        self._say(line, ok)
                    elif p["own"]:
                        C.choose(self.who, sid, i)
                        self._say(name + ".")
                    else:
                        ok, line = C.take(self.who, sid, pick=i)
                        lent = ok and C.star(sid)["kind"] == "borrow" and C.slug(C.star(sid)["lender"]) != C.slug(self.who.char_class)
                        self._say(line if not ok else f"{name} is in {'your' if self.who is self.state_manager.get_party().player else self.who.name + chr(39) + 's'} spellbook now, under Borrowed." if lent else name + ".", ok)
                    self.pick = None
                    return
            self.pick = None
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            self.pick = None

    def _said(self, sid, o):
        """[(text, color)] of one option, for whoever's sky it is."""
        s, out = C.star(sid), []
        if "borrow" in o:
            if C.slug(s["lender"]) == C.slug(self.who.char_class):
                return [(o["own_text"], WHITE)]
            return [(o["text"], WHITE)]
        out.append((o["text"], WHITE))
        lost = [i for i in o.get("else") or {} if i not in C.knows(self.who)]
        if lost or (o.get("else_text") and not o.get("else")):
            out.append((o["else_text"], (150, 200, 255)))
        return out

    def _render_pick(self, screen):
        p, s, r = self.pick, C.star(self.pick["id"]), self.renderer
        sid, n, who = p["id"], len(s["options"]), self.who
        self._scrim(screen)
        w, icons = 820, s["kind"] == "borrow"
        inner = w - 44 - (64 if icons else 24) - 130
        rows = []
        for o in s["options"]:
            said = [(line, col) for text, col in self._said(sid, o) for line in r.wrap_text(text, inner, size="small")]
            rows.append((o, said, max(50, 34 + 17 * len(said))))
        box = pygame.Rect(0, 0, w, 96 + sum(h + 8 for _o, _s, h in rows) + 14)
        box.center = VIEW.center
        box.top = max(4, box.top)
        kit.panel(screen, box, "case", 0.36, shadow=True, clasp=False, sheer=64)
        foreign = icons and C.slug(s["lender"]) != C.slug(who.char_class)
        head = "Borrow an ability" if foreign else s["name"]
        r.draw_text(screen, head, (box.centerx, box.y + 26), size="large", color=GOLD, center=True)
        if p["own"]:
            sub, col = "Switching to a different one is free.", GREY
            if sid not in C.seconds(who):
                no2 = C.why_not_also(who, sid)
                sub += f" {no2}" if no2 else f" You can also have two at once, for {C.also_price(who, sid)} more points."
        elif p["no"]:
            sub, col = p["no"], RED
        else:
            planning = p.get("plan")
            way, cost = C.path(who, sid, C.plan(who)["stars"] if planning else (), any_depth=bool(planning))
            col = GREY
            if way is None:
                sub = "None of your stars lead here yet."
            else:
                k, left = len(way) - 1, C.left(who)
                sub = f"Costs {cost} point{'s' if cost != 1 else ''}" + (f", counting the {f'{k} stars that lead' if k > 1 else 'star that leads'} to it." if k > 0 else ".")
                if not planning:
                    sub += f" You have {left} point{'s' if left != 1 else ''}."
                if foreign:
                    sub += f" This would be borrowed ability {len(C.lent_by_others(who)) + 1} of {C.BORROW_MOST}."
        r.draw_text(screen, r.truncate(sub, w - 40), (box.centerx, box.y + 63), color=col, center=True)
        p["rects"], y = [], box.y + 84
        mouse, picked, second = pygame.mouse.get_pos(), C.picks(who).get(sid, 0), C.seconds(who).get(sid)
        if p.get("plan"):
            picked = C.plan(who)["picks"].get(sid, 0) if sid in C.plan(who)["stars"] else None
        for i, (o, said, h) in enumerate(rows):
            c = pygame.Rect(box.x + 22, y, w - 44, h)
            on = (p["own"] or p.get("plan")) and i in (picked, second)
            hot = c.collidepoint(mouse) and not p["no"]
            kit.plate(screen, c, (34, 44, 82) if on else (28, 36, 66) if hot else (16, 20, 40), GOLD if on or hot else (70, 84, 130))
            x = c.x + 14
            if icons:
                self._ability_icon(screen, o["borrow"], pygame.Rect(c.x + 10, c.centery - 20, 40, 40))
                x = c.x + 62
            r.draw_text(screen, o["name"], (x, c.y + 7), color=GOLD)
            yy = c.y + 30
            for line, lc in said:
                r.draw_text(screen, line, (x, yy), size="small", color=lc)
                yy += 17
            tag = pygame.Rect(c.right - 122, c.centery - 14, 112, 28)
            if on:
                if i == second and p["own"]:
                    r.draw_button(screen, tag, "Give back")
                    p["rects"].append((tag, i, "drop"))
                else:
                    r.draw_text(screen, "Planned" if p.get("plan") else "Yours", tag.center, size="small", color=GREEN, center=True)
            elif p["own"] and second is None and C.why_not_also(who, sid) is None:
                r.draw_button(screen, tag, "Take it too")
                p["rects"].append((tag, i, "also"))
            if not p["no"]:
                p["rects"].append((c, i, ""))
            y += h + 8

    def _ability_icon(self, screen, aid, rect):
        """A borrowed ability's own picture."""
        if aid not in self._icons:
            a, im = C.lent_ability(aid), None
            if a is not None and self.icon_ui_helper is not None:
                im = self.icon_ui_helper.get_ability_icon_surface(a, size=rect.w)
            self._icons[aid] = im
        if self._icons[aid] is not None:
            screen.blit(self._icons[aid], rect)
        pygame.draw.rect(screen, (150, 126, 70), rect, 1)

    # ------------------------------------------------------------ what it all adds up to
    def _totals_event(self, event):
        w = self.sums
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.sums = None
        elif event.type == pygame.KEYDOWN and event.key in (pygame.K_UP, pygame.K_DOWN):
            w["at"] = max(0, min(w["most"], w["at"] + (54 if event.key == pygame.K_DOWN else -54)))
        elif event.type == pygame.MOUSEWHEEL:
            w["at"] = max(0, min(w["most"], w["at"] - event.y * 54))
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            what = next((q for r, q in w["rects"] if r.collidepoint(event.pos)), None)
            if what == "close":
                self.sums = None
            elif what is not None:
                self._look_at(what)
                w["at"] = 0

    def _render_totals(self, screen):
        """Everything this character's stars give them, added up (Kyle, 27 Dec 2026). A face at the top looks at somebody else's."""
        from ui.class_portrait import get_class_icon as class_icon
        from world.star_totals import totals
        r, w, who = self.renderer, self.sums, self.who
        self._scrim(screen)
        box = pygame.Rect(0, 0, 900, 640)
        box.center = VIEW.center
        kit.panel(screen, box, "case", 0.36, shadow=True, clasp=False, sheer=64)
        r.draw_text(screen, f"{who.name}'s Stars", (box.centerx, box.y + 28), size="large", color=GOLD, center=True)
        n = len(C.owned(who))
        r.draw_text(screen, f"{n} star{'s' if n != 1 else ''} lit, {C.spent(who)} point{'s' if C.spent(who) != 1 else ''} spent", (box.centerx, box.y + 63), color=GREY, center=True)
        w["rects"] = []
        people = self._people()[:14]
        x = box.centerx - len(people) * 21
        for m in people if len(people) > 1 else ():
            c = pygame.Rect(x, box.y + 78, 36, 36)
            kit.plate(screen, c, (40, 52, 96) if m is who else (16, 20, 40), GOLD if m is who else (70, 84, 130))
            ic = class_icon(m.char_class, 28)
            if ic is not None:
                screen.blit(ic, ic.get_rect(center=c.center))
            w["rects"].append((c, m))
            x += 42
        view = pygame.Rect(box.x + 28, box.y + (126 if len(people) > 1 else 88), box.w - 56, 0)
        view.h = box.bottom - 64 - view.y
        clip, y = screen.get_clip(), view.y - w["at"]
        screen.set_clip(view)
        groups = totals(who)
        if not groups:
            r.draw_text(screen, "No stars lit yet. Each one you light is added up here.", (view.centerx, view.y + 40), color=GREY, center=True)
        for heading, rows in groups:
            r.draw_text(screen, heading, (view.x, y), color=GOLD)
            pygame.draw.line(screen, (70, 84, 130), (view.x, y + 23), (view.right - 14, y + 23))
            y += 32
            if rows[0][1] is None:
                for text, _none in rows:
                    for k, line in enumerate(r.wrap_text(text, view.w - 40, size="small")):
                        if not k:
                            pygame.draw.circle(screen, BLUE, (view.x + 6, y + 8), 2)
                        r.draw_text(screen, line, (view.x + 18, y), size="small", color=WHITE)
                        y += 18
                    y += 4
            else:
                wide, down = (view.w - 40) // 2, -(-len(rows) // 2)
                for k, (what, much) in enumerate(rows):
                    cx, cy = view.x + (k // down) * (wide + 26), y + (k % down) * 20
                    r.draw_text(screen, r.truncate(what, wide - 74, size="small"), (cx + 2, cy), size="small", color=WHITE)
                    good = much[0] == "+" or any(q in what for q in ("aken", "ost", "cooldown", "stuns"))
                    im = r._get_font("small").size(much)[0]
                    r.draw_text(screen, much, (cx + wide - 6 - im, cy), size="small", color=GREEN if good else RED)
                y += down * 20
            y += 14
        screen.set_clip(clip)
        w["most"] = max(0, y + w["at"] - view.bottom)
        w["at"] = min(w["at"], w["most"])
        if w["most"]:
            track = pygame.Rect(view.right - 6, view.y, 6, view.h)
            pygame.draw.rect(screen, (24, 30, 58), track, border_radius=3)
            h = max(30, int(view.h * view.h / (view.h + w["most"])))
            pygame.draw.rect(screen, (150, 126, 70), (track.x, track.y + int((view.h - h) * w["at"] / w["most"]), 6, h), border_radius=3)
        t = pygame.Rect(box.centerx - 60, box.bottom - 50, 120, 34)
        r.draw_button(screen, t, "Close")
        w["rects"].append((t, "close"))

    # ------------------------------------------------------------ saved builds
    def _builds_event(self, event):
        w = self.wardrobe
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.wardrobe = None
            return
        if self.build_name.handle(event):
            return
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return
        what = next((q for r, q in w["rects"] if r.collidepoint(event.pos)), None)
        if what is None:
            return
        do, i = what
        if do in ("over", "drop") and w["sure"] != what:
            w["sure"] = what
            return
        w["sure"] = None
        if do == "close":
            self.wardrobe = None
        elif do == "save":
            ok, line = C.save_build(self.who, self.build_name.text)
            self._say(line, ok)
            self.build_name.text = "" if ok else self.build_name.text
        elif do == "over":
            self._say(C.save_build(self.who, C.builds(self.who)[i]["name"], i)[1])
        elif do == "drop":
            self._say(f"{C.drop_build(self.who, i)} is deleted.")
        elif do == "use":
            ok, line = C.use_build(self.who, i)
            self._say(line, ok)
            self.wardrobe = None

    def _render_builds(self, screen):
        r, w, rows = self.renderer, self.wardrobe, C.builds(self.who)
        self._scrim(screen)
        box = pygame.Rect(0, 0, 720, 216 + 54 * max(1, len(rows)))
        box.center = VIEW.center
        kit.panel(screen, box, "case", 0.36, shadow=True, clasp=False, sheer=64)
        r.draw_text(screen, "Builds", (box.centerx, box.y + 28), size="large", color=GOLD, center=True)
        r.draw_text(screen, "Save the stars you have lit now, and switch between builds for free.", (box.centerx, box.y + 62), color=GREY, center=True)
        w["rects"], y = [], box.y + 88
        now = set(C.owned(self.who))
        if not rows:
            r.draw_text(screen, "Nothing saved yet.", (box.centerx, y + 22), color=GREY, center=True)
        for i, b in enumerate(rows):
            on = set(b["stars"]) == now and b["picks"] == C.picks(self.who) and (b.get("seconds") or {}) == C.seconds(self.who)
            c = pygame.Rect(box.x + 26, y, box.w - 52, 46)
            kit.plate(screen, c, (34, 44, 82) if on else (16, 20, 40), GOLD if on else (70, 84, 130))
            r.draw_text(screen, r.truncate(b["name"], 210), (c.x + 14, c.y + 5), color=GOLD if on else WHITE)
            big = sum(1 for s in b["stars"] if (C.star(s) or {}).get("options"))
            r.draw_text(screen, f"{len(b['stars'])} stars, {big} choice{'s' if big != 1 else ''}" + ("   (on now)" if on else ""), (c.x + 14, c.y + 25), size="small", color=GREEN if on else GREY)
            x = c.right - 8
            for do, label, wide in (("drop", "Delete", 92), ("over", "Save over", 112), ("use", "Use", 78)):
                if do == "use" and on:
                    continue
                x -= wide + 6
                t = pygame.Rect(x, c.y + 8, wide, 30)
                r.draw_button(screen, t, "Sure?" if w["sure"] == (do, i) else label, **({"color": (58, 92, 66)} if do == "use" else {}))
                w["rects"].append((t, (do, i)))
            y += 54
        self.build_name.rect.topleft = (box.x + 26, box.bottom - 56)
        self.build_name.draw(r, screen)
        for x, wide, label, do in ((box.x + 300, 190, "Save what's lit now", "save"), (box.right - 136, 110, "Close", "close")):
            t = pygame.Rect(x, box.bottom - 58, wide, 34)
            r.draw_button(screen, t, label)
            w["rects"].append((t, (do, 0)))

    # ------------------------------------------------------------ Atlas's part
    def _open_rite(self):
        from world.start_zones import get_available_starts
        starts = get_available_starts()
        tm_id = getattr(self.state_manager._live_zone_manager(), "start_id", None)
        now = next((k for k, s in enumerate(starts) if s.start_id == tm_id), 0)
        # it's you unless you pick somebody else, whoever's sky was being looked at: it used to begin a companion again and leave you as you were
        self.rite = {"who": self.state_manager.get_party().player, "start": now, "starts": starts, "rects": [], "sure": False, "done": None}

    def _rite_event(self, event):
        from world import prestige as P
        q = self.rite
        what = next((w for r, w in reversed(q["rects"]) if r.collidepoint(event.pos)), None) if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 else None
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            what = "stars" if q["done"] else "no"
        if what == "no":
            self.rite = None
        elif what == "stars":                                     # it's done, and they'd like to light something first
            self.rite = None
            self._look_at(q["who"])
        elif what == "wake":
            self.rite = None
            self._leave()
        elif isinstance(what, tuple) and what[0] == "who":
            q["who"], q["sure"] = what[1], False
        elif isinstance(what, tuple) and what[0] == "start":
            q["start"], q["sure"] = what[1], False
        elif what == "go" and not q["sure"]:
            q["sure"] = True
        elif what == "go":
            who, me = q["who"], q["who"] is self.state_manager.get_party().player
            ok, line = P.prestige(self.state_manager, who, q["starts"][q["start"]].start_id if me else None)
            self._say(line, ok)
            if not ok:
                q["sure"] = False
                return
            q["done"] = {"line": line, "me": me, "where": q["starts"][q["start"]].label}
            if me:
                self.teacher = False
                self.back_to = GameState.OVERWORLD
                self.state_manager.states[GameState.OVERWORLD].offer_challenges = True

    def _render_rite(self, screen):
        from world import prestige as P
        q, r = self.rite, self.renderer
        self._scrim(screen)
        if q["done"]:
            return self._render_begun(screen)
        box = pygame.Rect(0, 0, 780, 640)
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
        text = [(f"Back to level 1. {pts} to spend in the sky, and {min(P.XP_MOST, P.XP_A_PRESTIGE * (who.prestige_level + 1))}% more experience from then on, which you can switch off in the Difficulty window.", WHITE),
                ("Gold, bags, mounts, trades, reputation, skills you've paid for and stars are all kept. What's being worn goes in Atlas's Chest, comes back on as you reach its level, and is in the bank until then.", WHITE)]
        if me:
            text += [("The world's quests can be done again. Mulgore's story and your companions' own quests stay done.", WHITE),
                     ("Everybody with you begins again too, and their gear goes in the chest with yours. Anybody at home will be about your level when you ask them along.", WHITE),
                     ("You can pick challenges when you wake up.", GREY)]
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
            r.draw_text(screen, f"{who.name} goes back to level 1, and there's no undoing it. Are you sure?", (box.centerx, box.bottom - 78), color=GOLD, center=True)
        go, back = pygame.Rect(box.centerx - 178, box.bottom - 58, 170, 42), pygame.Rect(box.centerx + 8, box.bottom - 58, 170, 42)
        if not no:
            r.draw_button(screen, go, "Yes, I'm sure" if q["sure"] else "Begin Again", color=(120, 84, 40) if q["sure"] else (58, 92, 66))
            q["rects"].append((go, "go"))
        r.draw_button(screen, back, "Not today")
        q["rects"].append((back, "no"))

    def _render_begun(self, screen):
        """It's done: what they are now, where they'll wake up, and the two things to do about it (Kyle, 27 Dec 2026: "hitting begin again does nothing")."""
        q, r = self.rite, self.renderer
        who, done = q["who"], q["done"]
        box = pygame.Rect(0, 0, 620, 300)
        box.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        kit.panel(screen, box, "case", 0.36, shadow=True, clasp=False, sheer=64)
        r.draw_text(screen, f"Prestige {who.prestige_level}", (box.centerx, box.y + 50), size="large", color=GOLD, center=True)
        n = C.left(who)
        lines = [f"{who.name} is level {who.level}, and has {n} point{'s' if n != 1 else ''} to spend in the sky."]
        if done["me"]:
            lines += [f"You'll wake up in {done['where']}.", "What you were wearing is in Atlas's Chest, at the bank, and comes back on as you reach its level."]
        else:
            lines += [f"{who.name} climbs it again at your side."]
        y = box.y + 96
        for t in lines:
            for line in r.wrap_text(t, box.w - 90):
                r.draw_text(screen, line, (box.centerx, y), color=WHITE, center=True)
                y += 23
            y += 5
        light, wake = pygame.Rect(box.centerx - 208, box.bottom - 68, 200, 42), pygame.Rect(box.centerx + 8, box.bottom - 68, 200, 42)
        r.draw_button(screen, light, "Light Some Stars", color=(58, 92, 66))
        r.draw_button(screen, wake, "Wake Up" if done["me"] else "Leave the Sky")
        q["rects"] = [(light, "stars"), (wake, "wake")]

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
            dim = {"lit": 1.0, "near": 0.92, "dark": 0.80, "shut": 0.58}[state]
            col = tuple(int(v * dim) for v in t)
            if state in ("lit", "near"):
                top = 0.5 if state == "lit" else 0.18
                for k in range(26, 0, -1):
                    f = k / 26
                    a = int(255 * top * (1 - f) ** 2)
                    pygame.draw.circle(s, (*t, a), (c, c), int(m + (R * S - m) * f))
            if kind in SMALL:
                pygame.draw.circle(s, (*PATH_EDGE, 235), (c, c), int(m * 1.0))              # the same dark edge as the paths have
                pygame.draw.circle(s, col, (c, c), int(m * (0.62 if state != "lit" else 0.74)))
                if state == "lit":
                    pygame.draw.circle(s, (255, 252, 236), (c, c), int(m * 0.46))
            else:
                pts = {"notable": 4, "road": 4, "corridor": 4, "comet": 4, "choice": 6, "crossing": 6, "great": 8, "keystone": 5, "herald": 6, "legend": 8, "centre": 12, "borrow": 3, "landing": 4, "discipline": 7, "beyond": 9}[kind]
                pygame.draw.circle(s, (10, 14, 34), (c, c), int(m * 0.98))
                pygame.draw.circle(s, col, (c, c), int(m * 0.98), max(2, int(m * 0.11)))
                shape = []
                for i in range(pts * 2):
                    rad, ang = m * (0.80 if i % 2 == 0 else 0.34 if pts < 8 else 0.5), math.pi * i / pts - math.pi / 2
                    shape.append((c + rad * math.cos(ang), c + rad * math.sin(ang)))
                pygame.draw.polygon(s, (255, 248, 224) if state == "lit" else col, shape)
                if kind in ("choice", "great", "crossing", "legend", "borrow", "discipline", "beyond"):
                    pygame.draw.circle(s, col, (c, c), int(m * 0.72), max(1, int(m * 0.05)))
            self._stars_art[key] = pygame.transform.smoothscale(s, (R * 2, R * 2))
        return self._stars_art[key]

    def _sky(self, screen):
        have = set(C.owned(self.who))
        key = (round(self.cx, 1), round(self.cy, 1), round(self.zoom, 4), id(self.who), len(have), tuple(sorted(C.picks(self.who).items())), C.depth(), tuple(C.plan(self.who)["stars"]) if self.planning or C.plan(self.who)["stars"] else ())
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
        for gx, gy, col in self._dust():
            x, y = self._spin(gx, gy)
            sx, sy = int(x * z + ox), int(y * z + oy)
            if 0 <= sx < W - 1 and 0 <= sy < H - 1:
                pic.set_at((sx, sy), col)
                if z > 0.3:
                    pic.set_at((sx + 1, sy), col)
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
        wide = z > 0.32
        plan = set(C.plan(self.who)["stars"])
        lands = [i for i in sky["landings"] if i in have or i in plan]
        for a in lands:                                       # where they've stepped across the sky
            for b in lands:
                if a < b:
                    pa, pb = ((at[q][0] * z + ox, at[q][1] * z + oy) for q in (a, b))
                    n = max(8, min(400, int(math.dist(pa, pb) / 9)))
                    for i in range(0, n, 2):
                        q0, q1 = ((pa[0] + (pb[0] - pa[0]) * t / n, pa[1] + (pb[1] - pa[1]) * t / n) for t in (i, i + 1))
                        pygame.draw.line(pic, (190, 200, 150) if a in have and b in have else (96, 140, 220), q0, q1, 2)
        # EVERY PATH HAS A DARK EDGE UNDER IT, so that it shows on whatever's behind (28 Dec 2026, a friend of Kyle's: "they can be difficult to see. Some of the paths
        # vanish due to the coloring"). The edges all go down first, or one path would cut through the next
        runs, edge = [], 0 if z < 0.09 else 3 if z < 0.24 else 5
        for a, b in sky["lines"]:
            if a not in pos and b not in pos:
                continue
            pa = pos.get(a) or (at[a][0] * z + ox, at[a][1] * z + oy)
            pb = pos.get(b) or (at[b][0] * z + ox, at[b][1] * z + oy)
            bridge = st[a].get("bridge") if st[a].get("to") == b else None
            if bridge:
                self._bridge(pic, bridge, *((pa, pb) if st[a]["gate"] <= st[b]["gate"] else (pb, pa)), a in have and b in have)
                continue
            if a in have and b in have:
                kind = "lit"
            elif plan and (a in plan or b in plan) and (a in plan or a in have) and (b in plan or b in have):
                kind = "plan"
            elif max(st[a]["gate"], st[b]["gate"]) > deep:
                kind = "shut"
            else:
                kind = "next" if a in have or b in have else "open"
            dashed = kind not in ("lit", "plan") and st[a].get("comet") and st[b].get("comet")
            runs.append((PATH_ORDER.index(kind), kind, dashed, pa, pb))
        runs.sort(key=lambda r: r[0])
        if edge:
            for _o, kind, _d, pa, pb in runs:
                pygame.draw.line(pic, (120, 92, 40) if kind == "lit" and wide else PATH_EDGE, pa, pb, edge + (2 if kind in ("lit", "plan") else 0))
        for _o, kind, dashed, pa, pb in runs:
            col, thick = PATHS[kind] if edge or kind in ("lit", "plan") else tuple(int(v * 0.72) for v in PATHS[kind]), 1 if z < 0.24 and kind in ("shut", "open") else 3 if kind == "plan" else 2
            if dashed:
                n = 26
                for i in range(0, n, 2):
                    t0, t1 = i / n, (i + 1) / n
                    pygame.draw.line(pic, col, (pa[0] + (pb[0] - pa[0]) * t0, pa[1] + (pb[1] - pa[1]) * t0), (pa[0] + (pb[0] - pa[0]) * t1, pa[1] + (pb[1] - pa[1]) * t1), thick)
            elif thick == 1:
                pygame.draw.aaline(pic, col, pa, pb)
            else:
                pygame.draw.line(pic, col, pa, pb, thick)
        for i, (sx, sy) in pos.items():
            s = st[i]
            state = "lit" if i in have else "shut" if s["gate"] > deep else "near" if any(b in have for b in near.get(i, ())) else "dark"
            if i in plan:
                pygame.draw.circle(pic, (130, 184, 255), (sx, sy), max(3, int(SIZE[s["kind"]] * z ** 0.8) + 4), 2)
            px = max(2, int(round(SIZE[s["kind"]] * (z ** 0.8) * 0.98)))
            if z < 0.05:                                       # the whole sky at once: only specks, and the big ones a bit bigger
                k = {"lit": 1, "near": 1, "dark": 0.8, "shut": 0.55}[state]
                big = s["kind"] not in SMALL
                col = (255, 236, 180) if state == "lit" else tuple(int(c * k) for c in TINT[s["kind"]])
                if big or state == "lit":
                    pygame.draw.circle(pic, col, (sx, sy), 2)
                elif 0 <= sx < W and 0 <= sy < H:
                    pic.set_at((int(sx), int(sy)), col)
                continue
            if z < 0.16 and s["kind"] in SMALL:
                v = TINT[s["kind"]]
                k = {"lit": 1, "near": 1, "dark": 0.85, "shut": 0.65}[state]
                pygame.draw.circle(pic, (255, 236, 180) if state == "lit" else tuple(int(c * k) for c in v), (sx, sy), 2 if state == "lit" else 1)
                continue
            medal = sky_art.medal(i, state, round(px * 1.3)) if px > 5 else None
            if medal is None or state in ("lit", "near"):
                im = self._art(s["kind"], state, px)
                pic.blit(im, (sx - im.get_width() / 2, sy - im.get_height() / 2))
            if medal is not None:
                pic.blit(medal, (sx - medal.get_width() / 2, sy - medal.get_height() / 2))
        # the names go on last, over the paths
        if z > 0.2:
            for i in pos:
                if st[i]["kind"] in ("discipline", "beyond"):
                    self._label(pic, st[i]["name"], pos[i][0], pos[i][1] + 34 * z + 14, "small")
        if z > 0.14:
            f = "small" if z < 0.3 else "normal"
            for cls in sky["ring"]:
                g = st[f"{cls.lower().replace(' ', '_')}.gate"]
                k = 1 - 150 / math.hypot(g["x"], g["y"])                 # a little nearer the middle than the way out
                x, y = self._spin(g["x"] * k, g["y"] * k)
                self._label(pic, cls, x * z + ox, y * z + oy, f)
            for cor in sky["corridors"]:
                x, y = at[cor["id"] + ".cross"]
                self._label(pic, cor["name"], x * z + ox, (y + 78) * z + oy, f)
            for d in sky["districts"]:
                x, y = at[d["id"] + ".legend"]
                self._label(pic, d["name"], x * z + ox, (y + 92) * z + oy, f)

    def _bridge(self, pic, what, foot, top, lit):
        """What goes from one arm of the spiral to the next: a picture made of starlight (tools/build_crossings_art.py), turned and stretched to fit. Kyle, 27 Dec 2026:
        "like snakes and ladders", "have different shapes and looks of snakes and colours", "dont make the animals or links too cartoony"."""
        long, turn = math.hypot(top[0] - foot[0], top[1] - foot[1]), -math.degrees(math.atan2(top[1] - foot[1], top[0] - foot[0]))
        mid = ((foot[0] + top[0]) / 2, (foot[1] + top[1]) / 2)
        reach = long * 0.62
        if not pygame.Rect(mid[0] - reach, mid[1] - reach, reach * 2, reach * 2).colliderect(pic.get_rect()):
            return
        im = sky_art.crossing(what, long, turn, lit)
        if im is not None:
            pic.blit(im, im.get_rect(center=mid))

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
            for j, _t, x, y in self._along(8):                     # the glow down each arm of the spiral, widest where it leaves the middle
                self._mist.append(((x, y), 1080 - 560 * _t, tuple(int(v * (1 - 0.35 * _t)) for v in ARM_GLOW[j % len(ARM_GLOW)])))
        return self._mist

    @staticmethod
    def _along(every):
        """(arm, how far along it 0 to 1, x, y) for every so many stars of the lines that run down the arms."""
        st, out = C.sky()["stars"], []
        for j in range(12):
            n = 0
            while f"arm.{j}.{n}" in st:
                n += 1
            out += [(j, k / max(1, n - 1), st[f"arm.{j}.{k}"]["x"], st[f"arm.{j}.{k}"]["y"]) for k in range(0, n, every)]
        return out

    def _dust(self):
        """Specks that nobody can light, so that the arms look like there's a great deal more in them than you'll ever get to. [(x, y, color)]"""
        if self._specks is None:
            rnd, self._specks = random.Random(27), []
            for j, t, x, y in self._along(2):
                r, g, b = ARM_GLOW[j % len(ARM_GLOW)]
                for _ in range(9):
                    v = rnd.uniform(1.0, 2.7)
                    wide = 430 - 190 * t
                    self._specks.append((x + rnd.gauss(0, wide), y + rnd.gauss(0, wide), (min(255, int(34 + r * v)), min(255, int(38 + g * v)), min(255, int(52 + b * v)))))
        return self._specks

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
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                self.renderer.draw_text(pic, text, (int(x) + dx, int(y) + dy), size=size, color=PATH_EDGE, center=True)
            self.renderer.draw_text(pic, text, (int(x), int(y)), size=size, color=(176, 192, 236), center=True)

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
        elif self.wardrobe is not None:
            self._render_builds(screen)
        elif self.sums is not None:
            self._render_totals(screen)
        elif self.hover:
            self._card(screen, self.hover)

    def _hold_keys(self):
        if self.find.focus or self.pick or self.rite or self.wardrobe:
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
            col = (140, 190, 255) if self.planning else (150, 240, 170) if enough and not C.why_not(self.who, self.hover) else (240, 150, 130)
            have = set(C.owned(self.who)) | {C.home(self.who)} | (set(C.plan(self.who)["stars"]) if self.planning else set())
            start = next((b for b in C.sky()["near"][ids[0]] if b in have), ids[0])
            pts = [self.to_screen(self._at[i]) for i in [start, *ids]]
            pygame.draw.lines(screen, col, False, pts, 3)
            for i, p in zip(ids, pts[1:]):
                pygame.draw.circle(screen, col, p, max(3, int(SIZE[C.star(i)["kind"]] * self.zoom ** 0.8 + 3)), 2)
        if self.find.text != self._found_for:
            self._found_for, q = self.find.text, self.find.text.strip().lower()
            self._found = set() if len(q) < 3 else {i for i, s in C.sky()["stars"].items()
                                                   if q in (s["name"] + " " + s["text"] + " " + " ".join(o["name"] + " " + o["text"] for o in s.get("options", ()))).lower()}
        if len(self._found) > 1200:
            self._found = set()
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
        w = 330 if not s.get("options") else 400
        lines = [(x, GOLD, "normal") for x in r.wrap_text(s["name"], w - 24, size="normal")]
        cost = C.price(self.who, sid) if not have else s["cost"]
        lines.append(((f"{s['bridge'].capitalize() if s.get('bridge') else WHAT[s['kind']]}, {s['region']}" if not s.get("use") or s["use"] == "Great Star" else s["use"]) + ("" if s.get("start") else f"   {cost} point{'s' if cost != 1 else ''}"), GREY, "small"))
        if s.get("options"):
            on = C.picks(self.who).get(sid, 0) if have else C.plan(self.who)["picks"].get(sid, 0) if sid in C.plan(self.who)["stars"] else None
            two = C.seconds(self.who).get(sid) if have else None
            if s["kind"] == "borrow":
                mine = C.slug(s["lender"]) == C.slug(self.who.char_class)
                lines += [(x, WHITE, "small") for x in r.wrap_text("Pick one of your own abilities to improve." if mine else f"Pick one of the {s['lender']}'s abilities to use as your own.", w - 24, size="small")]
            for i, o in enumerate(s["options"]):
                got = i in (on, two) and on is not None
                lines.append((o["name"] + (("   (yours)" if have else "   (planned)") if got else ""), GREEN if got else BLUE, "normal"))
                if s["kind"] != "borrow" or got:
                    lines += [(x, col, "small") for text, col in self._said(sid, o) for x in r.wrap_text(text, w - 24, size="small")]
        else:
            for text, col in self._said(sid, s):
                lines += [(x, col, "normal") for x in r.wrap_text(text, w - 24, size="normal")]
        no = None if have else C.why_not(self.who, sid)
        if have:
            lines.append(("Right click to give it back." if not s.get("options") else "Click to switch. Right click to give it back.", GREY, "small"))
        elif s.get("start"):
            pass
        elif sid in C.plan(self.who)["stars"]:
            lines.append(("In your plan." + (" Right click to take it out." if self.planning else ""), (140, 190, 255), "small"))
        elif self.planning and self._way and self._way[0] is not None:
            lines.append((f"Adds {self._way[1]} point{'s' if self._way[1] != 1 else ''} to your plan.", (140, 190, 255), "small"))
        elif no:
            lines += [(x, RED, "small") for x in r.wrap_text(no, w - 24, size="small")]
            if self._way and self._way[0]:
                lines.append((f"It'll cost {self._way[1]} points to get here from your stars.", GREY, "small"))
        elif self._way and self._way[0]:
            n, cost = len(self._way[0]), self._way[1]
            left = C.left(self.who)
            lines.append((f"Costs {cost} point{'s' if cost != 1 else ''}" + (f", counting the {f'{n - 1} stars that lead' if n > 2 else 'star that leads'} to it." if n > 1 else ".") + f" You have {left}.", GREEN if cost <= left else RED, "small"))
        else:
            lines.append(("None of your stars lead here yet.", RED, "small"))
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
        r.draw_text(screen, f"to spend, of {total}", (max(62, 28 + r._get_font("large").size(f"{total - used}")[0]), y + 7), color=GREY)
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
            if self.teacher and y > SCREEN_HEIGHT - 264 + 160 - 206 - 22:         # two rows of faces, and Begin Again's in the way
                break
            on = g <= deep
            pygame.draw.circle(screen, GREEN if on else (70, 84, 130), (25, y + 8), 5, 0 if on else 1)
            r.draw_text(screen, short, (38, y), size="small", color=WHITE if on else GREY)
            r.draw_text(screen, "open" if on else {1: "a heroic", 2: "a mythic", 3: "a raid", 4: "Fallen Bluffs"}.get(g, "not yet"), (150, y), size="small", color=GREEN if on else (104, 118, 156))
            y += 19
        y += 8
        got = C.cleared_points()
        pl = C.plan(who)
        if self.planning or pl["stars"]:
            need = C.plan_cost(who)
            r.draw_text(screen, "Your plan", (18, y), color=(140, 190, 255))
            y += 22
            r.draw_text(screen, f"{len(pl['stars'])} star{'s' if len(pl['stars']) != 1 else ''}, {need} points", (18, y), size="small", color=WHITE)
            y += 17
            more = max(0, need - (total - used))
            r.draw_text(screen, "You can afford all of it." if not more else f"About {math.ceil(more / C.POINTS_A_PRESTIGE)} more prestige{'s' if more > C.POINTS_A_PRESTIGE else ''} to go", (18, y), size="small", color=GREEN if not more else GREY)
            y += 20
            for k, (what, label) in enumerate((("follow", "Light It"), ("unplan", "Clear It"))):
                c = pygame.Rect(14 + k * 122, y, 118, 28)
                r.draw_button(screen, c, label)
                self._buttons.append((c, what))
            y += 36
        elif got and C.is_open(who):
            r.draw_text(screen, "From what you've cleared", (18, y), color=GOLD)
            y += 23
            for what, n in got[:max(0, (SCREEN_HEIGHT - 272 - (46 if self.teacher else 0) - y) // 17)]:
                r.draw_text(screen, r.truncate(what, 190, size="small"), (18, y), size="small", color=GREY)
                r.draw_text(screen, f"+{n}", (222, y), size="small", color=GREEN)
                y += 17
        by = SCREEN_HEIGHT - 264
        rows = [[("home", "My Stars"), ("whole", "Whole Sky")], [("plan", "Planning" if self.planning else "Plan a Build"), ("spend", "Spend for Me"), ("builds", "Builds"), ("reset", "Start Over")]]
        rows = [rows[0], [("totals", "Everything My Stars Give Me")], rows[1][:2], rows[1][2:]]
        for row in rows:
            for k, (what, label) in enumerate(row):
                c = pygame.Rect(14 + k * 122, by, 118 if len(row) > 1 else 240, 34)
                r.draw_button(screen, c, label)
                self._buttons.append((c, what))
            by += 40
        if self.teacher:
            c = pygame.Rect(14, by - 206, 240, 40)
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
