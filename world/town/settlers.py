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


def is_home(item_id):
    """A home a settler can live in: the cabin, the house, and every home of round 2 (any style, any size). The manor
    is the biggest and it's yours alone (Kyle, 12 Dec 2026)."""
    if item_id in HOMES:
        return True
    from world.town.catalog import get
    return (get(item_id) or {}).get("kind") == "home"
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
    from world.town.house import is_house          # your own house is never offered to anybody
    return sorted((r for r in t.placed if is_home(r["item"]) and _status(r) == "done" and not is_house(r, t)),
                  key=lambda r: r["uid"])


def home_of(rid, state=None):
    t = state or get_town()
    s = t.settlers.get(rid)
    if not s:
        return None
    return next((r for r in t.placed if r["uid"] == s["home"]), None)


def lived_in(uid, state=None):
    """Somebody lives here: a settler, or townsfolk (world/town/townsfolk.py)."""
    t = state or get_town()
    return any(s["home"] == uid for s in t.settlers.values()) or any(f["home"] == uid for f in t.folk)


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
    for f in t.folk:
        if f["home"] in ignore:
            continue
        r = next((p for p in t.placed if p["uid"] == f["home"]), None)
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
        # recruits come first (Kyle, 12 Dec 2026): the newest townsperson moves on to make room
        from world.town.townsfolk import make_room
        home = make_room(_name(rid), t)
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
    from world.town.state import own_town
    return rid in own_town().errands


#: A SETTLER'S DAY (design 3.7: "morning work, midday market, evening inn, night at home"), by market hour. Where
#: there's no work, market or inn to go to, they stay home.
DAY = [(6, 13, "work"), (13, 17, "market"), (18, 23, "inn")]
#: where people gather round a building, relative to the middle of its base (the doorstep first)
#: Two tiles apart, and clear of the building's own worker by its door (townsfolk.WORK_SPOTS): a sprite is wider than a
#: tile, so one apart drew them on top of each other (Kyle, 18 Dec 2026: "gather by market shouldnt mean to overlap")
SPOTS = [(-2, 3), (2, 3), (0, 4), (-4, 3), (4, 3), (-2, 5), (2, 5), (-5, 1), (5, 1), (0, 6), (-4, 5), (4, 5),
         (-6, 3), (6, 3)]


def _now(at=None):
    from world.town.works import now
    return float(now() if at is None else at)


def _hour(at=None):
    return _now(at) % 24.0


def place_of(rid, at=None, state=None):
    """The building they're at right now, and why: (record, "home" | "work" | "market" | "inn" | "festival")."""
    t = state or get_town()
    home = home_of(rid, t)
    if home is None:
        return None, None
    from world.town import festival
    if festival.on(_now(at), t):              # a rank-up party: everyone round the waystone
        return festival.square(), "festival"
    h = _hour(at)
    for start, end, what in DAY:
        if start <= h < end:
            if what == "work":
                from world.town.production import job_of
                job = job_of(rid, t)
                if job is not None:
                    return job, "work"
            else:
                from world.town.catalog import kind_of
                from world.town.works import status
                spots = sorted((r for r in t.placed if kind_of(r["item"]) == what and status(r) == "done"),
                               key=lambda r: r["uid"])
                if spots:
                    return spots[0], what
            break
    return home, "home"


def _free(t, wx, wy, taken):
    from world.town.build import occupied, _reserved
    from world.town.town_map import to_map
    m = to_map(wx, wy)
    from world.town.roads import is_water
    return (t.is_open(wx, wy) and not is_water(t, wx, wy) and m not in taken and m not in occupied(t)
            and m not in _reserved(t))


_LOC = {"key": None, "where": {}}


