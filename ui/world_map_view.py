"""The world maps: one per continent (Kalimdor, the Eastern Kingdoms, Caelora), shown inside the map screen.

Kyle, 2 Dec 2026: "Fog on unvisited. It's a map to look at so we can see level, name of fogged zone....like it wow you
click on something you see name and level, but not the map itself until you're there. ... Each continent will have a
seperate world map you can use". And: "I'll get art so we don't use blocks."

  where things are   data/world/world_maps.json (the placements Kyle signed off) and data/world/world_map_baked.json
                     (tools/bake_world_maps.py: sizes, levels, every town, dungeon, cave and crossing, and the zone
                     map thumbnails). Nothing here builds a zone, so the map opens at once.
  the picture        assets/ui/world_map/<continent>.png when Kyle's painting lands, laid over the whole continent
                     canvas; until then every explored zone shows its own map in its place
  fog                a zone you haven't stood in (TravelManager.visited_zones) is covered. Pointing at it still says
                     its name and levels, the way WoW's map does. Its towns and doors stay hidden under the fog.
  hidden places      never in either data file, so never here
"""
import json
from pathlib import Path

import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "assets/ui/world_map"
ORDER = ("kalimdor", "eastern_kingdoms", "caelora", "caverns")

GOLD = (236, 200, 110)
INK = (240, 232, 210)
DIM = (160, 160, 175)
WAY_COLOURS = {"town": (240, 200, 80), "dungeon": (210, 70, 60), "cave": (175, 170, 160), "crossing": (120, 190, 255)}
WAY_WORDS = {"town": "Town", "dungeon": "Dungeon", "cave": "Cave", "crossing": "Crossing"}


def _load(name):
    try:
        return json.loads((ROOT / "data/world" / name).read_text(encoding="utf-8"))
    except Exception:
        return {}


