"""Raids on your town (claude/unmapped_town_design.md, 3.7). Kyle's calls:
  * real fights: 2 to 3 waves, then a named leader, as normal turn-based fights;
  * raiders are biome locals, things that followed you out of the Unmapped, bandits, or a faction's enemies;
  * a raid only happens while you're in town, rolled every few market days; you never have to rush back for one;
  * ignore it or leave and your settlers drive it off: no reward, happiness dips slightly, no rent lost;
  * win and you get spoils (materials); lose a fight you took on and you lose that market day's rent and yields, and
    your settlers are shaken;
  * nothing you built is ever destroyed.

HOW IT RUNS. Each market day the town is RAID_RANK or more, it's been GAP days since the last raid and you're in
town, there's a CHANCE of raiders. They gather at the edge of your land (the town news and a notice say where) and
wait there until the end of the next market day. Walk up to them and the fight starts, run by the scripted-fight
runner (world/quest_fights.py, fight id FIGHT_ID): the waves back to back, then the leader. The raiders are always
at your party's level.

Raiders from the Unmapped and faction enemies come with the Unmapped and envoys' quarrels; leaders with their own
names and art come with a sheet of their own. Until then the leader is the toughest of their kind, a little above the
party's level.
"""
import random

from world.town.state import get_town

FIGHT_ID = "town_raid"
RAID_RANK = 3
GAP = 4
CHANCE = 0.5
LEADER_LEVELS = 2
#: how long the raiders wait before your settlers see them off, in market days after the one they came
WAIT = 1
#: happiness: settlers shaken by a lost fight, or a little unsettled by raiders your settlers had to drive off
SHAKEN = (-8, 2)          # (points, market days)
UNSETTLED = (-3, 1)
SPOILS = {"goods": (12, 20), "gathered": (3, 6), "copper_per_level": 60}

KINDS = {
    "bandits": {"name": "bandits", "waves": [["Road Bandit", "Road Bandit"], ["Bandit Cutthroat", "Bandit Outrider"],
                                              ["Bandit Bombardier", "Road Bandit", "Bandit Cutthroat"]],
                "leader": ["Syndicate Bandit", "Bandit Outrider"],
                "news": "Bandits have been seen gathering at the edge of town. They're after whatever isn't nailed "
                        "down.",
                "intro": "The bandits see you coming and draw their knives.",
                "between": ["More of them come out of the trees.", "Their leader's men close ranks."],
                "won": "The last of the bandits breaks and runs. Your settlers come out to see them off."},
    "quilboar": {"name": "quilboar", "waves": [["Bristleback Raider", "Bristleback Raider"],
                                                ["Bristleback Battleboar", "Bristleback Raider Shaman"],
                                                ["Bristleback Raider", "Bristleback Raider Shaman",
                                                 "Bristleback Battleboar"]],
                 "leader": ["Bristleback Quilboar", "Bristleback Raider Shaman"],
                 "news": "A quilboar war band is massing at the edge of town, squealing and beating their shields.",
                 "intro": "The quilboar charge, tusks first.",
                 "between": ["Another band comes crashing through the brush.", "Their war chief shoves to the front."],
                 "won": "The war band scatters back into the wild. The town is quiet again."},
    "wolves": {"name": "wolves", "waves": [["Rabid Wolf", "Rabid Wolf"], ["Blackneedle Wolf", "Rabid Wolf"],
                                            ["Blackneedle Wolf", "Blackneedle Wolf", "Rabid Wolf"]],
               "leader": ["Wolfguard Worg", "Blackneedle Wolf"],
               "news": "A pack of wolves has come down from the wild, hungry and bold, and it's circling the edge of "
                       "town.",
               "intro": "The wolves spread out to surround you.",
               "between": ["More eyes shine in the dark beyond.", "The pack leader comes out to finish it."],
               "won": "The pack slinks back into the wild. Nobody will be losing any livestock tonight."},
}


