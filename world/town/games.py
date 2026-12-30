"""The festival games (Kyle, 12 Dec 2026: "Build them"), one at each season's big festival (world/town/events.py):

  * the FOOTRACE at the Blossom Fair. Step up to the start by the waystone and press Space, and a course of RIBBONS
    is laid out round your town. Run through them in order and back to the start. Your time is set against the town's
    runners, whose times come from the same course run at a walking pace a little off yours. On foot only: it's a
    footrace (you're told to get off your mount).
  * ARCHERY at the Midsummer Bonfire. The butts stand by the waystone. Five arrows each, a sight that sways, and a
    wind that carries the arrow (ui/town_games.ArcheryGame).
  * the COOKING CONTEST at the Harvest Feast. The judges' table stands by the waystone. Pick a dish from your bags for
    the judges to eat, then season, cook and plate it by timing (ui/town_games.CookingGame). A harder dish is worth
    more and is harder to get right (dish_hardness; Kyle: "cooking is harder when we select a harder dish").

Instructions stay short (Kyle: "we don't need to treat people like they eat paint"), and the town's best are good
enough that winning takes a clean run (Kyle: "they don't need to be so easy").
  * the LANTERN HUNT on Lantern Night. Lanterns are hidden round your town, and you only see one's glow when you're
    close. Find them all before midnight.

Every game runs on its festival's evening, from festival.FROM until midnight, while you're in your town. You get one
go a year at the race, the butts and the contest, and your place is set against the town's best (ENTRANTS of your
settlers, townsfolk and Mabry, with their scores drawn for the day). The first three are sent a prize by mail (PRIZES):
silver by your level and some town goods, and the win is counted in the town's save. Finding every lantern sends the
same as a win.

What the settlers say about each game ('game_lines' in data/town/events.json) plays once the game is in
(events.GAMES).
"""
import random

from world.town.state import get_town

GAMES = ("race", "archery", "cooking", "lanterns")
#: where the game's station stands, from the waystone (world tiles), first free one wins
STATION_SPOTS = [(-6, 2), (6, 2), (-6, 4), (6, 4), (-7, 0), (7, 0), (0, 8), (-3, 8), (3, 8)]
STATION_NAMES = {"race": "Footrace Start", "archery": "The Butts", "cooking": "The Judges' Table"}
STATION_GREET = {
    "race": "The footrace starts here.",
    "archery": "The archery butts are set up for the night.",
    "cooking": "The judges are waiting at their table.",
}
#: the station's floating mark (an existing icon), drawn above it like a quest mark
STATION_ICON = {"race": "assets/icons/quest_items/qi_pennant.png", "archery": "assets/icons/coa/archery_master.png",
                "cooking": "assets/icons/consumables/high_table_feast.png"}
#: (copper per hero level, each town good) for 1st, 2nd and 3rd
PRIZES = {1: (60, 6), 2: (30, 3), 3: (15, 2)}
GOODS = ("town_timber", "town_stone", "town_cloth", "town_iron")
ENTRANTS = 5
#: the footrace: ribbons round the course, how far out they go (path tiles from the start), seconds per tile on foot
RIBBONS = 5
RACE_REACH = (12, 28)
TILE_SECONDS = 0.1
#: the lantern hunt: how many, how far from the waystone (path tiles), and how close you see one's glow
LANTERNS = 10
LANTERN_REACH = (6, 34)
LANTERN_SEEN = 4
LANTERN_ART = "assets/tiles/plaguelands/props/ql_lantern_post.png"
FALLBACK_NAMES = ["Mabry Thistlewood", "Old Wenna", "Tobias Reed", "Hester Crane", "Joss Hartley", "Pell Ambry"]

#: a mailbox to send prizes to instead of the live one (tools/qa_town.py sets it)
MAILBOX = None
#: the race being run right now (not saved: leaving town or the night ending calls it off)
_RUN = {"on": False}


