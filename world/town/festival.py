"""Rank-up celebrations (claude/unmapped_town_design.md, 3.7: festivals, "rank-up celebrations").

When the town reaches a new rank (world/town/rank.settle), it throws a party that evening. Every settler who's at
home in town spends the evening of that market day (FROM until midnight) gathered round the waystone instead of
going to the inn, and the town's news tells you it's on. If the rank came too late in the day for a proper evening
(LATE or after), the party is the next evening instead.

Once the party has started, everyone gives you a small gift, and it all comes in one parcel by mail: each settler
brings a few of one town good and a few herbs or ore for your level (GIFT). Kyle: "Parties can give small gifts.
Crafting materials, building materials etc."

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
    """The waystone as a gathering place, wherever it stands now."""
    from world.town.state import get_town
    # one record, moved with the stone: settlers find who's at the same place by identity (settlers._location)
    _SQUARE["x"], _SQUARE["y"] = get_town().waystone_at()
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


#: what each settler brings to the party: (lo, hi) of one town good, and (lo, hi) herbs or ore
GIFT = {"goods": (2, 4), "gathered": (1, 3)}
GOODS = ("town_timber", "town_stone", "town_cloth", "town_iron")


def gifts(clock, party, mail, rng=None):
    """Once a party's started, send its gifts (one parcel from everyone). Returns what was sent, or None."""
    import random
    t = get_town()
    f = t.festival
    if mail is None or not f or f.get("gifted") or not on(clock, t) or not t.settlers:
        return None
    from world.town.errands import _pick_gathered, _parcel
    from world.mail import Letter
    rng = rng or random.Random()
    hero = getattr(party, "player", None) or (getattr(party, "members", None) or [None])[0]
    level = int(getattr(hero, "level", 25) or 25)
    got = {}
    for _rid in sorted(t.settlers):
        g = rng.choice(GOODS)
        got[g] = got.get(g, 0) + rng.randint(*GIFT["goods"])
        pick = _pick_gathered(rng.choice(("herb", "ore")), level, rng.randint(*GIFT["gathered"]), rng)
        if pick:
            got[pick[0]] = got.get(pick[0], 0) + pick[1]
    if f.get("season"):
        body = (f"Everybody brought something for the first evening of {f['season']}, the way we always do. "
                f"It's all in here, from every one of us.")
    else:
        from world.town.rank import name
        body = (f"Everybody brought something to the party, the way you do when a town's done well. "
                f"It's all in here, from every one of us, to say thank you for {t.name} becoming a "
                f"{name(f['rank']).lower()}.")
    mail.deliver(Letter("Your settlers", "From everyone at the party", body=body, goods=_parcel(got),
                        kind="parcel", sent_at=clock))
    f["gifted"] = True
    return got
