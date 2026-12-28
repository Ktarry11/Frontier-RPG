"""The Constellation's pictures (Kyle's art, 26 Dec 2026, tools/slice_t1_finish.py): the night, a figure of light behind every class's stars, and a medallion
for each of the big ones."""
import math
from pathlib import Path

import pygame

SKY = Path(__file__).resolve().parent.parent / "assets/ui/sky"
CELL = 400 / 15                 # how many of a class picture's units wide each figure's cell was drawn (docs/t1_finish_art_prompts.md)
_raw, _kept, _where, _cross = {}, {}, None, {}


def picture(name):
    if name not in _raw:
        p = SKY / name
        im = pygame.image.load(str(p)) if p.exists() else None
        if im is not None and pygame.display.get_surface() is not None:
            im = im.convert_alpha() if p.suffix == ".png" and not name.startswith("fig_") else im.convert()
        _raw[name] = im
    return _raw[name]


def figures(stars, ring):
    """{class slug: (x, y, how wide, how far round)}: where each figure lies, worked out from the stars that were built from the same picture."""
    global _where
    if _where is None:
        from tools.stars.classes import LATE, RING
        _where = {}
        pt = lambda t: complex(float(t.split(",")[0]), -float(t.split(",")[1]))      # noqa: E731
        for c in RING + LATE:
            k = c["cls"].lower().replace(" ", "_")
            a, b = pt(c["start"]), pt(c["key"])
            A, B = (complex(stars[f"{k}.{w}"]["x"], stars[f"{k}.{w}"]["y"]) for w in ("start", "great"))
            m = (B - A) / (b - a)
            pts = [pt(p) for line in c["shape"] for p in line.split()]
            mid = complex((min(p.real for p in pts) + max(p.real for p in pts)) / 2, (min(p.imag for p in pts) + max(p.imag for p in pts)) / 2)
            at = A + (mid - a) * m
            _where[k] = (at.real, at.imag, CELL * abs(m), math.atan2(m.imag, m.real))
    return _where


def figure(name, wide, angle, light):
    """One figure at a size and an angle, dimmed, to be added to the sky. The last few are kept."""
    wide = max(8, int(wide / 6) * 6)
    key = (name, wide, round(math.degrees(angle)), round(light, 2))
    if key not in _kept:
        if len(_kept) > 70:
            _kept.clear()
        im = picture(f"fig_{name}.png")
        if im is None:
            return None
        s = pygame.transform.smoothscale(im, (wide, wide))
        if key[2] % 360:
            s = pygame.transform.rotozoom(s, -key[2], 1.0)
        v = int(255 * light)
        s.fill((v, v, v), special_flags=pygame.BLEND_RGB_MULT)
        _kept[key] = s
    return _kept[key]


def crossing(what, long, turn, lit):
    """A snake or a ladder or whatever it is, `long` pixels from its foot to its top. The art has 200 of its 3,200 units to spare at each end."""
    long = max(8, int(long / 6) * 6)
    key = (what, long, round(turn), lit)
    if key not in _cross:
        if len(_cross) > 24:                                       # they're big when you're close
            _cross.clear()
        raw = _raw.get("crossing " + what)
        if raw is None:
            p = SKY.parent / "crossings" / f"{what}.png"
            if not p.exists():
                return None
            raw = _raw["crossing " + what] = pygame.image.load(str(p)).convert_alpha()
        size = key[1] * 3200 / 2800 / raw.get_width()
        s = pygame.transform.smoothscale(raw, (max(1, int(raw.get_width() * size)), max(1, int(raw.get_height() * size))))
        over = s.copy()                                            # thin light gets lost when it's small, so it's laid down more than once
        for _ in range(3 if long < 160 else 2 if long < 420 else 1 if long < 900 else 0):
            s.blit(over, (0, 0))
        if not lit:
            s.fill((232, 235, 245, 205), special_flags=pygame.BLEND_RGBA_MULT)
        _cross[key] = pygame.transform.rotozoom(s, key[2], 1.0)
    return _cross[key]


def medal(star_id, state, px):
    """The medallion of a keystone, a crossing or a legend, or None for everything else."""
    a, _, b = star_id.partition(".")
    name = f"medal_key_{b}.png" if a == "key" else f"medal_{a}.png" if b in ("cross", "legend") else None
    im = picture(name) if name else None
    if im is None:
        return None
    key = (name, state, px)
    if key not in _kept:
        s = pygame.transform.smoothscale(im, (px * 2, px * 2))
        if state != "lit":
            v = {"near": 215, "dark": 150, "shut": 78}[state]
            s.fill((v, v, min(255, v + 14), 255), special_flags=pygame.BLEND_RGBA_MULT)
        _kept[key] = s
    return _kept[key]