class WorldMapView:
    def __init__(self, renderer):
        self.renderer = renderer
        self.places = _load("world_maps.json").get("continents", {})
        baked = _load("world_map_baked.json")
        self.baked = baked.get("continents", {})
        self.opens_off = baked.get("opens_off", {})
        self.continent = None
        self.tabs = {}
        self._thumbs = {}
        self._art = {}
        self._land = {}
        self._hover = None
        self.zoom = {}
        self.pan = {}

    # ------------------------------------------------------------------ data
    @staticmethod
    def visited():
        try:
            from world.travel_manager import get_travel_manager
            return getattr(get_travel_manager(), "visited_zones", set()) or set()
        except Exception:
            return set()

    def where_is(self, zone_name, tx=None, ty=None):
        """(continent, zone it shows on, tile x, tile y) for the player, or None."""
        for cid in ORDER:
            c = self.places.get(cid) or {}
            if zone_name in (c.get("zones") or {}) or zone_name in (c.get("below") or {}):
                return cid, zone_name, tx, ty
        o = self.opens_off.get(zone_name)
        if o:
            return o["continent"], o["zone"], o["x"], o["y"]
        return None

    def open_on(self, zone_name):
        here = self.where_is(zone_name)
        self.continent = here[0] if here else (self.continent or ORDER[0])

    # ------------------------------------------------------------------ layout
    def _area(self):
        return pygame.Rect(20, 96, SCREEN_WIDTH - 40, SCREEN_HEIGHT - 116)

    #: mouse wheel zooms (a tall continent on a wide screen is small at 1x), dragging pans
    ZOOMS = (1.0, 1.5, 2.25, 3.0)

    def _canvas(self, cid):
        W, H = self.places[cid]["size"]
        area = self._area()
        z = self.ZOOMS[self.zoom.get(cid, 0)]
        s = min(area.w / W, area.h / H) * z
        w, h = int(W * s), int(H * s)
        ox, oy = self.pan.get(cid, (0, 0))
        x = area.x + (area.w - w) // 2 + ox
        y = area.y + (area.h - h) // 2 + oy
        return pygame.Rect(x, y, w, h), s

    def _clamp_pan(self, cid):
        area = self._area()
        canvas, _s = self._canvas(cid)
        ox, oy = self.pan.get(cid, (0, 0))
        mx = max(0, (canvas.w - area.w) // 2 + 40)
        my = max(0, (canvas.h - area.h) // 2 + 40)
        self.pan[cid] = (max(-mx, min(mx, ox)), max(-my, min(my, oy)))

    def zoom_at(self, step, pos):
        cid = self.continent
        i = self.zoom.get(cid, 0)
        j = max(0, min(len(self.ZOOMS) - 1, i + step))
        if j == i:
            return
        before, s0 = self._canvas(cid)
        fx = (pos[0] - before.x) / max(1, before.w)
        fy = (pos[1] - before.y) / max(1, before.h)
        self.zoom[cid] = j
        after, _s = self._canvas(cid)
        ox, oy = self.pan.get(cid, (0, 0))
        # keep the point under the mouse where it was
        self.pan[cid] = (ox + int(pos[0] - (after.x + fx * after.w)), oy + int(pos[1] - (after.y + fy * after.h)))
        if j == 0:
            self.pan[cid] = (0, 0)
        self._clamp_pan(cid)

    def drag(self, rel):
        cid = self.continent
        ox, oy = self.pan.get(cid, (0, 0))
        self.pan[cid] = (ox + rel[0], oy + rel[1])
        self._clamp_pan(cid)

    def _zone_rects(self, cid):
        canvas, s = self._canvas(cid)
        c = self.places[cid]
        baked = (self.baked.get(cid) or {}).get("zones", {})
        out = []
        for name, (x, y) in (c.get("zones") or {}).items():
            b = baked.get(name)
            if b:
                out.append((name, pygame.Rect(canvas.x + int(x * s), canvas.y + int(y * s),
                                              max(3, int(b["w"] * s)), max(3, int(b["h"] * s))), b, None))
        for name, info in (c.get("planned") or {}).items():       # not built yet: always fogged
            (x, y), (w, h) = info["at"], info["size"]
            out.append((name, pygame.Rect(canvas.x + int(x * s), canvas.y + int(y * s), max(3, int(w * s)),
                                          max(3, int(h * s))), {"w": w, "h": h, "levels": info.get("levels", [60, 60]),
                                                                "ways": []}, None))
        for name, info in (c.get("below") or {}).items():
            b = baked.get(name)
            if b:
                x, y = info["at"]
                out.append((name, pygame.Rect(canvas.x + int(x * s), canvas.y + int(y * s),
                                              max(3, int(b["w"] * s)), max(3, int(b["h"] * s))), b, info["under"]))
        return out

    # ------------------------------------------------------------------ pictures
    def _art_for(self, cid):
        if cid not in self._art:
            p = next((q for q in (ART / f"{cid}{e}" for e in (".webp", ".jpg", ".png")) if q.exists()), ART / f"{cid}.png")
            try:
                self._art[cid] = pygame.image.load(str(p)).convert() if p.exists() else None
            except Exception:
                self._art[cid] = None
        return self._art[cid]

    def _thumb(self, file):
        if file not in self._thumbs:
            try:
                from ui.zone_map_art import small                # the zone itself, painted small
                self._thumbs[file] = small(Path(file).stem)
            except Exception:
                self._thumbs[file] = None
        return self._thumbs[file]

    def _land_for(self, cid, rects, canvas):
        """Without the painting: a soft coast round the zones, sea or cloud beyond it."""
        key = (cid, canvas.size)
        if key not in self._land:
            small = pygame.Surface((max(1, canvas.w // 6), max(1, canvas.h // 6)), pygame.SRCALPHA)
            for _n, r, _b, under in rects:
                if under:
                    continue
                rr = r.move(-canvas.x, -canvas.y)
                pygame.draw.rect(small, (255, 255, 255, 255),
                                 pygame.Rect(rr.x // 6 - 3, rr.y // 6 - 3, rr.w // 6 + 6, rr.h // 6 + 6),
                                 border_radius=5)
            soft = pygame.transform.smoothscale(pygame.transform.smoothscale(small, (max(1, small.get_width() // 3),
                                                                                       max(1, small.get_height() // 3))),
                                                canvas.size)
            land = pygame.Surface(canvas.size, pygame.SRCALPHA)
            colour = {"caelora": (226, 232, 240), "caverns": (120, 92, 48)}.get(cid, (74, 66, 50))
            land.fill(colour + (0,))
            alpha = pygame.surfarray.pixels_alpha(land)
            alpha[:] = pygame.surfarray.pixels_alpha(soft)
            del alpha
            self._land[key] = land
        return self._land[key]

    # ------------------------------------------------------------------ drawing
    def render(self, screen, zm):
        if not self.places:
            self.renderer.draw_text(screen, "No world maps yet.", (40, 120), color=DIM)
            return
        cid = self.continent or ORDER[0]
        self._draw_tabs(screen, cid)
        canvas, s = self._canvas(cid)
        rects = self._zone_rects(cid)
        visited = self.visited()
        art = self._art_for(cid)

        sea = {"caelora": (96, 128, 168), "caverns": (26, 20, 34)}.get(cid, (24, 40, 62))
        area = self._area()
        screen.set_clip(area)
        pygame.draw.rect(screen, sea, area)
        pygame.draw.rect(screen, sea, canvas)
        if art is not None:
            screen.blit(pygame.transform.smoothscale(art, canvas.size), canvas.topleft)
        else:
            screen.blit(self._land_for(cid, rects, canvas), canvas.topleft)

        fog = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        for name, r, b, under in rects:
            seen = name in visited
            if seen and (art is None or under):             # the painting's the land. What's under it still goes over the top, in a frame
                t = self._thumb(b.get("thumb", ""))
                if t is not None:
                    screen.blit(pygame.transform.smoothscale(t, r.size), r.topleft)
                pygame.draw.rect(screen, (40, 34, 26), r, 1)
            if under and not seen:
                pygame.draw.rect(screen, (40, 36, 52), r)
            if not seen:
                pygame.draw.rect(fog, (14, 16, 24, 215), r)
                fog.set_clip(r)                         # a hatch, so fog reads as fog and not as dark ground
                for k in range(-r.h, r.w, 9):
                    pygame.draw.line(fog, (60, 64, 80, 120), (r.x + k, r.y), (r.x + k + r.h, r.bottom), 1)
                fog.set_clip(None)
            if under:
                pygame.draw.rect(screen, (200, 180, 230), r, 1)
        screen.blit(fog, (0, 0))
        self._draw_threads(screen, rects, visited)

        icons = []
        for name, r, b, under in rects:
            if name not in visited:
                continue
            for w in b.get("ways", []):
                px = r.x + int(w["x"] / b["w"] * r.w)
                py = r.y + int(w["y"] / b["h"] * r.h)
                col = WAY_COLOURS.get(w["kind"], DIM)
                rad = 5 if w["kind"] in ("town", "crossing") else 3
                pygame.draw.circle(screen, col, (px, py), rad)
                pygame.draw.circle(screen, (20, 16, 10), (px, py), rad, 1)
                icons.append((pygame.Rect(px - 6, py - 6, 12, 12), w))
        # names never print over each other: the biggest zones speak first, one that hasn't room moves up or down a line, and
        # one that still hasn't waits until you zoom in or point at it
        self._named = []
        for name, r, b, under in sorted(rects, key=lambda q: -q[1].w * q[1].h):
            if name in visited:
                self._label(screen, name, r, under)
        if self.zoom.get(cid, 0) >= 2:                # zoomed in, every town says its name, once, wherever there's room for it (Kyle, 25 Dec 2026: "why do we have some towns and miss others")
            said, font = set(), self.renderer.font_small
            for box, w in icons:
                if w["kind"] not in ("town", "crossing") or w["to"] in said:
                    continue
                wide = font.size(w["to"])[0]
                for dy in (8, -24, 22, -38):
                    at = pygame.Rect(box.centerx - wide // 2 - 2, box.centery + dy, wide + 4, 16)
                    if at.collidelist(self._named) < 0:
                        self._named.append(at)
                        said.add(w["to"])
                        for ox, oy in ((1, 1), (-1, 0), (1, 0), (0, -1)):
                            screen.blit(font.render(w["to"], True, (12, 10, 8)), (at.x + 2 + ox, at.y + oy))
                        screen.blit(font.render(w["to"], True, WAY_COLOURS["town"]), (at.x + 2, at.y))
                        break

        self._draw_player(screen, zm, cid, rects)
        try:
            from ui import coop_maps                  # friends and pings (co-op)
            coop_maps.draw_world(screen, self.renderer, self, cid, rects)
        except Exception as exc:                      # noqa: BLE001 - co-op never takes the map down
            print(f"co-op world map: {exc}")
        screen.set_clip(None)
        pygame.draw.rect(screen, (90, 80, 60), area, 1)
        if area.collidepoint(pygame.mouse.get_pos()):
            self._draw_hover(screen, rects, icons, visited)

    def _known(self, cid):
        """Nobody's told that the Caverns are there until they've been down."""
        return cid != "caverns" or bool(self.visited() & set(self.places[cid].get("zones") or {}))

    def _draw_tabs(self, screen, cid):
        self.tabs = {}
        x = 30
        for c in ORDER:
            if c not in self.places:
                continue
            if not self._known(c):
                continue
            title = self.places[c].get("title", c)
            w = self.renderer.font_normal.size(title)[0] + 28
            r = pygame.Rect(x, 52, w, 32)
            on = c == cid
            pygame.draw.rect(screen, (70, 58, 34) if on else (30, 30, 40), r)
            pygame.draw.rect(screen, GOLD if on else (90, 90, 110), r, 2 if on else 1)
            t = self.renderer.font_normal.render(title, True, INK if on else DIM)
            screen.blit(t, t.get_rect(center=r.center))
            self.tabs[c] = r
            x += w + 8

    def _draw_threads(self, screen, rects, visited):
        """A place that's under the ground, or down a well, is drawn beside the land with a dotted line to the door that goes to it (Kyle, 25 Dec 2026: "Shouldn't we have the zones where they are?")."""
        try:
            from world.homebrew_zones import ZONES
        except Exception:                             # noqa: BLE001
            return
        at = {n: (r, b, under) for n, r, b, under in rects if n in visited}
        for z in ZONES.values():
            for row in z.get("doors", ()):
                a, b = at.get(row[0]), at.get(row[5])
                if not a or not b or not (a[2] or b[2]):
                    continue
                (x0, y0), (x1, y1) = [(r.x + t[0] / w["w"] * r.w, r.y + t[1] / w["h"] * r.h) for (r, w, _u), t in ((a, row[1]), (b, row[6]))]
                n = max(2, int(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 / 7))
                for i in range(n + 1):
                    pygame.draw.circle(screen, GOLD, (int(x0 + (x1 - x0) * i / n), int(y0 + (y1 - y0) * i / n)), 1)

    def _label(self, screen, name, r, under):
        font = self.renderer.font_small
        lines = [name] + ([f"Below {under}"] if under else [])
        wide = max(font.size(ln)[0] for ln in lines)
        box = pygame.Rect(0, 0, wide + 4, 16 * len(lines))
        for shift in (0, -14, 14, -26, 26):
            box.center = (r.centerx, r.centery + shift)
            if box.collidelist(self._named) < 0:
                break
        else:
            return
        self._named.append(box.copy())
        y = box.y
        for line in lines:
            t = font.render(line, True, INK)
            sh = font.render(line, True, (12, 10, 8))
            x = r.centerx - t.get_width() // 2
            for ox, oy in ((1, 1), (-1, 0), (1, 0), (0, -1), (0, 1)):
                screen.blit(sh, (x + ox, y + oy))
            screen.blit(t, (x, y))
            y += 16

    def _draw_player(self, screen, zm, cid, rects):
        cur = getattr(zm, "current_zone", None) if zm else None
        if cur is None:
            return
        tx, ty = getattr(zm, "player_x", None), getattr(zm, "player_y", None)
        here = self.where_is(cur.name, tx, ty)
        if not here or here[0] != cid:
            return
        _c, zone, x, y = here
        for name, r, b, _u in rects:
            if name == zone:
                if x is None or y is None:
                    x, y = b["w"] // 2, b["h"] // 2
                px = r.x + int(x / b["w"] * r.w)
                py = r.y + int(y / b["h"] * r.h)
                pulse = 6 + (pygame.time.get_ticks() // 250) % 3
                pygame.draw.circle(screen, (255, 255, 255), (px, py), pulse, 2)
                pygame.draw.circle(screen, (255, 80, 60), (px, py), 4)
                return

    def _draw_hover(self, screen, rects, icons, visited):
        pos = pygame.mouse.get_pos()
        lines = None
        for r, w in icons:
            if r.collidepoint(pos):
                lines = [(w["to"], WAY_COLOURS.get(w["kind"], INK)), (WAY_WORDS.get(w["kind"], ""), DIM)]
                break
        if lines is None:
            for name, r, b, under in reversed(rects):
                if r.collidepoint(pos):
                    lo, hi = b.get("levels", [1, 1])
                    lines = [(name, GOLD), (f"Level {lo}" if lo == hi else f"Levels {lo}-{hi}", INK)]
                    if under:
                        lines.append((f"Below {under}", (200, 180, 230)))
                    if name not in visited:
                        lines.append(("Not yet explored", DIM))
                    # THE SURVEYOR'S ATLAS (world/pathfinder.owns_atlas): how many secrets, never where
                    try:
                        from world.pathfinder import owns_atlas
                        if owns_atlas():
                            from world.secrets import get_secrets
                            from world.hidden_zones import is_hidden
                            from world.zone_classification import is_dungeon
                            if not (is_hidden(name) or is_dungeon(name)):
                                got, total = get_secrets().zone_progress(name)
                                if total:
                                    lines.append((f"Secrets {got}/{total}",
                                                  (230, 200, 120) if got < total else (150, 230, 120)))
                    except Exception:                    # noqa: BLE001 - a hover card never takes the map down
                        pass
                    break
        if lines:
            from ui.market_widgets import draw_tooltip
            draw_tooltip(self.renderer, screen, lines, pos, width=230)

    # ------------------------------------------------------------------ input
    def ping_at(self, pos):
        """Right-click: ping that spot for friends (coop/pings.py). A line to show, or None."""
        cid = self.continent or ORDER[0]
        if cid not in self.places or not self._area().collidepoint(pos):
            return None
        from coop.pings import get_pings
        from ui.coop_maps import world_tile_at
        hit = world_tile_at(self, cid, self._zone_rects(cid), pos)
        if hit is None:
            return None
        return get_pings().ping(*hit)

    def handle_click(self, pos):
        for c, r in self.tabs.items():
            if r.collidepoint(pos):
                self.continent = c
                return True
        return False

    def cycle(self, step=1):
        avail = [c for c in ORDER if c in self.places and self._known(c)]
        if not avail:
            return
        i = avail.index(self.continent) if self.continent in avail else 0
        self.continent = avail[(i + step) % len(avail)]
