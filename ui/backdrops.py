"""Painted backgrounds behind the menus (Kyle, 3 Dec 2026: "menu background for the rest of the UI as most things look
unfinished").

A screen calls fill(screen, key, colour) where it used to call screen.fill(colour): if the painting for `key` is in
assets/ui/backgrounds/ it's drawn under a dark veil so the window reads on top of it, and if it isn't, the screen gets
its old flat fill, exactly as before. The paintings are sliced by tools/slice_ui_backgrounds.py from the sheets in
claude/ui_background_prompts.md.

Keys: cb_world, cb_craft, cb_gather, cb_heroic, cb_timewalk, cb_quartermaster (the callboard); menu_desk,
menu_armoury, menu_shop, menu_workshop, menu_archive, menu_camp (the menus); shop_orc, shop_forsaken, shop_tribal,
shop_goblin, shop_dwarf, shop_aetherian (vendors by town); craft_forge, craft_loom, craft_still, craft_arcane, wilds,
tavern.
"""
import os

import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH

DIR = os.path.join("assets", "ui", "backgrounds")
#: how dark the veil over the painting is (0 clear, 255 black): enough that text reads, light enough to see the room
VEIL = (10, 11, 18, 186)
#: a key with no painting of its own falls back to the next in line
FALLBACK = {
    "shop_orc": "menu_shop", "shop_forsaken": "menu_shop", "shop_tribal": "menu_shop", "shop_goblin": "menu_shop",
    "shop_dwarf": "menu_shop", "shop_aetherian": "menu_shop",
    "craft_forge": "menu_workshop", "craft_loom": "menu_workshop", "craft_still": "menu_workshop",
    "craft_arcane": "menu_workshop", "wilds": "menu_camp", "tavern": "menu_desk",
    "cb_craft": "cb_world", "cb_gather": "cb_world", "cb_heroic": "cb_world", "cb_timewalk": "cb_world",
    "cb_quartermaster": "menu_shop",
}
#: which trade's station each profession stands at
TRADE_STATION = {
    "blacksmithing": "craft_forge", "engineering": "craft_forge", "jewelcrafting": "craft_forge",
    "mining": "craft_forge", "smelting": "craft_forge",
    "tailoring": "craft_loom", "leatherworking": "craft_loom", "woodworking": "craft_loom",
    "woodcutting": "craft_loom", "sawmill": "craft_loom",
    "alchemy": "craft_still", "cooking": "craft_still", "herbalism": "craft_still",
    "enchanting": "craft_arcane", "runecrafting": "craft_arcane",
}
#: which shop a vendor's town uses, by the town's zone key
TOWN_SHOP = {
    "shop_orc": ("orgrimmar", "razor_hill", "crossroads", "valley_of_trials", "durotar", "camp_taurajo",
                 "southern_barrens", "northern_barrens", "central_barrens", "splintertree_post"),
    "shop_forsaken": ("undercity", "brill", "sepulcher", "bulwark", "aridens_watch", "tarren_mill", "deathknell",
                      "western_plaguelands_south", "silverpine_north", "silverpine_south"),
    "shop_tribal": ("thunder_bluff", "freewind_post", "echo_isles", "sen_jin_village", "timbermaw_hold",
                    "mulgore", "camp_mojache", "grom_gol"),
    "shop_goblin": ("booty_bay", "ratchet", "talrendis_landing", "steamwheedle_port", "gadgetzan", "glittervein",
                    "tempest_shallows"),
    "shop_dwarf": ("onyxhollow", "cinderwharf", "ashclaim_landing", "black_strand"),
    "shop_aetherian": ("aurelion", "halcyon_rest", "keelstone", "lastlight", "lenswatch", "dawnspear_wreck",
                       "celestial_expanse", "anchorfields", "fading_firmament"),
}
_ZONE_SHOP = {z: k for k, zs in TOWN_SHOP.items() for z in zs}
_CACHE = {}


def shop_for(zone_key):
    """The vendor background for a town."""
    return _ZONE_SHOP.get(zone_key or "", "menu_shop")


def _painting(key):
    seen = set()
    while key and key not in seen:
        seen.add(key)
        if key not in _CACHE:
            path = None
            for ext in (".jpg", ".png"):
                p = os.path.join(DIR, key + ext)
                if os.path.exists(p):
                    path = p
                    break
            surf = None
            if path:
                try:
                    surf = pygame.transform.smoothscale(pygame.image.load(path).convert(),
                                                        (SCREEN_WIDTH, SCREEN_HEIGHT))
                    veil = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                    veil.fill(VEIL)
                    surf.blit(veil, (0, 0))
                except Exception:                       # noqa: BLE001 - a bad file falls back to the flat fill
                    surf = None
            _CACHE[key] = surf
        if _CACHE[key] is not None:
            return _CACHE[key]
        key = FALLBACK.get(key)
    return None


def fill(screen, key, colour=(10, 10, 15)):
    """Paint `key`'s background, or `colour` when there isn't one. Returns True if a painting was drawn."""
    surf = _painting(key)
    if surf is None:
        screen.fill(colour)
        return False
    screen.blit(surf, (0, 0))
    return True
