"""Townsfolk: people who aren't recruits and move into your town (claude/unmapped_town_design.md 3.7, "would-be
settlers (non-recruit NPCs such as bakers, guards and children)").

Kyle's calls, 12 Dec 2026:
  * both kinds of visitor stay: Friends still come to look round (world/town/guests.py), and townsfolk families come too;
  * recruits come first: when a recruit needs a home and there's none free, the newest family moves on to make room;
  * a family's grown-up works a building (a baker at the bakery, a guard at the barracks) and it counts like a
    settler's work where the building makes something (production.WORKED);
  * they have short chats, written by trade (data/town/townsfolk.json);
  * the ones whose trade has supplies keep a shop while they're at work (vendors): thread and dye from the weaver,
    spices from the cook, flux, settings and rods from the smith, vials from the healer, and a general store at the
    market stall;
  * no children (Kyle: "Actually no kids"). Nobody walks.
They don't count towards rank. They pay a little rent (FOLK_RENT, under the same cap as everyone else's).

HOW THEY COME. From FROM_RANK, on any market day a family comes to look round if a home stands empty and there's a
building of some trade with nobody working it (it was once a week, on CALL_DAY, until 18 Dec 2026). They stand by the inn or the waystone from
ARRIVE to LEAVE, and you can talk to them. If the home and the work are still free when the day's over, they move
in, and the town's news says so. If not, they move on.

WHERE THEY STAND. At work from WORK[0] to WORK[1], and on their doorstep otherwise.
"""
import json
import random
from pathlib import Path

from world.town.state import get_town

DATA = Path(__file__).resolve().parents[2] / "data" / "town" / "townsfolk.json"
FROM_RANK = 2
WEEK = 7
CALL_DAY = 4
ARRIVE, LEAVE = 9, 20
WORK = (6, 17)
#: copper per hero level a day, per family
FOLK_RENT = 3
#: around a workplace or a home, relative to the middle of the base; the doorstep is (0, 1)
#: the innkeeper keeps the inn open into the night, when the town's in it
INN_HOURS = (10, 24)
WORK_SPOTS = [(1, 1), (-1, 1), (2, 1), (-2, 1), (0, 2), (2, 2), (-2, 2), (3, 1), (-3, 1)]
CALL_SPOTS = [(5, 2), (-5, 2), (5, 3), (-5, 3), (6, 1), (-6, 1)]

MEN = ["Aldric", "Bram", "Cedric", "Corwin", "Dunstan", "Edric", "Fenwick", "Garrett", "Halden", "Jory", "Merrick",
       "Osric", "Perrin", "Roderick", "Tobin", "Wendel", "Alden", "Brannoc"]
WOMEN = ["Adela", "Brenna", "Cora", "Elsbeth", "Greta", "Hilde", "Isolde", "Junia", "Linnea", "Maren", "Nessa",
         "Odette", "Rowena", "Tamsin", "Wilda", "Elowen", "Maud", "Sabine"]
SURNAMES = ["Ashby", "Barrow", "Coombe", "Dunmore", "Fairweather", "Greenholt", "Hatch", "Kettering", "Marlowe",
            "Northcott", "Pennywhistle", "Redfern", "Thatcher", "Underhill", "Wexley", "Whitlock", "Brightwater",
            "Cobbleworth", "Hollins", "Mossgrove"]

_DATA = None


