"""Faction dailies: a faction's own giver hands out a few repeatable jobs a day, out of a bigger pool, and they pay
reputation (Kyle, 10 Dec 2026, on the sea: "Faction givers, pay rep").

Unlike a callboard (world/callboard.py), which pays gold and Waymarks and never standing, these are ordinary quests
from an ordinary person: a quest with a "faction_daily" block is one of them.

    "faction_daily": {"faction": "deepcallers", "giver": "pw_tide_captain", "kind": "naga"}

THE DAY is the callboard's (the market's 24-hour day). A giver shows SHOWN of their pool each day, picked from a seed
of the day and the giver, so every save sees the same offers on the same day. Each one can be handed in once a day,
and they turn over with the board. Their standing comes from the faction's quest_rep capstones (data/factions), the
gold from the quest. The giver wears blue markers, like a board.
"""
import random
import zlib

SHOWN = 4
#: A WEEKLY ("weekly": true in the block): the leviathans' hunts (tools/build_leviathan_raids.py; Kyle, 11 Dec 2026:
#: "Make leviathan raid level perhaps"). Always on offer, never part of the day's pick, and once a week, not once a day.
WEEK_DAYS = 7


def is_weekly(quest):
    return bool(info(quest).get("weekly"))


def _week(d=None):
    return (_day() if d is None else d) // WEEK_DAYS


def info(quest):
    fd = getattr(quest, "faction_daily", None)
    if fd is None and isinstance(quest, dict):
        fd = quest.get("faction_daily")
    return fd or {}


def _day():
    from world import callboard as _cb
    return _cb.day()


def _pools(qm):
    """{giver: [their faction dailies, in a fixed order]}, worked out once per quest manager: the markers ask this
    for every person on screen, every frame."""
    cache = getattr(qm, "_faction_daily_pools", None)
    if cache is None or cache[0] != len(qm.quests):
        pools = {}
        weekly = {}
        for qid, q in qm.quests.items():
            g = info(q).get("giver")
            if g:
                (weekly if is_weekly(q) else pools).setdefault(g, []).append(qid)
        for g in weekly:
            pools.setdefault(g, [])
        cache = (len(qm.quests), {g: sorted(v) for g, v in pools.items()}, {},
                 {g: sorted(v) for g, v in weekly.items()})
        qm._faction_daily_pools = cache
    return cache


def pool(qm, giver):
    """Every faction daily this giver has, in a fixed order."""
    return list(_pools(qm)[1].get(giver, ()))


def is_giver(qm, npc_id):
    return npc_id in _pools(qm)[1]


def today(qm, giver, on_day=None):
    d = _day() if on_day is None else on_day
    memo = _pools(qm)[2]
    key = (giver, d)
    if key not in memo:
        ids = pool(qm, giver)
        rng = random.Random(zlib.crc32(f"faction_daily:{giver}:{d}".encode("utf-8")))
        memo[key] = frozenset(rng.sample(ids, min(SHOWN, len(ids))))
    return set(memo[key]) | set(_pools(qm)[3].get(giver, ()))


def done_today(qm, quest_id, on_day=None):
    d = _day() if on_day is None else on_day
    rec = (getattr(qm, "daily_done", {}) or {}).get(quest_id)
    if not (isinstance(rec, (list, tuple)) and len(rec) == 2):
        return False
    q = (getattr(qm, "quests", {}) or {}).get(quest_id)
    if q is not None and is_weekly(q):
        return _week(int(rec[0])) == _week(d)
    return int(rec[0]) == d


def why_not(qm, quest):
    """Why this faction daily can't be taken right now, or None if it can."""
    fd = info(quest)
    if not fd:
        return None
    if quest.quest_id not in today(qm, fd.get("giver")):
        return "That isn't wanted today."
    if done_today(qm, quest.quest_id):
        if is_weekly(quest):
            return "You've done that this week. It'll be back when the week turns over."
        return "You've done that one today. There'll be new work tomorrow."
    return None


def on_turned_in(qm, quest):
    if not info(quest):
        return
    if getattr(qm, "daily_done", None) is None:
        qm.daily_done = {}
    qm.daily_done[quest.quest_id] = [_day(), 1]
