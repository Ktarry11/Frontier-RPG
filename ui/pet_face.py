"""A pet's picture, round or square, wherever its party's faces are (Kyle, 27 Dec 2026: "pets should get an icon too").

    pet_face(pet, size) -> a picture or None

A beast that somebody's tamed looks like the beast it was. Anything called up or built has the picture of the spell that made it, which is a painting of it,
and the few that have no such spell get one of our creatures.
"""
import os
from functools import lru_cache

import pygame

ICONS = "assets/icons/abilities"
LOOKS = {
    "wolf": "ps_dire_wolf", "raptor": "raptor_1", "imp": "fw_imp", "voidwalker": "voidwalker_1", "succubus": "az_satyr_houndmaster", "felhunter": "felhound_1", "ghoul": "ghoul_1", "skeletal_mage": "skeleton_marksman",
    "banshee": "banshee", "abomination": "abomination_1", "spectral_scythe": "kh_ancestral_spirit", "spectral_warden": "kh_ancestral_spirit", "infernal": "fw_infernal", "hellfire_imp": "fw_imp", "greater_imp": "fw_imp",
    "hellfire_abyssal": "taf_pit_infernal", "shadowhound": "dw_flicker_hound", "lesser_shadowhound": "dw_flicker_hound", "honored_ancestor": "kh_ancestral_spirit", "war_falcon": "sk_gale_hawk", "spirit_wolf": "sk_cloud_wolf",
    "spirit_wolf_twin": "sk_cloud_wolf", "water_elemental": "elemental_water", "air_elemental": "elemental_air_1", "felguard": "fw_felguard", "treant": "treant_1", "treant_two": "treant_2", "treant_three": "treant_1",
}


@lru_cache(maxsize=1)
def _spells():
    return sorted(f[:-4] for f in os.listdir(ICONS) if f.endswith(".png"))


@lru_cache(maxsize=256)
def _spell_for(kind, cls):
    """The picture of the spell that makes this kind of pet: "tinker_build_sentry_turret" for a Tinker's sentry_turret."""
    ends = [f"{cls}{verb}_{kind}" for verb in ("_summon", "_build", "_call", "_raise", "")]
    return next((s for want in ends for s in _spells() if s == want), None)


def _fit(pic, size):
    k = size / max(pic.get_size())
    pic = pygame.transform.smoothscale(pic, (max(1, round(pic.get_width() * k)), max(1, round(pic.get_height() * k))))
    out = pygame.Surface((size, size), pygame.SRCALPHA)
    out.blit(pic, pic.get_rect(center=(size // 2, size // 2)))
    return out


@lru_cache(maxsize=128)
def _picture(name, kind, cls, tamed, size):
    from ui.sprite_loader import get_creature_sprite, get_creature_sprite_by_id
    if tamed:
        pic = get_creature_sprite(name, "beast_basic", 64)
        if pic is not None:
            return _fit(pic, size)
    spell = _spell_for(kind, cls)
    if spell:
        return pygame.transform.smoothscale(pygame.image.load(f"{ICONS}/{spell}.png").convert_alpha(), (size, size))
    pic = get_creature_sprite_by_id(LOOKS[kind], 64) if kind in LOOKS else None
    return _fit(pic, size) if pic is not None else None


def pet_face(pet, size):
    owner = getattr(pet, "owner", None)
    cls = str(getattr(owner, "char_class", "")).lower().replace(" ", "_")
    kind = str(getattr(pet, "template_id", ""))
    shown = (getattr(pet, "template", None) or {}).get("display_name") or (getattr(pet, "template", None) or {}).get("display")
    tamed = cls == "hunter" and pet.name != shown and not getattr(owner, "recruit_id", None)
    return _picture(pet.name, kind, cls, tamed, int(size))
