"""Would-be settlers who come to look round the town.

While the town has a home standing empty, a Friend who doesn't live there yet may come for the day to see it. Each
market day up to MAX of them come, picked afresh each day, and they stay from ARRIVE until LEAVE round the inn (or the
waystone, before there's an inn). Talking to one there is their usual talk screen, so you can offer them the empty
home on the spot ("Offer a home", ui/screens/recruit_dialog_screen.py).

While they're visiting they aren't standing where you'd normally find them. Nobody comes who's with you, waiting for
you at an inn, or already living in town, and nobody comes when there's no empty home to show them.
"""
import random

from world.town.state import get_town

MAX = 2
ARRIVE = 9
LEAVE = 20
#: where they stand round the inn or the waystone, a little apart from the settlers (nearest first)
SPOTS = [(-3, 3), (3, 3), (-4, 2), (4, 2), (-2, 4), (2, 4), (-5, 1), (5, 1), (0, 5), (-4, 4), (4, 4)]

_CACHE = {"key": None, "who": []}


def _now(at=None):
    from world.town.works import now
    return float(now() if at is None else at)


def _bond(rid):
    from world.bond_manager import get_bond_manager
    return get_bond_manager().get(rid)


def _could_come(rid, t):
    from world.town.settlers import FRIEND, lines
    if rid in t.settlers or rid not in lines():
        return False
    b = _bond(rid)
    if b is None or b.stage < FRIEND or b.in_party:
        return False
    inv = getattr(b, "invite", None)
    return not (inv and inv.get("state") == "waiting")


def today(day=None, state=None):
    """Who's come to look round on this market day (recruit ids, in a fixed order)."""
    t = state or get_town()
    if not t.founded:
        return []
    from world.town.settlers import free_home
    if free_home(t) is None:
        return []
    d = int(_now() // 24) if day is None else int(day)
    from world.town.settlers import lines
    key = (d, id(t), tuple(sorted(t.settlers)), len(t.placed))
    if _CACHE["key"] != key:
        pool = sorted(rid for rid in lines() if _could_come(rid, t))
        rng = random.Random(d * 7919 + 17)
        _CACHE["key"], _CACHE["who"] = key, sorted(rng.sample(pool, min(MAX, len(pool))))
    return [rid for rid in _CACHE["who"] if _could_come(rid, t)]


def _host(t):
    """Where they gather: the first inn, or the waystone."""
    from world.town.catalog import kind_of
    from world.town.works import status
    inns = sorted((r for r in t.placed if kind_of(r["item"]) == "inn" and status(r) == "done"), key=lambda r: r["uid"])
    if inns:
        return inns[0]
    from world.town.festival import square
    return square()


def location(rid, at=None):
    """(zone, x, y) on the town map if they're visiting right now, else None."""
    t = get_town()
    when = _now(at)
    if not (ARRIVE <= when % 24.0 < LEAVE):
        return None
    who = today(int(when // 24), t)
    if rid not in who:
        return None
    from world.town.settlers import _free, location as settler_at
    from world.town.town_map import TOWN_ZONE, to_map
    host = _host(t)
    taken = set()
    for s in t.settlers:
        at_ = settler_at(s, when)
        if at_ is not None:
            taken.add((at_[1], at_[2]))
    for guest in who:
        for dx, dy in SPOTS:
            wx, wy = host["x"] + dx, host["y"] + dy
            if _free(t, wx, wy, taken):
                taken.add(to_map(wx, wy))
                if guest == rid:
                    x, y = to_map(wx, wy)
                    return TOWN_ZONE, x, y
                break
    return None


def news(clock, state=None):
    """Tell the town once a day who's come, when they arrive."""
    t = state or get_town()
    day, hour = divmod(float(clock), 24.0)
    day = int(day)
    if hour < ARRIVE or hour >= LEAVE or t.guest_day == day:
        return None
    who = today(day, t)
    if not who:
        return None
    t.guest_day = day
    from world.bond_manager import get_bond_manager
    names = [get_bond_manager().name_of(r) for r in who]
    if len(names) == 1:
        return f"{names[0]} has come to look round the town. They're by the {_where(t)} until the evening."
    return f"{names[0]} and {names[1]} have come to look round the town. They're by the {_where(t)} until the evening."


def _where(t):
    return "waystone" if _host(t)["uid"] == -1 else "inn"