def location(rid, at=None):
    """(zone, x, y) on the town map, or None if they don't live in town or are out on an errand. Where they stand
    follows their day (place_of); people at the same building spread round it rather than stand on each other.

    Asked every frame for every recruit (world/recruit_manager.current_location), so answers are kept until the
    market clock moves on a tenth of an hour or the town changes."""
    t = get_town()
    if rid not in t.settlers:
        return None
    from world.town.works import now
    when = float(now() if at is None else at)
    key = (round(when, 1), id(t), t._next_uid, len(t.placed), tuple(sorted(t.settlers)), tuple(sorted(t.errands)),
           sum(1 for r in t.placed if r.get("plan") or r.get("done_at") is not None),
           tuple((r["uid"], r["x"], r["y"]) for r in t.placed), str(t.festival))
    if _LOC["key"] != key:
        _LOC["key"], _LOC["where"] = key, {}
    if rid not in _LOC["where"]:
        _LOC["where"][rid] = _location(rid, when)
    return _LOC["where"][rid]


def _location(rid, at):
    t = get_town()
    if rid in t.errands:
        return None
    rec, why = place_of(rid, at, t)
    if rec is None:
        return None
    from world.town.town_map import TOWN_ZONE, to_map
    if why == "home":
        x, y = to_map(*door(rec))
        return TOWN_ZONE, x, y
    # everyone at this building right now, in a fixed order, each on the next free spot round it
    here = sorted(r for r in t.settlers if r not in t.errands and place_of(r, at, t)[0] is rec)
    # INSIDE: the inn of an evening and their work in the morning are spent indoors when the building has an inside
    # (world/town/interiors.py; Kyle: "we can have NPCs inside the inn and tavern too"). The building's own worker
    # (a townsperson) keeps the first spot, by the counter.
    from world.town import interiors as _rooms
    if why in ("inn", "work") and _rooms.enterable(rec):
        spots = _rooms.people_spots(rec, t)
        i = here.index(rid) + 1 if rid in here else 1
        if i < len(spots):
            return (_rooms.zone_name(rec["uid"]),) + tuple(spots[i])
    taken = set()
    from world.town import festival
    ring = festival.SPOTS if why == "festival" else SPOTS
    for who in here:
        for dx, dy in ring:
            wx, wy = rec["x"] + dx, rec["y"] + dy
            if _free(t, wx, wy, taken):
                taken.add(to_map(wx, wy))
                if who == rid:
                    x, y = to_map(wx, wy)
                    return TOWN_ZONE, x, y
                break
    x, y = to_map(*door(home_of(rid, t)))
    return TOWN_ZONE, x, y


def five_home(state=None):
    """True when the five's own town lines may play (Kyle, 12 Dec 2026: "Ensure my group has generic lines but also
    special lines if I knock on the barrel in orgrimmar"): the lock is open (world/five_lock.py) AND all four of them
    live in town, so it's still only ever all five together. Locked, the four and Rafa say only their generic lines,
    which are written to be right for anybody's game."""
    try:
        from world.five_lock import unlocked
        if not unlocked():
            return False
        from world.bond_manager import get_bond_manager
        four = get_bond_manager().rel.groups.five_cast()
    except Exception:                                   # noqa: BLE001
        return False
    t = state or get_town()
    return bool(four) and all(r in t.settlers for r in four)


def talk(rid):
    """What they say when you visit them at home: the move-in talk once, then their home lines in turn. With the five
    together (five_home), the five's own lines join their pool and their Sworn line becomes the special one."""
    t = get_town()
    s = t.settlers.get(rid)
    words = lines().get(rid)
    if not s or not words:
        return None
    if not s.get("met"):
        s["met"] = True
        return words["move_in"]
    special = words.get("five") if words.get("five") and five_home(t) else None
    pool = list((special or {}).get("home", [])) + list(words.get("home", []))
    b = _bond(rid)
    sworn = (special or {}).get("sworn_home") or words.get("sworn_home")
    if b is not None and b.stage >= SWORN and sworn:
        pool.append(sworn)
    if not pool:
        return None
    s["said"] = int(s.get("said", 0)) + 1
    if s["said"] % 2 == 0:            # an unhappy settler tells you what's wrong every other visit
        from world.town.happiness import complaint
        moan = complaint(rid, t)
        if moan:
            return moan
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
