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

Would-be settlers, envoys and strangers come later; each will be another entry in the rotation.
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
        return None
    return merchant_for(week)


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
    from world.town.state import WAYSTONE_AT
    from world.town.town_map import to_map
    taken, reserved = occupied(state), _reserved()
    for dx, dy in PITCH:
        wx, wy = WAYSTONE_AT[0] + dx, WAYSTONE_AT[1] + dy
        m = to_map(wx, wy)
        if state.is_open(wx, wy) and m not in taken and m not in reserved:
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
    who = here(clock, t)
    if who is None:
        return []
    spot = _pitch(t)
    if spot is None:
        return []
    week = week_of(clock)[0]
    level = _level()
    key = (who["id"], week, spot, level // 5)
    v = _CACHE.get(key)
    if v is None:
        from world.vendor_manager import VendorNPC
        from world.town.town_map import TOWN_ZONE
        v = VendorNPC(who["id"], who["name"], TOWN_ZONE, spot[0], spot[1], "npc", pack(week, level), True, "neutral",
                      sells_gear=False, race=who["race"], gender=who["gender"], greeting=who["greeting"])
        v.price_by_id = dict(GOODS_PRICE)
        _CACHE.clear()
        _CACHE[key] = v
    return [v]


def news(clock, state=None):
    """A line for the town's news the first hour a merchant's in town this week, else None."""
    t = state or get_town()
    who = here(clock, t)
    if who is None:
        return None
    week = week_of(clock)[0]
    if getattr(t, "visitor_week", -1) == week:
        return None
    t.visitor_week = week
    return f"{who['name']}, a travelling merchant, has set up near the waystone for the next two days."
