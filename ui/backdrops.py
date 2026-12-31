"""Painted backgrounds behind the menus (Kyle, 3 Dec 2026: "menu background for the rest of the UI as most things look
unfinished").

A screen calls fill(screen, key, colour) where it used to call screen.fill(colour): if the painting for `key` is in
assets/ui/backgrounds/ it's drawn under a dark veil so the window reads on top of it, and if it isn't, the screen gets
its old flat fill, exactly as before. The paintings are sliced by tools/slice_ui_backgrounds.py from the sheets in
claude/ui_background_prompts.md.

Keys: cb_world, cb_craft, cb_gather, cb_heroic, cb_timewalk, cb_quartermaster (the callboard); menu_desk,
menu_armoury, menu_shop, menu_workshop, menu_archive, menu_camp (the menus); shop_orc, shop_forsaken, shop_tribal,
shop_goblin, shop_dwarf, shop_aetherian (vendors by town); craft_forge, craft_loom, craft_still, craft_arcane, wilds,
tavern; shop_druid, shop_furbolg, shop_troll, shop_argent, shop_liquidator, shop_wreck (more town shops); talk_campfire,
talk_rain, talk_ship, talk_rooftop (recruit talks, in rotation with the tavern), inn_room (waiting on a screen of
its own), spirit_rest (the wipe screen); class_martial, class_arcane, class_nature, class_shadow, class_holy, class_elements (talents by
class family, and the totem screen).
"""
import os

import pygame

from ui.sprite_loader import _Shelf

from config import SCREEN_HEIGHT, SCREEN_WIDTH

