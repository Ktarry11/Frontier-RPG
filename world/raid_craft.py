"""Raising a crafted epic to a raid difficulty's level (docs/raid_tiers_brief.md). Kyle, 26 Dec 2026: "we also need to have the options to upgrade crafting to match bro. That'll be the tricky part....
since T1 won't go past skill level 325 how will we do upgraded crafting", and "I don't like bound stuff".

So the skill stays at 325 and the material carries the level. Every boss on Uncharted, Untamed and Unbound drops that difficulty's ember, and so does its trash now and then. Somebody with the
piece's own trade at 325 raises it one difficulty at a time, three item levels each: a 75 goes to 78, 81 and 84. Gems, enchantments, kits and set bonuses all stay on it. The embers can be traded,
sold and mailed like any other material.
"""
from world.raid_tiers import NAMES, STEP, TIERS, index, raise_item

SKILL = 325
#: Thunvald's crafted epics (tools/build_thunvald_crafting.py) start at item level 86, and they take a Grandmaster and twice as many embers
TIER_TWO, TIER_TWO_SKILL = 80, 350
#: the lowest item level that can be raised: tier one's own crafted epics
LOWEST = 72
EMBER = {"uncharted": "uncharted_ember", "untamed": "untamed_ember", "unbound": "unbound_ember"}
#: embers a step, by slot: about what a week's bosses in one of the big raids drop for two or three pieces
COST = {"chest": 5, "legs": 5, "head": 5, "main_hand": 5, "two_hand": 8, "shoulder": 4, "hands": 4, "feet": 4, "waist": 4, "off_hand": 4, "ranged": 4, "trinket": 4}
SMALL = 3
#: a raid creature that isn't a boss drops one this often
TRASH_CHANCE = 0.03


def tier_of(item):
    return getattr(item, "raid_tier", None) or "normal"


def next_tier(item):
    """The difficulty it'd be raised to next, or None when it's Unbound already."""
    i = index(tier_of(item))
    return TIERS[i + 1] if i + 1 < len(TIERS) else None


def can_be_raised(item):
    """Is this a piece that embers work on at all?"""
    return (bool(getattr(item, "is_crafted", False)) and getattr(item, "rarity", "") == "epic" and next_tier(item) is not None
            and base_level(item) >= LOWEST and trade(item) is not None)


def trade(item):
    from world.rework import trade_of
    return trade_of(item)


def base_level(item):
    return int(getattr(item, "item_level", 0) or 0) - STEP * index(tier_of(item))


def skill_for(item):
    return TIER_TWO_SKILL if base_level(item) >= TIER_TWO else SKILL


def cost(item):
    """(the ember's material id, how many)"""
    wt = getattr(item, "weapon_type", None) or ""
    slot = "two_hand" if "_2h" in wt or wt in ("staff", "polearm") else str(getattr(item, "slot", "")).rstrip("12").rstrip("_")
    return EMBER[next_tier(item)], COST.get(slot, SMALL) * (2 if base_level(item) >= TIER_TWO else 1)


def why_not(character, item):
    """Why it can't be raised right now, or None."""
    if not can_be_raised(item):
        return "Embers can't raise this one."
    t = trade(item)
    have = (getattr(character, "profession_skills", None) or {}).get(t, 0)
    if have < skill_for(item):
        return f"It takes {t.title()} {skill_for(item)}, and you have {have}."
    mat, n = cost(item)
    got = character.get_material_quantity(mat)
    if got < n:
        return f"It takes {n} {NAMES[next_tier(item)]} Embers, and you have {got}."
    return None


def raise_piece(character, item):
    """-> (did it work, what to say)"""
    no = why_not(character, item)
    if no:
        return False, no
    mat, n = cost(item)
    to = next_tier(item)
    character.consume_material(mat, n)
    raise_item(item, to)
    if hasattr(character, "_recalculate_derived_stats"):
        character._recalculate_derived_stats()
    return True, f"{item.name} is {NAMES[to]} now, item level {item.item_level}."


def drops(tier, boss, rng):
    """The embers from one kill on this difficulty: [material id]."""
    if not index(tier):
        return []
    return [EMBER[tier]] if boss or rng.random() < TRASH_CHANCE else []
