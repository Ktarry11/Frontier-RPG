"""Seasons in your town (claude/unmapped_town_design.md, 3.7: "seasonal festivals on an in-game season cycle (a season
every N market days)").

A season lasts LENGTH market days (Kyle, 12 Dec 2026: "Let's have seasons being 30 days and that way we can have a few
events per season"), so a full year of spring, summer, autumn and winter is 120 market days. The season tints the town a little (TINT, a multiply colour laid over the
ground and everything on it, with winter's chill added on top). Each season has its own events (world/town/events.py):
a big festival on its first day and two smaller ones on days 11 and 21. A rank-up party on the same evening wins.
"""
LENGTH = 30
NAMES = ["spring", "summer", "autumn", "winter"]
#: (multiply, add) per season: gentle, so a biome still looks like itself
TINT = {"spring": ((236, 252, 232), (0, 0, 0)), "summer": ((255, 248, 228), (0, 0, 0)),
        "autumn": ((255, 226, 196), (0, 0, 0)), "winter": ((222, 232, 252), (16, 20, 28))}


def cal(day, state=None):
    """The town's calendar day for a market day: 0 is the day the land was claimed, spring, day 1, year 1 (Kyle,
    18 Dec 2026: "the count STARTS when you get your unclaimed land for the first time")."""
    from world.town.state import get_town
    t = state or get_town()
    return max(0, int(day) - int(getattr(t, "start_day", 0) or 0))


def season(clock, state=None):
    return NAMES[(cal(float(clock) // 24, state) // LENGTH) % 4]


def first_day(clock, state=None):
    """True on the first market day of a season."""
    return cal(float(clock) // 24, state) % LENGTH == 0


def plan(clock, state=None):
    """On a calendar day (world/town/events.py), plan that day's event, unless a rank-up party already has the evening.
    Counts the seasons seen as each one starts. Returns the news line, once."""
    from world.town.state import get_town
    from world.town import events
    t = state or get_town()
    day = int(float(clock) // 24)
    if not t.founded:
        return None
    if first_day(clock, t) and getattr(t, "season_day", -1) != day:
        t.season_day = day
        t.seasons_seen = int(getattr(t, "seasons_seen", 0) or 0) + 1
    eid = events.on_day(cal(day, t))
    if eid is None or getattr(t, "event_day", -1) == day:
        return None
    t.event_day = day
    if eid not in (getattr(t, "events_seen", None) or []):
        t.events_seen = list(getattr(t, "events_seen", None) or []) + [eid]      # festival decor (world/town/prizes)
    f = t.festival
    if f and f.get("rank") and f.get("day") in (None, day):
        return None
    t.festival = {"event": eid, "season": season(clock, t), "day": day}
    return events.text(eid, cal(day, t))["welcome"]
