"""Build mode: your town from above, and the catalogue (claude/unmapped_town_design.md, section 3.2b).

Kyle chose: a hotkey anywhere in town (Z), an OVERHEAD PLAN VIEW, a tabbed catalogue with a search box, a style
filter, recently used and favourites, and owned counts; tools to move, mirror (never rotate), pick up,
multi-select and copy, and undo and redo.

CONTROLS
  map:   left click   place the picked thing / pick up something to move it / put a moved thing down
         right drag   pan              wheel   zoom             shift+drag   select several
         M            mirror           Del/X   remove           Ctrl+C       copy the selection, click to put it down
         Ctrl+Z/Y     undo / redo      WASD    pan              Esc          let go, or leave build mode
  panel: click a tab, a thing, the style button or the search box; F stars the thing under the mouse
  roads: on the Street tab, pick a surface (or "Take up"), then drag on the map to paint it; [ and ] change the
         brush width (2 to 4 tiles). Roads are painted onto the ground with soft edges (world/town/roads.py).

The view draws the same ground chunks and landmarks the town map has (world/town/town_map.py), scaled down.
"""
import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT
from ui.sprite_loader import get_landmark_sprite
from world import town as T
from world.town import catalog as C
from world.town import economy as E, works as W
from world.town.build import Builder, why_not
from world.town.state import CHUNK
from world.town.town_map import box, base_tiles, footprint, to_map, to_world, SIZE

PANEL_W = 360
ZOOMS = [10, 14, 20, 28]
THUMB = 74
TAB_LABELS = {"buildings": "Build", "street": "Street", "roads": "Ground", "nature": "Nature",
              "furniture": "Furnish", "trophies": "Trophy"}
#: the panel's tabs: the catalogue's own, with Roads (painted, world/town/roads.py) after Street
PANEL_TABS = ["buildings", "street", "roads", "nature", "furniture", "trophies"]


