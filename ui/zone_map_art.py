"""The map screen's picture of a zone: the zone itself, painted small.

Kyle has asked more than once for the game to look nicer, and the map was the one screen still made of flat squares, with
Silithus and the Red Court both drawn in the same grass green. Every map in the game has its ground painted already, so the
picture is that ground shrunk to PX pixels a tile, with its buildings and big trees standing on it. It's made ahead of time by
tools/bake_zone_maps.py (opening the map mustn't load a hundred ground chunks) into assets/ui/zone_maps/<slug>.webp.

THE MAP STILL LIES (world/secrets.py), and it goes on lying after a secret's been found. Every secret is painted over, in the
file itself, with a piece of whatever it's pretending to be, and nothing standing on a secret, or by a door to a hidden place,
is drawn at all.
"""
from pathlib import Path

import pygame

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "assets/ui/zone_maps"
#: pixels to a tile
PX = 3


def slug(name):
    return "".join(ch if ch.isalnum() else "_" for ch in str(name).lower()).strip("_")


def path_for(name):
    return ART / f"{slug(name)}.webp"


def picture(tilemap):
    """The zone's picture with its secrets kept, or None if it hasn't been painted (the flat map is drawn instead)."""
    p = path_for(getattr(tilemap, "name", ""))
    if not p.exists():
        return None
    try:
        surf = pygame.image.load(str(p))
        if surf.get_size() != (tilemap.width * PX, tilemap.height * PX):
            return None                                     # the map's changed size since it was painted
        return surf.convert() if pygame.display.get_surface() else surf
    except Exception as exc:                                # noqa: BLE001  a picture must never cost the map
        print(f"[Map] zone picture: {exc}")
        return None


def small(name, by=2):
    """The same picture for the world map and for looking next door, a `by`th of the size, or None."""
    p = path_for(name)
    if not p.exists():
        return None
    surf = pygame.image.load(str(p))
    surf = surf.convert() if pygame.display.get_surface() else surf
    return pygame.transform.smoothscale(surf, (surf.get_width() // by, surf.get_height() // by)) if by > 1 else surf
