"""Building and clearing over time: plans, the queue, construction and cleared land (design 3.1 and 3.3).

Kyle chose GHOSTS AND A QUEUE: lay out buildings you can't afford yet, and they're built in the order you laid them
out as the goods arrive. Buildings then go up over market days (a cabin 2 to 3), shown as scaffolding until done.
Clearing a chunk of wild land costs gold and a market day and pays town goods by what stood on it.

A placed record can carry:
  "plan": True        laid out but not paid for; drawn as a survey stake, nothing blocks
  "done_at": hours    paid for and going up until the market clock passes this; drawn as scaffolding
Neither: it's finished.

The town's state also holds `clearing`: {"cx,cy": done_at} for chunks being cleared.

tick() runs on the market clock's hourly beat (world/market/market.py, beside the deed), on arrival in the town and
when build mode opens. It pays for whatever plans it can, finishes whatever's due, and says what changed.
"""
from world.town import economy as E


def now():
    """The market clock, in hours, from the live party (0 before there is one)."""
    try:
        from world.market.market import _LIVE, market_of
        party = _LIVE.get("party")
        clock = float(market_of(party).clock) if party is not None else 0.0
    except Exception:          # noqa: BLE001
        return 0.0
    # in a friend's town it's their town's hour (co-op, world/town/visit.py): the same day, the same people at work
    from world.town.state import visiting
    v = visiting()
    return clock + v["offset"] if v is not None else clock


def live_wallet():
    try:
        from world.market.market import _LIVE
        party = _LIVE.get("party")
    except Exception:          # noqa: BLE001
        party = None
    if party is None:
        return None
    hero = getattr(party, "player", None) or (getattr(party, "members", None) or [None])[0]
    return E.Wallet(party, hero)


def status(rec, at=None):
    """plan | building | done"""
    if rec.get("plan"):
        return "plan"
    if rec.get("done_at") is not None and (now() if at is None else at) < float(rec["done_at"]):
        return "building"
    return "done"


def start(rec, wallet, at):
    """Pay for a building and set it going. False if the wallet can't cover it."""
    cost = E.build_cost(rec["item"])
    if cost is None:
        return True
    if not wallet.pay(cost.get("gold", 0), cost.get("goods"), cost.get("fragments", 0)):
        return False
    rec.pop("plan", None)
    days = float(cost.get("days", 0))
    if days > 0:
        rec["done_at"] = at + days * 24.0
    else:
        rec.pop("done_at", None)
    return True


def refund(rec, wallet):
    """Taking down something paid for gives its goods back (gold too): the town is for looks, not a money pit."""
    cost = E.build_cost(rec["item"])
    if cost is None or rec.get("plan") or wallet is None:
        return
    goods = dict(cost.get("goods") or {})
    if cost.get("fragments"):
        goods["charted_fragment"] = goods.get("charted_fragment", 0) + cost["fragments"]
    wallet.give(goods)
    if cost.get("gold"):
        wallet.party.add_currency(cost["gold"] * E.GOLD) if hasattr(wallet.party, "add_currency") else None


def tick(state, wallet=None, at=None):
    """Pay for plans in order, finish what's due. Returns a list of short lines about what happened."""
    at = now() if at is None else at
    wallet = wallet or live_wallet()
    said = []
    if wallet is not None:
        for rec in sorted((r for r in state.placed if r.get("plan")), key=lambda r: r["uid"]):
            if start(rec, wallet, at):
                said.append(f"Work has started on your {_name(rec)}.")
            else:
                break                       # the queue waits on the first plan it can't pay for
    for rec in state.placed:
        if rec.get("done_at") is not None and at >= float(rec["done_at"]):
            rec.pop("done_at", None)
            said.append(f"Your {_name(rec)} is finished.")
    for key, done_at in list(state.clearing.items()):
        if at >= float(done_at):
            cx, cy = map(int, key.split(","))
            del state.clearing[key]
            state.chunks.add((cx, cy))
            pays = E.clear_pays(wild_kinds(state, cx, cy))
            if wallet is not None:
                wallet.give(pays)
            got = ", ".join(f"{n} {E.GOODS[g]['name']}" for g, n in pays.items()) or "nothing"
            said.append(f"New land cleared. It gave you {got}.")
    return said


def _name(rec):
    from world.town.catalog import get
    return (get(rec["item"]) or {}).get("name", "building").lower()


# ---------------------------------------------------------------------- clearing
def wild_kinds(state, cx, cy):
    """The kinds of wild thing standing on a chunk (the same ones the map draws there)."""
    from world.town.town_map import wild_props
    return [k for (_p, _h, k, _x, _y) in wild_props(state, cx, cy)]


def can_clear(state, cx, cy):
    """None if this chunk can be cleared now, else why not."""
    if (cx, cy) in state.chunks:
        return "that's already your land"
    if f"{cx},{cy}" in state.clearing:
        return "already being cleared"
    if not any((cx + dx, cy + dy) in state.chunks for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
        return "clear next to your land"
    return None


def begin_clearing(state, cx, cy, wallet, at=None):
    """Pay and start clearing a chunk. None on success, else why not."""
    why = can_clear(state, cx, cy)
    if why:
        return why
    gold = E.clear_gold(state)
    short = wallet.short(gold=gold)
    if short:
        return f"you need {short}"
    wallet.pay(gold=gold)
    state.clearing[f"{cx},{cy}"] = (now() if at is None else at) + E.CLEAR_DAYS * 24.0
    return None
