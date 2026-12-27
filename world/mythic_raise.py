"""Raising mythic gear with Frontier Crowns, up to the highest key that you've beaten. Kyle, 26 Dec 2026: "what I think is we can eventually introduce a system where you can spend mythic coins to upgrade
mythic gear to your highest earned keystone", so a piece that you like stays good for as long as you keep climbing.

A mythic piece goes 73, 76, 78, 80, 82, a step at a time. No trade's needed. It answers the same questions as world/raid_craft.py, so the Upgrade tab draws the two of them alike. Gems, enchantments and
reworks stay on it.
"""
from world.mythic import CROWN, ITEM_LEVEL, PLUS_ITEM_LEVEL, highest_key

STEPS = (ITEM_LEVEL, *(PLUS_ITEM_LEVEL[k] for k in sorted(PLUS_ITEM_LEVEL)))
#: Crowns a step, by slot: about four in ten of what the piece itself costs on the shelf (tools/build_mythic.py PRICE)
COST = {"chest": 20, "legs": 20, "head": 20, "two_hand": 26, "main_hand": 18, "shoulder": 16, "hands": 14, "feet": 14, "waist": 12, "off_hand": 14, "ranged": 14, "trinket": 24}
SMALL = 12


def level_of(item):
    """Its item level without what a rework added (world/rework.py)."""
    from world.rework import ILVL_PER_REWORK
    return int(getattr(item, "item_level", 0) or 0) - ILVL_PER_REWORK * int(getattr(item, "rework_count", 0) or 0)


def next_level(item):
    at = level_of(item)
    return next((s for s in STEPS if s > at), None)


def key_for(level):
    return next((k for k, v in PLUS_ITEM_LEVEL.items() if v == level), 0)


def can_be_raised(item):
    return getattr(item, "heroic", None) == "mythic" and level_of(item) in STEPS and next_level(item) is not None


def cost(item):
    wt = getattr(item, "weapon_type", None) or ""
    slot = "two_hand" if "_2h" in wt or wt in ("staff", "polearm") else str(getattr(item, "slot", "")).rstrip("12").rstrip("_")
    return CROWN, COST.get(slot, SMALL)


def why_not(character, item):
    if not can_be_raised(item):
        return "Crowns can't raise this one."
    key = key_for(next_level(item))
    if highest_key() < key:
        return f"Beat a Mythic +{key} first."
    _mat, n = cost(item)
    got = character.get_material_quantity(CROWN)
    if got < n:
        return f"It takes {n} Frontier Crowns, and you have {got}."
    return None


def raise_piece(character, item):
    """-> (did it work, what to say)"""
    no = why_not(character, item)
    if no:
        return False, no
    from world.raid_tiers import grow
    step = next_level(item) - level_of(item)
    character.consume_material(*cost(item))
    grow(item, item.item_level + step)
    if hasattr(character, "_recalculate_derived_stats"):
        character._recalculate_derived_stats()
    return True, f"{item.name} is item level {item.item_level} now."
