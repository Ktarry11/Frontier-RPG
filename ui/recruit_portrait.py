"""Recruit portrait loader: assets/ui/portraits/<recruit_id>.png (RGBA bust, transparent background).

Returns None for anyone without a portrait (the player, missing files) so callers simply skip drawing it."""
import os
import pygame

from ui.sprite_loader import _Shelf

_PORTRAIT_DIR = "assets/ui/portraits"
_cache = _Shelf(60)


def _now(recruit_id):
    """Asher looks different as you climb (world/asher.look). At one of his camps it's how he looks there."""
    if recruit_id == "asher":
        from world.asher import look
        return f"asher_{look()}"
    if recruit_id.startswith("npc_asher_"):
        from world.asher import at_least
        return f"asher_{at_least(3 if recruit_id in ASHERS_LAST else 2)}"
    return recruit_id


#: the two places on the first climb where he's in the last of his armor
ASHERS_LAST = ("npc_asher_taurajo", "npc_asher_foot")


def get_recruit_portrait(recruit_id, height=None):
    if not recruit_id:
        return None
    recruit_id = _now(recruit_id)
    key = (recruit_id, height)
    if key in _cache:
        return _cache[key]
    surf = None
    path = os.path.join(_PORTRAIT_DIR, f"{recruit_id}.png")
    if os.path.isfile(path):
        try:
            surf = pygame.image.load(path)
            if pygame.display.get_surface() is not None:
                surf = surf.convert_alpha()
            if height:
                w = round(surf.get_width() * height / surf.get_height())
                surf = pygame.transform.smoothscale(surf, (w, height))
        except pygame.error:
            surf = None
    _cache[key] = surf
    return surf


def get_recruit_face(recruit_id, size):
    """Square head-and-shoulders thumbnail (top square of the bust) for roster rows, or None."""
    if not recruit_id:
        return None
    recruit_id = _now(recruit_id)
    key = (recruit_id, "face", size)
    if key in _cache:
        return _cache[key]
    full = get_recruit_portrait(recruit_id)
    face = None
    if full is not None:
        w, h = full.get_size()
        side = min(w, h)
        face = pygame.transform.smoothscale(full.subsurface((max(0, (w - side) // 2), 0, side, side)), (size, size))
    _cache[key] = face
    return face
