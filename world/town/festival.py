"""Rank-up celebrations (claude/unmapped_town_design.md, 3.7: festivals, "rank-up celebrations").

When the town reaches a new rank (world/town/rank.settle), it throws a party that evening. Every settler who's at
home in town spends the evening of that market day (FROM until midnight) gathered round the waystone instead of
going to the inn, and the town's news tells you it's on. If the rank came too late in the day for a proper evening
(LATE or after), the party is the next evening instead.

Only the newest rank gets a party: two ranks in one go make one celebration, for the higher one. The first rank,
which comes with founding, doesn't get one.
"""
from world.town.state import get_town

FROM = 17
LATE = 20
#: where people stand round the waystone, relative to it (a loose crowd, nearest first)
SPOTS = [(0, 1), (-1, 1), (1, 1), (-2, 1), (2, 1), (-1, 2), (1, 2), (-2, 2), (2, 2), (-3, 1), (3, 1), (-3, 2),
         (3, 2), (0, 3), (-1, 3), (1, 3), (-2, 3), (2, 3), (-3, 3), (3, 3), (-4, 1), (4, 1), (-4, 2), (4, 2),
         (-4, 3), (4, 3), (0, 4), (-1, 4), (1, 4), (-2, 4), (2, 4)]


from world.town.state import WAYSTONE_AT as _W
#: the waystone, as a place people gather (a stand-in record: it isn't something you placed)
_SQUARE = {"uid": -1, "item": "waystone", "x": _W[0], "y": _W[1]}


def square():
    return _SQUARE


def announce(rank_now, state=None):
    """A new rank was reached: plan its party (the day is set by schedule(), which knows the clock)."""
    t = state or get_town()
    if rank_now >= 2:
        t.festival = {"rank": int(rank_now), "day": None}


def schedule(clock, state=None):
    """Give a planned party its evening, and tell the town. Returns the news line, if any."""
    t = state or get_town()
    f = t.festival
    if not f or f.get("day") is not None:
        return None
    day, hour = divmod(float(clock), 24.0)
    f["day"] = int(day) + (1 if hour >= LATE else 0)
    from world.town.rank import name
    when = "tonight" if hour < LATE else "tomorrow evening"
    return (f"The town's celebrating becoming a {name(f['rank']).lower()} {when}. Everyone will be gathered round "
            f"the waystone from the early evening.")


def on(at, state=None):
    """Is the party on at this market hour?"""
    t = state or get_town()
    f = t.festival
    if not f or f.get("day") is None:
        return False
    day, hour = divmod(float(at), 24.0)
    return int(day) == int(f["day"]) and hour >= FROM
