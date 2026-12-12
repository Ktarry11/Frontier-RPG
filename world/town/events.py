"""The town's calendar of events (data/town/events.json; Kyle, 12 Dec 2026: "Let's have seasons being 30 days and that
way we can have a few events per season", "expand out town events").

A season is 30 market days (world/town/seasons.py). Each opens with its big festival on its first day (the Blossom
Fair, the Midsummer Bonfire, the Harvest Feast and Lantern Night), and has two smaller events on days 11 and 21: Kite
Day and the Spring Dance, the Fishing Derby and Stargazing Night, Cider Pressing and the Night of Masks, the
Hearthfire Market and the Long Night. No farming (Kyle: "no farming").

On an event's day (world/town/seasons.plan sets the town's festival record for it):
  - the town's news says what's on, in the event's own words;
  - its decor goes up round the waystone for the day (DECOR_SPOTS), drawn but not in anybody's way;
  - from the early evening settlers gather where it's held (the waystone, or the inn for the dance), and the ones who
    are there say its lines now and then in the banter panel (world/town/scenes.py);
  - everybody in town is happier for the day (world/town/happiness.py): BIG_MOOD for a festival, SMALL_MOOD otherwise;
  - once it's started, its parcel comes by mail, if it has one (world/town/festival.gifts);
  - the Hearthfire Market brings the travelling merchant for the day (world/town/visitors.here).
A rank-up party on the same evening wins, as before.

YEARS (Kyle, 12 Dec 2026: "For each event we should have about 4 to 5 different lines ... so it's not the same one each
year. But the holiday is the same each year ... until year 6 then it starts again with year 1 text"): an event's
welcome, lines and gift note are year 1, and its 'years' hold years 2 to 7 (Kyle pushed it to seven, with fuller years). A year is 120 market days
(four seasons), so year 8 is year 1's text again (text()).

Each big festival has its game (world/town/games.py): the footrace, archery, the cooking contest and the lantern hunt.
The lines that talk about a game ('game_lines') only play once it's in GAMES, so nobody mentions a race that isn't
there.
"""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "town" / "events.json"
BIG_MOOD = 6
SMALL_MOOD = 3
#: where the day's decor stands, round the waystone (world tiles from it), nearest first; taken in order, skipping
#: anything already standing there, any water and the ground in front of the stone
DECOR_SPOTS = [(-3, -1), (3, -1), (-4, 2), (4, 2), (-2, 5), (2, 5), (-5, -1), (5, -1), (0, 6), (-5, 4), (5, 4)]
#: mini-games that exist (the festival's 'game'); their lines only play once the game is in (world/town/games.py)
GAMES = {"race", "archery", "cooking", "lanterns"}

_DATA = None


def data():
    global _DATA
    if _DATA is None:
        _DATA = json.loads(DATA.read_text(encoding="utf-8"))["events"]
    return _DATA


def get(eid):
    return data().get(eid)


def on_day(day):
    """The event that falls on this market day, by id, or None."""
    from world.town.seasons import LENGTH, NAMES
    day = int(day)
    season = NAMES[(day // LENGTH) % 4]
    within = day % LENGTH
    for eid, e in data().items():
        if e["season"] == season and int(e["day"]) == within:
            return eid
    return None


def today(at=None, state=None):
    """(id, event) for the town's event today, or None. A rank-up party on the same evening takes it over."""
    from world.town.state import get_town
    from world.town.works import now
    t = state or get_town()
    f = getattr(t, "festival", None)
    when = now() if at is None else float(at)
    if not f or not f.get("event") or f.get("day") is None or int(f["day"]) != int(when // 24):
        return None
    e = get(f["event"])
    return (f["event"], e) if e else None


#: years of text before it comes round again
CYCLE = 7


def year_of(day):
    """0 to CYCLE - 1: which year's text a market day uses."""
    from world.town.seasons import LENGTH
    return (int(day) // (LENGTH * 4)) % CYCLE


def text(eid, day):
    """The event's words for the year this market day falls in: welcome, lines, game_lines and gift, each falling back
    to year 1's if that year doesn't give its own."""
    e = get(eid) or {}
    years = [e] + list(e.get("years") or [])
    y = years[year_of(day) % len(years)]
    return {k: y.get(k, e.get(k)) for k in ("welcome", "lines", "game_lines", "gift")}


def lines(eid, day=0):
    e = get(eid) or {}
    t = text(eid, day)
    return list(t.get("lines") or []) + (list(t.get("game_lines") or []) if e.get("game") in GAMES else [])


def mood(state=None, at=None):
    """Happiness for everybody in town today: a festival, a smaller event, or a rank-up party."""
    from world.town.state import get_town
    from world.town.works import now
    t = state or get_town()
    f = getattr(t, "festival", None)
    when = now() if at is None else float(at)
    if not f or f.get("day") is None or int(f["day"]) != int(when // 24):
        return 0
    if f.get("rank"):
        return BIG_MOOD
    e = get(f.get("event"))
    return (BIG_MOOD if e.get("big") else SMALL_MOOD) if e else 0


def decor(state=None, at=None):
    """[(prop id, world x, world y)] standing round the waystone for today's event, or []."""
    from world.town.state import get_town
    t = state or get_town()
    got = today(at, t)
    if not got:
        return []
    from world.town.catalog import get as item
    from world.town.roads import WATER
    from world.town.build import _reserved
    wx, wy = t.waystone_at()
    taken = set(_reserved(t))
    for rec in t.placed:
        from world.town.town_map import base_tiles, to_world
        for (mx, my) in base_tiles(rec):
            taken.add(to_world(mx, my))
    out = []
    spots = iter(DECOR_SPOTS)
    for pid in got[1].get("decor") or []:
        if not item(pid):
            continue
        for dx, dy in spots:
            x, y = wx + dx, wy + dy
            from world.town.roads import key
            if (x, y) in taken or t.roads.get(key(x, y)) == WATER:
                continue
            out.append((pid, x, y))
            taken.add((x, y))
            break
    return out