DIR = os.path.join("assets", "ui", "backgrounds")
#: how dark the veil over the painting is (0 clear, 255 black): enough that text reads, light enough to see the room
VEIL = (10, 11, 18, 186)
#: a key with no painting of its own falls back to the next in line
FALLBACK = {
    # the market rows' trades (world/shops.py) use the nearest painting until their own is in
    "shop_butcher": "shop_food", "shop_baker": "shop_food", "shop_brewer": "shop_inn", "shop_draper": "shop_outfitter",
    "shop_tinker": "shop_trade", "shop_curio": "shop_exotic", "shop_menagerie": "shop_pedlar",
    "shop_cartographer": "shop_general", "shop_black_market": "shop_exotic",
    "shop_orc": "menu_shop", "shop_forsaken": "menu_shop", "shop_tribal": "menu_shop", "shop_goblin": "menu_shop",
    "shop_dwarf": "menu_shop", "shop_aetherian": "menu_shop",
    "craft_forge": "menu_workshop", "craft_loom": "menu_workshop", "craft_still": "menu_workshop",
    "craft_arcane": "menu_workshop", "wilds": "menu_camp", "tavern": "menu_desk", "menu_town": "menu_desk", "menu_house": "inn_room",
    "cb_craft": "cb_world", "cb_gather": "cb_world", "cb_heroic": "cb_world", "cb_timewalk": "cb_world",
    "cb_quartermaster": "menu_shop",
    "shop_druid": "menu_shop", "shop_furbolg": "shop_tribal", "shop_troll": "shop_tribal", "shop_argent": "menu_shop",
    "shop_liquidator": "shop_forsaken", "shop_wreck": "shop_aetherian",
    "talk_campfire": "tavern", "talk_rain": "tavern", "talk_ship": "tavern", "talk_rooftop": "tavern",
    "inn_room": "tavern", "spirit_rest": "menu_camp",
    "class_martial": "menu_armoury", "class_arcane": "menu_armoury", "class_nature": "menu_armoury",
    "class_shadow": "menu_armoury", "class_holy": "menu_armoury", "class_elements": "wilds",
    "class_fel": "class_shadow", "class_blood": "class_shadow", "class_stars": "class_arcane",
    "class_fire": "class_arcane", "class_lodge": "class_martial", "class_hex": "class_nature",
    "class_legion": "class_martial",
}
#: which trade's station each profession stands at
TRADE_STATION = {
    "blacksmithing": "craft_forge", "engineering": "craft_forge", "jewelcrafting": "craft_forge",
    "mining": "craft_forge", "smelting": "craft_forge",
    "tailoring": "craft_loom", "leatherworking": "craft_loom", "woodworking": "craft_loom",
    "woodcutting": "craft_loom", "sawmill": "craft_loom",
    "alchemy": "craft_still", "cooking": "craft_still", "first_aid": "craft_still", "herbalism": "craft_still",
    "enchanting": "craft_arcane", "runecrafting": "craft_arcane",
}
#: which shop a vendor's town uses, by the town's zone key
TOWN_SHOP = {
    "shop_orc": ("orgrimmar", "razor_hill", "crossroads", "valley_of_trials", "durotar", "camp_taurajo",
                 "southern_barrens", "northern_barrens", "central_barrens", "splintertree_post", "hammerfall",
                 "sun_rock_retreat", "zeppelin_tower"),
    "shop_forsaken": ("undercity", "brill", "sepulcher", "bulwark", "tarren_mill", "deathknell",
                      "western_plaguelands_south", "silverpine_north", "silverpine_south", "undercity_zeppelin_tower",
                      "western_hillsbrad", "fenris_isle"),
    "shop_tribal": ("thunder_bluff", "freewind_post", "mulgore", "camp_mojache", "southern_thousand_needles",
                    "eclipsed_taurajo"),
    "shop_goblin": ("booty_bay", "ratchet", "talrendis_landing", "steamwheedle_port", "gadgetzan", "glittervein",
                    "tempest_shallows", "shimmering_flats", "northern_tanaris"),
    "shop_dwarf": ("onyxhollow", "cinderwharf", "ashclaim_landing", "black_strand"),
    "shop_aetherian": ("aurelion", "halcyon_rest", "keelstone", "lastlight", "lenswatch",
                       "celestial_expanse", "anchorfields", "fading_firmament"),
    "shop_druid": ("moonglade", "emerald_sanctuary", "morlos_aren", "talonbranch_glade", "amberleaf_glade",
                   "world-root_hollow", "feathermoon_stronghold", "astranaar", "ashenvale_east", "north_felwood"),
    "shop_furbolg": ("timbermaw_hold", "timbermaw_tunnel"),
    "shop_troll": ("echo_isles", "sen_jin_village", "sen_jin", "grom_gol", "gromgol", "northern_stranglethorn",
                   "central_stranglethorn"),
    "shop_argent": ("lights_hope_chapel", "lights_hope", "pale_watch"),
    "shop_liquidator": ("aridens_watch",),
    "shop_wreck": ("dawnspear_wreck",),
}
_ZONE_SHOP = {z: k for k, zs in TOWN_SHOP.items() for z in zs}
_CACHE = _Shelf(70)


def shop_for(zone_key):
    """The vendor background for a town."""
    return _ZONE_SHOP.get(zone_key or "", "menu_shop")


#: talents by the class's family (the shaman's own shrine doubles as the totem screen)
CLASS_FAMILY = {
    "class_martial": ("warrior", "rogue", "guardian", "witch_hunter", "tinker"),
    "class_arcane": ("mage", "runemaster"),
    "class_nature": ("druid", "primalist"),
    "class_shadow": ("necromancer", "cultist", "reaper"),
    "class_holy": ("paladin", "priest", "templar", "sun_cleric"),
    "class_elements": ("shaman", "stormbringer"),
    # image 9 (claude/ui_background_prompts_2.md): each falls back to its old family until its painting is in
    "class_fel": ("warlock", "felsworn", "knight_of_xoroth"),
    "class_blood": ("bloodmage",),
    "class_stars": ("chronomancer", "starcaller"),
    "class_fire": ("pyromancer",),
    "class_lodge": ("hunter", "ranger", "barbarian"),
    "class_hex": ("witch_doctor", "venomancer"),
    # the Leviathan's Grotto (Kyle's painting, 21 Dec 2026)
    "class_tide": ("tideweaver",),
    # the Nine Shields (the prompt's LG8 in docs/legionnaire_art_prompts.md); the training yard until it's painted
    "class_legion": ("legionnaire",),
}
_CLASS_BG = {c: k for k, cs in CLASS_FAMILY.items() for c in cs}
#: recruit talks move about, so a heart-to-heart isn't always at the same table
TALK_SCENES = ("tavern", "talk_campfire", "talk_rain", "talk_ship", "talk_rooftop")
_LAST_TALK = [None]


