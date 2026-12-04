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
"""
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
        if getattr(self, "_opened_on", None) != here:
            self._opened_on = here
            self._focus = True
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
        title = (self.view.places.get(cid) or {}).get("title", cid.replace("_", " ").title())
        r.draw_text(screen, title, (x, y), color=GOLD)
        y += 30
        known = sum(1 for _n, _xy, st in self.pins if st == "known")
        same = [nid for nid in travel.nodes() if nid != here and travel.can_fly_between(here, nid)]
        missing = sum(1 for nid in same if nid not in travel.known_nodes)
        r.draw_text(screen, f"{known} flight point{'s' if known != 1 else ''} you can fly to.", (x, y),
                    size="small", color=DIM)
        y += 22
        if missing:
            r.draw_text(screen, f"{missing} more still to find.", (x, y), size="small", color=DIM)
            y += 22
        y += 14
        pygame.draw.line(screen, (70, 64, 50), (x, y), (self.card.right - 16, y))
        y += 16
        if self.hover is None or self.hover[2] == "here":
            lines = ["Point at a gold pin to see the flight.", "Click it to fly.",
                     "Scroll to zoom, drag to look around."]
            if self.hover is not None:
                lines = [f"You're at {travel.nodes()[here]['name']}."] + lines
            for line in lines:
                r.draw_text(screen, line, (x, y), size="small", color=DIM)
                y += 22
            return
        if self.hover[2] == "unknown":
            r.draw_text(screen, "A flight point you haven't found.", (x, y), size="small", color=DIM)
            y += 22
            r.draw_text(screen, "Speak to its flight master first.", (x, y), size="small", color=DIM)
            return
        node = travel.nodes()[self.hover[0]]
        cost = travel.flight_cost(here, self.hover[0]) if here else 0
        hours = travel.flight_hours(here, self.hover[0]) if here else 0
        r.draw_text(screen, node["name"], (x, y), color=INK)
        y += 28
        r.draw_text(screen, node["zone"], (x, y), size="small", color=DIM)
        y += 30
        r.draw_text(screen, f"{hours_text(hours)} in the air", (x, y), size="small", color=INK)
        y += 26
        ok = copper >= cost
        r.draw_text(screen, format_copper(cost), (x, y), color=GOLD if ok else RED)
        y += 32
        r.draw_text(screen, "Click to fly." if ok else "Not enough gold.", (x, y), size="small",
                    color=GREEN if ok else RED)
