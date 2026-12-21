"""THE TIDEGLASS: how the Tide is drawn (Kyle, 20 Dec 2026).

    "We need a visual thing for tide, so they use mana and tide. No little plips like combo. Something cool."

A brass tide-tube under the mana bar (art: assets/ui/tideglass/, sheet in claude/tideweaver_art_prompts.md). Water
flows in from the left, one bay of the tube for each point of Tide, its surface rolling all the time. At the crest
the last bay floods too, the water froths white, spray bursts off the top and the glass glows. When the tide is let
go all at once (Ebb, or a break) a whirlpool drains it. Each spec's water is its own colour; Tempest's runs right
while the tide floods and left while it ebbs, with the moon at the end showing which; the Leviathan's barnacles grow
on the brass, up to five.

Everything here is read from the character (combat/tide.py keeps the state); this module only draws.
"""
import math
import time
from pathlib import Path

import pygame

ART = Path(__file__).resolve().parent.parent / "assets" / "ui" / "tideglass"

#: Where the glass is inside frame.png, as fractions of its size (measured off the art). The five dividers mark
#: points 1 to 5; the bay past the fifth floods only at the crest.
INNER_X0, INNER_X1 = 186 / 1729, 1542 / 1729
INNER_Y0, INNER_Y1 = 63 / 220, 178 / 220
DIVIDERS = [409 / 1729, 636 / 1729, 863 / 1729, 1090 / 1729, 1317 / 1729]
FRAME_ASPECT = 1729 / 220

WATER = {"tideweaver_leviathan": "water_leviathan", "tideweaver_wellspring": "water_wellspring",
         "tideweaver_abyss": "water_abyss", "tideweaver_tempest": "water_tempest"}
#: how fast the water rolls, in strip-widths a second
FLOW = 0.06

_cache = {}


def _img(name, size=None, flip=False):
    key = (name, size, flip)
    if key not in _cache:
        try:
            im = pygame.image.load(str(ART / f"{name}.png")).convert_alpha()
        except Exception:                                       # noqa: BLE001
            _cache[key] = None
            return None
        if flip:
            im = pygame.transform.flip(im, True, False)
        if size:
            im = pygame.transform.smoothscale(im, size)
        _cache[key] = im
    return _cache[key]


def ready():
    return (ART / "frame.png").exists()


def height_for(width):
    return max(12, int(round(width / FRAME_ASPECT)))


def _fill_fraction(level, peak):
    """How far across the glass the water reaches: divider `level`, the whole glass at the crest."""
    if level <= 0:
        return 0.0
    if level >= peak:
        return 1.0
    x = DIVIDERS[level - 1]
    return (x - INNER_X0) / (INNER_X1 - INNER_X0)


def draw_tideglass(screen, char, rect, now=None):
    """Draw `char`'s Tide into `rect` (the frame is fitted to its width). Returns the height used."""
    from combat import tide as T
    now = time.time() if now is None else now
    w = rect.width
    h = height_for(w)
    frame = _img("frame", (w, h))
    if frame is None:
        return 0
    x0 = rect.x + int(INNER_X0 * w)
    x1 = rect.x + int(INNER_X1 * w)
    y0 = rect.y + int(INNER_Y0 * h)
    y1 = rect.y + int(INNER_Y1 * h)
    inner = pygame.Rect(x0, y0, x1 - x0, y1 - y0)

    level = T.level(char)
    spec = T.spec_of(char)
    crest = level >= T.TIDE_MAX

    # the glow behind the glass at the crest, pulsing
    if crest:
        glow = _img("crest_glow", (int(w * 0.5), int(h * 1.6)))
        if glow is not None:
            g = glow.copy()
            g.set_alpha(int(110 + 60 * math.sin(now * 3.0)))
            screen.blit(g, g.get_rect(center=inner.center))

    # the water, rolling; Tempest's runs with the flood or against it on the ebb
    fill = _fill_fraction(level, T.TIDE_MAX)
    drain_until = getattr(char, "tide_drain_until", 0) or 0
    if fill > 0 or now < drain_until:
        strip = _img(WATER.get(spec, "water_leviathan"), None)
        if strip is not None:
            sh = inner.height
            sw = max(1, int(strip.get_width() * sh / strip.get_height()))
            strip = _img(WATER.get(spec, "water_leviathan"), (sw, sh))
            direction = 1
            if spec == T.TEMPEST and not getattr(char, "tide_flooding", True):
                direction = -1
            off = int((now * FLOW * sw * direction) % sw)
            fill_w = int(inner.width * fill)
            if now < drain_until and fill_w < inner.width // 6:
                fill_w = inner.width // 6                      # the last of it, swirling away
            clip = screen.get_clip()
            screen.set_clip(pygame.Rect(inner.x, inner.y, fill_w, inner.height).clip(clip) if clip else
                            pygame.Rect(inner.x, inner.y, fill_w, inner.height))
            x = inner.x - off
            while x < inner.x + fill_w:
                screen.blit(strip, (x, inner.y))
                x += sw
            screen.set_clip(clip)
            if crest:
                foam = _img("foam", (inner.width, max(4, inner.height // 2)))
                if foam is not None:
                    f = foam.copy()
                    f.set_alpha(int(170 + 60 * math.sin(now * 5.0)))
                    screen.blit(f, (inner.x, inner.y - inner.height // 5))

    if now < drain_until:
        d = _img("drain", (int(inner.height * 2.2), inner.height))
        if d is not None:
            ang = (now * 400) % 360
            rot = pygame.transform.rotozoom(d, ang, 1.0)
            screen.blit(rot, rot.get_rect(center=(inner.x + inner.width // 12, inner.centery)))

    screen.blit(frame, rect.topleft)

    # spray off the top at the crest, three bursts taking turns
    if crest:
        k = int(now * 4) % 3
        sp = _img(f"spray_{k + 1}", (max(6, int(h * 0.7)), max(6, int(h * 0.8))))
        if sp is not None:
            for i, frac in enumerate((0.25, 0.55, 0.85)):
                if (i + k) % 2 == 0:
                    sx = inner.x + int(inner.width * frac)
                    screen.blit(sp, sp.get_rect(midbottom=(sx, inner.y + 3)))

    # the Leviathan's barnacles, grown on the brass under the glass
    barn = int(getattr(char, "tide_barnacles", 0) or 0)
    if spec == T.LEVIATHAN and barn > 0:
        bs = max(6, int(h * 0.42))
        for i in range(min(5, barn)):
            b = _img(f"barnacle_{i + 1}", (bs, bs))
            if b is not None:
                bx = inner.x + int(inner.width * (i + 0.5) / 5) - bs // 2
                screen.blit(b, (bx, rect.y + h - bs + 2))

    # Tempest's moon at the right end: full while the tide floods, turned away while it ebbs
    if spec == T.TEMPEST:
        ms = max(8, int(h * 0.75))
        m = _img("moon", (ms, ms), flip=not getattr(char, "tide_flooding", True))
        if m is not None:
            screen.blit(m, (rect.right - ms // 2, rect.y - ms // 4))
    return h


def tooltip_lines(char):
    """The gauge's hover: the tide and the last three changes, with their reasons."""
    from combat import tide as T
    lines = [f"Tide {T.level(char)} / {T.TIDE_MAX}"]
    for delta, reason in reversed(list(getattr(char, "tide_history", None) or [])):
        if delta:
            lines.append(f"{'+' if delta > 0 else ''}{delta} {reason}")
        else:
            lines.append(reason)
    return lines
