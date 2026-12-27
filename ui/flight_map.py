"""The flight master's map: every flight point on this continent as a pin on the world map.

Kyle, 3 Dec 2026: "also need a better flight path style rather than scrolling". The list it replaces ran off the
bottom of the screen once a continent had more than eight or nine points. Now the continent's world map fills the
screen with a pin on each flight point you know, a line from here to the one under the mouse, and a card saying what
the flight costs and how long it takes. Click a pin to fly.

What it shows, and what it keeps back:
  known points          gold pins with their names
  points still to find  a faint pin only where you've already walked the zone, never a name, and a count on the card
  here                  a pulsing pin
  fog                   the world map's own: zones you haven't stood in stay covered

The sea's currents (tools/build_sea_currents.py) have no world map to sit on, so a current-keeper shows a depth chart
instead: the sea's four depths as bands from the sunlit top to the dark, and the great current running down through
them with a pin at each town. Same pins, same card, same click.
"""
import math
import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT
from ui.world_map_view import WorldMapView, GOLD, INK, DIM

CARD_W = 300
GREEN = (120, 220, 140)
RED = (230, 130, 130)


class _View(WorldMapView):
    """The world map, drawn into the flight screen's own box, with no continent tabs and no zone tooltips."""

    def __init__(self, renderer, area):
        super().__init__(renderer)
        self._box = area

    def _area(self):
        return self._box

    def _draw_tabs(self, screen, cid):
        self.tabs = {}

    def _draw_hover(self, screen, rects, icons, visited):
        return

    def _label(self, screen, name, r, under):
        return                       # the pins carry the names here