def data():
    global _DATA
    if _DATA is None:
        try:
            _DATA = json.loads(DATA.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _DATA = {"trades": {}}
    return _DATA


def trades():
    return data().get("trades", {})


def _now(at=None):
    from world.town.works import now
    return float(now() if at is None else at)


def _rec(t, uid):
    return next((r for r in t.placed if r["uid"] == uid), None)


# ------------------------------------------------------------------ who works where
def _workplaces(trade, t):
    from world.town.catalog import kind_of
    from world.town.works import status
    kinds = trades()[trade]["works"]
    return sorted((r for r in t.placed if kind_of(r["item"]) in kinds and status(r) == "done"), key=lambda r: r["uid"])


def jobs(state=None):
    """{family id: building uid}: each family's grown-up at a building of their trade, after the settlers have picked
    theirs (recruits come first)."""
    t = state or get_town()
    from world.town.production import jobs as settler_jobs
    taken = set(settler_jobs(t).values())
    out = {}
    for f in t.folk:
        if f["trade"] not in trades():
            continue
        spot = next((r for r in _workplaces(f["trade"], t) if r["uid"] not in taken), None)
        if spot is not None:
            out[f["id"]] = spot["uid"]
            taken.add(spot["uid"])
    return out


def open_trades(state=None):
    """Trades with a building standing and nobody working it."""
    t = state or get_town()
    from world.town.production import jobs as settler_jobs
    taken = set(settler_jobs(t).values()) | set(jobs(t).values())
    return [k for k in sorted(trades()) if any(r["uid"] not in taken for r in _workplaces(k, t))]


# ------------------------------------------------------------------ homes
def homes_held(state=None):
    t = state or get_town()
    return {f["home"] for f in t.folk}


def make_room(for_name, state=None):
    """A recruit needs a home and none is free: the newest family moves on. Returns the home they left, or None."""
    t = state or get_town()
    if not t.folk:
        return None
    f = t.folk.pop()
    t.news = (list(t.news) + [f"{full_name(f)} moved on to make room for {for_name}, and left the place tidy."])[-8:]
    return _rec(t, f["home"])


# ------------------------------------------------------------------ a family
def _family(seed, trade):
    rng = random.Random(seed)
    gender = rng.choice(("male", "female"))
    from world.race_registry import townsfolk_looks
    looks = townsfolk_looks("human", gender, "town_" + ("m" if gender == "male" else "w")) or [0]
    adult = {"name": rng.choice(MEN if gender == "male" else WOMEN), "gender": gender, "look": rng.choice(looks)}
    return {"trade": trade, "surname": rng.choice(SURNAMES), "adult": adult}


def full_name(f):
    return f"{f['adult']['name']} {f['surname']}"


def calling(day=None, state=None):
    """The family looking round on this market day, if one is: a family dict, or None."""
    t = state or get_town()
    c = t.folk_caller
    d = int(_now() // 24) if day is None else int(day)
    return c if c and int(c["day"]) == d else None


def tick(clock, state=None):
    """Once a market day: a family that looked round yesterday moves in (or moves on), and on the calling day of the
    week a new one comes. Returns news lines."""
    t = state or get_town()
    if not t.founded:
        return []
    said = []
    day = int(float(clock) // 24)
    c = t.folk_caller
    if c and day > int(c["day"]):
        t.folk_caller = None
        from world.town.settlers import free_home
        home = free_home(t)
        if home is not None and c["trade"] in open_trades(t):
            fam = {k: v for k, v in c.items() if k != "day"}
            fam.update(id=t.folk_next, home=home["uid"], since=day)
            t.folk_next += 1
            t.folk.append(fam)
            who = trades()[c["trade"]]["title"]
            said.append(f"{full_name(fam)} has moved into a {home['item'].replace('_', ' ')}, and is the town's new "
                        f"{who}.")
    # any market day, not once a week (Kyle, 18 Dec 2026: "building stuff like smith, inn, bakery, etc should bring in
    # townspeople!"): a building nobody works and an empty home bring a family the next day they're both there
    if t.folk_caller is None and t.folk_day != day and hour_ok(clock):
        t.folk_day = day
        from world.town.rank import rank
        from world.town.settlers import free_home
        if rank(t) >= FROM_RANK and free_home(t) is not None:
            open_ = open_trades(t)
            if open_:
                rng = random.Random(day * 131 + 7)
                fam = _family(day * 977 + 3, rng.choice(open_))
                fam["day"] = day
                t.folk_caller = fam
                said.append(f"{full_name(fam)} has come to look round the town. They're a "
                            f"{trades()[fam['trade']]['title']} by trade, and they're by the {_where(t)} until the "
                            f"evening.")
    return said


def hour_ok(clock):
    return ARRIVE <= float(clock) % 24.0 < LEAVE


# ------------------------------------------------------------------ where everyone stands
def _host(t):
    from world.town.guests import _host as host
    return host(t)


def _where(t):
    return "waystone" if _host(t)["uid"] == -1 else "inn"




_CACHE = {"key": None, "people": []}


def people(at=None):
    """Every townsperson in town right now, as ambient-NPC records (world/ambient_npc_manager.get_npcs_in_zone adds
    them to the town). Kept until the market clock moves a tenth of an hour or the town changes."""
    t = get_town()
    if not t.founded:
        return []
    when = _now(at)
    key = (round(when, 1), id(t), t._next_uid, len(t.placed), len(t.folk), len(t.settlers), t.waystone_at(), str(t.folk_caller and t.folk_caller["day"]),
           tuple(sorted(t.settlers)), tuple(sorted(t.errands)),
           tuple((r["uid"], r["x"], r["y"]) for r in t.placed))
    if _CACHE["key"] != key:
        _CACHE["key"], _CACHE["all"] = key, _people(t, when)
        _CACHE["people"] = [r for r in _CACHE["all"] if not r.get("shop")]
        _CACHE["vendors"] = None
    return _CACHE["people"]


def vendors(at=None):
    """Townsfolk keeping a shop right now (a trade with "sells", at work), as VendorNPCs: thread from the weaver,
    spices from the cook, flux from the smith (Kyle, 12 Dec 2026: "Vendors for sure so we can get thread, spices
    etc"). world/vendor_manager.get_vendors_in_zone adds them to the town. Out of working hours the shop's shut and
    they're just people again."""
    people(at)
    if _CACHE.get("vendors") is None:
        from world.vendor_manager import VendorNPC
        out = []
        for r in _CACHE.get("all") or []:
            if not r.get("shop"):
                continue
            v = VendorNPC(r["npc_id"], r["name"], r["zone"], r["x"], r["y"], "npc", list(r["shop"]), True, "neutral",
                          sells_gear=False, race=r["race"], gender=r["gender"],
                          appearance_variant=r["appearance_variant"], greeting=r["greeting"])
            v.townsfolk = True
            out.append(v)
        _CACHE["vendors"] = out
    return _CACHE["vendors"]


def _taken(t, when):
    """Map tiles already stood on by settlers and Friends looking round."""
    from world.town.settlers import location as settler_at
    from world.town.guests import location as guest_at, today
    out = set()
    for rid in list(t.settlers) + list(today(int(when // 24), t)):
        at = settler_at(rid, when) or guest_at(rid, when)
        if at is not None:
            out.add((at[1], at[2]))
    return out


def _spot(t, rec, ring, taken):
    from world.town.settlers import _free
    from world.town.town_map import to_map
    for dx, dy in ring:
        wx, wy = rec["x"] + dx, rec["y"] + dy
        if _free(t, wx, wy, taken):
            taken.add(to_map(wx, wy))
            return to_map(wx, wy)
    return None


BOARD_GREETING = ("The town board, with a sheet for news and a sheet for requests. When a faction's envoy is in town, "
                  "their requests are pinned on the right.")


def town_board(state=None):
    """Your town's board (world/callboard.TOWN_BOARD) as an ambient-NPC record: no picture of its own (the board you
    built is the picture), standing on the doorstep of the first town board you finished, where you step to read it."""
    t = state or get_town()
    from world.town.works import status
    boards = sorted((r for r in t.placed if r["item"] == "town_board" and status(r) == "done"), key=lambda r: r["uid"])
    if not boards:
        return None
    from world.callboard import TOWN_BOARD
    from world.town.settlers import door
    from world.town.town_map import TOWN_ZONE, to_map
    x, y = to_map(*door(boards[0]))
    return {"npc_id": TOWN_BOARD, "name": "Town Board", "zone": TOWN_ZONE, "x": x, "y": y, "facing": "down",
            "greeting": BOARD_GREETING, "invisible": True}


def _npc(nid, name, x, y, greeting, gender, look):
    from world.town.town_map import TOWN_ZONE
    return {"npc_id": nid, "name": name, "zone": TOWN_ZONE, "x": x, "y": y, "facing": "down", "greeting": greeting,
            "race": "human", "gender": gender, "appearance_variant": look, "townsfolk": True}


def _people(t, when):
    hour = when % 24.0
    day = int(when // 24)
    taken = _taken(t, when)
    from world.town import home_npcs              # your waystone and Mabry, wherever the stone stands now
    out = home_npcs(t)
    for r in out:
        taken.add((r["x"], r["y"]))
    work = jobs(t)
    for f in t.folk:
        tr = trades().get(f["trade"], {})
        home = _rec(t, f["home"])
        if home is None:
            continue
        lines = tr.get("lines") or [""]
        from world.town.state import own_town
        if t is not own_town():
            # a friend looking round (co-op, world/town/visit.py): not the lines that are said to the town's owner
            lines = [ln for i, ln in enumerate(lines) if i not in (tr.get("owner_only") or ())] or lines
        greet = lines[(day + f["id"]) % len(lines)]
        hours = INN_HOURS if "inn" in tr.get("works", []) else WORK
        place = _rec(t, work.get(f["id"])) if hours[0] <= hour < hours[1] and f["id"] in work else None
        from world.town.settlers import door
        from world.town.town_map import to_map
        from world.town import interiors as _rooms
        inside = None
        if place is not None and _rooms.enterable(place):
            # they work INSIDE their building (world/town/interiors.py), at its counter or station
            spots = _rooms.people_spots(place, t)
            if spots:
                inside = _rooms.zone_name(place["uid"])
                spot = spots[0]
        if inside:
            pass
        elif place is not None:
            spot = _spot(t, place, WORK_SPOTS, taken)
        else:
            spot = to_map(*door(home)) if to_map(*door(home)) not in taken else _spot(t, home, WORK_SPOTS, taken)
            if spot is not None:
                taken.add(spot)
        if spot is not None:
            rec = _npc(f"town_folk_{f['id']}", full_name(f), spot[0], spot[1], greet, f["adult"]["gender"],
                       f["adult"]["look"])
            if inside:
                rec["zone"] = inside
            if place is not None and tr.get("sells"):
                rec["shop"] = list(tr["sells"])         # open for business while they're at work
            out.append(rec)
    from world.town.trainers import people as trainer_people        # trainers come with rank (world/town/trainers.py)
    out += trainer_people(taken)
    board = town_board(t)
    if board is not None:
        out.append(board)
    c = calling(day, t)
    if c and ARRIVE <= hour < LEAVE:
        host = _host(t)
        s = _spot(t, host, CALL_SPOTS, taken)
        if s is not None:
            out.append(_npc("town_folk_caller", full_name(c), s[0], s[1], trades()[c["trade"]]["looking"],
                            c["adult"]["gender"], c["adult"]["look"]))
    return out