class BuildMode:
    def __init__(self, overworld):
        self.ow = overworld
        self.renderer = overworld.renderer
        self.zm = overworld.zone_manager
        self.state = T.get_town()
        sm = overworld.state_manager
        self.wallet = E.Wallet(sm.get_party(), sm.player)
        self.builder = Builder(self.state, on_change=self._rebuilt, wallet=self.wallet, clock=W.now)
        T.tick(self.zm, self.wallet)
        self.clearing_tool = False
        self.clear_rect = None
        self.zoom_i = 1
        self.cx, self.cy = float(self.zm.player_x), float(self.zm.player_y)
        self.tab = "buildings"
        self.style = None
        self.search = ""
        self.search_focus = False
        self.scroll = 0
        self.picked = None            # catalogue id being placed
        self.mirror = False           # the picked thing's mirror
        self.moving = None            # uid of a placed thing being moved
        self.group = None             # [uids] being copied, with its anchor
        self.blueprint = None         # a saved blueprint being laid down (world/town/blueprints.py)
        self.road = None              # a road surface being painted, or "" to take road up (world/town/roads.py)
        self.road_w = 2
        self.road_stroke = None       # (last tile, {world tiles}) while dragging
        self.road_rects = []
        self.bp_i = -1
        self.selected = set()
        self.box_start = None
        self.panning = None
        self.message, self.message_t = "", 0
        self.item_rects, self.tab_rects = [], []
        self.style_rect = self.search_rect = self.done_rect = None
        self.done = False
        self.overview = None          # the Town panel (ui/town_overview.py)
        self.town_rect = None

    # ------------------------------------------------------------------ helpers
    @property
    def z(self):
        return ZOOMS[self.zoom_i]

    def _map_rect(self):
        return pygame.Rect(0, 0, SCREEN_WIDTH - PANEL_W, SCREEN_HEIGHT)

    def _screen_to_tile(self, pos):
        r = self._map_rect()
        return (int((pos[0] - r.centerx) / self.z + self.cx), int((pos[1] - r.centery) / self.z + self.cy))

    def _tile_to_screen(self, mx, my):
        r = self._map_rect()
        return (int(r.centerx + (mx - self.cx) * self.z), int(r.centery + (my - self.cy) * self.z))

    def _say(self, text):
        self.message, self.message_t = text, pygame.time.get_ticks()

    def _rebuilt(self):
        T.install(self.zm)

    def _rec_at(self, tile):
        """The placed thing under a map tile: its base first, else its picture's box (topmost)."""
        best = None
        for rec in self.state.placed:
            if tile in set(base_tiles(rec)):
                return rec
            ax, ay, w, h = box(rec)
            if ax <= tile[0] < ax + w and ay <= tile[1] < ay + h:
                if best is None or ay + h > box(best)[1] + box(best)[3]:
                    best = rec
        return best

    def _trial(self, item_id, tile, mirror=False):
        wx, wy = to_world(*tile)
        return {"uid": -1, "item": item_id, "x": wx, "y": wy, "rot": 0, "mirror": mirror}

    def _count(self, item_id):
        return sum(1 for r in self.state.placed if r["item"] == item_id)

    def _pick(self, item_id):
        self.picked, self.moving, self.group, self.mirror = item_id, None, None, False
        self.clearing_tool = False
        rec = [i for i in self.state.recent if i != item_id]
        self.state.recent = ([item_id] + rec)[:8]

    # ------------------------------------------------------------------ input
    def _open_overview(self):
        from ui.town_overview import TownOverview
        self.overview = TownOverview(self.renderer, self.state, self.wallet, on_refound=self._rebuilt)

    def handle_event(self, event):
        """Returns "exit" when build mode should close."""
        if self.overview is not None:
            if self.overview.handle_event(event) == "close":
                self.overview = None
            return None
        if event.type == pygame.KEYDOWN and event.key == pygame.K_t and not self.search_focus:
            self._open_overview()
            return None
        mods = pygame.key.get_mods()
        ctrl = mods & pygame.KMOD_CTRL
        if event.type == pygame.KEYDOWN:
            if self.search_focus:
                if event.key in (pygame.K_RETURN, pygame.K_ESCAPE):
                    self.search_focus = False
                elif event.key == pygame.K_BACKSPACE:
                    self.search = self.search[:-1]
                elif event.unicode and event.unicode.isprintable():
                    self.search += event.unicode
                self.scroll = 0
                return None
            if event.key == pygame.K_ESCAPE:
                if self.picked or self.moving or self.group or self.selected or self.clearing_tool or self.blueprint \
                        or self.road is not None:
                    self.picked = self.moving = self.group = self.blueprint = self.road = None
                    self.clearing_tool = False
                    self.selected = set()
                else:
                    return self._leave()
            elif ctrl and event.key == pygame.K_z:
                self.builder.last_note = ""
                ok = self.builder.undo()
                self._say("Undone." if ok else (f"Can't undo that: {self.builder.last_note}." if self.builder.last_note
                                                else "Nothing to undo."))
            elif ctrl and event.key == pygame.K_y:
                self._say("Redone." if self.builder.redo() else "Nothing to redo.")
            elif ctrl and event.key == pygame.K_c:
                if self.selected:
                    self.group = sorted(self.selected)
                    self.picked = self.moving = None
                    self._say(f"Copying {len(self.group)}. Click where the copy goes.")
            elif event.key == pygame.K_b:
                self._blueprint_key()
            elif event.key in (pygame.K_LEFTBRACKET, pygame.K_RIGHTBRACKET) and self.road is not None:
                from world.town.roads import BRUSHES
                i = BRUSHES.index(self.road_w) if self.road_w in BRUSHES else 0
                i = max(0, min(len(BRUSHES) - 1, i + (1 if event.key == pygame.K_RIGHTBRACKET else -1)))
                self.road_w = BRUSHES[i]
                self._say(f"Road brush {self.road_w} tiles wide.")
            elif event.key == pygame.K_m:
                self._mirror_here()
            elif event.key in (pygame.K_DELETE, pygame.K_x, pygame.K_BACKSPACE):
                self._remove_here()
            elif event.key == pygame.K_f:
                self._favourite_here()
            elif event.key in (pygame.K_z,) and not ctrl:
                return self._leave()
        elif event.type == pygame.MOUSEWHEEL:
            if self._map_rect().collidepoint(pygame.mouse.get_pos()):
                self.zoom_i = max(0, min(len(ZOOMS) - 1, self.zoom_i + (1 if event.y > 0 else -1)))
            else:
                self.scroll = max(0, self.scroll - event.y)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 3:
                self.panning = (event.pos, self.cx, self.cy)
            elif event.button == 1:
                return self._left_down(event.pos, mods)
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 3:
                start = self.panning[0] if self.panning else event.pos
                self.panning = None
                # a right-click that didn't drag: let go of what's in hand, or take down what's under the mouse
                # (Kyle, 18 Dec 2026: "why is del to delete in open world but right click is in a hut?")
                if abs(event.pos[0] - start[0]) + abs(event.pos[1] - start[1]) < 6 \
                        and self._map_rect().collidepoint(event.pos):
                    if self.picked:
                        self.picked = None
                    else:
                        self._remove_here()
            elif event.button == 1 and self.road_stroke is not None:
                self._finish_road()
            elif event.button == 1 and self.box_start:
                self._finish_box(event.pos)
        elif event.type == pygame.MOUSEMOTION and self.road_stroke is not None:
            from world.town.roads import stroke
            last, tiles = self.road_stroke
            here = to_world(*self._screen_to_tile(event.pos))
            tiles |= stroke(last, here, self.road_w)
            self.road_stroke = (here, tiles)
        elif event.type == pygame.MOUSEMOTION and self.panning:
            (px, py), cx, cy = self.panning
            self.cx = cx - (event.pos[0] - px) / self.z
            self.cy = cy - (event.pos[1] - py) / self.z
        return None

    def update(self, dt):
        keys = pygame.key.get_pressed()
        if self.search_focus:
            return
        speed = 22.0 * dt * (28 / self.z)
        self.cx += speed * ((keys[pygame.K_d] or keys[pygame.K_RIGHT]) - (keys[pygame.K_a] or keys[pygame.K_LEFT]))
        self.cy += speed * ((keys[pygame.K_s] or keys[pygame.K_DOWN]) - (keys[pygame.K_w] or keys[pygame.K_UP]))
        self.cx = max(0, min(SIZE, self.cx))
        self.cy = max(0, min(SIZE, self.cy))

    def _leave(self):
        """Close build mode, nudging the hero off anything that now stands on them."""
        z = self.zm.current_zone
        if z is not None and not z.is_walkable(self.zm.player_x, self.zm.player_y):
            spot = self.zm._find_nearest_walkable(z, self.zm.player_x, self.zm.player_y)
            if spot:
                self.zm.player_x, self.zm.player_y = spot
        self.done = True
        from world.town.intro import refresh_quests
        refresh_quests()
        return "exit"

    def _left_down(self, pos, mods):
        if not self._map_rect().collidepoint(pos):
            return self._panel_click(pos)
        tile = self._screen_to_tile(pos)
        if self.clearing_tool:
            wx, wy = to_world(*tile)
            from world.unmapped import plots as _PL
            if _PL.claims(self.state) > 0:
                # a strange plot claim (world/unmapped/plots.py): this chunk opens now, free, with nothing on it
                why = _PL.use_claim(self.state, wx // CHUNK, wy // CHUNK)
                left = _PL.claims(self.state)
                self._say(f"The strange plot is yours. {left} {'claim' if left == 1 else 'claims'} left."
                          if why is None else f"Can't open it there: {why}.")
                if why is None:
                    self._rebuilt()
                return None
            why = W.begin_clearing(self.state, wx // CHUNK, wy // CHUNK, self.wallet)
            self._say("Clearing has started. It takes a market day." if why is None else f"Can't clear: {why}.")
            if why is None:
                self._rebuilt()
            return None
        if self.road is not None:
            from world.town.roads import brush
            here = to_world(*tile)
            self.road_stroke = (here, brush(*here, self.road_w))
            return None
        if mods & pygame.KMOD_SHIFT:
            self.box_start = tile
            return None
        if self.picked:
            rec, why = self.builder.place(self.picked, *to_world(*tile), mirror=self.mirror)
            note = f" ({self.builder.last_note})" if rec and self.builder.last_note else ""
            self._say(f"Placed {C.get(self.picked)['name']}{note}." if rec else f"Can't place: {why}.")
        elif self.moving is not None:
            why = self.builder.move(self.moving, *to_world(*tile))
            if why:
                self._say(f"Can't put it there: {why}.")
            else:
                self.moving = None
        elif self.blueprint:
            from world.town import blueprints as BP
            got = BP.lay(self.builder, self.blueprint, *to_world(*tile))
            if isinstance(got, tuple):
                extra = f" {got[1]} locked prop{'s were' if got[1] != 1 else ' was'} left out." if got[1] else ""
                self._say(f"Laid down {self.blueprint['name']}: {got[0]} pieces.{extra}")
            else:
                self._say(f"Can't lay it there: {got}.")
        elif self.group:
            first = self.builder.find(self.group[0])
            if first:
                fx, fy = to_world(*tile)
                got = self.builder.copy_group(self.group, fx - first["x"], fy - first["y"])
                self._say(f"Copied {got}." if isinstance(got, int) else f"Can't copy there: {got}.")
        else:
            rec = self._rec_at(tile)
            if rec:
                self.moving = rec["uid"]
                self.selected = {rec["uid"]}
                self._say(f"Moving {C.get(rec['item'])['name']}. Click where it goes; Esc to leave it.")
            else:
                self.selected = set()
        return None

    def _finish_road(self):
        _last, tiles = self.road_stroke
        self.road_stroke = None
        why = self.builder.paint_roads(tiles, self.road or None)
        if why:
            self._say(f"Can't {'lay that road' if self.road else 'take that up'}: {why}.")

    def _pick_road(self, surface):
        from world.town.roads import SURFACES, FANTASY, earned
        if surface and not earned(surface, self.state):
            self._say(f"{FANTASY[surface][0]} isn't yours yet. {FANTASY[surface][2]}")
            return
        self.road = surface
        self.picked = self.moving = self.group = self.blueprint = None
        self.clearing_tool = False
        if surface:
            name, _p, _s, cost = SURFACES[surface]
            names = {"town_stone": "Stone", "town_timber": "Timber", "town_cloth": "Cloth", "town_iron": "Iron"}
            what = ", ".join(f"{n} {names.get(g, g)}" for g, n in cost.items()) or "free"
            self._say(f"{name} ({what} a tile). Drag on your land to lay it; [ and ] for the brush, Esc to stop.")
        else:
            self._say("Drag over road to take it up, or over water to fill it in; any goods it cost come back. Esc to stop.")

    def _blueprint_key(self):
        """B: with things selected, save them as a blueprint; otherwise pick up the next saved one."""
        from world.town import blueprints as BP
        if self.selected:
            recs = [r for r in self.state.placed if r["uid"] in self.selected]
            bp = BP.make(BP.next_name(), recs)
            if bp is None:
                self._say("There's nothing in that selection a blueprint can carry.")
                return
            BP.save(bp)
            self.selected = set()
            self._say(f"Saved {bp['name']}, {len(bp['pieces'])} pieces. The file's in data/saves/blueprints to share.")
            return
        have = BP.saved()
        if not have:
            self._say("No blueprints yet. Shift-drag to select some things, then press B to save them.")
            return
        self.bp_i = (self.bp_i + 1) % len(have)
        self.blueprint = have[self.bp_i]
        self.picked = self.moving = self.group = None
        self._say(f"{self.blueprint['name']} ({len(self.blueprint['pieces'])} pieces). Click to lay it down, "
                  f"B for the next one, Esc to put it away.")

    def _finish_box(self, pos):
        a, b = self.box_start, self._screen_to_tile(pos)
        self.box_start = None
        x0, x1 = sorted((a[0], b[0]))
        y0, y1 = sorted((a[1], b[1]))
        self.selected = {r["uid"] for r in self.state.placed
                         if any(x0 <= x <= x1 and y0 <= y <= y1 for x, y in (base_tiles(r) or [to_map(r["x"], r["y"])]))}
        self._say(f"{len(self.selected)} selected. Ctrl+C to copy, B to save a blueprint, Del to remove, M to mirror.")

    def _targets(self):
        if self.selected:
            return list(self.selected)
        rec = self._rec_at(self._screen_to_tile(pygame.mouse.get_pos()))
        return [rec["uid"]] if rec else []

    def _mirror_here(self):
        if self.picked:
            if (C.get(self.picked) or {}).get("mirror", True):
                self.mirror = not self.mirror
            return
        n = sum(1 for u in self._targets() if self.builder.mirror(u))
        self._say(f"Mirrored {n}." if n else "Nothing to mirror there.")

    def _remove_here(self):
        uids = self._targets()
        self.builder.last_note = ""
        back = {}
        names = []
        n = 0
        for u in uids:
            rec = self.builder.find(u)
            cost = E.build_cost(rec["item"]) if rec and not rec.get("plan") else None
            if not self.builder.remove(u):
                continue
            n += 1
            names.append((C.get(rec["item"]) or {}).get("name", "it"))
            if cost:
                if cost.get("gold"):
                    back["gold"] = back.get("gold", 0) + cost["gold"]
                for g, k in (cost.get("goods") or {}).items():
                    back[g] = back.get(g, 0) + k
                if cost.get("fragments"):
                    back["charted_fragment"] = back.get("charted_fragment", 0) + cost["fragments"]
        self.selected = set()
        self.moving = None
        if n:
            # say what came back (Kyle, 18 Dec 2026: "goods back in bag? Should say how much")
            got = ([f"{back.pop('gold')}g"] if back.get("gold") else []) + \
                [f"{k} {E.GOODS[g]['name']}" for g, k in back.items()]
            what = names[0] if n == 1 else f"{n} things"
            self._say(f"Took down {what}" + (f", and got back {', '.join(got)}." if got else ".") +
                      " Ctrl+Z puts it back.")
        else:
            self._say(f"Can't remove that: {self.builder.last_note}." if self.builder.last_note
                      else "Nothing to remove there.")

    def _favourite_here(self):
        pos = pygame.mouse.get_pos()
        for rect, iid in self.item_rects:
            if rect.collidepoint(pos):
                if iid in self.state.favourites:
                    self.state.favourites.remove(iid)
                else:
                    self.state.favourites.append(iid)
                return

    def _panel_click(self, pos):
        if self.done_rect and self.done_rect.collidepoint(pos):
            return self._leave()
        if self.town_rect and self.town_rect.collidepoint(pos):
            self._open_overview()
            return None
        if self.clear_rect and self.clear_rect.collidepoint(pos):
            self.clearing_tool = not self.clearing_tool
            self.picked = self.moving = self.group = None
            return None
        for rect, tab in self.tab_rects:
            if rect.collidepoint(pos):
                self.tab, self.scroll = tab, 0
                return None
        if self.style_rect and self.style_rect.collidepoint(pos):
            order = [None] + C.STYLES
            self.style = order[(order.index(self.style) + 1) % len(order)]
            self.scroll = 0
            return None
        self.search_focus = bool(self.search_rect and self.search_rect.collidepoint(pos))
        for rect, surface in self.road_rects:
            if rect.collidepoint(pos):
                self._pick_road(surface)
                return None
        for rect, iid in self.item_rects:
            if rect.collidepoint(pos):
                self.road = None
                self._pick(iid)
                return None
        return None

    # ------------------------------------------------------------------ drawing
    def render(self, screen):
        screen.fill((12, 12, 14))
        mr = self._map_rect()
        screen.set_clip(mr)
        self._draw_map(screen, mr)
        screen.set_clip(None)
        self._draw_panel(screen)
        if self.message and pygame.time.get_ticks() - self.message_t < 3500:
            self.renderer.draw_text(screen, self.message, (16, SCREEN_HEIGHT - 30), color=(240, 220, 160))
        if self.overview is not None:
            self.overview.render(screen)

    def _visible(self, mr):
        z = self.z
        x0 = int(self.cx - mr.width / 2 / z) - 1
        y0 = int(self.cy - mr.height / 2 / z) - 1
        return x0, y0, x0 + mr.width // z + 3, y0 + mr.height // z + 3

    def _draw_map(self, screen, mr):
        tm = self.zm.get_zone_by_name(T.TOWN_ZONE)
        if tm is None:
            return
        z = self.z
        x0, y0, x1, y1 = self._visible(mr)
        for ch in tm.ground_chunks:
            if ch["anchor_x"] + ch["width_tiles"] < x0 or ch["anchor_x"] > x1 or \
                    ch["anchor_y"] + ch["height_tiles"] < y0 or ch["anchor_y"] > y1:
                continue
            spr = get_landmark_sprite(ch["sprite_key"], ch["width_tiles"] * z, ch["height_tiles"] * z)
            if spr is not None:
                screen.blit(spr, self._tile_to_screen(ch["anchor_x"], ch["anchor_y"]))
        # the wild, darkened; your land, under a faint grid (light lines read on dark and bright ground alike)
        shade = pygame.Surface((CHUNK * z, CHUNK * z), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 120))
        grid = None
        if z >= 14:
            grid = pygame.Surface((CHUNK * z, CHUNK * z), pygame.SRCALPHA)
            for i in range(CHUNK + 1):
                pygame.draw.line(grid, (255, 255, 240, 34), (i * z, 0), (i * z, CHUNK * z), 1)
                pygame.draw.line(grid, (255, 255, 240, 34), (0, i * z), (CHUNK * z, i * z), 1)
        wx0, wy0 = to_world(x0, y0)
        wx1, wy1 = to_world(x1, y1)
        for cy in range(wy0 // CHUNK, wy1 // CHUNK + 1):
            for cx in range(wx0 // CHUNK, wx1 // CHUNK + 1):
                sx, sy = self._tile_to_screen(*to_map(cx * CHUNK, cy * CHUNK))
                if (cx, cy) not in self.state.chunks:
                    screen.blit(shade, (sx, sy))
                elif grid is not None:
                    screen.blit(grid, (sx, sy))
        hover = self._screen_to_tile(pygame.mouse.get_pos()) if mr.collidepoint(pygame.mouse.get_pos()) else None
        hover_rec = self._rec_at(hover) if hover and not (self.picked or self.moving or self.group) else None
        for lm in sorted(tm.landmarks, key=lambda l: l["anchor_y"] + l["height_tiles"]):
            ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
            if ax + w < x0 or ax > x1 or ay + h < y0 or ay > y1:
                continue
            if self.moving is not None and lm.get("town_uid") == self.moving:
                continue
            spr = get_landmark_sprite(lm["sprite_key"], w * z, h * z)
            if spr is not None:
                screen.blit(spr, self._tile_to_screen(ax, ay))
        # selection and hover outlines
        for rec in self.state.placed:
            if rec["uid"] in self.selected or (hover_rec and rec["uid"] == hover_rec["uid"]):
                ax, ay, w, h = box(rec)
                r = pygame.Rect(*self._tile_to_screen(ax, ay), w * z, h * z)
                pygame.draw.rect(screen, (250, 210, 90) if rec["uid"] in self.selected else (200, 200, 200), r, 2)
        # plans: the building they'll be, faint, over their survey stake
        for rec in self.state.placed:
            if rec.get("plan"):
                it = C.get(rec["item"])
                ax, ay, w, h = box(rec)
                spr = get_landmark_sprite(it["sprite"], w * z, h * z) if it else None
                if spr is not None:
                    g = spr.copy()
                    g.set_alpha(95)
                    screen.blit(g, self._tile_to_screen(ax, ay))
        # the clearing tool: the chunk under the mouse, green if it can be cleared
        if self.clearing_tool and hover:
            wx, wy = to_world(*hover)
            cx, cy = wx // CHUNK, wy // CHUNK
            ok = W.can_clear(self.state, cx, cy) is None
            s = pygame.Surface((CHUNK * z, CHUNK * z), pygame.SRCALPHA)
            s.fill((90, 220, 110, 70) if ok else (230, 80, 60, 60))
            screen.blit(s, self._tile_to_screen(*to_map(cx * CHUNK, cy * CHUNK)))
        # what's under the mouse
        if hover_rec:
            st = W.status(hover_rec)
            name = C.get(hover_rec["item"])["name"]
            line = name
            if st == "plan":
                line += ": planned, waiting in the queue"
            elif st == "building":
                left = (float(hover_rec["done_at"]) - W.now()) / 24.0
                line += f": being built, {max(0.0, left):.1f} market days left"
            else:
                # who lives there (Kyle, 18 Dec 2026: "when we hover over a cottage it should say WHO lives there")
                from world.town.settlers import lived_in
                from world.town.house import is_house
                if is_house(hover_rec, self.state):
                    line += ": your house"
                elif lived_in(hover_rec["uid"], self.state):
                    from world.town.build import _residents
                    line += f": {_residents(self.state, hover_rec['uid'])} lives here"
                elif C.kind_of(hover_rec["item"]) in ("home", "cabin", "house"):
                    line += ": empty, ready for someone to move in"
            self.renderer.draw_text(screen, line, (16, 14), color=(240, 230, 200))
        for key, done_at in self.state.clearing.items():
            cx, cy = map(int, key.split(","))
            sx, sy = self._tile_to_screen(*to_map(cx * CHUNK, cy * CHUNK))
            left = (float(done_at) - W.now()) / 24.0
            self.renderer.draw_text(screen, f"Clearing: {max(0.0, left):.1f} days", (sx + 6, sy + 6),
                                    color=(240, 220, 150), size="small")
        # where you're standing
        px, py = self._tile_to_screen(self.zm.player_x + 0.5, self.zm.player_y + 0.5)
        pygame.draw.circle(screen, (20, 20, 20), (px, py), max(4, z // 3) + 2)
        pygame.draw.circle(screen, (120, 220, 255), (px, py), max(4, z // 3))
        # the ghost
        if hover and (self.picked or self.moving is not None or self.group or self.blueprint):
            self._draw_ghost(screen, hover)
        if self.road_stroke is not None:
            shade = pygame.Surface((z, z), pygame.SRCALPHA)
            shade.fill((230, 200, 120, 110) if self.road else (200, 70, 60, 110))
            for (wx, wy) in self.road_stroke[1]:
                if self.state.is_open(wx, wy):
                    screen.blit(shade, self._tile_to_screen(*to_map(wx, wy)))
        elif self.road is not None and hover:
            from world.town.roads import brush
            ring = pygame.Surface((z, z), pygame.SRCALPHA)
            ring.fill((230, 200, 120, 70) if self.road else (200, 70, 60, 70))
            for (wx, wy) in brush(*to_world(*hover), self.road_w):
                screen.blit(ring, self._tile_to_screen(*to_map(wx, wy)))
        if self.box_start and hover:
            a = self._tile_to_screen(*self.box_start)
            b = self._tile_to_screen(*hover)
            pygame.draw.rect(screen, (250, 210, 90), pygame.Rect(min(a[0], b[0]), min(a[1], b[1]),
                                                                abs(a[0] - b[0]) + z, abs(a[1] - b[1]) + z), 1)

    def _draw_ghost(self, screen, tile):
        z = self.z
        recs = []
        if self.picked:
            recs = [self._trial(self.picked, tile, self.mirror)]
            ignore = ()
        elif self.moving is not None:
            r = self.builder.find(self.moving)
            recs = [dict(r, **dict(zip(("x", "y"), to_world(*tile))))] if r else []
            ignore = (self.moving,)
        elif self.blueprint:
            fx, fy = to_world(*tile)
            recs = [{"uid": -1, "item": p["item"], "x": fx + p["dx"], "y": fy + p["dy"], "rot": 0,
                     "mirror": p["mirror"]} for p in self.blueprint["pieces"]]
            ignore = ()
        else:
            first = self.builder.find(self.group[0])
            if not first:
                return
            fx, fy = to_world(*tile)
            recs = [dict(r, x=r["x"] + fx - first["x"], y=r["y"] + fy - first["y"])
                    for r in (self.builder.find(u) for u in self.group) if r]
            ignore = ()
        for rec in recs:
            it = C.get(rec["item"])
            ok = why_not(self.state, rec, ignore=ignore) is None
            for (bx, by) in base_tiles(rec) or [(box(rec)[0] + box(rec)[2] // 2, box(rec)[1] + box(rec)[3] - 1)]:
                s = pygame.Surface((z, z), pygame.SRCALPHA)
                s.fill((80, 220, 110, 90) if ok else (230, 70, 60, 110))
                screen.blit(s, self._tile_to_screen(bx, by))
            ax, ay, w, h = box(rec)
            key = it["sprite"] + ("#mirror" if rec.get("mirror") and it.get("mirror", True) else "")
            spr = get_landmark_sprite(key, w * z, h * z)
            if spr is not None:
                g = spr.copy()
                g.set_alpha(170)
                screen.blit(g, self._tile_to_screen(ax, ay))

    def _draw_panel(self, screen):
        r = self.renderer
        p = pygame.Rect(SCREEN_WIDTH - PANEL_W, 0, PANEL_W, SCREEN_HEIGHT)
        r.draw_rect(screen, p, (26, 26, 30))
        pygame.draw.line(screen, (120, 105, 70), p.topleft, p.bottomleft, 2)
        r.draw_text(screen, f"Building {self.state.name}", (p.x + 14, 10), color=(240, 215, 160), size="large")
        # tabs
        self.tab_rects = []
        tx = p.x + 10
        for tab in PANEL_TABS:
            w = 55
            rect = pygame.Rect(tx, 50, w, 28)
            r.draw_button(screen, rect, TAB_LABELS[tab], color=(90, 70, 35) if tab == self.tab else (45, 45, 55))
            self.tab_rects.append((rect, tab))
            tx += w + 2
        # search and style
        self.search_rect = pygame.Rect(p.x + 10, 86, 200, 28)
        r.draw_rect(screen, self.search_rect, (40, 40, 48))
        r.draw_rect(screen, self.search_rect, (200, 170, 90) if self.search_focus else (80, 80, 90), fill=False)
        r.draw_text(screen, (self.search + ("|" if self.search_focus else "")) or "Search...",
                    (self.search_rect.x + 6, self.search_rect.y + 4), color=(220, 220, 220) if self.search else (120, 120, 120))
        self.style_rect = pygame.Rect(p.x + 216, 86, 134, 28)
        r.draw_button(screen, self.style_rect, (self.style or "any style").replace("_", " ").title()[:16])
        # what you have
        have = (f"{self.wallet.gold()}g   Timber {self.wallet.count('town_timber')}   Stone {self.wallet.count('town_stone')}"
                f"   Cloth {self.wallet.count('town_cloth')}   Iron {self.wallet.count('town_iron')}")
        r.draw_text(screen, have, (p.x + 12, SCREEN_HEIGHT - 150), color=(210, 200, 170), size="small")
        r.draw_text(screen, f"Charted Fragments {self.wallet.count('charted_fragment')}",
                    (p.x + 12, SCREEN_HEIGHT - 133), color=(170, 190, 230), size="small")
        # the town's rank (world/town/rank.py)
        from world.town import rank as R
        rk, pts = R.rank(self.state), R.points(self.state)
        nxt = R.next_at(rk)
        # "Rank 1, Claim (1/3)" read as a count of claims (Kyle, 18 Dec 2026). Claim is the rank's NAME, the numbers
        # are points towards the next rank.
        rank_line = f"Town rank {rk}: {R.name(rk)}" + (f", {pts} of {nxt} points to rank {rk + 1}"
                                                       if nxt is not None else "")
        r.draw_text(screen, r.truncate(rank_line, p.width - 24, size="small"), (p.x + 12, SCREEN_HEIGHT - 116),
                    color=(200, 225, 170), size="small")
        # what the thing in hand (or under the mouse) costs
        focus = self.picked
        for rect, iid in self.item_rects_prev if hasattr(self, "item_rects_prev") else []:
            if rect.collidepoint(pygame.mouse.get_pos()):
                focus = iid
        if focus:
            self._draw_cost(screen, p, focus)
        self.clear_rect = pygame.Rect(p.x + 8, SCREEN_HEIGHT - 38, 140, 32)
        from world.unmapped import plots as _PL
        _claims = _PL.claims(self.state)
        r.draw_button(screen, self.clear_rect, f"Open a plot ({_claims} left)" if _claims else
                      f"Clear land ({E.clear_gold(self.state)}g)",
                      color=(60, 90, 50) if self.clearing_tool else (45, 45, 55))
        # quick bar: favourites then recent
        quick = [i for i in self.state.favourites if C.get(i)] + [i for i in self.state.recent
                                                                  if C.get(i) and i not in self.state.favourites]
        self.item_rects = []
        r.draw_text(screen, "Quick", (p.x + 12, 122), color=(170, 160, 130), size="small")
        for i, iid in enumerate(quick[:7]):
            rect = pygame.Rect(p.x + 10 + i * 48, 140, 44, 44)
            self._draw_thumb(screen, rect, iid, small=True)
            self.item_rects.append((rect, iid))
        # roads, at the top of the Street tab
        self.road_rects = []
        top = 196
        if self.tab == "roads":
            self._draw_road_row(screen, p, top)
            self.item_rects_prev = list(self.item_rects)
            self._draw_footer(screen, p)
            return
        # the list
        items = C.in_tab(self.tab, self.style, self.search)
        cols = 4
        row_h = THUMB + 36                  # room for a name on two lines (names used to be cut at 10 letters)
        head_h = 24
        # the Build tab comes in groups, each under its own heading (catalog.GROUPS); other tabs are one list
        groups = C.grouped(items) if self.tab == "buildings" and not self.search else [(None, items)]
        rows = []                           # ("head", name) or ("items", [item, ...])
        for g, its in groups:
            if g:
                rows.append(("head", g))
            for i in range(0, len(its), cols):
                rows.append(("items", its[i:i + cols]))
        bottom = SCREEN_HEIGHT - 268
        # scroll by rows, and fit as many as the space holds
        self.scroll = max(0, min(self.scroll, max(0, len(rows) - 1)))
        y = top
        for kind, val in rows[self.scroll:]:
            h = head_h if kind == "head" else row_h
            if y + h > bottom:
                break
            if kind == "head":
                r.draw_text(screen, val, (p.x + 12, y + 4), color=(225, 195, 120), size="small")
                pygame.draw.line(screen, (90, 78, 50), (p.x + 12 + r.font_small.size(val)[0] + 8, y + 12),
                                 (p.right - 12, y + 12), 1)
            else:
                for n, it in enumerate(val):
                    rect = pygame.Rect(p.x + 10 + n * (THUMB + 12), y, THUMB, THUMB)
                    self._draw_thumb(screen, rect, it["id"])
                    lines = r.wrap_text(it["name"], THUMB + 10, size="small")
                    if len(lines) > 2:
                        lines = [lines[0], r.truncate(" ".join(lines[1:]), THUMB + 10, size="small")]
                    for k, line in enumerate(lines):
                        r.draw_text(screen, line, (rect.x, rect.bottom + 2 + k * 15), color=(200, 200, 200),
                                    size="small")
                    self.item_rects.append((rect, it["id"]))
            y += h
        if not items:
            msg = {"furniture": "Furniture comes with interiors.", "trophies": "Trophies come from your victories."}
            r.draw_text(screen, msg.get(self.tab, "Nothing matches."), (p.x + 14, top + 10), color=(150, 150, 150))
        self._draw_footer(screen, p)
        self.item_rects_prev = list(self.item_rects)

    def _draw_footer(self, screen, p):
        r = self.renderer
        hint = "Click to place. M mirrors, Esc lets go." if self.picked else \
            "Click a thing to move it. Shift-drag selects several."
        r.draw_text(screen, hint, (p.x + 12, SCREEN_HEIGHT - 98), color=(170, 170, 170), size="small")
        # removing is the thing people couldn't find (Kyle, 18 Dec 2026): said in its own colour, and right-click
        # removes here the same as inside a building
        r.draw_text(screen, "Right-click or Del removes it, and its goods come back.", (p.x + 12, SCREEN_HEIGHT - 80),
                    color=(235, 160, 120), size="small")
        r.draw_text(screen, "Ctrl+Z undo   F star   B blueprint", (p.x + 12, SCREEN_HEIGHT - 62),
                    color=(140, 140, 140), size="small")
        self.town_rect = pygame.Rect(p.x + 154, SCREEN_HEIGHT - 38, 92, 32)
        r.draw_button(screen, self.town_rect, "Town (T)", color=(70, 80, 120), text_color=(240, 230, 200))
        self.done_rect = pygame.Rect(p.x + 252, SCREEN_HEIGHT - 38, 100, 32)
        r.draw_button(screen, self.done_rect, "Done (Z)", color=(110, 85, 35), text_color=(255, 235, 180))
        self.item_rects_prev = list(self.item_rects)

    def _draw_road_row(self, screen, p, top):
        """The road surfaces you can paint, as swatches, and a "take up" swatch. Returns the y the list starts at."""
        from world.town import roads as R
        r = self.renderer
        r.draw_text(screen, f"Roads and water (brush {self.road_w}, [ ] to change)", (p.x + 12, top - 2), color=(170, 160, 130),
                    size="small")
        y = top + 16
        shown = R.available(self.state, locked=True)
        for n, surface in enumerate(shown + [""]):
            rect = pygame.Rect(p.x + 10 + (n % 7) * 48, y + (n // 7) * 48, 44, 44)
            sel = self.road == surface
            if surface:
                spr = get_landmark_sprite(R.SURFACES[surface][1], 40, 40)
                if spr is not None:
                    screen.blit(spr, (rect.x + 2, rect.y + 2))
                if not R.earned(surface, self.state):
                    # a fantasy meadow not earned yet: dimmed, and hovering says what earns it
                    veil = pygame.Surface((40, 40), pygame.SRCALPHA)
                    veil.fill((10, 10, 16, 170))
                    screen.blit(veil, (rect.x + 2, rect.y + 2))
                    r.draw_text(screen, "?", (rect.x + 18, rect.y + 13), color=(200, 190, 230), size="small")
            else:
                r.draw_rect(screen, rect, (40, 34, 30))
                r.draw_text(screen, "Up", (rect.x + 12, rect.y + 13), color=(220, 190, 160), size="small")
            r.draw_rect(screen, rect, (240, 200, 110) if sel else (80, 80, 90), fill=False)
            self.road_rects.append((rect, surface))
        rows = (len(shown) + 1 + 6) // 7
        end = y + rows * 48 + 8
        names = {"town_stone": "Stone", "town_timber": "Timber", "town_cloth": "Cloth", "town_iron": "Iron"}
        for rect, surface in self.road_rects:
            if rect.collidepoint(pygame.mouse.get_pos()) or (surface == self.road and surface):
                if surface and not R.earned(surface, self.state):
                    line = f"{R.FANTASY[surface][0]}, locked: {R.FANTASY[surface][2]}"
                elif surface:
                    name, _p, _s, cost = R.SURFACES[surface]
                    what = ", ".join(f"{n} {names.get(g, g)}" for g, n in cost.items()) or "free"
                    line = f"{name}: {what} a tile"
                else:
                    line = "Take road up or fill water in: any goods it cost come back"
                r.draw_text(screen, line, (p.x + 12, end), color=(240, 215, 150), size="small")
                break
        return end + 24

    def _cost_parts(self, iid):
        """[(text, have it)] for a thing's cost: what you can't pay is drawn red (Kyle, 12 Dec 2026)."""
        it = C.get(iid)
        cost = E.build_cost(iid)
        if not it or cost is None:
            return [(self._cost_line(iid), True)]
        w = self.wallet
        out = [(f"{it['name']}:", True)]
        if cost.get("gold"):
            out.append((f"{cost['gold']}g", w.gold() >= cost["gold"]))
        for g, n in (cost.get("goods") or {}).items():
            out.append((f"{n} {E.GOODS[g]['name'].replace(' Fittings', '')}", w.count(g) >= n))
        if cost.get("fragments"):
            out.append((f"{cost['fragments']} Fragments", w.count("charted_fragment") >= cost["fragments"]))
        if len(out) == 1:
            out.append(("free", True))
        if cost.get("days"):
            out.append((f"{cost['days']:g} days", True))
        return out

    def _draw_cost(self, screen, p, iid):
        r = self.renderer
        x0, y = p.x + 12, SCREEN_HEIGHT - 262
        x = x0
        parts = self._cost_parts(iid)
        for i, (text, ok) in enumerate(parts):
            piece = text + ("," if 0 < i < len(parts) - 1 else "") + " "
            w = r.font_small.size(piece)[0]
            if x + w > p.right - 10 and x > x0:
                x, y = x0, y + 18
            r.draw_text(screen, piece, (x, y), color=(240, 215, 150) if ok else (235, 90, 80), size="small")
            x += w
        about = C.what_it_does(iid)
        if about:
            # wrapped, not cut off (Kyle, 18 Dec 2026: "Words are cut off in descriptions")
            for line in r.wrap_text(about, p.width - 24, size="small")[:max(0, (SCREEN_HEIGHT - 152 - y - 18) // 16)]:
                y += 16
                r.draw_text(screen, line, (x0, y + 2), color=(165, 165, 175), size="small")

    def _cost_line(self, iid):
        it = C.get(iid)
        if not it:
            return ""
        cost = E.build_cost(iid)
        if cost is not None:
            parts = ([f"{cost['gold']}g"] if cost.get("gold") else []) + \
                [f"{n} {E.GOODS[g]['name'].replace(' Fittings', '')}" for g, n in (cost.get("goods") or {}).items()] + \
                ([f"{cost['fragments']} Fragments"] if cost.get("fragments") else [])
            days = cost.get("days", 0)
            return f"{it['name']}: {', '.join(parts) or 'free'}" + (f", {days:g} days" if days else "")
        if iid in self.state.unlocked:
            return f"{it['name']}: unlocked, place freely"
        return f"{it['name']}: {E.prop_fragments(it)} Charted Fragments to unlock"

    def _draw_thumb(self, screen, rect, iid, small=False):
        it = C.get(iid)
        sel = iid == self.picked
        self.renderer.draw_rect(screen, rect, (60, 50, 30) if sel else (36, 36, 42))
        self.renderer.draw_rect(screen, rect, (230, 190, 100) if sel else
                                ((200, 180, 90) if iid in self.state.favourites else (70, 70, 80)), fill=False)
        if not it:
            return
        w, h = footprint(it["sprite"], it["height"])
        scale = min((rect.width - 6) / w, (rect.height - 6) / h)
        spr = get_landmark_sprite(it["sprite"], max(1, int(w * scale)), max(1, int(h * scale)))
        if spr is not None:
            screen.blit(spr, (rect.centerx - spr.get_width() // 2, rect.centery - spr.get_height() // 2))
        n = self._count(iid)
        if n and not small:
            self.renderer.draw_text(screen, str(n), (rect.right - 16, rect.y + 2), color=(240, 220, 150), size="small")
