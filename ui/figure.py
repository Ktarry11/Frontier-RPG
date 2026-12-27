"""Somebody standing there: the figure they walk the map as, drawn big, for a menu (the Gear screen, 24 Dec 2026. Kyle: "I don't like the
equipment stand... Can we have the character there instead").

    figure(subject, height) -> a picture, or None        the player, a friend in co-op, or a recruit
    stand(screen, subject, foot, height)                 the same, with its shadow, its feet at `foot`
"""
import pygame

from ui.sprite_loader import get_npc_sprite
from world.race_registry import sprite_base_path


def figure(subject, height):
    who = subject
    rid = getattr(subject, "recruit_id", None)
    if rid:
        from world.recruit_manager import get_recruit_manager
        who = get_recruit_manager().recruits.get(rid) or subject
    if rid:                                                 # a recruit has a painting of their own, and that's the one who walks the map (Kyle, 27 Dec: "recruit inventory should be their overworld sprite")
        own = f"assets/npcs/recruits/{rid}"
        if rid == "asher":                                  # he's got more than one look
            from world.asher import picture
            own = picture(own)
        pic = get_npc_sprite(own, "down", tile_height=height)
        if pic is not None:
            return pic
    for one in (who, subject):
        base = sprite_base_path(getattr(one, "race", None), getattr(one, "gender", None) or "male", getattr(one, "appearance_variant", 0) or 0)
        pic = get_npc_sprite(base, "down", tile_height=height) if base else None
        if pic is not None:
            return pic
    return None


def stand(screen, subject, foot, height):
    pic = figure(subject, height)
    if pic is None:
        return None
    wide = round(pic.get_width() * .92)
    shade = pygame.Surface((wide, max(8, height // 12)), pygame.SRCALPHA)
    for i, a in enumerate((50, 80, 120)):
        pygame.draw.ellipse(shade, (0, 0, 8, a), shade.get_rect().inflate(-i * wide // 6, -i * height // 60))
    screen.blit(shade, shade.get_rect(center=(foot[0], foot[1] - height // 60)))
    r = pic.get_rect(midbottom=foot)
    screen.blit(pic, r)
    return r
