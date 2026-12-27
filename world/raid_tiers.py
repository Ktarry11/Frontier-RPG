"""The four difficulties of a raid. Kyle, 26 Dec 2026: "why not give raids either of these.... Normal -> Uncharted -> Untamed -> Unbound", "To expand out T1 content", "you just use the same
ass gear and just make it higher ilvl", "the T1 sets can also be higher ilvl and the set bonuses will be better too". Three item levels a step (his yes, the same day).

An item from one of them is the item it always was, STEP levels higher for each difficulty. It keeps its name, its picture and its stat mix, and `Item.raid_tier` says which it's from. The card is
drawn in that difficulty's own finish (ui/tier_card.py): "different colours to inflate the ego. Unbound should look the most visually appealing and even Uncharted should look sexy".
"""
import copy

STEP = 3
#: in order; the key is what an item, a save and a lockout hold
TIERS = ("normal", "uncharted", "untamed", "unbound")
NAMES = {"normal": "Normal", "uncharted": "Uncharted", "untamed": "Untamed", "unbound": "Unbound"}


def index(tier):
    return TIERS.index(tier) if tier in TIERS else 0


def name(tier):
    return NAMES.get(tier, "Normal")


def level(base, tier):
    """A normal drop's item level, on this difficulty: a 75 is 75, 78, 81 or 84."""
    return int(base) + STEP * index(tier)


def tier_def(item_def, tier):
    """The same drop from a harder raid. It keeps its place on the item curve, so a piece that's a little over or under for its level stays so, and it's never rounded into a different item."""
    if not index(tier):
        return item_def
    from entities.item_budget import budget_ratio, fit_to_curve, gear_level
    old = item_def.get("item_level") or 75
    d = copy.deepcopy(item_def)
    was = budget_ratio(item_def)
    d["item_level"] = level(old, tier)
    d["raid_tier"] = tier
    if was:
        fit_to_curve(d, target=was)
    k = gear_level(d["item_level"], d.get("rarity")) / gear_level(old, item_def.get("rarity"))
    for key in ("weapon_damage_min", "weapon_damage_max", "armor_value", "block_value", "sell_price"):
        if d.get(key):
            d[key] = max(1, int(round(d[key] * k)))
    return d