def class_bg(char_class):
    from core.class_names import class_key
    return _CLASS_BG.get(class_key(char_class), "menu_armoury")


def talk_scene():
    """A place for a talk: any of TALK_SCENES but the one used last time."""
    import random
    pool = [k for k in TALK_SCENES if k != _LAST_TALK[0]]
    _LAST_TALK[0] = random.choice(pool)
    return _LAST_TALK[0]


def talk_for(owner):
    """The talk scene for a screen: a fresh pick each time it's opened (a gap in drawing means it was away), held
    while it stays up."""
    now = pygame.time.get_ticks()
    last = getattr(owner, "_talk_drawn", None)
    if last is None or now - last > 1500 or not getattr(owner, "_talk_bg", None):
        owner._talk_bg = talk_scene()
    owner._talk_drawn = now
    return owner._talk_bg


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


_RAW = _Shelf(40)


def picture(key):
    """`key`'s painting at screen size with no veil, for a screen where the painting IS the screen. None if missing."""
    if key not in _RAW:
        surf = None
        for ext in (".jpg", ".png"):
            p = os.path.join(DIR, key + ext)
            if os.path.exists(p):
                try:
                    surf = pygame.transform.smoothscale(pygame.image.load(p).convert(), (SCREEN_WIDTH, SCREEN_HEIGHT))
                except Exception:                       # noqa: BLE001
                    surf = None
                break
        _RAW[key] = surf
    return _RAW[key]


def fill(screen, key, colour=(10, 10, 15)):
    """Paint `key`'s background, or `colour` when there isn't one. Returns True if a painting was drawn."""
    surf = _painting(key)
    if surf is None:
        screen.fill(colour)
        return False
    screen.blit(surf, (0, 0))
    return True


#: how strongly a class's painting comes through the blue of its talent panel (0 hidden, 255 no blue left)
THROUGH = 128
_THROUGH = _Shelf(6)


def through_panel(screen, rect, key, border=16):
    """`key`'s painting seen through a panel that's already drawn at `rect`, inside its gold frame (Kyle, 28 Dec 2026:
    "show through the blue and gold... that's why we have the background. For all 32"). The whole scene is fitted to the
    panel, and it fades out toward the frame."""
    seen = set()
    while key and key not in seen and picture(key) is None:
        seen.add(key)
        key = FALLBACK.get(key)
    art = picture(key) if key else None
    if art is None:
        return False
    inner = pygame.Rect(rect).inflate(-2 * border, -2 * border)
    spot = (key, inner.size)
    if spot not in _THROUGH:
        k = max(inner.w / art.get_width(), inner.h / art.get_height())
        big = pygame.transform.smoothscale(art, (round(art.get_width() * k), round(art.get_height() * k)))
        view = pygame.Surface(inner.size, pygame.SRCALPHA)
        view.blit(big, ((inner.w - big.get_width()) // 2, (inner.h - big.get_height()) // 2))
        mask = pygame.Surface(inner.size, pygame.SRCALPHA)
        mask.fill((255, 255, 255, 0))
        soft = 26
        for i in range(soft + 1):
            pygame.draw.rect(mask, (255, 255, 255, THROUGH * i // soft), mask.get_rect().inflate(-2 * i, -2 * i))
        view.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        _THROUGH[spot] = view
    screen.blit(_THROUGH[spot], inner)
    return True
