"""Settlers talking to each other in your town (claude/unmapped_town_design.md 3.7: settlers "talk to each other, so
friendships and rivalries show").

While you're in town, every EVERY seconds or so the town looks for settlers gathered at the same place (the inn of an
evening, the market stall at midday, the waystone at a festival, the same workplace in the morning) and lets two of
them have a beat: the same conversations they have on the road (world/relationship_manager.py), picked by how they
get on, including the next step of a pair's own story when it's due. It shows in the banter panel like any beat, and
it counts: living together, they get to know each other, warm to each other or grate.

Settlers who've never shared the road meet here first: the first time a gathering has people who haven't met,
they introduce themselves, as they would on an outing.

Nobody who's out with you or away on an errand is part of it, and nothing happens while a beat is already waiting.
"""
from world.town.state import get_town

EVERY = 40.0
_STATE = {"since": 0.0}


def gatherings(at=None, state=None):
    """{place uid: [recruit ids]} of settlers gathered at the same building right now, two or more to a place."""
    t = state or get_town()
    from world.town.settlers import place_of
    from world.bond_manager import get_bond_manager
    bm = get_bond_manager()
    out = {}
    for rid in sorted(t.settlers):
        if rid in t.errands:
            continue
        b = bm.get(rid)
        if b is not None and b.in_party:
            continue
        rec, why = place_of(rid, at, t)
        if rec is None or why == "home":
            continue                      # at home on their own doorstep: nobody to talk to
        out.setdefault(rec["uid"], []).append(rid)
    return {k: v for k, v in out.items() if len(v) >= 2}


def tick(dt, in_town, state=None, rng=None):
    """Called every frame from the overworld. Returns the place uid a beat was set up at, or None."""
    if not in_town:
        _STATE["since"] = 0.0
        return None
    _STATE["since"] += dt
    if _STATE["since"] < EVERY:
        return None
    _STATE["since"] = 0.0
    t = state or get_town()
    if not t.founded:
        return None
    from world.bond_manager import get_bond_manager
    rel = get_bond_manager().rel
    if rel.queue:
        return None                       # something's already waiting to be said
    groups = gatherings(None, t)
    if not groups:
        return None
    import random
    r = rng or random
    # TODAY'S EVENT (world/town/events.py): in the evening, somebody at the gathering says one of its lines, half the
    # time, before anybody gets on with their own conversations
    said = _host_line(groups, t, r) or _event_line(groups, t, r)
    if said:
        return said
    # THE FIVE IN TOWN: with the lock open and all four gathered in one place of an evening, their own story scenes
    # and small chats play there, at most once a market day (world/group_dynamics.py _the_five; world/five_lock.py)
    got = _five_evening(groups, t)
    if got:
        return got
    uid = r.choice(sorted(groups))
    ids = [i for i in groups[uid] if i in rel.traits]
    if len(ids) < 2:
        return None
    before = len(rel.queue)
    if any(not rel.rel(a, b).met_said for a, b in rel.pairs_in(ids)):
        rel._introductions(ids)           # neighbours who've never shared the road meet here first
        if len(rel.queue) > before:
            return uid
    rel._sig_or_ambient(ids, 1.0)
    return uid if len(rel.queue) > before else None


def _five_evening(groups, t):
    from world.town.settlers import five_home
    from world.town.works import now
    if not five_home(t):
        return None
    hour = now() % 24
    day = int(now() // 24)
    if not (17 <= hour < 24) or _STATE.get("five_day") == day:
        return None
    from world.bond_manager import get_bond_manager
    gd = get_bond_manager().rel.groups
    four = set(gd.five_cast())
    for uid, ids in sorted(groups.items()):
        if four <= set(ids):
            if gd._the_five(ids, "rest", force=True):
                _STATE["five_day"] = day
                return uid
    return None


def _host_line(groups, t, r):
    """A settler's own party (world/town/hosted.py): once it's started, the host gives their toast, first; after that,
    half the time, a guest says one of the party's lines about them (never the same one twice). Returns the place uid,
    or None."""
    from world.town import festival, hosted
    from world.town.works import now
    f = t.festival
    if not f or not f.get("host") or not festival.on(now(), t):
        return None
    host, kind = f["host"], f["kind"]
    sq = festival.square()
    from world.town.settlers import place_of
    from world.banter_manager import get_banter_manager
    from world.bond_manager import get_bond_manager
    names = get_bond_manager().name_of
    for uid, ids in sorted(groups.items()):
        rec, _why = place_of(ids[0], None, t)
        if rec is not sq:
            continue
        key = (int(f["day"]), host, kind)
        if _STATE.get("host_party") != key:
            _STATE["host_party"], _STATE["host_said"] = key, set()
            get_banter_manager().say(host, names(host), f"\"{hosted.toast(host, kind)}\"")
            return uid
        if r.random() >= 0.5:
            return None
        first = (names(host) or "").split()[0] or "our host"
        pool = [ln for ln in hosted.guest_lines(kind) if ln not in _STATE["host_said"]]
        guests = [i for i in ids if i != host]
        if not pool or not guests:
            return None
        line = r.choice(pool)
        _STATE["host_said"].add(line)
        rid = r.choice(sorted(guests))
        get_banter_manager().say(rid, names(rid), f"\"{line.replace('{host}', first)}\"")
        return uid
    return None


def _event_line(groups, t, r):
    """Half the time on an event's evening, a settler at its gathering says one of its lines (never the same one twice
    in a day). Returns the place uid it was said at, or None."""
    from world.town import events
    from world.town.works import now
    got = events.today(None, t)
    if not got or now() % 24 < 17 or r.random() >= 0.5:
        return None
    eid, e = got
    from world.town.festival import square
    from world.town.settlers import place_of
    want_inn = e.get("place") == "inn"
    for uid, ids in sorted(groups.items()):
        rec, _why = place_of(ids[0], None, t)
        at_square = rec is not None and rec is square()
        if want_inn == at_square:
            continue
        day = int(now() // 24)
        if _STATE.get("event_day") != day:
            _STATE["event_day"], _STATE["event_said"] = day, set()
        from world.town.seasons import cal as _cal
        pool = [ln for ln in events.lines(eid, _cal(day, t)) if ln not in _STATE["event_said"]]
        if not pool:
            return None
        line = r.choice(pool)
        rid = r.choice(sorted(ids))
        _STATE["event_said"].add(line)
        from world.banter_manager import get_banter_manager
        from world.bond_manager import get_bond_manager
        get_banter_manager().say(rid, get_bond_manager().name_of(rid), f"\"{line}\"")
        return uid
    return None
