"""How much harder somebody hits back at whoever hit them (Kyle, 30 Dec 2026: "we need to add retaliation runes and enchantments for crafting", "And potions or gems?").

Runes, scrolls and the Capstone put `retaliation_pct` (a fraction) in the pool that talents go in. Gems, elixirs and flasks are gear stats, whole percents, so they come in as `retaliation`, and so does
a potion, whose effect has it in its stat_mods (Character._recalculate_derived_stats adds them all up). A Legionnaire's Retaliation (combat/force.py) and every flat strike back (combat/status_effects.py) ask here. tools/build_retaliation.py makes the things themselves.
"""


def more(who):
    """0.25 for 25% more."""
    out = 0.0
    if hasattr(who, "get_talent_effects"):
        out += float(who.get_talent_effects().get("retaliation_pct", 0) or 0)
    out += float(getattr(who, "gear_retaliation", 0) or 0) / 100.0
    return out
