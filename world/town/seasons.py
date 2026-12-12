"""Seasons in your town (claude/unmapped_town_design.md, 3.7: "seasonal festivals on an in-game season cycle (a season
every N market days)").

A season lasts LENGTH market days (Kyle, 12 Dec 2026: "Like 15 to 20 days"), so a full year of spring, summer,
autumn and winter is 72 market days. The season tints the town a little (TINT, a multiply colour laid over the
ground and everything on it, with winter's chill added on top), and the first evening of each season is a seasonal
festival: everyone gathers round the waystone, the same as a rank-up party, and brings a small gift
(world/town/festival.py). A rank-up party on the same evening wins.
"""
LENGTH = 18
NAMES = ["spring", "summer", "autumn", "winter"]
#: (multiply, add) per season: gentle, so a biome still looks like itself
TINT = {"spring": ((236, 252, 232), (0, 0, 0)), "summer": ((255, 248, 228), (0, 0, 0)),
        "autumn": ((255, 226, 196), (0, 0, 0)), "winter": ((222, 232, 252), (16, 20, 28))}
#: what the town's news says on the first evening of each
WELCOME = {
    "spring": "It's the first evening of spring. Everyone's gathering round the waystone to see the cold out.",
    "summer": "It's the first evening of summer, and the whole town's out round the waystone in the warm.",
    "autumn": "Autumn's come in. Everyone's gathering round the waystone tonight to see the harvest in.",
    "winter": "It's the first evening of winter. The town's gathering round the waystone for a fire and some warmth.",
}


def season(clock):
    day = int(float(clock) // 24)
    return NAMES[(day // LENGTH) % 4]


def first_day(clock):
    """True on the first market day of a season."""
    return int(float(clock) // 24) % LENGTH == 0


def plan(clock, state=None):
    """On the first day of a season, plan its festival (unless a rank-up party already has the evening). Returns the
    news line, once."""
    from world.town.state import get_town
    t = state or get_town()
    day = int(float(clock) // 24)
    if not t.founded or not first_day(clock) or getattr(t, "season_day", -1) == day:
        return None
    t.season_day = day
    t.seasons_seen = int(getattr(t, "seasons_seen", 0) or 0) + 1
    f = t.festival
    if f and f.get("day") in (None, day):
        return None
    t.festival = {"season": season(clock), "day": day}
    return WELCOME[season(clock)]
