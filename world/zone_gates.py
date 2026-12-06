"""Level gates on zones: who may go in, and where a refused player is put instead.

Mulgore is the first pure 60 zone (docs/mulgore_brief.md). Kyle, 30 Nov 2026: "The portal will require lvl 60, yes."
Every way into a gated zone asks here: the portal tile (the walk west from Camp Taurajo, ui/screens/overworld_screen),
both hearthstones, the teleport menu, and prestige, which drops a level 60 back to level 1 wherever they stand.
"""

#: zone -> the level you need to go in
ZONE_MIN_LEVEL = {
    "Eclipsed Taurajo": 60,
    "The Quillboar Ground": 60,
    "Narache": 60,
    "The Survivors' Cave": 60,
}

#: Where a player who is in a gated zone without the level for it (prestige) is put: outside its front door.
ZONE_FALLBACK = {
    "Eclipsed Taurajo": ("Camp Taurajo", 3, 25),
    "The Quillboar Ground": ("Camp Taurajo", 3, 25),
    "Narache": ("Camp Taurajo", 3, 25),
    "The Survivors' Cave": ("Camp Taurajo", 3, 25),
}

_REFUSALS = {
    "Eclipsed Taurajo": ("The road west runs under the eclipse, and the braves at the line won't let you past it. "
                         "You'll need to be level {level} to cross."),
}


def min_level(zone_name):
    return ZONE_MIN_LEVEL.get(zone_name, 0)


def refusal(zone_name, player):
    """The message a player gets when they're turned away from zone_name, or None if they may go in."""
    need = min_level(zone_name)
    if not need or player is None or getattr(player, "level", 0) >= need:
        return None
    text = _REFUSALS.get(zone_name, "You're not ready for {zone} yet. You'll need to be level {level} to go in.")
    return text.format(level=need, zone=zone_name)


def fallback_for(zone_name):
    """(zone, x, y) just outside a gated zone, or None if the zone isn't gated."""
    return ZONE_FALLBACK.get(zone_name)
