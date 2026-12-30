"""The hour and the weather (world/daylight.py) on a fight's painting, and the little clock in the corner of the map."""
import pygame

from world import daylight

_PIC = {}
#: kind: (the color that hangs over a painting, how much of it)
HAZE = {"cloud": ((112, 118, 128), .22), "drizzle": ((112, 120, 130), .28), "rain": ((92, 101, 114), .38), "storm": ((62, 70, 86), .52), "fog": ((168, 174, 180), .40), "dust": ((190, 150, 100), .24),
        "sand": ((186, 142, 88), .40), "snow": ((176, 186, 204), .20), "blizzard": ((186, 196, 212), .34)}


def dress(painting, zone_name):
    """A fight's background as it'd look at this hour, in this weather. The same picture when there's nothing to do. Gentler than the map, because the ones fighting aren't darkened."""
    if painting is None or not daylight.outdoors(zone_name):
        return painting
    dark, (kind, much) = daylight.dark(zone_name), daylight.weather(zone_name)
    if not dark and (not kind or much < .3) and not daylight.low_sun():
        return painting
    out = painting.copy()
    if dark:
        out.fill(daylight.multiply(dark * .8), special_flags=pygame.BLEND_RGB_MULT)
    if kind and much >= .3:
        gray, thick = HAZE[kind]                            # a blue sky doesn't rain
        veil = pygame.Surface(out.get_size())
        veil.fill(tuple(int(c * (1 - .55 * dark)) for c in gray))
        veil.set_alpha(int(255 * thick * much))
        out.blit(veil, (0, 0))
    elif daylight.low_sun():
        _layer, k = daylight.low_sun()
        out.fill((int(26 * k), int(9 * k), 0), special_flags=pygame.BLEND_RGB_ADD)
    return out


def _fall(kind, size):
    key = (kind, size)
    if key not in _PIC:
        _PIC[key] = None
        for lay in daylight.KINDS[kind].get("layers", ())[:1]:
            try:
                pic = pygame.transform.smoothscale(pygame.image.load(f"assets/effects/weather/{lay['layer']}.png").convert(), size)
            except (pygame.error, FileNotFoundError):
                break
            f, k = int(255 * lay.get("floor", 0)), int(255 * lay["strength"] * .75)
            if f:
                pic.fill((f, f, f), special_flags=pygame.BLEND_SUB)
            pic.fill((k, k, k), special_flags=pygame.BLEND_MULT)
            _PIC[key] = (pic, lay["speed"])
    return _PIC[key]


def falling(screen, zone_name, over):
    """The rain, the snow or the sand itself, coming down behind the fighters."""
    kind, much = daylight.weather(zone_name)
    if not kind or much < .5:
        return
    got = _fall(kind, (720, 475))
    if got is None:
        return
    pic, (sx, sy) = got
    t = pygame.time.get_ticks() / 1000.0
    ox, oy = int(t * sx) % 720, int(t * sy) % 475
    clip = screen.get_clip()
    screen.set_clip(over)
    for y in range(over.y + oy - 475, over.bottom, 475):
        for x in range(over.x + ox - 720, over.right, 720):
            screen.blit(pic, (x, y), special_flags=pygame.BLEND_ADD)
    screen.set_clip(clip)


def clock_chip(renderer, screen, zone_name, x, y):
    """A sun or a moon, the hour and what the sky's doing. Nothing at all where there's no sky."""
    said = daylight.said(zone_name)
    if said is None:
        return
    hour, sky = said
    text = f"{hour}  {sky}"
    font = renderer._get_font("small")
    w = font.size(text)[0] + 36
    band = pygame.Surface((w, 22), pygame.SRCALPHA)
    pygame.draw.rect(band, (8, 12, 26, 140), band.get_rect(), border_radius=6)
    if daylight.darkness(daylight.hour()) > .5:
        pygame.draw.circle(band, (206, 218, 246), (13, 11), 6)
        pygame.draw.circle(band, (24, 30, 52), (16, 9), 5)
    else:
        pygame.draw.circle(band, (250, 206, 96), (13, 11), 5)
        for dx, dy in ((0, -8), (0, 8), (-8, 0), (8, 0), (-6, -6), (6, 6), (-6, 6), (6, -6)):
            pygame.draw.line(band, (250, 206, 96), (13 + dx * .85, 11 + dy * .85), (13 + dx, 11 + dy))
    screen.blit(band, (x, y))
    renderer.draw_text(screen, text, (x + 26, y + 3), size="small", color=(214, 208, 190))
