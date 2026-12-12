"""Night in your town (Kyle, 12 Dec 2026: "we just have windows glow at night. It could be gorgeous").

The market clock's hour sets how dark it is (darkness: 0 by day, 1 in the dead of night, easing through dusk and
dawn). As it gets dark the town's ground and everything on it is tinted towards night blue (TINT), and every building
that has lit art (assets/buildings/<name>_night.png, sheets TB2 to TB4 at night) fades over to it, so windows,
lanterns and forges come up warm against the dark. Buildings without night art just darken with the rest.
ui/tilemap_renderer.py does the drawing; this only says how dark, and where the night art is.
"""
import os

#: (hour, darkness) points; darkness eases linearly between them
CURVE = [(0, 1.0), (4.5, 1.0), (7, 0.0), (17.5, 0.0), (20.5, 1.0), (24, 1.0)]
#: what white becomes at full dark (a multiply colour)
TINT = (88, 100, 150)
#: darkness is drawn in this many steps, so tinted sprites can be cached
STEPS = 12

_NIGHT = {}


def darkness(hour):
    h = float(hour) % 24.0
    for (h0, d0), (h1, d1) in zip(CURVE, CURVE[1:]):
        if h0 <= h <= h1:
            return d0 + (d1 - d0) * ((h - h0) / (h1 - h0) if h1 > h0 else 0.0)
    return 0.0


def step(hour):
    """darkness rounded to a STEPS step (0 means it's day)."""
    return round(darkness(hour) * STEPS) / STEPS


def multiply(d):
    """The multiply colour for darkness d."""
    return tuple(int(round(255 - (255 - c) * d)) for c in TINT)


def night_art(sprite_key):
    """The lit version of a building's picture, or None."""
    if sprite_key not in _NIGHT:
        stem, ext = os.path.splitext(str(sprite_key))
        path = f"{stem}_night{ext}"
        _NIGHT[sprite_key] = path if os.path.exists(path) else None
    return _NIGHT[sprite_key]


def town_hour():
    from world.town.works import now
    return now() % 24.0
