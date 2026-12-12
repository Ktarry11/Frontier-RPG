"""Visitors to the town (claude/unmapped_town_design.md, 3.7).

Kyle: "Visitors as the town grows: travelling merchants with rotating rare stock; would-be settlers; faction envoys
from factions you're honoured with; strangers out of the Unmapped. Visitors come on a weekly rotation, with some rare
ones only now and then."

THE WEEK. Market days are grouped in sevens. Each week one travelling merchant comes, takes it in turns with the
others (MERCHANTS, in order) and stays for STAY days at the end of the week (days 5 and 6 of it, counting from 0).
They first come once the town reaches FROM_RANK, and the town's news says who's arrived.

THE MERCHANT'S PACK. Every merchant carries the four town goods at a premium (GOODS_PRICE: buying a cabin's worth
costs about as much again as the cabin's own gold, so clearing and working buildings stay the real way to get them),
plus ROTATING herbs and ore near your level, a different pick each week. Their gear shelf is off: they're not a
smithy.

FACTION ENVOYS. From ENVOY_RANK, an envoy from one of the factions you're Honored or better with comes for ENVOY_DAYS
of each week (days 2 and 3), the factions taking it in turns. Kyle: envoys bring "a small shop of supplies and decor
only (no rep gear, since rep items stay on the quartermaster's shelf)" and "a small rep trickle while they stay,
capped at Revered like non-heroic dungeons". So an envoy sells up to ENVOY_SHELF of their home's food, drink and
potions (what the faction's own home vendors stock, never its reputation rewards), and each market day they're in town
the faction's standing rises by ENVOY_REP, until it reaches Revered. Their town quests and decor come later.

Would-be settlers and strangers come later; each will be another entry in the rotation.
"""
import random
import zlib

from world.town.state import get_town

FROM_RANK = 2
WEEK = 7
STAY = 2
#: the four town goods, in copper each
GOODS_PRICE = {"town_timber": 800, "town_stone": 1000, "town_cloth": 2500, "town_iron": 5000}
#: how many herbs and ore the pack carries this week
ROTATING = 4
#: where the merchant sets up, in world tiles from the waystone (the first free one of these)
PITCH = [(4, 2), (-4, 2), (4, 4), (-4, 4), (5, 0), (-5, 0), (3, 5), (-3, 5)]

MERCHANTS = [
    {"id": "visitor_merchant_odile", "name": "Odile Varnay", "race": "human", "gender": "female",
     "greeting": "I go wherever the roads stop, because that's where people need things most and pay least "
                 "attention to the price. Your town's on my round now, so I'll be by every few weeks with whatever "
                 "the wagon's carrying."},
    {"id": "visitor_merchant_gruk", "name": "Gruk Ironhaul", "race": "orc", "gender": "male",
     "greeting": "I carry timber and iron out to places like this one, and I carry back whatever they've got too "
                 "much of. Don't haggle with me. I've had a long road, and the price is already fair."},
    {"id": "visitor_merchant_tibbs", "name": "Tibbs Coppercoil", "race": "goblin", "gender": "male",
     "greeting": "A brand new town, out past every map, and not one other trader on the road! You've no idea how "
                 "happy that makes me. Come and look at what's on the wagon before somebody else does."},
]

ENVOY_RANK = 4
ENVOY_DAYS = (2, 3)
ENVOY_SHELF = 8
ENVOY_REP = 100
ENVOY_CAP = "revered"
#: standing an envoy's request pays on the town board (world/callboard.py), up to ENVOY_CAP
ENVOY_QUEST_REP = 150
SUPPLY_TYPES = ("meal", "food", "drink", "health_potion", "mana_potion", "elixir", "cure", "status_potion")

_CACHE = {}


