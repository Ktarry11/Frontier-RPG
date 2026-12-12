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
