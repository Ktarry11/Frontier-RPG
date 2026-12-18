"""Furnishing a room (world/town/interiors.py): Z inside your own home, or inside one of the town's public buildings.

The room stays on screen as it is, and a panel down the right holds the furniture by tab. Pick a piece and click the
floor to put it down (its bottom-centre goes where you click); M mirrors it; right-click a piece to take it away and get
its goods back. [ and ] or the tab buttons change tab. Esc or Z when you're done. A settler's home is theirs to furnish.
The Walls tab builds walls inside the room, a tile at a time by dragging, to split it into as many rooms as you like
(Kyle: "Let players make walls too"); right-drag takes them down and gives the goods back.
The box at the top names the building (Kyle: "let players name the buildings they can enter"); Enter keeps the name.
"""
import pygame

from world.town import interiors as I
from world.town import economy as E

PANEL_X, PANEL_W = 830, 440
ICON = 64


class InteriorBuild:
    def __init__(self, overworld, rec, floor=0):
        self.ow = overworld
        self.r = overworld.renderer
        self.zm = overworld.zone_manager
        self.rec = rec
        self.floor = floor
        #: the building's name, being typed (Kyle: "let players name the buildings they can enter")
        self.naming = None
        self.name_rect = None
        sm = overworld.state_manager
        self.wallet = E.Wallet(sm.get_party(), sm.player)
        from world.town.state import get_town
        self.state = get_town()
        self.tab = I.TABS[1]
        self.painting = None         # "build" or "take" while dragging walls
        self.picked = None
        self.moving_stairs = False   # picked the stairs up, to set them down somewhere else
        self.mirror = False
        self.scroll = 0
        self.item_rects, self.tab_rects = [], []
        self.done_rect = None
        self.message, self.message_t = "", 0.0
        self.icons = {}
        self.mouse = (0, 0)
        if not self._allowed():
            self.message = "This is a settler's home, and they furnish it themselves."
            self.message_t = 4.0
        elif I.floors(rec) > 1:
            self.message, self.message_t = "Click the stairs to move them.", 5.0

    def _allowed(self):
        from world.town.catalog import kind_of
        if I.is_free_build(self.rec, self.state):
            return True
        return kind_of(self.rec["item"]) not in ("home", "house", "cabin")

    # ------------------------------------------------------------------ input
    def handle_event(self, event):
        if self.naming is not None and event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                I.rename(self.rec, self.naming)
                self.naming = None
                self._say(f"It's called {I.title_of(self.zm.current_zone.name)} now.")
            elif event.key == pygame.K_ESCAPE:
                self.naming = None
            elif event.key == pygame.K_BACKSPACE:
                self.naming = self.naming[:-1]
            elif event.unicode and event.unicode.isprintable() and len(self.naming) < I.NAME_MAX:
                self.naming += event.unicode
            return None
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_ESCAPE, pygame.K_z):
                if self.picked and event.key == pygame.K_ESCAPE:
                    self.picked = None
                    return None
                return "exit"
            if event.key == pygame.K_m:
                self.mirror = not self.mirror
            # WASD or the arrows walk you round a big room while you furnish it, so the camera follows
            step = {pygame.K_w: (0, -1), pygame.K_UP: (0, -1), pygame.K_s: (0, 1), pygame.K_DOWN: (0, 1),
                    pygame.K_a: (-1, 0), pygame.K_LEFT: (-1, 0), pygame.K_d: (1, 0), pygame.K_RIGHT: (1, 0)}
            if event.key in step:
                self.zm.move_player(*step[event.key])
                z = self.zm.current_zone
                self.ow.camera.update(self.zm.player_x, self.zm.player_y, z.width, z.height,
                                      self.ow.tilemap_renderer.tile_size)
            if event.key in (pygame.K_LEFTBRACKET, pygame.K_RIGHTBRACKET):
                i = I.TABS.index(self.tab) + (1 if event.key == pygame.K_RIGHTBRACKET else -1)
                self.tab, self.scroll = I.TABS[i % len(I.TABS)], 0
            return None
        if event.type == pygame.MOUSEMOTION:
            self.mouse = event.pos
            if self.painting and self.ow.viewport_rect.collidepoint(event.pos) and self._allowed():
                self._wall_at(*self._tile(event.pos), self.painting)
            return None
        if event.type == pygame.MOUSEBUTTONUP:
            if self.painting:
                self.painting = None
                self._rebuild()
            return None
        if event.type == pygame.MOUSEWHEEL:
            self.scroll = max(0, self.scroll - event.y)
            return None
        if event.type != pygame.MOUSEBUTTONDOWN:
            return None
        pos = event.pos
        if event.button == 1:
            if self.done_rect and self.done_rect.collidepoint(pos):
                return "exit"
            if self.name_rect and self.name_rect.collidepoint(pos) and self._allowed():
                self.naming = self.rec.get("name", "")
                return None
            for rect, tab in self.tab_rects:
                if rect.collidepoint(pos):
                    self.tab, self.scroll = tab, 0
                    return None
            for rect, pid in self.item_rects:
                if rect.collidepoint(pos):
                    self.picked = pid
                    return None
        if not self.ow.viewport_rect.collidepoint(pos):
            return None
        if not self._allowed():
            self._say("This is a settler's home, and they furnish it themselves.")
            return None
        x, y = self._tile(pos)
        if self.picked == I.WALL_TOOL and event.button in (1, 3):
            self.painting = "build" if event.button == 1 else "take"
            self._wall_at(x, y, self.painting)
            return None
        if event.button == 3 and (x, y) in I.walls(self.rec, self.state, self.floor):
            self._wall_at(x, y, "take")
            self._rebuild()
            return None
        if event.button == 1 and self.moving_stairs:
            bad = I.move_stairs(self.rec, x, y, self.state)
            self.moving_stairs = bool(bad)
            self._say(bad or "The stairs are moved, upstairs and down.")
            self._rebuild()
            return None
        if event.button == 3 and self.moving_stairs:
            self.moving_stairs = False
            self._say("The stairs stay where they were.")
            return None
        st = I.stairs(self.rec, self.floor)
        if event.button == 1 and not self.picked and st is not None:
            ax, ay, w, h = I.prop_box(st)
            if ax <= x < ax + w and ay <= y < ay + h:
                self.moving_stairs = True
                self._say("Click where the stairs should go. Right-click keeps them where they are.")
                return None
        if event.button == 1 and self.picked:
            bad = I.place(self.rec, self.picked, x, y, self.mirror, self.state, self.wallet, self.floor)
            self._say(bad or f"{I.prop(self.picked)[0]} placed.")
            self._rebuild()
        elif event.button == 3:
            q = I.piece_at(self.rec, x, y, self.state, self.floor)
            if q is not None and q.get("id") is not None:
                I.remove(self.rec, q["id"], self.state, self.wallet, self.floor)
                got = ", ".join(f"{n} {E.GOODS[g]['name']}" for g, n in I.cost(q["prop"]).items() if n)
                self._say(f"{I.prop(q['prop'])[0]} taken away. You got back {got}." if got
                          else f"{I.prop(q['prop'])[0]} taken away.")
                self._rebuild()
        return None

    def _wall_at(self, x, y, how):
        if how == "build":
            bad = I.build_wall(self.rec, x, y, self.state, self.wallet, self.floor)
            if bad and bad != "There's already a wall there.":
                self._say(bad)
        else:
            I.take_down_wall(self.rec, x, y, self.state, self.wallet, self.floor)
        self._rebuild()

    def _tile(self, pos):
        vr = self.ow.viewport_rect
        return self.ow.camera.screen_to_world(pos[0] - vr.x, pos[1] - vr.y, self.ow.tilemap_renderer.tile_size)

    def _rebuild(self):
        I.install(self.zm, self.rec, self.state, self.floor)

    def _say(self, text):
        self.message, self.message_t = text, 3.5

    def update(self, dt):
        self.message_t = max(0.0, self.message_t - dt)

    # ------------------------------------------------------------------ drawing
    def _icon(self, pid):
        if pid not in self.icons:
            try:
                path = str(I.wall_art(self.rec)[0]) if pid == I.WALL_TOOL else I.sprite(pid)
                img = pygame.image.load(path).convert_alpha()
                k = (ICON - 6) / max(img.get_width(), img.get_height())
                self.icons[pid] = pygame.transform.smoothscale(
                    img, (max(1, int(img.get_width() * k)), max(1, int(img.get_height() * k))))
            except Exception:          # noqa: BLE001
                self.icons[pid] = None
        return self.icons[pid]

    def render(self, screen):
        self.ow._render_world(screen)
        self._ghost(screen)
        r = self.r
        panel = pygame.Rect(PANEL_X, 20, PANEL_W, 680)
        r.draw_rect(screen, panel, (22, 24, 30))
        r.draw_rect(screen, panel, (200, 170, 100), fill=False)
        r.draw_text(screen, "Furnishing", (panel.x + 14, panel.y + 10), color=(240, 215, 160), size="large")
        # the building's name, click to change it
        self.name_rect = pygame.Rect(panel.x + 200, panel.y + 12, panel.w - 214, 28)
        r.draw_rect(screen, self.name_rect, (40, 40, 48))
        r.draw_rect(screen, self.name_rect, (200, 170, 90) if self.naming is not None else (90, 90, 100), fill=False)
        if self.naming is not None:
            shown = self.naming + ("|" if (pygame.time.get_ticks() // 500) % 2 else "")
        else:
            shown = self.rec.get("name") or "Click to name it"
        r.draw_text(screen, shown, (self.name_rect.x + 8, self.name_rect.y + 5),
                    color=(240, 225, 190) if (self.naming is not None or self.rec.get("name")) else (130, 130, 135),
                    size="small")
        r.draw_text(screen, "Click to place, M mirrors, right-click removes, WASD walks.",
                    (panel.x + 14, panel.y + 48), color=(170, 170, 175), size="small")
        # tabs, two columns of short buttons
        self.tab_rects = []
        for i, tab in enumerate(I.TABS):
            rect = pygame.Rect(panel.x + 12 + (i % 3) * 140, panel.y + 74 + (i // 3) * 26, 134, 22)
            on = tab == self.tab
            r.draw_rect(screen, rect, (70, 58, 30) if on else (36, 38, 46))
            r.draw_rect(screen, rect, (200, 170, 100) if on else (80, 80, 90), fill=False)
            r.draw_text(screen, tab, (rect.x + 6, rect.y + 3), color=(240, 225, 190) if on else (180, 180, 185),
                        size="small")
            self.tab_rects.append((rect, tab))
        top = panel.y + 80 + ((len(I.TABS) + 2) // 3) * 26
        # the tab's furniture
        ids = [I.WALL_TOOL] if self.tab == "Walls" else [pid for pid, v in I.props().items() if v[3] == self.tab]
        cols = 6
        self.item_rects = []
        for j, pid in enumerate(ids[self.scroll * cols:]):
            rect = pygame.Rect(panel.x + 12 + (j % cols) * (ICON + 6), top + (j // cols) * (ICON + 6), ICON, ICON)
            if rect.bottom > panel.bottom - 90:
                break
            on = pid == self.picked
            r.draw_rect(screen, rect, (70, 58, 30) if on else (34, 34, 40))
            r.draw_rect(screen, rect, (240, 200, 110) if on else (70, 70, 80), fill=False)
            ic = self._icon(pid)
            if ic is not None:
                screen.blit(ic, ic.get_rect(center=rect.center))
            self.item_rects.append((rect, pid))
        # what's picked or hovered, and what it costs
        show = next((pid for rect, pid in self.item_rects if rect.collidepoint(self.mouse)), self.picked)
        if show == I.WALL_TOOL:
            need = I.wall_cost(self.rec)
            line = ", ".join(f"{n} {E.GOODS[g]['name']}" for g, n in need.items()) + " a tile"
            r.draw_text(screen, "Wall: drag to build, right-drag to take down", (panel.x + 14, panel.bottom - 84),
                        color=(236, 214, 158))
            r.draw_text(screen, line, (panel.x + 14, panel.bottom - 62), color=(190, 190, 195), size="small")
        elif show:
            need = I.cost(show)
            line = ", ".join(f"{n} {E.GOODS[g]['name']}" for g, n in need.items())
            short = self.wallet.short(goods=need)
            r.draw_text(screen, I.prop(show)[0] + ("  (mirrored)" if self.mirror and show == self.picked else ""),
                        (panel.x + 14, panel.bottom - 84), color=(236, 214, 158))
            r.draw_text(screen, line, (panel.x + 14, panel.bottom - 62), color=(240, 140, 140) if short else
                        (190, 190, 195), size="small")
        self.done_rect = pygame.Rect(panel.right - 150, panel.bottom - 40, 136, 30)
        r.draw_button(screen, self.done_rect, "Done (Z)")
        if self.message_t > 0:
            r.draw_text(screen, self.message, (self.ow.viewport_rect.x + 12, self.ow.viewport_rect.bottom - 30),
                        color=(240, 215, 160))

    def _ghost(self, screen):
        if not self.picked or not self.ow.viewport_rect.collidepoint(self.mouse):
            return
        if self.picked == I.WALL_TOOL:
            x, y = self._tile(self.mouse)
            ts = self.ow.tilemap_renderer.tile_size
            vr = self.ow.viewport_rect
            sx, sy = self.ow.camera.world_to_screen(x, y, ts)
            bad = I.wall_why_not(self.rec, x, y, self.state, self.floor)
            box = pygame.Surface((ts, ts), pygame.SRCALPHA)
            box.fill((240, 120, 120, 110) if bad else (240, 215, 160, 110))
            screen.blit(box, (int(sx + vr.x), int(sy + vr.y)))
            return
        x, y = self._tile(self.mouse)
        p = {"prop": self.picked, "x": x, "y": y}
        ax, ay, w, h = I.prop_box(p)
        ts = self.ow.tilemap_renderer.tile_size
        vr = self.ow.viewport_rect
        sx, sy = self.ow.camera.world_to_screen(ax, ay, ts)
        try:
            img = pygame.image.load(I.sprite(self.picked)).convert_alpha()
            img = pygame.transform.smoothscale(img, (w * ts, h * ts))
            if self.mirror:
                img = pygame.transform.flip(img, True, False)
        except Exception:          # noqa: BLE001
            return
        bad = I.why_not(self.rec, p, self.state, floor=self.floor)
        if bad:
            img.fill((255, 120, 120, 255), special_flags=pygame.BLEND_RGBA_MULT)
        img.set_alpha(170)
        screen.blit(img, (int(sx + vr.x), int(sy + vr.y)))