def week_of(clock):
    day = int(float(clock) // 24)
    return day // WEEK, day % WEEK


def merchant_for(week):
    return MERCHANTS[int(week) % len(MERCHANTS)]


def here(clock, state=None):
    """The merchant in town at this market hour, as their MERCHANTS entry, or None."""
    t = state or get_town()
    if not t.founded:
        return None
    from world.town.rank import rank
    if rank(t) < FROM_RANK:
        return None
    week, day = week_of(clock)
    if day < WEEK - STAY:
        # the Hearthfire Market brings the merchant in out of the cold for the day (world/town/events.py)
        from world.town.events import today
        got = today(clock, t)
        if got and got[1].get("merchant"):
            return merchant_for(week)
        return None
    return merchant_for(week)


def envoys_possible():
    """Factions that could send an envoy: Honored or better, not secret, with a home to bring supplies from."""
    from world.faction_manager import get_faction_manager
    fm = get_faction_manager()
    return sorted(fid for fid, f in fm.factions.items()
                  if not f.secret and f.home_zone and f.at_least("honored"))


def envoy_here(clock, state=None):
    """The faction whose envoy is in town at this market hour, as its id, or None."""
    t = state or get_town()
    if not t.founded:
        return None
    from world.town.rank import rank
    if rank(t) < ENVOY_RANK:
        return None
    week, day = week_of(clock)
    if day not in ENVOY_DAYS:
        return None
    who = envoys_possible()
    return who[int(week) % len(who)] if who else None


def envoy_shelf(faction_id, level):
    """Up to ENVOY_SHELF supplies from the faction's home vendors, the best you can use first."""
    from world.faction_manager import get_faction_manager
    from world.vendor_manager import get_vendor_manager
    from entities.consumable_manager import get_consumable_manager
    f = get_faction_manager().get(faction_id)
    db = get_consumable_manager().consumables_db
    seen = {}
    for v in get_vendor_manager().vendors_by_zone.get(f.home_zone, []):
        for sid in v.sells:
            d = db.get(sid) if isinstance(sid, str) else None
            if d and d.get("consumable_type") in SUPPLY_TYPES:
                seen[sid] = int(d.get("required_level") or 1)
    fits = sorted((sid for sid, need in seen.items() if need <= level), key=lambda s: (-seen[s], s))
    return fits[:ENVOY_SHELF]


def _mid(name):
    """A faction's name in the middle of a sentence ("the Crimson Codex", "Orgrimmar")."""
    return "the " + name[4:] if name.startswith("The ") else name


def envoy_name(faction_id):
    from world.faction_manager import get_faction_manager
    return f"Envoy of {_mid(get_faction_manager().get(faction_id).name)}"


def envoy_greeting(faction_id):
    from world.faction_manager import get_faction_manager
    name = get_faction_manager().get(faction_id).name
    return (f"{name} asked me to come out and see how your town is getting on, since you've done so much for us. "
            f"I've brought a few supplies from home to sell while I'm here, and I'll make sure they hear good "
            f"things about this place when I get back.")


def last_envoy(clock, state=None):
    """The envoy in town now, or the last one who was (so a request handed in after they've left still counts)."""
    t = state or get_town()
    return envoy_here(clock, t) or getattr(t, "envoy_last", None)


def reward_envoy(clock, state=None):
    """An envoy's request handed in on the town board: their faction's standing rises, up to Revered.
    Returns (faction id, gained) or None."""
    t = state or get_town()
    fid = last_envoy(clock, t)
    if fid is None:
        return None
    from world.faction_manager import get_faction_manager
    fm = get_faction_manager()
    f = fm.get(fid)
    if f is None or f.at_least(ENVOY_CAP):
        return fid, 0
    gained, _up = fm.award(fid, ENVOY_QUEST_REP, reason="town envoy request")
    return fid, gained


def envoy_pay(clock, state=None):
    """Once a market day while an envoy's in town, their faction's standing rises a little, up to Revered.
    Returns (faction id, gained) or None."""
    t = state or get_town()
    fid = envoy_here(clock, t)
    day = int(float(clock) // 24)
    if fid is not None:
        t.envoy_last = fid
        if fid not in t.envoys_seen:
            t.envoys_seen.append(fid)          # their banner is now in build mode (world/town/catalog.BANNERS)
    if fid is None or getattr(t, "envoy_day", -1) == day:
        return None
    t.envoy_day = day
    from world.faction_manager import get_faction_manager
    fm = get_faction_manager()
    if fm.get(fid).at_least(ENVOY_CAP):
        return fid, 0
    gained, _up = fm.award(fid, ENVOY_REP, reason="town envoy")
    return fid, gained


def pack(week, level):
    """What the merchant sells this week: the town goods and a few herbs and ore near the party's level."""
    from world.town.errands import _pick_gathered
    rng = random.Random(zlib.crc32(f"pack:{week}".encode("utf-8")))
    out = list(GOODS_PRICE)
    for i in range(ROTATING * 3):
        if len(out) >= len(GOODS_PRICE) + ROTATING:
            break
        pick = _pick_gathered("herb" if i % 2 == 0 else "ore", level, 1, rng)
        if pick and pick[0] not in out:
            out.append(pick[0])
    return out


def _pitch(state):
    from world.town.build import occupied, _reserved
    from world.town.town_map import to_map
    taken, reserved = occupied(state), _reserved(state)
    for dx, dy in PITCH:
        wx, wy = state.waystone_at()[0] + dx, state.waystone_at()[1] + dy
        m = to_map(wx, wy)
        from world.town.roads import is_water
        if state.is_open(wx, wy) and not is_water(state, wx, wy) and m not in taken and m not in reserved:
            return m
    return None


def _level():
    try:
        from world.market.market import _LIVE
        party = _LIVE.get("party")
        hero = getattr(party, "player", None) or (getattr(party, "members", None) or [None])[0]
        return int(getattr(hero, "level", 25) or 25)
    except Exception:          # noqa: BLE001
        return 25


def vendors(clock=None, state=None):
    """The town's visiting traders right now, as VendorNPCs (world/vendor_manager.get_vendors_in_zone adds them)."""
    t = state or get_town()
    from world.town.works import now
    clock = now() if clock is None else clock
    who, fid = here(clock, t), envoy_here(clock, t)
    if who is None and fid is None:
        return []
    spot = _pitch(t)
    if spot is None:
        return []
    week = week_of(clock)[0]
    level = _level()
    key = (who["id"] if who else fid, week, spot, level // 5)
    v = _CACHE.get(key)
    if v is None:
        from world.vendor_manager import VendorNPC
        from world.town.town_map import TOWN_ZONE
        if who is not None:
            v = VendorNPC(who["id"], who["name"], TOWN_ZONE, spot[0], spot[1], "npc", pack(week, level), True,
                          "neutral", sells_gear=False, race=who["race"], gender=who["gender"],
                          greeting=who["greeting"])
            v.price_by_id = dict(GOODS_PRICE)
        else:
            from world.faction_manager import get_faction_manager
            from world.race_registry import get_zone_default_race
            home = get_faction_manager().get(fid).home_zone
            v = VendorNPC(f"visitor_envoy_{fid}", envoy_name(fid), TOWN_ZONE, spot[0], spot[1], "npc",
                          envoy_shelf(fid, level), True, "neutral", sells_gear=False,
                          race=get_zone_default_race(home), gender="male" if week % 2 else "female",
                          greeting=envoy_greeting(fid))
        _CACHE.clear()
        _CACHE[key] = v
    return [v]


def news(clock, state=None):
    """A line for the town's news the first hour a merchant's in town this week, else None."""
    t = state or get_town()
    week = week_of(clock)[0]
    who = here(clock, t)
    if who is not None:
        if getattr(t, "visitor_week", -1) == week:
            return None
        t.visitor_week = week
        return f"{who['name']}, a travelling merchant, has set up near the waystone for the next two days."
    fid = envoy_here(clock, t)
    if fid is not None:
        if getattr(t, "envoy_week", -1) == week:
            return None
        t.envoy_week = week
        line = f"An envoy from {_mid(_faction_name(fid))} has come to visit, and they'll be in town for the next two days."
        from world.town.catalog import get
        if fid not in t.envoys_seen and get(f"banner_{fid}") is not None:
            line += " They've brought their banner as a gift, and you'll find it under Trophies in build mode."
        return line
    return None


def _faction_name(fid):
    from world.faction_manager import get_faction_manager
    return get_faction_manager().get(fid).name