class FlightMap:
    def __init__(self, renderer):
        self.renderer = renderer
        self.area = pygame.Rect(30, 122, SCREEN_WIDTH - 60 - CARD_W - 16, SCREEN_HEIGHT - 122 - 86)
        self.card = pygame.Rect(self.area.right + 16, self.area.y, CARD_W, self.area.h)
        self.view = _View(renderer, self.area)
        self.pins = []           # [(node_id, (x, y), state)] state: here / known / unknown
        self.hover = None
        self._flown = {}
        self._drag_from = None
        self._dragged = False

    # ------------------------------------------------------------------ where each point sits
    def _display_names(self, cid):
        from world.zone_keys import zone_key
        c = self.view.places.get(cid) or {}
        names = list(c.get("zones") or {}) + list(c.get("below") or {})
        names += [n for n, o in self.view.opens_off.items() if o.get("continent") == cid]
        return {zone_key(n): n for n in names}

    @staticmethod
    def _door_to(display, rects):
        """(continent, zone, x, y) of the door into a town that has a map of its own but isn't on the world map."""
        try:
            from world.portal_manager import PortalManager
            links = getattr(FlightMap, "_links", None)
            if links is None:
                links = FlightMap._links = PortalManager()._links
        except Exception:                                  # noqa: BLE001
            return None
        for zone, doors in links.items():
            if zone not in rects:
                continue
            for (x, y), dest in doors.items():
                if dest[0] == display:
                    return (None, zone, x, y)
        return None

    def _below_flown(self, travel, cid):
        """The underground places on this continent with a flight point in them."""
        key = (cid, len(travel.nodes()))
        if self._flown.get("key") != key:
            from world.travel_manager import find_flight_master
            names, below, got = self._display_names(cid), (self.view.places.get(cid) or {}).get("below") or {}, set()
            for node in travel.nodes().values():
                master = find_flight_master(node)
                display = names.get(getattr(master, "zone", "")) or node.get("zone")
                spot = self.view.where_is(display, 0, 0) if display else None
                if spot and spot[1] in below:
                    got.add(spot[1])
            self._flown = {"key": key, "got": got}
        return self._flown["got"]

    def _pins(self, travel, here, cid):
        from world.travel_manager import find_flight_master
        rects = {name: (r, b) for name, r, b, _u in self.view._zone_rects(cid)}
        names = self._display_names(cid)
        visited = self.view.visited()
        out = []
        for node_id, node in travel.nodes().items():
            if node_id != here and not travel.can_fly_between(here, node_id):
                continue
            master = find_flight_master(node)
            if master is None:
                continue
            display = names.get(getattr(master, "zone", "")) or node.get("zone")
            spot = self.view.where_is(display, getattr(master, "x", None), getattr(master, "y", None))
            if not spot:
                spot = self._door_to(display, rects)      # a town map of its own (Razor Hill): its door on the map
            if not spot or (spot[0] is not None and spot[0] != cid) or spot[1] not in rects:
                continue
            r, b = rects[spot[1]]
            tx = spot[2] if spot[2] is not None else b["w"] // 2
            ty = spot[3] if spot[3] is not None else b["h"] // 2
            px, py = r.x + int(tx / b["w"] * r.w), r.y + int(ty / b["h"] * r.h)
            if node_id == here:
                state = "here"
            elif node_id in travel.known_nodes:
                state = "known"
            elif spot[1] in visited:
                state = "unknown"
            else:
                continue            # an undiscovered point in a zone you haven't walked stays under the fog
            out.append((node_id, (px, py), state))
        return out

    # ------------------------------------------------------------------ input
    def handle_event(self, event, travel, here):
        """The node id to fly to, or None."""
        cid = travel.continent_of(here) or "kalimdor"
        self.view.continent = cid
        if cid == "sea":
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1 and self.area.collidepoint(event.pos):
                pin = self._pin_at(event.pos)
                if pin and pin[2] == "known":
                    return pin[0]
            return None
        if event.type == pygame.MOUSEWHEEL and self.area.collidepoint(pygame.mouse.get_pos()):
            self.view.zoom_at(1 if event.y > 0 else -1, pygame.mouse.get_pos())
            return None
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.area.collidepoint(event.pos):
            self._drag_from, self._dragged = event.pos, False
            return None
        if event.type == pygame.MOUSEMOTION and self._drag_from is not None:
            dx, dy = event.pos[0] - self._drag_from[0], event.pos[1] - self._drag_from[1]
            if self._dragged or abs(dx) + abs(dy) > 6:
                self._dragged = True
                self.view.drag((dx, dy))
                self._drag_from = event.pos
            return None
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1 and self._drag_from is not None:
            dragged = self._dragged
            self._drag_from, self._dragged = None, False
            if dragged:
                return None
            pin = self._pin_at(event.pos)
            if pin and pin[2] == "known":
                return pin[0]
        return None

    def _pin_at(self, pos):
        best, best_d = None, 13 ** 2
        for pin in self.pins:
            d = (pin[1][0] - pos[0]) ** 2 + (pin[1][1] - pos[1]) ** 2
            if d <= best_d:
                best, best_d = pin, d
        return best

    # ------------------------------------------------------------------ drawing
    def render(self, screen, travel, here, copper, hours_text, format_copper):
        cid = travel.continent_of(here) or "kalimdor"
        self.view.continent = cid
        if cid == "sea":
            return self._render_sea(screen, travel, here, copper, hours_text, format_copper)
        if getattr(self, "_opened_on", None) != here:
            self._opened_on = here
            self._focus = True
        self.view.only_below = self._below_flown(travel, cid)
        self.view.render(screen, None)
        self.pins = self._pins(travel, here, cid)
        mouse = pygame.mouse.get_pos()
        self.hover = self._pin_at(mouse) if self.area.collidepoint(mouse) and self._drag_from is None else None

        here_xy = next((xy for nid, xy, st in self.pins if st == "here"), None)
        if getattr(self, "_focus", False):
            # open a step zoomed in, centred on where you stand, so the nearby points aren't a heap of labels
            self._focus = False
            if here_xy and self.view.zoom.get(cid, 0) == 0:
                self.view.zoom_at(1, here_xy)
                c = self.area.center
                hx, hy = next((xy for nid, xy, st in self._pins(travel, here, cid) if st == "here"), c)
                self.view.drag((c[0] - hx, c[1] - hy))
                return self.render(screen, travel, here, copper, hours_text, format_copper)
        screen.set_clip(self.area)
        if here_xy and self.hover and self.hover[2] == "known":
            self._route(screen, here_xy, self.hover[1])
        font = self.renderer.font_small
        labels = []
        for nid, (x, y), state in self.pins:
            if state == "unknown":
                pygame.draw.circle(screen, (20, 20, 26), (x, y), 6)
                pygame.draw.circle(screen, (120, 120, 135), (x, y), 6, 1)
                t = font.render("?", True, (150, 150, 165))
                screen.blit(t, t.get_rect(center=(x, y)))
                continue
            on = self.hover is not None and self.hover[0] == nid
            if state == "here":
                pulse = 9 + (pygame.time.get_ticks() // 220) % 4
                pygame.draw.circle(screen, (255, 255, 255), (x, y), pulse, 2)
                pygame.draw.circle(screen, (255, 90, 60), (x, y), 6)
            else:
                pygame.draw.circle(screen, (30, 22, 10), (x, y), 9 if on else 7)
                pygame.draw.circle(screen, GOLD, (x, y), 7 if on else 5)
            labels.append((travel.nodes()[nid]["name"], x, y, on or state == "here"))
        placed = [pygame.Rect(x - 7, y - 7, 14, 14) for _n, (x, y), _s in self.pins]
        taken = []
        for name, x, y, strong in sorted(labels, key=lambda l: not l[3]):     # here and the hovered pin first
            t = font.render(name, True, INK if strong else (225, 215, 190))
            box = t.get_rect(midtop=(x, y + 9))
            if not strong and any(box.colliderect(o) for o in taken):
                continue                     # crowded: the name waits for the mouse or a closer zoom
            taken.append(box)
            sh = font.render(name, True, (0, 0, 0))
            screen.blit(sh, (box.x + 1, box.y + 1))
            screen.blit(t, box.topleft)
        screen.set_clip(None)
        pygame.draw.rect(screen, (90, 80, 60), self.area, 1)
        self._card(screen, travel, here, copper, hours_text, format_copper)

    # ------------------------------------------------------------------ the sea's depth chart
    #: (name, top colour, bottom colour) from the surface down: the four depths of claude/underwater_zone_brief.md
    SEA_BANDS = (("The Shallows", (64, 170, 196), (40, 128, 160)),
                 ("The Kelp", (34, 110, 112), (22, 78, 90)),
                 ("The Coral", (30, 58, 118), (22, 36, 88)),
                 ("The Abyss", (16, 20, 52), (4, 6, 18)))

    def _sea_xy(self, depth, deepest):
        a = self.area
        t = depth / float(deepest or 1)
        y = a.y + 46 + int(t * (a.h - 92))
        x = a.centerx + int(math.sin(t * math.pi * 2.2) * a.w * 0.16)
        return x, y

    def _sea_pins(self, travel, here):
        from world.travel_manager import find_flight_master
        visited = self.view.visited()
        sea = {nid: n for nid, n in travel.nodes().items() if n.get("continent") == "sea"}
        deepest = max((n["pos"][1] for n in sea.values()), default=1)
        out = []
        for nid, node in sorted(sea.items(), key=lambda kv: kv[1]["pos"][1]):
            master = find_flight_master(node)
            if master is None:
                continue
            if nid == here:
                state = "here"
            elif nid in travel.known_nodes:
                state = "known"
            elif node["zone"] in visited:
                state = "unknown"
            else:
                continue
            out.append((nid, self._sea_xy(node["pos"][1], deepest), state))
        return out, deepest

    _SEA_ART = {}

    def _sea_band_art(self, i, name, w, h):
        """Kyle's SC1 (assets/ui/sea_chart/band_<tier>.png, 11 Dec 2026): a painted strip per depth, cropped to
        cover the band. None until it's there, and the band keeps its gradient."""
        key = (i, w, h)
        if key not in self._SEA_ART:
            from pathlib import Path
            slug = name.split()[-1].lower()
            path = Path(__file__).resolve().parent.parent / "assets" / "ui" / "sea_chart" / f"band_{slug}.png"
            surf = None
            if path.exists():
                try:
                    img = pygame.image.load(str(path)).convert()
                    scale = max(w / img.get_width(), h / img.get_height())
                    img = pygame.transform.smoothscale(img, (int(img.get_width() * scale) + 1,
                                                             int(img.get_height() * scale) + 1))
                    surf = pygame.Surface((w, h))
                    surf.blit(img, (-(img.get_width() - w) // 2, -(img.get_height() - h) // 2))
                except (pygame.error, OSError):
                    surf = None
            self._SEA_ART[key] = surf
        return self._SEA_ART[key]

    def _render_sea(self, screen, travel, here, copper, hours_text, format_copper):
        a = self.area
        bands = len(self.SEA_BANDS)
        for i, (name, top, bottom) in enumerate(self.SEA_BANDS):
            y0, y1 = a.y + a.h * i // bands, a.y + a.h * (i + 1) // bands
            art = self._sea_band_art(i, name, a.w, y1 - y0)
            if art is not None:
                screen.blit(art, (a.x, y0))
            else:
                for y in range(y0, y1):
                    t = (y - y0) / max(1, y1 - y0 - 1)
                    c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
                    pygame.draw.line(screen, c, (a.x, y), (a.right - 1, y))
            self.renderer.draw_text(screen, name, (a.x + 15, y0 + 11), size="small", color=(8, 16, 24))
            self.renderer.draw_text(screen, name, (a.x + 14, y0 + 10), size="small", color=(225, 240, 245))
        # a few slow motes, rising, so the chart reads as water
        tick = pygame.time.get_ticks() / 1000.0
        for k in range(40):
            mx = a.x + (k * 97) % a.w
            my = a.bottom - int((tick * (6 + k % 5) + k * 53) % a.h)
            pygame.draw.circle(screen, (180, 225, 240) if my < a.centery else (120, 140, 220), (mx, my), 1)
        self.pins, deepest = self._sea_pins(travel, here)
        # the great current: a ribbon of dashes flowing downward through every depth
        steps = 90
        pts = [self._sea_xy(deepest * i / steps, deepest) for i in range(steps + 1)]
        phase = int(tick * 6) % 4
        for i in range(steps):
            if (i + phase) % 4 < 2:
                pygame.draw.line(screen, (200, 240, 250), pts[i], pts[i + 1], 3)
        mouse = pygame.mouse.get_pos()
        self.hover = self._pin_at(mouse) if a.collidepoint(mouse) else None
        font = self.renderer.font_small
        for nid, (x, y), state in self.pins:
            if state == "unknown":
                pygame.draw.circle(screen, (20, 20, 26), (x, y), 7)
                pygame.draw.circle(screen, (150, 160, 175), (x, y), 7, 1)
                t = font.render("?", True, (170, 175, 190))
                screen.blit(t, t.get_rect(center=(x, y)))
                continue
            on = self.hover is not None and self.hover[0] == nid
            if state == "here":
                pulse = 10 + (pygame.time.get_ticks() // 220) % 4
                pygame.draw.circle(screen, (255, 255, 255), (x, y), pulse, 2)
                pygame.draw.circle(screen, (255, 90, 60), (x, y), 7)
            else:
                pygame.draw.circle(screen, (10, 20, 30), (x, y), 10 if on else 8)
                pygame.draw.circle(screen, GOLD, (x, y), 8 if on else 6)
            name = travel.nodes()[nid]["name"]
            t = font.render(name, True, INK)
            box = t.get_rect(midleft=(x + 16, y))
            screen.blit(font.render(name, True, (0, 0, 0)), (box.x + 1, box.y + 1))
            screen.blit(t, box.topleft)
        pygame.draw.rect(screen, (90, 80, 60), a, 1)
        self._card(screen, travel, here, copper, hours_text, format_copper)

    @staticmethod
    def _route(screen, a, b):
        """A dotted line from here to the pin under the mouse."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = max(1, int((dx * dx + dy * dy) ** 0.5 // 9))
        for i in range(n + 1):
            pygame.draw.circle(screen, (250, 235, 190), (a[0] + dx * i // n, a[1] + dy * i // n), 2)

    def _card(self, screen, travel, here, copper, hours_text, format_copper):
        surf = pygame.Surface(self.card.size, pygame.SRCALPHA)
        pygame.draw.rect(surf, (16, 16, 24, 225), surf.get_rect(), border_radius=10)
        pygame.draw.rect(surf, (90, 80, 60, 255), surf.get_rect(), width=1, border_radius=10)
        screen.blit(surf, self.card.topleft)
        x, y = self.card.x + 16, self.card.y + 14
        r = self.renderer
        cid = travel.continent_of(here) or "kalimdor"
        sea = cid == "sea"
        title = "The Currents" if sea else (self.view.places.get(cid) or {}).get("title", cid.replace("_", " ").title())
        r.draw_text(screen, title, (x, y), color=GOLD)
        y += 30
        known = sum(1 for _n, _xy, st in self.pins if st == "known")
        same = [nid for nid in travel.nodes() if nid != here and travel.can_fly_between(here, nid)]
        missing = sum(1 for nid in same if nid not in travel.known_nodes)
        what = "current" if sea else "flight point"
        r.draw_text(screen, f"{known} {what}{'s' if known != 1 else ''} you can {'ride' if sea else 'fly'} to.", (x, y),
                    size="small", color=DIM)
        y += 22
        if missing:
            r.draw_text(screen, f"{missing} more still to find.", (x, y), size="small", color=DIM)
            y += 22
        y += 14
        pygame.draw.line(screen, (70, 64, 50), (x, y), (self.card.right - 16, y))
        y += 16
        if self.hover is None or self.hover[2] == "here":
            lines = (["Point at a gold pin to see the ride.", "Click it to ride the current."] if sea else
                     ["Point at a gold pin to see the flight.", "Click it to fly.",
                      "Scroll to zoom, drag to look around."])
            if self.hover is not None:
                lines = [f"You're at {travel.nodes()[here]['name']}."] + lines
            for line in lines:
                r.draw_text(screen, line, (x, y), size="small", color=DIM)
                y += 22
            return
        if self.hover[2] == "unknown":
            r.draw_text(screen, f"A {'current' if sea else 'flight point'} you haven't found.", (x, y), size="small",
                        color=DIM)
            y += 22
            r.draw_text(screen, f"Speak to its {'current-keeper' if sea else 'flight master'} first.", (x, y),
                        size="small", color=DIM)
            return
        node = travel.nodes()[self.hover[0]]
        cost = travel.flight_cost(here, self.hover[0]) if here else 0
        hours = travel.flight_hours(here, self.hover[0]) if here else 0
        r.draw_text(screen, node["name"], (x, y), color=INK)
        y += 28
        r.draw_text(screen, node["zone"], (x, y), size="small", color=DIM)
        y += 30
        r.draw_text(screen, f"{hours_text(hours)} {'in the current' if sea else 'in the air'}", (x, y), size="small",
                    color=INK)
        y += 26
        ok = copper >= cost
        r.draw_text(screen, format_copper(cost), (x, y), color=GOLD if ok else RED)
        y += 32
        r.draw_text(screen, ("Click to ride." if sea else "Click to fly.") if ok else "Not enough gold.", (x, y),
                    size="small",
                    color=GREEN if ok else RED)