# ---------------------------------------------------------------------- which game is on
def game_tonight(at=None, state=None):
    """The game on now ("race", "archery", "cooking", "lanterns"), or None: the festival is today, it's the evening,
    and that game exists."""
    t = state or get_town()
    if not t.founded:
        return None
    from world.town.events import today, GAMES as LIVE
    from world.town.festival import on
    from world.town.works import now
    when = now() if at is None else float(at)
    got = today(when, t)
    if not got or not on(when, t):
        return None
    g = got[1].get("game")
    g = {"lanterns": "lanterns"}.get(g, g)
    return g if g in LIVE else None


def _day(at=None):
    from world.town.works import now
    return str(int((now() if at is None else float(at)) // 24))


def record(game, at=None, state=None):
    """This year's result at the game, or None if you haven't had your go."""
    t = state or get_town()
    return (t.games.get(_day(at)) or {}).get(game)


def wins(state=None):
    """{game: firsts} over every year."""
    t = state or get_town()
    out = {}
    for day, games in t.games.items():
        for g, r in games.items():
            if isinstance(r, dict) and r.get("place") == 1:
                out[g] = out.get(g, 0) + 1
    return out


# ---------------------------------------------------------------------- the station by the waystone
def station(state=None, at=None):
    """The game's station as an ambient-NPC record (an invisible one: its icon floats over the spot), or None."""
    t = state or get_town()
    g = game_tonight(at, t)
    if g not in STATION_NAMES:
        return None
    spot = _free_spot(t)
    if spot is None:
        return None
    from world.town.town_map import TOWN_ZONE
    return {"npc_id": f"town_game_{g}", "name": STATION_NAMES[g], "zone": TOWN_ZONE, "x": spot[0], "y": spot[1],
            "greeting": STATION_GREET[g], "town_game": g, "invisible": True}


def _free_spot(t):
    from world.town.town_map import to_map
    from world.town.build import occupied
    from world.town.roads import is_water
    from world.town.events import decor
    taken = set(occupied(t))
    for _pid, x, y in decor(t):
        taken.add(to_map(x, y))
    wx, wy = t.waystone_at()
    for dx, dy in STATION_SPOTS:
        x, y = wx + dx, wy + dy
        if t.is_open(x, y) and not is_water(t, x, y) and to_map(x, y) not in taken:
            return to_map(x, y)
    return None


# ---------------------------------------------------------------------- who you're up against
def entrants(game, day, state=None, n=ENTRANTS):
    """The town's best at this game this year: [(name, score)], drawn the same every time for the same day."""
    t = state or get_town()
    rng = random.Random(f"{game}:{day}")
    names = []
    try:
        from world.bond_manager import get_bond_manager
        bm = get_bond_manager()
        names += [bm.name_of(rid) for rid in sorted(t.settlers)]
    except Exception:          # noqa: BLE001
        pass
    try:
        from world.town.townsfolk import full_name
        names += [full_name(f) for f in t.folk]
    except Exception:          # noqa: BLE001
        pass
    names = [x for x in names if x] + [x for x in FALLBACK_NAMES if x not in names]
    if "Mabry Thistlewood" not in names[:n]:
        names = ["Mabry Thistlewood"] + [x for x in names if x != "Mabry Thistlewood"]
    rng.shuffle(names)
    picked = names[:n]
    if "Mabry Thistlewood" not in picked:
        picked[-1] = "Mabry Thistlewood"
    return [(who, _rival_score(game, rng)) for who in picked]


def _rival_score(game, rng):
    if game == "race":
        return round(rng.uniform(1.04, 1.45), 3)     # times the course's walking time
    if game == "archery":
        return rng.randint(30, 46)                    # of 50
    if game == "cooking":
        return rng.randint(28, 45)                    # of 50
    return 0


def place(game, score, field):
    """Your place among the field: lower is better for the race's time, higher for the others."""
    if game == "race":
        return 1 + sum(1 for _w, s in field if s < score)
    return 1 + sum(1 for _w, s in field if s > score)


def finish(game, score, shown, wallet=None, mail=None, at=None, state=None, extra=None):
    """Your go is done: record it, send the prize, and say how it went. `shown` is your score as the field sees it
    (the race's ratio to its walking time); returns the line to show.

    In a friend's town (co-op, world/town/visit.py) you're set against THEIR town's best, there's no prize (Kyle,
    20 Dec 2026: "No prize other than bragging"), and the go is noted against your own best and told to your group
    (coop/festival.py)."""
    t = state or get_town()
    day = _day(at)
    field = entrants(game, int(day), t)
    p = place(game, shown, field)
    rec = {"score": score, "place": p, "shown": shown}
    if extra:
        rec.update(extra)
    t.games.setdefault(day, {})[game] = rec
    best = sorted(field, key=lambda w: w[1], reverse=(game != "race"))[0]
    prize = False if _away() else _send_prize(game, p, wallet, mail, at)
    said = _result_line(game, p, score, best, prize)
    if note_best(game, score, shown, extra):
        said += " That's your best ever."
    return said


def _away():
    from world.town.state import visiting
    return visiting() is not None


# ---------------------------------------------------------------------- your best, and your group's (co-op)
def better(game, a, b):
    """Is shown score a better than b? The race is a time (lower), everything else points (higher)."""
    if b is None:
        return True
    return a < b if game == "race" else a > b


def note_best(game, score, shown, extra=None, tell_group=True):
    """Note a go against your best ever at this game, wherever it was played, and tell your group (not for every
    lantern found, only a finished hunt). True if it's a new best."""
    from world.town.state import own_town, visiting
    v = visiting()
    where = v["owner"] if v is not None else None
    bests = own_town().game_bests
    old = bests.get(game)
    new = better(game, shown, old.get("shown") if old else None)
    if new:
        rec = {"score": score, "shown": shown, "where": where}
        if extra and "seconds" in extra:
            rec["seconds"] = extra["seconds"]
        bests[game] = rec
    if not tell_group:
        return new
    try:
        from coop.festival import tell
        tell(game, score, shown, where, (extra or {}).get("seconds"), new)
    except Exception as exc:          # noqa: BLE001 - bragging never stops the game
        print(f"festival scores: {exc}")
    return new


def bests(state=None):
    """{game: {"score", "shown", "where"}}: your best ever at each game, your own town's earlier years included."""
    from world.town.state import own_town
    t = state or own_town()
    out = {g: dict(r) for g, r in (t.game_bests or {}).items()}
    for _day_key, games in (t.games or {}).items():
        for g, r in (games or {}).items():
            if not isinstance(r, dict):
                continue
            shown = r.get("shown", r.get("score"))
            if g == "lanterns":
                shown = len(r.get("found") or []) if r.get("found") is not None else r.get("score")
            if shown is None:
                continue
            if better(g, shown, (out.get(g) or {}).get("shown")):
                out[g] = {"score": r.get("score", shown), "shown": shown, "where": None}
                if "seconds" in r:
                    out[g]["seconds"] = r["seconds"]
    return out


def _result_line(game, p, score, best, prize):
    who, theirs = best
    first = who if who.split()[0] in ("Old", "Young") else who.split()[0]
    what = {"race": "the footrace", "archery": "the archery", "cooking": "the cooking contest"}.get(game, game)
    if p == 1:
        said = f"You've won {what}, and {first} is the first to shake your hand."
    elif p == 2:
        said = f"You came second in {what}. {first} took it, and you'll never hear the end of it."
    elif p == 3:
        said = f"You came third in {what}, behind {first}, and that's still a ribbon."
    else:
        said = f"You came {_nth(p)} in {what}. {first} won it, and the town cheered you in anyway."
    if prize:
        said += " Your prize is on its way by mail."
    return said


def _nth(n):
    return {4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh"}.get(n, f"{n}th")


def _send_prize(game, p, wallet=None, mail=None, at=None):
    """Mail the prize for a podium place (or for finding every lantern). Returns True if one went."""
    if p not in PRIZES:
        return False
    try:
        from world.town.works import live_wallet, now
        from world.market.market import market_of
        w = wallet or live_wallet()
        hero = getattr(w, "hero", None)
        level = int(getattr(hero, "level", 25) or 25)
        mail = mail or MAILBOX
        if mail is None:
            mail = market_of(w.party).mail
        per_level, each = PRIZES[p]
        from world.town.errands import _parcel
        from world.mail import Letter
        rng = random.Random(f"prize:{game}:{_day(at)}")
        goods = {}
        for g in rng.sample(GOODS, 2):
            goods[g] = each
        parcel = _parcel(goods)
        title = PRIZE_TITLES.get(game, "the festival")
        body = PRIZE_NOTES.get((game, p)) or PRIZE_NOTES[(game, 1)]
        from world.town import prizes as _trophies
        tid = _trophies.prize_for(game, p)
        if tid:
            body += (f" There's a {_trophies.PRIZES[tid][0]} for the town in here too, and it's under Trophies in build "
                     f"mode whenever you want to put it up.")
        mail.deliver(Letter("Your settlers", f"Your prize from {title}", body=body, copper=per_level * level,
                            goods=parcel, kind="parcel", sent_at=now() if at is None else at))
        return True
    except Exception:          # noqa: BLE001 - a prize never stops the game
        return False


PRIZE_TITLES = {"race": "the footrace", "archery": "the archery", "cooking": "the cooking contest",
                "lanterns": "the lantern hunt"}
PRIZE_NOTES = {
    ("race", 1): "You won the footrace, fair and square, or near enough. The purse is in here, and some goods the "
                 "losers chipped in, with only a little complaining.",
    ("race", 2): "Second in the footrace is nothing to be ashamed of. Here's your share of the purse, and a few "
                 "goods from the people who came in behind you.",
    ("race", 3): "Third in the footrace still gets a share. It's not much, but you ran it, and that's more than most "
                 "of the town did.",
    ("archery", 1): "Best shot at the butts this Midsummer. The purse is yours, with some goods from everybody who "
                    "missed, which was a lot of people.",
    ("archery", 2): "Second at the butts, and close enough to make it interesting. Here's your share of the purse.",
    ("archery", 3): "Third at the butts, which is a ribbon and a share of the purse. Everybody saw that last arrow, "
                    "and they're still talking about it.",
    ("cooking", 1): "The judges have spoken, and they spoke with their mouths full. You won the cooking contest, and "
                    "the purse is in here with some goods from the other cooks.",
    ("cooking", 2): "Second in the cooking contest, and one of the judges asked for your recipe. Here's your share of "
                    "the purse.",
    ("cooking", 3): "Third in the cooking contest. The judges cleaned the plate, which is the real prize, but there's "
                    "a share of the purse as well.",
    ("lanterns", 1): "You found every lantern in town before midnight, so the whole town owes you a drink. They've "
                     "paid up in silver instead, with some goods, because nobody wanted to carry that many drinks.",
}


# ---------------------------------------------------------------------- the town's ground, walked
def _walk(tilemap, start, limit=60):
    """{tile: path steps} from start over walkable tiles, out to limit."""
    from collections import deque
    seen = {start: 0}
    q = deque([start])
    while q:
        x, y = q.popleft()
        d = seen[(x, y)]
        if d >= limit:
            continue
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if (nx, ny) not in seen and tilemap.is_walkable(nx, ny):
                seen[(nx, ny)] = d + 1
                q.append((nx, ny))
    return seen


def _spread(reach, origin, n, lo, hi, rng, keep_off=()):
    """n tiles lo to hi steps out, spread round origin by angle (one per slice, nearest the slice's middle distance)."""
    import math
    ox, oy = origin
    pool = [(tile, d) for tile, d in reach.items() if lo <= d <= hi and tile not in keep_off]
    out = []
    for i in range(n):
        a0 = 2 * math.pi * i / n
        a1 = 2 * math.pi * (i + 1) / n
        slice_ = [(tile, d) for tile, d in pool
                  if a0 <= (math.atan2(tile[1] - oy, tile[0] - ox) % (2 * math.pi)) < a1]
        if not slice_:
            continue
        out.append(rng.choice(slice_)[0])
    return out


# ---------------------------------------------------------------------- the footrace
def race_course(tilemap, start, day):
    """The ribbons in running order (a loop round the start), and the course's walking time in seconds."""
    import math
    reach = _walk(tilemap, start, RACE_REACH[1] + 2)
    rng = random.Random(f"race:{day}")
    ribbons = _spread(reach, start, RIBBONS, RACE_REACH[0], RACE_REACH[1], rng)
    ribbons.sort(key=lambda p: math.atan2(p[1] - start[1], p[0] - start[0]))
    steps = 0
    at = start
    for p in ribbons + [start]:
        steps += _walk(tilemap, at, 80).get(p, 40)
        at = p
    return ribbons, steps * TILE_SECONDS


def start_race(tilemap, start, mounted=False):
    """Begin the run from the start line. Returns the line to show."""
    if record("race"):
        return "You've run this year's footrace already. Come back next spring and do it again."
    if mounted:
        return "It's a footrace. Get off your mount and run it properly."
    ribbons, par = race_course(tilemap, start, int(_day()))
    if len(ribbons) < 3:
        return "There isn't enough open ground in town for a course yet."
    _RUN.update(on=True, ribbons=ribbons, start=start, next=0, time=0.0, par=par)
    return f"You're off. Run the {len(ribbons)} ribbons in order and get back here."


def race_tick(dt, player_tile, in_town, mounted=False):
    """Move the run on. Returns a line to show when something happens, or None."""
    if not _RUN.get("on"):
        return None
    if not in_town or game_tonight() != "race":
        _RUN["on"] = False
        return "You've left the course, so the race is called off."
    if mounted:
        _RUN["on"] = False
        return "You got on your mount mid-race, so you're out. The town's booing, and it's deserved."
    _RUN["time"] += dt
    goal = _RUN["ribbons"][_RUN["next"]] if _RUN["next"] < len(_RUN["ribbons"]) else _RUN["start"]
    if abs(player_tile[0] - goal[0]) <= 1 and abs(player_tile[1] - goal[1]) <= 1:
        _RUN["next"] += 1
        if _RUN["next"] > len(_RUN["ribbons"]):
            _RUN["on"] = False
            secs = round(_RUN["time"], 1)
            return finish("race", secs, _RUN["time"] / _RUN["par"], extra={"seconds": secs}) + \
                f" Your time was {secs} seconds."
        left = len(_RUN["ribbons"]) - _RUN["next"]
        return (f"That's a ribbon, and {left} to go." if left > 0 else "That's every ribbon. Now get back to the start!")
    return None


def race_view():
    """For drawing: (ribbon tiles, index of the next one, start tile, seconds so far), or None if no race is on."""
    if not _RUN.get("on"):
        return None
    return _RUN["ribbons"], _RUN["next"], _RUN["start"], _RUN["time"]


# ---------------------------------------------------------------------- the lantern hunt
def lanterns(tilemap, state=None, at=None):
    """Where this year's lanterns are hidden (map tiles), the same all evening."""
    t = state or get_town()
    from world.town.town_map import to_map
    stone = to_map(*t.waystone_at())
    start = (stone[0], stone[1] + 2)
    day = _day(at)
    key = ("_lantern_spots", day, stone)
    got = getattr(t, "_lantern_cache", None)
    if got and got[0] == key:
        return got[1]
    reach = _walk(tilemap, start, LANTERN_REACH[1] + 2)
    spots = _spread(reach, start, LANTERNS, LANTERN_REACH[0], LANTERN_REACH[1], random.Random(f"lanterns:{day}"))
    t._lantern_cache = (key, spots)
    return spots


def lantern_tick(tilemap, player_tile, state=None, at=None):
    """Pick up a lantern you're standing by. Returns a line to show, or None."""
    t = state or get_town()
    if game_tonight(at, t) != "lanterns":
        return None
    spots = lanterns(tilemap, t, at)
    day = _day(at)
    rec = t.games.setdefault(day, {}).setdefault("lanterns", {"found": []})
    if rec.get("place"):
        return None
    found = [tuple(x) for x in rec.get("found") or []]
    for s in spots:
        if s in found:
            continue
        if abs(player_tile[0] - s[0]) <= 1 and abs(player_tile[1] - s[1]) <= 1:
            found.append(s)
            rec["found"] = [list(x) for x in found]
            note_best("lanterns", len(found), len(found), tell_group=len(found) >= len(spots))
            if len(found) >= len(spots):
                rec["place"] = 1
                rec["score"] = len(found)
                prize = False if _away() else _send_prize("lanterns", 1, at=at)
                return ("That's every lantern in town! The whole town owes you a drink." +
                        (" Your prize is on its way by mail." if prize else ""))
            left = len(spots) - len(found)
            return f"You've found a lantern, and there {'is' if left == 1 else 'are'} {left} more hidden round town."
    return None


def lanterns_view(tilemap, state=None, at=None):
    """For drawing: [(tile, found)] for tonight's lanterns, or None when the hunt isn't on."""
    t = state or get_town()
    if game_tonight(at, t) != "lanterns":
        return None
    found = {tuple(x) for x in ((t.games.get(_day(at)) or {}).get("lanterns") or {}).get("found") or []}
    return [(s, s in found) for s in lanterns(tilemap, t, at)]


# ---------------------------------------------------------------------- archery and cooking (ui/town_games.py)
ARCHERY_ARROWS = 5
#: ring radii as a share of the target's radius, scoring 10 down to 1
ARCHERY_RINGS = [0.1 * i for i in range(1, 11)]


def archery_score(dx, dy):
    """Points for an arrow landing (dx, dy) from the centre, in target radii."""
    r = (dx * dx + dy * dy) ** 0.5
    for i, edge in enumerate(ARCHERY_RINGS):
        if r <= edge:
            return 10 - i
    return 0


def dishes(hero):
    """The food in your bags you could put before the judges: [consumable]."""
    return [c for c in (getattr(hero, "consumables", None) or [])
            if (getattr(c, "consumable_type", None) == "food" or (getattr(c, "consumable_type", None) in ("meal", "drink") and getattr(c, "stat_bonuses", None))) and int(getattr(c, "quantity", 0) or 0) > 0]


def dish_hardness(dish):
    """0.1 to 1: how hard a dish is to get right, by the level it's made for (Kyle, 12 Dec 2026: "cooking is harder
    when we select a harder dish"). A level-60 feast is as hard as it gets."""
    need = int(getattr(dish, "required_level", 1) or 1)
    return max(0.1, min(1.0, need / 60.0))


def dish_points(dish, level=None):
    """Up to 20 for the dish itself, by how hard it is: a simple dish done perfectly can't beat a hard one done well."""
    return int(round(4 + 16 * dish_hardness(dish)))


def cook_window(step, hardness):
    """The bright window on a step's bar, as a share of it: narrower each step, and narrower for a harder dish."""
    return COOK_STEPS[step][1] * (1.3 - 0.75 * hardness)


def cook_speed(step, hardness):
    """How fast the needle swings: faster each step, and faster for a harder dish."""
    return (0.8 + 0.3 * step) * (0.8 + 0.9 * hardness)


#: the three steps at the table: the window you're aiming for on the needle, narrower each time
COOK_STEPS = [("Season it", 0.22), ("Cook it through", 0.16), ("Plate it", 0.11)]


def cook_step_points(needle, window):
    """0 to 10 for stopping the needle (0 to 1) against the window centred on 0.5."""
    off = abs(needle - 0.5)
    if off <= window / 2:
        return 10
    return max(0, int(round(10 - (off - window / 2) * 40)))


JUDGE_SAYS = [
    (45, "{judge} puts the fork down and just looks at you for a while. Then they ask if you're single."),
    (38, "{judge} goes back for seconds without being asked, which is the best thing a judge can do."),
    (30, "{judge} chews for a long time and says it's honest food, and they mean it as praise."),
    (20, "{judge} says it's a brave dish, which is what judges say when they can't think of anything else."),
    (0, "{judge} eats one bite, smiles with their mouth shut and reaches for a drink."),
]


def judge_line(total, judge):
    for floor, line in JUDGE_SAYS:
        if total >= floor:
            return line.format(judge=judge)
    return JUDGE_SAYS[-1][1].format(judge=judge)
