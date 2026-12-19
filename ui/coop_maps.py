"""Friends and pings on the maps (coop/session.py, coop/pings.py).

Zone map (M): every friend in the zone as a blue disc with their name, and any ping as gold rings spreading out.
World map: friends as blue discs on their continent, and pings likewise. On the ground: a ping in your zone shows
where it is when it's on screen, and as a gold arrow at the edge of the map pointing the way when it isn't.
Right-click on either map sends a ping.
"""
import math

import pygame

from ui import frontier_kit as K

PING = (255, 214, 120)
BLUE = K.FRIEND


def _tag(screen, renderer, text, cx, top, colour, placed=None):
    """A name on a dark strip. placed: label rects already drawn, so a crowded spot stacks its names upward
    instead of printing them over each other."""
    font = renderer._get_font("small")
    w, h = font.size(text)
    rect = pygame.Rect(cx - (w + 10) // 2, top, w + 10, h + 2)
    if placed is not None:
        while any(rect.colliderect(o) for o in placed):
            rect.y -= h + 3
        placed.append(rect)
    back = pygame.Surface(rect.size, pygame.SRCALPHA)
    back.fill((8, 10, 20, 190))
    screen.blit(back, rect.topleft)
    renderer.draw_text(screen, text, (rect.x + 5, rect.y + 1), size="small", color=colour)


def friend_dot(screen, renderer, cx, cy, name, r=6, placed=None):
    pygame.draw.circle(screen, (10, 14, 26), (cx, cy), r + 2)
    pygame.draw.circle(screen, BLUE, (cx, cy), r)
    pygame.draw.circle(screen, (235, 245, 255), (cx, cy), r, 1)
    _tag(screen, renderer, name, cx, cy - r - 20, BLUE, placed)


def ping_rings(screen, renderer, cx, cy, age, name=None, big=False):
    """Gold rings spreading from (cx, cy), each on a dark keyline so it reads on any ground; age runs 0 to 1 over
    the ping's life. name: drawn under it (None: no label)."""
    size = 44 if big else 22
    surf = pygame.Surface((size * 2 + 12, size * 2 + 12), pygame.SRCALPHA)
    c = surf.get_width() // 2
    fade = 1 - age * 0.6
    for k in range(2):
        t = (age * 3 + k * 0.5) % 1.0
        rad = int(6 + t * size)
        alpha = max(0, int(255 * (1 - t) * fade))
        pygame.draw.circle(surf, (24, 14, 4, alpha * 3 // 4), (c, c), rad + 1, 6 if big else 5)
        pygame.draw.circle(surf, (*PING, alpha), (c, c), rad, 3)
    pygame.draw.circle(surf, (24, 14, 4, int(230 * fade)), (c, c), 7)
    pygame.draw.circle(surf, (*PING, int(255 * fade)), (c, c), 5)
    screen.blit(surf, (cx - c, cy - c))
    if name and age < 0.85:
        _tag(screen, renderer, name, cx, cy + 12, PING)


# ---------------------------------------------------------------------------- zone map
def draw_zone(screen, renderer, zone_name, to_screen):
    """to_screen(tx, ty) -> (x, y) on the zone map."""
    from coop.pings import get_pings
    from coop.session import get_session
    co = get_session()
    if not co.connected:
        return
    placed = []
    for p in sorted(co.peers_in(zone_name), key=lambda q: q.name.lower()):
        friend_dot(screen, renderer, *to_screen(p.x, p.y), p.name, placed=placed)
    for age, name, _z, x, y, mine in get_pings().current(zone_name):
        ping_rings(screen, renderer, *to_screen(x, y), age, "You" if mine else name, big=True)


# ---------------------------------------------------------------------------- world map
def _spot(view, cid, rects, zone, x, y):
    here = view.where_is(zone, x, y)
    if not here or here[0] != cid:
        return None
    _c, shown, tx, ty = here
    for name, r, b, _u in rects:
        if name == shown:
            if tx is None or ty is None:
                tx, ty = b["w"] // 2, b["h"] // 2
            return r.x + int(tx / b["w"] * r.w), r.y + int(ty / b["h"] * r.h)
    return None


def draw_world(screen, renderer, view, cid, rects):
    from coop.pings import get_pings
    from coop.session import get_session
    co = get_session()
    if not co.connected:
        return
    # a whole zone can be a few pixels here, so pings go unlabelled (the chat says who pinged) and friends'
    # names stack instead of overlapping
    for age, _name, zone, x, y, _mine in get_pings().current():
        at = _spot(view, cid, rects, zone, x, y)
        if at:
            ping_rings(screen, renderer, *at, age)
    placed = []
    for p in sorted(co.peers.values(), key=lambda q: q.name.lower()):
        if p.zone:
            at = _spot(view, cid, rects, p.zone, p.x, p.y)
            if at:
                friend_dot(screen, renderer, *at, p.name, r=5, placed=placed)


def world_tile_at(view, cid, rects, pos):
    """(zone, tile x, tile y) under a point on the world map, or None. The smallest zone wins, so a place drawn
    inside another (a cave, a town) is the one you get."""
    hits = [(r.w * r.h, name, r, b) for name, r, b, _u in rects if r.collidepoint(pos) and b.get("w")]
    if not hits:
        return None
    _a, name, r, b = min(hits, key=lambda h: h[0])
    planned = name in ((view.places.get(cid) or {}).get("planned") or {})
    if planned:
        return None
    return name, int((pos[0] - r.x) / r.w * b["w"]), int((pos[1] - r.y) / r.h * b["h"])


# ---------------------------------------------------------------------------- on the ground
def draw_ground(screen, renderer, camera, viewport_rect, tile_size, zone_name):
    from coop.pings import get_pings
    from coop.session import get_session
    if not get_session().connected:
        return
    pings = get_pings().current(zone_name)
    if not pings:
        return
    # arrows stay inside the map and below the zone's name banner
    inner = pygame.Rect(viewport_rect.x + 24, viewport_rect.y + 70, viewport_rect.w - 48, viewport_rect.h - 140)
    for age, name, _z, x, y, mine in pings:
        sx, sy = camera.world_to_screen(x, y, tile_size)
        cx = int(sx + viewport_rect.x + tile_size // 2)
        cy = int(sy + viewport_rect.y + tile_size // 2)
        label = "You" if mine else name
        if viewport_rect.collidepoint(cx, cy):
            old = screen.get_clip()
            screen.set_clip(viewport_rect)
            ping_rings(screen, renderer, cx, cy, age, label, big=True)
            screen.set_clip(old)
            continue
        # off the edge: an arrow at the border, pointing the way
        vx, vy = inner.center
        dx, dy = cx - vx, cy - vy
        scale = min(inner.w / 2 / max(1, abs(dx)), inner.h / 2 / max(1, abs(dy)))
        ax, ay = int(vx + dx * scale), int(vy + dy * scale)
        ang = math.atan2(dy, dx)
        pts = [(20 + math.cos(ang + d) * rr, 20 + math.sin(ang + d) * rr) for d, rr in ((0, 13), (2.5, 11), (-2.5, 11))]
        a = int(255 * (1 - age * 0.6))
        surf = pygame.Surface((40, 40), pygame.SRCALPHA)
        pygame.draw.polygon(surf, (*PING, a), pts)
        pygame.draw.polygon(surf, (60, 40, 10, a), pts, 1)
        screen.blit(surf, (ax - 20, ay - 20))
        _tag(screen, renderer, label, ax, ay + 14 if dy < 0 else ay - 34, PING)
