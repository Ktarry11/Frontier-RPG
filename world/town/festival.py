"""Rank-up celebrations and the evening of every town event (claude/unmapped_town_design.md, 3.7: festivals,
"rank-up celebrations"; the calendar of events is world/town/events.py).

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
# a loose crowd two tiles apart, so nobody's drawn on top of anybody (Kyle, 18 Dec 2026)
SPOTS = [(-2, 2), (2, 2), (0, 3), (-4, 2), (4, 2), (-2, 4), (2, 4), (-4, 4), (4, 4), (0, 5), (-6, 3), (6, 3),
         (-2, 6), (2, 6), (-6, 5), (6, 5), (-4, 6), (4, 6), (0, 7), (-8, 3), (8, 3), (-8, 5), (8, 5), (-2, 8), (2, 8),
         (-6, 7), (6, 7), (-4, 8), (4, 8), (0, 9), (-8, 7)]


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
    when = "tonight" if hour < LATE else "tomorrow evening"
    if f.get("host"):
        from world.town.hosted import news
        return news(f["host"], f["kind"], when, t)
    from world.town.rank import name
    return (f"The town's celebrating becoming a {name(f['rank']).lower()} {when}. Everyone will be gathered round "
            f"the waystone from the early evening.")


def on(at, state=None):
    """Is the party on at this market hour?"""
    t = state or get_town()
    f = t.festival
    if not f or f.get("day") is None:
        return False
    if f.get("event"):
        from world.town.events import get as _event
        if (_event(f["event"]) or {}).get("place") != "square":
            return False                   # an evening at the inn: settlers are there anyway (world/town/events.py)
    day, hour = divmod(float(at), 24.0)
    return int(day) == int(f["day"]) and hour >= FROM


#: what each settler brings to the party: (lo, hi) of one town good, and (lo, hi) herbs or ore
GIFT = {"goods": (2, 4), "gathered": (1, 3)}
GOODS = ("town_timber", "town_stone", "town_cloth", "town_iron")


def gifts(clock, party, mail, rng=None):
    """Once a party or an event has started, send its gifts (one parcel from everyone). Returns what was sent, or None.
    An event sends what its 'parcel' says (data/town/events.json), and some send nothing."""
    import random
    t = get_town()
    f = t.festival
    if mail is None or not f or f.get("gifted") or not t.settlers:
        return None
    day, hour = divmod(float(clock), 24.0)
    if f.get("day") is None or int(day) != int(f["day"]) or hour < FROM:
        return None
    from world.town.errands import _pick_gathered, _parcel
    from world.mail import Letter
    rng = rng or random.Random()
    hero = getattr(party, "player", None) or (getattr(party, "members", None) or [None])[0]
    level = int(getattr(hero, "level", 25) or 25)
    if f.get("event"):
        from world.town.events import get as _event
        e = _event(f["event"]) or {}
        spec = e.get("parcel")
        if not spec:
            f["gifted"] = True
            return None
        from world.town.events import text as _text
        from world.town.seasons import cal as _cal
        body = _text(f["event"], _cal(f["day"], t)).get("gift") or "Everyone in town put something in this parcel for you."
    else:
        spec = {"goods": True, "gathered": {"herb": list(GIFT["gathered"]), "ore": list(GIFT["gathered"])},
                "one_gathered": True}
        if f.get("host"):
            # A SETTLER'S PARTY (world/town/hosted.py): their toast is the letter, and everybody's gifts are in it
            from world.town.hosted import toast
            body = ("I wrote down what I said tonight, in case you missed any of it, and because I meant every "
                    "word.\n\n\"" + (toast(f["host"], f["kind"]) or "") + "\"\n\nEveryone who came put something "
                    "in this parcel for you.")
        elif f.get("rank"):
            from world.town.rank import name
            # plain words (Kyle, 18 Dec 2026: "mailbox text is weird")
            body = (f"{t.name} is a {name(f['rank']).lower()} now, so we threw it a party. Everyone in town put "
                    f"something in this parcel for you, to say thank you for getting us this far.")
        else:                              # a season's festival planned by an older save
            body = "It's the first evening of the season, so everyone in town put something in this parcel for you."
    got = {}
    goods = spec.get("goods")
    kinds = dict(spec.get("gathered") or {})
    for _rid in sorted(t.settlers):
        if goods:
            g = rng.choice(list(goods) if isinstance(goods, list) else GOODS)
            got[g] = got.get(g, 0) + rng.randint(*GIFT["goods"])
        picks = [rng.choice(sorted(kinds))] if spec.get("one_gathered") and kinds else sorted(kinds)
        for kind in picks:
            pick = _pick_gathered(kind, level, rng.randint(*kinds[kind]), rng)
            if pick:
                got[pick[0]] = got.get(pick[0], 0) + pick[1]
    parcel = _parcel(got)
    dish = _dish(spec, level, rng)
    if dish is not None:
        from world.market import goods as G
        parcel.append(G.pack(dish))
        got[dish.consumable_id] = dish.quantity
    if not parcel:
        f["gifted"] = True
        return None
    sender, subject = "Your settlers", ("From everyone at the party" if not f.get("event") else
                                        f"From everyone at {_title(f)}")
    if f.get("host"):
        from world.town.hosted import letter_subject
        from world.bond_manager import get_bond_manager
        sender = get_bond_manager().name_of(f["host"]) or sender
        subject = letter_subject(f["host"], f["kind"])
    mail.deliver(Letter(sender, subject, body=body, goods=parcel, kind="parcel", sent_at=clock))
    f["gifted"] = True
    return got


def _title(f):
    from world.town.events import get as _event
    return (_event(f.get("event")) or {}).get("name", "the party")


def _dish(spec, level, rng):
    """The best of the event's dishes your level can eat, as a stack, or None."""
    ids = spec.get("dish") or []
    if not ids:
        return None
    from entities.consumable_manager import get_consumable_manager
    cm = get_consumable_manager()
    best = None
    for cid in ids:
        c = cm.get_consumable(cid, 1)
        if c is not None and int(getattr(c, "required_level", 1) or 1) <= level:
            if best is None or c.required_level >= best.required_level:
                best = c
    if best is None:
        return None
    best.quantity = rng.randint(*(spec.get("dish_n") or [4, 6]))
    return best