def _day(clock):
    return int(float(clock) // 24)


def spot(state=None):
    """Where raiders gather: just south of everything you've built, on your land, in line with the waystone (world
    tiles). A town that's only its clearing has them at the clearing's southern edge."""
    t = state or get_town()
    from world.town.state import CHUNK, WAYSTONE_AT
    x = WAYSTONE_AT[0]
    built = [r["y"] for r in t.placed]
    y = max(built + [CHUNK + CHUNK // 2]) + 5
    while y > WAYSTONE_AT[1] + 3 and not t.is_open(x, y):
        y -= 1
    return x, y


def armed(state=None):
    t = state or get_town()
    return bool(t.raid and t.raid.get("state") == "coming")


def _register(state=None):
    """Put the waiting raid into the scripted-fight table, so stepping up to it starts the fight."""
    t = state or get_town()
    from world import quest_fights as QF
    QF.fights()
    if not armed(t):
        QF._FIGHTS.pop(FIGHT_ID, None)
        return
    from world.town.town_map import TOWN_ZONE, to_map
    k = KINDS[t.raid["kind"]]
    mx, my = to_map(*t.raid["at"])
    QF._FIGHTS[FIGHT_ID] = {"zone": TOWN_ZONE, "at": [mx, my], "radius": 3, "scales": True,
                            "level": int(t.raid.get("level") or 1),
                            "waves": [list(w) for w in k["waves"]] + [list(k["leader"])],
                            "intro": k["intro"], "between": list(k["between"]), "won": k["won"],
                            "leader_levels": LEADER_LEVELS}


def roll(clock, in_town, state=None, rng=random):
    """Once a market day: maybe raiders come (only while you're in town). Also sees off a raid nobody fought.
    Returns a news line, or None."""
    t = state or get_town()
    if not t.founded:
        return None
    day = _day(clock)
    said = None
    if t.raid and t.raid.get("state") == "coming" and day > int(t.raid["day"]) + WAIT:
        t.raid = None
        hit(UNSETTLED, day, t)
        said = "Your settlers drove the raiders off without you. Everyone's a little on edge."
    if t.raid is None and in_town and day != getattr(t, "raid_rolled", -1):
        t.raid_rolled = day
        from world.town.rank import rank
        if rank(t) >= RAID_RANK and day - int(getattr(t, "raid_last", -GAP)) >= GAP and rng.random() < CHANCE:
            kind = rng.choice(sorted(KINDS))
            t.raid = {"kind": kind, "day": day, "at": list(spot(t)), "state": "coming", "level": _party_level()}
            t.raid_last = day
            said = KINDS[kind]["news"] + " They've gathered at the southern edge of your land."
    _register(t)
    return said


def _party_level():
    """The party's level, for the raiders (25, the town's own level, if there's no party to ask)."""
    try:
        from world.market.market import _LIVE
        party = _LIVE.get("party")
        if party is None:
            return 25
        from combat.difficulty import party_average_level
        return max(1, int(party_average_level(party)))
    except Exception:          # noqa: BLE001
        return 25


def hit(what, day, state=None):
    """Settlers' happiness knocked by `what` = (points, days) from `day`."""
    t = state or get_town()
    pts, days = what
    t.mood_hits = [h for h in getattr(t, "mood_hits", []) if int(h["until"]) >= day] + \
        [{"points": int(pts), "until": day + int(days)}]


def won(clock, party, mail, rng=random):
    """The leader's down: spoils by mail, and the raid's over."""
    t = get_town()
    t.raid = None
    _register(t)
    t.news = (list(t.news) + ["You beat the raiders back. The spoils are in your mail."])[-8:]
    if mail is None:
        return None
    from world.town.errands import _pick_gathered, _parcel
    from world.mail import Letter
    hero = getattr(party, "player", None) or (getattr(party, "members", None) or [None])[0]
    level = int(getattr(hero, "level", 25) or 25)
    got = {}
    for g in rng.sample(["town_timber", "town_stone", "town_cloth", "town_iron"], 2):
        got[g] = rng.randint(*SPOILS["goods"])
    pick = _pick_gathered(rng.choice(("herb", "ore")), level, rng.randint(*SPOILS["gathered"]), rng)
    if pick:
        got[pick[0]] = pick[1]
    mail.deliver(Letter("Your settlers", "What the raiders left behind",
                        body="They left in a hurry and didn't take much with them. Here's what we found where they "
                             "were camped, and it's yours. Thank you for standing up for the town.",
                        copper=level * SPOILS["copper_per_level"], goods=_parcel(got), kind="parcel",
                        sent_at=clock))
    return got


def lost(clock):
    """A fight you took on and lost: that market day's rent and yields are gone, and everyone's shaken. The raiders
    take what they came for and leave; nothing you built is touched."""
    t = get_town()
    day = _day(clock)
    t.raid = None
    _register(t)
    for attr in ("rent_day", "made_day"):
        cur = int(getattr(t, attr, -1))
        setattr(t, attr, day if cur < day else day + 1)
    hit(SHAKEN, day, t)
    t.news = (list(t.news) + ["The raiders got what they came for. Today's rent and goods are gone, and everyone's "
                              "shaken, but nothing's been burned."])[-8:]
