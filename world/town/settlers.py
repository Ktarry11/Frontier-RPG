"""Recruits who move into your town (claude/unmapped_town_design.md, section 4).

WHO. Any recruit at Friend or better, once their town lines are written (data/town/settlers.json). Kyle: "Some ask
you themselves, and shy ones wait to be invited." The warm ones (warmth 1.0 or more) write to you when they reach
Friend and you've got a town; everyone else waits until you offer. Either way, you offer in person, from their talk
screen ("Offer a home"), wherever they are.

WHERE THEY LIVE. Every finished cabin or house is a home for one settler, given out in the order they were built.
Your own tent and manor are yours. A settler stands on their doorstep (the tile below the middle of the building's
base) when they aren't out with you or meeting you somewhere, and their talk screen there gives their move-in talk the
first time and their home lines after that. They can still join the party straight from town.

A home with somebody in it can't be removed (or undone away), and nothing can be built on a settler's doorstep.
"""
import json
from pathlib import Path

from world.town.state import get_town

DATA = Path(__file__).resolve().parents[2] / "data" / "town" / "settlers.json"
#: buildings a settler can live in, one each
HOMES = ("cabin", "house")
#: warmth at or above this and they ask you themselves, by letter
ASKS_AT = 1.0
FRIEND = 3                          # bond stage index (world/bond_manager.STAGES)
SWORN = 4

_LINES = None


def lines():
    global _LINES
    if _LINES is None:
        try:
            _LINES = json.loads(DATA.read_text(encoding="utf-8")).get("settlers", {})
        except (OSError, ValueError):
            _LINES = {}
    return _LINES


def _bond(rid):
    from world.bond_manager import get_bond_manager
    return get_bond_manager().get(rid)


def _status(rec):
    from world.town.works import status
    return status(rec)


# ------------------------------------------------------------------ homes
def homes(state=None):
    """Finished cabins and houses, oldest first."""
    t = state or get_town()
    return sorted((r for r in t.placed if r["item"] in HOMES and _status(r) == "done"), key=lambda r: r["uid"])


def home_of(rid, state=None):
    t = state or get_town()
    s = t.settlers.get(rid)
    if not s:
        return None
    return next((r for r in t.placed if r["uid"] == s["home"]), None)


def lived_in(uid, state=None):
    t = state or get_town()
    return any(s["home"] == uid for s in t.settlers.values())


def free_home(state=None):
    t = state or get_town()
    return next((r for r in homes(t) if not lived_in(r["uid"], t)), None)


def door(rec):
    """World tile on a home's doorstep: just below the middle of its base."""
    return rec["x"], rec["y"] + 1


def doors(state=None, ignore=()):
    """{world doorstep tile} of every lived-in home, bar the uids in ignore."""
    t = state or get_town()
    out = set()
    for s in t.settlers.values():
        if s["home"] in ignore:
            continue
        r = next((p for p in t.placed if p["uid"] == s["home"]), None)
        if r is not None:
            out.add(door(r))
    return out


# ------------------------------------------------------------------ moving in
def settled(rid):
    return rid in get_town().settlers


def can_settle(rid):
    """True if the town's there, their lines are written, they're a Friend and they don't live there already."""
    t = get_town()
    b = _bond(rid)
    return bool(t.founded and rid in lines() and b is not None and b.stage >= FRIEND and rid not in t.settlers)


def offer(rid, clock=0.0):
    """Offer them a home. (moved_in, what they say)."""
    if not can_settle(rid):
        return False, ""
    t = get_town()
    home = free_home(t)
    if home is None:
        return False, lines()[rid]["no_room"]
    t.settlers[rid] = {"home": home["uid"], "since": float(clock), "met": False, "said": 0}
    t.news.append(f"{_name(rid)} has moved into a {home['item']} in town.")
    from world.town.rank import settle as _rank_up
    if _rank_up(t):
        try:                                  # new land: redraw the town now, not at the next market hour
            from world.market.market import _LIVE
            from world import town as _town
            _town.install(_LIVE.get("zone_manager"))
        except Exception:                     # noqa: BLE001
            pass
    return True, lines()[rid]["yes"]


def leave(rid):
    """They move out (a test hook for now; nobody leaves on their own)."""
    get_town().errands.pop(rid, None)
    return get_town().settlers.pop(rid, None) is not None


def out_on_errand(rid):
    return rid in get_town().errands


def location(rid):
    """(zone, x, y) on the town map, or None if they don't live in town or are out on an errand."""
    if rid in get_town().errands:
        return None
    home = home_of(rid)
    if home is None:
        return None
    from world.town.town_map import TOWN_ZONE, to_map
    x, y = to_map(*door(home))
    return TOWN_ZONE, x, y


def talk(rid):
    """What they say when you visit them at home: the move-in talk once, then their home lines in turn."""
    t = get_town()
    s = t.settlers.get(rid)
    words = lines().get(rid)
    if not s or not words:
        return None
    if not s.get("met"):
        s["met"] = True
        return words["move_in"]
    pool = list(words.get("home", []))
    b = _bond(rid)
    if b is not None and b.stage >= SWORN and words.get("sworn_home"):
        pool.append(words["sworn_home"])
    if not pool:
        return None
    s["said"] = int(s.get("said", 0)) + 1
    return pool[(s["said"] - 1) % len(pool)]


def _name(rid):
    from world.bond_manager import get_bond_manager
    return get_bond_manager().name_of(rid)


# ------------------------------------------------------------------ the warm ones write first
def asks(rid):
    b = _bond(rid)
    words = lines().get(rid) or {}
    return bool(b is not None and words.get("ask_body") and b.dial("warmth") >= ASKS_AT)


def post_asks(clock, mail):
    """Post a letter from each warm Friend who'd like to move in. Once each, never while they're with you."""
    t = get_town()
    if mail is None or not t.founded:
        return []
    from world.mail import Letter
    sent = []
    for rid, words in lines().items():
        if rid in t.asked or not asks(rid) or not can_settle(rid):
            continue
        b = _bond(rid)
        if b.in_party:
            continue
        mail.deliver(Letter(_name(rid), words["ask_subject"], body=words["ask_body"], kind="letter",
                            sent_at=clock, sender_kind="recruit"))
        t.asked.append(rid)
        sent.append(rid)
    return sent
